#!/usr/bin/env python3
"""THE VOICE ADAPTER -- one sentence in, a sound file in Nir's voice out.

Part 06, section 6.6, and Nir's addition of 2026-12-10 (D137).
The rest of the line never talks to a voice engine. It talks to this file:

    speak  one sentence  ->  one sound file
    batch  many sentences -> many sound files, each sentence spoken once

The engine is a parameter: voxcpm2 or drama3. The adapter starts the engine
from outside, the way a person would, and never installs into a studio.

Two things this file is careful about:
1. THE SENTENCE FINGERPRINT. A sound file is named after the sentence, so a
   sentence is never spoken twice. Change one sentence and only that one is
   spoken again.
2. THE REFERENCE RECORDING. Nir's reference is public by his decision D139; it
   is read, never printed, and never written into a sound file's name.

Usage (plain, no other libraries):
    python3 adapter.py speak  --engine voxcpm2 --language he --text "..." --out FILE
    python3 adapter.py batch  --engine drama3 --language en --input sentences.txt --out-dir DIR
    python3 adapter.py engines
    python3 adapter.py selftest
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import wave
from datetime import datetime, timezone

VERSION = "1"  # bump when a setting would change every sound file
VOXCPM2_CHUNK = 8  # sentences per batch; a long batch grows CUDA memory and can OOM
GPU_BUSY_MB = 3000  # D68: one big AI app at a time
ENGINES = ("voxcpm2", "drama3")

DEFAULTS = {
    "reference": "~/attract-mode-files/voice/reference/hebrew.wav",
    "reference_he": "~/attract-mode-files/voice/reference/hebrew.wav",
    "reference_en": "~/attract-mode-files/voice/reference/english.wav",
    "cache": "~/attract-mode-files/voice/cache",
    "voxcpm2_bin": "~/voxcpm2/env/bin/voxcpm",
    "voxcpm2_hf_home": "~/voxcpm2/hf",
    "voxcpm2_modelscope_cache": "~/voxcpm2/modelscope",
    "voxcpm2_normalize": "yes",
    "voxcpm2_denoise": "yes",
    "drama3_url": "http://127.0.0.1:8035",
    "drama3_model": "drama-3",
    "drama3_server_bin": "~/drama3/audio.cpp/build/linux-cuda-release/bin/audiocpp_server",
    "drama3_server_config": "~/drama3/drama3-server.json",
    "drama3_server_log": "~/drama3/server.log",
    "drama3_autostart": "yes",
    "drama3_keep_running": "no",
    "drama3_reference_text": "",
    "drama3_reference_text_he": "",
    "drama3_reference_text_en": "",
}


class AdapterError(Exception):
    """One plain sentence that Nir can act on."""


# ---------------------------------------------------------------------------
# SETTINGS
# ---------------------------------------------------------------------------


def config_path() -> pathlib.Path:
    here = pathlib.Path(__file__).resolve()
    # kits/voice/adapter.py -> attract-mode/
    return here.parents[2] / "config" / "voice"


def _parse_config_text(text: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    cfg = dict(DEFAULTS)
    say: list[tuple[str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("say ") and "=" in line:
            written, spoken = line[4:].split("=", 1)
            written, spoken = written.strip(), spoken.strip()
            if written:
                say.append((written, spoken))
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            cfg[key.strip().lower()] = value.strip()
    return cfg, say


def load_config(path: pathlib.Path | None = None) -> tuple[dict[str, str], list[tuple[str, str]]]:
    p = path or config_path()
    if not p.exists():
        return dict(DEFAULTS), []
    return _parse_config_text(p.read_text(encoding="utf-8"))


def expand(value: str) -> str:
    return os.path.expanduser(value.strip())


def yes(value: str) -> bool:
    return value.strip().lower() in ("yes", "true", "1", "on")


def reference_path(cfg: dict[str, str], override: str | None = None, language: str = "he",
                   engine: str | None = None) -> pathlib.Path:
    if override:
        return pathlib.Path(expand(override))
    keys = []
    if engine:
        keys.append("%s_reference_%s" % (engine, language))
    keys += ["reference_%s" % language, "reference"]
    for key in keys:
        value = cfg.get(key, "").strip()
        if value:
            return pathlib.Path(expand(value))
    return pathlib.Path(expand(DEFAULTS["reference"]))


def require_reference(cfg: dict[str, str], override: str | None = None, language: str = "he",
                      engine: str | None = None) -> pathlib.Path:
    ref = reference_path(cfg, override, language, engine)
    if not ref.is_file():
        raise AdapterError(
            "THE REFERENCE RECORDING IS MISSING: %s -- put Nir's %s reference there "
            "(public in Git by D139), or pass --reference FILE." % (ref, language)
        )
    return ref


def reference_text_for(cfg: dict[str, str], language: str = "he") -> str:
    for key in ("drama3_reference_text_%s" % language, "drama3_reference_text"):
        value = cfg.get(key, "").strip()
        if value:
            return value
    return ""


# ---------------------------------------------------------------------------
# THE SAY-AS LIST, AND THE SENTENCE FINGERPRINT
# ---------------------------------------------------------------------------

# A word is letters and digits, including Hebrew letters. Everything else is
# punctuation or space and is kept exactly as it was.
WORD_SPLIT = re.compile(r"([^\w\u0590-\u05ff]+)", re.UNICODE)


def normalize_text(text: str) -> str:
    return " ".join(text.split())


def say_as(text: str, say: list[tuple[str, str]]) -> str:
    if not say:
        return text
    table = {written: spoken for written, spoken in say}
    parts = WORD_SPLIT.split(text)
    return "".join(table.get(part, part) for part in parts)


def reference_fingerprint(ref: pathlib.Path) -> str:
    st = ref.stat()
    return "%s|%d|%d" % (ref.resolve(), st.st_size, st.st_mtime_ns)


def cache_key(engine: str, spoken: str, cfg: dict[str, str], ref: pathlib.Path) -> str:
    if engine == "voxcpm2":
        params = {
            "normalize": yes(cfg.get("voxcpm2_normalize", "yes")),
            "denoise": yes(cfg.get("voxcpm2_denoise", "yes")),
        }
    else:
        params = {
            "model": cfg.get("drama3_model", "drama-3"),
            "reference_text": cfg.get("drama3_reference_text", ""),
        }
    payload = json.dumps(
        {"v": VERSION, "engine": engine, "text": spoken, "ref": reference_fingerprint(ref), "params": params},
        ensure_ascii=False,
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def cache_file(engine: str, key: str, cfg: dict[str, str]) -> pathlib.Path:
    return pathlib.Path(expand(cfg["cache"])) / engine / (key + ".wav")


def wav_duration(path: pathlib.Path) -> float | None:
    try:
        with wave.open(str(path), "rb") as w:
            rate = w.getframerate()
            return round(w.getnframes() / float(rate), 3) if rate else None
    except (wave.Error, OSError, EOFError):
        return None


def _write_meta(engine: str, key: str, spoken: str, path: pathlib.Path, duration: float | None, ref: pathlib.Path) -> None:
    meta = {
        "engine": engine,
        "text": spoken,
        "seconds": duration,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "reference": ref.name,  # name only; the recording stays in its public reference folder
    }
    (path.parent / (key + ".json")).write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


# ---------------------------------------------------------------------------
# THE GRAPHICS CARD (D68: one big AI app at a time)
# ---------------------------------------------------------------------------


def gpu_used_mb() -> int | None:
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=10,
        )
        return int(out.splitlines()[0].strip())
    except (OSError, subprocess.SubprocessError, ValueError, IndexError):
        return None


def require_free_gpu() -> None:
    used = gpu_used_mb()
    if used is not None and used > GPU_BUSY_MB:
        raise AdapterError(
            "THE GRAPHICS CARD IS BUSY: %d MB are already used. Stop the other AI app first (D68)." % used
        )


# ---------------------------------------------------------------------------
# VOXCPM2 -- its own command-line tool; one batch loads the model once
# ---------------------------------------------------------------------------


def voxcpm2_batch(texts: list[str], ref: pathlib.Path, cfg: dict[str, str], work: pathlib.Path) -> dict[int, pathlib.Path]:
    binary = pathlib.Path(expand(cfg["voxcpm2_bin"]))
    if not binary.is_file():
        raise AdapterError(
            "VOXCPM2 IS NOT INSTALLED WHERE THE SETTINGS SAY: %s -- fix config/voice." % binary
        )

    work.mkdir(parents=True, exist_ok=True)
    input_file = work / "texts.txt"
    out_dir = work / "voxcpm2"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    input_file.write_text("\n".join(texts) + "\n", encoding="utf-8")

    cmd = [
        str(binary), "batch",
        "--input", str(input_file),
        "--output-dir", str(out_dir),
        "--reference-audio", str(ref),
    ]
    if yes(cfg.get("voxcpm2_normalize", "yes")):
        cmd.append("--normalize")
    if yes(cfg.get("voxcpm2_denoise", "yes")):
        cmd.append("--denoise")

    env = os.environ.copy()
    env["HF_HOME"] = expand(cfg.get("voxcpm2_hf_home", "~/voxcpm2/hf"))
    env["MODELSCOPE_CACHE"] = expand(cfg.get("voxcpm2_modelscope_cache", "~/voxcpm2/modelscope"))
    env["GRADIO_ANALYTICS_ENABLED"] = "False"
    env["PYTHONUNBUFFERED"] = "1"

    print("[voxcpm2] starting; the model loads once for this batch (about two to three minutes).", flush=True)
    started = time.time()
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        env=env,
    )
    assert proc.stdout is not None
    for line in proc.stdout:
        print("[voxcpm2] " + line.rstrip(), flush=True)
    code = proc.wait()
    print("[voxcpm2] finished in %.1f s with code %d." % (time.time() - started, code), flush=True)
    if code != 0:
        raise AdapterError("VOXCPM2 FAILED: its command returned code %d. The log above says why." % code)

    files = sorted(out_dir.glob("output_*.wav"))
    found: dict[int, pathlib.Path] = {}
    for f in files:
        m = re.search(r"output_(\d+)\.wav$", f.name)
        if m:
            found[int(m.group(1)) - 1] = f
    missing = [i + 1 for i in range(len(texts)) if i not in found]
    if missing:
        raise AdapterError(
            "VOXCPM2 DID NOT SPEAK SENTENCE(S): %s -- the log above says why." % ", ".join(map(str, missing))
        )
    return found


# ---------------------------------------------------------------------------
# DRAMA 3 -- its own local server; POST /v1/audio/speech
# ---------------------------------------------------------------------------


def _http(url: str, path: str, payload: dict | None = None, timeout: float = 30) -> bytes:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url.rstrip("/") + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:  # noqa: S310 (local address only)
            return response.read()
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace").strip()
        except OSError:
            body = ""
        raise AdapterError("THE ENGINE ANSWERED HTTP %d: %s" % (e.code, body[:1200] or e.reason)) from e


def drama3_running(cfg: dict[str, str]) -> bool:
    try:
        _http(cfg["drama3_url"], "/health", None, timeout=3)
        return True
    except AdapterError:
        return True  # it answered with an HTTP error, so something is listening
    except (urllib.error.URLError, OSError, ValueError):
        return False


def start_drama3(cfg: dict[str, str]) -> subprocess.Popen | None:
    """Start the server only if it is not already running. Returns the process
    we started, or None when somebody else's server already answers."""
    if drama3_running(cfg):
        print("[drama3] the server is already running.", flush=True)
        return None
    if not yes(cfg.get("drama3_autostart", "yes")):
        raise AdapterError(
            "DRAMA 3 IS NOT RUNNING: start it with its own icon, or set drama3_autostart = yes in config/voice."
        )

    require_free_gpu()
    binary = pathlib.Path(expand(cfg["drama3_server_bin"]))
    server_config = pathlib.Path(expand(cfg["drama3_server_config"]))
    log_path = pathlib.Path(expand(cfg["drama3_server_log"]))
    if not binary.is_file():
        raise AdapterError("DRAMA 3 IS NOT INSTALLED WHERE THE SETTINGS SAY: %s -- fix config/voice." % binary)
    if not server_config.is_file():
        raise AdapterError("DRAMA 3'S SETTINGS ARE MISSING: %s -- fix config/voice." % server_config)

    log_path.parent.mkdir(parents=True, exist_ok=True)
    log = open(log_path, "ab")
    print("[drama3] starting its own server; the first sentence loads the model (about ten minutes).", flush=True)
    proc = subprocess.Popen(
        [str(binary), "--config", str(server_config), "--log", "--log-file", str(log_path)],
        stdout=log,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    log.close()

    deadline = time.time() + 120
    while time.time() < deadline:
        if drama3_running(cfg):
            print("[drama3] server answers.", flush=True)
            return proc
        if proc.poll() is not None:
            raise AdapterError("DRAMA 3'S SERVER STOPPED WHILE STARTING: see %s." % log_path)
        time.sleep(2)
    stop_drama3(proc, cfg)
    raise AdapterError("DRAMA 3'S SERVER DID NOT ANSWER WITHIN 120 s: see %s." % log_path)


def stop_drama3(proc: subprocess.Popen | None, cfg: dict[str, str]) -> None:
    if proc is None or yes(cfg.get("drama3_keep_running", "no")):
        return
    print("[drama3] stopping the server we started.", flush=True)
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        return
    for _ in range(20):
        if proc.poll() is not None:
            return
        time.sleep(1)
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def drama3_batch(
    texts: list[str], ref: pathlib.Path, cfg: dict[str, str], work: pathlib.Path, reference_text: str
) -> dict[int, pathlib.Path]:
    work.mkdir(parents=True, exist_ok=True)
    out_dir = work / "drama3"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    proc = start_drama3(cfg)
    found: dict[int, pathlib.Path] = {}
    try:
        total = len(texts)
        for i, text in enumerate(texts):
            payload: dict[str, object] = {
                "model": cfg.get("drama3_model", "drama-3"),
                "input": text,
                "voice_ref": {"type": "path", "path": str(ref)},
                "reference_text": reference_text,
            }
            started = time.time()
            print("[drama3] %d/%d: %s" % (i + 1, total, text[:60]), flush=True)
            try:
                body = _http(cfg["drama3_url"], "/v1/audio/speech", payload, timeout=1800)
                if not body.startswith(b"RIFF"):
                    snippet = body[:200].decode("utf-8", "replace")
                    raise AdapterError("DRAMA 3 DID NOT RETURN A WAV FILE: %s" % snippet)
                out = out_dir / ("output_%03d.wav" % (i + 1))
                out.write_bytes(body)
                found[i] = out
                print("[drama3] %d/%d done in %.1f s." % (i + 1, total, time.time() - started), flush=True)
            except Exception as exc:
                print("[drama3] %d/%d FAILED: %s" % (i + 1, total, exc), flush=True)
    finally:
        stop_drama3(proc, cfg)
    return found


# ---------------------------------------------------------------------------
# THE ONE DOOR: produce sound files, reading and writing the cache
# ---------------------------------------------------------------------------


def produce(
    engine: str,
    texts: list[str],
    cfg: dict[str, str],
    say: list[tuple[str, str]],
    ref_override: str | None,
    force: bool,
    work_dir: pathlib.Path | None,
    reference_text_override: str | None = None,
    language: str = "he",
) -> list[tuple[pathlib.Path, bool]]:
    if engine not in ENGINES:
        raise AdapterError("UNKNOWN ENGINE: %s -- use voxcpm2 or drama3." % engine)

    ref = require_reference(cfg, ref_override, language, engine)
    reference_text = (
        reference_text_override if reference_text_override is not None else reference_text_for(cfg, language)
    ).strip()
    if engine == "drama3" and not reference_text:
        raise AdapterError(
            "DRAMA 3 NEEDS THE REFERENCE'S EXACT TEXT: set drama3_reference_text_%s in config/voice, "
            "or pass --reference-text. Drama 3 refuses voice cloning without it." % language
        )
    spoken = [say_as(normalize_text(t), say) for t in texts]
    if engine == "drama3" and language == "he":
        # Drama 3's Hebrew front end silently drops the words before a colon
        # ("נקטין את זה: ..." came out as "מנורה אחת ..."), a fresh take did the
        # same. A comma is spoken in full. The Guide still shows the colon;
        # this is the engine's say-as, like the list (Part 06, 6.6).
        spoken = [s.replace(":", ",") for s in spoken]
    keys = [cache_key(engine, s, cfg, ref) for s in spoken]
    files = [cache_file(engine, k, cfg) for k in keys]

    missing = [i for i, f in enumerate(files) if force or not f.is_file()]
    cached_flags = [i not in missing for i in range(len(texts))]

    if missing:
        require_free_gpu()
        work = work_dir or pathlib.Path(tempfile.mkdtemp(prefix="am-voice-", dir="/tmp"))
        work.mkdir(parents=True, exist_ok=True)
        subset = [spoken[i] for i in missing]
        print(
            "[adapter] engine %s: %d sentence(s) to speak, %d already cached."
            % (engine, len(subset), len(texts) - len(subset)),
            flush=True,
        )
        failed: list[int] = []

        def store(original_index, source):
            if source is None:
                failed.append(original_index)
                return
            dest = files[original_index]
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
            _write_meta(engine, keys[original_index], spoken[original_index], dest, wav_duration(dest), ref)

        if engine == "voxcpm2":
            chunks = [missing[i:i + VOXCPM2_CHUNK] for i in range(0, len(missing), VOXCPM2_CHUNK)]
            for number, chunk in enumerate(chunks, 1):
                print(
                    "[adapter] voxcpm2 chunk %d/%d: %d sentence(s); finished chunks are cached."
                    % (number, len(chunks), len(chunk)),
                    flush=True,
                )
                made = voxcpm2_batch(
                    [spoken[i] for i in chunk], ref, cfg, work / ("chunk-%02d" % number)
                )
                for position, original_index in enumerate(chunk):
                    store(original_index, made.get(position))
        else:
            made = drama3_batch(subset, ref, cfg, work, reference_text)
            for position, original_index in enumerate(missing):
                store(original_index, made.get(position))

        if failed:
            raise AdapterError(
                "THE ENGINE DID NOT SPEAK SENTENCE(S): %s -- run again; the cached ones are kept."
                % ", ".join(str(i + 1) for i in failed)
            )
    else:
        print("[adapter] engine %s: all %d sentence(s) are already cached." % (engine, len(texts)), flush=True)

    return [(files[i], cached_flags[i]) for i in range(len(texts))]


# ---------------------------------------------------------------------------
# COMMANDS
# ---------------------------------------------------------------------------


def cmd_speak(args: argparse.Namespace) -> int:
    cfg, say = load_config()
    if args.text_file:
        text = pathlib.Path(args.text_file).read_text(encoding="utf-8")
    else:
        text = args.text or ""
    text = normalize_text(text)
    if not text:
        raise AdapterError("NOTHING TO SAY: give --text or --text-file.")

    results = produce(
        args.engine, [text], cfg, say, args.reference, args.no_cache,
        pathlib.Path(args.work_dir) if args.work_dir else None, args.reference_text, args.language,
    )
    src, cached = results[0]
    out = pathlib.Path(expand(args.out))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)
    seconds = wav_duration(out)
    print("Saved: %s%s" % (out, " (%.2f s)" % seconds if seconds is not None else ""), flush=True)
    print("Source: %s (%s)" % (src, "cached" if cached else "just spoken"), flush=True)
    return 0


