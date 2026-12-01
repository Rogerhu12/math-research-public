# A unique twofold calibration and a second-order bending of the whole quartic

Let $X_b=(\rho_b\cos p,\rho_b\sin p,z)$ be the [closed quartic](R935-a-calibrated-second-angular-bending-of-a-closed-quartic-sphere-and-its-finite-spatial-path.md) with $\rho_b^2=(1-z^2)[b+(1-b)z^2]$, $-1\le z\le1$. Its diameter is two. The lowest eigenvalue of $-\partial_z^2-3\rho_b''/\rho_b$ on $H^1_0(-1,1)$ vanishes at exactly one $b_*\in(1/16,1)$, and this zero is transverse. A rational isolation of this parameter leads to a whole-sphere quadratic bending.

## Uniqueness of the calibration

Write $c=(1-b)/b$ and use $\rho=\sqrt{(1-z^2)(1+cz^2)}$, which has the same logarithmic potential as $\rho_b$. Put $P=\rho^2$. At any lowest eigenvalue zero let $a$ be its positive even eigenfunction. It has the regular polar form $a=(1-z^2)^{3/2}A(z)$ with $A$ analytic and positive at both endpoints. The Wronskian $W=\rho a'-a\rho'$ has $W(0)=W(1)=0$ and $W'=-4a\rho''$. Moreover $(2PP''-P'^2)'=2PP'''=-48czP$. For $c>0$ the sign of $\rho''$ changes at most once on the positive half, from positive to negative. The two equal endpoint values of $W$ force both signs to occur, so $W<0$ throughout the open half. For $c=0$ the positive energy excludes a root. Thus $(a/\rho)'<0$ on $(0,1)$ at every zero.

On compact $c$ ranges the changing singular coefficient grows at most as $(1-z^2)^{-1}$, also after two parameter derivatives. The Hardy estimate gives a common form-norm Taylor remainder of order $|\delta c|^2$. Normalized positive minimizers at nearby parameters converge strongly in the form norm. Uniform coercivity after a common shift and compactness give convergence in $L^2$ to the unique minimizer, and convergence of its energy upgrades weak form convergence to strong convergence. Using each minimizer as a trial in the other Rayleigh principle gives
$$
 \lambda'(c)=-3\int a^2\,\partial_c(\rho''/\rho)\,dz,\qquad \int a^2\,dz=1 .
$$
For $l=\partial_c\log\rho$ one has $l'=z/(1+cz^2)^2$ and $\partial_c(\rho''/\rho)=(\rho^2 l')'/\rho^2$. Integration by parts on $[0,1]$ gives $-\int ((a/\rho)^2)'\rho^2 l'>0$ for the half integral before multiplication by $-3$. The endpoint terms vanish. Every zero therefore crosses in the strictly decreasing direction in $c$. Two such crossings would require an intervening zero with a different local sign pattern. The previously proved opposite endpoint signs yield existence.

## Rational isolation on the entire meridian

