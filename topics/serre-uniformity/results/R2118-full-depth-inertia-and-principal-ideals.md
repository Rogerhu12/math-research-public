# R2118 — Full-depth inertia and principal ideals for the original Cartan representation

Status: proved. This gives a simultaneous discriminant-dependent bound and ordinary ideal-class tests for the original representation. It does not give an absolute exceptional-prime bound. The finite-level local comparison has prior literature described at the end; it is proved here to supply the precise global applications.

Let $E/\mathbf Q$ be non-CM. Fix $p>37$ and suppose the actual representation on $E[P]$, $P=p^h$, takes values in the normalizer of a nonsplit Cartan modulo $P$. The quotient field $K$ is imaginary quadratic and $p$ is inert by the first-layer result. Write $\mathcal O=\mathbf Z_{p^2}$, $\sigma$ for its nonidentity automorphism, and $\lambda_h:G_K\to(\mathcal O/P)^\times$ for the character of the resulting rank-one module. The embedding of the Cartan has two choices. We choose it once for the entire representation.

Let $\psi_{\rm LT}$ be the character of a Lubin–Tate formal $\mathcal O$-module for the uniformizer $p$ of $K_p$. On inertia its reduction is the fundamental character of level two associated to this embedding. With one choice of embedding,
$$
 \lambda_h|_{I_p}=\psi_{\rm LT}\bmod P\ \cdot\
     [(\lambda_1/\bar\psi_{\rm LT})|_{I_p}].                       \tag{1}
$$
Square brackets denote the Teichmüller lift. The correcting character has order dividing $12$. In particular, with arithmetic Frobenius convention and the corresponding embedding $K\hookrightarrow K_p$, for every $p$-unit $\alpha\in K^\times$ one has
$$
             \lambda_h^{12}((\alpha))=\alpha^{12}\pmod P.          \tag{2}
