# R4159. Five independent corrections before the time cutoff

Keep the same B initial surface and the simultaneous choice of R4083, retaining all comparison witnesses of the earlier members. Replace R4123's field by the following one on the same domain, with the same prescribed positions. The true whole-motion price satisfies
$$
 .40669<M<.40839<.40842 .
$$
Hence this is a twentieth strict decrease on that reference. No comparison of finite samples is counted.

### Compact fields

Start with R3979, **without** its successor's extra field on 721. On five strips add the fields below. Use $u,t$ and $B,A$ of R4123 separately on each strip and $d$ its width. Set $s=2u-1$ and
$$
 w_\pm=\cos^{64}(q-k\pi/4096)\pm\cos^{64}(q+k\pi/4096).
$$
Use the following additional $(V_r,V_q,h)$, before applying the time cutoff:
$$
 AB\left(
 \lambda d\,w_+ (a_0+a_1s+a_2 s^2),\
 \lambda d\,w_- (b_0+b_1s+b_2 s^2),\
 .00045\min(1,(d/.01)^2) w_+c
 \right).
$$
Set $\lambda=.00225$ for 58 and 479, $.0033$ otherwise. Use these exact dyadic entries:

| Strip | $k$ | $a_0$ | $b_0$ | $a_1$ | $b_1$ | $a_2$ | $b_2$ | $c$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 58 | 1896 | 1 | 1 | −1 | −1 | 0 | 0 | 1 |
| 479 | 227 | −.708984375 | .074951171875 | .23583984375 | −.0712890625 | 0 | 0 | −1 |
| 51 | 992 | .125 | .247802734375 | 1 | .496337890625 | .271728515625 | −.3349609375 | 1 |
| 89 | 1894 | .147216796875 | 1 | −.04541015625 | −1 | −1 | −1 | 1 |
| 721 | 733 | −.66357421875 | .055419921875 | .4091796875 | −.417724609375 | .62255859375 | 1 | −1 |

