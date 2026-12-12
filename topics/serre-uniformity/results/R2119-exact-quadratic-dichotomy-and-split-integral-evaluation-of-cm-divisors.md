# Exact quadratic dichotomy and split integral evaluation of CM divisors

**Theorem (proved).** Use the [simultaneous reversal twist](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md) $Y$ at odd level $n>1$ with imaginary sign field $K$ unramified at $n$. Suppose $P\in Y(\mathbf Q)$ has non-CM elliptic invariant, represented by $E/\mathbf Q$ with the indicated markings. Let $R$ be **any** quadratic field with nonidentity automorphism $\tau$. Consider
$$
 \mathcal U_R=\{f\in R(Y)^\times:\ \operatorname{div}(f)
         \text{ is CM-supported},\ \tau\operatorname{div}(f)=-\operatorname{div}(f)\}.
$$
There is a single rational divisor $Z$ of degree one with non-CM noncuspidal support disjoint from $P$, independent of $R$, with the following property. Write $u(f)=f(P-Z)$ for multiplicative evaluation on a degree-zero divisor (using residue norms). Then $N_{R/\mathbf Q}u(f)=1$, and:

* If $R$ is imaginary and unramified at every prime of $n$, all such functions are constant.
* In every other case there are $f_i\in\mathcal U_R$ and distinct rational primes $q_i$ split in $R$, with chosen places $\mathfrak q_i$, such that
$$
                        v_{\mathfrak q_i}u(f_j)=\delta_{ij}.
$$
Thus the image contains a free abelian group of countably infinite rank split off by valuations even in $R^\times$. The same family is independent modulo $m$th powers for every $m>1$.

Indeed $ff^\tau$ is constant, so the norm assertion follows directly. The negative case is the twisted divisor assertion of the linked theorem. We prove the positive cases below.

## 1. A fixed comparison divisor

Take two consecutive integers $d,d+1$ larger than $2g(Y)+1$. For either degree $e$ choose a rational map $h_e:Y\to\mathbf P^1$ with unique pole $P$ of order $e$, by Riemann–Roch. Choose a rational prime of good reduction of $E$ splitting completely in a field of definition of a cusp. In its local field take a point sufficiently close to that cusp to have nonintegral $j$, avoiding ramification of $h_e$. Its image has an open neighbourhood all of whose points have a local preimage with nonintegral $j$. By Hilbert irreducibility with weak approximation take a rational parameter in this neighbourhood whose whole fibre is a single separable closed point of degree $e$, avoiding the fibres containing $P$, cusps or elliptic points. The whole geometric fibre has non-CM invariants since one conjugate has nonintegral invariant. No member is geometrically isogenous to $E$, as potential good reduction is invariant under isogeny and conjugation preserves the isogeny class of $E$. Denote the fibre divisor by $Z_e$ and take $Z=Z_{d+1}-Z_d$.

Over a fixed finite Galois field choose curves $A_j$ representing all these geometric invariants. After enlarging the field keep one per geometric isogeny class and define the connecting isogenies there. At good primes split completely in this field we will arrange that the ordinary reduction of $E$ has Frobenius field different from those of all the ordinary reductions of the $A_j$.

Here is the simultaneous independence input in detail. At one extra odd prime $l\nmid 2n\operatorname{disc}(R)$ the joint $l$-adic image over the field just chosen has Lie algebra containing the separate copies of $\mathfrak{sl}_2$ for $E$ and these representatives. Indeed each projection is open by Serre. The derived Lie algebra is subdirect in the sum of simple factors. A proper such algebra identifies two factors by an automorphism, by the Lie algebra Goursat lemma (or induction projecting off one factor). All automorphisms of split $\mathfrak{sl}_2$ over $\mathbf Q_l$ are inner by $\mathrm{PGL}_2$. The full Lie algebra then has the same identification on traceless parts by normalization of the graph, and the traces agree by the common determinant. After passing to an open subgroup the two Tate representations would be isomorphic by the local exponential, contradicting Faltings' isogeny theorem. The image therefore contains a neighbourhood in the product of special-linear groups. At other finitely many primes we use just the open image of $E$. One can prescribe sufficiently deep elements independently at the distinct primes: intersect with a product of open pro-prime congruence groups, whose closed subgroups split over distinct primes by the finite quotient assertion for nilpotent groups. Each projection of that intersection has finite index in the original projection.

