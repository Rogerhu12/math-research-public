# One common metric jet suffices to remove finite stresses, with power bounds near coinciding poses

**Proved.** The [finite stress test](./R940-a-support-preserving-differential-inverse-for-the-metric-differences-of-any-finite-list-of-poses.md) can be made successful by changing the **same intrinsic metric** for every pose, even if the full free Cauchy jets of the second forms are held fixed. At a point of $2n$ separated asymptotic directions this requires only finitely many derivatives of a scalar function in a geodesic gauge. The assertion holds also over the field of formal Laurent series in an amplitude $e$, with the new metric terms required to be divisible by any given fixed positive power of $e$.

We also prove a quantitative transfer. One nonzero formal determinant at one point of a connected spatially analytic region gives a differential inverse with at worst power losses in $e$ on compact subsets of first-order direction separation. The formal determinant need not have a leading coefficient of constant sign, or even be nonzero everywhere there. This matters when using approximate symmetries whose poses coincide at order zero.

## Changing a single metric

Use coordinates $(s,v)$ with
$$
                 g=dv^2+f(s,v)^2 ds^2,\qquad K=-f_{vv}/f .
$$
Assume $f>0,\ K<0$ and the seam $v=0$ noncharacteristic. Work at a point of this seam. Give compatible formal spatial jets of the second forms $h_i$ via the two entries $(h_{i,ss},h_{i,sv})$ with all their pure angular derivatives. The proof concerns pointwise Gauss-Codazzi jets, so there is no periodicity question here. For actual real data one can also take the variations of $f$ to vanish through first order along the entire seam, thereby preserving the integrated position and frame there.

Use the notation of the finite stress test. The prolonged equations on the contravariant stress densities $S_i$ are
$$
 \sum_i S_i=0,\quad
 \partial_a S_i^{ab}+\Gamma^b_{ac}S_i^{ac}=0,\quad
                         h_i:S_i=0 .                                    \tag{1}
$$
At order $m$ change only the order $m+2$ jet of $f$, requiring at least two $v$ indices. This varies the order $m$ derivatives of $K\det g$ arbitrarily and keeps all lower curvature derivatives fixed. In particular prescribe $\xi^m$ for a real covector $\xi$ in a chosen local coordinate basis. Let $d_\xi$ be the contravariant vector obtained by the inverse coordinate area form, and put $q_i(\xi)=h_i(d_\xi,d_\xi)$. Choose $\xi$ outside all null pairs. The induced variation of the order $m$ derivatives of $h_i$ has the form
$$
          \xi^{m+2}/q_i(\xi)+
                    \sum_{\pm} a_{i,\pm}\xi_{i,\pm}^{m+2}.              \tag{2}
$$
Indeed the variation is symmetric by Codazzi. The Gauss equation contracts its first two slots with the cofactor of $h_i$; on $\xi^{m+2}$ this gives $q_i(\xi)\xi^m$. The remaining two powers comprise the kernel, with coefficients determined by keeping the Cauchy entries fixed.

## An obstruction forced by every leading stress

Take a nonzero stress jet, first nonzero at order $\ell\le m_0=2n$, and denote that leading array by $T_i$, with its last $\ell$ slots covariant. In the finite test the orders above $m_0$ have injective principal matrix by the independence of the $2n$ powers. Suppose an order $m$ variation as in (2) with $m\ge 2n(\ell+2)$ could be absorbed into a change of the stress jet, holding the seed through $m_0$ fixed. All stress derivatives below $b=m+\ell$ remain unchanged since any new shape or connection coefficient there multiplies a zero stress derivative. At order $b$ the divergence equation still has homogeneous variation: the first changed connection derivative has order $m+1$. Thus the new stress derivatives, with two slots lowered by the area form as in the finite test, are binary symmetric forms $P_i$ of degree $b+2$ with sum zero. After contraction with $q_i$, their required new terms, up to the same nonzero factor and sign for each pose, are
$$
             \xi^m\,\frac{T_i(\xi,\xi)}{q_i(\xi)}
                +\sum_\pm \xi_{i,\pm}^m L_{i,\pm},                     \tag{3}
