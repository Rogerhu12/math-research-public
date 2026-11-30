# The entire Miller symbol as the regulator of a fixed Mordell–Weil divisor

**已证明。** 在同一辅助射线上，原逆标 Miller 函数的全轨道 Milnor 符号经一个素数校正后，等于固定有理点除子与常函数的高阶 Chow 调节子。等式在每个预先给定的 $p^a$ 精度上全域成立，系数是由两条真实 Frobenius 读数唯一决定的单位。约化后它给物理权四 Bockstein 的全局值。

Let $a\ge2$, $n=p^a$, $E=E_{137}$, $A=E[n]$, $M=A(1)$, and fix the rational point $P\in E(\mathbf Q)$ used in the original auxiliary-prime choice. Take a prime $q$ supplied by [the singular transpose](R1082-singular-transpose-of-the-original-inverse-miller-value.md), with $a_q(h_1)=pu\bmod p^a$, $u$ a unit. All choices of the study prime and the CM packets remain those of that result. The inverse-label orbit class is $Z_a\in H^1(\mathbf Q,A)$. Take the residue convention
$$
 \partial(\text{unramified class}\smile\kappa(\text{uniformizer}))
       =\text{residue-field class}.
$$
The arithmetic Frobenius in the degree-two unramified extension of $\mathbf Q_q$ is denoted by $F_Q$, $Q=q^2$.

### Two primitive evaluations in the same cyclic group

On $A$ one has $F_Q=1$. The rational Frobenius $F_q$ has square one, determinant $-1\bmod n$, and distinct residual roots $+1,-1$. The integral idempotents $(1\pm F_q)/2$ therefore have free rank one over $\mathbf Z/n$. Two well-defined values in the positive summand are
$$
             z=Z_a(F_Q),\qquad x=\kappa_n(P)(F_Q).
$$
Indeed each class is unramified, and both are descended from $\mathbf Q_q$. The entire signed orbit calculation gives $z$ exact order $n$. Before the fixed Weil, Gaussian and isogeny identifications, it equals $-2w_a^\vee(S_0)\otimes\kappa_n(A_q^-)(F_Q)$, where $A_q^-$ retains the two exceptional translated CM contributions. For $x$ use the good-reduction Kummer map. The choice $P\bmod pE(\mathbf F_q)\ne0$ persists over $\mathbf F_{q^2}$ by restriction and trace, whose composition is $2$. The reduction of $x$ modulo $p$ is consequently nonzero, and $x$ generates the positive summand. There is a unique unit $c=c_{a,q}\in(\mathbf Z/n)^\times$ such that $z=cx$. It uses no assumption that $q+1$ has valuation exactly $a$. For an explicit normalization choose any generator $v$ of the negative summand. The Weil pairing sends $e_n(x,v)$ to a primitive root in the sense that this root has order $n$: both eigensummands are isotropic and their pairing is perfect. The unique solution of
$$
                       e_n(z,v)=e_n(x,v)^c
$$
gives this same $c$, independently of $v$. In particular the fixed rational point has entered with its actual local Kummer value.

### One auxiliary prime clears the extra ramification of both cups

Let $S$ be the finite set of primes outside $2,137,p,q$ where $Z_a$ is ramified. The class of $P$ is unramified at every good prime different from $p$, because $[n]$ is étale on the good elliptic model. Let $L$ be the composite affine field of the cocycles $Z_a,\kappa_n(P)$ and the coefficient field $K=\mathbf Q(A)$. A change of representatives conjugates the affine description and does not change the splitting condition used here. The kernel over $K$ embeds, equivariantly for conjugation, in $A\oplus A$. The image on $A$ contains the exact central scalar $-1$. For example supersingular inertia contains the residual scalar $-1$, and its prime-to-$p$ part in the finite matrix image lifts it to $-1$ since a prime-to-$p$ order matrix reducing to $-1$ and squaring to $1\bmod p$ is $-1$. A lift to the affine field acts by negation on the translations. Commutators with this lift contain every translation, since multiplication by $-2$ is invertible there. The maximal abelian subfield of $L/\mathbf Q$ is thus contained in $K$.

The extension $K/\mathbf Q$ is unramified outside $2,137,p$. Its Galois group is contained in the Gaussian semilinear group $(\mathcal O_I/p^a)^\times\rtimes\langle c_I\rangle$. The $p$-Sylow of the latter has exponent dividing $p^{a-1}$, so every abelian $p$-quotient of every subgroup has the same exponent bound. The intersection of $L$ with $\mathbf Q(\mu_{p^{a+1}},\mu_\ell:\ell\in S)$ is abelian and unramified at each $\ell\in S$. At such a prime the full factor $\operatorname{Gal}(\mathbf Q(\mu_\ell)/\mathbf Q)$ is inertia in this compositum, hence the intersection is contained in $\mathbf Q(\mu_{p^{a+1}})$. Its $p$-part has exponent at most $p^{a-1}$. Cyclicity of the cyclotomic $p$-part then places the entire intersection inside $\mathbf Q(\mu_{p^a})$.

Select a rational prime $r$ completely split in $L$, with
$$
              r\equiv q^{-1}\pmod\ell\quad(\ell\in S),
       \qquad r\equiv -q^{-1}\pmod {p^{a+1}} .