$$
Here $\lambda_h^{12}$ is an actual ideal character away from $p$. Formula (1) concerns the given level. The residual inertia in it, including its sign for a minimal equation, is precisely the one computed in [R294](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

## The finite flat comparison at the stated level

Over $L=\mathbf Q_{p^2}(p^{1/12})$ the curve has good supersingular reduction. Indeed its minimal short equation has potentially good reduction and discriminant valuation $\delta\in\{0,2,3,4,6,8,9,10\}$, with $v_p(c_4)\ge\delta/3$, $v_p(c_6)\ge\delta/2$. Scaling by the $\delta$th power of $p^{1/12}$ makes the discriminant a unit. The field $K_p$ contains the twelfth roots of unity. Thus $I_L$ is normal of index $12$ in $I_p$. The action of $\mathcal O/P$ on the generic fibre over $L$ extends uniquely to the finite flat group $G=\mathcal E[P]$ over $\mathcal O_L$, by Raynaud, Théorème 3.3.3 and Corollaire 3.3.6(1), since $12<p-1$. Full faithfulness preserves addition, composition, and the unit of the action.

Use the contravariant Breuil–Kisin classification over this complete DVR. Put $S=W(k)[[u]]$, $S_h=S/p^h$, $k=\mathbf F_{p^2}$ and $D(u)=u^{12}-p$. The Witt Frobenius acts on coefficients and sends $u$ to $u^p$. The module $\mathfrak M_n$ of $\mathcal E[p^n]$ is free of rank two over $S_n$, by Hattori, Theorem 2.1(1). Exactness for the actual multiplication maps identifies its compatible reductions with $\mathfrak M_m$ for $m\le n$. Taking the inverse limit gives a free rank-two $S$-module $\mathfrak M$ with Frobenius of height one and $\mathfrak M_n=\mathfrak M/p^n\mathfrak M$. This construction commutes with unramified base change. The full module here is for the underlying elliptic curve; the coefficient-ring action is used only on its truncation.

Here is a verification of its determinant using finite flat group schemes alone. Height one gives matrices $A,B$ over $S$ with $AB=D(u)I_2$. Since $S=W(k)[[u]]$ is a regular factorial local ring and the Eisenstein polynomial $D$ is irreducible, $\det A=D^s\epsilon$ for $s\in\{0,1,2\}$ and a unit $\epsilon$. For $G_1=\mathcal E[p]$, its module of invariant differentials is $\omega_{\mathcal E}/p\omega_{\mathcal E}$, so $\deg G_1=1$ with $v_p(p)=1$. Hattori, Proposition 2.2(1), gives
$$
 \deg G_1=\frac1{12}v_u(\det(A\bmod p)).
$$
The right side is $s$, hence $s=1$. The identical verification applies to a one-dimensional height-two Lubin--Tate group. Thus both determinants are $D$ times a unit. This also proves the determinant assertion without any coefficient action on the complete $p$-divisible group.

The two idempotents of $(\mathcal O/P)\otimes_{\mathbf Z_p} S_h=S_h\times S_h$ decompose $\mathfrak M_h$ into two free summands. Frobenius carries the first into the second and conversely. After inverting $D$ the linearized map is an isomorphism, so the two ranks are equal, hence both one. In bases for them let $a_0,a_1$ be the two coefficients. Changing the basis changes the determinant by a unit. It follows that
$$
                      a_0a_1=D(u)\epsilon,\qquad \epsilon\in S_h^\times .
$$
Suppose $h\ge2$. If both coefficients belong to the maximal ideal $(p,u)$, their constant terms have product divisible by $p^2$, whereas $D(0)\epsilon(0)$ has valuation exactly one modulo $p^h$. Thus there is a unit coefficient, and the opposite coefficient is $D$ times a unit. Applying the same argument to the truncated Lubin–Tate module and switching its $\mathcal O$-embedding if necessary gives the same positions for the unit and the $D$.

Here are the unit changes of basis. For the two modules write their coefficients $a_i=d_i b_i$, with $d_i\in S_h^\times$, where $a_i,b_i$ contain the same factor $1$ or $D$. A map $e_i\mapsto t_i e_i'$ commutes with Frobenius when $t_{1-i}=\varphi(t_i)/d_i$. The two equations reduce to
$$
               t_0/\varphi^2(t_0)=(d_1\varphi(d_0))^{-1}=d .
$$
For the constant coefficient, the equation $z/\sigma^2 z=d(0)$ is solvable over $W_h(k')^\times$ for some finite extension $k'/k$. First solve the multiplicative equation over $\bar k$, then correct successively modulo $p^{j+1}$ by solving additive equations $v-v^{p^2}=c$. Only finitely many residues are used. For the remaining factor the product $\prod_{j\ge0}\varphi^{2j}(d(u)/d(0))$ converges $u$-adically. This gives both units over $W_h(k')[[u]]$. The finite-flat anti-equivalence gives an $\mathcal O/P$-linear isomorphism of the actual finite group schemes over the unramified extension with residue field $k'$. In particular the corresponding inertia characters agree on $I_L$. This step uses the group-scheme equivalence itself, including its morphisms.

There is a unique residual orientation on $I_L$: the quotient of the two fundamental characters has order at least $(p+1)/\gcd(p+1,12)>1$ there. Thus the chosen direction agrees with [R21](../results/R21-twelfth-power-signature-and-cm-twists.md). The remaining character on $I_p$ factors through the cyclic group of order $12$. Reduction is injective on this torsion in $(\mathcal O/P)^\times$, giving (1). For $h=1$ this is the first-layer inertia calculation itself. On wild inertia the image therefore contains the full group $(1+p\mathcal O)/(1+P\mathcal O)$, by Lubin–Tate reciprocity. This assertion gives neither an $\mathcal O$-action on the complete Tate module of $E$ nor a normalizer lift to the next layer.

The exact classification input is S. Hattori, Theorem 2.1(1), with Proposition 2.2(1) for degree and §3 for the unramified coefficient action. These apply over the perfect residue field used here and include morphisms and exact sequences. Raynaud supplies the extension of generic endomorphisms. See [Raynaud, Théorème 3.3.3 and Corollaire 3.3.6](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=28) and [Hattori, §§2--3](https://www.comm.tcu.ac.jp/shinh/cansubHMF/cansubHMF-r1.pdf#page=8). No relative-crystal classification over a general base is required.

## The actual global character

At a potentially good place away from $p$, every inertia element acts through an automorphism of the elliptic special fibre. Its characteristic polynomial has determinant one and integral trace in $[-2,2]$, and its order divides $12$, also at $2$ and $3$. At a potentially multiplicative place the actual Tate criterion at level $P$ gives scalar inertia of order at most two by [R35](../results/R35-prime-power-tate-criterion.md). It follows that $\lambda_h^{12}$ is unramified away from $p$. At $p$ its value on the reciprocity image of a local unit $z$, for arithmetic Artin, is $z^{-12}$ by (1). The global reciprocity law for the principal idèle $\alpha$ gives (2). The argument allows primes of bad reduction dividing $(\alpha)$.

For any rational CM reference $A$ with CM field $K$, good at this inert $p$, and CM order maximal at $p$, choose the CM character $\psi_h$ oriented by (1). The unramified local comparison applies to $A$ with its genuine integral coefficient action. If $h_K=1$, the character $\lambda_h^{12}\psi_h^{-12}$ is everywhere unramified and trivial. In fact the same result holds whenever $p\nmid h_K$ and the equality of twelfth powers already holds modulo $p$: the remaining discrepancy is an unramified character into a $p$-group. In these cases
$$
                \lambda_h=\psi_h[\lambda_1/\psi_1]
$$
on all of $G_K$. The residual quotient has order dividing $\gcd(12,p+1)$ by determinant and the twelfth-power equality. In particular, whenever its order divides the number of roots of unity acting on $A$, the same rational CM twist from residual Kummer descent gives the comparison at every actual $P$. The two complex conjugations on the rank-one modules are $a\sigma$ and $b\sigma$ with norm-one coefficients, and Hilbert 90 for the unramified quadratic étale algebra modulo $P$ supplies the conjugating unit. For example, a solution mod $p$ lifts one step at a time by the additive trace-zero equation $v-\sigma v=c$. This applies to all rational $j$ in the cases $K=\mathbf Q(\sqrt{-3})$, $p\equiv5\bmod12$, and $K=\mathbf Q(i)$, $p\equiv7\bmod12$. In the other congruence cases the actual residual factor outside the CM automorphism group remains present.

## One bound for all depths with the same nonprincipal field

Set $D_K=|\operatorname{disc}K|$ and assume $h_K>1$. For a fixed original curve let $P_K(E)$ be the product of the actual maximum normalizer powers for the primes $p>37$ having this specific quotient $K$. Then
$$
                          P_K(E)\ll D_K^{8358}                       \tag{3}
$$
with an absolute effective constant. The earlier single-prime exponents of [R2009](../results/R2009-effective-discriminant-power-bound-for-all-original-curves-with-nontrivial-cartan-class-group.md) continue to apply separately.

Use the two distinct split rational primes $q_1,q_2$ of R2009 §1 and its choice of a common nonprincipal class for $\mathfrak q_1,\mathfrak q_2$. Thus $(\alpha)=\mathfrak q_1\overline{\mathfrak q}_2$ and $N=N\alpha=q_1q_2\ll D_K^{1393/2}$. Both $q_i$ differ from every prime under consideration, since those primes are inert in $K$. If $E$ is potentially multiplicative at either $q_i$, the local group is in the Cartan itself and preserves the primitive Tate line. By R35 its Frobenius is scalar, so $q_i\equiv1\bmod P$ simultaneously for every $P$. This proves (3) in this case.

Otherwise fix one totally ramified good-reduction extension at each $q_i$, as in R2009 §2. Such a choice works simultaneously for all the torsion primes: for the potentially good curve the extension giving good reduction is a property of the curve. In detail, take a Frobenius lift in the local absolute Galois group; modulo the kernel of the finite inertia action the closure of its powers maps isomorphically to $\widehat{\mathbf Z}$, has finite index, and has trivial intersection with the finite inertia group. Its preimage gives a totally ramified extension with residue field $\mathbf F_{q_i}$ over which inertia acts trivially, hence gives good reduction. Choose its arithmetic Frobenius and the resulting roots $\pi_i,\bar\pi_i$ of $X^2-a_iX+q_i$ over characteristic zero. These data are fixed independently of every $p$.

For completeness a matrix lemma handles small torsion primes relative to $q_i$. If $F\in M_2(\mathbf Z_p)$ reduces mod $P$ to multiplication by $x\in\mathcal O/P$, one of the two roots of its characteristic polynomial is congruent to $x$ mod $P$ in $\overline{\mathbf Z}_p$. If $x$ is scalar, lift it to $c\in\mathbf Z_p$; the matrix $(F-cI)/P$ is integral and this works for both roots. Otherwise in a lifted Cartan basis write $x=c+p^s y$ with $0\le s<h$, $c\in\mathbf Z_p$, $\bar y\notin\mathbf F_p$. The matrix $(F-cI)/p^s$ is integral, and its characteristic polynomial modulo $p^{h-s}$ is that of multiplication by $y$. The two roots of its reduction are distinct, hence Hensel picks a characteristic-zero root congruent to $y$ modulo $p^{h-s}$. Rescaling proves the claim at full depth.

In each local factor of (2) we may now use one of $\pi_i,\bar\pi_i$, independently for each $p$. Up to conjugating both together, the two possibilities for their product are $z_1=\pi_1\pi_2$ and $z_2=\pi_1\bar\pi_2$. Define
$$
 B=\prod_{j=1}^2\left(z_j^{12}+\bar z_j^{12}
                         -\alpha^{12}-\bar\alpha^{12}\right).
$$
Conjugation at either imaginary quadratic factor permutes the two terms up to complex conjugation inside each trace, so $B$ is a rational integer. The two fields $\mathbf Q(\pi_i)$ are imaginary quadratic, and neither is $K$, since an element of $\mathcal O_K$ of norm $q_i$ would make the corresponding prime principal. Their compositum $F$ has $F\cap K=\mathbf Q$: if they are distinct its third quadratic subfield is real. If a factor of $B$ vanished, the equal real traces and equal norms $N^{12}$ would imply $z_j^{12}\in\{\alpha^{12},\bar\alpha^{12}\}$. But $\alpha^{12}$ is nonreal from the unequal prime ideals in its divisor. This is impossible. The matrix lemma and (2) show that for each $P$ one factor vanishes modulo $P$ in $\overline{\mathbf Z}_p$; for its conjugate term one can use $\bar z_j=N/z_j$ and $\bar\alpha=N/\alpha$. Thus $P_K(E)\mid B$. Each factor has absolute value at most $4N^6$, giving (3), even when one of the characteristic polynomials has repeated roots modulo $p$.

## Tests using ordinary ideal classes

Let $\mathfrak a$ be a fractional ideal prime to $p$ with $\mathfrak a^m=(\alpha)$, $m>0$. Since each Frobenius value of $\lambda_h^{12}$ is a twelfth power in $(\mathcal O/P)^\times$, (2) gives
$$
           \alpha\bmod P\in\mu_{12}(\mathcal O/P)\,
                                      ((\mathcal O/P)^\times)^m .    \tag{4}
$$
This condition is unchanged by switching the local quadratic embedding or the generator of the ideal. In particular with $m=p^r$ it gives
$$
            \alpha^{p^2-1}\equiv1\pmod {p^{\min(h,r+1)}}.           \tag{5}
$$
This uses the principal-unit filtration of an unramified extension of $\mathbf Q_p$, and applies before choosing any comparison elliptic curve.

For each fixed $p>37$, (5) rules out level $p^2$ over infinitely many different imaginary quadratic quotient fields, without a bound on the original $j$. To see this, choose $x\in\mathbf F_{p^2}\setminus\mathbf F_p$ with trace $1$ for which the two Teichmüller lifts $[x],[1-x]$ have sum different from $1$ modulo $p^2$. Indeed the carry polynomial
$$
 C(X)=\big(1-X^p-(1-X)^p\big)/p\pmod p
$$
is nonzero of degree $p-1$ and vanishes at $0,1$. The length-two Witt addition formula says that the stated equality of the lifts is equivalent to $C(x)=0$. There are $p-1$ nonrational trace-one values, so one can make this choice. For a positive integer $n\equiv x(1-x)\pmod p$ with $4n^p>1$, take $K=\mathbf Q(\sqrt{1-4n^p})$ and $\alpha=(1+\sqrt{1-4n^p})/2$. The polynomial of $\alpha$ is irreducible and separable modulo $p$, so $p$ is inert in $K$. Its two conjugates are coprime integers of trace one. As their product is $n^p$, unique factorization of ideals yields $(\alpha)=\mathfrak a^p$. If $\alpha$ were a Teichmüller unit mod $p^2$ so would be its conjugate, whose sum with it is $1$. Our choice of $x$ excludes this. Therefore (5) precludes the $p^2$ level. To ensure that the discriminants vary, take successively a fresh odd prime $\ell\equiv-1\bmod p$ avoiding previous discriminants. Taking $p$th powers is bijective on $\mathbf F_\ell^\times$. Prescribe $4n^p\equiv1\bmod\ell$ and choose a lift modulo $\ell^2$ with valuation exactly one of $1-4n^p$, compatibly with the condition at $p$. This forces $\ell$ to ramify in the new field. None of these fields is asserted to occur as an exceptional quotient.

There is a corresponding residual obstruction already in (4) with $h=1$. Fix a generator $x$ of the norm-one group in $\mathbf F_{p^2}^\times$ and a positive integer $c$ with $c\equiv x+x^{-1}\bmod p$. For $n>c^2$ coprime to $cp$ and congruent to $1\bmod p$, let $\alpha$ be a root of $X^2-cX+n^{p+1}$. Again $K=\mathbf Q(\alpha)$ is imaginary, $p$ is inert, and $(\alpha)=\mathfrak a^{p+1}$ because any common prime divisor of $\alpha,\bar\alpha$ would divide both $n$ and $c$. Condition (4) would force $x^{12}$ to be a scalar. Its order is $(p+1)/\gcd(12,p+1)$, and $x^{12}$ is not scalar since $p+1>24$. Thus $K$ cannot be the quotient field even at level $p$. Infinitely many distinct $K$ can be obtained directly by varying $c$ along with $n$. Take a fresh prime $\ell\nmid 2p$ and the earlier discriminants, set $n\equiv1\bmod\ell^2$ and $c\equiv2+\ell\bmod\ell^2$, while keeping $c\bmod p$ and $n\bmod p$ as prescribed. Choose $c$ first and then take $n$ coprime to $c$ using the Chinese remainder theorem. This gives $v_\ell(c^2-4n^{p+1})=1$. The residual obstruction follows from first-layer reciprocity. The positive-depth principal-unit test and the simultaneous estimate (3) use the finite-flat comparison at the actual higher layer.

Both tests concern a specified quadratic quotient field. They leave open the existence of a first-layer exceptional prime with another field, and (3) leaves the discriminant unrestricted.


## Scope and prior local results

The local finite-level rigidity is already present in E. Studnia, [On $\mathbf Z_{p^2}/(p^n)$-actions on the torsion of elliptic curves over local fields](https://borowiecki.dev/pdf/2611.37466), Corollary 2.35 and §2.7. Its Corollaries A.2--A.3 also identify the exact local normalizer depth at the elliptic points. That preprint is acknowledged as prior work, not used as an unproved premise here: the required finite-level comparison above is obtained directly from the published finite-flat classification and the displayed unit equations.

The global conclusions registered here are (2)--(5), the comparison with one residual CM twist at every *actual* normalizer level in the stated cases, and the simultaneous bound for all such prime powers with one fixed nonprincipal field. A congruence depth imposed on a rational parameter is not a normalizer depth of its Galois representation. Neither the varying discriminant nor the possibility of another quotient field has been removed.
