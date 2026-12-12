# R2617 — The exact minimum at all real norm depths and its slope for the original divisible primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-minimum-at-all-real-norm-depths-and-its-slope-for-the-original-divisible-primary.md)。以下保留全部证明正文。

# The exact minimum at all real norm depths and its slope for the original divisible primary

Let $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $P=(-6,3)$ on $A$, $Q=(-9,36)$ on $B$, and $p$ be sufficiently large of either type. Write
$$
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(A/\mathbf Q)=2u,
 \qquad \Sha(A/\mathbf Q)[p^\infty]/\mathrm{div}
      \simeq\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\qquad
                       1\le a_1\le\cdots\le a_h .
$$
Here $u\ge1$ by the two independent points, and the parity and paired lengths are as in [the single trace law](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md). Put $s_i=\sum_{j=1}^i a_j$, $s_0=0$, and $k=u+h$.

At depth $m\ge1$ use primes $q\equiv-1\bmod120p^m$ detecting both $P$ and $Q$ modulo $p$ in their respective residue groups. Use the actual $C$-source trace $T_m$ on $A$ and the real full norm kernel $V_m$ of [the integral index formula](../notes/2026-12-12-the-entire-real-norm-kernel-at-prime-power-depth-and-the-index-of-one-original-inert-orbit.md). Put $i_m(q)=+\infty$ if any nontrivial character projection of $T_m$ vanishes. Otherwise take the length of its orbit index on one CM component, equivalently
$$
                    i_m(q)=\tfrac12\log_p|\Sha(V_m/\mathbf Q)[p^\infty]|.
$$

**Theorem.** With $\Lambda=O[[X]]$ over one unramified CM coefficient ring and $\mathcal N_m=((1+X)^{p^m}-1)/X$, the exact minimum is
$$
  I_m=\min_q i_m(q)=m(u-1)+
       \operatorname{length}_O
       \Lambda/(\mathcal N_m,\,p^{s_j}X^{h-j}:0\le j\le h).          \tag{1}
$$
For **every** finite depth window $1\le m\le M_*$ a positive-density set of the same primes $q$ attains all these minima simultaneously. For $h<p$ one has
$$
                    I_m=m(u-1)+\sum_{j=1}^h\min(m,s_j).
$$
For any $h$ the exact eventual formula is
$$
                    I_m=m(u-1)+\sum_{j=1}^h s_j.                  \tag{2}
$$
For $h>0$ it suffices that $m\ge s_h+\lfloor\log_p h\rfloor$. In particular the eventual slope of these indices of actual orbits is half the **divisible** corank of the original primary. The finite part contributes a bounded term even if it needs many generators.

## Constant and linear data in common coordinates

We give the compatibility argument for prescribing the two data together. Work first at a depth $b\ge M_*$ larger than every $a_i$. All matrices of compact transverse complexes below are in degrees one and two. Use [integral alternation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) and [the transverse graph](../notes/2026-12-12-the-joint-distribution-on-every-inert-brandt-subproduct-with-independent-borders-at-both-types.md). Set $D=O/p^b$.

At $X=0$ the single-prime complex over $O[[X]]/(\mathcal N_b)$ specializes over $D$ to the rational transverse complex at $q$ after CM projection. Indeed the local subcomplex in [integral division](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) retains degree zero and selects inertia with zero Frobenius coordinate. The rational identification over $D$ follows by induction from the CM line. Its residual pairing on classes against obstructions is the rational Tate pairing up to a common unit. To see this, in the induced representation the two lines over the CM field pair across the two cosets, with the sign on interchanging cosets prescribed by the Tate twist. This is the determinant pairing, up to the choice of the scalar generator. Local traces agree by restriction and corestriction, allowing a factor two. The finite and transverse lines are transported to the corresponding annihilators.

Fix a set $U$ of $2k$ inert pivot places with $p^b\mid v+1$ for $v\in U$ whose residual finite rows form a basis on $S=\operatorname{Sel}_p(A/\mathbf Q)$. Use finite values at $U$ and the singular value at $q$ as free coordinates in the relaxed group. By the graph construction the complementary coordinates are
$$
            \begin{pmatrix} A_0&z\\-z^t&0\end{pmatrix}.           \tag{3}
$$
Here $A_0$ is fixed independently of $q$. This is a presentation of the specialized **complex**. Indeed the relaxed complex retaining the degree-one freedom has cohomology only in degree one, freely given by the stated coordinates. This follows by comparison with the acyclic condition transverse at $U$ and finite at $q$, using at the relaxed places the truncation retaining degree zero and both degree-one lines. The degree-two local terms are excluded in both conditions. At these coefficients the local models have zero differential, so the difference is a free module in degree one. Imposing the desired conditions takes the fiber of the map to the complementary coordinates, giving (3). In this presentation the residual pairing with degree two is evaluation against the free coordinates, up to a common unit. In fact a local defect maps by the boundary to degree two and pairs with a class by local Tate pairing with its restriction, precisely the choice of dual bases in (3). These statements also follow by applying the local and global duality triangles to the two changes of condition.