$$
Require $r$ outside all primes already used. These prescriptions agree on the intersection just computed because $q=-1\bmod p^a$, so Chebotarev gives infinitely many choices for the same fixed $p,a,q$ and the original CM divisors. Now $qr$ is a local $n$th power at every $\ell\in S$ and at $p$. At $\ell$ this follows from the pro-$\ell$ principal units. At $p$ use $(1+p\mathbf Z_p)^{p^a}=1+p^{a+1}\mathbf Z_p$ and that $-1$ is an $n$th power. At $r$ both affine cocycles are locally zero. At $2,137$, $H^1(\mathbf Q_\ell,A)=0$. Indeed the Gaussian inertia at $2$ and the quadratic twisting inertia at $137$ give zero invariants on $E[p]$ and its Cartier dual, so local duality and the local Euler characteristic at $\ell\ne p$ give the vanishing first modulo $p$ and then by dévissage at every depth. At every other prime outside $q$ both factors in each cup are unramified. The residue field has $p$-cohomological dimension one.

### Global equality, the full original symbol, and the fixed divisor

Put
$$
                  \Theta_{a,q}= Z_a\smile\kappa_n(qr)\in H^2(\mathbf Q,M).
$$
Its only nonzero rational localization is at $q$. Over the unramified quadratic completion the tame residue is exactly $z$, of order $n$, since $r$ is a $q$-adic unit. The cup $\kappa_n(P)\smile\kappa_n(qr)$ has the same support and residue $x$. At $q$ restriction to the quadratic completion is injective.

For the comparison over $\mathbf Q$ one needs injectivity at the original depth. By global duality the kernel of localization in $H^2(\mathbf Q,M)$ is dual to the locally trivial subgroup of $H^1(\mathbf Q,A^\vee)$, where $A^\vee=\operatorname{Hom}(A,\mathbf Z/n)$. If a class in degree one is locally trivial, its restriction to the kernel of the action on $A^\vee$ is a homomorphism and must be zero. Indeed any nonzero translation in its finite affine image is realized up to conjugacy by Frobenius at an unramified prime split in the coefficient field; the unramified evaluation there cannot be a coboundary. The class therefore inflates from the finite linear image, where the central scalar $-1$ acts by $-1$ on coefficients. The central-element lemma annihilates its $H^1$ by $2$, hence $H^1$ vanishes. Take the set of all places in the localization-kernel duality theorem. This is the localization-kernel pairing in [Milne, *Arithmetic Duality Theorems*, I.4, Theorem 4.10](https://www.jmilne.org/math/Books/ADTnot.pdf). The argument avoids dividing by the $p$-part of any splitting-field degree. At depth one the prime-to-$p$ coefficient field and coordinatewise Brauer–Hasse–Noether give the same conclusion.

Consequently the following equality, and the independence of the allowed $r$ in its left side, hold globally:
$$
             \Theta_{a,q}=c_{a,q}\,\kappa_n(P)\smile\kappa_n(qr).
$$
In particular $\Theta_{a,q}$ has exact order $p^a$. For the first-order physical connecting homomorphism in the preceding result, the actual strict companion $y$ satisfies globally
$$
             \beta_{h_1}(y)=u\,(\Theta_{a,q}\bmod p).
$$
Both localizations at $q$ have residue $u\bar z$ over the unramified quadratic completion and every other rational localization vanishes.

On the original sign-splitting field the left side of the integral cup equality has the explicit orbit expression
$$
   \sum_{[U]}\operatorname{Cor}_{k_0(U)/k_0}\!
      \left(w_a^\vee(U)\otimes h_n\{b_U,qr\}\right).
$$
Here $h_n\{b,c\}=\kappa_n(b)\smile\kappa_n(c)$, the signed descent and the original Gaussian and Weil identifications follow the orbit construction, and imprimitive labels keep their $p^j$ times inverse weights. The projection formula gives the displayed expression before descending the quadratic sign. By bilinearity and norm compatibility it evaluates the single Milnor symbol $\{F,qr\}$ on the entire signed translated divisors in $b_U=F((\tau_{U+S})_*H)/F((\tau_{U-S})_*H)$. Split the signed divisors only for computing their field norms, retaining every closed point with its full multiplicity. The formula is insensitive to scaling $F$ since these evaluation divisors have degree zero.

On the right, the rational divisor $D_P=(P)-(O)$ gives a line bundle in $\operatorname{Pic}^0(E)$ and a decomposable higher Chow class $D_P\cdot qr\in CH^2(E,1)$, the product of a divisor and the unit $qr\in CH^1(\mathbf Q,1)$. The finite étale realization is the product of its first Chern class with the Kummer class of $qr$. The Kummer sequence for the Picard scheme identifies the degree-one Hochschild–Serre edge of the degree-zero Chern class with the Kummer image of $P$ under $E\simeq\operatorname{Pic}^0(E)$. Use the integral projector $\Delta-(O\times E)-(E\times O)$. In the base-first Hochschild–Serre convention fix the edge of $c_1(D_P)$ to be $+\kappa_n(P)$ with the above Picard identification. Its bidegree is $(1,1)$. In the product with the pullback of $\kappa_n(qr)$ on the right its geometric degree one crosses a base degree one, giving a minus sign. Thus the edge of the negative of the decomposable regulator equals $\kappa_n(P)\smile\kappa_n(qr)$. With the convention that a right uniformizer is removed with positive sign, its geometric vertical boundary is correspondingly $-c_1(D_P)$ over $\mathbf F_{q^2}$. The two signs occur in different grades of the same diagram. Reversing the Picard Kummer edge convention reverses the orientation of that product. This supplies the actual fixed-divisor motivic realization with the independently determined unit $c_{a,q}$. At $r$ the divisor is locally $n$-divisible by the affine splitting choice. This identity supplies a marked finite-coefficient regulator. A comparison from it to the original complete weight-four toric period remains necessary.
