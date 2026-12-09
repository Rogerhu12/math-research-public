# Fields of bounded sums on the entire attained Cartan modulus and wild ring class rank at integral invariants

Status: proved. Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM with rational discriminant $\Delta$. Take a nonempty finite set of distinct actual nonsplit-normalizer primes $p_i>37$, with attained normalizer depths $h_i\ge1$. Put $N=\prod_i p_i^{h_i}$, and let $\epsilon\in\{-1,1\}$ be congruent to $N\bmod6$. All the primitive cyclic order-$N$ subgroups $U\subset E[N]$ give true eta-normalized points

$$
             Y_U\in B_N(D),\quad B_N:y^2=x^3-1728\Delta^\epsilon ,

$$
where $D$ is the compositum of the projective fields at the indicated prime powers. Their Galois action carries $Y_U$ to $Y_{gU}$. These are the points of [the whole modulus construction, §1](R2119-a-uniform-square-root-rank-from-one-genuine-pole-at-the-entire-cartan-modulus.md). Only the algebraic construction and the pure inertia subgroups in that section are used. The invariant $j(E)$ can be any rational non-CM invariant.

**Theorem.** Fix $r\ge1$, nonzero integer coefficients $a_1,\ldots,a_r$, and $\delta>0$. Suppose $r<\min_{p\mid N}p$. For any $r$ different primitive cyclic subgroups $U_i$, the actual point $Z=\sum_i[a_i]Y_{U_i}$ satisfies

$$
               [\mathbf Q(Z):\mathbf Q]\gg_{r,\mathbf a,\delta} N^{1-\delta}.       \tag{1}

$$
The identity has coordinate field $\mathbf Q$. In particular these sums are non-torsion for all sufficiently large $N$, with a threshold uniform in the curve, the rotation fields, the number of primes and the individual attained depths. Every fixed $r\le40$ is admissible at every such modulus. The restriction bounds the length, not the number of prime-power factors of $N$. For one prime $P=p^j$ the geometric argument does not assume that pairwise cyclic isogeny degrees between different quotients are $P^2$; these degrees can be much smaller.

For one such $P=p^j$ let $K$ be its rotation field and $d=(12,p+1)/2$. There is an absolute $P_0$ such that for every attained $P>P_0$ with $j\ge2$,

$$
 \operatorname{rank}B_P(H_{p^j}(K))-\operatorname{rank}B_P(H_{p^{j-1}}(K))
                          \ \ge\ \varphi(p^{j-1}).                               \tag{2}

$$
Here $H_{p^j}(K)$ is the prescribed ring class field. The assertion also holds in the fixed index-two subfields $L_j\supset L_{j-1}$ when $K=\mathbf Q(\sqrt{-3})$. At $j=1,p>P_0$ a nontrivial rotation occurs in the conductor-$p$ trace; the Hilbert-class alternative of the ring class trace theorem is unchanged. Thus the [nonintegral ring class rank theorem](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md) extends to integral $j(E)$ at all sufficiently large prime powers, with no height threshold. No effectiveness of $P_0$ is claimed. For the nonintegral case the earlier theorem applies also below this threshold.

## 1. Orbit sizes at the specified levels and uniform torsion

For $P_i=p_i^{h_i}$, primitive vectors over $\mathbf Z/P_i$ correspond to units in the unramified quadratic order modulo $P_i$. Hence the full projective Cartan acts simply transitively on primitive lines. In the actual Galois group there is a subgroup on the $i$-th projective slot alone of order at least

$$
                       p_i^{h_i-1}(p_i+1)/9.

$$
Indeed own projective inertia contains the full wild subgroup and has residual index dividing three in the nonsplit rotations. At every other slot inertia at $p_i$ has common projective exponent at most three, because the original curve is potentially good there with finite tame geometric inertia of order $1,2,3,4,6$, in residual characteristic greater than three. Raising an own-inertia generator by that **actual** exponent (one, two, or three) preserves its wild part and loses at most another factor of three. This is the pure inertia argument in the whole modulus theorem cited above, based on [the full-depth inertia theorem](R2118-full-depth-inertia-and-principal-ideals.md). The prime-power subgroups in different slots commute and form a direct product in the actual compositum. Thus the orbit of **any** fixed $N$-line has size at least $N/9^{\omega(N)}$. Individual quotient invariants are distinct: if two targets are isomorphic, the two maps in the same rank-one geometric Hom group of degree $N$ differ by sign. For each $\eta>0$, $9^{\omega(N)}\ll_\eta N^\eta$, by separating the finitely many primes with $p^\eta<9$.