At $l$ take a deep determinant-one element for each representative, with first nonscalar digit split regular for $E$ and irreducible for the $A_j$. For instance exponentiate $l^b$ times a traceless matrix with the desired reduction for large $b$. These finite congruences force the indicated different quadratic local algebras of Frobenius. One may require splitting in any further fixed finite Galois field by working over it before choosing the depths. Apply Chebotarev to the combined finite conditions below. If a conjugation permutes comparison invariants, the condition separating all of them from $E$ still holds. Equivalently choose the place realizing the specified element itself and work there throughout.

## 2. Selecting the field of definition of a marked CM lift

Write the quadratic Dirichlet character as $\chi_R=\prod_{r\mid\operatorname{disc}(R)}\chi_r$ on cyclotomic units, each factor of prime-power conductor. Let $S$ consist of the primes dividing both $n$ and $\operatorname{disc}(R)$. For each $p\mid n$ prescribe a split regular first nonscalar digit of Frobenius for $E$ in a basis in which the actual operator modulo $p$ is
$$
               T_p=\begin{pmatrix}a&b\\ c&-a\end{pmatrix},
           \quad a\ne0,\quad bc=\nu_p-a^2\ne0 .
$$
We can prescribe $\eta_p=(bc/p)$ of either sign for $p\ge5$. In fact the sum of $( (\nu_p-a^2)/p )$ over $a\ne0$ is $1-(-1/p)$, by counting a split hyperbola, and no summand vanishes. For $p=3$ only the positive sign is possible. This last small prime needs a separate choice below. All matrices of the given irreducible polynomial are conjugate.

For $p=3$ if a negative sign is needed, replace the split algebra by the dual numbers using a nonzero nilpotent Jordan digit. In its upper triangular basis the lower-left entry of $T_p$ is nonzero. The determinant character on an antilinear action will then be $(-1/3)=-1$. Choose the signs to satisfy
$$
              \chi_R(-1)\prod_{p\in S}\eta_p\chi_p(-1)=1.            \tag{1}
$$
This is possible exactly in the positive cases under consideration, since when $S$ is empty the field is then real.

At every odd $r\mid\operatorname{disc}(R)$ outside the level prescribe a nontrivial nilpotent Jordan digit. At $2$ if needed prescribe a normalized digit matrix congruent to
$$
                      \begin{pmatrix}0&0\\1&0\end{pmatrix}\pmod8 .
$$
Specifically take Frobenius of the form $1+r^a U$ with $a$ sufficiently large and the stated congruences on $U$ modulo $r$ or modulo $8$. Require splitting in the comparison field, $R$ and $K$. There are arbitrarily large such primes $q$ by §1. Exclude primes of bad models, level primes, and special or cuspidal reductions of the finitely many invariants in use. The trace on $E$ is nonzero since it is $2\bmod p$ at a level prime, so $E_q$ is ordinary for $q>3$.

Write $\mathcal O=\operatorname{End}_{\overline{\mathbf F}_q}E_q$, with fraction field $M$. At every specified prime the local order is the integral algebra generated by the normalized Frobenius matrix $U$, by Tate's theorem and cyclicity of a nonscalar digit, as in [the ordinary lifting construction](R2119-infinitely-many-independent-actual-anti-invariant-cm-unit-values-with-positive-odd-binary-sign.md). Take a CM lift $x$ of the marked reduction of $P$ with order $\mathbf Z+q\mathcal O$, constructed in §3. Its endomorphism orders on all the torsion used here agree with the prescribed ones.

