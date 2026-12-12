# R2429 — One integral point-pairing scalar for every quadratic coefficient of the true quaternionic sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md)。以下保留全部证明正文。

# One integral point-pairing scalar for every quadratic coefficient of the true quaternionic sums

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and two independent rational points $P,Q$ of fixed finite index in the free group. Take $r$ sufficiently large to avoid this index and the fixed exceptional primes of [the unsquared toric ideal](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md). Write $J=[\sqrt{-3}]$.

Let $a\ge1$, $n=r^a$, and take any finite nonempty regular support $T$ with $n\mid v-1$ for every $v\in T$. Use the product of angular quotients of order $n$, with chosen generators. Write $u_v$ for the dual additive characters, extended by zero on a fixed complex conjugation to twisted cocycles on $\mathbf Q$. Put $X_v=[1_v]-1$. In $(\mathbf Z/n)[X_v]/(X_v:v\in T)^3$ take the true unaveraged integer quaternionic element $A_T$, divided by $\prod_{v\in T}(a_v-2)$. Its terms of degrees zero and one vanish, by inversion symmetry and augmentation. Denote its quadratic term by $H_{a,T}$.

**Theorem.** There is one $\gamma_r\in\mathbf Z_r$ with
$$
  H_{a,T}=\gamma_r\left(\sum_{v\in T}D_{u_v,a}(P,Q)X_v\right)^2,
 \qquad v_r(\gamma_r)=
 \begin{cases}
 \log_r|\Sha(E/\mathbf Q)[r^\infty]| & \text{if finite},\\
 +\infty & \text{otherwise}.
 \end{cases}                                                       \tag{1}
$$
Here $D_{u,a}$ is an actual finite-coefficient lifting pairing on point classes described below. Neither the precision nor the support enters $\gamma_r$. In particular at one regular prime $q$, with $a=v_r(q-1)$, the same scalar gives
$$
     B_2(q)/(a_q-2)=\gamma_r D_{u_q,a}(P,Q)^2\bmod r^a               \tag{2}
$$
for the rational integer moment of the full cyclic ring class labels. Whenever $v_r(B_2(q))<a$ it is even. The formula also fixes the off-diagonal coefficients on disjoint prime supports.

## The finite point pairing without a chosen Selmer matrix

Put $V=E[n]$ and use the additive Weil pairing $e_n$. For Kummer representatives $x,z$ of the two points use the extension
$$
       g(v,w)=(gv,gw+u(g)Jgv).
$$
A local lift comes by taking a local Kummer preimage under norm from the permutation twist and projecting to the constant and first augmentation coordinates, multiplying the latter by $J$. Use a common product for several directions, evaluating the first component of the augmentation ideal against $u$. Such local lifts exist by local norm surjectivity: at a regular ramified prime the base points are $r$-divisible, at unramified places use connected reduction and formal traces, and the reflection at $3$ and infinity fixes a letter. The augmentation is the norm, so representatives can be adjusted by coboundaries to project to $x$ itself.

Given a global bottom cochain $y$ with $dy=-u\cup Jx$, and such local bottoms $y_w$, put
$$
            D_{u,a}(P,Q)=\sum_w\operatorname{inv}_w
                                  e_n((y-y_w)\cup z).            \tag{3}
$$
The global cochain exists because the local lifts make its obstruction locally trivial. The degree-two local-global kernel for $V$ is zero by Poitou–Tate: its dual degree-one kernel vanishes by restriction to the division field, Chebotarev and the central scalar $-1$ acting on $V$. This works for all $n$ here by CM open image. The invariant map uses the identification of the $n$-torsion of $\mathbf Q/\mathbf Z$ with $\mathbf Z/n$.

To check local choices at this precision the two-step module has the alternating pairing
$$
                 e_n(v,w')+e_n(w,v').
$$
For vectors of the full permutation module with entries $v_i,w_j$ its pullback is
$$
           \sum_{i,j}(u(i)-u(j))e_n(Jv_i,w_j),