Choose the first old basis vector to be the finite coordinates of $P$, primitive and killed by $A_0$. The first entry of $z$ is a unit by the detection assumption. Subtract multiples of the first vector from all other old vectors to kill their $z$-entries. Splitting off the first vector and the last coordinate leaves the fixed restriction $A_*$ of $A_0$ to the original complement of $P$. Residually these vectors are the lifts from $S/\langle P\rangle$ to $\ker L_q$ along $P$, where $L_q$ is the finite row. In fixed bases $A_*$ is the direct sum of $p^{a_i}J$ in the indicated order and $2u-1$ zero coordinates, with $J$ the standard alternating plane. Indeed the old kernel gives the full usual finite Selmer group and the removed primitive vector splits off one free factor.

Here are details about lifting these bases to the alternating matrix $M$ at depth $b$. Identify its degree-one basis at augmentation with the graph basis after cancellation. A derived isomorphism of the minimal free complexes over $D$ is represented by a chain isomorphism, by reduction to the residue field and Nakayama. Lift the degree-one change to the full ring, using congruence on the alternating matrix. In these bases $M(0)=U_0 A_*$ with $U_0$ invertible and scalar modulo $p$. Indeed the row identification at residue level is dual to the column identification up to a scalar by the boundary pairing just checked and the alternating construction, which multiplies the paired obstruction by two. Divide the matrix by a unit to take $U_0\equiv1\bmod p$. One can now obtain $M(0)=A_*$ by a congruence identical modulo $p$. Explicitly $U_0 A_*=A_*U_0^t$, so $U_0^{-1/2}$ on the left and its transpose on the right work, using the binomial series in the nilpotent ideal. Lift this congruence as well.

The coefficient of $X$ modulo $p$ represents, in these same residual coordinates, the alternating obstruction of the single trace law up to a common unit. Indeed it is the paired connecting map modulo $(p,X^2)$ by integral alternation. The two-step local conditions and rational uniformizer comparison are those of the single trace law, unchanged at depth $b$ since the norm relation and the transverse Frobenius correction vanish modulo $(p,X^2)$. The paired map transports by the same residual Tate pairing. Consequently, fixing $L_q$ nonzero on $P$, one may prescribe that coefficient up to scale as **any** rational alternating form in the displayed basis, while still detecting $Q$. The old graph bases may all be chosen over $\mathbf Z/p^b$ before extending scalars. The commutator prescription of the single trace law gives positive density with the deep congruence on $q$.

## A sharp integral ideal

For a lower bound at any depth $m$ the same constant description holds even when $m\le a_h$. Use the graph directly at that depth. Its alternating normal form has the truncated lengths, and a zero pair can represent $p^{a_i}J$ whenever $a_i\ge m$. Lift $M$ to an alternating matrix over $\Lambda$ with constant term exactly the stated blocks and zeros. This is possible by adding multiples of $\mathcal N_m$, whose constant is $p^m$. Each submaximal Pfaffian belongs to
$$
             \mathfrak a=(p^{s_j}X^{k-1-j}:0\le j\le h).
$$
Indeed a matching using $j$ constant edges has their product divisible by $p^{s_j}$, and all other edges supply $X$. The integral index formula gives the lower bound of (1), since $X$ is regular in the norm quotient and the length modulo $X$ there is $m$.

For attainment at depth $b$ prescribe the linear coefficient modulo $p$ to consist just of unit edges
$$
                       (2i,2i+1),\qquad 1\le i\le k-1 .
$$
The constants are on $(2i-1,2i)$ for $1\le i\le h$. For each $0\le j\le h$ delete vertex $2j+1$. Modulo $(p,X)\mathfrak a$ the resulting Pfaffian is a unit times $p^{s_j}X^{k-1-j}$. In fact terms using any higher or $p$-divisible linear coefficient are in $(p,X)\mathfrak a$. The remaining matching on the path is forced from the left through the first $j$ constant edges and from the right through the remaining linear edges. Thus Nakayama gives equality of the Pfaffian ideal with $\mathfrak a$ already on the lift.

At every primitive order $p^l$, $1\le l\le b$, the matrix divided by $\zeta_{p^l}-1$ has residual rank $2k-2$ by this choice, so it has a rank-one kernel. The trace is nonzero there. To spell out the converse implicit in the integral index proof, choose a second inert probe detecting a primitive kernel generator and the exchanged derivative as in [the rank-one test](../notes/2026-12-12-the-exact-index-of-the-original-inert-trace-and-the-whole-primary-of-the-real-norm-kernel.md). The single border at arbitrarily high precision gives a determinant of finite valuation, the torsion length of this specialization. A zero projected trace would give zero at every precision by the divided point identity, since the exchanged array is a unit for these probes. This contradiction works also for $k\ge p$. All the smaller full norm quotients are specializations, with the same transverse condition since the local quotient $(-q-1)/X$ is unique by regularity of $X$. Their traces are compatible by corestriction. The Pfaffian ideal therefore gives equality simultaneously in (1).

Finally if $h<p$, modulo $X^h$ the relation $\mathcal N_m$ is $p^m$ times a unit, by the binomial coefficients. Counting the monomials gives the truncated sum. In general the coefficient of $X^{i-1}$ has valuation at least $m-v_p(i)$ for $1\le i\le h$ when nonzero. At the indicated threshold the relation adds no condition to the monomial ideal. This proves (2), also immediate when $h=0$. The construction varies the auxiliary prime with the window. It supplies no uniform bound on $I_m$ at infinitely many different study primes.
