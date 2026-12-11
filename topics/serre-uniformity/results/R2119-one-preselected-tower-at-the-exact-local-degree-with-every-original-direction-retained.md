# One preselected tower at the exact local degree with every original direction retained

Keep the notation $L_u,B_H,\Gamma_j,t_j$ of [the infinite auxiliary tower](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md). Fix $r=17$ or $19$, $A=X_0(r)$ and a sufficiently large $p$, and assume
$$
                           a_p(A)\ne\pm1.
$$
This is automatic at $r=17$. Indeed $X_0(17)$ has rational two-torsion. The cyclic degree-eight cover $X_1(17)\to X_0(17)$ gives an étale double cover by quotienting by its order-four subgroup. The widths at the cusps are unchanged and the possible nontrivial stabilizers away from them have order two, hence lie in that subgroup. The cover is geometrically connected, so pullback on Jacobians has a rational kernel of order two by duality for the resulting degree-two isogeny. This makes $a_p(A)$ even.

Use the local type $e,\delta$ of [the exact span](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md), omitting $\delta$ at $e=1$. We can preselect separately for each such type, or simultaneously for all types at the given $p$. Define
$$
 \begin{array}{ll}
 \text{one type:}&
 N_n=p^{2\sum_{i=0}^{e-1}(n-m_i)^+},\qquad
 m_0=0,\quad m_i=\lfloor i\delta\rfloor\quad(i>0),\\[2mm]
 \text{all types:}&
 N_n=p^{2n+2h(n-1)},\qquad
 h=\mathbf1_{p\equiv3\bmod4}+2\mathbf1_{p\equiv2\bmod3}.
 \end{array}                                                       \tag{1}
$$
Put $N_0=1$.

**Theorem.** There exist nested number fields $S_n$ of degree $N_n$ over $\mathbf Q$ selected before the original curve $E$ within the indicated range. Each has a unique place over $p$. They are linearly disjoint from the simultaneous original and fixed-target torsion and marking division fields described in §2. In particular for all $u,n,a\ge1$, putting
$$
                  W=S_n L_u(A[p^n],E[a]),
$$
one has
$$
 \mathrm{Cl}(W)/\langle[\mathfrak q]:\mathfrak q\mid
                           p\operatorname{den}j(E)\rangle
    \twoheadrightarrow\bigoplus_{j=1}^u
      A[p^{(n-t_j)^+}]\otimes_{\mathbf Z_p}\Gamma_j^\vee .           \tag{2}
$$
The quotients are compatible with norms as in the infinite auxiliary tower. Every high layer is retained in full, including the first layer guaranteed by [the explicit bound](R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime.md). The preselected fields generally need not be Galois. This construction controls their degrees and imposes no bound on the discriminants of their normal closures.

In particular **one field $S_1/\mathbf Q$ of degree $p^2$ suffices for all types**. For one type the degree in (1) is least possible to split the whole marking division extension at $p$ at that depth over $L_u(A[p^n])$ when $u$ is sufficiently high. The optimality refers to this specific extension.

## 1. A nested choice over the local ground field without adjoining torsion

Let $K_0=\mathbf Q_{p^2}$, $O=\mathcal O_{K_0}$. For one type put $b=e$, and for all types put $b$ equal to the least common multiple of $1$ and those $e=2,3$ allowed by $p\equiv-1$ modulo $4,3$, respectively. Put $F=K_0(p^{1/b})$. This is Galois over $\mathbf Q_p$. Set $M=A_1(F)$, the kernel of reduction. The residue order $(p+1)^2-a_p(A)^2$ is prime to $p$ by Hasse for large $p$. Thus each point is the sum of a prime-to-$p$ torsion point and a point in $M$, uniquely, by the prime-to-$p$ torsion lift. Logarithm identifies $M$ with $\mathfrak m_F$ since $b\le6<p-1$.

For one type let $N\subset M$ have logarithm $pO\oplus\bigoplus_{0<i<e}p^{i\delta}O$. For all types take the logarithm
$$
         pO\ \oplus\!\!\bigoplus_{\alpha\in I}p^{1+\alpha}O,\qquad
 I=\{1/2:2\mid b\}\ \cup\ \{1/3,2/3:3\mid b\}.
