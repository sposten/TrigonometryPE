# The "Pro Enough" Guide to Trigonometry

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student or an early-career engineer, there's a good chance trigonometry reached you as a pile of formulas to memorize the night before a test: SOH-CAH-TOA, a unit circle full of square roots, and a page of identities that all looked the same. Then you started writing games, wiring circuits, programming robots or plotting GPS tracks, and trig showed up again everywhere, this time without a formula sheet.

Here's the good news. Trigonometry is really one idea wearing many hats: **a point going around a circle**. Its horizontal shadow is the cosine, its vertical shadow is the sine, and almost everything else (triangles, rotations, waves, sound, AC power, navigation on a round planet) falls out of that picture. Once you see it, you don't need to memorize most of the identities; you can rebuild them in a minute when you need them.

You don't need to be a mathematician to use trig well. You need to be **Pro Enough**: able to read the notation without flinching, sketch the picture, set the problem up, solve the standard cases by hand, check your answer with a few lines of Python, and notice when a result is nonsense (a 400-meter tree, a negative distance, a robot elbow bending through its own shoulder). Everything past that, like proofs from first principles and exotic identities, you can pick up when a project actually calls for it.

The guide assumes **algebra only**: solving equations, working with fractions and square roots, and the Pythagorean theorem. **Part 1** covers angles, radians, right triangles and the unit circle, and gets your Python toolkit running. **Part 2** turns sine and cosine into functions you can graph, shift and invert, and shows how to derive the identities instead of memorizing them. **Part 3** is the everyday toolbelt: the laws of sines and cosines, area formulas, vectors, the dot product, rotation matrices and polar coordinates. **Part 4** opens the hood on complex numbers and Euler's formula, the "secret engine" behind waves, sound and Fourier, and takes trig onto the surface of a sphere. **Part 5** is one running, hands-on project called **Survey Your World**: you'll measure a tree with your phone, triangulate a landmark across a river, walk a surveyed loop, plot a great-circle flight between two cities, rotate a game sprite, solve a two-link robot arm, and finish by synthesizing a chord and hearing its beats, all in Python. **Part 6** shows trig at work in AC circuits, surveying and GPS, and ends with a playbook for when your answer is wrong. The appendices are a formula cheat sheet, a glossary, where to learn more, and answers to every exercise.

*Last updated: December 2026. The math here doesn't change, but software does: double-check library function names and app features (phone clinometer apps, graphing tools) against their current documentation.*

---

## Part 1: Angles, Triangles and the Circle

### 1. Why Trigonometry? (And the 90-Second History Lesson)

#### Why you'll actually use it

Trigonometry is the math of **directions and turning**. Any time something points somewhere, spins, swings, vibrates or travels on a curve, trig is how you turn that into numbers. A short list of places it hides in plain sight:

- **Games and graphics:** every rotation of a sprite, camera or 3D model is a matrix full of sines and cosines. "Make the turret face the player" is one call to `atan2`.
- **Robotics:** a robot arm knows its joint angles; figuring out where its hand is (and the reverse, which joint angles reach a target) is pure triangle work.
- **Signals and sound:** every musical note, radio carrier and AC power line is a sinusoid. Mixing them, filtering them and analyzing them is trig plus a little algebra.
- **Navigation and mapping:** GPS, aviation routes and land surveying all solve triangles, some of them drawn on a sphere.

#### The 90-second origin story

1. **Ancient astronomy (before 100 BCE):** People wanted to predict where the Sun, Moon and planets would be. Babylonian astronomers worked in base 60, and most historians connect our 360-degree circle to that tradition. The Greek astronomer **Hipparchus** (2nd century BCE) is usually credited with the first table of **chords**: for each angle at the center of a circle, how long is the straight line connecting the two ends of the arc?
2. **Ptolemy's tables (around 150 CE):** Ptolemy's *Almagest* contained a detailed chord table that astronomers used for more than a thousand years.
3. **India invents the sine (around 500 CE):** Indian mathematicians, including **Aryabhata**, realized that **half** of a chord was the more useful quantity. Their word for it, *jya*, passed into Arabic, was misread along the way as a word meaning "fold" or "pocket," and was translated into Latin as *sinus* in the 12th century. That's why we say "sine."
4. **The Islamic Golden Age (9th–11th centuries):** Scholars in Baghdad, Persia and beyond added the tangent and its relatives, built far more accurate tables, and worked out laws for triangles on a sphere, which astronomers and people finding the direction of Mecca both needed.
5. **Europe makes it a subject (1400s–1700s):** Regiomontanus wrote a book treating trigonometry as its own branch of math (written in the 1460s, printed in 1533). In the 1700s **Leonhard Euler** recast sine and cosine as *functions* defined on the unit circle and connected them to the exponential function with the formula $e^{i\theta} = \cos\theta + i\sin\theta$. That move is why trig is now about waves as much as triangles.

```mermaid
flowchart LR
    A["Babylon: base-60 astronomy"] --> B["Hipparchus: chord table"]
    B --> C["Ptolemy: Almagest tables"]
    C --> D["India: half-chord (jya), the sine"]
    D --> E["Islamic world: tangent, spherical trig"]
    E --> F["Regiomontanus: trig as a subject"]
    F --> G["Euler: functions and e^(i theta)"]
    G --> H["Fourier, AC power, GPS, games"]
```

> **Try It Yourself (2 mins):** Look around the room you're in and find three things that rotate, swing or vibrate (a door hinge, a fan, a speaker, the second hand of a clock). For each, write down what angle is changing and what you'd want to compute about it. Keep the list; by Part 5 you'll be able to model all three.

---

### 2. Your Toolkit: Python, a Graphing Calculator and a Phone

#### Why it matters

Doing trig by hand teaches you the ideas. Checking it with a computer keeps you honest. Engineers do both: they sketch and solve on paper, then confirm with a script or a plot. This section sets up the three tools the rest of the guide uses.

#### Python with NumPy and matplotlib

The hands-on language in this guide is **Python 3** with **NumPy** (fast math on arrays), **matplotlib** (plots), and occasionally **SciPy** and **SymPy** (symbolic algebra). The quickest way to run them without managing environments is **`uv`**, a fast Python package and project tool. If you're new to terminals, the *Pro Enough New User's Guide to Linux* covers the basics, and they apply on macOS and Windows too.

```bash
# Install uv once (macOS/Linux; Windows users: see docs.astral.sh/uv)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Run any script with the libraries it needs, no setup:
uv run --with numpy --with matplotlib python my_script.py

# Or open a notebook:
uv run --with jupyter --with numpy --with matplotlib jupyter lab
```

Every Python block in this guide is a complete script. Save it as a `.py` file and run it with the `uv run` line above (add `--with scipy` or `--with sympy` when the imports ask for them).

Here's the first one. It checks that your setup works and shows the single most important habit in computational trig:

```python
import math
import numpy as np

print(math.sin(30))                 # NOT the sine of 30 degrees!
print(math.sin(math.radians(30)))   # this is
print(np.sin(np.deg2rad([0, 30, 45, 60, 90])).round(4))
```

```text
-0.9880316240928618
0.49999999999999994
[0.     0.5    0.7071 0.866  1.    ]
```

Every programming language's `sin` takes **radians**, not degrees. The first line computed the sine of 30 radians (almost five full turns), which is why it printed nonsense. Section 3 explains why radians are the default. Notice also that `0.49999999999999994` isn't exactly `0.5`: floating-point numbers are very close approximations, so compare them with `math.isclose` or `np.isclose`, never with `==`.

#### A graphing calculator you already have

- **Desmos** (desmos.com/calculator) and **GeoGebra** (geogebra.org) are free, run in a browser, and are perfect for dragging a slider and watching a graph change. Type `y = a sin(b(x - c)) + d` into Desmos and it offers to make sliders for `a`, `b`, `c` and `d`; Section 8 will make that feel obvious.
- **Wolfram Alpha** (wolframalpha.com) is a great answer checker: type `solve 2 sin(x) = 1 for 0 <= x < 2pi` and compare with your hand work.

> [!TIP]
> **Check the angle mode.** Physical calculators and some apps have a DEG/RAD switch. A surprising number of "my answer is wrong" moments are a calculator in the wrong mode. Desmos shows the mode in its settings (the wrench icon); Python never uses degrees unless you convert.

#### Your phone as a measuring instrument

Part 5 uses your phone as a **clinometer** (an angle-of-elevation meter). Many free clinometer and inclinometer apps exist for iOS and Android; iPhone's built-in Measure app also has a Level that shows tilt in degrees. You'll also want a tape measure, or the willingness to pace distances and calibrate your stride (Section 27).

> **Try It Yourself (5 mins):** Install `uv`, save the Python block above as `check.py`, and run it. Then predict, before running, what `math.cos(math.pi)` and `math.tan(math.pi / 4)` print. Run them. Were you right, and are the results exactly what you expected, or off in the 16th decimal place?

---

### 3. Angles: Degrees, Radians and Why Radians Win

#### Why it matters

Every formula in calculus, physics and programming assumes angles in radians. Mixing units is the single most common trig bug, so it pays to understand what a radian actually is instead of treating it as "the other mode."

#### Two ways to measure a turn

An **angle** measures how far something has turned. Two units dominate:

- **Degrees:** a full turn is $360^\circ$. The number is a historical choice (it divides evenly by 2, 3, 4, 5, 6, 8, 9, 10, 12 and more, which is handy for hand calculation), not a natural one.
- **Radians:** wrap the radius of a circle around its edge. The angle that arc spans is **one radian**. Since the circumference is $2\pi r$, a full turn is $2\pi$ radians.

![A circle with one radius drawn along the x-axis and a second radius at one radian; the red arc between them has length equal to the radius](figures/fig01_radian.svg)

*Figure 1. One radian is the angle whose arc is exactly one radius long, about 57.3 degrees.*

The conversion comes from one fact, $\pi\ \text{rad} = 180^\circ$:

$$
\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \frac{\pi}{180}, \qquad \theta_{\text{deg}} = \theta_{\text{rad}} \cdot \frac{180}{\pi}
$$

| Degrees | 0 | 30 | 45 | 60 | 90 | 180 | 270 | 360 |
|---|---|---|---|---|---|---|---|---|
| Radians | 0 | $\pi/6$ | $\pi/4$ | $\pi/3$ | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |

#### Why radians win

Radians aren't just a different unit; they make the math *cleaner*:

1. **Arc length is just multiplication.** On a circle of radius $r$, an angle $\theta$ (in radians) cuts an arc of length $s = r\theta$. In degrees you'd need $s = r\theta\pi/180$ everywhere.
2. **Small angles are easy.** For small $\theta$ in radians, $\sin\theta \approx \theta$ and $\tan\theta \approx \theta$. At $0.1$ rad, $\sin(0.1) = 0.0998$. Physicists use this constantly (pendulums, optics). In degrees the shortcut is uglier.
3. **Calculus works.** The derivative of $\sin x$ is $\cos x$ only when $x$ is in radians. In degrees an annoying $\pi/180$ factor appears in every derivative (the *Pro Enough Guide to Calculus* shows why).
4. **Rotation speed is natural.** A wheel turning at $\omega$ radians per second whose rim is $r$ from the axle moves its rim at $v = r\omega$.

#### Worked example: a bike wheel

A bike wheel has a radius of $0.34\ \text{m}$ and turns $1.5$ revolutions. How far does the bike roll?

1. Convert revolutions to radians: $1.5 \times 2\pi = 3\pi \approx 9.425\ \text{rad}$.
2. Arc length: $s = r\theta = 0.34 \times 9.425 \approx 3.20\ \text{m}$.

Check: one revolution is the circumference $2\pi(0.34) = 2.136\ \text{m}$, and $1.5 \times 2.136 = 3.20\ \text{m}$. Same answer, two routes. That double-check habit is worth more than any formula.

```python
import math

r = 0.34
theta = 1.5 * 2 * math.pi
print(f"theta = {theta:.3f} rad = {math.degrees(theta):.0f} deg")
print(f"distance = {r * theta:.2f} m")
```

```text
theta = 9.425 rad = 540 deg
distance = 3.20 m
```

> **Try It Yourself (5 mins):** (a) Convert $135^\circ$ and $200^\circ$ to radians, as exact multiples of $\pi$. (b) Convert $2.5$ rad to degrees. (c) A clock's minute hand is $12\ \text{cm}$ long. How far does its tip travel in 20 minutes? Check (c) with Python.

---

### 4. Right Triangles and SOH-CAH-TOA

#### Why it matters

The right triangle is where trig started for most of us, and it's still the workhorse: heights, ramps, slopes, shadows, components of forces, the rise and run of a line on a screen. If you can find the right triangle in a problem, you're most of the way to the answer.

#### The idea

Take a right triangle and pick one of its two acute angles, $\theta$. Name the sides **relative to that angle**:

![A right triangle with angle theta at the lower left, the adjacent side along the bottom, the opposite side on the right, and the hypotenuse as the long slanted side](figures/fig02_right_triangle.svg)

*Figure 2. Side names depend on which angle you're standing at. The hypotenuse is always across from the right angle.*

The key insight: **every right triangle with the same angle $\theta$ has the same shape**, just scaled up or down. So the *ratios* of its sides depend only on $\theta$. Those ratios get names:

$$
\sin\theta = \frac{\text{opposite}}{\text{hypotenuse}}, \quad
\cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}}, \quad
\tan\theta = \frac{\text{opposite}}{\text{adjacent}}
$$

The mnemonic is **SOH-CAH-TOA**: Sine is Opposite over Hypotenuse, Cosine is Adjacent over Hypotenuse, Tangent is Opposite over Adjacent. Notice that $\tan\theta = \sin\theta / \cos\theta$, since the hypotenuses cancel. Also notice that tangent is just **slope**: rise over run.

#### Three jobs, three moves

| You know | You want | Move |
|---|---|---|
| An angle and one side | Another side | Pick the ratio that uses both sides, solve for the unknown |
| Two sides | An angle | Form the ratio, apply an inverse function (`asin`, `acos`, `atan`) |
| Two sides | The third side | Pythagoras: $a^2 + b^2 = c^2$ |

#### Worked example: a wheelchair ramp

A ramp must rise $0.60\ \text{m}$ to reach a doorway. Accessibility guidelines in the US call for a slope no steeper than 1:12, meaning 1 unit of rise per 12 of run.

1. The slope 1:12 *is* the tangent: $\tan\theta = 1/12$.
2. Angle: $\theta = \arctan(1/12) \approx 4.76^\circ$.
3. Horizontal run: $\text{run} = \text{rise} / \tan\theta = 0.60 \times 12 = 7.20\ \text{m}$.
4. Ramp surface length (the hypotenuse): $\sqrt{0.60^2 + 7.20^2} \approx 7.22\ \text{m}$. Or, with trig: $0.60 / \sin(4.76^\circ) \approx 7.22\ \text{m}$.

Sanity check: a gentle ramp should be only a little longer than its run, and $7.22$ is barely more than $7.20$. Good.

```python
import math

rise = 0.60
theta = math.atan(1 / 12)
run = rise / math.tan(theta)
length = math.hypot(rise, run)
print(f"angle = {math.degrees(theta):.2f} deg, run = {run:.2f} m, length = {length:.2f} m")
```

```text
angle = 4.76 deg, run = 7.20 m, length = 7.22 m
```

`math.hypot(a, b)` computes $\sqrt{a^2 + b^2}$ safely; prefer it.

#### Angles of elevation and depression

The angle **of elevation** is measured *up* from horizontal to something above you; the angle **of depression** is measured *down* from horizontal to something below you. If you look up at a drone at $25^\circ$, the drone pilot looking back down at you sees a $25^\circ$ angle of depression: the two horizontal lines are parallel, so the angles match. Both are always measured from the **horizontal**, never from the vertical. Part 5 uses this on a real tree.

> **Try It Yourself (5 mins):** A ladder $4.0\ \text{m}$ long leans against a wall at $70^\circ$ to the ground. (a) How high up the wall does it reach? (b) How far is its foot from the wall? (c) Check that your two answers and $4.0$ satisfy Pythagoras. Then do it in Python.

---

### 5. The Special Triangles Worth Memorizing

#### Why it matters

You don't need to memorize a table of sines. You *do* want a handful of exact values on instant recall, because they let you sanity-check calculator output, simplify expressions by hand, and spot mistakes. Two triangles give you all of them.

#### The 45-45-90 triangle

Cut a unit square along its diagonal. You get a right triangle with two legs of length 1 and a hypotenuse of $\sqrt{1^2 + 1^2} = \sqrt{2}$. Both acute angles are $45^\circ$. So:

$$
\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2} \approx 0.7071, \qquad \tan 45^\circ = 1
$$

#### The 30-60-90 triangle

Take an equilateral triangle with sides of length 2 and cut it in half from the top. Each half has a hypotenuse of 2, a short leg of 1, and a tall leg of $\sqrt{2^2 - 1^2} = \sqrt{3}$. The angles are $30^\circ$ at the top and $60^\circ$ at the base. Reading off SOH-CAH-TOA:

$$
\begin{aligned}
\sin 30^\circ &= \tfrac{1}{2}, & \cos 30^\circ &= \tfrac{\sqrt{3}}{2}, & \tan 30^\circ &= \tfrac{1}{\sqrt{3}} \\
\sin 60^\circ &= \tfrac{\sqrt{3}}{2}, & \cos 60^\circ &= \tfrac{1}{2}, & \tan 60^\circ &= \sqrt{3}
\end{aligned}
$$

#### The table, and a trick for remembering it

| $\theta$ | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $\frac{\sqrt{0}}{2} = 0$ | $\frac{\sqrt{1}}{2} = \frac12$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{4}}{2} = 1$ |
| $\cos\theta$ | $1$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac12$ | $0$ |
| $\tan\theta$ | $0$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | undefined |

The sine row is $\sqrt{0}, \sqrt{1}, \sqrt{2}, \sqrt{3}, \sqrt{4}$, all over 2. The cosine row is the same thing backwards. Tangent is sine divided by cosine. That's the whole table from one pattern.

#### Complementary angles: the "co" in cosine

In a right triangle the two acute angles add to $90^\circ$. The side *opposite* one angle is *adjacent* to the other. So:

$$
\sin\theta = \cos(90^\circ - \theta), \qquad \cos\theta = \sin(90^\circ - \theta)
$$

That's literally where the name comes from: cosine is the sine of the **co**mplementary angle.

#### Worked example: exact arithmetic

Find the exact value of $\sin 60^\circ \cos 30^\circ + \cos 60^\circ \sin 30^\circ$.

1. Substitute: $\frac{\sqrt{3}}{2}\cdot\frac{\sqrt{3}}{2} + \frac12\cdot\frac12$.
2. Multiply: $\frac{3}{4} + \frac{1}{4} = 1$.

That's $1 = \sin 90^\circ$, which is no accident: it's the sum formula $\sin(A + B) = \sin A\cos B + \cos A\sin B$ with $A = 60^\circ$, $B = 30^\circ$. Section 10 derives it.

