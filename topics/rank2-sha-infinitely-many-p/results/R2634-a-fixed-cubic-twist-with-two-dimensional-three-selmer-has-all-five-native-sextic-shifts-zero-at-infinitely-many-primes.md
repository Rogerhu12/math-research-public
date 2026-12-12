# R2634 — A fixed cubic twist with two-dimensional three-Selmer has all five native sextic shifts zero at infinitely many primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-cubic-twist-with-two-dimensional-three-selmer-has-all-five-native-sextic-shifts-zero-at-infinitely-many-primes.md)。以下保留全部证明正文。

# A fixed cubic twist with two-dimensional three-Selmer has all five native sextic shifts zero at infinitely many primes

Write $C_n:x^3+y^3=n$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and $E=C_{65}$, which has rational rank two. There is a **fixed** positive integer $D$ coprime to $2\cdot3\cdot5\cdot13$ and a set of rational primes of positive upper natural density on which the following holds. Put $E_*=C_{65D}$.
$$
 \dim_{\mathbf F_3}\operatorname{Sel}_3(E_*/\mathbf Q)=2,\qquad
 \operatorname{Sel}_{p^\infty}(C_{65D p^a}^{(p^b)}/K)=0
 \quad(0\le a\le2,\ 0\le b\le1,\ (a,b)\ne(0,0)).                                \tag{1}
$$
The superscript denotes quadratic twist. These are the five nontrivial rational sextic twists by the *study prime itself*; coefficients differing by sixth powers represent the same curve. They all have analytic rank zero. All ten corresponding weight-one translates, in the two CM slots, have zero ordinary $p$-class component and zero one-sided $p$-ray component at every wild level of $K(E_*[p^\infty])$. Restriction gives
$$
 \Sha(E_*/K)[p^\infty]\simeq\Sha(E_*/K(\sqrt[6]p))[p^\infty],\qquad
 E_*(K)=E_*(K(\sqrt[6]p))                                                        \tag{2}
$$
after removing finitely many primes. The first equality also holds for the whole usual study-primary Selmer group. The two-dimensional $3$-Selmer assertion for $E_*$ does not determine its rational rank.

There is a stronger finite-choice statement. On an explicit initial class $\mathcal P$ of density $\delta=1/10368$, for every $\epsilon>0$ a fixed finite set of auxiliary primes suffices for at least $1-\epsilon$ in relative lower density. For each retained $p$, a subset $I$ of these primes works. For *every* choice of nonzero cubic exponents on $I$, the three mixed curves
$$
           C_{65D p^a}^{(p)},\quad a=0,1,2,\qquad D=\prod_{\ell\in I}\ell^{e_\ell},
             \quad e_\ell=1\text{ or }2,                                         \tag{3}
$$
have zero full rational $3$-Selmer and zero whole study-primary Selmer over $K$. The product with all exponents reversed works as well. At least one of a product and its inverse modulo cubes additionally gives the two pure cubic vanishing assertions in (1). In the original curve's division tower after adjoining the one fixed $K(\sqrt[3]D)$, this gives actual primitive order-six study-prime translates multiplied by the fixed old character. In (2) the old correction has instead been incorporated in the single rational curve $E_*$.

## The study-prime class and the common three-isogeny spaces

Use the additive cubic-symbol convention of [R2626](R2626-eight-ninths-of-growing-cubic-radical-packets-vanish-at-the-actual-study-prime-of-a-fixed-rank-two-fermat-curve.md), fixing a prime above $13$. Impose $p\equiv1\bmod72$ and
$$
 [p]_{13}=[5]_p=[13]_p=1,\quad [2]_p=-1,\quad
       (p/5)=(p/13)=-1.                                                          \tag{4}
