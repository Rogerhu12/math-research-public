# Two transported angular functions carry a whole Gauss rim through curvature turns

**Construction on a fixed rotational annulus.** Use a conformal material cylinder with metric $P(y)^2(du^2+dy^2)$, $0\le y\le Y$ and $u$ of period $2\pi$. Set $t=-P_s$ with meridian arclength $s$, so $t_y=K P^2$ in the orientation of the [registered smaller-core Gauss field](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md). In the open world-longitude chart $\Theta$ write the material angle as a degree-one lift $u=U(y,\Theta)$, $j=U_\Theta>0$, and the vertical component of the spherical normal as $Z(y,\Theta)\in(-1,1)$. The signed area condition is exactly $Z_y|_\Theta=t_y U_\Theta$. In particular $\langle Z\rangle_\Theta-t$ is constant. The poles of this spherical chart are excluded on the portion used. The physical domain need not exclude any zero of $t_y$.

The [first carried angular field](../notes/2026-12-04-47304800268-carrying-the-short-first-turn-and-changing-the-full-angular-field.md) has preferred height $1.76747$ and maximum sampled normalized derivative $665.51$. A [subsequent finite spherical deformation](https://github.com/Rogerhu12/math-research-public/actions/runs/47305678514) changed the height but gave a much larger derivative on the independent physical grid. The construction here acts directly on the material longitude and the normal height. It exposes a physical derivative budget before any spherical rotation or spatial position recovery.

## Explicit propagation and the actual material derivatives

Choose $a>0$ and write $V=U-\Theta$, $W=Z-t$, both periodic. For any field on the cylinder define the scalar forcing $d=U_y|_\Theta-a^2 t_y Z_\Theta$. Put $R_\pm=V\pm aW$. Then
$$
 (R_\pm)_y=\pm a t_y (R_\pm)_\Theta+d .
$$
Thus for a registered circle $y_0$ the exact solution up to any $y$ is
$$
 R_\pm(y,\Theta)=R_\pm(y_0,\Theta\pm a[t(y)-t(y_0)])+
 \int_{y_0}^{y}d(z,\Theta\pm a[t(y)-t(z)])\,dz.                      \tag{1}
$$
Recover $U=\Theta+(R_++R_-)/2$ and $Z=t+(R_+-R_-)/(2a)$. In particular the homogeneous formula works on both sides of a turning latitude. The translations in (1) are evaluated on the actual angle circle. No derivative of the angular density is needed to evaluate the complete first differential of the homogeneous propagation.

At a fixed $(y,\Theta)$ put $p=1+(R_+)_\Theta=j+aZ_\Theta$, $q=1+(R_-)_\Theta=j-aZ_\Theta$, $b=\sqrt{1-Z^2}$, and $\tau=t_y$. Only $p+q=2j>0$ is required for inversion. In the unit tangent directions of increasing longitude and increasing height on the round sphere, the differential with columns in the material directions $(\partial_u,\partial_y|_u)$ is
$$
 (p+q)D_N=
 \begin{pmatrix}
 2b &-b[a\tau(p-q)+2d]\\
 (p-q)/(ab)&[2\tau pq-(p-q)d/a]/b
 \end{pmatrix}.                                                     \tag{2}
$$
Indeed $\Theta_u=1/j$, $\Theta_y|_u=-U_y/j$ and $Z_y|_u=\tau j-Z_\Theta U_y/j$. The determinant of $D_N$ equals $\tau$. In the homogeneous case $p,q$ are just the two transported original first derivatives. If $p_0,q_0>0$ on the circle, $j$ stays positive under this propagation. Choosing $a\sup|Z_u(y_0,u)|<1$ suffices. Values $|Z|<1$ must be checked as the propagation proceeds. For a forced field, the possible change in either transported $p,q$ from its homogeneous value is bounded by $\int\|d_\Theta\|_\infty |dy|$. The possible change in $Z$ is bounded by $a^{-1}\int\|d\|_\infty |dy|$.

One can start a separate homogeneous propagation at any measured circle and change $a$ there. Smooth choices on adjacent regions require matching $U_y$ as well as $U,Z$. Formula (1) with a single $a$ and smooth forcing supplies that matching. Repeated visits to the same $t$ need not return the same field once forcing occurs between them. If $U$ is odd under a vertical mirror, $Z$ is even, and $d$ is odd, (1) preserves these parities. The same formula preserves the half-turn after taking out the known linear term $\Theta$.

## Matching both hard circles using one real forcing

Suppose both hard pieces give smooth angular $U,Z$ and the desired one-sided $U_y,Z_y$ in the same chart, with $Z_y=\tau j$ at each edge and the same $\langle Z\rangle-t$. Set $d=U_y-a^2\tau Z_\Theta$ on the edges. Extend these two prescribed functions into end collars as a smooth preliminary forcing $d_{\partial}$. When entire compatible hard-collar fields have been specified, take their actual $U_y-a^2\tau Z_\Theta$ there and set the endpoint of the free propagation at the other side of each such collar. The construction matches the complete normal and its first material derivatives at both ends whenever its output remains in this regular longitude chart.

There is a direct exact interior correction for the two values of $R_\pm(Y,\Theta)$. Choose one smooth nonnegative $\rho$ supported in a free interval where $t_y$ is bounded away from zero, positive on a subinterval. For $k\ne0$ set
$$
 E_k(z)=\begin{pmatrix}e^{ik a[t(Y)-t(z)]}\\e^{-ik a[t(Y)-t(z)]}\end{pmatrix},
 \qquad G_k=\int\rho E_k E_k^*\,dz .
$$
Let $b_k$ be the vector of desired final Fourier coefficients minus those supplied by (1) with $d_\partial$. Add $d_k(z)=\rho(z) E_k(z)^*G_k^{-1}b_k$ to the $k$th Fourier coefficient of the forcing. The convention is $e^{ik\Theta}$ for reconstruction, so this correction contributes exactly $\int E_k d_k\,dz=b_k$. The phases are independent on the support for each nonzero $k$. Also $G_k$ has diagonal $\int\rho$ and the off-diagonal tends to zero with $|k|$: change variables to $t$ and apply the Riemann–Lebesgue lemma. Hence the inverses are uniformly bounded over all nonzero integer modes. The rapid decay of smooth data gives angular convergence with every fixed derivative. Radial derivatives up to the available radial regularity only cost polynomial factors in $|k|$. Conjugate coefficients give a real forcing. Reflection-equivariant data can also be extended by symmetrizing the forcing under the stated parities. At $k=0$ both desired residuals are equal by the mean compatibility and one real moment suffices. This construction supplies an affine particular solution; all forcings with the same two moments give the same hard ends.

For a complete tangent frame one still has to match its constant of parallel transport. As in the [registered frame construction](R938-one-registered-Gauss-field-gives-a-clamped-Cartesian-annulus-and-a-frequency-resolved-bound-on-its-actual-metric.md), adding an angularly constant $g(y)$ to $U$ changes the lifted end angle by $\int t g'=-\int t_y g$ when $g$ vanishes on the collars. It preserves $Z,j$ and both prescribed end functions. This adjusts the phase in the unrestricted class on any interior interval with varying $t$. In a mirror class that fixes $U(y,0)=0$, the hard material registration must already give the correct branch. The same pointwise derivative and geometric checks apply after a phase adjustment.

## A finite convex set with a physical derivative guarantee

For a proposed bound $B$ put $A=BP$. Use (2) to build a box in $(p,q,d)$ with $p+q>0$ and a height interval $|Z|<1$. For the corresponding range of $b$ check its two endpoints. At each of the eight corners of the box and for each endpoint $b$, require
$$
 \begin{pmatrix}A(p+q) I_2 &(p+q)D_N\\
                  (p+q)D_N^t&A(p+q) I_2\end{pmatrix}\succeq0 .        \tag{3}
$$
With $A,\tau$ held fixed every entry of (3) is affine separately in $p,q,d$. Multilinear interpolation of the corner matrices is a convex combination. For each vector, the squared norm on the upper right block is of the form $b^2 x^2+b^{-2}z^2$, convex in $\log b$, so the same operator norm bound holds between the two values of $b$. This proves $\|D_N\|_{\rm op}\le BP$ everywhere inside the tested box. Lowering $A$ to an interval lower bound and testing both endpoints of a $\tau$ interval also covers radial variation, because (3) is separately affine in $\tau$. Full radial and angular coverage and directed bounds on the solved coefficients are required for a continuous certificate.

On any grid or cell these box restrictions on $p,q,d,Z$ are affine in the forcing of (1); they are also affine in the directly parameterized $U,Z$ of the complete density fit. They may be centered on a propagated hard circle or on the diagonal $p=q=\sigma,d=0$. At the latter point the two derivative magnitudes are $b/\sigma$ and $|\tau|\sigma/b$. There is a strict admissible interval $b/A<\sigma<Ab/|\tau|$ when $|\tau|<A^2$, omitting the upper endpoint when $\tau=0$. Thus a derivative spike in a previous trial need not define a linearization center. The endpoint moments, angular means, positivity and chart registration must still be compatible across all the chosen boxes. Failure in a finite collection of boxes leaves other shapes and forcings open.

Formula (2) bounds the two normal derivatives of an actual angular field. A complete spatial annulus also requires a registered tangent frame, the correct mean displacement and periods, and control of the normal curl and the derivatives needed to recover the true second fundamental form. The [physical angular-primitive construction](R938-registered-sphere-rotations-close-every-latitude-period-and-adjust-the-mean-polar-height.md) makes the angular Gram exact under its hypotheses and identifies the remaining two Gram and curvature entries. Global directed normal balls, the actual diameter and the common-metric refinement apply to that final position.
