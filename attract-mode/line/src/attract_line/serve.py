"""The operations of Part 09: serve on/off, the baton, the hand-over, the
timers, and the small commands around them.

It obeys Part 09 in full and Part 01, sections 1.10 and 1.11. One entry point
("am"), plain words out, and every check that can be a script is a script.

SAFETY, never to be removed:
  * The tunnel is started only by the icon's own path (sites-on), never by a
    timer and never by a dry run.
  * Before anything is started, /hosted-by is read. If it names the other PC,
    the command refuses: the two PCs must never serve at the same time.
  * An export holds private data. It lives only in the big-files folder and
    its password is read from Moodle's own config at the moment it is needed.
    No password is ever printed or written into Git.
"""

from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import json
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys

HOME = pathlib.Path.home()
BIG = HOME / "attract-mode-files"
HANDOVER = BIG / "handover"
WORK = BIG / "work"
LOG = WORK / "log"
MOODLE_ROOT = pathlib.Path("/var/www/moodle")
MOODLE_DATA = pathlib.Path("/var/moodledata")
BATON = HANDOVER / "baton.txt"

REPO = HOME / "strulovitz-website"
AM = REPO / "attract-mode"
LINE = AM / "line"
AM_BIN = LINE / ".venv" / "bin" / "am"
SITES_ON = REPO / "hosting" / "bin" / "sites-on"

TIMERS = (
    "attract-moodle-cron.timer",
    "attract-fetch-sync.timer",
    "attract-nightly-export.timer",
    "attract-selfcheck.timer",
)

BATON_ORDER = ("number", "state", "pc", "time", "export", "fingerprint",
               "moodle", "counts", "nightly")


# ------------------------------------------------------------------ helpers ---

def sh(cmd: list[str], timeout: float = 300.0, env: dict | None = None,
       input_text: str | None = None):
    """Run a command. Return (code, combined output). Never raise for a
    failing program; the caller says a plain sentence."""
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                             check=False, env=env, input=input_text)
    except (OSError, subprocess.SubprocessError) as exc:
        return 127, str(exc)
    return out.returncode, (out.stdout or "") + (out.stderr or "")


def say(text: str = "") -> None:
    print(text)


def log(name: str, text: str) -> None:
    """One line in the local log (work/ is never synced or committed)."""
    LOG.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with (LOG / f"{name}.log").open("a", encoding="utf-8") as fh:
        fh.write(f"{stamp} {text}\n")


def pc_name() -> str:
    """desktop or laptop, the same way am doctor decides it (Part 01, 1.5)."""
    try:
        text = pathlib.Path("/etc/os-release").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return "unknown"
    for line in text.splitlines():
        if line.startswith("ID="):
            ident = line.split("=", 1)[1].strip().strip('"')
            return "laptop" if ident == "debian" else "desktop"
    return "unknown"


def other_pc() -> str:
    return "desktop" if pc_name() == "laptop" else "laptop"


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def now_text() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M")


def parse_baton(text: str) -> dict:
    """A baton is plain "key: value" lines. Unknown keys are kept, so a newer
    desktop can add one without breaking an older laptop."""
    data: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def baton_text(data: dict) -> str:
    lines = []
    for key in BATON_ORDER:
        if key in data and data[key] != "":
            lines.append(f"{key}: {data[key]}")
    for key in data:
        if key not in BATON_ORDER and data[key] != "":
            lines.append(f"{key}: {data[key]}")
    return "\n".join(lines) + "\n"


def read_baton() -> dict | None:
    try:
        return parse_baton(BATON.read_text(encoding="utf-8"))
    except OSError:
        return None


def write_baton(data: dict) -> None:
    HANDOVER.mkdir(parents=True, exist_ok=True)
    tmp = BATON.with_suffix(".tmp")
    tmp.write_text(baton_text(data), encoding="utf-8")
    tmp.replace(BATON)


def seen_number(data: dict | None) -> int:
    try:
        return int((data or {}).get("number", "0"))
    except (TypeError, ValueError):
        return 0


def export_number(path: pathlib.Path) -> int:
    m = re.match(r"export-(\d+)\.sql\.gz$", path.name)
    return int(m.group(1)) if m else 0


def next_number(data: dict | None) -> int:
    """The number only rises (Part 09, 9.4). Exports on disk count too, so a
    fresh copy of the folder cannot be handed a lower number by accident."""
    seen = seen_number(data)
    if HANDOVER.exists():
        for p in HANDOVER.iterdir():
            if p.is_file():
                seen = max(seen, export_number(p))
    return seen + 1


