# Parabolic Abel clocks and the derivatives of the three actual scans

This note supplies the derivative and coverage part needed by the [periodized-control lemma](2026-12-05-a95a6ced-periodized-control-fredholm.md). [R409](../results/R409-narrow-three-cycle-and-strict-normal-angle-derivative-gap.md), including its fourth-angular-derivative supplement, proves the strict normal-angle prefix derivative gap and $G\in C^{3,1}$ for the actual folded family. The latter supplies the finite regularity below with $\alpha=1$. The hypothesis about the return map's strictly negative second derivative must still be established for the member used in the complete matching problem. No full seam inverse follows from these scalar-clock statements.

## A direct one-sided Abel construction

Suppose an increasing local diffeomorphism $G$ is $C^{3,\alpha}$ at a left-sided fixed point $b$, for some $0<\alpha\le1$, with
$$
 G(b)=b,\qquad G'(b)=1,\qquad G''(b)=-2A<0.
$$
It follows that $G(x)<x$ for $x<b$ sufficiently close to $b$. In distance coordinates put
$$
 f(r)=b-G^{-1}(b-r)=r-Ar^2+Br^3+O(r^{3+\alpha}),\qquad r>0.
$$
The Taylor remainder here and its first derivative have the corresponding bounds. Let
$$
 \Phi(r)=\frac1{Ar}+\left(1-\frac B{A^2}\right)\log r,\qquad
 \delta(r)=\Phi(f(r))-\Phi(r)-1 .
$$
Expanding the reciprocal and logarithm gives
$$
 \delta(r)=O(r^{1+\alpha}),\qquad \delta'(r)=O(r^\alpha).       \tag{1}
$$
For clarity the coefficient of $r$ in $1/(Af(r))-1/(Ar)$ is $A-B/A$. The logarithm contributes $-A(1-B/A^2)r$, so these terms cancel. Differentiating the same expansions, with their first-derivative remainders, proves the second estimate in (1).

For $r_k=f^k(r)$, shrinking the initial interval if necessary, there are positive constants $c,C$ such that
$$
 \frac r{1+Ckr}\le r_k\le\frac r{1+ckr}.                       \tag{2}
$$
Indeed $1/f(r)-1/r=A+O(r)$ is bounded above and below by positive constants. Moreover
$$
 \frac{f'(r)}{(f(r)/r)^2}=1+O(r^2).
$$
Multiplication along the orbit and $\sum r_k^2=O(r)$ therefore give
$$
 (f^k)'(r)=\left(\frac{r_k}{r}\right)^2\exp(O(r)),              \tag{3}
$$
uniformly in $k\ge0$. In particular the derivatives are positive.

The series
$$
 \eta(r)=\sum_{k=0}^\infty\delta(r_k)
$$
converges and defines a $C^1$ function for $r>0$. Both the series and its differentiated series converge uniformly on every compact subinterval, by (1)--(3). Summing the same bounds gives
$$
 \eta(r)=O(r^\alpha),\qquad
 \eta'(r)=O(r^{\alpha-1}).
$$
For the derivative estimate use
$r^{-2}\sum r_k^{\alpha+2}=O(r^{\alpha-1})$.
The exact shift identity is
$\eta(f(r))=\eta(r)-\delta(r)$. Consequently
$$
 \tau(x)=\Phi(b-x)+\eta(b-x)
$$
obeys, wherever both sides are in this one-sided neighborhood,
$$
 \tau(G^{-1}x)=\tau(x)+1,\qquad \tau(Gx)=\tau(x)-1,             \tag{4}
$$
and
$$
 \tau(x)=\frac1{A(b-x)}+O(|\log(b-x)|),\qquad
 \tau'(x)=\frac1{A(b-x)^2}\big(1+O(b-x)\big)>0.               \tag{5}
$$
The estimate on $\eta'$ is smaller than the logarithmic derivative correction in (5). If $G(x)<x$ on a larger interval $(a,b)$, the clock extends uniquely by (4) after fixing the local clock: take an inverse iterate into the constructed neighborhood and subtract the number of iterates. Every such inverse orbit tends to $b$, since there is no intervening fixed point. The extended clock is increasing and $C^1$.

All statements and bounds above are uniform on compact families satisfying the displayed $C^{3,\alpha}$ bounds and a positive lower bound on $A$. For such a family with continuous coefficients the clocks, with the stated normalization, vary continuously in $C^1$ on each compact subset of the common one-sided domain. This follows from the same uniformly summable series and differentiated series. Differentiability in a shape parameter is a separate requirement.

## The physical scan derivative

Use normal angle throughout this paragraph. Let $F$ have a symmetric three-cycle
$y_j=F^j(b)$, $j=0,1,2$, and let $G=F^3-\pi$ be the local return lift fixing $b$. Write
$$
 d_j=(F^j)'(b)>0.
$$
For the actual partial negative return $F_s$ define the three scans near $b$ by
$$
 x_j(s)=F^{-j}(F_s^{-1}(y_j)),\qquad
 D(s)=2\int_0^s n(t)\,dt ,
$$
where $s$ is physical meridian arclength and $n=\sqrt{-K}>0$ in the strict negative band.

The exact inverse-clock identity of R402 has the form
$$
 \partial_s F_s^{-1}(y)
   =-2n(s)\exp\!\left[-\int_0^s b(t)
               S_0(t,h_R(t,F_s^{-1}(y)))\,dt\right],
 \qquad S_0=u^2-n^2v^2 .                                    \tag{6}
$$
The endpoint label in this integral is held fixed during its time integration, as in R402. Only the following consequence is needed: its exponential factor tends uniformly to one near the waist. The smooth radial coefficient and the bounded early fields ensure this fact. Hence (6), the chain rule, and $F_s^{-1}(y_j)\to y_j$ give
$$
 x_j'(s)=-\frac{D'(s)}{d_j}(1+o(1)),\qquad
 b-x_j(s)=\frac{D(s)}{d_j}(1+o(1)).                           \tag{7}