$$
Here a failed condition contributes the empty set, and compatible roots of $p$ are understood. In either case $N$ is stable under $G_{\mathbf Q_p}$. By the upper inclusion of the exact span theorem it contains the formal components of all $B_H$ at every level in the indicated range. Indeed $\delta>1$ and the nonzero fractional parts of $i\delta$ have denominator $e$.

Write $R=O$ for a supersingular target and $R=\mathbf Z_p$ for an ordinary one. Work in the formal group over the maximal ideal of $\overline{\mathbf Q}_p$, and write $C_n$ for its $p^n$-torsion. It is free of rank one over $R/p^n$. In the supersingular case we use the integral formal action with specified tangent embedding of [the supersingular computation, §1](R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md). Galois acts semilinearly for the natural action on $O$, since on conjugating the formal endomorphism its linear coefficient is conjugated, and the logarithm determines the endomorphism. In both cases an integral power series on a point in this formal group converges in a finite extension containing the coordinates and coefficients.

Choose compatible formal divisions of the elements of an $R$-basis of $M$ and extend $R$-linearly. This gives maps
$$
          \tau_n:M\to A_1(\overline{\mathbf Q}_p),\qquad
          [p]\tau_n=\tau_{n-1},\qquad \tau_0(x)=x .
$$
Existence follows from supersingularity or, in the ordinary case, from Weierstrass preparation for a formal $p$-division. For $\sigma\in G_{\mathbf Q_p}$ the conjugate map $x\mapsto\sigma\tau_n(\sigma^{-1}x)$ is again $R$-linear. Its difference from $\tau_n$ takes values in $C_n$ and kills $p^n M$. Thus the orbit of $\tau_n|_N$ lies in a translate of
$$
                         \operatorname{Hom}_R
                        (N/(N\cap p^n M), C_n).                    \tag{3}
$$
Its order is exactly $N_n$ by the displayed logarithm lattices, with each fractional summand counted once over $O$ or twice over $\mathbf Z_p$.

Every difference in (3) occurs already on the inertia subgroup over $F$ fixing all target $p$-power torsion. Indeed the full ambient statement of [the supersingular computation, §2](R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md) or [the ordinary computation, §1](R2119-exact-inertia-over-the-entire-torsion-tower-at-a-nonanomalous-ordinary-target.md) gives all of $\operatorname{Hom}_R(M,C_n)$ there. These arguments apply unchanged for $b=6$. In the supersingular case the residual scalar group has order at least $(p^2-1)/6>p-1$, so contains a scalar different from one and generates the quadratic field. In the ordinary case the mod-$p$ cyclotomic character remains nontrivial on inertia and the residue field is unchanged. Restriction from $M$ gives all of (3) by elementary divisors, since a basis multiple $p^m x$ has to map to an element of $p^m C_n$.

Let $D_n/\mathbf Q_p$ be the fixed field of the stabilizer of $\tau_n|_N$. The stabilizer is open by finite generation. These fields are nested by the compatibility under $[p]$ and have degrees $N_n$ by the orbit calculation. For every conjugate $D'_n$ and any original completion $F_e=K_0(p^{1/e})$ in the indicated range, **every $B_H$ has a $p^n$-division in $D'_n F_e$**. In fact its formal part $x\in N$ is fixed over $F_e$. The corresponding conjugate of $\tau_n$ on $x$ is then fixed over $D'_n F_e$, and the prime-to-$p$ torsion part is uniquely divisible in that torsion group. This proves the assertion without any choice of global coordinates on target torsion.

For a single type and sufficiently high $u$, the exact local span and the two inertia computations give local degree $N_n$ over $F_e(A[p^n])$ for all marking divisions at that layer. Any further global field that splits these divisions locally everywhere after compositum must therefore have degree at least $N_n$, even if the further field depends on $E$.

## 2. Prescribing the completions while retaining global independence

Let $\Omega/\mathbf Q$ be generated by the torsion fields of $E$ and $A$ and the $p$-power divisions at all levels of the primitive markings $B_H/p^{t_j}$. These markings are uniquely defined over their line fields and permuted by Galois by §3 of the infinite auxiliary tower. The extension is Galois and abelian over the compositum of the torsion fields. One can even take the compositum of these $\Omega$ for all permitted $E$.