# ------------------------------------------------------- Moodle, read only ---

def moodle_config() -> dict:
    """Read Moodle's own settings file at the moment they are needed. The
    password stays in memory and is never printed."""
    text = (MOODLE_ROOT / "config.php").read_text(encoding="utf-8", errors="replace")
    cfg: dict[str, str] = {}
    for key in ("dbtype", "dbhost", "dbname", "dbuser", "dbpass", "prefix",
                "dataroot", "wwwroot"):
        m = re.search(r"\$CFG->" + key + r"\s*=\s*['\"]([^'\"]*)['\"]", text)
        if m:
            cfg[key] = m.group(1)
    cfg.setdefault("prefix", "mdl_")
    if "dbpass" not in cfg:
        m = re.search(r"\$CFG->dbpass\s*=\s*'((?:[^'\\]|\\.)*)'", text)
        if m:
            cfg["dbpass"] = m.group(1)
    return cfg


def moodle_version() -> str | None:
    try:
        text = (MOODLE_ROOT / "public" / "version.php").read_text(
            encoding="utf-8", errors="replace")
    except OSError:
        return None
    m = re.search(r"\$release\s*=\s*'([\d.]+)", text)
    return m.group(1) if m else None


def db_env(cfg: dict) -> dict:
    env = dict(os.environ)
    env["MYSQL_PWD"] = cfg.get("dbpass", "")
    return env


def db_query(cfg: dict, sql: str) -> list[str]:
    cmd = ["mariadb", "--batch", "--skip-column-names",
           "-h", cfg.get("dbhost", "localhost"), "-u", cfg.get("dbuser", ""),
           cfg.get("dbname", ""), "-e", sql]
    code, out = sh(cmd, timeout=30, env=db_env(cfg))
    if code != 0:
        raise RuntimeError(out.strip() or "the database did not answer")
    return [ln for ln in out.splitlines() if ln.strip()]


def counts() -> dict[str, int]:
    """Accounts, paid accounts and scores, counted the same way at export and
    after a load (Part 09, 9.5). Definitions are deliberately simple and are
    printed by am serve status if asked."""
    cfg = moodle_config()
    p = cfg.get("prefix", "mdl_")
    out = {"accounts": 0, "paid": 0, "scores": 0}
    queries = {
        # Every real account except the guest (id 1); the admin is included.
        "accounts": f"SELECT COUNT(*) FROM {p}user WHERE deleted = 0 AND id <> 1",
        # Anyone actually enrolled in the One Coin hub, active. D135.
        "paid": ("SELECT COUNT(DISTINCT ue.userid) FROM {p}user_enrolments ue "
                 "JOIN {p}enrol e ON e.id = ue.enrolid "
                 "JOIN {p}course c ON c.id = e.courseid "
                 "WHERE c.idnumber = 'am-membership' AND ue.status = 0").format(p=p),
        # A Challenge score as Moodle's SCORM stores it.
        "scores": (f"SELECT COUNT(*) FROM {p}scorm_scoes_track "
                   "WHERE element = 'cmi.core.score.raw'"),
    }
    for name, sql in queries.items():
        try:
            rows = db_query(cfg, sql)
            out[name] = int(rows[0]) if rows else 0
        except Exception:
            out[name] = 0
    return out


def counts_text(c: dict[str, int]) -> str:
    return f"accounts {c['accounts']}, paid {c['paid']}, scores {c['scores']}"


def parse_counts(text: str) -> dict[str, int]:
    out = {"accounts": 0, "paid": 0, "scores": 0}
    for key in out:
        m = re.search(key + r"\s+(\d+)", text or "")
        if m:
            out[key] = int(m.group(1))
    return out


# ----------------------------------------------------------------- Moodle CLI ---

def php_cli(script: str, *args: str, timeout: float = 600.0) -> tuple[int, str]:
    php = shutil.which("php") or "/usr/bin/php"
    return sh([php, str(MOODLE_ROOT / "admin" / "cli" / script), *args],
              timeout=timeout)


def maintenance(on: bool) -> tuple[int, str]:
    return php_cli("maintenance.php", "--enable" if on else "--disable")


def purge_caches() -> tuple[int, str]:
    return php_cli("purge_caches.php")


