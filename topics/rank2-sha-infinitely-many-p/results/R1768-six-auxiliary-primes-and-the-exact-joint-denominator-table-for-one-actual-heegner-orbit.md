# R1768 — Six auxiliary primes and the exact joint denominator table for one actual Heegner orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)。以下保留全部证明正文。

# Six auxiliary primes and the exact joint denominator table for one actual Heegner orbit

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$, and use the original marked map. Take
$$
         m=\prod_{p\in\mathcal P}p^{B_p},\qquad R=\mathbf Z/m ,
$$
where $\mathcal P$ is any finite nonempty set of sufficiently large primes split completely in $FK(\sqrt{181})$, and each $B_p\ge1$. Write
$$
     w_p=\tfrac12\operatorname{length}\Sha(E/\mathbf Q)[p^\infty],
       \qquad L_p=(B_p-w_p)_+ ,
$$
so an infinite primary gives $L_p=0$. Put $M_*=\prod p^{L_p}$.

There are **six** distinct good rational primes $q_i$ split in $FK$, each $1\bmod m$ with Frobenius acting by $-1$ on $E[m]$. They can avoid any given finite set. In the product of their six ring class quotients of order $m$, there are $m^3$ distinct cyclic degree-$m$ fields $D/F$ obtained from an affine family of characters. Project the **same** marked point of conductor $\prod q_i$ to each field by the full trace and denote its image by $P_D$. Put
$$
 A_D=\ker\big(\operatorname{Tr}: E(D)_{\rm tf}\longrightarrow E(F)_{\rm tf}\big),
 \qquad
 b_i(D)=\operatorname{ord}_{(A_D\otimes\mathbf Q)/A_D}
                        ((\sigma-1)^{-i}P_D),\quad i=1,2,
$$
where the subscript denotes quotient by torsion and $\sigma$ is any generator. The trace is zero by the conductor-one relation. Then $b_1\mid b_2\mid M_*$. For **any** $a,b\mid M_*$ with $a\mid b$ one has
$$
       \boxed{\qquad
         \#\{D : b_1(D)\mid a,\ b_2(D)\mid b\}
                       = m^3 (a/M_*)^2(b/M_*).
         \qquad}                                                   \tag{1}
$$
All pairs $a\mid b\mid M_*$ occur as exact denominators. In particular even among those fields where the first division is integral there is a field whose second denominator attains the whole $M_*$. The number of fields where **both** are integral is $(m/M_*)^3$. This is a finite table, with no limiting argument in the number of auxiliary primes.

## Common prescriptions for the six primes

We only require the following data over $k_p=\mathbf F_p$ at each prime, using the sign and obstruction conventions of [the mixed variation](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md). Denote the rational point plane by $M/p$, with a fixed basis, and use its lifts in the free compact positive kernel. On a character vector $v$ of the six cyclic factors write $\lambda(v)$ for the mixed row restricted to the two points and $Q(v)$ for the positive quadratic block on the ordered pair. First we use reductions modulo $p$.

* The first two coordinates give independent rows on $M/p$. The last four give zero rows on the full residual Selmer space.
* On the last four directions the matrix of the polarization $Q(v+w)-Q(v)-Q(w)$ is tridiagonal with all three adjacent entries nonzero.

Here are details that ensure these conditions at one and the same list of primes. Over $FK$ the compositum $\Omega$ of the $E[p^{B_p}]$ division fields is abelian. At every one of these $p$ the two ordinary inertia factors over the two CM places give the two full independent diagonal groups, trivial on the other division fields by good reduction and unramifiedness. This follows from the unramified étale character and the cyclotomic determinant on inertia, with $FK$ unramified at $p$. In particular the simultaneous scalar $-1$ occurs and fixes all $\mu_{p^{B_p}}$.

At each step require the fresh prime to split in the previous cyclic fields and require the new ring class characters to vanish at the prescribed finite places, including the supports of the old cochains used for that step. As in [the first-row prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md), the latter conditions at split places use radicals of the generator ratios to their conjugates. The previous fields are abelian over $FK$, unramified at all study places and independent of $\Omega$ there by the inertia description. Over the compositum of the previous fields and $\Omega$, adjoining all the radicals gives an abelian group. The simultaneous $-1$ fixing the previous fields has a lift acting trivially on the specified radicals. Indeed one may first work over $FK(\mu_m)$, where each $p$-radical group has cyclotomic conjugation under $\operatorname{Gal}(FK(\mu_m)/FK)$ while the other abelian fields have trivial conjugation. The cyclotomic image modulo every $p$ contains a nonidentity scalar, so there is no common quotient. This verifies compatibility for an initial Frobenius.

Over the abelian base consisting of $\Omega$ and the old cyclic fields the simultaneous residual Selmer translations at each $p$ retain their full image. The first-row proof supplies the image over $FK(E[p])$. On restriction to a larger abelian extension over $FK$, a lost quotient would have trivial conjugation, whereas $-1$ acts by negation. Different primes give a direct product by coprimality. Consequently the ordinary commutators of two translating elements in the kernel of this abelian base can shift the residual mixed rows independently, by the explicit formula in the first-row proof. They fix the radical data, since the radicals are abelian over the base. For each $p$ choose elements with zero translations at all other primes, so that the other rows are unchanged. This yields the stated residual rows, taking the first two to be the coordinate rows after normalization.