SymPy keeps values exact, which is handy for checking this kind of work:

```python
import sympy as sp

expr = sp.sin(sp.pi/3)*sp.cos(sp.pi/6) + sp.cos(sp.pi/3)*sp.sin(sp.pi/6)
print(sp.simplify(expr))
print(sp.tan(sp.pi/6), sp.cos(sp.pi/4))
```

```text
1
sqrt(3)/3 sqrt(2)/2
```

> **Try It Yourself (5 mins):** Without a calculator, find the exact values of (a) $\sin^2 45^\circ + \cos^2 45^\circ$, (b) $\tan 60^\circ \cdot \tan 30^\circ$, and (c) $\cos 30^\circ - \sin 60^\circ$. Check them with SymPy.

---

### 6. The Unit Circle: Trig for Every Angle

#### Why it matters

SOH-CAH-TOA only works for angles between $0^\circ$ and $90^\circ$, because a right triangle can't have an obtuse angle. But a robot joint can turn $200^\circ$, a wheel spins through thousands of degrees, and a wave's phase grows forever. The unit circle extends sine and cosine to **every** angle, including negative ones, and it's the single picture this whole guide hangs on.

#### The idea

Draw a circle of radius 1 centered at the origin. Start at the point $(1, 0)$ and walk counterclockwise around the circle through an angle $\theta$. Wherever you land, **define**:

$$
\cos\theta = x\text{-coordinate}, \qquad \sin\theta = y\text{-coordinate}
$$

For angles between $0^\circ$ and $90^\circ$, that's exactly SOH-CAH-TOA: drop a vertical line from the point and you get a right triangle with hypotenuse 1, so opposite/hypotenuse is just the height $y$, and adjacent/hypotenuse is just $x$. For other angles the definition keeps working; it just produces negative numbers when the point is left of or below the origin.

![The unit circle with special angles marked every 30 and 45 degrees, a point at 150 degrees with its cosine shown as a horizontal green segment and its sine as a vertical red segment, and the signs of sine and cosine in each quadrant](figures/fig03_unit_circle.svg)

*Figure 3. The unit circle. Cosine is the horizontal shadow of the point, sine is the vertical shadow. Their signs depend on the quadrant.*

#### Reading the circle

- **Clockwise is negative.** $\theta = -90^\circ$ lands at $(0, -1)$, so $\sin(-90^\circ) = -1$.
- **Periodic.** Adding $360^\circ$ brings you back to the same point: $\sin(\theta + 2\pi) = \sin\theta$.
- **Symmetric.** Reflecting across the x-axis flips the y-coordinate: $\sin(-\theta) = -\sin\theta$ (sine is **odd**), $\cos(-\theta) = \cos\theta$ (cosine is **even**).
- **Bounded.** Coordinates on a unit circle never exceed 1 in size, so $-1 \le \sin\theta \le 1$ and the same for cosine. A sine of 1.3 means you made a mistake.
- **Pythagoras for free.** Every point satisfies $x^2 + y^2 = 1$, so $\cos^2\theta + \sin^2\theta = 1$. Section 9 builds on that.

#### Reference angles: the quick way to any value

To find the sine or cosine of any angle by hand:

1. Find the **reference angle**: the acute angle between the terminal side and the **x-axis**.
2. Look up sine or cosine of the reference angle (Section 5).
3. Attach the sign from the quadrant. A common mnemonic is "**A**ll **S**tudents **T**ake **C**alculus": in quadrants I, II, III, IV respectively, **A**ll are positive, only **S**ine, only **T**angent, only **C**osine.

#### Worked example: $\cos 210^\circ$ and $\sin(-120^\circ)$

$\cos 210^\circ$:
1. $210^\circ$ is in quadrant III (between $180^\circ$ and $270^\circ$).
2. Reference angle: $210^\circ - 180^\circ = 30^\circ$.
3. $\cos 30^\circ = \sqrt{3}/2$; cosine is negative in quadrant III.
4. So $\cos 210^\circ = -\sqrt{3}/2 \approx -0.866$.

$\sin(-120^\circ)$:
1. Going $120^\circ$ clockwise is the same as $240^\circ$ counterclockwise: quadrant III.
2. Reference angle: $240^\circ - 180^\circ = 60^\circ$.
3. $\sin 60^\circ = \sqrt{3}/2$; sine is negative in quadrant III.
4. So $\sin(-120^\circ) = -\sqrt{3}/2$.

```python
import numpy as np

for deg in [210, -120, 150, 315, 720 + 30]:
    r = np.deg2rad(deg)
    print(f"{deg:5d} deg: cos = {np.cos(r):+.4f}, sin = {np.sin(r):+.4f}")
```

```text
  210 deg: cos = -0.8660, sin = -0.5000
 -120 deg: cos = -0.5000, sin = -0.8660
  150 deg: cos = -0.8660, sin = +0.5000
  315 deg: cos = +0.7071, sin = -0.7071
  750 deg: cos = +0.8660, sin = +0.5000
```

> [!IMPORTANT]
> **The unit circle is the master picture.** Whenever you're unsure of a sign, a symmetry or an identity, sketch the circle and put a point on it. It takes ten seconds and settles most arguments.

> **Try It Yourself (6 mins):** By hand, using reference angles, find $\sin 135^\circ$, $\cos 300^\circ$, $\tan 225^\circ$ and $\cos(-45^\circ)$. Then explain in one sentence why $\sin\theta = \sin(180^\circ - \theta)$ using the picture. Check the four values with the Python loop above.

---

## Part 2: Functions, Graphs and Identities

### 7. Graphs of Sine, Cosine and Tangent

#### Why it matters

As soon as an angle changes over time (a spinning wheel, an alternating current, a vibrating string) sine and cosine stop being ratios and become **functions of time**. Their graphs are the shapes you'll see on every oscilloscope, audio editor and tide chart. Knowing them by sight lets you read a signal at a glance.

#### Unroll the circle

Imagine the point from Section 6 going around the unit circle at a steady speed. Plot its **height** against the angle it has turned, and you get the sine wave. Plot its **horizontal position** instead, and you get the cosine wave. They're the same shape; cosine is just sine started a quarter turn earlier:

$$
\cos x = \sin\left(x + \frac{\pi}{2}\right)
$$

![Left panel: sine (solid blue) and cosine (dashed red) waves from minus two pi to two pi, oscillating between minus one and one. Right panel: tangent, with repeating branches that shoot to infinity at dotted vertical asymptotes at odd multiples of pi over two](figures/fig04_sin_cos_tan.svg)

*Figure 4. Left: sine and cosine, each repeating every $2\pi$. Right: tangent, which repeats every $\pi$ and has vertical asymptotes where cosine is zero.*

#### The vital statistics

| | $\sin x$ | $\cos x$ | $\tan x$ |
|---|---|---|---|
| Period | $2\pi$ | $2\pi$ | $\pi$ |
| Range | $[-1, 1]$ | $[-1, 1]$ | all real numbers |
| Zeros | $0, \pm\pi, \pm 2\pi, \dots$ | $\pm\frac{\pi}{2}, \pm\frac{3\pi}{2}, \dots$ | same as sine |
| Maximum | $1$ at $\frac{\pi}{2} + 2\pi k$ | $1$ at $2\pi k$ | none |
| Symmetry | odd: $\sin(-x) = -\sin x$ | even: $\cos(-x) = \cos x$ | odd |
| Undefined at | never | never | $\frac{\pi}{2} + \pi k$ (asymptotes) |

Here $k$ stands for any integer. You'll see "$+ 2\pi k$" a lot: it's how mathematicians say "and every full turn after that."

**Why tangent blows up:** $\tan x = \sin x / \cos x$, and at $x = \pi/2$ the cosine is zero. Geometrically, the slope of a line at $90^\circ$ is vertical, which has no finite slope. Programs won't give you infinity, though: `math.tan(math.pi/2)` returns about $1.6 \times 10^{16}$, because `math.pi/2` is not *exactly* $\pi/2$. Watch for suspiciously huge numbers.

#### Plot them yourself

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2 * np.pi, 2 * np.pi, 1000)
plt.plot(x, np.sin(x), label="sin x")
plt.plot(x, np.cos(x), label="cos x", linestyle="--")
plt.axhline(0, color="gray", linewidth=0.5)
plt.legend()
plt.xlabel("x (radians)")
plt.savefig("sin_cos.png", dpi=150)
print("saved sin_cos.png")
```

```text
saved sin_cos.png
```

`np.linspace(a, b, n)` makes `n` evenly spaced points from `a` to `b`, and NumPy's `sin` works on the whole array at once. That pattern (make an array of inputs, apply a function, plot) is 90% of the plotting you'll ever do. Swap `plt.savefig(...)` for `plt.show()` to get a window instead of a file.

#### The other three functions

Three more functions are the reciprocals of the first three. You'll meet them in calculus, physics and older textbooks:

$$
\sec x = \frac{1}{\cos x}, \qquad \csc x = \frac{1}{\sin x}, \qquad \cot x = \frac{1}{\tan x} = \frac{\cos x}{\sin x}
$$

NumPy doesn't provide them directly; just write `1 / np.cos(x)`. Don't confuse $\sec x$ (one over cosine) with $\cos^{-1} x$ (the inverse function, arccos). The notation clash is a historical accident that bites everyone once.

> **Try It Yourself (5 mins):** Modify the script to plot $\tan x$ on $[-2\pi, 2\pi]$ and limit the y-axis with `plt.ylim(-5, 5)`. You'll see vertical lines where the asymptotes are: matplotlib connects the last huge positive point to the first huge negative point. Fix it by setting points where `abs(np.cos(x)) < 0.01` to `np.nan` (matplotlib breaks the line at NaN).

---

### 8. Amplitude, Period, Phase and Midline

#### Why it matters

Real signals are rarely a plain $\sin x$. A tide goes between 0.5 m and 3.1 m twice a day; mains electricity swings between about $\pm 170$ volts 60 times a second (in North America); a day's temperature peaks mid-afternoon. All of them are a sine wave that has been **stretched, squeezed and slid**. Four numbers describe any of them.

#### The general sinusoid

$$
y = A\sin\big(B(x - C)\big) + D
$$

| Knob | Name | What it does | How to read it off a graph |
|---|---|---|---|
| $A$ | **Amplitude** | Stretches vertically | Half the distance from peak to trough |
| $B$ | **Angular frequency** | Squeezes horizontally; period $= 2\pi / B$ | Count how long one full cycle takes |
| $C$ | **Phase shift** | Slides right by $C$ | Where the wave crosses its midline going up |
| $D$ | **Midline** (vertical shift) | Slides up by $D$ | Average of peak and trough |

![A gray plain sine wave and a blue transformed wave 2 sin(2(x minus pi/4)) plus 1, annotated with its midline at y equals 1, amplitude 2, period pi, and a phase shift of pi over 4](figures/fig05_transform.svg)

*Figure 5. The four knobs at work: $y = 2\sin(2(x - \pi/4)) + 1$ has amplitude 2, period $\pi$, phase shift $\pi/4$ and midline 1.*

When $x$ is time $t$ in seconds, physicists usually write $B$ as $\omega$ (omega, the **angular frequency** in radians per second) and connect it to the ordinary **frequency** $f$ in hertz (cycles per second) and the **period** $T$ in seconds:

$$
\omega = 2\pi f = \frac{2\pi}{T}
$$

A 440 Hz tuning fork has $\omega = 2\pi \cdot 440 \approx 2765\ \text{rad/s}$ and a period of about $2.27\ \text{ms}$.

> [!CAUTION]
> **The phase-shift trap.** In $\sin(2x - \pi/2)$ the phase shift is **not** $\pi/2$. Factor out the $B$ first: $\sin(2(x - \pi/4))$, so the shift is $\pi/4$. Desmos with sliders makes this obvious in about ten seconds; try it.

#### Worked example: when can the boat get over the sandbar?

At a harbor, high tide is 3.1 m and low tide is 0.5 m, and the tide repeats about every 12.42 hours. High tide is at 04:00. A boat needs at least 2.5 m of water to clear a sandbar. Between what times can it cross?

1. **Midline:** $D = (3.1 + 0.5)/2 = 1.8\ \text{m}$.
2. **Amplitude:** $A = (3.1 - 0.5)/2 = 1.3\ \text{m}$.
3. **Angular frequency:** $B = 2\pi / 12.42 \approx 0.5059\ \text{rad/h}$.
4. **Phase:** the peak is at $t = 4$, and **cosine** peaks at zero, so use cosine with $C = 4$:

$$
h(t) = 1.3\cos\big(0.5059\,(t - 4)\big) + 1.8
$$

5. **Solve** $h(t) = 2.5$: $\cos(0.5059(t - 4)) = 0.7/1.3 \approx 0.5385$, so $0.5059(t - 4) = \pm\arccos(0.5385) = \pm 1.0021$.
6. $t - 4 = \pm 1.0021 / 0.5059 = \pm 1.981\ \text{h}$, so $t \approx 2.02$ or $t \approx 5.98$.

The water is deep enough from about **02:01 to 05:59**. Sanity check: the window is centered on high tide, and it's about a third of the cycle, which makes sense because 2.5 m is above the midline but below the peak.

```python
import numpy as np

A, D, T, t_high = 1.3, 1.8, 12.42, 4.0
B = 2 * np.pi / T
t = np.linspace(0, 12, 12 * 60 + 1)          # every minute from 00:00 to 12:00
h = A * np.cos(B * (t - t_high)) + D
ok = t[h >= 2.5]
for x in (ok.min(), ok.max()):
    print(f"{int(x):02d}:{round((x % 1) * 60):02d}")
```

```text
02:02
05:58
```

The brute-force check lands within a minute of the algebra, because it only tests whole minutes. Always cross-check this way when the stakes are real.

> **Try It Yourself (8 mins):** In one North American city, the daily high temperature averages $31^\circ\text{C}$ in late July (around day 200 of the year) and $3^\circ\text{C}$ in late January. Model it as $T(d) = A\cos(B(d - C)) + D$ with a 365-day period. Find $A$, $B$, $C$, $D$, then use the model to estimate the high on day 100. Plot it in Python or Desmos.

---

### 9. The Pythagorean Identity and Its Family

#### Why it matters

An **identity** is an equation that's true for *every* angle, not just a few. Identities are tools for rewriting: turning an expression you can't integrate into one you can, simplifying a messy formula in a physics derivation, or getting $\cos\theta$ when you only know $\sin\theta$. Most of them come from one fact.

#### The one identity you must know

Every point on the unit circle satisfies $x^2 + y^2 = 1$. Since $x = \cos\theta$ and $y = \sin\theta$:

$$
\sin^2\theta + \cos^2\theta = 1
$$

(Notation: $\sin^2\theta$ means $(\sin\theta)^2$. It does **not** mean $\sin(\sin\theta)$, and it's a different convention from $\sin^{-1}$, which means arcsin. Yes, it's inconsistent. Everyone lives with it.)

#### Derive the relatives, don't memorize them

Divide both sides by $\cos^2\theta$:

$$
\frac{\sin^2\theta}{\cos^2\theta} + 1 = \frac{1}{\cos^2\theta} \quad\Longrightarrow\quad \tan^2\theta + 1 = \sec^2\theta
$$

Divide by $\sin^2\theta$ instead:

$$
1 + \cot^2\theta = \csc^2\theta
$$

That's the whole "Pythagorean family." Three identities, one idea, ten seconds to rebuild.

#### Worked example: one ratio gives you all of them

You know $\sin\theta = 3/5$ and $\theta$ is in quadrant II. Find $\cos\theta$ and $\tan\theta$.

1. Pythagorean identity: $\cos^2\theta = 1 - (3/5)^2 = 1 - 9/25 = 16/25$.
2. So $\cos\theta = \pm 4/5$. The identity can't tell you the sign; the quadrant can.
3. Quadrant II has $x < 0$, so $\cos\theta = -4/5$.
4. $\tan\theta = \sin\theta / \cos\theta = (3/5)/(-4/5) = -3/4$.

Picture check: a 3-4-5 triangle reflected into the upper-left quadrant. Height positive, width negative.

```python
import math

theta = math.pi - math.asin(3 / 5)      # the quadrant II angle with sine 3/5
print(round(math.degrees(theta), 2), round(math.cos(theta), 4), round(math.tan(theta), 4))
```

```text
143.13 -0.8 -0.75
```

#### Proving an identity

To show an equation is an identity, start from **one** side and transform it into the other; don't do algebra on both sides at once (squaring both sides can make a false equation look true). Then check numerically at a couple of random angles, or with SymPy's `simplify`.

> **Try It Yourself (6 mins):** (a) Given $\cos\theta = -5/13$ with $\theta$ in quadrant III, find $\sin\theta$ and $\tan\theta$. (b) Prove $(\sin x + \cos x)^2 = 1 + 2\sin x\cos x$ by working the left side. (c) Check (b) numerically at $x = 0.3$ and $x = 2.0$ in Python.

---

### 10. Sum, Difference, Double and Half Angles: Derive, Don't Memorize

#### Why it matters

The **angle-addition formulas** are the most useful identities in all of trig. They're how rotation matrices work (Section 20), why two sound waves make beats (Section 25), how AC power gets computed, and how most other identities are born. The trick is to own *one* of them so well that you can grow the rest.

#### The one to own

$$
\cos(A - B) = \cos A\cos B + \sin A\sin B
$$

**Where it comes from (the engineer's derivation).** Put two points on the unit circle: $P = (\cos A, \sin A)$ and $Q = (\cos B, \sin B)$. The angle between them is $A - B$. Compute the squared distance $|PQ|^2$ two ways:

1. **Directly** with the distance formula, then simplify with $\sin^2 + \cos^2 = 1$:
$|PQ|^2 = (\cos A - \cos B)^2 + (\sin A - \sin B)^2 = 2 - 2(\cos A\cos B + \sin A\sin B)$.
2. **After rotating the picture** so $Q$ sits at $(1, 0)$ and $P$ sits at angle $A - B$ (rotation doesn't change distances):
$|PQ|^2 = (\cos(A - B) - 1)^2 + \sin^2(A - B) = 2 - 2\cos(A - B)$.

Set them equal and the formula drops out. (Section 23 gives an even shorter proof using Euler's formula.)

#### Grow the rest

```mermaid
flowchart TD
    P["sin² + cos² = 1 (unit circle)"] --> D["cos(A − B) (distance argument)"]
    D --> S1["cos(A + B): replace B with −B"]
    D --> S2["sin(A ± B): use sin x = cos(90° − x)"]
    S1 --> DB["double angle: set A = B"]
    S2 --> DB
    DB --> H["half angle and power reduction: solve for cos² and sin²"]
    S2 --> T["tan(A ± B): divide sin by cos"]
