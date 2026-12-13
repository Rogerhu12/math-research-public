# R3140 — Two forbidden intervals for the full original Katz lambda from the first two pure wild orbits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-forbidden-intervals-for-the-full-original-katz-lambda-from-the-first-two-pure-wild-orbits.md)。以下保留全部证明正文。

# Two forbidden intervals for the full original Katz lambda from the first two pure wild orbits

Use $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $C=E_{25}$, the split strong old ray, and the ordinary native anticyclotomic Katz series $\mathcal K_A^-$ of [the genuine square identity](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Write $\lambda_A=\lambda(\mathcal K_A^-)=2\lambda(Q_p)$ for the **whole** Iwasawa degree. For $j=1,2$, write $e_j=\varphi(p^j)$, and let $\eta$ be any primitive wild anticyclotomic character of order $p^j$. Its conductor at each of the two split places is $p^{j+1}$. The following alternatives hold uniformly as $p$ increases on the ray.

| Wild order | If $L_K(\psi_A\eta,1)\ne0$ | If $L_K(\psi_A\eta,1)=0$ |
| --- | --- | --- |
| $p$ | $\lambda_A\le (5/4+o(1))e_1$ | $\lambda_A\ge 2e_1+2$ |
| $p^2$ | $\lambda_A\le (3/2+o(1))e_2$ | $\lambda_A\ge 2e_2+2$ |

The second row is unconditionally in its nonzero alternative for all sufficiently large study primes by [the conductor-$p^3$ critical-shell theorem](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md). The direct two-place norm proof below yields the displayed coefficient $3/2$. In fact the earlier one-sided convolution gives the stronger coefficient $1+o(1)$ in this row, as explained below. In either row the alternative holds on its entire orbit. In the small alternative the exact formula is $\lambda_A=e_j v_p\mathcal K_A^-(\eta(\gamma)-1)$ with $v_p(p)=1$. In the large alternative $\Phi_{p^j}(1+X)^2$ divides the Katz series integrally. In particular a single large first-layer value of $\lambda_A$ forces actual characteristic-zero central vanishing on the corresponding whole orbit as soon as it exceeds the first small bound; the same holds at layer two with its own threshold. These intervals concern $\lambda_A$, independently of the previous bounds for the multiplicity at $X=0$.

## A globally integral numerator with a known pure-wild local divisor

Put $k=j+1$, $P=p^k$. Fix a real hexagonal lattice with algebraic differential for both rows. The imprimitive old modulus $f$ can be fixed as in [the marked elliptic function and its two moments](../notes/2026-12-13-the-genuine-anticyclotomic-square-at-inverse-weight-from-one-connected-layer-and-three-opposite-layers-of-elliptic-units.md). At infinity degree one, the old character $t$ for $A$ is nontrivial on the old units (in particular it compensates $\mu_6$). Thus its translate sum of $E_1^*$ is an actual elliptic function $G$: the sum of the coefficients of the nonperiodic zeta representation is zero. Its poles are on the fixed old torsion divisor. The zeta addition formula and algebraicity of the old torsion zeta values give a rational function over a fixed number field. Equivalently use precisely the fixed old function $G$ from the cited construction.

Group the ideal series for $\psi_A^{-1}\eta$ in classes modulo $fP$. The sum $B(\eta)$ of its finite-character-weighted $E_1^*(\Omega m/(fP))$ over the unit classes, with the associated marking of $\Omega$, equals a fixed nonzero period-normalization factor times $P L_K(\psi_A\eta^{\pm1},1)$; the possible inversion is the choice of ideal involution. This follows by summing the translated lattice series, first in its domain of absolute convergence and then by continuation. The dilation power is $P$ since the summand has degree $-1$. The same relation with the appropriate fixed CM period is the algebraic critical normalization in Katz interpolation. All old corrections are fixed at the nonsplit bad places: an odd-order anticyclotomic unramified character is trivial on a conjugation-stable prime ideal.

By the Chinese remainder theorem the old sum is $G(Z)$ up to a fixed scalar and character roots of unity, at primitive $P$-division points $Z$ with both split components primitive. A fixed positive integer $c$ makes $cB(\eta)$ algebraic integral for every such $p,j,\eta$. Indeed on good models a point $Z$ can reduce to no pole of $G$: at either place above $p$ the étale component of order $P$ survives, and away from $p$ the $P$-torsion survives. It remains disjoint from the reductions of the fixed prime-to-$p$ old divisor. At finitely many old primes use a fixed change to potential good reduction and clear the fixed vertical denominators. This uses the nontrivial old character before the denominator estimate; estimating each single zeta value separately would lose a factor $P$.

Galois over $K$ acts on $A[fP]$ by scalars. The conjugates of $B(\eta)$ are accordingly $B(\eta^a)$ times roots of unity for $a\in(\mathbf Z/p^j)^\times$, uniformly in $a$. The old finite character has values in $K$; at the other complex embedding complex conjugation gives the same list, using $\rho(\bar m)=\overline{\rho(m)}$ and the real model. In particular nonvanishing holds simultaneously over the orbit. At a marked place the conductor-$k$ epsilon in [Hsieh, (4.16), Proposition 4.9](https://arxiv.org/pdf/1112.1574) is $\lambda_\mathfrak p(p)^k\tau_k$ times a unit, with $\lambda=\psi_A^{-1}\eta$ and $v_p\lambda_\mathfrak p(p)=-1$. Both $p$-Euler factors are ramified and the ordinary period is a unit. Therefore
$$
 v_p(cB(\eta))=v_p\mathcal K_A^-(\eta^{\pm1}(\gamma)-1)+k/2.           \tag{1}
$$
Here $v_p\tau_k=k/2$ for the primitive local Gauss sum. For $k=2$ write each unit as $u+pv$ and sum over $v$: the restriction of the primitive character to $1+p\mathbf Z_p$ selects one nonzero $u\bmod p$, giving $p$ times a root of unity. For $k=3$ first sum over the last digit, selecting one nonzero class modulo $p$. The remaining middle digit gives a nondegenerate quadratic Gauss sum times $p$ and a root of unity. Explicitly use the primitive local character on principal units via the $p$-adic logarithm and $\log(1+pt)=pt-p^2t^2/2\bmod p^3$ for $p>3$. The quadratic coefficient is a unit modulo $p$ since the character has full conductor. The square of the quadratic Gauss sum is $p$ times a root of unity. These elementary evaluations are independent of the tame component or the choice of primitive additive character.

The coefficients of the native Katz series are unramified integers. The points $\eta^a(\gamma)-1$ are conjugate over the completed maximal unramified field, so all their values have the same valuation. If the primitive central values are nonzero, the product formula applied to $cB(\eta)$ gives
$$
  v_p\mathcal K_A^-(\eta(\gamma)-1)
       \le {k\over2}
          +{\log\bigl(C\,\mathbb E_{\eta'}|L_K(\psi_A\eta',1)|\bigr)
                   \over\log p},                                      \tag{2}
$$
where $C$ is fixed. We used concavity of the logarithm and the archimedean factor $P=p^k$.

## Two elementary thin-orbit upper means

Both split-prime root numbers equal the original positive sign, since the two inverse local unitary characters multiply in the epsilon factor to their value on $-1$ and the wild characters have odd order. The old characters and the archimedean type remain fixed. The weight-two newforms have trivial central character, and their real central values are nonnegative by [Guo's positivity theorem](https://doi.org/10.4153/CJM-1996-005-3). We claim
$$
 \mathbb E_{\eta'}|L_K(\psi_A\eta',1)|\ll
 \begin{cases}
 p^{1/4+o(1)} & k=2,\\
 p^{o(1)} & k=3 .
 \end{cases}                                                          \tag{3}
$$

Here are complete counting details. Remove rational contents from the ideals as in [the folded primitive wild moment](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md), omitting both primes above the split $p$. The group of primitive directions has one signed exponent for each good split prime different from $p$. The absolute central weight at a direction $g$ is $1/H(g)$ where $H(g)$ is the absolute value of a generator of the primitive ideal. The positive-sign Mellin weight after summing rational contents is $O(\exp(-cH(g)^2/P))$ by partial summation of $\sum\chi_K(m)/m$ with the fixed old deletions and the deletion at $p$. The primitive projector on the wild orbit is a linear combination of the two kernels at levels $k,k-1$ with coefficients $p/(p-1),-1/(p-1)$. A kernel at level $i$ consists of at most $p-1$ projective residue lines modulo $p^i$, namely the tame lifts in the split ratio. Each such line admits $O(1+T^2/p^i)$ primitive directions of height at most $T$ by the two successive minima bound: on a single row of the lattice through zero there are at most two primitive vectors, and the remaining rows contribute the area term. The bound is also $O(T^2)$ without congruences. For the lower kernel divided by $p-1$, at $k=2$ the unrestricted bound with cutoff $p$ gives $O(1)$. At $k=3$ use the unrestricted count below $\sqrt p$ and $O(p(1+T^2/p^2))$ above it with cutoff $p^{3/2}$; after dividing by $p-1$ the result is $O(p^{-1/2+o(1)})$.

Write $N_k(T)$ for the count in the upper kernel. For every fixed integer $h\ge1$, $T=p^t$ in a fixed polynomial range bounded away from zero in $t$, we have
$$
  N_k(T)\ll p^{o_h(1)}\{p(1+T^{2h}/p^k)\}^{1/h}.                     \tag{4}
$$
Indeed choose signs for the split primes independently and keep the corresponding orthant. Some orthant retains a fraction $\ge p^{-o(1)}$ of the input vectors, since each has $O(\log p/\log\log p)$ distinct primes in its norm. All products of $h$ inputs in the orthant remain primitive and have height at most $T^h$. They stay in the upper kernel, to which the same projective count applies. In a fixed orthant the norm specifies a direction, hence the ordered multiplicity at a product of norm $m$ is at most $\tau_h(m)=p^{o_h(1)}$ here. This proves (4).

At $k=3$ and $\epsilon\le t\le1$ take $h=\lceil1/t\rceil$. Then $1\le ht\le2$ and
$$
 \max(1/h,\,2t-2/h)\le t.
$$
Thus $N_3(T)/T\le p^{o_\epsilon(1)}$. At $1\le t\le3/2+o(1)$ the direct line count gives the same bound. At $k=2$, for $1/(n+1)\le t\le1/n$ take the better of $h=n,n+1$. The exponent in (4) after dividing by $T$ is at most
$$
    \min(1/n-t,\,t-1/(n+1))\le1/(2n(n+1))\le1/4 .
$$
For $t$ above one the exponential cutoff allows restriction to $t=1+o(1)$, where the direct bound suffices. In both cases $t<\epsilon$ costs $O(p^\epsilon)$ by the unrestricted count, there are $O(\log p)$ dyadic shells in the polynomial range, and heights beyond $\sqrt P\,\log p$ are negligible. First fix $\epsilon$ and then let it decrease. This proves (3) even when a whole primitive orbit vanishes.

## The distinction between the alternatives

Insert (3) into (2). The valuation of the native Katz value is at most $5/4+o(1)$ in the first nonzero case and $3/2+o(1)$ in the second. The reference $\mathcal K_C^-$ is a unit and the exact native square identity now puts $v_p Q_p(\eta(\gamma)-1)$ strictly below one in both cases. For an integral series of $\mu=0$ evaluated at a primitive argument of valuation $1/e_j$, a value of valuation less than one must come from its first unit coefficient, uniquely, at index less than $e_j$. Hence $\lambda_A=2\lambda(Q_p)=e_j v_p\mathcal K_A^-(\eta(\gamma)-1)$, proving the two small alternatives.

If the central value vanishes, interpolation and the square identity imply $Q_p(\eta(\gamma)-1)=0$. The shifted cyclotomic polynomial is distinguished Eisenstein over the unramified coefficient ring. Weierstrass division gives $\Phi_{p^j}(1+X)\mid Q_p(X)$ integrally, and $X$ also divides the quotient since $Q_p(0)=0$ and $\Phi_{p^j}(1)=p$. Thus $\lambda_A\ge2(e_j+1)$. This proves both large alternatives without an assumption on the other layer. For the actual $A$ the second alternative at $j=2$ is excluded by the cited squarefree angular sieve at conductor $p^3$. More precisely, in the primitive native coordinate (up to simultaneous inversion), [the full angular convolution identity](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) writes the original $\mathcal K_A^-$ as a unit times the square of the degree-$90$ physical unary series. Basis changes on the common CM period are units; the Teichmüller-trivial component and the principal-unit ratio in the common-period square select the same branch. Thus if $\lambda_p$ denotes its unary Weierstrass degree, then $\lambda_A=2\lambda_p$. The [one-sided multiplicative-correlation bound](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md) and the conductor-$p^3$ nonvanishing theorem give the unconditional conclusion
$
                    \lambda_A\le (1+o(1))\,p(p-1).
$
They give the same first-layer coefficient $5/4$ as the direct norm bound here when the first-layer central value is nonzero. The independent calculation (1)–(4) starts with the two-place rational function and a primitive Gauss sum, without a one-sided unary correlation. The stabilization and integral usual-primary growth from the second layer were already shown in [the actual norm-kernel calculation](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md). The first pure-wild orbit and the occurrence of the original degree two at infinitely many study primes remain open.
