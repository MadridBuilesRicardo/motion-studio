#!/usr/bin/env python3
"""Run a heavy command (tracker, render, ML model) without freezing the computer.

- One heavy job at a time across ALL sessions and subagents: the others wait in line.
- Memory cap on the whole process tree. Over the cap, the job is killed cleanly.
  macOS: phys_footprint (includes GPU/MPS memory, which plain RSS does not show).
  Windows/Linux: RSS of the tree via psutil (`pip install psutil`); without psutil it
  still queues jobs but cannot enforce the cap (it says so).

Usage: python3 heavy.py [--max-gb 6] [--no-lock] -- <command...>
Env:   HEAVY_MAX_GB overrides the default cap.
Exit:  the command's own code; 137 if killed for memory.
"""
import argparse
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

LOCK = Path.home() / ".cache" / "motion-studio" / "heavy.lock"
IS_MAC = sys.platform == "darwin"
IS_WIN = os.name == "nt"

try:
    import psutil  # optional off macOS
except ImportError:
    psutil = None

if IS_MAC:
    import ctypes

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

    def tree_memory(root):
        return sum(footprint(p) for p in tree(root))

elif psutil is not None:

    def tree_memory(root):
        try:
            procs = [psutil.Process(root)]
            procs += procs[0].children(recursive=True)
        except psutil.NoSuchProcess:
            return 0
        total = 0
        for p in procs:
            try:
                total += p.memory_info().rss
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return total

else:
    tree_memory = None


def acquire(lock):
    """Exclusive lock shared by every session; blocks until the previous heavy job ends."""
    if IS_WIN:
        import msvcrt

        warned = False
        while True:
            try:
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
                return
            except OSError:
                if not warned:
                    print("[heavy] another heavy job is running; waiting...", file=sys.stderr, flush=True)
                    warned = True
                time.sleep(1)
    import fcntl

    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("[heavy] another heavy job is running; waiting...", file=sys.stderr, flush=True)
        fcntl.flock(lock, fcntl.LOCK_EX)


def kill_tree(proc):
    if IS_WIN:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
    else:
        os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()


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
        lock = open(LOCK, "a+")
        acquire(lock)

    if tree_memory is None:
        print("[heavy] warning: install psutil (pip install psutil) to enforce the memory cap; "
              "running queued but without the cap.", file=sys.stderr, flush=True)

    limit = a.max_gb * 2**30
    if IS_WIN:
        proc = subprocess.Popen(cmd, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    else:
        proc = subprocess.Popen(cmd, start_new_session=True)
    peak, killed = 0, False
    while proc.poll() is None:
        if tree_memory is not None:
            used = tree_memory(proc.pid)
            peak = max(peak, used)
            if used > limit:
                killed = True
                kill_tree(proc)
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