$$
At the simultaneous halving field of the two original rational generators impose ordered-basis Frobenius on its kernel $E[2]^2$. As $[260]_p=0$, this kernel condition is imposed over the split two-division field $J=K(\sqrt[3]{260})$. The Kummer independence proof of [R2630](R2630-quadratic-and-cubic-study-prime-shifts-vanish-together-for-the-rank-two-fermat-curve-of-parameter-sixty-five.md) gives the same density $1/10368$: in the disjoint degree-sixteen multiquadratic field one now specifies the automorphism fixing $i,\sqrt2$ and negating $\sqrt5,\sqrt{13}$. Changing those last two signs preserves the halving argument. Indeed at $5,13$ the inertia on $E[2]$ contains a $3$-cycle so that the local $H^1$ is zero. Thus the original pure quadratic $E^{(p)}$ has full $2$-Selmer zero on (4). The original pure cubic shifts have full $3$-Selmer zero as in R2626, by $[p]_{13}\ne0$ and $[5]_p\ne0$.

Use the rational models $E_n:y^2=x^3-432n^2$ and $E'_n:y^2=x^3+16n^2$ with $\phi:E_n\to E'_n$ of kernel $\mu_3$ and dual $\hat\phi$. For $n=65p^a$ quadratically twist both by $p$. Across $a=0,1,2$ their two kernel modules are canonically the same characters
$$
        V_1=\mathbf F_3(\chi_{-3p}),\qquad V_2=\mathbf F_3(\chi_p),
$$
up to choice of generator; the scalar ambiguity does not change any line. The isogeny Selmer groups $S_1,S_2$ for these three curves are identical as subspaces of their respective $H^1(\mathbf Q,V_i)$. At $p$, both characters are ramified and $p\ne3$, so both local $H^1$ vanish by the Euler characteristic. At $13$, $p$ is a nonsquare and $13\equiv1\bmod3$, so both characters and their Cartier duals have no invariants and the local $H^1$ vanish. At $3$ the multiplier $p$ is a local cube; at $5$ every rational unit is a cube. At $2$ the same holds for odd units, and the real multiplier is a cube. At every other place the local conditions are unramified.

Their dimensions agree; write the common value as $r$. Here are the local factors for the Cassels isogeny ratio in this assertion. For the base $n=65$ before quadratic twisting, Satgé's formula gives dimension difference $1$, and the rational kernel-to-dual-kernel ratio is $1/3$. At $5$, a prime where $v_5(n)=1$, the untwisted Kummer line on the multiplicative side is generated by $n$ and has order three, with trivial local kernel. This also follows by restricting to the unramified quadratic field containing $\mu_3$, where the local line is generated by the valuation-one torsion class, and taking invariants. At $13$ both local kernel and image have order three. At infinity the kernel and cokernel on the multiplicative side are trivial. All other local factors away from $3$ are one, including the good prime $2$. It follows that $c_3(\phi)=3$ on the base, and this persists after twisting by the local squares at $3$ and the local cube multipliers of (4). At $5$ the quadratic twist is now nonsplit unramified. Over that quadratic field the Kummer line generated by $n$ is fixed under ordinary conjugation, so its anti-invariants are zero. The twisted local kernel $\mu_3\chi_p$ has order three; thus $c_5(\phi)=1/3$. The factors at $p,13$ equal one by the zero local groups and kernels above. The archimedean factor stays one. Neither global kernel has rational invariants, so the product is one, as claimed. [Kezuka, §3, including Satgé's ratio and the Kummer maps](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1183.pdf)

Every nonzero $c\in S_i$ defines an $S_3$ normal closure and a non-Galois cubic field $M_c$: use the affine representation with translation part the cocycle and linear part $\chi_{-3p}$ or $\chi_p$. On the quadratic kernel the restriction is nonzero, since the index is prime to three, and the involution acts by inversion. The quadratic resolvent is thus $\mathbf Q(\sqrt{-3p})$ or $\mathbf Q(\sqrt p)$ respectively. Outside $2,3,5,13,p$ the cocycle and coefficient are unramified. At the new $p$ the local class is zero and inertia is a transposition, so the exponent of $p$ in the cubic discriminant is exactly one. At each fixed old prime the discriminant of a degree-three local algebra has bounded valuation by local finiteness. In particular
$$
                      \operatorname{disc}(M_c)=s p                               \tag{5}
