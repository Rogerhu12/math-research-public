# Compactness in the second fundamental form and the exact sign at a loss of boundary speed

Consider either [actual normal-region continuation](R634-continuation-of-the-prescribed-normal-regions-of-both-physical-disks.md) on a fixed positive cut. Boundary curvatures below use the inward conormal. Write $D$ for the material disk, $\Omega$ for the moving normal region. Use the unit disk as conformal domain of the positive second form, normalized at the pole and first mirror. Let $x$ map it to $D$, $n$ to the sphere by the actual normal, and $L$ denote the parallel tangent isometry.

Without assuming a principal curvature bound the triples $(x,n,L)$ are smoothly precompact through the boundary and each limit is a joint immersion. Both projections remain regular in the open disk. Their limiting boundary speeds $a,b$ are nonnegative and cannot vanish together. At $a=0$ the spherical boundary curvature $\kappa_\Omega$ is strictly negative, while $b=0$ requires the material boundary curvature $\kappa_D$ strictly negative. The latter is impossible on the south. Positive speeds everywhere imply ordinary smooth continuation in the material chart.

## Equations and energy

Uniformization of the second form and its dihedral symmetry fix the three marked points of angular spacing $2\pi/3$ on both disks. In oriented conformal coordinates $s,v$ put $c=\sqrt{K(x)}$ and let $J$ be the positive metric quarter turn transported by $L$. Then
$$
 x_v=-c^{-1}J L^{-1}n_s,\qquad n_v=-c L J x_s .
 \tag{1}
$$
Indeed the complex structure of the second form is $J S/c$ on the material plane, $dn=-LS\,dx$ and $SJS=KJ$. Parallelism and zero torsion give
$$
 \nabla_s(c x_s)+\nabla_v(c x_v)=0,\qquad
 \nabla_s(c^{-1}n_s)+\nabla_v(c^{-1}n_v)=0 .
 \tag{2}
$$
Equation (1) is a Cauchy–Riemann system for $F=(x,n)$ with a complex structure along the parameter disk, smooth in $x,n,L$.

In a principal frame the Dirichlet integrals without the factor $1/2$ are $\int_D \operatorname{tr}S/c\,dA_g$ and $\int_D c\operatorname{tr} S\,dA_g$. Both are uniformly bounded. Each material reflection sector goes to its corresponding normal sector by the normalized diffeomorphisms. On this sector a horizontal bisector plus a small positive component towards the selected axial pole has dot product with $n$ bounded below by a positive constant uniformly for the whole homotopy, as in the [sector inverse](R634-the-area-preserving-variation-of-the-two-actual-closed-collars.md). Integrate $\Delta_g X=(\operatorname{tr}S)n$ on the material sector and dot with this vector. The perimeter bounds the boundary term. Both $c$ and $1/c$ are bounded on the fixed positive disk.

On an oriented boundary half chart use $s$ increasing along the boundary, $v$ inward. For the respective oriented unit tangents $e,f$ put $f=-L(\cos\gamma\,e+\sin\gamma\,Je)$. The obliqueness bound gives $\cos\gamma>.324$. At the boundary
$$
 x_s=a e,\quad n_s=b f,\quad
 x_v=(b/c)(\cos\gamma\,Je-\sin\gamma\,e),\quad
 n_v=ac(\cos\gamma\,Jf+\sin\gamma\,f).
 \tag{3}
$$
Thus the tangent plane of the product of the two boundaries is uniformly totally real for (1), by the two independent normal components of the complex images of its basis.

## Compactness up to the rim

At any point of the closed unit disk intersect concentric circles of radii between $\delta$ and $\sqrt\delta$ with the parameter disk. Cauchy–Schwarz and integration in $dr/r$ give a common circle whose two image lengths sum to at most $C/\sqrt{|\log\delta|}$. For a full interior circle the bounded insides of both Jordan images lie in their convex hulls in ordinary material coordinates or stereographic coordinates from the excluded antipode, which are uniformly regular. For a boundary arc the small parameter neighborhood contains at most one marked point. Each projection's endpoints are close and bound a short arc on the corresponding target boundary by uniform smooth embeddedness of the compact family of curves. The complementary long arc contains at least two marked points for sufficiently small lengths. Boundary monotonicity thus selects the short arc in both images. Complete each Jordan curve with this arc and apply the same convex hull observation. This proves a uniform modulus of continuity.

If the first derivatives were unbounded, rescale at a maximum of the joint gradient by the reciprocal maximum. Use fixed smooth conformal charts, centering also at the nearby boundary point if its rescaled distance stays bounded. On fixed compact subsets of the plane or closed half-plane the gradients stay bounded, nonzero at a point of a fixed compact set, while the images shrink to one point by the common modulus. Parallelism bounds the Lipschitz norm of $L$ in local target frames by those of the two projections.

