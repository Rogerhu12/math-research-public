# R2480 — One fixed rank-one point tests both original Gaussian curves at every study prime in a finite set with summable error

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md)。以下保留全部证明正文。

# One fixed rank-one point tests both original Gaussian curves at every study prime in a finite set with summable error

Let $G_n:y^2=x^3-n^2x$. The original curves $G_{137}$ and $G_{219}$ have rank two. For sufficiently large primes $p$ write $\delta_{n,p}=\operatorname{corank}_{\mathbf Z_p}\Sha(G_n/\mathbf Q)[p^\infty]$. These are nonnegative even integers: the two root numbers are $+1$ by the congruent-number root formula ($137,219$ are $1,3\bmod8$), and use the odd $p$-parity theorem over $\mathbf Q$ together with the known rank two. Equivalently use the established parity statement for this original pair. No finiteness assumption on the usual groups is made.

The single point $P=(-4,6)$ on $G_5$ will supply the comparison line for both curves. Over the fixed quadratic fields $D_1=\mathbf Q(\sqrt{685})$ and $D_2=\mathbf Q(\sqrt{1095})$ respectively, $G_5$ identifies with the corresponding original quadratic twist. Choose either of the two twist identifications in each case. The lines they define after reduction do not depend on the signs.

For each original curve use the image of its compact usual Selmer module in $\operatorname{Sel}_p(G_n/\mathbf Q)$, denoted $S_{n,p}$. Its quotient by rational point Kummer classes has dimension exactly $\delta_{n,p}$. Indeed the compact Kummer exact sequence has quotient $T_p\Sha$ and kernel the completed rational points. Reduction of integral global cohomology modulo $p$ is injective into residual cohomology by the coefficient sequence; a compact class divisible there by $p$ is divisible in the compact Selmer module because the quotient by the usual local compact Kummer condition has no $p$-torsion (it embeds in a local Weil–Châtelet Tate module). Thus residual reduction has kernel $p$ on compact Selmer and retains exactly these dimensions.

Fix any nonempty finite set $\mathcal P$ of sufficiently large study primes, excluding $2,3,5,73,137$. Condition good rational auxiliary primes $\ell$ on full splitting of $D_1,D_2$ and of all $G_5[p]$ for $p\in\mathcal P$, and on vanishing modulo $p$ of all rational point reductions of both original curves for every $p$. This is a positive-density phase defined independently of the $\delta_{n,p}$. At $\ell$, and for each $p\in\mathcal P$, mark a success if for **at least one** original curve its entire subspace of reductions of $S_{n,p}$ is contained in the line spanned by the actual reduction of $P$ on that curve. A zero specialization of $P$ gives the zero subspace. Different classes can use different multiples of the point. Because the original points vanish on this phase and $G_5$ has rank one, this is also the ordinary local realizability of each member by the full point group over its prescribed quadratic field at all sufficiently large $p$.

Write $d=\delta_{137,p}$ and $e=\delta_{219,p}$. The exact relative success probability is
$$
  u_p=(1-p^{-2})(p^{-d}+p^{-e}-p^{-d-e})
            +p^{-2}(p^{-2d}+p^{-2e}-p^{-2d-2e}).
$$
The success indicators for different $p$ have the product distribution. If at least one usual primary is finite, $u_p=1$. If neither is finite, $u_p\le 2p^{-2}$. Hence **one common rational auxiliary prime** in this phase classifies simultaneously which study primes in $\mathcal P$ satisfy the original two-curve alternative, correctly at every $p$, with relative probability at least
$$
                        \prod_{p\in\mathcal P}(1-2p^{-2})>0 .
$$
The lower bound tends uniformly to one when all study primes tend to infinity. If $C(\mathcal P)$ is the number of actual successes for the original finiteness question and $N_\ell(\mathcal P)$ the number of marked local successes, then
$$
            0\le \mathbf E N_\ell(\mathcal P)-C(\mathcal P)
                    \le2\sum_{p\in\mathcal P} p^{-2}.
$$
The expectation is a relative prime-density mean on the indicated finite phase. In particular its unboundedness along growing windows, even for arbitrarily sparse true successes, is equivalent to the original two-curve conclusion. The theorem gives no assertion that the mean is unbounded.

## The comparison point and its integral rank

