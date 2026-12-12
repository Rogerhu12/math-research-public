# R2244 — A full bicyclic Heegner spectrum and the triangular growth of the actual point index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md)。以下保留全部证明正文。

# A full bicyclic Heegner spectrum and the triangular growth of the actual point index

Fix $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and a sufficiently large prime $p$ split in $F$ and in the CM field. Write $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$, $r_0=\delta+1$, $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, and $r=d-1$. Consider the acyclic split ring class extensions $D/F$ with $G=C_{p^B}\times C_{p^B}$ and actual conductor point $P_D$ traced to $D$, in the setting of the [actual Pfaffian theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). Put $R=\mathbf Z_p[G]$, $N=\sum_{g\in G}g$,
$$
                  J_D=\frac{\ker(N:E(D)^\wedge_p\to E(F)^\wedge_p)}
                                   {R P_D}.
$$
Call the spectrum full if $P_D$ is nonzero at every nontrivial geometric character of $G$, after extension of scalars to characteristic zero.

**Theorem.** For every $B\ge1$ there are fields with full spectrum. In such a field every nontrivial character has compact Selmer rank one, realized by points. The group $J_D$ is finite. For fixed $p$, as $B$ tends to infinity,
$$
        \boxed{\displaystyle
              \min_{D\ {\rm full}}\ell J_D=
                        B\left(\frac{(\delta+1)(\delta+2)}2-1\right)
                                          +O_p(1).}                 \tag{1}
$$
Here $\ell$ denotes length over $\mathbf Z_p$. The lower bound applies separately to every full field. The upper bound uses a pencil in which the values at all nontrivial characters, including those on the transition radii of the finite Smith pairs, are controlled. The construction also gives the nontrivial-character ranks and the following lower bound for every full field:
$$
              J_D^\vee\twoheadrightarrow
                  \mathfrak a_R/\mathfrak a_R^{r_0},                \tag{2}
$$
up to the convention for inversion, with $\mathfrak a_R$ the augmentation ideal. In our construction the kernel in (2) has bounded length independent of $B$. Compare the one-variable result of [the cyclic orbit index theorem](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md).

## The ideal that gives the point index

Take the alternating graph matrix at the wild origin, with signed Pfaffian column $f$ and the actual point parameter a unit times $f$. Write $\mathfrak f_R$ for the ideal of the entries of $f$. The positive constant block has pairs $p^{a_i}\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ for $1\le i\le h$, $1\le a_1\le\cdots\le a_h$, and a free block of size $\delta+2$. The negative row and column vanish at augmentation. Thus $r=r_0+2h$. Over the formal power series ring in two odd parameters $u,v$, the positive block is even and the last column odd. Taking all available constant pairs shows that every Pfaffian has order at least $r_0$ in these parameters. This uses the same elementary-divisor calculation as [the Smith filtration](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md). In particular $NP_D=0$ in completed points and $\mathfrak f_R\subset\mathfrak a_R^{r_0}$.

At any nontrivial character with a nonzero Pfaffian the alternating matrix has kernel dimension one, and the actual point spans this kernel. When the spectrum is full the trace-zero compact kernel consists entirely of completed points: rationally it is spanned by points and the quotient by points embeds in a torsion-free Tate module. The trace-zero compact kernel is saturated in $R^{d+1}$ since it is the simultaneous kernel of the matrix and the norm on a free integral module. Thus $J_D$ is precisely the torsion in the cokernel of $R\to R^{d+1}$ given by the parameter of $P_D$. The perfect product pairing on $R$ taking the identity coefficient identifies the transpose map with the row of those entries. Duality for torsion cokernels (or the Smith form over $\mathbf Z_p$) gives
$$
                   J_D^\vee\simeq(R/\mathfrak f_R)_{\rm tors}
                              =\mathfrak a_R/\mathfrak f_R.          \tag{3}
$$
The last equality follows from fullness off the trivial character and the torsion-free augmentation quotient. This proves (2).

## Choosing a pencil relative to the actual constant pairs

