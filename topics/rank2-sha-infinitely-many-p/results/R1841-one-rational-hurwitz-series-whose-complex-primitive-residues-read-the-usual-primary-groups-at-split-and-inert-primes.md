# R1841 — One rational Hurwitz series whose complex primitive residues read the usual primary groups at split and inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-rational-hurwitz-series-whose-complex-primitive-residues-read-the-usual-primary-groups-at-split-and-inert-primes.md)。以下保留全部证明正文。

# One rational Hurwitz series whose complex primitive residues read the usual primary groups at split and inert primes

Retain the original integer $v_n=h_n/D(n)$ and finite exceptional set of [the marked inert Euler ratios](../notes/2026-12-10-the-inert-euler-ratio-of-the-original-hermite-integers-and-its-primitive-radial-residues.md). Write $n=6l$, $\chi_q=\chi_K(q)$ and $d_q=(q-\chi_q)/6$ at every retained prime, split or inert. For each $l\ge1$ form the ordinary integers and rational number
$$
  U(l)=\prod_{d_q\mid l}q^{2(1+v_q l)},\qquad
  D_*(l)=\frac{U(l)}{\gcd_{S}(U(l),v_{6l})},\qquad
  g(l)=\sum_{q\mid D_*(l)}\frac{v_q D_*(l)}q .                    \tag{1}
$$
Here the gcd takes the minimum at each prime of $U(l)$, also when $v_{6l}=0$. All three quantities are determined by the rational Hermite derivative and integer division. In fact $g(l)=\mathfrak d(D_*(l))/D_*(l)$ for the arithmetic derivative, determined on positive integers by $\mathfrak d(q)=1$ at each prime and the product rule. Hence (1) introduces no angular weights. At inert $q$ the same coefficient $1/q$ is the difference between one and the marked ratio $1-1/q$ of the two Gauss Euler factors.

The single rational Taylor series to be tested is
$$
    \mathcal H(T)=\sum_{l\ge1}\frac{h_{6l}^2}{(6l)!}g(l)\,T^l.
$$
Put $a_l=h_{6l}^2/((6l)!(2\tau)^{6l})$, where $\tau$ is the Gaussian type of the original section, and $\mu=\lim X^{-1}\sum_{l\le X}a_l>0$. For any root of unity $\xi$ define
$$
         R(\xi)=\lim_{y\uparrow1}(1-y)\mathcal H(\xi y/(2\tau)^6).
