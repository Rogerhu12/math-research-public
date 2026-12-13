# R3319 — One cyclotomic Miller product of the original graph and two fixed rational point values give the same unramified Kummer radical

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-cyclotomic-miller-product-of-the-original-graph-and-two-fixed-rational-point-values-give-the-same-unramified-kummer-radical.md)。以下保留全部证明正文。

# One cyclotomic Miller product of the original graph and two fixed rational point values give the same unramified Kummer radical

Let $A=E_{225}$, let $p=\pi\bar\pi$ be a strong split study prime, and put $N=p^b$. Let $F=K(A[N])$, $B^-=K(A[\bar\pi^b])$, $B^+=K(A[\pi^b])$, and $L=K((\psi_A/\bar\psi_A)\bmod N)$. The [one-sided field equality](../notes/2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) describes the splitting field of the ordinary division fiber of the genuine Stickelberger numerator $Y_b$. We determine its multiplicative Kummer radical, including the smaller field of its reference values, the local power conditions and a uniform height bound for each rational-point reference.

Take generators $T\in A[\bar\pi^b]$ and $S\in A[\pi^b]$. For $V=T,S$ let $f_V$ be a function defined over $K(V)$ with divisor $N(V)-N(O)$. Such a function exists over this field by the principal divisor criterion and descent up to scalar. For a point $D$ let
$$
                   m_V(D;H)=\frac{f_V(D+H)}{f_V(H)} ,
$$
where the arguments avoid the two points in the divisor. We take the shifts $H$ rational. Any two fixed nontorsion rational shifts with nontorsion difference suffice to make the choice for a given $D$: at most one translate can be torsion. For the two rational basis points $P_i$ take one common rational shift avoiding the finite exceptions. All choices disappear modulo $N$th powers. This is evaluation on the degree-zero divisor $(D+H)-(H)$ representing $D$; thus the scalar of $f_V$ also disappears.

Let $X_b\in A(L)$ be the single original graph vertex with its fixed old trace. Then $F=B^-(\mu_N)$ and $\operatorname{Gal}(F/B^-)=(\mathbf Z/N)^\times$ acts by its cyclotomic character. Indeed on the kernel of the $\bar\pi$ line the other CM character is exactly the determinant, and the full diagonal-coordinate choices are available by ray reciprocity. Write $\sigma_u$ for the cyclotomic action of $u$ over $B^-$; on $L$ it acts by the same ratio label $u$. Form the actual cyclotomic product
$$
        U_{p,b}=\prod_{\substack{1\le a<N\\p\nmid a}}
                     \sigma_{a^{-1}}\big(m_T(X_b;H)\big)^a\in F^\times.   \tag{1}
$$
For the primitive strict rational combination $R_p^*=r_1P_1+r_2P_2$, choose ordinary lifts $r_i\bmod N$ and put
$$
                 V_{p,b}=m_S(P_1;H')^{r_1}m_S(P_2;H')^{r_2}
                                  \in (B^+)^\times.                      \tag{2}
$$
Write $t=\min(b,\nu_p)$, with $\nu_p$ the content of the original strict class and $\nu_p=\infty$ allowed. Then, in $F^\times/F^{\times N}$,
$$
              \langle [U_{p,b}]\rangle
                        =\langle [V_{p,b}]^{\,p^t}\rangle,\qquad
               \operatorname{ord}([U_{p,b}])=p^{b-t}.                    \tag{3}
$$
The reference class (2) has order $p^b$ already in $(B^+)^\times/(B^+)^{\times N}$ and retains that order in $F$. The original usual primary is finite if and only if the actual products (1) fail to be powers at some depth. For every $b$, all finite valuations of (1) are multiples of $N$, and it **is** an $N$th power at all places of $F$ over $p$. The same two local assertions hold for (2) over the smaller $B^+$. Thus finite ideal valuations alone cannot exhibit a nontrivial class in (3).

## Tate evaluation and exact order

Use the Tate–Lichtenbaum evaluation of points on principal multiples of torsion divisors. It associates to $m_V(D;H)$ in the multiplicative group modulo $N$th powers the Kummer class of $D$ paired with $V$ by the Weil pairing. This holds over any field of characteristic zero containing $D,V,H$, regardless of whether it contains $\mu_N$, with values in $H^1(\mu_N)=k^\times/k^{\times N}$. One can see the identification by pulling the torsion divisor back under $[N]$, choosing a function making the resulting divisor principal, and evaluating on a division lift of $D$. The Galois quotient of the chosen root is the Weil pairing of its translation with $V$. Divisor changes in the second argument only introduce $N$th powers by Weil reciprocity. Either consistent pairing convention gives the same cyclic subgroup. See also the [geometric construction of the Tate pairing](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/geometric_tate_pairing.pdf).

Multiplicativity of this evaluation in $D$ and equivariance for automorphisms fixing $T,H$ identify (1) with the pairing of the usual Kummer class of $Y_b=\sum_a[a]\sigma_{a^{-1}}X_b$ with $T$. Only its connected component contributes. Likewise (2) pairs the opposite coefficient Kummer class of the original rational combination with $S$, already over $B^+$. Over $F$ all torsion is constant; pairing against either specified generator is an isomorphism from the opposite CM line onto $\mu_N$. The comparison of the whole classes in the one-sided field theorem, or the equality of their kernels together with cyclicity over $F$, now proves (3). The restriction of the primitive reference class to $G_{K^{\rm ab}}$ surjects onto the coefficient line modulo $N$. Thus (2) has the full stated order over both fields.

Over $B^+$ the class in (2) comes by pairing an integral Kummer class strict at the two study places, unramified at all good places away from $p$, and zero at the fixed bad places after the old exclusions. At a good place of residue characteristic different from $p$, the unramified condition with coefficients in $\mu_N$ implies $N$ divides the valuation of a representative. This follows after unramified extension to contain $\mu_N$ and then from the tame valuation map. Strictness gives a local $N$th power at the study places. This proves both assertions for (2). For (1) they follow from (3) by base change. In particular the principal fractional ideal $(V_{p,b})$ over $B^+$, is an $N$th power of a fractional ideal; likewise for $U_{p,b}$ over $F$.

## Uniform height of the two reference roots

With the basis and shifts fixed, for a constant depending only on these choices and $A$,
$$
              h\!\left(m_S(P_i;H')\right)\le C N,\qquad
              h\!\left(\sqrt[N]{m_S(P_i;H')}\right)\le C .              \tag{4}
$$
No field-degree cost is implicit here; these are absolute logarithmic Weil heights. To prove this, use a local Néron function $\lambda_v$ for $(O)$ on $A$. The principal divisor identity expresses $N^{-1}\log|m_S(P;H')|_v$, up to the fixed sign convention, as
$$
  \lambda_v(P+H'-S)-\lambda_v(P+H')-\lambda_v(H'-S)+\lambda_v(H').
$$
The additive normalization cancels. Local Néron functions are bounded below uniformly in the point at each place, with a zero lower bound at good finite places for the integral normalization. The sums of the lower-bound constants over places of a number field, weighted by their normalized local degrees, can be bounded on the fixed base and pulled up to every extension. Consequently the sum of the absolute local Néron functions of any such point is at most its canonical height plus a fixed constant, up to the conventional common factor. Translating by torsion preserves the canonical height. This proves the first estimate in (4); every $N$th root has $1/N$ of the original height, proving the second.

These bounds concern each of the two rational-point inputs separately. The coefficients in the strict combination, the content $\nu_p$, and the class of the original product (1) can still vary with the study prime.