Use [49251126441](https://github.com/Rogerhu12/math-research-public/actions/runs/49251126441) for 58 and 479 only and [49267779281](https://github.com/Rogerhu12/math-research-public/actions/runs/49267779281) for the remaining three. The fitting rounds select these constants, with no accuracy requirement on those rounds.

The same parity and triple boundary zeros as in R4123 give $C^2$ extension by zero. The nonzero regions do not overlap, so take maxima of their bounds. All widths are in $(.0015,.015)$. With $|a_i|,|b_i|,|c|\le1$ and $|B'|<3.5$, $|B''|\le24$, the height cost is at most $.0009$, the two directional costs at most $.315,.0576$, and second-order costs at most $216,20.16,3.687$. Here use the height factor with $\min(1,(d/.01)^2)$ before dividing by $d$ or $d^2$. With R4123's norm conversion this gives total intrinsic bounds $.063,23,49500$ by R3979. For the two velocity components together use
$$
 \sqrt2\cdot .0033\,d\,6,\quad
 \sqrt2\cdot .0033\cdot2(3\cdot3.5+6),\quad
 \sqrt2\cdot .0033\,d\,3\cdot128
$$
for value and first derivatives. Combining the two derivative bounds by quadrature, the combined bounds on $V,DV$ are below $.007,.41$. R3979's realization applies as before, with full weight on the witness below.

### Two arithmetic refinements

On 51 and on the R4123 lower witness we can use $.000010$ instead of $.00005$ in $d_0$ for the Lie term and $.000015$ instead of **each** of R4083's two $.000035$ normal-product charges. Keep $2.7(d+.0000002)$ for normalization, even for these smaller heights. Thus $d_0$ decreases by $.000040$, $\delta$ decreases by $3.84(.000060)$, and the combined return $.000070$ becomes $.000050$.

For the first replacement use R3494 with the tighter velocity bounds proved here and in R4123. In the original nonuniform field the mass per radial control is below $.139$ with derivative factors at most $6\cdot264,320$. Indeed the four controls of the cubic in local Bernstein form have absolute row sums at most one, and differentiating costs at most six times the inverse width. The angular and temporal basis functions have magnitude at most one. Thus $10^5$ unit roundoffs give error below $10^{-10}$ in the velocity and $10^{-8}$ in its derivative in tensor norm, allowing also the extra patch. For example twice $10^5\cdot 2^{-53}\cdot .139\cdot6\cdot264<5\cdot10^{-9}$. Use the R3494 allowances for the metric and its derivative. The total in the framed Lie term, including the linear contractions with these errors, is bounded by
$$
 4.81^2\big[2(.41)(5.1\cdot10^{-8})+.007(1.7\cdot10^{-7})
             +2(6.26)10^{-8}+28\cdot10^{-10}\big]<.000005.
$$
Here $6.26,28$ cover the metric and its derivative by the $2.5,5.4$ bounds. The velocity arithmetic bound can be taken before cancellation in the angular or time contractions, applying the same metric bounds termwise to the velocity basis errors. For the short matrix arithmetic and the last time row use even 500 unit roundoffs on
$4.81^2[2(6.26)(2\cdot.139\cdot6\cdot264)+28(2\cdot.139)]$, below $.000001$. The extra patch arithmetic is charged separately below and as in R4123.

For the second replacement both heights have magnitude below $.064$ and the absolute height mass remains below $.14$. R3530 and R4083 give
$$
 5.78\cdot2\cdot.064\cdot4.81^2(6\cdot10^{-7}+1.02\cdot10^{-8})<.000011 .
$$
The short contractions and the evaluation of the height use less than $.000001$ more by R4083. For restoration R3530 uses spatial and temporal errors each below a fifth of the corresponding jet allowances. Even for the final return from the temporal proxy, with $6\sec(32\pi/192)$ replacing $6$, the same $.000015$ suffices. The second replacement therefore applies at both stages.

On R4123 use the same full-weight witness already chosen. In R4083's point subtraction the decrease is at least $.000040+2(.000020)=.000080$, since the divisor $1-\kappa$ is at most one. The linear lower price there exceeds $.408464+.000080$, giving a true lower price above **$.40842$** after realization.

### All clocks

On the other strips R3979 already gives linear upper bounds below $.406820$ by its six signed reports, taking the maximum over the individual strips after the five exclusions. Apply R4083's two reductions also to these strips. In $\delta$ replace $.00025$ by $.000035$ and replace $.000284$ on return by $.000070$. Since both branches of the final division have slope at least $1/1.1$, the linear upper bound decreases by at least
$$
 (3.84\cdot .000215+.000214)/1.1>.000945,
$$
giving below $.405875$.

On the five changed strips use R4123 with $284,2304,480$ intervals. The radial degree is at most 74, and $74/284<69/260$. The other degrees are unchanged. The same frame and inverse-area bounds are included in both tests. R4123's small-height comparison still works with total absolute height mass below $.138272+.0009$. To its angular arithmetic charge add the cost of the extra radial factors. The normalized radial coordinate has absolute error below $2\cdot10^{-15}$ by the Arb export. With fewer than 60 roundings for the powers and products, the two unscaled polynomials $B s^j,\ (B s^j)'$ have errors below $10^{-12}$ in local coordinates. The derivative is divided by $d$ only after multiplication by an amplitude carrying $d$ or $d^2$ for small widths. The velocity error thus stays below $10^{-12}$ in physical coordinates for value and first derivatives. Take another $.000002$ in the framed tests before division as in R4123.

In order $58,479,89,721$ the four reported linear upper bounds before adding this extra charge are below $.403008,.402041,.404151,.400685$. On 51 the original bound is below $.408511$. The numerator of the correction to $.4000$ in the final signed division is positive there. If it stays positive after the reductions, the bound decreases by at least $3.84(.000060)+.000020$, since $1-\kappa\le1$. Otherwise it is already at most $.4000$. Thus before the extra charge this last bound is below $.408261$. Even allowing $.000003$ after division since $\kappa<.1$, and $.00012$ on realization, the maximum is below $.40839$.

On 51 at indices $(290,197,1230)$ of time, radius and angle the raw norm is above $.40709898$. Use $k_0<.00563956$, original $d_0<.000171965$ and $d<.000017973$ in R4083. The reported lower test before the reductions exceeds $.406743$. Include this interior clock with full weight. After the $.000080$ gain, $.000003$ extra charge and $.00012$ realization, the true price exceeds $.40669$.

Keep the earlier accurate intervals and the exterior and disk bounds of R4123. This proves the asserted comparison.

SHA-256 of the two reports

    d639c9009974abd68374e169fd583693f81568c26dad139d0d98355c5a5fc096
    6d175039f0af06950703d0e469f6090e825d52e8511daea7a7635c43317caf3b
