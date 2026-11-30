# R1208. A fixed open grip controls the whole image for every exact immersion of the R1206 metric, with both caps free

Let $F_*$ be the actual *initial*, negatively pre-bent R1206 embedding, with $q=-0.30$, and $g_*=(dF_*)^TdF_*$. Use R1206's closed grip $H=\{x\ge .95\}$, including its relatively open interior. Suppose $X$ is a $C^2$ isometric immersion of the entire material sphere for $g_*$ and $X=F_*$ pointwise on $H$. No positions, normals or second forms are prescribed on either cap or either rim. Then
$$
 \sup_{p\in S}|X(p)-F_*(p)|<.160,\qquad
 d_{\rm H}(X(S),F_*(S))<.160\le .080 D_*,\qquad D_*=\operatorname{diam}F_*(S)\ge2.       \tag{1}
$$
This applies separately to every time. Neither injectivity nor a quantitative lower bound on reach is necessary for the implication. In particular complete freedom on the two rims cannot produce the requested $.2D_*$ held amplitude for this fixed input in exact isometries. The argument uses actual positive-curvature regions attached to the grip on *both* shoulders, then controls the entire remaining region, which includes negative curvature. It gives no explicit lower bound on a general approximate metric error.

## 1. The initial surface, charts and signs

The auxiliary body $B$ has an upper and lower disk of radius $b$, the vertical cylinder $r=1$, $|z|\le .01$, and congruent rounded shoulders. On the upper quarter use true baseline arclength $v$, turning angle $\psi$ increasing from $0$ at the cylinder to $\pi/2$ at the disk, and $(r',z')=(-\sin\psi,\cos\psi)$. Write $R=.55$, $e=.0003$, $c=.01$ and $d=R\pi/2+e$. The rate is
$$
 \psi'(v)=R^{-1}Q(v/e)Q((d-v)/e),\quad
 Q(h)=10h^3-15h^4+6h^5
$$
with $Q$ clamped at zero and one. Thus $\psi'>0$ on every open quarter, and $\psi'=1/R$ away from its two end windows. Put $\delta=\pi/2-\psi$. The true radius is strictly increasing in $\delta$. As in R1206, $dv-R\,d\psi$ is a nonnegative measure of total mass $e$. It gives the circumscribed radius estimate
$$
 r\le 1-R+R\sin\delta+e,\qquad .4497\le b\le.45.
$$

The true marked immersion is
$$
 (x,y,z)\longmapsto (U(x),y,z+V(x)),\quad
 U'=\cos\theta,\quad V'=-\sin\theta,\quad
 \theta=-.30\,S(x).
$$
Here $S$ decreases from one to zero in $[-.03,.95]$ with $|S'|\le1/.97$. In particular $\theta'\ge0$, $\theta'\le .30/.97$, $-\sin .30\le\sin\theta\le0$, and $\cos\theta\ge\cos .30$. The map is smooth enough for the metric $g_*$ to be $C^2$ across all clamps on each of the open shoulder charts. Indeed the clamped $Q$ is $C^2$, the angle functions have at least three continuous derivatives, and the position primitives have at least four there. At the physical rim and cylinder only equality by continuity will be used.

On an open shoulder express the lower reference height over $(x,y)$ as $z=-Z+f(r)$ and the upper height as $z=Z-f(r)$. The same $f$, with $f(b)=0$, occurs at the two shoulders. Direct differentiation using the true profile yields
$$
 p=f_r=\cot\psi=\tan\delta,\quad f_{rr}=\psi'/\sin^3\psi>0.
