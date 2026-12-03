# Castella 2026-02-13 稿中 compact 反圆分特化的范围

**已证明的校正说明。** 本文仅针对所列两个较强表述；保留足以支持原最小秩等价的单射和支撑论证。2026-12-03。

The second map in Proposition 6.2.1 on printed page 22 of F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2* (author's PDF dated February 13, 2026), need not be surjective, even after inverting the study prime. This concerns the **compact, reversed-local-condition** map in that proposition. The distinction matters because an isomorphism there could erroneously turn a one-dimensional space of universal norms into an upper bound for the whole base Selmer group. Here is an explicit independent counterexample at $p=5$, followed by the support argument sufficient for the use on pages 25–26. [Author's PDF, pp. 21–26](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=22)

## Compact source and base target

Let $K=\mathbf Q(i)$, let $p\ge5$ split as $\mathfrak p\bar{\mathfrak p}$, and let $D_\infty/K$ be the anticyclotomic $\mathbf Z_p$-extension. Write $\Lambda=\mathbf Z_p[[\Gamma]]$, $\Gamma=\operatorname{Gal}(D_\infty/K)$, and $S=\gamma-1$ for a topological generator. For a good-ordinary $E/\mathbf Q$ with CM by $\mathbf Z[i]$, $T=T_{\psi_E}$ denotes the single CM Tate-module constituent in Castella's conventions; extending scalars to his coefficient ring simply extends the residue field of the rational augmentation prime. Write $\mathbb T$ for his anticyclotomic deformation. The square or inverse power of the universal character implicit in $\Psi_S^{c-1}$ is an automorphic change of parameter for $p>2$. The disputed compact map is
$
 r:\operatorname{Sel}_{0,\emptyset}(K,\mathbb T)/S
       \longrightarrow\operatorname{Sel}_{0,\emptyset}(K,T).
$
The first subscript means zero at $\mathfrak p$, the second is the relaxed condition at $\bar{\mathfrak p}$. Away from $p$ one uses Castella's propagated finite conditions, which are zero after passing to the rational CM coefficient at any finite base place.

Agboola–Howard, Proposition 2.4.4 on printed page 1027, prove that the **relaxed compact** module $S_{\rm rel}(D_\infty,T)$ is finitely generated, torsion-free and of rank one over $\Lambda$. Their standing hypotheses are $h_K=1$, maximal-order CM, and good ordinary $p>3$ (printed pp. 1001–1002). Their relaxed condition at both primes above $p$ contains the reversed one. Under Shapiro and corestriction the numerator $M=\operatorname{Sel}_{0,\emptyset}(K,\mathbb T)$ is thus a submodule of that torsion-free rank-one module. Localizing at the height-one augmentation prime $(S)$ gives a finitely generated torsion-free module over the DVR $R=\Lambda_{(S)}$, hence a free module of rank at most one. Consequently
$
 \dim_{\mathbf Q_p}((M/SM)\otimes\mathbf Q_p)\le1 .
$
This argument controls augmentation torsion explicitly. It does not require a rank bound from the paper under examination. The same inequality holds with dimensions taken over Castella's finite coefficient field. [Agboola–Howard, Proposition 2.4.4 and §1.1](https://www.numdam.org/item/10.5802/aif.2206.pdf#page=28)

Now take $n=29274=2\cdot3\cdot7\cdot17\cdot41$ and $E:y^2=x(x-n)(x+n)$. The following integral points can be checked by substitution:
$
\begin{split}
 P_1&=(-28322,1246168),&P_2&=(-28224,1305360),\\
 P_3&=(-24276,2548980),&P_4&=(-19278,3058776).
\end{split}
$
For the full rational two-descent map with coordinates $(x,x+n)$ modulo squares (using the product of the other root differences for a zero coordinate), the images of $(0,0),(-n,0),P_1,P_2,P_3,P_4$ are
$
 (-1,29274),\ (-29274,2),\ (-2,238),\ (-1,42),\ (-21,102),\ (-238,51).
$
Encode each sign/prime support in the order $(-1,2,3,7,17,41)$, in bit positions $0,\ldots,5$ for the first coordinate and $6,\ldots,11$ for the second. Successive highest-pivot elimination on these six rows gives pivots $11,7,10,9,5,4$ in that order. Their independence shows that $E(\mathbf Q)/2E(\mathbf Q)$ has dimension at least six. Its torsion part has dimension two since $E[2](\mathbf Q)$ has order four, so the Mordell–Weil rank is at least four.

The curve has $j=1728$ and CM by the maximal order (the automorphism $(x,y)\mapsto(-x,iy)$ is already defined over $K$). Its discriminant has prime support in $2\cdot3\cdot7\cdot17\cdot41$. At $p=5$ it has good ordinary reduction with $\#E(\mathbf F_5)=8,\ a_5=-2$; the residual ordinary eigenvalue is different from one. The CM field has discriminant $-4$, class number one and $5=(2+i)(2-i)$. Furthermore $n\equiv2\bmod8$ gives global root number $+1$ by the congruent-number root-number formula. The rank lower bound implies $L(E,1)=0$ by the rank-zero theorem for modular elliptic curves; hence its central order is positive and even. Section 6.1 of the author's draft allows distinct auxiliary split primes prime to $5N_E$, for instance $13,29$, and provides characters with its prescribed nonvanishing and local nontriviality. The map $r$ itself involves neither auxiliary character. No assumption of a rank upper bound occurs in Proposition 6.2.1. [Tian, introduction, for the root number](https://doi.org/10.1073/pnas.1216991109) [Castella, §6.1, printed pp. 21–22](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=21)

