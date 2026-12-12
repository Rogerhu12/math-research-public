# R2698 — The integral Selmer lift to two fixed semiabelian surfaces and the height of every simultaneously matching rational point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-integral-selmer-lift-to-two-fixed-semiabelian-surfaces-and-the-height-of-every-simultaneously-matching-rational-point.md)。以下保留全部证明正文。

# The integral Selmer lift to two fixed semiabelian surfaces and the height of every simultaneously matching rational point

Use the rank-two curve $E:y^2+y=x^3+x^2-2x$ of R2, with torsion-free point group $D=E(\mathbb Q)$. Fix a basis $P_1,P_2$ of $D$. For $j=1,2$ let $\mathcal G_j$ be the extension of the Néron model $\mathcal E$ by $\mathbb G_m$ defined by $P_j$ via the Poincaré biextension in the convention of R2694. These are fixed integral models of semiabelian surfaces. The discriminant is $389$ and the unique bad fiber has type $I_1$, so $\mathcal E$ has connected fibers, the Poincaré extension exists on the entire model and $\mathcal E(\mathbb Z_v)=E(\mathbb Q_v)$ at every finite place.

For any positive odd $m$ and either $j$ the projection induces a canonical isomorphism
$$
 {\rm Sel}^{\rm int}_m(\mathcal G_j/\mathbb Q)
             \ \xrightarrow{\ \sim\ }\ {\rm Sel}_m(E/\mathbb Q).      \tag{1}
$$
On the left use the Kummer images of $\mathcal G_j(\mathbb Z_v)$ at all finite places. The coefficient module on the generic fiber is $G_j[m]$. This supplies every original Selmer class with unique integral local and global Kummer **classes** on both fixed surfaces. A global rational point lifting the class is a stronger condition. At all odd prime powers (1) commutes with the coefficient projections, so in particular it lifts each element of the integral Tate–Selmer group $Z_p=\varprojlim_a{\rm Sel}_{p^a}(E/\mathbb Q)$.

Consider any collection $\mathcal B$ of sufficiently large nonanomalous primes $p$ for which the free quotient $Z_p/(D\otimes\mathbb Z_p)=T_p\Sha(E/\mathbb Q)$ has positive rank. Nonanomalous here includes the condition $E(\mathbb Q_p)[p]=0$. For each $p\in\mathcal B$ choose $x_p\in Z_p$ whose image in this quotient is primitive. Thus $P_1,P_2,x_p$ have independent residual Selmer classes. For every integer $M>1$ supported on $\mathcal B$ we will compare both readings of each $x_p$ at precision $p^{v_p(M)}$ with those of one and the same rational point at the same prime conductor $q$.

More explicitly, suppose $q\nmid 389M$, $q\equiv1\bmod M$, and $(N_q,M)=1$ for $N_q=\#E(\mathbb F_q)$. For $m=p^a\Vert M$, the local integral lift in (1) at $q$ gives
$$
 r_{q,m,j}(x_p)\in \mathbb F_q^\times/(\mathbb F_q^\times)^m.
 \tag{2}
$$
The map is reduction to $G_j(\mathbb F_q)/m$, followed by the inverse of the inclusion of the torus quotient, which is an isomorphism. Choose the index convention of R2694 to read (2) in $\mathbb Z/m$, and write $b_{q,m,j}(x_p)$ for this additive value. Its point specialization is the actual residue of the single globally integral Poincaré lift in R2694. Let $A_{q,m}$ have entries $b_{q,m,j}(P_i)$ in row $j$, column $i$. Call $q$ admissible at $M$ if the preceding congruence and silence conditions hold and $A_{q,p}$ is invertible for all $p\mid M$.

At an admissible $q$, the points $P\in D$ whose two torus readings agree with both readings of $x_p$ for every $p^a\Vert M$ constitute a single coset
$$
                 C_q(M)\in D/MD.                                  \tag{3}
