# The distinguished Cassels row on the actual Cartan and binary discriminants

**Proved.** For statements using the positive rank of the [signed projection](R2119-a-binary-cusp-or-gaussian-specialization-forces-a-steinberg-system-of-level-4p.md), assume the projection is triggered, as it is for nonintegral $J$ or ramification of $K$ at some prime at least five. The field identities need no such condition.

Let $p>37,\ p\equiv5\bmod8$ be an attained nonsplit-normalizer prime. Write $K$ for the **original** Cartan quotient field, $\delta$ for the original binary sign character, and assume its fundamental discriminant $d>0$ is odd. Write $d=Q R U$ as in [the split-support isogeny test](R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support.md), including $3$ in $R$ if it occurs. Partition $U=U_sU_p$ between the positive shifted contacts and true poles, respectively. In this notation the $Q$-primes are poles and the $R$-primes are positive shifted contacts. Write $F=\mathbf Q(\sqrt p)$ for the different field used by the modular two-descent.

In fact
$$
              K=\mathbf Q(\sqrt{-R U_s}),\qquad
              \chi_K\delta=\chi_{\mathbf Q(\sqrt{-Q U_p})}.
$$
The full distinguished $p$-row of the isogeny Cassels pairing is zero on these **actual** supports. We first keep the possible dyadic exponent $e$ visible and then determine it at the original prime $p$.
For every $\psi$-Selmer class represented by $x=\prod_{\ell\mid U}\ell^{b_\ell}\prod_{q\mid Q}q^{c_q}$, the row in that theorem simplifies for the actual point to
$$
                (-1)^{\langle p,x\rangle}=(2/x)^e.                    \tag{1}
$$
The omitted rational generators $-1,p$ have zero row entry. The own-prime condition below forces $e=0$. In particular, with exactly one pole $q_0$ and $U=1$, the actual full two-Selmer dimension is three, by the exact one-pole theorem. The rank-zero signatures in the wider quadratic-twist family fail the original Cartan constraints.

## Odd ramification and the signs at poles

Complex conjugation on the original $p$-torsion is a nonscalar split involution, hence lies outside the nonsplit Cartan and $K$ is imaginary. At a true pole away from $p$ the projective $p$-representation is unramified: potential multiplicative inertia is scalar up to a unipotent subgroup of $p$-power order, and the nonsplit normalizer has order prime to $p$. Frobenius has split eigenvalue ratio $q\bmod p$, so $q\equiv\pm1\bmod p$. Its Cartan sign is $+$ in the first case, $-$ in the second. In particular 3 cannot be a pole. Since $p\equiv5\bmod8$ both residues are squares modulo $p$ and
$$
                         \chi_K(q)=(q/p)_4
$$
at every pole under consideration.

At a potentially good prime $q\ge3,\ q\ne p$, the same finite inertia acts through the automorphisms of the geometric good special fiber on every prime-to-$q$ Tate module. The binary sign ramifies precisely if an inertia element transposes two nonzero two-points. In odd residue characteristic this is equivalent to the presence of an automorphism of order four: scalar signs are trivial on two-points, elements of order three or six have mod-two order dividing three, and the square of an order-four element is $-I$, so its reduction cannot be the identity (otherwise the square would be identity modulo four). The possible geometric automorphism orders at residue characteristic three are $1,2,3,4,6$, also sufficient for this argument. On the $p$-side an order-four element gives a split involution projectively, outside the nonsplit Cartan. Conversely an inertia element outside the Cartan has projective order two, forcing order four in the finite determinant-one inertia representation. Thus odd ramification of $K$ at potentially good places is exactly odd ramification of $\delta$. These statements cover good primes as well.

For clarity, the residue-symbol restriction at a shifted contact is valid also at three. Choose an order-four inertia lift $i$. Its wild subgroup at three is trivial or cyclic of order three (inside the automorphism group of the good special fiber). Frobenius conjugates $i$ to $i^q$ modulo that subgroup by the tame inertia relation. In the nontrivial wild case $i$ inverts the wild subgroup, so changing the Frobenius lift by a wild element removes the discrepancy, since squaring is bijective on the wild subgroup. This change preserves the mod-$p$ determinant. If $q\equiv1\bmod4$, the adjusted Frobenius commutes linearly with $i$, and lies in its split diagonal centralizer. The intersection of that split diagonal torus with the projective nonsplit normalizer has only the identity and the split involution represented by $i$; indeed its intersection with the nonsplit Cartan is trivial and every element of the other coset squares to one. Both possibilities have square determinant. If $q\equiv3\bmod4$, Frobenius anticommutes linearly with $i$. In the projective centralizer of the reflection $i$ in the dihedral normalizer it must be one of the other two elements, the unique nonsplit torus involution and its product with $i$; both have nonsquare determinant. Thus $(q/p)=(-1/q)$ at shifted contacts. This establishes the support partition, with two and initially $p$ left to determine.

## The original prime removes the dyadic ambiguity

