# Simultaneous period separation for varying CM newforms on an arbitrary integral cycle

**Proved.** Let $f$ be the normalized theta newform of an algebraic Hecke character $\psi$ of infinity type $(1,0)$ on an imaginary quadratic field $k$ of absolute discriminant $D$. Assume trivial nebentype, and put $N=D\,N\mathfrak f$ for its level. Write $h=h(k)$, $A_f$ for the optimal quotient, and $\omega_f=2\pi i f(z)\,dz$. For any integral homology cycle $\gamma$ on $X_0(N)(\mathbf C)$ either all periods on $\gamma$ of the coefficient conjugates vanish, or
$$
       \max_\tau\left|\int_\gamma\omega_{f^\tau}\right|
           \ge \exp\left(-C\left[\log(2N)+
                          \frac{\sqrt D}{h}\log^2(2D)\right]\right).       \tag{1}
$$
Here $C$ is absolute. The same holds on the integral lattice of $A_f$, with the differentials descending from the stated ones, since the quotient map from the Jacobian has connected kernel. In particular the exponent is $O_\epsilon(N^\epsilon)$ by the imaginary quadratic class number formula and Siegel's theorem. We impose no length or coefficient bound on $\gamma$ and do not divide by a power depending on the degree of the newform field.

We build on the Eisenstein-value argument of [the fixed equianharmonic period lemma](R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md). For a varying field the torsion is on different elliptic curves. We use the same scaled principal lattice for all the ideal summands, then compare ratios on the two rational signs separately.

## 1. Algebraic scaling and the finite places

Choose a complex lattice $L=\Omega\mathcal O_k$ whose Weierstrass discriminant $g_2^3-27g_3^2$ equals one. The curve in the equation $y^2=4x^3-g_2x-g_3$ and the differential $dx/y$ are algebraic since the CM invariant is algebraic. Everywhere after local extension there is good reduction since the invariant is integral. Our differential is a unit multiple of a good differential even at two and three, since the discriminant of the pair is a unit (use $y/2$ for the ordinary Weierstrass coordinate) and changing differentials scales the discriminant by a twelfth power.

For any integral modular symbol chain $e$ on $X_0(N)$ put
$$
                    P(e)=\Omega^{-1}\int_e\omega_f.
$$
We claim that $P(e)$ is algebraic and that there is a **single rational integer** $B\ll (2N)^C$ such that $BP(e)$ is integral for every such $e$.

Write $M=N$ and $r=DM^2$. For one integral ideal $\mathfrak a$ in each ordinary class, prime to $\mathfrak f$, put $a=N\mathfrak a$. The ideals in its inverse class are $(\beta)/\mathfrak a$ with $\beta\in\mathfrak a$ modulo units. Thus the corresponding summand of $f$ is
$$
  \frac{1}{|\mathcal O_k^\times|\psi(\mathfrak a)}
       \sum_{\beta\in\mathfrak a}
         \beta\,\eta(\beta)\,e^{2\pi i|\beta|^2 z/a},
$$
where $\eta$ is the finite multiplier of $\psi$ on principal ideals, extended by zero at nonunits of the conductor, periodic modulo $M\mathcal O_k$. The term at zero is omitted. This formula is independent of the chosen representative. The lattice $M\mathfrak a$ for $Q(\beta)=|\beta|^2/a$ has dual $\mathfrak a/(M\sqrt{-D})$, discriminant group of order $DM^4$ and level dividing $r$. These follow by $\mathfrak a\bar{\mathfrak a}=a\mathcal O_k$ and the different of $k$. Its coset theta rows with linear harmonic factor transform by the finite Weil matrices as in the fixed period lemma. In particular each slashed multiplier is a sum over at most $DM^4$ cosets, has all conjugates polynomially bounded in $N$, and has common denominator dividing $r^{C_0}$ for an absolute integer $C_0$. Indeed the two generators use diagonal roots of unity and a finite Fourier matrix with divisor $M^2\sqrt{-D}$ up to a unit root. At every embedding the matrices are unitary. The action factors through level $r$ up to roots of unity by the finite Weil representation (J. H. Bruinier and O. Stein, [*The Weil representation and Hecke operators for vector valued modular forms*, 2010, §2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf)). Every element over $\mathbf Z/r$ is a bounded product of elementary unipotents: add a multiple of the lower entry to make the top left a unit by CRT, eliminate, and express the diagonal unit by elementary matrices. This bounds the number of Fourier denominators independently of the slash matrix.

