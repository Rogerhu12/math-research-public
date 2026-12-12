# R2759 — The original tame diagonal from a linear-size window of complete off-diagonal angular products

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-tame-diagonal-from-a-linear-size-window-of-complete-off-diagonal-angular-products.md)。以下保留全部证明正文。

# The original tame diagonal from a linear-size window of complete off-diagonal angular products

Fix the old level $N$ and the strong primes $q=\pi\bar\pi$, $q\equiv1\bmod N$, of [the two old traces](../notes/2026-12-12-the-two-old-traces-of-the-actual-tame-logarithmic-form-and-the-original-diagonal-as-its-entire-old-trace.md). Use the full norm-one elements $Q_n$ of [the complete global sequence](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md), all units at $(\pi)$, and put
$$
 B_q=\left\lfloor\frac{[\operatorname{SL}_2(\mathbf Z):\Gamma_1(N)](q+1)}6\right\rfloor.
$$
There is a fixed integer $C$ such that $B_q<Cq<q^2$ for every sufficiently large $q$. One can take any integer larger than $1+[\operatorname{SL}_2(\mathbf Z):\Gamma_1(N)]/6$. For $m=t^h\mid q-1$ at every retained large study prime let $\ell_q$ be the marked additive index with values in $\mathbf Z/m$.

There are integers $\kappa_{q,n}$ for $1\le n\le B_q$, $q\nmid n$, and $\nu_{q,c}$ for the fixed finite set of nonzero $c\in\mathcal O_K$ with $Nc\le C$, such that
$$
  \boxed{\quad
  \ell_q(Q_q)=
       \sum_{\substack{n\le B_q\\q\nmid n}}\kappa_{q,n}\ell_q(Q_n)
                +\sum_{0<Nc\le C}\nu_{q,c}\ell_q(c)\pmod m .\quad} \tag{1}
$$
The coefficients can be chosen simultaneously for every retained prime power dividing $q-1$, independently of any of the angular readings, with absolute values at most $(q-1)/2$. In particular the entire variable window uses complete genuine products at indices prime to $q$. There is no input at $q$ or another multiple of $q$. The fixed small term can be removed at prescribed tame depths on positive-density level primes as specified below.

## Removing every bad index from the Sturm window

Write $F_q$ for the singly depleted form, $f^*$ for the fixed old cusp form and $d_q=\ell_q(Q_q)$. By the two traces one has
$$
       U_q F_q+W_qF_q=d_q f^*,\qquad a_n(W_q F_q)=0\quad(0<n<q).
$$
Consider, for the proof only, $G=F_q-d_q V_q f^*$ at level $\Gamma_1(N)\cap\Gamma_0(q)$, where $V_q f(z)=f(qz)$. For every $qn\le B_q$ one has $n<q$ and
$$
           a_{qn}(G)=a_{qn}(F_q)-d_q a_n(f^*)=0.
$$
At all the other indices $a_n(G)=a_n(F_q)$. Moreover $W_q V_q f^*=f^*/q$ for the chosen old marking, while $a_1(f^*)=1$. Therefore
$$
                            -q\,a_1(W_qG)=d_q.                    \tag{2}
$$
In particular $G$ itself can be reconstructed by giving the good-index coefficients of $F_q$ and filling every multiple of $q$ in this window by zero.

Here the Sturm map into the $B_q$ Fourier slots is integrally split at each retained $t$. One can work over a finite unramified coefficient extension of $\mathbf Z_t$ containing the old cusp field. The fine tame modular curve is smooth proper; weight-two cusp forms are regular differentials, whose integral lattice is free and lifts every reduction. The Sturm theorem on the reduction makes the coefficient matrix injective over the residue field. A maximal minor is therefore a unit on the integral lattice, and one can recover any fixed integral linear functional using those slots, at once at every depth. The Fricke functional $-q\,a_1W_q$ is integral since the $q$-isogeny is of degree prime to $t$. The stated bound is valid for our subgroup by its index and the weight-two Sturm theorem. If working in a coefficient extension, take a $\mathbf Z_t$-linear projection onto $\mathbf Z_t$ fixing $1$ after applying the functional. Such a projection exists by primitivity of $1$ in the coefficient lattice; on scalar inputs and scalar output this replaces its coefficients by $\mathbf Z_t$ coefficients. Thus (2) gives weights, chosen from the fixed modular lattice and the level prime alone, expressing $d_q$ in terms of just the $a_n(F_q)$ with $n\le B_q$, $q\nmid n$. This construction uses no division by a level-raising factor.

## Replacing the singly depleted sums by complete products

For $n\le B_q$ with $q\nmid n$ the shell calculation in [the good-prime realization](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md) gives
$$
     a_n(F_q)=\ell_q(Q_n)-
       \sum_{0<Nc\le C}\left(\sum_{Na=n-qNc}w(a,c)\right)\ell_q(c).
                                                                    \tag{3}
$$
This applies at all integer indices: the global old weight is invariant on multiplication of either slot by $\pi$ or $\bar\pi$, and changes sign on simultaneous conjugation. For clarity, write $b=\pi^i\bar\pi^{j-i}c$ with $q\nmid Nc$. At weight $Na+q^jNc=n$ the complete product sees $j+1$ values of $i$ while the singly depleted sum sees one. The rational $q$ factor in the complete shell and the constant $\ell_q(\bar\pi)$ in the singly depleted shell disappear because their total weight is zero. Here $j\le1$ since $n<q^2$. In the one extra shell $Nc<n/q<C$; the small elements are units at $q$ once $q>C$. This proves (3) with the convention that an empty norm shell contributes zero. In particular only $n\equiv1\bmod720$ can contribute, by the support of $w$.

Insert (3) in the linear functional obtained from (2), retaining the zero entries already placed at multiples of $q$. This gives (1) for every depth. For the simultaneous integer bound, at each retained $t\mid q-1$ use the maximal depth $v_t(q-1)$ and reduce the integral coefficients of the functional there. The Chinese remainder theorem gives common integer representatives for the $\kappa_{q,n}$ modulo the retained part $L$ of $q-1$. Use (3) to form the small coefficients, with its minus sign, and take representatives modulo $L$ for these as well. Centering all representatives gives the claimed bound. Equivalently
$$
       Q_q\equiv
         \prod_{\substack{n\le B_q\\q\nmid n}}Q_n^{\kappa_{q,n}}
           \prod_{0<Nc\le C} c^{\nu_{q,c}}
          \quad\text{in }\mathbf F_q^\times/(\mathbf F_q^\times)^L .
$$
Neither this identity nor (1) involves a choice of discrete logarithm in the construction of the coefficients.

For every sufficiently large $t$ and each $h$, take the added fixed field to contain the old fine ray and prescribe that all the finitely many small $c$ become $t^h$th powers at $q$, while the marked compact pairing at $q$ is a unit. The simultaneous construction in [the directed product, Sections 3–4](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md) gives a positive-density set with these properties, using the CM scalar $-1$. Torsion elements of the fixed list cause no restriction for sufficiently large $t$. On these primes (1) consists wholly of complete off-diagonal products and its value has truncated valuation $\min(h,v_t c(t))$. The formula supplies a length bound for reconstruction. A lower bound on this particular weighted combination for infinitely many $t$ remains necessary to conclude the original nonvanishing.
