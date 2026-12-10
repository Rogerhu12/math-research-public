# Strictly turning closed meridians and the two periods of a quarter-screw material metric

**Status: the physical perturbation, finite Gauss–Codazzi reconstruction and period reduction below are proved.** The existence of a nonconstant full-stroke solution of the remaining two nonlinear field equations is a further requirement.

## Preserving all the full-stroke geometric bounds at once

In the broad physical input of R1607 let $\beta(q,r)$ be the first half-meridian turning angle, $0\le r\le1$. For one fixed $\gamma>0$ replace it by
$$
 \beta_\gamma=(1-\gamma)\beta+\gamma\pi r.
$$
Use the same positive density law $L(1+e\cos^{2m}\beta_\gamma)$, the original twist applied at the new angle, and the same opposite velocity on the second half. The original ramp and its reflected endpoint have matching derivatives through order three with the adjoining linear and constant pieces. At the two periodic joins the new angle has the same positive angular derivative $\gamma\pi$ and all the other original matching jets. Opposite velocities give exact meridian closure. The original quarter action, root, axis and material labels are unchanged. A rotation in the first two Frenet coordinates leaves the meridian speed independent of time.

As $\gamma\downarrow0$, these position maps and their first two material derivatives converge uniformly in $(h,q,r)$ to those of R1625. This follows by differentiation of the explicit velocity and its partial integral on both halves, with matched derivatives across the moving ramp interfaces. The maps $F_h^\gamma+tN_h^\gamma$ therefore converge in spatial $C^1$ on every closed cylinder strictly inside the R1625 normal tube. Use the closed depth interval $[-.298,.298]$. The R1625 map on it is an embedding, even on a slightly larger interval. An embedding of a compact manifold is $C^1$-open, including at its boundary by restriction from that larger interval. Compact dependence on $h$ makes the required neighborhood uniform. For all sufficiently small fixed positive $\gamma$, all these true normal cylinders stay embedded. The nearest-point argument gives reach at least $.298$. Initial diameter, the four marked positions and both compact image sets are continuous under the same uniform convergence. We can require $D_0^\gamma<2.978$, marked discrepancy $>.2D_0^\gamma$ and positive unlabelled Hausdorff discrepancy at the same time. These are full-stroke statements for this changed physical input. They need no choice of a shorter time window.

The actual endpoint shape must change in a fixed-metric construction. For sufficiently small $\gamma$ the two endpoint differentials differ from their respective broad differentials by less than $.0128$ in operator norm on the old orthonormal material frames. Every length then changes by a factor in $[.9872,1.0128]$. In dimension two each one-form Dirichlet energy, including its minimum in an integral cohomology class, changes by at most $1.0128/.9872$ in either direction. The endpoint energy ratio upper bound from [R1632](R1632-a-conformal-gap-on-the-thick-torus-with-any-material-registration.md) therefore becomes at most $.94987069(1.0128/.9872)^2<.9999$. This gap still exceeds the part-per-million metric tolerance. The proposed Gauss–Codazzi solution below uses the actual changed initial metric and permits a new terminal shape.

