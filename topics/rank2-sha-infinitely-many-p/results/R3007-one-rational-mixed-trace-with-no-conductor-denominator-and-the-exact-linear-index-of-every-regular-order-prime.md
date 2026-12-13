# R3007 — One rational mixed trace with no conductor denominator and the exact linear index of every regular order prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md)。以下保留全部证明正文。

# One rational mixed trace with no conductor denominator and the exact linear index of every regular order prime

Use the old real-sign weight-one Artin and Eisenstein tests on $g=\theta(\Omega)$, $e=\theta(1)$ in [the old CM comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md). As before $A,B,C$ have coefficients $225,2025,25$ in $y^2=x^3+a$. For a sufficiently large split good rational conductor $q$, let $n$ be the largest divisor of $q-1$ prime to six and $F/K$ its degree-$n$ ring class subextension, $K=\mathbf Q(\sqrt{-3})$. Choose a generator $\sigma$. Write $b,c$ for the actual single identity-label first-edge Artin and Eisenstein values, **undepleted**, with real origins at the two old base curves. The common angular action labels their conjugates $b_i=\sigma^i b$, $c_i=\sigma^i c$ for $0\le i<n$.

There is a fixed $\gamma\in\{1,\sqrt{-3}\}$ and one fixed positive integer $d$ such that the following rational number is defined for every such $q$:
$$
   T_j=q\,\operatorname{Tr}_{F/K}(b\,\sigma^j c),\qquad
   J_q=\frac{d\gamma}{n}\sum_{j=0}^{n-1}j(T_j-T_{-j})\in\mathbf Q .
                                                                            \tag{1}
$$
Its reduced denominator divides $n$. For every sufficiently large $p^a\Vert n$ regular at $q$, set $h=v_p^{(a)}M(q,a)$ for [the single-label full-depth Artin trace](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md), with the value $a$ for a zero residue. Then
$$
                v_p\operatorname{den}(J_q)=a-h.                          \tag{2}
$$
Thus a study prime $p$ appears in a reduced denominator of (1) at a regular conductor if and only if the original usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite. The test applies to both splitting types. When the primary is finite of order $p^t$, for any $b_0>t/2$ there is a positive-density set of regular $q$ with $p^{b_0}\mid q-1$ for which the exact exponent is $v_p(q-1)-t/2$. At other regular $q$ this exponent is at most $\max(0,v_p(q-1)-t/2)$. The construction in (1) involves only degree-two products of original CM values in a trace to the fixed imaginary quadratic field, followed by one ordinary rational division. In particular there is no new denominator prime from the moving conductor $q$ or from any other place outside $n$.

## Integrality at the moving prime

We give the conductor calculation before reducing at any study prime. There is a fixed integer clearing the old denominators of $b_i,c_i$ away from $q$. At $q$ all $q b_i$ and $q c_i$ are integral at both primes. Indeed the moving quotients are all strictly descending, hence their subgroups project isomorphically onto the étale CM factor on the generic fiber. Over a finite extension splitting the torsion, their sections have distinct reductions, so their quotient isogenies are étale and preserve a generating differential up to a unit. Both fixed forms, including the old Eisenstein form after a fixed old factor, evaluate integrally before the explicit first-edge Hecke normalization $1/q$. See [the single-sided conductor bounds](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md).

Put $B_\chi=\sum_i\chi(i)b_i$ and $C_\chi=\sum_i\chi(i)c_i$ for characters of $C_n$. The field $K_{\mathfrak q}$ contains $\mu_n$ since $n\mid q-1$. The extension $F/K$ is totally tamely ramified of degree $n$ at both places above $q$. For every nontrivial character, $q B_\chi$ and $q C_{\chi^{-1}}$ have positive valuation if nonzero. They are integral by the preceding paragraph and each is in a nontrivial eigenspace of inertia, which acts trivially on the residue field. Their product is inertia invariant with integral normalized valuation. Therefore
$$
                              q B_\chi C_{\chi^{-1}}\quad
                              \text{is integral at }q .                  \tag{3}
$$
The factor at the trivial character vanishes since $\sum b_i=0$. Fourier inversion of (3) divides by $n$, a $q$-unit. It gives the integrality of every $T_j$ at both places above $q$. At every other place each product is integral after clearing the two fixed old denominators. Thus one integer $d$ makes all $dT_j$ integral for all $q,j$. This proves conductor cancellation on every composite order $n$ without restrictions on ranks of the individual character twists.