$$
for $s$ in one finite list of nonzero signed integers independent of $p$ and $c$.

## A finite set of split primes detects all the actual classes

For any $k$ choose distinct primes $\ell_1,\ldots,\ell_k$ outside the support of the $s$ in (5), each $1\bmod9$, such that
$$
 [\ell_i]_{13}=0,\quad [5]_{\ell_i}=1,\quad [13]_{\ell_i}=0,\qquad
          [\ell_j]_{\ell_i}=0\quad(i\ne j),\qquad \sum_i\ell_i^{-1}<1.             \tag{6}
$$
The two cubic reciprocity coordinates at a new prime $\ell$ for an older split $u=\alpha\bar\alpha$ are the sum and difference of $[\alpha]_\ell,[\bar\alpha]_\ell$, independently prescribable. Together with the classes of $5$ and $\omega$ these radicals are independent by valuations. Chebotarev over $K$ gives (6) recursively, with arbitrarily large primes. Exclude the finitely many $p$ in the list.

Given $p$ and $M_c$, score a prime $\ell_i$ by $+1$ if $p$ is a cube modulo $\ell_i$ and Frobenius is a $3$-cycle in $M_c$, by $-1$ if $p$ is a cube and Frobenius is the identity, and by zero otherwise. For a fixed $p$, a nonzero score is possible at the same underlying set for both kernel modules, namely the primes where $p$ is a square and a cube. Indeed $-3$ is a square at every $\ell_i$. On that set a score of $+1$ means the unramified local class is nonzero, and a score of $-1$ means it is zero. We claim that, apart from
$$
                O(C_0\rho^k)\,\frac X{\log X}
                      +o_k(X/\log X),\qquad \rho=\frac23+
                          \frac13\left(\frac12+\frac{\sqrt2}{3}\right)<1,          \tag{7}
$$
primes up to $X$, **every** nonzero $c$ in **either** $S_i$ has strictly positive total score. The constant $C_0$ can be chosen independent of $k$ and the primes in (6).

