# Complete broad lateral strips with the same two hard faces

**Numerical experiment for [R1648](../results/R1648-the-two-end-arcs-already-exclude-the-wide-initial-plate.md).** This tries a change in the initial side as well as the intermediate geometry. The lateral strips on both sides retain both true end arcs and the plates. Their common metric is free. The trials use the broad physical input of [R1638](../results/R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md) with its curved midpoint and a change in the smoothing density. The convolution kernel on $[-.005,.005]$ is the rescaled beta density with parameters $(5,5)$. At $s$ use
$$
       \alpha_f(s)=\theta(s)\left(f+.005(1-f^2)\cos(\pi s/L)\right),
            \qquad -1\le f\le1.
$$
The same Lipschitz bounds and the error from smoothing by a probability on this interval still hold. The material coordinate satisfies $u=s-z\alpha_f(s)$ as before. The transverse positions use the exact broad ellipsoid support in the numerical arclength inversion. The height and side length came out near $1.010991$ and $5.967930$. Thus these runs retain the physical end motion, including the material witness. Changes away from the boundary could affect the whole diameter and normal tube.

## Variables and audit

For every state the position correction on $0\le u\le L$, $0\le v\le B$ uses three independently fitted tensor quintic splines. The boundary traces through second order at the two plates and the outer end vanish. At $u=0$ use odd parity in $x$ and even parity in $y,z$ for the full reflected body. The opposite side reflects $y$. All states including the initial one are variables. The common reference is the last state listed for each trial, so the metric residual uses its current three Gram entries and the derivatives of that moving reference. In the orthonormal frame obtained from its two partials, use the two diagonal discrepancies and $\sqrt2$ times the mixed entry. A smaller term controls the reference Gram and another penalizes large negative logarithms of the diagonal pivots. Include penalties on relative side clearance, absolute curvature beyond $.994$ and the coefficients. The tested central differences of the metric block at the first solve had maximum discrepancy below $2.3\cdot10^{-8}$ in each tested direction.

The state lists are $(1,-1)$, $(1,-1,0)$, $(1,.5,-.5,-1,0)$ and $(1,.66,.33,-.33,-.66,-1,0)$, respectively for selector pairs $(0,1),(2,3),(4,5),(6,7)$. Selectors $0,2,5,7$ ramp the arguments through scale factors $.15,.35,.60,.82,1$ at the first spline resolution. The others start at full arguments. Every selector then uses the same arguments at the two finer resolutions. The knot counts, damping, quadrature and stopping rules are given in the [original program](../scripts/r1648_plate.py).

Use the independent denser grids to measure the spectral discrepancy from the reference. The table gives the initial state's errors at the three resolutions and its final curvature maximum and sampled tube value. The latter uses the reciprocal curvature and a subset of mutual normal chord tests, including reflections. Small values already warn of failure. No row proves a lower tube bound. The common metric changes when the state coefficients change across refinements.

| selector | coarse | medium | fine | fine curvature | fine tube |
|---|---|---|---|---|---|
|0|.066871|.038570|.035508|1.671|.51655|
|1|.025598|.017010|.011508|4.065|.20107|
|2|.054057|.045932|.028628|5.722|.00180|
|3|.029788|.018080|.015812|5.115|.10386|
|4|.048469|.023355|.024952|4.377|.00210|
|5|.028795|.020442|.017118|4.510|.01374|
|6|.032621|.027609|.020247|3.784|.00583|
|7|.060344|.034877|.037066|4.167|.00155|

The smallest reported fine initial discrepancy was still above $.0115$. In the best two-state discrepancy row the initial curvature exceeded four and even the sampled tube fell below $.202$. In the seven-state row 6 the two inner states at $\pm.33$ had errors $.005826,.005682$ with curvature above $3.75$. These failures of the sampled fits do not exclude a redesigned initial side.

## Reproduction

Use Ubuntu with Python 3.12 and replace 0 by the selector. Run in an independent output directory for each. The sparse steps can depend on the numerical libraries. The script writes the diagnostics and the spline coefficients, both untracked.

```bash
python -m pip install --only-binary=:all: numpy==2.2.6 scipy==1.15.3
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=4 OPEN_SIDE=0 python -u scripts/r1648_plate.py
```

Native run 48641290702. Source SHA-256 `36f68a3ad37ab8b1f0e800607a9c16ba2a9a9e2a7a6eccd952a4f38e9a17d658`.

| selector | side.json SHA-256 | side.npz SHA-256 |
|---|---|---|
| 0 | `98a26dc59b1bc09aab5da9497295c7a967d1ac74f9abe05c0dca10bf419d43ff` | `d9f22601b2e36e70243935fab108203fa331275f8ec2dec3ee21c888a853c7c7` |
| 1 | `b31f10d6e23305243992a471454f2988393890f9ff268d6c91faac8adb686ba8` | `e4bb66fc517d6015ad8138b6d86ac0d9a91e5a793595388c8859a8ecd1feae38` |
| 2 | `0edb17c6624a29ff138c258a0257bbe9266417c852bff9306f6a03fdc415a7e0` | `998091991d0965eceb9043503771e52f57cf37c7c1814eb27276830a7099c394` |
| 3 | `1094bc784a0951277ed3588245dbf3c09fd3a4750d3f91d161d23631d4727598` | `8e902e00b95065e1616f9c1369277fc57f21a0a9f8322b70490323350f8b649b` |
| 4 | `d253732a64be6fc4029ed15f4531c44c508c68002481ca87c7f4fef22f60edfc` | `4d55823a02f4a9953f80f4df81171325b9924d71977deacbd08287a342c05108` |
| 5 | `a5c253140a41ff9e25f862aa04a3824ba696aba51e41531a4a44b409d79dff40` | `654accbc536d691147a6163af38577d97a585f12ccc56742b3a64e677dc51cd6` |
| 6 | `0258dc58e78e134bb1b812e1dba66063c51cb98409b85b642f2106d1a5114b03` | `376b4e76ceaf07ed4cc24bdd44a6ff5d2618014f68e9d20d685c9ab38429f7ab` |
| 7 | `46df2961acfe6e842a96147a5bb06300f1351903c5af578ee88d02d3dec79bd1` | `eeabda7c173f163bab184f79ba80016a308c838e9192175819fc4d1f494d4850` |
