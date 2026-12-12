# The two possible common characters with the full small division towers

Let $E/\mathbf Q$ be non-CM with a sufficiently large nonsurjective prime. We use [unrestricted simultaneous primitive transitivity](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md). Write $A=\mathbf Q^{\rm ab}$, $L_0=\mathbf Q(E[t^\infty]:t\le37)$ and let $S$ be a finite set of exceptional primes $s>37$. Let $C_s=\mathbf F_{s^2}^\times$, $U_s=\ker N_{\mathbf F_{s^2}/\mathbf F_s}$, $\varepsilon_s$ the actual nonsplit outer character, and $\lambda_s$ the quadratic determinant. Let $\delta$ be the binary sign. We use additive notation for quadratic characters in wedge calculations.

**Proved.** Here is a reduction for an actual nontrivial intersection of $AL_0$ with $A(E[s^\infty]:s\in S)$. At the residual levels the common quotient is abelian and a product of its two- and three-primary parts. The following assertions give the exact restrictions needed on any nonzero character of prime order of this common quotient.

* For a character of order two let $P$ be the product of its supporting primes in $S$. Every such prime is $3\bmod4$, has potential-good defect four, and has the **same** Cartan field, either $\mathbf Q(i)$ or $\mathbf Q(\sqrt{-2})$. The dyadic part of $\delta$ is trivial or that same quadratic character. Its conductor outside $P$ is absolutely bounded and every member of $P$ ramifies in it. If $P$ is prime these conditions are impossible for $P$ sufficiently large. More generally the same holds if $P/p\le p^{2-\epsilon}$ for some $p\mid P$ tending to infinity and fixed $\epsilon>0$.
* For a character of order three one can take a simultaneous eigencharacter for conjugation. All its supporting primes have Cartan field $\mathbf Q(\sqrt{-3})$. If the largest supporting prime tends to infinity the source is integral. More precisely, a necessary relation involves the nonzero order-three quotient of the ternary projective $S_4$ through $S_4/V_4$ as well as the large rotations and possibly finitely many bounded rotations. The exact regular finite types with a positive root number and a nonzero cusp coefficient, needed also on the integral branch, are given below.

These conclusions are about complete auxiliary division towers. They involve a remaining integral height comparison when the support grows. A regular type without a height argument would not alone eliminate that case.

## 1. Reduction to the residual norm-one characters

Use [the joint-image theorem at attained normalizer levels](R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md) (or its commutator argument). The simultaneous image on the selected residual factors over $A$ is the full product $\prod U_s$. The same holds if we include *all* odd nonsplit residual factors at most 37. At the higher large levels the simultaneous image over $A$ is the product of the individual images by the pro-Sylow argument of the integral primitive theorem, which only uses simultaneous transitivity, independent prime-to-six rotations from good-model inertia, and that the lifts above the residual image are pro-$s$. One can see this directly: for each $s$ commute a twelfth power of inertia with complex conjugation. This gives the prime-to-six part of $U_s$ in reduction, supported only at $s$, over $A$ and fixing all the auxiliary towers. After quotienting by the subgroups supported at one large place, a pro-$s$ Sylow maps trivially to every other place. The pro-$s$ kernels thus die in these quotients, leaving only residual factors, which are independent.

Every prime divisor of the order of a finite small-tower group is at most 37, since the primes dividing $|\mathrm{GL}_2(\mathbf F_t)|$ for $t\le37$ are at most 37. A common quotient over $A$ therefore kills every large pro-$s$ kernel. The same twelfth-power commutators leave only factors 2 and 3. Small full-image coordinates $t\ge5$ have independent perfect special-linear groups as in the primitive transitivity proof and can be dropped over $A$. For a common character of order $l=2$ or 3 we may drop the higher layers at every small $t\ne l$, since their combined kernel is a subgroup of a product of finite groups of orders prime to $l$ at finite level. Throughout we can work at finite levels by continuity. The image of $G_A$ at any chosen set of levels is the derived group of the actual joint rational image.