```

Following the arrows:

$$
\begin{aligned}
\cos(A + B) &= \cos A\cos B - \sin A\sin B \\
\sin(A + B) &= \sin A\cos B + \cos A\sin B \\
\sin(A - B) &= \sin A\cos B - \cos A\sin B \\
\tan(A + B) &= \frac{\tan A + \tan B}{1 - \tan A\tan B}
\end{aligned}
$$

Set $A = B$ to get the **double-angle** formulas:

$$
\begin{aligned}
\sin 2A &= 2\sin A\cos A \\
\cos 2A &= \cos^2 A - \sin^2 A = 2\cos^2 A - 1 = 1 - 2\sin^2 A
\end{aligned}
$$

The last two forms of $\cos 2A$ solved for the squares give the **power-reduction** formulas, which calculus students use constantly:

$$
\cos^2 A = \frac{1 + \cos 2A}{2}, \qquad \sin^2 A = \frac{1 - \cos 2A}{2}
$$

Replace $A$ by $A/2$ and take square roots to get the **half-angle** formulas, $\cos\frac{A}{2} = \pm\sqrt{\frac{1 + \cos A}{2}}$ (sign from the quadrant of $A/2$).

#### Worked example: the exact value of $\sin 75^\circ$

1. Write $75^\circ = 45^\circ + 30^\circ$, both special angles.
2. $\sin 75^\circ = \sin 45^\circ\cos 30^\circ + \cos 45^\circ\sin 30^\circ$.
3. $= \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$.
4. Numerically: $(2.4495 + 1.4142)/4 = 0.9659$.

```python
import sympy as sp

x = sp.Rational(5, 12) * sp.pi                       # 75 degrees
print(sp.sin(x), sp.N(sp.sin(x), 6))
A, B = sp.symbols("A B")
print(sp.expand_trig(sp.sin(A + B)))
print(sp.simplify(sp.cos(A)**2 - (1 + sp.cos(2*A)) / 2))   # 0 means identity holds
```

```text
sqrt(2)/4 + sqrt(6)/4 0.965926
sin(A)*cos(B) + sin(B)*cos(A)
0
```

> [!TIP]
> **Memory aid for the signs.** Sine sums "keep the sign and mix the functions" ($\sin\cos \pm \cos\sin$). Cosine sums "flip the sign and pair the functions" ($\cos\cos \mp \sin\sin$). If you blank on a sign, test with $A = B = 45^\circ$: $\cos 90^\circ$ must come out 0, which only works with the minus.

> **Try It Yourself (8 mins):** (a) Find the exact value of $\cos 15^\circ$ using $45^\circ - 30^\circ$. (b) Show that $\sin 3A = 3\sin A - 4\sin^3 A$ by writing $3A = 2A + A$. (c) Verify (b) with `sp.expand_trig(sp.sin(3*A))`.

---

### 11. Inverse Trig Functions and Their Range Traps

#### Why it matters

Half of real trig problems run *backwards*: you measured two sides and want the angle, or a sensor gives you a ratio and you need the tilt. That's what **inverse** trig functions do. They're also the source of some of the most common silent bugs in engineering code, because each one can only return angles from a limited range.

#### The problem with "undoing" sine

$\sin 30^\circ = 0.5$. But so does $\sin 150^\circ$, and $\sin 390^\circ$, and infinitely many others. Sine isn't one-to-one, so it can't have a true inverse. The fix is to **restrict** each function to a slice where it *is* one-to-one, and have the inverse always answer from that slice (the **principal value**):

| Function | Also written | Input domain | Output range | Quadrants covered |
|---|---|---|---|---|
| $\arcsin x$ | $\sin^{-1} x$, `asin` | $[-1, 1]$ | $[-\frac{\pi}{2}, \frac{\pi}{2}]$ ($-90^\circ$ to $90^\circ$) | I and IV |
| $\arccos x$ | $\cos^{-1} x$, `acos` | $[-1, 1]$ | $[0, \pi]$ ($0^\circ$ to $180^\circ$) | I and II |
| $\arctan x$ | $\tan^{-1} x$, `atan` | all reals | $(-\frac{\pi}{2}, \frac{\pi}{2})$ | I and IV |

#### The three traps

1. **Missing the second solution.** `asin(0.5)` returns $30^\circ$. If the physical angle could be obtuse, the other candidate is $180^\circ - 30^\circ = 150^\circ$, and only the context can choose. This matters a lot in the law of sines (Section 14).
2. **Domain errors from rounding.** A dot product of two unit vectors (Section 19) can come out as `1.0000000000000002` because of floating-point rounding, and then `math.acos` raises `ValueError: math domain error` (NumPy returns `nan` instead, quietly). Clamp first: `math.acos(max(-1.0, min(1.0, c)))` or `np.clip(c, -1, 1)`.
3. **`atan` loses the quadrant.** $\arctan(y/x)$ sees only the ratio, so $(3, 2)$ and $(-3, -2)$ give the same answer. That one is so important it gets its own section (next).

#### Worked example: a phone's tilt

An accelerometer lying still measures gravity. If the phone is tipped forward, its y-axis sensor reads $a_y = 4.9\ \text{m/s}^2$, a component of gravity $g \approx 9.81\ \text{m/s}^2$. What's the tilt?

1. The y-reading is the component of gravity along the tilted axis: $a_y = g\sin\theta$.
2. $\sin\theta = 4.9/9.81 = 0.4995$.
3. $\theta = \arcsin(0.4995) \approx 29.97^\circ$, so about $30^\circ$.
4. Could it be $150^\circ$? That would mean the phone is upside down and tipped. A second sensor axis (the z-axis, which reads $g\cos\theta$) settles it: positive $z$ means the screen still faces up, so $30^\circ$ is right. Using both axes with `atan2` avoids the ambiguity entirely.

```python
import math

g, ay, az = 9.81, 4.9, 8.50
print(f"asin only : {math.degrees(math.asin(ay / g)):.2f} deg")
print(f"atan2     : {math.degrees(math.atan2(ay, az)):.2f} deg")

c = 1.0000000000000002              # a cosine that rounding pushed past 1
try:
    math.acos(c)
except ValueError as e:
    print("acos error:", e)
print("clamped   :", math.acos(max(-1.0, min(1.0, c))))
```

```text
asin only : 29.97 deg
atan2     : 29.96 deg
acos error: math domain error
clamped   : 0.0
```

> **Try It Yourself (5 mins):** (a) Find all angles in $[0^\circ, 360^\circ)$ with $\sin\theta = -0.6$. Which one does `asin` return, and how do you get the other? (b) Find all angles in $[0^\circ, 360^\circ)$ with $\cos\theta = -0.6$. (c) What does `numpy.arccos(1.0000001)` return? Why might that be more dangerous than an exception?

---

### 12. atan2: The Function That Knows Which Way You're Facing

#### Why it matters

"What direction is this vector pointing?" is one of the most common questions in games, robotics, navigation and graphics. The naive answer, $\arctan(y/x)$, is wrong half the time and crashes when $x = 0$. The function **`atan2(y, x)`** is the fix, and it's in every language's math library. If you remember one function from this guide, remember this one.

#### What goes wrong with plain atan

![Two arrows from the origin, one to (3, 2) in the upper right and one to (-3, -2) in the lower left. Both give atan(y/x) of 33.7 degrees, but atan2 gives 33.7 and minus 146.3 degrees](figures/fig06_atan2.svg)

*Figure 6. $(3, 2)$ and $(-3, -2)$ have the same ratio $y/x$, so plain arctangent can't tell them apart. atan2 looks at the signs of $x$ and $y$ separately.*

Dividing $y$ by $x$ throws away the signs. Opposite directions look identical, and straight up or down ($x = 0$) divides by zero.

#### What atan2 does

`atan2(y, x)` takes the two coordinates **separately**, and returns the angle of the point $(x, y)$ measured counterclockwise from the positive x-axis, in the range $(-\pi, \pi]$:

| Point | `atan(y/x)` | `atan2(y, x)` |
|---|---|---|
| $(1, 1)$ | $45^\circ$ | $45^\circ$ |
| $(-1, 1)$ | $-45^\circ$ (wrong) | $135^\circ$ |
| $(-1, -1)$ | $45^\circ$ (wrong) | $-135^\circ$ |
| $(0, 1)$ | division by zero | $90^\circ$ |

> [!WARNING]
> **Argument order.** Python, NumPy, C, C++, Rust, JavaScript (`Math.atan2`) and most others take **`(y, x)`**, y first. **Excel and Google Sheets take `ATAN2(x, y)`**, x first. Swapping them mirrors your angle across the 45-degree line, and the result still looks plausible, which is what makes it dangerous.

#### Getting a 0 to 360 compass-style angle

`atan2` gives $-180^\circ$ to $180^\circ$. To get $0^\circ$ to $360^\circ$, take the result modulo 360. In Python, `%` always returns a non-negative result for a positive divisor, which is exactly what you want:

```python
import math

def heading_deg(x, y):
    """Math-style angle of (x, y): 0 = +x axis, counterclockwise, in [0, 360)."""
    return math.degrees(math.atan2(y, x)) % 360

for p in [(1, 1), (-1, 1), (-1, -1), (0, -2), (3, -0.0001)]:
    print(p, round(heading_deg(*p), 2))
```

```text
(1, 1) 45.0
(-1, 1) 135.0
(-1, -1) 225.0
(0, -2) 270.0
(3, -0.0001) 360.0
```

The last line is a subtle one: an angle of $-0.0019^\circ$ becomes $359.998^\circ$, which rounds to $360.0$. If you're binning angles (say, into compass sectors), round **before** taking the modulo, or treat 360 as 0. Edge cases at the wrap-around point cause more navigation bugs than anything else.

#### Worked example: angle between two headings

A robot is facing $350^\circ$ and needs to face $10^\circ$. How far should it turn, and which way? Naively, $10 - 350 = -340^\circ$: a nearly full turn clockwise. Obviously the right answer is $20^\circ$ counterclockwise. The robust trick is to wrap the difference into $(-180^\circ, 180^\circ]$:

$$
\Delta = \operatorname{atan2}\big(\sin(b - a),\ \cos(b - a)\big)
$$

That works because sine and cosine don't care about extra full turns, and atan2 hands back the smallest equivalent angle. Here $\Delta = \operatorname{atan2}(\sin(-340^\circ), \cos(-340^\circ)) = 20^\circ$. Section 32 uses this to steer a game turret.

> **Try It Yourself (5 mins):** Compute `atan2(y, x)` in degrees for $(0, 0)$, $(-1, 0)$ and $(-1, -0.0)$ in Python. The last two differ. Look up "signed zero" to see why, then write one sentence on why a robot controller should never care about that difference (hint: wrap differences, as above).

---

### 13. Solving Trig Equations (All the Solutions, Not Just One)

#### Why it matters

"When is the voltage exactly 100 V?", "At what launch angle does the ball land 30 m away?", "When is the tide 2.5 m?" These are trig equations, and unlike algebra equations they usually have **infinitely many** solutions, because the functions repeat. A calculator gives you one. A pro gives you all of them, or all of them in the range that matters.

#### The recipe

1. **Isolate** the trig function: get it to the form $\sin(\text{stuff}) = k$.
2. **Check** the range: if $|k| > 1$ for sine or cosine, there's no solution. Stop.
3. **Find the reference solutions** in one turn using the unit circle (or `asin`/`acos`/`atan` plus symmetry):
   - $\sin u = k$: $u = \arcsin k$ and $u = \pi - \arcsin k$
   - $\cos u = k$: $u = \arccos k$ and $u = -\arccos k$
   - $\tan u = k$: $u = \arctan k$ (tangent repeats every $\pi$, so one is enough)
4. **Add the period**: $+2\pi n$ for sine and cosine, $+\pi n$ for tangent, $n$ any integer.
5. **Solve for $x$** if $u$ was something like $2x$ or $x - 1$, and list the solutions in the requested interval.

#### Worked example: a quadratic in disguise

Solve $2\cos^2 x - \cos x - 1 = 0$ for $0 \le x < 2\pi$.

1. Let $c = \cos x$. Then $2c^2 - c - 1 = 0$.
2. Factor: $(2c + 1)(c - 1) = 0$, so $c = -\tfrac12$ or $c = 1$.
3. $\cos x = 1$: $x = 0$.
4. $\cos x = -\tfrac12$: reference angle $\pi/3$, cosine negative in quadrants II and III, so $x = \pi - \pi/3 = 2\pi/3$ and $x = \pi + \pi/3 = 4\pi/3$.
5. Solutions: $x \in \{0,\ 2\pi/3,\ 4\pi/3\}$.

#### Worked example: a squeezed angle

Solve $\sin 2x = \tfrac{\sqrt3}{2}$ for $0 \le x < 2\pi$.

1. Let $u = 2x$. Since $0 \le x < 2\pi$, $u$ runs over $0 \le u < 4\pi$: **two** full turns.
2. $\sin u = \sqrt3/2$: $u = \pi/3$ or $u = 2\pi/3$, plus $2\pi$: $u \in \{\pi/3,\ 2\pi/3,\ 7\pi/3,\ 8\pi/3\}$.
3. Divide by 2: $x \in \{\pi/6,\ \pi/3,\ 7\pi/6,\ 4\pi/3\}$.

Four solutions, not two. Squeezing the wave horizontally packs more cycles into the interval, so the equation crosses more often. Forgetting to widen the range in step 1 is the classic mistake.

```python
import sympy as sp

x, c = sp.symbols("x c")
I = sp.Interval.Ropen(0, 2 * sp.pi)
# Quadratic in cos x: solve for c = cos x first, then for x (the same steps as by hand)
roots = sp.solve(2*c**2 - c - 1, c)
print(roots, sp.Union(*[sp.solveset(sp.cos(x) - r, x, I) for r in roots]))
print(sp.solveset(sp.sin(2*x) - sp.sqrt(3)/2, x, I))
```

```text
[-1/2, 1] {0, 2*pi/3, 4*pi/3}
{pi/6, pi/3, 7*pi/6, 4*pi/3}
```

> **Try It Yourself (8 mins):** Solve on $0 \le x < 2\pi$: (a) $2\sin x + 1 = 0$, (b) $\tan x = \sqrt3$, (c) $\sin^2 x = \sin x$ (don't divide by $\sin x$, factor it), (d) $\cos 3x = 0$. Check each with `solveset` (for a quadratic in disguise, solve for the trig function first, as in the example; SymPy can miss roots otherwise) and count the crossings on a graph.

---

## Part 3: Triangles, Vectors and Rotations

### 14. The Law of Sines (and the Ambiguous Case)

#### Why it matters

Most triangles in the real world aren't right triangles: the triangle between you, a friend across a field and a distant tower; the triangle formed by two GPS fixes and a landmark; the members of a roof truss. SOH-CAH-TOA can't solve them directly. The **law of sines** and **law of cosines** can solve *any* triangle, and together they're the core of surveying.

#### The naming convention

![A general triangle with vertices A, B, C and sides a, b, c, each side named after the opposite vertex, with a dashed height h dropped from C](figures/fig07_general_triangle.svg)

*Figure 7. The standard labels: capital letters are angles (at the vertices), and each lowercase side is opposite the angle with the same letter.*

#### The law

$$
\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}
$$

In words: **each side is proportional to the sine of the angle across from it.** Big angles face long sides.

**Why it's true.** Drop the height $h$ from $C$ to side $c$, as in Figure 7. That height is a leg of two right triangles. From the left one, $h = b\sin A$. From the right one, $h = a\sin B$. So $b\sin A = a\sin B$, which rearranges to $a/\sin A = b/\sin B$. Repeat with a different height for the third ratio.

#### When to use it

Use the law of sines when you know **an angle and the side opposite it**, plus one more piece. That covers **ASA** (two angles and the side between), **AAS** (two angles and a side not between) and **SSA** (two sides and an angle not between them; careful, see below).

#### Worked example: AAS

$A = 40^\circ$, $B = 60^\circ$, $a = 10$. Solve the triangle.

1. Angles sum to $180^\circ$: $C = 180^\circ - 40^\circ - 60^\circ = 80^\circ$.
2. $b = a\sin B/\sin A = 10 \sin 60^\circ / \sin 40^\circ = 10(0.8660)/0.6428 = 13.47$.
3. $c = a\sin C/\sin A = 10\sin 80^\circ / \sin 40^\circ = 15.32$.
4. Sanity: the largest angle ($80^\circ$) faces the longest side ($15.32$), the smallest ($40^\circ$) faces the shortest ($10$). Good.

#### The ambiguous case (SSA)

Given two sides and an angle **not** between them, there may be zero, one or **two** triangles. Picture it: fix side $b$ and angle $A$, then swing side $a$ from vertex $C$ like a compass. It might fall short of the base line, touch it once, or cross it twice.

![Ambiguous case: from vertex C, a side of length 5 swings down and hits the base line at two points B1 and B2, giving one acute and one obtuse triangle with the same angle A of 30 degrees and side b of 8](figures/fig08_ssa.svg)

*Figure 8. With $A = 30^\circ$, $b = 8$ and $a = 5$, the side $a$ can land in two places. Both triangles are valid.*

Work it: $\sin B = b\sin A / a = 8(0.5)/5 = 0.8$. Then `asin` gives $B = 53.13^\circ$, but $B = 180^\circ - 53.13^\circ = 126.87^\circ$ also has sine $0.8$ (Section 11's trap). Check each candidate leaves room for $C$:

| | $B$ | $C = 180^\circ - A - B$ | $c = a\sin C / \sin A$ |
|---|---|---|---|
| Triangle 1 | $53.13^\circ$ | $96.87^\circ$ | $9.93$ |
| Triangle 2 | $126.87^\circ$ | $23.13^\circ$ | $3.93$ |

Both are real triangles. If $\sin B$ had come out greater than 1, there would be no triangle at all; if the obtuse candidate made $A + B \ge 180^\circ$, only one.

```python
import math

def ssa(A_deg, a, b):
    """All triangles with angle A, side a opposite it, and side b."""
    A = math.radians(A_deg)
    s = b * math.sin(A) / a
    if s > 1:
        return []
    sols = []
    for B in {math.asin(s), math.pi - math.asin(s)}:
        C = math.pi - A - B
        if C > 1e-12:
            sols.append((round(math.degrees(B), 2), round(math.degrees(C), 2),
                         round(a * math.sin(C) / math.sin(A), 2)))
    return sorted(sols)

