# Vanishing of all the ramified coefficients of a first-lift Zagier representative

Let $p>37$, $h=(p-1)/2$, $\chi=(-1)^h$. Use the Hasse lift $H=E_{p-1}$ and $B=\partial H$ of [the inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md), with $\beta$ the reduction of $B$ on the supersingular locus. Use also the quaternionic coefficient conventions of [the simultaneous ternary vanishing theorem](R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md) including [the explicit correction (15)](R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md). Suppose $f\in S_{p-1}$ and that $U_f$ kills every inert CM trace, and write $g=g_f\in S_{p+3}$ for the interpolation in (13) of the correction formula,
$$
                       g(x^\varphi)=\beta_x^2 f(x).
$$
Use the scalar-Frobenius frames with $\beta_x\in\mathbf F_p^\times$ as in the inert trace form theorem. Write $\sharp$ for inverse Frobenius on coefficients. In characteristic zero choose integral lifts of $g,f^\sharp$ over an unramified ring containing their coefficients.

**Theorem (proved).** Put
$$
    R_*=\frac{gH}{B^2}-\frac23\frac{H^2\partial g}{B^3}
                            -p\frac{(\partial f^\sharp)^p}{B^p}.     \tag{1}
$$
Take an integral polynomial $P(J)$ of degree $<p$ representing (1) modulo the cube of a monic lift of the polynomial of the supersingular invariants, with zero constant coefficient in its expansion at infinity. Such a choice always exists. Then
$$
        t_D(P)\equiv0\pmod{p^2}
        \quad\text{if}\quad (-D/p)=-1\quad\text{or}\quad p\mid D .   \tag{2}
$$
Here $t_D$ is the imprimitive weighted trace as in the inert trace form theorem. Moreover the weak weight-$3/2$ Zagier form $G$ of $P$ vanishes modulo $p$ at all the supersingular points of level four, and $U_pG$ is zero modulo $p^2$ on expansions.

## 1. Existence and the unramified comparison

Formula (1) has weight zero and is an integral rational function of $J$ regular at the supersingular reductions, since its denominators use powers of $B$. This follows as for (10) of the inert trace form theorem, by putting the terms over a common power of $B$ of weight divisible by twelve and dividing both parts by the matching power of $\Delta$. Write $S$ for the monic supersingular polynomial and $s=\deg S$. Reduction modulo $\widehat S^3$ for a monic integral lift $\widehat S$ gives an integral polynomial of degree $<3s$. To adjust the constant coefficient one can add a multiple of $\widehat S^3 J^m$ with $0\le m\le p-1-3s$. We check that one of these has constant coefficient a unit.

Otherwise the same parameter change at infinity as in §5 of the inert trace form theorem gives, with $A_0$ the polynomial part of $S(J)^3 E_4/E_6$ there,
$$
           A_0(0)=0,\qquad
           R=\frac{A_0(J)E_6}{S(J)^3 E_4}=1+O(q^p).
$$
The form $H^7R$ is holomorphic of weight $7p-5$. At supersingular $J=0$ the pole bound is $9+1-3=7$ using the vanishing constant coefficient of $A_0$, and at supersingular $1728$ it is $6-1=5$. Nonelliptic pole orders are at most three. At ordinary zero there is no pole. Applying modular theta gives zero by the valence bound in weight $8p-4$. As in the cited proof we may divide out five factors of $H$ successively with unchanged expansions, since the weights before the divisions are prime to $p$. The remaining weight-$2p$ form is a $p$th power by its vanishing Serre and weight derivatives. There is no nonzero weight-two form at level one, giving the required contradiction.

At an unramified lift $E$ above $x$ the first-lift formula $\overline{H(E)/p}=\theta(E)^p/\beta_x$ gives
$$
            \overline{P(J(E))/p}= U_f(E^\varphi).
$$
Here $\widehat S(J(E))$ is divisible by $p$, the term with $H^2$ makes no contribution and $\beta_{x^\varphi}=\beta_x$. Summing proves the inert part of (2). In the notation of the inert trace form theorem, $X_P=0$.

