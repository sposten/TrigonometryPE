"""Generate every SVG figure for The "Pro Enough" Guide to Trigonometry.

Run from the repo root:
    uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK, GREY = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#94a3b8"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.size": 11,
    "font.family": "DejaVu Sans",
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.bbox": "tight",
})


def save(fig, name):
    path = OUT / f"{name}.svg"
    fig.savefig(path)
    plt.close(fig)
    # Let the browser pick a clean sans-serif font when rendering the guide
    svg = path.read_text().replace("font-family: 'DejaVu Sans'", "font-family: Helvetica, Arial, 'DejaVu Sans', sans-serif")
    path.write_text(svg)
    print("wrote", name)


def clean(ax, equal=True):
    if equal:
        ax.set_aspect("equal")
    ax.axis("off")


def arrow(ax, p, q, color=INK, lw=1.8, ms=14):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms))


# 1. What a radian is -------------------------------------------------------
def fig_radian():
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=1)
    ax.plot([0, 1], [0, 0], color=INK, lw=2)
    ax.plot([0, np.cos(1)], [0, np.sin(1)], color=INK, lw=2)
    arc = np.linspace(0, 1, 100)
    ax.plot(np.cos(arc), np.sin(arc), color=RED, lw=4)
    ax.plot(0.25 * np.cos(arc), 0.25 * np.sin(arc), color=BLUE, lw=1.5)
    ax.text(0.5, -0.12, "radius r", ha="center")
    ax.text(0.12, 0.42, "r", ha="center", rotation=57)
    ax.text(1.07, 0.5, "arc length = r", color=RED, ha="left")
    ax.text(0.3, 0.12, "1 rad", color=BLUE)
    ax.plot(0, 0, "o", color=INK)
    ax.text(-1.95, 0.75, "1 radian ≈ 57.3°", fontsize=12)
    ax.text(-1.95, 0.5, "π rad = 180°", fontsize=12)
    ax.text(-1.95, 0.25, "2π rad = full turn", fontsize=12)
    ax.set_xlim(-2, 1.9)
    ax.set_ylim(-1.15, 1.15)
    clean(ax)
    save(fig, "fig01_radian")


# 2. Right triangle labels --------------------------------------------------
def fig_right_triangle():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    A, B, C = np.array([0, 0]), np.array([4, 0]), np.array([4, 2.4])
    ax.plot(*zip(A, B, C, A), color=INK, lw=2)
    ax.plot([3.75, 3.75, 4], [0, 0.25, 0.25], color=INK, lw=1)
    arc = np.linspace(0, np.arctan2(2.4, 4), 50)
    ax.plot(0.8 * np.cos(arc), 0.8 * np.sin(arc), color=BLUE, lw=1.5)
    ax.text(0.95, 0.15, "θ", color=BLUE, fontsize=14)
    ax.text(2, -0.35, "adjacent (next to θ)", ha="center", color=GREEN)
    ax.text(4.15, 1.2, "opposite\n(across from θ)", va="center", color=RED)
    ax.text(1.75, 1.45, "hypotenuse\n(longest, across\nfrom the right angle)", ha="center", rotation=31)
    ax.set_xlim(-0.3, 6.2)
    ax.set_ylim(-0.6, 2.7)
    clean(ax)
    save(fig, "fig02_right_triangle")


# 3. Unit circle --------------------------------------------------------------
def fig_unit_circle():
    fig, ax = plt.subplots(figsize=(6.5, 5.2))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.5)
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    for deg in [30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330, 0]:
        r = np.radians(deg)
        ax.plot(np.cos(r), np.sin(r), "o", color=INK, ms=3)
        ax.text(1.13 * np.cos(r), 1.13 * np.sin(r), f"{deg}°", ha="center", va="center", fontsize=9)
    th = np.radians(150)
    P = (np.cos(th), np.sin(th))
    ax.plot([0, P[0]], [0, P[1]], color=BLUE, lw=2)
    ax.plot([P[0], P[0]], [0, P[1]], color=RED, lw=2.5)
    ax.plot([0, P[0]], [0, 0], color=GREEN, lw=2.5)
    ax.plot(*P, "o", color=BLUE, ms=7)
    ax.text(-1.3, 0.27, "(cos 150°, sin 150°)\n= (−0.866, 0.5)", ha="right", va="center", color=BLUE, fontsize=10)
    ax.text(P[0] - 0.05, 0.22, "sin", color=RED, ha="right")
    ax.text(-0.45, -0.13, "cos", color=GREEN, ha="center")
    arc = np.linspace(0, th, 60)
    ax.plot(0.2 * np.cos(arc), 0.2 * np.sin(arc), color=BLUE, lw=1)
    for x, y, s in [(0.45, 0.4, "I: sin+ cos+"), (-0.42, -0.45, "III: sin− cos−"),
                    (0.45, -0.45, "IV: sin− cos+"), (-0.42, 0.6, "II: sin+ cos−")]:
        ax.text(x, y, s, ha="center", fontsize=9, color=INK, alpha=0.8)
    ax.set_xlim(-2.4, 1.4)
    ax.set_ylim(-1.3, 1.3)
    clean(ax)
    save(fig, "fig03_unit_circle")


# 4. Graphs of sin, cos, tan --------------------------------------------------
def fig_graphs():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3.0))
    x = np.linspace(-2 * np.pi, 2 * np.pi, 800)
    a1.plot(x, np.sin(x), color=BLUE, lw=2, label="sin x")
    a1.plot(x, np.cos(x), color=RED, lw=2, ls="--", label="cos x")
    a1.axhline(0, color=GREY, lw=0.8)
    a1.set_xticks(np.arange(-2, 2.01, 1) * np.pi, ["−2π", "−π", "0", "π", "2π"])
    a1.set_ylim(-1.4, 1.6)
    a1.legend(loc="upper right", frameon=False, ncol=2, fontsize=10)
    for k in range(-2, 2):
        xs = np.linspace(k * np.pi - np.pi / 2 + 0.03, k * np.pi + np.pi / 2 - 0.03, 300)
        a2.plot(xs, np.tan(xs), color=GREEN, lw=2)
    for k in range(-3, 4, 2):
        a2.axvline(k * np.pi / 2, color=GREY, ls=":", lw=1)
    a2.axhline(0, color=GREY, lw=0.8)
    a2.set_ylim(-4, 4)
    a2.set_xlim(-2 * np.pi, 2 * np.pi)
    a2.set_xticks(np.arange(-2, 2.01, 1) * np.pi, ["−2π", "−π", "0", "π", "2π"])
    a2.text(0.3, 3.2, "tan x", color=GREEN)
    for a in (a1, a2):
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "fig04_sin_cos_tan")


# 5. Amplitude, period, phase -------------------------------------------------
def fig_transform():
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    x = np.linspace(-0.5, 2 * np.pi + 0.3, 800)
    ax.plot(x, np.sin(x), color=GREY, lw=1.5, label="sin x")
    y = 2 * np.sin(2 * (x - np.pi / 4)) + 1
    ax.plot(x, y, color=BLUE, lw=2.2, label="2 sin(2(x − π/4)) + 1")
    ax.axhline(1, color=RED, ls="--", lw=1)
    ax.text(6.45, 1.08, "midline y = 1", color=RED, ha="right", fontsize=10)
    ax.annotate("", xy=(np.pi / 2, 3), xytext=(np.pi / 2, 1),
                arrowprops=dict(arrowstyle="<->", color=GREEN))
    ax.text(np.pi / 2 + 0.08, 2.0, "amplitude 2", color=GREEN, fontsize=10)
    ax.annotate("", xy=(np.pi / 4, -1.6), xytext=(np.pi / 4 + np.pi, -1.6),
                arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text(np.pi / 4 + np.pi / 2, -2.05, "period π", ha="center", fontsize=10)
    ax.plot([np.pi / 4], [1], "o", color=BLUE)
    ax.text(np.pi / 4, 1.3, "starts at π/4\n(phase shift)", ha="center", fontsize=9, color=BLUE)
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ["0", "π/2", "π", "3π/2", "2π"])
    ax.set_ylim(-2.3, 3.6)
    ax.legend(loc="upper right", frameon=False, fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig05_transform")


# 6. atan vs atan2 --------------------------------------------------------------
def fig_atan2():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    pts = [(3, 2, BLUE), (-3, -2, RED)]
    for x, y, c in pts:
        arrow(ax, (0, 0), (x, y), color=c)
        a2 = np.degrees(np.arctan2(y, x))
        a1 = np.degrees(np.arctan(y / x))
        ax.text(x + (0.15 if x > 0 else -0.15), y, f"({x}, {y})\natan(y/x) = {a1:.1f}°\natan2(y, x) = {a2:.1f}°",
                ha="left" if x > 0 else "right", va="center", color=c, fontsize=10)
    ax.text(0, 3.3, "Same ratio y/x = 2/3, opposite directions", ha="center", fontsize=10)
    ax.set_xlim(-7.5, 7.5)
    ax.set_ylim(-2.8, 3.6)
    clean(ax)
    save(fig, "fig06_atan2")


# 7. General triangle --------------------------------------------------------
def fig_general_triangle():
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    A, B, C = np.array([0, 0]), np.array([5, 0]), np.array([1.6, 2.6])
    ax.plot(*zip(A, B, C, A), color=INK, lw=2)
    ax.plot([C[0], C[0]], [0, C[1]], color=GREY, ls="--")
    ax.text(C[0] + 0.08, 1.0, "h", color=GREY)
    for P, s, off in [(A, "A", (-0.25, -0.15)), (B, "B", (0.1, -0.15)), (C, "C", (0, 0.15))]:
        ax.text(P[0] + off[0], P[1] + off[1], s, fontsize=14, color=BLUE)
    ax.text(2.5, -0.35, "c", fontsize=13, color=RED, ha="center")
    ax.text(0.6, 1.4, "b", fontsize=13, color=RED)
    ax.text(3.45, 1.45, "a", fontsize=13, color=RED)
    ax.text(5.6, 1.9, "side a is opposite angle A,\nside b opposite B,\nside c opposite C", fontsize=10)
    ax.set_xlim(-0.5, 9)
    ax.set_ylim(-0.6, 3)
    clean(ax)
    save(fig, "fig07_general_triangle")


# 8. SSA ambiguous case ---------------------------------------------------------
def fig_ssa():
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    A = np.array([0, 0])
    Aang = np.radians(30)
    b, a = 8, 5
    C = b * np.array([np.cos(Aang), np.sin(Aang)])
    # B lies on the x-axis at distance a from C
    dx = np.sqrt(a**2 - C[1] ** 2)
    B1, B2 = np.array([C[0] - dx, 0]), np.array([C[0] + dx, 0])
    ax.plot([0, 12], [0, 0], color=GREY, lw=1)
    ax.plot(*zip(A, C), color=INK, lw=2)
    ax.plot(*zip(C, B1), color=BLUE, lw=2)
    ax.plot(*zip(C, B2), color=RED, lw=2)
    t = np.linspace(-np.pi, 0, 100)
    ax.plot(C[0] + a * np.cos(t), C[1] + a * np.sin(t), color=GREY, ls=":", lw=1)
    ax.text(-0.4, -0.4, "A", fontsize=13)
    ax.text(C[0], C[1] + 0.2, "C", fontsize=13, ha="center")
    ax.text(B1[0], -0.55, "B₁", fontsize=13, color=BLUE, ha="center")
    ax.text(B2[0], -0.55, "B₂", fontsize=13, color=RED, ha="center")
    ax.text(3.0, 2.3, "b = 8", rotation=27)
    ax.text(1.0, 0.15, "30°")
    ax.text(5.0, 1.4, "a = 5", color=BLUE)
    ax.text(9.0, 1.4, "a = 5", color=RED)
    ax.set_xlim(-0.8, 12.5)
    ax.set_ylim(-0.9, 4.5)
    clean(ax)
    save(fig, "fig08_ssa")


# 9. 2D rotation -------------------------------------------------------------------
def fig_rotation():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.5, 3.4))
    v = np.array([3, 1])
    th = np.radians(40)
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    w = R @ v
    a1.axhline(0, color=GREY, lw=0.8)
    a1.axvline(0, color=GREY, lw=0.8)
    arrow(a1, (0, 0), v, BLUE)
    arrow(a1, (0, 0), w, RED)
    t = np.linspace(np.arctan2(1, 3), np.arctan2(w[1], w[0]), 50)
    a1.plot(1.2 * np.cos(t), 1.2 * np.sin(t), color=INK, lw=1)
    a1.text(1.3, 0.85, "40°", fontsize=10)
    a1.text(v[0] + 0.1, v[1] - 0.1, "v = (3, 1)", color=BLUE)
    a1.text(w[0] - 0.2, w[1] + 0.15, f"Rv = ({w[0]:.2f}, {w[1]:.2f})", color=RED, ha="center")
    a1.set_xlim(-0.5, 4.5)
    a1.set_ylim(-0.5, 3.4)
    clean(a1)
    # a sprite (arrow-shaped ship) rotated about its center
    ship = np.array([[1, 0], [-0.6, 0.5], [-0.3, 0], [-0.6, -0.5], [1, 0]]).T
    for ang, c in [(0, BLUE), (60, RED), (150, GREEN)]:
        r = np.radians(ang)
        Rm = np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]])
        s = Rm @ ship
        a2.fill(s[0], s[1], color=c, alpha=0.35)
        a2.plot(s[0], s[1], color=c, lw=1.5)
        a2.text(1.3 * np.cos(r), 1.3 * np.sin(r), f"{ang}°", color=c, ha="center", va="center")
    a2.plot(0, 0, "o", color=INK, ms=3)
    a2.set_xlim(-1.6, 1.6)
    a2.set_ylim(-1.0, 1.6)
    clean(a2)
    save(fig, "fig09_rotation")


# 10. Polar coordinates ---------------------------------------------------------
def fig_polar():
    fig = plt.figure(figsize=(7.0, 3.3))
    a1 = fig.add_subplot(1, 2, 1)
    a1.axhline(0, color=GREY, lw=0.8)
    a1.axvline(0, color=GREY, lw=0.8)
    r, th = 2.0, np.radians(60)
    P = (r * np.cos(th), r * np.sin(th))
    arrow(a1, (0, 0), P, BLUE)
    a1.plot([P[0], P[0]], [0, P[1]], color=RED, ls="--")
    a1.plot([0, P[0]], [0, 0], color=GREEN, ls="--", lw=2)
    t = np.linspace(0, th, 40)
    a1.plot(0.5 * np.cos(t), 0.5 * np.sin(t), color=INK)
    a1.text(0.55, 0.2, "θ")
    a1.text(0.35, 1.05, "r", color=BLUE, fontsize=13)
    a1.text(P[0] + 0.1, 0.8, "y = r sin θ", color=RED, fontsize=10)
    a1.text(0.5, -0.3, "x = r cos θ", color=GREEN, fontsize=10, ha="center")
    a1.set_xlim(-0.4, 2.6)
    a1.set_ylim(-0.5, 2.1)
    clean(a1)
    a2 = fig.add_subplot(1, 2, 2, projection="polar")
    tt = np.linspace(0, 2 * np.pi, 1000)
    a2.plot(tt, np.abs(np.cos(3 * tt)), color=BLUE, lw=2)
    a2.plot(tt, 1 + 0 * tt, color=GREY, lw=0.5)
    a2.set_yticklabels([])
    a2.set_rticks([0.5, 1])
    a2.text(np.radians(200), 1.45, "r = |cos 3θ|", color=BLUE, fontsize=10)
    fig.tight_layout()
    save(fig, "fig10_polar")


# 11. Complex plane and Euler ---------------------------------------------------
def fig_complex():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=1)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    th = np.radians(35)
    z = np.exp(1j * th)
    arrow(ax, (0, 0), (z.real, z.imag), BLUE)
    iz = 1j * z
    arrow(ax, (0, 0), (iz.real, iz.imag), RED)
    ax.text(z.real + 0.05, z.imag + 0.05, "e^(iθ) = cos θ + i sin θ", color=BLUE, fontsize=10)
    ax.text(iz.real - 0.08, iz.imag + 0.1, "i·e^(iθ)  (turned 90°)", color=RED, fontsize=10, ha="right")
    ax.text(1.05, -0.12, "1", fontsize=10)
    ax.text(-1.2, -0.12, "−1", fontsize=10)
    ax.text(0.05, 1.05, "i", fontsize=10)
    ax.text(1.45, 0.05, "real", fontsize=10)
    ax.text(0.05, 1.3, "imaginary", fontsize=10)
    a = np.linspace(0, th, 30)
    ax.plot(0.3 * np.cos(a), 0.3 * np.sin(a), color=INK)
    ax.text(0.33, 0.07, "θ")
    ax.set_xlim(-2.0, 2.5)
    ax.set_ylim(-1.15, 1.45)
    clean(ax)
    save(fig, "fig11_complex")


# 12. Adding sinusoids (phasors) ------------------------------------------------
def fig_phasor():
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    x = np.linspace(0, 4 * np.pi, 800)
    y1 = 3 * np.cos(x)
    y2 = 4 * np.sin(x)
    ax.plot(x, y1, color=BLUE, lw=1.5, label="3 cos t")
    ax.plot(x, y2, color=GREEN, lw=1.5, label="4 sin t")
    ax.plot(x, y1 + y2, color=RED, lw=2.5, label="sum = 5 cos(t − 53.13°)")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi], ["0", "π", "2π", "3π", "4π"])
    ax.set_ylim(-5.5, 7.5)
    ax.legend(loc="upper center", ncol=3, frameon=False, fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig12_phasor")


# 13. Beats ------------------------------------------------------------------------
def fig_beats():
    fig, ax = plt.subplots(figsize=(6.5, 2.9))
    t = np.linspace(0, 0.5, 20000)
    y = np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 444 * t)
    env = 2 * np.abs(np.cos(2 * np.pi * 2 * t))
    ax.plot(t, y, color=BLUE, lw=0.4)
    ax.plot(t, env, color=RED, lw=2)
    ax.plot(t, -env, color=RED, lw=2)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("amplitude")
    ax.text(0.5, 2.25, "envelope 2|cos(2π·2t)|: loud 4 times per second", color=RED, ha="right", fontsize=10)
    ax.set_ylim(-2.4, 2.7)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig13_beats")


# 14. Fourier partial sums of a square wave ---------------------------------------
def fig_fourier():
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    x = np.linspace(0, 2 * np.pi, 2000)
    sq = np.sign(np.sin(x))
    ax.plot(x, sq, color=GREY, lw=1.5, label="square wave")
    for n, c in [(1, BLUE), (3, GREEN), (25, RED)]:
        s = sum(4 / (np.pi * k) * np.sin(k * x) for k in range(1, 2 * n, 2))
        ax.plot(x, s, color=c, lw=1.6, label=f"{n} term{'s' if n > 1 else ''}")
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ["0", "π/2", "π", "3π/2", "2π"])
    ax.set_ylim(-1.5, 1.9)
    ax.legend(loc="upper right", ncol=4, frameon=False, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig14_fourier")


# 15. Survey: tree height and triangulation -------------------------------------
def fig_survey():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.2))
    # tree
    a1.plot([-0.5, 12.5], [0, 0], color=INK, lw=1.5)
    a1.plot([0, 0], [0, 1.5], color=INK, lw=3)  # person
    a1.plot(0, 1.62, "o", color=INK, ms=7)
    a1.plot([11, 11], [0, 7.5], color="#78350f", lw=5)
    a1.plot(11, 8.3, "o", color=GREEN, ms=36, alpha=0.6)
    a1.plot([0, 11], [1.5, 1.5], color=GREY, ls="--")
    a1.plot([0, 11], [1.5, 9.3], color=RED, lw=1.5)
    t = np.linspace(0, np.arctan2(7.8, 11), 30)
    a1.plot(2.2 * np.cos(t), 1.5 + 2.2 * np.sin(t), color=BLUE)
    a1.text(2.4, 1.9, "θ", color=BLUE, fontsize=13)
    a1.text(5.5, 0.6, "d (paced or taped)", ha="center", fontsize=10)
    a1.text(-0.4, 0.7, "eye\nheight", ha="right", fontsize=9)
    a1.text(11.6, 4.5, "H = eye\n+ d·tan θ", fontsize=10)
    a1.set_xlim(-2.5, 15.5)
    a1.set_ylim(-0.4, 10.5)
    clean(a1)
    # triangulation
    A, B = np.array([0, 0]), np.array([6, 0])
    L = np.array([2.2, 4.6])
    a2.plot(*zip(A, B), color=INK, lw=2.5)
    a2.plot(*zip(A, L), color=BLUE, lw=1.5)
    a2.plot(*zip(B, L), color=BLUE, lw=1.5)
    a2.plot(*L, "^", color=RED, ms=12)
    a2.text(L[0], L[1] + 0.35, "landmark", ha="center", color=RED)
    a2.text(3, -0.55, "baseline AB (measured)", ha="center", fontsize=10)
    a2.text(-0.35, -0.3, "A")
    a2.text(6.1, -0.3, "B")
    ta = np.linspace(0, np.arctan2(L[1], L[0]), 30)
    a2.plot(0.9 * np.cos(ta), 0.9 * np.sin(ta), color=GREEN)
    a2.text(1.0, 0.25, "α", color=GREEN, fontsize=13)
    tb = np.linspace(np.pi - np.arctan2(L[1], B[0] - L[0]), np.pi, 30)
    a2.plot(B[0] + 0.9 * np.cos(tb), 0.9 * np.sin(tb), color=GREEN)
    a2.text(4.7, 0.25, "β", color=GREEN, fontsize=13)
    a2.set_xlim(-1, 7)
    a2.set_ylim(-1, 5.6)
    clean(a2)
    save(fig, "fig15_survey")


# 16. Great-circle route ---------------------------------------------------------
def fig_great_circle():
    def slerp_route(lat1, lon1, lat2, lon2, n=200):
        p1, l1, p2, l2 = map(np.radians, (lat1, lon1, lat2, lon2))
        v1 = np.array([np.cos(p1) * np.cos(l1), np.cos(p1) * np.sin(l1), np.sin(p1)])
        v2 = np.array([np.cos(p2) * np.cos(l2), np.cos(p2) * np.sin(l2), np.sin(p2)])
        om = np.arccos(np.clip(v1 @ v2, -1, 1))
        f = np.linspace(0, 1, n)
        pts = (np.sin((1 - f) * om)[:, None] * v1 + np.sin(f * om)[:, None] * v2) / np.sin(om)
        lat = np.degrees(np.arcsin(pts[:, 2]))
        lon = np.degrees(np.arctan2(pts[:, 1], pts[:, 0]))
        return lat, lon

    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    jfk = (40.6413, -73.7781)
    lhr = (51.4700, -0.4543)
    lat, lon = slerp_route(*jfk, *lhr)
    ax.plot(lon, lat, color=RED, lw=2.5, label="great circle (shortest)")
    ax.plot([jfk[1], lhr[1]], [jfk[0], lhr[0]], color=BLUE, ls="--", lw=2,
            label="straight line on this map")
    ax.plot(jfk[1], jfk[0], "o", color=INK)
    ax.plot(lhr[1], lhr[0], "o", color=INK)
    ax.text(jfk[1] - 1, jfk[0] - 3, "New York (JFK)", ha="left", fontsize=10)
    ax.text(lhr[1], lhr[0] - 3, "London (LHR)", ha="right", fontsize=10)
    ax.set_xlabel("longitude (°)")
    ax.set_ylabel("latitude (°)")
    ax.set_xlim(-80, 5)
    ax.set_ylim(33, 66)
    ax.set_aspect("equal")
    ax.grid(color=GREY, lw=0.4, alpha=0.6)
    ax.legend(loc="upper left", frameon=True, fontsize=9)
    save(fig, "fig16_great_circle")


# 17. Two-link robot arm -----------------------------------------------------
def fig_robot_arm():
    L1, L2 = 1.0, 0.8
    x, y = 1.2, 0.6
    c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    for sign, col, name in [(1, BLUE, "elbow down"), (-1, RED, "elbow up")]:
        t2 = sign * np.arccos(c2)
        t1 = np.arctan2(y, x) - np.arctan2(L2 * np.sin(t2), L1 + L2 * np.cos(t2))
        E = (L1 * np.cos(t1), L1 * np.sin(t1))
        ax.plot([0, E[0], x], [0, E[1], y], "-o", color=col, lw=3, ms=7, label=name)
    ax.plot(x, y, "*", color=GREEN, ms=18)
    ax.text(x + 0.07, y, "target (1.2, 0.6)", va="center", color=GREEN)
    ax.plot(0, 0, "s", color=INK, ms=12)
    ax.text(0, -0.17, "shoulder", ha="center", fontsize=10)
    t = np.linspace(0, np.pi / 2, 100)
    ax.plot(1.8 * np.cos(t), 1.8 * np.sin(t), color=GREY, ls=":", lw=1)
    ax.plot(0.2 * np.cos(t), 0.2 * np.sin(t), color=GREY, ls=":", lw=1)
    ax.text(1.3, 1.35, "reach limit L₁ + L₂", color=GREY, fontsize=9)
    ax.legend(loc="upper left", frameon=False)
    ax.set_xlim(-0.3, 2.2)
    ax.set_ylim(-0.3, 1.9)
    clean(ax)
    save(fig, "fig17_robot_arm")


if __name__ == "__main__":
    fig_radian()
    fig_right_triangle()
    fig_unit_circle()
    fig_graphs()
    fig_transform()
    fig_atan2()
    fig_general_triangle()
    fig_ssa()
    fig_rotation()
    fig_polar()
    fig_complex()
    fig_phasor()
    fig_beats()
    fig_fourier()
    fig_survey()
    fig_great_circle()
    fig_robot_arm()
