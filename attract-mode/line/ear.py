"""THE EAR -- attract-mode/line/ear.py

Part 06, 6.6. One speech-to-text model on Nir's own PC listens to every
spoken sentence of one film and writes down what it heard, with the
second of every word. The timeline uses those seconds.

This file is run by the SYSTEM python3, which has openai-whisper 20250625
and the large-v3 model cached. The line's own environment stays clean.

    python3 ear.py NAME EDITION ENGINE OUT.json [MODEL]
"""

from __future__ import annotations

import json
import pathlib
import sys

AM = pathlib.Path(__file__).resolve().parents[1]
LEVELS = AM / "levels"
BIG = pathlib.Path.home() / "attract-mode-files"


def audio_path(name: str, edition: str, engine: str, manifest: dict, row: dict) -> pathlib.Path:
    folder = pathlib.Path(manifest["audio_dir"])
    if not folder.is_absolute():
        folder = pathlib.Path.home() / folder
    path = folder / row["file"]
    if path.is_file():
        return path
    fallback = LEVELS / name / "voice" / "audio" / engine / edition / row["file"]
    if fallback.is_file():
        return fallback
    raise FileNotFoundError(f"{path}: the sound is missing.")


def main(argv: list[str]) -> int:
    if len(argv) < 5:
        print("usage: ear.py NAME EDITION ENGINE OUT.json [MODEL]")
        return 2
    name, edition, engine, out = argv[1], argv[2], argv[3], pathlib.Path(argv[4])
    model_name = argv[5] if len(argv) > 5 else "large-v3"

    import whisper
    print(f"THE EAR: loading {model_name} once.", flush=True)
    model = whisper.load_model(model_name)

    manifest = json.loads(
        (LEVELS / name / "voice" / engine / edition / "voice.json").read_text(encoding="utf-8"))
    language = "he" if edition == "he" else "en"
    total = len(manifest["sentences"])
    print(f"THE EAR: {total} sentence(s), {edition}/{engine}.", flush=True)
    out_data: dict[str, dict] = {}
    for i, row in enumerate(manifest["sentences"], 1):
        path = audio_path(name, edition, engine, manifest, row)
        result = model.transcribe(str(path), language=language,
                                  word_timestamps=True, fp16=True, verbose=False)
        heard = [[w["word"].strip(), round(float(w["start"]), 3)]
                 for seg in result["segments"] for w in seg.get("words", [])]
        out_data.setdefault(str(row["page"]), []).append({
            "sentence": row["sentence"], "heard": heard,
            "text": row["text"], "file": row["file"],
        })
        share = 100.0 * i / total
        print(f"  [{share:5.1f}%] {i:3d}/{total}  page {row['page']:02d} "
              f"s{row['sentence']:02d}  {len(heard)} word(s)", flush=True)
    out.write_text(json.dumps(out_data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"THE EAR: written to {out}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