With the chosen real origins $\overline{b_i}=\varepsilon_B b_{-i}$, $\overline{c_i}=\varepsilon_E c_{-i}$, for fixed old signs. Hence $\overline{T_j}=\varepsilon_B\varepsilon_E T_{-j}$. Choose $\gamma=1$ if $-\varepsilon_B\varepsilon_E=1$ and $\gamma=\sqrt{-3}$ otherwise. The numerator of (1) is now a rational algebraic integer and hence an ordinary integer. The reduced denominator consequently divides $n$.

## A first moment before specializing the order

Work integrally above a large $p^a\Vert n$, put $N=p^a$, and write $\lambda_c=\sum c_i$. In the full local algebra one has
$$
 \begin{aligned}
   \sum_j jT_j
    &=q\sum_i b_i\sum_j j c_{i+j}\\
    &\equiv q\sum_i b_i\left(\sum_k k c_k-i\lambda_c\right)
       =-q\lambda_c\sum_i i b_i\pmod N .
 \end{aligned}
$$
In changing index $k=i+j$ any change of its representative is a multiple of $n$. The inversion $j\mapsto-j$ gives the opposite first moment modulo $N$. The unweighted sum of the $b_i$ is zero exactly. The trace of the Eisenstein coefficient is explicitly
$$
               \lambda_c=(2-a_q(C)/q)c_{\rm old}
$$
with $c_{\rm old}\ne0$ fixed. If $p\nmid\#C(\mathbf F_q)$ then $\lambda_c$ is a unit outside the fixed old exclusions, since $q=1\bmod p$. The first moment $\sum_i i b_i$ reduces after collecting $i$ modulo $N$ to that of the real order-$N$ Artin table. By its additive-trace identity this is $M(q,a)$ up to the generator convention. Thus
$$
                    n J_q\equiv -2d\gamma q\lambda_c M(q,a)\pmod N.      \tag{4}
$$
All factors multiplying $M(q,a)$ are units at an eligible $p$. Formula (2) follows. If an initial success at a conductor uses a smaller quotient, the identical calculation modulo that smaller order is the reduction of (4); a nonzero residue persists at the full $p$-depth. This proves the finiteness and attainment statements from the additive-trace theorem. Changing the angular generator changes the resulting rational number, but (2) is unchanged.

One may remove any irregular divisors from this denominator using only $q$ and the three group orders. Explicitly let $n_{\rm irr}$ be the product of the full $p$-parts of $n$ for primes dividing $\#A(\mathbf F_q)\#B(\mathbf F_q)\#C(\mathbf F_q)$ or the fixed old exclusions. Then $\operatorname{den}(n_{\rm irr}J_q)$ consists exactly of the factors described in (2). The original infinitude question is equivalent to the infinitude of prime support in this one sequence of reduced rational denominators. Conductor cancellation alone does not establish that infinitude.

## Comparison with the quadratic trace of the one-sided primitive

There is also a rational quadratic reading of the Artin source alone. In either of the degree-$n$ one-sided fields $J_s$ of [the ray period construction](../notes/2026-12-13-one-rational-norm-of-a-one-sided-ray-period-at-each-conductor-and-the-exact-denominator-at-every-regular-order-prime.md), write $P_i=\tau^i P_q^s$. Put $Q_k=\sum_iP_iP_{i+k}$. Its Fourier spectrum at a nontrivial character is
$$
                         \frac{q B_\chi B_{\chi^{-1}}}
                        {(\chi(1)-1)(\chi(1)^{-1}-1)}
$$
where $\chi(1)$ denotes the value at the chosen additive generator; the trivial spectrum is zero. The two Gauss factors multiply to $q$ because the order is odd. The spectrum is unchanged under inversion and independent of the one-sided choice. Conjugating interchanges the two sides with the same squared old sign; hence $Q_k\in\mathbf Q$. The integrality argument (3) applies also with two Artin factors, and the remaining character denominators are $q$-units. Thus $Q_k$ is integral at $q$.

Away from $q$ clear the fixed old denominators once. Modulo $N=p^a\Vert n$ the quantities $nP_i$ are all congruent to the same scalar $r=M(q,a)$ by the ray period comparison. Locally lift $r$ to the base integers and write $P_i=r/n+y_i$ with integral $y_i$. Trace zero gives $\sum_i y_i=-r$. Therefore $Q_k+r^2/n$ is integral at $p$, and the corresponding reduced denominator exponent at good regular $p$ is $\max(0,a-2h)$. In particular all $Q_k$ have the same fractional part locally. The Eisenstein source in (1) removes the extra factor of two from this exponent by inserting its nonzero augmentation in (4).
