# A regularly varying Dirichlet disk at every phase and a polynomial test on the full parameter cylinder

**已证明：一整个参数区间上的同球面度量正 Dirichlet 浸入族及特定近似的条件判据；整桥、嵌入及正常管尚未推出。**

Take the exact spherical scale $S=7/20$, rim radius $P=21/100$, $r_b=\arcsin(P/S)$ and $a=\tan r_b=3/4$. Retain the three original vectors of boundary coefficients $b^0,b^{1/2},b^1$ for modes $2,4,6$, interpreted as dyadics. Put $h(q)=.84+.10q$. Interpolate the coefficients of the two adjacent vectors with $10t^3-15t^4+6t^5$ at the fractional position $t$ on each half phase interval. This defines one $C^2$ curve $b(q)$, including its joint. The marked gnomonic coordinates $(x,y)$ range over the same closed disk $x^2+y^2\le a^2$ at every $q\in[0,1]$.

## Exact disks

Let $U_h^0$ be the auxiliary spindle potential normalized by its pole value and affine gradient at the origin. Integrating the explicit positive spindle Hessian along straight segments gives smooth dependence on $x,y,h$ on this compact disk and interval. Put
$$
 B_q=U_h^0+\sum_{m=2,4,6} b_m(q)\operatorname{Re}((x+iy)/a)^m .
$$
Take the positive solution
$$
 \det D^2U_q=(1+x^2+y^2)^{-2},\qquad U_q|_{\partial D}=B_q|_{\partial D}.
