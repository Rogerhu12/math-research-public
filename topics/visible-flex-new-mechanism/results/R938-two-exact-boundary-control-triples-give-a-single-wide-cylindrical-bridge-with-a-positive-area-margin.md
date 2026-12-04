# Two exact boundary control triples and a positive area bound for the wide material annulus

Fix the two physical boundary jets on the material circles of an annulus, and use the same material direction $s$ at both ends. This construction applies to the finite mirror-symmetric Fourier position functions given by the three original traces $X,X_s,X_{ss}$ on each circle. Changing their coefficients changes the boundary data. Approximation of a smooth physical donor by these traces is a separate estimate.

Write $X=(R\cos\phi,R\sin\phi,\eta R^\lambda)$ with $0<\lambda\le 1$. Assume $R>0$ and $\partial_u\phi>0$ on each boundary. The lift $\phi=u+d(s,u)$ has a periodic odd correction $d$. Regard $\eta$ and a third field $k$ as functions of $(s,\phi)$. For a ball of radius $A$ about the origin let $M(\eta)$ be the unique real solution of
$$
e^{2M}+\eta^2 e^{2\lambda M}=A^2 .
$$
Set $\log R=M(\eta)-e^k$. Every such point lies strictly inside the chosen ball. The inverse field $k=\log(M(\eta)-\log R)$ is smooth at a boundary strictly inside the ball. In particular, once $A$ is fixed, each boundary determines the first three radial traces of $d$ at fixed material $u$ and of $\eta,k$ at fixed physical $\phi$. For a scalar $Y$ the fixed-$\phi$ second derivative is
$$
Y_{ss}+2Y_{su}w+Y_{uu}w^2+Y_u w_s,
\qquad w=-\phi_s/\phi_u,
\qquad w_s=-(\phi_{ss}+2\phi_{su}w+\phi_{uu}w^2)/\phi_u .
$$
Smooth Fourier functions of $u$ provide all angular derivatives required by this calculation. The original data require only radial orders zero, one and two.

Choose a clamped quintic radial B-spline on $x=s/L\in[0,1]$. At either end denote the first two positive physical knot distances by $a,b$. For a field with angular boundary functions $F_0,F_1,F_2$ in the common physical $s$ orientation, set its three nearest controls to
$$
C_0=F_0,
\qquad C_1=F_0+\sigma a F_1/5,
\qquad C_2=F_0+\sigma(a+b)F_1/5+abF_2/20,
$$
where $\sigma=1$ on the left and $-1$ on the right. The usual first and second B-spline difference formulas give the prescribed radial derivatives exactly. The fields themselves can be nonpolynomial in angle. One can keep these six exact angular control functions while storing arbitrary finite Fourier functions in the interior rows. Evaluation of the mixed $(2,2)$ jets at a physical boundary angle uses the original Fourier function differentiated up to angular order four, followed by formal inversion of the boundary angle on the truncated two-variable Taylor algebra. Four iterations that cancel the error at each successive total degree suffice, since the (2,2) rectangle has maximum total degree four. The ordinary inverse is evaluated separately at its constant coefficient.

For every angular control row $C_i^d$ verify $1+\partial_u C_i^d\ge c>0$. For every adjacent pair of orbit-height control rows verify
$$
5(C_{i+1}^\eta-C_i^\eta)/[L(t_{i+6}-t_{i+1})]\ge b_0>0
$$
as functions of one physical angle, using the dimensionless knot list $t$. The two nonnegative radial partitions of unity imply $\phi_u\ge c$ and $\eta_s|_\phi\ge b_0$. These inequalities prove injectivity as well as immersion. For each $s$ the azimuth has degree one, and for each fixed physical azimuth the orbit height is strictly increasing along the annulus. This establishes a single embedded annulus with the registered hard boundary traces. It gives a diameter bound $2A$ for this annulus; completing the two complementary pieces and their common tube requires their own estimates.

The quantitative area estimate follows by pairing the two Jacobians in physical space. In cylindrical orthonormal coordinates,
$$
|\nabla\phi\times\nabla\eta|=R^{-1-\lambda}\sqrt{1+\lambda^2 Z^2/R^2}.
$$
Consequently the material area density satisfies
$$
|X_s\times X_u|\ \ge\ c b_0 R^{1+\lambda}/\sqrt{1+\lambda^2 Z^2/R^2}.
$$
The range of $\eta$ is bounded by its two exact boundary values along each physical azimuth. Let $H$ bound $|\eta|$, and let $k_* $ bound all $k$ control functions from above. Choose $R_*>0$ with $R_*^2+H^2R_*^{2\lambda}\le A^2$. Then $R\ge R_*\exp(-\exp(k_*))$ everywhere. The area lower bound stays valid when recorded in logarithms. A moved inner control net can reuse all hard-ring enclosures: for angle row $i$, subtract $\sum 2m|\delta C^d_{i,m}|$ from $c$. For a height difference use the sum of the absolute coefficient differences of $\delta C^\eta_{i+1}-\delta C^\eta_i$ with the same derivative factor. Taking the worst row in each case gives a certified margin for the entire new graph. This allowance controls a sufficient region for the solver, and can be improved by reevaluating the new interior trigonometric polynomials directly.
