# Non-CM spectra in the single quartic type without a pole by the two unipotent classes

**Proved.** Let $E/\mathbf Q$ be any non-CM elliptic curve with a projective full $p$-marking $x$ on the projective full-level curve $Y$ (all components), for an odd prime $p$ sufficiently large. Let $T$ be any nonsplit torus in $G=\mathrm{PGL}_2(\mathbf F_p)$. Use just the following **one** finite type $V$:

* for $p\equiv3\bmod4$ the discrete series with quartic nonsplit parameter, the type of the Gross systems;
* for $p\equiv1\bmod4$ the principal series with quartic split parameter.

Count distinct complex systems of non-CM weight-two newforms, trivial character, exact level $p^2$, on which the $V$-projection of the marking at the indicated right rotation is non-torsion (nonzero in the rationalized space after scalar extension). For a label $\nu$ on $T$ let $m$ be its order, and let $\kappa=1/2$ for the discrete series and $0$ for the principal series. Fix $\epsilon>0$.

1. If $m\ge p^{\kappa+\epsilon}$, at **each** such $\nu$ the number is $\gg_\epsilon\log p/\log\log p$.
2. For the union over all labels of the same order $m$ in this range the count is at least
   $$
      p^{-o(1)}
          \begin{cases}
             m/\sqrt p &p\equiv3\bmod4,\\
             \sqrt m &p\equiv1\bmod4.
          \end{cases}
   $$
   In particular the primitive union gives at least $p^{1/2-o(1)}$ in either case.

An actual nonsplit-normalizer point gives the corresponding arithmetic occurrences for $\operatorname{Ind}_K^{\mathbf Q}\nu$, by evaluation on the marked orbit as in [the binary-neighbour proof, §2](R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md). We use no pole or denominator. These are counts of complex eigensystems, not of simple rational factors. In the discrete case the conclusion concerns specifically the **non-CM complement** in the same type.

## 1. A short integral operator

Inside $G^0=\mathrm{PSL}_2(\mathbf F_p)$ let $C_+,C_-$ be the two conjugacy classes of nontrivial upper unipotents with square and nonsquare parameter respectively, including all their conjugates. Put
$$
                 Z=\sum_{g\in C_+} g-\sum_{g\in C_-}g .
$$
It preserves components, has degree zero on each, and has coefficient norm $p^2-1$. It is central for $G^0$ and conjugated to its negative by the other coset of $G$.