print(ssa(30, 5, 8))    # two triangles
print(ssa(30, 9, 8))    # one
print(ssa(30, 3, 8))    # none
```

```text
[(53.13, 96.87, 9.93), (126.87, 23.13, 3.93)]
[(26.39, 123.61, 14.99)]
[]
```

> **Try It Yourself (6 mins):** (a) Solve the triangle with $A = 35^\circ$, $C = 75^\circ$, $c = 20$. (b) How many triangles have $A = 45^\circ$, $a = 6$, $b = 8$? Find them by hand, then check with `ssa`.

---

### 15. The Law of Cosines

#### Why it matters

The law of sines needs a matched pair (an angle and its opposite side). When you don't have one, for example when you know all three sides, or two sides and the angle between them, you need the **law of cosines**. It's also the formula behind "how far apart are two points if I know their distances from me and the angle between them," which is exactly what radar, sonar and lidar measure.

#### The law

$$
c^2 = a^2 + b^2 - 2ab\cos C
$$

It's **Pythagoras with a correction term**. When $C = 90^\circ$, $\cos C = 0$ and you get $c^2 = a^2 + b^2$. When $C$ is bigger than $90^\circ$, $\cos C$ is negative, the correction adds, and $c$ is longer than Pythagoras would say; when $C$ is smaller, $c$ is shorter. That's exactly what your intuition says should happen as you open or close a hinge.

**Why it's true (vector version).** Put $C$ at the origin, with side $b$ along the x-axis to $(b, 0)$ and side $a$ at angle $C$ to $(a\cos C, a\sin C)$. Distance between the two ends:

$$
\begin{aligned}
c^2 &= (a\cos C - b)^2 + (a\sin C)^2 \\
&= a^2(\cos^2 C + \sin^2 C) - 2ab\cos C + b^2 \\
&= a^2 + b^2 - 2ab\cos C
\end{aligned}
$$

The Pythagorean identity did the heavy lifting.

#### Two uses

- **SAS** (two sides and the angle between): plug in directly to get the third side.
- **SSS** (three sides): rearrange to find any angle:

$$
\cos C = \frac{a^2 + b^2 - c^2}{2ab}
$$

Using `acos` here is safe in a way `asin` isn't: arccos returns $0^\circ$ to $180^\circ$, which is exactly the range of possible triangle angles, so there's no ambiguous case.

#### Worked example: a hiking detour

You hike 7 km on one trail, then turn so that the angle between the two legs at the junction is $60^\circ$, and hike 9 km. How far are you from the start, in a straight line?

1. $c^2 = 7^2 + 9^2 - 2(7)(9)\cos 60^\circ = 49 + 81 - 63 = 67$.
2. $c = \sqrt{67} \approx 8.19\ \text{km}$.
3. Sanity check: the answer must be less than $7 + 9 = 16$ (the triangle inequality) and more than $9 - 7 = 2$. A $60^\circ$ angle is a fairly tight turn, so 8.19 is plausible.

#### Worked example: SSS angles

A triangle has sides 5, 6 and 7. Find its largest angle.

1. The largest angle faces the longest side (7), so call that $C$.
2. $\cos C = (5^2 + 6^2 - 7^2)/(2 \cdot 5 \cdot 6) = 12/60 = 0.2$.
3. $C = \arccos(0.2) \approx 78.46^\circ$. Under $90^\circ$, so this is an acute triangle.

```python
import math

def side_sas(a, b, C_deg):
    return math.sqrt(a*a + b*b - 2*a*b*math.cos(math.radians(C_deg)))

def angle_sss(a, b, c):
    """Angle opposite side c, in degrees."""
    cosC = (a*a + b*b - c*c) / (2*a*b)
    return math.degrees(math.acos(max(-1.0, min(1.0, cosC))))

print(round(side_sas(7, 9, 60), 3))
print(round(angle_sss(5, 6, 7), 2))
angles = [angle_sss(6, 7, 5), angle_sss(5, 7, 6), angle_sss(5, 6, 7)]
print([round(t, 2) for t in angles], round(sum(angles), 10))
```

```text
8.185
78.46
[44.42, 57.12, 78.46] 180.0
```

The last line is a free check: the three angles found independently add to exactly $180^\circ$.

> **Try It Yourself (6 mins):** Two ships leave port at the same time. One sails 12 km on a bearing of $040^\circ$, the other 15 km on a bearing of $115^\circ$. How far apart are they? (Hint: the angle between them at the port is the difference of the bearings.) Check with `side_sas`.

---

### 16. Solving Any Triangle: A Decision Tree

#### Why it matters

You now have four tools: angle sum, SOH-CAH-TOA, the law of sines and the law of cosines. The skill isn't knowing them; it's knowing **which one to reach for first**. Every triangle has six measurements (three sides, three angles). If you know three of them, including at least one side, you can find the rest.

#### The decision tree

```mermaid
flowchart TD
    S["What do you know? (3 parts, at least 1 side)"] --> R{"Right angle?"}
    R -- yes --> SOH["SOH-CAH-TOA + Pythagoras"]
    R -- no --> K{"Which three?"}
    K -- "SSS" --> C1["Law of cosines for one angle"]
    K -- "SAS" --> C2["Law of cosines for the third side"]
    K -- "ASA or AAS" --> S1["Angle sum, then law of sines"]
    K -- "SSA" --> S2["Law of sines; check for 0, 1 or 2 triangles"]
    K -- "AAA" --> X["Shape only: no unique size"]
    C1 --> F["Finish: law of cosines again, or angle sum"]
    C2 --> F
```

A few notes on the branches:

- **SSS and SAS:** after the first law-of-cosines step, you could switch to the law of sines for a second angle, but then you'd inherit the `asin` ambiguity. Using the law of cosines for the second angle (then angle sum for the third) avoids it.
- **AAA:** three angles fix the *shape* (similar triangles) but not the size. A $30$-$60$-$90$ triangle can be a centimeter or a kilometer across. You need at least one length.
- **SSA:** the only case that can have two answers. Always check.

> **Try It Yourself (8 mins):** For each, name the case (SSS, SAS, ASA, AAS, SSA, AAA) and the first tool you'd use, then solve: (a) $a = 8$, $b = 11$, $C = 120^\circ$; (b) $A = 50^\circ$, $B = 70^\circ$, $c = 12$; (c) $a = 4$, $b = 5$, $c = 10$. One of these has no solution: which, and why?

---

### 17. Area Formulas: Half ab sin C, and Heron

#### Why it matters

Land parcels, solar panel coverage, the polygon a game uses for collision, the cross-section of a beam: areas of irregular shapes come up constantly, and almost every irregular shape can be chopped into triangles. Two formulas cover nearly every triangle you'll meet, and neither needs a right angle or a height you can't measure.

#### The SAS area formula

You know "half base times height." Take side $a$ as the base; the height from the opposite corner is then $b\sin C$ (SOH-CAH-TOA in the right triangle that height creates). So:

$$
\text{Area} = \tfrac12 ab\sin C
$$

**Half the product of two sides times the sine of the angle between them.** It's maximized when $C = 90^\circ$ (sine is 1), which matches intuition: a hinge with two fixed-length arms encloses the most area when it's square.

#### Heron's formula (three sides, no angles)

If you only have the three sides, compute the **semi-perimeter** $s = (a + b + c)/2$, then:

$$
\text{Area} = \sqrt{s(s - a)(s - b)(s - c)}
$$

It's named after Heron of Alexandria, who lived in the first century CE. You can derive it from the SAS formula and the law of cosines with some patient algebra; the *Pro Enough* version is to trust it and check it once numerically.

#### Worked example: a triangular garden bed

A garden bed has sides 7 m, 8 m and 9 m.

1. $s = (7 + 8 + 9)/2 = 12$.
2. Area $= \sqrt{12(12 - 7)(12 - 8)(12 - 9)} = \sqrt{12 \cdot 5 \cdot 4 \cdot 3} = \sqrt{720} \approx 26.83\ \text{m}^2$.

Cross-check with the SAS formula: find one angle with the law of cosines, $\cos C = (7^2 + 8^2 - 9^2)/(2\cdot 7\cdot 8) = 32/112 = 0.2857$, so $\sin C = \sqrt{1 - 0.2857^2} = 0.9583$, and $\tfrac12(7)(8)(0.9583) = 26.83$. Same answer.

#### Bonus: any polygon from its corners

For a polygon whose corners you know as coordinates (from a GPS walk, a CAD drawing, or a game level), the **shoelace formula** splits it into triangles from the origin automatically:

$$
\text{Area} = \tfrac12 \left| \sum_{i} (x_i y_{i+1} - x_{i+1} y_i) \right|
$$

with the last corner wrapping back to the first. Each term is twice the signed area of a triangle with one corner at the origin (it's a 2D cross product, Section 19).

```python
import math

def heron(a, b, c):
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def shoelace(pts):
    n = len(pts)
    return abs(sum(pts[i][0] * pts[(i+1) % n][1] - pts[(i+1) % n][0] * pts[i][1]
                   for i in range(n))) / 2

print(round(heron(7, 8, 9), 2))
print(round(0.5 * 7 * 9 * math.sin(math.radians(60)), 2))
# A triangle with sides 7, 8, 9 placed with coordinates:
C = math.acos(32 / 112)
print(round(shoelace([(0, 0), (7, 0), (8 * math.cos(C), 8 * math.sin(C))]), 2))
print(shoelace([(0, 0), (4, 0), (4, 3), (0, 3)]))        # a 4 x 3 rectangle
```

```text
26.83
27.28
26.83
12.0
```

> **Try It Yourself (6 mins):** (a) Find the area of a triangle with sides 13, 14, 15 using Heron's formula (it comes out to a whole number). (b) A parallelogram has sides 6 and 10 with a $35^\circ$ angle between them. What's its area? (Hint: two triangles.) (c) Use `shoelace` on the pentagon $(0,0), (4,0), (5,3), (2,5), (-1,3)$.

---

### 18. Vectors and Components

#### Why it matters

Velocities, forces, displacements, wind, a character's movement direction in a game: anything with a **size and a direction** is a vector. Trig is how you move between the two ways of describing one: "50 newtons at $30^\circ$" (magnitude and direction) and "43.3 newtons right, 25 newtons up" (components). Engineers flip between those views all day.

#### Two descriptions of the same arrow

A 2D vector $\vb{v}$ can be written as **components** $(v_x, v_y)$ or in **polar form** as a length $|\vb{v}|$ and an angle $\theta$ from the positive x-axis. The right triangle formed by the arrow and its components gives the conversions:

$$
\begin{aligned}
v_x &= |\vb{v}|\cos\theta, & v_y &= |\vb{v}|\sin\theta \\
|\vb{v}| &= \sqrt{v_x^2 + v_y^2}, & \theta &= \operatorname{atan2}(v_y, v_x)
\end{aligned}
$$

Notice `atan2` again (Section 12): it's the correct way back from components to an angle.

#### Why components are the useful form

Vectors **add component by component**. That's hard to do with magnitudes and angles directly, but trivial with components. The standard recipe for combining forces, velocities or displacements:

1. Break each vector into components (cos and sin).
2. Add all the x's; add all the y's.
3. Convert the total back to a magnitude and angle (Pythagoras and atan2).

#### Worked example: a boat in a current

A boat heads due north at $10\ \text{km/h}$ through the water, and the river flows east at $3\ \text{km/h}$. What's the boat's actual velocity over the ground?

1. Put east along $+x$ and north along $+y$. Boat: $(0, 10)$. Current: $(3, 0)$.
2. Sum: $(3, 10)$.
3. Speed: $\sqrt{3^2 + 10^2} = \sqrt{109} \approx 10.44\ \text{km/h}$.
4. Direction: the angle east of north is $\arctan(3/10) \approx 16.7^\circ$. As a compass **bearing** (measured clockwise from north, Section 30), that's about $017^\circ$.

#### Worked example: a force at an angle

You pull a sled with a rope at $30^\circ$ above horizontal with a force of $50\ \text{N}$. Only the horizontal part moves the sled forward; the vertical part slightly lifts it.

- Horizontal: $50\cos 30^\circ = 43.30\ \text{N}$.
- Vertical: $50\sin 30^\circ = 25.00\ \text{N}$.

That's why a lower rope angle pulls more efficiently (more of the force goes forward), and why the *Pro Enough Guide to Physics* spends so much time on components.

```python
import numpy as np

boat = np.array([0.0, 10.0])
current = np.array([3.0, 0.0])
v = boat + current
speed = np.linalg.norm(v)
bearing = np.degrees(np.arctan2(v[0], v[1])) % 360   # note (x, y) swapped: clockwise from north
print(f"ground velocity {v}, speed {speed:.2f} km/h, bearing {bearing:.1f} deg")

F = 50 * np.array([np.cos(np.radians(30)), np.sin(np.radians(30))])
print(F.round(2))
```

```text
ground velocity [ 3. 10.], speed 10.44 km/h, bearing 16.7 deg
[43.3 25. ]
```

The `arctan2(x, y)` swap on the bearing line isn't a bug: compass bearings start at north (the y-axis) and go clockwise, which is the mirror image of math angles. Section 30 makes this a rule.

> **Try It Yourself (6 mins):** Three people pull on a ring: $40\ \text{N}$ at $0^\circ$, $30\ \text{N}$ at $90^\circ$ and $35\ \text{N}$ at $210^\circ$. Find the total force (magnitude and direction) by hand with components, then with NumPy.

---

### 19. The Dot Product: Measuring Angles Between Things

#### Why it matters

The **dot product** is the most useful single operation on vectors. It answers "how much do these two directions agree?", which is how a game decides if an enemy is in front of you, how a 3D renderer shades a surface, how physics computes work, and how search engines and language models compare meanings (cosine similarity, the same formula in many more dimensions).

#### Two formulas, one quantity

The dot product of $\vb{a} = (a_x, a_y)$ and $\vb{b} = (b_x, b_y)$ has an **algebraic** form and a **geometric** form:

$$
\vb{a}\cdot\vb{b} = a_x b_x + a_y b_y = |\vb{a}|\,|\vb{b}|\cos\theta
$$

where $\theta$ is the angle between them. The algebraic form is easy to compute; the geometric form tells you what it *means*. Setting them equal lets you find the angle between any two vectors:

$$
\cos\theta = \frac{\vb{a}\cdot\vb{b}}{|\vb{a}|\,|\vb{b}|}
$$

(The two forms agree because of the law of cosines: apply it to the triangle with sides $\vb{a}$, $\vb{b}$ and $\vb{a} - \vb{b}$, expand, and the dot product appears.)

#### Reading the sign

| $\vb{a}\cdot\vb{b}$ | Angle | Meaning |
|---|---|---|
| positive | less than $90^\circ$ | roughly the same direction ("in front") |
| zero | exactly $90^\circ$ | perpendicular |
| negative | more than $90^\circ$ | roughly opposite ("behind") |

#### Worked example: the angle between two vectors

$\vb{a} = (3, 4)$, $\vb{b} = (4, -1)$.

1. Dot: $3\cdot 4 + 4\cdot(-1) = 8$.
2. Lengths: $|\vb{a}| = 5$, $|\vb{b}| = \sqrt{17} \approx 4.123$.
3. $\cos\theta = 8/(5 \cdot 4.123) = 0.3881$, so $\theta \approx 67.17^\circ$.

#### Three everyday uses

- **Projection.** The component of $\vb{a}$ along a direction $\vb{u}$ (a **unit vector**, length 1) is $\vb{a}\cdot\vb{u}$. Example: how much of the wind is a headwind.
- **Work.** In physics, work is $W = \vb{F}\cdot\vb{d}$: force times displacement, counting only the part of the force along the motion. The sled from Section 18 pulled 10 m does $50 \cdot 10 \cdot \cos 30^\circ = 433\ \text{J}$ of work.
- **Lighting.** A surface facing a light is bright; tilted away it's dim. Classic **Lambertian** shading sets brightness to $\max(0, \vb{n}\cdot\vb{l})$, where $\vb{n}$ is the surface normal and $\vb{l}$ the direction to the light, both unit vectors. That's $\cos\theta$, clipped at zero.

#### Its sibling: the cross product

In 3D, the **cross product** $\vb{a}\times\vb{b}$ is a vector perpendicular to both, with length $|\vb{a}|\,|\vb{b}|\sin\theta$ (the area of the parallelogram they span). In 2D, people use its single z-component, $a_x b_y - a_y b_x$, as a **left-or-right test**: positive means $\vb{b}$ is counterclockwise (to the left) of $\vb{a}$, negative means clockwise. Dot tells you front or back; cross tells you left or right. Together they locate anything relative to a facing direction.

```python
import numpy as np

a, b = np.array([3.0, 4.0]), np.array([4.0, -1.0])
cos_t = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print("angle:", round(np.degrees(np.arccos(np.clip(cos_t, -1, 1))), 2))

facing = np.array([1.0, 0.0])                  # player looks along +x
for name, to_enemy in [("ahead-left", (5, 2)), ("behind-right", (-3, -1))]:
    e = np.array(to_enemy, dtype=float)
    front = "front" if facing @ e > 0 else "behind"
    side = "left" if facing[0]*e[1] - facing[1]*e[0] > 0 else "right"
    print(name, "->", front, side)
```

```text
angle: 67.17
ahead-left -> front left
behind-right -> behind right
```

> **Try It Yourself (6 mins):** (a) Show that $(2, 5)$ and $(5, -2)$ are perpendicular. (b) Find the angle between $(1, 2, 2)$ and $(2, -1, 2)$ in 3D (the dot product works the same way with three components). (c) A security camera faces direction $(0, 1)$ and has a $90^\circ$ field of view. Is a point at offset $(3, 2)$ inside it? (Hint: inside means the angle to the facing direction is at most $45^\circ$, so compare $\cos\theta$ with $\cos 45^\circ$.)

---

### 20. Rotation Matrices in 2D and 3D

#### Why it matters

Every time a game character turns, a phone screen rotates, a drone banks, or a CAD model spins on screen, a **rotation matrix** does the work. It's the angle-addition formulas from Section 10 packaged into a grid of four numbers, and it's one of the most practical things trig gives you.

#### Deriving the 2D rotation

Take a point at distance $r$ from the origin at angle $\alpha$: $(x, y) = (r\cos\alpha, r\sin\alpha)$. Rotate it counterclockwise by $\theta$. Its new angle is $\alpha + \theta$, so:

$$
\begin{aligned}
x' &= r\cos(\alpha + \theta) = r\cos\alpha\cos\theta - r\sin\alpha\sin\theta = x\cos\theta - y\sin\theta \\
y' &= r\sin(\alpha + \theta) = r\sin\alpha\cos\theta + r\cos\alpha\sin\theta = x\sin\theta + y\cos\theta
\end{aligned}
$$

The sum formulas did all the work, and the $r$ and $\alpha$ disappeared. In matrix form:

$$
\begin{pmatrix} x' \\ y' \end{pmatrix} =
\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}
\begin{pmatrix} x \\ y \end{pmatrix}
$$

**Memory check:** rotate $(1, 0)$ by $90^\circ$; it should land on $(0, 1)$. The first column of the matrix is where $(1, 0)$ goes: $(\cos 90^\circ, \sin 90^\circ) = (0, 1)$. Correct.

![Left: the vector (3, 1) in blue rotated 40 degrees counterclockwise to (1.66, 2.69) in red. Right: an arrow-shaped game sprite drawn at 0, 60 and 150 degrees around its center](figures/fig09_rotation.svg)

*Figure 9. Left: one vector rotated by $40^\circ$. Right: the same matrix applied to every corner of a sprite turns the whole shape.*

#### Worked example

Rotate $(3, 1)$ by $40^\circ$. With $\cos 40^\circ = 0.7660$, $\sin 40^\circ = 0.6428$:

- $x' = 3(0.7660) - 1(0.6428) = 1.655$
- $y' = 3(0.6428) + 1(0.7660) = 2.694$

Check: the length should be unchanged. $\sqrt{3^2 + 1^2} = 3.162$ and $\sqrt{1.655^2 + 2.694^2} = 3.162$. Rotations never stretch.

#### Rotating about a point other than the origin

The matrix always rotates about the origin. To spin a sprite about its own center $\vb{c}$: **translate** so the center is at the origin, **rotate**, **translate back**: $\vb{p}' = R(\vb{p} - \vb{c}) + \vb{c}$. Game engines hide this inside a "transform," but it's exactly this.

#### Properties worth knowing

- **Undo = transpose.** Rotating by $-\theta$ flips the signs of the sines, which is the same as swapping rows and columns: $R(-\theta) = R(\theta)^T$. So $R^T R = I$; matrices with this property are called **orthogonal**.
- **Combine = multiply.** $R(\alpha)R(\beta) = R(\alpha + \beta)$. Multiply the matrices out and you'll find the sum formulas again.

#### 3D: one matrix per axis

In 3D you rotate *about an axis*. Rotation about the $z$-axis is the 2D matrix with $z$ left alone; the others follow the same pattern:

$$
R_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix},
\quad
R_x(\theta) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{pmatrix}
$$

$$
R_y(\theta) = \begin{pmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{pmatrix}
$$

(Notice the minus sign moves in $R_y$; that keeps every rotation counterclockwise when you look down the axis toward the origin.)

> [!CAUTION]
> **Order matters in 3D.** Rotating $90^\circ$ about $x$ then $90^\circ$ about $z$ gives a different result from the reverse order. Try it with a book. Aircraft and drones describe orientation with **yaw, pitch and roll** applied in a fixed order, and when two of those axes line up, you lose a degree of freedom: that's **gimbal lock**. Games and flight software usually store orientation as **quaternions** to avoid it, converting to matrices only for drawing.

```python
import numpy as np

