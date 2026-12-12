# A curvature interval for the full time continuum and an automatic Cartesian pole jet

**Proved.** For the [actual five-waist clock](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) we give a radial first-order system with two free scalar functions of the material coordinates. One allows the meridians to bend intrinsically. The second runs over the exact intersection of the open focal constraints for **all** times at once. It has an unrestricted real coordinate as long as the intersection is nonempty. Starting at the waist, analytic choices give local convergent solutions, even through the sign changes of the Gaussian curvature there.

There is a sufficient shooting condition at a single terminal radius. Under the regular limits specified below, the two Cartesian Hessian compatibility equations, one winding, pole on the prescribed axis and pole height bound all follow. No independent endpoint constraints for those quantities need be imposed. If the controls reach that radius with the stated inequalities, this gives an exact solution at the required amplitude and reach. Existence of controls doing so is open.

## One intersection, one unknown curvature

Use arclength $s=C\phi$ at the waist with $C=1.0477$, $R=.29869$, $c=1/R$. Let $r$ increase towards the upper pole. Seek
$$
 g=a^2 ds^2+b^2 dr^2,\quad T=X_s/a,\quad Q=X_r/b,\quad n=T\times Q,\qquad
 S=dn=\begin{pmatrix} k&h\\ h&l\end{pmatrix}_{T,Q}.
$$
The matrix convention uses positive curvatures on an outward oriented round sphere. The functions $a,b$ are common to the whole movie. The other fields also depend on $t\in[0,1]$. Work in the class $0<k<c$. In this frame the second principal minor tests for $cI\pm S>0$ are
$$
 -c+\frac{h^2}{c+k}<l<c-\frac{h^2}{c-k}.
$$
Equivalently, writing $K=kl-h^2$,
$$
 L_t=-ck-\frac{c h^2}{c+k}<K<U_t=ck-\frac{c h^2}{c-k}. \tag{1}
$$
Consequently at fixed $(s,r)$ a common $K$ exists exactly when $\max_t L_t<\min_t U_t$. In that interval take
$$
 z=K+\int_0^1\left(\frac1{U_t-K}-\frac1{K-L_t}\right)dt . \tag{2}
$$
Assume Lipschitz dependence in $t$. At an upper contact, $U_t-\min U$ grows at most linearly in the distance to a minimizer. The first integral diverges to positive infinity at the upper endpoint, also for a one-sided contact. The other term stays bounded there. The lower endpoint works with reversed signs. The derivative in $K$ is at least one, so (2) gives every real $z$, and $K$ as a function of $z$ is 1-Lipschitz. This avoids differentiating moving extremizers.

In the Banach algebra of Lipschitz functions of $t$ with norm $\|\cdot\|_\infty+\operatorname{Lip}(\cdot)$, inversion is analytic at each invertible element by its geometric series. Integration is bounded. In particular (2) and its inverse in $K$ are analytic in the data wherever the gaps are strict. One can see the latter directly by iterating $K\mapsto K-(\Psi(K)-z)/\Psi'(K_0)$, with $\Psi$ the right side of (2) and the denominator fixed at the starting data. On a small complex product neighborhood this is a contraction in $K$ on a disk centered at $K_0$, since the derivative vanishes at the base point. Thus even a change of the active time causes no loss of analyticity in $s,r$.

## First-order dynamics and the actual waist

Choose $b>0$ and $z$ as the two controls. Write $p=a_r/b$, $d=b_s/a$. Evaluate $K$ by (2) and set $l=(K+h^2)/k$ at every time. Evolve
$$
\begin{aligned}
 a_r&=bp,&p_r&=-abK-d_s,\\
 k_r&=(b/a)\{h_s+p(l-k)\}+2dh,&
 h_r&=(b/a)(l_s-2ph)+d(l-k). \tag{3}
\end{aligned}
$$
Only $s$-derivatives through order one of the unknowns occur. For example $d_s=b_{ss}/a-b_s a_s/a^2$, and $l_s$ uses the derivative of the implicit analytic inverse. The moving frames satisfy
$$
\begin{array}{lll}
 T_s=-pQ-akn,& Q_s=pT-ahn,& n_s=akT+ahQ,\\
 T_r=dQ-bhn,& Q_r=-dT-bln,& n_r=bhT+blQ .
\end{array} \tag{4}
$$
Equating the two orders of differentiation in (4) gives (3) and $K=kl-h^2$. Conversely solve the second row from a waist frame satisfying the first row. Skew symmetry preserves orthonormality and the first-row residual solves a homogeneous linear system in $r$ by (3), hence vanishes. The equality $(aT)_r=(bQ)_s$ then allows integration of $X_r=bQ$ from the closed waist. This has $X_s=aT$ with no period to adjust. It proves equality of the full metric at every time. The function $b$ allows $Q_r$ to have its tangential part $-dT$, so all the meridians need not be geodesics.

