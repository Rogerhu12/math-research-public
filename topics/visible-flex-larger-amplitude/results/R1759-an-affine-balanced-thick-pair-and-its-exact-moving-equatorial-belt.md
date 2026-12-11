# An affine-balanced thick pair and its exact moving equatorial belt

**Status: proved.** For each of the fixed distortions $\epsilon=\delta=1/1000$ and $1/4000$, there exists a pair of noncongruent closed $C^2$ isometric embedded spheres with equal total signed mean curvature. Each has diameter $<3.2$ and reach $\ge.32$. The two marked positions differ by $>.6423$ modulo the full Euclidean group. On a common positive-width equatorial material annulus they are the endpoints of an exact, strongly spatially $C^2$-continuous isometric movie. The extension of that movie over both closed polar disks with the same full metric is open.

## A parameter interval with interchanged endpoints

Fix the narrow physical reference of [R1751](R1751-two-sided-reach-on-four-pairs-of-closed-isometric-jacobi-spheres.md), $s=.12,L=.78,e_2=.323,e_8=.000035$. In its material fields use phase zero for $j=2$ and phase $2\psi$ for $j=8$, replacing both trigonometric arguments $jq$ in the field by $jq+2\psi$ for the latter. Let $Y_\psi$ be their weighted sum. With $R_\psi$ the vertical rotation, define
$$
 T_\psi=R_\psi T_0R_{-\psi},\qquad
 T_0=\begin{pmatrix}1+\delta&0&\epsilon\\0&1&\epsilon\\0&0&1\end{pmatrix},\quad
 P_{\pm,\psi}=T_\psi X\pm T_\psi^{-\top}Y_\psi,\qquad 0\le\psi\le\pi/2.
$$
This is the elementary affine invariance of the linearized isometry equation: $\langle T_\psi dX,T_\psi^{-\top}dY_\psi\rangle=\langle dX,dY_\psi\rangle$. Its symmetric part vanishes by the two mode equations, for every constant angular phase of either mode. The positive metric on both positions at one $\psi$ is therefore exactly
$$
 g_\psi=d(T_\psi X)^\top d(T_\psi X)+d(T_\psi^{-\top}Y_\psi)^\top d(T_\psi^{-\top}Y_\psi).
$$
Let $I(P)=\int_P H\,dA$, with outward orientation and the half-trace convention of R1755. Upon setting $\psi=\pi/2$, rotating the ambient frame back by a quarter turn and replacing $q$ by $q+\pi/2$ leave the reference at $\psi=0$. They negate the second mode by its angular frequency and negate the eighth by its added phase $\pi$. The two endpoint images at the right are interchanged copies of the two at the left. Thus the continuous function $I(P_{+,\psi})-I(P_{-,\psi})$ has opposite endpoint values or a zero endpoint. It vanishes at some $\psi_*$. Freeze that value and its metric from now on. In particular the numerical sign estimates for the earlier, untilted four pairs are not required by this existence argument.

## Noncongruence and the two material labels

Write $A_\psi$ for the horizontal block of $T_\psi$ and $v_\psi=R_\psi(\epsilon,\epsilon)$ for its horizontal shear. The two poles are the only points where a graph chart of the image is not $C^3$. Indeed, in horizontal coordinates $u$ centered at the north pole its leading height term after subtracting the constant is a nonzero common multiple of
$$
 \pm\frac{Q(A_\psi^{-1}u)}{|\log |u||},\qquad Q(x,y)=x^2-y^2 .
$$
To see this use the estimates of R1735 and R1751: the second-mode vertical term is $c r^2\cos(2q)/|\log r|$, the common radial height is $O(r^2/|\log r|^2)$ and the second-mode horizontal term is $O(r^3/|\log r|^3)$. Inverting $u=A_\psi(r e_r)+O(r^2/|\log r|^2)$ leaves the displayed leading term unchanged. The vertical component added to $T_\psi^{-\top}Y_\psi$ by the horizontal part of $Y_\psi$ is also of smaller order. The term is $o(|u|^2)$ but is larger than $O(|u|^3)$ on a ray with $Q\ne0$. Both poles have horizontal tangent planes; all other points are analytic.

