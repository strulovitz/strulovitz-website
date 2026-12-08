#!/usr/bin/env python3
"""
LIVE PAINT STATUS — one short screen, no scrolling.

Nir's rule: every long job must say what it is doing right now, how many are
done out of how many, the percent, and the time left. This reads the batch
log, the private ComfyUI log, and nvidia-smi, and prints only real numbers.

Usage:
    python3 ops/paint-status.py
    python3 ops/paint-status.py /tmp/opencode/other.log
"""
from __future__ import annotations

import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

LOG = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/paint-2026-12-08.log")
COMFY_LOG = Path("/tmp/opencode/comfy-sept.log")
TEXT_LOG = Path("/tmp/opencode/text-2026-12-08.log")
TEXT_TOTAL = 21  # the missing OpenRouter editions for the third edition


def gpu() -> str:
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=memory.used,utilization.gpu,temperature.gpu,fan.speed",
             "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=5,
        ).stdout.strip()
        mem, util, temp, fan = [x.strip() for x in out.split(",")]
        return f"GPU {util}% busy, {mem} MiB, {temp} C, fan {fan}%"
    except Exception:
        return "GPU status unavailable"


def current_step() -> str:
    try:
        text = COMFY_LOG.read_text(errors="ignore")[-6000:]
        hits = re.findall(r"(\d+)/(\d+) \[", text)
        if hits:
            step, total = hits[-1]
            return f"sampling step {step}/{total}"
    except Exception:
        pass
    return "loading models / decoding"


def text_block() -> None:
    if not TEXT_LOG.exists():
        return
    lines = TEXT_LOG.read_text(errors="ignore").splitlines()
    done = [l for l in lines if re.search(r"\d+s\s+\d+ written", l)]
    failed = [l for l in lines if "FAILED:" in l]
    costs = [float(m.group(1)) for l in done for m in [re.search(r"\$([0-9.]+)", l)] if m]
    secs = [float(m.group(1)) for l in done
            for m in [re.search(r"\s(\d+)s\s+\d+ written", l)] if m]
    starts = [(i, m.group(1)) for i, l in enumerate(lines)
              for m in [re.search(r"=== MODEL (\S+) START", l)] if m]
    ends = [i for i, l in enumerate(lines) if "=== MODEL" in l and " END " in l]
    last_end = max(ends) if ends else -1
    current = starts[-1] if starts and starts[-1][0] > last_end else None

    n = len(done)
    print()
    print("TEXT EDITIONS (OpenRouter)")
    print("-" * 44)
    print(f"Done: {n}/{TEXT_TOTAL}  ({n / TEXT_TOTAL * 100:.0f}%)   Left: {TEXT_TOTAL - n}"
          f"   cost ${sum(costs):.2f}")
    if current:
        model_id = current[1]
        per_model = {"minimax/minimax-m4": 3, "stepfun/step-5": 6,
                     "z-ai/glm-5.4": 6, "qwen/qwen4-max": 6}.get(model_id, 6)
        in_model = sum(1 for l in lines[current[0]:]
                       if re.search(r"\d+s\s+\d+ written", l))
        print(f"Now:  {model_id} — {in_model}/{per_model} finished for this model")
        if secs and n < TEXT_TOTAL:
            remaining = (TEXT_TOTAL - n) * (sum(secs) / len(secs))
            finish = datetime.now() + timedelta(seconds=remaining)
            print(f"Time left: ~{remaining / 60:.0f} min   (finish ~{finish.strftime('%H:%M')})")
        print("STATE: running")
    elif n >= TEXT_TOTAL:
        print("STATE: finished")
    else:
        print("STATE: chain not running / log idle")
    if failed:
        print(f"Failures so far: {len(failed)}")


def main() -> int:
    if not LOG.exists():
        print("No batch log found. Nothing has been started with this log.")
        return 1

    lines = LOG.read_text(errors="ignore").splitlines()
    total = None
    for line in lines:
        m = re.search(r"(\d+) illustrations to render", line)
        if m:
            total = int(m.group(1))

    ok = [l for l in lines if re.search(r"\]\s+.*\sOK\s+\d+s", l)]
    failed = [l for l in lines if "FAILED:" in l]
    done = len(ok) + len(failed)

    seconds_per_job = None
    secs = [float(m.group(1)) for l in ok for m in [re.search(r"OK\s+(\d+)s", l)] if m]
    if secs:
        seconds_per_job = sum(secs) / len(secs)

    current = None
    last_done_at = -1
    for i, line in enumerate(lines):
        if re.search(r"\]\s+.*\sOK\s+\d+s", line) or "FAILED:" in line:
            last_done_at = i
        m = re.search(r"rendering (.+?) \.\.\.", line)
        if m:
            current = (i, m.group(1))
    if current and current[0] < last_done_at:
        current = None

    finished = any("FINISHED: rendered" in l for l in lines)
    running = subprocess.run(["pgrep", "-af", "stages/images.py"],
                             capture_output=True, text=True).stdout.strip()

    print("AI PANORAMA — LIVE STATUS")
    print("-" * 44)
    if total:
        pct = done / total * 100
        left = total - done
        print(f"Done: {done}/{total}  ({pct:.1f}%)   Left: {left}")
    else:
        print(f"Done: {done}   (total not seen yet)")

    if current and not finished:
        print(f"Now:  {current[1]} — {current_step()}")

    if seconds_per_job and total and not finished:
        remaining = (total - done) * seconds_per_job
        finish = datetime.now() + timedelta(seconds=remaining)
        print(f"Speed: ~{seconds_per_job/60:.1f} min per picture")
        print(f"Time left: ~{remaining/3600:.1f} h   (finish ~{finish.strftime('%H:%M')})")
    elif not finished:
        print("Time left: estimating after the first picture finishes")

    if failed:
        print(f"Failures so far: {len(failed)}")
    if finished:
        print("STATE: the batch has FINISHED (see the last log lines)")
    elif running:
        print("STATE: running")
    else:
        print("STATE: no painting process is running")
    text_block()
    print(gpu())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
