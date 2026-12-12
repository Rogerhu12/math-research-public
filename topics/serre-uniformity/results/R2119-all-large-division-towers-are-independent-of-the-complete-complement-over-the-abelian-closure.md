# All large division towers are independent of the complete complementary tower over the abelian closure

**Theorem (proved).** There exists an absolute $B$ with the following property. Let $E/\mathbf Q$ be non-CM, and suppose $\bar\rho_{E,p}$ fails to be surjective for some $p>B$. Put $A=\mathbf Q^{\rm ab}$, $L_0=\mathbf Q(E[t^\infty]:t\le37)$ with $t$ prime, and $L_s=\mathbf Q(E[s^\infty])$ for primes $s>37$. Then restriction gives an isomorphism
$$
 \operatorname{Gal}\big(A(E_{\rm tors})/A\big)
       \ \simeq\ \operatorname{Gal}(AL_0/A)\times
                          \prod_{s>37}\operatorname{Gal}(AL_s/A).   \tag{1}
$$
In particular each such tower has only abelian intersection over $\mathbf Q$ with the compositum of **all** other towers. There is no condition on the denominator of $j(E)$, on the number of nonsurjective primes, or on the relations among their Cartan fields. The factor at the small primes in (1) is one joint group.

## 1. The reductions and the common lower bound

Suppose the conclusion fails for a sequence with $p\to\infty$. We may use [simultaneous transitivity at every order](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md) and [joint independence of the large towers over the abelian closure](R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md). The full-image primes $s>37$ split off even with all the other factors present. Indeed their special-linear groups over $A$ are perfect with only simple quotient $\mathrm{PSL}_2(\mathbf F_s)$, absent from the other groups' composition factors at every finite level. This uses the group orders at primes at most 37 and the solvability of the other exceptional factors. By finite projections and Goursat it therefore suffices to exclude a nontrivial common quotient of the large exceptional product and $\operatorname{Gal}(AL_0/A)$.

Every exceptional prime $s>37$ occurring along the sequence tends to infinity, in the sense that the least such prime does. For each fixed $s$ its nonsplit normalizer curve has genus greater than one. For example its geometric index is $s(s-1)/2$, every cusp has width $s$, and the numbers of elliptic fixed cosets of orders two and three are bounded by $2(s+1)$ and $s+1$ respectively, using the centralizer orders in $\mathrm{PGL}_2(\mathbf F_s)$ and the full coset action. The determinant-square subgroup is transitive on these cosets, so the same counts work in the geometric genus formula. This already gives genus greater than one for $s\ge41$. By Faltings' theorem there are only finitely many corresponding rational invariants. Serre's open image theorem bounds the exceptional primes on this finite non-CM set, uniformly under quadratic twists by the projective criterion. This proves the assertion for any fixed finite collection.

Now use [the two-character reduction, §§1–5](R2119-the-two-possible-common-characters-with-the-full-small-division-towers.md). Any common quotient supplies, on a subsequence, one of the two prime-order characters described there with nonempty support among the large primes. Let $P$ be the product of its large supporting primes. In each case these primes have one common Cartan field $K$ in the fixed list
$$
            \mathbf Q(i),\qquad \mathbf Q(\sqrt{-2}),\qquad
                                   \mathbf Q(\sqrt{-3}).
$$
In particular $P\to\infty$. Whenever $J=j(E)$ is integral, [the simultaneous principal-CM comparison, (8)–(9)](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) gives
$$
                 1+h(J)\gg P^2\big/\prod_{s\mid P}\gcd(12,s+1)^2
                                =P^{2-o(1)} .                      \tag{2}
$$
This is the comparison on the same original invariant using the product of the levels. A maximum of single-prime estimates would not give (2).

## 2. Exclusion of the quadratic character

Write $\delta$ for the sign on $E[2]$ and $\varepsilon$ for the common outer character of the large support. By §3 of the reduction, the dyadic component of $\delta$ is trivial or $\varepsilon$, which is odd of conductor 4 or 8. Its conductor off $P$ is absolutely bounded. Take $a=0$ or $1$ and put
$$
                     \omega=\delta\varepsilon^a .
$$
Choose $a$ so that $(-1)^{\mathbf1_{2\mid\operatorname{cond}\omega}}=\delta(-1)$. This is possible since the two choices interchange odd and even conductors. Use the full projective marking $n=2P$ and the subgroup $H=S_3\times\prod_{s\mid P}N_s$ with character $\xi$ the binary sign times the outer sign to exponent $a$ at **one** chosen supporting prime, and trivial on the remaining factors. On the actual image this is $\omega$.