$$
where $u(i)$ denotes evaluation on a permutation label. Over $K$ this is a sum of translates of product pairings with the CM endomorphism $J$. It thus vanishes on pairs of local Kummer classes after taking cup and invariant. The assertion descends to $\mathbf Q$ since two is a unit. In particular differences of two bottom lifts pair trivially with $z$ by using a projected local lift of $z$. This proves independence in (3), including under passage to a larger product by the intermediate norm. Global choices disappear by reciprocity. Global and local pairings of the two lifted cocycles, subtracted as in [the simultaneous local calculation](../notes/2026-12-12-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md), give alternation. Additivity in the direction follows by using simultaneous projected lifts and adding the global solutions. Reduction in $a$ is compatible by projecting to smaller cyclic groups and reducing the Kummer cocycles by multiplication. In this reduction the Weil and invariant conventions reduce (3) modulo the lower power. This construction uses even the unramified nontrivial local characters at $r$.

## The first block on compact classes over the full coefficient quotient

If the usual primary is infinite, the augmented alternating matrix has zero block of size at least four by parity, so the full quadratic term vanishes by the Pfaffian formula. Suppose it is finite of length $t$. Then the compact free kernel is the plane of the actual points. In an alternating presentation obtained by [integral alternation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md), put the constant part in block form, using $P,Q$ for the compact kernel basis in the chosen component. The linear Pfaffian term is the product of the nonzero constant upper entries times a single alternating entry on this plane. The first product has valuation $t/2$.

We justify the identification of that linear entry modulo $n$, including when the remaining constant Smith entries are nonunits. For the original presentation $M$ and chain maps of the alternation proof, differentiate the matrix on a compact kernel vector in the dual numbers over $O/n$. Pair the result by the constant duality map $F_2$ with the second compact kernel vector. This is the cup-defect pairing on the compact classes reduced modulo $n$: in the cone, a global two-step lift has zero global defect and the local bottom differences are exactly its singular terms. At $r$ projected Kummer lifts are finite lifts for this map by trace base change of the local row. At the added primes the local complexes are acyclic. Different choices change the result by a constant image, which pairs to zero with the other integral kernel vector. No kernel of a nonzero Smith entry modulo $n$ is being identified with a compact point.

The comparison with (3) works integrally. Split the two CM lines over unramified integers and write the eigenvalues of $J$ as $j,-j$. The two unscaled bottom defects for the two lines are exchanged with a minus sign under conjugation, owing to inversion of $u$. Pairing with the opposite test projections gives two opposite sums. Inserting $J$ gives $2j$ times one of those sums, whereas restriction of (3) to $K$ gives twice (3). All the factors are fixed units independent of the direction. Thus the $F_2$-paired derivative on the plane is alternating and is (3) up to a unit common to the directions. When replacing $F_2 M$ by $F_2 M-M^t F_2^t$ this derivative is replaced on the integral kernel by itself minus its transpose: derivatives of $F_2$ multiply the constant matrix on a kernel vector and disappear. Hence the entry in question is twice that same form up to the fixed basis unit. This argument applies before projection from an extra auxiliary, since the constant kernel and the paired derivative commute with that projection.

By the unsquared ideal the actual element is a group-ring unit times the product of this Pfaffian and its inverse-label image. The constant Pfaffian vanishes, and inversion negates its linear term. Thus for the entire support there is a scalar of truncated valuation $\min(t,a)$ multiplying the square in (1), initially over the unramified coefficient integers modulo $n$.

## Removing the dependence on the support and precision

Choose a regular prime of depth at least $a$ at which the pairing on $P,Q$ is a unit. This can be done by the [adapted-basis prescription](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md), using only the two point classes and completing them to a residual basis. Thus the scalar on any support containing this prime is in $\mathbf Z/n$, determined by its diagonal coefficient there. The coefficient is independent of the other primes: upon projection each removed prime contributes $a_v-[\mathfrak v]-[\mathfrak v]^{-1}$, which after the normalization has augmentation one. Since lower terms vanish, this preserves the degree-two term. The same projection preserves all entries on a smaller support. Taking unions first with the fixed prime and then with any other chosen prime proves that the scalar is unique and common to all supports. This works also in the zero case. For two depths take the calibrating prime at the larger depth, reducing generators compatibly. The binomial coefficients through degree two reduce correctly and (3) is compatible, so the scalars agree modulo the smaller power. Their inverse limit is the required $\gamma_r$, with valuation as stated. Evenness in (2) follows from Cassels–Tate duality in the finite case. None of these identities bounds the set of primes for which the scalar vanishes.
