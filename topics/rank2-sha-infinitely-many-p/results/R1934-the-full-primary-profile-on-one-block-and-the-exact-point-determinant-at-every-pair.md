# R1934 — The full primary profile on one block and the exact point determinant at every pair

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-primary-profile-on-one-block-and-the-exact-point-determinant-at-every-pair.md)。以下保留全部证明正文。

# The full primary profile on one block and the exact point determinant at every pair

Let $E:y^2=x^3+225$, $R:y^2=x^3-1800$, $p$ a sufficiently large rational prime inert in $K=\mathbf Q(\sqrt{-3})$. Set $B=\mathbf Z/p^h$, $h\ge1$. Use the rational groups $\mathcal S_h(S)$ of [the exact ideal theorem](../notes/2026-12-11-the-exact-usual-fitting-ideal-of-each-full-inert-mixed-coordinate.md), writing $\mathcal S_h=\mathcal S_h(\varnothing)$. For a set of distinct rational inert primes with $p^h\mid t+1$ at each letter, call the set admitted here if its size is positive even and its full diagonal reference moment $M_R(S)$ is a unit. Denote by $v_h$ the truncated valuation on $B$, with $v_h(0)=h$. Put
$$
       d=\dim_{\mathbf F_p}\mathcal S_1,\qquad
       a=\log_p|\Sha(E/\mathbf Q)[p^\infty]|\ \in\mathbf N\cup\{0,\infty\}.
$$
Both the arithmetic and analytic ranks of $E$ are two, as established for this curve in the topic.

**Every admitted pair.** For any such pair $S=\{q,r\}$, let $F_S$ be the two by two matrix of the reductions of a Mordell–Weil basis in $E(\mathbf F_t)/p^h$, $t\in S$, using any generators of these cyclic groups. One may use any fixed independent pair of points for $p$ outside its index. Then
$$
                  v_h(M_E(S))=\min\{h,a+2v_h(\det F_S)\}.          \tag{1}
$$
This includes dependent reductions and treats the order of the entire usual primary.

**Every number of letters.** Write $b_1(h)\le\cdots\le b_d(h)$ for the positive cyclic lengths of $\mathcal S_h$ over $B$. There exists a block $U$ of $d$ primes such that all its nonempty even subsets are admitted, and simultaneously for all even $2\le m\le d$,
$$
 \min_{\substack{S\subset U\\ |S|=m}}v_h(M_E(S))
   = \min_{\substack{S\ \mathrm{admitted}\\ |S|=m}}v_h(M_E(S))
   = \min\left\{h,\sum_{i=1}^{d-m} b_i(h)\right\}.               \tag{2}
$$
One nested chain realizes the minima within $U$. There are disjoint blocks at arbitrarily increasing depths with every nonempty even subset of their union reference-primitive at its common depth. In particular the smallest even size giving a unit is $d$. The smallest even size giving bounded minimum valuations as $h\to\infty$ is the full $p^\infty$-Selmer corank.

## 1. A rational transverse core

There is no rational $p$-torsion. The usual Kummer sequences and the structure of a cofinitely generated $p$-primary group give
$$
 \mathcal S_h\simeq B^\rho \oplus
          \bigoplus_{i=1}^{d-\rho}\mathbf Z/p^{\min(h,a_i)},\qquad
       \rho=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
