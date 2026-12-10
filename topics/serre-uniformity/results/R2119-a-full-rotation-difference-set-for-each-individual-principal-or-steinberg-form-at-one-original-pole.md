# A full rotation difference set for each individual principal or Steinberg form at one original pole

**Proved.** Suppose $E/\mathbf Q$ is non-CM with an actual nonsplit-normalizer prime $p>37$ and $J=j(E)\notin\mathbf Z$. Use $T$ of order $n=p+1$, $K,L,F,\delta,e$ and the two markings of [the individual projection theorem](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md). Prescribe any normalized weight-two newform $f$ of trivial nebentypus, spherical at two for $e=0$ or of finite sign type for $e=1$, unramified outside $2,p$, of one of these local types at $p$:

* a regular principal series of conductor exponent two,
* Steinberg or an unramified twist, of exponent one,
* the twist of Steinberg by a tamely ramified quadratic character, of exponent two.

Use any specified coefficient embedding $\iota$ giving the form in question. Let $S_f\subset\widehat T$ be the support of the original marked point on this coordinate in $A_f^{\delta^e}(L)\otimes_{\mathcal O_f,\iota}\mathbf C$. More precisely take the image of the rational span of all componentwise degree-zero divisors on the original marked fibre, followed by the indicated Hecke projection, descent and twist, retaining all deck coordinates. Then
$$
                          S_f S_f^{-1}=\widehat T .                    \tag{1}
$$
This is a statement about **one form and one embedding at a time**. There is no simultaneous Galois averaging over different forms. All the weights come from actual algebraic points over the one projective field after the indicated twist.

For any divisor $d\mid n$, even after restriction to the subgroup of $T$ of order $d$, the number $r_d$ of distinct restricted characters satisfies
$$
                        r_d(r_d+1)/2\ge d.                           \tag{2}
$$
In particular if $b_n=(\sqrt{8n+1}-1)/2$, for the single factor over the single real-embedded field $F$ one has
$$
 \operatorname{rank}A_f^{\delta^e}(F),\quad
 \operatorname{ord}_{s=1} L(A_f^{\delta^e}/F,s)
       \ \ge\ [\mathbf Q(f):\mathbf Q]\,(b_n-2)/2.                  \tag{3}
$$
Only nonquadratic rotations are counted. For example the rank of $J_0(p)(F)$ is at least $g(X_0(p))(b_n-2)/2$. Each character of order greater than two in $S_f$ gives an actual zero $L(f_K,\nu\,\delta^e|_{G_K},1)=0$. These assertions require no nontriple contact, no control of the local root numbers, and no height hypothesis besides a true pole.

## 1. The leading functional on the integral local type

Take any prime $q$ at a pole. The Tate congruence gives $q\equiv\pm1\bmod p$, hence $q\ge2p-1$ and $q\nmid 2|\mathrm{PGL}_2(\mathbf F_p)|$. Put $N=2^e p$. Work on the compactified projective basis curve $Y$ used in the individual projection theorem, with the alternating two-mark for $e=1$. Its geometric components have cusp width $N$. Indeed modulo $p$ a translation must vanish to become scalar and modulo two its exponent must be even to preserve the alternating orientation when imposed. Use a lift $P$ of the original invariant and its specialized cusp $c_0$, viewed also as the characteristic-zero cusp over an unramified extension at $q$. The map to the $j$-line and cusp divisor have good integral models here. The point is in this residue disk because $j(P)$ has a pole. One can make the choices after a finite local extension throughout.

For the specified form let $V$ denote its space in the holomorphic differentials, at an embedding in $\overline{\mathbf Q}_q$ extending the algebraic coefficient embedding. It is the finite type at $p$ tensored by the binary sign when present. This is the full type, with multiplicity one, by adelic multiplicity one at the specified unramified Hecke system and the single local invariant lines away from $p$. At $p$ these are, respectively, the principal induction from the ratio character on the Borel, the Steinberg representation, and its determinant-quadratic twist. For the last case restriction of the local quadratic twist to the maximal compact gives that finite twist. See [the individual theorem, §§2–3](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md) for the level and the disconnected model.

