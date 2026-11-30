# A curvature-area obstruction to bounded corrections of the strongly turned sphere

Let $F_0$ be the [.03-strength initial rounded strip](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md). Its fixed metric has $\int (-K)_+\,dA=.06\pi$ by the [complete-turn curvature formula](R938-gaussian-curvature-distinguishes-both-complete-turns-under-every-material-registration.md). In the terminal strength-one pose retain the positions of the two extreme axial material tips. Even if every other position and tangent on both caps is released, there is no $C^2$ isometric immersion of this fixed metric for which every point of the separating material circle $u=0$ stays within $.180$ of its corresponding terminal mother position. The labels and the positions of this circle may change in all three space directions within that bound. No assumption on the final diameter or curvature radius enters the contradiction.

Use horizontal coordinate $x$ along the initial left straight tail and vertical coordinate $z$ in the plane of the turn. In the terminal U the two tips have $x=-d_\sigma$, $y=0$, $z=0,-J$, where $d_\sigma=\sigma/2+\sqrt{R^2-\sigma^2/28}>.1049$. The reference circle $u=0$ lies in $z=-J/2$. On it $x\ge a+r-R$ and $|y|<.126$, where $a=(.78-\pi r-e)/2>.048$, $r=.212$, $R=.105$, $e=.016$, and $J/2\le r+e/2=.220$. The horizontal estimate follows by integrating the initial half-turn against the positive measure $du-r\,d\alpha$ and adding the smallest radial offset $-R$ at the midpoint. Thus $a+r-R+d_\sigma>.259$.

Take any unit direction $v$ with $-v_x>.968$. Relative to the mid-height $-J/2$, the lower of the two tip heights in this direction exceeds the largest height on the uncorrected separating circle by at least
$$
 .259(-v_x)-.126|v_y|-.220|v_z|
 >.259(.968)-.254(.251)>.186 .
$$
Here $.126^2+.220^2<.254^2$ and $1-.968^2<.251^2$. A displacement of norm at most $.180$ on the circle therefore leaves both tip heights strictly above it. The same statement holds if the sum of the maximum circle displacement and the maximum displacement of the two tips is at most $.180$. Both labelled tips lie in the interiors of the distinct material disks cut off by this circle; the two compact disks now each have a height maximum in their interiors. For almost every such $v$, both $v$ and $-v$ are regular values of the Gauss map. The corresponding height function is Morse. On the sphere it has at least two maxima, at least one minimum, and therefore at least one saddle by the index formula.

Choose a continuous unit normal $N$. A saddle contributing in direction $v$ has $N=v$ or $N=-v$ and $K<0$. By the Gauss-map area formula,
$$
\int_M(-K)_+\,dA =
\int_{S^2}\#\{p:K(p)<0,\ N(p)=w\}\,dw .
$$
The direction cap $-v_x>.968$ and its antipodal cap are disjoint. Integrating the saddle count over the first cap, with both possible orientations counted, gives $\int(-K)_+dA\ge2\pi(1-.968)=.064\pi>.06\pi$. This proves the assertion. Sard's theorem here applies to a $C^1$ map between two-dimensional manifolds; the area formula also counts multiplicities in the presence of self-contact.

The original 103-update family had a positive partition bounded by $.070$ and kept both tips, and its first proposal for a released upper-tail continuation had a $.100$ partition bound while keeping the same tips. Both bounded terminal families satisfy the exclusion. The initial strong metric itself permits spatial changes outside these classes. In the subsequent endpoint design one can move the center circle so that its convex hull contains a point of the straight segment between the two marked tips. Then no linear height function has both tips strictly above this particular circle. This removes the comparison on that circle, while the other material circles, the actual curvature distribution, all three metric coefficients and the full reach still require an actual solution.
