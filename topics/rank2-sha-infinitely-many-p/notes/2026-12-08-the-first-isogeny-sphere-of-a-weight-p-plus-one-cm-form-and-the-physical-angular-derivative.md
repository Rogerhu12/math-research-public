# The first isogeny sphere of a weight $p+1$ CM form and the physical angular derivative

Let $f$ be the original even definite quaternionic vector of $E_{75}$ for the pair $(225,25)$. We keep the maximal order of the quaternion algebra $B=K+jK$ of discriminant $3$, where $K=\mathbf Q(\delta)$, $\delta^2=-3$ and $j^2=-1$. This order has class number one. Fix the complete original tame vector, with an integral scaling outside fixed primes. Write $o$ for the identity vertex. Its value $f(o)=0$ comes from the old toric mass. Its odd-distance values at an inert good prime are zero by the quadratic norm-genus of the vector. At $p$, the spherical $T_p$ acts by zero. On the boundary conic $N(t)=-1$ put $\ell(t)=\log_p(t/\bar t)=2\log_p(t)$ and $M=\int\ell\,d\mu_{\alpha,f}$, $\alpha^2=-p$, using the original stabilized vertex masses. The comparison to the signed derivative, with common tame volume and the unit $2\log_p(\gamma_0)/p$, is the one in [the complete annular formula](2026-12-08-the-entire-gaussian-annular-decomposition-of-the-two-physical-logarithmic-moments.md). The first-sphere calculation below uses only the stated properties at $p$ and therefore works at all sufficiently large inert $p$ on which that original normalization is used. In particular it applies throughout the Gaussian ray of the annular formula.

Choose integral generators $\beta_I=x_I+j y_I$ of all $p+1$ right ideals of reduced norm $p$. The associated right cosets at $p$ are the distinct neighbors of $o$. With $C=\{t\in\mathbf F_{p^2}:t^{p+1}=-1\}$ write
$$
\lambda_I=y_I/x_I\bmod p,\qquad \tau_I=x_I/\bar y_I\bmod p,\qquad
 f_I=R((\beta_I^{-1})^{(p)})f.
$$
Both $x_I$ and $y_I$ are $p$-units: if either vanishes modulo $p$, the norm equation in the unramified quadratic extension forces both to vanish, contradicting reduced norm $p$. Integral quaternion coordinates suffice away from the fixed primes dividing the index of the two-copy $O_K$ lattice. Each $f_I$ is a translate in one fixed finite tame compact orbit. Let $F_I$ be the polynomial of degree at most $p$ on $C$ interpolating the complete first-neighbor table $f_I(v_1(t))$ modulo $p$. Use the valuation ring of a finite unramified extension of $\mathbf Q_p$ containing the fixed tame coefficients and the integral splitting of $B_p$; outside the fixed ramification set it can be chosen this way. Its uniformizer is $p$, so reduction of the integral lattice below gives divisibility by $p$ itself. The residue field contains $\mathbf F_{p^2}$. The identity for the actual original residue is
$$
 M\equiv -2\sum_I\frac{\tau_I}{N(y_I)}F_I'(\tau_I)\pmod p.       \tag{1}
$$
Every individual summand involves only first neighbors. In particular the input table is the same fixed finite tame orbit for every $I$, and the labels and the weights in (1) are determined by its indicated norm-$p$ generators.

## Backtracking and the divided logarithm

For a lift of a nonexceptional $t\in C$, put
$$
 R_I(t)=\frac{y_I+\bar x_I t}{x_I-\bar y_I t}.
$$
The image of the first vertex at $t=\tau_I$ under $\beta_{I,p}$ is $o$. The other $p$ neighbors go bijectively to the forward children of $v_1(\lambda_I)$. The reduction map of the matrix $\left(\begin{smallmatrix}x_I&-\bar y_I\\y_I&\bar x_I\end{smallmatrix}\right)$ has image the line $\lambda_I$ and kernel $\tau_I$, and its determinant has valuation one; these facts also prove the assertions without specifying any lift of a boundary point. Left rational invariance converts the value at the image vertex to $f_I(v_1(t))$. Consequently the exceptional value is zero and the sum of all other values is exactly zero by $T_pf=0$ at the parent and $f(o)=0$. In particular $F_I(\tau_I)=0$, and its constant coefficient is zero by summation over $C$.

At depth two the stabilized mass is $-f(v_2)/p$. Approximating $\ell$ there gives its actual residue. Indeed the constant on each first disk drops by the zero sibling sum. At depth three all stabilized masses on siblings are $-\alpha^{-4}f(v_2)$, and the sum of the linear increments at the $p$ children acquires another $p$. Terms of order $h\ge2$ at depth $r$ cost at least $rh-v_p(h)$ for the logarithm in an integral unit chart. From depth four onwards the contribution of each refinement is divisible by $p$, using the even support and the stabilized masses. These estimates give integrality of $M$ and agree with the norm-minus-one boundary computation in the annular formula. The quotient identity
$$
 \frac{R_I(t)}{y_I/x_I}=1+\frac{p t}{y_I(x_I-\bar y_I t)}
