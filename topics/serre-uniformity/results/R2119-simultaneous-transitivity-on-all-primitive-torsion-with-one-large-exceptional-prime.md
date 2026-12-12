# One large exceptional prime forces simultaneous transitivity at every order

**Theorem (proved).** There is an absolute $B$ such that if $E/\mathbf Q$ is non-CM and $\bar\rho_{E,p}$ is not surjective for some $p>B$, then for **every** $n\ge1$ the Galois action on the points of exact order $n$ is transitive. No integrality, pole multiplicity or common-field hypothesis is imposed. Consequently, for each point $P$ of exact order $n$,
$$
 [\mathbf Q(P):\mathbf Q]=n^2\prod_{r\mid n}(1-r^{-2}),\qquad
 [\mathbf Q(\langle P\rangle):\mathbf Q]=n\prod_{r\mid n}(1+r^{-1}).
$$
For $n>2$ the degree of $x(P)$ is half the first degree. All classical modular polynomials $\Phi_n(j(E),Y)$ for cyclic kernels are irreducible over $\mathbf Q$.

The proof uses the [absolute cutoff for minimal failures](R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels.md) and [vanishing of invariant primitive frequencies at a pole](R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character.md). The latter theorem only treats **fixed** auxiliary orders. The cutoff is what makes that sufficient. A single true pole suffices once these two inputs are available.

## 1. Reduction to bounded auxiliary levels

Choose $C$ to be the absolute cutoff and take $p$ larger than $C,37$ and the finitely many thresholds for the pole theorem at $1<m\le C$. For integral $j$ use [simultaneous primitive transitivity at large integral height](R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height.md). The remaining bounded integral invariants are finite in number and have bounded exceptional primes by Serre's open image theorem and twist invariance of the projective image for $p>37$ (the nonsurjective alternative is projectively proper). Increase the absolute threshold accordingly.

Hence assume a true pole and fix a Tate chart there. At every divisor level we can use primitive covectors. The number of their orbits equals the number on primitive vectors for the same group. For each matrix the size of the fixed set on the whole module agrees with that for the inverse transpose, by Smith normal form for the difference from the identity. Subtraction of the lower exact orders and Burnside's lemma prove the assertion. It holds also after adjoining $-I$. Transitivity after adjoining $-I$ implies original transitivity, since complex conjugation negates a primitive period vector at each order, giving at least one original orbit already stable by negation. The line sets for vectors and covectors are naturally equivalent by annihilators.

## 2. A nonzero simultaneous primitive projection for a minimal failure on lines

We first prove line transitivity for all $m\le C$. Suppose otherwise, and take a divisibility-minimal failure $m$. Prime levels are already excluded by [prime-level transitivity](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). Write $m=\prod r^{a_r}$ and let $f$ be a nonzero invariant function on covector lines with total sum zero, for example a centred orbit indicator. Its sum on each fibre over a proper divisor is zero, since those sums are invariant and the action below is transitive. Thus $f$ is in the tensor product of the local top spaces $V_r$ of the line modules at $r^{a_r}$, the orthogonal complements of the pullbacks from one level below. Use counting inner products.

At $r$ let $P_r$ be the orthogonal projection in $V_r$ to all primitive additive frequencies in the chosen affine chart. Write $D_r=1-P_r$. These complementary projections have a particularly simple dependence on the chart.

* If $a_r=1$, then $V_r$ is the zero-sum space on $r+1$ lines. The complement $D_r$ projects onto the centred indicator of the omitted line. As the omitted line runs over all $r+1$ possibilities, the mean of $D_r$ is $\rho_r I$ with $\rho_r=1/r$. Indeed the indicators projected off constants have squared norm $r/(r+1)$ and their outer products sum to the identity on $V_r$.
* If $a_r>1$, the top functions sum to zero on each last-step fibre. On the affine chart this is precisely the condition that only primitive frequencies occur. Thus $D_r$ is restriction by zero extension to the branch above the omitted line modulo $r$. Each branch is a union of full last-step fibres. The mean is $\rho_r I$ with $\rho_r=1/(r+1)$.

In both cases $D_r$ depends only on one residual line. For any subset $S$ of the primes of $m$ with $\prod_{r\in S}r<m$ we have the exact identity
$$
       \left\langle f,\left(\prod_{r\in S}D_r\right)f\right\rangle
                         =\|f\|^2\prod_{r\in S}\rho_r.               \tag{2}
$$
Indeed average the left side by conjugating all the projections by the **same** Galois element. The function is invariant. By transitivity on that proper divisor the tuple of omitted lines runs uniformly over the whole product. This proves (2) even for highly dependent local images.

If $m$ is not squarefree, (2) holds for every subset, so the squared norm of $\prod P_r f$ divided by $\|f\|^2$ is exactly $\prod(1-\rho_r)>0$. For squarefree $m$ it holds except possibly for the full set. Put $k=\nu(m)\ge2$. The omitted term before the inclusion-exclusion sign is nonnegative and at most $\prod_{r\ne r_0}1/r=r_0/m$, where $r_0$ is the least prime divisor, by dropping $D_{r_0}$ and using (2). Thus for even $k$ the normalized squared norm is at least
$$
               \frac{\prod_{r\mid m}(r-1)-1}{m}>0 ,
$$
and for odd $k\ge3$ it is at least
$$
               \frac{\prod_{r\mid m}(r-1)+1-r_0}{m}>0 .
$$
Positivity follows from distinctness of the primes. In particular the affine restriction of $f$ has a nonzero coefficient at some frequency primitive in every coordinate. The omitted branches contribute no primitive frequency. By CRT this contradicts (1) of the pole theorem. This proves the line assertion.

## 3. The generators of each line

Suppose the original conclusion fails. There is then a divisibility-minimal failing order $m$, necessarily at most $C$. On primitive covectors choose a nonzero invariant function of total sum zero for the group enlarged by $-I$, by §1. Resolve it into scalar characters and keep any nonzero component $f$. Its character $\chi$ is even. As in §2 all fibre sums to proper divisors vanish, so $f$ belongs to $V(\chi)$, the tensor of the irreducible top pieces in §1 of the pole theorem. Explicitly, where the character descends to the lower level these sums give orthogonality to its inflation, and where it does not the entire local space is the top piece.

Let $G=\mathrm{GL}_2(\mathbf Z/m)$, let $H$ be the actual image and let $B_+$ be the upper triangular subgroup. By line transitivity,
$$
                              G=B_+ H .
$$
Indeed $B_+$ is a line stabilizer and $G=H B_+$ implies the displayed identity by inversion. By the pole theorem $f(1,x)$ has zero coefficients at every primitive additive frequency. The same is true for each $b f$ with $b\in B_+$, since on this chart transpose substitution gives an invertible affine change of $x$ times a constant character value. Therefore the same vanishing holds on the whole $G$-span of $f$, by $H$-invariance and the factorization of $G$. But that span is all of $V(\chi)$ by irreducibility, and $V(\chi)$ contains every primitive frequency with multiplicity one. This contradiction proves transitivity at every order.

The field degrees now follow by counting vectors, generators and signs. Distinct cyclic kernels of order $n$ on a non-CM elliptic curve give nonisomorphic quotients. Indeed, after identifying two such targets, their Hom group from $E$ is free of rank one, so two maps of the same degree differ by sign. This proves the polynomial assertion.

The theorem is a uniform restriction on every prospective counterexample with large $p$. It still allows the full nonsplit normalizer at $p$, whose Cartan already acts transitively on the nonzero vectors.
