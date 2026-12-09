# Changes of a closed surface specified by one function of its true normal

Let $X$ be a closed connected embedded surface with outward normal $n$ and two-sided reach at least $r>0$. Suppose the Gauss lift $(X,n)$ is spatially $C^2$. Let $h\in C^3(S^2)$, write $Z_h(n)=h(n)n+\nabla_{S^2}h(n)$, and put $C_h=\nabla^2_{S^2}h+hI$. Tangent planes of the surface and the normal sphere at $n$ are identified as the same vector subspace of $\mathbb R^3$. For $\sup\|C_h\|_{\rm op}\le u<r$, the actual registered map
$$
Y=X+Z_h(n)
$$
is an embedding with the same outward normal at every material point and with reach at least $r-u$. The statement applies uniformly to time-dependent maps and functions that are continuous in the indicated spatial norms.

## Both rolling balls at every material point

A function $k$ with $C_k\succeq0$ is the support of a compact convex body $W(k)$: its positive homogeneous extension is convex by the spherical Hessian condition, and $Z_k(n)$ is a supporting point in direction $n$. A linear $k$ represents a translation. For each old point let $a=X-rn$, $b=X+rn$. Every old inner center is at distance at least $2r$ from every old outer center, since their open balls belong to disjoint sides. The bodies $W(r+h)$ and $W(r-h)$ exist and their Minkowski sum is the ball of radius $2r$ centered at zero. Thus for **every** inner and outer center the interiors of $a+W(r+h)$ and $b-W(r-h)$ are disjoint. At the pair associated to one point the supporting points $a+Z_{r+h}(n)$ and $b-Z_{r-h}(n)$ coincide at $Y$. Each body has a tangent ball of radius $r-u$ there: split its support function as $(r-u)+(u\pm h)$. No other image point can enter either open ball, since that point has its own convex supporting body on the opposite side with interior approaching the point.

With the convention $S=dn$, the differential is $dY=(I+C_h S)dX$. Since $\|S\|\le1/r$ and $u<r$, this is nonsingular continuously from the identity along the path $th$. Two coincident image points must have the same normal, since an inner and an outer tangent ball there have disjoint interiors. Subtracting the common vector $Z_h(n)$ then gives identical original points. The two empty open tangent balls at every point imply the claimed reach by the normal secant inequality. Equality of the bound is attained locally on a sphere with a constant inward offset.

## Exact area and signed total mean curvature

Use $H=\operatorname{tr}S/2$ so that a convex outward sphere has positive mean curvature. Write $K=\det S$, and $dA$ for the original area element. The new area multiplier and the new mean curvature density are
$$
J=\det(I+C_hS)=1+\operatorname{tr}(C_hS)+K\det C_h,\qquad
2H_YJ=2H+K\operatorname{tr} C_h .
$$
Indeed $S_Y=S(I+C_hS)^{-1}$ and the second identity follows by taking the adjugate in two dimensions. The integral of $K f(n)dA$ equals the degree of the Gauss map times $\int_{S^2} f\,d\sigma$. On a torus that degree is zero. Therefore
$$
A_Y=A_X+\ell_X(h),\qquad
\ell_X(h)=\int_X\operatorname{tr}(C_h S)\,dA,\qquad
\int_Y H_Y\,dA_Y=\int_X H\,dA .
$$
These identities concern the displayed actual perturbations with their full amplitudes. If $M_X=\int H\,dA\ne0$ then $h-\ell_X(h)/(2M_X)$ gives an exactly area-preserving world perturbation. Its corrected $C_h$ is the tensor used in the radius bound. A prior affine image gives another exact specialization. For a determinant-one $L$ the area of $L(X+d n)$ is $\int |L^{-T}n|(1+2dH)\,dA$ on a torus and its signed total mean curvature is independent of $d$ as long as the normals remain regular. This follows by applying the normal-support result on $LX$ to the ellipsoid with support $d|L^T n'|$.

On the [released equal-area torus](R940-a-new-equal-area-torus-movie-has-a-larger-initial-body-a-uniform-rolling-reserve-and-both-strict-endpoint-motions.md) the unperturbed all-time radius surplus is greater than $0.0015199092$. Thus a continuous area-neutral family with corrected $\sup\|C_h\|\le0.0015$ retains the required tube without any new far-foot subdivision. For example it can be supported in time strictly between the simultaneous motion witnesses, leaving the endpoint data exact. This supplies intrinsic area-neutral world directions beyond five affine coefficients. It does not by itself prove any common first fundamental form. A general normal-preserving correction could depend on the material sheet over one normal. This construction uses the same $h$ on all such sheets.

## A pointwise signed-radius criterion and a closed formula for quadratics

