# R1881 — All starting classes and all ideal summands with two observed residual directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-starting-classes-and-all-ideal-summands-with-two-observed-residual-directions.md)。以下保留全部证明正文。

# All starting classes and all ideal summands with two observed residual directions

We use [the ideal Hecke continuations](../notes/2026-12-11-one-digit-transport-at-the-second-prime-for-all-ideal-hecke-returns.md), with $k=\overline{\mathbf F}_p$ and $p,q,r$ successively sufficiently large as there. We now retain **all starting classes, all first edges and all right ideals**, including nonprincipal ideals and all terminal classes. In a fixed rational realization and fixed choices of representatives, we label a summand only by the images of **two fixed directions modulo $r$** at the endpoint. The two directions are common to the whole matrix. They are observation points, with no change in the original logarithms, transported fields or vector sums.

More precisely let $F_M=V_0(M,\cdot)$ be the actual first incoming field, let $\Lambda_M$ be the original final lattice sum and let $C_M(J)$ be (3) of the ideal calculation. For the ideal indices $\mathfrak d$ specified below we will define a projective transport $\tau_M(J)$ in $\mathrm{PGL}_2(\mathbf F_{r^2})$. For an ordered pair of distinct directions $S_1,S_2$ the column at $(\mathfrak d,Y_1,Y_2)$ is
$$
    \sum_{[M]}\ \sum_{\substack{\operatorname{nrd} J=\mathfrak d\\
                       \tau_M(J)S_i=Y_i,\ i=1,2}}
                               C_M(J).                              \tag{1}
$$
Thus adding all columns of a given ideal index gives **exactly**
$$
                         (q\eta(q))^{-1}P_{\mathfrak d}T_qG          \tag{2}
$$
at all coefficients, by (4) of the ideal calculation. Each summand in (1) has its prescribed mass and multiplicity. No data at $p$ are recorded.

**Theorem.** One can choose fixed realizations for the classes and one pair $S_1,S_2$ for which the columns (1) with
$$
                            \mathrm N\mathfrak d\le r^{31/8}         \tag{3}
$$
have rank $\gg_{\epsilon,p,q} r^{1/2-\epsilon}$ over $k$, for each fixed $\epsilon>0$. In fact the rank bound holds using just the prime rows (3) of [the equal-length calculation](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md) for any fixed $0<\delta<1/4$, with lower bound a positive constant times $r^{1/2-\delta}/\log r$. The pair may depend on the row range.

## 1. Common rational coordinates and the initial fields

Realize the genus representatives $M$ as lattices in one rational quadratic space $V$. They can be taken to agree at $p,q$ by rational approximation in the proper orthogonal group. Indeed local isometries may be made proper using an integral unit reflection, and the Cayley transform of skew-adjoint endomorphisms parametrizes a dense open set, permitting simultaneous rational approximation. At every sufficiently large $r$ the lattices also agree at $r$.

For fixed $p,q$, choose the rational realizations so that the finitely many rational normal lines from **different** starting classes in [the mixed incoming calculation](../notes/2026-12-11-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md), formula (5), are disjoint. This is possible successively by a proper rational rotation arbitrarily close to the identity at $p,q$, since taking a given line to any of a finite list of lines is a finite union of proper closed conditions. The same Cayley parametrization gives the required rotations. All the original data, including the old marking, are transported with the lattice. These choices are fixed before $r$ is taken large.

Write $G_p,G_r$ for the common residual spin images, and write
$$
     \mathcal V=
        \{H:X_r\longrightarrow(V_{\mathbf Z_p}/p)^\vee\otimes k:
                                              \sum_S H(S)=0\},
$$
where $V_{\mathbf Z_p}$ denotes the common lattice at $p$. Each $F_M$ belongs to $\mathcal V$, and **the $F_M$ are linearly independent in this same space**. In fact for a nonzero linear combination select a class with nonzero scalar and evaluate at a nonzero vector at $p$. By the mixed incoming calculation there is an active normal at that class on whose circle the coefficient takes two values each at $\gg_{p,q}r$ points. For large $r$ the circles from the entire finite list are distinct and pairwise nontangent by positive definiteness and the distinct rational lines. The separating-circle argument of that calculation therefore applies to the union of all the lists, contradicting vanishing.

