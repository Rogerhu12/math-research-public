# Closed unit tangents with three moment corrections and the two R924 hard collars

Let $D(s)>0$ be the same R924 radius, $0\leq s\leq 47/40$, and $\alpha=\pi/2$. In each radial circle write $\langle f\rangle=(2\pi)^{-1}\int_0^{2\pi}f(\theta)\,d\theta$. Instead of asking four equally spaced tangents to be related by one spatial symmetry, prescribe a raw unit tangent $U(s,\theta)$, correct its mean using three scalar multipliers, and use the resulting positive measure to define the material angle.

## The material clock and the physical primitive

Write $m=\langle U\rangle$ and $C=\langle UU^T\rangle-mm^T$. Assume $C$ is positive definite. Define
$$
a=C^{-1}m,\qquad \rho=1-(U-m)^Ta.
$$
The average of $\rho$ is one. The vector average $\langle\rho U\rangle=m-Ca$ vanishes exactly. Wherever $\rho>0$ on the whole circle, the marked lift
$$
p(s,\theta)=\alpha+\int_\alpha^\theta\rho(s,t)\,dt,\qquad
W(s,\theta)=\int_\alpha^\theta\rho(s,t)U(s,t)\,dt
$$
has a strictly increasing first component, a periodic vector component, and a unique inverse $\theta=\Theta(s,\phi)$ satisfying $p(s,\Theta)=\phi$. For the same registered central position $\gamma(s)$ and a proper orthogonal matrix $G(s)$ put
$$
Y(s,\phi)=\gamma(s)+D(s)G(s)W(s,\Theta(s,\phi)).
$$
Then $Y_\phi=DGU(s,\Theta)$, so the angular metric equals $D^2$ at every material point. Both closure and circumference are exact identities. This construction does not require the four output tangents at quarter-period offsets to have zero sum.

For any two variables $i,j$ selected from $s,\phi$ and a physical shape parameter, set $A=p(s,\theta)-\phi$ and interpret partials at fixed raw angle. The implicit derivatives used in all six material traces are
$$
\Theta_i=-A_i/\rho,\qquad
\Theta_{ij}=-(A_{ij}+A_{i\theta}\Theta_j+A_{j\theta}\Theta_i+
                 A_{\theta\theta}\Theta_i\Theta_j)/\rho .
$$
At fixed $(s,\phi)$ the derivative of a multiplier is $a_i=C^{-1}(m_i-C_i a)$. Differentiating the same two identities gives the variation of the full material two-jet. In particular, $Y_{s\phi}$ differentiates the actual vector $DGU(s,\Theta)$, and $Y_{\phi\phi}=DG U_\theta/\rho$. There is no independent fit of the angular tangent or of its radial derivative.

## A complete class with positive density on every radial circle

Start with the Enneper tangent
$$
b=\frac{(-\sin\theta+r^2\sin3\theta,\ \cos\theta+r^2\cos3\theta,\ -2r\sin2\theta)}{1+r^2},
$$
with positive smooth radial latitude $r(s)$. An axis with horizontal components $(\cos k(\theta-\alpha),\sin k(\theta-\alpha))$ is a true unit vector $n_k$. A rotation of amplitude $t=t(s)$ about it is the Rodrigues matrix
$$
R_{n_k}(t)=\cos t\,I+\sin t[n_k]_\times+(1-\cos t)n_kn_k^T .
$$
Its entries have angular degree at most $2k$. First take $V=R_{n_6}(t_6)b$, with $|t_6|<.7$, then add a rotation about $n_2$ and one about the unit axis $(0,\cos(\theta-\alpha),\sin(\theta-\alpha))$. The resulting $U$ has degree at most $3+12+4+2=21$ and is exactly unit. The frequencies and degrees refer to the raw angle. After the true inverse $\Theta$, the Cartesian material coordinates are generally not finite Fourier polynomials.