The point $P$ is nontorsion: the tangent slope is $23/12$, and $x(2P)=1681/144$ is nonintegral, contradicting the torsion integrality of Nagell–Lutz on this integral short model. For completeness, standard two-isogeny descent on $G_5$ and its companion $G': y^2=x^3+100x$ gives $2^{\mathrm{rank}}=|\alpha(G_5)|\,|\alpha(G')|/4$, where the descent squareclass is the abscissa off the two-isogeny kernel. On $G_5$ only $\pm1,\pm5$ are possible and all occur from rational two-torsion. On $G'$ abscissae are nonnegative, and the possible classes are $1,2,5,10$. Class $2$ would yield $N^2=2u^4+50v^4$ for relatively prime integers $u,v$. Modulo $5$ this forces $5\mid u,N$, since $2$ is a nonsquare. Dividing by $25$ then forces $5\mid v$ by the same argument. Excluding this class bounds $|\alpha(G')|\le2$, since the image is a subgroup. Thus the rank is exactly one. The subgroup generated by $P$ has finite index modulo torsion and spans the entire point line for all sufficiently large $p$. Over $D_i$ the original point module at odd $p$ decomposes into the rational original points and these rational twisted points using the two integral projectors with denominator two.

## A common actual Chebotarev phase

Over $\mathbf Q(i)$ the sufficiently large division images of $G_5$ have all the independent Cartan scalar factors at the study primes by CM and connected inertia at their primes. Equivalently use that the full CM image has finite adelic index and is open over the CM field; deleting finitely many primes leaves their full product. Over $\mathbf Q$ conjugation gives absolute irreducibility of each residual two-dimensional $V_p=G_5[p]$: after splitting the Cartan the two distinct characters are exchanged. The fixed quadratic fields are linearly disjoint from the joint $G_5$-division field. Indeed $137$ ramifies in $D_1$ alone, and $73$ in $D_2$ alone, while $G_5$ is good at both and those primes were excluded from $\mathcal P$. No nontrivial quadratic product of the two can be in the division field. Hence its compositum with them has an independent factor $\Gamma=(\mathbf Z/2)^2$.

The three coefficient modules at $p$ are $V_p$, $V_p\otimes\chi_1$ and $V_p\otimes\chi_2$, with $\chi_i$ the defining characters of the two fields. Mark the Kummer class of $P$ in the first and $S_{n,p}$ in the other two. Restriction to the joint linear field is injective on these global classes: the independent scalar $-1$ at the given $p$, identity in $\Gamma$ and at the other primes, is central even under rational conjugation. The point and the original rational point bases are independent in their respective residual cohomologies for sufficiently large $p$.

The complete joint translation groups on this field are the full products of evaluation duals. Indeed different primes separate as additive groups, and within one prime the prime-to-$p$ projectors for $\Gamma$ separate the three indicated characters. Absolute irreducibility generates the full matrix algebra on the two-dimensional coefficient. The resulting submodule of evaluation maps is the whole dual, since it has zero annihilator by restriction injectivity; equivalently use the matrix units to separate the two identical dual-coordinate subspaces. This is the residual argument of [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md), here on a common division field and with the same point on the two comparison sides. Uniformity in the joint translation group is a Chebotarev statement over each finite phase. The order, span and containment conditions descend through rational conjugation.

After imposing zero reductions on the original point groups, the comparison vector $v$ is uniform in $\mathbf F_p^2$. The residual quotient dimensions $d,e$ give respectively $d$ and $e$ independent uniform two-dimensional vectors, independent across the two originals and of $v$. These are genuine unramified Kummer reductions in the full split residue group. If $v\ne0$, the probability that the first whole subspace lies in its line is $p^{-d}$, and the analogous probability for the second is $p^{-e}$, independently conditional on $v$. If $v=0$ replace the two factors by $p^{-2d}$ and $p^{-2e}$. Taking the union and averaging gives exactly $u_p$. When $d,e\ge2$ a union bound gives $u_p\le2p^{-2}$. The product distribution proves the simultaneous statements.

For just one original with coranks $d_p$, the relative probability on the same phase that its entire compact reductions at all $p\in\mathcal P$ are locally represented by the one fixed point line is
$$
        \prod_{p\in\mathcal P}p^{-d_p}(1-p^{-2}+p^{-d_p-2}).
$$
Thus minus its logarithm measures $\sum_{p\in\mathcal P}d_p\log p$ with absolute error at most $\log\zeta(2)$. Both formulas use the true ordinary coranks, allowing the finite part of each usual primary to be nonzero. They are results about finite Chebotarev tests; they do not provide a finite algorithm to recognize which residual Selmer points lift coherently through all levels.
