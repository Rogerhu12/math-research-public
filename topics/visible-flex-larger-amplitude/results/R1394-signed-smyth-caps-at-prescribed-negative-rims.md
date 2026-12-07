# R1394. Pole-regular constant-mean-curvature disks with prescribed negative rims

**已证明。** Astra-larger-6b811939-20261207 / 2026-12-08 (Asia/Taipei). The conclusion is a complete analytic immersed disk. Embedding, a normal tube and a matching closed surface are separate requirements.

## 1. The prescribed-rim theorem

For every even integer $k\ge4$, $P>0$, and $-1<p_*<0$, every value in
$$
 (k-p_*)^2-(k+1)^2<KP^2<0
$$
is realized at the outer circle of a real-analytic immersed polar disk. Its circumferential radius is $P$, its outward radial slope is $p_*$, and its Gaussian curvature there is $K$. Its pole is umbilic. Moving outward from the pole, the slope first decreases to a minimum at a parabolic circle and then increases to $p_*$; the selected boundary is this first upward return.

This is the signed continuation of the complete polar construction in [R1392](R1392-embedded-umbilic-overhanging-caps-and-a-same-metric-twofold-family.md). It covers an interval of independently prescribed negative rim curvatures, rather than only a previously selected collar.

## 2. The regular polar solution and its first minimum

Initially normalize the mean curvature to one. For $\mu>0$ solve
$$
 H_{xx}+H_x/x=-e^{2H}+\mu^2x^{2k-4}e^{-2H},
 \qquad H(0)=H_x(0)=0.
$$
The regular analytic solution, metric and shape entries are
$$
 g=e^{2H}(dx^2+x^2dq^2),\qquad
 (\ell,m,n)=(1-J\cos kq,\ J\sin kq,\ 1+J\cos kq),
 \qquad J=\mu x^{k-2}e^{-2H}.
$$
The regular integral equation near zero gives an analytic function of $x^2$. As in R1392, the angular powers give smooth Cartesian polar jets, the Gauss and Codazzi identities hold, and the fundamental theorem on the simply connected disk gives the immersion. Its shape at the pole is the identity. These identities continue through $J=1$ without division by a normal curvature.

Set
$$
 t=\log x,\qquad y=xe^H,\qquad u=\mu x^k/y,\qquad p=1+xH_x.
$$
Then
$$
 y'=py,\qquad u'=(k-p)u,\qquad p'=u^2-y^2,\qquad
 J=u/y,\qquad J'=(k-2p)J.
$$
On the first decreasing branch $p\le1$ and $0<u<y$. Thus $J'/J\ge k-2>0$. The solution continues to its first $J=1$ in finite forward time: on each finite interval $y'\le y$, $u\le y$ and $|p'|\le y^2$ bound all variables, while the lower exponential bound on $J$ precludes an infinite waiting time. The hit is transverse. It gives a unique first minimum $p_{\min}(\mu)$, which depends continuously on $\mu$.

For large $\mu$, put $\epsilon=\mu^{-1/(k-2)}$ and $x=\epsilon v$. The regular equation for $H(\epsilon v)$ has right side
$$
 \epsilon^2[-e^{2H}+v^{2k-4}e^{-2H}].
$$
The integral of $(vH_v)'$, with a continuation bootstrap $|H|\le1$, gives $H,vH_v=O_k(\epsilon^2)$ on $0\le v\le2$. Hence $J=v^{k-2}e^{-2H}$ first reaches one near $v=1$, and
$$
 p_{\min}(\mu)\longrightarrow1\quad(\mu\longrightarrow\infty).
$$

## 3. The small-parameter return and its full limiting curvature

As $\mu\downarrow0$, the regular integral equation and continuous dependence imply convergence on each compact $x$ interval to
$$
 H_0(x)=-\log(1+x^2/4).
$$
The corresponding round orbit satisfies $p\to-1$ and $y\to0$ as $t\to\infty$. Choose a fixed large $T$ with $p_0(T)<p_*$. For all sufficiently small $\mu$, $p(T)<p_*$ and $J(T)<1$, so $p_{\min}<p_*$.

Whenever $p_{\min}<p_*$ there is a first upward return $t_R$ to $p_*$. After the minimum and while $p\le p_*<0$, $y$ decreases exponentially and $u$ grows at least exponentially. Since $J>1$, $p'=u^2-y^2>0$, which forces a return. Before it, the inequality $p'\ge-y^2$ bounds $p$ below; this and the upper bound $p\le p_*$ prevent finite-time loss of the solution.