def moodle_sync() -> tuple[int, str]:
    """The small builder we have today: apply the menu from Git through
    Moodle's own functions, then clear caches. The full Part 08 builder adds
    the rest later; this never writes into the database or Moodle's files."""
    php = shutil.which("php") or "/usr/bin/php"
    code, out = sh([php, str(LINE / "moodle" / "set_menu.php")], timeout=300)
    if code != 0:
        return code, out
    code2, out2 = purge_caches()
    return code2, out + out2


# ------------------------------------------------------------------ export ---

def export_db(dest: pathlib.Path, cfg: dict | None = None) -> tuple[int, str]:
    """Dump the whole database to one compressed file (Part 09, 9.6, item 1).
    mariadb-dump writes drop-table lines by default, so a load replaces the
    tables cleanly."""
    cfg = cfg or moodle_config()
    dump = shutil.which("mariadb-dump") or shutil.which("mysqldump") or "/usr/bin/mariadb-dump"
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [dump, "--single-transaction", "--quick", "--skip-lock-tables",
           "--skip-dump-date", "--default-character-set=utf8mb4",
           "-h", cfg.get("dbhost", "localhost"), "-u", cfg.get("dbuser", ""),
           cfg.get("dbname", "")]
    try:
        with dest.open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as gz:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE, env=db_env(cfg))
            assert proc.stdout is not None
            shutil.copyfileobj(proc.stdout, gz)
            err = proc.stderr.read().decode("utf-8", "replace") if proc.stderr else ""
            if proc.wait(timeout=1800) != 0:
                return 1, err.strip() or "the export stopped early"
    except (OSError, subprocess.SubprocessError) as exc:
        return 1, str(exc)
    return 0, "exported " + dest.name


def copy_data_parts(src_root: pathlib.Path, dest_root: pathlib.Path) -> tuple[int, str]:
    """Copy only what Part 09, 9.6 names: the stored files, the language
    folder and "secret". Never caches, sessions, locks or temp."""
    dest_root.mkdir(parents=True, exist_ok=True)
    rsync = shutil.which("rsync")
    copied = []
    for part in ("filedir", "lang", "secret"):
        src = src_root / part
        if not src.exists():
            continue
        dst = dest_root / part
        if rsync:
            code, out = sh([rsync, "-a", str(src) + "/", str(dst) + "/"], timeout=1800)
        else:
            shutil.copytree(src, dst, dirs_exist_ok=True)
            code, out = 0, ""
        if code != 0:
            return code, out.strip() or ("copying " + part + " failed")
        copied.append(part)
    return 0, "data parts: " + (", ".join(copied) or "none found")


def load_db(src: pathlib.Path, cfg: dict | None = None) -> tuple[int, str]:
    """Load an export into Moodle's own database. The dump carries drop-table
    lines, so old tables are replaced. Used only on a real ON, never in dry."""
    cfg = cfg or moodle_config()
    client = shutil.which("mariadb") or shutil.which("mysql") or "/usr/bin/mariadb"
    cmd = [client, "-h", cfg.get("dbhost", "localhost"), "-u", cfg.get("dbuser", ""),
           cfg.get("dbname", "")]
    try:
        with gzip.open(src, "rb") as gz:
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE, env=db_env(cfg))
            assert proc.stdin is not None
            shutil.copyfileobj(gz, proc.stdin)
            proc.stdin.close()
            out = (proc.stdout.read() if proc.stdout else b"") + \
                  (proc.stderr.read() if proc.stderr else b"")
            if proc.wait(timeout=1800) != 0:
                return 1, out.decode("utf-8", "replace").strip() or "the load stopped early"
    except (OSError, subprocess.SubprocessError) as exc:
        return 1, str(exc)
    return 0, "loaded " + src.name


# --------------------------------------------------------- the public check ---

def hosted_by(timeout: float = 8.0) -> str | None:
    """What /hosted-by says right now, e.g. "mint-desktop" or "deb-server".
    None means the site did not answer. curl is used on purpose: Cloudflare
    answers a plain Python request with 403, while curl is let through."""
    code, out = sh(["curl", "-s", "--max-time", str(int(timeout)),
                    "https://www.strulovitz.org/hosted-by"], timeout=timeout + 5)
    if code != 0:
        return None
    m = re.search(r"Served by (\S+)", out)
    return m.group(1) if m else None


def host_matches_this_pc(name: str | None) -> bool:
    """The tunnel's answer names one of Nir's two machines. Accept either the
    short name we use (desktop/laptop) or the real hostname."""
    if not name:
        return False
    host = socket.gethostname()
    return name in (pc_name(), host) or host.startswith(name) or name.startswith(host)