def R2(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])

def Rx(deg):
    t = np.radians(deg)
    return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])

def Rz(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])

print((R2(40) @ [3, 1]).round(3))
print(np.allclose(R2(25) @ R2(15), R2(40)), np.allclose(R2(40).T @ R2(40), np.eye(2)))
p = np.array([1.0, 0.0, 0.0])
print("x then z:", (Rz(90) @ Rx(90) @ p).round(3), " z then x:", (Rx(90) @ Rz(90) @ p).round(3))
```

```text
[1.655 2.694]
True True
x then z: [0. 1. 0.]  z then x: [0. 0. 1.]
```

The matrix nearest the vector acts first: `Rz @ Rx @ p` means "rotate about $x$, then about $z$."

> **Try It Yourself (8 mins):** (a) By hand, rotate $(2, 0)$ by $120^\circ$ about the origin. (b) Rotate the point $(5, 3)$ by $90^\circ$ about the center $(4, 2)$. (c) Multiply $R(\alpha)R(\beta)$ symbolically with SymPy (`sp.Matrix`) and `sp.simplify` the result to confirm it equals $R(\alpha + \beta)$.

---

### 21. Polar Coordinates

#### Why it matters

Some things are naturally described by **distance and direction from a center** rather than by left-right and up-down: a radar or lidar sweep, a robot's sensor ring, a planet's orbit, a microphone's pickup pattern, the spiral arm of a galaxy. **Polar coordinates** are trig's native coordinate system, and switching to them can turn an ugly equation into a one-liner.

#### The conversions

A point is written $(r, \theta)$: distance $r$ from the origin (the **pole**) and angle $\theta$ from the positive x-axis.

![Left: a point at distance r and angle theta from the origin, with x equals r cos theta and y equals r sin theta drawn as dashed legs. Right: a six-petaled rose curve r equals absolute value of cos 3 theta on a polar grid](figures/fig10_polar.svg)

*Figure 10. Left: polar and Cartesian coordinates of the same point. Right: a curve that is simple in polar form but painful in x and y.*

$$
\begin{aligned}
x &= r\cos\theta, & y &= r\sin\theta \\
r &= \sqrt{x^2 + y^2}, & \theta &= \operatorname{atan2}(y, x)
\end{aligned}
$$

These are the vector conversions from Section 18 under a different name.

#### Worked example

Convert $(-3, 3)$ to polar.

1. $r = \sqrt{9 + 9} = \sqrt{18} = 3\sqrt2 \approx 4.243$.
2. $\theta = \operatorname{atan2}(3, -3) = 135^\circ$ (quadrant II; plain $\arctan(3/-3) = -45^\circ$ would be wrong).

And back: $x = 4.243\cos 135^\circ = -3$, $y = 4.243\sin 135^\circ = 3$.

#### Curves that love polar form

| Polar equation | Shape |
|---|---|
| $r = 2$ | circle of radius 2 |
| $\theta = \pi/4$ | a line through the origin at $45^\circ$ |
| $r = \theta$ | Archimedean spiral (like a rolled carpet or a vinyl record groove) |
| $r = \cos 3\theta$ | three-petal rose |
| $r = 1 + \cos\theta$ | cardioid, the heart shape of a cardioid microphone's pickup pattern |

#### Worked example: a lidar scan

A spinning 2D lidar on a robot reports readings as (angle, distance) pairs. To draw them on a map, convert every reading to $(x, y)$ in the robot's frame, then rotate and translate by the robot's own pose (Section 20):

```python
import numpy as np

angles_deg = np.array([0, 45, 90, 135, 180])
ranges_m = np.array([2.0, 2.83, 2.0, 2.83, 2.0])     # a robot in a 4 x 4 m room
x = ranges_m * np.cos(np.radians(angles_deg))
y = ranges_m * np.sin(np.radians(angles_deg))
for a, xi, yi in zip(angles_deg, x, y):
    print(f"{a:3d} deg -> ({xi:+.2f}, {yi:+.2f})")
r, th = np.hypot(-3, 3), np.degrees(np.arctan2(3, -3))
print(f"(-3, 3) -> r = {r:.3f}, theta = {th:.0f} deg")
```

```text
  0 deg -> (+2.00, +0.00)
 45 deg -> (+2.00, +2.00)
 90 deg -> (+0.00, +2.00)
135 deg -> (-2.00, +2.00)
180 deg -> (-2.00, +0.00)
(-3, 3) -> r = 4.243, theta = 135 deg
```

The points trace the walls and corners of the room around the robot, which is exactly what a mapping algorithm starts from.

> **Try It Yourself (6 mins):** (a) Convert $(0, -5)$ and $(1, -\sqrt3)$ to polar by hand. (b) Convert $(4, 210^\circ)$ to Cartesian. (c) In Python, plot the cardioid $r = 1 + \cos\theta$ by converting to $x, y$ and using `plt.plot(x, y)` with `plt.axis("equal")`.

---

## Part 4: The Secret Engine: Complex Numbers and Waves

### 22. Complex Numbers as Arrows

#### Why it matters

Complex numbers have a terrible name. There's nothing "imaginary" about them in practice: they're just a compact way to store **a 2D arrow** in a single number, with a multiplication rule that **rotates**. Electrical engineers use them for every AC circuit, audio and radio engineers for every filter, and physicists for every wave. They're also the shortest path to understanding why trig identities exist at all.

#### The idea

Define $i$ as a number with $i^2 = -1$. A **complex number** is $z = a + bi$, where $a$ is the **real part** and $b$ the **imaginary part**. Plot it as the point $(a, b)$ on the **complex plane**: real axis horizontal, imaginary axis vertical. Now it's a vector, and everything from Sections 18 and 21 applies:

$$
|z| = \sqrt{a^2 + b^2}, \qquad \arg z = \operatorname{atan2}(b, a), \qquad z = |z|(\cos\theta + i\sin\theta)
$$

$|z|$ is the **modulus** (length) and $\arg z$ the **argument** (angle). The last form is **polar form**.

#### Multiplication rotates

Here's the magic. Multiply $z = a + bi$ by $i$:

$$
i(a + bi) = ai + bi^2 = -b + ai
$$

The point $(a, b)$ became $(-b, a)$. That's exactly a $90^\circ$ counterclockwise rotation (compare the rotation matrix in Section 20 with $\theta = 90^\circ$). Multiplying by $i$ twice rotates $180^\circ$, which is multiplying by $-1$. So $i^2 = -1$ isn't mysterious: **two quarter turns make a half turn.**

In general, when you multiply two complex numbers in polar form, **lengths multiply and angles add**:

$$
|z_1 z_2| = |z_1|\,|z_2|, \qquad \arg(z_1 z_2) = \arg z_1 + \arg z_2
$$

That's the rotation matrix and the angle-addition formulas, compressed into ordinary multiplication.

#### Worked example

Multiply $z_1 = 1 + i$ and $z_2 = \sqrt3 + i$.

- **Rectangular:** $(1 + i)(\sqrt3 + i) = \sqrt3 + i + \sqrt3 i + i^2 = (\sqrt3 - 1) + (\sqrt3 + 1)i \approx 0.732 + 2.732i$.
- **Polar:** $z_1$ has length $\sqrt2$ at $45^\circ$; $z_2$ has length $2$ at $30^\circ$. Product: length $2\sqrt2 \approx 2.828$ at $75^\circ$.
- **Agree?** $2.828\cos 75^\circ = 0.732$ and $2.828\sin 75^\circ = 2.732$. Yes.

Python has complex numbers built in; it writes $i$ as `j`, the electrical engineering convention (since $i$ means current):

```python
import cmath, math

z1, z2 = 1 + 1j, math.sqrt(3) + 1j
p = z1 * z2
print(p)
print(round(abs(p), 3), round(math.degrees(cmath.phase(p)), 1))
print(cmath.rect(2, math.radians(30)))          # build from length and angle
print((3 + 1j) * cmath.exp(1j * math.radians(40)))  # rotate (3, 1) by 40 degrees
```

```text
(0.7320508075688772+2.732050807568877j)
2.828 75.0
(1.7320508075688774+0.9999999999999999j)
(1.655345719670395+2.6944072721785957j)
```

The last line rotates $(3, 1)$ by $40^\circ$ with one multiplication and matches the rotation matrix result from Section 20. The `cmath.exp(1j * angle)` part is the subject of the next section.

> **Try It Yourself (6 mins):** (a) Compute $(2 + 3i)(1 - i)$ by hand, then check in Python. (b) What do you get by multiplying any $z$ by $\cos 90^\circ + i\sin 90^\circ$? (c) Find $|3 - 4i|$ and $\arg(3 - 4i)$ in degrees. (d) What is $i^{4}$? $i^{2027}$? (Hint: quarter turns.)

---

### 23. Euler's Formula: Where the Identities Come From

#### Why it matters

**Euler's formula** connects the exponential function, the unit circle, sine and cosine in a single line. It's the engine under phasors, Fourier analysis, quantum mechanics, signal processing and control systems. For a trig student, its most immediate gift is practical: **you can rebuild any angle-sum identity in one line**, so there's nothing left to memorize.

#### The formula

$$
e^{i\theta} = \cos\theta + i\sin\theta
$$

Read it geometrically: $e^{i\theta}$ is **the point on the unit circle at angle $\theta$**, written as a complex number. As $\theta$ grows, $e^{i\theta}$ walks around the circle. Every picture in this guide so far has secretly been this one.

![The unit circle in the complex plane with e to the i theta drawn as a blue arrow at angle theta, and i times e to the i theta as a red arrow 90 degrees further around](figures/fig11_complex.svg)

*Figure 11. $e^{i\theta}$ lives on the unit circle. Multiplying by $i$ turns it another $90^\circ$.*

**Why should it be true?** The engineer's version: the exponential function is defined by "the rate of change is proportional to the value." For $e^{i\theta}$, the rate of change with respect to $\theta$ is $i$ times the current value, and multiplying by $i$ is a $90^\circ$ turn. A point whose velocity is always perpendicular to its position, with the same length, moves around a circle at unit speed. Starting at $1$ (since $e^0 = 1$), after time $\theta$ it's at angle $\theta$. A rigorous proof compares the power series of $e^x$, $\cos x$ and $\sin x$; the *Pro Enough Guide to Calculus* walks through it.

Set $\theta = \pi$ and you get the famous $e^{i\pi} = -1$: half a turn around the circle lands on $-1$.

#### The one-line identity factory

Because exponents add when you multiply, $e^{i(A + B)} = e^{iA}e^{iB}$. Expand both sides:

$$
\begin{aligned}
\cos(A + B) + i\sin(A + B) &= (\cos A + i\sin A)(\cos B + i\sin B) \\
&= (\cos A\cos B - \sin A\sin B) + i(\sin A\cos B + \cos A\sin B)
\end{aligned}
$$

Match real parts and imaginary parts, and **both** sum formulas appear at once. Set $B = A$ for the double-angle formulas. That's the derivation from Section 10 without any geometry.

#### Two more consequences

**De Moivre's formula:** $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$, since $(e^{i\theta})^n = e^{in\theta}$. Expand the left side with the binomial theorem to get multiple-angle formulas like $\cos 3\theta$ for free.

**Sine and cosine as exponentials.** Add and subtract $e^{i\theta}$ and $e^{-i\theta}$:

$$
\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}, \qquad \sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}
$$

A cosine wave is two arrows spinning in opposite directions; their imaginary parts cancel and their real parts add. That's the key idea behind the negative frequencies you'll see in any FFT output.

```python
import numpy as np

theta = np.linspace(0, 2 * np.pi, 7)
z = np.exp(1j * theta)
print(np.allclose(z.real, np.cos(theta)), np.allclose(z.imag, np.sin(theta)))
print(np.round(np.exp(1j * np.pi), 12))
A, B = 0.7, 1.9
lhs = np.exp(1j * (A + B))
rhs = np.exp(1j * A) * np.exp(1j * B)
print(np.isclose(lhs, rhs), round(lhs.real, 6), round(np.cos(A)*np.cos(B) - np.sin(A)*np.sin(B), 6))
```

```text
True True
(-1+0j)
True -0.856889 -0.856889
```

> **Try It Yourself (8 mins):** (a) Use $e^{i(A - B)} = e^{iA}e^{-iB}$ to derive $\cos(A - B)$ and $\sin(A - B)$. (b) Use De Moivre with $n = 2$ to rederive both double-angle formulas. (c) Using the exponential form of cosine, show that $\cos^2\theta = \tfrac12(1 + \cos 2\theta)$.

---

### 24. Adding Sinusoids with Phasors

#### Why it matters

Two waves of the **same frequency** added together always make another wave of that frequency, just with a new amplitude and phase. That single fact runs AC circuit analysis, antenna arrays, noise-canceling headphones and the interference patterns of light. The trick for doing the addition without pages of identities is the **phasor**: represent each wave by a complex number and just add the arrows.

#### The idea

A sinusoid $A\cos(\omega t + \phi)$ is the real part of $Ae^{i\phi}e^{i\omega t}$. The $e^{i\omega t}$ part spins at the same rate for every wave of frequency $\omega$, so it carries no information when you compare waves. Strip it off, and each wave becomes a fixed complex number $Ae^{i\phi}$: its **phasor**, an arrow whose length is the amplitude and whose angle is the phase. Adding waves is adding arrows.

#### The workhorse identity

Any combination of a cosine and a sine of the same frequency collapses to one shifted cosine:

$$
a\cos\omega t + b\sin\omega t = R\cos(\omega t - \varphi), \quad R = \sqrt{a^2 + b^2}, \quad \varphi = \operatorname{atan2}(b, a)
$$

You can verify it by expanding the right side with the cosine difference formula: $R\cos\varphi = a$ and $R\sin\varphi = b$, which is just the polar form of the point $(a, b)$.

#### Worked example

Simplify $3\cos t + 4\sin t$.

1. $R = \sqrt{3^2 + 4^2} = 5$.
2. $\varphi = \operatorname{atan2}(4, 3) = 53.13^\circ = 0.9273$ rad.
3. So $3\cos t + 4\sin t = 5\cos(t - 53.13^\circ)$.

The peak is 5, not $3 + 4 = 7$, because the two waves peak at different times.

![Three waves: 3 cos t in blue, 4 sin t in green, and their sum in red, which is a single sinusoid of amplitude 5 that peaks at about 53 degrees](figures/fig12_phasor.svg)

*Figure 12. Two same-frequency waves add to one wave of the same frequency. Amplitudes add like vectors, not like numbers.*

**As phasors:** $3\cos t$ is the arrow $3$ (angle 0). $4\sin t = 4\cos(t - 90^\circ)$ is the arrow $4e^{-i\pi/2} = -4i$. Sum: $3 - 4i$, with length 5 and angle $-53.13^\circ$, so the result is $5\cos(t - 53.13^\circ)$. Same answer, no identities.

```python
import numpy as np

phasor = 3 + 4 * np.exp(-1j * np.pi / 2)      # 3 cos t + 4 sin t
R, phi = abs(phasor), np.angle(phasor)
print(round(R, 4), round(np.degrees(phi), 2))
t = np.linspace(0, 10, 1001)
print(np.allclose(3*np.cos(t) + 4*np.sin(t), R*np.cos(t + phi)))
```

```text
5.0 -53.13
True
```

> **Try It Yourself (6 mins):** (a) Write $\cos t - \sqrt3\sin t$ as $R\cos(t - \varphi)$. (b) Two speakers play the same 1 kHz tone with amplitudes 1 and 0.5 and a $120^\circ$ phase difference. What's the amplitude of the sum? Use phasors by hand, then check numerically.

---

### 25. Sound, Beats and a First Taste of Fourier

#### Why it matters

A pure tone is a sinusoid. Every other sound (a voice, a guitar chord, a drum hit) is many sinusoids added together. Understanding what happens when you add waves of **different** frequencies explains why slightly out-of-tune strings "wobble," how tuners work, and opens the door to **Fourier analysis**, one of the most important ideas in engineering.

#### Beats

Add two equal-amplitude waves at close frequencies $f_1$ and $f_2$. The sum-to-product identity (from adding the sine sum and difference formulas) rewrites the sum as a product:

$$
\sin a + \sin b = 2\sin\frac{a + b}{2}\cos\frac{a - b}{2}
$$

With $a = 2\pi f_1 t$ and $b = 2\pi f_2 t$, that's a tone at the **average** frequency, multiplied by a slowly varying envelope. The loudness peaks whenever the envelope's size is largest, which happens $|f_1 - f_2|$ times per second: the **beat frequency**.

![A 440 hertz and a 444 hertz sine wave added together over half a second, shown as a fast blue oscillation inside a red envelope that swells and fades four times per second](figures/fig13_beats.svg)

*Figure 13. 440 Hz plus 444 Hz: the ear hears roughly 442 Hz getting louder and softer 4 times per second.*

Musicians tune by ear this way: as two strings approach the same pitch, the beats slow down and vanish. Example: 440 Hz and 444 Hz produce $444 - 440 = 4$ beats per second.

#### Fourier: any repeating shape is a sum of sinusoids

In the early 1800s, Joseph Fourier, working on heat flow, claimed that any periodic function could be built from sines and cosines of a base frequency and its whole-number multiples (**harmonics**). For a square wave that swings between $-1$ and $+1$:

$$
\text{square}(x) = \frac{4}{\pi}\left(\sin x + \frac{\sin 3x}{3} + \frac{\sin 5x}{5} + \cdots\right)
$$

![Partial Fourier sums of a square wave with 1, 3 and 25 terms, each getting closer to the gray square wave, with ripples near the jumps](figures/fig14_fourier.svg)

*Figure 14. More terms make a better square. The ripples next to the jumps never fully go away; their overshoot settles at about 9% of the jump (the Gibbs phenomenon).*

That's why a square wave sounds buzzier than a sine wave of the same pitch: it carries odd harmonics.

#### The FFT: finding the frequencies in a signal

The **Fast Fourier Transform** (FFT) runs Fourier's idea in reverse: give it samples of any signal and it tells you how much of each frequency is inside. It's in every audio analyzer, every phone, every Wi-Fi chip. NumPy has it:

```python
import numpy as np

