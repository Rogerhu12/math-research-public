# R935. From spherical curl to a whole-time position, registered movement and reach

Let $S$ be the **unit round** two-sphere with its round connection $\nabla$, volume form and Hodge star. The target is Euclidean three-space. Norms of a one-form and its covariant derivative below are operator norms, the latter the supremum on pairs of round unit vectors. Suppose $X:S\to{\mathbb R}^3$ is the initial immersion and $R_t:S\to SO(3)$ is a field on a compact time interval with $R_0=I$. Write
\[
 \omega_t=R_t\,dX,\qquad f_t=*d\omega_t,\qquad
 dF_t=\operatorname{proj}_{\mathrm{exact}}\omega_t .
\]
We choose the position constant so that $F_0=X$. Assume $\omega$ is continuous in time in the spatial $C^2$ norm. The estimates also hold at an individual smooth time. All uniform bounds below are on the entire time interval. For a rational quaternion field, showing its squared quaternion norm has a positive global lower bound is part of establishing these hypotheses.

## The first derivative of the Hodge error

For $e=\omega-dF$ one has
\[
 \|e\|_\infty\le {\pi\over2}\|f\|_\infty,\qquad
 \|\nabla e\|_\infty\le {\pi\over2}\|\nabla f\|_\infty . \tag{1}
\]
Both constants apply directly to the vector-valued form. Indeed, $H^1(S)=0$ and the three components of $f$ have zero mean by Stokes' theorem. Thus $e=\pm *d\Delta^{-1}f$ with the inverse on zero-mean functions. The absolute gradient of the zero-mean Green kernel at spherical distance $s$ is $\cot(s/2)/(4\pi)$. Its integral is
\[
 {1\over2}\int_0^\pi \cot(s/2)\sin s\,ds={\pi\over2}.
\]
Pair the form against a unit domain vector and a unit Euclidean target vector before using this integral. This gives the first bound.

Fix $p\in S$ and a unit $v\in T_pS$. On the entire sphere take the Killing field
$Y(x)=(p\times v)\times x$. Then $Y(p)=v$, $\|Y\|_\infty=1$, and
$\nabla_ZY(p)=0$ for each $Z\in T_pS$. In fact the ambient derivative is
$(p\times v)\times Z$, a vector normal to $T_pS$ at $p$. Pullback by the flow of $Y$ commutes with $*$, $d$, subtraction of the mean, and the zero-mean inverse Laplacian, with the Euclidean target held fixed. Differentiating this identity gives
$\mathcal L_Y e=\pm *d\Delta^{-1}(Yf)$. The source $Yf$ again has zero mean since $Y$ is divergence-free. In a chart the one-form identity is
\[
 (\mathcal L_Ye)_j=Y^i\nabla_i e_j+e_i\nabla_jY^i.
\]
At $p$ the second term vanishes. Apply the first bound to $Yf$ and take the supremum over $p,v$ to prove (1). Smooth approximation gives the same identity and bounds for spatial $C^2$ inputs. Applying (1) to differences of two times proves continuity of $dF$ in spatial $C^1$. Upon choosing continuous position constants, $F$ is a continuous path in spatial $C^2$.

## Transfer from an independently represented position

Let $P_t:S\to{\mathbb R}^3$ be an explicit smooth approximation, for instance a finite spatial harmonic position projection. Set uniform bounds
\[
 b_1=\|\omega-dP\|_\infty+{\pi\over2}\|f\|_\infty,\qquad
 b_2=\|\nabla(\omega-dP)\|_\infty+{\pi\over2}\|\nabla f\|_\infty,\qquad
 b_0={\pi\over2}b_1 .
\]
At each time choose the translation so that $F-P$ has mean zero. Then
\[
 \|F-P\|_\infty\le b_0,\qquad
 \|dF-dP\|_\infty\le b_1,\qquad
 \|\nabla dF-\nabla dP\|_\infty\le b_2. \tag{2}
\]
For the position bound integrate $|(F-P)(p)-(F-P)(q)|\le b_1d_S(p,q)$ over $q$ with normalized area. The average round distance is $\pi/2$. Changing these means does not affect registration, curvature or reach; one can translate back to $F_0=X$.

Suppose the singular values of $dP$ lie in $[m_P,M_P]$, with $m_P>b_1$. Put $m=m_P-b_1$, $M=M_P+b_1$. The true map is an immersion and its singular values lie in $[m,M]$. Orient the true and approximate normals with the same orientation on $S$, and set
\[
 \eta=\min\!\left(2,\;{2(2M_Pb_1+b_1^2)\over m_P^2}\right).
\]
The two cross products of the tangent columns on an oriented round orthonormal frame differ by at most $2M_Pb_1+b_1^2$. Normalizing and using the approximate area bound $m_P^2$ proves $\|n_F-n_P\|_\infty\le\eta$. The quantities
\[
 H=\sup_{|v|=1}|\nabla dP(v,v)|,\qquad
 Q=\sup_{|v|=1}|n_P\cdot\nabla dP(v,v)|
\]
yield a true principal curvature bound
\[
 K={Q+\eta H+b_2\over m^2}. \tag{3}
\]
Indeed the normal component of $\nabla dF$ is the second fundamental form, independent of the choice of domain connection, and $|dF(v)|^2\ge m^2$ for round unit $v$. Local versions of the three bounds can be used on separate material cells before taking their supremum.