Use the saturated lattice of regular differentials in $V$ on the smooth model over a sufficiently large local coefficient ring. The evaluation at $c_0$ of the leading coefficient in a smooth local parameter has **nonzero** reduction on this lattice. We spell this out because a noncusp base-point count need not detect a cusp. By a change of marking take the standard cusp at infinity on a complex component. With $\tau$ the upper half-plane parameter, $z=\exp(2\pi i\tau/N)$, the normalized pullback
$$
                   \sum_{m\ge1}a_m(f) z^{m-1}\,dz,\qquad a_1(f)=1,     \tag{4}
$$
occurs there. Use the cyclic quotient by the vertical $N$-line as source of the chain and transport back by its dual, continuing horizontally by the primes for which the conductor exponent is two. The source parameter is $\tau/N$ and the cyclic kernel in that source is the horizontal subgroup of order $4^e p^a$, with $a$ the conductor exponent at $p$. For $a=1$ there is no last horizontal $p$-step. This gives (4) by pulling back the differential at infinity on $X_0(4^e p^a)$.

Here one first uses the full binary basis if $e=1$. The vector is invariant under the alternating subgroup by its sign type, hence descends. This descent preserves integrality since $q\nmid6$. The normalized differential on $X_0(4^e p^a)$ is integral at $q$: all coefficients are integral at infinity and the good special fibre is geometrically irreducible, so a vertical pole would contradict that expansion. The cyclic marking maps extend on the prime-to-$q$ models (or pull back differentials via the good Néron models of the Jacobians). The analytic parameter $z$ is the usual Tate cusp parameter up to a root of unity, and the widths before and after the indicated descent are both $N$. This proves the nonzero assertion at every cusp by transitivity.

Let $U$ be the order-$p$ subgroup of the cusp stabilizer at $p$. It acts faithfully on the tangent line through a nontrivial additive character of $\mathbf F_p$ by the translation formula for $z$. Denote the resulting nonzero residue functional by $w\in\overline V^\vee$; it is an eigenvector for $U$ of nontrivial character. Since $q$ does not divide the group order, the reduction of the finite type is semisimple and identical to the indicated induction or (twisted) augmentation model in residue characteristic. For instance the integral group algebra splits after adjoining roots of unity of order the group exponent, with ordinary primitive central idempotents integral and the same irreducible dimensions in this prime-to-order characteristic. Thus the choice of saturated lattice makes no change to that model.

## 2. The leading support is actual

Let $b$ be the valuation of the parameter of $P$ centered at $c_0$. It equals $-v_qJ/N$ by the Tate expansion, so $b\ge1/2>1/(q-1)$ since $p\mid v_qJ$ and $q\ge2p-1$. Dividing the logarithm of $[P-c_0]$ evaluated on this lattice by that parameter and reducing gives exactly $w$: all terms of higher degree $i$ satisfy $(i-1)b>v_q(i)$.

We justify that the rotation support of this residue vector is contained in $S_f$, allowing inversion of conventions. Center $P$ by subtracting the average of its marked fibre on its own geometric component. In the logarithm at $f$ this has the same value as $[P-c_0]$. Indeed average $[P-c_0]$ over the component-preserving deck group. The average vanishes in this type since the group contains $\mathrm{PSL}_2(\mathbf F_p)$, which has no invariants on any of the listed types. All cusps on a component give the same class modulo torsion in this subtraction by the Manin–Drinfeld theorem on congruence curves (V. Drinfeld, *Two theorems on modular curves*, 1973).