For a Galois element fixing the geometric point $x$ on $Y$, identify its conjugate elliptic curve by an isomorphism respecting the twisted marking. Its action $g$ on torsion has determinant the cyclotomic character by the Weil pairing and is either linear at all primes or conjugate-linear at all primes for the order action. Indeed the action on the characteristic-zero endomorphism field is detected by the differential. Locally torsion comes from a free rank-one order lattice (proper quadratic ideal). In the linear case at a split level prime the diagonal matrix must preserve $T_p$ up to the twist sign, which must be positive by $a\ne0$; hence the matrix is scalar modulo $p$. In the conjugate-linear case the matrix is antidiagonal with entries $u,v$ in the upper right and lower left. The sign must be negative, $u/v=-b/c$, and the determinant has symbol $\eta_p$. In the exceptional dual-number choice at $3$, units have square determinant and bar has determinant $-1$, as asserted.

At each odd conductor prime outside the level the norm of an order unit is a square modulo that prime. At two the trace and determinant of $U$ vanish modulo eight, so every order unit has norm $1\bmod 8$ by the norm polynomial. Bar contributes determinant $-1$ at all these primes. Thus $\chi_R(g)$, meaning the character of the determinant, is trivial for linear elements and equals the left side of (1) for conjugate-linear elements. It follows that $R\subset\mathbf Q_Y(x)$. In particular the $R$-orbit of $x$ is disjoint from its $\tau$-conjugate.

## 3. One unit of intersection

At the ordinary geometric reduction use the Serre–Tate parameter $t$ over $W(\overline{\mathbf F}_q)$, choosing generators on the two rank-one parts. The connected-étale extension splits at $t=1$, and an endomorphism with local components $(a,b)$ lifts exactly when $t^{a-b}=1$, by functoriality of the extension parameter. The order is split maximal at $q$ since the ordinary Frobenius discriminant is a unit there. Thus $t$ a primitive $q$th root of unity gives exactly the order $\mathbf Z+q\mathcal O$. These are algebraic CM points, since their invariants are singular moduli and the markings are finite. The prime-to-$q$ markings lift uniquely in the disc. We work away from $0,1728$ so the scalar residual automorphisms act trivially on the deformation and marking.

Conversely any lift of this order reducing to the same marked point has this parameter type. Specialization embeds the order into $\mathcal O$, necessarily as the unique suborder of index $q$ by discriminants. One may first take good reduction over a finite extension. The lifting criterion then forces exactly the primitive roots. Inertia over the maximal unramified base acts transitively on these $q-1$ choices, and fixes $R$. The section $P$ has parameter in $1+qW(\overline{\mathbf F}_q)$, hence has distance of valuation $1/(q-1)$ from every choice, with $v(q)=1$. The sum of these intersections is **one**. This computation is independent of the chosen generators, which raise the parameter to a $q$-adic unit power.

Let $D_q$ be the sum of the geometric points of the $R$-orbit of $x$ minus its $\tau$-conjugate. At the chosen place above $q$, $P$ meets the positive orbit with total intersection one and misses the negative orbit by the preceding exhaustion and disjointness. Neither orbit meets the support of $Z$: a reduction there would have an ordinary endomorphism algebra containing $M$ if ordinary, impossible by §1, and supersingular reduction is impossible since $q$ splits in $M$ (the local division algebra cannot contain a split quadratic algebra). This proves the same intersection value one against $P-Z$.

## 4. Integral splitting

Choose the primes successively, avoiding intersections of all earlier supports with $P$ and $Z$ at each new prime. This excludes only finitely many additional primes since the supports are disjoint in characteristic zero. Use smooth models with geometrically integral fibres throughout. The matrix of intersection coordinates of the $D_{q_j}$ against $P-Z$ has ones on the diagonal and zeros for $i>j$.

The subgroup of $\operatorname{Jac}(Y)(R)$ generated by their classes is finitely generated by Mordell–Weil. Thus some finite initial segment already generates it **integrally**, including torsion. From each later divisor subtract a combination of that segment to obtain a principal divisor, still anti-invariant. It has a defining function over $R$ by Hilbert 90. Its evaluated valuations are the corresponding intersection differences, since vertical multiples of the fibre cancel against a divisor of degree zero. Discard the initial coordinates and eliminate the finitely many preceding entries of each column by integral column operations in increasing order. Multiplying by powers of preceding functions implements these operations. This proves the displayed identity, with reindexing. No bounds on heights or on other prime factors of the values are asserted.
