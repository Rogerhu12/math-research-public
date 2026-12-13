# One positive rational sequence has every original ordinary order as an exact denominator slope and a simultaneous smooth-part threshold

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the original conductor-ninety function $G$, and its invariant derivation $\partial$ dual to $dz=dx/(2y)$. Write $F_r=\partial^rG(O)$. For every positive multiple $r$ of six define
$$
  H_r=\frac{F_{r+6}^2}{F_r F_{r+12}},\qquad
  A_r=\frac{r!(r+12)!}{(r+6)!^2}H_r .                                  \tag{1}
$$
All these numbers are positive rationals. They use neither an auxiliary conductor nor a choice of study prime. Write $\operatorname{den}(x)$ for the positive reduced denominator of a rational number.

Let $\ell$ be any sufficiently large split prime, write $\varpi=\psi_A(\mathfrak l)$ at a connected mark, put $t_\ell=\operatorname{corank}_{\mathbf Z_\ell}\Sha(A/\mathbf Q)[\ell^\infty]$, and let $C_\ell(X)$ be the genuine trivial tame series with $[1+\ell]=1+X$ in the [first-derivative original comparison](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md). Whenever $\ell-1\mid r$,
$$
 v_\ell(\operatorname{den}H_r)
    =v_{\mathfrak l} C_\ell((1+\ell)^r-1)
    \ \ge\ (2+t_\ell)(1+v_\ell(r)).                                    \tag{2}
$$
Thus the true reading occurs in the reduced denominator itself, with no loss from either neighboring positive weight. The finite exceptional set is independent of $r$. If also $\ell\mid r$, the same equality holds for $A_r$. At either mark of $K$ the rational denominator gives the same integer valuation.

Put $r_n=6\operatorname{lcm}(1,\ldots,n)$ and $D_n=\operatorname{den}A_{r_n}$. For all large $\ell\le n$ split in $K$, (2) holds simultaneously with $v_\ell(r_n)=\lfloor\log_\ell n\rfloor$. For each fixed such prime there is an integer $b_\ell$ with the eventual exact law
$$
        v_\ell(D_n)=d_\ell(1+\lfloor\log_\ell n\rfloor)+b_\ell,\qquad
                           d_\ell=\operatorname{ord}_{X=0} C_\ell(X).
                                                                         \tag{3}
$$
The same positive rational numbers $A_{r_n}$ tend to one in the real topology with $|A_{r_n}-1|\ll7^{-r_n/2}$ and $D_n\gg7^{r_n/2}$ for all sufficiently large $n$.

## Archimedean and ordinary calculations

Take $\Lambda=\Omega\mathcal O_K$, $f=90$ and $t(m)=\overline{\epsilon(m)}$ as in the [absolutely convergent resolvent formula](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). For positive multiples $r$ of six the no-new-conductor case gives
$$
  \frac{F_r}{r!}=\frac{6}{f}\left(\frac f\Omega\right)^{r+1} L_r,\qquad
      L_r=\sum_{\mathfrak a=(m),\,(\mathfrak a,f)=1}t(m)m^{-r-1}.
$$
The summand is independent of the generator since $t(u)=u$ on the six units. Terms for conjugate ideals are conjugate since the curve descends to $\mathbf Q$ and $t(\bar m)=\overline{t(m)}$. The Euler factors for a conjugate pair of primes have positive product, and a prime ideal fixed by conjugation has real Euler parameter of absolute value less than one. Absolute convergence shows $L_r>0$. Thus $A_r=L_{r+6}^2/(L_r L_{r+12})$ is real positive, and it belongs to $K$ by (1), so it is rational. The same follows for $H_r$. Every nonidentity ideal in the sum has norm at least seven; comparison with a fixed convergent zeta sum gives $L_r=1+O(7^{-r/2})$. Positivity and this estimate give the real bound for (1).

At the chosen ordinary place a unit multiple of $\partial$ corresponds to the logarithmic derivation on the formal torus. In the conventions $\partial=\eta(1+u)d/du$ the scalar $\eta$ is a local unit, and the measure for $G$ has moments $\eta^{-s}F_s$. Restriction to $\mathbf Z_\ell^\times$ subtracts the average over the connected $\ell$-torsion translates, by additive character orthogonality. The distribution for the actual $G$ and its $s$ derivatives gives
$$
       M_s^\times=\int_{\mathbf Z_\ell^\times}x^s\,d\mu(x)
           =\eta^{-s}(1-\varpi^{s+1}/\ell)F_s,\qquad s\ge1.            \tag{4}
$$
The Euler factor is a local unit. Indeed the full sum over $A[\varpi]$ equals $\varpi^{s+1}F_s$ for the CM generator, and $v_{\mathfrak l}(\varpi)=1$. After excluding fixed old primes the measure is integral.

