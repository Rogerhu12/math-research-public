# The exact local normalizer level at the two elliptic curves with extra automorphisms

Let $p>37$. Suppose that the residual representation of an original non-CM elliptic curve $E/\mathbf Q$ is exceptional, and work at $p$. The residual nonsplit Cartan quotient is unramified quadratic at $p$. In a minimal short equation $y^2=x^3+ax+b$ let $\delta=v_p(\Delta)$ and let $e$ be the semistability defect. Suppose $e\in\{3,4,6\}$. Set
$$
 n_0=\begin{cases}
 \lfloor v_p(j)/3\rfloor &e=3,6,\\
 \lfloor v_p(j-1728)/2\rfloor &e=4 .
 \end{cases}
$$
For every positive integer $h$, the local representation on $E[p^h]$ is contained in a nonsplit Cartan normalizer up to conjugation if and only if $h\le n_0$. In this range it is isomorphic, on the full local Galois group, to the $p^h$-torsion of the following curve in the original coordinates:
$$
 \begin{array}{c|c}
 e=3,6& y^2=x^3+b\\
 e=4& y^2=x^3+ax .
 \end{array}                                                       \tag{1}
$$
If $n_0\ge2$, the entire local $p$-adic image is the full inverse image of its reduction modulo $p^{n_0}$, taken in $\operatorname{GL}_2(\mathbf Z_p)$. In the original global problem these conclusions apply at each actual normalizer prime regardless of its associated quadratic field. Studnia, Corollaries A.2, A.3 and 4.32, proves the displayed exact level for every $n_0$, and Bisatt, Furio and Lombardo, Theorem 5.1, gives the full inverse-image assertion also when $n_0=1$. Studnia, §2.7 and Corollary 4.25, also identifies a truncated finite flat group with its unramified Lubin–Tate model. The argument below gives an independent graph-isogeny proof and identifies the explicit twist in (1) in the original coordinates over the full local field. The diagonal character extracted from the *next* torsion levels and its global arithmetic are treated in a [separate note](2026-12-08-a-character-at-twice-the-actual-cartan-level-and-its-exact-tame-conductor.md). [Studnia, submitted 27 November 2026](https://arxiv.org/abs/2611.37466). [Bisatt, Furio and Lombardo](https://arxiv.org/pdf/2603.04021).

## The descent automorphism on the finite group

Write $\mathscr O=\mathbf Z_{p^2}$ and $L=\mathbf Q_{p^2}(\pi)$ where $\pi^{12}=p$. Its residue field is $k=\mathbf F_{p^2}$. Scaling the coordinates by $\pi^{2\delta},\pi^{3\delta}$ gives an elliptic scheme $\mathcal A$ over $\mathcal O_L$ with good supersingular reduction $A_0/k$. Its short coefficients are $a'=\pi^{-4\delta}a$, $b'=\pi^{-6\delta}b$. For a generator of $\operatorname{Gal}(L/\mathbf Q_{p^2})$ sending $\pi$ to $\zeta\pi$, the descent isomorphism induces on $A_0$ a coordinate scaling $u$ with scale factor $\zeta^{\pm\delta}$. Its order is $e=12/\gcd(12,\delta)$ and it is defined over $k$. When $e=3,6$, $a'$ has positive valuation, $b'$ is a unit and $p\equiv2\bmod3$. When $e=4$ the roles of the coefficients are reversed and $p\equiv3\bmod4$. These assertions, the short equation, and the residual inertia used below are in [R294](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

Assume the local torsion at $P=p^h$ lies in a nonsplit Cartan normalizer. Its rotation subgroup over $\mathbf Q_{p^2}$ is the Cartan part: reduction preserves the two cosets and the residual Cartan is unique. Indeed the known tame inertia element with projective order at least $(p+1)/3>2$ belongs to any such residual Cartan and determines it by its centralizer. The quotient character is consequently the original unramified quadratic one. All multiplications by $\mathscr O/P$ on $E[P]$ extend over $\mathcal O_L$ to the finite flat group $\mathcal A[P]$ by Raynaud's small-ramification full faithfulness. Because the generic scalar action is already defined over $\mathbf Q_{p^2}$, uniqueness also makes these endomorphisms commute with the semilinear descent isomorphisms. After reduction, $u[P]$ commutes with the resulting scalar action.

The centralizer of this action among endomorphisms of $A_0[P]$ over $k$ consists precisely of the scalars $\mathscr O/P$. To prove it, take the contravariant Dieudonné module, free of rank two over $W_h(k)=\mathscr O/P$, and split it using the two embeddings of the coefficient ring. Its semilinear $F$ exchanges the two summands. On the $p$-torsion $F$ has rank one, as for any elliptic curve over a perfect field, so neither summand can vanish. Both are free lines by reduction. At least one of the two coefficients of $F$ is a unit. A coefficient-linear endomorphism is diagonal, with entries $d_0,d_1\in W_h(k)$. This unit arrow forces one entry to be the Witt conjugate of the other. Every such pair is already a scalar in the given action. Dieudonné full faithfulness proves the assertion. It follows that the particular endomorphism $u[P]$ of the special fibre has a finite-flat lift $v$ on $\mathcal A[P]$. No action on the full $p$-divisible group of the original curve is used here.

## Recovering the Hodge filtration with a graph quotient

Put $R=\mathcal O_L/(P)$, and let $\mathcal B=\mathcal A^2/\operatorname{Graph}(v)$, an abelian scheme, with quotient isogeny $f$. Identify its special fibre with $A_0^2$ using the degree-$P^2$ isogeny
$$
             f_0(x,y)=([P]x,y-u x).
$$
The kernel is exactly the given special-fibre graph. The surjection $R\to k$ has locally nilpotent divided powers on the ideal generated by $\pi$, induced by $z\mapsto z^m/m!$ in characteristic zero. In fact
$v_\pi(\pi^m/m!)=m-12v_p(m!)\ge m(1-12/(p-1))$.
The same linear lower bound applies to products of divided powers by their total degree and descends to the quotient: the divided powers of a multiple of $P$ remain multiples of $P$, and the binomial identity handles a change of lift. These divided powers agree with those on the image of $p\mathbf Z_p$.

Let $D=H^1_{\rm cris}(A_0)(R)$ and let $\mathcal L\subset D$ be the Hodge line of $\mathcal A_R$. The crystalline realization is functorial and the lift $f_R$ preserves the Hodge filtrations. In the indicated coordinates its action is
$$
    f_0^*:D\oplus D\longrightarrow D\oplus D,\qquad
       (z_1,z_2)\longmapsto(-u^*z_2,z_2),
$$
since multiplication by $P$ is zero in $R$. Therefore the second projection of $\operatorname{Fil}^1(\mathcal B_R)$ lands in $\mathcal L$, and $u^*$ sends every element of that image back into $\mathcal L$. The image equals $\mathcal L$ by Nakayama: modulo $\pi$, $\mathcal B_0=A_0^2$ and its Hodge fibre is the direct sum of the two original lines. The Grothendieck–Messing criterion for homomorphisms of abelian schemes now lifts the original $u$ to an endomorphism of $\mathcal A_R$. Uniqueness lifts $u^e=1$, so this endomorphism is an automorphism. This proves the required lifting assertion only over the specified nilpotent thickening. See Grothendieck, *Groupes de Barsotti–Tate et cristaux de Dieudonné*, Théorème V.4.3, also numbered 5.4.3. [Theorem and functor](https://www.etale.site/latex/misc/cristaux-eng.pdf#page=50).

An automorphism fixing the origin of a short Weierstrass equation over $R$, where 2 and 3 are units, is $(x,y)\mapsto(c^2x,c^3y)$ with $c\in R^\times$. This follows by comparing the $xy,y,x^2$ coefficients in the general admissible change of variables. The residue of $c$ has order $e$. When $e=3,6$, $c^4-1$ is a unit, forcing $a'=0$ in $R$; when $e=4$, $c^6-1$ is a unit, forcing $b'=0$ in $R$. Because the good discriminant is a unit, these are exactly the necessary inequalities
$$
              v_p(j)\ge3h\quad(e=3,6),\qquad
              v_p(j-1728)\ge2h\quad(e=4).                         \tag{2}
$$

## Sufficiency over the full local Galois group

Suppose (2) holds. In the first case $\delta\in\{2,4,8,10\}$ and $v_p(j)=3v_p(a)-\delta$ is not divisible by three. Thus $M=v_p(a')=v_p(j)/3\ge h+1/3$. In the second case $\delta\in\{3,9\}$ and $v_p(j-1728)=2v_p(b)-\delta$ is odd, so $M=v_p(b')\ge h+1/2$. The good models of $E$ and (1) have identical equations over $\mathcal O_{\mathbf C_p}/\{x:v_p(x)\ge M\}$. Their group laws on this quotient agree, since the equations and the identity sections agree. For each element of the local Galois group, descent on both good models is induced by the same coordinate scaling using the original $\pi^\delta$.

Given $Q\in E[P]$, reduce on the good model at depth $M$ and take any smooth lift $Q'$ on the second curve with the same reduction. Smooth lifting here can equally be carried out by the usual Hensel lemma in a smooth parameter chart. Then $[P]Q'$ belongs to the one-dimensional formal group at depth $M$. Its logarithm divided by $P$ has depth at least $M-h>1/(p-1)$. On this ball the integral formal-group logarithm and exponential are inverse isometries. Subtracting the exponential of this quotient from $Q'$ gives a $P$-torsion point congruent to $Q$ at depth $M-h$. It is the unique such torsion point since the ball of depth $M-h$ has no $p$-power torsion. Uniqueness gives additivity, the inverse by exchanging the curves, and equivariance for the original $G_{\mathbf Q_p}$ by the identical descent scalings. The comparison curve in (1) has CM by the maximal order of the relevant quadratic field, which is inert at $p$. Its entire local torsion image lies in the nonsplit Cartan normalizer. This proves sufficiency at exactly the stated level.

## The first layer outside the normalizer

Assume $n=n_0\ge2$. Set $G_i=\rho_{E,p^i}(G_{\mathbf Q_p})$, and identify the Cartan at level $n$ using (1). Its wild inertia contains every $1+pz\bmod p^n$ with $z\in\mathscr O$. This follows either from (1) and the CM Lubin–Tate character (its finite twist has order prime to $p$), or from the [finite-flat inertia comparison](2026-12-08-full-depth-inertia-and-principal-ideals-for-the-original-cartan-representation.md). Write
$$
 V=\{X\in M_2(\mathbf F_p): 1+p^nX\in G_{n+1}\},\qquad
 \mathfrak c=\mathbf F_{p^2}\subset M_2(\mathbf F_p).
$$
For each $x\in\mathfrak c$, lift $1+p^{n-1}x$ to $G_{n+1}$ and take its $p$th power. This gives $1+p^n x$ at level $n+1$, including $n=2$, so $\mathfrak c\subset V$. Modulo $\mathfrak c$ the remaining space is $\mathfrak c\sigma$, with $\sigma$ the nontrivial field automorphism. Choose $t$ in residual inertia with $t/t^p$ of order greater than two, using [R294](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Conjugation by $t$ on $\mathfrak c\sigma$ acts as multiplication by $t/t^p$, which is not in $\mathbf F_p$, since it has norm one and order greater than two. Hence this two-dimensional quotient is irreducible under $t$, and $V$ is $\mathfrak c$ or $M_2(\mathbf F_p)$.

Suppose $V=\mathfrak c$. Lift $t$ to an element $T\in G_{n+1}$ of its own prime-to-$p$ order. Indeed remove the $p$-part of the order of any lift by a power congruent to $1$ modulo the order of $t$. The centralizer of $T$ is the unit group $C$ of an unramified quadratic algebra, because its characteristic polynomial has distinct conjugate roots modulo $p$; the defining rank-two representation is free of rank one over this algebra. Modulo $p^n$ this centralizer is the given Cartan: $T$ lies in the rotation coset there and generates its algebra by reduction and Nakayama.

For every element $g$ of the rotational subgroup of $G_{n+1}$, $g$ belongs to $C$ modulo $p^n$. Choose an invertible $c$ in that algebra lifting it. The commutator of $g$ with $T$ lies in $1+p^nV$ and its coefficient in $M_2(\mathbf F_p)$ lies in $\mathfrak c\sigma$: writing $g=(1+p^nY)c$, the coefficient is $(1-\operatorname{Ad}(t))Y$. Its $\mathfrak c$-component is zero. Thus the commutator vanishes and $g\in C$. The rotational subgroup contains $T$, so its centralizer is exactly $C$. As the rotation subgroup is normal in $G_{n+1}$, the latter must normalize $C$. This contradicts the necessity of (2) at $n+1$. Therefore $V=M_2(\mathbf F_p)$. Taking successive $p$th powers continues the entire congruence quotient at every deeper layer. Closedness of the Galois image then identifies the local image with the full inverse image of $G_n$.

In particular at an original prime with $e\ge3$ and $n_0\ge2$, no determinant or index is lost from the local principal congruence group $1+p^{n_0}M_2(\mathbf Z_p)$. The global image contains this group as well. The exceptional first-layer question remains when $h=1$, and the assertion about the full inverse image here assumes $n_0\ge2$. For the original reduced fraction $j=m/d$, $d>0$, (2) also gives the simultaneous divisibilities $\prod_{e_p=3,6}p^{3h_p}\mid m$ and $\prod_{e_p=4}p^{2h_p}\mid m-1728d$ over the original primes of the indicated defects and their actual global normalizer depths. The local result imposes no bound on the valuations of these rational integers as $E$ varies.