By Section 2 of the equal-length calculation $\mathcal V$ is absolutely simple for $G_p\times G_r$. Its group algebra image over $k$ is the full matrix algebra. Since the $F_M$ are linearly independent, a single endomorphism can send them to any prescribed list of vectors. Thus the simultaneous translates
$$
               \big(F_M(g_r\,\cdot\,)\circ g_p\big)_{[M]},
                              \qquad (g_p,g_r)\in G_p\times G_r      \tag{4}
$$
span the full direct sum $\bigoplus_{[M]}\mathcal V$. This step allows the classes to stay combined throughout (1).

## 2. Fixed endpoint representatives for all the ideals

Let $K=\mathbf Q(\sqrt{21})$, $B=C^+(V)$, $\rho$ and $\mathcal O$ be as in the ideal calculation, using one common maximal order. Let $H$ be the rational spin group, the restriction of scalars of the norm-one group of $B$. For every $M$ let $U_M\subset H(\mathbf A_f)$ be the integral stabilizer of $M$ acting trivially on $M/60M$. It equals the norm-one order units at every good prime outside a fixed finite set. Its rational intersection acts trivially on $V$ by positivity and torsion-freeness of the congruence kernel at three.

Choose representatives $h_{M,i}$ for
$$
                H(\mathbf Q)\backslash H(\mathbf A_f)/U_M
$$
with $h_{M,0}=1$. This is a finite set by compactness of the anisotropic arithmetic quotient. Representatives can be taken to have component one outside a finite set. The terminal lattices $L_{M,i}$ have local completions $\rho(h_{M,i})M$. For a fixed $i$ the rational factor in a decomposition $x h_{M,i} u$ is unique up to sign. Indeed rational elements in $h_{M,i}U_M h_{M,i}^{-1}$ preserve $L_{M,i}$ and act trivially on its reduction modulo three, so their orthogonal image is trivial.

Take a common finite excluded set of primes containing $2,3,5,7$, all places needed for the original lattice and order conventions, and all exceptional components just used. After the choices in Section 1 this set may depend on $p,q$. It is fixed independently of $r$. We can include $q$ and keep $p$ separate as follows. At $p$ use the common even Clifford order of the unimodular lattice, which can be imposed on the chosen maximal order. The local integral spin stabilizer there is its norm-one unit group. Take the $h_{M,i}$ to have trivial $p$ component. This is possible by rational approximation in $H$ at $p$ before right multiplication by $U_M$. For instance on the norm-one quaternions the parametrization $y\mapsto (1-y)(1+y)^{-1}$ by trace-zero $y$ gives weak approximation on the dense chart and hence approximation in the group. Thus we use an old excluded set $D$ disjoint from $p,r$, with those two primes separately excluded from the index. Choose $L$ supported on $D$ with powers sufficiently large that $z\equiv1\bmod L\mathcal O$ acts under $\rho$ by integral lattice automorphisms at $D$, trivial modulo $60$, on every $M$.

Use the following family of indices. For each $z_0\in\mathcal O$ congruent to $1$ modulo $L\mathcal O$ and invertible at $p,r$, the ideal $(\operatorname{nrd} z_0)$ is allowed. For each such ideal $\mathfrak d$ choose just one such $z_0$, fixed for the whole index, and put $\alpha_0=\operatorname{nrd} z_0$. For each right ideal $J$ of this norm ideal, choose local left generators $z_v$ of reduced norm exactly $\alpha_0$, using $z_v=z_0$ at $v\in D$. This is possible elsewhere by the matrix models and surjectivity of determinant on integral units. For each starting $M$ decompose
$$
           (z_0^{-1}z_v)_v=x h_{M,i}u,\qquad
                       x\in H(\mathbf Q),\quad u\in U_M,
                 \qquad w=z_0 x .                                  \tag{5}