By the character table in B. H. Gross, [*On Hecke's decomposition of the regular differentials on the modular curve of prime level*, §2](https://people.math.harvard.edu/~gross/preprints/hecke.pdf), every irreducible of $G^0$ except the two exceptional halves takes equal values on the two classes. On the exceptional halves the differences are opposite nonzero square roots of $(-1)^{(p-1)/2}p$. Consequently $Z$ is zero away from these halves and invertible on them by the class-sum formula. The halves are exchanged by $G$ and induce a single irreducible by index-two Clifford theory. It is $V$: a quartic parameter restricts to the quadratic parameter on the index-two torus, and the corresponding finite character restricted to $G^0$ is the sum of the two halves. This also follows by comparing the semisimple and unipotent values in the same table. The restriction of the principal series to $T$ is regular by the Borel factorization. In the discrete case it is the regular representation minus the two quartic characters, by the finite discrete-series character formula. All the orders used below therefore occur.

Take a generator $z$ of $T$ and
$$
           b_m=\left(\sum_{t\in T[(p+1)/m]}t\right)
                         \prod_{q\mid m}(1-z^{m/q}),\qquad A=Z b_m ,
$$
where the product is over primes. This selects precisely the order-$m$ labels. In particular $A$ does not vanish on any of those formal eigensummands, since $Z$ is invertible on $V$. Its norm is $\ll p^3 2^{\omega(m)}/m$ and the degree on each component is zero. The operator $Z$ need not commute with the rotation: the projection to a rotation is taken **before** applying $Z$, which is then injective on that type. The operator acts on the Jacobian after taking degree zero, or equivalently one may subtract a cusp on each component and use Manin–Drinfeld.

The finite type is cuspidal or regular principal, forcing exact conductor exponent two at $p$ with trivial center on this curve. Any CM field could ramify only at $p$, so is impossible for $p\equiv1\bmod4$ and must be $k=\mathbf Q(\sqrt{-p})$ otherwise.

## 2. Relations with all CM systems removed

For distinct squarefree positive integers $n_i$ prime to $35p$, require additionally, in the discrete case, that each $n_i$ have at least one prime factor $d$ with $(d/p)=-1$. Then $a_{n_i}(f)=0$ for every CM system present: some prime divisor is inert in $k$ by quadratic reciprocity, and the index is squarefree. If $c_i=C_i(\nu(z))$ for integral polynomials $C_i$ are not all zero and
$$
                          \sum_i c_i a_{n_i}(f)=0
$$
for all counted systems at $\nu$, then
$$
                   \sum_i \sigma_1(n_i)\|C_i\|_1
                               \gg m/2^{\omega(m)} .                \tag{1}
$$
Here $\sigma_1$ sums positive divisors. To see this use $\sum_i A C_i(z)T_{n_i}[x]$. The integer filters give componentwise degree zero. In the formal expansion the summand at $\nu$ is multiplied by precisely $c_i$, choosing the eigenvalue convention $\nu(z)$. The other summands are its simultaneous conjugates. Thus the relation and the CM vanishing imply torsion after summing. At some index the formal filter is nonzero on $V$, and the disjoint squarefree isogeny supports remain nonzero. Use [the two Frobenius corrections, §3](R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md) with five and seven. Since the component index is $\asymp p^3$ this proves (1). The same proof works with any two distinct bounded auxiliary primes at least five avoided by all the indices.

## 3. An exact angle

In the discrete case choose one prime $d\ll\sqrt p\log p$ inert in $k$. Indeed the Pólya–Vinogradov bound for the Legendre symbol gives a positive nonresidue in this range by taking the absolute constant sufficiently large, and one prime factor is a nonresidue. In the split case set $d=1$. Pick two primes among $5,7,11$ not dividing $d$ for the corrections. For $s$ systems at the fixed angle choose $s+1$ distinct primes $\ell_i$ avoiding the correction primes and $dp$ with $\ell_i\ll(s+1)\log(2s+2)$.

Use the Gram-minor construction of [the fixed-pair counting theorem, §3](R2119-many-distinct-hecke-systems-at-a-fixed-pair-and-power-growth-at-each-fixed-principal-parameter.md) for the matrix $a_{\ell_i}(f)$ of these systems. The set is stable over $\mathbf Q(\nu)$ since the quartic type is rational as an isomorphism class and $Z$ is rational. This gives a nonzero integral vector in that cyclotomic field annihilating the rows, all conjugates bounded by $H=\exp(O((s+1)\log(2s+2)))$. It also annihilates the rows $a_{d\ell_i}(f)$ by coprime multiplicativity.

The Fourier and slice-subtraction proof in §1 of that counting theorem actually gives **integer** coefficients of Euclidean norm at most $2^{\omega(m)}H$. Their sum of absolute values is at most the sum of squares since they are integers, so
$$
                         \|C_i\|_1\le4^{\omega(m)}H^2 .
$$
Using (1) with $n_i=d\ell_i$ now gives $m\ll p^{\kappa+o(1)}\exp(O((s+1)\log(2s+2)))$, as required.

## 4. A squarefree supply for the union

For $p\equiv3\bmod4$ there are $\gg X$ squarefree $n\le X$ coprime to $35$ and with $(n/p)=-1$, for $X=C\sqrt p\log p$ with sufficiently large absolute $C$. Here is one proof. The number of squarefree $n$ prime to $35$ is $cX+O(\sqrt X)$ with $c>0$ by the square-divisor sieve. In the symbol sum expand the squarefree indicator as $\sum_{a^2\mid n}\mu(a)$ and treat $a>D$ by $O(X/D)$ for a sufficiently large **fixed** $D$. For the remaining $a$ remove factors five and seven by inclusion-exclusion and use Pólya–Vinogradov on the resulting intervals. This costs $O(D\sqrt p\log p)$. Taking $C$ large after $D$ proves the assertion. The character-sum estimate here also follows directly by Fourier expansion of an interval, using the Gauss sum of magnitude $\sqrt p$ and the harmonic sum bound.

Let $s$ count the union, and assume $s\le p$. Choose $N=\lceil C_1(s+1)\log p\rceil$. In the discrete case, if there are fewer than $N$ available indices just supplied, then $s\gg\sqrt p$ and we are done. Otherwise choose $N$ of them. In the principal case take $N$ distinct small primes as in §3, of size $O(N\log(2N))$. The union is stable over $\mathbf Q$. Form the real matrix $M=(a_{n_i}(f))$ of non-CM systems and $\Gamma=M^t M$. The latter has rational integer entries by Galois stability, bounded by a fixed power of $p$ since $|a_n|\le 2^{\omega(n)}\sqrt n$ at these indices.

Take at most $s$ independent rows spanning the row space of $\Gamma$. Multiplying them by binary column vectors yields at most $p^{O(s)}$ different outputs. For sufficiently large $C_1$ two inputs coincide on the outputs, giving a nonzero vector of entries $0,\pm1$ in $\ker\Gamma=\ker M$. Apply (1) with constant polynomials. The discrete case gives $m\le p^{1/2+o(1)}(s+1)$ since $\sigma_1(n)\le n\,2^{\omega(n)}$ here. In the principal case it gives $m\le p^{o(1)}(s+1)^2$. These are the asserted bounds.