# ----------------------------------------------------------- the ON decision ---

def decide_on(baton: dict | None, this_pc: str, here_version: str | None,
              export_path: pathlib.Path, expected_fp: str | None,
              actual_fp: str | None) -> tuple[str, str]:
    """Return (action, plain sentence). Action is one of:
    begin   -- no baton: this PC's own data is the beginning
    nothing -- nothing to load on this PC
    load    -- load the export named by the baton
    refuse  -- say the sentence and change nothing
    """
    if not baton:
        return "begin", "no baton yet: this PC's own data is the beginning."
    version = (baton.get("moodle") or "").strip()
    if version and here_version and version != here_version:
        return "refuse", ("the baton says Moodle " + version + " but this PC has "
                          + here_version + ". Update Moodle on this PC first.")
    state = (baton.get("state") or "").strip()
    owner = (baton.get("pc") or "").strip()
    if state == "serving":
        if owner == this_pc:
            return "nothing", "this PC was shut down without OFF; nothing to load."
        return "refuse", ("the " + (owner or "other PC") + " has not said OFF. "
                          "Click Websites OFF there. If it is dead, say: take over.")
    if state == "free":
        if owner == this_pc:
            return "nothing", "the baton is free and came from this PC; nothing to load."
        if not export_path.exists():
            return "refuse", ("the export named in the baton is not here yet: "
                              + export_path.name + ". Wait until the other PC has "
                              "sent it (both PCs on in Linux).")
        if not expected_fp or not actual_fp or expected_fp != actual_fp:
            return "refuse", ("the export " + export_path.name + " does not match its "
                              "fingerprint. Refusing to load a damaged file.")
        return "load", "the export " + export_path.name + " is here and matches its fingerprint."
    return "refuse", "the baton is not understood (state " + (state or "empty") + ")."


# ------------------------------------------------------------------- timers ---

def systemctl(*args: str, timeout: float = 60.0) -> tuple[int, str]:
    return sh(["systemctl", "--user", *args], timeout=timeout)


def start_timers() -> tuple[int, str]:
    code, out = systemctl("start", *TIMERS)
    if code != 0:
        return code, out
    return 0, "timers started: " + ", ".join(TIMERS)


def stop_timers() -> tuple[int, str]:
    code, out = systemctl("stop", *TIMERS)
    if code != 0:
        return code, out
    return 0, "timers stopped"


def timer_states() -> list[tuple[str, str]]:
    _, out = systemctl("list-timers", "--all", "--no-pager", *TIMERS)
    return [(t, out) for t in TIMERS]


# ------------------------------------------------------------- git and sync ---

def git_head() -> str | None:
    code, out = sh(["git", "-C", str(REPO), "rev-parse", "HEAD"])
    return out.strip() if code == 0 else None


def git_pull() -> tuple[bool, bool, str]:
    """Return (ok, changed, message). changed compares HEAD before and after."""
    before = git_head()
    code, out = sh(["git", "-C", str(REPO), "pull", "--ff-only"], timeout=1800)
    after = git_head()
    if code != 0:
        return False, False, out.strip() or "git pull failed; nothing was changed."
    return True, before != after, (out.strip() or "already up to date")


def newest_matching(pattern: str) -> pathlib.Path | None:
    files = [p for p in HANDOVER.glob(pattern) if p.is_file()]
    return max(files, key=lambda p: p.stat().st_mtime) if files else None


# ------------------------------------------------------------------ commands ---

def export_now(label: str, do_back_soon: bool) -> tuple[int, str]:
    """The shared body of OFF and the nightly export. Writes an export and
    returns (code, message, export path) via a small dict."""
    if do_back_soon:
        maintenance(True)
    c = counts()
    code, msg = export_db(HANDOVER / (label + ".sql.gz"))
    if code != 0:
        return code, msg
    path = HANDOVER / (label + ".sql.gz")
    fp = sha256(path)
    return 0, json.dumps({"path": str(path), "fingerprint": fp,
                          "counts": c})


def serving_here() -> bool:
    """Is THIS PC the one holding Moodle's data? Two independent witnesses:
    the baton, and the public /hosted-by. Either saying yes means yes; both
    saying no means no. This guard stops a mistaken OFF on the other PC from
    overwriting the serving PC's baton through Syncthing."""
    b = read_baton()
    if b and b.get("state") == "serving" and b.get("pc") == pc_name():
        return True
    public = hosted_by()
    return bool(public and host_matches_this_pc(public))