At the choice of each of the last four primes we can also set its mixed quadratic entries with **all** previous zero-row coordinates independently. Indeed for each such previous direction $\chi_i$ the first lifts of the two point classes exist. Collect all their cochains and corrected cup primitives in the common finite Frobenius data. In the triple commutator calculation of the mixed variation, take $s$ fixing $\Omega$ with $\chi_i(s)=1$ and $\chi_j(s)=0$ at the other old coordinates at the chosen $p$. This is possible by the product of the old cyclic fields, ramified on disjoint sets. Its residual translations may be made zero by multiplying by an element fixing all old fields. Take $a,b$ fixing the old fields and $\Omega$ and translating the two rational classes independently at this $p$, with zero translations at all the other primes. Then $[[s,a],b]$ fixes the old fields, the radicals and every first row. On a first lift at direction $\chi_j$ the element $[s,a]$ has top translation $\chi_j(s)$ times the bottom translation of $a$, with zero bottom. The last commutator changes the corrected primitive for the ordered pair by the alternating determinant of the two translations times $\chi_j(s)$ and a common nonzero factor. This is exactly (3) and the final commutator calculation in the mixed variation. At the other primes the shifts vanish. The shifts add since all first lifts vanish on the triple commutators. The normalizations use the place and residue roots at the new prime. Thus adjacent polar entries can be made nonzero and all earlier ones zero, independently at every study prime. The diagonal entries are never prescribed. Chebotarev on the finite data gives a fresh rational prime at each step. Replacing a generator rescales its row and the corresponding column and row of the polarization by units, preserving all required conditions.

## Lifting to the full modulus

Use at each $p$ the simultaneous alternating graph of [the exact denominator formula](../notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md) on the product of the six order-$p^{B_p}$ quotients. Through degree two modulo $p^{B_p}$ the positive block gives a homogeneous quadratic $Q$ on the six character coordinates and the mixed block a linear map $\lambda$ to the two rational coordinates. Indeed each inversion-odd group variable goes to $v_i z$ through degree two for a cyclic character $v$, and the group relations permit this truncation. The restriction of the reduced quadratic to the zero-row space is intrinsic by the mixed variation, up to a fixed nonzero normalization. Thus the two properties just proved apply in these graphs. Combine the coefficients by the Chinese remainder theorem to get $\lambda:R^6\to R^2$ and $Q:R^6\to R$.

The map $\lambda$ is split onto by the first two coordinates. Its kernel $U$ is free of rank four with reduction the last four coordinates at each prime. The polarization on $U/pU$ has rank at least three, since a kernel vector for a tridiagonal matrix with nonzero off-diagonals is determined by its first entry. It contains a hyperbolic plane. To see this directly, diagonalize a nonsingular ternary part with entries $a,b,c$. The sets $a x^2$ and $-c-b y^2$ each have $(p+1)/2$ elements so intersect, giving a nonzero isotropic vector with nonzero gradient. Lift the vector in $U$ successively to the full prime power by this gradient. Pair it to one with a second vector and subtract its quadratic value times the first to make the second isotropic. Combine these choices by CRT to obtain $u,v\in U$ with $Q(u)=Q(v)=0$, polarization one. Adjust two preimages $r,s$ of the coordinate rows by their projections on this hyperbolic plane to make them orthogonal to it.

For $x,y,t\in R$ take the character
$$
                  x r+y s+u+t v .
$$
It is primitive at each prime since its pairing with $v$ is one. Two such characters with the same kernel must differ by a unit scalar and pairing with $v$ forces that scalar to be one. The coordinates $x,y,t$ are then determined. The three entries of interest are exactly
$$
                  x,\qquad y,\qquad t+Q(xr+ys).
$$
They run bijectively over $R^3$. This construction requires no choice of elementary divisors or lengths of the original usual group.

## The actual point and the count

At $p\mid m$ the prime-to-$p$ subgroup of the cyclic group acts by averaging on completed points. On the complementary summand $\sigma-1$ is invertible because the subgroup norm vanishes there and its augmentation is a unit. The invariant summand identifies with completed points on the cyclic $p$-power subfield, by restriction and trace divided by the subgroup order. Projection of $P_D$ gives its conductor trace there up to a unit. Any prime in the original conductor that drops out in this quotient contributes its horizontal Euler operator with unit augmentation $-4\bmod p$. Thus the two valuations in question are those of (2) of the exact denominator formula. Away from $m$ the norm relation makes $\sigma-1$ invertible on the completed trace kernel. This also proves independence of its generator.

For $p^A\parallel a$, $p^C\parallel b$ (allowing zero exponents), the conditions are divisibility of $x,y$ by $p^{L_p-A}$ and of $t+Q(xr+ys)$ by $p^{L_p-C}$, since $A\le C$. The bijection proves (1). To attain the exact exponents prescribe the minimum valuation of the first two coordinates to be $L_p-A$ and the valuation of the third to be $L_p-C$, allowing zero as a coordinate for a required lower bound. Combine over the primes. This proves the assertions. In particular the table is completely trivial if all selected primaries are infinite, which is the case a proof for infinitely many study primes still has to exclude.
