# Optimal signed parallel distance and a globally defined position correction on the returned octic sphere

The [three returned octic paths](R935-three-returned-transverse-material-clock-positions-on-the-earlier-octic.md) have different material, curvature and ordered-contact errors. This construction keeps their full coefficients and both temporal legs. It uses the two signed tube radii of a surface to choose directions, and it gives a correction defined even at a singular point of an intermediate parametrization.

## The two sides and the actual initial diameter

Let \(X\) be a compact oriented embedded \(C^3\) surface bounding a region, with outward unit normal \(n\). Write \((-r_-,r_+)\) for the maximal open signed normal tube, inward on the left. At every normal distance in this interval all normal rays have their original base point as unique nearest point, with nonsingular normal coordinates. Values of a radius below mean the supremum of these open admissible distances and are allowed to be infinite. For \(s\) strictly in this interval let \(X_s=X+sn\). Then
\[
 r_-(X_s)=r_-(X)+s,\qquad r_+(X_s)=r_+(X)-s,\qquad
 \operatorname{diam}X_s=\operatorname{diam}X+2s .
\]
Indeed the signed distance from the original boundary is 1-Lipschitz. For \(r,s\) in the tube the distance from \(X(p)+rn(p)\) to the \(s\)-level is at least \(|r-s|\), with equality at \(X(p)+sn(p)\). Any other nearest foot would give another ray at the same normal parameter: the level is regular with normal \(n\), and the sign of the displacement is fixed by its inside or outside. Normal coordinates in the original tube are injective. Thus the entire original tube, translated in its distance coordinate by \(-s\), is admissible for \(X_s\). In particular \(-s\) belongs to its tube. Applying the inclusion to \(X_s\) at \(-s\) gives the reverse bound. Every unit supporting direction \(u\) has an original maximizing point with \(n=u\); the support changes by exactly \(s\) for \(s\geq0\) since \(n\cdot u\leq1\). For negative \(s\) apply the same argument from \(X_s\) back to \(X\). The diameter is the maximal width, so the support identity gives the displayed formula. This uses the normal projection in the sense of Federer's *Curvature Measures*, §4.8, DOI [10.2307/1993504](https://doi.org/10.2307/1993504).

For a path of such surfaces and a scalar offset \(s(t)\) inside each tube, put \(D_0=\operatorname{diam}X(0)\) and \(\tau=(D_0+2s(0))/10\). The two-sided requirement on the offset surfaces is exactly
\[
 \tau-r_-(t)\ \leq\ s(t)\ \leq\ r_+(t)-\tau.
\]
In particular the two signed tube radii must have sum at least \(2\tau\) at each time, and no symmetric thickness greater than their half-sum can be reached by a single regular parallel displacement. If one side is infinite only the finite bound applies. The relation between offset and initial diameter matters because the normalization uses the actual displaced initial body. This observation alone does not establish the two tube radii of any returned numerical surface.

Take \(II_{ij}=n\cdot X_{ij}\), \(h=dX^\top dX\), and \(III=II\,h^{-1}II\). The Weingarten equation is \(dn=-dX\,h^{-1}II\), so \(h_s=h-2sII+s^2III\), \(II_s=II-sIII\), and the normal stays \(n\) on this tube. A principal value \(\kappa\) changes to \(\kappa/(1-s\kappa)\). For a source \(p\), target \(q\), \(d=X(q)-X(p)\), \(e=n(q)-n(p)\), each signed empty-ball test is the quadratic
\[
 |d+se|^2-2\epsilon\tau\,n(p)\cdot(d+se)\ \geq 0,\qquad \epsilon=\pm1 .
\]
Changing the source changes the normal in this formula. At a design time these expressions give explicit proposed offsets using the actual metric, normals and signed partners. They apply literally only to the true constant normal offset of that surface.

## A globally defined correction using six rotated material positions

The true unit normal of a \(C^2\) parametrization may have just one derivative. Further, an as yet unverified immersion may degenerate. For the actual construction take any globally defined \(C^2\) position \(Y(n)\) on the oriented round material \(S^2\). Let \(O_j^\pm\) be rotations through \(\pm h\) about the three positive Cartesian axes, with a fixed rational \(u=\tan(h/2)>0\), \(h<\pi\). Define
\[
 D_j(n)=\frac{Y(O_j^+ n)-Y(O_j^- n)}{2\sin h},\quad
 J(n)=\sum_{(i,j,k)\ {\rm cyclic}} n_i D_j(n)\times D_k(n),\quad
 N(n)=\frac{J(n)}{\sqrt{J(n)\cdot J(n)+\epsilon^2}} .
\]
The last denominator has a strictly positive constant lower bound \(\epsilon\). Every field is \(C^2\), including at the two material poles and at any zero of \(J\). Its norm satisfies \(|N|<1\). As \(h\to0\), \(D_j\to dY(e_j\times n)\). For every oriented orthonormal material frame \((u_1,u_2)\), the determinant of \((e_j\times n,e_k\times n)\) in that frame is \(n_i\) for cyclic \((i,j,k)\). The limiting \(J\) therefore equals \(dY(u_1)\times dY(u_2)\) since \(\sum n_i^2=1\). At regular points it approaches the oriented unit normal after \(\epsilon\to0\). No limiting process is used in the physical candidate.

