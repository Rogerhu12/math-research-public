# Releasing the entire cylindrical waist without changing the retimed metric

On the actual retimed material, the open waist has metric $dz^2+R_0^2dp^2$, with $R_0=33/40$ and one physically registered angular label $p$ of period $2\pi$. The two marked held disks occupy the opposite ends; the cylindrical waist is free. The previous experiments prescribed its spatial section up to translation. This construction varies that complete section while retaining its tensor, the two held disks, and the same frozen central, turning and flat metrics. A fixed choice of spatial parameters defines a single family through the actual phase range.

## 1. Equal-perimeter sections in a fixed material coordinate

Let $n(\theta)=(\cos\theta,\sin\theta)$ and $t(\theta)=(-\sin\theta,\cos\theta)$. Choose a support function
$$h(\theta)=R_0+\sum_{j=2}^J [a_j\cos(j\theta)+b_j\sin(j\theta)],\qquad r=h+h''>0.$$
A center translation is specified independently. The plane curve $X=hn+h't$ has derivative $X_\theta=rt$. The strict positive radius gives a closed embedded strictly convex curve: for a fixed normal $n(\theta_0)$ the derivative of $n(\theta_0)\cdot X(\theta)$ is $r(\theta)\sin(\theta_0-\theta)$, so that projection has one maximum at $\theta_0$. Each point is the unique support point for its own normal. The perimeter is exactly $2\pi R_0$.

Write $u_j=(1-j^2)a_j$ and $v_j=(1-j^2)b_j$. Define the strictly increasing full lift
$$P(\theta)=\theta+R_0^{-1}\sum_j\frac{u_j\sin(j\theta)+v_j(1-\cos(j\theta))}{j}.$$
Allow an angular origin $\lambda$ and solve $P(\theta)=p+\lambda$. The coordinates $X_p=R_0t$ and $X_{pp}=-(R_0^2/r)n$ follow directly. Thus the complete cylinder $(X(p),z)$ has its original metric at every angle, for every admissible choice of all the amplitudes and of $\lambda$. Its circumferential principal curvature has absolute value $1/r$. The original section has $a_2=\eta/2$, $a_3=b_3=\eta/4$, and $\eta=1/80$. Its old registration has $\lambda=0$.

