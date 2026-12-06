# R1365. A larger material phase on a certified closed resonant sphere

**Status. Proved for the specified finite Cartesian sphere.** There is a connected closed $C^2$ embedding family with one fixed metric $g$, maximum relative spectral Gram error below $10^{-6}$ for every phase, and
$$
2.61873969<D<2.725,\qquad
\operatorname{reach}(F_t(S^2))\ge .2735>.1D,\qquad
.13209929<\delta_{\rm mat}/D<.155239 .
$$
The quarter-phase lower bound exceeds the upper bound $.12251D$ for every phase of the preceding [R1361 sphere](R1361-a-complete-resonant-sphere-with-certified-metric-and-tube.md). The images in the present family coincide, so $\delta_E=0$. The requested $.2D$ material displacement, positive image displacement and refinement to the original solver tolerance remain open on one family.

## The identified maps and fixed metric

The physical archive has SHA-256 `115788fdcf0aaf48925814286f96e0c2f1e4e20eda595ffee266c99f52f537f3`. The radial source has SHA-256 `b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e`. Start with the order-six solution constructed from the R1361 rotational predictor. Continue at prescribed waist gaps $.33$ and $.36$ using the full nonlinear shoulder and regular spherical Dirichlet disk. Select the shoulder width given by the binary64 number $0.5586728621141176$. With that width fixed, solve at angular orders $8,10,12,14$. The order-14 solve returns gap $0.3599705745992832$. The static continuation chooses the metric before the phase movie starts.

Use the closed Cartesian interpretation of R1361. Each shoulder and disk cell carries its quintic Hermite polynomial from position, first derivative and second derivative. In the angle use the archived real Fourier spectrum through frequency 128. The northern shoulder ends at meridional arclength $1.03560095874069$. On the shoulder $g=ds^2+r(s)^2dq^2$, with the exact twice-integrated cubic acceleration spline followed by the unique quintic bridge to the disk. On the disk $g=\lambda(\xi)^2(d\xi^2+\xi^2dq^2)$ with $\lambda=\ell/(1+a\xi^2)$, using the archived binary64 values $\ell=1.0697674418604652$, $a=0.16279069767441862$. Interpret all defining binary64 coefficients as exact dyadics. Use the exact terminal shoulder jet of the disk in arclength as in R1361, including the first derivative sign. Reflect at the waist to obtain the southern half.

The Gram kernel checks the actual polar and waist Fourier coefficient conditions. Through order two the polar Cartesian expansion is a polynomial in $(\xi\cos q,\xi\sin q)$. The finite remainder and its derivatives of orders zero through two vanish respectively as $O(\xi^3)$, $O(\xi^2)$ and $O(\xi)$. The common arclength jets agree at the disk seam, and the waist reflection matches through order two. Thus the map $X$ is globally $C^2$. The polar disk rotations extend $q\mapsto q+t$ to a smooth action fixing both poles. Set $F_t(s,q)=X(s,q+t)$ for $0\le t\le\pi/2$. Compactness and continuity of derivatives give strong $C^2$ continuity. The rotations are isometries of the specified $g$, so the static Gram bound applies for all $t$.

## Continuous Gram and normal-tube checks

The unchanged directed kernels of R1361 checked this archive under its own SHA. The shoulder metric is intersected with every Cartesian cell. The disk uses exact division of the polar derivatives at the first cell. The two positive semidefinite inequalities test the relative Gram operator on all radial Bernstein controls at 4096 angular nodes. Each polarized quadratic trigonometric polynomial has degree at most 256. The R1360 angular extremum factor and outward arithmetic allowance used in R1361 apply at this same degree and grid. The reported peaks are diagnostics of those tests. The certified threshold is $10^{-6}$.

| Chart | Physical intervals | Gram tests across intersections | Peak Gram diagnostic | Passing normal-tube leaves |
|---|---:|---:|---:|---:|
| Shoulder | 1520 | 1559 | $5.981437802933184\times10^{-7}$ | 1520 |
| Disk | 280 | 280 | $8.354596745321907\times10^{-12}$ | 289 |

Every list of unresolved cells was empty. The four local full-log SHA-256 values, in the order shoulder Gram, disk Gram, shoulder geometry and disk geometry, are `0e277580b2bb94d724c7697e2079653a83106c4f498748a9bf71740a80079d8b`, `e48deb8a866385c15504e913cd5166092c292c74bf556294e10b148a36dcab5a`, `23bc450f2ba414028f3a42ac63d4eecfb85a8b063762747c4afb695ac249f40f`, and `3e44f0c3719169234a667cc6cd2db798becec0bedf8015a8e18ef62a6c060fb5`. These are the actual local complete-range executions on 2026-12-07 (Asia/Taipei). The [public replay workflow](../../../.github/workflows/visible-larger-6b811939-closed36.yml) regenerates the inputs and checks the archive it creates under its own SHA; the actual public replay is recorded below.

For the globally oriented normal $\nu$ the geometric kernel verifies positive area, $|\kappa_i|<3.64$, $|X|<1.3625$, and the strict support inequality
$$
(QX)\cdot\nu>.2735\,\nu^TQ\nu,\qquad Q=\mathrm{diag}(1/16,1,1).
$$
The signed offsets $X+h\nu$, $|h|\le.2735$, are immersions since $.2735\cdot3.64<1$. Their projections along the $e^{tQ}$ flow onto the unit-sphere cross section are local diffeomorphisms by the support inequality. A connected covering of $S^2$ by a compact connected surface has one sheet. At fixed flow orbit the signed-level parameter has derivative $1/(Q(X+h\nu)\cdot\nu)>0$. Hence signed levels are disjoint and the whole normal product is injective. The nearest-point condition now gives the asserted reach, including both hemispheres and the seams. The ball inequality gives $D<2.725$.