$$
All these limits exist. For every retained $p$, every fixed $v\ge1$ coprime to $p$, and every choice of primitive roots $\xi_j$ of order $v p^j$ one has
$$
  \lim_{j\to\infty}\frac{p^j}{\mu}R(\xi_j)=
     \frac{6}{(p-1)(p-\chi_p)}\,{\bf1}_{v\mid(p-\chi_p)/6}\,
          {\bf1}_{\#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty}.       \tag{2}
$$
For large enough $j$ the error before multiplication by $p^j$ is $O(p^{-2j})$, uniformly in the primitive root. Thus the trace at the specified complex boundary distinguishes the two possible integral slopes by a fixed rational number. The variable used in this boundary operation is complex.

To prove the formula, use the true native functions $A_q$ of [the common Cartier profile](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md). At a native index $d_q\mid l$ the valuation of $v_{6l}$ equals $v_q A_q(l/d_q)$. At inert primes this is the stripped factorial identity $v_q((qm)!)=m+v_q(m!)$, with $A_q=M_{q,0}$. At split primes the actual factor is $(1-\kappa\alpha^{6l})\Omega^{6l}$ with unit Igusa period and connected $\alpha$ of valuation one, hence a unit; the factorial content uses only inert primes. On $\mathbf Z_q$ put
$$
   L_q(u)=\bigl(2(1+v_q u)-v_q A_q(u)\bigr)_+,\qquad u\ne0 .
$$
The values are independent of the choice of local units in the marking. If the usual primary is infinite, one has $A_q\in q^2u^2\mathcal O\langle u\rangle$, so $L_q=0$. This is the inert coefficient estimate in the marked Euler ratio source. At a split prime write $A_q(u)=\int\exp(u\log x^{q-1})\,d\nu(x)$ with the actual integral unit measure. At degree $i\ge2$ the valuation is at least $i-v_q(i!)\ge2$; the two lower terms vanish. If the primary is finite, the same original power series has a simple zero at zero. For some integer $s_0(q)$, uniformly on every shell $v_q u=s\ge s_0(q)$ one has
$$
                 L_q(u)=s+2-v_q A_q'(0).                         \tag{3}
$$
Indeed its linear coefficient then strictly dominates the higher terms and the right side is positive. On the finitely many remaining shells, clipping the valuation at $2(1+s)$ makes $L_q$ locally constant, including at other zeros of $A_q$. In particular each such finite collection of shells uses just one finite modulus. The value at zero is irrelevant for Haar integration.

On $\widehat{\mathbf Z}$ the $q$ summand of $g$ is
$$
             q^{-1}{\bf1}_{d_q\mid x}\, L_q(x_q/d_q).
$$
In absolute value this is bounded by $2 q^{-1}{\bf1}_{d_q\mid x}(1+v_q x)$. The uniform divisor-tail and progression argument for the [original Euler ratios](../notes/2026-12-10-the-inert-euler-ratio-of-the-original-hermite-integers-and-its-primitive-radial-residues.md) applies unchanged: after truncating the primes and the valuations we have finite locally constant functions, and the omitted terms have vanishing mean in both the original Fock measure and Haar measure. Consequently
$$
      R(\xi)=\mu\int_{\widehat{\mathbf Z}} g(x)\,\xi^x\,dx .
$$
For $q=p$, a character of order $vp^j$ first contributes only if $v\mid d_p$, since all other coordinates are integrated over $d_p\widehat{\mathbf Z}$. The resulting density is $1/d_p$. At large $j$ the local average is zero on $v_p u<j-1$, provided the integrand is constant on sufficiently small residue classes there. For the shells below $s_0(p)$ this follows from their one fixed finite modulus. Above that cutoff it follows from (3). The primitive average on the shell $s=j-1$ is $-1/(p-1)$ and on $s\ge j$ it is one. The constant in (3) cancels. The additive Fourier integral of the valuation at order $p^j$ is $\sum_{i\ge j}p^{-i}=p^{1-j}/(p-1)$. Thus the $p$ summand is exactly the displayed main term divided by $p^j$ and multiplied by $\mu$, for all sufficiently large $j$.

For $q\ne p$ the $p$ coordinate in the $q$ summand occurs only in the indicator $d_q\mid x$. Hence it contributes zero unless $p^j\mid d_q$. In all other coordinates the integral has absolute value at most $2q^{-1}d_q^{-1}q/(q-1)$. Writing $d_q=p^j m$ and $q=6p^j m\pm1$ (at most two primes for each $m$) bounds their entire sum by $O(p^{-2j}\sum_{m\ge1}m^{-2})$. This proves (2). For $v=1$ the foreign terms are all nonnegative because their local characters are then trivial.

A finite-place companion of (2) uses exactly the same rational coefficients $g(l)$. Their denominators are squarefree. A retained prime occurs in a reduced denominator exactly when its usual primary is finite. At a bad prime the local term is zero. At a good $p$ take $l=d_p p^s$ with $s$ large and $s+2-v_p A'_p(0)\not\equiv0\bmod p$. Only the $p$ summand can have a denominator at $p$, and (3) makes that denominator effective. If only finitely many usual primaries are finite, (1) therefore has bounded denominators and its exact numerators are a finite sum of terms on $d_q\mid l$, each the sum of $v_q l$ and a bounded periodic function there, times a fixed rational scale. Formula (2) gives the corresponding exact complex test on the original positive Hermite squares.

## The unsquared normalization by index doubling

The first coefficient of the native function is itself rational over $\mathbf Q_p$, in the original index normalization. For $d_p\mid l$, $m=l/d_p$, and $h_{12l}\ne0$, set
$$
 Y_{p,l}=\begin{cases}
 \dfrac{2h_{6l}^2}{m h_{12l}},&p\ {\rm split},\\[2mm]
 \dfrac{2(m!)^2(12l)!\,h_{6l}^2}
 {((6l)!)^2(2m)!\,m h_{12l}},&p\ {\rm inert}.
 \end{cases}
$$
At an inert prime this equals $2A_p(m)^2/(mA_p(2m))$ exactly. The factors $\gamma^m$ and $\gamma^{2m}$ cancel. At a split prime it equals the same quotient, multiplied by
$$
       (1-\kappa\alpha^{2r m})/(1-\kappa\alpha^{r m})^2,\qquad
       r=p-1.
$$
Here the Igusa period cancels, and this last factor tends to one uniformly over positive $m$ of valuation tending to infinity. If $e=\operatorname{ord}_0 A_p$ and $a_e=[t^e]A_p$, the quotient has expansion $2^{1-e}a_e m^{e-1}(1+O_p(m))$. Its value at zero is $A_p'(0)$ whether $e=1$ or $e>1$. For all sufficiently deep positive shells both original coefficients are nonzero. Their displayed rational ratio therefore converges to $A_p'(0)$, with error of valuation at least $v_p(m)-O_p(1)$, and shows $A_p'(0)\in\mathbf Z_p$ by completeness and the integral Taylor expansion. This gives direct calibration of the scalar entering the finite-place deficit in (3), without choosing a square root or a tame phase.

## The complete finite-order spectrum

The integer $D_*(l)$ in (1) is precisely $b_{6l}$ from [the strongly divisible denominator sequence](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md). To see this at an inert native index, the $p$-part of $\Lambda_{6l}$ in that construction equals the $p$-part of $D(6l)$ by its formula (4). At a split native index both are units, and its torus fixed divisor squared has $p$-valuation $2(1+v_p l)$ at either type. Outside the native condition both denominators have valuation zero. The fixed exceptional places contribute no factor. Consequently, with $s_q=v_q(a_q^*)$ in the normalization of that source, the exact identity at all indices is
$$
     g(l)=\sum_{q:\ s_q<\infty}\frac1q
                \sum_{i\ge s_q}{\bf1}_{d_q q^i\mid l}.
$$
Thus even the shallow levels of the complex spectrum are nonnegative. More precisely, at any root $\xi$ of exact order $N$ formula (2) refines to
$$
 \frac{R(\xi)}{\mu}
  =\sum_{\substack{q:\ s_q<\infty\\N/q^{v_q N}\mid d_q}}
          \frac{q^{-\max(s_q,v_q N)}}{(q-1)d_q}.                    \tag{4}
$$
This follows by the same weighted passage to Haar measure, now summing the densities $1/(d_q q^i)$ exactly when $N\mid d_q q^i$. The series is bounded by a constant times $\sum_q q^{-2}$. In particular the full Fock radial mass is positive exactly at the orders dividing some $d_q q^a$ associated with a finite usual primary.

There is a numerical distinction in the same complex boundary. Consider the set of positive scaled masses $N R(\xi)/\mu$. If the set of finite primaries is finite, this set is finite. Indeed on unbounded orders in the support one must eventually have $N=kq^j$ with $k\mid d_q$ and $j>\max(s_q,\max_{p\ne q,\ s_p<\infty}v_qd_p)$. Only the $q$ term remains, and its scaled value is exactly $k/((q-1)d_q)$. The finitely many possible short orders cause no problem. Conversely, infinitely many finite primaries give zero as an accumulation point of positive scaled masses: for each such $q$ the masses at $q^j$ are positive and their scaled values tend to $1/((q-1)d_q)$. This criterion uses the arithmetic derivative of the original fixed divisor defined in (1). Proving the required accumulation for that divisor is a further nonvanishing question.