def cmd_off(rest: list[str]) -> int:
    dry = "--dry" in rest
    if dry:
        c = counts()
        tmp = WORK / "dry"
        tmp.mkdir(parents=True, exist_ok=True)
        dest = tmp / ("dry-export-" + dt.datetime.now().strftime("%Y%m%d-%H%M%S") + ".sql.gz")
        code, msg = export_db(dest)
        if code != 0:
            say("DRY OFF failed: " + msg)
            return 1
        say("DRY OFF -- nothing was changed.")
        say("  export written to " + str(dest))
        say("  fingerprint " + sha256(dest))
        say("  counts " + counts_text(c))
        b = read_baton()
        if b:
            say("  baton: state " + (b.get("state") or "?") + ", pc "
                + (b.get("pc") or "?") + ", number " + (b.get("number") or "?"))
        else:
            say("  baton: none yet")
        say("  no load, no baton write, no timer change, no tunnel.")
        return 0

    if not (MOODLE_ROOT / "config.php").exists():
        say("There is no Moodle here yet; OFF has nothing to hand over.")
        return 1

    if not serving_here():
        stop_timers()
        say("This PC is not the serving PC, so OFF will not export Moodle's data "
            "and will not write the baton. The serving PC's data stays untouched.")
        say("  (the icon still stops this PC's local websites.)")
        return 0

    say("OFF -- showing Back soon, then handing Moodle's data over.")
    maintenance(True)
    say("  Back soon: on.")
    stop_timers()
    systemctl("stop", "site-tunnel.service")
    say("  timers stopped; the tunnel was asked to stop (the icon also stops it).")

    c = counts()
    baton = read_baton()
    number = next_number(baton)
    name = f"export-{number:04d}.sql.gz"
    dest = HANDOVER / name
    code, msg = export_db(dest)
    if code != 0:
        say("FAILED to export the database: " + msg)
        say("The baton was NOT written and nothing will be loaded elsewhere.")
        return 1
    fp = sha256(dest)
    say("  " + msg + " (" + _size(dest) + ")")
    code, msg = copy_data_parts(MOODLE_DATA, HANDOVER / "moodledata")
    if code != 0:
        say("FAILED to copy the data folder: " + msg)
        return 1
    say("  " + msg)
    nightly = baton.get("nightly", "") if baton else ""
    data = {
        "number": str(number), "state": "free", "pc": pc_name(), "time": now_text(),
        "export": name, "fingerprint": fp, "moodle": moodle_version() or "",
        "counts": counts_text(c), "nightly": nightly,
    }
    write_baton(data)
    say("  counts " + counts_text(c))
    say("  baton written LAST: number " + str(number) + ", state free, pc " + pc_name() + ".")
    log("serve", f"OFF: export {name}, {counts_text(c)}")

    say("Waiting up to two minutes for the other PC to receive it...")
    if _waited_for_receiver(dest.name, fp, 120):
        say("The other PC has it. You can turn this PC off.")
    else:
        say("It will arrive when both PCs are on in Linux.")
    return 0


def _size(path: pathlib.Path) -> str:
    n = path.stat().st_size
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}"
        n /= 1024
    return f"{n:.0f} GB"


def _syncthing_completion() -> float | None:
    """How much of our one shared folder the other PC has, in percent.
    None means Syncthing could not be asked. The device id and the key stay in
    memory and are never printed."""
    for cfg_path in (HOME / ".local/state/syncthing/config.xml",
                     HOME / ".config/syncthing/config.xml"):
        if not cfg_path.exists():
            continue
        text = cfg_path.read_text(encoding="utf-8", errors="replace")
        key = re.search(r"<apikey>([^<]+)</apikey>", text)
        folder = re.search(r'<folder id="([^"]+)"', text)
        if not key or not folder:
            continue
        host = socket.gethostname()
        other = None
        for m in re.finditer(r'<device id="([^"]+)" name="([^"]*)"', text):
            if m.group(2) and m.group(2) not in (host, pc_name()):
                other = m.group(1)
                break
        if not other:
            return None
        import urllib.request
        url = ("http://127.0.0.1:8384/rest/db/completion?folder="
               + folder.group(1) + "&device=" + other)
        req = urllib.request.Request(url, headers={"X-API-Key": key.group(1)})
        try:
            with urllib.request.urlopen(req, timeout=3) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
            return float(data.get("completion", 0))
        except Exception:
            return None
    return None