Use the projective basis identifying the actual rotation action on $P$ with $T$ inside the deck group, so that for an arithmetic lift of $t\in T$ the centered point is sent to the deck translate by $t$, or its inverse according to convention, with the possible additional change of binary orientation. The latter is removed exactly by the $\delta^e$ twist. The equality uses the starting point and its component average. It does not identify left and right multiplication on the entire fibre. Hence if a weight is absent on the original arithmetic span at $f$, the corresponding sum of deck translates of this one centered point is zero there. Pairing with all differentials in $V$ gives zero, by functoriality of abelian logarithms under the Hecke and deck maps. One may extend the fixed algebraic embedding to the compositum with the character field for this implication. After dividing by the parameter of $P$, the same sum acts on the residue functional $w$, since deck operations preserve the saturated lattice. The projectors have denominators dividing $n$, a unit at $q$, and distinct characters stay distinct under reduction. Thus every detected weight of $w$ occurs as asserted. The actual support is stable under inversion by the dihedral action.

## 3. A product on the projective line

We work over the algebraic closure of the residue field. Choose coordinates on $\mathbf P^1(\mathbf F_p)$ so that $U$ acts by translations with fixed point $\infty$ and an outer reflection $s$ of the nonsplit torus normalizer fixing $\infty$ acts by $x\mapsto-x$. Indeed the torus acts regularly on the lines, so there is exactly one such outer element. It is an affine involution of slope $-1$ and a translation of the origin removes the constant term.

For principal series realize the same finite type in both models
$$
         \operatorname{Ind}_{B}^{G_p}\alpha,\qquad
         \operatorname{Ind}_{B}^{G_p}\alpha^{-1},\qquad
         G_p=\mathrm{PGL}_2(\mathbf F_p).
$$
Here $B$ is the affine Borel at $\infty$ and the character reads the diagonal ratio. The models are isomorphic by the ordinary finite principal series intertwining (or equality of their induced characters by interchanging the two eigenlines at split regular elements). Semisimplicity in prime-to-order characteristic preserves this isomorphism. In the Steinberg cases use the augmentation summand in the corresponding two induced modules for $\alpha=1$ or the quadratic character; in the latter case twist the permutation model by determinant square class. These realizations also apply to the dual.

Evaluate vectors as sections of the homogeneous one-dimensional fibres over the projective line. The two fibre characters are reciprocal, so multiplication at each line is an equivariant bilinear map from the two models to functions on the lines. Choose dual trivializations at zero and transport them by translations to the affine chart. In both models the image of $w$ is, up to a nonzero scalar, the **same** additive character $\psi(x)$ on the affine chart and zero at infinity. In fact translations act freely and transitively on the affine chart, trivially on the fibre over infinity, and the nontrivial $U$-eigenspace for a fixed character has dimension one. This description is unchanged on the augmentation summand.

Leave the first image unchanged and apply $s$ to the second. This replaces $\psi(x)$ by a nonzero scalar times $\psi(-x)$, since $s$ inverts translations. On multiplying, the result is a nonzero multiple of
$$
                  \mathbf 1_{\mathbf P^1}-\mathbf 1_{\{\infty\}} .
$$
On the regular $T$-set this function has **every** Fourier coefficient nonzero. At the trivial character the sum is $p\ne0$ in residue characteristic, and elsewhere it is minus a root of unity. On the other hand $s$ inverts $T$, so by equivariance this product has support contained in the differences of the weights of $w$. Section 2 proves (1).

## 4. Rank and order

Restriction to the subgroup of order $d$ maps $\widehat T$ onto its character group. The restricted set remains inverse-stable with full difference set. Thus its **products** also fill the group and there are at most $r_d(r_d+1)/2$ unordered products. This proves (2). Discarding the two possible self-inverse characters and identifying inverses gives at least $(b_n-2)/2$ nonquadratic pairs for the specified embedding. Each such pair contributes to $c$-invariants, where $c$ is complex conjugation fixing the selected neighbour. The argument works for every coefficient embedding and on the same extension. It gives the algebraic inequality in (3). The analytic one follows by [the point implication and induction argument](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md), since each pair contributes a vanishing Rankin factor to the permutation product over $F$, with all other factors holomorphic. In particular a Steinberg quadratic twist is non-CM, by its monodromy. Taking all the rational orbits at prime level once proves the asserted bound on $J_0(p)$. Nothing in the argument forces an arbitrarily prescribed individual weight at this same $f$.
