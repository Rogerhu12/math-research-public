# R2591. A quantitative global characteristic preparation by an actual conformal world motion

On every original R2151 native time slab rescale its clock to $0\le u\le1$, put $z=2u-1,\ s=1-z^2$, and set $b=\delta s (T_{1400},T_{4200},T_{7000})(z)$. At every material point use the same real spatial transformation
$$
 Y_t=S_b(P_t)=\frac{P_t-b|P_t|^2}{d_b(P_t)},\qquad d_b(P)=1-2b\cdot P+|b|^2|P|^2 .
$$
All slab endpoints retain the original material positions and the original initial metric. The formula specifies every spatial point and every real clock. The following bounds use the entire sphere and every unit initial-metric direction.

| $\delta$ | Lower normal-curvature RMS on every slab | Upper norm, scalar time-mean inverse | Added relative metric error, ppb | Upper total, ppb | Lower reach |
|---|---:|---:|---:|---:|---:|
|$2^{-30}$|$2.11492\,10^{-11}$|$4.72831\,10^{10}$|11.563549|18.964398|.33079999390|
|$2^{-36}$|$3.30456\,10^{-13}$|$3.02612\,10^{12}$|.180681|7.581530|.33079999990|
|$2^{-40}$|$2.06535\,10^{-14}$|$4.84179\,10^{13}$|.011293|7.412142|.33079999999|
|$2^{-44}$|$1.29084\,10^{-15}$|$7.74685\,10^{14}$|.000705783|7.401555|.33079999999962|

The RMS is with ordinary uniform time on the chosen slab, normalized to mass one. For the last row added positions have norm $<9.487\,10^{-13}$. The inverse entry controls one prescribed scalar time mean by $w(t)=k'(t)f/\int k'^2$, on each frozen material ray. It has no implication that arbitrary time-dependent strain is attainable at this cost. No row claims an improvement in the full original metric error.

**Whole-time lower bound.** For an initial-unit direction let $k=B(v,v)/g(v,v)$ be its true normal curvature, and $n$ the current unit normal. The conformal law gives $g'=d_b^{-2}g$ and $k'=d_b k-2(b-|b|^2P)\cdot n$. In fact the ambient metric is changed by $e^{2\phi}=d_b^{-2}$. The normal second form is multiplied by $e^\phi$ after subtraction of $\partial_n\phi\,g$, which gives this formula. Let $D>0$ be the fixed common time denominator, $w$ the area factor of a $g_0$-orthonormal pair, and let $Q=D^5 w g(v,v)$. Form $A=Qk,\ V=Q(Pk+n),\ C=Q(|P|^2k+2P\cdot n)$. These are polynomials in $z$ of degrees at most 678, 679 and 680, by clearing the three position derivatives of R2523. Consequently $E=Qk'=A-2b\cdot V+|b|^2 C$ is a polynomial of degree at most 14,684.

Use the norm with weight $s\,dz/(\pi\sqrt{1-z^2})$. The seven carrier centers $0,1400,4200,7000,2800,8400,14000$ have disjoint bands in this weighted inner product: products of the coefficient polynomials including $s,s^2$ and the weight have degree at most 1370. Each squared nonzero carrier contributes one half of its coefficient norm squared. Expanding the squares $T_k^2=(1+T_{2k})/2$ gives
$$
 \|E\|^2=\|A+\tfrac32\delta^2s^2C\|^2
   +2\delta^2\|sV\|^2+\tfrac38\delta^4\|s^2 C\|^2 .
$$
The identity $Qn=V-PA$ and the triangle inequality therefore give
$\|sQ\|\le[(\sqrt2\delta)^{-1}+(1+\sqrt6)R]\|E\|$ for $R\ge\sup|P|$.
Here $\int s^3 dz/(\pi\sqrt{1-z^2})=5/16$, and the weighted measure is at most $2\,du/\pi$. With $\eta=7.400849\,10^{-9}$ and $\rho=\max D/\min D$, this proves
$$
 \|k'\|_{L^2(du)}\ge
 \rho^{-5}\!\left(\frac{1-\eta}{1+\eta}\right)^2
 \frac{\sqrt{5\pi/32}}{(\sqrt2\,\delta)^{-1}+(1+\sqrt6)R}.
$$
In particular the prepared full sphere has no time-identical characteristic in any direction on any slab. R2523 and R2555 yield any localized spatial averaging gain below $1/58736$, with their negative-time norm. This conclusion applies to the constructed movie, not by continuity in the reverse direction to unmodified R2151.

**Geometry and reproducibility.** Let $B=\sqrt3\delta,\ r=BR$. The certified original signed-position boxes give $R<1.792133533$ throughout the clock (all 387,072 rows). At 1700 bits, Bernstein subdivision of the barycentric and weighted native time denominator gives $\rho<1.185948,2.127949,1.998128$ on the three slabs. The metric increment is at most $(1+\eta)((1-r)^{-4}-1)$, and the displacement at most $(3BR^2+B^2 R^3)/(1-r)^2$. Immersion and injectivity follow because $S_b$ is an ambient conformal diffeomorphism on this bounded region. The chord identity is $|S_b(P)-S_b(Q)|=|P-Q|/\sqrt{d_b(P)d_b(Q)}$. The directional Hessian norm on a unit direction is at most $2B/(1-r)^3$: the conformal connection formula uses $2v\langle v,\nabla\phi\rangle-\nabla\phi$, of norm $|\nabla\phi|$. Taylor expansion on the straight chord and the tangent-plane reach criterion give
$$
 \operatorname{reach}(Y)\ge
 \left[(1+r)^4\{(1-r)^{-2}/.3308+2B(1-r)^{-3}\}\right]^{-1}.
$$
These bounds retain the strict diameter-normalized reach and both amplitude margins. All eight tested amplitudes and the complete denominator subdivisions appear in the public archives.

Herbert Federer, *Curvature measures* (1959), Theorem 4.18. [Original reach criterion](https://doi.org/10.1090/S0002-9947-1959-0110078-1) · [Immutable verifier](https://github.com/Rogerhu12/math-research-public/blob/b1b2b7542b097b11231a9a4070de1fe2064a9cec/.github/workflows/larger-6b811939-explicit-global-conformal-characteristic-averaging-and-reach-for-the-real-movie.yml) · [Three public archives](https://github.com/Rogerhu12/math-research-public/actions/runs/48954606751). Their JSON SHA-256 values in slab order are `592eefa7f4b2f84388f71a4eb385ac8ed03c4610ee883ab468da17ef051cbd16`, `d6e4538a7a851c59d159846bad1819c9584825934b48753aa1122917fbe45884`, `53bb9cda57def3abf1d71ac364b25fb932940d33ec9913e7c33bb6283db37ccf`.
