# The convex hull of the Gauss and curvature conditions gives an exact dual test for weak Codazzi feasibility

**Scope.** Fix a rotational annulus with a material coordinate $t\in[0,L]$, angle $u\in\mathbb R/(2\pi\mathbb Z)$ and metric $\lambda(t)^2 dt^2+P(t)^2du^2$. Assume $P,\lambda$ are positive, $P\in C^2$, $\lambda\in C^1$. Let $K=-(P_{tt}\lambda-P_t\lambda_t)/(P\lambda^3)$. Fix the normal convention, a curvature bound $B>0$, and the physical angular and mixed second forms $\ell_i,m_i$ prescribed at the two ends. Suppose every positive-curvature component under consideration has a specified common sign of its second form. For [the current spindle](R938-every-positive-curvature-annulus-of-the-frozen-compatible-spindle-must-bend-towards-its-interior.md) this sign is negative on every such component.

For this input the following test is necessary for an exact $C^2$ immersion with those end data and $|\kappa_{1,2}|\le B$. It is also necessary and sufficient for a different, explicitly relaxed problem: finding one bounded measurable symmetric tensor in the pointwise **convex hull** of the allowable shape operators, satisfying both Codazzi equations with the prescribed weak boundary fluxes. Thus the test can generate rigorous obstructions and jointly compatible targets for a position solve. Positive slack does not establish a physical immersion.

## Exact pointwise hull

Use the orthonormal meridian and angular directions in that order. Write the shape operator and its mean and deviatoric coordinates as
$$
 S=\begin{pmatrix}n&m\\m&\ell\end{pmatrix}
 =\begin{pmatrix}a+x&y\\y&a-x\end{pmatrix},\qquad w=(x,y).
$$
Its principal curvatures are $a\pm|w|$. First require $|K|\le B^2$ everywhere. At each point put
$$
 h=(B+K/B)/2,\qquad d=(B-K/B)/2 .
$$
Both numbers are nonnegative and $h^2-d^2=K$. The exact Gauss condition and curvature bound say $|w|^2=a^2-K$ and $|a|+|w|\le B$.

* If $K\le0$, the closed convex hull $\mathcal C$ is the full cylinder $|a|\le h$, $|w|\le d$. Every physical point is in the cylinder. At each of $a=\pm h$ every direction with $|w|=d$ is physical. Convex combinations fill each end disk, then the entire cylinder. This also handles $K=0$ and the degeneracy $K=-B^2$.
* If $K>0$ and both principal curvatures have sign $\sigma\in\{-1,1\}$, its hull is the truncated second-order cone
$$
 \sqrt{K+|w|^2}\le \sigma a\le h.
$$
This set is convex. At each allowed value of $a$, rotating the physical principal directions fills the disk bounded by $|w|=\sqrt{a^2-K}$ by convex combinations. For $K=B^2$ the only allowable matrix is $\sigma B I$.

The support function of this hull can be computed using at most one scalar interior candidate. For a symmetric matrix $D$ write $T=\mathrm{tr}\,D$ and $E=\sqrt{(D_{11}-D_{22})^2+4D_{12}^2}$. With the matrix pairing $D:S=D_{11}n+2D_{12}m+D_{22}\ell$,
$$
 H(D)=\begin{cases}
 h|T|+dE,& K\le0,\\
 \displaystyle\max_{\sqrt K\le s\le h}
       \big(\sigma Ts+E\sqrt{s^2-K}\big),&K>0.
 \end{cases}
$$
In the positive case always test both endpoints. When $E>0$ and $b=-\sigma T>E$, also test $s=b\sqrt{K/(b^2-E^2)}$ if it lies in the interval. Indeed the scalar objective is concave, with interior derivative $\sigma T+Es/\sqrt{s^2-K}$. When $E=0$ it is linear. These formulas include the point of repeated eigenvalues without selecting a principal frame.

## One test couples all three entries and both hard rims

Let $\varphi,\psi$ be arbitrary real periodic $C^1$ test functions, with unconstrained values on both rims. Write $\langle\cdot\rangle$ for the angular mean. Define
$$
 F(\varphi,\psi)=\left[\langle P\ell_i\varphi+P^2m_i\psi\rangle\right]_0^L,
 \quad D_{11}=P_t\varphi-\lambda P\psi_u,\quad
 2D_{12}=P^2\psi_t-\lambda\varphi_u,\quad
 D_{22}=P\varphi_t .
$$
Every required immersion satisfies
$$
 F(\varphi,\psi)\ \le\ \int_0^L\langle H(D(t,u))\rangle\,dt
 \qquad\text{for every }(\varphi,\psi). \tag{1}
$$
For the proof, the exact Codazzi identities in these material coordinates, distributionally for $C^2$ position data, are
$$
 (P\ell)_t=\lambda m_u+P_t n,\qquad (P^2m)_t=\lambda P n_u.
$$
Testing the first identity by $\varphi$, the second by $\psi$, and integrating by parts gives $F=\int\langle D:S\rangle dt$. The definition of $H$ proves (1). Testing with $(-\varphi,-\psi)$ supplies the complementary lower bound. The known end values enter directly and require no derivative of a measured surface normal. Changing the global normal changes both the signed end data and all specified signs.

## Completeness for the measurable convex relaxation

Let $\mathcal A$ be the set of bounded measurable tensors with $S(t,u)\in\mathcal C(t,u)$ almost everywhere. It is nonempty by the displayed formulas, convex, and bounded in $L^\infty$. It is weak-star closed. For example, for each constant rational symmetric matrix $D_0$ require $D_0:S\le H_{t,u}(D_0)$ a.e. Each such condition is weak-star closed by testing with every nonnegative $L^1$ function. The countable dense family characterizes the closed convex pointwise hull. Thus $\mathcal A$ is weak-star compact. The support of its image under the single functional $S\mapsto\int\langle D:S\rangle$ is exactly $\int\langle H(D)\rangle$. A measurable pointwise maximizer can be chosen from the explicit formulas: choose the maximizing endpoint or interior candidate by a fixed tie rule, align $w$ with $(D_{11}-D_{22},2D_{12})$ whenever this vector is nonzero, and choose a fixed axis at a tie.

For any finite family of test pairs, their simultaneous integrals over $\mathcal A$ form a compact convex set in a finite-dimensional real space. If their boundary flux vector were outside, strict linear separation and linearity of $D(\varphi,\psi)$, $F(\varphi,\psi)$ would violate (1) for a single linear combination of the same test pairs. Hence each finite family has a common feasible $S$. Compactness and the finite intersection property now give a *single* $S\in\mathcal A$ matching every test pair. This is precisely distributional Codazzi with the specified normal flux traces at the two ends. Its pointwise determinant, the derivative of a space position, the full spatial end frames, and embedding or reach are additional requirements in the original problem.

For an actual numerical position one can instead compare $F$ with $\int\langle D:S_X\rangle$ directly, using $n=N\cdot X_{tt}/\lambda^2$, $m=N\cdot X_{tu}/(\lambda P)$ and $\ell=N\cdot X_{uu}/P^2$. This retains the same material labels and normal convention. Finitely many sampled tests give finite constraints. A rigorous failure of (1) requires a lower bound for the boundary term and an upper bound for the integrated support of the *full* candidate test, with a strictly positive difference.
