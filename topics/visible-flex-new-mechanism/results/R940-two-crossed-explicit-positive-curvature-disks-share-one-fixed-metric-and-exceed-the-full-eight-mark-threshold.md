# Two explicit positively curved disks with a common metric and a large marked motion

On the fixed Euclidean material disk $|\xi|\le q=27/500$, an explicit family of embeddings has the same first fundamental form for every positive parameter $\lambda\in[1/16,16]$. Two copies, with the relative placement below, have an eight-mark displacement of $1.4714576951\ldots$ after minimization over all Euclidean motions. At initial time the diameter of the convex hull of their inward tangent balls of radius $.484$ is strictly below $4.83$. This provides two genuinely deforming pieces for a closed realization. A connecting material annulus, its common metric and the normal tube of a whole closed body remain open.

## Physical map and curvature

Write $H=1/16$, $T=\operatorname{diag}(\lambda,\lambda^{-1})$, $c=\lambda+\lambda^{-1}$, $y=T\xi$, $z=\xi^T T\xi$, $e=1-|\xi|^2$ and $d=1-cz$. The horizontal and vertical components of $X$ are

$$
X_h=\frac{2}{H}\left[\left(1-\frac{|\xi|^2}{3}\right)\xi-\frac{2}{3}zT\xi\right],\qquad
X_z=\frac{4}{3Hc}\left(d^{3/2}-1\right).
$$

The roots are real on the entire closed material disk, with common lower bound $d\ge1-257q^2=.250588$. The identities $T^2+I=cT$ and $zT-yy^T=|\xi|^2I-\xi\xi^T$ give

$$
DX=\frac{2}{H}\binom{eI-2yy^T}{-2\sqrt d\,y^T},
\qquad
N=\left(\frac{2\sqrt d}{e}y,\ \frac{2d}{e}-1\right).
$$

In particular $I=(2/H)^2 e^2 |d\xi|^2$. With this choice of $N$, the second form is

$$
II=-\frac4H\left[\sqrt d\,T+\frac{c}{\sqrt d}yy^T\right].
$$

The matrix in brackets has determinant $1$ and trace $ce/\sqrt d$. For fixed $\lambda\ge1$ and $|\xi|$, $d$ is smallest on the strong axis. There the larger eigenvalue is $\lambda/\sqrt d$. The curvature maximum at that radius is therefore $H\lambda/(e^2\sqrt d)$. Exchanging axes handles $\lambda<1$. Over the full family, $K=H^2/e^4$ and $\max|\kappa|<2.009354<1/.484$. At the material pole the two principal curvatures have absolute values $H\lambda$ and $H/\lambda$. The pole is also distinguished by the unique minimum of $K$, so a varying unordered pair gives genuinely different disk images.

For injectivity, the vertical coordinate determines $z$. On its level ellipse the horizontal map is $\xi_i\mapsto(\frac2H)(1-|\xi|^2/3-\frac23 zT_{ii})\xi_i$. Its coefficients remain positive. Write $\xi=(\sqrt{z/\lambda}\cos\theta,\sqrt{z\lambda}\sin\theta)$ on one quadrant. The squared radius equals $z/\lambda+z(\lambda-1/\lambda)\sin^2\theta$. For $\lambda\ge1$, the first horizontal coordinate is strictly decreasing on the open quadrant, since both its positive factor and $\cos\theta$ decrease. The signs of the two physical coordinates distinguish quadrants. Exchanging axes proves the other half of the range. Both Cartesian derivatives at the pole have length $2/H$.

For a prescribed unit surface normal $\nu\ne-e_z$, set $\zeta=1+\nu_z$ and $J=[\zeta^2+c\,\nu_h^TT^{-1}\nu_h]^{1/2}$. Inverting the stereographic expression $y/\sqrt d=\nu_h/\zeta$ gives $\xi=T^{-1}\nu_h/J$, $\sqrt d=\zeta/J$ and $e=2\zeta/J^2$. Substitution into the physical coordinates gives the support function, in these Gauss coordinates,

$
X(\nu)\cdot\nu=\frac{4}{3Hc}\left(J-\frac{\zeta}{J}-\nu_z\right).
$

These formulas determine physical position via $X=\nabla_{S^2}h+h\nu$ and recover a prescribed cap jet in a normal-angle chart. Continuing toward the south normal can make a principal radius vanish; the truncated material domain above is the domain used for the curvature bound.

## Two copies and their eight marks

