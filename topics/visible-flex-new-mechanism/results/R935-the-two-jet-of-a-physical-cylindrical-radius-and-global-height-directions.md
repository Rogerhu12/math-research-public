# R935. A second-derivative test and reconstruction for a prescribed cylindrical radius

Fix an oriented annulus with a $C^2$ material metric $g$. Prescribe a physical vertical axis through a horizontal point $o$ and a positive $C^2$ radius $r$. Set
$$
d=1-|dr|_g^2,\qquad k=g-dr\otimes dr,\qquad H=\nabla_g^2r.
$$
Work on an open band where $d>0$. For a bilinear form $B$, use $\det_k B=\det B/\det k$ in any local basis. All identities below use the original material labels. The two-jet of $r$ determines a symmetric form
$$
J=H+r(K_g-\det_k H)\,k.
$$
If a $C^2$ isometric immersion with this radius exists, $J$ has an isotropic unit direction at every point. In particular, $\det_k J\leq0$. Strict definiteness at one point excludes this specified radius for the exact metric. The test applies to an immersed patch before imposing any global body constraints.

## 1. Elimination of the height and angle at one point

In ambient cylindrical coordinates write $X=(o+r(\cos\theta,\sin\theta),z)$. The angle is a local lift. From $X^*\langle\, , \,\rangle=g$ we get $k=dz^2+r^2d\theta^2$. The covectors $dz$ and $q=r\,d\theta$ are therefore orthonormal for $k^{-1}$. Write $U=(dz)^{\sharp_k}$. Its sign is the direction of increasing height and $q(U)=0$.

In Euclidean three-space the Hessian of distance to the axis is $r^{-1}e_\theta^\flat\otimes e_\theta^\flat$, where $e_\theta$ is the unit angular vector. Pulling this identity back to the surface with continuous unit normal $N$ gives
$$
H-\frac{q\otimes q}{r}=a\,{\rm II},\qquad a=N\cdot e_r,\qquad a^2=d.
$$
The last equation follows by projecting the unit radial vector into the tangent plane. Since $\det k=d\det g$ and $\det_g {\rm II}=K_g$, we obtain
$$
\det\nolimits_k(H- q\otimes q/r)=K_g.
$$
In the $k$-orthonormal frame whose first vector is $U$, subtracting $q\otimes q/r$ subtracts $1/r$ from the second diagonal entry. The determinant drops by $H(U,U)/r$. This proves $J(U,U)=0$. Every step uses at most two derivatives of the immersion and of $r$. For $C^2$ immersions the Gauss equation used here follows in distributions by local smoothing: induced first forms converge in $C^1$, the connection terms converge uniformly, and the second forms converge uniformly. The curvature identity for the fixed $C^2$ limiting metric then holds pointwise by continuity.

The same calculation also gives an immediate curvature restriction on any admissible direction. Suppose the two absolute principal curvatures must be at most $1/\tau$. For each null line choose a $k$-unit perpendicular covector $q$ and test
$$
-\frac{\sqrt d}{\tau}\,g
 \ \preceq\ H-\frac{q\otimes q}{r}\
 \preceq\ \frac{\sqrt d}{\tau}\,g .
$$
The signs of $q$ and $N$ do not affect either inequality. If every null line fails, the given radius and curvature requirement cannot hold together at this point. A reach bound on a closed embedded $C^2$ surface implies the indicated two principal-curvature bounds.

For smooth data, $g$ is the graph metric $k+dr^2$ in the product with a line. The graph Gauss equation gives
$$
 K_k=\frac{K_g}{d}-\frac{\det_g H}{d^2},
 \qquad \nabla_k^2 r=\frac{H}{d}.
$$
Indeed the extra connection of $g$ over $k$ is the vector $\nabla_g r$ times $\nabla_k^2 r$, and the normal component of the vertical unit vector is $\sqrt d$. In the resulting coordinate system $(z,\theta)$ the metric is $dz^2+r(z,\theta)^2d\theta^2$. Its curvature equals $-r_{zz}/r$, the elementary Jacobi equation for the spacing of the meridians. Thus $d(\nabla_k^2r+rK_k k)=J$. The Cartesian derivation above also covers $C^2$ radii without differentiating the induced $C^1$ metric twice.