$$
now computes the linear increment in each child. The constant $2\log_p(y_I/x_I)$ drops by the exact preceding sum, even though $y_I/x_I$ need not lie on the conic in characteristic zero. The coefficient in $M$ is thus $-2t/(N(y_I)(\tau_I-t))$. Lagrange interpolation with $A(X)=X^{p+1}+1$ gives $A'(\tau_I)/A'(t)=t/\tau_I$. Since the exceptional value is zero, summing the off-diagonal derivatives of the Lagrange basis proves (1), including its sign and the complete Möbius Jacobian.

## The integral CM lift of the whole first sphere

Put $n=p-1$ and $\varphi=\phi_{75}$, the original CM Hecke character. A single definite form $G$ of arithmetic weight $p+1$ in the oldspace of $\theta(\varphi^p)$ lifts the complete residual shell section, including all $f_I$ at once. Existence here concerns an integral vector in the entire specified eigenspace. There is no choice of an independent lifting scalar for each ideal.

Here are the integral model and dimension computation. Work at a fixed normal sufficiently small tame compact $U^p$, so all the original evaluations are defined. At places dividing the conductor it can be taken inside the order-unit groups. Remaining good places have maximal level. Write $\rho_n(g)P(w)=P(\operatorname{adj}(g)w)$ on the degree-$n$ binary forms and use the archimedean norm-one representation $\sigma_n(g)=\operatorname{Nrd}(g)^{-n/2}\rho_n(g)$ in a splitting model. For its left-equivariant algebraic automorphic functions $G_\infty$ the arithmetic model, after choosing the embeddings, is
$$
 G(g)=|\operatorname{Nrd}(g)|_{\mathbf A_f}^{-n/2}
                   \rho_n(g_p^{-1})G_\infty(g).
$$
Rational left invariance follows from the product formula. On right translation by a $p$-integral unit $u$, the coefficient action is $\det(u)^{-n}P(uw)$. It reduces to ordinary right permutation of the projective argument. A good degree-$\ell$ right-coset sum has the additional factor $\ell^{n/2}$ relative to the unitary archimedean normalization; in this model the Hecke eigenvalues are the arithmetic $a_\ell$. Choose the monomial integral lattice at $p$. The modular form lattice is obtained by taking its invariants under the finitely many class stabilizers. With sufficiently small fixed tame level these are trivial modulo the center, or have fixed order invertible for all sufficiently large $p$. Hence reduction in these spaces is exact. One may choose representatives and rational-central frames of unit norm at $p$; the arithmetic scalar on central compact units is a unit. The same reasoning applies to scalar finite-level functions.

In characteristic $p$ evaluate degree-$p-1$ forms on representatives of $\mathbf P^1(\mathbf F_p)$. This identifies the coefficient space with the sum-zero hyperplane in the full permutation module. Homogeneity makes representatives immaterial. The finite sum of each intermediate monomial vanishes, while the infinity value exactly cancels the finite sum for the exceptional pure power. Homogeneous evaluation is injective since its vanishing on all rational lines would require the degree-$p+1$ Dickson polynomial as a factor. Dimensions agree. The integral projective permutation space splits off the constants in the residue field since $p+1$ is a unit. The residual section at a finite adele $g$ with projective argument $v$ is
$$
                    v\longmapsto f(g h_v)
$$
where $h_vo$ is its labeled neighbor. This definition is independent of representative, transforms by the stated right action at $p$, and has sum zero by $T_pf=0$. Its good Hecke system is that of $f$, by commuting the good correspondences with this complete first sphere. It is nonzero as a section: varying $g$ places any nonzero vertex value in the table.

For completeness localize at this residual system away from the fixed tame primes and $p$. The integral scalar permutation-coefficient space at maximal $p$ level identifies, by the projective transitive action, with scalar forms of Iwahori level at $p$. Write $D$ for the dimension of the full oldspace for the weight-two transfer of $E_{75}$ at $U^p$ and maximal level at $p$. The characteristic-zero localized scalar maximal-level rank is $D$: there are finitely many tame weight-two systems and the others are separated at a fixed good prime outside finitely many residue characteristics. The characteristic-zero localized Iwahori rank is $2D$. Indeed a $p$-new weight-two summand at this level would be an unramified twist of Steinberg locally and its residual semisimplification at $p$ is reducible, whereas the good supersingular CM residual representation of $E_{75}$ is irreducible there (the two conjugate fundamental characters of level two are distinct). One-dimensional automorphic terms have reducible Galois systems. Every retained $p$-old unramified summand has its two Iwahori vectors. These arguments use full residual Hecke localization, not geometric eigenspace dimension over the residue field; the localization of the integral finite free module is a direct summand after completion and has the stated rank. They are the weight-two endpoint of the Shapiro argument in [the integral Dickson interval](2026-12-08-an-interval-of-primitive-cm-petersson-periods-with-one-physical-second-digit.md). Subtracting the constants from the residual permutation space thus gives localized dimension $D$ for degree $p-1$, including all generalized vectors.