$$
The world horizontal coordinates on the initial bent graph are $(U(x),y)$. For any of the reference heights $z=h(x,y)$ its new Hessian is the congruence, by $\operatorname{diag}(1/\cos\theta,1)$, of
$$
 D^2h+E\, e_x e_x^T,\qquad E={(\sin\theta\,h_x-1)\theta'\over\cos\theta}.           \tag{2}
$$
In particular
$$
 |E|\le .324+.096\,p.                                                              \tag{3}
$$
The numerical bound uses $.30/(.97\cos .30)<.324$ and $(.30/.97)\tan .30<.096$. The positive eigenvalues of $D^2f$ are $f_{rr}$ and $p/r$. The sign of the determinant of (2) is the true sign of the Gaussian curvature of the corresponding initial graph.

## 2. Two entire angular corridors and their rigid continuation

For **all** angular labels on either shoulder with $.24\le\delta<\pi/2$ one has
$$
 f_{rr}\ge p/r >.324+.096p.                                                        \tag{4}
$$
To prove the first bound it suffices to have $\psi' r\ge\sin^2\psi\cos\psi$. Away from the end windows, $\psi' r\ge .4497/.55>.81$ whereas $\max_\psi\sin^2\psi\cos\psi=2/(3\sqrt3)<.385$. At the initial easing window $0<v<e$, $\psi'$ is nondecreasing, $\psi\le v\psi'$, and $\sin^2\psi\cos\psi\le\psi^2\le \psi' v\psi $. Here $v\psi<.0003(\pi/2)<.4497\le r$. The terminal easing window is outside (4), since there $\delta\le e/R<.001$. For the second bound in (4), on $[.24,.4]$ the radius is at most $.45+.55\sin .4+.0003<.665$, so
$$
 p(1/r-.096)\ge \tan(.24)(1/.665-.096)>.343>.324 .
$$
On $[.4,\pi/2)$ use $r\le1$ and $\tan(.4)(1-.096)>.382>.324$. These estimates are strict with room at $\delta=.24$.

Consequently the whole connected outer annulus $.24<\delta<\pi/2$ on *each* shoulder has $K>0$, with the Hessian positive on the lower shoulder and negative on the upper. Both annuli meet the **interior** of the given grip. For example take the positive $x$-axis and a sufficiently small, strictly positive $v$ with $r(v)>.95$. These are ordinary shoulder points, with a two-dimensional neighborhood satisfying the strict grip inequality. The upper annulus continues on its inner side all the way to the upper cap. In fact, for $0<\delta\le.24$, $|h_x|\le\tan .24<.245$, and $\sin\theta\,h_x-1<0$. Thus $E\le0$ in (2). On the upper shoulder $D^2 h=-D^2f$ is negative definite at every such point. The entire upper open shoulder is one connected strictly positively curved set. No positive curvature of the cap, the cylinder or the full *lower* shoulder is being assumed.

We give the precise open-set continuation used here. Section 2 of R848 proves it by a planar divergence equation for two $C^2$ isometric immersions of the same $C^2$ metric on $K>0$. Its local proof is independent of the screw symmetry or coordinates used in the other sections of R848. At the boundary of a region of open agreement, the two Cartesian two-jets agree by continuity. For a fixed direction near the common normal (with its sign chosen locally), the material heights $u,\tilde u$ on a small coordinate disk have uniformly positive definite covariant Hessians. The Gauss equation gives for both
$$
 \det(g^{-1}\nabla^2u)=K(1-|du|_g^2).
$$
For $C^2$ immersions this is obtained also by local smooth approximation of their positions: metrics converge in $C^1$, the usual curvature expression in derivatives of the Christoffel symbols converges distributionally, and the Gauss determinants of the second forms converge in $C^0$. The curvature of the common target $C^2$ metric is continuous. Put $S_1=u+\tilde u$, $z=u-\tilde u$ and
$$
 A^{ij}=(\Delta_gS_1)g^{ij}-\nabla^i\nabla^jS_1 .
$$
Cofactor subtraction in dimension two and the distributional identity $\nabla_i A^{ij}=-K\nabla^jS_1$ give
$$
 \partial_i(\sqrt{\det g}\,A^{ij}\partial_j z)
 +3\sqrt{\det g}\,K g^{ij}\partial_i S_1\,\partial_j z=0 .
$$
The principal coefficients are continuous, bounded and uniformly elliptic on a smaller disk; the drift is bounded. In these circumstances planar divergence-form unique continuation (Alessandrini, Theorem 1.1, cited below) implies that $z=0$ on the disk when it is zero on a nonempty open subdisk. Three independent nearby world directions in the same normal cone give $X=F_*$ on that disk. Thus the open coincidence set is relatively closed in each connected $K>0$ component that it meets. This is the open-set result at $C^2$ regularity; the stronger curve-data theorem of Ghomi and Spruck is not needed. No global coplanarity, analyticity of a competing field, or fixed sign comparison at an unknown far endpoint is imposed. In particular the equality is with *the same marked spatial immersion*: the initial coincidence on the grip fixes all three world heights.

Applying this argument at fixed time shows that the entire upper shoulder and the lower outer annulus agree pointwise with $F_*$. By continuity so do the upper and lower cylinder interfaces, both bounding circles of the lower annulus, and the upper cap rim. No conclusion has yet been drawn about the rest of the lower disk or collar.

References for the local result: [R848, complete proof](R848-a-compulsory-positive-curvature-belt-excludes-the-short-screw-buffer-outer-lip.md), [G. Alessandrini, Strong unique continuation for general elliptic equations in 2D, Theorem 1.1](https://arxiv.org/pdf/1004.4527).

## 3. Exact determination of the cylinder and upper cap

For each fixed $(x,y)$ with $x^2+y^2=1$, the original cylinder line between $z=-c$ and $z=c$ is mapped by $F_*$ to a straight vertical segment of length $2c$. Its two endpoints have just been fixed separately by the two genuine shoulders. Exact isometry preserves the length of the entire marked segment and each of its subarcs. Equality with its endpoint chord forces the segment to be straight with its original arclength labeling; hence it is fixed pointwise.

On the upper cap, fix any $x\in[-b,b]$. Original labels $(x,y,Z)$ at that $x$ have images on the straight line with constant world coordinates $U(x)$ and $Z+V(x)$. The material arc from one rim to the other has length exactly its Euclidean chord and its two ends have been fixed by the upper shoulder. The same argument fixes the whole segment. The endpoints $x=\pm b$ are already among the fixed labels. Hence the complete upper disk is fixed with no imposed condition on that disk.

## 4. Two labeled comparison paths on every remaining crosscut

Let $r_*$ be the true radius at $\delta_* = .24$ on the lower shoulder, and $f_*=f(r_*)$. The whole circle there is already fixed. The original lower surface material inside it is a single disk (lower cap plus shallow rounded collar), given by the continuous graph
$$
 z=-Z+f(r),\quad 0\le r\le r_*,
$$
where $f$ is extended by zero for $r\le b$. The explicit profile gives
$$
 r_*<.582,\qquad 0\le f(r)\le f_*\le R(1-\cos .24)+e<.0161.                    \tag{5}
$$
For the height bound integrate $\cos\psi\,dv$ from $\pi/2-.24$ to $\pi/2$, first against $R\,d\psi$, then against the nonnegative remainder of mass at most $e$. At every point, including the actual rim, $|f_y|\le\tan .24<.245$.

Fix $|x|<r_*$ and put $Y=\sqrt{r_*^2-x^2}$. Let $A_-,A_+$ be the *actual fixed initial spatial images* of the end labels $(x,\pm Y,-Z+f_*)$. Their difference is $2Y e_y$. For a point on the crosscut labeled by $y\in[-Y,Y]$, write $P=X(x,y,-Z+f(r))$. Since $dx=0$, the R1206 initial metric on this whole material path is exactly $(1+f_y^2)\,dy^2$, even in the region where the initial cap is nonplanar and $\theta'\ne0$. Both pieces of the crosscut yield true distances
$$
 |P-A_-|\le \sec(.24)(y+Y),\qquad |P-A_+|\le\sec(.24)(Y-y).                      \tag{6}
$$
This step uses only lengths from the initial metric along those two *explicit* paths. It imposes no planarity on $X$ or on its rulings.

Set $\lambda=(y+Y)/(2Y)$ and $A=(1-\lambda)A_-+\lambda A_+$. The exact Euclidean barycenter identity reads
$$
 |P-A|^2=(1-\lambda)|P-A_-|^2+\lambda|P-A_+|^2
          -\lambda(1-\lambda)|A_+-A_-|^2 .
$$
Inserting (6) gives
$$
 |P-A|^2\le \tan^2(.24)(Y^2-y^2),\qquad
 |P-A|<.582(.245)<.143 .
$$
Meanwhile the *initial* point at the same label is $(U(x),y,-Z+V(x)+f(r))$, while $A=(U(x),y,-Z+V(x)+f_*)$. Their distance is at most $.0161$ by (5). Hence its full spatial displacement in any exact realization is less than $.1591<.160$. The two cut endpoints at $x=\pm r_*$ are fixed directly. This exhausts the unknown part of the closed surface.

For every current image point the very same material label now gives an initial image point within $.160$. Conversely, for every initial image point that label gives a current point within $.160$. The compact and continuous labeled estimate proves the full symmetric Hausdorff bound in (1). Finally the initial points originally labeled $(0,\pm1,0)$ on the equatorial cylinder retain their separation of two under $F_*$. This proves $D_*\ge2$ independently of any diameter optimizer.

## 5. Scope of the obstruction

R1206's explicit moving example still passes its analytic signed-tube, grip, chord, quotient-shape and held checks, and its two complete caps are intrinsically isometric to their initial selves. The two nonzero side errors prevent it from being a global isometry. The present result goes further: allowing arbitrary new spatial positions on both entire caps and along all rim traces, while retaining the same original metric and closed grip, cannot achieve the desired macroscopic motion through exact immersions. No bound here transfers open-set uniqueness to a sequence with only a uniform bound on Gram *values*. In particular (1) is not a numerical exclusion at one part per million. A new design that uses this type of bend must change a geometric hypothesis: moving the grip out of the two rigid components, inserting an actual intervening nonpositive-curvature region in the original metric, or giving the remaining crosscuts enough original length, for example. The proof supplies the labeled rim and length restrictions against which such a change can be tested.
