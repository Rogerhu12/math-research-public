# R1778. Two finite tangent angles force circular parallels

Let a spatial $C^2$ immersion have metric $ds^2+R(s)^2dq^2$ on a connected regular cylinder with full $2\pi$ parallels. Suppose its **unit angular tangent** has the form
$$
 T=(\cos w\cos\theta,\cos w\sin\theta,\sin w),\qquad
                \theta=q+p.
$$
Suppose $p,w$ are $C^1$ and are trigonometric polynomials in $q$ on each parallel. Assume only local bounds on their degrees, with no bound needed approaching a pole. If $R$ is not constant throughout, the immersion is a surface of revolution with the given $q$ acting by Euclidean rotations. In particular there is no rotating noncircular waist in this representation for a sphere with two regular poles. The restriction on **angles** allows infinitely many harmonics of every Cartesian coordinate. The result differs from the finite-height tests in [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md) and [R1770](R1770-one-moving-angular-phase-without-a-curvature-test.md).

## The transverse identity

Write $U=F_s$, $N=T\times U$. Since $F_q=R T$, one has $U_q=R_s T+R T_s$ and $T_s\cdot U=0$. Also $T_q\cdot U=-R_s$. Thus $T_s$ is parallel to $N$ and
$$
       |T_s\times T_q|^2=R_s^2 |T_s|^2,
$$
including stationary tangents. This gives
$$
 \cos^2 w\big[(\theta_s w_q-\theta_q w_s)^2-R_s^2\theta_s^2\big]
                     =R_s^2 w_s^2.                                    \tag{1}
$$
Both the expression in brackets and the right side are trigonometric polynomials. Indeed the Fourier coefficients are differentiable and the local degree bound also bounds the transverse derivatives.

On any parallel with $R_s\ne0$, suppose $w$ is nonconstant. In $\xi=e^{iq}$ the Laurent polynomial $w$ has a pole at zero or infinity. The function $\cos^2 w$ cannot be rational there, since composition of this transcendental entire function with a pole gives an essential singularity. Equation (1) therefore forces both polynomials to vanish identically, by analytic continuation of the angular expressions alone. Hence $w_s=0$ and $\theta_s^2(w_q^2-R_s^2)=0$. Periodicity precludes $w_q^2=R_s^2$ identically, so $\theta_s=0$. Then $U_q=R_s T$, which integrates on that parallel to $U=(R_s/R)F+v$ with $v$ independent of $q$. The parallel lies on a sphere since $|U|=1$. This last fact alone need not make it planar.

To exclude this possibility let $M=|T_q|^2$ and $\mathcal D=\det(T,T_q,T_{qq})$. At this parallel put $\nu=N\cdot T_q$. Using $T_s=0$, one has $T_q=-R_s U+\nu N$, $U_q=R_s T$ and $N_q=-\nu T$. Thus $M=R_s^2+\nu^2$ and $\mathcal D=-R_s\nu_q$. In particular
$$
              4(M-R_s^2)\mathcal D^2=R_s^2 M_q^2.                      \tag{2}
$$
No division at a zero of $\nu$ is needed. The angular formulas give
$$
 M=w_q^2+\cos^2 w\,\theta_q^2,\qquad
 \mathcal D=\cos w\,(\theta_q w_{qq}-w_q\theta_{qq})
       +\sin w\,(\cos^2 w\,\theta_q^3+2\theta_q w_q^2).
$$
Treat $z=e^{iw}$ as an indeterminate over $\mathbb C(\xi)$. This is valid because for nonconstant $w$ its exponential is transcendental over that field. Indeed along some complex ray to a pole it grows faster than any power of the inverse distance, whereas roots of a fixed polynomial with rational coefficients have at most power growth there by the elementary polynomial root bound. The largest Laurent powers in $M-R_s^2$ and $\mathcal D$ are 2 and 3, with coefficients $\theta_q^2/4$ and $\theta_q^3/(8i)$, both nonzero as functions since the mean turning is one. Thus the left side of (2) has degree eight and the right side at most four. This contradicts (2).

## Circular registration and flat intervals

On the open set $R_s\ne0$ the tilt is constant around every parallel. Closure gives $\sin w=0$ and continuity gives $w_s=0$ there. Then (1) forces $\theta_s=0$. The relation $U=(R_s/R)F+v$ now places the horizontal closed parallel on a planar circle. Its tangent turns once and its speed is $R$, so its radius is $R$. Its phase is constant in $s$ because $T_s=0$. Orthogonality to $F_s$ fixes the horizontal center.