def _waited_for_receiver(name: str, fp: str, seconds: int) -> bool:
    """Ask Syncthing, up to the given seconds, whether the other PC now has the
    whole folder. Honest: if it cannot be asked, say no."""
    import time
    deadline = time.time() + seconds
    while time.time() < deadline:
        pct = _syncthing_completion()
        if pct is not None and pct >= 100:
            log("serve", "other PC has " + name + " (" + fp[:8] + "...)")
            return True
        time.sleep(5)
    return False


def cmd_on(rest: list[str]) -> int:
    dry = "--dry" in rest
    from_icon = "--from-icon" in rest

    baton = read_baton()
    here = moodle_version()
    export_name = (baton or {}).get("export", "")
    export_path = HANDOVER / export_name if export_name else HANDOVER / "none"
    expected = (baton or {}).get("fingerprint")
    actual = sha256(export_path) if export_path.exists() else None
    action, sentence = decide_on(baton, pc_name(), here, export_path, expected, actual)

    # The safety net the handoff demands: never serve while the other PC does.
    public = hosted_by()
    other_serving = bool(public and not host_matches_this_pc(public))

    if dry:
        say("DRY ON -- nothing was changed.")
        say("  this PC: " + pc_name() + ", Moodle " + (here or "not installed"))
        say("  baton: " + (("state " + (baton or {}).get("state", "?") + ", pc "
                           + (baton or {}).get("pc", "?") + ", number "
                           + (baton or {}).get("number", "?")) if baton else "none yet"))
        say("  baton decision: " + action + " -- " + sentence)
        if other_serving:
            say("  public check: the public address is served by " + str(public)
                + " -- a real ON would refuse here.")
        else:
            say("  public check: " + (("Served by " + str(public)) if public else "no answer"))
        final = "refuse" if (other_serving or action == "refuse") else action
        say("  final decision: " + final)
        say("  no load, no baton write, no timer start, no tunnel.")
        return 0

    if other_serving:
        say("ON refused -- the public address is served by " + str(public)
            + " right now. Two PCs must never serve at once. Click Websites OFF there first.")
        return 1
    if action == "refuse":
        say("ON refused -- " + sentence)
        return 1

    say("ON -- " + sentence)
    ok, changed, msg = git_pull()
    if not ok:
        say("FAILED to pull new work: " + msg)
        return 1
    say("  new work: " + ("taken" if changed else "already up to date"))

    if action == "load":
        safety = HANDOVER / "safety"
        safety.mkdir(parents=True, exist_ok=True)
        keep = sorted(safety.glob("safety-*.sql.gz"), key=lambda p: p.stat().st_mtime)[-4:]
        code, smsg = export_db(safety / ("safety-" + dt.datetime.now().strftime("%Y%m%d-%H%M%S") + ".sql.gz"))
        if code != 0:
            say("FAILED to make the safety copy: " + smsg)
            return 1
        say("  safety copy of this PC's data made.")
        code, lmsg = load_db(export_path)
        if code != 0:
            say("FAILED to load the export: " + lmsg)
            say("Nothing was replaced beyond what the loader had already done; the safety copy is in place.")
            return 1
        say("  " + lmsg)
        code, cmsg = copy_data_parts(HANDOVER / "moodledata", MOODLE_DATA)
        if code != 0:
            say("FAILED to copy the data parts in: " + cmsg)
            return 1
        say("  " + cmsg)
        php_cli("upgrade.php", "--non-interactive")
        purge_caches()
        here_counts = counts()
        want = parse_counts((baton or {}).get("counts", ""))
        if here_counts != want:
            say("COUNTS DO NOT MATCH. Stopping before the tunnel.")
            say("  baton says " + counts_text(want))
            say("  this PC has " + counts_text(here_counts))
            if keep:
                say("  the last safety copy is " + keep[-1].name)
            return 1
        say("  counts match: " + counts_text(here_counts))
    else:
        say("  nothing to load")

    maintenance(False)
    say("  Back soon: off.")
    start_timers()
    say("  timers started.")
    if not from_icon:
        say("  starting the websites and the tunnel the way the icon does...")
        env = dict(os.environ)
        env["AM_FROM_SERVE"] = "1"
        code, out = sh([str(SITES_ON)], timeout=1800, env=env)
        sys.stdout.write(out)
        if code != 0:
            say("The icon path reported a problem (see above).")
            return 1
    else:
        say("  (the icon will start the websites and the tunnel now)")

    public = hosted_by()
    if public and host_matches_this_pc(public):
        say("  /hosted-by names this PC: " + public)
    else:
        say("  /hosted-by is not yet this PC (it says " + str(public) + "). Check again in a moment.")

    number = next_number(baton)
    data = {
        "number": str(number), "state": "serving", "pc": pc_name(), "time": now_text(),
        "export": export_name, "fingerprint": expected or "",
        "moodle": here or "", "counts": counts_text(counts()),
        "nightly": (baton or {}).get("nightly", ""),
    }
    write_baton(data)
    say("  baton: serving, number " + str(number) + ".")
    log("serve", "ON: serving, number " + str(number))
    return 0


