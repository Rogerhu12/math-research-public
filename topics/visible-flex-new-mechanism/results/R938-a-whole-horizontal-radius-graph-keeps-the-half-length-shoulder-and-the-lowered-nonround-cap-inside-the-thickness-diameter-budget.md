# A complete horizontal-radius graph keeps the half-length shoulder and the lowered nonround caps within the diameter budget

Take the two [true shoulders of length $.50$](R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md) and the two [nonround spherical-metric caps](R938-the-signed-polar-donor-and-the-larger-shoulder-pay-the-horizontal-normal-support-of-a-height-graph-completion.md). Keep the stated parameter box for $b,q_c,h$, allow any azimuthal rotation of the upper cap, and use a pole height $1.58\le H\le1.65$. Reflect the upper assembly across the waist. There exists a complete $C^2$ embedded sphere that retains these true pieces, satisfies $D<3.60$, and keeps the original quarter material discrepancy on the marked waist greater than $1.1534$. At every nonpolar point the axis-crossing condition
$$
 X_h\cdot N_h>.36|N_h|^2,\qquad |N_h|>0                                      \tag{1}
$$
holds. The polar normals are $\pm e_z$. On all the retained hard pieces $|\kappa_i|<1/.36$ and the hard union already has its signed $.36$ normal strip. For a filling with the same two-pole and horizontal properties, a whole-surface curvature bound $\max_i|\kappa_i|\le1/.36$ would yield reach at least $.36$ by the [normal-coordinate theorem](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md). A common rotational metric and this additional curvature bound on the free annulus remain to be achieved.

### Two distinct horizontal derivatives at a donor mouth

Use physical height $z$ and horizontal azimuth $\phi$. For a graph $X=(R(z,\phi)e_\phi,z)$, write $q=1/R$, where $e_\phi$ denotes the radial unit vector at azimuth $\phi$. The signed planar support of the constant-height section is
$$
 H_{\mathrm{sec}}=\frac{X_h\cdot N_h}{|N_h|}
                  =\frac1{\sqrt{q^2+q_\phi^2}} .                            \tag{2}
$$
Here the derivative holds $z$ fixed. Along a material rim $z=z_i(\phi)$, the support of its horizontal projection uses the total derivative $q_\phi+q_z z_i'$ in the same formula. Both kinds of support have strict slack above $r=.36$ on both donor mouths.

On the lower donor the [complete signed-strip proof](R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md) gives $X_h\cdot N_h>.399$ at zero offset. The projected material latitude is strictly convex, winds once and has support greater than $.4395$. The two bounds apply through the full circumference. The actual height on its last circle lies in $(.475,.50]$.

For the upper mouth put $S=b/h$, $\alpha=h q_c$, $d=(1-h^2\sin^2\eta)^{1/2}$ and use the latitude and longitude $(\eta,\psi)$ about the horizontal axis from the cap formula. Its horizontal position and outward normal have the relation
$$
 X_h=\operatorname{diag}\!\left(\frac{bE(\eta,h^2)}{h^2\sin\eta},\frac{b\cos\eta}{d}\right)N_h.
$$
The removable ratio at zero has its continuous value. The diagonal entries are between $.98$ and $1.89$, using $|\sin\eta|\le|E(\eta,h^2)|\le|\eta|$ and $|\eta|\le\alpha<.407$. For a positive diagonal matrix with spectrum in $[m,M]$ its image makes an angle with an input vector with cosine at least $2\sqrt{mM}/(m+M)$. This follows by applying $(t-m)(t-M)\le0$ to each squared component and minimizing over the first moment. On the intrinsic polar rim $\sin\eta=\sin\alpha\cos u$, $\cos\eta\sin(h\psi)=\sin\alpha\sin u$. Thus
$$
 |X_h|\ge S\sin\alpha\,\operatorname{sinc}(q_c)>.51 .
$$
Indeed the first component dominates $S|\sin\eta|$ and the second dominates $S\operatorname{sinc}(q_c)\cos\eta |\sin(h\psi)|$. The two elementary bounds $\operatorname{sinc}(t)\ge1-t^2/6$ and $bq_c>1.0725(.5146)$ suffice for the displayed number. The support of the constant-height section is consequently greater than $.48$ on the mouth. Near the pole, where that section shrinks, the original cap inequality $X_h\cdot N_h>.98 |N_h|^2$ holds away from the pole and is the condition used in (1).

