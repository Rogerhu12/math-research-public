# R4655 — A bounded interpolation of the rational Fermat period squares at every positive multiple of an inert local weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-bounded-interpolation-of-the-rational-fermat-period-squares-at-every-positive-multiple-of-an-inert-local-weight.md)。以下保留全部证明正文。

# A bounded interpolation of the rational Fermat period squares at every positive multiple of an inert local weight

Let \(q=19\) or \(37\), let \(\ell\) be a sufficiently large inert prime of \(K=\mathbf Q(\sqrt{-3})\), and write \(t=\ell+1\). Use the [signed rational extreme](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md) \(r_q(s)\) with \(s\) a sufficiently large positive multiple of six. On increasing the fixed lower bound for \(\ell\), this includes every \(s=tm,\ m\ge1\). Put \(\rho(u)=u/\bar u\) in the convention of the [supersingular-disc identity](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md), choose the positive pro-\(\ell\) generator \(\gamma\), and put \(z=\rho(\gamma)^t-1\), of valuation one. Inverting both reciprocity and the weight parameter changes neither the conclusions nor the valuations.

There exists a bounded integral Iwasawa series \(G_{q,\ell}(T)\in\mathcal O[[T]]\) in a coefficient completion with
\[
 G_{q,\ell}((1+z)^m-1)=r_q(tm)^2,\qquad
 G_{q,\ell}(T)=T^2 U_{q,\ell}(T),\quad U_{q,\ell}(T)\in\mathcal O[[T]] . \tag{1}
\]
Its order equals that of the original positive-sign Rubin numerator for the actual Fermat cubic; the quotient of those two series is a unit. The power series
\[
                 \mathcal H_{q,\ell}(x)=
         \frac{G_{q,\ell}((1+z)^x-1)}{\ell^2 x^2}
\]
extends across zero, belongs to \(\mathbf Z_\ell\langle x\rangle\), and satisfies
\[
 \mathcal H_{q,\ell}(x)-\mathcal H_{q,\ell}(y)
                           \in \ell(x-y)\mathbf Z_\ell,\qquad x,y\in\mathbf Z_\ell .
                                                                        \tag{2}
\]
In particular, for all positive integers \(m\), including those divisible by arbitrarily high powers of \(\ell\),
\[
 \frac{r_q(tm)}{\ell m}\in\mathbf Z_{(\ell)},\qquad
 \left(\frac{r_q(tm)}{\ell m}\right)^2
           \equiv \left(\frac{r_q(t)}{\ell}\right)^2\pmod\ell .         \tag{3}
\]
The [direct CM theta comparison](../notes/2026-12-14-the-fixed-cm-theta-quotient-has-the-full-inert-valuations-of-the-rational-fermat-period-and-transports-its-first-digit-across-positive-weights.md) proves its first interval by a unit calculation on individual supersingular sections. Formula (3) continues through the weights at which those separate sections vanish after reduction. A unit on the right of (3) implies finiteness of the entire usual \(\ell\)-primary group of the original \(F_q\).

## The untwisted reference on the same disc

We recall the change of passive row needed to get the rational extreme itself. Write \(\nu=\nu_q\), and use the common old deletions \(N=3\cdot19\cdot37\). Apply the supersingular-disc construction to \(\nu\) and the trivial ideal character \(1\), with local CM curves \(F_q\) and \(F_1\). The [complete old Eisenstein table](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md) includes the trivial character with its full nonaxis restriction at the two split old primes. In the physical Eisenstein series the old primary unit character at 3 remains present even in that row. In particular the row remains in the same geometric weight, with the same horizontal normalization. The local curves at \(\ell\) are identified using the unique cube root of \(q\) in \(\mathbf Z_\ell^\times\), so one may use a common positive signed generator. Both curves have sign \(+1\). We use the Euler-deleted measures \(\mu_\nu,\mu_1\) with the common CM differential and period normalization of (5) in the supersingular-disc identity. Relative period rescalings of these fixed cubic twists are units outside a fixed finite set.