Here are the counting details. For each fixed $s$ count cubic fields of the indicated sign and absolute discriminant at most $Y=|s|X$ with discriminant $sp$, using an upper-bound sieve. At each $\ell_i$ prescribe an unramified splitting type and whether $\operatorname{disc}(M)/s$ is a cube modulo $\ell_i$. In the local main-term mass, conditional on being unramified, the three Frobenius types (three-cycle, identity, transposition) have probabilities $1/3,1/6,1/2$. Independently the requested cubic residue has probability $1/3$. One justification is the cubic-discriminant progression theorem with local specifications: the nontrivial cubic Dirichlet characters have zero linear main term even at a fixed splitting type. Equivalently changing basis with unit determinant multiplies the binary cubic discriminant by the square of this unit in the twisted action, and squaring permutes the cubic residue characters. The fixed unit $s$ only translates the cubic residue classes. The different $\ell_i$ factor in the linear main term. [Taniguchi–Thorne, Theorem 6.2 and §6.5, joint local and progression specifications](https://arxiv.org/pdf/1102.2914)

For clarity on the prime restriction and constants, sieve out primes $v\le Y^{1/100}$ outside the support of the fixed $s$ and the $\ell_i$. On the unsieved cubic-field count the local density for $v$ dividing the discriminant is
$$
                 g_v=\frac{v^{-1}+v^{-2}}{1+v^{-1}+v^{-2}}
                           =v^{-1}+O(v^{-2}).
$$
The level $Y^{1/30}$ suffices for the dimension-one upper-bound sieve, uniformly in the *main-term constant*: the missing $\ell_i$ change $\prod(1-g_v)$ by at most an absolute factor by (6). The finitely many primes supporting $s$ give a fixed factor. To justify that level, apply Theorem 6.2 cited above, by character orthogonality for the fixed cube conditions and by summing the possible ramified local types at $v\mid d$, for squarefree $d\le Y^{1/30}$. Its error is $O_k(Y^{7/9+\eta}d^{16/9+\eta})$ and the secondary term is $O_k(Y^{5/6}d^\eta)$ for any fixed small $\eta>0$. For the latter bound each added ramified-prime factor in the secondary coefficient is $O(1/v)$ by the local table in §6.4; the Dirichlet conductor is fixed. The sum of these errors over the sieve level is $O_k(Y^{1-\eta_0})$ for some absolute $\eta_0>0$, also with fixed divisor-function weights. Thus each fixed collection of local data has upper bound $C_s (X/\log X)$ times its product of conditional masses, with an $o_k(X/\log X)$ remainder. Ramification at the $\ell_i$ is excluded, and its local unramified mass is at most one. For counting primes $p$ one may restrict first to $X/2<p\le X$, where $p$ exceeds the sifting limit, then sum dyadic intervals, or discard $p\le Y^{1/100}$ directly. No uniform error in the chosen $\ell_i$ is necessary since $k$ is fixed before taking $X\to\infty$.

For independent random variables of the above local masses, Markov's inequality applied to the exponential of minus their total score times $(\log2)/2$ bounds the probability of total score $\le0$ by $\rho^k$. Summing the preceding upper sieve just over those patterns, then over the fixed list of $s$, proves (7). Counting fields rather than cocycles suffices for the exception, since a single offending class supplies such a field. In particular one may choose $k$ so that the excluded upper density is less than $\epsilon\delta$. This argument does not assume that a prime-discriminant class-number event and the halving-field event in (4) are independent. [Belabas–Fouvry, §7, for the prime-discriminant upper-sieve setting](https://www.math.u-bordeaux.fr/~kbelabas/research/duke.pdf)

## A simultaneous choice of places makes both global spaces strict

For a retained $p$, every nonzero element of either $S_i$ evaluates nontrivially at strictly more than half of the same set of eligible primes in (6), the primes at which $p$ is both a square and a cube. Thus any nonzero class in $S_1$ and any nonzero class in $S_2$ have a common nonzero evaluation at some eligible prime. Begin with both spaces, choose such a prime, and pass in both spaces to its evaluation kernel. Both dimensions drop by one. At each step the selected prime is new because both current classes vanish at all previous choices. After $r$ steps the evaluation maps from *both* original spaces to the direct sum of the respective $r$ one-dimensional unramified local lines are isomorphisms. Denote the selected indices by $I$. For $r=0$ take the empty set.

Over $\mathbf Q_{\ell_i}$ for $i\in I$, the quadratic twist by $p$ is trivial and both isogeny modules are trivial, with $\mu_3$ in the ground field. Each old finite condition is the unramified line. For every $D$ of (3), the twists by $D$ at those primes have ramified finite lines on both sides, transverse to the old lines. Indeed over this local field both isogenies have Kummer functions $y-\sqrt B$ in their respective models. The two nonzero torsion classes supply $n$ times a fixed local unit on each side, up to inverses and cubes, with $v_{\ell_i}(n)=e_{\ell_i}$ prime to three. The resulting local image has dimension one: for one side this is the local valuation calculation of R2626, and for the other the curves become isomorphic via CM over $\mathbf Q_{\ell_i}$, giving the same calculation (the $-3$ isogeny is associated to its dual by a unit). Multiplying by any other selected primes only changes a unit in the ramified line. At $3$ all selected primes are local cubes. Cubing is also surjective on units at $2$ and $5$, and the original $H^1$ at $13,p$ are zero. All other places retain their unramified conditions.

Take a class for the changed first Selmer group. Outside $I$ it pairs to zero with every class of the old dual group. By global reciprocity, its vector of localizations at $I$ is orthogonal to the entire direct sum of old unramified dual lines, because the dual evaluations are surjective. The annihilators are the old finite lines on the first side. Their intersections with the new lines are zero, so all these localizations vanish. It lies in the old strict group, which is zero by the first evaluation isomorphism. The symmetric argument kills the new dual Selmer group too. This applies simultaneously to all three $p$-exponents and all choices of $e_\ell\in\{1,2\}$. Therefore the full $3$-Selmer group is zero for every curve in (3), and the rank-zero CM converse gives analytic rank zero. [Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01)

## Pure cubic slots of the corrected fixed curve

Here the actual local cubic choices in (6) enter. First $N=65D$. In the rational $\mu_3$-isogeny descent, multiply by a power of the torsion class $N$ to set the $13$-valuation to zero. A possible class has the form
$$
                   5^x\prod_{\ell_i\in I}\ell_i^{e_i v_i}.
$$
The support assertion and the local Kummer calculation are as in R2626. Since $[65]_{\ell_i}=1$ and the distinct old primes are pairwise cubes, the necessary condition at each $\ell_i$ is $v_i=x$. The condition at $13$ is automatic: $5$ and every old prime are cubes there. The global isogeny Selmer group is exactly the span of $N$ and $13$. To see inclusion of $13$, at $5$ and the active old primes it is a cube, at $13$ its quotient by $N$ is a cube, and at $3$ its quotient by $N^2$ is a cube since $N\equiv2\bmod9$. At $2$ it is a unit cube, elsewhere a good unramified class. Independence follows from the valuations at $5,13$. Here Satgé's formula gives dimension difference one, so the opposite group is a line. Its alternating Cassels–Tate pairing vanishes and its entire line is the image of the full $3$-Selmer group. After quotient by the rational torsion line on the first side the full dimension is exactly two. [van Beek–Fisher, introduction, equation (2)](https://arxiv.org/abs/1711.02432)

For $N=65D p^a$, $a=1,2$, with the same normalization the extra candidate factor $p^z$ is forced to have $z=0$ by $[p]_{13}=1$. At the old $\ell_i$ the equations are still $v_i=x$ because $p$ is a cube at every eligible prime. At the study prime the necessary equation for the unit candidate is now
$$
                    \left(1+\sum_{i\in I}e_i[\ell_i]_p\right)x=0 .
$$
For any chosen exponents the sum changes sign when all exponents are replaced by their negatives modulo three. At least one of the two coefficients is nonzero. Fix that choice. This gives only the torsion line for both $a$, and the same difference formula gives zero opposite Selmer. Hence these two full $3$-Selmer groups and their analytic ranks are zero. The three quadratically twisted conclusions from the preceding section survive this choice.

The set of possible products $D$ is finite, although it can be large. Fix, for example, $\epsilon=1/2$ in (7). Since their union works on a set of positive lower prime density, at least one fixed $D$ works on positive *upper* prime density; in particular infinitely often. This inference makes no assertion that the set belonging to this particular $D$ has a natural density.

## Full primitive study-primary groups, point groups and ray components

For such a fixed $D$, the five rational models in (1) have analytic rank zero. They are represented by $y^2=x^3-432(65D)^2p^j$ with $j=1,2,3,4,5$ in some order after scaling by sixth powers of $p$. For the finite family of $D$ before the pigeonhole step the estimates below are uniform as well. Their rational conductors are $O_D(p^2)$ and their complex periods over $K$ are $\gg_D p^{-j/3}$ by the change of variables of a sextic twist. Minimality at the new primes follows from $2j<12$ for the discriminant valuation. At all fixed old primes the changes are bounded. Torsion over $K$ is uniformly bounded for elliptic curves in this family, for instance by reduction at two fixed good primes away from the selected list. Convexity gives $L(1)\ll_{D,\eta}p^{1/2+\eta}$ over $\mathbf Q$. Over $K$ its square is the central value by the rational $-3$ self-twist up to $3$-isogeny (for every rational Mordell curve). The full CM rank-zero BSD formula then gives
$$
                         |\Sha/K|\ll_{D,\eta}p^{1+j/3+\eta}<p^4
$$
for all large study primes, simultaneously for $j\le5$ and small fixed $\eta$. Both rational quadratic components of the finite study-primary subgroup over $K$ are isomorphic by the $3$-isogeny. The rational alternating Cassels–Tate pairing would force a nonzero group to have order at least $p^4$ after this base change. All five groups in (1) therefore vanish completely. [Burungale–Flach, full rank-zero CM BSD theorem](https://arxiv.org/abs/2206.09874)

For specificity let $\lambda,\bar\lambda$ be the residual CM slot characters of $E_*$, lifted on the tame part of its division tower. As in R2626–2630,
$$
 \delta_p=(\lambda\bar\lambda)^{(p-1)/2},\qquad
 \theta_p=(\lambda/\bar\lambda)^{(p-1)/3}
$$
cut out $K(\sqrt p)$ and $K(\sqrt[3]p)$, the latter up to inversion. For $\theta_p$ the twist unit in a CM Hecke value cancels because $3\mid(p-1)/3$; Eisenstein cubic reciprocity then identifies the character at a principal prime $(\alpha)$ with $(p/\alpha)_3$. For $\delta_p$ use the cyclotomic determinant and $p\equiv1\bmod4$. Their product generates the character group of $K(\sqrt[6]p)/K$. Twisting the two matrix entries by opposite cubic scalars and/or a common quadratic scalar fixes both angular characters, so the original and twisted full division fields agree at every level. All five nontrivial shifts in each slot occur from (1).

For $p>13$ each shifted slot and its Cartier dual has nontrivial tame inertia at both places above $p$: the shift adds the nonzero order-dividing-six inertia power at either place, and neither that power nor the result of adding one gives an extraneous zero for these large $p$. The local Euler characteristic and the isogeny differential give the full local finite condition in the connected direction and the zero condition at the opposite prime. An unramified or one-sided ray component upstairs would have a nonzero equivariant residual quotient by Nakayama. Inflation–restriction descends it to the corresponding residual isogeny Selmer group over $K$, with zero restriction at the forbidden place by the nontrivial inertia, and unramified conditions away from $p$ since all such inertia has order prime to $p$. This is impossible by (1) and absence of large-prime global torsion. This proves the integral claims at every wild level.

The Selmer and $\Sha$ comparisons in (2) follow by integral tame idempotents, ordinary local restriction–corestriction, and vanishing of every nontrivial character on both CM slots. The point ranks agree by the same twisting decomposition. Since $[K(\sqrt[6]p):\mathbf Q]=12$ is bounded, all potential torsion has bounded order. The fixed torsion division field is unramified at all sufficiently large $p$, and every proper nonidentity quotient of the cyclic sextic extension is ramified there. Thus new torsion is impossible. For a point upstairs the Galois differences now define a fixed-torsion-valued homomorphism, so its sixfold multiple is downstairs. All sixth-division fields of that point downstairs are unramified at $p$ by good reduction and finite étaleness; hence the point itself is downstairs. Taking complex-conjugation invariants gives the analogous rational and real-sextic comparisons.

For the specified rank-two curve $C_{65}$ the conclusion (3) clears the full three quadratic-study translates after the fixed old cubic correction, including the two primitive sextic ones. The fixed curve $C_{65D}$ of (1) has no old correction in its own tower and a proven two-dimensional full $3$-Selmer group. Its Mordell–Weil rank is bounded above by two. Neither its rational rank two nor finiteness of the original unshifted study-primary group at infinitely many distinct primes follows here.
