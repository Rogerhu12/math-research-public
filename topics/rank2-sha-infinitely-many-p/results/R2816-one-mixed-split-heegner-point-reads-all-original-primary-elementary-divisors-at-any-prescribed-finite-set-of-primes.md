# R2816 — One mixed split Heegner point reads all original primary elementary divisors at any prescribed finite set of primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-mixed-split-heegner-point-reads-all-original-primary-elementary-divisors-at-any-prescribed-finite-set-of-primes.md)。以下保留全部证明正文。

# One mixed split Heegner point reads all original primary elementary divisors at any prescribed finite set of primes

Keep $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$ and $K=\mathbf Q(\sqrt{-3})$. For a split conductor $s$ and a cyclic angular quotient of order $m$ prime to six, use the genuine point $U_m$ on $B$ and the unique rational norm-zero inverse $Y_{m,k}=(\sigma-1)^{-k}U_m$ from [the full inverse-denominator calculation](../notes/2026-12-12-all-denominators-of-the-iterated-norm-zero-inverses-of-one-true-heegner-point-on-a-mixed-split-orbit.md). Use the actual point lattice modulo torsion and allow the fixed old map denominator. All study primes below are outside the same fixed finite old set. Say $p\mid m$ is regular at $s$ when none of the three reductions at $s$ is anomalous modulo $p$. Write $b_p(k)$ for the denominator exponent of $Y_{m,k}$.

For $D_p=\Sha(A/\mathbf Q)[p^\infty]$ set
$$
 g_p=1+\tfrac12\operatorname{corank}_{\mathbf Z_p}D_p,\qquad
 h_p=\tfrac12\log_p|D_p/(D_p)_{\rm div}| .
$$
Write the positive exponents of the finite reduced group as two copies of each entry in a nondecreasing list $\alpha_1,\dots,\alpha_f$, allowing equal entries. Thus $h_p=\sum_{j=1}^f\alpha_j$ and $r_p=g_p+f=\tfrac12\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. Pairing and the usual parity for this curve give these integer half-dimensions.

**First denominator.** On every regular coordinate $b_p(k)=0$ for $k<g_p$. Given any finite set $\mathcal P$ of study primes and integers $a_p\ge1$, there is a positive-density set of split $s$ allowing the same angular quotient $m=\prod_{p\in\mathcal P}p^{a_p}$, regular at every indicated $p$, for which
$$
                           b_p(g_p)=\max(0,a_p-h_p)
                      \qquad(p\in\mathcal P).                             \tag{1}
$$
There is no factorial loss even if $g_p\ge p$. In particular, at any fixed depth $k\ge1$ the union over split conductors and their regular coordinates of the primes occurring in the denominator of this true point equals
$$
               \{p:\operatorname{corank}_{\mathbf Z_p}D_p\le 2k-2\}.      \tag{2}
$$
For any finite set of the primes on the right their simultaneous occurrence in one point can be imposed at positive density. Taking the angular order supported on the chosen primes avoids any other denominator primes outside the fixed old ones.

**All finite elementary divisors.** The same choice of $s$ permits this stronger reading at every $p\in\mathcal P$. Increase the prescribed $a_p$ so that
$$
                     a_p>h_p+\lfloor\log_p r_p\rfloor .
$$
Let $L_k=\operatorname{lcm}(1,\ldots,k)$, let $X=\sigma-1$, and form the actual integral point operator
$$
 J_{k,m}(X)=\sum_{i=0}^{k-1}
      \frac{L_k}{i+1}\binom{m-1}{i}X^i .
$$
Write $b_p^J(k)$ for the denominator exponent of $J_{k,m}(X)Y_{m,k}$ in the same point lattice. For $g_p\le k\le r_p$ plot the points
$$
                 \big(k,\ a_p-\lfloor\log_p k\rfloor-b_p^J(k)\big).
                                                                            \tag{3}
