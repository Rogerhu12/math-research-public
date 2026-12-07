# Every nearly isometric marking of two closed tori is uniformly close to one canonical period translation

Let $S_0,S_1$ be marked smooth closed tori in the material isotopy class under consideration. Use harmonic coordinates of period $2\pi$ on each and let $C_i$ be the determinant-one energy matrix in these coordinates. The normalized Euclidean flat representative has coordinates $\xi_i=C_i^{-1/2}\eta_i$, lattice $2\pi C_i^{-1/2}\mathbb Z^2$ and area $A=4\pi^2$. In this chart write the actual surface area as $\lambda_i\,d\xi_i$.

Suppose a degree-one $C^1$ material map $\Phi$ has relative metric error at most $\epsilon$ at both endpoints against a single positive form. In these flat representatives its quasiconformal dilatation satisfies
$$
K\le(1+\epsilon)/(1-\epsilon).
$$
The unknown isotopy class of translations is retained. In the written marking put $M=C_1^{-1/2}C_0^{1/2}$. A planar lift is $\widetilde\Phi(x)=Mx+b+e(x)$, with $e$ periodic and of mean zero; choose the constant $b$ accordingly. For a different fixed homology marking insert its integral matrix between the two factors of $M$. All subsequent statements concern orientation-preserving markings; a torus reflection reduces the orientation-reversing case to this one with the corresponding lattice map.

## Uniform control without a derivative bound on the density or the material map

The squared differential norm below is the sum of the squares of its two singular values. By the distortion bound and change of variables,
$$
\int |D\widetilde\Phi|^2\le (K+K^{-1})A,\qquad
E^2:=\int |De|^2\le A(K+K^{-1}-2).
$$
Indeed the mixed affine-periodic integral vanishes, $\det M=1$, and $\|M\|_F^2\ge2$. This also gives $\|M\|_{\rm op}\le\sqrt K$. For $P_0=(\min_{m\ne0}m^TC_0m)^{-1/2}$ the Fourier Poincaré inequality gives $\|e\|_2\le P_0 E$.

Choose $0<2s<\rho$ and $2\rho<\operatorname{inj}(\mathbb R^2/(2\pi C_0^{-1/2}\mathbb Z^2))$. For every flat center $p$, write $m_p(t)$ for the circular mean of $e$ on the radius-$t$ circle. There is a radius $R\in[\rho,2\rho]$ with
$$
|m_p(R)|\le P_0 E/(\sqrt{2\pi}\rho).
$$
This follows by integrating $|e|^2$ in the outer annulus. There is likewise $r\in[s,2s]$ with $\int_{\partial B_r(p)}|De|^2\le E^2/s$. Cauchy–Schwarz on this circle gives an oscillation of $e$ at most $\sqrt{4\pi}E$. Along the nested circle averages, another application of Cauchy–Schwarz in the area measure $t\,dt\,d\theta$ gives
$$
|m_p(r)-m_p(R)|\le E\sqrt{\log(R/r)/(2\pi)}.
$$
The image of the center by the lifted homeomorphism lies in the bounded side of the image of the circle and hence in its convex hull. All points on that image circle lie within a distance $2s\|M\|_{\rm op}+\sqrt{4\pi}E+|m_p(r)|$ of $Mp+b$. Consequently
$$
\|e\|_\infty\le 2s\sqrt K+
 E\left(\sqrt{4\pi}+\frac{P_0}{\sqrt{2\pi}\rho}
                 +\sqrt{\frac{\log(2\rho/s)}{2\pi}}\right).
$$
The bound uses flat periods and the endpoint distortion ratio. It does not require an upper bound on the extrinsic curvature or on the derivatives of the conformal factors. For example if the eigenvalues of $C_0$ lie in $[1/2,2]$, then $P_0\le\sqrt2$ and the injectivity radius is at least $\pi/\sqrt2$. Taking $\rho=1$, $s=10^{-6}$ and $\epsilon=10^{-6}$ gives $E<1.257\cdot10^{-5}$ and $\|e\|_\infty<.000073$. Thus the image of every possible approximately isometric material marking is close to one global translation in the normalized period coordinates. The result still leaves the two translational constants undetermined.

## Shape-only necessary tests and material labels

Let $\mu_i$ be the endpoint area measures, $A_i$ their total physical areas and $\nu_i=\mu_i/A_i$. The pointwise area ratio under $\Phi$ lies in $[K^{-1},K]$ with $K=(1+\epsilon)/(1-\epsilon)$. For any complex-valued function $f$ on the target flat torus with $|f|\le1$ and Lipschitz constant $L$, it follows that
$$
\left|\int f\,d\nu_1-\int f(Mx+b)\,d\nu_0(x)\right|
\le K^2-1+L\|e\|_\infty .
$$
When $A_0=A_1$, the constant term improves to $K-1$. This follows by comparing the normalized area measures with the Jacobian bounds, then replacing $\widetilde\Phi(x)$ by $Mx+b$. In particular for $f=e^{i m\cdot\eta_1}$ the Lipschitz constant is $|C_1^{1/2}m|$. The moduli of the complex area Fourier coefficients must agree up to this explicit tolerance, independently of $b$. Their phases must agree under the *same* one translation. Three interacting mode phases can also be tested by forming products in which that translation cancels.

For a particular target embedding $Y_1$ with $\lambda_1\le B^2$ in its flat representative, moving a registration by the above error changes the world position of any marked point by at most $B\|e\|_\infty$. This follows by following the shortest flat connecting segment in a lift. It permits testing unknown material markings using a two-dimensional covering of the translation torus and independently bounded marking and geometry errors. It gives no agreement of the two entire nonlinear metrics from a successful finite family of necessary tests.

See the [exact harmonic registration and the computed three-mesh density fields](R940-the-full-torus-harmonic-registration-and-a-conformal-closed-movie-with-two-material-marks-leave-one-scalar-density-to-match.md) and the [endpoint plane-section obstruction](R940-a-thick-closed-torus-cannot-interchange-its-two-nested-plane-sections-even-if-only-the-endpoints-have-a-mirror.md).
