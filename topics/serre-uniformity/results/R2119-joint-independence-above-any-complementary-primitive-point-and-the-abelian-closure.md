# All large towers over the abelian closure with an arbitrary complementary primitive point

**Theorem (proved).** There is an absolute $H_0$ such that the following holds for every non-CM $E/\mathbf Q$ with integral $j$ of height above $H_0$. Put $A=\mathbf Q^{\rm ab}$ and $P_s=\operatorname{Gal}(A(E[s^\infty])/A)$. For any set $S$ of primes $s>37$ and **any** point $R$ of order prime to every member of $S$ one has
$$
 \operatorname{Gal}\big(A(R,E[s^\infty]:s\in S)/A(R)\big)
                  =\prod_{s\in S}P_s .                              \tag{1}
$$
One may even fix a compatible system of primitive vectors at every complementary prime, one direction per prime, through arbitrarily many levels. For the integral branch this both makes the large-prime cutoff in [R2073, II](R2073-cyclotomic-disjointness-of-small-and-large-towers-and-joint-large-prime-independence.md) equal to $37$ and permits this additional base change. We allow the absolute height threshold. In particular the theorem applies to every integral source with a sufficiently large exceptional prime by [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md).

## 1. Obtaining all the linear norm-one rotations at once

First take finite $S$ consisting of exceptional primes. By [R1](R1-exact-remaining-image.md) their residual images are full nonsplit normalizers. Fix complex conjugation $c$. In each $E[s]=\mathbf F_{s^2}$ choose the basis over this field with generator $v_s$ fixed by $c$, so $c$ acts as $z\mapsto z^s$. This is possible since the characteristic polynomial of $c$ has distinct roots $1,-1$ and it is outside the Cartan. Also choose an auxiliary vector $R_0$ of order $m$ supported on primes $\le37$ and fixed by $c$, using a primitive integral positive eigenvector on the period lattice. The case $m=1$ is allowed.

Choose arbitrary $a_s\in\mathbf F_{s^2}^\times$. By [simultaneous primitive transitivity](R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height.md) there is one $g\in G_\mathbf Q$ taking $v_s$ to $a_s v_s$ for every $s$ while fixing $R_0$. Indeed use the single point given by summing the coprime-order components, which are recovered separately by the Chinese remainder theorem. At $s$ the action of $g$ is multiplication by $a_s$ followed on the right by either $1$ or $c$. Thus
$$
                cgc^{-1}g^{-1}\bigm|_{E[s]}=a_s^{s-1}.
$$
The commutator fixes $A(R_0)$. The powers on the right exhaust the product of the derived groups of the residual images. This uses linear norm-one groups, including their two-parts. No assumption on relations among the quadratic sign fields is used.

## 2. The higher levels over the abelian closure

First take $m=1$. We detail the passage to full towers since a complementary vector alone need not have normal stabilizer. Write $H$ for the image of $G_A$ in the product of the exceptional $P_s$ and $V_s\triangleleft P_s$ for the subgroup supported at $s$ alone in $H$. By the independent inertia argument in R2073, II §1, $V_s$ already maps onto the entire prime-to-six part in the sense that its reduction contains that subgroup. Explicitly take a generator of the Cartan inertia image at $s$ and commute its twelfth power with $c$. This power is trivial on all other towers by potentially good reduction over a tame extension of degree dividing twelve. Its reduction generates the twelfth-power subgroup of the Cartan, by [the inertia comparison](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). The resulting commutator suffices.

Consequently the only prime divisors in finite quotients of $P_s/V_s$ are $2,3,s$, and its residual kernel is pro-$s$. The image of $H$ in the product of these quotients has no nonidentity element supported at one place, since such an element could be lifted and the other coordinates removed by the $V_t$. A pro-$s$ Sylow subgroup projects onto a pro-$s$ Sylow subgroup of $P_s/V_s$ and trivially to all other coordinates. Hence the residual kernel dies. This Sylow argument follows also by taking compatible Sylow subgroups in the finite images. Now all the quotient coordinates factor through the residual groups and §1 gives their entire product. Together with $\prod V_s\subset H$ this proves $H=\prod P_s$.

Any additional primes $s>37$ with full residual image give the product of their $\mathrm{SL}_2(\mathbf Z_s)$ over $A$ independently by the perfect-group argument of R2073, II §3. In fact each has only $\mathrm{PSL}_2(\mathbf F_s)$ as a finite simple quotient, distinct for the different $s$, and the exceptional groups are prosolvable.

## 3. The complementary base change

For $m$ supported on primes at most $37$, let $B$ be the image of $G_{A(R_0)}$ in the product just obtained. Its index divides the order of $\mathrm{GL}_2(\mathbf Z/m)$. The same holds for the index of the image of $G_{A(E[m])}$, which is a normal subgroup contained in $B$. No prime $s>37$ divides that order since the prime divisors come from $r,r-1,r+1$ for primes $r\le37$. Thus $B$ contains the whole product of the pro-$s$ residual kernels. It contains also every full-image special-linear factor since these are generated topologically by their upper and lower pro-$s$ elementary groups. It remains to project onto the exceptional residual product, which is exactly §1. The theorem of simultaneous transitivity conjugates $R_0$ to any specified $m$-point of exact order $m$. Since $A$ is Galois and each $P_s$ is normal in the rational image, the product conclusion is unchanged.

For any larger auxiliary order first adjoin the part supported at primes at most $37$. Apply the assertion just proved with the other auxiliary primes temporarily included in the set of selected towers. Their complete towers can then be fixed while retaining the product on $S$, so the same holds on fixing only the desired points. Finally compactness gives (1) for arbitrary $S$ and for the stated compatible systems, by imposing finite sets of the closed conditions at a time.

## 4. Independent real abelian subfields

For each exceptional $s>37$ take any attained normalizer level $s^b$, with quadratic field $K_s$. The abelian field
$$
                          (K_s\mathbf Q(\mu_{s^b}))^+
$$
is contained in the field of **any** primitive point at that level. Indeed a Cartan element fixing the point is the identity by freeness on generators of the unramified quadratic ring, and a semilinear element fixing it acts as conjugation in that generator basis, of determinant $-1$. The latter action on the indicated abelian compositum is complex conjugation. Its degree over $\mathbf Q$ before taking the real part is $2\varphi(s^b)$ since $s$ is unramified in $K_s$. By the simultaneous primitive degree formula the point fields at distinct primes are jointly linearly disjoint, even with any one complementary composite-order point field. The displayed real fields therefore have the same disjointness. In particular the characters
$$
              \chi_{s^*}\,\chi_{K_s}^{\,{\bf1}_{s\equiv3\bmod4}},
             \qquad s^*=(-1)^{(s-1)/2}s,
$$
are linearly independent over $\mathbf F_2$ in multiplicative notation, without an assumption on numerator support. This last real-field assertion is over $\mathbf Q$, separately from (1). None of the product statements precludes one isolated exceptional prime.