For the projected material rim take intrinsic radius $s=S\alpha=bq_c\in(.551,.553)$ and meridian unit tangent $T$ pointing outward from the north pole along the disk. The unit latitude tangent $e$ is parallel along the radial geodesic within the disk. Both start horizontal. The cap principal curvatures have magnitude less than $B=1/.98$, so $|N_h(t)|\le Bt$ and
$$
 |T_h(t)-T_h(0)|,\ |e_h(t)-e_h(0)|\le B^2t^2/2,\qquad
 |X_h(s)-sT_h(0)|\le B^2s^3/6 .
$$
These inequalities follow by integrating the Euclidean radial derivatives, which are normal and have magnitude at most $B$. Let $n_{\rm rim}$ be the horizontal unit normal obtained from the projected tangent with the radially outward sign. The two initial tangents are orthonormal, whence $T_h(0)\cdot n_{\rm rim}=e_h(0)\cdot e_h(s)/|e_h(s)|\ge1-B^2s^2/2$. It follows that
$$
 X_h(s)\cdot n_{\rm rim}\ge s(1-B^2s^2/2)-B^2s^3/6>.43 .
$$
The same estimates apply at every earlier positive radius and are positive there. The projected rim winds once by continuous radial contraction to the polar tangent circle with positive azimuthal derivative. Thus its height is a single-valued periodic $z_R(\phi)$, as required.

### Closing the entire free annulus in one physical graph

At a true mouth, the positivity established above gives a two-sided local graph $q_i(z,\phi)$ about the curve $z=z_i(\phi)$. The explicit polar formula continues to either side of its boundary. The strictly negative shoulder similarly has a short extension of the smooth positive-time Cauchy field at its last regular circle. Alternatively, extending its two-jet into a thin collar suffices here. Compactness gives a uniform positive collar width. For the lower mouth select a smooth increasing function $f_\delta(t)$ which equals $t$ near $0$, becomes constant for $t\ge\delta$, and has $0\le f_\delta'\le1$. On the free side put
$$
 q(z,\phi)=q_i(z_i(\phi)+f_\delta(z-z_i(\phi)),\phi).
$$
Use the reflected sign of the argument and value of $f_\delta$ at the upper mouth. At fixed $z$, the angular derivative is
$$
 (q_i)_\phi+(1-f_\delta')(q_i)_z z_i' .
$$
The pair consisting of the value and this derivative is a convex combination of the two pairs in (2), evaluated on the nearby true collar. Their values approach the two rim pairs uniformly as $\delta\downarrow0$. Therefore $r\sqrt{q^2+q_\phi^2}<1$ all along each new collar, including its constant-in-height extension. In particular there are open neighborhoods in which the original true donor positions and every registered two-jet are retained.

Join each of these height-independent reciprocal-radius sections to the constant cylinder $R=.50$ by a convex combination of their reciprocal radii with a smooth weight depending only on $z$. The two-component condition in (2) is convex, so each horizontal section of the whole free graph has support greater than $.36$. The graph has positive radius and its oriented horizontal normal component is nonzero. Since $|N_h|\le1$, (2) implies (1). Choose the transition from the shoulder entirely below $z=.53$ and above all the flattened lower collar ends. Its radius stays below $1.71$, by the hard bound $|X_h|<1.706$ and a sufficiently small $\delta$. In the middle cylinder and the transition to the upper collar the radius stays below $.56$, since on the true rim $|X_h|\le bq_c<.553$. There is ample height between these transitions. In fact on the cap $\cos\eta\cos\psi=\cos\theta\cos\psi/\cos(h\psi)\ge\cos q_c$ for material polar angle $0\le\theta\le\alpha$: the ratio decreases with $|\psi|$, whose greatest allowed value for a fixed $\theta$ is $\theta/h$. The cap thus has $z\ge H-b+b\cos q_c>1.44$ for this whole height interval. The case $H=1.58$ follows already from $1-\cos(.515)\le .515^2/2-.515^4/24+.515^6/720$. Its distance above the entire shoulder exceeds $.94>2r$, and translating the positive cap downward leaves its signed normal-coordinate injectivity intact. Opposite caps are separated by height. The source proof gives the shoulder self-strip.

The complete lower transition has norm below $\sqrt{1.71^2+.53^2}<1.80$. The central and upper free sections have norm below $\sqrt{.56^2+1.65^2}<1.75$. The true shoulder and the lowered caps are also inside the open radius-$1.80$ ball. Reflection constructs the full closed sphere. The free annulus can be registered through the two open donor collars by extension of the orientation-preserving circle parameters through an annulus; all statements so far concern its actual geometry. The original true waist pays the material quarter discrepancy whenever a final complete rotational registration extends its markings. A spatial normal map of the whole constructed graph can use (1) after controlling the free curvature; the sharp height cutoffs used here do not furnish such control.