$$
The class $i$ and $w$ up to sign are independent of the choices of local generators since they differ on the right by elements of $U_M$. We have
$$
                  M(J)=\rho(w)L_{M,i},\qquad
                  \operatorname{nrd} w=\alpha_0 .
$$
Indeed this follows at each place from (5), also at $D$ by the choice of $L$. The $w$ all belong to a single fixed fractional lattice of $B$, uniformly in the ideals and the indices. At the good places the factors $h_{M,i},u$ are integral units and at the remaining places their inverses lie in fixed compact sets. At $r$ the element $w$ is an integral unit. Define $\tau_M(J)$ to be its projective image modulo $r$ in the Hermitian model, acting on $X_r$. This completes the marking of every individual summand in (1).

## 3. Short lifts of most projective transports

Set $T=r^{31/32}$. For all but a proportion $O_{p,q}(r^{-7/4})$ of $g_r\in G_r$, and every $g_p\in G_p$, there exists $z\in\mathcal O$ such that
$$
   z\equiv1\bmod L\mathcal O,\qquad z\equiv A_p\bmod p\mathcal O,
            \qquad [z\bmod r]=g_r,\qquad \|z\|\ll_{p,q} T,          \tag{6}
$$
where $A_p$ is a determinant-one lift of $g_p$ and $[\,\cdot\,]$ denotes the projective matrix. We fix a Euclidean norm on the eight-dimensional rational algebra at infinity.

Indeed take a lift $A_r$ of $g_r$ and the integral lattice
$$
             \mathcal L_g=
                \{z\in\mathcal O: z\bmod r\in\mathbf F_{r^2} A_r\}.
$$
If its last successive minimum is at most $T$, eight independent vectors of length $\le T$ suffice to approximate any real point within $4T$ by their integer span. Since $\mathcal L_g$ contains $r\mathcal O$, we can meet the first two congruences in it. Reduce this representative modulo $Lp\mathcal L_g$ using the approximation just noted. Its norm is $O_{p,q}(T)$ and it is nonzero by the first two congruences. Since $T=o(r)$ it cannot lie in $r\mathcal O$, giving (6).

Otherwise there is a nonzero linear functional in $\mathcal L_g^\vee$ of norm $O(1/T)$. For example take the determinant functional from seven vectors realizing the first seven minima, divided by the covolume. It is integral on the lattice and has the asserted bound by Minkowski's second theorem. Multiplication by $r$ gives a nonzero element of $\mathcal O^\vee$ of norm $O(r/T)$ vanishing modulo $r$ on the line $\mathbf F_{r^2} A_r$. There are $O_{p,q}((r/T)^8)=O_{p,q}(r^{1/4})$ possibilities, nonzero also after reduction since $r/T=o(r)$. Each residual functional on the matrix algebra has the form
$$
        X\longmapsto
           \operatorname{Tr}_{\mathbf F_{r^2}/\mathbf F_r}
                              \operatorname{tr}(D' X)
$$
with a nonzero matrix $D'$. Vanishing on the whole line forces $\operatorname{tr}(D'A_r)=0$. This projective plane contains $O(r^4)$ points out of $|G_r|\asymp r^6$. A union bound proves the exceptional proportion.

## 4. What a single short transport collects across all classes

Fix (6), let $\alpha=\operatorname{nrd} z$ and $\mathfrak d=(\alpha)$. Its absolute norm is $O_{p,q}(T^4)$ by definiteness. To ensure the exact bound (3), one may replace $T$ throughout Section 3 by $c_{p,q}r^{31/32}$ for a sufficiently small fixed constant. The exceptional proportion is unchanged in order.

As in Section 3 of the ideal calculation, $\alpha_0/\alpha=\varepsilon^{2j}$ with $\varepsilon=(5+\sqrt{21})/2$. Both norms are one modulo the ramified prime over seven, and $\varepsilon$ reduces to $-1$ there. For any $M,J$ of this index put $w'=\varepsilon^{-j}w$. This leaves the similitude and projective reduction unchanged since the central field norm is one. It preserves the fixed denominator bound, using an enlarged fractional order if necessary, and
$$
               \operatorname{nrd} w'=\alpha,\qquad
                                \|w'\|\ll_{p,q}T