Use $X$ for the upper disk. The lower disk is $\mathcal OX+2he_z$ with $\mathcal O=R_z(\pi/2)\operatorname{diag}(1,1,-1)$ and outward normal $\mathcal ON$. Take $h=-1.908-.30t$ and $\lambda=16^{2t-1}$ on $0\le t\le1$. The material axes on both disks are fixed. Denote the two axis radii and vertical coordinates of the $\lambda=16$ disk by $(A_x,z_x)$ and $(A_y,z_y)$. At the other endpoint the two values exchange. Use the four signed material axis points on each disk with equal weights. Centering the two configurations cancels translation. Their horizontal covariance is a positive multiple of the identity, the horizontal-vertical entries vanish in opposite pairs, and the vertical covariance is positive. For the last sign, every upper mark lies above the centroid at height $h$ and every lower mark lies below it at both endpoints. The identity therefore realizes the optimal orthogonal alignment, including reflections. The root mean square displacement is

$$
\sqrt{(A_x-A_y)^2+(z_x-z_y)^2+.30^2}>1.47145769510145.
$$

This finite-set lower bound would exceed $.3D_0$ for a completion with $D_0\le4.83$. The noncongruence of individual disks does not yet certify noncongruence of two whole completed surfaces. Such a completion also needs an intrinsic or extrinsic identification of the disk.

## Continuous body bounds and numerical diagnostics

For each disk write $A=X-rN$, $B=X+rN$, $r=121/250$. Directed interval arithmetic covers all points of both disks and all times. It checks the four ordered point-to-center distances against $r$ and the two opposite-center distances against $2r$. The elementary horizontal scale factors remain positive for $X,A,B$ on the whole disk. Native sign reflections therefore reduce each minimum to one quadrant per disk. To maximize the distance of two $A$ centers for initial diameter, use opposite horizontal signs. To bound a cross-piece separation uniformly, use the shallowest mirror plane $h=-1.908$. All six inequalities are strict on the continuous domain. A separate $4519$-box cover proves $\operatorname{diam}(\operatorname{conv}(A_\mathrm{upper}\cup A_\mathrm{lower}))+2r<4.83$. The smallest certified squared margins are $.0026391$ for the six cross tests and $.0001278$ for that diameter inequality.

A further sufficient condition for escaping a two-ended tangent chase checks the maximum of four signed center distances against $4r$. Seven of eight intervals in $\max(\lambda,1/\lambda)$ pass the full cover with the shallowest placement. The last interval retained unresolved boxes. Direct minimization inside that interval gives about $-.017$ for the shallowest placement near $\max(\lambda,1/\lambda)=15.38$. The complete four-focus sufficient condition remains open for the stated clock. It is logically separate from the six proved cross-piece rolling inequalities.

For a within-disk rolling proof it suffices that each inward center $A_p$ support all the others in direction $N_p$. Indeed $(B_p-A_q)\cdot N_p\ge2r$ then gives both opposite-center orders and the ordinary inequalities by the triangle inequality. This support test reduces to a boundary target. At a fixed $p$, an interior maximum of $q\mapsto N_p\cdot A_q$ would have $N_q=\pm N_p$, since the inward parallel is regular. The positive sign forces $q=p$ by the explicit inverse Gauss map. At the negative sign the positive radii of curvature of the parallel give a strict local minimum. Thus the only candidate for a support violation has its other foot on the rim. Taking $q=q_0 n$ with first-quadrant unit $n$, every incoming chord has $p=q-\ell v$, $v=\cos\psi\,n+\sin\psi\,Jn$, $\ell=2q_0\cos\psi\,t$, $|\psi|\le\pi/2$, $0\le t\le1$. The normalized difference
$
\frac{(X_p-X_q)\cdot N_p}{\ell^2}-\frac r2\left|\frac{N_q-N_p}{\ell}\right|^2
$
has a finite limit at $\ell=0$. Four bounded variables cover both material feet and the continuous parameter $\lambda$. Here $q_0=27/500$ denotes the material radius.

The native physical evaluation used $41$ radii and $256$ angles at $33$ times. The initial sampled ball hull diameter was $4.7933198917$ and the smallest sampled cross-piece rolling margin was $.6536513364$. On this grid the within-disk center tests attained their tangent equalities to floating precision, and a smaller material grid gave zero deficit in the sampled short-chord tests. These are diagnostics for the self-pairs and the material path constraints. The endpoint margin in the all-time eight-mark estimate and the curvature upper bound were separately evaluated at 180-bit directed precision.

The physical source, exact polar-to-Cartesian jets and five full time slices are in commit `391b7f4af38fb156bc4a5985cad844a74aac247f`, run `47850334677`, job `146737019692`, artifact `16074327575` (7926503 bytes, SHA-256 `a00ba94a1ef965a961054bb1484ab7c4a752ad714d05fd583f7ee3835090867f`). The interval checker is commit `e68b507f855348d6af7398beab10c9c842598b6d`, blob `6255c4d1c58971e2184747f5afe2cab70e5be6b0`, run `47851311452`. It writes every unresolved box. The diameter and six cross-piece jobs are `146740441850` and `146740441899`.