## 2. The normalized period parameter at a supersingular curve

Use the crystalline basis of the explicit correction formula, lifting $\omega=dX/(2Y),\ \eta=X\omega$. In its notation we have
$$
                              \kappa_x=-\beta_x^{-2}.               \tag{3}
$$
Indeed on the short family the pullback by relative Frobenius on de Rham cohomology maps the conjugate $\eta$ to $\lambda_0\omega+H\eta$, by Cartier duality. It is horizontal for the Gauss–Manin connection, with horizontal source basis on the Frobenius pullback. The Serre field $\partial$ gives $\nabla_\partial\omega=\eta$, and $\nabla_\partial\eta$ has zero $\eta$ coefficient by the constant cup product. For the first identity differentiate $Y^2=X^3+AX+B_0$ along $6B_0\partial_A-\tfrac43 A^2\partial_{B_0}$. Subtracting $\eta$ from the formal derivative leaves $-d(X^2/Y)-(2A/3)d(1/Y)$. Thus $\lambda_0=-\partial H$. In the crystalline basis the matrix of semilinear Frobenius has columns $(0,p\widetilde\kappa_x\lambda)$ and $(\lambda,0)$ with $\bar\lambda=-\beta_x$. Its determinant divided by $p$ reduces to one, since Frobenius scales the cup product by $p$ and the basis pairing reduces to a nonzero constant in $\mathbf F_p$. This gives (3).

On the deformation disc use the crystalline Hodge line spanned by $\widetilde\omega+z\widetilde\eta$ as local coordinate on the lifts needed below. First work over the integers of an unramified extension or a ramified quadratic extension thereof. The maximal ideal has the canonical divided powers in these rings and their finite quotients, since the absolute ramification index is at most two and $p>37$. Apply the Grothendieck–Messing deformation theorem for abelian schemes over the divided-power thickenings of the residue field, with the crystalline module evaluated on those thickenings. It gives the unique deformation with a specified lifting Hodge line, and an endomorphism lifts precisely when it preserves that line. One may apply this at all finite orders and pass to the limit, using the deformation space with auxiliary fine tame marking and rigidity of endomorphisms. See W. Messing, *The crystals associated to Barsotti–Tate groups: with applications to abelian schemes* (1972), Chapter V.

For a function of the lift, through the precision needed modulo the cube of the maximal ideal in ramification degree two, its constant term is its value on the lift $z=0$, and the first two nonconstant coefficients modulo $p$ are given by the Serre Taylor parameter. Indeed along the formal Serre arc of order two in the special fibre the de Rham class of $\omega$ in flat coordinates is
$$
               \omega+z_0\eta+\frac{z_0^2}{2}\nabla_\partial\eta .
$$
The last derivative is a multiple of $\omega$, so the Hodge slope is $z_0$ through order two. This is the divided-power Taylor rule for the crystal, or follows directly by differentiating in the flat trivialization. The same coefficients govern the mixed-characteristic evaluation. The Taylor rule about the lift $z=0$ only uses degrees zero through two, since powers of the maximal ideal of divided-power degree at least three lie in its ordinary cube in this ramification range. In more detail $n-2v_p(n!)\ge3$ for $n\ge3$. Thus a coefficient modulo $p$ in positive degree and the exact constant modulo $p^2$ suffice for the trace modulo $p^2$.

At the lift $z=0$ one has $H\equiv0\bmod p^2$. To see this take a pure endomorphism in $L_x$ with $t$ a unit and $b=0$ modulo $p$, by the local coordinates of the simultaneous theta theorem. In the crystalline matrix (14) its lower left entry is divisible by $p^2$. It thus preserves the line $z=0$ modulo $p^2$, giving its unramified fixed lift to that accuracy. The fixed-lift formula $\theta=b/(2t)$ implies the desired Hasse congruence.

