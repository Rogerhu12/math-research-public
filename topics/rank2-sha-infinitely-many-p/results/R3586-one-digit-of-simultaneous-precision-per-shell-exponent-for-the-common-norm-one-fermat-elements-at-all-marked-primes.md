# R3586 — One digit of simultaneous precision per shell exponent for the common norm-one Fermat elements at all marked primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-digit-of-simultaneous-precision-per-shell-exponent-for-the-common-norm-one-fermat-elements-at-all-marked-primes.md)。以下保留全部证明正文。

# One digit of simultaneous precision per shell exponent for the common norm-one Fermat elements at all marked primes

For the [single global norm-one element](../notes/2026-12-14-one-global-norm-one-element-reads-the-original-fermat-derivative-at-every-prime-of-a-finite-set-with-simultaneous-integral-precision.md) $W_n(S,\mathbf k)$ use $n=19$ or $37$ and any finite set $S$ of its retained study primes. Its simultaneous first-moment formula holds at precision $p^{k_p-7}$ for every $p\in S$ with $k_p\ge8$, without changing any integer exponent or adjoining an ordinary root to the multiplicative group. Explicitly, with $H(q,j)=a_{q^j}-a_{q^{j-1}}-a_{q^{j-3}}+a_{q^{j-4}}$,
$$
 \frac{\xi_n(3)^{-1}\sqrt{-3}}8\,\ell_\pi W_n(S,\mathbf k)
 \equiv \alpha_p^{k_p-2}(\alpha_p^2-1)
       \prod_{\substack{q\in S\\q\ne p}}H(q,k_q)
               \widetilde L'_{n,p}(0)\pmod {p^{k_p-7}} .                \tag{1}
$$
In particular for $M=\prod p^{k_p}$ the product of the normalized-logarithm moduli in the simultaneous comparison is $M/\operatorname{rad}(M)^7$. The earlier single-ring estimate yielded the square root scale when all depths grow. On any fixed finite set with the unit cross factors previously constructed, (1) preserves all the indicated truncated valuations. It is uniform in all auxiliary prime-to-$p$ Fourier indices. This is a bound on the complete marked reading; a single nonzero marked value of an individual term of the shell is not an input.

## Comparing neighboring integral projections

Fix $p$ and use $J(T)$ for the unprojected genuine tame trace in the [four-coefficient projector](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md). Write $\alpha,\beta$ for its unit and nonunit roots and $\mathcal L(T)=\widetilde L_{n,p}(T)$. For any index $d$ prime to $p$, let
$$
 A_j(d,T)=a_d(U_p^{j-2}(U_p^2-1)J(T)),\qquad
 E_j(d,T)=A_j(d,T)-\alpha^{j-2}(\alpha^2-1)a_d(f)\mathcal L(T).
$$
Here $a_d$ applied to a form means its Fourier coefficient. These series have integral bounded coefficients. The finite projection works on every $d$ because it yields the full old form $f_\alpha$, with coefficient $a_d(f)$ at $p$-unit indices. For $j\ge7$ set $b=j-6$, so its required stabilizing power is $R=b+4=j-2$. The genuine integral finite-group-ring formula gives
$$
 E_{j+1}(d,T)-\beta E_j(d,T)\in
             ((1+T)^{p^{j-6}}-1)\,\mathcal O_p[[T]].                    \tag{2}
$$
Indeed multiply the displayed projector in the linked calculation by its exact denominator $\alpha^{j-2}(\alpha^2-1)(\alpha-\beta)$. No inverse Fourier transform or evaluation-wise division by $p^b$ is required.

At $T=0$, (2) gives exact equality $E_{j+1}(d,0)=\beta E_j(d,0)$. At its first moment it gives
$$
               E'_{j+1}(d,0)-\beta E'_j(d,0)\in p^{j-6}\mathcal O_p .
$$
The initial values at $j=7$ are integral, uniformly in the Fourier index. Now $v_p(\beta)=1$, so induction gives
$$
              E_j(d,0),\,E'_j(d,0)\in p^{j-7}\mathcal O_p
                        \qquad (j\ge7).                                \tag{3}