The exponent of $B_N(D)_{\rm tors}$ divides $720$. To see the uniformity in the number of slots, put $M=\mathbf Q(\sqrt{-3})$ and $G=\operatorname{Gal}(DM/\mathbf Q)$. The projections of a single complex conjugation $c$ are reflections in every dihedral factor since all rotation fields are imaginary. For every $g\in G$, its square is a rotation in each slot and is trivial on $M$. Hence $c g^2 c^{-1}=g^{-2}$ and $g^4$ lies in the commutator subgroup. In particular the abelianization has exponent dividing four, even for entangled slots. For each $\ell\ge5$, $B_N[\ell]$ is irreducible over $\mathbf Q$. The two horizontal CM kernels when $\ell$ splits are interchanged by conjugation, while a nonhorizontal quotient has CM order of conductor $\ell$ and invariant of degree $(\ell-(\frac{-3}{\ell}))/3>1$. Therefore a nonzero $\ell$-point over the normal field $DM$ supplies the whole $\ell$-module and the $\ell$-th roots of unity, requiring $\ell-1\mid4$. Only $\ell=5$ is possible in this range. Over $DM$ every CM endomorphism is defined. As $2,5$ are inert in $M$, an exact-order $\ell^b$ point for these primes generates the full $\ell^b$-torsion over the CM order, hence $\mu_{\ell^b}\subset DM$. Thus $b\le4$ at two and $b\le1$ at five. At three a point of order $3^b$ generates at least the full $3^{b-1}$-torsion by the ramified quadratic DVR, and $\mu_{3^{b-1}}\subset DM$ forces $b\le2$. This proves the claim. All torsion points concerned consequently have bounded coordinate degree over $\mathbf Q$, for example at most $720^2$. This argument only needs dihedral fields and rational Mordell twists, not a rank estimate.

## 2. Retaining the common source in a moving modular block

Use $B_1:y^2=x^3+1$ and $f=-1728x^3$. One common change of coordinates of degree at most six transports every $Y_U$ to $P_U$ with $f(P_U)=j(E/U)$ and transports $Z$ to $z$. Use precisely the algebraic family

$$
      V_z=f^r\{(P_i)\in B_1^r:\ \sum_i[a_i]P_i=z\}\ \cap Y(1)^r .

$$
At least $N/(6\cdot9^{\omega(N)}[\mathbf Q(Z):\mathbf Q])$ different target tuples conjugated over the common coordinate field lie on one fiber. Each has the same source $j(E)$. Choose a single lift $\tau_0$ in the standard fundamental domain for that source. Every entry $\tau_i$ of a target tuple of fundamental lifts is $A_i\tau_0$ for an integral positive-determinant matrix of determinant $N$ and height $\ll N^{10}$, by Habegger–Pila, Compositio 148 (2012), Lemma 5.2.

We recall the exact reduction in the [bounded-sum theorem, §1](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md). Apply Habegger–Pila, ENS 49 (2016), Corollary 7.2 to the definable family with parameters $\tau_0,z$, rational points in the matrix coordinates of height $\ll N^{10}$, and output $(\tau_i)$ such that $\tau_i=A_i\tau_0$ and $(j(\tau_i))\in V_z$. If the number of distinct conjugate outputs exceeds $C_{r,\mathbf a,\eta}N^{10\eta}$, an arc through one of those actual outputs has semialgebraic matrix projection and nonconstant output. Since the parameter $\tau_0$ is fixed this output is itself semialgebraic; its real analytic interior has algebraic continuation in the analytic preimage of $V_z$. The modular Ax–Lindemann theorem, Pila, Annals 173 (2011), Theorem 6.8, places the tuple in a positive-dimensional weakly special subvariety of $V_z$. The statements, the actual-endpoint condition, and the continuation at the endpoint are exactly the same as in the cited bounded-sum theorem. Here the determinant in the height estimate is the actual cyclic degree $N$.

