# The true harmonic response to two physical changes

On a marked oriented two-torus of metric $G$, let $C=\sqrt{\det G}\,G^{-1}$. Let $D_*$ have the two minimizing harmonic period-one forms as its columns. The marked energy matrix is $H=\int D_*^T C D_*$. We use $H_{00},H_{01}$ as local coordinates for the marked conformal class. In the integral cohomology basis of intersection number one, the Hodge-star identity gives $\det H=1$. Thus these two entries determine the last entry of $H$.

Consider an arbitrary complete pair $D$ of closed trial forms having these same periods. Write $V=\int D^T C D$. Orthogonality in the Dirichlet problem gives $V-H=\int (D-D_*)^T C (D-D_*)\succeq0$. The two eigenvalues of $H^{-1/2}VH^{-1/2}$ are at least one and have product $\det V$. Consequently
$$
 V/(\det V)\preceq H\preceq V .
$$

Suppose $X$ is moved to $(I+aB)X$ for a fixed symmetric trace-free $3\times3$ matrix $B$ with operator norm one. At $a=0$ the relative derivative of the induced Gram on any tangent plane has eigenvalues in $[-2,2]$. The derivative of its conductivity in a $C$-orthonormal frame is half its trace times the identity minus the relative metric derivative, up to orthogonal conjugation. Its operator norm is at most two. Differentiating the harmonic minimum gives exactly $\dot H=\int D_*^T\dot C D_*$, since the derivatives of the minimizing forms are exact. This also follows by comparing the quadratic minimizers at $a$ and $a+e$ and using uniform ellipticity. For the trial response $V'_{ij}=\int D_i^T\dot C D_j$, set $e_i=V_{ii}(1-1/\det V)$. Cauchy–Schwarz on the three error terms gives the directed bound
$$
 |V'_{ij}-\dot H_{ij}|\le
 2\bigl(\sqrt{e_iV_{jj}}+\sqrt{V_{ii}e_j}+\sqrt{e_i e_j}\bigr).
$$

For the [eight-step physical torus](R940-the-eight-physically-altered-torus-fields-have-one-certifiably-thick-closed-family-on-the-exact-union-of-all-knots.md), all integrals were taken over every true spatial knot. The trial forms are the derivatives of an affine period-one lift plus explicit periodic biquintic potentials. Each potential was fitted once, then treated as its exact stored dyadic control field. On each Bernstein cell put $c=X_x\times X_y$ and, for one trial form $u$, put $v=u_x X_y-u_y X_x$. Let $w$ be the analogous vector for the other form. The energy integrand is $e=v\cdot w/|c|$ and its physical derivative is
$$
 \frac{2v^TBw}{|c|}+e\,\frac{c^TBc}{|c|^2}.
$$
Four-node tensor Gauss quadrature with directed eighth-derivative remainder encloses all entries. The work includes the true physical displacement on the union of the two spatial spline systems.

Run 48070060619, job 147490198973, proved the following intervals for the determinant of the two-response Jacobian. Write $B_0=\operatorname{diag}(1,0,-1)$, $B_1=\operatorname{diag}(0,1,-1)$, and $B_2,B_4$ for the symmetric $xy,yz$ coordinate exchanges.

| Time | Physical directions | Directed determinant enclosure | Complete leaves |
|---|---|---|---:|
| $0$ | $B_4,B_0$ | $[.00899936454,.00921653652]$ | 10,213 |
| $1/2$ | $B_4,B_0$ | $[.01207086528,.01234132267]$ | 9,589 |
| $1$ | $B_2,B_1$ | $[.01057434259,.01086403586]$ | 8,655 |

The corrector error uses an outward upper square root of a nonnegative interval which may include zero. The original run 48069425467 exited in this final square-root operation before returning a Jacobian certificate. The corrected artifact 16170369435 has SHA-256 `ab8b23c90b11e75ce2e7c8e7fc25d31f739714f2fb88befcefad7ffede9f33c7`.

