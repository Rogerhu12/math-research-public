# R4499. A physical correction across the internal radial boundary of two strips

Keep the R3979 field and use R4171's notation for the added compact fields. Take each selected row $(l,r,k,\alpha)$ in the last array of [49350520295](https://github.com/Rogerhu12/math-research-public/actions/runs/49350520295). Its support is the **whole** radial interval from the left edge of $l$ to the right edge of $r$, with width $d$. Normalize the affine radius $u$ and form $s,B$ on this interval, including any internal knot. At such a knot the new correction need not vanish. It still extends by zero through order two at the exterior edges. The arrays list triples $(a_{mj},b_{mj},c_{mj})$ in R4171's order, with $m=0,112,-112,248,-248$ and $j=0,1,2$ varying fastest. Take these exact dyadic entries. The additional $(V_r,V_q,h)$ is
$$
 AB\sum_{m,j}s^j\left(
 .00265d\,a_{mj} w_{m,+},
 .00265d\,b_{mj} w_{m,-},
 .00045\min(1,(d/.01)^2)c_{mj}w_{m,+}
 \right).
$$
Only one such row is used in any open strip. Use no other added fields there. The interval widths lie between $.0015$ and $.015$. Use R4171's angular parity and the common time cutoff. The fitting samples and LP tolerances have no role after the choices are fixed.

### Geometric bounds

The absolute coefficient sums by component are at most $3,3,1$, checked after truncation to multiples of $1/16384$. Therefore R4171's $|V|<.007,\ |DV|<.45$ still hold. For $B s^j$ the value and two derivatives in $u$ cost $1,7.5,60$ using $24+2(3.5)4+8$ for the second. Each of the two angular translates has value and two derivative bounds $1,312,312^2$. With the height scaling above, the additional chart bounds for value, first and second partials in the order $r,q,rr,rq,qq$ are
$$
 .0009,\quad .675,\quad .2808,\quad 540,\quad 210.6,\quad 87.6096.
$$
The gradient and Hessian Frobenius bounds are below $.732,625$. R4123's intrinsic conversion gives additional costs below $3.33$ and $(625+5.4\cdot3.33)/.22^2<13300$. Adding R3979 gives intrinsic bounds below $.063,24.5,58000$. These meet the same R3979 realization hypotheses without changing the $.00012$ allowance.

### Enclosure

On each affected original strip keep the $284,2304,480$ mesh of R4171 and both signs. The radial degree contributed by the added height is now eight, so the R3530 product has degree at most $60+6+8=74$. In angle its degree is at most $3\cdot183+32+32+312<933$, and in time at most $96+2<114$. Use the same upper degrees for all terms together. The normalized radius in the code has two extra rounded affine coefficients between zero and one. With each coefficient accurate to $10^{-14}$ the absolute argument error is below $3\cdot10^{-14}$. By the displayed derivative bounds and direct power products, $3\cdot10^{-12}$ covers the resulting value and unscaled radial derivative errors including arithmetic. The factor $1/d$ in the latter cancels against the velocity scaling. The angular bounds and $10^{-10}$ first order velocity allowance in R4171 still apply. For height the additional error is below $10^{-12}$ in scalar value by the absolute coefficient sum and $10^{-11}$ in each angular factor. Even multiplication by $2\cdot 4.81^2\cdot20\cdot5.78$ costs below $10^{-8}$ in this term. As in R4171 use $.000003$ after division for added arithmetic.

Apply both R4159 arithmetic reductions to the older printed bounds. The velocity derivative $.45$ instead of $.41$ still gives below $.000005$ in its displayed Lie product. The height and its absolute mass remain below $.064$ and $.14$. Thus the unfiltered nodal cost before the $3.84$ gain drops by $.000060$ and the restoration drops by $.000020$. In the signed division, use the denominator corresponding to the sign **after** these reductions, or bound the saving by $(3.84\cdot.000060+.000020)/1.1$.

### Choices and price

Select all six rows of the report, using the following original strip numbers and translates. The fourth column bounds the printed linear test before any of the reductions in this note.

| First | Last | $k$ | Printed upper below |
|---:|---:|---:|---:|
|781|782|1548|.401281651|
|88|89|1894|.404182304|
|51|51|992|.401846876|
|98|98|1384|.402202506|
|58|58|1896|.403327989|
|479|479|227|.401207079|

Take R4523's realization with $.000005$ in place of $.00012$, including the witness below. The saving in each printed upper bound after both extra charges is above $.00021963$. Thus the entire joined support $781,782$ costs below $.401063$, and $479$ below $.400988$. This gives an actual improvement on the former support from the R4171 witness retained in R4523. The values on each support also apply to any selection of these **whole** rows with other disjoint corrections satisfying the same uniform bounds. They concern the original independent labels before the material inverse. Use the same zero endpoint collars, which cost below $.391$ there.

For a complete motion use R4171 on the other changed strips $31,34,737$ and R4159 on $721$. Their respective printed bounds are below $.399783,.400470,.399667,.400685$, before the $.000003$ additional cost and realization. All remaining strips keep R3979 and cost below $.401902$ by R4503. Retain R4171 outside. The true whole-motion price $M$ thus obeys
$$
 .402664 < M < .403963 .
$$
For the lower bound use the R4083 test on strip 89 at time, radius and angle indices $(287,149,2273)$, including the interior clock at full weight. Its raw norm exceeds $.402935212$ and the printed lower test exceeds $.40259263$. Add R4159's $.000080$ and pay $.000003+.000005$ as above. This global enclosure and the local decrease on $781,782$ alone make no strict comparison of the two global maxima.

SHA-256 of coupled-report-0.json

    e2189e97eb9d74135811147f16d862b68f03801b1ecb42337e3cda21436c66b3