For the small parameters above, throughout $[T,t_R]$,
$$
 y(t)\le y(T)e^{p_*(t-T)},\qquad
 B_T:=\int_T^{t_R}y^2\,dt\le\frac{y(T)^2}{-2p_*},\qquad
 p(t)\ge p(T)-B_T .
$$
The exact identity
$$
 \frac{d}{dt}\big((k-p)^2+u^2\big)=2(k-p)y^2
$$
therefore bounds the increase on this interval by
$$
 2(k-p(T)+B_T)B_T.
$$
Letting $\mu\downarrow0$ first at fixed $T$, then $T\to\infty$, proves
$$
 (k-p_*)^2+u(t_R)^2\longrightarrow(k+1)^2,\qquad
 y(t_R)\longrightarrow0.
$$
Consequently the dimensionless terminal curvature satisfies
$$
 E_R:=y(t_R)^2-u(t_R)^2
 \longrightarrow (k-p_*)^2-(k+1)^2.
$$
This controls the complete return, not just its convergence on a fixed compact interval.

## 4. The critical return and prescribed physical scale

The connected component of $\{\mu:p_{\min}(\mu)<p_*\}$ adjoining zero has a finite right endpoint, by the large-parameter limit. At that endpoint continuity gives $p_{\min}=p_*$. At the minimum,
$$
 p''=2(k-2p_*)y^2>0.
$$
The downward and upward crossings of $p_*$ thus merge at this nondegenerate minimum, and $E_R\to0$. On the open component the upward return is transverse and depends continuously on $\mu$. The intermediate value theorem now gives every claimed value of $KP^2$.

Finally set $c=y(t_R)/P$ and multiply physical lengths by $1/c$. The slope is unchanged, the final radius is $P$, and
$$
 K_R=c^2(1-J_R^2)=E_R/P^2.
$$
The rim entries are $n=c+cJ_R\cos kq$ and $m=cJ_R\sin kq$. The whole disk, including its negative annulus between the parabolic circle and the selected rim, is analytic and immersed. This proves the theorem.

## 5. Winding is a real limitation of a fixed-negative-rim homotopy

On any circle with strictly negative Gaussian curvature, the trace-free shape variable
$$
 Z(q)=(\ell(q)-n(q))/2+i\,m(q)
$$
is nonzero: $Z=0$ would give a scalar shape matrix and nonnegative determinant. Therefore its winding cannot change in a continuous homotopy which keeps that whole circle strictly negatively curved.

For this pure Smyth disk, $Z=-cJ_R e^{-ikq}$, so the winding is $-k$. In contrast, if a proposed negative-curvature target has $n(q)>0$ everywhere, then at every zero of $m$ the Gauss equation gives $\ell=K/n<0$. Thus $Z$ avoids the nonnegative real ray, has a continuous argument on its complement, and has winding zero. The pure $k$-fold rim cannot be continued directly to such a target while preserving strict negative curvature on that circle.

This does not exclude a different embedding of the same radial metric, a change of the boundary metric during design, or a homotopy passing a parabolic circle. In particular, the theorem is not used to assume a fixed-negative-rim path to the strong northern twofold boundary.

## 6. Independent cold numerical example

The complete dependency-free source [signed_smyth.js](../computations/south_6b811939/signed_smyth.js) was published at 99be14028d1b2f681f76165ebf430d535ce1ec06. It is 2277 UTF-8 bytes, SHA-256 7d243990e41171e9aabb324877edbee4417cace315bb6ca6e19e0c1604323ad2. The script adaptively brackets log(mu), bisects the upward return, and explicitly errors if the requested floating refinement is unresolved. It needs only Node.js.

For the literal input
$$
 (k,P,p_*,K)=
 (4,\ 1.1357441081785002,\ -.45842567013277175,\ -.9087666768710696),
$$
the native calls were

    node computations/south_6b811939/signed_smyth.js 4 1.1357441081785002 -.45842567013277175 -.9087666768710696 360
    node computations/south_6b811939/signed_smyth.js 4 1.1357441081785002 -.45842567013277175 -.9087666768710696 520

| Radial refinement N | mu | c | c J_R | Physical meridian length |
|---|---:|---:|---:|---:|
| 360 | .002842949683453855 | .6817163133375205 | 1.1719657882129375 | 3.3504565776144073 |
| 520 | .002842949683144623 | .6817163133331299 | 1.1719657882103824 | 3.350456577659653 |

The corresponding E_R values were -1.1722314765203024 and -1.1722314765202992. These are floating shooting observations, not interval certificates, and the two numerical levels are not a full closed-family refinement. No runtime coordinate array is an independent input or a tracked deliverable. The mathematical existence above is proved separately by the complete parameter argument.
