# R1627. The entire strong waist needs delayed curvature recovery even with a free pole

**Proved.** Keep the actual long, thick [R1383 belt](R1383-a-finite-rotational-sector-reduces-a-macroscopic-movie-to-one-static-closure.md) ($c=3.82,\ L=.12635$), including its two rotating sectors. In a tenth-diameter-reach static receiver, even on one side, suppose the remaining metric is radial and smooth up to a regular material pole. The receiver is allowed to lose all spatial symmetries outside the belt. Let $s$ be distance along a material meridian from the waist and write
$$
 p=r',\qquad a=p^2+Kr^2,\qquad g=ds^2+r^2dq^2.
$$
If $K$ is nondecreasing all the way to this pole, then
$$
                        a(.14)<.9. \tag{1}
$$
There is **no** assumption that the end metric is exactly round on any open set. In particular a fast transition to a round cap is impossible on the long belt as well, despite the existence, shown below, of a closed thick realization of the same intrinsic data with a circular waist. This distinction matters for using the sector modification: it needs the actual belt, not just its metric.

The short alternative in [R1623](R1623-a-spectral-balance-and-a-minimum-travel-length-for-the-short-waist.md) had different belt parameters. Its general $L^2$ mixed-curvature estimate does not pay the travel over $.12635$. We use the meridional entry twice integrated, and the sign on the *whole* known belt. See also the [independent whole-surface designs](../notes/2026-12-10-r1627-static-stresses-and-whole-position-fields.md).

## The spectral budget for a free pole

Use $P,W,V,\ell,m,n$ from R1623. Here $a'=r^2K'\ge0$, $a(0)=-A$ with $1.640<A=1.91r_0<1.642$ and $a=1$ at the pole. The balance (1) there applies all the way to the pole. Indeed if $a<1$ up to the endpoint, the same first-mode estimate applies with $b_*$ the pole: $P_1$ tends to zero there by bounded curvature, and $(1-a)^{-1}|P_1|^2\to0$ by $P_1'=(a-1)W_1$. The proof by truncated sums is otherwise unchanged.

With normalized complex Fourier coefficients put $f=P(0)$, up to overall sign. The cutoff $w$ of R1383 gives $f=\lambda w\cos^{16}q-1/2$, with $\lambda<2.554$. The second coefficient is real. By the monotone weight estimate of R1623 and the total removed mass $J<.0008$ from $I>.30847$,
$$
 4/9\le f_2\le \tfrac12\frac{(8/9) I+J}{I-J}<.448,
 \qquad
 \langle f^2\rangle
 \le (2.554)^2{32\choose16}2^{-32}-1/4<.664 .
$$
There are no odd modes. Hence the entire budget is
$$
 B^2=\sum_{k\ne0}\frac{A}{k^2+A}|f_k|^2
 \le \frac{1.642}{4+1.642}2(.448)^2+
       \frac{1.642}{16+1.642}\big(.664-2(4/9)^2\big)<.143. \tag{2}
$$

## Two integrations on the actual shoulder

For any periodic field $h$ write $[h]_2=\sqrt2|h_2|$, the norm of the pair of modes $\pm2$. If $h$ lies in an interval of width $d$, then $[h]_2\le\sqrt2 d/\pi$: rotate the coefficient to its real part, subtract the lower endpoint and integrate the positive part of the cosine. On the prescribed belt we have $-3.82\le\ell<0$ in the orientation making the waist angular curvature positive. Indeed $\ell=-2k^2 UV/(U+V)$ with $U,V$ strictly positive throughout the cutoff solution by R1383 and the [full-width characteristic construction](R1381-an-exact-embedded-moving-shoulder-of-full-width-on-the-strong-waist.md). In particular $[\ell]_2<1.721$. Beyond the belt $|\ell|\le5.32$ by the same actual diameter estimate as in R1623, giving $[\ell]_2<4.80$.

Throughout $[0,.14]$ we have $.859<r<.895$. On the known belt $0\le p\le .233$ and $r(L)<.890$ by the given formula. For the next $.01365$ use $p'=(p^2-a)/r$ with $|a|<1.642$. Until a first exit from $.859<r<.895,\ 0<p<.27$, we have $|p'|<2$ and $p(L)>.23$, which exclude the exit. In particular a pole cannot intervene earlier.

The waist mixed entry vanishes. Since $(r^2 W_2)'=r\ell_2$, integration of $P_2'=(a-4)W_2$ yields, for $s\le b=.14$,
$$
 [P(s)-P(0)]_2\le
 \frac{5.642\cdot.895}{.859^2}
 \left(1.721\,(bL-L^2/2)+4.80\,(b-L)^2/2\right)<.118.
$$

Thus $[P(s)]_2\ge4\sqrt2/9-.118>.510$. If $a(b)\ge .9$, the $\pm2$ portion alone through $b$ would spend at least
$$
 (.510)^2\int_{-1.64}^{.9}\frac{4\,dt}{(4-t)^2}
    =(.510)^2\left(\frac4{3.1}-\frac4{5.64}\right)>.150 ,
$$
contradicting (2). This proves (1).

## A closed thick comparison with this very metric

Here is a class of actual metrics excluded by (1) for which an unrelated thinness obstruction is unnecessary. Keep the analytic prescription up to $L$. Continue $a'$ with a nonnegative smooth cutoff from its analytic formula, cutting it to zero within the next $.001$. Add a smooth nonnegative bump to $a'$ supported strictly between $L+.001$ and $.14$ so that $a(.14)=1$; this is possible since the analytic derivative $p r''-r r'''$ is positive and below 9 on the cutoff interval. Set $a=1$ subsequently. Solve for $p,r$ as above. The exterior is then a round meridian since $K=(1-p^2)/r^2$ is constant, and it ends at a regular pole. Reflect in the waist.

For the circular realization take height derivative $z'=\sqrt{1-p^2}$, $z(0)=0$. Up to $.14$ the absolute principal curvatures are $\sqrt{1-p^2}/r$ and $|p'|/\sqrt{1-p^2}$, both below $2.1$, and outward support $r\sqrt{1-p^2}-zp>.78$. On the cap the radius is $R=r(.14)/\sqrt{1-p(.14)^2}\in(.859,.930)$ and its center height is $z(.14)+Rp(.14)<.392$. Thus the absolute curvatures there are below $1.17$, support is above $.46$, and the full radius from the origin is below $1.322$. Both halves have these bounds by reflection.

Consequently all signed offsets through $.44$ are regular with strictly positive ordinary support. Their radial projections are one-sheeted by the sphere covering argument, and the radial height is strictly increasing with signed offset at each direction (differentiate at fixed direction and project on the original normal). This gives reach at least $.44$ for the entire closed comparison and diameter below $2.644$. In particular this metric itself admits an embedding with reach greater than $.16$ of the diameter. Its circular member cannot provide the large material phase of the R1383 waist, and the result above excludes a realization carrying the required hard belt with tenth reach.