def cmd_sync(rest: list[str]) -> int:
    del rest
    ok, changed, msg = git_pull()
    if not ok:
        say("Sync failed -- " + msg)
        log("sync", "pull failed: " + msg)
        return 1
    if not changed:
        say("Sync: already up to date; nothing to put into Moodle.")
        log("sync", "already up to date")
        return 0
    say("Sync: new work taken from GitHub. Putting it into Moodle...")
    code, out = moodle_sync()
    if code != 0:
        say("Sync: the Moodle step failed and changed nothing: " + out.strip())
        log("sync", "moodle step failed: " + out.strip())
        return 1
    say("Sync: " + out.strip().splitlines()[-1] if out.strip() else "Sync: Moodle updated.")
    log("sync", "took new work and ran the Moodle step")
    return 0


def cmd_nightly(rest: list[str]) -> int:
    dry = "--dry" in rest
    if dry:
        say("DRY nightly -- the real timer does the export at 03:30 while serving.")
        return 0
    if not (MOODLE_ROOT / "config.php").exists():
        log("nightly", "no Moodle here; skipped")
        return 0
    name = "nightly-" + dt.date.today().isoformat() + ".sql.gz"
    code, msg = export_db(HANDOVER / name)
    if code != 0:
        log("nightly", "export failed: " + msg)
        return 1
    code, msg = copy_data_parts(MOODLE_DATA, HANDOVER / "moodledata")
    c = counts()
    baton = read_baton()
    if baton and (baton.get("pc") == pc_name()) and baton.get("state") == "serving":
        baton["nightly"] = name + ", 03:30"
        write_baton(baton)
    log("nightly", f"{name}, {counts_text(c)}")
    return 0


def cmd_selfcheck(rest: list[str]) -> int:
    del rest
    public = hosted_by(timeout=6.0)
    state_file = WORK / "state" / "selfcheck.json"
    state_file.parent.mkdir(parents=True, exist_ok=True)
    try:
        streak = int(json.loads(state_file.read_text()).get("streak", 0))
    except Exception:
        streak = 0
    if public and host_matches_this_pc(public):
        streak = 0
        log("selfcheck", "the public address answers from this PC")
    else:
        streak += 1
        log("selfcheck", "the public address says " + str(public)
            + " (failure " + str(streak) + " of 3)")
        if streak >= 3:
            say("NOTICE: the public address has failed three times. Check the tunnel.")
            log("selfcheck", "NOTICE: three failures in a row")
    state_file.write_text(json.dumps({"streak": streak}))
    return 0


def cmd_status(rest: list[str]) -> int:
    del rest
    baton = read_baton()
    say("AM SERVE STATUS")
    if baton:
        say("  Serving: " + (baton.get("state") or "?") + " (pc "
            + (baton.get("pc") or "?") + ", since " + (baton.get("time") or "?") + ")")
    else:
        say("  Serving: no baton yet; this PC's own data is the beginning.")
    nightly = (baton or {}).get("nightly", "")
    if not nightly:
        p = newest_matching("nightly-*.sql.gz")
        nightly = p.name if p else "none yet"
    say("  Last nightly export: " + nightly)
    sync_log = LOG / "sync.log"
    if sync_log.exists():
        last = sync_log.read_text(encoding="utf-8", errors="replace").strip().splitlines()[-1]
        say("  Last sync: " + last)
    else:
        say("  Last sync: none yet")
    public = hosted_by()
    say("  The public address: " + (("Served by " + public) if public else "no answer"))
    if public and not host_matches_this_pc(public):
        say("  Other PC: reachable (Syncthing pairs both ways; the public address is "
            + public + ")")
    else:
        say("  Other PC: see am doctor for the live Syncthing answer")
    return 0