At $p$, projective inertia is cyclic, as wild inertia is a $p$-group and the normalizer has order prime to $p$. It contains a rotation of order greater than two by the original own-prime inertia bound (the projective niveau-two inertia has order at least $(p+1)/6$ for $p>37$). Thus it lies in the nonsplit Cartan. Frobenius raises tame inertia to the $p$-th power, inversion on the projective Cartan of order $p+1$. It cannot itself lie in the Cartan, so $\chi_K$ is unramified at $p$ and $\chi_K(p)=-1$. The original binary sign is likewise unramified there with $\delta(p)=-1$, as in the signed-period theorem.

More generally, let $d$ have **either sign and any dyadic discriminant exponent**, and form $P_o$ from all odd primes dividing $d$ at which the original $J$ has a pole, $S_o$ from all its other odd factors. Both products are squarefree. Write the rational squareclass of $d$ as $\mathrm{sgn}(d)2^\eta S_oP_o$, $\eta\in\{0,1\}$. The preceding odd-place analysis gives $K$ squareclass $-2^e S_o$, since the own prime is unramified. Every odd pole in $P_o$ has $q\equiv\pm1\bmod p$, hence $(q/p)=1$. Evaluating the product character at $p$ gives $1=(2/p)^{e+\eta}$, as $(-1/p)=1$. Since $p\equiv5\bmod8$, $e=\eta$. Consequently
$$
       K=\mathbf Q(\sqrt{-2^\eta S_o}),\qquad
       \chi_K\delta\ \text{has squareclass}\ -\mathrm{sgn}(d)P_o.     \tag{3}
$$
This also covers a trivial product character. In particular every integral $J$ has $K=\mathbf Q(\sqrt{-|d|})$. For an integral $J<1728$ the original two-label field equals $K$; for $J>1728$ its character differs by $\chi_{-4}$. For example, in the original Eisenstein orientation $K=\mathbf Q(\sqrt{-3})$, $p\equiv5\bmod24$, this gives respectively the binary fields $\mathbf Q(\sqrt{-3})$ and $\mathbf Q(\sqrt3)$. No comparison between wild two-adic inertias is needed.

In the positive odd setting of the rest of this note, (3) reads $K=-R U_s$ in rational squareclasses and $e=0$.

## An unramified character at a split shifted contact

For each $\ell\mid U_s$, both original characters ramify and their product is unramified. We claim that
$$
                          (\chi_K\delta)(\ell)=(p/\ell)_4.           \tag{2}
$$
Here $(p/\ell)=1$. Write the original curve over $\mathbf Q_\ell$ in short form $y^2=x^3+A x+B$. A positive $1728$-contact has $2v_\ell(B)>3v_\ell(A)$. Put $u=-A$. Over the extension adjoining a fourth root of $u$, scaling $x,y$ by its square and cube gives good reduction with coefficient of $x$ equal to $-1$ and constant term reducing to zero. Thus its prime-to-$\ell$ representation is that of the quartic twist by $u$ of $E_0:y^2=x^3-x$: both scaled models have the same special fiber and the same descent action. The binary character is the square of the twisting quartic character because the base curve has full rational two-torsion (equivalently its squareclass is $u$).

The curve $E_0$ has CM by $\mathbf Z[i]$. Its Frobenius at $\ell\equiv1\bmod4$ is a Gaussian prime $\pi=a+ib$, of norm $\ell$, up to conjugation; $a$ is odd and $b$ is even since all two-points are rational. The projective split diagonal ratio on the original $p$-torsion is $\pi/\bar\pi$ multiplied by the binary twisting sign. The only allowed ratios are $+1,-1$, and they equal the Cartan sign. Thus $p\mid b$ or $p\mid a$ and $(\chi_K\delta)(\ell)$ is respectively $+1,-1$; both assertions are independent of the choice of Frobenius lift.

To identify this sign with the rational quartic symbol, write $p=\varpi\bar\varpi$ in Gaussian integers. Use primary generators for reciprocity, changing the sign of $\pi$ if necessary (its real coordinate is odd). Quartic reciprocity gives
$$
                (p/\pi)_4=(\pi/\varpi)_4(\pi/\bar\varpi)_4,
$$
since the two reciprocity signs are equal. When $p\mid b$, the numerators on the right reduce to the rational integer $a$; the factors are conjugate with product one. When $p\mid a$, the rational $b$-factors again cancel but the two $i$-factors multiply to $i^{2(p-1)/4}=-1$. On the left the quartic symbol is real since $p$ is square at $\ell$. It is exactly $(p/\ell)_4$. This proves (2).

## The true row

Use additive residue symbols for the final calculation. Let $h_\ell=1$ for $\ell\mid U_s$ and zero otherwise, and let $H,L,v,w$ be the matrices and vectors of the split-support theorem. At $q\mid Q$, $\chi_K(q)=(q/p)_4$, $(-1/q)=-1$, and $(R/q)=(-1)^{s_q}$ by reciprocity. It follows that
$$
                  v_q=e[2/q]+(L^{\mathsf T}h)_q.