The [simultaneous quadratic prescription](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md) can be used **after** the constant block is put into elementary-divisor form. Here are the details of the order of the choices. First choose a large initial product of sufficiently deep prime coordinates with rows spanning the entire positive dual. Adjoin a common space of zero-row directions on which every scalar quadratic polarization has rank greater than $2\cdot3\binom d2+4$. The rank construction in that proof only uses the intrinsic forms at zero row. Choose the integral graph for this product, and put its constant block in the indicated form. The rank inequalities persist under this change of basis. For prescribing two independent first rows one may take the initial lifts in a chosen complement of the zero-row space. The Fourier argument for two inputs now prescribes any quadratic block in this graph, hence in particular its restriction to the kernel of the row. If only the intrinsic representatives are used, changing the block by terms that vanish on the row kernel has no effect on the positive Pfaffians, including after addition of any fixed alternating form. Project the product to the chosen pair at depth $B$, using the actual trace. Initial depth may be taken larger than $B$. The lift of the projected matrix is the substitution in the original formal lift by the two group variables, so the chosen constant pairs and the first two residual degrees persist. We may retain the inert-CM, mutually split conductors of [the actual tame orbit](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md).

Write $d=2l$, order the positive basis as
$$
                  L_1,\ldots,L_l,R_l,\ldots,R_1,
$$
using these letters also for the corresponding coordinate forms. Pair the constant block on $L_i,R_i$ for $1\le i\le h$ in that order, with no other constant entries. In the two residual variables prescribe
$$
 \begin{split}
     \lambda &= vL_l-uR_l,\\
     Q &=\sum_{i=1}^{l}(u^2+v^2)L_i\wedge R_i+
              \sum_{i=1}^{l-1}
                (v^2 L_i\wedge R_{i+1}+u^2L_{i+1}\wedge R_i).
 \end{split}                                                       \tag{4}
$$
Thus the cross block is tridiagonal. All free pairs have index greater than $h$. The same two variables work on every centered subspace obtained by deleting initial pairs.

## No common zero on the punctured open bidisk

Write $\mathcal R=\mathbf Z_p[[u,v]]$, $\mathfrak m=(u,v)$ and $\mathfrak f$ for the formal Pfaffian ideal. For any point of the open bidisk over $\mathbf C_p$ other than the origin put
$$
     t=2\min(v_p(u),v_p(v)),\qquad
     W(t)=r_0t/2+\sum_i\min(t,a_i)
$$
with $v_p(0)=+\infty$. Then
$$
                         \min_i v_p(f_i(u,v))=W(t).                  \tag{5}
$$
Here we use the formal lift, before unit multiplication. The lower bound is the matching bound: a nonconstant positive pair costs at least $t$, the last column costs $t/2$, and a constant pair saves at most $(t-a_i)_+$. The negative Pfaffian costs at least $W(t)+t/2$.

Let $j$ be the number of pairs with $a_i<t$. A term of weight exactly $W(t)$ must use all these $j$ pairs as constants. Delete them and reduce at weight $W(t)$, scaling $u,v$ by a common element of valuation $t/2$. Write $\bar u,\bar v$ for the reduced variables, at least one nonzero. The remaining block is (4) restricted to the indices $j+1,\ldots,l$, with possible **additional diagonal pairings** $L_i\wedge R_i$ for $a_i=t$. Indeed each such constant is divided by the common element of valuation $t$ used to normalize the quadratic block. Allow arbitrary diagonal pairings in this calculation.

In the positive Pfaffian omitting $L_{j+1}$ the final row must match $R_l$, since otherwise the two sides cannot balance. The remaining rectangular deletion is the minor of the tridiagonal cross block with rows $j+2,\ldots,l$ and columns $j+1,\ldots,l-1$. It is triangular with diagonal $\bar u^2$, $j+1\le i<l$. Together with the final row this gives a nonzero scalar times $\bar u^{2(l-j)-1}$, regardless of every diagonal entry. Omitting $R_{j+1}$ similarly gives a nonzero scalar times $\bar v^{2(l-j)-1}$. For a single remaining pair these are the two row entries alone. This proves (5) at all radii, including $t=a_i$. In particular all nontrivial finite characters have nonzero Pfaffian: the two odd parameters are $(\zeta-\zeta^{-1})/2$ for their respective $p$-power roots and vanish simultaneously only at the trivial character. This proves existence of full fields.

## Removing all but bounded integral error

Delete any initial $j$ pairs, $0\le j\le h$, and take the undeformed residual block (4) on the remaining coordinates. Each initial square minor of the resulting tridiagonal cross block, of size $n$, has determinant
$$
                       P_n=\sum_{a=0}^n u^{2a}v^{2(n-a)} .
