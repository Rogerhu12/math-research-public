# R33 supplement — Exact bad-prime divisibility on every defined inert central weight

**已证明（中间结论）。** Keep the original markings and complete geometric smoothing of [R33](R33-exact-original-central-square-interpolation-and-residue-parity.md). For either $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$, exclude its fixed finite exceptional primes and let $p$ be inert in $\mathbf Q(i)$. If the usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is infinite, then for every positive integer $j$ at which the original reference coefficient is nonzero,
$$
             v_p R^\theta_{j(p+1)}\ \ge\ 2(1+v_pj).              \tag{1}
$$
Here $v_p(p)=1$ and a zero numerator has valuation $+\infty$. The nonzero-reference condition is part of the statement: no quotient is assigned a value by cancelling a zero denominator. In particular (1) applies to every reference-nonzero carry-free index covered by R27, including all $j=p^\nu$.

## Proof on the same original integral line

Let $A=A^{\rm geom}_{d,p}\in\mathcal O[[\Gamma^-]]$ be precisely the relative integral element defined in R33, with $\mathcal O=\mathbf Z_{p^2}$ after the simultaneous unramified markings there. A finite unramified extension does not affect the argument. By [#17 R16](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md), corrected at commit 8c8a7824d115b1857550c18a98eb55c1c838d168, its augmentation order is even and at least two; order exactly two implies finiteness of the entire usual primary group. R33 identifies the geometric element with a unit multiple of that same signed element. Thus the hypothesis forces augmentation order at least four. This reasoning also allows $A=0$.

Choose a topological generator $\gamma_0$ of $\Gamma^-$. Its Gaussian angular character satisfies
$$
 \vartheta(\gamma_0)\in1+p\mathcal O,\qquad
       v_p(\vartheta(\gamma_0)-1)=1.
$$
For example the class of $1+pi$ generates this one-dimensional quotient, and its angular value is $(1+pi)/(1-pi)$; replacing a generator by a $\mathbf Z_p^\times$ power preserves the displayed valuation. Put $T=[\gamma_0]-1$. The order assertion and integrality say
$$
                 A(T)=T^4H(T),\qquad H(T)\in\mathcal O[[T]].
$$
For $m=j(p+1)$, evaluation at $\vartheta^m$ sends $T$ to
$x_m=\vartheta(\gamma_0)^m-1$. The $p$-adic logarithm and exponential on $1+p\mathcal O$ give
$$
                   v_p(x_m)=1+v_p(m)=1+v_p(j).
$$
Every coefficient of $H$ is integral and $v_p(x_m)>0$, so its convergent value is integral. Consequently
$$
                   v_p A(\vartheta^m)\ge4(1+v_pj).              \tag{2}
$$

At exactly the weights with nonzero original reference, R33(1) is the equality of actual values
$$
       A(\vartheta^m)=C\sqrt\ell\,\ell^{-m}(R_m^\theta)^2.
$$
The fixed finite-mark constant $C$, the chosen good twist multiplier $\sqrt\ell$, and $\ell^{-m}$ are $p$-units outside the already excluded fixed finite set. Taking valuations in this equality and using (2) proves (1). No variation of the reference period or replacement of the original signed element occurs. Where the reference coefficient is zero, only the cleared coefficient identity R33(5) is retained.

## Consequence and exact scope

The earlier inert short-block restriction in GAPS.md is therefore superseded by (1) on every defined original central ratio. This extension uses the same original integral signed line and R33's geometric interpolation. It does not use a prime-to-$p$ interpolation statement from the ramified non-split Katz construction.

Combining this result with the registered split-prime comparison [#17 R9](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md), failure of the topic's goal would force, for both original curves and all sufficiently large primes,
$$
   v_pR^\theta_{j(p-\chi_{-4}(p))}\ge2(1+v_pj)
$$
at every positive original signed index with nonzero reference. This is a stronger necessary consequence of failure; it supplies no contradiction to that consequence. In particular it neither proves an upper bound for one of these valuations at infinitely many $p$, nor proves the required nonvanishing of $I_{*,F_\theta}$.

