# A tilted inner planar opening is measured by a first-harmonic quadratic integral

A rotational metric on a material annulus can support a relative rotation of two attached rigid pieces if one true realization has an outer horizontal flat opening and an inner tilted flat opening. This requires one physical annular realization with these boundary data. Once it is obtained, the time parameter is a rotation of its material angle; the chosen metric stays fixed for the whole motion. The existence of the tilted opening, the size of the rotation, and the full thickness of the assembled body are separate conditions.

## An exact identity at finite displacement

Use a comparison annulus
\[
 X_0(r,\phi)=r e_r(\phi)+h(r)e_z,\qquad r_-<r<r_+,\qquad w=h'>0.
\]
Suppose \(X=X_0+V\) has the same metric. The same first-harmonic identity applies if the three components of \(I_X-I_{X_0}\) are independent of \(\phi\). Use the orthonormal cylindrical frame at the *material* angle. Let \(a,b,c\) be the cosine, sine, cosine first-harmonic coefficients of the three components of \(V\), with normalization \(1/\pi\) in each angular integral. Let \(A,B,C\) be the cosine, cosine, sine coefficients of
\[
 -|V_r|^2/2,\qquad -|V_\phi|^2/2,\qquad -V_r\cdot V_\phi .
\]
Expansion of the actual three Gram entries gives
\[
 a'+wc'=A,\qquad r(a+b)=B,\qquad r b'-a-b-wc=C .
\]
The derivatives of the material cylindrical frame are included in the last two equations. Eliminating \(a'\) and \(b\) yields
\[
 \boxed{\left(\frac{c}{r}\right)'=
 \frac{C-B'+2B/r+rA}{r^2 w}.}
\]
For the perpendicular channel the coefficients of the displacement are taken against sine, minus cosine, sine, and those of the quadratic terms against sine, sine, minus cosine. The same formula holds. Both statements use the finite displacement of the actual spatial map.

Suppose the two opening collars have their true Euclidean polar metric and are mapped by fixed rigid motions of their material planes. The cosine and sine coefficients \(c/r\) at each opening give the two vertical components of its material horizontal axes. The difference of these two-vectors is exactly the pair of integrals above. If the outer opening is horizontal, the norm of the inner vector is the sine of the inner tilt. The identity is first integrated on a smaller open annulus and then continued to the two physical collar edges. This avoids an assumption on \(1/w\) at a flat edge. For an actual \(C^2\) map, the left side has its true finite limits. A general prescribed quadratic forcing would require its own endpoint estimates.

At first order about the comparison annulus the two tilts agree, even for an intrinsic perturbation through rotational metrics. For a height with angular period \(\pi\), a tilted rigid interior opening is impossible: its height is a constant plus \(r(a\cos\phi+b\sin\phi)\), so both coefficients must vanish. The known flat-ended annulus of [Hu, Theorem B and §§2, 10.5](https://hexagonmath.org/pdf/2611.00534v1) has this half-turn symmetry and genuinely horizontal planar openings. If a perturbation uses only multiples of a single frequency \(n\ge2\), all products retain that periodicity. Two independent waves in modes two and three can contribute a difference frequency one at second order. The displayed integral is a test of its value. Solving both first-order modes, all other metric equations, the flat-edge returns, and retaining a nonzero integral with adequate tilt is an open construction problem.

## Turning one realization into a fixed-metric motion

Choose world coordinates so the outer rigid opening is \(r e_r\) up to a vertical constant. On the inner rigid opening write \(X=d+Q (r e_r)\) with \(Q\in SO(3)\), absorbing a fixed translation. For \(U_t\) rotation about the vertical through angle \(t\), set
\[
 X_t(r,\phi)=U_{-t}X(r,\phi+t),\qquad
 T_t(y)=U_{-t}d+U_{-t}Q U_t Q^T(y-d).
\]
The annular metric is fixed by the material rotation. The outer opening is unchanged pointwise. On the inner opening \(X_t=T_tX\) exactly. Consequently a prescribed initial rigid insert attached to the inner open collar may be carried by \(T_t\), and an outer cap attached to the outer open collar may stay fixed. Both matches hold throughout open neighborhoods in the one material manifold. The two inserts can have general induced metrics. For \(0\le\Theta\le\pi/2\), where \(\Theta\) is the angle of the two oriented normals, the inner rotation angle is
\[
 4\arcsin\!\left(|\sin(t/2)|\sin(\Theta/2)\right).
\]
This follows by multiplying the two unit quaternions about \(e_z\) and \(Qe_z\); the scalar part is \(1-2\sin^2(t/2)\sin^2(\Theta/2)\). The half-turn of the annular material angle therefore rotates the insert by \(2\Theta\), with its center moving from \(d\) to \(U_{-\pi}d\).

The geometric budget is measurable before solving a full motion. With the Hu-type metric \((1+w^2)dr^2+r^2d\phi^2\), fixed-angle paths have length \(L=\int_{r_-}^{r_+}\sqrt{1+w^2}\,dr\). The two opposite marked radial chords eliminate any horizontal or vertical center translation. For the two endpoint isometries \(P_\pm:\mathbb R^2\to\mathbb R^3\) this yields \(\|r_+P_+-r_-P_-\|_{\rm op}\le L\). The two singular values of \(P_+^TP_-\) are \(1,|\cos\Theta|\); for \(0\le\Theta\le\pi/2\), testing its least singular direction gives
\[
 2r_+r_-(1-\cos\Theta)\le L^2-(r_+-r_-)^2 .
\]
If the horizontally developed disk is a single graph over the outer disk, its projected area is \(\pi r_+^2\). The rigid inner disk contributes \(\pi r_-^2|\cos\Theta|\), and the projected annulus area is at most its actual area. Hence
\[
 r_-^2(1-|\cos\Theta|)
 \le 2\int_{r_-}^{r_+} r(\sqrt{1+w^2}-1)\,dr .
\]
If one constructs this realization using a Darboux height, a tilted inner disk has affine height in Euclidean material coordinates. When \(|dz|_g<1\) and the remainder metric is flat on the filled disk, simple connectivity supplies a single-valued development. A local solution only on the open annulus still needs its actual period or a compatible disk fill.

None of these identities enforces global embedding or reach of the annulus and the two assembled pieces. The material displacement and the unmarked image gap must be verified on one actual choice of inserts and poses. For example, two hard point distances measured at the two endpoints can lower-bound the registered material displacement by half their difference, while the diameter difference can lower-bound the rigidly registered Hausdorff distance by the same factor. An annulus and two caps realizing those inequalities together with their full two-sided normal tube have yet to be produced.

## Horizontal center of the inner rigid opening

Use the same two first-harmonic channels and denote their right-hand integrand by \(J=(C-B'+2B/r+rA)/(r^2w)\). If the outer opening is anchored in the comparison plane, then \(c/r=0\) and \(a=0\) there. Throughout the annulus \(c/r=-\int_r^{r_+}J(s)\,ds\). At the inner planar opening the radial cosine and sine coefficients \(a\) are exactly the two horizontal components of its center translation. Indeed the horizontal linear part of a tilted planar isometry contributes only modes zero and two to its radial displacement. Integrating \(a'=A-wc'\) now gives, in either channel,
\[
 d_h=-\int_{r_-}^{r_+} A(r)\,dr+
 \int_{r_-}^{r_+}[r\,w(r)-h(r)+h(r_-)]\,J(r)\,dr .
\]
For an actual \(C^2\) field \(J=(c/r)'\) is bounded up to the opening, which also justifies the interchange of the two ordinary integrals. The inner center travels a horizontal distance \(2|d_h||\sin(t/2)|\) during the prescribed material phase. A candidate can exploit a horizontal center offset as well as tilt; its two real opening circles and all intervening material paths must still be compatible with the same metric and thickness.
