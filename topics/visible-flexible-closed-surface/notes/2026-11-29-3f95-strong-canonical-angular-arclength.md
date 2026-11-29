# A positive full-circle angular chart on the complete R327/M15 field

Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. This procedure consumes the actual six-input field and its frozen arithmetic $g_*$ from [the closest-field continuation](2026-11-29-3f95-strong-99958-frame-and-material-continuation.md). It applies to a new realized successor with its own component identities as well. No new R327 numerical value is asserted here.

## The exact angular subproblem

Write the physical metric of the complete connector in the original parameters $(s,u)$ as $I=E\,ds^2+2F\,ds\,du+G\,du^2$ and its target as $E_*(s)\,ds^2+G_*(s)\,dv^2$. Let $\ell(s)=\int_0^{2\pi}\sqrt G\,du$, $H=E-F^2/G$ and define
$$
\omega=\frac{2\pi}{\ell}\left(\frac F{\sqrt G}\,ds+\sqrt G\,du\right).
$$
Then $I=H\,ds^2+(\ell/2\pi)^2\omega^2$. In an orientation-preserving, degree-one angular coordinate $v=v(s,u)$ preserving $s$, exact isometry forces $H=E_*$ and $v_u=\sqrt{G/G_*}$. Integration gives $\ell=2\pi\sqrt{G_*}$. The cross term then gives $dv=\omega$, hence $d\omega=0$. Conversely these three conditions suffice on the annulus before attachment. The period along a latitude is $2\pi$, so integrating the closed one-form gives a circle-valued coordinate with positive angular derivative. Its additive phase is fixed at one point. To extend by the identity across prescribed ends, both endpoint angular maps and transverse jets must match the fixed exterior charts. In particular a cumulative offset between the endpoint phases cannot be silently removed. The pointwise quantity $|H/E_*-1|$ and the latitude quantity $|(\ell/2\pi)^2/G_*-1|$ are lower bounds for the best relative Gram supremum achievable by any such relabelling. Indeed the two-sided Loewner inequalities persist under taking the Schur complement and integrating the length around a latitude. They do not constrain arbitrary new XYZ fields or a two-coordinate chart.

## Globally regular finite coordinate

The implementation takes $N$ equally spaced angles and the positive samples $p_j(s)=\sqrt{|X_u(s,u_j)|^2+2^{-80}}$ of the actual printed-mouth field. It uses its true $X_{su}$ to differentiate $p_j$ and the analytic inlet plus all 3073 native complex coefficients to evaluate these tangents. The tiny regularizer makes this definition everywhere positive. On each latitude define
$$
c_j=p_j\exp\left(-\frac{p_{j-1}-2p_j+p_{j+1}}{6p_j}\right).
$$
Normalize the $c_j$ by their mean. Let $q(s,u)$ be their periodic centered cardinal cubic B-spline average, with nonnegative partition-of-unity weights. It is strictly positive and has integral $2\pi$. Define $A(s,u)=\int_0^u(q-1)\,du$ by exact quartic primitives on the angular cells. For a fixed $0\le a\le1$ set
$$
v=u+a\chi(s)A(s,u).
$$
Here $t=s/L$ and $\chi=S_5(t/.015)S_5((.72-t)/.12)$ with the clamped quintic smoothstep. The finite mathematical map is specified by the actual source XYZ with its declared literal coefficients, the exact angle $2\pi j/N$, the positive real exponential, and the **exact arithmetic mean** $N^{-1}\sum_j c_j(s)$ at that same $s$. The selected strength $a$ is a literal run parameter. Under this definition the integral of $q$ is exactly $2\pi$ by partition of unity and cyclic index symmetry, so $A$ and its radial derivatives are exactly periodic. The executable approximates those real operations using NumPy, `np.mean` and a finite cumulative sum. Its terminal prefix discrepancy and Newton residual are numerical diagnostics. Treating rounded sample coefficients and their rounded normalization as independently exact numbers would give a different map and could break periodicity at the last cell. No such rounded coefficient table is part of the physical definition or stored as the selected coordinate map. The angular Jacobian $1-a\chi+a\chi q$ is positive everywhere by construction. The angular map has period and degree one. Each sampled end trace $X_u(s,u_j)$ has two continuous radial derivatives in this actual Hermite/spline family, including at the $.095$ inlet join; the matching radial jets are smooth functions of $u$. Together with cubic angular regularity this gives a $C^2$ diffeomorphism. The cutoff gives identity two-jets at both physical ends of its support. Applying the inverse chart before the existing angular phase action on the mother, in the order $X(s,v^{-1}(s,u+\alpha))$, therefore preserves the full physical image at every phase, both arms, the fixed hold and all diameter, Hausdorff and normal-tube properties already established for that particular source.

The exponential cancels the cardinal cubic's leading second-order smoothing while preserving unconditional positivity. On a known smooth angular reparametrization $v=u+.126\sin(3u)/3$ at a latitude with amplitude derivative $.054$ and target $(1,1.23^2)$, an independently executed scalar full-circle fixture gave the following maxima at the same 1451 canonical angles.

| N | Relative Gram after numerical inversion |
|---:|---:|
| 24 | .00294461901 |
| 48 | .00020715492 |
| 96 | .00001338856 |
| 192 | .00000084414 |
| 384 | .00000005286 |

The inverse residual was below $9\,10^{-16}$. These are fixture values, not closed-bridge findings. The physical consumer checks this fixture first and then evaluates several strengths on the old physical angular grid. If one improves, it re-evaluates the selected chart on the original **canonical** full circle by inversion with the true paired physical tangent evaluator. Its zero-step input can be bound to the predecessor's published common-grid maximum. The source geometry uses the same printed R330 mouth convention as the original peak observer; the accurate Hermite correction for physical attachment must enter any final continuous Gram estimate. The map itself is defined from the printed field and can be composed exactly with the accurately corrected physical field.

~~~sh
python -u scripts/3f95_strong_99958_angular_cdf.py "$COLLAR" "$PORT" "$H12" "$H24" "$CORE73" "$WIDE" "$OUT/arc-chart.json" --density 1536 --baseline "$ACTUAL_PEAK"
~~~

Only a direct common-grid decrease selects a new field. The two invariants are sampled diagnostics, and the script states whether a continuous metric certification remains open.

The complete replay also accepts `--cdf --density 1536`. It passes the actual last accepted spatial state and its full canonical baseline directly to this consumer in the same temporary working directory.