fs = 8000                                  # samples per second
t = np.arange(fs) / fs                     # one second of time
x = np.sin(2*np.pi*440*t) + 0.5*np.sin(2*np.pi*660*t) + 0.2*np.sin(2*np.pi*1320*t)
spectrum = np.abs(np.fft.rfft(x)) / (len(x) / 2)      # amplitude per frequency
freqs = np.fft.rfftfreq(len(x), 1 / fs)
for k in np.argsort(spectrum)[-3:][::-1]:
    print(f"{freqs[k]:6.0f} Hz  amplitude {spectrum[k]:.2f}")
```

```text
   440 Hz  amplitude 1.00
   660 Hz  amplitude 0.50
  1320 Hz  amplitude 0.20
```

The FFT recovered every ingredient and its amplitude. (Real recordings are messier: frequencies that don't fall exactly on the FFT's grid "leak" into neighbors, which is why audio tools apply a **window** function first.) The *Pro Enough Guide to Calculus* and *Differential Equations* take Fourier much further.

> **Try It Yourself (8 mins):** (a) Two tuning forks at 256 Hz and 260 Hz sound together. What's the beat frequency? (b) Modify the FFT script to add a fourth tone at 445 Hz. Can the FFT separate 440 and 445 Hz with one second of data? What about with 0.1 s of data (`t = np.arange(fs // 10) / fs`)? The frequency resolution is 1 divided by the duration.

---

### 26. Trig on a Sphere: Great Circles and the Haversine

#### Why it matters

Earth is (nearly) a sphere, and on a sphere the "straight line" between two cities isn't straight on a flat map. Pilots, ship navigators, satellite engineers and anyone writing "find stores near me" code need **spherical trigonometry**. The good news is that you only need two formulas for most practical work.

#### Lines and triangles on a sphere

The shortest path between two points on a sphere runs along a **great circle**: a circle whose center is the center of the sphere (the equator and every meridian are great circles; other lines of latitude are not). A **spherical triangle** has three great-circle arcs as sides. Its sides are measured as **angles** at the sphere's center, and the actual distance is that angle (in radians) times the radius: $d = R\,c$, our old friend $s = r\theta$.

Spherical triangles break flat-geometry rules. Their angles add up to **more** than $180^\circ$. Walk from the North Pole down to the equator, turn $90^\circ$, walk a quarter of the way around the equator, turn $90^\circ$ and walk back to the pole: three right angles, $270^\circ$ total.

#### The spherical law of cosines

For a spherical triangle with sides $a, b, c$ (as angles) and the angle $C$ opposite side $c$:

$$
\cos c = \cos a\cos b + \sin a\sin b\cos C
$$

For small triangles it reduces to the flat law of cosines. Apply it to the triangle formed by the North Pole and two places at latitudes $\phi_1$, $\phi_2$ (sides $90^\circ - \phi_1$ and $90^\circ - \phi_2$ from the pole) with longitude difference $\Delta\lambda$ (the angle at the pole), and you get the central angle between the places:

$$
\cos c = \sin\phi_1\sin\phi_2 + \cos\phi_1\cos\phi_2\cos\Delta\lambda
$$

#### The haversine formula

That formula has a numerical problem: for nearby points, $\cos c$ is extremely close to 1, and `acos` of a number near 1 loses precision (the same problem as in Section 11). Navigators solved this long before computers with the **haversine**, $\operatorname{hav}\theta = \sin^2(\theta/2)$; the term was coined by the British navigation professor James Inman in 1835, and tables of it were standard at sea. Rewritten with haversines:

$$
\begin{aligned}
h &= \sin^2\frac{\Delta\phi}{2} + \cos\phi_1\cos\phi_2\sin^2\frac{\Delta\lambda}{2} \\
d &= 2R\arcsin\sqrt{h}
\end{aligned}
$$

It's well behaved for small distances, which is where most apps live. Use a mean Earth radius of $R \approx 6371\ \text{km}$.

#### The initial bearing

The compass direction you start out on (it changes along the way; a great circle isn't a constant-bearing path) is:

$$
\theta = \operatorname{atan2}\big(\sin\Delta\lambda\cos\phi_2,\ \cos\phi_1\sin\phi_2 - \sin\phi_1\cos\phi_2\cos\Delta\lambda\big)
$$

Section 31 uses both formulas on a real route.

> [!NOTE]
> **Earth isn't quite a sphere.** It bulges at the equator, and GPS uses an ellipsoid model called **WGS 84**. Spherical formulas are off by up to about half a percent, which is fine for "how far is that city" and not fine for surveying property lines. For high accuracy, use an ellipsoidal library such as `pyproj` (its `Geod` class) or GeographicLib.

> **Try It Yourself (5 mins):** Using the spherical law of cosines, find the great-circle distance between two points on the equator $90^\circ$ of longitude apart. Then check it against the shortcut: a quarter of Earth's circumference, $2\pi(6371)/4$.

---

## Part 5: Survey Your World (A Hands-On Project)

### 27. The Mission and the Kit

Time to use everything at once. Over the next seven sections you'll run one project, **Survey Your World**, that starts in your own backyard and ends with sound coming out of your speakers. Each section starts with a **problem**, sets up the triangle or circle hiding in it, solves it by hand, then checks it in Python. Keep all the scripts in one folder, `survey/`; by the end you'll have a small personal toolkit.

```mermaid
flowchart LR
    A["28. Tree height (clinometer)"] --> B["29. Tower across a river (triangulation)"]
    B --> C["30. Walk a loop (bearings, closure)"]
    C --> D["31. Fly between cities (great circle)"]
    D --> E["32. Rotate a sprite, aim a turret"]
    E --> F["33. Two-link robot arm (IK)"]
    F --> G["34. Synthesize a chord, hear beats"]
```

#### The kit

- **A phone with a clinometer app** (Section 2) to measure angles of elevation, and ideally a compass app for bearings.
- **A tape measure**, or a calibrated stride: walk 20 m along a measured line (a running track or a sports field), count your steps, and divide. Most people's stride is somewhere around 0.7 to 0.8 m.
- **A notebook.** Write down every raw measurement before you compute anything. Surveyors call it the **field book**, and it's how you find mistakes later.
- **Python** with NumPy and matplotlib.

#### How to measure an angle with a phone

Sight along the phone's long edge toward the target (the top of a tree, say) and read the angle. Take **three readings** and average them; small hand wobbles average out. Test your method first on something whose angle you know, such as a doorframe's top edge from a measured distance.

> [!CAUTION]
> **Survey safely and politely.** Measure in parks, your own yard, or public spaces where you're allowed to be. Don't step into traffic while looking at a screen, don't trespass to reach a baseline point, and don't aim cameras or instruments at people's windows. Everything in this project measures objects, not people.

> **Try It Yourself (10 mins):** Calibrate your stride over a known 20 m distance (three trips, then average). Then measure the angle of elevation to the top of a door from 3 m away, three times. Compute the door's height with Section 4's method and compare with a tape measure. Write your error in your field book; it's your instrument's personal accuracy.

---

### 28. How Tall Is That Tree?

**The problem:** You want the height of a tree (or a flagpole, or a building) without climbing it.

**The setup:** Stand a measured horizontal distance $d$ from the base. Measure the angle of elevation $\theta$ to the top. Your eye is at height $e$ above the ground, so the right triangle starts at eye level, not at your feet:

$$
H = e + d\tan\theta
$$

![Left: a person at distance d from a tree, sighting the top at angle theta above horizontal from eye height, with height H equals eye height plus d tan theta. Right: a baseline AB with angles alpha and beta measured to a distant landmark](figures/fig15_survey.svg)

*Figure 15. Left: tree height from one angle and one distance (Section 28). Right: triangulating a landmark from a measured baseline (Section 29).*

**Worked example:** $d = 20.0\ \text{m}$, $\theta = 38^\circ$, $e = 1.60\ \text{m}$.

$H = 1.60 + 20.0\tan 38^\circ = 1.60 + 20.0(0.7813) = 1.60 + 15.63 = 17.23\ \text{m}$.

#### How good is that number?

Real measurements have errors. How much does a $1^\circ$ error in $\theta$ change $H$? Recompute with $37^\circ$ and $39^\circ$, or use the slope of $\tan\theta$, which is $\sec^2\theta$ (per radian):

$$
\Delta H \approx d\sec^2\theta\,\Delta\theta = 20.0 \times 1.610 \times 0.01745 \approx 0.56\ \text{m per degree}
$$

The **relative** error in the triangle part, $d\tan\theta$, works out to $\Delta\theta/(\sin\theta\cos\theta) = 2\Delta\theta/\sin 2\theta$ (with $\Delta\theta$ in radians). It's smallest when $\sin 2\theta$ is biggest: at $\theta = 45^\circ$. **Field rule: step back until the angle is around $45^\circ$.** Steep angles (standing too close) blow up the error fast.

```python
import numpy as np

def tree_height(d, theta_deg, eye=1.60):
    return eye + d * np.tan(np.radians(theta_deg))

readings = [37.5, 38.0, 38.5]                    # three clinometer readings
theta = np.mean(readings)
H = tree_height(20.0, theta)
lo, hi = tree_height(20.0, theta - 1), tree_height(20.0, theta + 1)
print(f"H = {H:.2f} m  (range {lo:.2f} to {hi:.2f} m for +/- 1 deg)")
for t in (20, 45, 70, 80):
    rel = 2 * np.radians(1) / np.sin(np.radians(2 * t))
    print(f"at {t:2d} deg, 1 deg of error = {100 * rel:4.1f}% of the triangle height")
```

```text
H = 17.23 m  (range 16.67 to 17.80 m for +/- 1 deg)
at 20 deg, 1 deg of error =  5.4% of the triangle height
at 45 deg, 1 deg of error =  3.5% of the triangle height
at 70 deg, 1 deg of error =  5.4% of the triangle height
at 80 deg, 1 deg of error = 10.2% of the triangle height
```

**When you can't reach the base** (a hill, a fence, a river), measure the angle from two spots on a straight line toward the tree, a distance $s$ apart: $\alpha_1$ (closer, steeper) and $\alpha_2$ (farther). Then the height above eye level is $h = s/(\cot\alpha_2 - \cot\alpha_1)$. With $s = 15\ \text{m}$, $\alpha_1 = 30^\circ$, $\alpha_2 = 20^\circ$: $h = 15/(2.747 - 1.732) = 14.77\ \text{m}$.

> **Try It Yourself (15 mins):** Measure a real tree or building with both methods. Do they agree within your error estimate? If not, which measurement do you trust less, and why?

---

### 29. The Tower Across the River: Triangulation

**The problem:** There's a radio tower on the far side of a river. How far away is it, and how tall?

**The setup:** You can't pace to it, but you can lay out a **baseline** on your side. Mark points $A$ and $B$ a measured distance apart, and at each, measure the horizontal angle between the baseline and the tower (a compass app's bearings work: the angle is the difference of two bearings). Now you have a triangle with two angles and the side between them: **ASA**, a law-of-sines job (Section 16).

This is **triangulation**, and it's how countries were mapped for two centuries: chains of triangles stretched across continents, each sharing a side with the last, starting from one carefully measured baseline.

**Worked example:** baseline $AB = 50.0\ \text{m}$, angle at $A$: $\alpha = 72^\circ$, angle at $B$: $\beta = 65^\circ$.

1. Third angle at the tower: $T = 180^\circ - 72^\circ - 65^\circ = 43^\circ$.
2. Distance $A$ to tower (opposite $\beta$): $AT = 50.0\sin 65^\circ/\sin 43^\circ = 50.0(0.9063)/0.6820 = 66.45\ \text{m}$.
3. Perpendicular distance across: $AT\sin 72^\circ = 63.19\ \text{m}$.
4. **Height:** from $A$, the angle of elevation to the tower top is $12^\circ$, so it rises $66.45\tan 12^\circ = 14.12\ \text{m}$ above eye level (Section 28's formula, with the triangulated distance as $d$).

```python
import math

def triangulate(baseline, alpha_deg, beta_deg):
    a, b = math.radians(alpha_deg), math.radians(beta_deg)
    t = math.pi - a - b
    dist_A = baseline * math.sin(b) / math.sin(t)
    # coordinates with A at the origin and B at (baseline, 0)
    return dist_A, (dist_A * math.cos(a), dist_A * math.sin(a))

d, (x, y) = triangulate(50.0, 72, 65)
print(f"A to tower {d:.2f} m, position ({x:.2f}, {y:.2f})")
print(f"B to tower {math.hypot(x - 50, y):.2f} m")
print(f"tower top {d * math.tan(math.radians(12)) + 1.6:.1f} m above the ground at A")
```

```text
A to tower 66.45 m, position (20.53, 63.19)
B to tower 69.73 m
tower top 15.7 m above the ground at A
```

> [!TIP]
> **Geometry of good triangles.** If the angle at the far point is very small (a short baseline and a far target), tiny angle errors swing the answer wildly, just like the steep-angle problem in Section 28. Surveyors aim for triangles with no angle below about $30^\circ$. If $T$ comes out under $10^\circ$, lengthen the baseline.

> **Try It Yourself (8 mins):** Check the distance from $B$ to the tower by the law of sines instead of coordinates. Then change $\beta$ to $66^\circ$ and see how much $AT$ moves. Repeat with a 10 m baseline and angles $\alpha = 88^\circ$, $\beta = 88^\circ$. What does that say about short baselines?

---

### 30. Walking a Loop: Bearings and Closure Error

**The problem:** Map the boundary of a park, a garden or a schoolyard by walking around it with a compass and counting steps, then check how accurate your map is.

**The setup:** Navigators and surveyors measure direction as a **bearing**: degrees **clockwise from north**, written with three digits ($060^\circ$ is east-northeast). Math angles go **counterclockwise from east**. Mixing them up is a classic bug, so convert once, in one place. With east as $x$ and north as $y$, a leg of length $d$ on bearing $b$ moves:

$$
\Delta x = d\sin b, \qquad \Delta y = d\cos b
$$

(Sine and cosine swap compared with Section 18, because the reference direction and the sense of rotation both changed.) This step-by-step method is called a **traverse**.

**Closure:** if you walk a closed loop, the legs should add to zero. They won't, quite. The leftover gap is the **misclosure**, and dividing the total distance walked by it gives the **precision ratio**. Paced-and-compass work might reach 1:100; a professional survey might reach 1:10,000 or better.

**Worked example:** four legs: 40 m on $060^\circ$, 30 m on $150^\circ$, 40 m on $240^\circ$, 31 m on $330^\circ$.

```python
import numpy as np

legs = [(40, 60), (30, 150), (40, 240), (31, 330)]          # (metres, bearing)
d = np.array([l[0] for l in legs], dtype=float)
b = np.radians([l[1] for l in legs])
dx, dy = d * np.sin(b), d * np.cos(b)
corners = np.vstack([[0, 0], np.cumsum(np.column_stack([dx, dy]), axis=0)])
print(np.round(corners, 2))
gap = np.hypot(dx.sum(), dy.sum())
print(f"misclosure {gap:.2f} m, precision 1:{d.sum() / gap:.0f}")
```

```text
[[  0.     0.  ]
 [ 34.64  20.  ]
 [ 49.64  -5.98]
 [ 15.   -25.98]
 [ -0.5    0.87]]
misclosure 1.00 m, precision 1:141
```

The loop ends 1.0 m from where it started, about 1:141, which is reasonable for pacing. (The last leg should have been 30 m; one sloppy count shows up immediately.) Surveyors then **distribute** the error across the legs in proportion to their length, which is called adjusting the traverse.

> **Try It Yourself (15 mins):** Walk a 4- to 6-sided loop with a compass app and your calibrated stride. Compute the corners, the misclosure and the precision ratio, and plot the loop with `plt.plot(corners[:, 0], corners[:, 1])`. Then compute its area with the shoelace formula (Section 17).

---

### 31. A Great-Circle Route Between Two Cities

**The problem:** How far is it from New York's JFK airport to London Heathrow, which direction does a plane set out in, and why does the route on a flat map arc up toward Canada and Ireland?

**The setup:** Section 26's haversine and initial-bearing formulas. JFK is at about $40.641^\circ\text{N}$, $73.778^\circ\text{W}$; Heathrow is at about $51.470^\circ\text{N}$, $0.454^\circ\text{W}$. West longitudes are negative.

```python
import math

R = 6371.0   # mean Earth radius, km

def haversine(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    h = math.sin(dp / 2)**2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2)**2
    return 2 * R * math.asin(math.sqrt(h))

def initial_bearing(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return math.degrees(math.atan2(y, x)) % 360

jfk, lhr = (40.6413, -73.7781), (51.4700, -0.4543)
print(f"distance {haversine(*jfk, *lhr):.0f} km")
print(f"initial bearing {initial_bearing(*jfk, *lhr):.1f} deg")
print(f"return bearing  {initial_bearing(*lhr, *jfk):.1f} deg")
```

```text
distance 5540 km
initial bearing 51.4 deg
return bearing  287.9 deg
```

The plane leaves New York heading roughly northeast ($051^\circ$), but arrives heading east-southeast, and the return flight doesn't start on the reverse bearing ($231^\circ$): it starts at about $288^\circ$. On a sphere, the direction along a great circle keeps changing.

![A latitude-longitude map from New York to London: the great-circle route arcs north to about 53 degrees latitude, while a straight line on the map runs below it](figures/fig16_great_circle.svg)

*Figure 16. The shortest route (red) looks curved on a flat latitude-longitude map. The straight-looking map line (blue) is longer.*

A **rhumb line** (a path of constant compass bearing, a straight line on a Mercator chart) between the same airports is about 5,760 km, roughly 220 km longer. Ships and planes historically flew great circles as a series of short rhumb-line legs between waypoints.

> **Try It Yourself (8 mins):** Find the great-circle distance and initial bearing from Los Angeles (LAX: $33.942^\circ\text{N}$, $118.409^\circ\text{W}$) to Sydney (SYD: $33.940^\circ\text{S}$, $151.175^\circ\text{E}$; south is negative). Then compute the distance between two points 1 m apart (change a latitude by $0.000009^\circ$) and 1 cm apart ($0.00000009^\circ$) with both the haversine and the plain spherical law of cosines. Which one still gives a sensible answer?

---

### 32. Rotating a Sprite and Aiming a Turret

**The problem:** In a 2D game, make a turret smoothly turn to face the player, at a limited turn rate, and draw its sprite at that angle.

**The setup:** Three tools from earlier: `atan2` for "which way is the target" (Section 12), the wrap-around difference for "which way should I turn" (Section 12), and the rotation matrix for drawing (Section 20).

> [!WARNING]
> **Screen coordinates point down.** Most 2D graphics libraries put $(0, 0)$ at the **top-left** with $y$ increasing **downward**. That mirrors the picture, so a positive `atan2` angle turns **clockwise** on screen. Many engines follow that convention for rotation too, but check your engine's documentation and test with one sprite before writing a hundred lines on the wrong assumption.

```python
import math

def angle_to(src, dst):
    return math.atan2(dst[1] - src[1], dst[0] - src[0])

def wrap(a):
    """Wrap an angle in radians into (-pi, pi]."""
    return math.atan2(math.sin(a), math.cos(a))

def turn_toward(current, target, max_rate, dt):
    step = wrap(target - current)
    limit = max_rate * dt
    return current + max(-limit, min(limit, step))

turret, player = (100.0, 100.0), (40.0, 160.0)
heading = math.radians(-170)                       # facing left, slightly "up"
for frame in range(5):
    goal = angle_to(turret, player)
    heading = wrap(turn_toward(heading, goal, max_rate=math.radians(90), dt=1/4))
    print(f"frame {frame}: heading {math.degrees(heading):7.1f}  goal {math.degrees(goal):6.1f}")

def rotate_about(p, c, a):
    x, y = p[0] - c[0], p[1] - c[1]
    xr = x * math.cos(a) - y * math.sin(a)
    yr = x * math.sin(a) + y * math.cos(a)
    return (round(c[0] + xr, 2), round(c[1] + yr, 2))

print("gun tip:", rotate_about((130.0, 100.0), turret, heading))
```

```text
frame 0: heading   167.5  goal  135.0
frame 1: heading   145.0  goal  135.0
frame 2: heading   135.0  goal  135.0
frame 3: heading   135.0  goal  135.0
frame 4: heading   135.0  goal  135.0
gun tip: (78.79, 121.21)
```

The turret turned the short way, $55^\circ$ across the $\pm 180^\circ$ seam (from $-170^\circ$, which is the same as $190^\circ$, down to $135^\circ$), at no more than $22.5^\circ$ per frame, and stopped exactly on target without overshooting. The last line rotates the gun's tip, 30 pixels in front of the pivot, to the final heading for drawing. Without `wrap`, it would have spun the long way around.

> **Try It Yourself (8 mins):** Add a "fire only when aimed" rule: shoot when the absolute wrapped difference is under $5^\circ$. Then add a field-of-view check with the dot product (Section 19): the turret can only see the player within $60^\circ$ either side of its heading.

---

### 33. A Two-Link Robot Arm Solver

**The problem:** A planar robot arm has a shoulder at the origin, an upper link $L_1 = 1.0$ and a forearm $L_2 = 0.8$. Where is the hand for given joint angles (**forward kinematics**), and which joint angles put the hand on a target (**inverse kinematics**, or IK)?

**Forward kinematics** is just adding two vectors (Section 18). The shoulder angle $\theta_1$ is measured from the x-axis; the elbow angle $\theta_2$ is measured relative to the upper link:

$$
\begin{aligned}
x &= L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2) \\
y &= L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2)
\end{aligned}
$$

