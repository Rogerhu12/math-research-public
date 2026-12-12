# R2420 — Both study-prime types and the forced single inert rational auxiliary in an optimal permanent CM test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-both-study-prime-types-and-the-forced-single-inert-rational-auxiliary-in-an-optimal-permanent-cm-test.md)。以下保留全部证明正文。

# Both study-prime types and the forced single inert rational auxiliary in an optimal permanent CM test

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and any nonempty finite set $P$ of sufficiently large rational study primes. Use the full ordinary or supersingular CM coefficient $R_{p,m}=O_p/p^m O_p$ at one prime above $p$ as in [R2416](../notes/2026-12-12-both-ordinary-and-supersingular-primes-in-one-quadratic-different-and-the-full-unramified-affine-field-tree-over-unramified-coefficients.md), with residue field $k_p=\mathbf F_p$ at split $p$ and $k_p=\mathbf F_{p^2}$ at inert $p$. At each $p$ test either the full strict group at depth $m_p$ or its subgroup of reductions of integral strict classes. Let $d_p$ be the dimension over $k_p$ of its subgroup killed by $p$. For the full strict group it is the dimension at depth one; for the integral reductions it is
$$
                    d_p=1+\operatorname{corank}_{\mathbf Z_p}
                                           \Sha(E/\mathbf Q)[p^\infty]. 
$$
These assertions follow from the finite dual $\operatorname{Hom}_{O_p}(C_p,R_{p,m})$ and the free quotient of $C_p$ in the [bare scalar calculation](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md). The residual subspace giving the socle is its coefficient inclusion by $p^{m_p-1}$. At an inert study prime both possible residual subspaces are stable under complex conjugation.

A set $\mathcal L$ of distinct good rational auxiliary primes, outside $P$ and the bad primes, tests the selected groups if localization at all its $K$-places is injective at every $p$. Put $d=\max_p d_p$. The fewest auxiliaries for injectivity alone is $\lceil d/2\rceil$. The least possible sum of the actual reduction-order valuations at each $p$ is $m_p d_p$, and those lower bounds are simultaneously attainable. The fewest auxiliaries achieving injectivity *and* all these sharp valuations is
$$
 \begin{cases}
   \lceil d/2\rceil+1,&d\text{ is even and some inert study prime has odd }d_p,\\
   \lceil d/2\rceil,&\text{otherwise}.
 \end{cases}                                                           \tag{1}
$$
In the first case an injective test at the smaller support necessarily pays at least $(d_p+1)m_p$ at every inert study prime with odd $d_p$. These extra costs are simultaneously sufficient at that support.

In particular, for the integral reductions the $d_p$ are all odd by parity. If $P$ contains an inert study prime, every test achieving both minima has **exactly one** rational auxiliary inert in $K$, with all the other auxiliaries split. One can use the same inert place for the last row at every study prime. A single inert rational auxiliary tests all integral reductions at the given depths if and only if all the $s_p=d_p-1$ vanish.

## Contributions of a rational place

