# A finite whole-image test for Hu's normalized disk and a directly marked carrier

**Proved conditional certificate.** Fix one actual parameter $q\ne0$ in Boyang Hu, *Smooth isometric bending of a closed sphere*, Proposition 2.3 and Theorem 10.3 (2026). All lengths below use a common scale. The described carrier has an open pointwise fixed grip, a complete-isometry group marker, and explicit diameter, tube and displacement tests. The estimates require no quantitative remainder for the first variation and no planar development computation. A permitted parameter satisfying all inequalities has yet to be exhibited. [Primary paper, §§2, 4, 7.6 and 10.4](https://hexagonmath.org/pdf/2611.00534v1)

## The normalization survives at finite amplitude

Write $D_R$ for the material disk extended through the outer flat collar, and normalize its height there to zero. Its metric is $g=e_2+w(r)^2dr^2$, where $e_2=dr^2+r^2d\theta^2$. Write $Z=h_w+qu_q$ and $F=(P,Z)$. Its planar development $P$ is an orientation-preserving diffeomorphism of the disk, equal to the identity on the outer collar. For an angle $\alpha$, $F_\alpha=\mathcal R_{-\alpha}F\mathcal R_\alpha=(P_\alpha,Z_\alpha)$. Each is an embedding of the same disk with the same metric.

Let $\nu$ be the signed measure realizing Hu's exact border functional $\ell_*u=\int g_*(r)u_2(r)\,dr$; use the cosine coefficient and its angular normalization as in the paper. Its radial support is compact in the active annulus. Put $r_\nu=\max_{\mathrm{supp}\nu}r$. The quarter rotation changes $\nu$ to $-\nu$, and radial heights pair to zero. Theorem 10.3(iii) gives $\ell_*u_q=1$ for this exact solution. Thus $\int(Z-Z_{\pi/2})\,d\nu=2q$, and for some $x\in{\rm supp}\nu$ the absolute material height difference is at least
$$
 m=2|q|/\|\nu\|_{\rm TV}.                                             \tag{1}
$$

Define
$$
 A=\int_0^R(\sqrt{1+w^2}-1)\,dr,\quad
 W=\sqrt{1+\|w\|_\infty^2},\qquad B_z=\sqrt{2RA+A^2}.
$$
For any straight segment in the disk parametrized by Euclidean arclength, its $g$-length exceeds its Euclidean length by at most $2A$. Indeed $|r'|\le1$, and convexity in $v\in[0,1]$ gives $\sqrt{1+w^2v^2}-1\le v(\sqrt{1+w^2}-1)$; radius is monotone on at most two subsegments. Take the ray from $P_\alpha(x)$ through $x$ and extend it past $x$ up to a fixed point $b\in\partial D_R$ (zero shift is immediate). Then $|P_\alpha(x)-b|=|P_\alpha(x)-x|+|x-b|\le{\rm length}_g[x,b]$. Consequently, uniformly in phase,
$$
 |P_\alpha(x)-x|\le 2A,\qquad {\rm Lip}_{e_2}(Z_\alpha)\le W.          \tag{2}
$$
The second bound follows from $dZ_\alpha^2\le g$ on the convex Euclidean disk. One may substitute any rigorously smaller common Lipschitz bound.

Compare the quarter-phase point over the material $x$ of (1) to any point over $y$ on the initial disk. Write $d_h,d_v$ for their actual horizontal and absolute vertical separations. For $x\ne y$, take the line directed from $y$ to $x$, with unit direction $n$ and fixed boundary ends $b_-,b_+$. Testing $P_{\pi/2}(x)$ against $b_+$ bounds the possible negative shift along $n$ by the metric length excess of $[x,b_+]$; testing $P_0(y)$ against $b_-$ bounds its positive shift by the excess of $[b_-,y]$. These intervals are disjoint parts of one full chord, so their excesses sum to at most $2A$. Consequently $|x-y|\le d_h+2A$, also true at $x=y$, and $m\le d_v+W(d_h+2A)$. At the same material point the identical two-support test, in the direction of the difference of the two actual planar images, gives $|P_{\pi/2}(x)-P_0(x)|\le2A$. Its distance to the entire initial disk is therefore at least
$$
 T_{\rm disk}=(m-2AW)/\sqrt{1+W^2}.                                   \tag{3}
$$

There is also a finite necessary bound. From $x$ go along its two material radial half-lines to opposite fixed outer points, passing through the pole for the inward half. These two intrinsic arclengths sum to $2(R+A)$. Its space distances to the same foci (separated by $2R$ in the outer plane) have sum at most $2(R+A)$. The corresponding prolate ellipsoid has transverse semi-axis $B_z$, so $|Z_\alpha|\le B_z$. The two actual graphs cover the same physical disk $D_R$; comparing at the same horizontal point gives whole-image Hausdorff distance at most $2B_z$ after common exterior mounting. Thus $2B_z\ge .05D$ is necessary, independent of the choice of the rim marker. In particular $|q|\le B_z\|\nu\|_{\rm TV}$.

## A stationary exterior with a uniquely marked bottom face

Choose a smooth strongly convex proper planar function $P_0$ whose unit sublevel is an oval $B$ containing $D_R$ strictly and having trivial planar rigid stabilizer. Such ovals and defining functions are constructed explicitly in [R520 §2](../../visible-flex-new-mechanism/results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md). Put $\chi(v)=\int_0^v e^{-1/s}ds$ for $v>0$, and zero for $v\le0$. For $h,L,\sigma>0$ use
$$
 K_0=\{(b,t):t^2-h^2+L\chi(P_0(b)-1)\le 0\},\qquad
 C=K_0+\overline B_\sigma(0).
$$
The smooth defining function is convex, proper and takes negative values; its zero level is regular. For $P_0>1$ its Hessian is positive definite. Hence $K_0$ has exactly its two plane faces $B\times\{\pm h\}$, with strictly positive Gaussian curvature off the two closed faces. Its outer parallel body $C$ has the same two plane faces translated vertically, smooth boundary, and principal curvature magnitudes at most $1/\sigma$. This follows directly by outer parallel transport on the smooth convex body. It contains the centered ball of radius $\sigma$ and $D_R\times[-h-\sigma,h+\sigma]$.

Replace the upper disk by $(P_\alpha,h+\sigma+Z_\alpha)$, directly on its flat collar. All other material points stay fixed, and the disk metric is independent of $\alpha$. The bounds below give embeddedness of this smooth closed sphere. Thereafter its unique largest connected open plane patch is the interior of the bottom face. The top planar component loses a disk of positive size since the active annulus has $K=ww'/(r(1+w^2)^2)$ and $w>0$ with only simple interior zeros of $w'$ in the Hu seed (preserved by Theorem 10.3(ii)); the component reaching the top face thus has strictly smaller area. The inner flat disk has area $\pi r_-^2<{\rm area}(B)$, and all other stationary patches have positive curvature. Any congruence between two images preserves the same bottom face. Its restriction to the bottom plane is the identity by the choice of $B$. Reflection across that plane is excluded when $2(h+\sigma)>B_z$ since the images then lie in its upper closed half-space and have points strictly above it. A nonidentity $\delta_{\rm hold}>0$ from (3) and (4) below now gives noncongruence, and compactness of $O(3)$ and boundedness of near-optimizing translations give strictly positive full Euclidean quotient. The fixed bottom grip has diameter $d_B={\rm diam}(B)$.

## Explicit closed-surface inequalities

Let
$$
 z_0=\inf_{D_R}\sqrt{1-|\nabla_g Z|_g^2}>0,\qquad
 k_0=\sup_{D_R}\frac{\|{\rm Hess}_g Z\|_{\rm op}}{\sqrt{1-|\nabla_g Z|_g^2}}.
$$
The same $z_0$ improves the factor $W$ in (3), including the term $2AW$: one may replace those occurrences of $W$ by
$$
 W_{\rm eff}=\sqrt{1-z_0^2}\min\{W,1/z_0\}.
$$
Indeed the material height Lipschitz constant is at most $W\sqrt{1-z_0^2}$. The physical graph over the convex disk has Lipschitz constant $M=\sqrt{1-z_0^2}/z_0$. The compared point over $y$ has physical horizontal distance at most $d_h+2A$ from the initial point over $x$, by (2). This gives the same argument with $M$ in place of $W$, in particular the lower bound $z_0m-2A\sqrt{1-z_0^2}$.

The upward normal has vertical component $\sqrt{1-|\nabla_g Z|_g^2}$, because vertical translation decomposes orthogonally into gradient and normal parts. The height Hessian is this normal component times the shape form. Thus $k_0$ bounds actual principal curvatures, independently of phase. For the full reach estimate one only needs
$$
 \rho<\sigma,\qquad \rho k_0<1,\qquad 2(h+\sigma)>B_z+2\rho.           \tag{4a}
$$
Indeed for $|s|\le\rho$, the parallel active disk $F+sN$ has differential $dF(I-sS)$ and its projection is a local diffeomorphism since the upward normal stays the same and has positive vertical component. On its horizontal outer collar the parallel projection is the identity. The disk degree is one over $D_R$, zero outside, so this parallel is a graph on precisely the same $D_R$, including its boundary. At fixed physical horizontal coordinate its height derivative in $s$ is $1/(p\cdot N)>0$. Thus the active normal tube is injective.

The full unmodified carrier's $s$-layer is the boundary of $K_0+\overline B_{\sigma+s}$, since $\sigma+s>0$. Its upper and lower faces are $B\times\{\pm(h+\sigma+s)\}$, and all side points project outside the interior of $B$ by the contained full cylinder over $B$. Over $D_R$, the untouched exterior therefore contributes only the bottom after the disk is mounted. Every signed active-layer point has height at least $h+\sigma-B_z-\rho$, greater by (4a) than the height of every bottom layer. Outside the closed disk only stationary normal fibers occur, already injective by the nested convex parallel bodies; on its boundary the upper fibers are precisely the common material seam. Hence all normal fibers of the full closed immersion are injective for $|s|\le\rho$. In particular the immersion is an embedding and any nearest point at distance less than $\rho$ is unique. This proof allows arbitrarily small positive vertical normal components in parts of the disk without spending an extra depth budget.

Within horizontal radius $R$, the stationary exterior consists only of the bottom face: the full cylinder lies in $C$, and the top disk is the one mounted. The quarter-phase point in (1) therefore has distance at least $\min(R-r_\nu-2A,\ 2(h+\sigma)-B_z)$ to the fixed exterior. Combining with (3), one obtains for the unregistered whole-image distance
$$
 \delta_{\rm hold}\ge
 T=\min\{T_{\rm disk},\,R-r_\nu-2A,\,2(h+\sigma)-B_z\}.                \tag{4}
$$
Each active point lies vertically within $B_z$ of a point of the original top disk. A pair of active points has horizontal separation at most $2R$ and vertical separation at most $2B_z$. All other pairs use at most one perturbed point. Thus a uniform diameter bound is
$$
 D_{\rm up}=\max\{\operatorname{diam} C+B_z,\ 2\sqrt{R^2+B_z^2}\}.
$$
The carrier size is explicit in its defining data: ${\rm diam}\,C={\rm diam}\,K_0+2\sigma$, and $K_0$ lies in the product of the planar sublevel $P_0\le1+\chi^{-1}(h^2/L)$ with $[-h,h]$. If that planar sublevel lies inside radius $R_s$, the entire mounted family lies in the cylinder of radius $R_s+\sigma$ and height $2(h+\sigma)+B_z$. One may take the smaller of the displayed bound and $\sqrt{4(R_s+\sigma)^2+(2(h+\sigma)+B_z)^2}$.

Consequently a single permissible Hu parameter and carrier satisfying the three tests (4a), $T\ge .05D_{\rm up}$, $\rho\ge .03D_{\rm up}$, and $d_B\ge .2D_{\rm up}$, would meet all the geometric and exact-family inequalities of the topic. The primary existence theorem gives an unspecified positive parameter range near zero. Neither it nor this reduction establishes a parameter passing the finite tests.

## One numerical target in radius-one units

Rescale the candidate to $R=1$. It is sufficient to find a permitted profile with
$$
 A\le .01,\quad z_0\ge .90,\quad k_0\le14.8,\quad
 r_\nu\le .86,\quad 2|q|/\|\nu\|_{\rm TV}\ge .135.                   \tag{5}
$$
These numbers are sufficient tests for a real profile. Choose an asymmetric oval containing the closed unit disk in its interior and contained in radius $1.015$; the small asymmetric perturbations in R520 permit this. Choose $h=.08,\sigma=.07,\rho=.067$ and take $L$ large enough that the indicated planar sublevel lies inside radius $1.02$. Then $B_z<.142,\ \sqrt{1-z_0^2}<.436$, with $\rho k_0\le .9916$ and $2(h+\sigma)=.30>.142+.134$. The cylinder bound gives $D_{\rm up}<\sqrt{4(1.09)^2+(.30+.142)^2}<2.225$. The physical form of (3) gives $T_{\rm disk}\ge .90\cdot.135-.02\cdot.436>.1127$, and the two exterior clearances are at least $.12$ and greater than $.158$. Thus $T>.05D_{\rm up}$, $\rho>.03D_{\rm up}$, and $d_B\ge2>.2D_{\rm up}$.

A single material sample of radius at most $.86$ with measured quarter-phase vertical difference at least $.135$ can replace the last two inequalities in (5), by applying (2) and (3) directly at that point. This variant also applies to any other globally developed rotational-metric disk with a fixed outer plane collar and the stated open-plane marker conditions.

For the normalization test in (5) one has a stronger necessary scale check. Write $\bar r_\nu=\int r|g_*|\,dr/\int |g_*|\,dr$. Integrating the angular coefficient $\int Z\cos(2\theta)\,d\theta$ by parts gives $ -\frac12\int Z_\theta\sin(2\theta)\,d\theta$. The sine and cosine have the same $L^1$ norm. Since $|Z_\theta|\le r\sqrt{1-z_0^2}$, it follows that $m\le\bar r_\nu\sqrt{1-z_0^2}$. Hence (5) forces $\bar r_\nu>.309$ in radius-one units. A border placed inside a right cone head of log-radius length $L>1.18$ cannot meet these normalization targets if the whole cone head lies between the border and the exterior radius. Hu §§6.2–6.3 allows arbitrarily long cone heads. A direct sample avoids the dependence on the border placement; its own radius is still at least $.135/((\pi/2)\sqrt{1-.9^2})>.197$.

Both ends of the active annulus are pointwise fixed under the Hu phase family. If $l_{\rm act}=\int_{r_-}^{r_+}\sqrt{1+w^2}\,dr$ is its meridional length, every moving point has a meridian to a fixed end of length at most $l_{\rm act}/2$. Such an endpoint belongs to the other entire image. In either direction this gives the independent necessary bound $\delta_{\rm hold}\le l_{\rm act}/2$, hence $l_{\rm act}\ge .1D$ for a qualifying construction.