At the remaining odd residual primes the primitive transitivity classification in [the odd first-failure theorem](R2119-an-absolute-bound-for-every-minimal-odd-primitive-failure.md) gives only the full nonsplit normalizer or projective $S_4$, the latter at $3,5,11$ with full linear inverse image. We can retain a small full-image factor at 3 as a projective $S_4$ factor. Distinct projective $S_4$ factors have independent linear images. Indeed their abelianizations are the full determinants, with disjoint cyclotomic fields, and a nontrivial common quotient of solvable groups would have a nontrivial abelian quotient. Their respective derived groups, the binary tetrahedral groups, have no nontrivial character of order two.

## 2. Separation of all small factors in the two-part calculation

Suppose a nonzero character of order two of the large norm-one product factors through the small image over $A$. Its commutator pairing on $G_{\mathbf Q}$ is
$$
                       \sum_{s\mid P}\varepsilon_s\wedge\lambda_s.            \tag{2}
$$
Indeed the cyclic norm-one rotation has one quadratic character, invariant by inversion. The value of the commutator of a Cartan generator and an outer involution is nontrivial, giving this formula, exactly as in [R2073](R2073-cyclotomic-disjointness-of-small-and-large-towers-and-joint-large-prime-independence.md).

First, if the defect at $s$ is not four, the cube of a tame generator acts by a central scalar on *all* other Tate modules, including the small ones. Its commutator with any element has trivial small image. At the other selected factors that scalar has trivial pairing, whereas the generator cubed at $s$ has nonsquare determinant, lies in the Cartan and pairs nontrivially with an outer element. This is impossible. Thus every $s\mid P$ has defect four and $s\equiv3\bmod4$ by supersingularity. The binary sign $\delta$ ramifies at each such prime, because the order-four inertia generator on $T_2E$ has square $-I$ and cannot be the identity modulo two. In particular the binary image is full $S_3$.

Let $T$ be the small odd nonsplit primes. Retain the actual dyadic image $G_2$ at the required finite level, and let $D$ denote its joint projection with the small linear $S_4$ factors. This is a direct product. Indeed by R2073, I §2 the maximal abelian field at 2 is contained in the field generated by $\delta$ and the dyadic roots of unity. Since $\delta$ ramifies at $s\mid P$, this field is disjoint from the abelianization of the small linear $S_4$ factors, which is the product of the indicated odd cyclotomic fields. All groups are solvable.