At $r=0$ take $a=1,p=0$, $X=O_t$, $Q=e_3$ and $T=\partial_s O_t$ with $k=q_t/C$, $h=0$ in the notation of the linked clock. Here $q_t$ is its turning rate and $K_*=.948J$. Take $b(s,0)=1$, $b_r(s,0)=0$, and the value of $z$ from (2) at $K=K_*$. The strict inequalities $q_t>.08$, $C-Rq_t>.02$, $q_t\pm RC K_*>.004$ established there show exactly that $0<k<c$ and $L_t<K_*<U_t$ uniformly. In particular the system starts at the original adjusted normal acceleration $X_{rr}=-K_* n/k$. The initial curve, frame and scalar fields are real analytic in $s$ with values in the Lipschitz algebra, since the turn coefficients are piecewise affine and the angular harmonics finite. These facts give analytic initial data for (2) as well.

For analytic controls with these initial values, the radial Taylor recursion converges locally for the whole movie. Here are details to allow for the continuum of unknown times. Subtract the initial functions, use the maximum norm on the product of the two scalar and two Lipschitz components, and denote the resulting unknown by $V$. At a fixed real base point, put $x=s-s_0$. The right side is complex analytic and bounded near zero in $(x,r,V,V_x)$. Its degree $j$ homogeneous polynomial on this product space has diagonal norm at most $D B_0^j$ by the scalar Cauchy bound on complex lines. Its associated symmetric multilinear form has norm at most $D B_0^j j^j/j!$ for $j\ge1$, by extracting the product of $j$ distinct scalar variables on the polydisk of radii $1/j$ after summing their multiples of unit vectors. Thus a coefficient majorant after substitution is
$$
 \frac D{1-B(x+r+W+P)},\qquad B\ge eB_0,\quad D,B\ge1
$$
when $W,P$ majorize $V,V_x$ in norm. Choose $\lambda=16BD$, $y=x+\lambda r$. Solve
$$
 W(0)=0,\quad W'=P,\qquad P=\frac{D/\lambda}{1-B(y+W+P)} .
$$
For $|y|,|W|,|P|\le1/(8B)$ the last right side maps the $P$ disk inside itself, with derivatives in $W,P$ at most $.16$. Iterating there and then integrating for $W$ are contractions (the implicit Lipschitz bound is at most $.16/.84$). Both operations preserve nonnegative coefficients starting from zero. The function $W(x+\lambda r)$ majorizes $V$ by induction on the radial order, since its $r$-derivative majorizes the displayed right side. Compactness in $s$ and uniqueness of the Taylor recursion give one positive width and periodicity. Smaller closed bands have geometric convergence with two spatial derivatives by analyticity. Reconstruct (4) and the positions by linear ordinary equations and integration on the same band, shrinking it if necessary.

## A sufficient pole condition

Impose the two planar reflection symmetries of the original data by taking $b,z$ invariant under $s\mapsto-s$ and $s\mapsto \pi C-s$ modulo $2\pi C$. Under either material reflection $h,d$ change sign and $a,p,k,l$ are even. The equations and the waist data are equivariant, with the corresponding coordinate reflection on positions. This gives the two symmetries by uniqueness. Assume an analytic solution on $0\le r<H$ with $a,b>0$, $0<k<c$ and the strict interval (1) throughout. In addition assume the following limits uniformly in the family, with $\rho=H-r$.

* For a positive smooth periodic $w(s)$,
  $a=\rho w+O(\rho^3)$ in $C^1_s$, $p=-w+O(\rho^2)$, $b=1+O(\rho^3)$ in $C^1_s$ and $b_r=O(\rho^2)$.
* The fields $k,h,l$ and their first $s$ derivatives extend continuously to $H$, with $k>0$ and $K(H,s)$ a positive constant.
* On the punctured cap $Q_3>0$.

The endpoint conditions are on scalar data. We prove that the position has an ordinary $C^2$ pole in a **single material chart**. In particular there is no extra matching of an angular family of normal curvatures to a Hessian.