For a variation at fixed $p$, compute $\dot\theta=(R_0/r)(\dot\lambda-\dot P|_\theta)$. Brackets below mark coefficient variations at fixed normal angle. Then
$$
\dot X=[\dot h]n+([\dot h']+r\dot\theta)t,\quad
\dot X_p=-R_0\dot\theta n,\quad
\dot X_{pp}=\frac{R_0^2}{r^2}([\dot r]+r'\dot\theta)n-\frac{R_0^2}{r}\dot\theta t .
$$
The complete shared lower ring, the open pieces above it and the reflected part below it use these same derivatives. In the interior one may multiply the difference between two registered sections by a scalar cutoff of the material coordinate $y$ which is one with zero first and second derivatives at the waist interface, and zero with those derivatives before the opposite collar. Its two radial derivatives and the mixed radial-angular term come from the same Cartesian position field. Consequently no curvature or seam evaluation can continue using the old exterior open cylinder after changing the new core. The program constructs the common ring once, attaches both complete halves and rechecks all six registered joins with the changed lower port.

## 2. Odd modes can alter the half-turn while every planar width is unchanged

For the compact convex cross-section $K$ with center $c$, its support is $c\cdot n+h(\theta)$. Its width in direction $n$ is $h(\theta)+h(\theta+\pi)$, so varying only odd $j$ preserves every directional width and the cross-section diameter. Its support difference from its rotation by $\pi$ is
$$2c\cdot n+2\sum_{j\ \mathrm{odd}}(a_j\cos j\theta+b_j\sin j\theta).$$
For convex solids in the plane the supremum of the absolute support difference equals their Hausdorff distance. Indeed, the support inequalities in both directions are equivalent to mutual inclusion in the other's closed Euclidean $d$-neighborhood by the separating-line theorem. For convex boundaries the same equality also holds in this comparison of a single body and its rotated copy: the maxima of their support differences give boundary witnesses; an interior point of one body on the other boundary is within the same bound by following the latter's outward normal to the first boundary. This planar calculation supplies a direction to try on the marked closed surface. The actual three-dimensional whole-image distance can be smaller when a neighboring height offers a closer point.

At a fixed orientation the indicated odd-mode support difference is affine in the radius amplitudes. To select a trial the solver can maximize it subject to $r\ge r_{\rm req}$. For a mesh of $N$ evenly spaced normal angles, any point is within $\pi/N$ of a node. The derivative satisfies $|r'|\le\sum j\sqrt{u_j^2+v_j^2}$. For fixed starting amplitudes and unknown increments, adding $\sum j(|\delta u_j|+|\delta v_j|)$ bounds the changed derivative. Requiring all node radii to exceed the chosen threshold plus this bound times $\pi/N$ gives a convex finite sufficient condition in exact arithmetic. The actual binary computation records the tested lower bound and its floating-point status. The trial endpoint still needs the true whole-shell reference diameter and the complete bounds on both normal signs. Waist width preservation supplies no global diameter bound for the new shell.

The new supports enlarge the admissible Cauchy data. The earlier negative-curvature comparison derived from a particular open waist can only be applied after substituting the changed curvature-radius bounds. The two fixed marked disks and their guaranteed lower bound on reference diameter remain actual constraints. A measured improvement must be assessed jointly on the central tensor, seams, curvature, all signed normal-ball partners and the complete opposite-phase image. It can be tested on the same material at any refinement.

## 4. Selecting the actual phase of macroscopic motion

Write the complete image at angle $\beta$ as $\Sigma_\beta=Q_{-\beta}A\cup C$, where $A$ is the moving image at phase zero and $C$ is the union of the two fixed disks. This identity concerns point sets. It follows by taking every material angle in the actual rule $Q_{-\beta}X(y,p+\beta)$, including both reflected halves. A single material point is still differentiated at its own prescribed label.

For a compact set $S$ let $h_S(v)=\max_{X\in S}v\cdot X$. The support of the whole body is
$$h_{\Sigma_\beta}(v)=\max\{h_A(Q_\beta v),h_C(v)\}.$$
Two compact sets have Hausdorff distance at least the absolute difference of their supports in any unit direction. In the horizontal plane let $r_+$ be the maximum distance to the axis among projections of $A$, and $r_-$ the minimum directional support of its projected convex hull. If all cap projections lie inside the centered disk of radius $r_-$, the largest horizontal support difference achieved on $0\le\beta\le\pi$ is exactly $r_+-r_-$. Choose directions attaining the largest and smallest supports. One ordering of their angular difference belongs to this half turn. At that angle the two supports are attained along the same spatial direction. The upper bound follows because every support lies in the same interval. More generally the displayed support formula includes the actual static projections in each tested oblique direction.

Support relates to the convex hull, and a nonconvex surface can move farther than its support witness shows. For the finite search these directions only select additional phases. All original phases, including the half turn, are retained. At each new phase the program builds the registered closed mesh from its actual position function. For either order the nearest target vertex bounds above the distance from each source vertex to the complete target triangulation. A phase whose largest such bound exceeds the best attained distance is tested with its complete target triangles. The selected phase, order, source material vertex, closest triangle, barycentric coordinates and original half-turn result are saved. The two ball-center tests at that same source use the original phase-zero diameter for the required radius and displacement, and the target phase's own diameter for its interior span bound. The recorded distances from source vertices are lower bounds for the Hausdorff distance between those two finite surfaces. The true smooth surfaces require their own spatial error bounds.

In the continuous model there is also a direct expression permitting tests away from the half turn. For $\beta$ fixed, the two directed distances are the respective suprema over $P\in A$ of
$$\min\{\operatorname{dist}(Q_{-\beta}P,A),\operatorname{dist}(Q_{-\beta}P,C)\},
\qquad
\min\{\operatorname{dist}(Q_\beta P,A),\operatorname{dist}(P,C)\}.$$
Every point of $C$ is present in both images. Rotation leaves ordinary distance invariant, which gives the second formula. With $R=\max_{P\in A}|P_{xy}|$, a change in angle by $d$ changes either complete image in Hausdorff distance by at most $2R\sin(|d|/2)$ for $|d|\le\pi$. This estimate can control the unsampled time intervals after obtaining bounds on the spatial meshes.