The preceding global norm test has a directional refinement. At a point of old outward normal $n$, let $c_i,c_o>0$ be radii of actual interior and exterior tangent balls at that point. Define
$$
\alpha_h(n)=\sup_{m\in S^2,\ m\ne n}\frac{m\cdot Z_h(n)-h(m)}{1-m\cdot n}.
$$
It suffices for a new uniform radius $R>0$ that $c_i\ge R+\alpha_h(n)$ and $c_o\ge R+\alpha_{-h}(n)$ at each material point. Each ball center can now have its own radius. For any function $w$ take the intersection $W(w)$ of the halfspaces $m\cdot x\le w(m)$. The ball of radius $R$ internally tangent to the new point is contained in $a+W(c_i+h)$ by the first inequality, tested against every $m$. The external ball is contained in $b-W(c_o-h)$ by the second. Their convex sets have disjoint interiors for any old center pair since $W(c_i+h)+W(c_o-h)\subseteq B_{c_i+c_o}$ and $|a-b|\ge c_i+c_o$. These assertions only use the halfspaces, even if the chosen $c_i+h$ does not equal their intersection's support function in every direction. At their own material points the convex sets contain the displayed tangent balls and the shared boundary point. This proves the empty-ball assertion and injectivity as above.

For immersion, the directional limits as $m\to n$ give $-(c_i-R)I\preceq C_h(n)\preceq(c_o-R)I$. The old balls imply $-I/c_o\preceq S\preceq I/c_i$. Put $e=(c_o-c_i)/2$, $c=(c_o+c_i)/2$. Then $I+eS$ is invertible and $\|S(I+eS)^{-1}\|\le 1/c$. Moreover $\|C_h-eI\|\le c-R$. Factoring $I+C_h S$ through $I+eS$ proves it is nonsingular with the same orientation.

For $h(n)=n^TBn$, $B=B^T$, the quotient in $\alpha_h$ equals $h(n)-2v^TBv$ with $v=(m-n)/|m-n|$. As $m$ ranges over the sphere, $v$ ranges over an open hemisphere, with a possible pole at its center. The supremum and infimum of the even Rayleigh quotient are the full eigenvalue endpoints. Thus $\alpha_h(n)=h(n)-2\lambda_{\min}(B)$ and $\alpha_{-h}(n)=2\lambda_{\max}(B)-h(n)$. The two sufficient conditions at each old material point are linear matrix inequalities in $B$ and $R$. Also $\ell_X(h)=2\int Hh(n)dA$ by integrating the surface divergence of the tangential vector $\nabla_{S^2}h(n)$. This avoids second derivatives of the normal in the area constraint.

### What a directional support certificate can prove

Its safe radii for a genuinely nonconstant $h$ are always dominated by those of some scalar offset, if area and all other objectives are set aside. Choose a constant $c$ making $k=c+h$ strictly convex on the sphere. The largest radius of a ball contained in $W(k)$ and tangent at $Z_k(n)$ is $-\alpha_k(n)$. The smallest radius of a ball containing $W(k)$ and tangent there is $\alpha_{-k}(n)$. Both statements follow by writing all support halfspaces of the ball; a largest inscribed and a smallest circumscribed ball have a contact with the smooth body. Therefore $-\min_n\alpha_h(n)=r_{\rm in}(W(k))-c\le r_{\rm circ}(W(k))-c=\min_n\alpha_{-h}(n)$. Any scalar $b$ in this interval has $\alpha_b(n)=-b\le\alpha_h(n)$ and $\alpha_{-b}(n)=b\le\alpha_{-h}(n)$ at every point. These inequalities concern the sufficient support test. A scalar need not have the prescribed area response or change the metric in the required direction.

For a fixed true pair $p,q$ there is a sharper test which retains both of its world positions. Write $D=X(q)-X(p)$, $E=Z_h(n(q))-Z_h(n(p))$. The two signed rolling inequalities for the image are exactly $|D+E|^2-2\sigma Rn(p)\cdot(D+E)\ge0$, $\sigma=\pm1$. Replacing $|D+E|^2$ by $|D|^2+2D\cdot E$ gives an affine sufficient inequality in $h$ for the entire step because the discarded square is nonnegative. At one material point one has the corresponding matrix inequality: $T'=T+\Delta T$, $B'=B-\Delta T\,dn^T$ for $B=-T\,dn^T$ in row-tangent convention. The only discarded term in an affine lower bound for $T'T'^T-\sigma R B'$ is $\Delta T\Delta T^T\succeq0$. The normals are exactly fixed; actual pair tests can consequently improve on the scalar-dominated support certificate.

## Exact directional widths

Write $s_X(e)=\max_p e\cdot X(p)$ for the support function of the convex hull of the whole surface. Whenever the new map is an embedded closed surface with the retained outward normal, one has $s_Y(e)=s_X(e)+h(e)$ for every $e$. An old global supporting point has normal $e$ and gives the lower bound. A new global supporting point also has normal $e$ and its old height was at most $s_X(e)$, giving the reverse bound. Hence
$$
 D_Y=\max_{|e|=1}\{s_X(e)+s_X(-e)+h(e)+h(-e)\}.
$$
Odd support displacements preserve the diameter exactly and even displacements let the initial diameter participate in a physical optimization. Composition of two such maps adds their functions because the normal stays fixed. On a torus the exact area identities then give $\ell_{Y}(k)=\ell_X(k)$ for every further admissible support $k$.
