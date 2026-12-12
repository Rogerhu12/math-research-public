# R2385 — Exact division of the full usual primary Selmer group across every successful tame step

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-division-of-the-full-usual-primary-selmer-group-across-every-successful-tame-step.md)。以下保留全部证明正文。

# Exact division of the full usual primary Selmer group across every successful tame step

Use the notation and hypotheses of [the Selmer filtration](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md), in particular $r\ge5$, $h=r^{m-1}$ and $d<h(r-1)$. Denote $L_m,L_{m-1}$ by $L,D$, and put
$$
 S_X=\operatorname{Sel}_{r^\infty}(E/X),\qquad
 A_X=\Sha(E/X)[r^\infty],\qquad
 C_X=A_X/(A_X)_{\rm div}.
$$
The finite group $C_X$ is also the quotient of $S_X$ by its maximal divisible subgroup. This follows by splitting off the divisible Kummer subgroup as an abstract group. All these groups are the ordinary groups without changes of local condition. We make **no** finiteness assumption on $A_D$.

**Theorem.** For $M=S,A,C$ restriction is injective, corestriction is surjective and
$$
        \operatorname{res}M_D=r M_L,\qquad
        \operatorname{res}\operatorname{cor}=r\quad\text{on }M_L .
                                                                  \tag{1}
$$
In particular, if $c$ is the $\mathbf Z_r$-corank of $S_D$ and $C_D$ has positive elementary lengths $e_1,\ldots,e_t$, then
$$
 C_L\simeq \bigoplus_{i=1}^t\mathbf Z/r^{e_i+1}
       \ \oplus\ (\mathbf Z/r)^{\,d-c-t},\qquad
 \log_r|C_L|-\log_r|C_D|=d-c.                                    \tag{2}
$$
The difference is an exact formula even for positive divisible corank of the original usual Tate–Shafarevich group. For the density-one original primes and any short auxiliary of [the cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), one has $D=\mathbf Q$ and $d=w$. Therefore
$$
 \operatorname{corank}_{\mathbf Z_r}\Sha(E/\mathbf Q)[r^\infty]
     =w-2-\dim_{\mathbf F_r} C_L[r].                              \tag{3}
$$
Here we used the known rank two of the fixed curve. Equivalently one may use the rank lower bound alone and seek $\dim C_L[r]\ge w-2$. The criterion involves a lower bound on a finite quotient which may have arbitrarily large exponent as $r$ varies.

## Injectivity and duality

Both over $\mathbf Q$ and over $K$ the relative norm kernel has rank zero. For the latter assertion, the conjugate quadratic twist is isogenous by the CM map $\sqrt{-3}$. The same argument and quadratic descent give finiteness of the kernel variety's Tate–Shafarevich group over $K$. Thus the relative point rank is zero and $E(D)\subset E(L)$ has finite index prime to $r$. Indeed if $rP$ is in the smaller group, all differences under the relevant Galois action in $F_m$ lie in $E(F_m)[r]=0$. The identical assertion holds over $F_m/F_{m-1}$. The same disappearance of torsion gives injection of $S_D$ into $S_L$ by inflation–restriction. The Kummer subgroups are identified, so $A_D\to A_L$ is injective too.

The two primary Selmer coranks agree by the isogeny $R_{m-1}\times B\to R_m$ and finiteness on $B$. Thus restriction induces an isomorphism on divisible parts, for an injective map on copies of $\mathbf Q_r/\mathbf Z_r$ of equal finite corank is onto. This proves injection also for $C$. The perfect Cassels–Tate pairings on the finite quotients $C$ identify corestriction with the dual of restriction, hence give surjectivity on $C$. On divisible parts surjectivity follows from corestriction after restriction being multiplication by $r$. This proves surjectivity on $A$ and $S$ as well.

## The trace acts exactly as the degree

Write $U=\operatorname{Sel}_{r^\infty}(E/F_m)$ and $g=s^h$. Over $K$ the kernel of
$$
        U\longrightarrow\operatorname{Sel}_{r^\infty}(E/F_{m-1})
$$
is killed by $r$. In fact the cohomology sequence on $r^\infty$-torsion of the connected norm kernel identifies it with $\operatorname{Sel}_{r^\infty}(B/K)$, by no rational $r$-torsion downstairs and the local norm surjectivity proved in the filtration theorem. The Kummer conditions pull back exactly because the local map from $H^1$ of the kernel variety to $H^1$ of the restriction of scalars is injective. The resulting group is $\Sha(B/K)[r^\infty]$, which is elementary by quadratic decomposition and the prime-to-$r$ CM isogeny of the twist to $B$.

Consequently $(g-1)U\subset U[r]$. On $U[r]$ the nilpotence index of $s-1$ is at most $d/2$. Indeed $U[r]=\operatorname{Sel}_r(E/F_m)$ by the vanishing of rational $r$-torsion. On the plus part the operator $\tau=\sqrt{-3}(s-s^{-1})$ has paired lengths totaling $d$ by the filtration theorem. The minus part is isomorphic via $\sqrt{-3}$ commuting with $\tau$, and $s-1$ differs from $\tau$ by an invertible commuting operator on the whole space. On $U[r]$ one has $g-1=(s-1)^h$. Since $h(r-2)\ge d/2$, it follows that $(g-1)^{r-1}U=0$. Expanding the trace gives
$$
  \sum_{i=0}^{r-1}g^i
      = r+\sum_{j=1}^{r-2}\binom r{j+1}(g-1)^j+(g-1)^{r-1}
      = r\qquad\text{on }U .
$$
Each intermediate coefficient is divisible by $r$. This equality descends to $S_L$ since the norm and diagonal are the indicated block maps after base change to $K$ and quadratic restriction is injective. It passes to both quotients. Together with surjectivity it proves (1).

Finally $S_L[r]$ has dimension $d$ by the filtration theorem and $S_L$ has corank $c$. Its finite quotient thus has $d-c$ positive elementary lengths. Multiplication by $r$ on that quotient gives exactly $C_D$ by (1), proving (2). In particular
$$
       \ker(A_L\to A_D)=A_L[r],\qquad
       \ker(S_L\to S_D)=S_L[r].
$$
The top finite quotient can grow even when the lower group is entirely divisible. Formula (3) requires controlling that growth independently of the unknown lower corank.
