# R3167 and R3219. Two time laws below .01 ppb on two grids along the inner right Schur arc

**Numerical evidence.** Keep the new initial position of R3127 and its two positions at $a=31/48$, $b=.650625$. In the following tests on $[a,b]$ the denominator is always the induced metric of that same initial position. The numbers are peaks in ppb over both material charts and all tangent directions at the tested nodes. The first cubic and first Hermite laws both pass the target on both grids.

Actual time law | Shift .317 | Shift .863
---|---:|---:
R3167 degree six | .025472 | .027527
First cubic | .008969 | .009311
First polynomial | .011815 | .011201
First Hermite | .009278 | .009278
Second cubic | .028651 | .025082
Second polynomial | .014527 | .014063
Second Hermite | .036888 | .033974

These are sampled tests. Curvature, reach and the entire space-time domain have not been certified on this bridge. In particular the same Schur initial position must be used in any extension. Smaller errors at the fitted times can make the actual interpolant worse.

**Seed.** Write $u=(t-a)/(b-a)$, $w=4u(1-u)$ and $P$ for the R2151 background. To $P(t)$ add the secant between the two displacements of the R3127 positions from $P(a),P(b)$. Add $w$ times the degree-four interpolant of the five last saved R3167 fields on the $(274,180,72)$ band of R3127. Throughout, first-kind nodes of order $m$ are $(1-\cos((i+1/2)\pi/m))/2$, $0\le i<m$. The seed fit uses order five with least squares sampled at order fifteen. In the R3127 orthonormal frame subtract the endpoint secant of the signed Gram errors and divide by $w$. Use conjugate gradients on the linearized normal equations preconditioned by the five individual spatial factorizations. The four stages use the parameters in the linked source. This brings the observed peak down from about 227 ppb.

**Correction.** Use the R3127 $(1229,768,92)$ band with 553104 Cartesian coefficients. At the seven first-kind nodes let $Y$ denote the degree-six seed including its background, $r$ its Gram error and
$$
 f=\frac{r-(1-w)((1-u)r(0)+ur(1))}{w}.
$$
For the added position $wV$, the error after subtraction and division becomes $f+J_Y V+w Q(V)$ with the R3099 convention. Write $B$ for twice the polarization of $Q$. Start from zero, use $T$ from R3099 with the current linearization $J_{Y+wV}$, free waist, weight cap 35 and mean addition $10^{-28}$. The two successive exponent and damping pairs are $(.17,3\cdot10^{-14}),(.44,5\cdot10^{-15})$. Take $d=T(f+J_YV+wQ(V))$ and $V_+=V+d+T(wQ(d))$. For the velocity use $h=f'+B(Y',V_+)+w'Q(V_+)$, differentiating $f,Y$ by order-seven interpolation. Start with $z=T(h)$, replace twice by $T(h+wB(V_+-V,z))$.

The cubic is the not-a-knot interpolant of the actual $wV_+$ values with zero endpoints added. The polynomial is $w$ times interpolation of $V_+$ at all seven nodes. Hermite uses $w$ times the piecewise cubic on the seven nodes with data $(V_+,z)$, extending the extreme polynomials to the two ends. All three positions agree at the seven fitted times and the two prescribed ends.

Fit using five midpoint samples per distinct fine cell and 209 midpoint angles plus endpoints. For each check use four radii per distinct fine cell, the fine knots, the $(434,284,83)$ knots and 331 angles plus endpoints, with the listed shifts as fractions of a step. Use the order-20 cosine grid including endpoints, all seven first-kind nodes, and $(i+\mathrm{shift})/9$ for $0\le i<9$. For example the first cubic peak occurs at $u=.3685555555555556$ on the first check and $u=.20610737385376343$ on the second.

[Seed run](https://github.com/Rogerhu12/math-research-public/actions/runs/49061475071), part 2, [source](https://github.com/Rogerhu12/math-research-public/commit/0562a476265ffabedf59ce5affe6fb598c8cf558), artifact 16657343133. [Correction run](https://github.com/Rogerhu12/math-research-public/actions/runs/49070140184), [source](https://github.com/Rogerhu12/math-research-public/commit/85370f72a8bdc5b0ce21bb2b27932e07e9f3d4d0), artifact 16661567387. State and report SHA-256 in run order

```
909dceb0e00d032f9cce96caf995607d60d9103dd009ea516a2e2297a7956cb6
290610d7e4fbdf24b4dea65b2f66d6f90646a612819c37834bc7d1cd8fd5accb
c303a3b647acf25acd5ef2761006229ca08a3ad4e6f1eeb310c734345e361673
8d89dc280403a146a41ca878aeed3912a6a1ee2b388e2fcce400ccdfab23d4a0
```