The first rotated field has $\langle V\rangle=0$: its new frequencies come from multiplying modes $1,2,3$ by modes $0,6,12$ and their negatives. Its covariance $C_6=\langle VV^T\rangle$ is positive definite. Indeed, if a real $h$ satisfied $h\cdot V=0$, then for $t_6\ne0$ the horizontal complex tangent has a nonzero mode $+15$ obtained from $e^{12i(\theta-\alpha)}\overline{b_x+i b_y}$. There is no horizontal mode $-15$ and the vertical component has degree at most nine. Both horizontal components of $h$ must vanish. The vertical component of $V$ retains the nonzero harmonic of order two scaled by $\cos t_6$. This forces $h_z=0$. At $t_6=0$ the fundamental horizontal and second vertical harmonics give the conclusion directly. Also $\operatorname{tr} C_6=1$. If $\lambda$ is its smallest eigenvalue then the other two have product at most $1/4$, so $l=4\det C_6\le\lambda$.

The two additional tilt angles can have either sign. Give their total absolute value the uniform bound
$$
\delta={4l\over5(1+2\sqrt l)}.
$$
For example, two unrestricted smooth real fields $u_1,u_2$ specify the angles $\delta u_j/\sqrt{2(1+u_1^2+u_2^2)}$. Then $\|U-V\|_\infty\le\delta$ and $\|m\|\le\delta$. For each unit vector $h$, centering is an orthogonal projection in normalized $L^2$ and hence
$$
\big\|h\cdot (U-m)\big\|_2\ \ge\ \|h\cdot V\|_2-\delta\ \ge\ \sqrt l-\delta.
$$
Thus $C$ has smallest eigenvalue at least $(\sqrt l-\delta)^2$. Throughout the complete material annulus,
$$
\rho\ge 1-\frac{(1+\delta)\delta}{(\sqrt l-\delta)^2}>0.
$$
The final strict inequality follows by expansion from $\delta(1+2\sqrt l)<l$. All fields are smooth on each original material piece with the required matching two-jets. Each fixed physical input has a strictly positive minimum density on the compact cylinder.

## The change in symmetry and both hard collars

A nonzero six-frequency tilt changes the quartet condition even before the two moment-changing tilts are used. At $t_6=0$ its angular derivative with respect to $t_6$ is $n_6\times b$. Its horizontal part in complex notation is $-i e^{6i(\theta-\alpha)} b_z$. It has two nonzero harmonics of orders four and eight. The first variation of the angular mean vanishes, so all three balancing multipliers and the angular inverse have zero first variation in this direction. The four equally spaced unit tangents of the output now have a nonzero quartet-sum variation. For any fixed circle with $r>0$ on which this tilt is nonzero and sufficiently small, the output is outside the fourfold covariant class. In fact the even terms in Rodrigues' formula have odd horizontal frequencies, so the fourth and eighth harmonics are exactly scaled by $\sin t_6$ when the other two tilts vanish.

Use fields equal to zero throughout both hard open collars. Keep the original true latitude and oriented physical frame there, the original tilted centerline on the right and the original untilted centerline on the left. Then $U=b$, $m=0$, $\rho=1$, $p=\theta$, and integration from $\alpha$ with the actual $\gamma,D,G$ gives the whole original Enneper parametrization on each side. Both open collar identities include all six material traces. In the interior the central position and frame may be the same finite registered positive-axis input as before. The remaining two shoulders, static pieces, phase amplitudes and insertion are still part of the same closed world.

The finite evaluator uses the stated raw degree bounds for $U,\rho,\rho U$, respectively $21,21,42$. Integrating the associated finite Fourier polynomials is exact in real arithmetic. The implementation measures its Fourier roundoff, the three raw means, the scalar inverse residual and its actual Cartesian derivatives. It computes its returned six traces from the same maintained coefficients, including the small finite correction of each constant mode to its algebraically prescribed value. The unresolved physical conditions are the radial and mixed metric, curvature, cross-angle and mixed-component balls, separation of phases and the remaining global gates on the original closed marked shell.