For clarity, on an even CM orbit the Fourier sum for either row is the same orbit scale times \(L_{\ell N}(\overline{D\alpha}\chi,1)\) for trivial or even primitive conductor, and is zero at odd primitive conductor. The sum of lifts from a lower conductor is the same alternating geometric sum: the finite primary factor at the inert rational \(\ell\) is \(-1\) also for \(\alpha=1\), and an anticyclotomic cubic is trivial on the rational uniformizer. The local finite-character period in [Burungale–Kobayashi–Ota, Lemma 3.14](https://doi.org/10.1017/S147474802300021X) is the same in both rows. Thus their cross-multiplied bounded convolution vanishes on every even CM orbit, including each imprimitive character. The bounded uniqueness argument of the supersingular-disc identity applies unchanged. It uses the bounded algebraic Eisenstein germs on the deformation disc and the divergent sum of valuations of the orbit parameters; it does not require the trivial old character to give a cuspidal automorphic form. The augmentation of \(\mu_1\) is a unit for all sufficiently large \(\ell\): the fixed old central value of \(F_1\) is nonzero, the original local interpolation gives the same primitive period as in the rank-zero reference argument there, and the extra old Euler factors have fixed nonzero unit augmentations outside a finite set. Equivalently one may apply the rank-zero statement separately to the original, untwisted conductor-27 CM curve before multiplying its old Euler polynomials. This gives
\[
  (\mu_\nu/\mu_1)((1+z)^m-1)
       = L^{[N]}(D^{2s+1}\nu,s+1)/L^{[N]}(D^{2s+1},s+1),
                 \qquad s=tm.                                          \tag{4}
\]
Indeed the \(s\)th horizontal coefficients are common multiples of these high values, by (2) of the [factorial-weight calculation](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md); (8) of the disc identity performs the convolution. At the study prime, \(D((\ell))=-\ell\) and \(\nu((\ell))=1\). Since \(N((\ell))=\ell^2\), deleting its local Euler factor at the displayed high central value multiplies each row by exactly \(1+1/\ell\), at every weight. These factors cancel in (4). The common horizontal multiples cancel at each fixed weight. Nonvanishing at the positive weights follows from the fixed-conductor result used for \(r_q(s)\).

To restore the old factors, at each unramified \(\lambda\) over \(19,37\) the primitive-to-deleted Euler polynomial at the displayed Hecke value is
\[
 e_{\lambda,\alpha}(s)=
     1-\alpha(\lambda)\frac{D(\lambda)}{N\lambda}
           \left(\frac{D(\lambda)}{\overline{D(\lambda)}}\right)^s .
\]
Omit a ramified factor. There is none to restore at 3. Write \(u_\lambda=D(\lambda)/\overline{D(\lambda)}\). Since \(u_\lambda\) has norm one, \(u_\lambda^t\in1+\ell\mathcal O_{K,\ell}\), and
\[
 b_\lambda=\frac{\log(u_\lambda^t)}{\log(1+z)}\in\mathbf Z_\ell .
\]
The quotient is rational locally because the two logarithms belong to the same anti-invariant line; the denominator has valuation one. Hence \(e_{\lambda,\alpha}(tm)\) is the value at \(T=(1+z)^m-1\) of the integral series \(1-\alpha(\lambda)D(\lambda)(1+T)^{b_\lambda}/N\lambda\). Its augmentation is a unit outside a fixed finite exceptional set, since the subtracted algebraic number has complex absolute value \(1/\sqrt{N\lambda}<1\). Denote by \(E_\alpha(T)\) the product of these restored Euler polynomials, with the prescribed omissions. With \(\beta_q=L(D\bar\nu,1)/L(D,1)\) define
\[
             G_{q,\ell}(T)=\frac{q\beta_q}{9}\,
                       \frac{E_1(T)}{E_\nu(T)}\,
                       \frac{\mu_\nu(T)}{\mu_1(T)} .                    \tag{5}
\]
The signed extreme square formula proves (1) at positive integers. The fixed algebraic coefficient is a unit at large \(\ell\). The reference, the Euler corrections, and the fixed normalization changes are all units, so the order of (5) is the original order. The fixed rank-two points and the integral positive-sign control theorem give order at least two, as in (9) of the disc identity.

## Congruences including the divisible weights

For \(L=\log(1+z)\), \(v_\ell(L)=1\), there is an identity in restricted power series
\[
 \mathcal H_{q,\ell}(x)=
   (L/\ell)^2
   \left(\sum_{j\ge0}\frac{L^j x^j}{(j+1)!}\right)^2
                      U_{q,\ell}(\exp(Lx)-1).
\]
All coefficients are integral; every nonconstant coefficient is divisible by \(\ell\) when \(\ell>3\), and the coefficients tend to zero. This follows directly from \(v_\ell(L)=1\) and Legendre's factorial formula. The argument of \(U_{q,\ell}\) has Gauss norm at most \(\ell^{-1}\), so its composition converges in the same Banach algebra. The values on positive integers are rational squares by (1). Rationality of the power-series coefficients over \(\mathbf Q_\ell\) can also be seen without a descent hypothesis on the completion: all derivatives at zero are limits of rational finite differences at positive integers tending to zero, and \(\mathbf Q_\ell\) is complete. The constant is obtained first by the corresponding limit. Thus the restricted series and its nonconstant coefficient divisibilities descend to \(\mathbf Z_\ell\). The factorization \(x^i-y^i\in(x-y)\mathbf Z_\ell\) proves (2), and evaluating gives (3).

More generally for positive initial index \(m\) and positive increments \(h_1,\ldots,h_b\) the exact rational mixed difference of the **undivided squares** satisfies
\[
 v_\ell\!\left(\Delta_{h_1}\cdots\Delta_{h_b}
                       [r_q(t\,\cdot)^2](m)\right)
              \ge b+\sum_i v_\ell(h_i).
\]
Indeed (5) is the Amice transform of a bounded integral measure on \(\mathbf Z_\ell\). In its integral the difference contributes the product \(\prod_i((1+z)^{a h_i}-1)\), where \(a\in\mathbf Z_\ell\), proving each indicated factor without any factorial loss. This comparison is on the actual global rational period squares; it does not choose signs for a square root of the analytic function.

For example, choose a fixed finite collection \(S\) of sufficiently large inert primes in one dyadic interval \([X,2X]\). No \(\ell\in S\) divides any \(p+1\) with \(p\in S\): the only possible multiple in that interval would have \(p=2\ell-1\), which is divisible by three. Thus the conditions \(s\equiv0\bmod\operatorname{lcm}_{p\in S}(p+1)\), \(s\equiv-1\bmod\prod_{p\in S}p^n\) are simultaneously soluble. Choose such positive \(s=s_n\). The same rational numbers \(r_q(s_n)^2\) converge at each \(p\in S\) to \(G_{q,p}(\rho(\gamma)^{-1}-1)\). Their error is divisible by \(p^{n+2}\): the two arguments differ by a multiple of \(p^{n+1}\), both lie in \(p\mathcal O\), and \(G(T)=T^2U(T)\) supplies a further factor of \(p\) on subtracting the evaluations. The Euler and reference factors in (5) remain units there; in particular the valuation of the limit equals that of the original inverse Rubin value, including an infinite valuation if it vanishes. This is a simultaneous approximation at fixed marks. There is no size bound here for the required positive weight which would prove that the inverse values have valuation two at infinitely many primes.
