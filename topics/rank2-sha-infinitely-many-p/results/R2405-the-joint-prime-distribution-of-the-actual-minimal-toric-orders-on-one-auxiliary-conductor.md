# R2405 — The joint prime distribution of the actual minimal toric orders on one auxiliary conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md)。以下保留全部证明正文。

# The joint prime distribution of the actual minimal toric orders on one auxiliary conductor

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Choose any finite set $\mathcal P$ of sufficiently large original primes in the density-one family of [the converse theorem](../notes/2026-12-12-a-converse-to-the-first-obstruction-test-and-simultaneous-central-nonvanishing-at-all-liftable-tame-orders.md). Write $S_r=\operatorname{Sel}_r(E/\mathbf Q)$ and $s_r=2k_r=\dim S_r$. Vary a **single rational prime** $t$ split in $K$, good for $E$, with
$$
       r^2\mid t-1,\qquad r\nmid\#E(\mathbf F_t)
                    \quad\text{for every }r\in\mathcal P.           \tag{1}
$$
For each $r$ take the actual unaveraged toric period for any order-$r$ angular character of conductor $t$, and let $w_r(t)$ be its valuation at $1-\zeta_r$, with value infinity at zero. A change of generator leaves this valuation unchanged. The same integral class sum at conductor $t$ is used in all these tests.

**Theorem.** Conditionally on (1), the events $w_r(t)=s_r$ are independent in natural prime density. The probability for each is
$$
             \alpha_r=\prod_{i=1}^{k_r}(1-r^{1-2i}).              \tag{2}
$$
The result persists after imposing any compatible conjugacy-invariant conditions on the Frobenius in a fixed finite extension Galois over $\mathbf Q$ and abelian over $K$, and also after requiring any fixed finite set of old primes of $K$ to split in all the corresponding degree-$r$ angular fields. Here compatibility means the joint conditions on the base fields have nonempty Frobenius set. In particular extra powers of the congruences in (1) are allowed. The underlying set (1) itself has positive density by CM open image and the scalar $-1$ with determinant one, taking only sufficiently large original primes.

In this result $w_r(t)\ge s_r$ always. Thus each $s_r$ is the unique median of the actual one-prime orders under the stated conditioning, since
$$
                  \alpha_r\ \ge\ 1-\frac{r}{r^2-1}.
$$
The result is a density in the auxiliary prime with the original set held fixed.

## Finite data determining the obstruction

Use the cocycles $x\in S_r$ with chosen linear representatives and the bilinear primitives $f_{x,y}$ in [the minimum-degree theorem](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md). They satisfy
$$
    df_{x,y}=b(x\cup y),\quad b(v,w)=e_r(Jv,w),\quad J=[\sqrt{-3}],
$$
where $e_r$ is the additive Weil pairing. Choose a finite set $\Sigma$ including all the ramification of these cochains, the bad primes, the study primes, and any requested old places. Work outside $\Sigma$. Let $B_0$ contain the prescribed abelian-over-$K$ fields, division fields $\mathbf Q(E[r])$, $K$ and all $\mu_{r^2}$. Take their compositum, Galois over $\mathbf Q$ and abelian over $K$. Enlarge to $B$ by the $r$th roots of generators of prime ideals of $K$ over $\Sigma$, including conjugates, for all $r$ in the set. These generators exist by class number one.

At a chosen Frobenius element $\gamma$ satisfying (1), the linear action on $V_r=E[r]$ has no fixed vector. We can choose a conjugate with all $x(\gamma)=0$, simultaneously for all $r$, by conjugating by an element fixing $B$. Indeed the joint evaluations on $G_B$ surject onto
$$
             \prod_{r\in\mathcal P}\operatorname{Hom}(S_r,V_r).    \tag{3}