At each odd place prescribe a regular principal type $\pi_{\mu_s}$ whose parity is the indicated local outer sign, thus $\mu(-1)=(-1)^a$ for $\mu=\prod\mu_s$. Require $\mu_s^4\ne1$. Each $s\equiv3\bmod4$ by the reduction, so regularity already implies this last condition. At 2 use the binary sign. The product condition (1) of [the binary multiplicity theorem](R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types.md) holds because $\mu(-1)\omega(-1)=\delta(-1)$. The conductor $D_0$ left after removing the primes of $P$ is bounded. For each such choice at least
$$
                        t\gg \sqrt P/\log^2(2P)                    \tag{3}
$$
systems have nonzero actual twisted central value, using only the elementary part of that theorem.

First, $J$ is integral. At any true pole $\ell$ the residue characteristic exceeds every $s+1$ and $P\mid-v_\ell(J)$. Choose the local types giving a unit projection of the required $\xi$-line at the actual cusp, by [the local coefficient calculation for either outer sign, §1](R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md). All supporting primes are sufficiently large. At 2 the sign is the nontrivial unipotent frequency itself. The same signed averaging argument as in §3 there now applies to any one of the forms in (3). In detail the $\xi$-weighted sum of each translated Abel image is in the $\omega$-part and is torsion by Kato, and the cusp sum is torsion by Manin–Drinfeld. The normalized translates of the newform give an integral lattice with the first-coefficient functional on the tensor of the local primitive lines, so the signed average can have unit first coefficient. The binary factor has order prime to $\ell$ and is already the whole local type. Even if the pole order is odd the Tate parameter of the marking has valuation at least $1/2$, which is strictly greater than $1/(\ell-1)$. Its integral cannot be zero. This proves integrality.

Now at the actual complex cusp choose the types again. At each $s$ the trivial torus weight version of [the quantitative local coefficient bound, §2](R2119-many-central-values-and-a-large-first-coefficient-at-the-actual-ternary-rotation-cusp.md) gives an overlap of unit vectors $\gg s^{-1/2}$ for the specified parity (also [R1947 §1](R1947-short-integral-hecke-operators-and-near-linear-original-height.md)). These choices are independent at distinct primes. Thus the squared overlap in (1) of [the short correspondence theorem](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md) is $\ge P^{-1-o(1)}$. That theorem with (3) gives
$$
                     h(J)=\log^+|J|\ll P^{3/2+o(1)},
$$
contrary to (2). In fact the stronger multiplicity bound would give $P^{1+o(1)}$ here.

## 3. Exclusion of the cubic character

By §§4–5 of the reduction, now $K=\mathbf Q(\sqrt{-3})$ and $J$ is already integral. Take the set of nonsplit primes in (5) there, of product $M$, including the indicated extra primes at most 37. Thus $P\mid M$ and $M/P$ is bounded. Take $n=3M$ or $6M$ according to the occurrence of the binary rotation. We may use the actual projective image for $H$ and the trivial character for $\xi$. The prescribed tensor consists of the finite cuspidal standard representation of $S_4/V_4$ at 3, the regular principal pairs at $M$, and, if needed, the standard representation at 2 from an unramified form.

At the actual cusp the reflected pair of tensors in that proof gives an invariant vector. Indeed the rotation character product is trivial on $G_K$, and a common complex conjugation exchanges the two vectors. Exactly one summand contributes at the primitive frequency at 3. By [the ternary multiplicity and quantitative overlap theorem, (1) and (5)](R2119-many-central-values-and-a-large-first-coefficient-at-the-actual-ternary-rotation-cusp.md), we can take one tuple of principal types with product parity negative, such that the squared overlap is at least $M^{-1-o(1)}$ and at least $\gg\sqrt M/\log^2(2M)$ distinct systems at those very types have nonzero central value. A larger invariant subspace can only increase the squared norm of the orthogonal projection. Apply the short correspondence theorem to get
$$
                          h(J)\ll M^{3/2+o(1)} ,
$$
again contradicting (2). It is important here that this correspondence permits a spherical form at 2 and removes all cusp contributions using the ternary cuspidal type alone.

Both alternatives have been eliminated. Compactness gives (1) from the finite projections. Any common subfield over $\mathbf Q$ of a factor with the complete complementary field is contained in $A$ by (1), proving the final intersection assertion.

This theorem does not show that the single large exceptional prime is impossible. It forces such a prime to retain its whole image over $A$ even after adjoining all complementary division towers.
