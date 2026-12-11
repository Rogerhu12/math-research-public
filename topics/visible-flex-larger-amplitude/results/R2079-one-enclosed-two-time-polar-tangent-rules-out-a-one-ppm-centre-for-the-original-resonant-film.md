# One enclosed two-time polar tangent rules out a one-ppm center for the original resonant film

**Status: proved for the frozen section-two R2106 position field and material registration specified below.** At one fixed point and material tangent the two induced squared lengths force every common reference metric to incur a relative spectral error greater than $1.0010177$ ppm. Changing the material map or the actual motion gives a different problem. In particular this result is independent of the finite R2118 sphere.

Take the normalized polar radius $y=0.9969653386589747$, material longitude $q=1.292106655911931$, times $t_1=1$, $t_2=0.4058960795336999$, and tangent with coefficients $(0.57425,1)$ in the regular physical radial and angular frame of the R2106 disk. Use the original section-two degree-21 rational time field, $(D,M,K)=(28,25,14)$, ten denominator parameters and the original eleven completed iterations, with the finite position-space coefficients restored by its supplier. All displayed input decimals of the point, tangent, and times denote exact rationals.

Let $a,b$ be the metric evaluated on this tangent at those two times. If both are within a relative error $\epsilon$ of the squared length $c>0$ in a common metric, then $(1-\epsilon)c\le a,b\le(1+\epsilon)c$. Consequently $\epsilon\ge |b-a|/(b+a)$. No spatial continuity, choice of frame or smoothness of the proposed common form can circumvent this scalar inequality at the one specified point.

## Directed evaluation

The original meridian uses $r=1/G(x)$. Propagate the exact initial state to $x=3.2$ in 8192 steps with the original interval Taylor method. This encloses $R=1/G(3.2)$ in $[1.18395492580239,1.18395492581787]$. A floating root estimate supplies a bracket to be checked: the interval propagator advances to both endpoints in 32 further steps and proves strict opposite signs for $G(x)-G(3.2)/y$ there. The enclosure of $G'$ is positive on that bracket. The physical evaluation uses the resulting enclosure
$$
3.2214415927296186<x<3.2214415931296197.
$$
The cylindrical basis and the given direction are transported on this entire box. Half-turn symmetrization of the Cartesian tangent cancels the parity-odd boost terms. In the remaining terms the intervals for $d$ enclose both explicit shoulder and disk endpoint decimals and their binary64 encodings. The $L,b,e,R$ factors also enclose the defining input and the corresponding numerical representation used by the two sources.

Time weights are evaluated by the exact rational Lagrange formula multiplied by the ratio of the positive degree-ten Bernstein denominators. The disk corrections use the binomial expansion for each fixed Jacobi polynomial, its differentiated formula, and the original dyadic position-space matrix and coefficient vectors. Directed arithmetic at 192 bits encloses both Cartesian tangents. The bounded squared lengths were
$$
3.21772165323807 < a < 3.21772168482395,\qquad
3.21772812682334 < b < 3.21772814669064 .
$$
The original unrounded balls give
$$
1.00101773091830 <10^6\frac{b-a}{b+a}< 1.00901301359648 .
$$
Thus even optimizing freely over all three entries of the proposed common metric cannot meet one ppm on this input. The original interval comparison uses only these two times and this one tangent.

## Reproduction

Run 48831352232, job 150146339363, executes `.github/workflows/larger-6b811939-directed-two-time-conflict-on-the-original-cap.yml`. The R2106 state archive is 16539471788, SHA-256 `3b557c5ad81404635f5dda00b078f72cef66bd8ea7a102839497063e0d167053`. The workflow restores the original physical and interval sources and contains the complete `certified_pair.py` (5749 bytes, SHA-256 `0d8c96ae564ddfc12a31840ab1c0566feac74bd743bb10cb87891f5fe90167fa`). The original `frozen-position-basis.npz` is 336243 bytes, SHA-256 `5b715615807e89f1fed6a185f11dd579f2543dad41416975b397c4be371a4a1d`; `directed-pair.json` is 723 bytes, SHA-256 `1012bb41fccc189e403d0f8e934ae7c4a6b0d1d72bffdb090cbf615945216c73`. The compressed return (artifact 16545459566) is 338734 bytes, SHA-256 `2db84486a4fc23ec3bf840c93f21dbc427b21dcc2d0324d36188dc8e7e7806d0`.