$$
Their lower convex polygon is exactly the broken line with ordinates
$$
             \mathcal L_k=\sum_{i=1}^{r_p-k}\alpha_i
                     \qquad(g_p\le k\le r_p).                             \tag{4}
$$
The endpoints are $(g_p,h_p),(r_p,0)$. With the convention $b_p^J(k)=0$ before the first nonintegral corrected inverse, $g_p$ is the first $k$ with $b_p^J(k)>0$ on this family. Up through $r_p$ the first zero of the ordinate in (3) is at $r_p$. Thus the same mixed point and generator read all the original finite elementary divisors, including their multiplicities, from the negatives of the slopes and their horizontal lengths. Each listed divisor occurs twice in $D_p$, and $g_p$ also gives its entire divisible corank. For $r_p<p$ the unmodified points $Y_{m,k}$ give the same readings for $1\le k\le r_p$.

## The alternating constant matrix and its rational flags

Fix one $p$ initially, one CM coefficient completion $O$, and put $n=p^{a_p}$. As in the inverse-denominator calculation, $\sigma-1$ is invertible on the nontrivial prime-to-$p$ characters, and the norm onto the $n$-coordinate identifies the $p$-integral invariant summand with that genuine point lattice. The exchanged point $U'_n$ freely generates it over $(\mathcal O_K\otimes\mathbf Z_p)[C_n]$. Write $U_n=\Theta U'_n$ in a CM component. The [integral unsquared comparison](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md) gives $\Theta$ equal up to an integral group-ring unit to $\operatorname{Pf}(N)$ for the actual alternating Selmer matrix over $R=O[C_n]$. Both elements vanish at augmentation. Write $N=N_0+X N_1(X)$ with alternating polynomial lifts; $N_0$ is the exact augmented alternating matrix. By the integral Selmer comparison its skew elementary blocks are $p^{\alpha_i}J_2$ for the $f$ finite pairs and $g_p$ zero pairs, up to an integral congruence, where $J_2$ is the usual invertible alternating matrix of size two. This follows also from the compact usual Selmer kernel and the torsion in the dual discrete cokernel, as in [the exact second-moment proof](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md).

For $t\ge1$ let $W_{\ge t}$ be the image in the rational residual Selmer space of projection from $\operatorname{Sel}_{p^t}(A/\mathbf Q)$. Include $W_\infty$ from the compact Selmer group. In the skew basis over $O$, their scalar extensions are precisely the zero pairs and the pairs with $\alpha_i\ge t$, respectively just the zero pairs for $W_\infty$. Indeed solve the augmented block equations modulo $p^t$ and then project to the residue field. The rational identification follows from the two rational signs over $K$ exchanged by $[\sqrt{-3}]$, or the two ordinary CM components as in the cited comparison. Every jump in this nested rational flag has even dimension. Choose a rational basis successively along the flag, including its $W_\infty$ segment. A sum of consecutive two-dimensional symplectic blocks is nondegenerate on every flag member. Prescribe this as the residual anticyclotomic first obstruction. It is enough to know that its restrictions are nondegenerate; neither individual entries nor the choice of skew coordinates are prescribed over any larger residue field.

The one-prime Frobenius construction with residual scalar $-1$ prescribes an arbitrary rational alternating obstruction on this basis and any requested depth. For the inert case see [the split prime attaining the full order](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md); for ordinary primes see [the simultaneous horizontal readings](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md). The residue of $N_1(0)$ is the paired connecting map, up to a common unit and the identification under duality. Thus the desired restrictions on $N_1(0)$ are nonsingular. This condition is unchanged by a uniform scalar from the tame generator. The construction below realizes it simultaneously across $\mathcal P$.

## Coefficient inequalities and attainment of the vertices

