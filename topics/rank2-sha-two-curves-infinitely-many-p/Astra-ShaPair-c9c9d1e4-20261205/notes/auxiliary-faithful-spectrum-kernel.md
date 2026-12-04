# Which Fourier values determine the original quadratic moment?

**Proved intermediate calculation.** Let $H=\langle g\rangle$ be cyclic of odd order $n>1$, $R=\mathbf Z[H]$, $I=(g-1)$. For $A\in I^2$, its quadratic coefficient $b(A)\in\mathbf Z/n$ is defined by $A=(g-1)^2 h(g)$ and $b(A)=h(1)\bmod n$. This is well-defined. In the rational semisimple algebra the annihilator of $(g-1)^2$ is spanned by $N=1+\cdots+g^{n-1}$, and in $R$ it is exactly $\mathbf ZN$ by coefficient comparison. Thus any change of $h$ changes $h(1)$ by a multiple of $n$. The coefficient agrees with the quadratic binomial moment because $(1+T)^a$ has degree-two coefficient $\binom a2$, and $I^2/I^3$ identifies with $\mathbf Z/n$ via this rule.

Fix any set $\mathcal D$ of divisors $m>1$ of $n$. Suppose the **exact** complex values $A(\chi)$ are given at every character of exact order in $\mathcal D$. The precise subgroup of ambiguities of $b(A)$ among integral augmentation-square elements is
$$
       L_{\mathcal D}(\mathbf Z/n),\qquad
       L_{\mathcal D}=\prod_{m\in\mathcal D}\Phi_m(1)
            =\prod_{p\mid n}p^{\,\#\{j:p^j\in\mathcal D\}}.
$$
In particular these values determine $b(A)$ modulo exactly $L_{\mathcal D}$, which divides $n$.

Indeed for a difference $(g-1)^2h(g)$ to vanish at the indicated characters is equivalent to $h(X)$ vanishing at their roots of unity. The distinct monic cyclotomic polynomials are coprime over $\mathbf Q$, and monic division in $\mathbf Z[X]$ then gives $\prod_{m\in\mathcal D}\Phi_m\mid h$. Evaluating at 1 proves necessity. Conversely $(g-1)^2\prod_{m\in\mathcal D}\Phi_m(g)$ realizes the stated step size. The formula $\Phi_{p^j}(1)=p$ follows from its geometric series. For every $n>1$, $\prod_{1<m\mid n}\Phi_m(1)=n$ by evaluating $(X^n-1)/(X-1)$ at 1. Induction on $n$ now proves $\Phi_m(1)=1$ for all other $m$.

One can recover the visible residues without a choice of unknown polynomials. For $p^j\Vert n$, project to $\mathbf Z[C_{p^j}]$ and denote the image of $g$ again by $g$. If one knows the pure characters of orders $p,\ldots,p^k$ with $1\le k\le j$, take a primitive $p^a$-th root $\zeta_a$ for each $1\le a\le k$. Then
$$
 b(A)\equiv
 -\sum_{a=1}^k
       \operatorname{Tr}_{\mathbf Q(\zeta_a)/\mathbf Q}
             \frac{A(\zeta_a)}{(\zeta_a-1)^2}
 \pmod{p^k}.                                                   \tag{1}
$$
Each quotient is the algebraic integer $h(\zeta_a)$. The sum over *all* $p^k$-th roots of each monomial $X^u$ is either $0$ or $p^k$, so summing $h$ and separating $h(1)$ gives (1). A trace at level $a$ is divisible by $p^{a-1}$, as the sum over primitive $p^a$-th roots of $X^u$ is the difference of the sums over all $p^a$-th and all $p^{a-1}$-th roots. Thus each successive layer in (1) affects at most the one new digit. This identity is for complex *values*, including phases and the denominators indicated in (1); a nonzero complex value alone gives no unit or nonzero residue in (1).

There is a bounded-coefficient version of the ambiguity for faithful data. Suppose $n$ has at least two prime factors and $p^j\Vert n$. Choose a different prime $r\mid n$ and put
$$
       V=(g+g^{-1}-2)\sum_{a=0}^{r-1}g^{an/r}.
$$
$V$ is actually integral and invariant under inversion. It is zero at every faithful character, has coefficients of absolute value at most four, and its quadratic coefficient is $r$, a $p$-adic unit. The trace sum is zero at a faithful character because $\chi(g^{n/r})$ has order $r$. Since $g+g^{-1}-2=g^{-1}(g-1)^2$, the quadratic coefficient equals the augmentation of the remaining factor, namely $r$. Thus even exact faithful values plus an $O(\log q)$ coordinate bound cannot on their own recover a single $p$-digit. This last $V$ is a group-ring test, with no assertion that it is a modular-symbol row.

The same sharp ambiguity has bounded coefficients for the *whole* high-order spectrum. Fix a cutoff $1\le B<n$ and prescribe the exact values at every character of order $>B$. For $p^j\Vert n$ let $k$ be the largest integer in $[0,j]$ with $p^k\le B$, and suppose $k>0$. Replacing the order-$r$ subgroup above by $\langle g^{p^k}\rangle$ gives
$$
 V_{p,k}=(g+g^{-1}-2)\sum_{a=0}^{n/p^k-1}g^{a p^k}.
$$
It vanishes at every character of order $>B$, since the character is nontrivial on this subgroup unless its order divides $p^k$. Its coefficients have magnitude at most four, its inversion symmetry is unchanged, and $b(V_{p,k})=n/p^k$ has valuation $j-k$, exactly the first ambiguous $p$-digit. In particular the classification for a high-order cutoff remains sharp even with coefficient errors bounded independently of $q$. For $k=0$ the given data already recover the full $p^j$ residue.

For the original $H=(\mathbf Z/q)^\times/\{\pm1\}$ of [#52 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md), use the two sign coordinates of the original full row with the fixed denominators inverted. The calculation applies after any required localization: at each $p\mid n$ the exact comparison in R31/R37 puts the corresponding projected row in $I^2$; locally on $H$ the other prime-to-$p$ character components already have $g-1$ invertible. For an elementary integral formulation the full absolute row has zero augmentation and translates to an inversion-invariant row after choosing a central translate, by the rank-two functional equation (R31). The oddness of $n$ then forces its linear coefficient modulo $n$ to vanish, hence the full row lies in $I^2$ after the fixed denominators are cleared. Equivalently one can use (1) directly on each $p$-primary quotient with $p$-adic coefficients. The ambiguity concerns what can be inferred from the indicated Fourier samples alone and does not grant permission to perturb the arithmetic row.

In particular the large-order range $\operatorname{ord}(\chi)>q^{45/52+\varepsilon}$ in the published Dasgupta–Khan theorem supplies a known nonvanishing statement at those characters on both original forms. Even the exact values of *all* characters in that range would leave every prime-power component of $b$ undetermined except possibly those attached to the unique prime $p$ whose full power $p^j\Vert n$ exceeds the threshold. Two such prime powers for different $p$ would have product greater than $n$. In the mixed-order case $n$ is not a prime power, and the complete faithful orbit by itself determines no residue at any $p\mid n$. See [the original and the 17-raised integral rows](auxiliary-faithful-Manin-rows.md) for an arithmetic comparison on the same finite graph. The remaining question is the nonvanishing of the original quadratic moment at unbounded primes; equation (1) does not prove it.