For any closed subgroup of $\operatorname{Gal}(\Omega/\mathbf Q)$, no finite continuous quotient has an alternating composition factor $\mathfrak A_s$ with $s\ge16$. Indeed all finite data factor through an extension of a subgroup of a finite product of $\mathrm{GL}_2(\mathbf Z/\ell^k)$ by an abelian kernel. Filter by the consecutive projections, then reduce modulo $\ell$, whose kernel is solvable. It suffices to exclude such a factor in a subgroup of $\mathrm{GL}_2(\mathbf F_\ell)$. For $\ell=2$ this is immediate. For odd $\ell$, a Sylow two-subgroup has an abelian subgroup of index at most two generated by at most two elements. To see this, take it in the normalizer of the split torus if $\ell\equiv1\bmod4$, and of the nonsplit torus if $\ell\equiv3\bmod4$. The respective orders $2(\ell-1)^2$ and $2(\ell^2-1)$ have the full two-part of the order of $\mathrm{GL}_2$. Thus no subgroup can have an elementary abelian two-quotient of rank four, since its Sylow two-subgroup would map onto that quotient. But $\mathfrak A_s$ contains four independent commuting double transpositions with disjoint supports, whose inverse image under any putative subquotient map contradicts this observation.

Construct $S_0=\mathbf Q$ and proceed inductively. Given $S_{n-1}$ with its unique completion over $p$ identified with $D_{n-1}$, write $s=N_n/N_{n-1}\ge p^2$. Choose a monic degree-$s$ polynomial over $S_{n-1}$ approximating a minimal polynomial for $D_n/D_{n-1}$ sufficiently closely to define that same field locally. Concretely Hensel lifting gives a root in $D_n$ arbitrarily close to the chosen generator, and the first $s$ powers starting with the constant remain linearly independent by openness of a nonzero determinant. Simultaneously prescribe squarefree reductions at two other places of large residue cardinality with factor degrees $(s-1,1)$ and $(2,1,\ldots,1)$ by weak approximation. The global polynomial is irreducible by its local degree. The Frobenius cycles give a doubly transitive group containing a transposition, hence the full symmetric group. Let $S_n$ be its root field. It has the indicated unique completion.

This root field has no intermediate fields over $S_{n-1}$, and cannot lie in $S_{n-1}\Omega$ since that Galois extension would contain its normal closure, contradicting the alternating factor exclusion for the subgroup acting over $S_{n-1}$. It is therefore linearly disjoint from $S_{n-1}\Omega$ over $S_{n-1}$. Induction gives $[S_n\Omega:\Omega]=N_n$. The polynomial choices used only the local data and the symmetric group conditions. All possible embeddings at $p$ of the resulting fields have the property proved in §1.

## 3. The ordinary class quotient

Use the global argument of [the infinite auxiliary tower, §3](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md) with the auxiliary field there taken trivial and no auxiliary points. This step concerns translations before imposing local splitting. Over $L_u(A[p^n],E[a])$ the primitive translations are full. The field $S_n$ is adjoined **after** this calculation, preserving it by §2. In particular the arguments for a prime-to-$p$ extension and the special linear image are never applied to a base already enlarged by $S_n$.

Taking the actual $B_H$ at depth $n$ multiplies each primitive factor by $p^{t_j}$, giving exactly the group on the right of (2). All these divisions split at every place above $p$ by §1 and the presence of target torsion. Away from $p$ they are unramified and at true poles split by §4 of the infinite auxiliary tower. The component group calculation at $r$ is made over $L_j$ before base change. Ordinary reciprocity gives (2), and nestedness permits the same restriction and norm argument at all depths.

For comparison, a variant retaining **all primitive factors** of depth $n$ after deleting just the classes over $p$ is obtained by taking $N=M$ for one type. For all types use the logarithm $pO\oplus\bigoplus_{\alpha\in I}p^\alpha O$ instead. These lattices contain the formal components of all the primitive points because each is defined over an original completion. The same proof gives preselected degrees $p^{2en}$ or $p^{2(1+h)n}$ respectively. No claim that the smaller degrees in (1) split the primitive points of positive shift is necessary.
