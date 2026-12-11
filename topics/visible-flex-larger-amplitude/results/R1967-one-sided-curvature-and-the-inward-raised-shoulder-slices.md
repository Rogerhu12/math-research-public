# One-sided curvature and the true planar slices of the inward raised shoulder

**Status.** Proved for the raised radius-two folded disks and the unchanged stationary belt. Passing to the inward offset by $.986$ changes the two-sided physical curvature target to a single lower bound on the center surface. For the upper part, the actual prescribed center pieces are compatible with convexity of every slice by a plane $y=\mathrm{constant}$, including all four turns. The lower part has the reflected statement in its own slicing direction. These facts leave the transverse variation of those slices, the full shoulder and its common material metric to be constructed.

Write $\tau=.986$, $r=.985$ and orient the shape operator as $S=dN$ so a convex sphere has positive curvatures. On each hard patch of R1951 set $C=P-\tau N$. The largest hard curvature is at most one; consequently this inward parallel retains rank on all the open hard collars. There $|C|<3.934$ by $|P-N|<3.92$ and $1-\tau=.014$. Its support is strictly positive since $P\cdot N\ge1$ there.

Suppose a smooth closed sphere of centers $C$ realizes these collars, satisfies $|C|<3.934$, $C\cdot N>0$, and has both principal curvatures greater than $-1/(r+\tau)$, with no upper bound. Then $P=C+\tau N$ is a regular outward parallel with unchanged normal and actual principal curvatures $\kappa/(1+\tau\kappa)$, all of absolute value strictly below $1/r$. It has radius $<4.92$ and $P\cdot N>\tau>r$. Its radial projection is a local diffeomorphism of a compact sphere onto the sphere, so it is a one-sheeted covering and $P$ is embedded. The same argument for all parallel layers and their strictly increasing radii gives reach at least $r$, as proved in R1955. This exceeds one tenth of the diameter. A smooth center with a strict margin permits the arbitrarily small marked receiver perturbations of R1931. The metric to test belongs to $P$ itself:
$$
 I_P=I_C+2\tau II_C+\tau^2 III_C,\qquad
 II_C=dC\cdot dN,\quad III_C=dN\cdot dN.
$$
In particular finite pointwise positive curvature of the center, even when much bigger than one, does not violate the physical upper bound. A general $C^2$ center supplies only a $C^1$ parallel by this formula, so sufficient regularity of the actual center and joint collars is essential.

## Upper hard sections at common world height coordinate $y$

At this fixed $\tau$ the belt center lies on the convex surface $\partial(K+(1-\tau)\overline B_1)$, with $K$ the convex hull of its original inward unit centers. On the upper folded disk its coordinates are
$$
 C=(x,Y-\tau\sin\theta,4.30-Z-\tau\cos\theta).
