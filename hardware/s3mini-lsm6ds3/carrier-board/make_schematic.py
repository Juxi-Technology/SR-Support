# -*- coding: utf-8 -*-
"""Carrier board schematic: SuperMini + LSM6DS3 + 5 V power + 2x PTK servo.

Net-label style schematic (equal net names are the same net) rendered to
PNG + PDF. Run with the system python (matplotlib installed with schemdraw):

    python hardware/s3mini-lsm6ds3/carrier-board/make_schematic.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent
DATE = "2026-11-12"

FS_PIN = 8.0
FS_NET = 7.5
FS_TITLE = 10.5
LW = 1.1


def netflag(ax, x, y, text, ha="left"):
    ax.annotate(
        text, (x, y), xytext=(x + (0.12 if ha == "left" else -0.12), y),
        ha=ha, va="center", fontsize=FS_NET, color="#0b57d0",
        bbox=dict(boxstyle="round,pad=0.16", fc="#eaf1fb", ec="#9db8e8",
                  lw=0.7),
    )


def pin(ax, x, y, direction, name, net=None, nc=False):
    stub = 0.55
    if direction == "L":
        ax.plot([x - stub, x], [y, y], color="k", lw=LW)
        ax.text(x + 0.08, y, name, ha="left", va="center", fontsize=FS_PIN)
        if net:
            netflag(ax, x - stub, y, net, ha="right")
        elif nc:
            ax.text(x - stub - 0.08, y, "NC", ha="right", va="center",
                    fontsize=6.5, color="#888888")
    else:
        ax.plot([x, x + stub], [y, y], color="k", lw=LW)
        ax.text(x - 0.08, y, name, ha="right", va="center", fontsize=FS_PIN)
        if net:
            netflag(ax, x + stub, y, net, ha="left")
        elif nc:
            ax.text(x + stub + 0.08, y, "NC", ha="left", va="center",
                    fontsize=6.5, color="#888888")


def box(ax, x0, y0, w, h, title, sub=None):
    ax.add_patch(Rectangle((x0, y0), w, h, fill=True, fc="#fbfbf7",
                           ec="k", lw=1.4, zorder=1))
    if sub:
        ax.text(x0 + w / 2, y0 + h + 0.04, sub, ha="center", va="bottom",
                fontsize=6.8, color="#555555")
    ax.text(x0 + w / 2, y0 + h + 0.34, title, ha="center", va="bottom",
            fontsize=FS_TITLE, fontweight="bold")


def cap(ax, x, y_top, y_bot, name, polarized=False):
    """Vertical capacitor between two rails at x."""
    ym = (y_top + y_bot) / 2
    ax.plot([x, x], [y_top, ym + 0.12], color="k", lw=LW)
    ax.plot([x, x], [ym - 0.12, y_bot], color="k", lw=LW)
    ax.plot([x - 0.3, x + 0.3], [ym + 0.12, ym + 0.12], color="k", lw=2.2)
    ax.plot([x - 0.3, x + 0.3], [ym - 0.12, ym - 0.12], color="k", lw=2.2)
    if polarized:
        ax.text(x + 0.42, ym + 0.3, "+", ha="center", va="center", fontsize=9)
    ax.text(x, y_bot - 0.14, name, ha="center", va="top", fontsize=7,
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))


def main() -> None:
    fig, ax = plt.subplots(figsize=(17, 10.4))
    ax.set_xlim(0, 26)
    ax.set_ylim(0, 15)
    ax.set_aspect("equal")
    ax.axis("off")

    # ------------------------------------------------------------ U1 SuperMini
    ux, uy, uw, uh = 4.0, 5.0, 3.6, 7.4
    box(ax, ux, uy, uw, uh, "U1  ESP32-S3 SuperMini",
        "castellated pads, 4 MB, native USB-C")
    left = [("TX", "TP_TX", False), ("RX", "TP_RX", False),
            ("GP1", "TP_GP1", False), ("GP2", "LED", False), ("GP3", "TP_GP3", False),
            ("GP4", "SERVO1_PWM", False), ("GP5", "SERVO2_PWM", False),
            ("GP6", "SDA", False), ("GP7", "SCL", False)]
    right = [("5V", "5V", False), ("GND", "GND", False), ("3V3", "3V3", False),
             ("GP13", None, True), ("GP12", None, True), ("GP11", None, True),
             ("GP10", None, True), ("GP9", None, True), ("GP8", None, True)]
    for i, (nm, nt, nc) in enumerate(left):
        pin(ax, ux, uy + uh - 0.5 - i * 0.8, "L", nm, nt, nc)
    for i, (nm, nt, nc) in enumerate(right):
        pin(ax, ux + uw, uy + uh - 0.5 - i * 0.8, "R", nm, nt, nc)

    # ------------------------------------------------------------ U2 LSM6DS3
    mx, my, mw, mh = 12.6, 6.8, 3.5, 5.2
    box(ax, mx, my, mw, mh, "U2  LSM6DS3 module",
        "2x6 socket, WHO_AM_I 0x69, addr 0x6A")
    mleft = [("VIN", "3V3", False), ("GND", "GND", False), ("SDA", "SDA", False),
             ("SCL", "SCL", False), ("CS", "3V3", False), ("SA0", "GND", False)]
    mright = [("3V3", None, True), ("INT1", None, True), ("INT2", None, True),
              ("OCS", None, True), ("SCX", None, True), ("SDX", None, True)]
    for i, (nm, nt, nc) in enumerate(mleft):
        pin(ax, mx, my + mh - 0.5 - i * 0.8, "L", nm, nt, nc)
    for i, (nm, nt, nc) in enumerate(mright):
        pin(ax, mx + mw, my + mh - 0.5 - i * 0.8, "R", nm, nt, nc)

    # C3 at the IMU supply (below U2, clear of the pin flags)
    cap(ax, 11.4, 6.4, 5.4, "C3 100 nF")
    netflag(ax, 11.4, 6.45, "3V3", ha="left")
    netflag(ax, 11.4, 5.38, "GND", ha="left")

    # ------------------------------------------------------------ power entry
    jx, jy, jw, jh = 0.8, 0.8, 2.6, 2.4
    box(ax, jx, jy, jw, jh, "J1  SERVO POWER IN", "5 V / >=5 A")
    ax.plot([jx + jw, 3.9], [2.45, 2.45], color="k", lw=LW)
    ax.text(jx + jw + 0.08, 2.62, "+5V", ha="left", va="bottom", fontsize=FS_PIN)
    ax.plot([jx + jw, 3.9], [1.55, 1.55], color="k", lw=LW)
    ax.text(jx + jw + 0.08, 1.38, "GND", ha="left", va="top", fontsize=FS_PIN)

    # F1 PTC in series with the +5V input
    ax.add_patch(FancyBboxPatch((3.9, 2.2), 1.1, 0.5,
                                boxstyle="round,pad=0.04", fc="#f2f2f2",
                                ec="k", lw=LW))
    ax.text(4.45, 2.95, "F1  PTC 3 A", ha="center", fontsize=7)
    ax.plot([5.0, 5.9], [2.45, 2.45], color="k", lw=LW)
    ax.plot([5.9, 5.9], [2.45, 3.0], color="k", lw=LW)

    # 5 V / GND rails with C1 (bulk) and C2 (ceramic)
    ax.plot([5.9, 9.6], [3.0, 3.0], color="k", lw=LW)
    netflag(ax, 9.6, 3.0, "5V", ha="left")
    ax.plot([5.9, 9.6], [1.1, 1.1], color="k", lw=LW)
    netflag(ax, 9.6, 1.1, "GND", ha="left")
    ax.plot([3.9, 5.9], [1.55, 1.55], color="k", lw=LW)
    ax.plot([5.9, 5.9], [1.55, 1.1], color="k", lw=LW)
    cap(ax, 7.0, 3.0, 1.1, "C1 1000 uF / 10 V", polarized=True)
    cap(ax, 8.5, 3.0, 1.1, "C2 100 nF")

    # ------------------------------------------------------------ LED on GP2
    ly = 2.5
    netflag(ax, 10.6, ly + 0.25, "LED", ha="left")
    ax.plot([11.1, 11.5], [ly + 0.25, ly + 0.25], color="k", lw=LW)
    ax.add_patch(Rectangle((11.5, ly + 0.1), 0.8, 0.3, fc="#f2f2f2", ec="k",
                           lw=LW))
    ax.text(11.9, ly - 0.08, "R1 1 k", ha="center", va="top", fontsize=7)
    ax.plot([12.3, 12.7], [ly + 0.25, ly + 0.25], color="k", lw=LW)
    ax.add_patch(Polygon([[12.7, ly + 0.1], [12.7, ly + 0.4], [13.1, ly + 0.25]],
                         closed=True, fill=False, ec="k", lw=LW))
    ax.plot([13.1, 13.3], [ly + 0.1, ly + 0.4], color="k", lw=LW)
    ax.plot([13.3, 13.7], [ly + 0.25, ly + 0.25], color="k", lw=LW)
    ax.text(12.9, ly - 0.08, "D1 LED", ha="center", va="top", fontsize=7)
    netflag(ax, 13.7, ly + 0.25, "GND", ha="left")

    # ------------------------------------------------------------ servos
    for title, sig, y0 in (("J2  SERVO: SHOULDER", "SERVO1_PWM", 9.4),
                           ("J3  SERVO: ELBOW", "SERVO2_PWM", 5.9)):
        box(ax, 20.6, y0, 2.9, 2.3, title, "3-pin, SIG / V+ / GND")
        pin(ax, 23.5, y0 + 1.65, "R", "SIG", sig)
        pin(ax, 23.5, y0 + 1.15, "R", "V+", "SERVO_V+")
        pin(ax, 23.5, y0 + 0.65, "R", "GND", "GND")

    # ------------------------------------------- servo rail select (JP1/J4)
    ax.add_patch(FancyBboxPatch((16.6, 4.9), 2.6, 2.0,
                                boxstyle="round,pad=0.06", fc="#fbfbf7",
                                ec="k", lw=1.4))
    ax.text(17.9, 6.98, "J4  SERVO V+ ALT", ha="center", va="bottom",
            fontsize=8.5, fontweight="bold")
    ax.plot([19.2, 19.7], [6.05, 6.05], color="k", lw=LW)
    ax.text(19.12, 6.22, "+V", ha="right", va="bottom", fontsize=FS_PIN)
    netflag(ax, 19.7, 6.05, "SERVO_ALT", ha="left")
    ax.plot([19.2, 19.7], [5.35, 5.35], color="k", lw=LW)
    ax.text(19.12, 5.18, "GND", ha="right", va="top", fontsize=FS_PIN)
    netflag(ax, 19.7, 5.35, "GND", ha="left")

    # JP1: 3-pin selector, 1-2 = on-board 5 V (default), 2-3 = J4
    for k, yy in enumerate((10.4, 9.95, 9.5)):
        ax.add_patch(plt.Circle((18.8, yy), 0.07, fc="white", ec="k", lw=LW))
    ax.plot([18.8, 18.8], [10.47, 9.88], color="k", lw=3.0)  # default jumper 1-2
    ax.text(18.8, 10.77, "JP1", ha="center", va="bottom", fontsize=8.5,
            fontweight="bold")
    netflag(ax, 18.94, 10.4, "5V", ha="left")
    netflag(ax, 18.94, 9.95, "SERVO_V+", ha="left")
    netflag(ax, 18.94, 9.5, "SERVO_ALT", ha="left")

    # ------------------------------------------------------------ title + notes
    ax.text(0.8, 14.5,
            "SR-Support carrier board  -  ESP32-S3 SuperMini + LSM6DS3 "
            "+ 2x PTK7452MG", fontsize=13, fontweight="bold", ha="left")
    ax.text(0.8, 14.1,
            f"Rev A   {DATE}   sheet 1/1   net-label schematic: "
            "equal net names are electrically connected",
            fontsize=8, color="#555555", ha="left")

    notes = (
        "Notes\n"
        "1. U1: solder the SuperMini by its edge half-hole pads; keep the\n"
        "    USB-C opening accessible in the carrier.\n"
        "2. U2: 2x6 2.54 mm socket. Only VIN/GND/SDA/SCL/CS/SA0 are wired:\n"
        "    CS tied to 3V3, SA0 to GND (I2C mode, address 0x6A).\n"
        "3. Servo V+ comes from the JP1-selected rail only: 1-2 = on-board\n"
        "    5 V (default), 2-3 = external supply on J4 (e.g. 6 / 7.4 V\n"
        "    servos). Never feed servo voltage into the module 5V/3V3.\n"
        "4. Servo current path (J1 +5V -> JP1 -> J2/J3 V+ and the GND\n"
        "    return) >= 2 mm wide + copper pour; signal traces 0.2 mm.\n"
        "5. C1 close to J1; C2/C3 at the U1/U2 supply pins. Test pads:\n"
        "    TP_TX, TP_RX, TP_GND, TP_GP1, TP_GP3 (1.0 mm).\n"
        "6. TP_GP1 / TP_GP3: spare single-wire pads for future serial-bus\n"
        "    servos (half-duplex UART); unused pins left open otherwise.\n"
        "7. Mechanical: mounting holes per the base plate footprint;\n"
        "    keep the servo connectors on the arm side."
    )
    ax.text(14.3, 4.7, notes, fontsize=7.4, ha="left", va="top",
            family="DejaVu Sans")

    fig.tight_layout()
    fig.savefig(OUT / "schematic.png", dpi=200, bbox_inches="tight")
    fig.savefig(OUT / "schematic.pdf", bbox_inches="tight")
    print("saved", OUT / "schematic.png", "and", OUT / "schematic.pdf")


if __name__ == "__main__":
    main()
