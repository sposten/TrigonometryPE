# TrigonometryPE — The "Pro Enough" Guide to Trigonometry

A friendly, practical, zero-gatekeeping guide to trigonometry for students and young engineers: one picture (a point going around a circle), every tool built from it, and every idea checked in Python. Prerequisite: algebra only.

## Files in This Repository

- **[`pro-enough-trigonometry-guide.md`](pro-enough-trigonometry-guide.md)** — Full Markdown source (math, figures, Mermaid diagrams, code and exercises).
- **[`pro-enough-trigonometry-guide.html`](pro-enough-trigonometry-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-trigonometry-guide.pdf`](pro-enough-trigonometry-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.

## What's Inside

1. **Part 1: Angles, Triangles and the Circle** — Why trig matters (and its 90-second history from Hipparchus to Euler), a Python/Desmos/phone toolkit, degrees vs. radians and why radians win, SOH-CAH-TOA, the special triangles, and the unit circle.
2. **Part 2: Functions, Graphs and Identities** — Graphs of sin/cos/tan; amplitude, period, phase and midline (with a tide model); the Pythagorean identity family; sum, difference, double- and half-angle formulas derived instead of memorized; inverse functions and their range traps; `atan2`; solving trig equations completely.
3. **Part 3: Triangles, Vectors and Rotations** — Law of sines (and the ambiguous case), law of cosines, a decision tree for solving any triangle, area formulas (½ab sin C, Heron, shoelace), vectors and components, the dot and cross products, 2D/3D rotation matrices, and polar coordinates.
4. **Part 4: The Secret Engine** — Complex numbers as arrows, Euler's formula as the identity factory, phasors, beats, Fourier series and the FFT, and spherical trig with great circles and the haversine.
5. **Part 5: Survey Your World** — One hands-on project: measure a tree with a phone clinometer, triangulate a tower across a river, walk a surveyed loop and compute its closure error, plot a great-circle route from New York to London, rotate a sprite and aim a turret, solve a two-link robot arm, and synthesize a chord to hear its beats.
6. **Part 6: Trig at Work** — AC circuits with phasors and impedance, surveying and GPS coordinate conversions, and an 8-step "My answer is wrong, now what?" playbook.
7. **Appendix A:** The "Pro Enough" Trigonometry Cheat Sheet (formulas and identities by job, plus Greek letters).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (books, sites, YouTube, communities and practice).
10. **Appendix D:** Answers to every Try It Yourself problem.

## Build

The HTML and PDF are generated from the Markdown with the Pro Enough build kit:

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-trigonometry-guide.md
```

Regenerate the figures with:

```bash
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-trigonometry-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