$$
The condition and coset are unaffected by the choices of indices. Among admissible rational prime conductors the **exact conditional natural density** of $C_q(M)=c$ is $M^{-2}$ for each $c\in D/MD$. In particular, if $h_q(M)$ denotes the minimum Néron–Tate height of a matching rational point, then
$$
 {\rm Prob}\big(h_q(M)\le H\mid q\ {\rm admissible\ at}\ M\big)
  =\frac{\#\{c\in D/MD:\min_{P\in c}\hat h(P)\le H\}}{M^2}
  \ll_E\frac{1+H}{M^2}\qquad(H\ge0).                              \tag{4}
$$
There is also a uniform assertion with **all composite divisors of each $q-1$**. Fix $\epsilon>0$. Outside $o(\pi(X))$ prime conductors $q\le X$, every admissible $M\mid q-1$ supported on $\mathcal B$ with
$$
       \log_3 X\le M\le(\log X)^{1/50}
       \qquad\text{satisfies}\qquad h_q(M)>M^{2-\epsilon}.          \tag{5}
$$
Here $\log_3 X=\log\log\log X$; it may be replaced by any function tending to infinity. The upper bound $h_q(M)\ll_E M^2$ holds for every admissible $q,M$. No direction at a prime with $T_p\Sha=0$ is postulated. The assertions apply to an arbitrarily sparse given set of primes with a primitive extra direction and to any choices of these directions. The nonempty-modulus conclusion in the last section states a consequence of the negation of the original target.

## Integral Kummer lifting over the original base

Write $\mathcal G=\mathcal G_j$. For each finite $v$ the projection of integral points onto $E(\mathbb Q_v)$ is surjective since the fiber is a $\mathbb G_m$-torsor over the DVR $\mathbb Z_v$. The kernel is $\mathbb Z_v^\times$. The same argument over $\mathbb Z$ gives an integral lift of each rational elliptic point, unique up to sign. There is a canonical identification
$$
 G(\mathbb Q_v)/\mathcal G(\mathbb Z_v)
                 =\mathbb Q_v^\times/\mathbb Z_v^\times=\mathbb Z .
$$
Indeed one can subtract an integral lift of the elliptic projection and use the torus valuation. In particular the integral point group modulo $m$ embeds into $G(\mathbb Q_v)/m$.

On the generic fiber $0\to\mu_m\to G[m]\to E[m]\to0$ is exact. Every local usual Kummer class lifts to an integral Kummer class for $G$, by lifting an integral point. Thus the obstruction to globally lifting $x\in{\rm Sel}_m(E)$ in $H^2(\mathbb Q,\mu_m)\simeq{\rm Br}(\mathbb Q)[m]$ restricts to zero everywhere. At the real place the positive-degree groups vanish for odd $m$. Brauer local-global injectivity supplies a global cohomology lift $z$.

At each finite $v$, subtracting from $z_v$ an integral Kummer lift gives the image of an element of $H^1(\mathbb Q_v,\mu_m)=\mathbb Q_v^\times/\mathbb Q_v^{\times m}$. Its valuation modulo $m$ is independent of both choices. Here is the full kernel check. The image of a torus Kummer class is integral if and only if its valuation vanishes modulo $m$. If the image is the Kummer class of $U\in\mathcal G(\mathbb Z_v)$, the projection of $U$ must equal $mP$ for some $P\in E(\mathbb Q_v)$. Subtract $m$ times an integral lift of $P$ to obtain a torus unit with the same $G$-Kummer class. A torus element mapping to zero in $G(\mathbb Q_v)/m$ has valuation divisible by $m$, since the displayed component quotient is $\mathbb Z$. This proves necessity and the unit Kummer classes prove sufficiency.

Only finitely many of these valuation defects are nonzero. At good places away from $m$ the finite division modules are unramified and integral Kummer equals unramified cohomology for the smooth connected special fiber, by Lang's theorem and Hensel lifting. Choose integer representatives $a_\ell$ of the nonzero defects and subtract the global torus Kummer class of $\prod\ell^{a_\ell}$. This produces an everywhere integral global lift. Two such global lifts differ by a torus Kummer class with valuations divisible by $m$ at every finite place. Such a rational number is an $m$th power up to sign, and $-1$ is an odd $m$th power. This proves (1). The natural coefficient maps preserve integral local conditions and commute with projection to $E$, proving their compatibility by uniqueness.

This argument also works simultaneously in the fiber product $\mathcal G_1\times_{\mathcal E}\mathcal G_2$, using two toric coordinates and the same valuation correction coordinate by coordinate. It is closely related to the flat cohomology calculation in R1969 for the earlier CM marked $1$-motive. Here the original non-CM curve has multiplicative reduction and (1) is proved directly over $\mathbb Q$ for every odd $m$. The height law (4) and the simultaneous inequality (5) concern the readings of classes outside the rational point subgroup.

At a good $q\nmid m$, reduction identifies the integral subgroup modulo $m$ with $G_j(\mathbb F_q)/m$, since the kernel of reduction is pro-$q$. The exact sequence on $\mathbb F_q$-points follows from Hilbert 90. If $(m,N_q)=1$ then both $E(\mathbb F_q)[m]$ and $E(\mathbb F_q)/m$ vanish. This proves the isomorphism used in (2). Its inverse sends the class of $U$ to $N_q^{-1}[N_q]U$ in the torus quotient. In particular $b_{q,m,j}(P)=N_q^{-1}\operatorname{ind}_{q,m}([N_q]U(P,P_j)_q)$, with the integral lift and sign of R2694. The point matrix $A$ is symmetric there. On a general $x$, its integral lift has exactly the same local interpretation but need not be a global Kummer class of a point.

## The conditional counting measure

Fix $m=p^a$. Put $V=E[m]$. Choose compatible coordinate cocycles for the rows $P_1,P_2,x_p$ and record them together with the action on $V$. In addition record the toric coordinates of the integral cohomology lifts in (1) for the pairs $11,12,22$ among the points, and for $x_p$ with $P_1,P_2$. For such a lift whose top and base extension rows are $x,t$, its cocycle is $(k,x)$ in $G_t[m]$, with
$$
                 dk=-e(t\cup x).
$$
Here $e$ is the Weil evaluation in R2694. One may fix cochains representing each elliptic row once for all five pairs. Changing a projected cocycle by a coboundary lifts a change of its zero-cochain through $G_t[m]\to V$. The multiplication law for the three rows and the five scalar coordinates defines an actual Galois quotient $\Gamma_m$. The representation is unramified outside $389,p$, since at every other prime the torsion and integral Kummer classes are unramified. Its order is at most
$$
                 |\mathrm{GL}_2(\mathbb Z/m)|m^6m^5\le m^{15}.       \tag{6}
$$
For this fixed non-CM curve we take $p$ sufficiently large that the full $p$-adic image is $\mathrm{GL}_2(\mathbb Z_p)$.

On the kernel of the action on $V$, the three elliptic rows have joint image $V^3$. At the residual $p$-division field this follows from absolute irreducibility, independence of the three cohomology classes, and injectivity of restriction since the central scalar $-I$ kills $H^1(\mathrm{GL}_2(\mathbb F_p),E[p])$. In detail, a proper stable submodule of $E[p]^3$ is annihilated by a nonzero equivariant linear combination of the three projections. The same residual rows remain full after passage to the $m$-division field: a missing residual quotient would factor through the congruence kernel of $\mathrm{GL}_2(\mathbb Z/m)\to\mathrm{GL}_2(\mathbb F_p)$. Conjugation by the scalar lift of $-I$ acts trivially on that kernel and by minus one on every residual row. Finally an additive subgroup of $V^3$ surjecting modulo $p$ is the whole group.

Write $N$ for this division kernel in $\Gamma_m$. The commutators of elements with prescribed rows in $N$ independently fill all five toric coordinates. For diagonal $ii$, elements with rows supported in $i$ give the difference of the two Weil evaluations, hence twice a perfect Weil evaluation up to sign. For a pair $ij$ of different rows, take the two elements supported separately in $i$ and $j$; only the chosen pair changes, by one perfect evaluation up to sign. This works also for $x_p,P_j$, without recording a diagonal for $x_p$. All these central values range through $\mathbb Z/m$. Consequently $[N,N]$ is the full five-entry toric subgroup and $N^{\rm ab}=V^3$.

For a fixed $g\in\mathrm{SL}_2(\mathbb Z/m)$ with $1-g$ invertible, conjugate a representative above $g$ to kill its three rows by using the surjectivity of $N\to V^3$ and the automorphism $1-g$. A Frobenius representative normalized in this way has $x=t=0$ on that Frobenius, so the five $k(\operatorname{Fr}_q)$ are precisely the toric Kummer readings, under the chosen cyclotomic orientation. Indeed they are unramified and the inverse to torus inclusion at $q$ was proved above. This also gives the first-order tame Bockstein for the pairs $(x_p,P_j)$ if that description is desired: in (6)–(9) of R2694 replace the global Kummer of $U$ by the global lift in (1). At every finite place it is the Kummer of an integral local point, which is all the local argument there requires. In particular the same local sign gives $+b_{q,m,j}(x_p)$.

At each normalized fiber the three entries of the symmetric point matrix $A$ and the two entries of the column $v$ for $x_p$ are independently uniform in $\mathbb Z/m$. This follows because multiplication by the five toric kernel elements translates all five entries independently and fixes both $g$ and the normalized elliptic rows. Equivalently one may first fix the unnormalized rows and use a fixed conjugator for that row tuple. The assertion for the transpose point entry uses the actual biextension symmetry of R2694, so the five entries specify the entire point matrix and extra column. Conjugation over the cyclotomic field preserves the normalized entries (when the normalized row is unchanged the conjugator has zero rows, and determinant one acts trivially on toric coordinates). A change of orientation over a rational prime scales $A$ and $v$ by a common unit. Conditional on $A$ invertible, the vector $A^{-1}v$ is uniform in $(\mathbb Z/m)^2$. This vector is independent of orientation and parametrizes precisely the matching point coset. This proves the single-prime part by Chebotarev.

For several primes there is genuine independence, including at all the prescribed depths. Let $H_m$ be the kernel of the cyclotomic determinant in $\Gamma_m$. Its quotient by $N$ is $\mathrm{SL}_2(\mathbb Z/m)$, which is perfect for $p\ge5$. Indeed elementary unipotents generate over the local ring and are commutators with diagonal units whose square minus one is a unit. The scalar $-I$ acts by minus one on $N^{\rm ab}=V^3$. Thus $H_m$ has trivial abelianization. Its only possible nonabelian simple quotient is $\mathrm{PSL}_2(\mathbb F_p)$, since $N$ and the congruence kernel are $p$-groups and the center of the residual special linear group dies in any nonabelian simple quotient. The maximal abelian subextension of the field of $\Gamma_m$ is consequently $\mathbb Q(\mu_m)$.

After passing to $\mathbb Q(\mu_M)$, each field for $p^a\Vert M$ still has its full group $H_{p^a}$. The groups for different $p$ have no common simple quotient. Induction with the subdirect-product lemma, noting that a nonabelian simple quotient of a direct product factors through one factor, gives the entire product of all the $H_{p^a}$ over $\mathbb Q(\mu_M)$. Chebotarev and the Chinese remainder theorem now give the asserted probability $M^{-2}$. The unconditional density of admissibility is exactly
$$
  \frac{1}{\phi(M)}
    \prod_{p\mid M}\left(1-\frac{p}{p^2-1}\right)(1-p^{-1}).
$$
In the residual special linear group the trace-two locus has size $p^2$, giving the silence factor. The number of singular symmetric two-by-two matrices over $\mathbb F_p$ is $p^2$ out of $p^3$, giving the second factor. Lifting $g,A$ through higher powers does not affect either invertibility test.

More generally, choose a basis of the entire free quotient $Z_p/(D\otimes\mathbb Z_p)$ and record its lifts and its two readings on the same surfaces. On the admissible primes the induced map $Z_p/p^a\to D/p^aD$ is the identity on the point submodule and is **uniform among all such retractions**. In fact the additional columns are independently uniform by exactly the preceding commutator argument: use one extra row and one of the two original rows at a time. No mutual coordinates for two extra rows are required. This last assertion concerns fixed $p,a$; the uniform degree bound (6) used below records just one primitive extra direction.

## Height distribution and the uniform inequality

Let $H_E$ be the positive definite real Gram matrix of the canonical height on the chosen basis of $D$. For a coefficient vector $c$ modulo $M$,
$$
 \frac{1}{M^2}\min_{P\in c}\hat h(P)
   =\min_{z\in\mathbb Z^2}(c/M-z)^{\!t}H_E(c/M-z).                  \tag{7}
$$
The right side is a continuous function on the real torus $\mathbb R^2/\mathbb Z^2$. In particular it is bounded uniformly and its values on the uniform grid converge in distribution as $M\to\infty$ to its values under Haar measure. Level sets have measure zero since on any fundamental box they lie in finitely many ellipses, or points. Formula (7) describes the full limiting normalized height law. More directly, $\#\{P\in D:\hat h(P)\le H\}\ll_E 1+H$ by bounding the lattice points in an ellipse. This proves (4).

For (5) we may assume $0<\epsilon\le1$ by monotonicity. Let $L_M$ be the compositum of the finite fields just used for $p^a\Vert M$, including their cyclotomic subfields. It is Galois over $\mathbb Q$, has degree $h\le M^{15}$ by (6), and is unramified away from $389M$. The standard local different bound for a Galois number field gives
$$
 \log|\Delta_{L_M}|
 \le h\sum_{\ell\mid389M}(1+v_\ell(h))\log\ell
 \ll h\log(389Mh).
$$
The Frobenius subset for admissibility and $h_q(M)\le M^{2-\epsilon}$ is conjugacy invariant over $\mathbb Q$ by orientation independence. Its fraction is at most $O_E(M^{-\epsilon}/\phi(M))$ by (4).

Use the unconditional effective Chebotarev bound of Lagarias–Odlyzko, Theorem 1.3, as in R2690. The exceptional-zero contribution to an upper bound is at most one more copy of the main term. The remaining error for a union of classes is $O(hX\exp(-c\sqrt{\log X/h}))$. The required range $\log X\gg h(\log|\Delta_{L_M}|)^2$ holds uniformly for $M\le(\log X)^{1/50}$, since $45/50<1$. Summing the error over these $M$ is $o(\pi(X))$. For the main terms, with $W(X)\to\infty$, their proportion is
$$
 \ll_E\sum_{M\ge W(X)}\frac{M^{-\epsilon}}{\phi(M)}
                \ll_\epsilon\sum_{M\ge W(X)}M^{-1-\epsilon/2}
                =o(1).
$$
This proves (5) for every admissible prime power or composite divisor in the stated range simultaneously. The proof counts the failure event for an entire coset in one governing field; it incurs no field-degree cost for the number of candidate rational points.

In particular, suppose the original assertion fails for this fixed curve, so that $T_p\Sha$ is nonzero for all sufficiently large $p$. The equivalence with infinitude of $\Sha[p^\infty]$ here uses cofiniteness of its $\mathbb Z_p$-corank and the exact sequence for the usual Selmer group. Take $\mathcal B$ to be all sufficiently large nonanomalous ordinary $p$, of prime density one for this non-CM curve. By the fixed-rank divisor count in R2690, for all but $o(\pi(X))$ primes $q\le X$ there are $(1+o(1))\log_3 X$ distinct $p\mid q-1$ in $[\log_3 X,(\log X)^{1/50}]$ for which $q$ is admissible at $p$. The bound (5) then holds at each, and also for every product of their powers dividing $q-1$ in the indicated size range. The same two actual semiabelian surfaces realize the readings in all these comparisons. To contradict the lower bound, an independent construction would have to supply a matching rational point of sufficiently small canonical height on a sufficiently frequent set of these conductors. Local integral lifting in (1) supplies no such global point.

Primary references: J. S. Milne, [*Arithmetic Duality Theorems*](https://www.jmilne.org/math/Books/ADTnot.pdf), I and Appendix C, for Kummer theory and the Néron-model biextension; D. Harari and T. Szamuely, [*Arithmetic duality theorems for 1-motives*](https://arxiv.org/abs/math/0304480), for the general duality setting; J. C. Lagarias and A. M. Odlyzko, [*Effective versions of the Chebotarev density theorem*](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf), Theorem 1.3. M. Stoll, [*Finite descent obstructions and rational points on curves*](https://arxiv.org/abs/math/0606465), Theorem 3.10, treats actual local membership in a fixed finite subscheme at density-one sets of places. Here the comparison observes two toric quotients at silent primes, allows height bounds increasing with the full conductor divisor, and gives the exact coset law.