Work in $O[X]$ using the above lift of $N$ and a lift of the multiplier with constant term a unit. Call the product of this multiplier and the lifted Pfaffian $P(X)$. This is an integral lift of the actual $\Theta$ with zero constant term. Every Pfaffian term requires $g_p$ factors of $X$ from the zero pairs: more precisely a summand using $j$ nonconstant entries covers at most $2j$ indices, and any constant entries must be among the prescribed skew pairs. Therefore $P=X^{g_p}F$ integrally. Its leading possible coefficient, before the unit, is the product of all the nonzero constant skew entries times the Pfaffian of the tangent restricted to the zero pairs. This proves $v_p(F(0))\ge h_p$ for all regular conductors, with equality for the chosen ones. In particular $X^{-k}P$ is in $XR$ for $k<g_p$. For $k=g_p$ the norm-zero inverse is the projection of $F$ to the norm-zero space, obtained by subtracting $F(0)N_n/n$. The norm $N_n$ is a primitive lattice element in the regular representation. Its denominator is exactly (1); changing a lift of $F$ by a norm multiple has no effect. Since applying the integral $X$ to a higher inverse gives the preceding one, denominators cannot decrease with $k$. This proves (2), using $a_p>h_p$ for the required witnesses.

Put $u_k=\min_{1\le j\le k}v_p([X^j]P)$ with the zero coefficient valued at infinity. For $g_p\le k\le r_p$, at least $r_p-k$ constant pairs are needed to contribute in degree at most $k$. Thus $u_k\ge\mathcal L_k$. At every vertex of the line (4), including its endpoints, equality holds on the chosen flags. Indeed the $r_p-k$ shortest finite exponents then comprise entire equal-exponent blocks. At degree $k$, the terms of the minimum possible valuation keep exactly those constant pairs; all the others contribute linear terms on the complement. A different constant subset increases the valuation, as does using more constant pairs, since every finite $\alpha_i$ is positive. The remaining residual factor is the Pfaffian of $N_1(0)$ on the complementary flag member, which is nonzero. The entry at $g_p$ uses $W_\infty$ and the entry at $r_p$ uses the whole residual group. Multiplication by the group-ring unit preserves each of these minimum coefficients since all earlier nonzero coefficients have strictly larger valuation at a vertex. The argument includes $f=0$, when the two endpoints coincide. Therefore the lower convex polygon of the $u_k$ is (4). This calculation allows cancellations at nonvertex coefficients.

## Measuring the minima by denominators of true point operators

The integral norm-zero lattice in its primitive rational algebra is $XS_a$ where $S_a=O[X]/P_a$ with $P_a=((1+X)^n-1)/X$. Set $T_k=O[X]/X^k$. To put the modified inverse into this lattice after multiplication by $p^b$ is equivalent to
$$
             p^b J_{k,m}(P/X)\in P_a T_k .                              \tag{5}
$$
Here $P$ is the polynomial lift of $\Theta$ just used: (5) follows by testing divisibility by $X^k$ in $S_a$. In $T_k[1/p]$ one has
$$
 J_{k,m}=\frac{L_k}{m}\frac{(1+X)^m-1}{X}
        =\frac{L_k}{n} P_a V,\qquad
 V=\frac{n}{m}\sum_{t=0}^{m/n-1}(1+X)^{nt}.
$$
The factor $V$ is integral at $p$ with constant term one, hence invertible in $T_k$. The element $P_a$ is invertible over $T_k[1/p]$ since its constant term is $n$. Cancelling it in (5) gives $p^b L_k(P/X)\in nT_k$. In particular the exact modified denominator exponent at every depth is
$$
        b_p^J(k)=\max\big(0,a_p-\lfloor\log_p k\rfloor-u_k\big).         \tag{6}
$$
This calculation is independent of all choices of lifts: a change of $P/X$ by a multiple of $P_a$ changes $L_k(P/X)$ by an element of $nT_k$ because $L_kP_a/n$ is integral there. If $k<p$ then $P_a/n$ itself is integral and a unit in $T_k$, so the identical formula holds with no correction operator and $\lfloor\log_p k\rfloor=0$. For the stated large $a_p$, $u_k\le h_p$ for $k\ge g_p$ by the first vertex. Hence (6) gives $u_k$ exactly in (3) through $r_p$, and gives zero denominator before $g_p$. Beyond $g_p$ and before $r_p$ the lower bound (4) is strictly positive. This proves all the claimed readouts.

