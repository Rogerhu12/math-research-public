# R491. The actual frozen negative circular and mixed rows have a common quantitative Gevrey-2 tail

For the exact R407 frozen negative belt, with the material angle of period $\pi$, every nonzero physical frequency $n$ satisfies
$$
 |\widehat {C_*}(n)|,\quad |\widehat {Q_*'}(n)|
       \ \le\ 24\exp(-\gamma\sqrt{|n|}),\qquad \gamma=2\cdot10^{-13}.             \tag{1}
$$
The hat uses normalized complex Fourier coefficients. In particular each complete two-sided tail past $N\ge1$ is at most
$$
 48e^{-\gamma\sqrt N}\left[1+\frac{2(1+\gamma\sqrt N)}{\gamma^2}\right].       \tag{2}
$$
These constants concern the genuine target, including arbitrarily high frequency. They give an asymptotic price. For the low and intermediate rows the independently enclosed physical donor coefficients are much more accurate.

## Initial data in material angle

The [frozen integer waist](../notes/2026-12-05-a95a6ced-frozen-waist-integer-fourier.md) bounds its bump multiplier by $12e^{-\sqrt{.022|n|}}$ times the coefficients of a triangle of total absolute sum at most two. The true factor $.15/(1-m)$ is below $.156$. Thus the true raw curvature radius $f=\rho(\psi(r))$ satisfies $\|\partial_r^k f\|_\infty\le4\cdot182^k(k!)^2$. For $k\ge1$ use $s^{2k}e^{-s}\le(2k)!$ and $(2k)!\le4^k(k!)^2$; the zeroth bound follows from the actual waist range. The seven-term raw normal clock has $\|(\psi')^{(k)}\|\le2\cdot14^k$ by the explicit coefficients. For every integer $m\ge0$, $\sum_{i=0}^m{m\choose i}^{-1}\le3$. The physical clock $F=d\theta/dr=f\psi'$ therefore satisfies $|F^{(k)}|\le24\cdot182^k(k!)^2$ and $F>.67$. The latter uses $f>.733$ and $\psi'>.916$. Differentiating $F(1/F)=1$ inductively gives $|(1/F)^{(k)}|\le1.5\cdot7000^k(k!)^2$, since $(24/.67)/(7000/182-1)<1$.

More explicitly the material derivatives are $f_k=(F^{-1}\partial_r)^k f$. Induction gives
$$
 \|\partial_r^l f_k\|\le4\,7000^{k+l}(4.5)^k ((k+l)!)^2 .
$$
In the product rule for $\partial_r^l(F^{-1}\partial_r f_k)$ the sum of normalized factors is at most $\sum_{i=0}^l{l+k+1\choose i}^{-1}\le3$. This proves the induction since $3(1.5)=4.5$. In particular $\|\partial_\theta^m\rho\|\le4\cdot31500^m(m!)^2$.

## Two dissipative evolutions and all orders

Use R400 equations (2),(3) on the same true belt, with its $x$ coordinate increasing from the waist to $c^{1/3}$. Switch at $x=.42$. On the early piece the two fields are $P=u/n-v,Q=-u/n-v$. On the late piece they are $X=u-nv,Y=-u-nv$. Here and only in the evolution $n=\sqrt{-K}$ is the positive radial function, and $u=B/C$, $v=1/C<0$. Both early fields start at the true physical curvature radius $\rho$. Write $J$ for an upper bound for the largest first angular derivative of the transformed pair and $L$ for an upper bound for its largest absolute value at that time. Use the coefficients $\zeta,w,z,\beta$ of R400(4) per unit $x$. In particular $\beta\ge0$, $z=n^2$ early and $z=1$ late. Put
$$
 \frac{d\log B}{dx}=\zeta+\beta\{1+9z\max(1,L^2)\}
                         +w(3J+8),\qquad B(0)=4\cdot10^9.                  \tag{3}
$$
At the switch multiply $B$ by $\max(1,n_s)$. The $B$ in (3) is a derivative bound; a physical mixed entry occurs only in $u=B_{\rm physical}/C$. All coefficient bounds below give $J^2<B$.

For both transformed components at every order $m\ge2$,
$$
 M_m\le (m!)^2 B^{m-1} .                                                  \tag{4}
$$
The initial estimate follows from the previous section, $4(31500)^2<4\cdot10^9$. In the differentiated true transport commutator the $k=1,m$ terms cost at most $(m+1)J M_m$. Normalize the other terms by $(m!)^2B^{m-1}$; their combinatorial factors are $(m-k+1)^2/{m\choose k}$. Their sum is below $4m$. Indeed for $2\le k\le m-2$ each is less than two and at $k=m-1$ it is $4/m$. At a first exit the cubic reaction costs at most $9\max(1,L^2)(m!)^2B^{m-1}$. The sum of reciprocal multinomial coefficients is at most nine by the two successive binomial sums. In each term a single positive-order factor has order $m\ge2$; two or three positive factors with one or more first derivatives are covered by $B\ge\max(1,J^2)$. The linear singular matrix has one-sided norm $\zeta$ at every order. As $3(m-1)\ge m+1$ and $8(m-1)\ge4m$ for $m\ge2$, scalar comparison with (3) proves (4). The switch multiplies all true jets by $n_s$ and the exponent $m-1$ is at least one. The last-interval inequalities remain valid through its limiting endpoint without dividing by the vanishing $n$.

For completeness the initial limiting step need only use R400's two previously bounded jets. One may start the early regular system at $x=\epsilon$ with $P=Q=\rho$ there. On a fixed small initial interval the signed maximum comparisons for the zeroth and first differences from the true early solution use only its bounded two angular derivatives, an integrable $w,\beta,\zeta$, and a bootstrap within one unit in $C^1$. The singular matrices are the same and dissipative. These are the $j=0,1$ commutators in R400(7), with the true solution as reference and zero residual. The initial $C^1$ difference tends to zero by the true waist limit. The strict-start solutions therefore converge in $C^1$ on that interval, and their first-derivative bounds differ from the recorded true $J$ by $o(1)$. Applying the order induction there with $L+o(1),J+o(1)$ gives the bounds at each fixed positive time by weak-* convergence of the bounded derivatives. Higher initial compatibility is thus unnecessary for this argument. On compact strict intervals ordinary smooth hyperbolic evolution continues the induction for the true field. Limits of adjacent derivative orders identify classical angular derivatives at the terminal time after the unscaled $v$ comparison below. For $u$ one can also use R400(1), whose coefficients at each fixed order have bounded, integrable angular norms by (4) applied to $u,nv$.

## Recovering the unscaled true circular curvature

On the late piece put $c_x=(ds/dx)/a$, $A_0=\max(1,L)$ and $S=1+XY$. The true unscaled equation is
$$
 (\partial_x-c_xu\partial_\theta)v=-c_x v u_\theta+\beta v S .
$$
We use the whole upper bound $B_{\max}$ from (3), set $P_v(.42)=2B_{\max}$ and evolve
$$
 (\log P_v)'=c_x(2J+15)+2\beta(1+3A_0^2).                               \tag{5}
$$
Then $\|\partial_\theta^m v\|\le V P_v^m(m!)^2$ for every $m\ge0$, with $V=2.469$. The actual zeroth bound holds throughout, including the switch. For the initial $v$ derivatives use the early $v=-(P+Q)/2$ and (4), with the independently bounded $J$ at order one.

In the differentiated transport speed, order $k=1$ costs $mJ$ times the majorant. The sum of the $k\ge2$ terms costs at most $4m$ times it, using $(B/P_v)^{k-1}(m-k+1)^2/{m\choose k}$ and also the $k=m$ term $\le1$. In the differentiated $vu_\theta$, the term with zero derivatives on $u_\theta$ costs $J$. The terms with $k\ge1$ derivatives on $u_\theta$ cost in total at most $\sum_{k\ge1}2^{-k}(k+1)^2=11$. For $S$, Leibniz and the order estimates give $\|S^{(k)}\|\le(1+3A_0^2)B_{\max}^k (k!)^2$. Its product with $v$ costs at most $2(1+3A_0^2)$ times the majorant, as $B_{\max}/P_v\le1/2$. Multiplying (5) by $m$ pays these three contributions for $m\ge1$. As in R400 the central characteristics reach the physical root. The equations with one additional bounded angular derivative yield uniform continuity up to this endpoint at each order, or one may pass each distributional derivative to the root using the uniform bound one order higher and uniform convergence at order zero.

## Pricing this actual negative body

The [integer observer](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/gevrey.mjs) uses the exact source of the original frozen seven-angle [radial and first-jet certificate](../notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md). It retains its already-proved waist rectangle and the original 8736 closed radial cells, and adds the two new derivative-price integrals. It does not select or run any angular PDE trajectory. In the original notation $E=X$, $L_-=Y$, and $G=\max(2|v||E_\theta|,2|v||(L_-)_\theta|)$. Before $x=.42$ the old gradient observer runs on $G/n$, thereafter on $G$; thus dividing by $2\inf|v|$ gives the required true first-jet bounds. Before the switch use the existing upper radius bound $h\sqrt{H^2+V_{\rm osc}^2}/(HZ)$ recorded as `wm`, for $\max(|E|,|L_-|)/n$. Afterwards use its raw bound $U$. The old variable `ss` is $ds/dx$ and `z` in that scalar code is the oscillator $Z=1/a$. For the logarithmic singularity use
$$
 (\log n)_x=\frac1{2x}-\frac{3x^2}{2(c-x^3)}-2b-2b_2 .
$$
Here $b=(3/2)V_{\rm osc}/Z=\beta$ per unit $x$ and $b_2=(3/2)V_{\rm osc}x(c-x^3)Z/(H^2+V_{\rm osc}^2)$. Take only the negative part early and positive part late, using the nonsingular side of each cell endpoint. The [outward receipt](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/gevrey.json) gives $L<1.751$, $J<57.430$, $|v|<2.469$, $n_s<1.408$, and the integrals in (3),(5) below $20.289,12.817$ respectively. The coefficientwise inequalities apply on every angle and time; all cells and the last partial interval are covered. The resulting $B_{\max}\le3.6608\cdot10^{18}$ and $P_v\le2.708992\cdot10^{24}$.

At the true root $|v|>1.24047084$. Differentiating $v(1/v)=1$ again as for the initial clock gives $|(1/v)^{(m)}|\le.807 [P_v(1+2.469/1.24047084)]^m(m!)^2$. The common bracket is below $10^{25}$. The product with $u$ uses the same reciprocal-binomial sum at most three, $L<1.751$, (4), and the first-jet bound. With $a_*^2<1.323$, both $C_*=-1/v$ and $Q_*'=-a_*^2 u/v$ therefore have $m$th derivative bounded by $6(10^{25})^m(m!)^2$. Integrate by parts $m=\lfloor\sqrt{|n|/(4\cdot10^{25})}\rfloor$ times, using $m!\le m^m$ for $m\ge1$. This yields (1) since $\log 2/\sqrt{10^{25}}>\gamma$. Summation over the two frequency signs using the monotone integral gives (2).

At the label $n_j=r_j^{-3/2}$ for the [dyadic metric rings](../notes/2026-12-06-e68bc6c3-matching-ordered-controls/root-scales.md), the right side of (2) is less than $10^{-6}e_jr_j^4$ for every $j\ge60$ (round the lower Fourier threshold upwards). To check it, $L_j=\gamma\sqrt{n_j}=2\cdot10^{-13}2^{7.5+.75j}$. At $j=60$ it exceeds $1270$, hence $L_j>(j+10)^2/4$ subsequently by its consecutive ratio $2^{.75}$. The logarithm of the prefactor of $e^{-L_j}$ in (2), plus the logarithm of $10^6/(e_jr_j^4)$, is bounded by $78+\log(1+L_j)+(4(j+10)+j^2/16)\log 2$. This is less than $(j+10)^2/4$ for $j\ge60$, using $\log(1+L_j)<.53(j+10)$ and $\log2<.694$. This comparison is between the genuine donor's Fourier tail and the size of an admissible *metric coefficient*. The positive disk's actual angular gain at that label and its own circular tail are separate data for the inverse problem.