Put $S=1-z^2$, $U=b+(1-b)z^2$, $m=2$ and $k=(m+1)/2$. For a positive test $a_0=S^k A$ form the polynomial
$$
 M=4SU^2 A''+8kS'U^2 A'+T A,\qquad
 T=2m(m+1)S''U^2+2(m^2-1)S'UU'+(m^2-1)S(2UU''-U'^2).
$$
Expansion gives $(a_0''+(m^2-1)(\rho_b''/\rho_b)a_0)/a_0=M/(4SU^2 A)$. If $A$ is even, imposing $A'(1)=-[m/2+(m-1)U'(1)/(2U(1))]A(1)$ makes $M$ exactly divisible by $S$. For compactly supported smooth $f$, integration by parts gives
$$
 {\cal Q}_b(f)=\int a_0^2[(f/a_0)']^2-\int\frac{M/S}{4U^2 A}f^2 .
$$
It extends as a lower bound by form density. A strictly negative $M/S$ gives a strictly positive lowest eigenvalue. A strictly positive $M/S$ gives negative energy on $a_0$ itself, whose endpoint terms vanish. The signs, positivity of $A$, Robin condition and polynomial division can all be tested over the rationals. Opposite signed tests at two rational $b$ certify a bracket of the unique continuum parameter. Numerical collocation only proposes the polynomials. Their rational coefficients and Bernstein sign tests constitute each certificate.

## Invertibility of the even fourth harmonic and global reconstruction

This part applies whenever $2/11\le b_*\le1/4$, equivalently $3\le c\le9/2$. Write $L_4=-\partial_z^2-15\rho''/\rho$ on the even half interval. The twofold null vector gives ${\cal Q}_4(a)=-4\int a'^2<0$. On $[0,2/5]$ one has $\rho''/\rho\le c-1$. On the codimension-one subspace $\int_0^{2/5}f=0$ the Neumann Poincaré inequality gives a left energy at least $[(5\pi/2)^2-15(c-1)]\int_0^{2/5}f^2$ with a strictly positive prefactor. At $t=z^2=4/25$ the potential is $-1/(1-t)^2+c/(1+ct)^2-2ct/[(1-t)(1+ct)]$. The middle term increases for $ct<1$, the last magnitude increases with $c$, hence its value is bounded above by
$$
 -(25/21)^2+\frac{9/2}{(1+18/25)^2}
 -\frac{24/25}{(21/25)(1+12/25)}<0 .
$$
The derivative of $2PP''-P'^2$ gives strict negativity of $\rho''$ from $2/5$ to the pole. Here $-\rho''/\rho$ has a positive lower bound by compactness and its positive divergence at the pole. The right energy thus controls its full $L^2$ norm. By min--max the second even eigenvalue is positive. The even ground is negative, so the polar operator is invertible.

Let $V$ be the genuine smooth twofold bending velocity at this exact $b_*$, and $L$ the linearized metric at $X_{b_*}$. Its source $R=-dV^\top dV$ has only angular orders zero and four in the moving cylindrical frame. The axisymmetric solution of the [second-order equations](R935-which-second-order-fields-can-change-the-twofold-cubic-obstruction.md) integrates over the open meridian. Its radial coefficient $-H/(4\rho_b)$ is $\sqrt{1-z^2}$ times an analytic function of $z$ and its vertical derivative is analytic, by $a=S^{3/2}A$ and $V\cdot e_z=S C(z)\cos(2p)$. This extends smoothly on both polar disks.

For order four, write a polar neighborhood as the horizontal analytic graph $(x,y,F(x,y))$, with definite Hessian at the pole. The displacement $(u-w\nabla F,w)$ has metric variation $2\operatorname{sym}\nabla u-2w\,\operatorname{Hess}F$. For $\operatorname{curlcurl}B=B_{11,yy}+B_{22,xx}-2B_{12,xy}$ first solve
$$
 (\operatorname{cof}\operatorname{Hess}F):\operatorname{Hess}w=-\tfrac12\operatorname{curlcurl}R .
$$
The noncharacteristic analytic Cauchy theorem gives a local solution, for example with zero $w,w_y$ data on $y=0$. Then $B=R/2+w\operatorname{Hess}F$ satisfies $\operatorname{curlcurl} B=0$. Integrate the derivatives of the skew part and then the two resulting closed rows to obtain $\operatorname{sym}\nabla u=B$ on a disk. Fourier projection of this local displacement gives the required fourth harmonic. Reflect to the other pole, and subtract the two local fields with cutoffs before solving for the compactly supported residual forcing. The inverse of $L_4$ supplies the regular radial correction. Its homogeneous indicial exponents at the poles are $5/2,-3/2$. The form solution takes the regular $S^{5/2}$ branch, and the angular and vertical formulas reconstruct a smooth polar field. This produces one global $W$ with $LW=R$.

Consequently $X_t=X_{b_*}+tV+t^2W$ has the actual tensor
$$
 g_{b_*}+t^3(dV^\top dW+dW^\top dV)+t^4dW^\top dW .
$$
On a bracket with initial reach strictly above $1/5$, sufficiently small positive and negative $t$ retain that threshold by compact $C^2$ stability of the two-sided tangent-ball bound. The antipodal equatorial pair gives material discrepancy modulo either handedness at least $|t|A(0)-O(t^2)$, and the inertia splitting already proved gives strictly positive image discrepancy. The surviving cubic stress is independent of the even second-order choice throughout this isolated case. A finite isometric path at macroscopic material displacement remains open.