To justify $C^1$ compactness after rescaling flatten the target boundaries separately in local charts. Choose a Lipschitz real linear frame change $B$ taking the field of complex structures to multiplication by $i$ and the flattened boundary plane to $\mathbb R^2$. Use its two constant generators and their complex images as the moving basis. The inverse is bounded by (3) in small charts. Use any adapted frame at an interior point. Then $Y=B F_s$ satisfies $|\bar\partial Y|\le C|Y|$ by differentiating (1) tangentially. On a straight boundary $Y$ is real, so conjugate reflection gives the same inequality weakly across the edge. Interior Cauchy–Riemann estimates with cutoff give $W^{1,p}$ bounds for all fixed finite $p>2$ since $Y$ is bounded. Morrey embedding and (1) give uniform $C^{1,\beta}$ estimates, contradicting a nonzero derivative of a constant limit. With first derivatives now bounded on the original disks, apply the argument unscaled and bootstrap by linear real-boundary Cauchy–Riemann estimates and parallelism. At each step $C^{j,\beta}$ control of $F,L$ gives $C^{j-1,\beta}$ control of the lower terms of the equation for $Y$ and hence $C^{j,\beta}$ control of $Y$. This proves smooth precompactness.

## Nonbranching and the determinant equation

Let $j$ denote the signed area Jacobian of the limiting $x$, nonnegative by convergence. Wherever $dx\ne0$ one has locally
$$
 |\Delta j|\le C(|j|+|\nabla j|).
 \tag{4}
$$
Indeed (2) for $x$ is harmonicity for the torsion-free affine connection obtained by adding $(\delta^i_j\partial_k\log c+\delta^i_k\partial_j\log c)/2$ to the target Christoffel symbols, viewing $c$ on $D$. Choose normal coordinates of this connection at the point and rotate source and target so $x_s=(d,0),x_v=(0,e')$ with $d$ bounded below, $|e'|\le Cj$. The coordinates have locally bounded costs, extending the metric near the edge. For the ordinary determinant $j_0$, at the point $x_{ss}+x_{vv}=0$. Differentiating $j_0$ bounds the second components of $x_{sv},x_{vv}$ and hence $x_{ss}$ by $O(|j_0|+|\nabla j_0|)$. In $\Delta\det(x_s,x_v)$ this controls the mixed second derivative products. The term $\det(\partial_s\Delta x,x_v)$ costs $O(|j_0|)$ and so does $\det(x_s,\partial_v\Delta x)$ since differentiating the affine equation at zero Christoffel symbols in direction $v$ supplies a factor $x_v$. Multiplication by the smooth positive area factor preserves (4). This inequality permits the strong minimum principle and boundary point lemma, equivalently by using bounded drift and nonpositive zeroth order term in the supersolution inequality.

Joint derivative zeros are isolated even at the edge. Locally $Y$ solves $\bar\partial Y=M Y$ with bounded complex matrix $M$ by the rank-one quotient where $Y\ne0$. In a small disk there is a continuous invertible matrix $P$ solving $\bar\partial P=M P$ by iterating the Cauchy transform on $MP$ starting at $I$, since the sup-to-sup norm on that disk is bounded by a constant times its radius. Then $P$ belongs locally to $W^{1,p}$ for finite $p$ and $P^{-1}Y$ is holomorphic. Apply this also after reflection. Since $F$ is nonconstant by the marked points, every joint branch has finite order. Its leading derivative term is the corresponding complex monomial in the constant limiting complex structure. By (1) a joint derivative zero is equivalent to $dx=0$.

On the open disk minus those isolated points (4) gives $j>0$ since its integral is the material area by smooth convergence. At an interior derivative zero of order $m\ge1$ some real material coordinate has leading nonconstant homogeneous Taylor term a real harmonic of order $m+1$ by (1). Its gradient has winding $-m$ on a small circle. The same is true on that circle for the corresponding coordinate of approximating diffeomorphisms by smooth convergence. Their gradients do not vanish on the entire small disk, a contradiction.

At a boundary branch the first nonconstant term of $F$ would be
$$
 \Re(z^{m+1})v_0+\Im(z^{m+1})\mathcal J_0v_0
$$
for a nonzero vector tangent to the boundary product and the limiting complex structure $\mathcal J_0$. Total reality gives a nonzero component of $\mathcal J_0v_0$ along at least one of the target boundary normals. The corresponding inward defining function would change sign on an open half disk since $m+1\ge2$, impossible. Thus the joint map is unbranched. At every boundary zero of $j$, (4) gives $j_v>0$.

## Strict signs

Equation (3) gives $j=ab\cos\gamma/c$ on the rim. For $a=0,b>0$ one obtains
$$
 j_v=\det(\nabla_s x_v,x_v)=-\frac{b^2}{c^2}\gamma_s
     =-\frac{b^3}{K}\kappa_\Omega ,
$$
where differentiating the frame relation gives $\gamma_s=b\kappa_\Omega-a\kappa_D$. At $b=0,a>0$, $x_v=0$ and (2) gives
$$
 j_v=\det(x_s,\nabla_v x_v)=-a^3\kappa_D.
$$
This proves both signs, including exclusion at zero curvature. In original time orientation $\kappa_D=u/w$ south and $-u/w$ north. With both speeds positive the Jacobians are everywhere positive. The two degree-one traversals and interior openness make the maps diffeomorphisms, giving smooth convergence also in material coordinates and the asserted continuation.
