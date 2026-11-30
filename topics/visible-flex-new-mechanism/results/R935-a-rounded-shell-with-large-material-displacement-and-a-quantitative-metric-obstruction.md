# R935. A rounded closed shell with large material displacement, positive image change and a quantitative metric obstruction

Three of the four geometric requirements can hold on an explicit smooth family whose Gram error is forced to be large. The example below has reach above $.1D_0$, material displacement above $.3D_0$ against both components of the Euclidean group, and positive image displacement. A single pair of labels excludes relative Gram error below $.998$. The same pair excludes any sufficiently close family of qualified isometries, even allowing changes in its spatial field and reference metric.

## The convex shell before marking

Start with a horizontal disk of radius $b=4$. Turn from its outward radial tangent to a flat lower disk of the same radius by the meridian in the static-annulus construction, now with length $L=5$ and ramp fraction $d=.02$. Thus $\gamma'(v)=k\min\{v/d,1,(1-v)/d\}$, $k=\pi/(1-d)$ and $(r',z')=L(\cos\gamma,-\sin\gamma)$. The top is at $0$ and the bottom is at $z_b<0$. If $A=kd/2<.033$, integration across the half turn gives
$$
 r<4+5(d/2+1/k+dA^2/12)<5.62,\qquad
 1.53<-z_b/2<5(dA+1/k)<1.58 .
$$
The first lower inequality follows from $5\cos(A)/k>1.53$. A ball about $(0,0,z_b/2)$ of radius $5.85$ thus contains the whole body, with room for the height changes below.