Use two independent scalar polynomials \(s_0(t),s_1(t)\) on the two native load intervals, both zero at the common middle \(t=0\). For each leg take the actual position
\[
 Z_\ell(t,n)=Y_\ell(t,n)+s_\ell(t)N[Y_\ell(t,\cdot)](n).
\]
The original two quintic clocks give a joint \(C^2\) time path across their common endpoint. Any smooth free Cartesian fields added to \(Y\) are inserted *before* the six rotated evaluations, so their changes affect the correction field as well. It is also possible to add independent Cartesian fields after this correction. This is a finite nonlocal position, and generally differs from the parallel surface \(Y+sn_Y\). Its physical metric and contacts use \(Z\) itself. In particular there is no inherited signed tube or diameter equality for \(Z\). The bound \(D_{\rm initial}(Z)\leq D_{\rm initial}(Y)+2|s_0(1)|\) holds unconditionally by the triangle inequality. The same formula with a lower sign provides a lower bound if the original diameter has a known lower bound.

To evaluate the complete material differential use the oriented geodesic frame at \(n\) and at each \(O_j^\pm n\). The transfer matrix from the original frame to the rotated point has entries \(Q_{ab}=(O_j^\pm u_a)\cdot u'_b\). In geodesic normal coordinates, composition with the sphere isometry sends the first derivatives by \(Q\) and the covariant Hessian by \(Q(\nabla^2Y)Q^\top\); the straight radial geodesics and the connection are preserved. Accordingly only the two derivatives of the same seven original position evaluations are needed. Multiplication, cross product and the positive inverse square root give both actual derivatives of \(N\). This uses no numerical differentiation of an estimated normal. For any shift, recomputing the Gram tensor, principal curvatures, and both orders of the signed ball about \(Z\) uses precisely these position derivatives.

At the two endpoints an interval enclosure for the seven original positions suffices even for the new normal correction. Rotate the true material label by rational matrices from \(\tan(h/2)\), enclose its height and longitude in the original radial-Fourier representation, and use interval products for \(J\). In the normalization take the positive square root of the sum of interval *squares* and \(\epsilon^2\). If the longitude cannot be separated from a pole, bounding all its nonconstant trigonometric modes by \([-1,1]\) remains valid. Thus the actual registered endpoints can be used for both handednesses through the original Davenport certificate. Distinct endpoint offsets may give a nonzero unregistered image difference by a strict diameter separation; a preserved Jacobi moment is a separate possible witness when its hypotheses still hold. All resulting lower bounds concern the same new endpoints. Finite material observations leave the global metric, reach and amplitude criteria to be established on their original domains.

## A common six-jet formula on the two separately frozen materials

The [four projective paths](R935-four-returned-crossed-clock-trajectories-on-the-non-even-projective-sphere.md) have different initial data from the three octic paths. Each parent supplies its own complete position \(Y\), metric, load and two native legs. All seven Cartesian values of an affine change \(AY\) use the same spatially constant matrix \(A\) at a given load. The cross product identity gives \(J[AY]=\operatorname{cof}(A)J[Y]\) even when \(A\) is singular. On each leg set
\[
Z(t,n)=Y_{\rm live}(t,n)+(A(t)-I)Y(t,n)
  + s(t)\frac{v(t,n)}{\sqrt{\epsilon^2+|v(t,n)|^2}},
\qquad v=\operatorname{cof}(A)J[Y].
\]
Here \(Y_{\rm live}\) starts from \(Y\); its five Cartesian numerator fields can then change independently of the affine and transverse parameters. Both \(A-I\) and \(s\) have zero constant term. Therefore the two legs retain their common middle, and the original time clocks make the composite path \(C^2\) across it. Each native leg has its own symmetric matrices and signed offsets. On a branch retaining a proved initial image moment every additional field vanishes through first order in the native load. Other branches admit first-order changes.

With \(N=v/\sqrt{\epsilon^2+|v|^2}\), a variation of the precorrection gives
\[
\delta N=(\epsilon^2+|v|^2)^{-1/2}(I-NN^\top)\,\delta v,\qquad
\delta v=D\operatorname{cof}(A)[\delta A]J[Y].
\]
Each cofactor derivative differentiates two actual rows in the defining cross products. The sphere jets of these expressions give the full two-jet of the parameter variation, including derivatives of the regularized normalization. The independent postcorrection contributes its true spatial position jets directly.

For the whole initial diameter, an interval cover of \(Y_{\rm live}+(A-I)Y\) gains \(2|s(1)|\) by the triangle inequality. For each registered endpoint label use the actual seven-position expression before taking either handedness. A rigorous terminal chord lower bound \(L\) exceeding the initial diameter upper bound \(D\) independently gives \(\delta_E\ge (L-D)/2>0\) by Hausdorff stability of diameter. Each original curvature label and each signed sphere partner is retained at its original load, together with both orientations of each edge. The original floating time-cell controls identify additional material labels; the corrected traces at those labels are finite-load observations. No continuous-in-time constraint follows from these reads.