We give the all-level replacement for its residual tree argument. Hold all but one moving block at the actual coordinates and write the remaining block $j(g_i\tau)$ for $g_i\in\mathrm{GL}_2^+(\mathbf Q)$. At the actual point choose $\tau_*$ lifting a parameter on this block. There are $s_i\in\mathrm{SL}_2(\mathbf Z)$ such that $s_i g_i\tau_* = A_i\tau_0$. Select one index $i_0$ in the block and put $h=g_{i_0}^{-1}s_{i_0}^{-1}A_{i_0}$, so $h\tau_0=\tau_*$. For every other index, $A_i^{-1}s_i g_i h$ fixes the very same $\tau_0$. A non-CM elliptic parameter in the upper half-plane has trivial stabilizer in $\mathrm{PGL}_2^+(\mathbf Q)$: a non-scalar stabilizer would give a rational quadratic equation with a nonreal root. Hence $s_i g_i h=A_i$ projectively for **all** indices of this block. After the rational reparametrization, its moving functions are exactly $j(A_i\tau)$ from an actual single star at level $N$. This argument preserves intersections when two kernels agree in their reductions at some prime, or even to deep proper prime-power levels. It uses neither a guessed common center from the extremal pairwise distances nor a degree-$N^2$ hypothesis.

The primitive index-$N$ matrices yield the usual cyclic neighbors indexed by lines over $\mathbf Z/N$; explicitly the affine ones are $j((\tau+b)/N)$, $b\bmod N$. The block labels are distinct. For each $p\mid N$ choose an unused direction in $\mathbf P^1(\mathbf F_p)$ among the reductions of the labels of this block. The inequality $r<p$ ensures one exists. A common integral change of basis at the center makes the omitted direction the infinity direction at each such $p$: use transitivity at each individual prime, the Chinese remainder theorem and the surjectivity of $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf Z/\operatorname{rad}(N))$, equivalently generation by elementary matrices on the product of the prime fields. Every label is then in the simultaneous affine chart and the parameters $b_i\bmod N$ are distinct. Indeed a primitive row outside infinity modulo every $p$ has a unit second coordinate over $\mathbf Z/N$ and admits a unique affine representative. All functions at this single cusp have leading terms $\zeta_N^{-b_i}q^{-1/N}$.

Choose a component of the finite preimage of this block on which the group sum is fixed; it dominates the varying curve, because the whole curve lies in the finite image defining $V_z$. On a common branch at the cusp all moving lifts tend to the identity; the other lifts are constant. Their small elliptic logarithms therefore have identically zero weighted sum after removal of the constants. Since $f$ has its only pole of order six at that identity, their first coefficients, times a common nonzero factor, give the relation

$$
                       \sum_{i\ {\rm moving}}a_i\xi_i\zeta_N^{6^{-1}b_i}=0,
                              \qquad \xi_i\in\mu_6 .                           \tag{3}

$$
The inverse of six is taken modulo $N$. Using one branch of the finite component preserves the common $q^{1/(6N)}$ parameter, even when some $b_i$'s coincide at proper divisors of $N$.

No relation (3) exists. For a prime power $p^h$ the cyclotomic polynomial
$\Phi_{p^h}(X)=\sum_{j=0}^{p-1}X^{j p^{h-1}}$ is irreducible over $\mathbf Q(\mu_6)$. A polynomial of degree $<p^h$ divisible by it has in each congruence class of exponents modulo $p^{h-1}$ a full constant string of $p$ coefficients: the quotient has degree $<p^{h-1}$. Consequently any set of fewer than $p$ distinct powers of a primitive $p^h$-th root is linearly independent over $\mathbf Q(\mu_6)$. For different prime-power factors the cyclotomic extensions are linearly disjoint in their simultaneous compositum over $\mathbf Q(\mu_6)$, as follows from the multiplicativity of Euler's totient at these mutually coprime conductors. At each factor gather the distinct powers present in the proposed sum; there are at most $r<p$, although the same power may occur in several different product monomials. Extend each independent set to a basis. The products of these bases are independent in the composite field. Distinct $b_i\bmod N$ give distinct product monomials by CRT (with unit multipliers in the local exponents), proving the claim.