## 2. Global integrability, the angular period, and the hard ports

In a $k$-orthonormal eigenframe for $J$, let $\lambda_1\le\lambda_2$. If both have the same strict sign there is no height direction. For $\lambda_1<0<\lambda_2$ the two unoriented null lines are represented by
$$
U_\pm=\sqrt{\frac{\lambda_2}{\lambda_2-\lambda_1}}\,e_1
       \ \pm\sqrt{\frac{-\lambda_1}{\lambda_2-\lambda_1}}\,e_2 .
$$
At a semidefinite matrix of rank one the kernel is the only line. At $J=0$ every direction survives this algebraic condition. Crossing a degenerate point requires a compatible continuation of the same field. Global eigenvector signs and line orientability must be accounted for.

Choose an oriented $k$-unit field $U$ of sufficient regularity on the entire band and let $R_k$ be the positive right-angle rotation for $k$. Choose one sign $\sigma$ from the orientation of the prescribed initial port. Define
$$
 \alpha=k(U,\cdot),\qquad \beta=\frac{\sigma}{r}\,k(R_kU,\cdot).
$$
An immersion with these directions requires $d\alpha=d\beta=0$. It also requires $\oint\alpha=0$ and $\oint\beta=2\pi$ on a positively oriented material circle for the prescribed one-turn registration. Contractible loop integrals test local closure, while the two noncontractible integrals fix the actual global periods. Conversely, if a $C^1$ selection satisfies these equations, integrate $\alpha$ globally to $z$ and $\beta$ modulo $2\pi$ to $\theta$. The constants of integration determine an axial translation and an angular origin. The resulting $C^2$ map has its full metric,
$$
dr^2+dz^2+r^2d\theta^2=dr^2+k=g.
$$
The positive determinant gives an immersion. For the boundary-value problem the same two constants must match both marked ends. Position, both tangents, and all three second derivatives must match the physical adjacencies, including their angular registration and the coorientation needed for the closed shell. The conditions above do not test global injectivity, ordered normal balls, the held patches or macroscopic displacement. An unoriented line that satisfies the pointwise equation alone does not supply the two primitives. Discrete cell sums alone do not establish continuum closure.

## 3. A specific obstruction to an earlier numerical radius

On a material band $g=ds^2+D(s)^2dp^2$, suppose the prescribed physical radius takes the form $r=r(p)$ throughout this band. At an angular maximum we have $dr=0$, $H_{ss}=H_{sp}=0$, $H_{pp}=r_{pp}\le0$. Consequently $d=1$, $k=g$ and $\det_k H=0$. If $K_g(s)<0$ on that material circle, $J=H+rK_g g$ is negative definite there. At an angular minimum the same argument with $r_{pp}\ge0$ excludes $K_g(s)>0$. The proof includes constant $r$. Thus any such radius on an open band requires $K_g=0$ on every entire latitude of the band. This restriction holds for arbitrary cylindrical heights and angular registrations with the fixed $r(p)$.

For the frozen six-fifths central metric, the physical source defines $D(s)=R_0+(R_1-R_0)S_5(s/L)$ with $L=6/5$, $R_1>R_0$ and $S_5(v)=10v^3-15v^4+6v^5$. The map $s(y)$ is the true strictly increasing meridian arclength. On $0<s<L/2$, $S_5^{\prime\prime}(s/L)=60(s/L)(1-s/L)(1-2s/L)>0$, so $K_g=-D_{ss}/D<0$. The intrinsic budget records $s/L=1/4$ as a particular witness. This applies to the earlier controls retaining the lower-rim radius independently of $y$. The original radius source builds those controls when both the contribution of the other rim and all five free coefficients vanish. Different cylindrical origins have the same obstruction whenever their chosen radius has this property. The actual programs also allow independent Cartesian changes and other, radially varying radii. This proof leaves those candidates available. It gives no quantitative lower bound on relative Gram error at tolerance $10^{-6}$.