For detail on continuation, the set of parallels with $T$ a horizontal unit circle tangent parametrized with $\theta_q=1$, and $T_s=0$, is closed and contains the closure of the open set just treated. Near any such parallel $\theta_q>0$ and $\cos w\ne0$. On $R_s=0$ equation (1) implies $\theta_s w_q-\theta_q w_s=0$, which also holds on the complementary open set. Change angular variable locally to $\theta$. Then $w$ is independent of $s$ at fixed $\theta$, so the neighborhood is horizontal. At $R_s=0$ the field $U$ is perpendicular to $T,T_q$, hence vertical, and $U_q=0$ gives $T_s=0$. We have proved openness as well. Connectedness proves the claimed registration, including arbitrarily many stationary intervals. For an entirely constant radius a cylinder over any closed unit-speed planar curve shows why some variation is needed.

## Direct complete-shell calculations

A finite exact angle expansion is obstructed. A sequence of growing orders could still converge. The following six inverse designs test the actual error at the required physical stroke. These are distinct from the [R1627 position and tensor designs](../notes/2026-12-10-r1627-static-stresses-and-whole-position-fields.md). The angular entry is enforced **pointwise**, and the unknowns include a spline for the intrinsic circumference.

Use [the complete source](../scripts/r1778-unit-tangent-and-complete-shell.py) with HIGHER_POWER as follows.

|case|height|$k_0$|$d$|$N$|$J$|head|penalty|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.92|.60|1.4|14|6|.524|.014|
|1|.83|.51|1.6|17|7|.516|.028|
|2|.99|.61|1.9|16|7|.532|.035|
|3|.885|.52|2.3|19|8|.505|.011|
|4|.94|.45|1.5|18|8|.513|.065|
|5|.79|.68|2.6|17|8|.541|.008|

Take the R1600 reference $r,h,b,z,e$, the clamped quintic splines in $m=1-\operatorname{sech}(k_0 x)$ on $N$ cells, and $v=\tanh(dx)$. The meridional coordinate is now $x$ before conversion to arclength. With $a_j,c_j,l$ independent splines, take
$$
 R=r e^l,\qquad
 \theta=q+\pi/2+\mathrm{head}\,h\sin2q+r^2\sum_{j=1}^J a_j\sin2jq,
\quad
 w=-2eb\sin(2q)/r+v^3\big[r c_1\sin2q+r^2\sum_{j=2}^J c_j\sin2jq\big].
$$
Use the mean-zero primitive of $R T$ plus the vertical center at height $\mathrm{height}\,z(x)$, and reflect across the waist. Half-turn antisymmetry horizontally and odd vertical derivative ensure closure. At either pole one uses $(R\cos q,R\sin q)$ as coordinates. There $R/r$ has a positive finite limit, its scaled radial derivatives tend to zero at a positive power rate, the horizontal correction is $O(R^3)$ and the leading vertical correction is a radial quadratic plus the second harmonic times $R^2$. Indeed $w$ at first order is a multiple of $R\sin2q$ and the horizontal direction correction is $O(R^2)$. The R1600 asymptotics and spline map give these expansions with two scaled derivatives. Thus the Cartesian maps have $C^2$ poles.

With actual rows $E,F,G$ the design target is $\operatorname{diag}(\langle E\rangle,R^2)$ in $x,q$. The mixed mean is zero by the two mirrors. For a fixed candidate the all-angle material shift, compensated by axial rotation, has the very same maximum relative spectral error against this one radial target as the initial map. The waist contrast is the difference of the two signed axial radii, a lower bound on quarter-shift material displacement modulo all poses by the opposite chords. This unmarked shift alone has congruent images. A successful static design would still need an actual image change. The target changes during the fit, so this is not a fixed-input refinement.

All spline coefficients start at zero except $l=.035$. Use damped Gauss–Newton with the exact spline and angular directional columns, local normal matrices and a check by centered differences. The largest absolute directional discrepancy in the six checks is below $2.1\cdot10^{-9}$. Use $6J+12$ angles per half-turn, the combined spline and physical grids in the source and budgets 70, 140, 220 with curvature factors $.18,1,1.3$ multiplying the listed penalty. Charge the gap against $.665$, the principal magnitude above $3.005$, the norm above $1.622$, and the support margin below $.024$ at offset $.332$ with the R1600 weight. A trial logarithmic-radius coefficient beyond $.72$ in absolute value is rejected. Several solves stall with no accepted step on their last stage. This artificial coefficient restriction and poor conditioning can affect the measured failures.

Audit on two physical grids with 100 and 160 angles per half-turn, respectively 141 and 241 levels to 4, another 90 and 125 through 10 and three polar checks at $12,14,16$. The first six readings are the coarse and fine relative spectral errors at each stage. Then come the final fine relative entries, using the geometric mean of the target diagonal for the mixed entry.

