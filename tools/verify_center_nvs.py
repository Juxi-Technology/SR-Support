"""Verify that the servo zero survives a chip reset.

Trims the shoulder center by 10 us over serial, hard-resets the chip through
esptool (esptool -p ... --after hard-reset), then reads the center back. A
pass means the NVS load at boot reproduces the calibrated zero. The trim is
undone and the stored zero cleared at the end, returning the unit to the
profile defaults.

    python tools/verify_center_nvs.py --port COM233
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import serial

sys.path.insert(0, str(Path(__file__).resolve().parent))
from port_util import default_port

CENTER_RE = re.compile(r"centers: shoulder (\d+) us, elbow (\d+) us")
SHOULDER_RE = re.compile(r"shoulder center = (\d+) us")
RESET_RE = re.compile(r"centers reset to profile defaults")


def open_port(port: str, retries: int = 20) -> serial.Serial:
    last = None
    for _ in range(retries):
        try:
            ser = serial.Serial(port, 115200, timeout=0.2)
            ser.dtr = False
            ser.rts = False
            time.sleep(2.0)
            ser.reset_input_buffer()
            return ser
        except serial.SerialException as exc:
            last = exc
            time.sleep(0.5)
    raise SystemExit(f"cannot open {port}: {last}")


def send_and_wait(ser: serial.Serial, cmd: str, pattern: re.Pattern, timeout: float = 3.0):
    ser.write(cmd.encode())
    lines: list[str] = []
    deadline = time.time() + timeout
    while time.time() < deadline:
        line = ser.readline().decode("ascii", "replace").strip()
        if not line:
            continue
        lines.append(line)
        match = pattern.search(line)
        if match:
            return match, lines
    return None, lines


def read_centers(ser: serial.Serial, attempts: int = 6) -> tuple[int, int]:
    # A command sent while setup() still runs is dropped; the app prints its
    # boot banner first, so retry the query instead of assuming one round trip.
    lines: list[str] = []
    for _ in range(attempts):
        match, lines = send_and_wait(ser, "k", CENTER_RE, timeout=2.0)
        if match:
            return int(match.group(1)), int(match.group(2))
    raise SystemExit("no 'centers:' reply, last lines:\n" + "\n".join(lines[-5:]))


def hard_reset(esptool: str, port: str) -> None:
    cmd = [esptool, "-p", port, "--after", "hard-reset", "flash-id"]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default=default_port())
    ap.add_argument("--esptool", default=None)
    args = ap.parse_args()
    if not args.port:
        raise SystemExit("no serial port found; pass --port")

    esptool = args.esptool or shutil.which("esptool") or str(
        Path.home() / ".platformio" / "packages" / "tool-esptool" / "esptool.exe")

    ser = open_port(args.port)
    base_sh, base_el = read_centers(ser)
    print(f"baseline: shoulder {base_sh} us, elbow {base_el} us")

    match, lines = send_and_wait(ser, "p", SHOULDER_RE)
    if not match or int(match.group(1)) != base_sh - 10:
        raise SystemExit("trim reply unexpected:\n" + "\n".join(lines[-5:]))
    print(f"trim: shoulder -> {match.group(1)} us (saved)")

    trimmed = read_centers(ser)
    if trimmed != (base_sh - 10, base_el):
        raise SystemExit(f"trim not live: {trimmed}")
    ser.close()

    print("hard reset via esptool ...")
    hard_reset(esptool, args.port)
    time.sleep(2.5)

    ser = open_port(args.port)
    after = read_centers(ser)
    print(f"after reset: shoulder {after[0]} us, elbow {after[1]} us")
    if after != (base_sh - 10, base_el):
        ser.close()
        raise SystemExit(f"FAIL: zero did not persist, expected "
                         f"{(base_sh - 10, base_el)}")

    send_and_wait(ser, "o", SHOULDER_RE)
    restored = read_centers(ser)
    if restored != (base_sh, base_el):
        ser.close()
        raise SystemExit(f"FAIL: trim undo mismatch {restored}")
    send_and_wait(ser, "q", RESET_RE)
    cleared = read_centers(ser)
    print(f"restored {restored}, NVS cleared -> {cleared}")
    ser.close()

    print("PASS: calibrated zero survives a reset")
    return 0


if __name__ == "__main__":
    sys.exit(main())