$$
The second statement can also be obtained by integrating the first. It is the positional statement in R409 with the derivative now retained. Both little-oh terms are uniform for the three scans, and uniform over any compact genuine family with the corresponding common waist bounds.

Apply the single Abel clock (5) at $b$ to all three scans. With
$\tau_j(s)=\tau(x_j(s))$ one obtains
$$
 \tau_j(s)=\frac{d_j}{A D(s)}(1+o(1)),\qquad
 \tau_j'(s)=-\frac{d_j D'(s)}{A D(s)^2}(1+o(1)).               \tag{8}
$$
The second formula follows from the derivative statements in (5) and (7); it is not obtained by differentiating a little-oh estimate for positions.

For the R409 cycle the prefix derivatives are
$$
 (d_0,d_1,d_2)=(1,d,1),\qquad .939<d<.956 .
$$
Thus
$$
 \frac{|\tau_1'(s)|}{|\tau_0'(s)|}\longrightarrow d,\qquad
 \frac{|\tau_1'(s)|}{|\tau_2'(s)|}\longrightarrow d.            \tag{9}
$$
For any fixed $r_0$ with $.956<r_0<1$, both ratios are less than $r_0$ on every sufficiently early strict compact conversion window. The central scan is the unique slower scan in this precise Abel derivative sense.

There is also no shortage of phase coverage in this window. Let $s_-(\lambda),s_+(\lambda)$ be defined by
$D(s_-)=\lambda$, $D(s_+)=2\lambda$. Then (8) yields
$$
 \tau_1(s_-)-\tau_1(s_+)
   =\frac{d}{2A\lambda}(1+o(1))\longrightarrow+\infty .
$$
Thus one may choose a closed window strictly away from the waist and contained in any prescribed sufficiently small waist neighborhood, on which the central scan covers more than one full unit Abel period and both derivative ratios in (9) remain strictly below one. If endpoint support margins are wanted, first require coverage greater than two and shrink the window slightly. The physical scans themselves remain strictly inside the wing because (7) gives $x_j(s)<b$.

## Exact scope

This argument converts a genuine parabolic second derivative and the actual R409 derivative gap into full phase coverage and a strict derivative ratio for the actual scans. It does not supply the missing proof that the selected true return has the asserted parabolic second derivative, nor establish the absence of other fixed points on the whole hard-arc wing.

The construction proves a $C^1$ Abel clock under the displayed assumptions. The arbitrarily high Sobolev orders in the periodized-control lemma require the corresponding higher regularity of the actual phases, weights and remainder in the chosen function spaces. Such regularity cannot be inferred merely from (5). The entire two-end cap/negative scattering operator, its finite border, and a nonlinear neighborhood containing the actual seam error remain separate obligations.
