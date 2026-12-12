# The first lift direction and a quantitative obstruction from inert CM traces

Let $p>37$, $q=p^2$, $k=\mathbf F_q$, and take the scalar-Frobenius supersingular lifts modulo $p^2$ up to isomorphism as in [the degree-system rigidity theorem](R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared.md). Work over $\bar k$ for function spaces. Write $x$ for a framed special curve $y^2=X^3+AX+B$, $E$ for a lift with that identification, and use the lift coordinate $\theta(E)$ and Cartier coefficient $\beta(x)$ from [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md). In these conventions
$$
      \theta(E)^p=-\beta\bar G_{p-1}(E),\qquad
      \partial=6B\partial_A-\tfrac43 A^2\partial_B.
$$
Write $\iota E=E^\varphi$ for the Frobenius permutation of these classes. A function is called affine in the lift here if in each such frame it is a linear combination of $1,\theta,\theta^p$. Thus the two nonconstant terms together describe an arbitrary additive linear functional of the residue parameter over $\mathbf F_p$, after extension of coefficients.

**Theorem (proved).** Every Frobenius-invariant affine function on the lifts has a unique decomposition
$$
       V(E)=V_0(x)+U_f(E)+U_f(\iota E),\qquad
           U_f(E)=\frac{\theta(E)f(x)-\partial f(x)}{\beta(x)},     \tag{1}
$$
where $V_0$ is a Frobenius-invariant function of the special class alone and $f\in S_{p-1}$ is a level-one cusp form over $\bar k$. This is a Hecke decomposition, with the action on $f$ given by $\ell T_\ell$. Its two summands have disjoint simultaneous Hecke support. In particular the first lift direction has the systems of the shallow parabolic symbols, so that disjointness for the whole lifted module would be false.

If $V$ kills every inert CM trace of conductor prime to $p$ in the lifted module, then each summand kills these traces separately. The possible $f$ lie in a subspace of codimension at least
$$
                              p^{2/3-o(1)}.                         \tag{2}
$$
The estimate is as $p\to\infty$ and is ineffective. It is a restriction on the affine functions, with no assumption that every angular edge is affine.

The occurrence of the twisted systems on the tangent quotient was proved in [the first-deformation spectrum theorem](R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation.md). Here we split off the actual summand on Frobenius-invariant affine functions and bound its subspace annihilating the traces.

## 1. The splitting and exact Hecke action

The frame characters of $\theta$ and $\beta$ are $2$ and $p+1$, respectively, in the convention $(A,B)\mapsto (u^4A,u^6B)$. Thus (1) is invariant under isomorphism. For an arbitrary $V$ as above the coefficient of $\theta$ has weight $-2$ and the coefficient of $\theta^p$ is obtained from this one by the Frobenius permutation. Multiplying the first coefficient by $\beta$ gives a weight-$(p-1)$ function on the framed special curves. Evaluation identifies that space with $S_{p-1}$. Indeed a form vanishing on the supersingular locus is divisible by the Hasse invariant, so is zero in this cusp space. The weight rule forces vanishing at each supersingular elliptic invariant $0,1728$ by its extra automorphisms. The number of remaining supersingular points and the dimension of $S_{p-1}$ are both $\lfloor p/12\rfloor$ by the Hasse count and the level-one polynomial presentation, as in [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md). This proves existence and uniqueness in (1).

For a cyclic subgroup $C$ of prime order $\ell\ne p$ use the normalized target frame on $E/C$, and write $b_C=\sum_{R\in C\setminus\{0\}}X(R)$, $f_C(E)=f(E/C)$. We use
$$
      \theta_C=\ell\theta-b_C,\qquad \beta_C=\ell\beta,\qquad
           (\partial f)_C=\ell\partial(f_C)+w b_C f_C              \tag{3}
$$
for $f$ of weight $w$. The first two are the transport identities of R1763. For the third, on the complex lattice with $C=\langle1/\ell\rangle$ we have $f_C(\tau)=\ell^w f(\ell\tau)$ and $\partial$ is the Serre derivative. By the logarithmic derivative formula in §1 of [the supersingular translation mass theorem](R2119-the-exact-supersingular-mass-of-the-isogeny-translations.md),
$\ell E_2(\ell\tau)-E_2(\tau)=-12 b_C/\ell$. Substitution gives (3) with its displayed sign. The identity is algebraic on the cyclic marking, and descends and reduces integrally since the derivation extends over the prime-to-$p$ marking by étaleness. For $w=p-1$ the $b_C$ terms in the numerator cancel modulo $p$ and
$$
    \mathcal B_\ell U_f=U_{\ell T_\ell f}