Both spheres are centrally symmetric because $q\mapsto q+\pi$, $y\mapsto-y$ sends the position to its negative, including for arbitrary eighth-mode phase. An ambient congruence can therefore be composed with central inversion to fix each pole, whose positions agree in the two images. The line joining them has direction $(v_\psi,1)$. An orthogonal map fixing this vector and preserving the horizontal plane fixes the vertical unit vector and $v_\psi$. Its horizontal action must be the identity or reflection across $v_\psi$. For either map to reverse the leading quadratic form, the form must vanish both on $v_\psi$ and on its horizontal perpendicular, since the latter is fixed up to sign. But $A_\psi^{-1}v_\psi$ and $A_\psi^{-1}v_\psi^\perp$ are linearly independent and not orthogonal: up to rotation they are scalar multiples of $((1+\delta)^{-1},1)$ and $(-(1+\delta)^{-1},1)$. Two independent null directions of $Q$ are orthogonal. This excludes every congruence throughout the parameter interval, including at $\psi_*$.

At $(0,0),(0,\pi)$ each chord is twice the norm of $T_\psi e_x\pm T_\psi^{-\top}Y_\psi(0,0)$. The endpoint RMS or supremum over all rigid motions is at least half the difference of the two chord lengths in absolute value. Now $\|T_\psi e_x-e_x\|\le\delta$, $\|T_\psi^{-\top}-I\|\le\delta+\sqrt{2}\epsilon$, and $\|Y_\psi(0,0)-e_2 e_x\|\le e_8$. Consequently the material lower bound is
$$
 2e_2-2[\delta+(\delta+\sqrt2\epsilon)(e_2+e_8)+e_8]>.6423 .
$$
This pays $.2D_0$ with the genuine diameter estimate below.

## The whole parameter interval is admissible

The directed certificate uses the actual radial solutions, two spatial derivatives and the infinite-tail bounds of R1751. It encloses both signs and all of $0\le y<\infty$, including the limit at infinity. The eighth-mode sine and cosine are independently enclosed by $[-1,1]$ on each angular box. For the unaltered second harmonic use its exact interval on $q\in[0,\pi/2]$; the reflections of the original coordinate circle suffice because the full range of higher-mode phases and of the distortion orientation is already admitted. Equivalently one may reflect both horizontal frames and use the same independent coefficient error bounds.