At each of the three complete surfaces, these two physical parameters can prescribe every sufficiently nearby pair of marked harmonic moduli by the inverse function theorem. An additional isotropic positive scaling prescribes the actual total area independently, because the two-dimensional conductivity is scale-invariant. The statement persists in a time neighborhood of each tested slice by continuity. In particular a family near the initial time can keep the initial two moduli and area exactly, with continuous physical parameters that vanish at time zero. The initial geometry has a strict thickness margin, so these sufficiently small changes of the complete smooth closed surface retain that margin after narrowing the time interval. Matching the full parameter interval to one conformal class and matching the complete conformal area density remain additional conditions. This proof concerns three actual spatially continuous slices of the physical family.

## Every integral change of period basis

The complete spatial integrals above also enclose the conformal classes up to an arbitrary change of marking. This comparison uses the three retained trial matrices, without integrating again. Fix two phases $i,j$. A change of integral homology basis acts on the second marked matrix by $M^T H_j M$ for $M\in GL(2,\mathbb Z)$. If some registration gives both metrics within ordinary relative error $\epsilon$ of one common tensor, the associated Dirichlet energies differ by at most $R=(1+\epsilon)/(1-\epsilon)$ in both directions. Spatially variable positive rescaling at either phase leaves these energy matrices unchanged.

It suffices to examine $R\le1.1$. Since $\det H_j=1$ and $H_j\preceq V_j$, its smallest eigenvalue is at least $1/\operatorname{tr}V_j$. The two integral columns $m_k=Me_k$ must therefore satisfy $|m_k|^2\le1.1(V_i)_{kk}\operatorname{tr}V_j$. The maximum possible integer coordinate sizes were 1 and 4. The column energy bounds and determinant $\pm1$ left twelve matrices per comparison. Each was tested on primitive integral directions with coordinates of magnitude at most 31. For every such trial vector $v$ the two lower energy quotients use $V/(\det V)$ on the numerator and $V$ on the denominator. All subsequent operations used exact rational arithmetic on the stored directed interval endpoints. Cases outside the finite enumeration already have ratio above 1.1.

| Actual times | Lower bound for the ordinary error over every registration |
|---|---:|
| $0,1/2$ | $675.304$ ppm |
| $0,1$ | $834.294$ ppm |
| $1/2,1$ | $392.443$ ppm |

For the initial and terminal phases the lower bound before rounding is $1624281640537866978995486667421/1946892554432676622403877017668963$. The physical equal-area scaling preserves it. The uniform .48 upper estimate for the [specified registered family](R940-one-global-material-chart-on-the-equal-area-thick-torus-preserves-both-signed-motions-and-admits-an-explicit-positive-tensor.md) and this arbitrary-registration lower bound describe the same physical images. The two estimates leave a substantial interval. Run 48074710121, job 147506500677, artifact 16174450930, SHA-256 `68a316be99b0bd6a0350c697ef820c5e9f23ff774de3f9e1fe4e38510c9b215a`.

## The physical period map is a submersion throughout the complete interval

For the eight-step physical family let $J(t)$ denote the $2\times5$ derivative of $(H_{00},H_{01})$ in the five fixed symmetric trace-free ambient directions. Run 48073230583 proved $\operatorname{rank}J(t)=2$ for every $0\le t\le1$. The 68 closed time slabs were covered by 356 successful dyadic subintervals. On each one, the absolute determinant of a fixed pair of columns exceeded .00011774584 throughout the subinterval. Every spatial knot rectangle was integrated at the same time. The least reported outward lower endpoint was .00011774584317372666, and no time interval remained unresolved.

Here is the error bound used to avoid cancellation in the trial energy. Let $D$ contain the two fixed-period trial forms, and let $P$ be any symmetric constant $2\times2$ matrix within a time subinterval. The columns of $Q=(\operatorname{cof} D)P$ are divergence free by equality of mixed derivatives of the two trial potentials. For $w_i=D_i-D_{*i}$, write $e_i=\int w_i^TCw_i$. Since $w_i$ is exact and both $Q_i$ and $CD_{*i}$ are divergence free,
$$
 e_i=\int w_i^T(CD_i-Q_i)
 \le\sqrt{e_i}\left(\int (CD_i-Q_i)^TC^{-1}(CD_i-Q_i)\right)^{1/2}.