$$
At a pole $\ell\mid U_p$, $(-1/\ell)=1$, and $(\epsilon\sqrt p/\mathfrak l)=(\ell/p)_4$ for a prime $\mathfrak l$ of $F$ above $\ell$, by the totally real quartic character calculation in the one-pole theorem. Substituting the squareclass of $K$ shows that $w_\ell=e[2/\ell]+(Hh)_\ell$. At a shifted $\ell\mid U_s$, cancellation of the two $\epsilon$-factors in $w_\ell+(Hh)_\ell$, with $p$ square at $\ell$, gives the sign $(p/\ell)_4(QU_p/\ell)$. But $\chi_K\delta$ has squareclass $-2^ep^f QU_p$, unramified here. Formula (2) therefore makes this sign $(2/\ell)^e$, giving the same identity. In particular the possible factor $p^f$ never contributes. The Selmer relation $Hb+Lc=0$ now cancels all terms containing $h$ in $v\cdot c+w\cdot b$, proving (1).


## The actual full Selmer class

The field identity gives more than a null row. Retain the general fundamental discriminant $d$, put $D=pd$, and write $\eta,S_o,P_o$ as in (3). In the Shapiro coordinates of the absolute full descent put
$$
                            \alpha_K=\epsilon\sqrt p\,2^\eta S_o.
$$
It has squareclass norm $p$. This class belongs to the full two-Selmer group of the signed modular twist for every actual input whose dyadic squareclass of $D$ is outside $\{6,14\}$.

At infinity it is totally positive. At $p$, $(-2^\eta S_o/p)=-1$ and the residue of $\epsilon$ is a nonsquare; their requisite unit product is square and $\alpha_K$ lies on the local $\sqrt p$-line. At each inert shifted prime it has odd valuation and nonsquare norm as required. At a split pole $q$, the residue of $\epsilon\sqrt p$ on either coordinate is $(-1/q)(q/p)_4$ by the real cyclic quartic character calculation. The other unit $2^\eta S_o$ has residue $(-1/q)\chi_K(q)$. Their product is square. At a split shifted prime $\ell$, the local Kummer class of the rational kernel point has Shapiro coordinate $\epsilon D$; the ratio $\alpha_K/(\epsilon D)$ has squareclass $\sqrt p\,\mathrm{sgn}(d)P_o$ since $p$ is square in $F$. Its local residue on either coordinate is square by (2) and (3), since $(-1/\ell)=1$. This checks all nondyadic places.

The dyadic local planes are those of [the strict dyadic descent](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md). If $D_2=1,5$, then $\eta=0$ and $S_o\equiv3\bmod4$: the number of inert shifted primes is odd since $(d/p)=-1$ and all poles and split shifted primes are squares modulo $p$. The quadratic character of $F_2(\sqrt{\epsilon\sqrt p})/F_2$ has unit restriction $\chi_{-4}\circ{\rm N}$ by the real cyclic quartic field computation, and multiplication by $S_o\equiv3\bmod4$ cancels that restricted character. Thus $\alpha_K$ is unramified there. If $D_2$ is $3,7,2,10$, the permitted plane contains $\epsilon D\sqrt p$. The ratio from this element to $\alpha_K$ has rational squareclass $\mathrm{sgn}(d)P_o$ in $F_2$. When $\eta=0$ the odd unit part of $D$ and $S_o$ are both $3\bmod4$; when $\eta=1,\ D_2=2,10$, they are both $1\bmod4$. In either case the ratio is $1\bmod4$, hence a square over the unramified quadratic extension $F_2$. For $D_2=6,14$ the local plane instead has norm image $\langle-1\rangle$, excluding the class $p$ even locally.

The rational kernel point has norm $-1$. Thus the actual $\alpha_K$, whenever it is present, is independent of rational torsion. For every positive-sign original input in these six dyadic classes, the full two-Selmer dimension is consequently at least three by the proven parity formula. The one-pole and many-pole nonsingularity tests on the unrestricted modular twist family cannot yield a new contradiction on such original data once these actual Cartan constraints are imposed. The two wild classes $6,14$ and divisibility of the displayed Selmer classes at higher powers of two remain distinct questions.

## A large original shifted prime when the signed twist has positive sign

Suppose the signed projection is triggered and the original binary discriminant $d$ supplies root number $+1$ to $g\otimes\chi_{pd}$. The strict-space consequence in [the dyadic descent](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md) forces an odd prime dividing $d$ that splits in $F$. Indeed every inert odd support prime is a shifted contact congruent to $3\bmod4$ by the original sign calculation, while an entirely inert odd support would give rank zero in the modular factor carrying the original point. Consequently some odd factor of $d$ is either a true pole $q\equiv\pm1\bmod p$, or a shifted contact $\ell\equiv1\bmod4$ with $\ell\ge p^2+4$. In the second case $\ell=a^2+b^2$ as above, with $a$ odd and $b$ even, both nonzero. If $p\mid a$, the bound is $p^2+4$; if $p\mid b$, the bound is $4p^2+1$. In particular, under this same projection hypothesis, an integral $J$, and more generally an original point with every odd pole of even valuation, forces such a prime $\ell\ge p^2+4$ of odd positive valuation in $J-1728$ whenever this binary root number is positive.