## 4. Which part of the physical radius to change

For a candidate $r$, evaluate $H$ in a $g$-orthonormal frame on the actual material band. Choose a trial $k$-unit angular covector $q$ and form $S=(H-qq^T/r)/\sqrt d$ in this frame. At a valid point its two principal values have product $K_g$ and lie in $[-1/\tau,1/\tau]$. Project them to that set using the existing bounded principal-pair minimization, allowing both signs and both orderings. If $|K_g|>1/\tau^2$ the set is empty. Multiplying the projected matrix by $\sqrt d$ and restoring $qq^T/r$ yields a target for the Hessian of one scalar radius. Selection of $q$ is part of the fit. A finite angular search over covectors can generate targets. Such a search can miss a feasible direction, especially at coincident eigenvalues.

A common periodic scalar correction with two radial derivatives clamped at both hard ports can fit these tensors on the full band. Its columns are the covariant Hessians of the actual scalar basis functions, including the original Christoffel terms. Recompute $r$, $dr$, $H$, $d$, the null lines and the two primitive residuals after a finite step. Choosing independent two-jets at isolated points does not give the Hessian of an integrable radius. The full physical test still reconstructs a single spatial band, places the actual static caps and measures every Gram and all body constraints on that new entity.

## 5. Projecting the selected directions directly onto one spatial annulus

Fix a positive radius and choose a continuous oriented direction $U$, or a separated finite approximation to one. With the coframe $\alpha,\beta$ of Section 2 the target satisfies $\alpha^2+r^2\beta^2=k$ at each sampled or continuous point. One can produce true potential fields even when the selected directions fail a closure test. For height minimize
$$
\int r^{-1}|dz-\alpha|_k^2\,dA_k
$$
over periodic functions with the two actual height traces and a free upper additive constant. Independently minimize $\int r|d\theta-\beta|_k^2\,dA_k$ over degree-one angular lifts with the true two angular traces and a free upper constant. Restrict that angular constant when its physical rotation about the chosen axis cannot be continued by the specified exterior motion.

For either weight, let $w$ be its homogeneous capacitary solution with boundary values $0,1$, and let $u_0$ be its unforced harmonic solution with the prescribed unshifted traces. Put $C=\langle dw,dw\rangle$, $J=\langle du_0,dw\rangle$ in the corresponding weighted inner product. For prescribed covector $\gamma=\alpha$ or $\beta$, the correction with zero boundary values solves the weak Dirichlet equation $\langle dv,d\varphi\rangle=\langle\gamma,d\varphi\rangle$ for every zero-boundary test function. Since $\langle dv,dw\rangle=0$, the optimal upper constant is
$$
c=\frac{\langle\gamma,dw\rangle-J}{C}.
$$
Both equations use the same original stiffness matrices as their corresponding unforced equations. This projects the algebraically chosen height direction and its oriented perpendicular onto gradients. In the angular equation the degree-one lift is already present in $u_0$. A continuous integrated height has zero angular period, and this integrated angle has one full turn. The attained errors, including both periods of the input forms, determine how closely the resulting frame realizes the selected directions. The actual outer cap displacement must still be applied to the physical object.

For the unblended reconstructed annulus, let $E$ have rows $dz-\alpha$ and $r(d\theta-\beta)$. Its true metric is $g_{\rm new}=dr^2+dz^2+r^2d\theta^2$. At every point put $\rho=\|E g^{-1/2}\|_{\rm op}$ in an arbitrary fixed coordinate frame. The matrix $T$ with rows $\alpha,r\beta$ satisfies $T^TT=k\preceq g$, so direct expansion yields
$$
\left\|g^{-1/2}(g_{\rm new}-g)g^{-1/2}\right\|_{\rm op}
\le 2\rho+\rho^2.
$$
This supplies all three relative Gram entries from one uniform estimate, without differentiating the selected null branch. The complete clamped physical reconstruction is measured separately wherever its numerical interpolation or a collar window changes the immersion. Weighted integral misfit can be small while its supremum is large.