For an elementary edge $g\{0,\infty\}$ apply this slash operation, then integrate each resulting coset $\beta+M\mathfrak a$. Before the multiplier and the displayed prefactor its normalized integral is
$$
       -\frac aM E_1^*(\Omega\bar\beta/M;\ \Omega\bar{\mathfrak a}).       \tag{2}
$$
Indeed Mellin integration gives at parameter one the continued sum of $-a/\bar\alpha$ on the coset. Scaling the argument and lattice in the continued sum proves (2), with value zero at the zero coset. Here $E_1^*$ is the periodic Weierstrass zeta function with its real-linear correction, as in C. Goldstein and N. Schappacher, [*Séries d'Eisenstein et fonctions L de courbes elliptiques à multiplication complexe* (1981), (1.1), (1.5)](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf). The argument in (2) is killed by $r$ modulo the lattice.

The inclusion $\Omega\bar{\mathfrak a}\subset L$ realizes an algebraic isogeny of degree $a$ with the source differential pulled back from the target. Indeed take the dual of the algebraic quotient of the target by the corresponding finite subgroup. Relative to this differential the value at a nonzero $r$-torsion argument is algebraic: for $s=r+1$ the logarithmic derivative of the division function with divisor $[s]^*(0)-s^2(0)$ is
$$
              s E_1^*(sz)-s^2 E_1^*(z)=-sr E_1^*(z).
$$
This follows from the sigma function quotient, with cancellation of the real-linear term. In particular conjugating the value conjugates the curve, differential, and torsion point together.

At any given residue characteristic $\ell$ choose all representatives prime also to $\ell$, possible by ideal approximation. Now the isogenies have unit derivative in good differentials, and $\psi(\mathfrak a)$ is a unit since it is integral and its complex conjugate product is $a$ (alternatively raise to the class number and use a principal ideal). For a good differential, $sr\,\operatorname{rad}(r)$ clears the denominators of the zeta values. For clarity, at a nonzero reduction both horizontal divisors of the division function avoid the point as $sz=z$, and vertical constants disappear upon logarithmic differentiation. At zero reduction one has $\ell\mid r$, so $s$ is a unit. In the good formal disk the division function up to a vertical constant is a power of the parameter times a unit, since multiplication by $s$ is étale there. Its logarithmic derivative has at most a simple pole. The parameter of nonzero formal torsion has valuation at most $1/(\ell-1)$ in the normalization $v(\ell)=1$, since the formal logarithm is an isometry at larger valuations by termwise integration of the integral invariant differential. This proves the asserted denominator. Hence $B=12M r^{C_0}sr\,\operatorname{rad}(r)$ works locally at every $\ell$, for the very same algebraic values $P(e)$. Integral Manin paths generate relative homology, proving the claim.

## 2. The archimedean cost averaged over the classes

For this estimate choose representatives with $a\le(2N)^C$. Indeed take an inverse-class integral ideal $\mathfrak b$ of norm $\ll\sqrt D$, and an element in $\mathfrak b$ generating it locally at every prime above $M$. Choose this element in a bounded parallelogram modulo $M\mathfrak b$ by CRT; for example $\mathfrak b$ contains $N\mathfrak b\,\mathcal O_k$, so side lengths polynomial in $N$ suffice. Dividing its principal ideal by $\mathfrak b$ gives the representative. A nonzero lift can always be used.

For an embedding $\sigma$ of a common Galois number field of all the algebraic data, write $L_\sigma$ for the period lattice of the conjugate target with its conjugated differential, $\ell_\sigma$ for the shortest length, and $\tau_\sigma$ for its reduced shape. Conjugated source periods in (2) form a sublattice of $L_\sigma$ by pullback. Thus for **every** elementary edge
$$
                     |\sigma P(e)|\ll (2N)^C/\ell_\sigma.               \tag{3}
$$
Indeed $\psi(\mathfrak a)$ has every absolute value $\sqrt a$, by taking a principal power. For any lattice of shortest length $l$, the zeta value at $r$-torsion is $O(r/l)$ uniformly in the shape. Scale to shortest period one and a reduced second period $\tau$. On $|\Im z|\le\Im\tau/2$ the cotangent term in the Fourier expansion is $O(1+\operatorname{dist}(z,\mathbf Z)^{-1})$, the periodic linear correction is bounded and the remaining terms are bounded by a constant times $\sum_{n\ge1}e^{-\pi n\Im\tau}/(1-e^{-2\pi n\Im\tau})$. This expansion follows by grouping the zeta partial fractions along the integer rows and subtracting the two quasi-periods. Nonzero torsion has distance at least $1/r$ from the lattice. This proves (3), using the polynomial number of terms and $h\ll\sqrt D\log(2D)$.

The unit discriminant implies $\log^+(1/\ell_\sigma)\ll 1+\Im\tau_\sigma$ by the discriminant product expansion. By the main theorem of complex multiplication the shapes run over all ideal classes with equal multiplicities. For a reduced ideal of norm $a$ the shape height is $\sqrt D/(2a)$, with $a\ll\sqrt D$, and the number of ideals of norm $a$ is at most the divisor function. Hence
$$
          \operatorname{avg}_\sigma\log^+(1/\ell_\sigma)
                  \ll 1+\frac{\sqrt D}{h}\log^2(2D).                   \tag{4}
$$
No such average is taken over unrelated modular paths.

## 3. Reference edges on the two signs

Let $\iota$ denote complex conjugation. The Fourier coefficients are real, so the integral on $\iota e$ is the complex conjugate of that on $e$. Write $e_\pm=e\pm\iota e$. For each coefficient embedding $\tau$ and either sign,
$$
              \max_{e\ {\rm elementary}}
                   \left|\int_{e_\pm}\omega_{f^\tau}\right|
                        \gg (2N)^{-C}.                               \tag{5}
$$
First the unprojected integrals are $\ll(2N)^C$ uniformly. This follows from the same theta decomposition for $f^\tau$, taking unscaled source lattices $\bar{\mathfrak a}$ of shortest length at least one in (2); conjugating the Hecke character and, if necessary, conjugating the ideals gives the type $(1,0)$ again. Alternatively apply the formula before dividing by $\Omega$.

Pass to the principal subgroup of level $3N$ and use the ideal Farey triangulation, with polynomially many triangles. The integral of $\Re\omega_{f^\tau}\wedge\Im\omega_{f^\tau}$ is bounded below by an absolute positive constant: integrate on the ordinary strip $0<x<1,\ y>1$ and keep the first Fourier coefficient by orthogonality. This strip injects off its boundary. The same integral is the pairing of the real and imaginary edge cocycles and is bounded above by a constant times the number of triangles times the product of their maximum absolute values. For instance replace local primitives on each triangle by affine primitives with the same vertex values. Their differences glue to global functions because changes of local primitive are constants. The resulting piecewise linear differentials have the same periods, and their wedge on each triangle integrates to half the determinant of the two edge increments. This argument takes place on the compactification since cusp forms have regular primitives at the cusps. The polynomial upper bounds give (5) for both signs. Conjugation takes elementary edges to elementary edges up to orientation.

## 4. Ratios on the same cycles

For either sign the period ratios on integral chains of that sign lie in the coefficient field and conjugate to the corresponding ratios for $f^\tau$. Indeed for absolute cycles this is the rational Betti eigenspace decomposition: the simultaneous newform eigenspace at exact level has dimension two over the coefficient field, one in each sign by Eichler–Shimura and multiplicity one. Thus on each sign the period functional is proportional to one defined over that field, with conjugate lines at every embedding. Relative chains have the same property by Manin–Drinfeld: an integer multiple of their cusp divisor is principal, hence their integrals on **all** holomorphic differentials equal those on a rational absolute cycle by Abel's theorem. Projecting to the same sign preserves this equality. No estimate for this latter integer has been used.

Choose a sign for which the integral on $\gamma_\pm$ is nonzero. For each $\sigma$ extending $\tau$ the ratios imply
$$
 \left|\int_{\gamma_\pm}\omega_{f^\tau}\right|
   =|\sigma P(\gamma_\pm)|
      \frac{\max_e|\int_{e_\pm}\omega_{f^\tau}|}
           {\max_e|\sigma P(e_\pm)|}.
$$
The maxima are over the same finite set of elementary symbols modulo the group. This permits a different maximizing edge at each embedding. By §1 the average logarithm of the first factor is at least $-\log B$ by the product formula. Equations (3)–(5) bound the remaining cost by the exponent in (1). Some embedding attains at least the geometric mean, and the absolute value of the signed period is at most twice that of the original cycle. This proves (1).