$$
For one prime first restrict to the division field. The residual representation over $\mathbf Q$ is absolutely irreducible and a nonidentity central scalar kills inflation. A proper submodule of the direct sum of the simple copies of $V_r$ would give a linear dependence of the classes by Schur's lemma. Passing to $B_0$ leaves this image unchanged: the scalar $-1$ in the residual image lifts over $K$, acts trivially by conjugation on the abelian-over-$K$ quotient and by $-1$ on evaluations. The same disjointness applies to the $r$-primary part of $B/B_0$ since the scalar has determinant one, fixes the generators and acts trivially on $\mu_r$. Other prime parts are coprime. This proves each surjection and hence their joint surjectivity by coprimality. Conjugation by a kernel element changes the vector of evaluations by the invertible operator $1-\gamma$ on its prescribed values, as required.

For such a normalized element the literal local cocycles vanish at $t$. Fix a choice of place and a primitive root for each $r$, so that the residue power map on the chosen split coordinate defines the local angular logarithm. At all places of $\Sigma$ its associated global character has unramified restriction over $K$ determined by the Frobenius in $B$: the value on a prime ideal is the residue symbol of its generator divided by the conjugate generator. The unit ambiguity has order prime to $r$. Over $\mathbf Q$ any ambiguity on a reflection is a local coboundary. Therefore the local terms there in the first obstruction, up to coboundaries, depend only on this fixed data. To see this explicitly, compare two such characters with the same data at $\Sigma$. Their difference on a decomposition group there is $da_z$; the translation of affine labels changes a bottom lift by $-a_z Jx$. In the reciprocity expression the change at $z$ is the local coboundary $d(a_z\cup f_{x,y})$.

Indeed with local bottom cochains $y_z(x)$ lifting $x$, the summands for a character $u$ can be written
$$
            \operatorname{inv}_z
              \big(u\cup f_{x,y}-e_r(y_z(x)\cup y)\big),
$$
by subtracting the global cocycle as in the minimum-degree proof. At all other old unramified places they vanish. At the one varying prime $t$ the lift can be zero and the term is the unramified primitive value at $\gamma$ paired with the tame character. In the power-residue coordinates that pairing is evaluation up to a fixed sign: local reciprocity sends a unit to its residue action on an $r$th root of a uniformizer. In particular the scalar is nonzero and is fixed by the choice of orientation and roots. Thus the normalized obstruction matrix is a fixed offset plus a nonzero scalar times the alternating array $f_{x,y}(\gamma)$ in the chosen coordinates. The offset is alternating by [the simultaneous pairing calculation](../notes/2026-12-12-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md). The rank is independent of all the choices.

## Counting without imposing any extra splitting on the Frobenius

Take a common finite Galois quotient for $B$, the cochains and evaluations. In a fiber over an element of $\operatorname{Gal}(B/\mathbf Q)$ satisfying (1), partition further by the vector of evaluations $x(\gamma)$. Each part is carried bijectively by a fixed conjugation to the zero-evaluation part, preserving ranks. In the latter part one can translate the primitive arrays independently by arbitrary alternating matrices without changing any previously fixed data. For $h_1,h_2\in G_B$ the commutator contributes
$$
       -b(x(h_1),y(h_2))+b(x(h_2),y(h_1))
$$
to the $(x,y)$ entry, has zero evaluations, and acts trivially on $B$. By (3) and perfection of $b$, products give any matrix on one chosen prime and zero on all others. Left multiplication by each such product adds the prescribed entries by the cochain identity. This is a bijection of the normalized part. Hence the normalized arrays are uniform on the product of alternating spaces. In particular the ranks have the independent uniform-matrix laws in every fiber. This argument counts group elements rather than unweighted conjugacy classes. The rank conditions and the specified splitting conditions are conjugacy invariant, so Chebotarev gives exactly these prime proportions.

Finally the converse theorem identifies nonsingularity with $w_r(t)=s_r$. The nonsingular fraction of alternating matrices is (2). Summing the geometric series of the possible losses gives the stated bound. No uniform error in prime counting for varying $\mathcal P$ is used.
