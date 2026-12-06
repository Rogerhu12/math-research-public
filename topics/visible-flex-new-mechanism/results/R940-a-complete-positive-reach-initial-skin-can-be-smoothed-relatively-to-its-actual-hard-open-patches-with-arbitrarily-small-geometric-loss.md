# Relative $C^2$ smoothing of a complete positive-reach initial surface

**Status: proved.** This statement converts a complete $C^{1,1}$ initial boundary into a $C^2$ initial boundary while leaving its actual prescribed $C^2$ open pieces unchanged. It preserves any strict diameter, rolling-radius and finite marked-size margins after an arbitrarily small loss. It does **not** turn finitely many hard contacts into an entire analytic hard piece, and it does not provide or preserve a common metric for a moving family.

The distinction matters for the [actual U-shaped core](R940-the-whole-initial-u-shaped-core-between-two-genuinely-unfolding-disks-and-an-eccentric-cylinder-preserves-their-large-marked-diameter-budget.md) and [weighted skin](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md): their continuous hard-patch contacts and their full zero-set rolling radius must first be supplied.

## Statement

Let $\Omega\subset\mathbb R^3$ be a bounded domain with a compact, connected $C^{1,1}$ boundary $S$, and suppose $\operatorname{reach}(S)\ge r>0$. Let $K\subset S$ be a compact set contained in an open subset $W\subset S$ on which the embedded surface is $C^2$. For every $\eta>0$ there is a compact connected embedded $C^2$ boundary $S_\eta$ with the following properties:

1. $S_\eta$ agrees with $S$ on a neighborhood of $K$; all positions, tangent planes and second fundamental forms on that neighborhood agree exactly.
2. $S_\eta$ is a normal graph over $S$, its Hausdorff distance from $S$ is less than $\eta$, and
   $$|\operatorname{diam}(S_\eta)-\operatorname{diam}(S)|<2\eta.$$
3. $\operatorname{reach}(S_\eta)\ge r-\eta$.

The normal graph here is a bijective parametrization over the original $C^{1,1}$ surface, not a claim that the old parametrization has become $C^2$. The new embedded zero set itself is $C^2$.

In particular, if an initial complete surface has strict inequalities
$$r>.1D,\qquad \Delta>.3D,\qquad D=\operatorname{diam}S,$$
and all marks defining the retained lower bound $\Delta$ lie in $K$, then the smoothing can be chosen with
$$\operatorname{reach}(S_\eta)>.1\operatorname{diam}(S_\eta),
\qquad \Delta>.3\operatorname{diam}(S_\eta).$$
This is an initial-geometry assertion. The marked bound for a future moving family requires that future family and its same material labels.

## A globally controlled defining function from the actual surface

Let $d$ be signed distance to $S$, positive outside $\Omega$. Fix $0<a<r$. Define an odd scalar function $h$ by its values for $u\ge0$:
$$
h(u)=
\begin{cases}
u,&0\le u\le a,\\
a+(u-a)-\dfrac{(u-a)^2}{2(r-a)},&a\le u\le r,\\
\dfrac{r+a}{2},&u\ge r.
\end{cases}
$$
Set $f=h\circ d$. Then $f^{-1}(0)=S$, $f=d$ on the whole tube $|d|<a$, and $|\nabla f|=1$ on that tube. The essential global fact is
$$
 f\in C^{1,1}(\mathbb R^3),\qquad
 \operatorname{Lip}(\nabla f)\le L:=\frac1{r-a}.                 \tag{1}
$$

Here is a justification including the behavior away from the normal tube. Positive reach makes the nearest point unique for $|d|<r$, and
$$x=p+d(x)n(p),\qquad \nabla d(x)=n(p).$$
At almost every surface point the Lipschitz unit normal is differentiable. Its two principal derivatives $\kappa_i$ satisfy $|\kappa_i|\le1/r$, as follows by differentiating the two tangent-ball inequalities. Differentiating the normal coordinates gives, almost everywhere in the tube, the two tangential Hessian eigenvalues
$$\frac{\kappa_i}{1+d\kappa_i}$$
of $d$; its normal Hessian eigenvalue is zero. The normal-coordinate maps on compact sub-tubes are bi-Lipschitz, so the exceptional null sets do not change these almost-everywhere bounds.

For $|d|<a$, the Hessian norm is at most $(r-a)^{-1}$. For $a<|d|<r$, the tangential Hessian eigenvalues of $f$ have absolute value at most
$$
\frac{r-|d|}{r-a}\,\frac1{r-|d|}=\frac1{r-a},
$$
and the normal eigenvalue has absolute value $|h''(d)|=(r-a)^{-1}$. At $|d|=a$ the gradient matches continuously. At $|d|\uparrow r$ it tends to zero, and outside the tube $f$ is locally constant on each signed side. In particular its gradient extends continuously by zero even where the nearest point ceases to be unique. Integrating the Hessian estimate along line segments, over the open intervals inside and outside the tube and then by continuity at their endpoints, proves the global bound (1).

This construction avoids requiring that the original implicit skin function have a $C^2$ neighborhood on both sides of a hard patch. If $S$ is $C^2$ on $W$, its normal-coordinate map is $C^1$ there. The inverse function theorem and $\nabla d=n\circ\pi$ show that $d$, hence $f$, is $C^2$ on a sufficiently small ambient neighborhood of every compact subset of $W$.

## Explicit smoothing away from the hard set