## A single Frobenius for all the different study primes

We record why one can choose a single actual auxiliary prime for these comparisons. Put $V_p=A[p]$, let $L_{0,p}=K(A[p])$ and let $Z$ be the compositum of $K(\mu_{p^{a_p}})$ over the chosen primes. Set $C_0=Z\prod_p L_{0,p}$, abelian over $K$. There is an element $\gamma_0$ on $C_0$ fixing $Z$ and acting by $-1$ on all $V_p$. At each good CM prime the inertia at the prime or primes of $K$ above it gives the full local-unit CM action and the cyclotomic action is its norm. Take the local unit $-1$ in the full quadratic algebra at that prime, with norm one on every cyclotomic depth; the other residual representations and cyclotomic coordinates are unramified there. Multiply these local actions. On $C_0$ the resulting element has order two.

For each $p$ include the finite Galois-stable set of old local generators needed by its one-prime cochain construction, with the conjugates and rational generators, and adjoin their $p^{a_p}$-th roots to $Z$. Call the compositum of all the radical fields $W$. Over $Z$ its Galois group has odd order. Consequently $\gamma_0$ fixes $C_0\cap W$ and extends to $\gamma$ on $C_*=C_0W$ acting as the identity on $W$. This $\gamma$ centralizes the entire group over $K$: it centralizes on the abelian $C_0$ and on $W$, and these fields generate $C_*$.

The joint Kummer evaluations of the rational residual Selmer basis at $p$ have full image $\operatorname{Hom}_{\mathbf F_p}(\operatorname{Sel}_p(A/\mathbf Q),V_p)$ over $L_{0,p}$ by the absolutely irreducible rational residual image and the scalar argument in the one-prime proof. The image stays full over $C_*$. Indeed conjugation by $\gamma$ acts trivially on any intersection quotient over $L_{0,p}$ inside $C_*$, but acts as $-1$ on the additive evaluation module. Over $C_*$ the remaining joint evaluations, and then the cochain primitives used to prescribe the alternating form at $p$, give a $p$-group extension. To see the latter assertion, first kill all the evaluations; the coboundaries of the cochain primitives are then zero on this kernel and their remaining coordinates are additive over the finite residue field. Include conjugate and basis coordinates to make the quotient Galois, as in the one-prime proof. For different $p$ these finite extensions over $C_*$ are linearly disjoint jointly by their relatively prime degrees.

Lift $\gamma$ to their compositum. Modify its lift over $C_*$ to kill all the basis evaluations, using their full image and the direct product. At each one prime the products of commutators of elements with prescribed pairs of evaluations add any desired entries to the alternating obstruction without changing its linear data. The direct product lets us take these elements trivial on the other prime components, so all flag conditions can be imposed on the one element. Chebotarev gives positive density of degree-one split primes of $K$ realizing its conjugacy class, hence positive density of rational split $s$ with the desired markings. The fixing of the radicals supplies the old local splitting conditions, and the fixing of $Z$ gives all $p^{a_p}\mid s-1$. The residual $A$ scalar $-1$ guarantees simultaneous regularity for $B,C$, whose CM multipliers there differ from it by cubic roots. The angular quotient of the designated order exists since all degree primes are prime to six. This supplies the joint witnesses used in (1)–(4).

The previous [relative odd-moment theorem](../notes/2026-12-10-every-original-elementary-divisor-from-one-actual-relative-point-and-all-its-odd-tame-moments.md) recovers elementary lengths using ordinary wild levels and a multi-variable relative lattice over another imaginary quadratic field. Here a single split conductor and a single actual mixed $B$ point work at both study-prime types, with the exact unmodified denominator at the first surviving depth and the simultaneous reading across an arbitrary prescribed finite set of characteristics. The horizontal step in (2) at $k=1$ still requires proving that infinitely many degree primes occur at this first depth.