For clarity, the reversed target has dimension at least three **inside its actual local conditions**. Four independent points over $\mathbf Q$ and their $i$-multiples give four independent $\mathbf Q(i)$-directions over $K$. Complex conjugation fixes the rational points and negates their $i$-multiples; a relation over $\mathbf Q(i)$ therefore yields two rational relations. The four independent $\mathbf Q(i)$-directions yield four independent finite Kummer classes in either split $5$-adic CM constituent. The finite Kummer image in a one-dimensional local elliptic group at $\mathfrak p$ has dimension at most one. The kernel from these four classes thus has dimension at least three. At $\bar{\mathfrak p}$ all classes are allowed, and at all finite $v\nmid5$ rational local elliptic Kummer classes vanish. The resulting kernel therefore belongs to $\operatorname{Sel}_{0,\emptyset}(K,T)\otimes\mathbf Q_5$. Rational global classes in these finite local conditions can be lifted to the corresponding compact group after scalar extension: clear the denominators of a continuous cocycle on the compact Galois group and those of the finitely many local coboundaries at the constrained places. Equivalently use propagation of the rational local conditions to $T$.

The displayed $r$ has rational source dimension at most one and rational target dimension at least three. Its rational cokernel has dimension at least two. In particular the assertion that both maps in Proposition 6.2.1 are isomorphisms is false as written. This argument does not dispute the distinct discrete control map $r^*$.

## The injection and the support argument

Here is the rational injection used in the last paragraph of the proof of Theorem 6.3.1. The exact coefficient sequence for multiplication by $S$ gives an injection of the full global $H^1(\mathbb T)/S$ into $H^1(T)$. The compact Selmer kernel is $S$-saturated at the rational augmentation prime. Indeed, at a constrained place, the same coefficient sequence shows that the $S$-torsion of local $H^1(\mathbb T)_{(S)}$ is a quotient of $H^0(K_v,V)$, where $V=T\otimes\mathbf Q_p$, and this is zero (the $p$-power torsion of $E(K_v)$ is finite). The local target for a strict rational condition is this local $H^1$, and a relaxed place imposes no quotient. For the counterexample, at every bad place inertia acts through a nontrivial finite character on the CM line over $K$. At odd divisors of the twist this is its quadratic inertia character; at the dyadic place the finite character of the Gaussian CM curve on inertia has order four, which a quadratic twist preserves. This remains true in the unramified-at-$v$ anticyclotomic tower. The inertia action has order prime to $p=5$ for the congruent-number CM curve. Thus the propagated compact $H^1_f$ there vanishes: $H^0(K_{n,v},V/T)=0$ and $H^1_f(K_{n,v},V)=0$. The same reasoning at the bad primes applies to the two fixed congruent-number targets for good $p\ge5$. This is sufficient for the curves discussed here. By saturation, the rational specialization of the compact Selmer kernel injects into the base Selmer kernel. The base group may contain classes outside the image of the universal norms.

Finally, let $R$ be the rational augmentation DVR, with residue field $k$. For a finitely generated torsion $R$-module $D$,
$
  v_S(\operatorname{char} D)=\operatorname{length}_R D,\qquad
  \dim_k D/SD\le\operatorname{length}_R D .
$
A characteristic ideal gives the length. It does not give the left-hand dimension in the inequality (use $D=R/S^2$). Therefore an equality of characteristic ideals such as (6.7), on printed page 25, cannot alone imply the unnumbered numerical equality immediately following (6.7) with twice the **dimension modulo $S$**. For example the rank-one modules $X=R\oplus R/S^2,\ M=R,\ Z=M/(SM)$ and a unit companion satisfy $\operatorname{char}(X_{\mathrm{tors}})=\operatorname{char}(Z)^2$, but $\dim_k X/SX=2$ whereas $1+2\dim_k Z/SZ=3$.

The **minimal-rank equivalence** that is actually needed in (6.8) uses only support. Under its auxiliary hypothesis that the companion Katz value at augmentation is nonzero, (6.7) yields $X_{\rm tors}=0$ in $R$ if and only if $Z=0$ in $R$. Discrete control and $\operatorname{rank}_R X=1$ make the former equivalent to a one-dimensional base reversed group. A rank-one torsion-free compact module is free at $R$, so $Z=0$ means that the actual diagonal class generates it at $R$. This is equivalent to nonvanishing modulo $S$, which the compact **injection** takes to the actual base class. This explains why the warning about the two stronger statements supplies no counterexample to Theorem B's forward implication. Neither compact surjectivity nor the invalid numerical inference is an input to the fixed-pair results on division fields, class groups, geometric two-step quotients or moments. No horizontal finiteness follows from the compact specialization.