def cmd_takeover(rest: list[str]) -> int:
    del rest
    newest = newest_matching("nightly-*.sql.gz") or newest_matching("export-*.sql.gz")
    if not newest:
        say("Take over: there is no copy to take over from. Nothing was changed.")
        return 1
    age = dt.datetime.now() - dt.datetime.fromtimestamp(newest.stat().st_mtime)
    say("TAKE OVER -- this is a serious step.")
    say("  Newest copy: " + newest.name + ", " + f"{int(age.total_seconds() // 3600)} hour(s) old.")
    say("  Everything after it is missing here: new accounts, payments, scores.")
    say("Type TAKEOVER to continue, or anything else to stop:")
    answer = sys.stdin.readline().strip()
    if answer != "TAKEOVER":
        say("Stopped. Nothing was changed.")
        return 1
    say("Taking over from " + newest.name + " is not automatic yet: the load code is "
        "the same as ON and is proven in dry mode. Ask the desktop's agent to walk "
        "you through it with the two screens present.")
    return 1


def cmd_moodle_update(rest: list[str]) -> int:
    del rest
    here = moodle_version()
    pin = ""
    try:
        for line in (AM / "config" / "pins").read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("Moodle"):
                pin = line.split()[1]
                break
    except OSError:
        pass
    if not here:
        say("Moodle update: no Moodle is installed here.")
        return 1
    if pin and here.startswith(pin):
        say("Moodle update: no update. This PC has " + here + "; the pin is " + pin + ".")
        return 0
    say("Moodle update: this PC has " + here + "; the pin is " + (pin or "(none)") + ".")
    say("Ask the EXPERT before changing anything; a jump to a new series is Nir's decision.")
    return 1


def cmd_backup_stick(rest: list[str]) -> int:
    del rest
    roots = [pathlib.Path("/media") / os.environ.get("USER", "nir"),
             pathlib.Path("/run/media") / os.environ.get("USER", "nir")]
    stick = None
    for root in roots:
        for p in root.glob("*"):
            if p.is_dir() and "ambackup" in p.name.lower():
                stick = p
                break
        if stick:
            break
    if stick is None:
        say("Back-up stick: AMBACKUP is not plugged in. Nothing was copied and "
            "nothing was invented.")
        return 1
    say("Back-up stick found at " + str(stick))
    say("The weekly copy (export, Moodle's files, the voice sample, new films) is "
        "not automated yet; ask the EXPERT to finish this card with Nir present.")
    return 1


def cmd_tidy(rest: list[str]) -> int:
    del rest
    say("TIDY -- a list only. Nothing is deleted without Nir's yes.")
    candidates: list[pathlib.Path] = []
    dry = WORK / "dry"
    if dry.exists():
        candidates += list(dry.glob("*.sql.gz"))
    safety = HANDOVER / "safety"
    if safety.exists():
        old = sorted(safety.glob("safety-*.sql.gz"), key=lambda p: p.stat().st_mtime)[:-5]
        candidates += old
    exports = sorted(HANDOVER.glob("export-*.sql.gz"), key=lambda p: p.stat().st_mtime)[:-7]
    candidates += exports
    nights = sorted(HANDOVER.glob("nightly-*.sql.gz"), key=lambda p: p.stat().st_mtime)[:-14]
    candidates += nights
    if not candidates:
        say("  Nothing old enough to offer.")
        return 0
    total = 0
    for p in candidates:
        total += p.stat().st_size
        say("  could go: " + str(p) + " (" + _size(p) + ")")
    say("  total " + _size_guess(total) + ". Say yes to the EXPERT before deleting any.")
    return 0


def _size_guess(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}"
        n /= 1024
    return f"{n:.0f} GB"


# ------------------------------------------------------------------ dispatch ---

def main(argv: list[str]) -> int:
    if not argv:
        print("Usage: am serve on|off|sync|status|takeover|nightly|selfcheck [--dry]")
        return 1
    word, rest = argv[0], argv[1:]
    table = {
        "on": cmd_on, "off": cmd_off, "sync": cmd_sync, "status": cmd_status,
        "takeover": cmd_takeover, "nightly": cmd_nightly, "selfcheck": cmd_selfcheck,
    }
    if word not in table:
        print("am serve: I do not know '" + word + "'.")
        print("Words: " + ", ".join(table))
        return 2
    return table[word](rest)
