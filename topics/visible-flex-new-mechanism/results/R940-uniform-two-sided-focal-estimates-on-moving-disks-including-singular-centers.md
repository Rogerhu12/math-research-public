# Uniform two-sided focal estimates on moving disks, including singular centers

**Proved.** Use the [same positive log infimum alternative](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md), on $.298826<R<.298830$. Given any positive $\omega(t)\to0$, for a.e. such $R$ with positive infimum there is a single doubly saturated peak with the following estimates. Use the vertical graph charts of the [slow lower bound](./R940-focal-masses-on-the-saddle-phase-above-area-times-any-prescribed-vanishing-factor.md), restricted to compact subpatches of the open locus covered there, off the finite observation set. These open charts cover up to zero area. All balls below are in the two graph coordinates. Set
$$
 P(t,x)=\frac{\mu_+(B(x,t))+\mu_-(B(x,t))}{t^2},\qquad
 H_s(t,x)=\dashint_{B(x,t/2)}\operatorname{tr}(I+sRS),\quad s=\pm1.
$$
Here $\mu_\epsilon$ is the projected load for center $X+\epsilon RN$, $S=dX^{-1}dN$. For each $\delta>0$ and $\epsilon>0$, **uniformly in the centers** for all sufficiently small $t$,
$$
 H_s(t,x)\ge\delta \quad\Longrightarrow\quad
 \frac{\mu_{-s}(B(x,t))}{t^2}\ \ge\
       \min\{\omega(t),(1+P(t,x))^{-8-\epsilon}\}.                   \tag{1}
$$
In particular on this locus the sum of the two masses is at least $t^2\omega(t)$ on **every** sufficiently small disk. Both lower bounds in (1) apply if a fixed positive fraction of the smaller disk is saddle, since the two traces are then both 2 on that fraction. There is no hypothesis on the density, direction, or differentiability at the center. The price for unusually large load is explicit. One can enlarge the output ball by a fixed factor to work in physical or material distances, adjusting the input gauge by majorization and using the indicated interior disk condition. The total lower bound follows since the two traces sum to 4 and $\omega(t)\to0$.

The earlier result applied at fixed area differentiation points and had no uniform threshold for a moving collection of boxes. We use two devices to remove those restrictions. All six probes occur together with different frequencies and amplitudes. Also, we choose the smoothing radius **after** specifying the test disk, with a square-sum estimate uniform over the disks. Constants below may depend on the compact graph patch.

## Simultaneous probes

Use the disjoint open parts, fields $E$, coordinates $X=Z(x,u(x))$, cutoffs $\chi_\nu(X,N)$ and auxiliary spatial localizations $\xi_\nu$ in the slow lower bound. The parts and graph construction there are unchanged. In a given part use **one common frame and grid** for its cutoffs. Give the cutoffs fixed positive weights $c_\nu$ so small that all fixed constants in (3)–(5) of that proof and the accompanying graph, support and localized variation bounds are summable after weighting. Include also the $C^1$ cutoff bounds. Use a finite initial segment at step $j$, tending to the whole list, with frequencies large enough for the graph sizes used. All cutoffs used inside the same small graph give the same reset average on a cell where they act: their $\xi_\nu$ equal one on the graph of the triple cell and select just that sheet. To ensure this, choose the auxiliary cutoff equal to one on a fixed spatial neighborhood of the support and reduce the reset sizes for each finite list. On a fixed compact graph the assertion also follows by first retaining a fixed finite list, since the omitted tail has arbitrarily small weighted leading coefficient. Thus on the patch the combined amplitude is $\chi=\sum c_\nu\chi_\nu>0$, bounded below there. It has a bounded Lipschitz norm on the graph. Reflections are implicit.

Start at a sufficiently large $j$ and use
$$
 a=a_j=\exp(-4^j),\quad M=M_j=a^{-3/4}\exp(-j^{100}),\quad
 h=h_j=1/K_j,\qquad r=r_j=Mh.
$$
There are seven terms per group. Term $l=0$ cycles through the six choices $(s,d)$ of one sign and one Cartesian coordinate vector. Terms $l=1,\ldots,6$ always use the whole list, in fixed order. Use
$$
       K_l'=K_j j^{2l},\quad h_l'=1/K_l',\qquad b_l=a j^{-3l}.