$$
The flux residual therefore encloses $e_i$ even if the chosen constant matrix gives a coarse approximation to $H$. With $a_i=(u_i)_x X_y-(u_i)_yX_x$, $n=(X_x\times X_y)/J_X$, its integrand for column $i$ is
$$
 \frac{|P_{0i}a_1-P_{1i}a_0-n\times a_i|^2}{J_X}.
$$
This expression and the six physical energy derivatives were integrated by directed spatial quadrature on the actual time intervals. The trial potentials interpolate the stored endpoint coefficients. The differentiated Bernstein nets at each endpoint are combined only after spatial differentiation. The 11 integrands include the three trial energies, the six physical response entries and both flux residuals. The resulting bounds on $e_i$ enter the earlier derivative error estimate. Choosing a different certified column pair on adjacent intervals is legitimate because the five-dimensional set of prescribed deformation directions is fixed.

The compact time interval consequently has a genuine uniform prescription neighborhood. Take the continuous right inverse $R_t=J(t)^T[J(t)J(t)^T]^{-1}$. In the two-parameter family of physical strains with coefficient $R_t v$, the derivative of the period map at $v=0$ is the identity at each time. The physical family is continuous in its spatial $C^2$ norm, and the derivative with respect to $v$ is continuous uniformly for small $v$. The parameter-dependent inverse function theorem gives one positive radius for all times. Every continuous prescribed pair of period functions inside this uniform neighborhood of the original period curve has a continuous physical realization. A subsequent isotropic scale imposes any nearby positive area function exactly. These changes can be made uniformly small, preserving strict geometry margins of the particular reference family where required. Constant initial periods throughout the entire interval require a quantitative inclusion of that target inside the prescription neighborhood. Equality of the complete area density in one conformal chart remains an additional requirement.

The computation used job 147501327068 and artifact 16175175187, SHA-256 `804c21e1f99cb1920b2b409bae134e1efa5fe1b1336289c4d4973aa01810c4df`.

## Quantitative affine correction of one harmonic target

Fix a surface and an affine strain $L(s)=L_0+sD$. At a given $s$, put $b=\|D L(s)^{-1}\|_{\rm op}$. Use a material frame orthonormal for the current metric. Then $G=I$, the eigenvalues $\lambda_1,\lambda_2$ of $G'$ are in $[-2b,2b]$, and $0\preceq G''\preceq2b^2 I$. Direct differentiation of $C=\sqrt{\det G}\,G^{-1}$ gives
$$
 C''=\tfrac12(\operatorname{tr}G'')I-G''
       +2(G')^2-(\operatorname{tr}G')G'
       -\tfrac14(\lambda_1-\lambda_2)^2I.
$$
The first two terms together have norm at most $b^2$. In the eigenbasis of $G'$, writing $d=\lambda_1-\lambda_2\ge0$, the last three terms have eigenvalues $d\lambda_1-d^2/4$ and $-d\lambda_2-d^2/4$. Their range is contained in $[-4b^2/3,4b^2]$, by maximizing and minimizing over $0\le d\le4b$ and the permitted endpoint eigenvalues. Thus the relative conductivity Hessian has norm at most $5b^2$.

For any fixed period class let $u$ be its minimizing closed form. Its first variation is exact and satisfies $\|u'\|_C\le2b\|u\|_C$. Differentiating the Euler equation gives $H''[v,v]=\int u^TC''u-2\|u'\|_C^2$. In matrix order,
$$
 -13b^2H\preceq H''\preceq5b^2H .
$$
This estimate uses only the physical strain, so it remains valid even when an auxiliary spatial parameterization is poorly conditioned.