## A whole-group material witness

At time $t=\pi/2$ the angular action exchanges the two pairs of opposite cardinal waist labels. Their half-chords are $y,z$, evaluated directly in the exact Fourier position jet at zero meridional arclength. The two symmetries make both chords parallel to their respective transverse coordinate axes. For any $A\in\mathrm E(3)$, the discrepancy between the lengths of a pair before and after the phase is at most twice the largest material discrepancy under $A$, by the reverse triangle inequality. Thus $\delta_{\rm mat}\ge |y-z|$ even for reflections. Exact rational arithmetic gives
$$
|y-z|=\frac{1699912976306981355327}{4722366482869645213696}
      >.3599705745,\qquad
d_{\rm poles}=\frac{5896877567205403}{2251799813685248}>2.61873969 .
$$
Using the preceding diameter upper bound gives the claimed ratio. For an upper bound, align every phase with the axial rotation through the same angle. On a radial Bernstein position control, write $x_k,z_k$ for the real axial and third-coordinate Fourier coefficients and $y_k$ for the imaginary second-coordinate coefficients. By the mirror parities the aligned coordinate discrepancies have bounds
$$
 A=4\sum_{k=1}^{127}|x_k|+2|x_{128}|,\qquad
 B=2\sum_{k=2}^{127}|y_k+z_k|+2\sum_{k=1}^{127}|z_k-y_k|.
$$
These follow by cancellation of the co-rotating frequency one and the triangle inequality at all other frequencies, as in R1361. The squared displacement on each position control is bounded by $A^2+B^2$. Convexity carries the resulting uniform bound to its entire radial interval. Computing the maximum over both charts using exact fractions, including the exact common two-jet on the terminal shoulder cell, gives a squared bound below $(0.406530475)^2$. The `upper` command prints its exact rational value; the original full-output hash is `b08617ca4be85cd054f7aa920205fc1454f17f4bed13aa31b1004efa1a9070bf`. Division by the exact pole chord gives the stated $.155239$ normalized upper bound at every phase. The point sets of all $F_t$ equal the point set of $X$.

## Reproduction

Use the R1361 [source-radius workflow](../../../.github/workflows/visible-larger-199e704e-closed-resonance.yml) through its step that creates `results/radius.npz`. This selects frozen JSON SHA `58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686` from Actions artifact 15906213433, regenerates radius input `806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376`, then constructs the five-field radial source identified above. The numerical code uses Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. The radial-source workflow also pins OSQP 1.1.3, Clarabel 0.11.1, mpmath 1.3.0 and PyYAML 6.0.2.

From the repository root, run the [larger-waist producer](../computations/closed_resonance_036.py) and both unmodified checkers on the archive the producer actually creates.

```bash
export TOPIC=topics/visible-flex-larger-amplitude/computations
export PYTHONPATH="$PWD/$TOPIC"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u "$TOPIC/closed_resonance_036.py" build results/radius.npz results/closed36
sphere=results/closed36/world.npz
digest=$(sha256sum "$sphere" | cut -d' ' -f1)
for patch in shoulder disk; do
    python -u "$TOPIC/199e704e_normal_closed_sphere_gram.py" results/radius.npz "$sphere" "$digest" "$patch"
    python -u "$TOPIC/199e704e_normal_closed_sphere_geometry.py" "$sphere" "$digest" "$patch"
done
python "$TOPIC/closed_resonance_036.py" witness "$sphere"
python "$TOPIC/closed_resonance_036.py" upper "$sphere"
```

A fresh local invocation of the published producer reproduced the full physical archive bit for bit, including its SHA. Any new physical archive must pass these checks under its own identity. The theorem is about the finite archived sphere. At the same fixed metric a higher angular order with unchanged coarse radial solver controls can increase the physical Gram error. Convergence to an exact closed embedding at the original solver tolerance still requires a full fixed-input refinement.

The initially published derived JSON receipt (SHA-256 `ca0fe4ee888a9a8c81756b2d70c6e1b4e6552d7ea05ed30f8e2fa2e4f0396f16`, at commit `02d7b728460b06e1f7ce9876948987947dac8d1a`) was removed from the current tree under root rule 15. All independent inputs, the full producer and kernels, complete commands, actual numerical bounds and output hashes remain. No data file is needed to reconstruct the receipt or the physical archive.

## Completed public cold replay

On 2026-12-07 (Asia/Taipei), [run 47702363828](https://github.com/Rogerhu12/math-research-public/actions/runs/47702363828), job `146249063078`, completed successfully at source commit `6e8bbf8c21fff568dd70a32d9d18a28e8c7ba659`. Its own cold-generated physical archive has SHA-256 `115788fdcf0aaf48925814286f96e0c2f1e4e20eda595ffee266c99f52f537f3`, exactly the archive identified above. The actual job log contains all four complete ranges: 1,559 shoulder Gram intersections, 1,520 shoulder normal-tube leaves, 280 disk Gram cells and 289 disk normal-tube leaves; every unresolved list is empty. The peaks are respectively `5.981437802933184e-7` and `8.354596745321907e-12`. The exact quarter witness, pole chord and uniform upper calculation also completed for that same SHA.

[Artifact 16010605737](https://github.com/Rogerhu12/math-research-public/actions/runs/47702363828/artifacts/16010605737) contains the regenerated outputs; ZIP size is 9,315,348 bytes and ZIP SHA-256 is `de52408f43da6981307569ee23709e90d43a6617caef8931b84d31c2ddc87850`. These runtime outputs are not checked into git. The successful replay does not change the material upper bound, the zero image displacement, or the remaining exact-solution refinement obligation.
