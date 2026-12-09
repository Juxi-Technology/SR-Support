"""Interactive arm zeroing / travel tool (live robot, arrow keys).

The operator drives the arm with the arrow keys and watches it; the
console keeps a small in-place English display (two help lines, then
the SmallArm/BigArm values) that updates without scrolling. Run it in a
terminal with the servo battery and the USB cable both connected:

    python tools/hw_shoulder_range.py

Arrow keys:
    up / down       BigArm (shoulder)  +-0.05 rad   (Shift: +-0.20)
    left / right    SmallArm (elbow)   -+0.05 rad   (Shift: +-0.20)

Single keys:
    z               firmware zero: the CURRENT pose becomes q = 0
                    (both joints; saved to NVS, prints the new centers)
    k               print the firmware PWM centers
    n               neutral (0, 0)
    m               mark the current pose in the session log
    q               quit (goes to neutral first)

On terminals without raw-key support the tool falls back to typed
commands (numbers, e 0.1, z, k, n, m, q).

Everything lands in logs/shoulder_range_session.txt. There is no servo
position feedback: `z` makes the current pose q = 0 for both joints and
stores the PWM centers in NVS, so the zero survives a power cycle (the
robot's own `q` command, not this tool's, clears it). Moving the zero
also moves every get-up pose, so shift the waypoints by the same offset
when the change is more than a small trim.
Manual-mode software limits mirror the new firmware (Q_HALF_RANGE,
+-1.45 rad for both joints).
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from datetime import datetime

import serial

from port_util import default_port

try:
    import msvcrt                     # Windows raw console keys
    HAVE_ARROWS = True
except ImportError:
    HAVE_ARROWS = False

ap = argparse.ArgumentParser(description="interactive arm zeroing tool")
ap.add_argument("--port", default=None,
                help="serial port (default: auto-detect)")
ap.add_argument("--typed", action="store_true",
                help="typed commands instead of raw arrow keys "
                     "(for terminals where arrow keys do not register)")
args = ap.parse_args()
PORT = args.port or default_port()
if not PORT:
    sys.exit("no serial port found; connect the board or pass --port")
BAUD = 115200
Q_MIN, Q_MAX = -1.45, 1.45       # Q_HALF_RANGE (new firmware manual clamp)
STEP = 0.05
BIG = 0.20
MOVE_GAP = 0.07                  # s between accepted moves (key repeat)

ser = serial.Serial()
ser.port = PORT
ser.baudrate = BAUD
ser.timeout = 0.01
ser.dtr = False
ser.rts = False
ser.open()
time.sleep(0.3)

log = open("logs/shoulder_range_session.txt", "a", encoding="utf-8")
log.write(f"\n# session {datetime.now():%Y-%m-%d %H:%M:%S}\n")

buf = ""
replies: list[str] = []          # [robot] lines waiting to be printed


def pump(sec: float = 0.06) -> None:
    """Short non-blocking read; command replies are queued, not printed."""
    global buf
    t0 = time.time()
    while time.time() - t0 < sec:
        d = ser.read(4096)
        if not d:
            continue
        buf += d.decode("utf-8", "replace")
        while "\n" in buf:
            ln, buf = buf.split("\n", 1)
            ln = ln.strip()
            if not ln:
                continue
            log.write(ln + "\n")
            if ("zero set" in ln) or ("centers:" in ln):
                replies.append(ln)   # only zero/center confirmations


def send(cmd: str) -> None:
    ser.write((cmd + "\n").encode())
    log.write(f">>> {cmd}\n")


q1 = 0.0                         # shoulder
q2 = 0.0                         # elbow
marks: list[tuple[float, float]] = []

HELP1 = "Up/Dn=BigArm  L/R=SmallArm  Sh:fast"
HELP2 = "z=SetCenter  k=Read  n=Home  q=Quit"
BLOCK = 4                        # 2 help lines + elbow + shoulder
drawn = False


def render() -> None:
    """Redraw the block in place (no scrolling)."""
    global drawn
    if drawn:
        sys.stdout.write("\x1b[4A")          # up over the block
    lines = (
        HELP1,
        HELP2,
        f"SmallArm: {q2:+.3f} rad ({q2 * 57.2958:+4.0f} deg)",
        f"BigArm:   {q1:+.3f} rad ({q1 * 57.2958:+4.0f} deg)",
    )
    for ln in lines:
        sys.stdout.write("\x1b[2K" + ln + "\n")
    sys.stdout.flush()
    drawn = True


def flush_replies() -> None:
    """Print queued firmware replies above the persistent block."""
    global drawn
    if not replies:
        return
    if drawn:
        sys.stdout.write("\x1b[4A\x1b[J")     # up over the block, clear below
    for ln in replies:
        print("  [robot]", ln)
    replies.clear()
    drawn = False
    render()


def goto(a: float | None = None, b: float | None = None) -> None:
    global q1, q2
    if a is not None:
        q1 = max(Q_MIN, min(Q_MAX, float(a)))
    if b is not None:
        q2 = float(b)
    send(f"m {q1:.3f} {q2:.3f}")
    pump(0.06)
    flush_replies()
    render()


def do_zero() -> None:
    send("z")
    pump(0.8)
    flush_replies()


def do_mark() -> None:
    marks.append((q1, q2))
    send(f"# MARK shoulder={q1:.3f} elbow={q2:.3f}")
    replies.append(f"marked shoulder {q1:+.3f}, elbow {q2:+.3f}")
    flush_replies()


send("m 0.000 0.000")
pump(0.5)
if os.name == "nt":
    os.system("")                # enable ANSI escapes in legacy consoles
print(f"connected to {PORT}.  batteries + USB ok; watch the arm and jog with the arrows.")
print("arrow keys doing nothing? rerun with --typed and use typed commands "
      "(+/- shoulder, e 0.1 elbow, a q1 q2, z, k, n, q)")
render()


def key_loop() -> None:
    last_move = 0.0
    while True:
        if not msvcrt.kbhit():
            pump(0.02)           # keep reading serial while idle
            time.sleep(0.01)
            continue
        ch = msvcrt.getch()
        if ch in (b"\x00", b"\xe0"):          # extended key: arrows etc.
            ext = msvcrt.getch()
            now = time.time()
            if now - last_move < MOVE_GAP:
                continue                       # swallow OS key repeat
            if ext in (b"H", b"Q"):            # up / Shift+up
                goto(q1 + (BIG if ext == b"Q" else STEP))
            elif ext in (b"P", b"R"):          # down / Shift+down
                goto(q1 - (BIG if ext == b"R" else STEP))
            elif ext in (b"K", b"S"):          # left / Shift+left
                goto(None, q2 - (BIG if ext == b"S" else STEP))
            elif ext in (b"M", b"T"):          # right / Shift+right
                goto(None, q2 + (BIG if ext == b"T" else STEP))
            last_move = time.time()
            continue
        c = ch.decode(errors="replace").lower()
        if c == "q":
            return
        if c == "z":
            do_zero()
        elif c == "k":
            send("k")
            pump(0.8)
            flush_replies()
        elif c == "n":
            goto(0.0, 0.0)
        elif c == "m":
            do_mark()


def line_loop() -> None:
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            return
        if not line:
            continue
        parts = line.replace(",", " ").split()
        cmd = parts[0].lower()
        try:
            if cmd in ("q", "quit", "exit"):
                return
            if cmd in ("n", "0"):
                goto(0.0, 0.0)
            elif cmd in ("+", "-"):
                goto(q1 + (STEP if cmd == "+" else -STEP))
            elif cmd in ("++", "--"):
                goto(q1 + (BIG if cmd == "++" else -BIG))
            elif cmd == "a" and len(parts) >= 3:
                goto(float(parts[1]), float(parts[2]))
            elif cmd == "e":
                if len(parts) >= 2:
                    goto(None, float(parts[1]))
                else:
                    print(f"  elbow {q2:+.3f} rad")
            elif cmd == "z":
                do_zero()
            elif cmd == "k":
                send("k")
                pump(0.8)
                flush_replies()
            elif cmd == "m":
                do_mark()
            else:
                goto(float(parts[0]),
                     float(parts[1]) if len(parts) > 1 else None)
        except ValueError:
            print("  ?  examples: 0.3   -1.2   0.3 -0.5   z   q")


try:
    if HAVE_ARROWS and not args.typed:
        key_loop()
    else:
        line_loop()
except KeyboardInterrupt:
    pass
if drawn:
    sys.stdout.write("\x1b[4A\x1b[J")
send("m 0.000 0.000")
pump(0.5)
flush_replies()
print("marked poses this session:")
for a, b in marks:
    print(f"  shoulder {a:+.3f} rad, elbow {b:+.3f} rad")
print("log: logs/shoulder_range_session.txt")
log.close()
ser.close()