$$
This uses one further nonordinary-root factor at each increase of the shell exponent while the allowed group-ring depth increases by one. Multiplying $J,\mathcal L$ by the common coordinate monomial $(1+T)^{\ell_\pi(3)}$ preserves (2) and (3).

In the full clean-to-unclean comparison at every $q\ne p$, the four local group-ring translations multiply by integral monomials times cubic units. Take their value and first derivative in (3). The monomial derivatives multiply the central error, also divisible by $p^{j-7}$, and the central target is exactly zero. The cross factor is therefore still the original $H(q,k_q)$. The final conversion from the complex cubic weight to its signed exponent only uses $9NA/NB\equiv-1\bmod p^{k_p-2}$ on all the clean shells. This has sufficient precision. The exact norm-one identity is unchanged, proving (1).

The same argument gives a uniform coefficient estimate for higher Hasse moments of the **unprojected trace error**. For $t\ge1$,
$$
     [T^t]E_j(d,T)\in
           p^{\max(0,j-7-\lfloor\log_p t\rfloor)}\mathcal O_p .
$$
For $1\le i\le p^b$, $\binom{p^b}{i}$ has valuation at least $b-v_p(i)$, and coefficients with $i>p^b$ are zero. Apply this to (2) and induct as before. No identification of the higher moments with the first-moment norm-one element is asserted.

## The resulting anticyclotomic reciprocity constraint

If the native derivative vanishes at all $p$ of $S$, the fractional ideal $(W_n)$ is trivial in the $p$-Sylow quotient of the anticyclotomic ring class group of conductor $p^{k_p-6}$ for each $p\in S$. More generally the exact order of its image in that cyclic quotient is
$$
 p^{\left(k_p-7-v_p\left(\prod_{q\ne p}H(q,k_q)\mathcal L'_p(0)\right)\right)_+}. \tag{4}
$$
Use $v_p(0)=+\infty$. Indeed $K$ has class number one. For a split prime the local description of the ring class group is the two unit factors modulo rational units and global units. Projection to the $p$-part of conductor $p^a$ is given by $\ell_\pi(x_\pi/x_{\bar\pi})$ modulo $p^{a-1}$. For the norm-one generator $W_n$ this is $2\ell_\pi W_n$ up to the global Artin inverse convention. The factor two and the omitted cubic and ordinary factors in (1) are units. This proves (4). The local $p$-parts for the different conductor primes combine independently by Chinese remaindering, or one can use the product of the respective single-prime Artin maps. In a ring class group of composite conductor one must retain the possibility that $p$ also divides $q-1$ for $q\ne p$; (4) refers to the indicated separate wild quotient. It therefore gives an exact order in a compositum of the specified $p$-power ring class fields, without an assumption about unrelated tame factors.

There is also an exact restriction on the exterior primes entering this reciprocity equation. Outside $3n$ and the study primes, any split ideal $(\lambda)$ with $\xi_n(\lambda_+/\lambda_-)=1$ has $v_\lambda W_n=0$. For a fixed term of a fully clean shell, exchange the $\lambda$- and $\bar\lambda$-powers in $A$, leaving its remaining prime factors fixed. This permutes the possible $A$'s on that shell and preserves all prime deletions. At the old prime it changes the first-row ratio by a power of $\lambda_+/\lambda_-$ and, when the second row determines the line, by the same multiplier because the coordinate multiplier has norm one. Hence it fixes the cubic weight. The identical involution in $B$ preserves it as well. Summing shows equality of the $\lambda$ and $\bar\lambda$ valuations, whereas exact norm one makes them opposite. This proves their vanishing. Thus apart from fixed old divisors, only exterior primes inert in the fixed cyclic cubic Kummer extension cut out by the old character can enter (4). The [private exterior primes](../notes/2026-12-14-private-exterior-prime-divisors-with-exact-exponent-576-for-both-native-norm-one-fermat-products-at-the-same-positive-proportion-of-study-primes.md) concern a different, single-study-prime lift and do not evaluate this Artin product.

In particular the common class in (4) has potentially nontrivial wild conductor of size $M/\operatorname{rad}(M)^6$. This identifies the exact range of reciprocity required from the full exterior principal divisor. The magnitude of that conductor alone does not prove that its Artin element is nonidentity.