$$
The middle coordinate is strictly increasing in material $v$ since its derivative is $(1-\tau\theta')\cos\theta>0$. Thus each slice of this disk at fixed world $y$ is a straight horizontal segment including its endpoints, at one height above $2.18$. The bounds of R1955 give $|y|<.684$, $|x|+|y|<2.344$, and $|(x,y)|<2.12$. The belt center heights have absolute value $<.891$.

We verify that every supplied belt point at these $y$ coordinates has its tangent plane supporting the entire upper disk on the interior side. It suffices to check the first turn and its neighboring plates. Indeed the upper belt with both signs of the inclination alternated in the quarter-turn formula is invariant under both vertical coordinate reflections. This can also be checked directly by changing the sector index and reversing the signed $u$ coordinate in the symmetric turn profile. The two high panels have $|y|\ge A-kw_*-\tau h>1.91$. Both low panels have outward normal with vertical component $-k$ and horizontal component of length $h$ in the $x$ direction. Their projection on any upper center is at most $2h-2.18k<0$, whereas their actual own supporting value is positive.

In the first quadrant frame for the turn joining $+x$ along the high plate to $+y$ along the low plate, take $p=(e_x-e_y)/\sqrt2$, $l=(e_x+e_y)/\sqrt2$, $R=\sqrt2 s_b l+ch e_z$, $D=ch l-\sqrt2 s_b e_z$. The outward normal is $\cos\phi\,p+\sin\phi\,D$. As in R1931, $v_b=ku+Y_b/c$ and $|Y_b|\le w_*$. The center has
$$
 C_p=(b+A)/\sqrt2+a(u)-\tau\cos\phi>3.01,\quad
 C_l=\sqrt2 s_b v_b+ch(m-\tau\sin\phi),\quad
 |C_D|=|m-\tau\sin\phi|<.015 .
$$
For the first estimate use the explicit unit-center value $(d-2cS)/\sqrt2$ up to the true profile correction of absolute value at most $.0002$, and add the nonnegative $(1-\tau)\cos\phi$. For the last use $|m-\sin\phi|\le.0002$ for the unsimplified regularized turn. If the outward normal has nonnegative vertical component, then $u\le0$ and $C_l<\sqrt2 s_bw_*/c+.015ch<1.32$. Hence $C_y=(C_l-C_p)/\sqrt2<-1.19$. No such belt point occurs at a disk slice coordinate. On the remaining half one has $\sin\phi>0$. For the upper disk $p\cdot C_{\rm disk}<2.344/\sqrt2<1.66$, and
$$
 D\cdot C_{\rm disk}\le ch\cdot 2.12-\sqrt2 s_b\cdot2.18<-1.28 .
$$
Those two inequalities are strictly stronger than the respective supporting values $C_p>3.01$ and $C_D>-.015$ for every belt label on that half. Their positive combination gives the full tangent support claim. The projected upper disk normal supports all corresponding belt points, since within one $y$ plane it points directly upward and the center heights differ by more than $1.28$. Weakening the indicated bounds slightly preserves them on small extended hard collars.

In particular, for each $y$ meeting the upper disk, take the planar convex hull of its straight center segment and the belt core section $(K+(1-\tau)\overline B_1)\cap\{y=\mathrm{constant}\}$. The upper segment is a genuine exposed face. At every hard belt label in that slice the new segment satisfies the true tangent support strictly, so the protected convex section is unchanged in a neighborhood of the label. If a tangent plane is shared by an entire unperturbed flat portion, the same strict margin still applies to the new segment. Rotation followed by reflection treats the lower part with its own transverse variable. These sectional facts supply no automatic smooth dependence on the transverse parameter at the endpoints of the folded disk.

## How much transverse bending a family of convex sections can carry

For a smooth strictly convex planar section in the $(x,z)$ plane write its support as $h(y,\theta)$, with planar unit normal $n=(\cos\theta,\sin\theta)$, tangent $t=\partial_\theta n$, and radius of curvature $D=h+h_{\theta\theta}>0$. Parametrize $C$ by planar component $hn+h_\theta t$ and transverse coordinate $y$. The outward unit normal has planar component $n/\sqrt{1+h_y^2}$ and $y$ component $-h_y/\sqrt{1+h_y^2}$. Direct differentiation yields
$$
 I_{\theta\theta}=D^2,\quad I_{\theta y}=Dh_{y\theta},\quad
 I_{yy}=1+h_y^2+h_{y\theta}^2,\qquad
 (II_{\theta\theta},II_{\theta y},II_{yy})
   ={(D,0,-h_{yy})\over\sqrt{1+h_y^2}} .
$$
For $\beta>0$ the determinant test for $II+\beta I$ is therefore precisely
$$
 {h_{yy}\over\sqrt{1+h_y^2}}
 \le \beta(1+h_y^2)
    +{\beta h_{y\theta}^2\over1+\beta D\sqrt{1+h_y^2}} .
$$
Consequently the scalar bound
$$
 \partial_y {h_y\over\sqrt{1+h_y^2}}\le\beta
$$
is sufficient at every smooth normal angle without a restriction on the mixed derivative. Choosing $\beta<1/1.971$ supplies the one-sided center curvature inequality. A straight face has no regular support-angle parametrization on its interior; the genuine flat faces of the hard sections are kept in their original physical graph coordinates. The formulas apply to free strictly convex arcs and their actual smooth overlaps. The construction still requires joining the end slices while respecting this inequality and verifying the $I_P$ common-metric condition on both free shoulders.
