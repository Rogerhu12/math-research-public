# A thick closed torus cannot interchange its two nested plane sections even if only the endpoints have a mirror

## Statement

Let $F_t:T^2\to\mathbb R^3$ be a continuous isotopy of $C^2$ embeddings of a marked torus, and write $D_0=\operatorname{diam}F_0(T^2)$. At the two endpoints suppose the reach is at least $r\ge D_0/10$. At each endpoint suppose reflection in some plane preserves the image and its planar section consists of precisely two nested Jordan curves. The planes may differ. Call the two curves inner and outer according to inclusion of their bounded planar disks.

* If $F_0$ and $F_1$ have the same marked first fundamental form, **even one** fixed material point on the initial outer curve cannot end on the terminal inner curve. The same holds with inner and outer reversed. Only the endpoints need have the symmetry or the stated reach.
* Under the two endpoint $10^{-6}$ relative bounds against one positive metric, a material correspondence that takes the two *entire* planar curves onto each other in reverse nesting order is also impossible. The one-point version in the first assertion uses exact equality of the marked metrics.

No bound on the terminal diameter enters either assertion.

## Lengths forced by a plane section

At a fixed point the tangent plane is reflection invariant. It cannot equal the mirror plane on a fixed curve: the resulting intrinsic isometry would fix a point and have identity differential there, hence be the identity on the connected surface. Equivalently its canonical harmonic-coordinate action described below would have identity linear part and a fixed point. Reflection on all of the embedded torus reverses its surface orientation, since it preserves the bounded complementary component and reverses the ambient orientation. Consequently the tangent plane contains the normal to the mirror plane. The two fixed curves are regular, and their spatial surface normal at each point is also a planar normal to the curve.

Each curve has planar reach at least $r$: its two tangent open planar disks of any radius $s<r$ are obtained by sectioning the two empty surface normal balls. The signed tubular coordinates are injective for $|d|<r$ by the unique projection property of the surface (or by these disks). At a pair realizing the distance between the two compact curves, their chord is normal at both ends. If this distance were less than $2r$, one of the two open normal disks based at the first end would contain the other end. Thus the two curves are at distance at least $2r$.

Let $L_i,L_o$ be the inner and outer lengths, $C$ the planar convex hull of the inner curve and $P$ its perimeter. The closure of the outer disk contains the Minkowski sum of the closed inner disk and the radius-$2r$ disk. Taking convex hulls and using the planar perimeter formula for a parallel convex body gives
$$
P+4\pi r\le \operatorname{perim}(\operatorname{conv}\Gamma_o)\le L_o .
$$
Every width of the outer hull exceeds the corresponding inner hull width by at least $4r$, so that $\operatorname{diam} C+4r\le\operatorname{diam}\Gamma_o$. Taking the area of the embedded two-sided $s$-tube of the inner curve and letting $s\uparrow r$ gives
$$
2rL_i\le \operatorname{area}(C+B_r)
=\operatorname{area}(C)+rP+\pi r^2
\le (P+2\pi r)^2/(4\pi).
$$
The first area identity for the tube is the integral of $1-d\kappa$ over the signed normal coordinate $-s<d<s$. The last inequality uses the planar isoperimetric inequality. With $\ell=L/(\pi r)$ we have proved
$$
\ell_i\le (\ell_o-2)^2/8,\qquad
\ell_o\ge2+\sqrt{8\ell_i}.
$$
Initially $\operatorname{diam}C\le6r$, whence $P\le\pi\operatorname{diam}C\le6\pi r$ by the mean-width formula, and $\ell_{i,0}\le8$. Each outer enclosing disk contains a radius-$3r$ disk in the limiting sense: the inner Jordan disk contains a radius-$s$ disk tangent from the inside and the subsequent enclosing buffer has width $2r$. Therefore $\ell_o\ge6$ at each endpoint.

If the two lengths interchange exactly, their smaller value $s_0$ must satisfy $s_0\ge2+\sqrt{8s_0}$, hence $s_0\ge6+4\sqrt2>11.65$. But $s_0\le\ell_{i,0}\le8$. Under a relative metric bound $\epsilon=10^{-6}$ put $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Full material curve exchange would give $\ell_{o,1}\le8k$, hence $\ell_{i,1}\le(8k-2)^2/8<4.501$. Yet it would also give $\ell_{i,1}\ge\ell_{o,0}/k\ge6/k>5.999$.

## One marked point determines the component exchange for exactly equal metrics

At each endpoint let $K,E$ be the bounded and unbounded complementary components, compactifying to $S^3$ and adjoining their common boundary. The two direct-sum integral lines
$$
\ker[H_1(T^2)\to H_1(K)],\qquad
\ker[H_1(T^2)\to H_1(E)]
$$
are canonical in the marked torus and persist through the isotopy. Indeed Mayer–Vietoris gives $H_1(T^2)\cong H_1(K)\oplus H_1(E)$ and $H_2(K)=H_2(E)=0$. Each compact orientable three-manifold with torus boundary has Euler characteristic zero, hence its first homology has rank one here. The direct sum is free abelian, so both groups are free. Isotopy extension respects the two complementary components, including the one containing infinity.

Neither fixed curve can be contractible on the torus. The unique intrinsic disk it would bound would be preserved by the reflection, in contradiction with the local interchange of its two sides. In the mirror plane the complement of the outer curve is exterior far away. Crossing the two transverse sections in order puts the open inner planar disk in $E$. Thus the inner curve bounds a planar disk in $E$. Its nonzero primitive class generates the second kernel above. The involution acts by $+1$ on this line since it fixes the curve pointwise. It preserves the first kernel and acts there by $-1$ since its degree on the torus is $-1$. Consequently the two endpoint mirror involutions induce the same integral homology matrix on the marked torus, independently of the choice of mirror planes.

For one common metric the canonical harmonic torus coordinates turn any intrinsic isometry into an affine map whose linear part is its action on periods, as established in the [harmonic registration theorem](R940-the-full-torus-harmonic-registration-and-a-conformal-closed-movie-with-two-material-marks-leave-one-scalar-density-to-match.md). If the same material point lies on both fixed sets, the two affine involutions agree there and have the same linear part. Thus they coincide everywhere. Their two fixed components must correspond as complete material curves. Sending one marked point to the component of opposite nesting order would exchange both components, contradicting the length inequalities.

## Application to the two-mark conformal movie

The special conformal transforms in that movie preserve reflection in the horizontal plane. At the endpoint the half-period motion takes the two outer $x$ marks to the inner component. The geometry and the change of enclosed volume proved for that movie remain valid. The present theorem rules out exact common-metric refinements retaining these endpoint mirror planes and even one prescribed component-changing mark. A free spatial endpoint with no such mirror is outside this obstruction, as is motion of marks along the same fixed component.