If $\ell-1\mid r$, the integrands $x^{r+6},x^{r+12}$ on units reduce modulo $\ell$ to $x^6,x^{12}$. The corresponding moments at the latter two weights are units outside a finite set independent of $\ell$: by (4), $F_6,F_{12}$ are fixed nonzero algebraic numbers, as also proved by their Euler products. Therefore $F_{r+6}$ and $F_{r+12}$ are units. At $r$ itself the Teichmüller part of $x^r$ is trivial and (4) gives the first equality of (2) by evaluating the genuine $C_\ell$. The [Coates–Liang–Sujatha comparison with its original character shift](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md) gives $X^{2+t_\ell}\mid C_\ell(X)$ integrally. The valuation of $(1+\ell)^r-1$ is $1+v_\ell(r)$, proving the inequality and ensuring a genuine denominator. If $\ell\mid r$ and $\ell>12$, the factorial ratio in (1) is a unit by its expression in the twelve fixed linear factors $r+i$.

The series $C_\ell$ is nonzero since the moment in (4) for $s=6(\ell-1)$ is nonzero. Factor $C_\ell(X)=X^{d_\ell}U_\ell(X)$ with $U_\ell(0)\ne0$. For fixed $\ell$, $(1+\ell)^{r_n}-1$ approaches zero, so the residual valuation eventually equals $b_\ell=v_{\mathfrak l}(U_\ell(0))$. This proves (3), without a uniform assertion about its starting index. On the other hand (2) is simultaneous without a prime-dependent cutoff beyond the fixed finite exceptions. One fixed ordinary prime already shows $A_{r_n}\ne1$ for all sufficiently large $n$. For a positive rational $a/D\ne1$ in lowest terms, $|a/D-1|\ge1/D$. This proves the real denominator bound.

## Two global thresholds

Omit the same finite exceptional set of ordinary primes throughout. Define the logarithm of the selected smooth part by
$$
                           P_n=\sum_{\substack{\ell\le n\\
                            \ell\equiv1\bmod3}} v_\ell(D_n)\log\ell.
$$
Unconditionally $\liminf P_n/n\ge2$. If all but finitely many ordinary primes have infinite usual primary group, then $\liminf P_n/n\ge4$. Indeed the sum of $(1+\lfloor\log_\ell n\rfloor)\log\ell$ over the selected primes is $n+o(n)$ by the prime number theorem in the progression $1\bmod3$: the exponent-one terms contribute twice and higher prime powers contribute $o(n)$. Each omitted fixed prime costs only $O(\log n)$ in this lower-bound calculation. The positive excess $t_\ell$ is even by the usual parity result used in the original comparison.

Consequently $\liminf P_n/n<4$ suffices for infinitely many finite usual primary groups on this fixed rank-two curve. More quantitatively, if $P_n\le(4-\delta)n$ along a sequence and $\delta>0$, then along that sequence
$$
       \sum_{\substack{\ell\le n,\ \ell\equiv1\bmod3\\
                \Sha(A/\mathbf Q)[\ell^\infty]\ \mathrm{finite}}}
                       \log\ell\ \ge\ (\delta/4-o(1))n .
$$
For (2) pays four units of the common weight at each infinite prime and at least two at each finite prime. The extra prime-power contributions beyond twice the first log weights sum to $o(n)$ even when restricted to the finite primes.

There is a version using all positive multiple-of-six weights through $X$, with no least common multiple:
$$
         B(X)=\sum_{\substack{6\mid r\\1\le r\le X}}
              \ \sum_{\substack{\ell\equiv1\bmod3\\\ell-1\mid r}}
                       v_\ell(\operatorname{den}H_r)\log\ell .
$$
Then $\liminf B(X)/(X\log X)\ge1$ unconditionally and it is at least two under the same cofinite infinitude assumption. To check the constants, each $\ell-1$ is a multiple of six, and $\ell\nmid\ell-1$. The sum of the baseline weights $1+v_\ell(r)$ times $\log\ell$ over the indicated pairs is $(1/2+o(1))X\log X$: the first part follows from $\sum_{\ell\le X,\ \ell\equiv1\bmod3}\log\ell/(\ell-1)\sim\tfrac12\log X$, with the integer-part error $O(X)$; the valuation part is $O(X\sum_{\ell}\log\ell/(\ell-1)^2)=O(X)$. Equations (2) and parity then prove both bounds.

The earlier [factorial-weight comparison for the inert original derivatives](2026-12-11-simultaneous-integral-gram-comparison-at-factorial-weights-and-all-original-inert-derivatives.md) concerns a different Gram coefficient. The [external denominator theorem for twisted first-layer jets](2026-12-13-infinitely-many-external-denominator-primes-of-the-actual-balanced-first-layer-cm-jets-on-every-arithmetic-progression-of-positive-weights.md) holds at each fixed auxiliary prime. Here every sufficiently large ordinary prime is itself read at once in the reduced denominators of one positive rational sequence. The exponential lower bound on the full denominators gives no upper bound on their selected smooth parts, and both upper thresholds remain open.