For any finitely many material points $p_i$ and positive weights $\lambda_i$ of sum one let $L_\lambda$ be the best weighted RMS distance between $(X(p_i))$ and $(P_1(p_i))$ over the **full** orthogonal group and translations. It is evaluated by centering both weighted point clouds and subtracting twice the nuclear norm of their cross-covariance from the sum of their weighted squared sizes, then taking the square root. The exact initial-to-terminal material displacement satisfies
\[
 \delta_{\rm mat}(X,F_1)\ge L_\lambda-b_0 . \tag{4}
\]
This follows from the triangle inequality in weighted Euclidean product space, followed by minimization. It uses the same initial diameter $D=\mathrm{diam}(X)$ throughout. A diameter upper bound for $X$ can therefore be used on the right side of a target ratio. If the two registered **images** must also be distinct, one sufficient independent test is
$|\mathrm{diam}(P_1)-D|>2b_0$ using rigorous diameter enclosures. Hausdorff distance controls diameter difference by twice the distance, including after any Euclidean motion.

## Near and far pairs for a uniform reach bound

Fix $\tau>0$ and suppose (3) gives $K\le1/\tau$, where $K>0$. Any points with round separation at most $s_0=\min(\pi,\pi/(2KM))$ satisfy the tangent-ball inequality
\[
 2\tau |n_F(p)\cdot(F(q)-F(p))|\le |F(q)-F(p)|^2. \tag{5}
\]
They have distinct images for $p\ne q$. To prove this before global injectivity is known, use the intrinsic metric $F^*e$ on the compact parameter sphere. A shortest intrinsic geodesic has length $0<\ell\le M d_S(p,q)$ and its unit-speed image has ambient curvature at most $K$. Continuous second derivatives suffice here: a local length minimizer in a $C^1$ metric is a geodesic by the first variation, with continuous Christoffel symbols. Write $T(s)$ for its ambient unit tangent. The angular distance from $T(s)$ to $T(s')$ on the unit sphere is at most $K|s-s'|$. Since $K\ell\le\pi/2$, integration against the fixed normal at $p$ gives
$|n_F(p)\cdot(F(q)-F(p))|\le(1-\cos(K\ell))/K$. Integration against $T(\ell/2)$ gives $|F(q)-F(p)|\ge2\sin(K\ell/2)/K>0$. Combining the estimates proves (5) with $\tau=1/K$.

Here is one explicit finite test for the remaining ordered pairs at all times. Use a material net of round covering radius $h$ and a time net of covering radius $k$. Obtain bounds $V_P$ on $|\partial_tP|$, $A_P$ on $|dn_P|$ in the round metric, and $B_P$ on $|\partial_t n_P|$. Alternatively use uniform continuity moduli in place of the respective time derivative bounds. For example $A_P\le K_PM_P$ using an upper bound on the approximate principal curvatures, and $B_P\le\|\partial_t dP\|_\infty/m_P$ follows by differentiating orthogonality to the tangent plane. Define
\[
 a=2(b_0+M_Ph+V_P k),\qquad b=\eta+A_Ph+B_Pk.
\]
At each net time and all ordered net pairs $(i,j)$ with $d_S(i,j)\ge s_0-2h$, let $v=P(j)-P(i)$, $L=|v|$, $n=n_P(i)$. Verify
\[
 L>a,\qquad
 (L-a)^2\ge2\tau\bigl(|n\cdot v|+a+bL\bigr). \tag{6}
\]
Use the same time-dependent position translation as in (2). At each true point pair and time covered by these nodes the true chord differs from $v$ by at most $a$ and the normal differs from $n$ by at most $b$. This proves (5) and strict chord separation for the far pairs. A smaller certified cell-specific chord or normal error can replace a global bound. Choosing $2h<s_0$ avoids including diagonal pairs in (6).

Every $F_t$ is now an injective immersion of the compact sphere, hence an embedding. For a point $y$ of distance less than $\tau$ from this image choose a closest point $F_t(p)$. Then $y=F_t(p)+s n_F(p)$ with $|s|<\tau$. For any $q\ne p$ its squared distance advantage over $F_t(q)$ is at least $(1-|s|/\tau)|F_t(q)-F_t(p)|^2>0$ by (5), so the nearest point is unique. This proves the all-time reach bound.

The inequalities use true curls, true spatial derivatives of curls, actual registered material positions, and explicit uniform interpolation errors. The published hold of the degree-62 original material at load $0.036$ bounds the scalar size of the curl and the whole-sphere Gram of that one Hodge position. Its recorded data alone do not give the time-uniform derivative, material movement or far-pair margins required here.