Write $Y$ for the joint small image with the $T$ factors included, after the removals in §1. Its derived group $Y'$ is a subdirect product of $D'$ and $L=\prod_{t\in T} U_t$. Surjectivity to $L$ uses the simultaneous primitive theorem. The Goursat common quotient of these two projections of $Y'$ has **odd order**. Otherwise it is abelian as a quotient of $L$ and would admit a nonzero character of order two. Its pullbacks to $L$ and $D'$ are invariant under conjugation by the entire joint group, since this is true on $L$. Their commutator pairings therefore give
$$
            \sum_{t\in T'}\varepsilon_t\wedge\lambda_t=\delta\wedge\eta_0
                 \quad(T'\subset T,\quad \eta_0\in
                        \langle\chi_{-4},\chi_8\rangle).           \tag{3}
$$
The right side follows from R2073, I §2 on the actual dyadic group, since the other factors of $D'$ have no quadratic character. Contract with inertia at a fixed $s\mid P$. All $\lambda_t$ for small $t$ are unramified there, as is $\eta_0$, and $\delta$ is ramified. Hence $\eta_0$ is a sum of the small odd quadratic determinant characters, forcing $\eta_0=0$. The pairing then vanishes identically, impossible for a nonzero character on a group generated by commutators. This proves the claim.

In particular every character of order two of $Y'$ extends uniquely to $D'\times L$: restriction is an isomorphism on quadratic characters, since $Y'$ is the kernel of a map onto an odd abelian group (alternatively use the odd power map on the $L$ coordinate). Invariant characters extend invariantly by uniqueness. We obtain
$$
     \sum_{s\in I}\lambda_s\wedge\varepsilon_s=\delta\wedge\eta,
        \qquad I=\{s:s\mid P\}\cup T',\quad
        \eta\in\langle\chi_{-4},\chi_8\rangle .                     \tag{4}
$$
Here $T'$ may differ from that in (3). The left side is nonzero because the simultaneous derived image on all these nonsplit coordinates is the independent product of their norm-one groups. Thus $\eta\ne0$. The assertion about extension of characters can be seen explicitly by writing $L=L_2\times L_{\rm odd}$. Every $d\in D'$ has a companion in $L_{\rm odd}$ because the Goursat quotient is odd. Evaluation on such a pair is independent of the chosen companion and defines the desired character on $D'$.

## 3. Arithmetic consequence of the pairing

Fix $s\mid P$. For any distinct $t\in I$, evaluating (4) on a pair of inertia elements at $s,t$ gives
$$
                   \varepsilon_t(I_s)=\varepsilon_s(I_t)
$$
in additive notation, choosing the generators nontrivial on the respective ramified quadratic characters. These two entries must vanish. In fact, if both are nontrivial, $E[t]$ has an outer order-four inertia element at $s$. For $t\equiv1\bmod4$, the reverse ramification at $t$ forces defect four and ordinary reduction of invariant 1728, impossible since a nonsplit normalizer at such a prime with a stable line has square determinant (as in [the real quadratic relation proof](R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md)). All the fixed primes here are potentially good, since any true pole is at least $2\max S-1$. For $t\equiv3\bmod4$, anticommutation at $s$ gives $(s/t)=1$ by the real quadratic proof. If $t=3$ this first excludes wild 3-inertia at 3, since the compatible finite action on $E[s]$ would put an element of order three in the determinant-one normalizer of order $2(s+1)$. Hence for $t=3$ also the reverse ramification forces tame defect four. The same calculation at $t$ gives $(t/s)=1$, violating reciprocity.

Contraction with $I_s$ in (4) now gives $\varepsilon_s=\eta$. This proves the asserted list of two fields by oddness. Projecting (4) to the exterior square of the character space modulo the span of the $\lambda_t$, $t\in I$, shows that
$$
                    \delta\in\langle\eta,\lambda_t:t\in I\rangle.
$$
Indeed $\eta$ is still nonzero there, having purely dyadic conductor, and a zero exterior product of two vectors means dependence. These are legitimate vector calculations since evaluation of $G_{\mathbf Q}$ surjects onto the dual of the span of any finite list of quadratic characters.

In particular one of $\delta$ and $\xi=\delta\varepsilon_s$ has odd conductor and the other even conductor. Their signs at $-1$ are opposite, so one of the two applicable sign rows in R1947 always occurs. Both conductors after removing $s$ are $O(P/s)$ with an absolute implied constant. If $P/s\le s^{2-\epsilon}$ and $s$ tends to infinity, [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) gives integrality and
$$
                       h(J)\ll P\log^3(2P).
$$
On the other hand the simultaneous fixed-CM period comparison ([R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), (8)–(9)) gives $h(J)+1\gg P^{2-o(1)}$ for these same primes in the same fixed field. One may drop the bounded primes $\le37$ if present. This is impossible. This includes the single-prime case.

## 4. A three-part intersection must use the actual level-three quotient

A nonzero three-part common quotient yields a character $\chi$ of order three with a single conjugation sign. Indeed the large norm-one characters over $\mathbf F_3$ are a sum of one-dimensional spaces acted on by the outer signs. Taking the corresponding sign projectors, valid because the sign group is elementary abelian of exponent two, provides such a nonzero character. On the large side we thus have
$$
             \chi=\sum_{s\in S_1} b_s\theta_s\bigm|_{G_A},
                  \quad b_s\in\mathbf F_3^\times,\quad S_1\ne\varnothing ,
$$
where $3\mid s+1$ and $\theta_s$ denotes the actual rotation modulo cubes on $G_{K}$ for the *same* imaginary field $K$ at all $s\in S_1$. These are precisely the norm-one characters of order three upon restriction since $3\nmid s-1$.

Each $s\in S_1$ has defect 3 or 6. Otherwise a power of inertia of exponent the defect acts trivially on all complementary towers and still covers the rotations modulo cubes at $s$, by the actual inertia-index calculation. Commuting with complex conjugation then detects the indicated nonzero coefficient over $A$ while killing all other coordinates. In particular $v_s(J)$ is not a multiple of three. Hence $J$ is not a rational cube and the residual image at 3 is the full $\mathrm{GL}_2(\mathbf F_3)$ (the nonsplit alternative is the cubic parametrization of $X_{\rm ns}^+(3)$).

The higher layers at 3 can now be removed. Indeed in the actual small derived group the kernel at any successive step lies in the trace-zero matrices in $M_2(\mathbf F_3)$, since determinant is one. Its action by conjugation is that of the full residual group at 3. This trace-zero representation is irreducible of dimension three, as seen by one transvection Jordan block and interchange of axes. It has no quotient line, including one with a prescribed sign. Starting at the last level, the character must be zero on each such kernel. We already dropped the other higher layers in §1.

The residual small derived group is a subgroup of the product of the norm-one groups at the small odd nonsplit coordinates, the binary $A_3$ and the binary tetrahedral groups at the projective $S_4$ coordinates. The quaternion kernels on the last coordinates are harmless, being of order prime to three. Its image after dropping these kernels projects onto the full product of norm-one groups by simultaneous transitivity. A character to $\mathbf F_3$ is the sum of individual characters: on the kernel of this last projection extend it linearly from a subspace of the elementary three-group given by the binary $A_3$ and the $A_4/V_4$ coordinates. Subtracting such an extension leaves a character factoring through the full norm-one product. Project to the conjugation sign of $K$ again. The sign at a projective $S_4$ factor is the quadratic determinant, so the coordinate at 5 cannot contribute. A binary contribution requires $\delta=\chi_K$, and then complex conjugation at 2 is a transposition.

The coordinate at 3 must contribute. Indeed if it did not, all the nonsplit norm-one coordinates, including the large ones and the binary coordinate if it contributes, are independent even after a fixed primitive point at 11 by the attained-normalizer theorem. (At 2 the normalizer is $S_3$ and the required transposition is present.) A residual $S_4$ at 11 contributes nothing on fixing that vector: its point stabilizer has order two, by transitivity and the order $24\cdot10$ of the linear group. When 11 is itself a nonsplit coordinate, no additional point is to be fixed there. The resulting independence contradicts the nonzero large coefficient.

Consequently $K=\mathbf Q(\sqrt{-3})$. Writing $v$ for the order-three character from $\mathrm{PGL}_2(\mathbf F_3)=S_4\to S_4/V_4=S_3$ over $K$, and $\beta$ for the binary rotation when $\delta=\chi_K$, we have
$$
                  v+e\beta+\sum_{s\in S_2} b_s\theta_s=0
                      \quad\hbox{on }G_K.                         \tag{5}
$$
Here $e\in\mathbf F_3$ is zero when the binary sign differs, and $S_2$ adds some of the small odd nonsplit primes $s\ge5$, $s\equiv2\bmod3$ with the same field, to $S_1$, always with nonzero coefficients. We renormalized the coefficient at 3 to one. The identity holds over $K$ since the difference is trivial on $G_A$, hence factors through an abelian quotient of the rational Galois group, while conjugation negates it.

## 5. A true pole is impossible in (5)

Put $M=\prod_{s\in S_2}s$ and $n=3M\cdot 2^{\mathbf1_{e\ne0}}$. We prove integrality when $p=\max S_2$ is sufficiently large. At a true pole $\ell$ we have $\ell\ge2p-1$ and $M\mid-v_\ell(J)$. If $e\ne0$ the binary sign is unramified there, so the binary unipotent is trivial, giving the additional factor 2. Inertia lies in $G_K$, and (5) makes its projected action at 3 trivial in $S_4/V_4$. A nontrivial projective transvection at 3 would have order three and survive this quotient. Thus $n\mid-v_\ell(J)$.

Use at 3 the finite cuspidal type of regular character of order four on $\mathbf F_9^\times/\mathbf F_3^\times$. This is the two-dimensional standard representation of $S_3$ inflated through $S_4/V_4$. Indeed this is the unique degree-two irreducible of $S_4$ and the regular cuspidal has that dimension. Its local root number is $-\theta(i)=+1$, since the trace-zero line has order two in the torus of order four. At $s\in S_2$ choose principal characters $\alpha_s^2\ne1$ with
$$
                          \prod\alpha_s(-1)=-1.
$$
The [prescribed-type theorem](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md) with $R=3$, principal product $M$ and trivial extra Dirichlet twist gives *for each such choice* a newform of exact level $(3M)^2$ and trivial character of these types with nonzero central value. At 2, if needed, use the unramified old vector projecting to the Steinberg constituent of the permutation representation, as in the odd first-failure theorem.

The local $S_3$ at 3 has two nontrivial rotation lines, and an upper transvection projects to a generator of that very rotation group. Thus precisely **one** of the two lines has nonzero first coefficient at the specified cusp. The other coefficient vanishes identically, in characteristic zero as well as modulo the pole. At 2 the upper transvection acts by a reflection and both nontrivial colour lines give nonzero coefficients. At each $s\in S_2$ take the nontrivial cubic torus weight prescribed by (5), with the orientation chosen so the product tensor uses the surviving line at 3. The sum with its reflection is invariant under the actual group by (5). Only its first tensor contributes to the first Fourier coefficient.

Here one can choose the $\alpha_s$ to make all these contributions units at once. In the same notation as the odd first-failure proof let
$$
             F_s(u)=\sum_{x^2=d_s+u}\kappa_s([x+\tau_s])\zeta_s^x .
$$
Every individual summand on a nonempty fibre gives a nonzero total: a two-term cancellation would give an element of order $s$ having order dividing six. Its support has size $(s+1)/2$, so $F_s$ is not in the span of the trivial and quadratic characters. Thus on every factor but the largest choose a regular principal character with nonzero coefficient. The parity at the largest factor is now prescribed. If all regular coefficients of that parity vanished, the corresponding parity projection would be a linear combination of the trivial and quadratic characters. The two empty rows of R2059 §2 (one for each quadratic sign, with $d_p\pm u$ both nonsquare) force this combination to be zero, but a mixed row with $d_p+u$ a nonzero square and $d_p-u$ nonsquare gives a nonzero value. These rows exist for $p$ large by the same elementary quadratic sums and cubic Hasse bound used there.

With this choice the averaged pullback to the projective full marking has an integral lattice with a unit first coefficient by the argument of the real quadratic relation theorem §4. The levels at 3 and at 2 cause no exceptional denominators since $\ell>p+1$. Kato, Manin–Drinfeld and the actual rational averaging give the zero integral from the marked cusp, impossible at $q_E^{1/n}$ of valuation at least one. This proves the claim.

For the integral case note the advantage of the level-three coefficient calculation: at the actual complex cusp too, **one tensor survives, with no cancellation** between the two orientations. With $K=\mathbf Q(\sqrt{-3})$, R2065 (8) gives the lower bound $1+h(J)\gg M^{2-o(1)}$, since the omitted factors at most 37 have bounded product. This leaves a precise composite-level upper-height target.