At $h=0$ the angular twist vanishes. In the original Frenet frame the displacement is $(\eta x,x,z)$, where $x\le0$ and $z$ is the signed binormal displacement. The meridian lies in the plane spanned by $\eta T+H$ and $B$. Its transverse test is
$$
 (T-\eta H)\cdot F_q=P=1+[\eta'-\kappa(1+\eta^2)]x+\eta\tau z .
$$
Indeed the first two Frenet components of $F_q$ are $1+\eta'x+\eta x_q-\kappa x$ and $x_q+\kappa\eta x-\tau z$. The R1607 root lower bound $.87$ and the physical coefficient tuple give $|\eta|<.061$, $|\eta'|<.245$, $\kappa>-.15$, $|\tau|<2.02$. For example the derivative bound follows by multiplying $(.57a+.43b)(1+|c_2|)+|j|$ by the absolute initial tilt gain and adding four times the absolute camber coefficient. The primitive bound uses $(.57a+.43b)(1/4+|c_2|/8)+|j|/4$ instead. The density is less than $1.33$. Writing $w$ for the positive density and $0\le s\le1$, the first and second displacements are respectively $x(s)=-\int_0^s w\sin\beta_\gamma\,dr$ and $x(1+s)=-\int_s^1 w\sin\beta_\gamma\,dr$. Thus $-1.33<x\le0$. The integrand of $z$ is odd under $r\mapsto1-r$ and changes sign at $r=1/2$, giving $|z|<.665$. The displayed formula gives $P>.38$ for every meridian, uniformly also in $\gamma\in[0,1]$.

Write $t=F_r/|F_r|$, $u=(F_q-(F_q\cdot t)t)/b$, $b=|F_q-(F_q\cdot t)t|$ and $n=t\times u$. Rotating the planar tangent through $\beta_\gamma$ yields
$$
 t_r\cdot n=-\frac{(\beta_\gamma)_r P}
                   {(1+\eta^2\sin^2\beta_\gamma)b}<0 .
$$
The same sign applies on the opposite half. In particular the single initial surface of each selected fixed positive $\gamma$ has strictly negative meridian normal bending everywhere, although its Gaussian curvature can have both signs.

## Two scalar equations on the fixed material torus

Use unit-period material coordinates $(x,y)$ and the initial metric $g=(L\,dx+a\,dy)^2+(b\,dy)^2$. Let $T,U,N$ be the positively oriented orthonormal frame such that $F_x=LT$ and $F_y=aT+bU$. Put
$$
 \alpha=(a_x-L_y)/b,\qquad \beta=(b_x+a\alpha)/L,\qquad H=\alpha_y-\beta_x.
$$
Introduce $k=T_x\cdot N$, $m=U_x\cdot N$, $\ell=T_y\cdot N$, $n=U_y\cdot N$. Torsion cancellation, Gauss, and the two remaining flatness entries read
$$
 \ell=(ak+bm)/L,\qquad kn-\ell m=H=Lb K_g,
$$
$$
 k_y=\ell_x+\beta m-\alpha n,\qquad
 m_y=n_x+\alpha\ell-\beta k .
$$
Indeed the frame generators in body coordinates are the skew matrices of $(m,-k,\alpha)$ and $(n,-\ell,\beta)$ in the $x$ and $y$ directions. Their compatibility gives the displayed three curvature equations. Compatibility of $LT$ and $aT+bU$ gives the two intrinsic connection entries and $L\ell=ak+bm$. Conversely integration of this flat orthogonal frame on the simply connected cover and then of the closed position differential gives a genuine immersion with these three metric entries. Since $k_0<0$ on the actual perturbed initial body, setting $k=k_0 e^s$ eliminates $n=(H+\ell m)/k$ everywhere for the negative branch. No division by $K_g$ is involved. This is a periodic mixed-type boundary problem. The characteristic velocities for the $y$-form at negative curvature are $\ell/k\pm b\sqrt{-K_g}/|k|$.

## Which monodromies must be imposed

For the quarter-screw material action $S(x,y)=(-x,y+1/4)$, choose $k(S)=k$, $m(S)=-m$ in the preceding equations. The lifted first and second fundamental forms then have the original quarter symmetry. By uniqueness of frame and position development there is a proper Euclidean holonomy $A$ for the deck shift $(x,y)\mapsto(x+1,y)$ and an improper Euclidean motion $B$ realizing $S$. The rigid motions satisfy $BAB^{-1}=A^{-1}$ because the deck transformations do. One can compare the developed frames to see the equality, even if the image itself has a special symmetry.

Let $J$ be the orthogonal part of $B$. Assume it has no $+1$ eigenvalue on the selected continuation branch. If the rotational part of $A$ has angle strictly between zero and $\pi$, its unique rotation logarithm has axial vector $w\ne0$. Conjugating by $J$ gives axial vector $-Jw$, whereas taking the inverse gives $-w$. This requires $Jw=w$, impossible. Starting at the actual closed initial body, the rotational part of $A$ is the identity and remains so by continuity; it cannot reach angle $\pi$ without encountering an intermediate angle. Thus $A$ is a translation by a vector $v$ satisfying $Jv=-v$. An improper three-dimensional orthogonal matrix with no $+1$ eigenvalue has a unique negative axis except at $J=-I$; take the branch near the stated quarter, excluding that isolated matrix. The only possible meridional period is translation along this axis. Constraining its one signed component to zero closes every meridian.

The other needed scalar is $\operatorname{tr}J=-1$. Then $J$ is a negative axis together with a genuine right-angle rotation in the transverse plane. The rigid motion $B$ has a unique fixed center because $I-J$ is invertible; $B^4$ is the identity. Thus, on this branch of exact periodic field solutions, these two scalar constraints suffice to close the full developed immersion on the actual material torus. The result concerns periods after solving the field equations. It does not discard boundary data needed to solve those equations.

There is also an a posteriori estimate on a material rectangle. Integrate the frame and position first on $x=0$ then in increasing $x$. Let $R$ be its frame and $\Xi=R_y-R\Omega_y$ for the proposed generators. With torsion and the scalar Gauss relation enforced exactly, the remaining curvature norm is $c=\sqrt{c_1^2+c_2^2}$ for the two Codazzi residuals. The differential equation $\Xi_x=\Xi\Omega_x+R\mathcal F$ and $\Xi(0,y)=0$ give $|\Xi(x,y)|\le\int_0^x c(s,y)ds$. The actual position has $F_x=LRe_1$, and $E=F_y-R(a,b,0)$ satisfies $E_x=\Xi L e_1$, $E(0,y)=0$. Hence
$$
 |E(x,y)|\le\int_0^x L(s,y)\int_0^s c(v,y)\,dv\,ds .
$$
Writing $\delta=|E|/b$, the three errors in the material orthonormal basis are bounded by $0,\delta,2\delta+\delta^2$. This bound concerns the uncut developed rectangle. A periodic extension of an approximate solution must additionally control its actual seam and its derivative corrections.

For a two-mirror material input the boundary data can be simpler. At a material reflection meridian the metric has $a=L_y=b_y=0$ and hence $\alpha=0$. If $m=0$ there, $U_x=0$, so the meridian lies in a plane of constant normal $U$ and the surface meets that plane orthogonally. The first and second material derivatives have the required reflection parities; in particular $F_{xy}$ is normal to the plane and $F_{yy}$ lies within it. When the material fundamental sector is repeated $2n$ times to give one full material period, two such meridians whose planes meet at $\pi/n$ generate an exact dihedral closing by successive reflections. On this branch the sector $0\le y\le1/4$ is reflected four times and the angle is $\pi/2$. A strictly convex closed first meridian of prescribed length can be parameterized by its positive curvature radius as a function of tangent angle. Fix its mean to prescribe length and remove its Fourier modes of orders one to prescribe the two planar displacement periods. Solving the remaining mixed-type equations with $m=0$ on the second boundary and the prescribed dihedral angle still requires a real full-stroke construction.
