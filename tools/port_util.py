"""Shared serial-port selection for the hw_* tools.

All tools accept --port; when it is omitted the port is auto-detected:
the first USB serial adapter wins (a port that reports a VID), otherwise
the first COM port. This keeps the tools working when the board shows up
under a new name (DevKitC USB-UART adapter, SuperMini native USB, ...).

When several adapters are plugged in, pass --port COMxx explicitly.
"""
from __future__ import annotations

from serial.tools import list_ports


def default_port() -> str | None:
    ports = list(list_ports.comports())
    if not ports:
        return None
    usb = [p for p in ports if p.vid is not None]
    return (usb or ports)[0].device