Consequently the first coefficients of $P$ on the disc, written $r_0+r_1 z+r_2 z^2$, are
$$
   \overline{r_0/p}=-\partial f(x^\varphi)/\beta_x,\qquad
   \bar r_1=g(x)/\beta_x,\qquad
   \bar r_2=\partial g(x)/(3\beta_x).                               \tag{4}
$$
Indeed $\partial B=0$ on the supersingular locus in characteristic $p$ and the two terms involving $g$ in (1) contribute $1-2/3$ times $\partial g/\beta$ in degree two. The congruence with (1) modulo $\widehat S^3$ suffices even for ramified lifts, since on a quadratic pair a trace in the cube of the maximal ideal is divisible by $p^2$.

## 3. The ramified pair and the dual ternary series

Let $D>0$ with $p\nmid D$. The vectors $v^\#\in L_x^\#$ of norm $4p N(v^\#)=D$ correspond exactly to trace-zero endomorphisms $v=2p v^\#$ in $R_x$ of norm $pD$. At two the model in the simultaneous ternary theorem has dual coordinates in $(\frac12\mathbf Z_2,\frac14\mathbf Z_2,\frac14\mathbf Z_2)$, so multiplication by two gives all integral trace-zero matrices. At $p$ divisibility of the norm by $p$ forces the first integral coordinate to be divisible by $p$ and leaves the two binary coordinates unrestricted. This is exactly $p L_x^\#$ there. At other primes the assertion is immediate.

Write the crystalline matrix of $v$ as
$$
                  2\begin{pmatrix}
                   p\tilde t&\tilde b\\
                   p\widetilde\kappa_x\tilde b^\varphi&-p\tilde t
                  \end{pmatrix}.
$$
The reduction $b=\overline{\tilde b}$ is nonzero. Its stable lifting Hodge lines satisfy
$$
              \tilde b z^2+2p\tilde t z-p\widetilde\kappa_x
                                      \tilde b^\varphi=0.
$$
This gives two distinct quadratic lifts $E_\pm$, with opposite differential roots, by the divided-power argument. For completeness these exhaust the characteristic-zero lifts even over larger extensions. Use the prime-to-$p$ endomorphism $1+v$ to obtain the fixed-point equation for quotient by its lifted kernel on the marked deformation disc. On the special fibre its matrix on de Rham cohomology at the base point is $\left(\begin{smallmatrix}1&2b\\0&1\end{smallmatrix}\right)$. On deformations over the residue field truncated through degree two, functoriality of the Hodge line gives the projective action or its inverse, hence a fixed-point equation of order exactly two since $b\ne0$. Weierstrass preparation gives at most two characteristic-zero fixed lifts. Lifting $v$ is equivalent to lifting $1+v$, so these are all the lifts.

Vieta and (4) give, with reductions understood on the right,
$$
    \overline{\frac{P(J(E_+))+P(J(E_-))}{2p}}
       =\overline{r_0/p}-\frac{t}{b}\bar r_1
                          +\frac{\kappa_x b^\varphi}{b}\bar r_2.    \tag{5}