$$
by definiteness at both real embeddings. If $\tau_M(J)=g_r$, then $w'$ and $z$ have the same projective reduction with the same nonzero determinant. They agree up to sign modulo $r$. The fixed denominator bound and $T=o(r)$ force $w'=\pm z$.

We next identify the ideals giving this equality. Put $z_*=\varepsilon^j z$. For the ideal $z\mathcal O$ one may use $z_v=z_*$ outside $D$ and $z_v=z_0$ on $D$. The rational element $z_0^{-1} z_*$ is in $H(\mathbf Q)$ and at all places in $D$ lies in $U_M$ since both $z_0,z$ act integrally there with the prescribed congruence and $\rho(\varepsilon^j)=1$. Thus (5) has $i=0$ and $w=\pm z_*$ for every $M$. Conversely if $w=\pm z_*$, (5) shows that $h_{M,i}$ belongs to $U_M$ at every place of $D$, since there $z_v=z_0$. Elsewhere $h_{M,i}=1$. Therefore $i=0$, and $z_v$ generates $z\mathcal O_v$ everywhere outside $D$ by (5). At $D$ both ideals are the unit ideal. Hence $J=z\mathcal O$.

Consequently grouping over the entire genus and all right ideals at this index with exact residual transport $g_r$ yields precisely
$$
                     \sum_{[M]}\Lambda_M
                             \big(F_M(g_r\,\cdot\,)\circ g_p\big).   \tag{7}
$$
This follows by replacing the vector by $\rho(z)b$ in each of the original sums, since the marking is preserved and $z$ acts by $g_p$ modulo $p$. At $r$ the chosen lift in (6) may differ by a scalar from the determinant-one lift, with identical action on directions. The use of exact residual transports so far is only to establish which summands will be grouped in (1).

## 5. Two observations and the rank of the actual columns

For each of the available pairs $g_p,g_r$ nominate one index from (6). The total number of summands at any such index is
$$
          O_{\epsilon,p,q}((\mathrm N\mathfrak d)^{1+\epsilon}),
$$
because locally the right ideals are rank-two sublattices and the count at a prime power of exponent $e$ and residue cardinality $m$ is $1+m+\cdots+m^e$. Use the divisor bound and the fixed number of classes. In particular the count is $O_{p,q}(r^{125/32})$ using (3) and $\epsilon=1/124$.

For a uniform pair of distinct directions the probability that a different projective transport agrees on both with $g_r$ is at most $2/((r^2+1)r^2)$ by the fixed-point bound for a nonidentity projective map. Thus the probability of any interference with (7) is $O_{p,q}(r^{-3/32})$. Take twenty-four independent pairs. By averaging one can fix a list for which the fraction of elements of $G_p\times G_r$ missed in every test, including the original exceptions in Section 3, is $O_{p,q}(r^{-7/4})$. For every other element at least one actual column (1) is (7), without any restriction of the summands to the designated ideal $z\mathcal O$.

The full orbit (4) spans a space of dimension $4r^2$ times the number of classes. A uniform common group translate of a basis from that orbit loses in expectation $O_{p,q}(r^{1/4})$ members to the discarded elements. This is ordinary counting and does not divide by a group order in $k$. Applying $\sum_M\Lambda_M$ therefore loses at most this much rank relative to its full image on the direct sum. That full image already has rank $\gg_\delta r^{1/2-\delta}/\log r$ on the indicated rows by the equal-length calculation at just one class. For $\delta<1/4$ the loss is lower order. The combined rank of the twenty-four column families is bounded by the sum of their ranks, so one fixed pair gives at least a twenty-fourth of the combined lower bound. This proves the theorem.

The proof keeps all starting and endpoint classes combined. What remains distinguished in (1) is the pair of residual images. Summing also over that pair gives (2), for which nonvanishing has yet to be shown.