Here the $a_i$ are the positive lengths of the finite quotient by the maximal divisible subgroup in ascending order. Indeed $\mathcal S_h$ is the $p^h$-torsion of the discrete usual Selmer group and the divisible Mordell–Weil subgroup splits. The finite lengths occur in equal pairs by Cassels–Tate duality on the quotient by the divisible subgroup. The [Dokchitser–Dokchitser parity theorem over $\mathbf Q$](https://arxiv.org/abs/math/0610290) gives even $\rho$, hence even $d$.

Use [the infinite sequence with prescribed rows](../notes/2026-12-11-one-infinite-sequence-with-every-even-reference-moment-primitive-and-arbitrary-selmer-rows.md), prescribing a basis of the dual of $\mathcal S_1$ over each consecutive block of $d$ primes, at any requested depths. Restriction from the rational unramified line to $K_t$ changes the invariant Frobenius evaluation by the unit two. Thus the rational finite evaluations on a block are an isomorphism at depth one. A block may avoid any given finite set.

At these primes the rational local group is the direct sum of the unramified and transverse free $B$-lines. Over $K_t$ the representation is trivial at the indicated depth and the transverse line comes from the full tame ray quotient. Conjugation preserves it. The two rational lines are isotropic and pair perfectly under the symmetric local Tate pairing from the Weil pairing. This follows as in §1 of the infinite sequence proof by taking invariants, with restriction scaling local invariants by two. These direct sums are compatible with coefficient inclusions. Equivalently the Frobenius eigenvalues at $t$ are $1,-1$ modulo $p^h$ and the tame quotient has order divisible by $p^h$.

At depth one, permitting arbitrary ramification on $U$ adds nothing. Global reciprocity against the original Selmer classes forces every singular coordinate to vanish by the basis property. Imposing transverse conditions now kills the group. Hence
$$
                          \mathcal S_h(U)=0                       \tag{3}
$$
at every allowed depth. For detail, its subgroup killed by $p$ comes from residual global cohomology by the absence of global invariants and the coefficient sequences. At the places of $U$ the two local lines have the stated compatibility. At all other places the pullback of the Kummer condition is the Kummer condition by mapping to $H^1(\mathbf Q_v,E)$. Thus this subgroup is zero and so is the entire group.

## 2. Coordinates and an alternating graph

Allow a second finite set $S$ disjoint from $U$ at the same depth, initially of arbitrary size. Relax the usual conditions at $U\cup S$, keeping the others unchanged, and denote this rational Selmer module by $L$. The projection
$$
                  L \longrightarrow B^U\oplus B^S,\qquad
                         x\longmapsto(f_U(x),s_S(x))
$$
is an isomorphism. Here $f,s$ are finite and singular coordinates in bases pairing to one. Its kernel is (3). Surjectivity follows from Poitou–Tate applied to the structure with transverse condition on $U$ and usual elsewhere. This structure is self-dual and its group is zero. In these coordinates the remaining projection $(s_U,f_S)$ is a matrix
$$
                     \begin{pmatrix}A&C\\-C^t&D\end{pmatrix}.      \tag{4}
$$
It is alternating because all other local conditions are isotropic and the global pairing sum vanishes for each two classes in $L$. The rational Weil pairing gives transpose here. The $U$ block $A$ is independent of $S$, since setting $s_S=0$ recovers the group relaxed only at $U$.

The original $\mathcal S_h$ identifies by $f_U$ with $\ker A$. The group $\mathcal S_h(S)$ is the kernel of (4), by imposing $s_U=f_S=0$. For a subset $J\subset U$ the group $\mathcal S_h(J)$ is instead the kernel of the principal submatrix $A_{U\setminus J}$, by setting $f_J=0$ and $s_{U\setminus J}=0$ in the model relaxed only at $U$. These assertions concern the groups themselves at finite depth.

## 3. The two point columns at an arbitrary pair

Given any pair $S$ choose $U$ away from it. In $B^U$ the two Kummer columns of the basis form a free direct summand $P$ of rank two. Indeed $f_U$ is injective on the original Selmer group, and an injection from $B^2$ into a free module over this finite chain ring splits by Smith form. Change the $U$ basis to start with these columns and transform the dual rows correspondingly. Since $P\subset\ker A$, the first two rows and columns of the transformed $A$ are zero. Call its complementary block $A_0$. We get
$$
              \ker A_0 \simeq \mathcal S_h/P
                             \simeq\Sha(E/\mathbf Q)[p^h] .
$$
The block of $-C^t$ under $P$ is precisely $F_S$ up to local bases, since these columns have $s_S=0$ and their finite components are their Kummer reductions. Indeed the unramified Kummer line identifies with $E(\mathbf F_t)/p^h$, cyclic of order $p^h$ by the two Frobenius eigenvalues. Expand the determinant of (4) along the first two rows and then the first two columns. Up to a unit the result is
$$
                             (\det F_S)^2\det A_0 .
$$
There are no other terms, even if $F_S$ is singular. A square matrix over $B$ has determinant valuation equal to the length of its kernel truncated at $h$. The length of $\Sha[p^h]$ truncated at $h$ is $\min(h,a)$ by the cyclic decomposition, also when there is a divisible summand. Apply the exact ideal theorem to (4) to prove (1).

The same argument before passing to the diagonal proves the determinant formula for the actual Robert coordinate $D_p(\kappa_{qr})$ for **every** pair, regardless of the reference. More generally one can take a basis for the full free divisible contribution $B^\rho$ in place of $P$ and any set of exactly $\rho$ letters. The corresponding determinant is the square of its $\rho$-row evaluation determinant times the determinant for the remaining finite quotient, up to a unit. The zero by zero determinant is one.

## 4. All lengths from a single block

At any $m$ places, the kernel of evaluation of $\mathcal S_h$ on their finite lines survives inside $\mathcal S_h(S)$. Its length is at least the sum of the $d-m$ smallest lengths. Indeed the image is a quotient of $\mathcal S_h$ and a submodule of $B^m$. At each $j\ge1$ the dimension of its $p^{j-1}/p^j$ layer is at most both $m$ and the number of $b_i(h)\ge j$. Summing gives the upper bound by the $m$ largest lengths for the image. This proves the universal lower bound in (2).

For the other direction work on $U$. The alternating matrix $A$ has Smith valuations exactly $b_1(h),\ldots,b_d(h)$, since its kernel is $\mathcal S_h$ and it has size $d$. Order its indices by choosing an off-diagonal entry of least valuation in the current matrix and moving its pair to the front of the remaining indices. If this entry is $x\ne0$, it divides every remaining entry over $B$. Add multiples of the pivot vectors to each subsequent vector to clear its two cross entries. This splits off an alternating plane with upper entry $x$. All entries left are still multiples of $x$. If the remaining matrix is zero take arbitrary pairs. This gives the Smith valuations in ascending equal pairs. Each splitting preserves every principal determinant containing that pivot pair and any specified subset of later indices, since the corresponding operations on that submatrix have determinant one. Thus the leading principal determinants in this order at every even size have the truncated sums of the corresponding initial lengths as valuations. Their complementary subsets are the required chain by §2 and the exact ideal theorem. This proves (2).

Finally the least unit size reads $d$ and the least bounded size reads $\rho$. For $m=\rho,\rho+2,\ldots,d$ the stabilized minima are the sums of the shortest $d-m$ finite lengths. Successive differences divided by two recover each pair of finite lengths. Removing two divisible copies for Mordell–Weil recovers the isomorphism type of the whole usual primary group. Existence of a nonzero original moment at some depth for infinitely many different study primes is still needed.