$$
Indeed expansion along the last row gives $P_n=(u^2+v^2)P_{n-1}-u^2v^2P_{n-2}$, starting with $P_0=1$ and $P_1=u^2+v^2$. For the positive Pfaffian omitting $L_i$, $j<i\le l$, the initial principal factor of size $i-j-1$ is followed by the triangular minor on the remaining path and the row factor $-u$. This gives up to sign $P_{i-j-1}u^{2(l-i)+1}$. The other side gives $P_{i-j-1}v^{2(l-i)+1}$. The first list is triangular with unit leading entries in the monomials with even $v$-exponents in degree $2(l-j)-1$, and the second list is triangular in the monomials with even $u$-exponents. Together they form a basis in this odd degree, also when the degree is at least $p$. Thus **all** intermediate flag conditions in the Smith filtration theorem hold in this very pencil. At the depths specified there the actual full-spectrum orbit simultaneously supplies the representatives of every original positive class, including the finite factors.

We now show
$$
                   \ell(\mathfrak m^{r_0}/\mathfrak f)=O_p(1)       \tag{6}
$$
uniformly in the higher coefficients of all these lifts. The full residual basis gives $\mathfrak f\bmod p=\mathfrak m^r$ in the residual power series ring by Nakayama. Thus $\mathcal R/\mathfrak f$ is finite as a $\mathbf Z_p$-module. For example lift the finitely many residual monomials through successive $p$-powers using completeness. In its generic fiber the multiplication operators by $u,v$ have all eigenvalues of absolute value less than one, since a fixed power of each maps the integral module into $p$ times itself. A simultaneous eigencharacter would give a common zero of the formal Pfaffians, as the power series converge at those arguments. By (5) the generic fiber is supported only at the origin. There it has ideal $\mathfrak m^{r_0}$ after inverting $p$: the degree-$r_0$ terms consist of the free block just calculated times the product of all constant pairs, and span that degree in characteristic zero. Use Nakayama at the origin, or the nilpotence of its maximal ideal in the finite generic fiber. This proves finiteness in (6) for each lift.

For uniformity each lift satisfies $p^e\mathfrak m^{r_0}\subset\mathfrak f$ for some $e$. This holds on a coefficient-open neighborhood within the family. In fact errors in the Pfaffian entries that lie in $(p,u,v)p^e\mathfrak m^{r_0}$ do preserve the inclusion by Nakayama, but a condition on every high coefficient modulo $p^e$ would be unnecessary. Since $\mathfrak m^{r_0}/\mathfrak f$ has finite length, we have $(p,u,v)^M\mathfrak m^{r_0}\subset(p,u,v)\mathfrak f$ for some finite $M$. Requiring the new entries to agree modulo $(p,u,v)^{M+r_0}$ is an open condition and gives differences in $(p,u,v)\mathfrak f$, using that all entries already belong to $\mathfrak m^{r_0}$. Thus the new entries generate the same ideal by Nakayama. The family with fixed constant block, parity, and fixed residual first two blocks is compact in the coefficient topology. The finitely many possible residual choices satisfying the prescription can be treated separately. This proves (6). No limiting choice of the arithmetic conductor is required.

Under the group quotient $\mathcal R\to R$, the image of $\mathfrak m$ is exactly $\mathfrak a_R$. Formula (6) thus bounds the kernel of (2) for the constructed fields. The boundedness refers to the fixed prime and all depths, with no conjectural finiteness of the original group.

## The common quotient

For $r_0=1$ the common quotient is zero. Otherwise work in the fixed free $\mathbf Z_p$-module
$$
                   V=(x,y)/(x,y)^{r_0},
                 \qquad x=\sigma-1,\quad y=\tau-1
$$
of rank $r_0(r_0+1)/2-1$. The quotient by the two group relations and their multiples gives $\mathfrak a_R/\mathfrak a_R^{r_0}$. Let $c=\lfloor\log_p(r_0-1)\rfloor$. The coefficients of either relation in degrees through $r_0-1$ are divisible by $p^{B-c}$ when $B\ge c$. On the other hand, for each monomial in $V$ choose a variable dividing it and replace that factor by the relation in the chosen variable. These vectors form a triangular matrix with diagonal $p^B$. Thus the length of the common quotient lies between $(B-c)\operatorname{rank}V$ and $B\operatorname{rank}V$. When $r_0-1<p$ it is exactly the latter, with every Smith exponent $B$. The same calculation and (6) show that in the constructed fields precisely $\operatorname{rank}V$ exponents grow as $B+O_p(1)$, all others remaining bounded: a surjection with bounded kernel bounds each corresponding exponent from below and bounds the sum of all excesses.

This proves (1). In particular the minimum index valuation stays bounded exactly for a finite original usual primary. Positive corank forces slope at least five, by evenness. A strict upper bound below that slope at infinitely many different split primes would solve the original problem. The uniform error and the nonvanishing at all auxiliary characters above do not furnish that further upper bound.