**Inverse kinematics** is a law-of-cosines problem. The shoulder, elbow and hand form a triangle with sides $L_1$, $L_2$ and $r = \sqrt{x^2 + y^2}$. The law of cosines (Section 15) gives the elbow:

$$
\cos\theta_2 = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2L_1L_2}
$$

Then the shoulder angle is the direction to the target minus the angle the forearm adds:

$$
\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}(L_2\sin\theta_2,\ L_1 + L_2\cos\theta_2)
$$

**Worked example:** target $(1.2, 0.6)$. $\cos\theta_2 = (1.44 + 0.36 - 1 - 0.64)/1.6 = 0.1$, so $\theta_2 = \pm 84.26^\circ$. Two answers, **elbow down** and **elbow up**, exactly like the ambiguous case in Section 14. If $|\cos\theta_2| > 1$, the target is out of reach.

![A two-link arm from a shoulder at the origin reaching the target point (1.2, 0.6) in two ways: elbow down in blue and elbow up in red, with dotted arcs marking the reach limits](figures/fig17_robot_arm.svg)

*Figure 17. Two joint solutions reach the same target. A real controller picks the one closer to the current pose or within joint limits.*

```python
import math

L1, L2 = 1.0, 0.8

def fk(t1, t2):
    return (L1*math.cos(t1) + L2*math.cos(t1 + t2), L1*math.sin(t1) + L2*math.sin(t1 + t2))

def ik(x, y):
    c2 = (x*x + y*y - L1*L1 - L2*L2) / (2*L1*L2)
    if abs(c2) > 1:
        return []                                   # out of reach
    sols = []
    for t2 in (math.acos(c2), -math.acos(c2)):
        t1 = math.atan2(y, x) - math.atan2(L2*math.sin(t2), L1 + L2*math.cos(t2))
        sols.append((t1, t2))
    return sols

for t1, t2 in ik(1.2, 0.6):
    hx, hy = fk(t1, t2)
    print(f"shoulder {math.degrees(t1):7.2f}, elbow {math.degrees(t2):7.2f}"
          f" -> hand ({hx:.3f}, {hy:.3f})")
print(ik(2.0, 0.5))
```

```text
shoulder   -9.83, elbow   84.26 -> hand (1.200, 0.600)
shoulder   62.96, elbow  -84.26 -> hand (1.200, 0.600)
[]
```

Feeding IK answers back into FK is the check every robotics programmer runs.

> **Try It Yourself (10 mins):** (a) What's the arm's reachable region? (Hint: an annulus between radii $|L_1 - L_2|$ and $L_1 + L_2$.) (b) Make the hand trace a straight line from $(1.6, -0.3)$ to $(1.0, 1.0)$ in 20 steps by solving IK at each point, always choosing the solution closest to the previous one, and plot the arm.

---

### 34. Synthesize a Chord and Hear the Beats

**The problem:** Generate a C major chord as a sound file, then add a slightly out-of-tune note and hear (and measure) the beats from Section 25.

**The setup:** Digital audio is a list of samples of a waveform, here 44,100 per second. Each note is a sine wave $A\sin(2\pi f t)$. In standard tuning, A4 is 440 Hz and each semitone multiplies the frequency by $2^{1/12}$, so C4, E4 and G4 are about 261.63, 329.63 and 392.00 Hz. Python's built-in `wave` module writes the file.

> [!CAUTION]
> **Protect your ears.** Start your speakers or headphones at low volume before playing generated audio. The script keeps the peak level modest, but a bug (or a missing fade) can produce a loud click or a harsh tone.

```python
import wave
import numpy as np

fs = 44100
t = np.arange(int(fs * 3.0)) / fs
notes = [440 * 2 ** (n / 12) for n in (-9, -5, -2)]     # C4, E4, G4
chord = sum(np.sin(2 * np.pi * f * t) for f in notes)
beats = np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 443 * t)   # A4 vs a sharp A4

def save(name, x):
    fade = np.minimum(1, np.minimum(t, t[-1] - t) / 0.02)          # 20 ms fade in/out, no clicks
    x = 0.3 * x * fade / np.max(np.abs(x))
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

save("chord.wav", chord)
save("beats.wav", beats)
print("notes:", [round(f, 2) for f in notes])

env = np.abs(beats).reshape(-1, 441).max(axis=1)        # loudness every 10 ms
quiet = np.where((env[1:-1] < env[:-2]) & (env[1:-1] < env[2:]) & (env[1:-1] < 0.5))[0]
print("quiet moments (s):", np.round((quiet + 1) * 0.01, 2)[:4], "-> beat period about 1/3 s")
```

```text
notes: [261.63, 329.63, 392.0]
quiet moments (s): [0.16 0.5  0.83 1.16] -> beat period about 1/3 s
```

Play `chord.wav` and `beats.wav` (any media player opens them). The chord sounds steady; the second file swells and fades three times per second, exactly $443 - 440 = 3$ Hz, the gaps a third of a second apart as the script found. Musicians tune by turning a peg until that wobble slows to nothing.

> **Try It Yourself (10 mins):** (a) Replace each sine in the chord with a square-ish wave (the first three odd harmonics from Section 25) and listen to the difference. (b) Make a minor chord by lowering the E4 one semitone. (c) Run the FFT from Section 25 on `chord` and confirm the three peaks.

---

## Part 6: Trig at Work, and When Things Go Wrong

### 35. AC Circuits: Phasors at 60 Hz

#### Why it matters

The electricity in your wall is a sinusoid. In North America it's nominally 120 V at 60 Hz (most of the rest of the world uses 230 V at 50 Hz). Every motor, transformer, power supply and audio filter is designed with the phasor math from Section 24, and electrical engineers do it daily.

#### RMS and peak

The "120 V" is an **RMS** (root-mean-square) value: the steady DC voltage that would heat a resistor equally. For a sinusoid, the average of $\sin^2$ over a cycle is $\tfrac12$ (power reduction, Section 10), so $V_{\text{rms}} = V_{\text{peak}}/\sqrt2$, and the peak is $120\sqrt2 \approx 170\ \text{V}$.

#### Impedance: resistance with a phase

Resistors, inductors and capacitors respond differently to a sinusoid. Engineers fold that into one complex number, the **impedance** $Z$ (in ohms), using $j$ for $\sqrt{-1}$:

$$
Z_R = R, \qquad Z_L = j\omega L, \qquad Z_C = \frac{1}{j\omega C}
$$

The inductor's $j$ says its voltage leads its current by $90^\circ$; the capacitor's $1/j = -j$ says it lags by $90^\circ$. Ohm's law becomes $V = IZ$ with complex numbers, so finding current ($I = V/Z$) means magnitudes divide and phases subtract.

#### Worked example: a motor modeled as R and L in series

$R = 100\ \Omega$, $L = 0.5\ \text{H}$, on 120 V RMS at 60 Hz.

1. $\omega = 2\pi(60) = 377\ \text{rad/s}$, so $X_L = \omega L = 188.5\ \Omega$.
2. $Z = 100 + 188.5j$: magnitude $|Z| = \sqrt{100^2 + 188.5^2} = 213.4\ \Omega$, angle $\varphi = \operatorname{atan2}(188.5, 100) = 62.05^\circ$.
3. Current: $I = 120/213.4 = 0.562\ \text{A}$ RMS, lagging the voltage by $62.05^\circ$.
4. Real power: $P = VI\cos\varphi = 120(0.562)(0.4686) = 31.6\ \text{W}$. The factor $\cos\varphi$ is the **power factor**. Check: all real power is burned in the resistor, $I^2R = 0.562^2(100) = 31.6\ \text{W}$. Two routes, one answer.

```python
import numpy as np

V, f, R, L = 120.0, 60.0, 100.0, 0.5
Z = R + 1j * 2 * np.pi * f * L
I = V / Z
print(f"|Z| = {abs(Z):.1f} ohm, phase {np.degrees(np.angle(Z)):.2f} deg")
print(f"I = {abs(I):.3f} A at {np.degrees(np.angle(I)):.2f} deg")
print(f"P = {V * abs(I) * np.cos(np.angle(Z)):.1f} W, check I^2 R = {abs(I)**2 * R:.1f} W")
```

```text
|Z| = 213.4 ohm, phase 62.05 deg
I = 0.562 A at -62.05 deg
P = 31.6 W, check I^2 R = 31.6 W
```

> [!WARNING]
> **Mains voltage can kill.** Do the math on paper and in Python; experiment only with low-voltage signals from a function generator or a sound card. Leave anything connected to wall power to qualified people.

> **Try It Yourself (6 mins):** Replace the inductor with a $20\ \mu\text{F}$ capacitor ($Z_C = 1/(j\omega C)$). Find $|Z|$, the phase, the current and the power. Does the current lead or lag?

---

### 36. Surveying and GPS: Trig at Planet Scale

#### Surveying today

Modern surveyors use a **total station**: a telescope on a tripod that measures horizontal angle, vertical angle and distance (by timing a reflected light pulse) to a prism on a pole. Each shot is a set of **spherical coordinates** (distance plus two angles), converted to east, north and height with exactly the sines and cosines of Sections 21 and 28. Traverses (Section 30) tie shots together and are adjusted for closure.

#### How GPS uses trig

GPS satellites orbit at about 20,200 km altitude and broadcast precise timing signals. A receiver turns signal travel times into distances, then finds the one point consistent with distances to four or more satellites (four, because the receiver's clock error is a fourth unknown). That part is **trilateration** (distances), not triangulation (angles), and it's done in an Earth-centered **x, y, z** frame.

Trig enters at both ends: satellite positions come from orbital elements full of sines and cosines, and the receiver converts its x, y, z answer to the latitude, longitude and height you see. The conversion from geodetic coordinates on the WGS 84 ellipsoid to Earth-centered coordinates is:

$$
\begin{aligned}
X &= (N + h)\cos\phi\cos\lambda \\
Y &= (N + h)\cos\phi\sin\lambda \\
Z &= \big(N(1 - e^2) + h\big)\sin\phi
\end{aligned}
$$

where $N = a/\sqrt{1 - e^2\sin^2\phi}$, $a = 6{,}378{,}137\ \text{m}$ is the equatorial radius, and $e^2 \approx 0.00669438$ measures the flattening. On a perfect sphere ($e = 0$) these are just the polar conversions from Section 21, applied twice.

```python
import numpy as np

a, e2 = 6378137.0, 6.69437999014e-3          # WGS 84
def geodetic_to_ecef(lat, lon, h=0.0):
    p, l = np.radians(lat), np.radians(lon)
    N = a / np.sqrt(1 - e2 * np.sin(p)**2)
    return np.array([(N + h) * np.cos(p) * np.cos(l),
                     (N + h) * np.cos(p) * np.sin(l),
                     (N * (1 - e2) + h) * np.sin(p)])

xyz = geodetic_to_ecef(40.6413, -73.7781)
print((xyz / 1000).round(1), "km;", round(np.linalg.norm(xyz) / 1000, 1), "km from Earth's center")
```

```text
[ 1353.9 -4653.7  4132.3] km; 6369.1 km from Earth's center
```

The distance to the center, 6369 km, sits between the polar radius (about 6357 km) and the equatorial radius (6378 km), as it should at $40^\circ$ latitude.

> **Try It Yourself (5 mins):** Convert the North Pole ($90^\circ$, any longitude) and a point on the equator at $0^\circ$ longitude. The difference in their distances from the center is Earth's flattening in kilometers. How big is it?

---

### 37. "My Answer Is Wrong, Now What?"

When a trig result looks off, don't start over and don't randomly flip signs. Walk this loop:

```mermaid
flowchart TD
    A["Answer looks wrong"] --> B{"Degrees vs radians?"}
    B -- "fix" --> Z["Recompute"]
    B -- "ok" --> C{"Picture drawn? Signs and quadrant right?"}
    C -- "fix" --> Z
    C -- "ok" --> D{"Inverse function in the right range? atan2 used?"}
    D -- "fix" --> Z
    D -- "ok" --> E{"Units and limiting cases make sense?"}
    E -- "fix" --> Z
    E -- "ok" --> F["Check numerically a second way"]
```

1. **Angle mode.** The number one cause. Python, NumPy, Excel and every programming language want radians. A result that's wildly off, or a sine of 30 that comes out $-0.988$, is a degrees/radians mix-up.
2. **Draw the picture.** Sketch the triangle or the unit circle and put the point where it belongs. Is the angle obtuse? Which quadrant? The picture catches sign errors that algebra hides.
3. **Inverse-function traps.** Did `asin` hand you $30^\circ$ when the true angle is $150^\circ$ (Sections 11 and 14)? Did `atan(y/x)` lose the quadrant (use `atan2`)? Did the arguments to `ATAN2` go in the Excel order? Did a rounding error push a cosine past 1 (clamp it)?
4. **Units and dimensions.** Arguments of sin and cos must be dimensionless angles: in $\sin(\omega t)$, $\omega$ in rad/s times $t$ in s gives radians. If you find yourself taking the sine of meters, something's wrong. Lengths should come out in length units.
5. **Limiting cases.** Set an angle to $0^\circ$ or $90^\circ$ and see if the formula behaves: the law of cosines at $C = 90^\circ$ should give Pythagoras; the tree height at $\theta = 0$ should be eye height.
6. **Sanity bounds.** $|\sin|$ and $|\cos|$ are at most 1. Any triangle side is less than the sum of the other two. Angles in a flat triangle sum to $180^\circ$. A 17 m tree is plausible; a 170 m tree in a city park is not.
7. **Second route.** Compute it another way: law of sines vs. coordinates, Heron vs. $\tfrac12 ab\sin C$, algebra vs. a brute-force scan, hand work vs. SymPy or Wolfram Alpha. Agreement between independent methods is the best evidence you have.
8. **Edge cases in code.** Wrap-around at $\pm 180^\circ$ or $0/360^\circ$, `tan` near $90^\circ$ returning $10^{16}$, `acos` near 1 losing precision (use the haversine), and floating-point comparisons with `==` (use `isclose`).

> [!TIP]
> **Ask an AI assistant the right way.** Paste your setup, your numbers and your result, and ask it to check each step, not just to give the answer. Then verify its claims with a quick numeric check. Assistants are good tutors and can be confidently wrong about signs and quadrants, exactly where humans slip too.

> **Try It Yourself (5 mins):** Each of these has a bug. Find it. (a) `math.sin(90)` returns `0.894`. (b) Heading to the point $(-2, -2)$ computed as `math.degrees(math.atan(-2 / -2))` gives $45^\circ$. (c) A triangle with sides 3, 4, 8 gives `math domain error` in the law of cosines.

---

## Appendix A: The "Pro Enough" Trigonometry Cheat Sheet

Grouped by job. The section number says where the full story lives.

### Angles and the Unit Circle

| Want | Formula | Note |
|---|---|---|
| Degrees to radians | $\theta_r = \theta_d\,\pi/180$ | `math.radians`, `np.deg2rad` (§3) |
| Arc length | $s = r\theta$ | $\theta$ in radians (§3) |
| Point on unit circle | $(\cos\theta, \sin\theta)$ | the master picture (§6) |
| Right triangle | $\sin = \frac{O}{H}$, $\cos = \frac{A}{H}$, $\tan = \frac{O}{A}$ | SOH-CAH-TOA (§4) |
| Special values | $\sin 30^\circ, 45^\circ, 60^\circ = \frac{\sqrt1}{2}, \frac{\sqrt2}{2}, \frac{\sqrt3}{2}$ | cosine is reversed (§5) |
| Sinusoid | $A\sin(B(x - C)) + D$ | period $2\pi/B$ (§8) |
| Frequency | $\omega = 2\pi f = 2\pi/T$ | (§8) |

### Identities

| Name | Identity |
|---|---|
| Pythagorean | $\sin^2\theta + \cos^2\theta = 1$, $\ 1 + \tan^2\theta = \sec^2\theta$ |
| Symmetry | $\sin(-\theta) = -\sin\theta$, $\cos(-\theta) = \cos\theta$, $\sin(\pi - \theta) = \sin\theta$ |
| Cofunction | $\sin\theta = \cos(\frac{\pi}{2} - \theta)$ |
| Sum | $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$ |
| Sum | $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$ |
| Double angle | $\sin 2A = 2\sin A\cos A$, $\cos 2A = 2\cos^2 A - 1 = 1 - 2\sin^2 A$ |
| Power reduction | $\cos^2 A = \frac{1 + \cos 2A}{2}$, $\sin^2 A = \frac{1 - \cos 2A}{2}$ |
| Sum to product | $\sin a + \sin b = 2\sin\frac{a + b}{2}\cos\frac{a - b}{2}$ |
| Euler | $e^{i\theta} = \cos\theta + i\sin\theta$, $\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}$ |
| Harmonic addition | $a\cos t + b\sin t = R\cos(t - \varphi)$, $R = \sqrt{a^2 + b^2}$, $\varphi = \operatorname{atan2}(b, a)$ |