First $d=O(\rho^2)$, so (4) has bounded coefficients with continuous limits. The frames and the position have continuous limits, with angular derivatives given by the limiting first row of (4) and $X_s=aT$. Thus $X$ collapses to a point and $n$ becomes independent of $s$. At the limit put $e=-Q$ and $\theta=\int_0^s w(\sigma)\,d\sigma$. We have $e_\theta=T$, $T_\theta=-e$. Periodicity forces $\int w\,ds=2\pi m$ over one period, with $m$ a positive integer. Since $Q_3\ge0$ in the limit throughout this rotation, its plane is horizontal. For all earlier radii $T$ cannot be vertical because it is perpendicular to $Q$ with $Q_3>0$. The horizontal projection of $T$ therefore retains winding one from the waist, also at the limiting radius. Hence $m=1$ and $n=e\times T=e_3$ there. The collapse point is on the vertical axis by both reflections.

Use $(\rho\cos\theta,\rho\sin\theta)$ as material coordinates. Write the limiting curvatures with the same letters. In (3) each bracket multiplying $b/a$ must tend to zero. Indeed if its limit at fixed $s,t$ were nonzero, the corresponding $r$ derivative would have fixed sign and magnitude bounded below by a positive multiple of $1/\rho$ near the endpoint, contradicting convergence. It follows that
$$
 h_\theta=l-k,\qquad l_\theta=-2h.
$$
Since $kl-h^2$ is constant and $l>0$, differentiation gives $k_\theta=2h$. Thus
$$
 B=\begin{pmatrix} l&-h\\-h&k\end{pmatrix},\quad
 B_\theta=BJ-JB,\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
In particular $\mathcal R_\theta B\mathcal R_\theta^T$ is **constant** using planar rotations in the material chart.

To verify that this is the needed Hessian, set $u=a/w$. The derivatives $X_\rho=-bQ$ and $X_\theta/\rho=uT/\rho$ limit to the frame $e,T$ rotating with $\theta$, so the first Cartesian derivative tends to one isometry. In the moving polar orthonormal basis the ordinary Hessian entries are
$$
\begin{aligned}
 X_{\rho\rho}&=-b_\rho Q-bdT-b^2 l n,\\
 X_{\rho\theta}/\rho-X_\theta/\rho^2
  &=-b_\theta Q/\rho-(bp/(w\rho)+u/\rho^2)T+bu h n/\rho,\\
 X_{\theta\theta}/\rho^2+X_\rho/\rho
  &=u_\theta T/\rho^2-(up/(w\rho^2)+b/\rho)Q-u^2 k n/\rho^2 .
\end{aligned}
$$
All tangential terms tend to zero using $u=\rho+O(\rho^3)$ in $C^1_\theta$. The normal matrix tends to $-B n$ in this moving basis. In fixed coordinates it therefore has one continuous limit by the rotation identity. Integrating first derivatives and then second derivatives along radii gives the $C^2$ extension at zero. The limits and all the estimates are uniform, giving continuity in $t$ into $C^2$ including at the pole.

## Remaining global inequalities

Reflect the upper cap in height zero. At the waist $X_r=e_3$ and $X_{rr}$ is horizontal, so the gluing gives a $C^2$ sphere. Off the poles $Q_3>0$ on the upper side and reflection imply the vertical height has nonzero differential. The upper pole height is automatically at least $R$. For the height function $f=X_3$ on the upper disk, follow the vector field $\nabla f/|\nabla f|^2$ from the waist. Its height increases at unit rate, and compactness allows continuation to every lower level than the upper pole height. Along it
$$
 \left|\frac{d n_3}{df}\right|
 =\frac{|\langle S\nabla f,\nabla f\rangle|}{|\nabla f|^2}\le c.
$$
The normal component starts at zero and ends at one. This proves the bound.

The two additional tests to impose on the reconstructed upper disk are
$$
 X_h\cdot n_h\ge R|n_h|^2\quad(r<H,\ \text{all }t),
 \qquad |X(s,r,0)|\le 1.49345,
$$
with subscript $h$ denoting horizontal projection. By the [cylindrical tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md), including continuity of the focal bound at the poles, these imply embedding and reach at least $R\ge D_0/10$. The waist alone gives a marked difference above $.897$ at time $1-1/8192$ by the linked clock calculation, and the same lower bound at the terminal position by its axis values. Thus the strict threshold $.3D_0$ persists for sufficiently late times.

Finally, the section at height zero is exactly the moving waist. Its absolute first nonconstant curvature harmonic varies strictly near the end, so nearby different times have different sections. Congruent placements having all three coordinate reflections form a [finite set](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) for the fixed initial image. All but finitely many times on this late interval therefore have positive unmarked distance, simultaneously with the strict marked bound.

This gives a sufficient exact construction problem with no further pole or frame matching equations. It does not prove that the two controls can reach the terminal section. In particular the intersection in (1) can close before the pole, and the local analytic existence theorem gives no uniform derivative bounds up to $H$.
