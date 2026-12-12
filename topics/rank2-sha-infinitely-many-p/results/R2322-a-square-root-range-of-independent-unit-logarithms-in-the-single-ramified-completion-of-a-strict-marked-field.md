# R2322 — A square-root range of independent unit logarithms in the single ramified completion of a strict marked field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-square-root-range-of-independent-unit-logarithms-in-the-single-ramified-completion-of-a-strict-marked-field.md)。以下保留全部证明正文。

# A square-root range of independent unit logarithms in the single ramified completion of a strict marked field

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $p$ be a sufficiently large study prime splitting completely in $K(E[20])$. Choose $\mathfrak p\mid p$ with associated CM uniformizer $\pi$. Use the strict marked field of [R2314](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md):
$$
 F=K(E[\pi]),\qquad \operatorname{Gal}(M/F)=C=\langle\sigma\rangle,\qquad
 \operatorname{Gal}(M/K)=C\rtimes\Delta,\qquad J=M^\Delta .
$$
Here $C$ has order $p$, $\Delta\simeq\mathbf F_p^\times$ acts faithfully on $C$, and $M/F$ is everywhere unramified and split above both $p$-places. At $\mathfrak p$ the field $J$ has one degree-one completion and one ramified completion $J_w=F_v$ of degree $n=p-1$. Write $U_L$ for the units of a number field $L$. The Dirichlet rank of $U_J$ is $n$.

**Theorem.** For any multiplicatively independent units $u_1,\ldots,u_h$ of $J$, let $\rho_w$ be the dimension of the $\mathbf Q_p$-span of their local $p$-adic logarithms inside $J_w$. Let $\rho_p$ use all the completions of $J$ at the rational prime $p$. Then
$$
               \rho_w\ \ge\ \left\lceil {nh\over n+h}\right\rceil,
 \qquad        \rho_p\ \ge\ \left\lceil {2nh\over 2n+h}\right\rceil.       \tag{1}
$$
In particular every collection of $h$ independent units with $h(h-1)<p-1$ stays independent over $\mathbf Q_p$ in the one ramified completion. With all $p$-places the sufficient inequality is $h(h-1)<2(p-1)$. These assertions are uniform in the choice of the units and the strict mark. The full $U_J$ has one-sided logarithmic defect at most $\lfloor n/2\rfloor$ and two-sided Leopoldt defect at most $\lfloor n/3\rfloor$.

More generally, if an $a$-dimensional space of one-sided logarithmic relations is supported on a rational unit subspace of dimension $h$, then
$$
                 h\ \ge\ {a+\sqrt{a^2+4an}\over2}.                       \tag{2}
$$
Use $2n$ in place of $n$ for two-sided relations. Here support on a rational subspace $L\subset U_J\otimes\mathbf Q$ means inclusion in $L\otimes\mathbf Q_p$. This conclusion applies even when the coefficients of the relations themselves are arbitrary $p$-adic numbers.

