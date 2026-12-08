# A density bound for agreement with the fixed Miller value on the original 219 ray

Put $K=\mathbf Q(i)$, $E=E_{219}:y^2=x^3-219^2x$, $P=(-144,1980)$ and $Q=(507,10296)$. Over $K$ let $J$ be the generalized Jacobian of $E$ with reduced modulus $[iP]+[-iP]$. Its kernel is $\mathbf G_m$. Choose the orientation of this kernel given by the quotient of the two evaluations in the order $iP,-iP$. Let $y_0$ be the divisor lift $[Q]-[O]$ in $J(K)$. For each good degree-one prime over a rational prime $q$, put
$$
       N_q=\#E(\mathbf F_q),\qquad Y_q=[N_q]\bar y_0\in\mathbf F_q^\times .
$$
We omit finitely many primes of bad reduction or collisions of the marks. In divisor notation $Y_q$ is the corresponding ratio of the values at $iP,-iP$ of a function with divisor $N_q([Q]-[O])$, up to simultaneous inversion of the orientation.

Let $\mathscr R$ be the rational primes split in $K$ with $(3/q)=+1$ and $(219/q)=-1$. One can impose additional fixed congruence conditions, for example $q=1\bmod 8$, provided the resulting ray is nonempty. Use the full signed four-colour product $\mathcal B_q$ of the [original 219 formula](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). Write $\pi=a+bi$ for a primary Gaussian prime over $q$. Let $D$ consist of primes in $\mathscr R$ at which the following equality holds in $\mathbf F_q^\times$ for one of the two signs:
$$
                     \mathcal B_q^{b}=Y_q^{\pm12(a-1)}.                 \tag{1}
$$
One may use any subset of those primes and fix the orientations as in the original construction. Write $\overline\delta_{\mathscr R}$ for upper natural density relative to $\mathscr R$. Let $\mathscr P_{\rm bad}$ consist of split study primes $p$ with $\Sha(E/\mathbf Q)[p^\infty]$ infinite. There is a fixed finite set of excluded $p$ such that, for every finite set $T$ of the remaining primes of $\mathscr P_{\rm bad}$,
$$
   \overline\delta_{\mathscr R}(D)
        \ \le\ \prod_{p\in T}\left(1-\frac{p-3}{p(p-1)}\right).        \tag{2}
$$
In particular, positive upper density in (1) implies $\sum_{p\in\mathscr P_{\rm bad}}1/p<\infty$. It then follows that split study primes with finite original usual primary have relative Dirichlet density one among the split primes. The implication uses the rank-two criterion for the fixed curve $E_{219}$. A positive upper density in (1) remains an arithmetic assertion about its original product.

## Independence of the division fields

Use the single $1$-motive $M=[\mathbf Z\xrightarrow{1\mapsto y_0}J]$ over $K$. The $p$-torsion of $M$ records both $J[p]$ and the fibre $[p]^{-1}y_0$. Its integral Tate module has a filtration with graded pieces $\mathbf Z_p(1),T_pE,\mathbf Z_p$, of ranks $1,2,1$.

Serre's independence theorem applies to the whole family. His condition (B) asks that every image be a subquotient of $\mathrm{GL}_n(\mathbf Z_p)$ for a uniform $n$; here $n=4$ gives subgroups. For (ST1), spread the curve, the reduced modulus, the semiabelian scheme and the section over the integers outside a fixed finite set $S$. If $v\notin S$ and the residue characteristic of $v$ differs from $p$, every $[p^r]$ kernel and the $[p^r]$ division fibre of the section extend finite étale at $v$. Thus all inertia at $v$ acts trivially. For (ST2), choose a single finite extension over which $E$ has good reduction at the finitely many bad places; this exists by potential good reduction since $j=1728$, or by finite extension at each place followed by approximation. At every $v$ above $S$ and every $p$ different from its residue characteristic, inertia now acts trivially on all three graded pieces. The block upper-unitriangular subgroup on these lattices is pro-$p$, as seen by reduction modulo each $p^r$. These two statements prove (PST); the theorem imposes no condition at $v\mid p$. Thus over a finite extension the images are independent in the sense that the joint image is the product of its separate images. [Serre, §§1–2, Theorem 1](https://doi.org/10.4171/CMH/295).

Take a finite Galois field $F/K$ containing the independence field and the fixed fields recording the old ray. Enlarging the independence field preserves independence after omitting finitely many coordinates. Indeed the image of the new finite-index subgroup is a closed finite-index, hence open, subgroup of the previous product. It contains all full factors outside a finite set of coordinates. Consequently, conditionally on any prescribed coset of $G_F$ in $G_K$, the reductions of $M[p]$ at the remaining study places have the product of the uniform measures on their individual image cosets. This statement for finite sets of places suffices below.

## Size of one detecting event

The two points $P,Q$ form the exact integral Mordell–Weil basis by [R57.89](R57-eighty-ninth-supplement-the-two-integral-mordell-weil-generators-from-the-original-219-shapes.md), commit 1fd0d92329d32fac357f4a8dced4f2457c2ba768. In particular they are independent modulo torsion. Taking complex conjugates of a putative Gaussian relation shows that $Q$ and $R=2iP$ are independent over $\mathbf Z[i]$, also after any fixed field extension. The class defining $J$ is $R$ up to sign under the principal polarization.