Thus the actual number of outputs is at most $C_{r,\mathbf a,\eta}N^{10\eta}$. Combining this with §1 and choosing the two exponent losses to total at most $\delta$ proves (1). No constant is being chosen individually for each local depth or original prime. The torsion assertion follows from the uniform exponent already proved.

## 3. Actual conductor and rank consumers

At one attained $P=p^j$ the full rotations $C$ act regularly, with $|C|=(p+1)p^{j-1}$. This follows by combining the full residual torus with the full wild subgroup. Set $m=d$, or set $m=6$ for $K=M$. With $C[m]$ the subgroup of order $m$, form $Z_m=\sum_{u\in C[m]}uY$; this is a point over $D_j^{C[m]}\subset H_{p^j}(K)$ by the full-depth principal-ideal theorem in [the ring class trace theorem, §1](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md). The inclusion uses the character of the actual normalizer representation, not a condition on denominators, and holds also for integral $j(E)$. For $M$ its $m=6$ field is exactly $L_j$, by the cyclic ring-class formula.

If $j\ge2$, choose a generator $v$ of the unique order-$p$ rotation. The point $(1-v)Z_m$ has $2m\le12$ distinct original labels with coefficients $\pm1$, as $p\nmid m$. By (1) and §1 it is non-torsion above an absolute bound on $P$ (take $\delta=1/2$ and the finitely many patterns). Therefore some character in the orbit of $Z_m$ is nontrivial on the order-$p$ subgroup; its order contains the complete $p^{j-1}$. A rational orbit of these characters has cardinality at least $\varphi(p^{j-1})$. It does contribute to the rank difference in (2): the full own wild inertia $\mathbf Z_p$ quotient at level $p^j$ has order $p^{j-1}$, whereas in the preceding ring class field its image has order at most $p^{j-2}$. A pro-$p$ wild-inertia lift with generator image, raised to $p^{j-2}$, fixes $H_{p^{j-1}}(K)$ and still generates the last subgroup in $D_j^{C[m]}$. The same proof applies to the two indicated $L$-fields. At $j=1$, use $(1-\sigma)Z_m$ for a full rotation generator $\sigma$, again with two disjoint cosets; absence of nontrivial characters would make this torsion. The intersection with the Hilbert class field can be cubic only under the inertia and class-number conditions of the earlier ring class theorem. This proves the stated extension without presupposing a prime of multiplicative reduction.

More generally the true trace of any subgroup of bounded order $m$ yields the simultaneous primary tests of the bounded-sum theorem at $P=p^j$, now with prime divisors of $(p+1)p^{j-1}/m$: for each selected prime take one difference by the element of that prime order in the quotient. Distinct subset products give disjoint cosets, and $m2^{|S|}<p$ suffices for (1). In a product of slots, the same conclusion holds for subgroups and selected elements of the pure inertia product in §1 whenever the trace has bounded length, the selected prime-order elements generate a direct product in the trace quotient, and the expanded length is less than every $p\mid N$. All conclusions concern characters in the span of actual points, not just possible characters of a group. A bounded-field short sum cannot occur at sufficiently large attained level, whereas (1) alone does not rule out a large modulus with all the indicated ranks and large fields of definition.

## Published geometric inputs

- P. Habegger and J. Pila, *Some unlikely intersections beyond André–Oort*, Compositio Mathematica 148 (2012), 1–27, Lemma 5.2 and the counting argument in §5.2: [author text](https://people.maths.ox.ac.uk/pila/BeyondAO.pdf).
- P. Habegger and J. Pila, *O-minimality and certain atypical intersections*, Annales scientifiques de l’École normale supérieure 49 (2016), 813–858, Corollary 7.2: [author text](https://people.maths.ox.ac.uk/pila/Atypical.pdf).
- J. Pila, *O-minimality and the André–Oort conjecture for C^n*, Annals of Mathematics 173 (2011), 1779–1840, Definition 6.5 and Theorem 6.8: [published text](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf).