$$
where the insertion into $T_i$ is in the two stress slots and the $L_{i,\pm}$ are forms of degree $\ell$.

Here is the exact independence used in summing (3). For a covector $\beta$ let $J_j(\beta)$ in degree $p$ consist of all $\beta^{p-j}L$ with $L$ of degree $j$. For distinct directions their spaces $J_j$ are independent whenever the sum of the dimensions $j+1$ is at most $p+1$. In a chart where all points are finite this is dual to prescribing values and the listed derivatives of a polynomial at the points. The kernel is divisibility by the product of the powers of their linear factors, which gives the dimension assertion. Contraction by $q_i$ takes $J_j$ in degree $p$ to $J_j$ in degree $p-2$ with triangular action and leading coefficient $q_i(\beta)$ on the lowest level (pure powers). In a basis ordered by number of factors off the line the diagonal at level $k$ is
$$
                  \frac{(p-k)(p-k-1)}{p(p-1)}q_i(\beta).
$$
It is invertible on this space when $q_i(\beta)\ne0$ and $j\le p-2$. At a simple root it maps $J_{j+1}$ onto $J_j$ with kernel the pure power, since the terms involving exactly one off-line contraction have nonzero coefficient.

Consequently every $P_i$ lies in the sum of $J_\ell(\xi)$ and the two spaces $J_{\ell+1}(\xi_{i,\pm})$ in degree $b+2$. The kernel terms are included. The choice of $m$ makes all these spaces for the $2n+1$ directions independent. In particular the $J_\ell(\xi)$ parts have sum zero. They are uniquely obtained by the triangular inverses just described, applied to the first term in (3).

This last sum is nonzero for some $\xi$. In fact choose a pose with $T_i\ne0$, and one of its two roots $\beta$ at which $T_i(\beta,\beta)\ne0$. Such a root exists by the two-power description of the first stress order in the finite test. Near that root use the moving basis $\xi,\gamma$ for a fixed independent $\gamma$. In the first term of (3) there is a pole because the numerator at the root is nonzero. The other poses' first terms, and their triangular inverse matrices on $J_\ell(\xi)$, are regular there. If the sum of the inverse images vanished identically, the selected pose's inverse image would also be regular. Contracting it with $q_i$ would then give a regular first term in (3), a contradiction. This argument uses only rational functions of the direction. Over a Laurent field, a nonzero rational function still cannot vanish at all real directions. Thus the direction may be real and the curvature variation may be multiplied by $e^q$ for any prescribed $q$.

## Finitely many choices at one point

Start the test above $m_0$ and at least $2n(m_0+2)$, filling intervening jets by the original data. If there is a nonzero surviving seed through $m_0$, select one and take a new $m$ above all orders tested so far. Apply (2) in the direction just found. The obstruction to extension through $m+\ell$ is affine in the coefficient of this new jet with nonzero slope for the selected seed, if it survived to that stage at all. In this statement the order $m+\ell$ variation uses no higher change than (2), since higher derivatives of $h_i$ multiply lower zero stresses. The divergence equation has no new term. Take zero or one for the scalar coefficient multiplying the chosen direction, so as to remove that seed. The surviving seeds form a linear subspace and its dimension drops. No previous test is altered. After at most $3n(m_0+1)(m_0+2)/2$ such drops there is no surviving seed, hence no kernel in the full prolongation. This proves the first assertion. The choices can be represented by finitely many actual real Taylor coefficients in $f$ multiplied by $e^q$.

## One nonzero minor controls a compact region after further prolongation

