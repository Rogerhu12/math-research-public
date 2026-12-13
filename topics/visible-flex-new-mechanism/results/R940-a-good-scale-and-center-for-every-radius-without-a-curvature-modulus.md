# One scale and one center controlling exceptional squares through an entire radial switch

**Proved.** Let $f$ on $B_6(0)\subset\mathbb R^2$ have Lipschitz gradient with constant $M$. Fix $A\ge1,\alpha>0,\xi>0$. At spacing $d$ take lattice centers $p\in d\mathbb Z^2\cap B_3$. Call a center good if there is a symmetric $B$ with $\|B\|\le M$ for which
$$
          |Df(x)-Df(p)-B(x-p)|<\alpha d\quad (|x-p|\le Ad).
$$
Given *any* sufficiently small initial $d_0>0$, there are $d=d_0\,2^{-j}$, $0\le j\le J(M,A,\alpha,\xi)$ and $z\in B_{1/10}(0)$ such that for every $0<R\le2$
$$
      d^2\,\#\{p\in B_R(z):p\text{ not good}\}\le\xi R^2.                \tag{1}
$$
In particular the number of halvings is independent of the smallest radius at which this is used. On all good cells the choices can be retained with tolerance $2\alpha$ under any change of gradient of sup norm at most $\alpha d/3$. We use this property in moving disks with no time derivative estimates.

## Square function

After subtracting an affine function, extend $f$ by smooth cutoff outside $B_5$ with support in $B_6$, retaining a global Lipschitz bound $C M$ on the gradient. Put $v=Df$, let $P_d$ be convolution by an even nonnegative smooth probability kernel supported on $B_d$, scaled from a fixed kernel, and set $v_d=P_d v$. On $B_4$ the matrix $Dv_d$ is symmetric of norm at most $M$ for small $d$. On the full dyadic sequence $d=d_0 2^{-j}$ we have
$$
 \sum_{j\ge0}\big(d^{-2}\|v-v_d\|_2^2+d^2\|D^2v_d\|_2^2\big)
       \le C\|Dv\|_2^2\le C' M^2 .                                     \tag{2}
$$
Indeed the Fourier multipliers squared for the two terms at frequency $\lambda$ are bounded in sum by
$C|\lambda|^2\min((d|\lambda|)^2,(d|\lambda|)^{-2})$ for $\lambda\ne0$. This follows from evenness at zero and rapid decay at infinity. Sum the two geometric series and apply Plancherel.

A bad center contributes at least $c(M,A,\alpha)d^2$ to the corresponding summand localized on $B_{(A+2)d}(p)$. To see this, try $B=Dv_d(p)$. If
$$
 \sup_{B_{Ad}(p)} |v-v_d|/d<\alpha/4,\qquad
 \sup_{B_{Ad}(p)}d|D^2v_d|<\alpha/(2A^2),
$$
Taylor's formula gives goodness. Otherwise one of the displayed functions stays above half its threshold on a disk of radius $c'd$ in the enlarged ball, by Lipschitz bounds $C M/d$ for both (differentiate the kernel twice against $Dv$ for the second). The case $M=0$ is immediate. Bounded overlap and (2) now give
$$
       \sum_{j\ge0} d^2\,\#\{p\text{ not good at spacing }d\}
                \le C(M,A,\alpha).
$$

Choose $J$ so the minimum over the first $J+1$ terms is below $\xi |B_{1/10}|/(100\pi)$. For that term let $\nu$ put mass $d^2$ on each bad center. The area of points having some $\nu(B_R(z))>\xi R^2$ is at most $25\pi\,\nu(\mathbb R^2)/\xi$, using a disjoint subcollection with fivefold enlargements covering those centers. This leaves a suitable point in $B_{1/10}$. The margin statement follows by the triangle inequality.

This scale estimate permits first fixing the loss constants in the [planar stress estimates](./R940-planar-positive-stresses-in-bad-squares-and-at-the-edge-of-a-moving-disk.md), then the ratio $2^{-J}$, then the required smallest moving radius, and **last** the starting wavelength $d_0$. No relationship of curvature continuity to $d_0$ enters the estimate.