For all sufficiently large split $p$, the two points remain independent in each Gaussian component of $E(F)/p$. This follows from finite generation and saturation of their span modulo torsion. The image on $E[p]$ over $F$ is the entire split Cartan. Indeed $F/K$ is unramified at $p$ outside a fixed finite set, and the two primes of $K$ at $p$ give full multiplicative inertia on the two respective ordinary lines, trivial on the other line. Over $F(E[p])$ the two Kummer translations fill $E[p]^2$: a proper Cartan-stable image would give a nonzero relation in one component, whose Kummer class restricts to zero. Restriction is injective because the split Cartan has order prime to $p$.

In the filtered representation of $M[p]$ over $F(E[p])$ these two translations are the column for $Q$ and the row for $R$ under the perfect Weil pairing. Their commutator in the upper-right corner is $r_1s_2-r_2s_1$. The independent row and column therefore supply every central translation in $\mu_p$, fixing $J[p]$ and translating $[p]^{-1}y_0$. This is the fixed-lift argument of [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md), applied here with the actual $Q,2iP$. It survives the fixed extension $F$.

Fix one old Frobenius coset. Among its elements the Cartan projection has determinant one and eigenvalues $z,z^{-1}$ with $z\ne\pm1$ with probability $(p-3)/(p-1)^2$. On the old ray the quadratic twist changes both Gaussian eigenvalues by $-1$, preserving this condition. For any such automorphism there is a unique fixed point in the projected elliptic fibre $[p]^{-1}Q$: its linear part minus one is invertible. On the $p$ lifts above that point, the automorphism acts by translation since its cyclotomic determinant is one. Exactly one of its $p$ central translates fixes one of those lifts. The other $p-1$ have no fixed point in the full division fibre. At a prime of good reduction this means $\bar y_0\notin pJ(\mathbf F_q)$. Here $p\nmid N_q$, so multiplication by $N_q$ identifies nondivisibility of this point with $Y_q\notin(\mathbf F_q^\times)^p$. Indeed the torus induces an isomorphism on the quotients by $p$, since the elliptic group has order prime to $p$. The detecting event therefore has probability
$$
                 d_p=\frac{p-3}{(p-1)^2}\left(1-\frac1p\right)
                     =\frac{p-3}{p(p-1)}                              \tag{3}
$$
on every old coset.

## Returning to the original scalar

On this event $q=1\bmod p$ and the two reductions of $\pi$ are inverse and different from $\pm1$. In a Gaussian residue field $2ib=z-z^{-1}$ and $2(a-1)=(z-1)^2/z$ when $z$ is chosen for $\pi$. Thus both $b$ and $12(a-1)$ are prime to $p$. If (1) holds, $\mathcal B_q\notin(\mathbf F_q^\times)^p$. The [generic split-row R31(8a)](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md) identifies this nonzero index of the actual product, up to the fixed odd normalization and unit, with the original first point coefficient. [R17](../../Astra-ShaPair-371d49f5-20261204/results/R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md) forces that coefficient to vanish if the original usual primary is infinite. Thus every prime in $D$ avoids this event at every sufficiently large $p\in\mathscr P_{\rm bad}$. This uses the generic condition $z\ne\pm1$; the exceptional packet with $z=-1$ enters only through the separate check of independence of $P,Q$.

For each finite $T$ the combined events are conjugacy invariant and are counted by finite Chebotarev over $K$. One may average over the old cosets, since (3) has the same value on each. Prime ideals of degree greater than one over $\mathbf Q$ have zero density. The detecting conditions are unchanged upon passing to the conjugate prime over $q$: the two diagonal entries interchange, and reversing the modulus inverts $Y_q$. Both primes above any rational split $q\in D$ therefore avoid all the events, even when (1) was asserted with just one choice of orientation. This gives the relative bound (2). The finite Chebotarev limits are taken first. If the sum of $1/p$ over the bad split primes diverged, the finite products on the right would tend to zero. This proves the assertions, without a uniform error term in Chebotarev or any assumption of independence of the original Brandt products.


## Source verification

The root read Serre's published §§1–3 and Theorem 1 in [the journal scan](https://www-fourier.univ-grenoble-alpes.fr/~lefourns/contenu/Zywina/Serreindep.pdf). The correct pagination is Comment. Math. Helv. 88 (2013), 541–554, DOI 10.4171/CMH/295. The proof above verifies (B) and (PST) directly for the one fixed rank-four representation; it does not presume compatibility or independence of a changing geometric source.

The root also reread the actual generic hypotheses and (8a) of the registered R31, blob 1508915d484a4930fd5d30a20a465c2c6586a446, and the complete registered R17, blob 2891100aa843cb2bf522abbe129e7aa695e5081c. R17 permits these generic auxiliary primes with the ordinary study places merely unramified in the ratio field. No new study-place complete-splitting condition is inserted in the counting argument. The exact raw draft, before replacing the point-independence paragraph by the integral-basis citation and adding this receipt, is the 9817-byte blob 388763b7d07eafced26dc78a4c32fd9109d636c9.