For two fixed physical directions of operator norm at most one, consider the correction $I+x_1D_1+x_2D_2$. On the Euclidean parameter ball $|x|\le r$, put $a=\sqrt2r<1$. All the harmonic energies are bounded above by $(1+a)/(1-a)$ times their values at zero, by direct comparison of conductivities. For the Euclidean period vector $m(x)=(H_{00}(x),H_{01}(x))$, its bilinear Hessian norm is bounded by
$$
 L=26\,\frac{1+a}{(1-a)^3}\sqrt{H_{00}(0)^2+H_{00}(0)H_{11}(0)}.
$$
Indeed each diagonal parameter direction has $b\le\sqrt2/(1-a)$; the Loewner bounds give the two displayed component estimates. Polarization and duality against a unit vector in the two-dimensional output give the same bilinear bound. If $\|m'(0)^{-1}\|\le\nu$, $\|m(0)-m_*\|\le\eta$, $2\nu\eta\le r$ and $\nu Lr<1$, then $x\mapsto x-m'(0)^{-1}(m(x)-m_*)$ is a contraction of the closed ball into itself. The center displacement plus the Taylor remainder is at most $\nu\eta+\nu Lr^2/2\le r$. The unique correction is continuous under continuous variation of the data with uniform strict constants. This criterion specifies an additional numerical test for an exact constant conformal class on a proposed physical path.

## Exact common periods at nine nonlinear physical surfaces

For nine retained physical stations from the ambient quadratic continuation, take the marked period target to be the exact initial $H$. The world surface at each station is the actual eight-step spline $X$ followed by the normal offset $X+hN$, a positive linear map, a quadratic ambient map and a final small linear predictor. The offset tangent is computed by differentiating $N=(X_u\times X_v)/|X_u\times X_v|$ before applying the two ambient Jacobians. The physical surfaces are evaluated by these formulas on the full material torus.

A spatial period-one trial pair and its divergence-free flux give directed enclosures for $H_{00},H_{01}$ on every surface. The upper matrix bound is $V$. For the diagonal entries one can subtract the flux bounds $e_i$ on the energy gap, and for the cross entry one can use $|(V-H)_{01}|\le\sqrt{e_0e_1}$. These intervals include the exact target entries when evaluating the difference at the initial surface. Directed Gauss quadrature also encloses $J=m'(0)$ for two specified physical affine directions at each station. The norm of the adjugate is bounded by its Frobenius norm, giving an explicit $\nu\ge\|J^{-1}\|$. All checks use the separately stored dyadic physical parameters and trial fields.

| Time | Upper bound for $\eta$ | Upper bound for $\nu$ | Radius enclosing the exact correction |
|---|---:|---:|---:|
| $0$ | $2.129\,10^{-8}$ | 26.141 | $1.1130\,10^{-6}$ |
| $1/6$ | $2.865\,10^{-8}$ | 17.770 | $1.0180\,10^{-6}$ |
| $1/4$ | $2.342\,10^{-8}$ | 17.298 | $8.102\,10^{-7}$ |
| $1/3$ | $2.328\,10^{-8}$ | 17.467 | $8.131\,10^{-7}$ |
| $1/2$ | $2.224\,10^{-8}$ | 17.431 | $7.753\,10^{-7}$ |
| $2/3$ | $2.305\,10^{-8}$ | 19.892 | $9.168\,10^{-7}$ |
| $3/4$ | $2.379\,10^{-8}$ | 20.819 | $9.902\,10^{-7}$ |
| $5/6$ | $2.572\,10^{-8}$ | 21.072 | $1.0835\,10^{-6}$ |
| $1$ | $2.645\,10^{-8}$ | 18.346 | $9.705\,10^{-7}$ |

The largest verified contraction factor was .000818035. At time zero the identity is already the exact solution. The other eight roots yield exactly the same two independent marked harmonic periods. All nine complete surfaces can simultaneously be given the same area by individual positive similarities. Their common marked conformal class and area still leave the spatial density in a conformal parameterization to be matched. The between-station shapes require their own existence, geometry and density checks.

Run 48078190160, job 147518730783, artifact 16174897527, SHA-256 `5646c6421c0b54c75306d038caa928c639b61656a1d645beb81e194cdeae3664`. Earlier starts 48077595808 and 48077734414 ended before scientific evaluation during source validation and a missing dependency import, respectively.