$$
since $\sum_C f_C=\ell T_\ell f$. Conjugation permutes the kernels. The disjoint Hecke support theorem gives the asserted disjointness between the constant-in-the-lift summand and this second summand, including on composition factors and after omitting finitely many primes. Its weight argument applies to all of $S_{p-1}$.

Let $\mathcal C$ be the span of the lifted CM vectors. It is stable under the divisor Brandt operators, as proved in [the angular edge injection theorem, §5](R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md). Hence its annihilator on functions is Hecke stable. On the sum (1) the projector onto either summand belongs to the Hecke algebra by disjointness and the Chinese remainder theorem applied to the finite-dimensional commutative Hecke image. This proves the separate trace assertions.

## 2. Many inert discriminants with a private reduction

Fix $0<\epsilon<1/6$ and put $X=p^{2/3-\epsilon}$. Use the positive squarefree integers $D\in[X/2,X]$, $D\equiv3\bmod4$, such that $(-D/p)=-1$. There are $\gg X$ of them. Indeed the unweighted squarefree progression has positive density by Möbius inversion. To impose the sign use the same inversion and the Pólya–Vinogradov bound on the remaining progression sum, giving a total character error
$$
           \ll\sum_{a\le\sqrt X}\min(X/a^2,\sqrt p\log p)
                      \ll X^{1/2}p^{1/4}(\log p)^{1/2}=o(X).
$$
The progression version follows also by using the principal and nonprincipal characters modulo four on the odd terms. These are all fundamental discriminants $-D$. By the imaginary quadratic class number formula and the Siegel bound the corresponding class numbers are $X^{1/2+o(1)}$, uniformly in this range.

For each such $D$ we claim that at least one of its CM classes has a nonelliptic supersingular reduction which occurs exactly once among the classes for **all** discriminants in this collection. We prove a collision estimate. For a fixed $D$ count pairs consisting of one of its classes and a distinct class from this collection with the same special invariant. Include collisions with the two elliptic invariants by allowing the second discriminant to be $-3$ or $-4$ as well whenever that invariant is supersingular.

After identifying the common special curve, its geometric endomorphism ring is a maximal order in the definite quaternion algebra $B_{p,\infty}$. The images of $\sqrt{-D},\sqrt{-d}$ under the CM actions are pure quaternions $v,w$ of squares $-D,-d$, respectively. The first embedding contains $(1+v)/2$ integrally. Put $s=-\operatorname{trd}(vw)/2\in\mathbf Z$, integral since $v\equiv-1$ modulo twice the order and $\operatorname{trd}w=0$. One has
$$
                    Dd-s^2=pm>0.                                  \tag{4}
$$
For strict positivity, dependence would put the two elements in the same quadratic field and force $d=D$, $w=\pm v$ in the range under consideration. Then the special embedding up to conjugation on its domain determines the same CM lift. In detail the special prime-to-$p$ endomorphism $v$ acts by quotient by the lifted kernel on the deformation space with special identification. Its two de Rham eigenvalues are opposite nonzero scalars, so the derivative on the tangent space is $-1$. The fixed lift is unique by Hensel as in §5 of [the supersingular CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md). It is unchanged upon replacing $v$ by $-v$. The CM invariants therefore agree in characteristic zero, forcing the same class. For divisibility in (4), reduce at the unique maximal ideal of the local maximal order at $p$. Its residue field is $\mathbf F_{p^2}$, and the images of the two pure quaternions belong to the one-dimensional trace-zero line. Thus the determinant of their norm pairing is zero modulo $p$.