Choose an ambient open set $V$ containing $K$, with closure inside a region where $f=d$ is $C^2$. Choose a smooth function $\chi:\mathbb R^3\to[0,1]$ which is zero on a smaller neighborhood of $K$ and is one outside $V$. All its derivatives are bounded; put
$$K_1=\|\nabla\chi\|_\infty,\qquad K_2=\|D^2\chi\|_\infty.$$
Thus the transition $0<\chi<1$ takes place entirely where $f$ is already $C^2$.

Take the even, nonnegative, integral-one smooth kernel proportional to
$$
 \rho(x)=
 \begin{cases}\exp[-1/(1-|x|^2)],&|x|<1,\\0,&|x|\ge1,\end{cases}
$$
and set $\rho_\varepsilon(x)=\varepsilon^{-3}\rho(x/\varepsilon)$ and
$$f_\varepsilon=f*\rho_\varepsilon,\qquad
 F_\varepsilon=f+\chi(f_\varepsilon-f).                       \tag{2}
$$
The field $f$ is bounded, so the convolution is defined on all of $\mathbb R^3$. Formula (2) is $C^2$ near its zero set: where $\chi=1$ it is smooth; where $\chi\ne1$ it is a combination of functions already $C^2$ on $V$. It equals $f$ on the protected neighborhood of $K$.

The evenness and support of the kernel, together with (1), give the explicit estimates
$$
 \|f_\varepsilon-f\|_\infty\le E_0:=\frac L2\varepsilon^2,\qquad
 \|\nabla f_\varepsilon-\nabla f\|_\infty\le L\varepsilon.
$$
Consequently
$$
 \|F_\varepsilon-f\|_\infty\le E_0,\qquad
 \|\nabla F_\varepsilon-\nabla f\|_\infty
 \le E_1:=L\varepsilon+\frac{K_1L}2\varepsilon^2.              \tag{3}
$$
The a.e. Hessian is
$$
 D^2F_\varepsilon
 =(1-\chi)D^2f+\chi D^2f_\varepsilon
 +2\,\operatorname{sym}\!\left[
       \nabla\chi\otimes\nabla(f_\varepsilon-f)\right]
 +(f_\varepsilon-f)D^2\chi.
$$
Both first Hessians have operator norm at most $L$. Hence $F_\varepsilon$ is globally $C^{1,1}$ and
$$
 \operatorname{Lip}(\nabla F_\varepsilon)
 \le L_\varepsilon
 :=L+2K_1L\varepsilon+\frac{K_2L}2\varepsilon^2.              \tag{4}
$$

## The entire new zero set and its rolling radius

Take $\varepsilon$ small enough that $2E_0<a$ and $E_1<1/2$. Since $|f|\ge a$ wherever $|d|\ge a$, (3) excludes any new zero outside the $a$-tube. On that tube $f=d$. Thus any zero $q$ of $F_\varepsilon$ satisfies
$$|d(q)|\le E_0,\qquad |\nabla F_\varepsilon(q)|\ge1-E_1.       \tag{5}
$$
In particular the full zero set is compact and regular.

On each old normal fiber $p+tn(p)$ for $|t|<a$, one has $f=t$ and
$$
 \frac d{dt}F_\varepsilon(p+tn(p))\ge1-E_1>0.
$$
The values at $t=\pm2E_0$ have opposite signs by (3). There is exactly one new zero on each such fiber; every new zero belongs to one of these fibers. Therefore the entire zero set $S_\varepsilon=F_\varepsilon^{-1}(0)$ is a normal graph over $S$, is connected, and has Hausdorff distance at most $E_0$. Its diameter differs from the old diameter by at most $2E_0$. Because the regular zero set is $C^2$, it is the requested embedded $C^2$ boundary.

For completeness, the global normal-radius estimate follows directly from the global Hessian bound, not from sampling normals. For any two zeros $p,q$, (4) and Taylor's inequality give
$$
 |\nabla F_\varepsilon(p)\cdot(q-p)|
 \le \frac{L_\varepsilon}{2}|q-p|^2.
$$
Writing $N(p)=\nabla F_\varepsilon(p)/|\nabla F_\varepsilon(p)|$ and
$$r_\varepsilon=\frac{1-E_1}{L_\varepsilon},$$
we obtain
$$
 |N(p)\cdot(q-p)|\le\frac{|q-p|^2}{2r_\varepsilon}.            \tag{6}
$$
For $|s|<r_\varepsilon$, (6) implies
$$
 |p+sN(p)-q|^2
 \ge s^2+\left(1-\frac{|s|}{r_\varepsilon}\right)|q-p|^2.
$$
Thus $p$ is the unique closest surface point to every point of its open normal segment of this length. Conversely, a point at distance less than $r_\varepsilon$ has a closest point by compactness, and the minimizing segment is normal by regularity. Its closest point is unique by the displayed strict inequality. This proves
$$\operatorname{reach}(S_\varepsilon)\ge r_\varepsilon.$$

With $a$ fixed and $\varepsilon\downarrow0$, $r_\varepsilon\to r-a$. Choosing first $a$ arbitrarily small and then $\varepsilon$ sufficiently small proves all parts of the statement and the strict-budget corollary.

## What still has to be checked on an actual constructed skin

For use with the present donor, the initial zero set must already be a complete regular embedded $C^{1,1}$ boundary with a proved global radius, and it must contain the true analytic disk/collar pieces on actual open subsets. Finite contacts at thousands of source points do not establish the latter condition. A verified continuum of hard inside/outside centers, or a separate exact replacement and matching argument, is still required.

Once those hypotheses hold, no additional abstract extension of jets is needed for $C^2$ smoothing: (1)–(6) provide a relative construction and its complete geometric prices. Nothing here claims that smoothing separate times preserves one fixed induced metric. That separate closing problem remains open.