Write $\psi$ for the chosen scalar and let $v$ be a good $K$-place away from $p$. On the socle an unramified Frobenius row can be nonzero only when $\psi(\operatorname{Fr}_v)=1\bmod p^{m_p}$, since it is multiplied by $p^{m_p-1}$ in $R_{p,m_p}/(\psi(\operatorname{Fr}_v)-1)$. Call such a place active. For split study primes and split auxiliaries the two $K$-places have independent scalar phases and residual rows by [R2392](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md). Each active place costs at least $m_p$ in $v_p(\#E(\mathbf F_\ell))$.

For inert study $p$ and split rational auxiliary $\ell$, the two values of $\psi$ are conjugate in $O_p$ under its unramified quadratic involution. Thus either both places are active or neither is. At an active pair, both valuations can be set to exactly $m_p$ and the point count has valuation $2m_p$, by the norm of $1-\psi(\operatorname{Fr}_v)$. On a basis of the residual test space fixed by complex conjugation the two rows are $u$ and $\bar u$, up to changes of scalar bases. Such a basis exists by descent for the semilinear involution of $k_p/\mathbf F_p$. In the same way choose a basis of the coefficient line in which conjugation is the residue-field involution. Write $u=u_0+\eta u_1$, with $u_0,u_1\in\mathbf F_p^{d_p}$ and $0\ne\bar\eta=-\eta$. The two rows span over $k_p$ the same space as $u_0,u_1$. Both rational rows can be specified by the choice of $u$.

For an inert rational auxiliary $\ell$, there is a single $K$-place and the square of rational Frobenius acts on the original Tate module by $-\ell$, since $a_\ell=0$. Its activity at every study type means $-\ell=1\bmod p^{m_p}$, and costs at least $m_p$ in $\#E(\mathbf F_\ell)=\ell+1$. At split study $p$ the two coefficient slots are exchanged by rational Frobenius; its square gives one arbitrary row in the chosen slot. At inert study $p$ write its residual linear part $a c$ with $c$ the semilinear involution. If active, $a\bar a=1\bmod p$. Its square gives a row of the form
$$
                             u+a\bar u .
$$
The map $x\mapsto x+a\bar x$ surjects onto the fixed $\mathbf F_p$-line of $x\mapsto a\bar x$, because it is twice the identity on that line. Thus an inert auxiliary supplies one arbitrary rational row after choosing a basis of that line. For the row formula choose cocycle representatives for the conjugation-fixed test basis over $\mathbf Q$ by restriction and corestriction, using $p$ odd. A coboundary normalizes their value at $c$ to zero. This justifies the square calculation with one common involution. At a split study prime the analogous calculation with a pair of conjugate coefficient slots is addition of a freely variable vector to a scalar multiple of the exchanged vector.

## Simultaneous realization of all allowed rows

Over $K$ take the joint linear division field through $m_p+1$ at each study type, using both orientations at split $p$. Its Galois group is the product of the corresponding full local unit groups: inertia at each connected place supplies its own factor and all other factors are unramified there. At inert $p$ there is one full unit factor of the unramified quadratic ring. Over this field the residual translation groups are unrestricted, with one $k_p$-dual row space for inert $p$ and two $\mathbf F_p$-dual row spaces for split $p$. Indeed restriction to the linear field is injective by the central $-1$ scalar. The annihilator of the evaluation image is consequently zero. In the inert case this image is a $k_p$-space by stability under all the residue units, so finite-field duality gives the entire dual. The split pair is separated by the scalar $(-1,1)$, and primary components at different study primes are independent. One can use only the residual subspaces under test throughout. The combined fields are stable under complex conjugation.

For split auxiliaries choose the active scalar to be $1+p^{m_p}\bmod p^{m_p+1}$ and inactive scalar to be $-1\bmod p$, with paired activity at inert study primes. For inert auxiliaries choose the square scalar $1+p^{m_p}$ or $-1\bmod p$ according to activity. More precisely choose the first value modulo $p^{m_p+1}$ for active positions; at inactive positions $-1\bmod p$ suffices. Both choices can be made using a lift of complex conjugation times an element of the full linear group. At split study $p$ the square scalar is the product of the two coordinates, and at inert study $p$ it is the unramified quadratic norm onto the rational units. Both maps are onto, including on higher principal units in the inert case: the residue norm is onto and the trace on each principal-unit quotient is onto. These prescriptions give exact valuation $m_p$ per active rational row.

In each chosen linear fiber the full residual translation group just proved supplies arbitrary rows through the formulas above. Chebotarev gives infinitely many distinct rational primes with each required type and rank data. At a split auxiliary one may choose an orientation, or equivalently use degree-one primes of $K$. At an inert auxiliary use the Frobenius coset of complex conjugation over $\mathbf Q$. Changing Frobenius representative rescales a split-study row, and changes the pair $u_0,u_1$ at an inert-study split auxiliary by an invertible rational two-by-two matrix (possibly including conjugation). At an inert auxiliary it identifies the one-dimensional fixed lines. All preserve the rational row spans and their ranks.

In particular suppose a prescribed schedule gives $h_p$ active rational rows counted with these capacities. Conditional on the indicated linear phases, the exact relative density of detecting tuples is
$$
                  \prod_{p\in P}\ \prod_{i=0}^{d_p-1}(1-p^{i-h_p})       \tag{2}
$$
if all $h_p\ge d_p$, and is zero otherwise. Use independently increasing norm boxes as in R2392; distinctness omits a density-zero diagonal. At inert study primes a uniformly distributed $k_p$-linear evaluation row at a split auxiliary gives two independent uniform $\mathbf F_p$ rows by its two coordinates. At an inert auxiliary the trace formula gives one uniform $\mathbf F_p$ row. Thus the full-rank factors of (2) use $p$ even at the supersingular study primes.

## The optimal number of places

If there are $A$ split and $B$ inert rational auxiliaries, at most $2A+B$ rows can be detected at each study prime. At a split study prime every number up to this bound is available. At an inert study prime a test paying its exact lower bound needs
$$
                 d_p=2x_p+y_p,\qquad 0\le x_p\le A,\quad 0\le y_p\le B .
$$
This follows from paired activation at split auxiliaries and the one row at inert auxiliaries. Conversely any such schedule can be realized using a basis of the rational rows, so the point-count lower bound really is $m_pd_p$. If $B=0$ all even numbers up to $2A$ are available at these minimum costs. If $B\ge1$, every integer up to $2A+B$ is available, since the intervals from $2x_p$ through $2x_p+B$ leave no gaps.

Taking all auxiliaries split gives support $\lceil d/2\rceil$ for injectivity, allowing one extra active row at inert $p$ with odd $d_p$. If all inert-study ranks are even, the same support gives exact costs. If some inert-study rank is odd, exact costs require $B\ge1$; with $t$ auxiliaries the capacity is then at most $2t-1$. One inert auxiliary and $t-1$ split ones suffice as soon as $2t-1\ge d$. This proves (1) and the extra-cost assertion. For the permanently liftable subgroups $d$ is odd. At $t=\lceil d/2\rceil$ there can be at most one inert auxiliary if rank $d$ is detected, proving the uniqueness of its decomposition type when an inert study prime is present. The rank formula for a single inert test follows as well. Forcing the required rank bound at infinitely many study primes remains open.