For given $D,d,s$ satisfying (4) there are at most $X^{o(1)}$ such class pairs. We give details for uniformity. The relations $v^2=-D$, $w^2=-d$ and $vw+wv=-2s$ determine the algebra generated by $v,w$, with basis $1,v,w,vw$ by (4), so Skolem–Noether gives one rational simultaneous conjugacy class of ordered pairs. Fix a representative. At $p$ the maximal order is unique. At any other finite prime $r$ a maximal order containing $v,w,(1+v)/2$ is the endomorphism ring of a homothety class of rank-two $\mathbf Z_r$ lattices stable under the maximal quadratic order of $\mathbf Q(\sqrt{-D})$ at $r$. These are fractional ideals up to $\mathbf Q_r^\times$. At an inert prime there is one possibility and at a ramified prime at most two. At a split prime diagonalize the quadratic algebra and take the lattices $r^j\mathbf Z_r\oplus\mathbf Z_r$. The product of the off-diagonal entries of $w$ is $-(Dd-s^2)/D$, so stability allows at most $1+v_r(Dd-s^2)$ integers $j$. This also works at two, since $(1+v)/2$ acts and the quadratic order is maximal. Thus the number of global maximal orders containing this fixed marked pair is at most
$$
                    2^{\omega(D)}\tau(Dd-s^2)=X^{o(1)} .
$$
Here one uses that a lattice is determined by all its localizations. The local maximal orders and their quadratic lattices can equally be read in the usual split matrix model of the local quaternion algebra.

For clarity about markings, one may use the classical Deuring ideal correspondence, e.g. J. Voight, [*Quaternion Algebras*](https://jvoight.github.io/quat-book.pdf#page=790), Springer (2021), Chapter 42. For a fixed maximal order type there are at most two supersingular isomorphism classes. Indeed the fibres of the map from ideal classes to order types are given by two-sided ideals modulo principal scalar ideals. At split primes these ideals are scalar and at $p$ the radical squares to $(p)$, giving at most two. The number of identifications of a fixed maximal order with one of these endomorphism rings modulo conjugation by units is also at most two. By Skolem–Noether this is the normalizer modulo rational scalars and units, and the corresponding principal two-sided ideals give the same bound. For a fixed pair of special embeddings the fixed-lift argument above determines the CM invariants uniquely, with the elliptic second discriminants harmless as each has just one class. Thus the marked count differs from the preceding order count by at most an absolute factor.

For the fixed $D$, equation (4) gives $1\le m\le X^2/p$ and $|s|\le X$. For each $m$ the congruence $s^2\equiv-pm\bmod D$ has at most $2^{\omega(D)}$ roots since $D$ is squarefree. The interval covers at most a bounded number of periods. The pair $s,m$ determines $d$. We conclude that the number of colliding classes for each $D$ is at most
$$
                 (X^2/p) X^{o(1)}=o(h(-D)).
$$
Since $X^{3/2}/p=p^{-3\epsilon/2}$, this is less than the class number for all sufficiently large $p$, proving the claim.

## 3. Interpolation and rank

Write $p-1=12r+4a+6b$ with $a,b\in\{0,1\}$. The number of distinct nonelliptic supersingular invariants in the collection is at most $X^{3/2+o(1)}=o(p)$. Use the forms
$$
                 f=\Delta^r E_4^a E_6^b P(j),\qquad \deg P<r .
$$
They are holomorphic cusp forms of weight $p-1$. We may impose $P=0$ at every nonelliptic special invariant in the collection and prescribe its first derivative arbitrarily at every one of these invariants. Impose also a double zero at each elliptic invariant to avoid any contribution there. These conditions are independent by ordinary polynomial interpolation with first derivatives, since the required degree is less than $r$ for all sufficiently large $p$. At a nonelliptic invariant $\Delta,E_4,E_6$ and $\partial j$ are all nonzero, the last assertion following from $\partial j=-j E_6/E_4$. Therefore at the selected class of each discriminant the value of $-\partial f/\beta$ may be prescribed arbitrarily, and it may be set to zero at every other nonelliptic invariant of the collection. The $\theta f$ term vanishes throughout. The elliptic contributions are zero by the imposed extra zeros.

The multiset of CM lifts for each discriminant is invariant under $\iota$, since local Frobenius permutes its CM invariants and the good scalar-Frobenius model of each is unique up to isomorphism. Thus summing $U_f+U_f\circ\iota$ gives twice the sum of $U_f$ for each discriminant, also for coefficients of $f$ outside $\mathbf F_p$. Consequently the trace functionals on $S_{p-1}$ for these discriminants are linearly independent. This proves (2) on letting $\epsilon$ be arbitrarily small.