|case|70c|70f|140c|140f|220c|220f|$xx$|$xq$|$qq$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.0135264876823884|0.013549011704477198|0.013450402202449974|0.013471376824157666|0.013788332622424848|0.013799791798363437|0.013799791798363437|0.006067713577447341|9.992007221626409e-16|
|1|0.11158797740736559|0.11231252621172882|0.11158797740736559|0.11231252621172882|0.11158797740736559|0.11231252621172882|0.11231252621172882|0.02326502243643168|1.1102230246251565e-15|
|2|0.011356348915078307|0.011356348915078307|0.025344722011189758|0.025344722011189758|0.025344722011189758|0.025344722011189758|0.025344722011189758|0.0028799762386965003|8.881784197001252e-16|
|3|0.09030964527912233|0.09042166844892274|0.09030964527912233|0.09042166844892274|0.09030964527912233|0.09042166844892274|0.09042166844892274|0.021894912752320445|1.1102230246251565e-15|
|4|0.013001961039516896|0.012994048906307842|0.02565251894624443|0.025786205147784624|0.02565251894624443|0.025786205147784624|0.025786205147784624|0.003174661338046693|9.992007221626409e-16|
|5|0.12425422622366655|0.12567010658550126|0.1283777623193374|0.12995403433464547|0.1283777623193374|0.12995403433464547|0.12995403433464547|0.022473433821356484|1.1102230246251565e-15|

The last fine grid gives the largest absolute curvature, maximum norm, minimum weighted support margin, waist contrast, peak location, minimum $\sqrt{\langle E\rangle}/R$, minimum relative determinant, contrast divided by twice the radius bound, and curvature times twice that bound. Here the bound means the largest sampled norm. The whole image is centrally symmetric so its true diameter is twice the true maximum norm.

|case|curvature|norm|support|gap|$x$|$q$|speed|det|ratio|product|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|3.907990526339088|1.6238750361828675|0.11877018657473035|0.6629408055165011|0.23333333333333334|0.0|0.20242785537086144|0.9910801913538815|0.20412309775844295|12.69217651472238|
|1|8.340848153230528|1.548173157221275|0.10325375956701643|0.6651554296360276|0.21666666666666667|0.0|0.19212913103608556|0.9181241144328101|0.21481945560594656|25.826154438580293|
|2|3.857851277098159|1.6243216850784283|0.13083826947441202|0.6604580926505407|0.2|0.0|0.23360401797628835|0.981254087424387|0.2033027382192005|12.532782974396095|
|3|9.913485267950303|1.5776368732163581|0.11273594859205102|0.669714519586255|0.18333333333333332|0.0|0.205551280974701|0.9265184655146259|0.21225242987028295|31.279759801611092|
|4|3.228056512689448|1.6241257676477385|0.12221786839485996|0.660906538383634|0.25|0.0|0.2144691213358011|0.9811862309268887|0.2034653200967439|10.485539523364062|
|5|7.115049229399|1.5620631614360103|0.0963576172459526|0.6745897805413733|0.15|0.0|0.1834517295673332|0.9127821086688629|0.21592909851392325|22.228312586095704|

Every final sampled contrast ratio exceeds $.20$, but every curvature product exceeds 10. Case 0 has the smallest final sampled metric error, above $.01379$. The peak is much closer to the waist than for the fixed dihedral endpoint films. No embedding or continuous normal tube is certified by these grids.

[Six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48704126715) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. The untracked unit-tangents-global-phase.npz includes case, knots, training levels, all three coefficient states, stage history and both audits.

|case|job|accepted steps|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149710839316|70/40/16|8284|4e4facbb31f1548c18ffc421333f06a2743310e395840e9bde3ecca0791e999f|
|1|149710839438|41/0/0|5004|257e47101b5fbfafc52c326e43fd57e3bd11c1a0080ec8ed792529be415b15ba|
|2|149710839201|50/32/0|7339|c18834a474e605653e37a74ff9f4d7e711158fdf74fe41e2a223081b2d79384f|
|3|149710839373|53/0/0|5691|33251141a086c273a020fc689c282fd7eb179db164450b920333b5a223e56b82|
|4|149710839477|70/29/0|8644|7f03c0f6f7e9952626e53252049bd0338f9d1ab8789ac46cf3c70db58ea588b1|
|5|149710839404|50/28/0|8346|5f6257a9780d86b0e7c2ae9fb7e92c108fa1dce372994e116474876d54a2c5dd|