### Inverses and Directions

| Function | Returns | Watch out |
|---|---|---|
| `asin(x)` | $[-90^\circ, 90^\circ]$ | other solution is $180^\circ$ minus it |
| `acos(x)` | $[0^\circ, 180^\circ]$ | clamp $x$ to $[-1, 1]$ first |
| `atan2(y, x)` | $(-180^\circ, 180^\circ]$ | y first; Excel is `ATAN2(x, y)` |
| Wrap a difference | `atan2(sin(d), cos(d))` | shortest turn (§12) |
| Bearing leg | $\Delta x = d\sin b$, $\Delta y = d\cos b$ | clockwise from north (§30) |

### Triangles

| Case | Tool |
|---|---|
| Law of sines | $a/\sin A = b/\sin B = c/\sin C$ (ASA, AAS, SSA; check two solutions) |
| Law of cosines | $c^2 = a^2 + b^2 - 2ab\cos C$ (SSS, SAS) |
| Area | $\frac12 ab\sin C$; Heron $\sqrt{s(s-a)(s-b)(s-c)}$; shoelace for polygons |

### Vectors, Rotations and the Sphere

| Want | Formula |
|---|---|
| Components | $(r\cos\theta, r\sin\theta)$; back: `hypot` for $r$, `atan2` for $\theta$ |
| Angle between vectors | $\cos\theta = \vb{a}\cdot\vb{b}/(\lvert\vb{a}\rvert\lvert\vb{b}\rvert)$ |
| 2D rotation | $x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$ |
| Complex rotation | multiply by $e^{i\theta}$ |
| Two-link IK elbow | $\cos\theta_2 = (x^2 + y^2 - L_1^2 - L_2^2)/(2L_1L_2)$ |
| Haversine | $d = 2R\arcsin\sqrt{\sin^2\frac{\Delta\phi}{2} + \cos\phi_1\cos\phi_2\sin^2\frac{\Delta\lambda}{2}}$ |
| Impedances | $R$, $\ j\omega L$, $\ 1/(j\omega C)$ |

### Greek Letters Used in This Guide

| Letter | Name | Usual meaning here |
|---|---|---|
| $\theta$ | theta | an angle |
| $\alpha, \beta$ | alpha, beta | angles in triangles |
| $\phi$, $\varphi$ | phi | latitude; phase |
| $\lambda$ | lambda | longitude |
| $\omega$ | omega | angular frequency |
| $\pi$ | pi | half a turn, about 3.14159 |
| $\Delta$ | delta (capital) | "change in" |
| $\Omega$ | omega (capital) | ohm, the unit of impedance |

---

## Appendix B: The "Pro Enough" Glossary

### A
- **AAS, ASA, SAS, SSA, SSS:** Which three parts of a triangle you know (A = angle, S = side), in order around the triangle.
- **Accelerometer:** Sensor measuring acceleration, including gravity's components.
- **AC (Alternating Current):** Electric current that reverses direction sinusoidally.
- **Adjacent:** The leg of a right triangle next to the chosen angle.
- **Ambiguous case:** SSA, where zero, one or two triangles fit the data.
- **Amplitude:** Half the peak-to-trough height of a sinusoid.
- **Angle of elevation / depression:** Angle up or down from horizontal to a target.
- **Angular frequency ($\omega$):** Rate of turning in radians per second; $2\pi f$.
- **Arc length:** Distance along a curve; $r\theta$ on a circle.
- **Arccos, arcsin, arctan:** Inverse trig functions; return the principal angle.
- **Argument:** The angle of a complex number.
- **Asymptote:** A line a graph approaches but never reaches, as tangent near $90^\circ$.
- **atan2:** Two-argument arctangent that returns the correct quadrant.

### B
- **Baseline:** A carefully measured line that triangulation starts from.
- **Beats (beat frequency):** Loudness wobble from two close tones, at $|f_1 - f_2|$.
- **Bearing:** Direction in degrees clockwise from north.

### C
- **Cardioid:** Heart-shaped curve $r = 1 + \cos\theta$.
- **Chord:** Straight line joining two points of a circle; also a set of musical notes.
- **Clinometer:** Instrument (or app) that measures tilt and elevation angles.
- **Complementary angles:** Two angles summing to $90^\circ$.
- **Complex number / plane:** $a + bi$ with $i^2 = -1$, plotted as the point $(a, b)$.
- **Cosecant, secant, cotangent (csc, sec, cot):** Reciprocals of sine, cosine and tangent.
- **Cosine:** Horizontal coordinate of the unit-circle point; adjacent over hypotenuse.
- **Cross product:** Vector perpendicular to two others with length $|a||b|\sin\theta$; in 2D, a left/right test.

### D
- **De Moivre's formula:** $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.
- **Degree:** $1/360$ of a full turn.
- **Desmos / GeoGebra:** Free browser graphing tools.
- **Domain / range:** Allowed inputs / possible outputs of a function.
- **Dot product:** $a_xb_x + a_yb_y = |a||b|\cos\theta$.

### E
- **ECEF (Earth-Centered, Earth-Fixed):** x, y, z coordinates from Earth's center, used by GPS.
- **Euler's formula:** $e^{i\theta} = \cos\theta + i\sin\theta$.
- **Even / odd function:** $f(-x) = f(x)$ (cosine) or $f(-x) = -f(x)$ (sine).

### F
- **FFT (Fast Fourier Transform):** Fast algorithm that finds the frequencies in sampled data.
- **Field book:** Notebook of raw survey measurements.
- **Floating point:** How computers store approximate real numbers; compare with `isclose`.
- **Forward / inverse kinematics:** Joint angles to hand position, and back.
- **Fourier series:** A periodic signal written as a sum of harmonics.
- **Frequency ($f$):** Cycles per second, in hertz (Hz).

### G
- **GeographicLib / pyproj:** Libraries for accurate ellipsoidal Earth calculations.
- **Gibbs phenomenon:** About 9% overshoot of Fourier sums at a jump.
- **Gimbal lock:** Losing a rotation axis when two gimbal axes align.
- **GPS (Global Positioning System):** Satellite navigation using timed signals and trilateration.
- **Great circle:** Circle on a sphere centered at the sphere's center; shortest routes follow one.

### H
- **Harmonic:** A whole-number multiple of a base frequency.
- **Haversine:** $\sin^2(\theta/2)$; basis of a stable distance formula.
- **Heron's formula:** Triangle area from three sides.
- **Hypotenuse:** Side opposite a right angle; the longest.

### I
- **Identity:** Equation true for every angle.
- **Impedance ($Z$):** Complex "AC resistance" in ohms.
- **Initial bearing:** Starting direction along a great circle.

### J
- **$j$:** Engineers' and Python's name for $\sqrt{-1}$.
- **Jupyter:** Browser notebook for running Python interactively.

### L
- **Lambertian shading:** Brightness $\max(0, \vb{n}\cdot\vb{l})$.
- **Law of cosines / sines:** Formulas that solve any triangle (§14–15).
- **Lidar:** Laser ranging sensor that reports angles and distances.

### M
- **Matplotlib, NumPy, SciPy, SymPy:** Python libraries for plots, arrays, scientific routines and exact algebra.
- **Midline:** Average level of a sinusoid.
- **Misclosure / precision ratio:** Gap at the end of a closed traverse; distance walked divided by it.
- **Modulus:** Length of a complex number.

### O
- **Opposite:** Leg across from the chosen angle.
- **Orthogonal matrix:** Matrix with $R^TR = I$; rotations and reflections.

### P
- **Period ($T$) / periodic:** Length of one cycle; repeating every cycle.
- **Phase shift:** Horizontal slide of a sinusoid.
- **Phasor:** Complex number storing a sinusoid's amplitude and phase.
- **Polar coordinates:** $(r, \theta)$, distance and angle from the origin.
- **Power factor:** $\cos\varphi$; fraction of AC volt-amps doing real work.
- **Principal value:** The one answer an inverse trig function returns.
- **Projection:** Component of a vector along a direction.
- **Pythagorean identity:** $\sin^2\theta + \cos^2\theta = 1$.

### Q
- **Quadrant:** One of four regions of the plane, I to IV counterclockwise.
- **Quaternion:** Four-number orientation representation that avoids gimbal lock.

### R
- **Radian:** Angle whose arc equals the radius; $2\pi$ per turn.
- **Reference angle:** Acute angle to the x-axis.
- **Rhumb line:** Constant-bearing path; longer than a great circle.
- **RMS (Root Mean Square):** Effective value; $V_{\text{peak}}/\sqrt2$ for a sinusoid.
- **Rotation matrix:** Matrix that rotates vectors (§20).

### S
- **Semitone:** Musical step; frequency ratio $2^{1/12}$.
- **Semi-perimeter:** Half a triangle's perimeter.
- **Shoelace formula:** Polygon area from corner coordinates.
- **Sine:** Vertical coordinate of the unit-circle point; opposite over hypotenuse.
- **Similar triangles:** Same angles, different size.
- **Sinusoid:** Any shifted, scaled sine wave.
- **SOH-CAH-TOA:** Mnemonic for the right-triangle ratios.
- **Spherical triangle:** Triangle of great-circle arcs; angles sum past $180^\circ$.

### T
- **Tangent:** Sine over cosine; slope.
- **Total station:** Surveying instrument measuring angles and distances.
- **Triangle inequality:** Any side is shorter than the other two combined.
- **Traverse:** Chain of measured legs and bearings.
- **Triangulation / trilateration:** Locating points from angles / from distances.

### U
- **Unit circle:** Radius-1 circle at the origin.
- **Unit vector:** Vector of length 1.
- **uv:** Fast Python package and project tool.

### V
- **Vector:** Quantity with size and direction.

### W
- **WAV:** Uncompressed audio file format.
- **WGS 84 (World Geodetic System 1984):** Earth ellipsoid and frame used by GPS.
- **Window function:** Taper applied before an FFT to reduce leakage.
- **Wolfram Alpha:** Online answer engine for checking math.

---

## Appendix C: Where to Learn More

### Books
- ***Trigonometry*** by I. M. Gelfand and Mark Saul (Birkhäuser): short, deep and problem-driven; builds real understanding.
- ***Algebra and Trigonometry*** and ***Precalculus*** (OpenStax, free online): complete textbooks with worked examples and exercises.
- ***Heavenly Mathematics*** by Glen Van Brummelen (Princeton): spherical trig and its history, beautifully explained.
- ***Visual Complex Analysis*** by Tristan Needham (Oxford): complex numbers as geometry; Euler's formula made visual.
- ***Math for Programmers*** by Paul Orland (Manning): vectors, transformations and trig in Python.
- ***3D Math Primer for Graphics and Game Development*** by Fletcher Dunn and Ian Parberry: rotations, matrices and quaternions for games.
- ***Modern Robotics*** by Kevin Lynch and Frank Park (Cambridge; free PDF from the authors): kinematics done properly.
- ***The Scientist and Engineer's Guide to Digital Signal Processing*** by Steven W. Smith (free at dspguide.com): Fourier and the FFT for engineers.

### Sites and Docs
- **Khan Academy** (khanacademy.org): free trig lessons and practice with instant feedback.
- **Paul's Online Math Notes** (tutorial.math.lamar.edu): clear notes and a trig cheat sheet.
- **BetterExplained** (betterexplained.com): intuition-first articles on radians and Euler's formula.
- **Movable Type Scripts, "Calculate distance, bearing and more between Latitude/Longitude points"**: the classic reference for navigation formulas.
- **NumPy and SymPy documentation**: every function used here.

### YouTube
- **3Blue1Brown:** visual explanations of Euler's formula, Fourier series and linear algebra.
- **Welch Labs:** "Imaginary Numbers Are Real" series.
- **Mathologer:** playful, rigorous deep dives.

### Communities and Practice
- **Math Stack Exchange** and **r/learnmath:** ask well-posed questions, show your work.
- **Desmos** and **GeoGebra:** build sliders and see every formula move.
- **Project Euler** (projecteuler.net): programming puzzles where geometry and trig help.

---

## Appendix D: Answers to the Try It Yourself Problems

- **1.** Open-ended.
- **2.** `math.cos(math.pi)` is `-1.0`; `math.tan(math.pi/4)` is `0.9999999999999999`, off in the last digit.
- **3.** (a) $3\pi/4$, $10\pi/9$. (b) $143.24^\circ$. (c) $\theta = 2\pi/3$, $s = 12(2\pi/3) \approx 25.13\ \text{cm}$.
- **4.** (a) $4\sin 70^\circ = 3.76\ \text{m}$. (b) $4\cos 70^\circ = 1.37\ \text{m}$. (c) $3.76^2 + 1.37^2 \approx 16$.
- **5.** (a) 1. (b) 1. (c) 0.
- **6.** $\frac{\sqrt2}{2}$, $\frac12$, $1$, $\frac{\sqrt2}{2}$; reflecting the point across the y-axis keeps its height.
- **7.** Replace near-asymptote values with `np.nan`.
- **8.** $A = 14$, $D = 17$, $B = 2\pi/365$, $C = 200$; day 100: about $14.9^\circ\text{C}$.
- **9.** (a) $\sin\theta = -12/13$, $\tan\theta = 12/5$. (b) Expand and use $\sin^2 + \cos^2 = 1$.
- **10.** (a) $(\sqrt6 + \sqrt2)/4$. (b) $\sin 2A\cos A + \cos 2A\sin A$, then replace $\cos^2 A$ with $1 - \sin^2 A$.
- **11.** (a) $216.87^\circ$, $323.13^\circ$; `asin` gives $-36.87^\circ$ (add 360), the other is $180^\circ + 36.87^\circ$. (b) $126.87^\circ$, $233.13^\circ$. (c) `nan`, which silently poisons later math.
- **12.** $0^\circ$, $180^\circ$, $-180^\circ$; wrapped differences treat them as the same direction.
- **13.** (a) $7\pi/6$, $11\pi/6$. (b) $\pi/3$, $4\pi/3$. (c) $0$, $\pi/2$, $\pi$. (d) $\pi/6$, $\pi/2$, $5\pi/6$, $7\pi/6$, $3\pi/2$, $11\pi/6$.
- **14.** (a) $B = 70^\circ$, $a = 11.88$, $b = 19.46$. (b) Two: $B = 70.53^\circ$, $c = 7.66$; or $B = 109.47^\circ$, $c = 3.66$.
- **15.** Angle $75^\circ$; about $16.61\ \text{km}$.
- **16.** (a) SAS, law of cosines: $c = 16.52$, $A = 24.79^\circ$, $B = 35.21^\circ$. (b) ASA, angle sum then law of sines: $C = 60^\circ$, $a = 10.61$, $b = 13.02$. (c) SSS, but $4 + 5 < 10$: no triangle.
- **17.** (a) 84. (b) $60\sin 35^\circ = 34.41$. (c) 21.
- **18.** About $15.8\ \text{N}$ at $52.2^\circ$.
- **19.** (a) $10 - 10 = 0$. (b) $\cos\theta = 4/9$, $63.61^\circ$. (c) $56.3^\circ > 45^\circ$: outside.
- **20.** (a) $(-1, \sqrt3)$. (b) $(3, 3)$. (c) SymPy returns the matrix of $\alpha + \beta$.
- **21.** (a) $(5, 270^\circ)$, $(2, 300^\circ)$. (b) $(-3.46, -2)$.
- **22.** (a) $5 + i$. (b) It rotates $z$ by $90^\circ$ (it's $i$). (c) 5, $-53.13^\circ$. (d) $1$; $2027 = 4 \cdot 506 + 3$, so $-i$.
- **23.** Match real and imaginary parts, as in the section.
- **24.** (a) $2\cos(t + 60^\circ)$. (b) $|1 + 0.5e^{i120^\circ}| \approx 0.866$.
- **25.** (a) 4 Hz. (b) Yes with 1 s (1 Hz resolution); no with 0.1 s (10 Hz).
- **26.** $c = 90^\circ$, $d = 10{,}008\ \text{km}$ both ways.
- **27–28.** Depends on your measurements; agreement within your error estimate is success.
- **29.** $BT = 50\sin 72^\circ/\sin 43^\circ = 69.73$; $\beta = 66^\circ$ moves $AT$ to $68.26$ (1.8 m). Short baseline: $T = 4^\circ$, $AT = 143.3\ \text{m}$, and one degree more at $B$ makes it $191\ \text{m}$.
- **30.** Depends on your walk.
- **31.** About $12{,}060\ \text{km}$, initial bearing about $241^\circ$. At 1 m both formulas work; at 1 cm the law of cosines returns 0 while the haversine gives 1.00 cm.
- **32–34.** Open-ended; listen and plot to check.
- **35.** $X_C = 132.6\ \Omega$, $|Z| = 166.1\ \Omega$, phase $-52.98^\circ$, $I = 0.722\ \text{A}$ leading, $P = 52.2\ \text{W}$.
- **36.** Pole 6356.75 km, equator 6378.14 km from the center: about 21.4 km.
- **37.** (a) Radians: $\sin(90\ \text{rad})$. (b) Use `atan2(-2, -2)`, which gives $-135^\circ$ ($225^\circ$). (c) $3 + 4 < 8$: not a triangle, so $\cos C = -1.625$.