$$
Write $Q_y^\vee$ for the residual dual polynomial (15) of the explicit correction. Since $D=-4\kappa_x bb^\varphi$ in the residue field, (3)–(5) yield
$$
    D\,\overline{\frac{P(J(E_+))+P(J(E_-))}{2p}}
                          =-8 Q_{x^\varphi}^\vee((v^\#)^\varphi).  \tag{6}
$$
The conjugate basis may be taken to be the Frobenius conjugate of the original one. Then the first coordinate changes from $t$ to $-t$ and the second from $b$ to $b^\varphi$. In particular (13) in the correction gives $g(x)=\beta_x^2 f(x^\varphi)$, verifying the mixed term of (6).

Summing the two lifts for every generator with weight $1/(2w_x)$ gives $t_{4pD}(P)$. Indeed the order generated by $v$ has discriminant $-4pD$. All its overorders occur by specialization and the fixed-lift count. Each geometric CM class with effective unit order $w$ has two generators with the prescribed trace and norm, and $w_x/w$ special identifications per generator modulo its own automorphisms. Conversely every counted lift gives such a class, with its generator. Thus (6) and the zero of the dual series give
$$
                         t_{4pD}(P)\equiv0\pmod{p^2}.               \tag{7}
$$
Frobenius on the marked special endomorphisms here is just a permutation of the summation indices.

## 4. Removing the leading derivative in the divided trace

As in the inert trace form theorem, write $L_v=\partial_v+vB/H$, and let $G$ be the weight-$3/2$ weakly holomorphic trace form for $P$. We have $L^hG\equiv\chi H G$ modulo $p$. On expansions put
$$
                    W=\frac{(\Theta^h-\chi)^2 G}{p}\pmod p .
$$
This is integral before reduction by the same identity. Its negative terms disappear because the polar indices are $-m^2$ with $m<p$. We have $\Theta W=X_P=0$, so its expansion is supported on multiples of $p$, including possibly zero. At those indices it is precisely $(U_pG/p)(q^p)$ modulo $p$.

Formula (3) of the inert trace form theorem gives the modular representative of weight $2p-1/2$
$$
 W=\frac{L^{p-1}G-2\chi H L^hG+H^2G}{p}
                         +\frac{B^p L^{p-2}G}{2H^{p+2}}\pmod p.    \tag{8}
$$
As there the changes from inserting $H,H^2$ cancel modulo $p^2$. For the derivative correction the factor at $h$ is $h(h+1/2)\equiv0$, and the factor at $p-1$ is $(p-1)(p-1/2)\equiv1/2$. The divided numerator has pole bound $p-1$ at the supersingular points by clearing with $H^{p-1}$ before division and using the expansion principle. In the other term use $L^{p-2}G=\chi H L^{h-1}G$ modulo $p$, since $L_{p-1}H$ vanishes modulo $p$. Thus the pole bound for $W$ is $p+h$. It is holomorphic at all cusps by its support in $0,3\bmod4$ and the two-translate argument of the inert trace form theorem.

Consequently $H^{p+h}W$ is holomorphic of weight $3p^2/2$ with expansion supported on multiples of $p$. It is a $p$th power. Indeed divide it by $\vartheta^{3p^2}$ with $\vartheta=\sum q^{n^2}$ to obtain a modular function with zero differential by the expansion principle. Such a function is a $p$th power in the function field over $K=\overline{\mathbf F}_p$. The root of the form obtained by multiplying the root function by $\vartheta^{3p}$ is holomorphic by orders. Denote this form of weight $3p/2$ by $V$. Its expansion is inverse Frobenius on the coefficients of $U_p G/p$.

By (7), $\Theta V$ is supported on the single class $-p$ modulo four. The modular representative $L V$ must therefore vanish. In fact translation $T:z\mapsto z+1/4$ acts by a scalar $\pm\mathrm i$ whereas $U=\left(\begin{smallmatrix}1&0\\4&1\end{smallmatrix}\right)$ acts by one. These actions can be read on a common tame level by the expansion principle. Since $T U^{-1}T$ conjugates $T$ to $U^{-1}$, the two scalars can differ at most by a sign from the square-root choices. This is impossible on a nonzero form. Thus $V$ is itself a $p$th power by the same argument, with root of weight $3/2$ supported on $0,3\bmod4$. The holomorphic weight-$3/2$ space on this level is spanned by $\vartheta^3$. For example divide by $\vartheta^3$, whose total cusp order is $3/4$, to see that the quotient function has no pole. The coefficient of $q$ in $\vartheta^3$ is six, so this root is zero.

This proves the congruence at all multiples of $p$ in the expansion of $G$. Finally at a supersingular point only the last term of (8) contributes to $H^{p+h}W$, giving
$$
          0=V^p=\frac{\chi}{2}(3/2)_{h-1}\beta^{p+h-1} G .
$$
The rising factorial and $\beta$ are nonzero. Hence $G$ vanishes there as claimed.
