#!/usr/bin/env python3
"""Run a heavy command (tracker, render, ML model) without freezing the Mac.

- One heavy job at a time across ALL sessions and subagents: the others wait in line.
- Memory cap on the whole process tree, measured as phys_footprint (includes GPU/MPS
  memory, which plain RSS does not show). Over the cap, the job is killed cleanly.

Usage: python3 heavy.py [--max-gb 6] [--no-lock] -- <command...>
Env:   HEAVY_MAX_GB overrides the default cap.
Exit:  the command's own code; 137 if killed for memory.
"""
import argparse
import ctypes
import fcntl
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

LOCK = Path.home() / ".cache" / "motion-studio" / "heavy.lock"
_libc = ctypes.CDLL("libc.dylib")
_RUSAGE_INFO_V2 = 2


def footprint(pid):
    """phys_footprint in bytes (rusage_info_v2: 16-byte uuid + 7 uint64 before it)."""
    buf = (ctypes.c_uint64 * 32)()
    if _libc.proc_pid_rusage(pid, _RUSAGE_INFO_V2, ctypes.byref(buf)) != 0:
        return 0
    return buf[2 + 7]


def tree(root):
    out = subprocess.run(["ps", "-axo", "pid=,ppid="], capture_output=True, text=True).stdout
    kids = {}
    for line in out.split("\n"):
        if line.strip():
            p, pp = map(int, line.split())
            kids.setdefault(pp, []).append(p)
    pids, stack = [], [root]
    while stack:
        p = stack.pop()
        pids.append(p)
        stack.extend(kids.get(p, []))
    return pids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-gb", type=float, default=float(os.environ.get("HEAVY_MAX_GB", 6)))
    ap.add_argument("--no-lock", action="store_true")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd[:1] == ["--"] else a.cmd
    if not cmd:
        ap.error("missing command")

    lock = None
    if not a.no_lock:
        LOCK.parent.mkdir(parents=True, exist_ok=True)
        lock = open(LOCK, "w")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("[heavy] another heavy job is running; waiting...", file=sys.stderr, flush=True)
            fcntl.flock(lock, fcntl.LOCK_EX)

    limit = a.max_gb * 2**30
    proc = subprocess.Popen(cmd, start_new_session=True)
    peak, killed = 0, False
    while proc.poll() is None:
        used = sum(footprint(p) for p in tree(proc.pid))
        peak = max(peak, used)
        if used > limit:
            killed = True
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
            break
        time.sleep(0.5)
    gb = peak / 2**30
    if killed:
        print(f"[heavy] KILLED: memory {gb:.1f} GB > cap {a.max_gb:g} GB. "
              "Use fewer frames/points or lower resolution; do not just raise the cap.",
              file=sys.stderr, flush=True)
        sys.exit(137)
    print(f"[heavy] done, peak memory {gb:.1f} GB (cap {a.max_gb:g} GB)", file=sys.stderr, flush=True)
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()