For clarity on the new terms, before distortion denote the reference and signed mode horizontal components of a derivative jet by $X_h,Y_h$ in units of $r$, and their vertical components by $X_v,Y_v$ in units of $r^2$. The transformed horizontal value in units of $r$ differs from $X_h+Y_h$ by at most $\delta(|X_h|_1+|Y_h|_1)+1.415\epsilon\,r|X_v|$ in each coordinate. The vertical value in units of $r^2$ differs from $X_v+Y_v$ by at most $1.415\epsilon\,|Y_h/r|_1$, since $\|A_\psi^{-1}v_\psi\|\le\sqrt2\epsilon$. The stable extra radial factors in this last bound are $G^{-1}H^{-2}$ times $f_jG^2$, $(f'_j-u f_j)G^2$ and $(f''_j-2u f'_j+(u^2-u')f_j)G^2$, respectively, where $u=G'/G$. The position bound uses the physical value $v_\psi z$ directly at a pole. These inequalities apply also to each second derivative. The compact Taylor enclosures and the tail never divide by $r$ at its zero.

The verified tests are $|P|^2<64/25$, $(25/8)g_\psi\pm\mathrm{II}$ positive definite, and $N\cdot MP>(8/25)N\cdot MN$ with $M=\operatorname{diag}(1,1,1/2)$ on both signs. By the common transversal flow argument in R1751 they imply embedding and reach $\ge8/25$ on the complete sphere. The fixed positive distortions, parameter continuum and eighth-mode phases are all included in these enclosures.

## A single fixed metric on a moving belt

Return to one chosen root $\psi_*$. Write $T=T_{\psi_*}$, $p=LTe_z$, $n=p/|p|$ and $\Pi=I-nn^\top$. At the waist $P_y=p$ along the entire curve for both endpoints, as $a_j'=b_j'=0$ there. In particular its mixed second derivative $P_{yq}$ vanishes. On the horizontal plane set $B_1=\Pi T$ and $B_2=T^{-\top}$, both maps to $p^\perp$. Then $B_1^\top B_2=I$. If $Y_h(q)$ is the undistorted horizontal waist field, form the projected curves
$$
 \gamma_\beta(q)=B_1 e_r+\beta B_2 Y_h(q),\qquad -1\le\beta\le1.
$$
They are strictly convex. In fact $C=B_1^{-1}B_2=(B_1^\top B_1)^{-1}$ has eigenvalues in $[(1+\delta)^{-2},1+2\epsilon^2]$: $T$ on horizontal vectors has singular values between $1$ and $1+\delta$, and $\Pi$ decreases their lengths by at most the factor $1/\sqrt{1+2\epsilon^2}$. Thus $\|C-I\|<.0021$. Before applying $C$, the derivative of $Y_h$ is $-S e_r$ with $S=\sum_j(j-1/j)e_j\sin(jq+\phi_j)$. The curvature numerator of $e_r+\beta Y_h$ is $1+\beta S'+\beta^2S^2$. It is $> .028$, while $|Y_h'|<.485$ and $|Y_h''|<1.46$. Replacing $Y_h$ by $C Y_h$ changes the determinant by at most
$$
 .0021[.485(1+1.46)+(1+.485)1.46]+(.0021)^2(.485)(1.46)<.0072 .
$$
The tangent winding is one by continuity from $\beta=0$, so positive signed curvature gives embedded convex ovals.

Let $\ell_\beta$ be the length of $\gamma_\beta$. The two endpoint projections have identical speed at each material label: the full Gram $g_{qq}$ agrees and their heights along $n$ are both $h(q)=n\cdot T e_r$. Rescale $\gamma_\beta$ by $\ell_+/\ell_\beta$ and choose its strictly increasing angular clock $Q_\beta(q)$, fixing zero, to match the positive material speed $|\gamma_+'(q)|$. Define the actual waist by this reparametrized planar position plus $h(q)n$, prescribing $F_y=p$. Both endpoints recover their exact original waist positions and transversal derivatives. The $qq,yq,yy$ rows on the initial curve are exactly those of $g_{\psi_*}$. The prescribed curve jets agree with its tangential connection: $\partial_qF_y=0$ as on the original waist, while dotting $F_{qq}$ with $F_q,p$ respectively differentiates the two prescribed metric entries. Its $m=\mathrm{II}_{yq}$ is zero, and $b=\mathrm{II}_{qq}$ is nowhere zero by strict convexity of the projected oval.

The analytic Gauss–Codazzi equations in $(m,b)$ solve for the two $y$ derivatives after setting $\mathrm{II}_{yy}=(K\det g+m^2)/b$. Their right-hand sides are analytic in the data, $m,b$ and their first angular derivatives near the waist. Cauchy–Kowalevski with the analytic parameters and compactness of the material circle and $\beta$ interval give a common positive $y$ width. The solutions agree on overlapping patches by uniqueness and are periodic in $q$. Developing the frame in $y$ from the complete, periodic prescribed position and tangents gives periodic Cartesian positions. Gauss–Codazzi and the matched initial tangential connection propagate the $q$ frame and position equations. Uniqueness recovers the exact original endpoint belts. The family remains embedded on a sufficiently narrow uniform belt, since the initial projected ovals are embedded, $p$ is uniformly transverse to the ovals, and the parameter interval is compact. The whole polar filling and its intermediate quantitative normal tube are distinct remaining conditions.

Reproduce with [affine_phase_tube.py](../scripts/r1759/affine_phase_tube.py). Original run 48707418475. Both AFFINE_PHASE_TUBE words returned the complete compact and infinite-tail certificate; uniform weights $1/4,3/8,1/2$ all passed.

| Word | Job | Accepted compact slabs | Maximum subdivision | SHA-256 of phase_family_tube.json |
|---|---:|---:|---:|---|
| one_thousandth | 149722005796 | 3677 | 5 | cb0c0134d9ab32c4e7d82c7ad2e694f5ee7fceba4a622b91cceeeb71ca1d7722 |
| one_four_thousandth | 149722006042 | 3611 | 4 | fd7a8cd229a666b5002f9b155a1d1c0aa8cf47ae819655d55ee4af68619f0f7c |
