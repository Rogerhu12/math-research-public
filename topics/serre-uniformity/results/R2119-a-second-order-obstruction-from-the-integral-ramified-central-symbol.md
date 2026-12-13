# A second-order obstruction from the integral ramified central symbol

Let $p>37$, $k=p-1=2h$, $p^*=(-1)^h p$. Use the [ramified Shimura test](R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) and [the central symbol](R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol.md). Work over the integers $\mathcal O$ of a sufficiently large finite unramified extension of $\mathbf Q_p$, with residue field $\kappa$. Take $\mathcal O$ large enough to split the residue fields of the Hecke algebra. All conclusions modulo $p$ allow further extension to $\overline{\mathbf F}_p$.

Write $S$ for the Fourier-integral cusp lattice of weight $k$ at level one, $\mathbb T$ for its Hecke algebra, $W$ for the full odd modular-symbol lattice in weight $k$, and $\mathcal B$ for the Fourier-integral plus cusp lattice of weight $h+1/2$ and level four. Put $I=\operatorname{Hom}_{\mathcal O}(\mathcal B,\mathcal O)$ and write $b_j\in I$ for extraction of the $j$th coefficient. Duals over $\mathcal O$ will be denoted by $^\vee$. The integral central functional on $W$ is
$$
 \mathcal D(\lambda)=
       \sum_{a=1}^{p-1}\left(\frac ap\right)
             \lambda\{a/p,\infty\}\big((pX-aY)^{h-1}Y^{h-1}\big).
$$
Let $\mathcal K$ be the inert first-lift kernel in $S/pS$.

**Theorem (proved).** Both $S$ and $W$ are free of rank one over $\mathbb T$. There is a symmetric $\mathbb T$-bilinear map
$$
                        I\times I\longrightarrow W^\vee,
               \qquad (b_p,b_p)\longmapsto\mathcal D .              \tag{1}
$$
Identify $W^\vee$ with $\mathbb T$ by any module isomorphism, writing $Z$ for the image of $\mathcal D$. Likewise identify $S/pS$ with $\mathbb T/p\mathbb T$. For every $x,y\in\mathcal K$ and **any** lifts $\tilde x,\tilde y$ to $\mathbb T$,
$$
               xZ=0\bmod p,\qquad
               \boxed{\ \tilde x\tilde y Z\in p^2\mathbb T.\ }       \tag{2}
$$
These conditions are independent of the choices of module isomorphisms.

In a local factor of $\mathbb T$ let $d_1$ be the number of elementary divisors of multiplication by $Z$ of valuation exactly one, and $d_2$ the number of valuation at least two, including zero elementary divisors. Then on the corresponding residual system
$$
                        \dim_\kappa\mathcal K
                         \le d_2+\lfloor d_1/2\rfloor .              \tag{3}
$$
This is an integral computation with modular symbols. Equivalently take the elementary divisors of $\mathbb T\to W^\vee$, $t\mapsto t\mathcal D$, on the indicated factor. In particular if its determinant has valuation at most one, that factor contributes no first-lift kernel. The test does not establish nonvanishing on every system.

## 1. The integral period module

The pairing by first Fourier coefficient identifies $S$ with $\mathbb T^\vee$. Indeed the $T_m$ pair by all Fourier coefficients, the first $\lfloor k/12\rfloor$ already giving integral coordinates by the triangular level-one basis. Their span gives the full Hecke algebra by Hecke multiplication and the characteristic-zero eigenbasis. The same statements hold after reduction, with faithful action on $S/pS$. By the perfect supersingular pairing in §4 of the ramified Shimura test, $S/pS$ is self-dual as a Hecke module. Thus it is isomorphic to $\mathbb T/p\mathbb T$. This proves the Gorenstein property here. Lifting generators by Nakayama and comparing ranks gives $S\simeq\mathbb T$.

