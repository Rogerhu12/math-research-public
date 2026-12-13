# A rounded twisted box with true initial diameter and two-sided tube

**Proved.** A target shell for connecting rotating rigid ends has a two-sided normal tube of radius at least $1.01$ for the full angular range below. Its diameter at the initial twist is strictly less than $9.79910$. This gives room for a smooth connecting surface inside the reach budget. The shell itself has $C^{1,1}$ joins and we impose no metric assertion on its sides.

Use
$$
  a=2.22,\quad H=2.54,\quad b=1.01,\quad k=1.10,\quad B=b+k,\quad w=.19 .
$$
Write the horizontal coordinates as $(x,z)$ and the axial coordinate as $y$. Let $Q_\theta(x,z)=(x\cos\theta-z\sin\theta,x\sin\theta+z\cos\theta)$. For $|r|\le w$ take
$$
  K_r=\{(Q_{ry}(x,z),y): |x|\le a,\ -B\le z\le-b,\ |y|\le H\},
  \qquad S_r=\{p:\operatorname{dist}(p,K_r)=b\}.
$$

## A tube bound that also applies at the corners

Put $L=\sqrt{a^2+B^2}$ and $\kappa=w+Lw^2<.301$. Let $P$ be the unwrapping map $(u,y)\mapsto(Q_{-ry}u,y)$. At $p\in K_r$ use a unit normal $n=DP(p)^t\lambda$ with $\lambda$ in the ordinary outward normal cone of the untwisted box. This includes every nearest-point direction, by differentiating along the image under $P^{-1}$ of each straight segment in the box starting at $P(p)$. The horizontal part of $\lambda$ has norm at most one since the horizontal block is orthogonal. For $q\in K_r$ the horizontal radius along the physical chord from $p$ to $q$ is at most $L$. With $\Delta=q-p$, the axial second derivative of $P$ is zero and its horizontal second derivative along that chord has norm at most
$$
          2w|\Delta_y|\,|\Delta_u|+Lw^2|\Delta_y|^2\le\kappa|\Delta|^2 .
$$
Taylor's formula and $\lambda\cdot(P(q)-P(p))\le0$ give $n\cdot\Delta\le\kappa|\Delta|^2/2$. Consequently $p$ is the unique closest point of $K_r$ to $p+sn$ for every $0<s<1/\kappa$. Every point of positive distance less than $1/\kappa$ is of this form by compactness.

The distance function is $C^{1,1}$ on closed subannuli of this open distance range. Indeed, for two such points $p+sn,q+tm$ of distance at most $d<1/\kappa$ the two normal inequalities imply
$$
    ((p+sn)-(q+tm))\cdot(p-q)\ge (1-d\kappa)|p-q|^2.
$$
This bounds the projection Lipschitz constant. Comparing the squared distances to the old and new feet gives differentiability of squared distance with gradient twice the projection residual. The implicit function theorem now gives the regular level. It is the boundary of the parallel body $K_r+\overline B_b$. It is a topological sphere as well. The unit normal cone bundle is homeomorphic to the analogous bundle of the box by applying $P$ and normalizing $DP^{-t}n$. That bundle maps bijectively and continuously to the boundary of the convex rounded box by adding $b$ times its unit normal, and the twisted bundle similarly maps onto $S_r$. Both inverse maps are continuous by compactness.

A point at distance less than $\min(b,1/\kappa-b)$ from $S_r$ is in the preceding open annulus, with coordinates $p+sn$. Its distance to $S_r$ equals $|s-b|$ by the distance-function Lipschitz bound and the candidate $p+bn$. A second nearest point on the regular level would give another normal representation in the same annulus and hence the same foot and direction. This proves
$$
                   \operatorname{reach}(S_r)\ge\min(b,1/\kappa-b)=1.01 .
$$

## True diameter of the moving shell

For these parameters and $.185\le |r|\le .19$,
$$
 D(r)=\operatorname{diam} S_r
   =2b+2\sqrt{H^2+(a\cos(|r|H)+B\sin(|r|H))^2}.                  \tag{1}
$$
Indeed the addition of the ball increases the diameter by $2b$, attained by extending a longest chord in both directions. To maximize the core distance with axial difference $d$ fixed, maximize a separately convex squared distance on the two rectangles, hence use corners. Rotate to the mean frame and put $\theta=|r|d/2$. The horizontal difference has maximum squared norm
$$
 (2a\cos\theta+(Z_1+Z_2)\sin\theta)^2+(Z_1-Z_2)^2\cos^2\theta,
 \quad Z_i\in\{b,B\},
$$
for each choice of the depths. The opposite $x$ signs giving the addition in the first term maximize both the quadratic contribution, since $\cos 2\theta>0$, and the linear contributions. Adding $d^2$ gives an increasing function of $d$ up to $2H$. In fact $2a\tan(wH)<2.33< B+b$ and $k^2w^2/4<1$, so this follows by differentiation for the mixed and deeper cases. For the two shallow corners one may first replace them by the deeper pair, without decreasing the distance.

At $d=2H$ the mixed-depth case can dominate at very small twist. In the stated window
$$
 4a\cos\theta\sin\theta+(3B+b)\sin^2\theta-k\cos^2\theta>0
$$
at $\theta=|r|H$. Multiplying by $k$ gives the gain of the deeper pair over the mixed pair, proving (1) in the stated window. For all smaller twists the coarse bound $2b+2\sqrt{H^2+L^2}<9.978$ still applies.

Substitution gives
$$
 9.799098<D(-.19)<9.799099,\qquad 9.782617<D(.185)<9.782618 .
$$
These inequalities can be checked by bounding sine and cosine on the two positive arguments by consecutive partial sums through powers 14 and 16 for cosine, 13 and 15 for sine, then squaring the positive bounds. In particular the two shell images have rigid Hausdorff separation greater than .00824 by the diameter difference. The maximizing initial chord uses the two bottom corners at opposite ends. The horizontal component of each extension direction in the end frame is proportional to $(\pm\cos(wH),-\sin(wH))$ with the appropriate outward sign. Its axial to horizontal ratio is $H/(a\cos(wH)+B\sin(wH))>.86$, exceeding $w|B\cos(wH)-a\sin(wH)|$. Thus these extreme points lie strictly in the angular range of rigid end caps even if the normal condition is imposed for both signs of the twist.