$$
Smooth strictly convex Dirichlet theory applies on this strictly convex domain. In particular $B_q+A(x^2+y^2-a^2)$ is a strictly convex subsolution with determinant above the prescribed right side for sufficiently large $A$, uniformly on the compact parameter interval. Elliptic comparison gives uniqueness on the positive branch. [L. Caffarelli, L. Nirenberg and J. Spruck, *The Dirichlet problem for nonlinear second-order elliptic equations. I. Monge–Ampère equation*, Communications on Pure and Applied Mathematics 37 (1984), 369–402, Theorem 1.1](https://math.jhu.edu/~js/Math742/cns1.pdf)

For $0<\beta<1$ and any integer $k\ge0$, write $U=B_q+w$ with $w$ in the zero-trace subspace of $C^{k+2,\beta}(\overline D)$. At a solution the derivative of the determinant in $w$ is $\operatorname{cof}(D^2U):D^2w$. Its coefficients are smooth and uniformly elliptic on the closed disk for that $q$. The Dirichlet Schauder isomorphism onto $C^{k,\beta}$ gives a local $C^2$ implicit solution curve. Uniqueness glues those charts, including the one-sided parameter endpoints. Compactness gives uniform spatial norms, parameter derivatives through order two, and a positive lower ellipticity bound, without numerical values. On each half interval the parameter dependence is smooth up to its endpoints. The spherical tensor associated to $D^2U_q$ satisfies both Codazzi and Gauss. Integrate the compatible Gauss–Weingarten system on the simply connected disk with fixed pole position and frame. Smooth Cartesian charts at the pole, finite paths and the parameter variational equations give a spatial immersion $X_q$ depending $C^2$ on $q$ in every fixed spatial $C^k$ norm. It has precisely the same marked round metric over the entire closed parameter interval. The actual spatial rim positions, transverse tangents and second derivatives vary with this family and must all be used in joining a bridge. Global embedding and a uniform tube radius remain additional conditions.

There exist uniformly accurate approximants preserving the same exact boundary data at every phase. The even function $(U_q-B_q)/(1-(x^2+y^2)/a^2)$ extends smoothly to the spatial boundary, with $C^2$ parameter dependence in every fixed spatial norm, by integrating its numerator's normal derivative in a collar. Extension to a fixed larger box, mollification, and tensor polynomial approximation give simultaneous approximation through any fixed spatial derivative order and two parameter derivatives. Averaging under both coordinate reflections keeps each symmetry. Multiply by the same zero-boundary factor and add $B_q$. Uniform ellipticity keeps the Hessians positive eventually. The residual and any specified spatial derivatives tend uniformly to zero. Radial development then converges to the exact family, in smooth pole charts as well, when carried out by transport on straight Cartesian rays of the corresponding regular connection. This proof does not assign a numerical rate to a particular degree.

## An algebraic test for a specific returned phase family

Interpret the recorded polynomial data as exact dyadics and use the exact $h,a,b(q)$ above. The zero-trace part can be expressed in real even harmonics times Jacobi polynomials in squared radius. Each column is a Cartesian polynomial. For one exactly $C^2$ parameter spline, prescribe a shared value, first derivative and second derivative at every phase station and form the quintic Hermite spans over the reals. Alternatively each independently rounded Bernstein span can be tested including its endpoints, with seam matching separately required.

Write $J=D^2(U_{\rm app}-U_h^0)$ and
$$
 D=1+x^2+y^2,\quad E=1+x^2,\quad G=E+(1-h^2)y^2,\quad
 K_0=\begin{pmatrix}1+y^2&-xy\\-xy&E\end{pmatrix},\quad W=(-xy,E)^t,
$$
$$
 N=GEK_0+(h^2-1)D WW^t,\qquad Q=h\sqrt{G E^3D^3}>0 .
$$
The spindle Hessian is $N/Q$ and its determinant is $D^{-2}$. Thus the exact relative residual is
$$
 e=D^2\det(N/Q+J)-1=A/Q+C,\qquad
 A=D^2\operatorname{cof}(N):J,\qquad C=D^2\det J .
$$
Reflection parity makes $A,C,Q^2$ polynomials in $\xi=x^2/a^2,\eta=y^2/a^2$ and the phase on each span. The spatial domain is the simplex $\xi,\eta\ge0,\ \xi+\eta\le1$. For $0<\varepsilon<1$ both sides of $|e|\le\varepsilon$ reduce to $F+LQ\le0$ with $(F,L)=(A,C-\varepsilon)$ and $(-A,-C-\varepsilon)$. Each inequality is equivalent to the union
$$
 \{F\le0,\ L\le0\}\ \cup\
 \{F\ge0,\ L\le0,\ F^2\le L^2 Q^2\}\ \cup\
 \{F\le0,\ L\ge0,\ F^2\ge L^2 Q^2\}.
$$
These conditions include zero factors. They give exact polynomial predicates on a compact simplex times one closed interval. Real quantifier elimination is a decision procedure for rational data. Bernstein subdivision offers sufficient strict signs on smaller cells. If the residual bound holds, the total Hessian determinant is positive; positive definiteness at one point per connected continuous component fixes the branch throughout it.

Alternatively take $m=41/32$, $\rho=9/41$ and $T_n(t)=\sqrt m\sum_{j=0}^{n}{1/2\choose j}(t/m-1)^j$. On $1\le t\le25/16$ the bounded binomial coefficients give $|T_n(t)-\sqrt t|\le\delta=\sqrt m\,\rho^{n+1}/(1-\rho)$. All of $G,E,D$ belong to this interval. The polynomial $Q_n=hED\,T_n(G)T_n(E)T_n(D)$ satisfies
$$
 |Q_n-Q|\le 3h_{\max}(25/16)^2(5/4+\delta)^2\delta .
$$
Combine $A+C Q_n$ as a polynomial before taking its norm. Since $Q\ge h_{\min}$, the quantity $(\|A+C Q_n\|_\infty+\|C\|_\infty\|Q_n-Q\|_\infty)/h_{\min}$ bounds $|e|$ over the entire parameter cylinder. Algebraic constants can be enclosed outward. By the single-disk radial development estimate below, a verified $\varepsilon\le6.8\,10^{-6}$ suffices for relative Gram at most $10^{-6}$ over all the continuously developed disks. Finite RK, radial Hermite and angular Fourier interpolation error require their own charges if the actual spatial candidate is the finite archived function. The bridge and each spatial seam retain their own physical conditions.

[Registered development and its strong Gauss error bound](a-fixed-positive-Dirichlet-disk-can-be-refined-on-the-same-spherical-metric-with-a-scalar-whole-disk-error-bound.md) · [Free positive cap and complete spatial boundary traces](R938-one-Dirichlet-to-Neumann-mismatch-measures-both-complete-polar-rim-shape-traces-and-the-registered-spatial-seam.md)