We detail the corresponding faithfulness for odd modular symbols. We use G. Wiese, [*Modular Forms of Weight One Over Finite Fields* (Leiden doctoral thesis, 2005), III, Theorem 3.3.6 and Corollary 3.3.7(a)](https://math.uni.lu/wiese/thesis/Thesis.pdf#page=63), the mod-$p$ parabolic cohomology faithfulness theorem at $\Gamma_1(N)$ for $N\ge5$, $p\nmid N$, $2\le k<p$. The proof uses the crystalline comparison in that range. The following argument passes to level one without assuming the auxiliary level condition there.

Fix a residual system $\mathfrak m$ at level one. Choose a prime $l>p$ such that
$$
         l\not\equiv\pm1\bmod p,\qquad
                 a_l^2\ne (l+1)^2 l^{k-2}\quad\text{in }\kappa,     \tag{4}
$$
where $a_l$ is its eigenvalue. We give the existence argument. Take the residual representation of a characteristic-zero lift of the system by Deligne's theorem (P. Deligne, *Formes modulaires et représentations ℓ-adiques*, 1969). Such a lift exists since $\mathbb T$ is finite flat and reduced. Its determinant is the inverse mod-$p$ cyclotomic character, denoted by $d$. Failure of (4), by Chebotarev, implies
$$
                    \operatorname{tr}(\rho(g))^2=(1+d(g))^2
                                      \quad(d(g)\ne\pm1).
$$
Choose $\tau$ with $d(\tau)=u$ a generator. In a suitable basis $\rho(\tau)=\pm\operatorname{diag}(1,u)$ since the two eigenvalues are distinct. For $g$ with diagonal entries $a,b$, apply the identity to $g\tau^j$. The polynomials $(a+bX)^2$ and $(1+d(g)X)^2$ agree at all but at most two elements of $\mathbf F_p^\times$, hence identically. Thus $a^2=1$, $ab=d(g)$ and the product of the two off-diagonal entries of every element vanishes. The group is triangular in one fixed direction, since multiplying a strictly upper-type and a strictly lower-type element with both indicated entries nonzero would violate this condition. The two diagonal characters are $\xi,\xi d$ with $\xi^2=1$, unramified away from $p$.

Hence $\xi=1$ or $\chi_{p^*}$. Neither gives a level-one cusp system in this weight. For a normalized residual eigenform $F$ of this system the coefficients at $p\nmid m$ would be $\xi(m)\sigma_{-1}(m)$ by the Hecke relations. Thus on expansions
$$
              \Theta F=\Theta^j(-B/2),\qquad
              j=p-1\ \text{or}\ h
$$
respectively, where $H$ is the Hasse invariant, $\partial$ is the Serre derivative and $B=\partial H$ has expansion $E_2/12$ and $\Theta=q\,d/dq$. Indeed $-B/2$ has positive coefficients $\sigma_1(m)$ and both derivatives have zero coefficients at multiples of $p$. The modular theta step in weight $v$ is $H\partial+vB$. Since $B$ is nonzero at the supersingular points, each step on the right preserves nonvanishing there through step $j$, the incoming weights being $(i+1)(p+1)$ for $0\le i<j$. Its final weight $(j+1)(p+1)$ is strictly larger than $2p$, the weight on the left. Equalizing weights by powers of $H$ and comparing expansions contradicts this nonvanishing. This proves (4).

Use $N=l$ in Wiese's theorem and project to the trivial diamond part. This gives faithfulness for $\Gamma_0(l)$, since averaging over diamonds uses a unit and restriction and trace identify the invariant parabolic cohomology with that of $\Gamma_0(l)$. Explicitly an operator killing this part, multiplied by the averaging idempotent, kills the whole cohomology and hence kills all cusp forms after the same projection. One can use the reduction of integral parabolic cohomology here by the comparison in Wiese, III, Corollary 3.3.4 and its proof. Tensoring with our unramified coefficients preserves these conclusions.

We recall the old-space calculation on both cusp forms and parabolic cohomology. Take the two level-one pullbacks, the first by forgetting the line and the second obtained by applying the normalized Fricke involution to the first. On cusp forms these give $F(z)$ and $l^{k/2}F(lz)$. The two traces back to level one, obtained by forgetting the line with or without first applying Fricke, give on these pullbacks the matrix
$$
           \begin{pmatrix}
              l+1 & l^{1-k/2}T_l\\
              l^{1-k/2}T_l & l+1
           \end{pmatrix}.                                        \tag{5}
$$
Indeed the diagonal entries count the lines, and the cross trace sums the determinant-$l$ representatives with weight-$k$ slash normalization, giving $l^{1-k/2}T_l$. On the pullbacks
$$
                U_l=\begin{pmatrix}T_l&l^{k/2}\\
                                      -l^{k/2-1}&0\end{pmatrix}.
$$
This follows by expansions. The characteristic-zero identities hold on parabolic cohomology by Eichler–Shimura and on integral cohomology modulo torsion since $l$ is a unit. The trace and pullback maps are integral, being sums and substitutions with only powers of $l$ in the normalization. On the characteristic-zero new part $U_l^2=l^{k-2}$ by the standard prime-level newform relation. Thus $U_l^2-l^{k-2}$ lands in the rational old part. On the old $\mathfrak m$-part it is invertible modulo $p$ by (4), by evaluating the displayed matrix's characteristic polynomial at $\pm l^{k/2-1}$. Also (5) is invertible on that part. In particular an integral class in the rational old $\mathfrak m$-part has integral coordinates in the two pullbacks by applying the traces and (5).

Let $T\in\mathbb T$ kill the reduction of the entire level-one parabolic cohomology and let $e$ be the integral idempotent of its $\mathfrak m$-factor. Lift $e,T$ to operators $e',T'$ in level $l$ using linear combinations of $T_m$ for $m\le\lfloor k/12\rfloor<l$. Then
$$
                         T'e'(U_l^2-l^{k-2})
$$
kills the reduction of the entire level-$l$ parabolic cohomology, since the last two factors land integrally in the old $\mathfrak m$-part just described. Here at level one the integral odd and even parabolic lattices reduce to the full spaces by the period presentation and the argument of [the complementary period criterion, §2](R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md). Consequently the displayed operator kills all level-$l$ cusp forms modulo $p$. Restriction to the two old pullbacks and (4)–(5) show that $T$ kills $S/pS$ on the chosen factor. This proves level-one faithfulness.

Finally the two parabolic period signs are Hecke dual by the perfect Haberland pairing of the complementary period criterion. In the usual Manin presentation the odd part has no boundary, and the even part is taken modulo the boundary $X^{k-2}-Y^{k-2}$. Equivalently the period cocycle is given by its value at the order-two generator after making the translation value zero, and residual coboundaries come from translation invariants, which are just the line $Y^{k-2}$ since $0<k-2<p$. Thus an operator killing $W/pW$ kills both signs and is zero modulo $p$ by faithfulness.

On each local Gorenstein factor of $\mathbb T/p\mathbb T$ the socle has dimension one. A faithful module has some vector not killed by this socle. Its annihilator is zero, since every nonzero ideal contains the socle. Hence $W/pW$ contains a free copy of the algebra, and equality follows from the total dimension by the period isomorphism. Lifting a generator now gives $W\simeq\mathbb T$, as claimed.

## 2. Integral products of Fourier functionals

Use classical Shimura–Shintani theory at level one. We give details because divisibility in (2) needs a pairing on the entire Fourier lattice, including products of **different** fundamental coefficients. Computing only the square of an eigenform coefficient would not provide this.

The Hecke action on $\mathcal B$ factors through $\mathbb T$ by the characteristic-zero isomorphism and integrality of the plus operators, including at two, as in the ramified Shimura test. The module $I$ is generated over $\mathbb T$ by the $b_{|d|}$ for fundamental discriminants $d$ with $(-1)^h d>0$, allowing $d=1$. Indeed the coefficient functionals span over $\mathcal O$ by definition of the full lattice and reduction, and [W. Kohnen and D. Zagier, *Values of L-series of modular forms at the center of the critical strip* (1981), (2)](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01389166/fulltext.pdf#page=2) gives every $b_{|d|m^2}$ as an integral Hecke combination of $b_{|d|}$.

For each normalized level-one eigenform $f$ take a corresponding real algebraic half-integral eigenform $\psi_f$ and let $\lambda_f$ be the odd part of the modular symbol integrating $f(z)F(z,1)\,dz$. We specify (1) first on these complex eigenlines. Its value at $\lambda_f$ on two coefficient functionals $b_i,b_j$ is a common multiple
$$
           c_h\,\frac{(f,f)}{(\psi_f,\psi_f)} b_i(\psi_f)b_j(\psi_f),
            \qquad c_h=i_{\mathbf C}^{\,h+(h\bmod2)}2^{-h},        \tag{6}
$$
where $i_{\mathbf C}=\sqrt{-1}$ and the norms use index-normalized Petersson products. This gives a symmetric Hecke-balanced, Hecke-equivariant map over $\mathbf C$ by the period isomorphism. On $i=j=p$ it gives exactly $\mathcal D(\lambda_f)$ by Kohnen–Zagier, Theorem 1, (3), and the Mellin formula in the central symbol theorem, using $\tau(\chi_{p^*})=i_{\mathbf C}^{h\bmod 2}\sqrt p$.

To see integrality for mixed $i=|d|,j=|d'|$ fundamental, use the adjoint formula of W. Kohnen for the $d$-th Shimura lift as detailed in D. Casazza and C. de Vera-Piquero, [*p-adic families of d-th Shintani liftings* (2019 preprint), §2.2, (9)–(11)](https://personal.unizar.es/devera/research/papers/CdVP-padicfamilies.pdf#page=8), with $N=1$ and trivial character. The adjoint applied to $f$ is
$$
               b_{|d|}(\psi_f)\frac{(f,f)}{(\psi_f,\psi_f)}\psi_f .
$$
Its coefficient at $|d'|$ is, up to the fixed sign and factor $2^h$ of (11), the sum over integral binary quadratic forms $Q$ of discriminant $d d'$ modulo proper equivalence of
$$
                       \omega_d(Q)\int_{C_Q} f(z)Q(z,1)^{h-1}\,dz.   \tag{7}
$$
Here the genus weights are in $\{0,1,-1\}$. In particular the normalization in (6) times this formula uses only units at $p$. Any change between counting both signs of a geodesic and one representative of the two signs costs only a factor of two when accounted for with the corresponding orientation convention.

The sum in (7) is an integral linear functional of the odd modular symbol. In the square-discriminant case the path is between rational cusps. Otherwise replace the closed geodesic by the path from $\gamma_Q\infty$ to $\infty$ with the oriented primitive hyperbolic generator, as in (9) of that reference. This replacement follows also by invariance of the differential under the stabilizer. The polynomial degree is $2h-2=k-2$ and every coefficient is integral. Reflection $Q(X,Y)\mapsto Q(-X,Y)$ preserves the genus weight and reverses the orientation after reflecting the path. For nonsquare discriminant the new oriented generator is the conjugate of the inverse by $\operatorname{diag}(-1,1)$. The path comparison is then up to the stabilizer, which preserves the test polynomial. Hence the summed functional is odd. The path presentation of the central symbol theorem expresses it integrally on $W$.

Consequently (6) on the fundamental generators is defined over the rationals on the rational period space and is integral on the full period lattice at $p$. All Hecke-linear relations among the generators are respected because the identities hold on a characteristic-zero eigenbasis. Equivalently first define the map on formal coefficient generators by (7) and the Hecke recursions, and then impose their relations. The spaces and rational Fourier structures commute with scalar extension, by the algebraic bases and the rational expansion principle or directly by Galois descent of the plus support. This proves (1), without identifying any individual Petersson norm with an integral period.

## 3. The second-order test

After the identifications write $B_I:I\times I\to\mathbb T$ for the map in (1). Let $R=\mathbb T/p\mathbb T$. The perfect supersingular pairing used in the ramified Shimura test identifies $S/pS$ with its dual, hence with $R$. Under this identification the kernel $\mathcal K$ is contained in the annihilator of the image of the ramified Shimura map. More explicitly the dual map
$$
                        R\longrightarrow I/pI
$$
is $x\mapsto x b_p$, since the first coefficient of the lift is $b_p$ and the lift commutes with Hecke. Therefore $\tilde x b_p\in p I$ for $x\in\mathcal K$. Pair with $b_p$ and then with $\tilde y b_p$ to get (2). Any other choices of the isomorphisms multiply the elements in (2) by units only.

For (3) work in one local factor and choose $\ell:\mathbb T\to\mathcal O$ generating $\mathbb T^\vee$ over $\mathbb T$. Thus $\ell(xy)$ is a perfect integral pairing. The symmetric form
$$
                  (\tilde x,\tilde y)\longmapsto
                            \ell(\tilde x\tilde y Z)
$$
has the elementary divisors of multiplication by $Z$. Its radical after reduction is $J=\operatorname{ann}_R(Z)$ of dimension $d_1+d_2$. On $J$ the divided form
$$
                   (x,y)\longmapsto p^{-1}\ell(\tilde x\tilde y Z)
                                      \pmod p
$$
is independent of lifts. It has rank $d_1$. Indeed diagonalize the integral form by congruence over the discrete valuation ring, at each stage taking an entry of minimal valuation and using a sum of two basis vectors if needed to attain it on the diagonal since two is a unit. In these coordinates the assertion follows immediately. By (2) the subspace $\mathcal K$ lies in $J$ and is totally isotropic for this divided form. Its image modulo the radical has dimension at most half the rank. This proves (3).

There is also a bound on all determinantal ideals. Let $z_1\le\cdots\le z_t$ be the valuations of the elementary divisors of multiplication by $Z$ in the factor, and $s_1\le\cdots\le s_t$ those of the integral ramified Shimura map. For $1\le j\le t$,
$$
                             \sum_{i\le j} z_i\ge 2\sum_{i\le j}s_i .
$$
Indeed the integral form above is the pullback of $\ell\circ B_I$ by the dual Shimura map in both arguments. Apply Cauchy–Binet to its $j$-minors.