The outward side normal is $(\sin\gamma\,e_r,\cos\gamma)$. Put $\rho=L/k>1.55$. The inward parallel meridian has radial coordinate $r-\rho\sin\gamma>0$, height $z-\rho\cos\gamma$, and velocity $(L-\rho\gamma')(\cos\gamma,-\sin\gamma)$. This speed is nonnegative. Where it vanishes on the middle arc the parallel meridian gives one supporting corner with the original interval of outward normals. At either end it meets the corresponding inward-shifted planar disk. Its fixed-sign turning and the monotone descent give a convex core of revolution: each tangent line to the meridian supports its bounded cross-section, and a half-plane support in the meridian yields the supporting plane after revolution since the radial component of the normal is nonnegative. At every normal the original shell is a support point of this core plus the ball of radius $\rho$; this also holds along the two disk faces. Hence the original solid is that Minkowski sum. It has an interior tangent ball of radius $\rho$ everywhere and has the exterior balls by convexity. Its boundary has reach at least $\rho$.

## A physical lid and its material angles

On the top disk write $r,p$ for material polar coordinates. Choose a clipped quintic $S(t)=10t^3-15t^4+6t^5$ on $0<t<1$ with constant extensions $0,1$. Put
$$
s(r)=.7\,S((r-3)/.7)\,[1-S((r-3.9)/.08)],\qquad
e^{iP}=\frac{e^{ip}+s(r)}{1+s(r)e^{ip}} .
$$
This is a degree-one periodic diffeomorphism on each circle since $P_p=(1-s^2)/|1+s e^{ip}|^2>0$. It is the identity near the top centre and the outer seam. From $x=r(\cos P,\sin P)$ make the horizontal change $x_1\mapsto x_1+(\cos\theta-1)\zeta(r)x_1$, with $\theta=1/400$ and $\zeta=1-S((r-.10)/.22)$. Its distance in derivative norm from the identity is at most $(1-\cos\theta)(1+.32(15/8)/.22)<.00002$. This plane map is a global diffeomorphism and fixes all points of radius at least $.32$. Call the two resulting physical coordinates $X,Y$.

Above this whole disk use the actual graph
$$
u(X,Y)=-\tan\theta\,X[1-S((R-.10)/.30)]
       +.001\,64t^3(1-t)^3,\qquad R=\sqrt{X^2+Y^2},
$$
where $t=(R-.60)/3.38$ on $.60<R<3.98$ and the second term is zero elsewhere. Thus a full inner disk of material radius $.08$ is exactly rigidly tilted, and the physical return to the exterior is open and planar. The projected rim and the two surrounding collars agree in position and both derivative orders.

Use four disjoint marks on the lower disk with the centres, support radii and exponents of the static-annulus construction. Use height $10^{-6}$ at the first three and $2\cdot10^{-6}$ at the fourth; write their combined height as $v$. On the top the family at $\beta$ is $Q_\beta F_0(r,p-\beta)$ and on the side and bottom every material coordinate stays fixed. The mark centres are physically affinely independent and each has a different local $C^{2,\alpha}$ regularity exponent. Thus any congruence between two images fixes the four centres and is the identity. An embedded surface cannot contain open planar disks of uncountably many different unoriented normals, since these open patches would be disjoint in a second countable space. Some phase therefore has positive image discrepancy. Registering by $Q_{-\beta}$ gives its upper bound $2\cdot10^{-6}$.

## Reach throughout the motion

A vertical ambient perturbation of the unmarked shell has height $\chi(z)u_\beta(X,Y)+(1-\chi(z))v(X,Y)$, where $u_\beta$ is the rotated graph and $\chi(z)=S((z-z_b/2+1)/2)$. Its transition occurs strictly between the two plane faces; the actual stationary side has radius at least $4$ and is outside every height support. The derivatives of $\chi$ have absolute bounds $1$ and $1.5$.

Here are explicit whole-plane derivative bounds. The radial cutoff of the tilted term has gradient at most $6.25$ and Hessian operator norm below $65$: its two radial-frame eigenvalues are the radial second derivative and the first derivative divided by $R\ge .10$. For that term the height, gradient and Hessian are bounded by $.4\tan\theta$, $3.5\tan\theta$, $39\tan\theta$. For the other term use $|[64t^3(1-t)^3]'|\le12$ and $|[64t^3(1-t)^3]''|\le120$; the radial support starts at $.60$. It contributes at most $.001$, $.0036$ and $.011$ respectively, and its support is disjoint from the tilted graph. For each bottom profile $f(s)=(1-s)^5(1+s^{1+\alpha/2})$, $0\le s\le1$, direct differentiation gives $|f'|\le12$, $|s f''|\le60$. The marks with support radius at least $.17$ have Hessian at most $264(2\cdot10^{-6})/.17^2<.019$ and gradient below $.0003$. Every height above is at most $.0011$ in absolute value. Combining the derivative bounds gives $\|DU\|<.012$ and $\|D^2U\|<.12$ for the full vector displacement $U$. For instance its mixed height derivatives use the sum of the top and bottom gradient bounds, and its $zz$ entry is at most $1.5$ times the sum of the maximum heights.

For two old points $A,B$, the new unit normal annihilates the image of the old tangent plane under $I+DU(A)$. The old two-sided tangent ball bound and Taylor's theorem give
$$
2|n_{\rm new}\cdot(F(B)-F(A))|\le ((1+.012)/1.55+.12)|B-A|^2.
$$
The new chord is at least $(1-.012)|B-A|$. Thus the new radius in both ordered tangent-ball inequalities exceeds $(1-.012)^2/((1+.012)/1.55+.12)>1.17$ at every phase. The near-identity ambient map is injective, and these global inequalities give the same lower bound on reach by uniqueness of the nearest point in its open tube. Since the three-dimensional ball used above still encloses the perturbed shell, $D_0<11.70$.

## The pair that separates material displacement from common-metric accuracy

Take $r_*=3.8$, $p_*=\pi/2$. Put $C=1.4/1.49$ and $T=.51/1.49$. At zero and half turn its horizontal positions are $(r_*C,r_*T)$ and $(-r_*C,r_*T)$; the height is the same, at most $.001$. Its vertical projection lies in the convex hull of the stationary outer rim, so a rigid registration with uniform error $e$ moves this projection by at most $e$. The height correction costs at most $.002$ in this comparison. The resulting bound for both rigid components is
$$
\delta_{\rm mat}\ge r_*C-.001>3.51>.3D_0 .
$$

Now fix as a second material label the stationary rim point $(4C,4T,0)$. Its initial distance to the chosen moving label is less than $.201$. Its half-turn distance is greater than $2r_*C-.201>6.9$. Both phases have reach at least $.8$. The shared-chord inequality gives $\gamma=\sqrt{(1+\eta)/(1-\eta)}>6.9/[1.6\arcsin(.201/1.6)]>33$ if the two pullbacks were within relative error $\eta<1$ of one material. Consequently $\eta>.998$. The estimate uses a genuine pair of fixed labels, irrespective of how a candidate reference metric is chosen.

Even a family within uniform position error $.6$ of this example on those two phases cannot qualify if it preserves the stationary rim and has reach at least $.1D_0$. That rim gives $D_0\ge8$. The same two short-leg points are at distance at most $1.401<1.6$, while the long leg has length above $5.7$. Even the bound $1.6\cdot\pi/2$ on its comparison intrinsic distance rules out $\eta=10^{-6}$. This example isolates the size of the spatial change required to repair a large angular label shift in a thin neighbourhood of a stationary seam.
