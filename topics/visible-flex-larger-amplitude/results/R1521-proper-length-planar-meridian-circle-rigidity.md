# R1521 — Proper-length planar meridians cannot carry a nontrivial latitude-preserving circle isometry

**已证明。Scope.** This is an exact C² rigidity statement for vertical planar meridians parameterized by the same true arclength and for an isometric circle action preserving that arclength scalar. It allows an arbitrary angular clock depending on the arclength and has no finite-angular-spectrum assumption. It does not prohibit changing the orbit latitudes or using spatial meridians.

## 1. Actual surface, endpoints and symmetry

Let
$
X(s,q)=(P(s,q)\cos q,P(s,q)\sin q,Z(s,q)),\quad 0<s<L,\quad
P>0,\quad P_s^2+Z_s^2=1,\quad q\in\mathbb R/(2\pi\mathbb Z).
$
Assume X is a C² immersion and V=(P_q,Z_q) tends to zero at both s=0 and s=L for every q. A common regular pole and an outer circular collar have this property. Assume that on every s-circle at least one point has F=0, for example a common vertical reflection meridian. Its actual first form is
$
E=1,\qquad F=P_sP_q+Z_sZ_q,\qquad G=P^2+P_q^2+Z_q^2.
$
Suppose an isometric circle action preserves s and is transitive on each s-circle.

## 2. The inverse metric forces the actual mixed row to vanish

The scalar g_inverse(ds,ds)=G/(G−F²) is invariant under that action, including after an s-dependent angular reparametrization. It is therefore constant on each orbit. At the stipulated point with F=0 its value is one. Consequently F=0 throughout.

This uses the inverse quadratic form itself, not its square root. No arbitrary coordinate component is substituted for this invariant.

## 3. A C² affine continuation argument forces the whole surface to be rotational

Put U=(P_s,Z_s) and V=(P_q,Z_q). We have |U|=1, U dot V=0, and
$
U\cdot V_s=U\cdot U_q=0.
$
Differentiating U dot V in s shows U_s dot V=0. Also U_s dot U=0. On the open set where V is nonzero, U,V span the plane, so U_s=0 there.

Locally on that open set, U depends only on q, and V_s=U_q also depends only on q. For a fixed q, V is therefore affine in s on each connected component where V is nonzero. Both endpoint limits of that component are zero: at an interior endpoint by continuity, and at an end of the full interval by the stated physical boundary condition. An affine vector function with these two zero limits vanishes identically, a contradiction. Thus P_q=Z_q=0 everywhere.

Only C² mixed derivatives are used. Differentiating U_s once more would require unnecessary third derivatives and is not part of the proof. No curvature sign, support sign or Fourier cutoff is needed.

## 4. An angular-clock-independent quantitative restriction for two actual phases

Consider a registered physical movie moving around these same s-circles with s unchanged. At one material point assume the stated time interval contains two actual phases which visit respectively an F=0 point and a point with the displayed values F,G. Rigid placement of the disk at either phase does not change its first form.

If their actual metrics I0,I1 satisfy (1−epsilon)g<=Ii<=(1+epsilon)g for one frozen g and epsilon<1, inverse Loewner comparison gives
$
\frac{G}{G-F^2}\leq\frac{1+\epsilon}{1-\epsilon},
\qquad
\boxed{\epsilon\geq\frac{F^2}{2G-F^2}.}
$
A full phase circle supplies all such pairs. A shorter time interval only pays the pairs it really contains. The comparison is spectral; componentwise tolerances need the corresponding operator estimate in the actual chart.

This is a restriction on the specified physical action. An arbitrary common-metric path between its endpoint images need not follow the action and is outside the theorem.

## 5. Preserved original finite diagnostic

The complete original proof is notes/R1521-proper-length-planar-action-original.txt (2809 bytes,blobd880e3d6e4f8d03f6efa10b4730a2f045512015d).

The independent diagnostic source scripts/r1521/three_moment_speed_original.js (4987 bytes,c9ab484d37c88c926cf83c044fb4859f6265574f) fixes an even physical turn profile and an odd speed perturbation. This makes the three continuous moments of f,f cos(theta),f sin(theta) exactly zero, preserving meridian length and both endpoints. It prints aggregate counts for its complete2304-word finite grid and all18 independently chosen112x62 audit rows. The complete13790-byte printed return (original Git blob a93b5318b478d0323645817da91fd4d8e16b8b4c) is retained only as original-three-moment-speed.json in the Actions original-output artifact of native run48413964481, SHA-256 67ed8d16e980c16b7639dd7c6d7383e1007f696e0a9ad586bb524c339ac83879. It is reproducible from the literal source with its default run() parameters;no raw output is added to the repository.

There were257 sampled macro-mark candidates and45 sampled curvature/support-filter candidates,with zero intersection;the largest reported mark ratio in the latter group was .043052379. These counts are finite diagnostics,not continuous tube or material-quotient certificates. In the six audited macro-mark rows,the printed CD proxy is40.31–225.48 and the area-clock Gram diagnostic .7159–.9089. Those physical inputs failed;none supplies a qualifying movie. The exact proof above is independent of the sampled filters,chosen audit subset or side estimates.

Source-only verification checks that the literal module loads without invoking its run function. Native artifact retention verifies the exact original byte count and Git blob identity and records its SHA-256. It does not rerun the2304-word or18-audit science.

## 6. Relation to the ongoing construction

R1513 concerns finite true angular spectra;the present theorem permits infinite spectra but fixes the proper-length planar-meridian foliation. R1518 concerns a particular pure one-mode phase formula;the present argument needs no such mode ansatz. Earlier [R741](R741-angle-arclength-and-free-radial-Killing-field-equations.md) and [R930 in the new-mechanism topic](../../visible-flex-new-mechanism/results/R930-a-global-scalar-Killing-potential-and-an-exactly-periodic-material-action.md) already permit changing the radial foliation and give general Killing/area-clock equations;those equations are not reintroduced here as new results. A metadata-first comparison of adjacent result titles and seven complete small sources found those different scopes.

The next physical inputs release the orbit latitude and the meridian heading in space. The full README goal remains open;this theorem is not a general rigidity theorem for a closed flexible surface.