def cmd_batch(args: argparse.Namespace) -> int:
    cfg, say = load_config()
    input_path = pathlib.Path(expand(args.input))
    if not input_path.is_file():
        raise AdapterError("THE SENTENCE FILE IS MISSING: %s" % input_path)
    lines = [line.strip() for line in input_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise AdapterError("THE SENTENCE FILE IS EMPTY: %s" % input_path)

    results = produce(
        args.engine, lines, cfg, say, args.reference, args.no_cache,
        pathlib.Path(args.work_dir) if args.work_dir else None, args.reference_text, args.language,
    )

    out_dir = pathlib.Path(expand(args.out_dir))
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, ((src, cached), text) in enumerate(zip(results, lines), 1):
        dest = out_dir / ("line_%03d.wav" % i)
        shutil.copyfile(src, dest)
        manifest.append(
            {"line": i, "text": text, "file": dest.name, "cached": cached, "seconds": wav_duration(dest)}
        )
        print("%3d  %-7s  %s" % (i, "cached" if cached else "spoken", text[:70]), flush=True)
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Wrote %d sound file(s) and manifest.json in %s." % (len(manifest), out_dir), flush=True)
    return 0


def cmd_engines(args: argparse.Namespace) -> int:
    cfg, say = load_config()
    print("THE VOICE ADAPTER", flush=True)
    print("  settings  %s" % config_path(), flush=True)
    for engine in ENGINES:
        for language in ("he", "en"):
            ref = reference_path(cfg, None, language, engine)
            if ref.is_file():
                seconds = wav_duration(ref)
                print(
                    "  reference %s %s %s%s -- found"
                    % (engine, language, ref, " (%.2f s)" % seconds if seconds else ""),
                    flush=True,
                )
            else:
                print("  reference %s %s %s -- MISSING" % (engine, language, ref), flush=True)
    binary = pathlib.Path(expand(cfg["voxcpm2_bin"]))
    print("  voxcpm2   %s -- %s" % (binary, "ready" if binary.is_file() else "NOT FOUND"), flush=True)
    print("  drama3    %s -- %s" % (cfg["drama3_url"], "running" if drama3_running(cfg) else "not running"), flush=True)
    if say:
        print("  say-as    %d replacement(s)" % len(say), flush=True)
    return 0


def cmd_selftest(args: argparse.Namespace) -> int:
    checks: list[str] = []

    def check(name: str, condition: bool) -> None:
        if not condition:
            raise AdapterError("SELFTEST FAILED: %s" % name)
        checks.append(name)

    cfg, say = _parse_config_text(
        "cache = /tmp/am-cache\n"
        "voxcpm2_normalize = no\n"
        "say cat = kat\n"
        "say שלום = shalom\n"
    )
    check("config overrides a default", cfg["cache"] == "/tmp/am-cache")
    check("config reads yes and no", cfg["voxcpm2_normalize"] == "no")
    check("say-as list parses", say == [("cat", "kat"), ("שלום", "shalom")])
    check("whitespace is collapsed", normalize_text("  a \n b\t c ") == "a b c")
    check("say-as is word for word only", say_as("cat catalog cat.", say) == "kat catalog kat.")
    check("say-as keeps punctuation", say_as("שלום, עולם!", say) == "shalom, עולם!")
    check("an unchanged sentence has one key", cache_key("voxcpm2", "a b", cfg, pathlib.Path("/etc/hostname")) == cache_key("voxcpm2", "a b", cfg, pathlib.Path("/etc/hostname")))
    check("a changed sentence has another key", cache_key("voxcpm2", "a b", cfg, pathlib.Path("/etc/hostname")) != cache_key("voxcpm2", "a c", cfg, pathlib.Path("/etc/hostname")))
    check("another engine has another key", cache_key("voxcpm2", "a b", cfg, pathlib.Path("/etc/hostname")) != cache_key("drama3", "a b", cfg, pathlib.Path("/etc/hostname")))
    check("the cache sits under the engine", "drama3" in str(cache_file("drama3", "k", cfg)))
    check(
        "a language picks its own reference",
        reference_path({"reference_he": "/a/he.wav", "reference_en": "/a/en.wav"}, None, "en")
        == pathlib.Path("/a/en.wav"),
    )

    with tempfile.TemporaryDirectory(prefix="am-voice-selftest-") as tmp:
        wav = pathlib.Path(tmp) / "one.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(16000)
            w.writeframes(b"\x00\x00" * 1600)
        check("a WAV's length is read", wav_duration(wav) == 0.1)

        fake = pathlib.Path(tmp) / "missing.wav"
        try:
            require_reference({"reference": str(fake)}, None)
            ok = False
        except AdapterError as e:
            ok = "MISSING" in str(e)
        check("a missing reference says so", ok)

        try:
            produce("nope", ["x"], cfg, [], None, False, pathlib.Path(tmp))
            ok = False
        except AdapterError as e:
            ok = "UNKNOWN ENGINE" in str(e)
        check("an unknown engine is refused", ok)

        try:
            produce("drama3", ["x"], cfg, [], str(wav), False, pathlib.Path(tmp))
            ok = False
        except AdapterError as e:
            ok = "EXACT TEXT" in str(e)
        check("drama3 asks for the reference text", ok)

    print("SELFTEST: %d checks passed." % len(checks), flush=True)
    for name in checks:
        print("  OK  %s" % name, flush=True)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="adapter.py", description="One sentence in, a sound file in Nir's voice out (Part 06, 6.6).")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("speak", help="speak one sentence")
    s.add_argument("--engine", required=True, choices=ENGINES)
    group = s.add_mutually_exclusive_group(required=True)
    group.add_argument("--text")
    group.add_argument("--text-file")
    s.add_argument("--out", required=True)
    s.add_argument("--language", choices=("he", "en"), default="he", help="which reference pair to use")
    s.add_argument("--reference", help="override the reference recording (public by D139)")
    s.add_argument("--reference-text", help="the exact words of that recording (Drama 3 requires it)")
    s.add_argument("--no-cache", action="store_true", help="speak again even if this sentence was spoken before")
    s.add_argument("--work-dir", help="scratch folder for the engine's own output")
    s.set_defaults(func=cmd_speak)

    b = sub.add_parser("batch", help="speak every line of a file, once per sentence")
    b.add_argument("--engine", required=True, choices=ENGINES)
    b.add_argument("--input", required=True, help="one sentence per line")
    b.add_argument("--out-dir", required=True)
    b.add_argument("--language", choices=("he", "en"), default="he")
    b.add_argument("--reference")
    b.add_argument("--reference-text")
    b.add_argument("--no-cache", action="store_true")
    b.add_argument("--work-dir")
    b.set_defaults(func=cmd_batch)

    e = sub.add_parser("engines", help="what is installed and where")
    e.set_defaults(func=cmd_engines)

    t = sub.add_parser("selftest", help="checks with no engine and no sound")
    t.set_defaults(func=cmd_selftest)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except AdapterError as e:
        print("ERROR: %s" % e, file=sys.stderr, flush=True)
        return 3
    except KeyboardInterrupt:
        print("STOPPED.", file=sys.stderr, flush=True)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