Consider now a connected coordinate region with analytic spatial coefficients of the amplitude series of the immersions. Periodic cylindrical coordinates may also be used. Assume actual smooth tuples for $e>0$ have these expansions through arbitrarily many orders in all fixed finite spatial norms, or use finite approximations agreeing through whatever order is needed below. Let $D$ be a maximal column minor of the order $M$ stress test with a nonzero formal coefficient at one point. The adjoint uses the individual connections even for the approximations. Write
$$
                      D=e^j(D_0+O(e))
$$
with $D_0$ analytic and not identically zero, using the first coefficient nonzero **somewhere** in the region. On any compact subset a finite $l$ and $c>0$ suffice for the maximum of all absolute derivatives of $D_0$ through order $l$ to exceed $2c$ everywhere. This follows from the identity theorem and compactness. The estimate with $c$ holds for $D/e^j$.

Assume the $2n$ directions have mutual angular separation at least $c_1 e$ on the compact subset and the shape, curvature and noncharacteristic bounds stay strict at $e=0$. We claim that the order $M+l$ test has a left inverse of norm at most $C e^{-p}$ there for some finite $p$. Take $M\ge2n$, increasing a successful initial test if necessary. At every order $m>M$ the principal matrix has a left inverse bounded by a power of $1/e$. To see this, first solve the divergence symbol and the individual cofactor contractions modulo their two-power kernels by bounded inverses on their ranges. These have constant ranks and the two roots of each individual form stay separated. The remaining sum constraint on the $2n$ powers has an inverse on its range by polynomial interpolation with denominator a product of at most $2n-1$ root differences per direction in a bounded affine chart. Use the transverse coefficient one in the asymptotic vectors. The extra degree is supplied by the homogenizing coordinate. This gives the asserted power bound, including for the projections to earlier orders by ordinary back substitution. No isometry assumption at positive $e$ is used for these symbol estimates.

Let $\rho$ bound all residuals on a trial jet through $M+l$, with sum zero imposed identically by elimination. If $S^{[M]}$ denotes all entries through $M$, back substitution yields
$$
            |S^{[M+l]}|\le C e^{-b}(\rho+|S^{[M]}|)
$$
for some $b$. The adjugate of the selected matrix gives an identity expressing $D S^{[M]}$ in terms of residuals. Differentiate this identity through order $l$, treating $S^{[M]}$ as the list of jets of the stress fields. Every derivative of the right side uses only bounded coefficient derivatives and residuals included in the extended test. These identities hold for arbitrary trial jets by realizing them with Taylor polynomials.

If $\rho<|S^{[M]}|$, normalize $|S^{[M]}|=1$. Multiply the Taylor coefficients of order $k$ by $r^k$ with $r=e^{b+1}$. In the truncated polynomial ring of degree $l$ the scaled jet of $S^{[M]}$ is a constant unit vector plus a remainder of coefficient norm $O(e)$. Multiplication by it therefore bounds the resulting coefficient norm below by a fixed positive multiple of the input norm. The scaled jet of $D$ has coefficient norm at least $c' e^j r^l$. The adjugate identities give $\rho\ge c'' e^j r^l$. Without the normalization this proves
$$
               |S^{[M+l]}|\le C' e^{-b-j-(b+1)l}\rho
$$
after increasing the constant, also in the case $\rho\ge|S^{[M]}|$. This is precisely the uniform singular value statement. It avoids requiring a nonvanishing value of $D_0$ on the test region.

For a fixed number of derivatives, the left inverse and the differential right inverse built from it have coefficients bounded by powers of $1/e$ since they are rational functions of finitely many jets with the Gram determinant bounded below by a power of $e$. The same low-order bounds hold on balls of a sufficiently small power radius in those jet norms by the singular value perturbation inequality. At higher orders the usual product and interpolation estimates cost an additional fixed power and are linear in the highest background norm. This supplies polynomial, rather than uniform, estimates. It does not require a convergent full amplitude series. The first $j+1$ orders and enough spatial differentiations of the expansions, together with the directional separation and bounded higher spatial norms used above, suffice.
