# Whole-sphere finite position and common-metric trials on the ordinary-pole inputs

The [analytic construction](../results/R1596-ordinary-positive-poles-with-exactly-one-global-angular-bending-frequency.md) gives the exact complementary frequency lines. The physical calculations here distinguish initial radius and curvature from the achieved nonlinear metric errors.

## Whole-meridian enclosures

[Original seven-plus-three ordinary scales and ten analytic scales](https://github.com/Rogerhu12/math-research-public/actions/runs/48547336870) run the [Arb meridian verifier](../scripts/r1596/ordinary_poles.py), using Python 3.12 and python-flint 0.8.0. Set SCIENCE_INPUT=uniform for $B=2/5$, or analytic for $B=1/6$. All radii in the statement are the actual rotational surfaces. The output simple.json SHA-256 values are respectively d5363aec15ee043f908288bd9203cc17df88bafcd8e220d812c57dded790c25f and a0ddbe9f1e275f663cf216c5cabf146808284c408420a64f3f5bb8097e221e28.

The [five narrower analytic scales](https://github.com/Rogerhu12/math-research-public/actions/runs/48548769358) use [analytic_scales.py](../scripts/r1596/analytic_scales.py) and SCIENCE_INPUT=analytic. Four prove $CD<10$. Output simple.json SHA-256 020923fd45758e04af12f597686d4aa3d046da5a812afb09aa9f837a9fc8552e. The [flat-pole initial geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/48542561751) is a separate physical model with its own estimates in the [main result](../results/R1596-a-thick-closed-sphere-with-explicit-angular-pole-lines-and-a-complementary-inverse.md).

## Static finite true Cartesian positions

The [two full static branches](https://github.com/Rogerhu12/math-research-public/actions/runs/48547626755) run [static.py](../scripts/r1596/static.py) with NumPy 2.2.6 and SciPy 1.15.3, SCIENCE_INPUT=uniform or analytic. The true rotational inputs are $(B,L)=(.4,.32),(1/6,.23)$. In each static design one scalar changes a compact part of its potential; every held shape is evaluated against its own fixed resulting metric, rather than assigning the unaltered reference bound to all controls. The initial unmodified versions are the thick physical mothers in the analytic result. Half-turn-symmetric Cartesian modes have the correct spatial orders at both poles and satisfy the exact waist mirror. At each of the eight prescribed finite strokes .005,.02,.06,.12,.20,.30,.45,.60, the first three spatial stages use (radial,angular) sizes (5,2),(7,3),(9,4) and independent physical tests. The final (11,5) stage holds the full third-stage metric control and the stroke fixed. All 64 original designs/audits returned. Held independent grid tests alone do not certify continuum suprema.

For the $B=.4$ input at .005 and .02, the largest held normalized Gram errors in the fixed-metric stage were $8.114\,10^{-8}$ and $3.562\,10^{-7}$. At .06 the largest exceeds five ppm. At .45 the independent four-axis phase mark was .9282 (rounded) but the largest Gram error was .03873, reaching .09521 at .60. The analytic-pole input gave a largest held error over $10^{-5}$ at .005 and .07616 at .60. These tests do not establish a nonaxisymmetric exact static surface, a finite isometric movie, or refined thickness for a modified metric.

| Input | Output static.json SHA-256 |
|---|---|
| uniform | 1536d0188452b95b87c38480576b10abb7cf5c31ce80201d92758c0aaf24db6f |
| analytic | cccade73631e15f789593a4cff1f895a5d5e9d1d916e0795408df4bf5596afa7 |

## Exact unit tangent along every material latitude

The [finite closed-latitude trial](https://github.com/Rogerhu12/math-research-public/actions/runs/48549863849) uses the [tangent-angle source](../scripts/r1596/tangent.py). The reference starts at $(B,L)=(.4,.32)$, with three independent compact changes to its inverse radius, supported on $(0,1.5),(1.1,3.4),(3,5)$ in the intrinsic inverse-radius coordinate. Write the material unit tangent as $(i e^{i(q+W)}\cos\beta,\sin\beta)$ in horizontal complex plus vertical coordinates. Both angles are sine sums of even angular orders. The horizontal tangent has exact half-turn antiperiodicity and the vertical tangent is odd. Its periodic primitive is therefore exactly closed on each latitude; multiplying by $r$ pays the entire transverse metric pointwise in the mathematical representation. Two remaining Gram rows and an actual cardinal separation are fitted. The three stages (4,2), (6,3), (8,4) run at targets .02,.15,.40,.65,.83,.93 for 18 real states. The last stage freezes the actual previous three-component metric control at each target. The independent largest longitudinal/mixed errors at targets .83 and .93 are .037797 and .060310; the transverse row is at roundoff. The material quotient lower bounds from the marked pairs divided by sampled diameter are .20915 and .23688, respectively. These sampled ratios do not bound the true whole diameter from above. Output tangent.json SHA-256 2e5feaa9bd0cd8fe6a3a0415ca1b608f40bd5f938126a9e16e1c723d057bbee1.

## One metric across a changing finite clock

The [two continuous-width clocks](https://github.com/Rogerhu12/math-research-public/actions/runs/48550790414) use [film.py](../scripts/r1596/film.py) with tangent.py in the same folder. Restore the preceding tangent.json to parent/tangent.json and select SCIENCE_INPUT=broad for the interval [.83,.93] or narrow for [.83,.855]. All three training stages finish for each clock. The material sphere uses the same physical radius function throughout each clock. The longitudinal reference is the single full angular mean of its initial meridian energy. The degree-8 fixed-metric stage retains the degree-7 complete scalar function and all physical controls, with thirteen independent intermediate times. Degree-2 exact first-mode radial functions augment the spatial basis without changing the finite target. In this complete test the actual predicted dimensions increase substantially. The broad/narrow diameters are over 13 in the finest designs, and the highest physical Gram errors at the fixed metric are 1.95733 and 1.64745, respectively. There is no refinement result for either clock.

| Input | Output film.json SHA-256 |
|---|---|
| broad | ffec7262c93cf1ffe6228ffb6291b1d96e8ef0ef9fd9e58f77bb02144ac87220 |
| narrow | 885c039700c239c86a224b1844d273ce450587d4bda784328ef6b9607b70cace |
