# R938 supplement. A hard-end strip with all cross-angle normal balls

For the same first material connector use the smoothed complete meridian in [the complete-hard-end proof](R938-complete-hard-end-meridians-with-a-radius-margin.md), **before** the optional nonzero-curvature perturbation. There exists a positive-width material sector around $\pi/2$, running between the two exact prescribed open Enneper germs, with $E=1$, such that **all pairs of points in the sector** obey the radius-$3/25$ tangent-ball inequalities in both source orders and both signs. The proof uses the strict arc-length reserve in the central straight portion; no sampled ball test or angle grid enters this result. This construction has different interior transverse derivatives from the exact-axis-Gram construction.

### A material ribbon with a uniform curvature margin

Let $\Gamma(s)$ have its true unit speed, both true open hard-end pieces, curvature $<1/.122$, and the strict separated-pair estimates of the previous supplement. In that proof the comparison straight length satisfies $\ell>L-.15(2\pi-1)>.38$. By shrinking the two hard collar and convolution parameters, and using continuity of the solved spatial endpoints, we can and do keep an actual exactly straight closed subinterval of length $\ell_0>\pi(3/25)$. In its interior the normalized convolution of the constant tangent equals that same tangent.

From each hard end transport its actual unit angular direction $u$ toward this straight interval by the Bishop equation $u'=-(T'\cdot u)T,\ T=\Gamma'$. Orthogonality and unit norm persist. On both hard planar germs the transported vector remains the actual unit angular derivative, respectively $-e_x$ and $-Qe_x$. Along the central straight $T=v$ is fixed. Join the arriving two unit vectors in $v^\perp$ along a shortest arc, of angular length at most $\pi$. Since $\ell_0>\pi(3/25)$, one may choose a smooth angular speed zero near both ends and everywhere strictly smaller than $1/(3/25)$, with the required signed total angle. On the two adjoining parts this matches the constant transported director and its derivatives.

Use local coordinates $(s,z)$ on a physical strip and begin with $P(s,z)=\Gamma(s)+zu(s)$. At $z=0$ the two tangents are orthonormal and the second fundamental matrix, up to a common sign, is
$$
  \begin{pmatrix}T'\cdot N&u'\cdot N\\u'\cdot N&0\end{pmatrix},\qquad N=T\times u .
$$
On a transported part its off-diagonal entry vanishes. On the rotating part its first diagonal entry vanishes and its off-diagonal entry is the signed director rotation speed. The two strict estimates therefore give a uniform operator norm less than $1/(3/25)$ along the base.

Use the genuine hard world $H(s,\phi)$ on smaller portions at both ends. Still working where $\Gamma$ is exactly its hard meridian, add to $P$ a smooth cutoff times
$$
 H(s,\phi_0+z/D(s))-H(s,\phi_0)-zu(s),\qquad \phi_0=\pi/2 .
$$
The expression and its $s$ and first $z$ traces vanish on $z=0$. Its normal second $zz$ derivative is the original hard unit-angular normal curvature. On the hard axis the radial and angular directions are principal: in the unrotated $yz$ plane the unit angular tangent is the constant $-e_x$, and rotation gives the same for the other input. The hard principal curvatures have magnitude at most 2 (smaller after the scale $\lambda$); the cutoff lies in $[0,1]$. Thus both diagonals remain harmless and the off-diagonal stays zero. The inner cutoff equals one on true open neighborhoods, and is zero before either hard meridian leaves its original germ.

Reserve two small disjoint closed subintervals of the remaining **unlocked but still planar hard meridian** between the cutoff and the first turn. This can be done however short its positive length. There the hard curvature is nonzero, the original director is its constant unit binormal, and the strip is ruled. Rotate the director about $T$ through two smooth compact signed bump angles of opposite signs, with amplitude chosen sufficiently small that the new director and first derivative give the same strict shape-operator bound. In particular $k_g=T'\cdot u$ has an open interval of each sign. The already fixed end and straight directors are unchanged by these local rotations.

By compactness and regularity a positive-width physical strip has strictly bounded principal curvatures throughout. Its base curve is embedded; its transverse derivative is a unit normal to $T$, so compactness and local regularity give an embedded strip after shrinking. The earlier meridian has strict normalized ball inequalities at every base pair with nonzero separation in $s$. These control the compact set of pairs away from the parameter diagonal on all sufficiently thin strips. Near the diagonal write the surface as a graph over its tangent plane at the source point. With a uniform strict curvature margin, small enough tangent-plane graphs on disks have Hessian norm strictly less than $1/(3/25)$, by continuity of the derivatives and the graph metric. At end points extend the actual open hard germ slightly before taking the disk. Taylor's inequality on its convex disk yields
$$
  2(3/25)\,|N(p)\cdot(q-p)|\le |(q-p)_{\rm tangent}|^2\le |q-p|^2
$$
for all nearby pairs. A finite-cover or compact sequential argument gives a single width and a single neighborhood size. Interchanging the source covers both orders; the absolute value covers both normal signs. This applies also across the turn/straight and surface cutoff joins.

### Fixing all meridian lengths within this same physical strip

Choose a smooth positive interior transverse scale $h(s)$ equal to the hard $D(s)$ near both ends and satisfying $\int_0^L h k_g=0$. Start with a positive extension of the two hard scales. If its signed integral is nonzero add a nonnegative bump supported where $k_g$ has the opposite sign, with the positive coefficient which cancels that integral. All amplitudes are finite. Choose a separate compact $b(s)$ with $\int b k_g\ne0$. For angle parameter $y=\phi-\phi_0$ use in the same physical chart
$$
   Z(s,y,\xi)=P(s,yh(s)+\xi b(s)).
$$
At $(y,\xi)=(0,0)$, the length derivative in $y$ is $-\int h k_g=0$; boundary terms vanish because $u\perp T$ at each endpoint. The length derivative in $\xi$ is $-\int b k_g\ne0$. The inverse theorem provides $\xi(y)$ with all true meridian lengths $L$ and $\xi(0)=\xi'(0)=0$. The map to strip coordinates is regular near the entire axis since $h>0$. Keep the image inside the verified physical width by shrinking $y$. Reparametrize each curve by its true cumulative arclength. At both hard ends $b=0$, $h=D$, the cutoff is one, and the true hard meridians at $\phi_0+y$ have speed one; the common total $L$ preserves the right-end registration as well. Thus both original open collars and all six end traces match, and the first metric entry equals one on the full sector. The ball inequalities refer to physical points and normals and persist under these regular coordinate changes. Reflection gives the corresponding separate sector around $-\pi/2$.

The remaining mixed and angular Gram equations on these sectors, their continuation through intervening angles, interactions with exterior pieces and a complete shell motion retain their original content. In particular the result does not assert ball separation between the two reflected sectors.