$$
In (3) of the slow lower bound use phase $K_l'(\phi_l-c_{Q,l})$ with $\phi_l=d_l\cdot(X+s_lRN)$, the corresponding reset average and the same square size $r$. The unit-square cutoff is one except on an edge layer of width $2/j$, is supported inside the square, and has first two derivative bounds $C j,C j^2$. Write its dilation as $\theta_Q$. In the objective sum these terms with weights $c_\nu b_l$ before the arctangent. Write $A_l=\langle (I+s_l RS)d_{l,T},d_{l,T}\rangle$.

For the whole group the fixed vertical velocity bound (5) there costs $C a M$, since $\sum b_l K_l' r\le C a M$ and the horizontal coordinates are fixed by the variation. This bound on the partial derivative in $R$ also suffices for the same decreasing scalar adjustment. The direct first variation bound for vertical tests is
$$
              C a K_j\int (|V|+|dV|)\,dA,                            \tag{2}
$$
and the integrated-by-parts order-zero bound costs $C a K_j^2 j^6\int|V|\,dA$. In (4) there, the relative error for an individual term after division by its $b_l(K_l')^2$ and summation over the cutoff list is bounded by $C(j/M+h)\int|V|\,dA$. These claims follow by the same differentiation, since the new edge derivative costs $Cj/r$ only after integration by parts. The full series converges with its indicated first variations on fixed smooth vertical tests. In particular
$$
        \sum_{i>j} a_i M_i\le C a_j e^{-(j+1)^{100}} .               \tag{3}
$$
Choose $K_j$ successively as large as needed, with $r_j$ decreasing, so that
$$
 h_j\le a_j^{10},\qquad
 h_j^2\sum_{i<j}a_i K_i^2 i^6\le a_j^3,\qquad
       \sup_{0<t\le 100 r_j}\omega(t)\le a_{j+1}^2.                 \tag{4}
$$
Use the selection and passage in (8)–(9) there, truncating by whole groups. All the hypotheses used in that passage hold by the bounds just obtained. In particular for each truncation the image variation against smoothing is bounded by the order-zero estimate, and the localized tail on fixed vertical fields is bounded by (3) times the squared support radius and the restricted $C^{1,1}$ norm for disks of radius at least the later reset sizes. We obtain the same balance with a fixed positive scalar coefficient, positive focal and diameter measures of finite mass, and the same ambient tag formula. There is no prior requirement on their lower densities.

## Frequency separation

Consider a test for term $l$, normalized by $(h_l')^2$. Its unscaled vertical speed is
$$
    f=\eta W\sum_Q\theta_Q\sin(K_l'(\phi_{l,H}-c_{Q,l}))             \tag{5}
$$
with $\eta$ a disk bump, $\phi_{l,H}$ a convolution at radius $H$. For the moment use $W=1$, $H/h_l'\to0$, a disk of radius $t\ge 100r$, $\eta=1$ on the half disk and supported inside the disk of radius $3t/4$, with the usual scaled derivative bounds. Sup norms of $f$ and $h_l' Df$ are bounded. All estimates in this section are uniform over the disks.

Relative to $b_l t^2$ the lower frequency terms $m<l$ in the same group cost $O(1/j)$, since $b_m(K_m')^2/[b_l(K_l')^2]=j^{m-l}$. For $m>l$ use (2) for the individual term with coefficient $C b_m K_m'$. Its relative cost is at most $C j^{l-m}$. No independence of phases is used.

For the designated term replace the mollified phase by the true phase in the integrated leading expression. The relative error is $O(H/h_l')$ by Lipschitz continuity. Apart from fixed nonzero factors, its signed main integral after dividing by $b_l$ becomes
$$
        \int \chi\,\eta\, n\, A_l
                 \sum_Q\theta_Q^2\sin^2(K_l'(\phi_l-c_{Q,l}))\,dA ,
            \qquad n=N\cdot E .                                    \tag{6}
$$
The oscillatory part of the squared sine costs $O(j t^2/M)$. Indeed $A_l=d\phi_l(d_{l,T})$. The coordinate expression of the vector $d_{l,T}$ is Lipschitz. Integrate the derivative of the doubled sine once on each square. The chart density and the other coefficients are uniformly Lipschitz apart from the specified cutoff derivatives. The edge layers have total area $O(t^2/j)$ in the disk by counting all intersecting squares. Thus if $\int_{B(x,t/2)} A_l\,dx\ge c_\delta t^2$, the absolute value in (6) is at least $c'_\delta t^2$ eventually. We restrict to a graph where $n$ has fixed sign and is separated from zero. For $H_s\ge\delta$ one of the three designated directions of that sign meets this condition, by adding their $A_l$.

## Retaining double saturation

Use $l=0$ at area differentiation points exactly as in (10)–(14) of the slow lower bound. Take $H=h$ and $W$ there equal to the determinant of the convolved opposite form. The local averaging proof of (10) works with (2) for the entire group, since $M^{-2}=o(a)$ and (3)–(4) cover the other groups. The designated phase replacement in (6) now uses the area-point $L^1$ cancellation there, and the determinant multiplier is replaced by its limiting value in the leading integral by differentiation. The derivative cost of $W$ in (5) is $O(1/h)$, so the higher terms still contribute only $O(1/j)$ in relative units. The edge derivatives in the tag calculation replace $M^{-2}$ by $C j^2 M^{-2}=o(a)$, after absorbing mixed terms into the defect. Consequently the determinant times each tested amplitude vanishes a.e., exactly as in that proof. This gives $S^2=k^2I$ a.e. on this same peak.

## A scale chosen on the actual moving disk

For the rest take $W=1$. Assume
$$
 t\ge100r_j,\qquad P(t,x)\le D_j=a_j M_j^2\, e^{-j^{90}}.           \tag{7}
$$
Thus $D_j\to\infty$. Choose a smooth nonnegative bump $\psi$, equal to one on the disk of radius $4t/5$ and supported inside the disk of radius $9t/10$. The averaging velocity from the graph calculation in the slow lower bound has restricted speed
$$
    U-u,\qquad U(y)=\int u(y+8H(\psi(y)+\gamma)z)\varphi(z)\,dz ,
$$
with a smooth even probability kernel positive inside the unit disk. Use an outer cutoff supported strictly inside $B(x,t)$ and equal to one near the support of $\psi$, extending the speed in ambient coordinates by $U(y)-w$ there. All estimates are for $\gamma\downarrow0$ at fixed choices of the scales. As in that proof the value is $O(H^2)$ and restricted $C^{1,1}$ norm is bounded.

For $J=\lceil j^{64}\rceil$ use $H_i=h2^{-i}$, $J\le i<2J$. One of these radii, denoted by $H$, satisfies
$$
        \int |dV|\,dA \le C H t^2(J^{-1/2}+H/t)                      \tag{8}
$$
in the limit $\gamma\downarrow0$. Here and below the reflected copies are included. To verify this, subtract the tangent affine function at the disk center and multiply the remainder by a cutoff on the doubled disk equal to one on the disk of radius $3t/2$. The resulting function $u_0$ has $\|D^2 u_0\|_2\le C t$ by the uniform Lipschitz bound on the gradient. At $\gamma=0$ let
$$
 T_i g(y)=\frac{1}{H_i}\int [g(y+8H_i\psi(y)z)-g(y)]\varphi(z)\,dz.
$$
On any frequency annulus $2^m\le|\xi|<2^{m+1}$, the corresponding Fourier part $u_m$ of $u_0$ satisfies
$$
 \|T_i Du_m\|_2\le C\min\{H_i 2^m,(H_i 2^m)^{-1}\}\|D^2 u_m\|_2 .
$$
For the second bound change variables in each translate, with inverse Jacobian bounded by a fixed constant since $H_i/t$ is small. For the first bound use Taylor with the linear term canceled by evenness, change variables along each segment and use $\|D^3u_m\|_2\le C2^m\|D^2u_m\|_2$. The coefficient matrix on the right has uniformly bounded row and column sums by the geometric series. Cauchy–Schwarz with those weights, followed by Plancherel, gives $\sum_i\|T_i Du_0\|_2^2\le C t^2$. These arguments pass from finite Fourier sums by $L^2$ convergence. Derivatives on the variable radius cost $O(H_i^2/t)$ pointwise in $DU$, by subtracting the central gradient before using evenness. The outer cutoff and the derivative of the vertical field cost at most $C(H_i^2/t+H_i^2)$. This proves (8) by choosing a least-cost index for the square sum and using Cauchy–Schwarz on the disk.

At a tag with projected vector $v$ and sign $\sigma$ write
$$
 d_H=\dashint_{B(y,4H)}(kG+\sigma B)[v,v],\qquad B=GS .
$$
Apply the variable graph inequality preceding (10) of the slow lower bound on the disk of radius $4t/5$, with the transition error integrated on $B(x,t)$. The same calculation, (2)–(4) and (8) yield
$$
 \frac1{t^2}\int_{B(x,4t/5)}d_H\,d\rho
 \le C\left[
  (H/t)^2(1+P(t,x))
   +(H/h)^2 a^3
   +a(H/h)(J^{-1/2}+H/t)
   +a e^{-(j+1)^{100}}\right] .                                    \tag{9}
$$
Indeed the localized order-zero terms include the finite diameter measure, bounded using $C H^2$ times its **whole** mass. The transition term is bounded by $C(H/t)^2$ times the focal mass of the larger disk. At earlier groups the speed value alone suffices. At later groups the support bound applies because all later reset sizes are below $t$. No density bound for the diameter measure or area differentiation at the center was used.

## Opposite pressure

In (5) use the chosen $H$ and a term $l\in\{1,\ldots,6\}$ of sign $s$ witnessing the trace condition. At tags with sign $s$, the scaled focal variation in (8) of the slow lower bound satisfies
$$
     (h_l')^2 |T[V]|
       \le C\left[h_l'+(1+h_l'/H)d_H+j^2/M^2\right].                \tag{10}
$$
In fact the first derivative of the smoothed phase along the tag costs $C\sqrt{d_H}$ and its second derivative $C(1+d_H/H)$ by (11) there. The edge and disk derivatives cost $Cj/r$ and $Cj^2/r^2$ before scaling. Bound the mixed product by a sum of squares. At opposite tags the same bound holds with an added $C$. For the second derivative use $\phi_s=2d\cdot X-\phi_{-s}$ with the *same* Cartesian direction, and the uniform graph Hessian bound. The first derivative at such tags is merely bounded. This controls the cost uniformly even when $H$ is much smaller than $h_l'$.

After integrating, all the terms on the right of (10) together are $o(b_l t^2)$. For clarity, multiply (9) by $1+h/H$ and divide by $a j^{-18}$, a lower bound for $b_l$. The transition term tends to zero by (7), since $(1+P)/M^2\le M^{-2}+a e^{-j^{90}}$. The earlier terms cost at most $C j^{18} a^2$, and the current term at most $C j^{18}(j^{-32}+1/M)$. The tail still vanishes since $h/H\le2^{2J}$. Also $(h+j^2/M^2)P=o(a j^{-18})$ by (4) and (7). The scaled order-zero terms for (5) cost $C h^2\le C t^2/M^2$. For the other groups in the scalar use the order-zero estimate at earlier groups and (3) multiplied by $C t^2(1+h/H)$ at later ones. This last factor follows from the ordinary second derivative bound on the smoothed sine. Both costs are $o(b_l t^2)$.

Since $H/h_l'\to0$, (6) and separation now give, uniformly under (7) and $H_s\ge\delta$,
$$
             \mu_{-s}(B(x,t))\ge c_\delta a_j j^{-18} t^2 .           \tag{11}
$$
The positive factor multiplying the scalar in the limiting equilibrium is fixed throughout. It is included in $c_\delta$.

## Choosing the index

Use the first sufficiently large $j$ satisfying (7). It exists for any fixed disk since the measure is finite, and tends uniformly to infinity as $t\downarrow0$. If the preceding index failed the size condition then (4) gives $\omega(t)\le a_j^2$. Otherwise $P>D_{j-1}$. Because
$$
       \log D_{j-1}=(1/2+o(1))\,4^{j-1},\qquad -\log a_j=4^j,
$$
one has $c_\delta a_j j^{-18}\ge (1+P)^{-8-\epsilon}$ for all sufficiently large $j$. This proves (1).

The estimates concern one and the same pressure for all disks and signs. They still permit singular concentration. In particular this construction uses a different series from the long blocks giving small truncated overlap, so those two conclusions cannot be combined on one immersion without another argument.