The input beyond the affine unit structure is the $p$-adic matrix theorem of Waldschmidt and Masser. We use [Waldschmidt, *Transcendance et exponentielles en plusieurs variables*, Invent. Math. 63 (1981), 97–127](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PPN356556735_0063__0_0.pdf) for the matrix bounds and [Dasgupta, Theorem 5.1, including its proof](https://msp.org/ent/2023/2-1/ent-v2-n1-p05-p.pdf) for the explicit rectangular $p$-adic formulation. For all $p$-places and $h=n$ the $n/3$ bound also follows from [Maksoud, *On the rank of Leopoldt's and Gross's regulator maps*, Theorem 4.1](https://ems.press/journals/dm/articles/13447365): the nontrivial rational affine representation of dimension $n$ is distinct from its complex conjugate by the intersection argument below; its induction to $\mathbf Q$ is irreducible of dimension $2n$ and plus dimension $n$. The rational support bounds and the use of the single ramified completion below retain the actual rows for the marked field. The modulus-$p$ local unit pivots of [R2318](../notes/2026-12-12-low-translation-degrees-recover-the-residual-selmer-group-up-to-one-scalar-in-a-strict-marked-field.md) use true normable units and the vanishing of selected base class-group weights. Here (1) applies to every rational unit subgroup and every sufficiently large study prime; the lower bounds are on the ranks in characteristic zero.

## Independent conjugate units at the chosen prime

Work additively in $U_M\otimes\mathbf Q$. Write $N_C=\sum_{g\in C}g$. The kernel $B$ of $N_C$ has a $\mathbf Q(\zeta_p)$-vector-space structure by $\sigma\mapsto\zeta_p$, with semilinear $\Delta$-action through the entire cyclotomic Galois group. Every element of $U_J\otimes\mathbf Q$ is in $B^\Delta$, because on this space $N_C$ is the norm to $K$ and $U_K$ has rank zero. In fact $B^\Delta=U_J\otimes\mathbf Q$. Galois descent for vector spaces gives
$$
            B^\Delta\otimes_{\mathbf Q}\mathbf Q(\zeta_p)
                            \ \xrightarrow{\sim}\ B.
$$
It follows that the $h$ chosen units are independent over $\mathbf Q(\zeta_p)$ in $B$. The $n$ powers $\zeta_p^i$ for $1\le i\le p-1$ form a $\mathbf Q$-basis. Consequently all $nh$ elements $\sigma^iu_j$, with these $i$ and $1\le j\le h$, are independent over $\mathbf Q$ modulo torsion. This argument needs neither a normal integral unit basis nor a choice of generators for the capitulation kernel.

Choose a place over $\mathfrak p$ in $M$ having decomposition group $\Delta$ and the associated embedding $\iota:M\hookrightarrow\overline{\mathbf Q}_p$. For the ramified factor $J_w$ the $n$ embeddings into $\overline{\mathbf Q}_p$ are precisely $\iota\sigma^i|_J$ with $i\ne0$. The matrix
$$
                        A_{ij}=\log_p\iota(\sigma^iu_j)
                           \quad(1\le i\le n,\ 1\le j\le h)
$$
has $nh$ entries independent over $\mathbf Q$. Indeed a rational relation can be made integral. The resulting product of algebraic units has zero $p$-adic logarithm, hence is a root of unity. This contradicts independence in $U_M\otimes\mathbf Q$. The rank of $A$ over $\overline{\mathbf Q}_p$ is the local $\mathbf Q_p$-rank $\rho_w$: scalar extension of $J_w$ to $\overline{\mathbf Q}_p$ identifies it with the product indexed by its embeddings. One can equivalently use the complete algebraic closure $\mathbf C_p$ in the matrix theorem, as all the logarithms here are in finite extensions of $\mathbf Q_p$.

The matrix theorem says that rank below $nh/(n+h)$ gives rational changes of rows and columns producing a zero block of positive sizes. Even one zero entry after such changes is impossible. It would be a nonzero rational linear relation on the original entries: the array of coefficients is the outer product of a nonzero row and a nonzero column. This proves the first bound. Also, the logarithm at the degree-one completion over $\mathfrak p$ is the negative trace of the logarithm at $w$, since the norm of a global unit to $K$ has finite order. The rank at $w$ is already the complete one-sided rank.

## The second set of conjugates

Let $c$ be complex conjugation, acting on a number-field closure, and let $M^c=cM$. We first check $M\cap M^c\subseteq F$. Any nontrivial normal subgroup of $C\rtimes\Delta$ contains $C$: if its intersection with $C$ is trivial, it centralizes $C$, whose centralizer is $C$ by faithful action. Thus every proper Galois quotient of $\operatorname{Gal}(M/K)$ factors through $\Delta$. Moreover $M\ne M^c$, since otherwise its unique normal Sylow $p$-subgroup would have both $F$ and $F^c$ as fixed field. The former is totally ramified at $\mathfrak p$ and the latter unramified there. The intersection claim follows and, symmetrically, $M\cap M^c\subseteq F^c$.

In $U_{MM^c}\otimes\mathbf Q$, the subspaces generated by the two sets $\{\sigma^iu_j\}$ and $\{c\sigma^iu_j\}$ have zero intersection. A vector coming from both $U_M\otimes\mathbf Q$ and $U_{M^c}\otimes\mathbf Q$ comes from the units of their intersection: invariants under the two subgroups give invariants under the subgroup they generate, after rationalization. The common vector then belongs to $U_F\otimes\mathbf Q$, whereas the first set lies in $B$, which has zero intersection with the $C$-invariant space. Therefore the combined $2nh$ entries in the two logarithm matrices are independent over $\mathbf Q$. The conjugate rows $\iota c\sigma^i|_J$ belong to the embeddings above the other $K$-place at $p$. We use all places there and may omit one row since the norm to $K$ is torsion. Applying the same rectangular theorem gives the second bound in (1). The uniform injectivity thresholds follow on comparing each lower bound with $h-1$. Subtracting the first bound from $h$ gives $a\le h^2/(n+h)$ and proves (2), with the indicated second version.

## Consequences for genuine high-precision lifts in the fixed marked field

For $m\ge1$ let $V_m(J)$ consist of the classes in $J^\times/J^{\times p^m}$ with all valuations divisible by $p^m$. Let $V_{\mathfrak p,m}(J)$ require in addition local $p^m$th powers at the places above $\mathfrak p$. The ordinary $p$-class group of $J$ is finite. Under reduction the sequence
$$
 0\longrightarrow U_J/U_J^{p^m}\longrightarrow V_m(J)
      \longrightarrow\mathrm{Cl}(J)[p^m]\longrightarrow0
$$
has multiplication by $p$ on the class-group term. Thus the inverse limit under reduction consists entirely of completed units. One-sided local triviality identifies $\lim_m V_{\mathfrak p,m}(J)$ with the kernel of localization of $U_J\otimes\mathbf Z_p$. The local fields contain no $\mu_p$ in this setting, and their completed unit groups embed under logarithms after scalar extension.

In particular any nonzero compatible lift in this fixed $J$ of a first-translation class of R2318, including one beyond the original two rational point directions, must involve at least the number of independent ordinary units prescribed by (2) with $a=1$. For a fixed rational subgroup of smaller rank there are not even arbitrarily high, separately chosen local-power lifts of a specified nonzero residual unit in that subgroup. Otherwise compactness of its completed, saturated lattice gives a compatible nonzero element in the localization kernel. Equivalently its full-rank localized unit matrix has a finite largest Smith exponent. These bounds concern fixed-field, fixed-rational-subgroup lifts. A genuine compatible tower can also vary its field with $m$, as in [R2247](../notes/2026-12-12-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md).

There is a further integral restriction independent of logarithms. For $\alpha\in V_m(J)$ the norm $N_C\alpha$ is zero in $M^\times/M^{\times p^m}$ after restriction: its value is the base norm, a virtual $p^m$-unit in $K$, hence a power by class number one and $U_K=\mu_6$. The $\mathbf Z_p[C]$-submodule generated by $\alpha$ therefore factors through $\mathbf Z_p[\zeta_p]$, where $p$ is a unit times $(\sigma-1)^{p-1}$. Restriction to $M$ is injective by $[M:J]=p-1$. If $(\sigma-1)^{h+1}\alpha=0$, then
$$
                       p^{\lceil(h+1)/(p-1)\rceil}\alpha=0.               \tag{3}
$$
Every fixed-field lift of order $p^m$ consequently needs translation degree at least $(m-1)(p-1)$. In particular a degree-one class of order $p$ cannot retain degree one while its order increases inside this same field. Bound (1) does not assert that the localized unit matrices are saturated modulo $p$. Neither (1) nor (3) establishes the required finiteness at infinitely many different study primes.
