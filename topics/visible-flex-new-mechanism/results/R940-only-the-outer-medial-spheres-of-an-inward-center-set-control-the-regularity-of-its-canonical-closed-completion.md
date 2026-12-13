# The outer medial spheres of an inward-center set control the full tube of a canonical completion

Let $A\subset\mathbb R^3$ be compact and nonempty. Include all prescribed inward centers $p-RN_p$ in $A$. Every prescribed outward center $p+RN_p$ must have distance at least $2R$ from $A$. Extra inward centers are allowed. For $y\in\mathbb R^3$ put $d=d_A(y)$, and let $C(y)$ be its compact set of closest centers in $A$. Let $b(C)$ denote the radius of the smallest enclosing Euclidean ball of a compact set.

Fix $0<r<R$. Assume that at every $y$ with
$$
             \sqrt2 R\le d<\sqrt{2R^2+2r^2}
$$
one has $d^2+b(C(y))^2<4R^2$. Then a canonical compact $C^{1,1}$ boundary through the prescribed feet, with the prescribed normals, has **reach at least $r$**. Its enclosed set contains the union of all open $R$-balls centered in $A$ and is contained in $\operatorname{conv}(A)+\overline B_R$. In particular its diameter is at most $\operatorname{diam}(A)+2R$. All the data on any connected prescribed surface patch lie on the same connected component.

For example, if all nearest-center sets in the shell $\sqrt2R\le d<2R$ have diameter at most $D<4R/\sqrt3$, one obtains
$$
               \mathrm{reach}\ \ge\ \sqrt{R^2-3D^2/16}.
$$
One needs to control only empty spheres in the indicated outer shell whose contact sets are sufficiently spread. Volumes far from that shell impose no covering condition. At $R=.87$, a lower bound of .86578 allows contact diameter .1976. The bounds below characterize the minimum zero-level gradient of this particular construction. The geometric reach can be larger.

## Dual form of the sharp gradient extension

Write $u(x)=\min(R/2,-R/2+d_A(x)^2/(2R))$. Take the greatest convex minorant of $u+|x|^2/(2R)$ and subtract $|x|^2/(2R)$, obtaining $F$ from the [signed-center extension](R940-the-two-signed-center-sets-have-an-optimal-gradient-extension-and-their-second-moments-constrain-every-closed-tube.md). The opposite-center separation gives the lower Taylor obstacles for the prescribed jets. The upper obstacles use $A$. Thus $F(p)=0$, $\nabla F(p)=N_p$ and $\operatorname{Lip}(\nabla F)\le 1/R$.

There is also the explicit formula
$$
 F(x)=\sup_y\left\{-\frac{|x-y|^2}{2R}
       +\min\left(\frac R2,-\frac R2+\frac{d_A(y)^2}{4R}\right)\right\}.
$$
Indeed the function before convex minorization is the infimum of $R/2+|x|^2/(2R)$ and the quadratics $-R/2+(|x-a|^2+|x|^2)/(2R)$ for $a\in A$. Their conjugates, maximized over this list, give $R|v|^2/2+\max(-R/2,R/2-d_A(Rv)^2/(4R))$. Conjugating again and setting $y=Rv$ gives the formula. The maximizer is unique since the conjugates have a common positive lower Hessian bound and hence have strongly convex supremum. The envelope derivative is $\nabla F(x)=(y-x)/R$.

The upper obstacle ensures $F<0$ on the open balls of radius $R$ centered in $A$. Outside $\operatorname{conv}(A)+\overline B_R$ choose the outer projection normal to $\operatorname{conv}(A)$ and take $y$ a distance slightly less than $R$ farther along that direction from $x$. Then $d_A(y)>2R$, giving $F(x)>0$. This also proves compactness of the zero set.

## Exactly which empty spheres can lower the gradient

At $F(x)=0$, use the unique maximizer $y$. If $d_A(y)\ge2R$, the formula gives $|y-x|=R$. Otherwise it gives
$$
     2|y-x|^2=d^2-2R^2 .
$$
The subgradient condition on the active set gives $x=(y+\bar a)/2$ with $\bar a$ in the convex hull of $C(y)$. This follows directly from the conjugate's active quadratic gradients $(y+a)/2$. Conversely, every choice of such a barycenter at $d<2R$ gives this same maximizing $y$ for the corresponding $x$, by convex duality. Write $V$ for the variance of a representing probability measure on $C(y)$. Since every supported center has distance $d$ from $y$,
$$
   V=d^2-|y-\bar a|^2,\qquad
   F(x)=0\ \Longleftrightarrow\ V=4R^2-d^2,\qquad
   R^2|\nabla F(x)|^2=R^2-V/2 \quad(F(x)=0).
$$
The attainable variances form the whole interval $[0,b(C(y))^2]$. The upper bound follows by centering at a smallest enclosing ball's center. That ball's contact points have its center in their convex hull by the separating hyperplane theorem. A probability supported there attains the squared radius, and taking continuous mixtures with a point mass fills the interval. Thus the condition in the statement rules out exactly the zero points with $R|\nabla F|<r$. Jung's dimension-three inequality gives $b(C)^2\le 3D^2/8$ and the diameter corollary. It also follows directly by representing the enclosing ball's center by at most four boundary points with weights $w_i$: its squared radius is half the average squared pair distance, at most $D^2(1-\sum w_i^2)/2\le3D^2/8$.

The nonzero gradient gives a compact embedded $C^{1,1}$ level surface, oriented by $\nabla F$. For any two zero points Taylor's inequality implies the ordered chord bound $2r|N_x\cdot(x'-x)|\le |x'-x|^2$. Accordingly its reach is at least $r$, including separation between different components.

## Finite and moving tests

For finite $A$ the nearest set is constant on the relative interior of each Voronoi face, including lower-dimensional faces where several centers tie. The distance $d$ there is the distance to any one of those centers. It ranges over an interval by connectedness. Testing this interval against $2R^2\le d^2<2R^2+2r^2$ and $d^2+b(C)^2\ge4R^2$ therefore gives a finite face test, with strict face endpoints or their adjacent lower-dimensional faces treated explicitly. The condition is stronger than necessary for a chosen component if another component has the only small gradients.

A finite outer approximation can test a smooth physical $A$ without replacing its original prescribed continuum. For a spatial cell of radius $\delta$ with center $y_0$, take a finite $\eta$-net $a_i\in A$ and set $d_0=\min_i|a_i-y_0|$. Throughout the cell $d_A(y)\in[d_0-\eta-\delta,d_0+\delta]$. A closest center lies within $\eta$ of a net point satisfying $|a_i-y_0|\le d_0+\eta+2\delta$. Any ball containing these candidate points, enlarged by $\eta$, contains the entire true nearest set. Use the upper squared radius and the upper $d^2$ to discard inactive cells. Bounds uniform over a time interval can replace the static values.

If $A_t$ varies in Hausdorff distance continuously in a common bounded region, then $F_t$ varies continuously locally uniformly by the dual formula. Uniform spatial Lipschitz gradient bounds upgrade this convergence to local $C^1$. A common strict regular-level margin yields a continuous isotopy of compact level components through the prescribed material. Smooth approximation or a separately chosen $C^2$ registration with strict numerical slack is still needed for the problem's smooth category. The construction supplies no common metric on the free material. Those two further tasks must be addressed on the same completed movie.
