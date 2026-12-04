# R391. The original oscillator reaches its original full simple turning circle at the finite triangular waist

**已证明。** For the exact R388 waist (the R385 normal-angle triangle with $\lambda=.15,\ e=0$ and its exact $.022$ compactly supported smooth kernel), use the original R383 closed oscillator metric with $H=.30$ throughout. The full nonlinear negative development, including its genuine spatial frame and position period, reaches the *original* parabolic circle $x=(2/3)^{1/3}$. Its physical $C,M$ there exist in every angular order, $|1/C|>.053$, and $K=0$ is simple. This supplies the original turning data on the same metric as the R383 polar Jacobi spectrum $6j+2$. It does not identify a nonlinear positive polar cap, nor certify embedding or the target global tube on the added terminal segment.

Use the radial variable, exact $Z,V,a,b,n,e_0,E,L,D_\pm$ and physical $u=M/C,v=1/C$ from [R388](R388-full-finite-triangular-negative-development.md). Primes below denote true arclength unless a cell formula explicitly uses $x$. Set
$$
t=n'/(2n),\quad g=E+L=-2nv,\quad E=u-nv,\quad L=-u-nv .
$$
The rectangular barriers for $R=E/e_0,S=L/e_0$, where $e_0=na/\sqrt{1-a'^2}$, can be sharpened without changing solutions. At a current maximum $y\ge1$ the first equation's right side is
$$
 (B_1+B_2 y^2)(S-y)+B_2(y^3-y).
$$
At a current minimum $y\le1$ the same formula applies with $S-y\ge0$. The interchanged equation agrees. Thus on a testing rectangle $[\ell,h]$ the increase of a maximum clamped below by one is bounded by $(-B_1-B_2)_+(h-\ell)+B_2(h^3-h)$. The decrease of a minimum clamped above by one is bounded by $(-B_1-B_2\ell^2)_+(h-\ell)+.386 B_2$ since $2/(3\sqrt3)<.386$. Here $B_2\ge0$. This comparison and the R388 gradient continuation on compact strict negative intervals work up to $x_c=.829$. The denominator stays strictly positive there.

## A uniformly bounded first derivative at the genuine outer turn

Define $J=gE_\theta/n$ and $P=gL_\theta/n$. The differentiated R388 identity, after division by $n$, reads
$$
 \begin{split}
 D_+J&=[b(1+3EL)+t]J+[b(1+E^2)+t]P,\\
 D_-P&=[b(1+3EL)+t]P+[b(1+L^2)+t]J .
 \end{split}
$$
For $|E|,|L|\le U$, the upper right derivative of the joint absolute supremum $G$ is at most $\gamma G$, where
$$
 \gamma=\max\{2t+b(2+4U^2),\,2bU^2\}.
$$
Indeed the first diagonal plus absolute off-diagonal is the larger of $2t+b(2+3EL+E^2)$ and $b(3EL-E^2)$, and $3EL-E^2\le 2U^2$ on the entire testing square. Interchange $E,L$ for the other row. Before $x=.42$ one instead evolves $G/n$ with rate $\gamma-2t$, integrable at zero. The R379/R388 smooth initial asymptotics $u=O(s)$ and $v=-\rho$ also hold after angular differentiation. Thus $\lim_{s\downarrow0}G/n=2\|\rho_\phi\|_\infty$ since the true waist material angle satisfies $d\theta=\rho\,d\phi$.

After $x_c$, $t<0$ on the whole remaining open interval. In variables $E,-L$ the singular coupling is $t$ times their difference and damps absolute suprema. The regular source gives the comparison $U'\le b U(1+U^2)$ for their joint running maximum. These two estimates on $U,G$ have no singular positive upper source at the outer turn. Along the physical transport $\partial_s-(u/a)\partial_\theta$ the exact equation for $v$ is
$$
 D_s v=-v u_\theta/a+bv(1-S_0),\qquad S_0=u^2-n^2v^2=-EL .
$$
The definition of $J,P$ gives $|v u_\theta|\le G/2$. Hence the minimum of $|v|$, as long as positive, has lower derivative at least $-G/(2a)-b(U^2-1)_+\min|v|$. Its starting value at $x_c$ is at least $\ell a/\sqrt{1-a'^2}$ from the first box comparison. The cited exact checker propagates this scalar lower bound through the original turn. The same transport gives an upper bound for $|v|$ by Gronwall.

The continuation does not assume higher angular regularity at the turn. While $v$ remains separated from zero, $J,P$ bound $u_\theta,(nv)_\theta$. In R368's central moving label $\Theta_s=-u/a$ one has $\Theta_\xi=\exp(-\int u_\theta/a\,ds)$, bounded above and away from zero; $m=v/(a\Theta_\xi)$ satisfies $m_s=-b S_0m$. The bounded first derivatives of $u,nv$ together with that ODE bound $m_\xi$. Thus the low $W^{1,\infty}$ bounds for the R368 symmetric variables $(u,nv,m)$ hold throughout the same interval. The symmetric energy inequalities of [R368](R368-the-finite-gripped-belt-reaches-a-true-simple-root-with-the-full-difference-winding.md) in every angular order give upper bounds independent of distance to the turn, since $n'/n<0$ here. The unweighted $v$ equation then gives all angular limits; repeated differentiation of the unscaled equations gives one-sided radial regularity. Standard continuation covers each strict subinterval and the Gauss–Weingarten radial ODE preserves the genuine initial position and frame period all the way to the same unmodified metric's simple root.

## Exact initial gradient for the prescribed smooth triangle

Let $\delta=.022$ and $f_p=B(1)/2>.883$ as in [R383](R383-a-closed-triangular-reference-and-genuine-finite-circular-waists.md). Its normalized unsmoothed trace $f$ has derivative zero on the plateau and on each sloping side has
$$
 |f'(\phi)|=(\sqrt3/f_p)(2|\cos3\phi|)^{-2/3}.
$$
Indeed the complex side tangent after the stated phase rotation has angle $\pi/2$ on the flat side and angle $\pi/2\pm2\pi/3$ on its other two sides. At any vertex the one-sided derivatives are either of opposite signs or one vanishes. If the convolution center is within $2\delta$ of a vertex, its window meets only that vertex, and throughout it $|\cos3\phi|\ge.993(3y)$ for distance $y$ to that vertex by the elementary sine bound at $3y\le9\delta<.2$. To bound the absolute convolution, one may keep just the larger signed side and compare with the one-sided kernel $y_+^{-2/3}$, with the convention zero on $y\le0$. Otherwise all points of the window are at distance at least $\delta$ from every vertex, and the crude pointwise bound $(\sqrt3/f_p)(2\sin(3\delta))^{-2/3}$ is smaller than the stated final bound after multiplication by $.3$.

For clarity write the unit-scale, normalized even kernel as $p(u)=P(|u|)/(2\int_0^1P)$ on $[-1,1]$, with $P(u)=\exp[-u^2/(1-u^2)]$ and $P(1)=0$. This is the original bump with its constant cancelled. It is a positive mixture of centered normalized boxes of radius $b$ with weights $-2b p'(b)db$. The maximum of a box convolution with $y_+^{-2/3}$ is $3(2b)^{-2/3}$, by one-sided monotonicity. Integrating by parts gives $2^{1/3}\int_0^1 b^{-2/3}p(b)\,db$. Substitute $b=t^3$ and rescale to width $\delta$. Consequently
$$
 2\|\rho_\phi\|_\infty\le
 .30(\sqrt3/f_p)(2\cdot .993\cdot3\delta)^{-2/3}2^{1/3}
       \frac{3\int_0^1 P(t^3)\,dt}{2\int_0^1P(t)\,dt}<6.061 .
$$
The program bounds the ratio by upper and lower monotone rectangle sums. For every $y\ge0$, $(1-y/64)_+^{64}\le e^{-y}\le(1+y/64)^{-64}$ gives rational enclosures.

## Reproducible interval certificate

The accompanying [exact checker](R391-original-oscillator-turn.py) uses rational arithmetic, outward rounding to denominator $10^{13}$, integer square roots, and the order-16 $Z,V$ coefficient recurrence in R388. Its inductive bound $|c_j|\le 1/j!$ gives both tail bounds $4/16!$ also on the present longer interval: for $0\le x\le1$ the $V$ tail is at most $2\sum_{k\ge16}1/k! <4/16!$, and the $Z$ tail is smaller. Interval Horner evaluation is on the full cell, so end-cell monotonicity across the turn is unnecessary. In $x$ units write $B=b s_x$, $T=t s_x$. Its bounds follow directly from
$$
 B=3V/(2Z),\quad B_2s_x=3VxqZ/[2(H^2+V^2)],\quad
 T=1/(4x)-3x^2/(4q)-B_2s_x-B ,
 \qquad q=2/3-x^3 .
$$
For each $10^{-4}$ cell the certificate tests a $25\,dx$ enlargement of the previous enclosure up to $.829$ and a $5\,dx$ enlargement of the raw maximum thereafter. First exit verifies each testing box because the enclosed growth rates are below the stated margins. The Gronwall amplification is bounded above by $(1-dx\,\gamma_x)^{-1}$ for the chosen positive upper rate, $\gamma_x=\gamma s_x$ or $(\gamma-2t)s_x$. The minimum update uses $e^{-k\,dx}\ge1-k\,dx$ on its previous positive lower endpoint and subtracts the full upper bound of the additive loss. The last cell is intersected with $x\le(2/3)^{1/3}$; only an *upper* bound on $T$ uses division by $q$ there, using its positive value at the left endpoint. Running the file gives

    waist gradient 6.0603561009526
    old turning circle lower |v| 0.0532938910289 gradient upper 22.761333450898

The decimal strings display the final exact rational enclosures, with explicit rational tests $|v|>.053$ and $G<23$. No spatial or angular sampling is used.