The arithmetic eigenvalues of $\theta(\varphi^p)$ reduce to those of $E_{75}$: at good split primes the two conjugate terms are interchanged modulo the unique inert $p$-place of $K$, and both traces vanish at good inert primes. Its primitive old conductor is unchanged because raising the unit character in $\mu_6$ to $p$ is inversion. At $2,5$ its unitary character is the complex conjugate of the original one even on a uniformizer, since the rational unramified-extension uniformizer has value $\pm1$. Automorphic induction is unchanged there. At $3$ the discrepancy from the conjugate unitary character is at worst the unramified quadratic twist on the ramified quadratic field: on its uniformizer $\delta$ the ratio is $\varphi_u(\delta)^{p+1}\in\{1,-1\}$. This extends by norm to an unramified twist of $\mathrm{GL}_2(\mathbf Q_3)$ and its division transfer, with identical compact-invariant dimensions. At good places of the fixed level the unramified local principal-series spaces have the same dimensions at full principal congruence level (or keep maximal level there). In particular the representation remains discrete at $3$, is cohomological discrete at infinity, and contributes all $D$ dimensions to this definite transfer. This exhausts the integral localized rank just proved. Therefore any lift in the localized lattice of the prescribed residual section lies, in characteristic zero, in this single CM oldspace. We use one such $G$ throughout. This argument does not require simultaneous diagonalizability of reduction modulo $p$.

## The two angular coordinates left by the spherical relation

For a root of unity $\rho$ in the unramified quadratic extension with norm $-1$ use the integral split coordinates
$$
       x=U+\delta V,\qquad y=\rho(U-\delta V).
$$
On rational residual projective points $x^p=y/\rho$, so $x^{p-1}=t/\rho$ with $t=y/x$. The quaternion matrices above preserve the corresponding rational two-space in characteristic zero because $y=\rho\bar x$ there and $N\rho=-1$. Let $G_I(X,Y)$ be the homogeneous polynomial of the common lift at $g_I=(\beta_I^{-1})^{(p)}$, in the displayed $(x,y)$ variables. Its coefficients are integral. Then $F_I(t)=(t/\rho)G_I(1,t)$ modulo $p$: both sides have degree at most $p$ and agree at all $p+1$ points. Use the lift $\tau=x_I/\bar y_I$ itself in characteristic zero. In particular $G_I(1,\tau)\in p\mathcal O$. Substituting in (1) yields
$$
                 M\equiv-\frac{2}{\rho}
                     \sum_I\frac{\tau^2}{N(y_I)}G_I'(1,\tau)
                                      \pmod p.                         \tag{2}
$$
Here the prime is the derivative in the second argument, and all $\tau$ are indexed by their own ideal.

The good trace $a_p(\theta(\varphi^p))$ is exactly zero. In its unitary model the $p$-neighbor sum at $o$, followed by rational left translation by each $\beta_I^{-1}$, is $\sum_I\sigma_n(\beta_I)G_{\infty}(g_I)=0$. At $g_I$ the arithmetic and unitary evaluations coincide, since its $p$-component is the identity and its finite idele norm is one. The common norm-$p$ power in $\sigma_n$ can be removed. On $(1,Z)$ the resulting polynomial identity is
$$
 0=\sum_I(\bar x_I+\bar y_I Z)^n
        G_I\left(1,\tau-\frac{p}{\bar y_I(\bar x_I+\bar y_I Z)}\right).
$$
Put $D_I=G_I(1,\tau)/p$ and $B_I=G_I'(1,\tau)/\bar y_I$. Expansion and division by $p$ give the full first divided Hecke relation
$$
 \sum_I\left(D_I(\bar x_I+\bar y_I Z)^{p-1}
             -B_I(\bar x_I+\bar y_I Z)^{p-2}\right)=0
                                      \quad\bmod p.                    \tag{3}
$$
All higher Taylor terms carry at least $p^2$ before division, by the integral polynomial coefficients. The two highest angular coordinates lost in the derivative part of (3) can be described exactly. In the residue field $\bar x_I/\bar y_I=-\lambda_I$. As linear functionals of the derivative column $B_I$, taking coefficients of (3) spans the weights $\bar y_I^{p-2}P(\lambda_I)$ with $\deg P\le p-2$: all the binomial coefficients in $(Z-\lambda)^{p-2}$ are units. Formula (2) requires instead the weight $\tau^2/y_I=\bar y_I^{p-2}\lambda_I^{-2}$. On $C$ this last angular character is $-\lambda_I^{p-1}$. The monomials $1,\lambda,\ldots,\lambda^p$ form a basis on $C$, so this and $\lambda^p$ give the two-dimensional cokernel of coefficient readings of the derivative column. In particular (3), applied just to this one vector at this vertex, does not supply the weight in (2), even if its entire $D_I$ column were already known. Different lifts give the same answer in (2), which depends only on the original integral first-sphere section. A nonzero value in (2) implies the usual-primary conclusion for $E_{225}$ at that $p$. A proof of nonvanishing for infinitely many $p$ still requires information about this specified angular coefficient.
