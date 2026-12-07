# The moving inward panel on the convex periodic waist admits radius .965

Keep the complete original hard cylinder $|y|\le1.08$, the reflected pair of radius-$R=300$ circular arcs, their fixed material positions, and the convex horizontal section of the bare carrier. The weak section has halfwidth $1.014<b<1.04$. The panel center travels from circular arclength $-2$ to $2$; its material support has radius $a=1.04$ and its depth is $.055$. Assume the complete bare carrier has reach at least $r_0$. Then the complete decorated carrier at every position of the panel has reach at least $\min(r_0,.965)$ whenever $r_0\ge.943$. The statement applies to a new soft completion and to a change of the strong part of the generating curve that preserves the stated geometric hypotheses.

The [original panel proof](R940-a-large-inward-moving-panel-preserves-the-normal-radius-of-any-thick-closed-carrier-with-the-prescribed-periodic-hard-cylinder.md) gives $.943$. With the solver convention $r_0=.1d+.001$, that published radius alone pays the problem's radius $.1D_0$ for $D_0\le d\le9.43$, and pays the extra $.001$ for $d\le9.42$. The following improvement keeps the full panel.

## A view center inside both rolling disks

Fix $r=\min(r_0,.965)$. Use horizontal coordinates with vertical coordinate in the plane called $z$; the cylinder axis is the separate world $y$ direction. On the upper weak arc put
$$
 G_h(\theta)=(R\sin\theta,b-R(1-\cos\theta)),\quad
 n=(\sin\theta,\cos\theta),\quad T=(\cos\theta,-\sin\theta).
$$
The lower weak arc is its reflection in $z=0$. Write $\theta_c$ for the current center, $|\theta_c|\le2/R$. At fixed height the upper and lower inwards radius-$r$ disks belong to the convex horizontal section. This follows directly from the bare surface's two rolling balls at $y=0$ and the fact that their horizontal trace disks cannot cross the hard cylinder. Their centers both have horizontal first coordinate $(R-r)\sin\theta_c$. Their opposite $z$ coordinates have absolute value at least
$$
 b-R(1-\cos\theta_c)-r>1.014-2/300-.965>.0423 .
$$
By convexity the section contains the radius-$r$ disk about $O=((R-r)\sin\theta_c,-.040)$. Therefore every unchanged cylindrical normal has horizontal support at least $r$ relative to $O$. This comparison uses both real weak arcs and does not require a support bound about the original capsule spine.

For the panel write $\ell=R(\theta-\theta_c)$, $|\ell|\le a$, so $|\theta|<3.10/R$. The true radial support $p=(G_h-O)\cdot n$ and tangential coordinate $\tau=(G_h-O)\cdot T$ satisfy
$$
 p \ge (1.014-2/300+.040)(1-(3.10/R)^2/2)
         -.965(2/R)(3.10/R)>1.0472 ,
$$
$$
 |\tau-\ell| \le .965(2/R)+(1.04+.040)(3.10/R)+a^3/(6R^2)<.0177 .
$$
Here $G_h-G_h(\theta_c)=R(n-n_c)$ and its normal projection is nonnegative. For the full panel $h=-.055(1-(\ell^2+y^2)/a^2)_+^4$, $b_1=1+h/R>.9998$, the original bounds give $|\nabla h|<.102$, $|h|+\ell h_\ell<.0693$. Since $\ell h_\ell\ge0$, the actual support quotient of the new horizontal position and horizontal part of the three-dimensional unit normal satisfies
$$
 \frac{(G_h+hn-O)\cdot N_h}{|N_h|^2}
 >\frac{1.0472-(.0693+.0177\cdot .102)/.9998}
          {\sqrt{1+(.102/.9998)^2}}>.9709 .
$$
The patched part has principal magnitudes $<.42$. On the rest of the known infinite cylinder the principal magnitudes are bounded by $1/r_0$: its shapes are already realized on the retained true band. Thus every offset with $|t|<r$ is an immersion, transverse to each ray of fixed horizontal bearing about $O$ and fixed height. Its projection to the cylinder of bearings and heights is proper, of degree one on the unmodified heights, hence a diffeomorphism. Along each ray the offset radius has strictly positive $t$ derivative, proving full normal injectivity on the known patched cylinder.

## Protection from the unknown soft part

We record the bounds at the larger radius to handle arbitrary nonconvex returns. At each new signed ball center $C=G+hn+\sigma rN$ take the circular foot at its horizontal bearing about the weak circle's own center. By $|h_\ell|\le .483(a-|\ell|)$ the station drift is at most
$$
 \frac{Rr\,.483}{(R-r-.055)\,.9998}(a-|\ell|)<.47(a-|\ell|).
$$
The foot stays on the actual arc. Its signed circular radial displacement $d_c$ obeys
$$
 |d_c-\sigma r|
 \le \left(1+\frac{r(.483)}{2(.9998)^2}
 +\frac{r^2(.483)}{2(.9998)^2(R-r-.055)}\right)|h| <1.24|h|.
$$
For $\sigma=+1$, $d_c\le r$ since the square-root correction is at most $.001|h|$. For $\sigma=-1$ the center is inward from the explicit foot by at most $r+.055<2r$. The corresponding planar rolling disk shows it is inside the convex section, even when this explicit foot need not globally minimize distance. These bounds imply that all points in the proposed balls at protected heights lie either inside the section or within exterior distance $2r$ of it. At each such height the entire interior is covered by old inward balls since its inradius is at most $b<2r$; the immediate exterior to depth $2r$ is covered by old outward balls. Thus the only original surface in question there is the explicit hard cylinder.

At the ends of the slab $E=1.08-|C_y|\ge.04+.533(a-|y|)$. For $u=|y|/a$, the estimate $(1-u^2)^2\le(32/27)(1-u)$ and
$$
 (32/27)\sqrt{2(.965)(1.24)(.055)}<.533a
$$
give $E^2\ge2r(1.24)|h|$. If $E<r$ the horizontal radius of the new ball at the slab edge is at most $r-1.24|h|$; its explicit foot-center's horizontal error from the matching old radius-$r$ center is at most $1.24|h|$. The edge disk is therefore inside that old ball. At greater axial distance $q$, the largest squared distance to the old center is $(|d_c-\sigma r|+\sqrt{r^2-(E+q)^2})^2+q^2$, a nonincreasing function while defined. This excludes every soft point in each proposed open ball. The offset-layer argument in the original proof combines these exclusions with the existing bare normal tube and the explicit cylinder calculation. The inward cut preserves the spatial convex hull, since the removed cylinder boundary points lie between retained points on their original vertical generators.

## The simultaneous diameter and motion window

The [removed-volume computation](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md) gives a nonconstant sinusoid for the squared distance of the removed component's centroid to the fixed carrier centroid. It distinguishes the initial and terminal-near unmarked volumes up to isolated times. This requires its stated centroid separation, as holds for the centrally symmetric bare carriers and the actual asymmetric panel placement here. In the phase interval $(4-\epsilon,4]$ the two marked witnesses retain material displacement greater than $2.88757-\epsilon$, by their unit-speed bound and the original endpoint estimate. Hence for every $d<2.88757/.3$ one can take $\epsilon<2.88757-.3d$ and some phase in that interval that passes both the marked and unmarked conditions. For $d=9.62$, $\epsilon=.001$ works. With bare reach $.1d+.001$ the new $.965$ bound then pays the full extra $.001$ even at $d=9.62$. No upper bound on the diameter at subsequent times is required. The larger window is conditional on the complete new bare carrier's actual reach, diameter and common metric.
