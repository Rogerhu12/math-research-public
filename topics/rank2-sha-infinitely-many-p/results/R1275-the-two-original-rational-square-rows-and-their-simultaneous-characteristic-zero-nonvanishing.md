# R1275. Rational squares of the two original central rows and simultaneous nonvanishing in characteristic zero

**Theorem.** On the fixed twists $E_{506}$ and $E_{-506}$ the complete positive-sign central values $n!\mathcal R_n$ are, in each parity, a fixed algebraic constant times a fixed algebraic number to a power times the square of a rational number. All sufficiently large inert primes are covered, in the original marked frames. The two residual polynomials in Part II are scalar squares, with the displayed extra factor $a$ in the negative polynomial. On one reduced arithmetic progression of primes of positive density, both native Honda coefficients $m_{p+1,+},m_{p,-}$ are simultaneously nonzero in characteristic zero. Their respective valuations at the moving prime would need to be less than $3$ or $5$ to apply the original sufficiency test from [R1269](R1269-integral-high-gauss-manin-rows-full-local-cartier-hecke-and-native-normal-coefficients.md).

Throughout, the Honda coefficient is extracted by the corrected formula $\mathcal R_n=\operatorname{Res}mA^n(AB'-A'B)\,du/B^{n+1}$ from [R1273](R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md). The shared double-root assertion and its two extra consequences at $-1$ were withdrawn in a7a731e2. The argument below uses the proved first-shell factor $X-\alpha$ only.

## Part I. Exact central formula in every positive-sign weight

Put $\delta=\sqrt{-7}$ with positive imaginary part, $K=\mathbf Q(\delta)$, $f=2024$. Write $\epsilon=0,1$ for the [original quadratic twists](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) by $506,-506$. Define
$$
 \chi_\epsilon(m)=\left(\frac{(-1)^\epsilon2}{m}\right)
 \left(\frac{m}{11}\right)\left(\frac{m}{23}\right),\qquad
 F_\epsilon(z)=\sum_{m\in\mathbf Z}\chi_\epsilon(m)m^\epsilon e^{2\pi i m^2z},
 \qquad w=\epsilon+\tfrac12.                                      \tag{1}
$$
Extend the character by zero off the units modulo $f$. Put $b=33151307$, $\tau=(b+\delta)/(8f^2)$. Its quadratic equation $4f^2\tau^2-b\tau+(b^2+7)/(16f^2)=0$ is primitive of discriminant $-7$.

For the complete weight-one mass $M$ of the indicated signed divisor let $\mathcal R_n$ be its covariant $n$th derivative at zero divided by $n!$. For every sufficiently large inert prime, take $n=p+1$ on the positive twist and $n=p$ on the negative one. With $j=(n-\epsilon)/2$ one has
$$
 v_p(\mathcal R_n)=2v_p([u^j]F_{\epsilon,\mathrm{alg}}(u))-1.        \tag{2}
$$
Here the unary form is expanded in the square-root Honda Hodge frame on the genuine marked deformation at $\tau$. The [Honda period calculation](../notes/2026-12-07-the-honda-period-rows-and-an-exact-first-shell-root-of-the-original-normal-mass.md) identifies the valuation on the left with that of $m_{p+1,+}$ or $m_{p,-}$, since $m_{0,+}=0$. Valuation at zero means infinity. Below we prove a characteristic-zero identity in *every* positive-sign weight and a Fricke identity which removes the restriction to a single Frobenius conjugacy class.

## The split dyadic conductor

Use [Rodríguez Villegas and Yang, Duke Math. J. 98 (1999), Lemma 2.1 and Theorem 2.4](https://frvillegas.github.io/pdf/frv-S0012-7094-99-09817-4.pdf#page=14). Use the general Theorem 2.4, since the later odd-conductor specialization does not cover the present twists. The Hecke character $\psi$ is the canonical elliptic character twisted by $\chi_\epsilon\circ N$. All of $2,11,23$ split in $K$; the conductor of the quadratic character on $\mathbf Q$ is $f$ and the dyadic exponent is three. Lemma 2.1 gives positive sign for $n\equiv\epsilon\bmod2$ in the $(2n+1)$st power.

Take the norm $\alpha=4/7=N(2/\delta)$ in their local sign and conductor conditions, with the sole ideal class represented by $\mathcal O_K$. At a split place the two epsilon factors multiply to the character at $-1$, canceled by the character at $\delta=(x,-x)$. At an inert finite place the character is unramified and both the different and $2\delta$ are units; Lemma 2.1 gives one. At infinity $i^{2n+1}$ cancels the character at $\delta$; the global sign gives the remaining factor one at $7$. The conductor condition follows from $\alpha/4=1/7$. The additive-conductor integers are $n_2=-2$ and $n_v=0$ elsewhere. At $7$ the multiplier $\delta\alpha/4=-1/\delta$ cancels the inverse-different conductor. Thus their (2.1) gives $\mathfrak l=(4f)$. The integer $b$ squares to $-7$ modulo $16f^2$ and equals $3,2,4$ modulo $8,11,23$ respectively. Use the corresponding local square roots in their (2.2).

Put $x=m/(4f)$ in their (2.3). Its supports at $2,11,23$ require $m$ to be a unit. The three additive Gauss coefficients are $mx_\ell^3/(7f)$, with remaining units after removing the conductor equal respectively to $1,8,1$ times $m$ modulo $8,11,23$. Indeed $3^3/(7\cdot253)=1\bmod8$, $2^3/(7\cdot184)=8\bmod11$, and $4^3/(7\cdot88)=1\bmod23$. With the minus sign of the finite additive characters, the normalized dyadic Gauss factors are $1,-i$ for $\chi_8,\chi_{-8}$, times their respective values at $m$; this follows by summing the four odd residues. At the two odd primes the factors are $+i,-i$ times the Legendre symbols in (1). The constant phase drops out of the absolute square. The archimedean lattice change contributes $(4f)^{-n}$ and takes their CM argument $-\delta^2\alpha(b+\delta)/2$ to $\tau$.

Write $\delta_w=(2\pi i)^{-1}(\partial_z+w/(z-\bar z))$, raising the weight by two at each iteration. The normalized individual Hermite polynomials have exponential generating series $\exp(mt-t^2/(16\pi\operatorname{Im}z))$. Applying $\delta_{n+1/2}$ to the index-$n$ term times its Fourier exponential gives the index-$n+2$ term, and the starting terms are $1,m$. Thus the resulting Hermite theta of index $n=2j+\epsilon$ is precisely $\delta_w^jF_\epsilon$. In Theorem 2.4, $s=t=1$, $|\Delta^3\alpha^2|=112$, and $N\mathfrak l=4f$. Their constant before lattice rescaling is $\sqrt2\pi\,112^{(2n+1)/4}(4\pi)^n/(4f\sqrt7\,n!)$. Including $(4f)^{-2n}$ gives
$$
 L(\psi^{2n+1},n+1)=
 \frac{\pi^{n+1}7^{(2n+1)/4}}{\sqrt{14}\,f^{2n+1}n!}
       |(\delta_w^j F_\epsilon)(\tau)|^2.                            \tag{3}
$$

## The original divisor and algebraic periods

Choose a period $\Omega$ generating the lattice of an algebraic rational invariant differential of the original curve over $\mathcal O_K$. Thus $\bar\Omega/\Omega=\pm1$. At $\tau$ choose an algebraic differential with lattice $\Omega_\tau(\mathbf Z+\tau\mathbf Z)$. The ratio $\Omega_\tau/\Omega$ is algebraic: the unscaled lattices are commensurable over $K$, and the isogeny between the algebraic CM curves scales their algebraic differentials algebraically. Fix a square-root frame and set
$$
          Z_j=(2\pi i/\Omega_\tau)^{w+2j}(\delta_w^jF_\epsilon)(\tau).
$$
All $Z_j$ lie in one fixed number field. For details, take a fixed fine level trivializing the quotient multiplier of $F_\epsilon/\vartheta^{2w}$, where $\vartheta=\sum_m e^{2\pi i m^2z}$. Its square $\vartheta^2$ is an algebraic weight-one form by the Fourier expansion, and its value at $\tau$ is nonzero by Jacobi's product. The quotient is an algebraic modular function there. Adjoin the fixed square root, the level coordinates and CM marking. Algebraic Gauss–Manin raising at the complementary CM line computes the Maass–Shimura derivatives; on the square-root frame take half of the logarithmic connection on its square. The horizontal jets at this algebraic point involve only field operations and rational Taylor coefficients of the connection. Thus the field works simultaneously for all $j$. The initial algebraic germs and CM splitting are integral away from a fixed finite set.

Use the actual function $\Phi$ of divisor $\sum_v\chi(v)[vT]$, $T=\Omega/(f\delta)$, where $\chi(v)=(\frac{v\bmod\delta}{7})\chi_\epsilon(Nv)$. Its logarithmic differential is the sum of $\chi(v)E_1^*(z-vT)\,dz$. Indeed the residues agree and the periods are imaginary. For the latter fact the real part of the completed zeta expression is the differential of the logarithm of the norm of the reduced theta section, with the curvature contribution canceled by $\sum_v\chi(v)=0$. A holomorphic differential on a compact complex torus with imaginary periods is zero.

Set $A_\Lambda=\operatorname{area}(\mathbf C/\Omega\mathcal O_K)/\pi=|\Omega|^2\sqrt7/(2\pi)$. [Tsuji, Theorem 1.4 and Proposition 1.7](https://swc-math.github.io/notes/files/DLSTsuji1.pdf#page=3) with $(k,j')=(n+1,n)$ give exactly $n!A_\Lambda^{-n}$ times the analytically continued lattice sum of $\bar z^n/z^{n+1}$ in the $dz$ frame. One may apply the theorem with the $5$-smoothing first: its factor on the complete signed array is $25-5\chi(5)\ne0$ since $k-j'=1$. Dividing removes the smoothing also in this small weight difference. The sign from $-vT$ is minus in every weight. Summing over all residue classes gives all $\beta\in\mathcal O_K$ prime to $(f\delta)$; each principal ideal occurs twice with the same summand because $\chi(-1)=-1$. The resulting ideal sum is $L(\bar\psi^{2n+1},n+1)=L(\psi^{2n+1},n+1)$ by conjugating ideals. This gives in the indicated frame
$$
 \mathcal R_n=-2 A_\Lambda^{-n}\frac{\bar T^n}{T^{n+1}}L(\bar\psi^{2n+1},n+1)
 =-2f\delta\,(-1)^n(2\pi/\sqrt7)^n\Omega^{-2n-1}L(\bar\psi^{2n+1},n+1).
$$
Combining with (3) yields the exact identity
$$
 n!\mathcal R_n=
 -\frac{\delta\,7^{1/4}}{\sqrt{14}}\frac{|\Omega_\tau|}{\Omega}
 \left(-\frac{|\Omega_\tau|^2}{2f^2\Omega^2}\right)^n Z_j\bar Z_j.  \tag{4}
$$
The fixed period ratios in (4) are algebraic by the period comparison above. Changing to the normalized Honda horizontal frame multiplies the central raised value by a unit times a unit to its $n$th power at good large primes, since the Hodge and complementary lines at the CM point agree integrally. In particular at any unramified place having Frobenius complex conjugation the valuation of a nonzero $n!\mathcal R_n$ is even, including for arbitrarily large $n$.

## Fricke comparison at every large inert prime

There is a stronger assertion which removes the Frobenius-class restriction. Put $N=4f^2$, $C=(b^2+7)/(4N)=16767191$, $r=1138$, $s=1125$. Then
$$
 Nr^2-brs+Cs^2=1,\qquad
 \gamma=\begin{pmatrix}Cs-br&-r\\ Nr&s\end{pmatrix}\in\Gamma_0(N),
 \qquad \gamma(-1/(N\tau))=-\bar\tau.                               \tag{5}
$$
Indeed $N\tau\bar\tau=C$ and $N(\tau+\bar\tau)=b$. Consequently $J=2f(s\tau-r)\in K$ has absolute value one.

For the Fourier kernel $e^{-2\pi ixy}$, the transform of $x^\epsilon e^{-\pi A x^2}$ is $A^{-1/2}(-iy/A)^\epsilon e^{-\pi y^2/A}$. Take $A=i/(2f^2z)$, split into residue classes modulo $f$, and use the primitive quadratic Gauss sums $i^\epsilon\sqrt f\,\chi_\epsilon(m)$. Poisson summation gives $F_\epsilon(-1/(Nz))=(-2ifz)^wF_\epsilon(z)$ exactly. The unary-theta multiplier of $\gamma$ on $(Nrz+s)^w$ is $-1$ for both weights: $s\equiv1\bmod4$, $\chi_\epsilon(s)=1$ since $s$ has squareclass $5$, and $(Nr/s)=(13/1125)=-1$. This uses the usual theta multiplier with nebentypus $\chi_\epsilon(\cdot)(-1/\cdot)^\epsilon$. The square roots compose with the displayed branches since $\tau,s-r/\tau$ and their product have positive imaginary parts. Each successive raising adds the factor $J^2$. The real Fourier coefficients and the real polynomials in $1/\operatorname{Im}z$ give
$$
 \overline{(\delta_w^j F_\epsilon)(\tau)}
       =-(-i)^w J^w J^{2j}(\delta_w^j F_\epsilon)(\tau).
$$
Hence for $t=2\pi i/\Omega_\tau$,
$$
 \bar Z_j=\xi_\epsilon V^j Z_j,\qquad
 \xi_\epsilon=-(-i)^wJ^w\overline{t^w}/t^w,\qquad
 V=(J\Omega_\tau/\bar\Omega_\tau)^2.                                \tag{6}
$$
These are nonzero algebraic constants independent of $j$, since the square of the half-weight phase is algebraic. Enlarge the fixed normal field by the constants and exclude its finitely many ramified primes and the divisors of those constants. Equations (4) and (6) prove that $v_p(n!\mathcal R_n)$ is even whenever that value is nonzero, at every remaining place in every positive-sign weight.

For $j<p$, the Honda periods $A=1+O(u^{p+1})$, $\tau_{\rm per}=u+O(u^{p+2})$ give $[\tau_{\rm per}^j]A^w F_{\epsilon,\mathrm{alg}}=[u^j]F_{\epsilon,\mathrm{alg}}$. Here $j!$ is a unit, whereas $v_p(n!)=1$ for $n=p,p+1$. This proves (2).

The [fixed normal contact orders](../notes/2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md) of the two masses are $2,3$. Applying (4) to $n=\epsilon,\epsilon+2$ shows that each $F_\epsilon$ has a simple zero at $\tau$. Its value is zero and its first covariant derivative is nonzero. Under an infinite usual primary group, (2) forces the two indicated coefficients into $p^2,p^3$ respectively on the positive and negative curves. An infinite supply of violations remains unproved.

## Part II. Rational descent and the short Honda polynomials

Use the [fully normalized unary formula](../notes/2026-12-07-the-two-original-minus-seven-central-period-rows-as-single-unary-theta-coefficients.md) for $E_{\pm506}$. The even valuations in that formula admit a simultaneous refinement in every positive-sign weight. It gives new congruences between the actual native coefficients at every sufficiently large inert prime.

## Descent of the whole square-root sequence

Keep $\delta,f,N,b,\tau,\epsilon,w,Z_j$ of that note. The fractional lattice $I=\mathbf Z+\tau\mathbf Z$ is a proper ideal of $\mathcal O_K$ since its primitive quadratic equation has discriminant $-7$. Write $I=\kappa\mathcal O_K$ with $\kappa\in K^\times$ (class number one). Choose the model of this torus to be the canonical rational CM elliptic curve, with period lattice $\Omega_E\mathcal O_K$ of a rational invariant differential. We may and do set $\Omega_\tau=\Omega_E/\kappa$. In particular $\Omega_\tau/\bar\Omega_\tau\in K$ because $\Omega_E/\bar\Omega_E=\pm1$.

The $\Gamma_0(N)$ cyclic marking generated by the class of $1/N$ in $\mathbf C/I$ is stable under $\mathcal O_K$: $\delta=2N\tau-b$, so multiplication by $(1+\delta)/2$ takes $1/N$ to $\tau+(1-b)/(2N)$. As $E_\tau[N]$ has rank one over $\mathcal O_K/N$ and Galois over $K$ commutes with the complete CM action, the subgroup is defined over $K$. The marked curve, its differential and its complementary CM de Rham line are therefore defined over $K$.

The number $Z_1$ is nonzero for each twist by its proved fixed contact order. For every $j$ the ratio $Z_j/Z_1$ belongs to $K$. To see descent without any choice of algebraic square-root frame, observe that $F^8$ has integral weight and trivial multiplier on $\Gamma_0(N)$ and rational Fourier coefficients, where $F=F_\epsilon$. Thus it is defined over $\mathbf Q$. On the enhanced curve of Hodge frames and complementary lines, the raising derivation $D$ is rational with the Kodaira–Spencer normalization. The rational functions $D^jF/F$ on it are obtained starting from $1$ by the recursion $H_{j+1}=D H_j+\ell H_j$, with $\ell=D(F^8)/(8F^8)$; the weight of $H_j$ is $2j$. The ratio $H_j/H_1$ equals $(D^jF)/(D F)$ on the metaplectic cover. It is regular at the marked CM frame because there $D F\ne0$ and the cover supplying the square-root frame is étale there. Equivalently, regularity can be checked on that finite étale cover and descended. Its evaluation in the rational differential is $Z_j/Z_1$ with the standard scalar weights. This proves the assertion, including when $Z_j=0$.

The Fricke relation (6) of the linked note gives $\overline{Z_j/Z_1}=V^{j-1} Z_j/Z_1$, with $V=(J\Omega_\tau/\bar\Omega_\tau)^2\in K^\times$ of norm one. Choose $H\in K^\times$ such that $\bar H/H=V^{-1}$; for example use $1+V$ when $V\ne-1$, and $\delta$ when $V=-1$. It follows that
$$
             h_{j,\epsilon}=H^{j-1}Z_j/Z_1\in\mathbf Q
                  \qquad(j\ge0).                                     \tag{1}
$$
In particular, the true $n!\mathcal R_n$, $n=2j+\epsilon$, is a fixed nonzero algebraic factor times a fixed nonzero algebraic number to the $j$th power times $h_{j,\epsilon}^2$. Both algebraic factors are units away from a fixed finite set. In Honda comparison their unit multipliers may depend on the prime, but have the same geometric dependence on $j$. The squares themselves in (1) are *rational* at every prime.

## The two finite polynomials

Fix an even integer $h\ge2$ for the positive source or an odd integer $h\ge3$ for the negative one. Let $p$ be sufficiently large in terms of the fixed data and $h$, inert in $K$, put $\pi=-p$, $d=p+1$, and assume the following native coefficients are integral:
$$
 \mu_j=\pi^{j-h}m_{jd,+}\quad\hbox{or}\quad
 \mu_j=\pi^{j-h}m_{(j+1)d-1,-},\qquad 0\le j\le h.                 \tag{2}
$$
For example the entire local determinant supplies (2) with $h=4$ or $5$ under the corresponding infinite-usual-primary hypothesis. Define the following polynomials over the residue field:
$$
 Q_+(a)=\sum_{j=0}^h\binom aj\bar\mu_j,\qquad
 Q_-(a)=a\sum_{j=0}^h\binom{a-1}j\bar\mu_j.                         \tag{3}
$$
Each is a scalar times a square over the algebraic closure of that field.

Indeed for $1\le a<p$ the short Honda period formula in degrees $ad,ad-1$ gives $\pi^{a-h}\mathcal R_{ad}\equiv Q_+(a)$ and $\pi^{a-1-h}\mathcal R_{ad-1}\equiv Q_-(a)/a$. All terms with $j>h$ have the extra factor $\pi^{j-h}$ times an integral mass. For $a<p$ the two degrees are below $p^2$, so [R1273, first period formula](R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md) applies throughout. The exact binomial brackets in the period formula reduce to $\binom aj$ and $\binom{a-1}j$ respectively. Wilson's theorem in the $a$ complete residue blocks gives
$$
 (ad)!/\pi^a\equiv(a!)^2,\qquad (ad-1)!/\pi^a\equiv a((a-1)!)^2.
$$
Divide the central square identity by $\pi^h$ on the positive curve or $\pi^{h+1}$ on the negative one. These exponents are even. For all $a\in\{1,\ldots,p-1\}$ where $Q_\pm(a)\ne0$, (1) and the factorial reductions imply
$$
                         Q_\pm(a)\in d_0e_0^a(\mathbf F_p^\times)^2
$$
with residual constants $d_0,e_0\ne0$ independent of $a$. The units may belong at first to a finite residue extension. The sequence of indices $j=(ad-\epsilon)/2$ or $(ad-1-\epsilon)/2$ is affine in $a$, accounting for $e_0^a$.

Suppose $Q$ is either nonzero polynomial and $k=\deg Q$. Denote the coefficient $p$-power by $\sigma$. Outside its at most $k$ roots, $Q^\sigma(a)/Q(a)=d_0^{p-1}e_0^{(p-1)a}$. Comparing consecutive arguments gives a polynomial identity of degree at most $2k$ for $p>4k+4$. The leading coefficients give $e_0^{p-1}=1$. Comparing the original ratios then gives $Q^\sigma=d_0^{p-1}Q$, and $Q/d_0$ has $\mathbf F_p$ coefficients. Away from the roots and omitted endpoints, the quadratic character of $Q(a)Q(a+1)/d_0^2$ is constant. A nonsquare polynomial of degree at most $2k$ has quadratic character sum of absolute value $O(k\sqrt p)$ unless it is a scalar times a square, by the Weil bound (or the Hasse–Weil bound on the normalization of the associated quadratic double cover). Here the sum has absolute value at least $p-O(k)$. Consequently $Q(X)Q(X+1)$ is a scalar times a square. The odd-multiplicity root set of $Q$ is translation invariant under $X\mapsto X+1$; every nonempty orbit has $p$ elements and $k<p$. It is empty.

The positive mass has $m_{0,+}=0$, hence $Q_+(0)=Q_+'(0)=0$. In particular at $h=4$ under the corresponding bad-primary assumption,
$$
               \sum_{j=1}^4 (-1)^{j-1}\pi^jm_{jd,+}/j
                                      \equiv0\pmod {p^5}.             \tag{4}
$$
This uses $[a]\binom aj=(-1)^{j-1}/j$ for $j>0$. On the negative curve put $P=Q_-/a$. The exact first root, with $\alpha/\pi\equiv-1$, yields $\sum_j(-1)^j\bar\mu_j=0$ and $P(0)=0$. Here $P(0)$ uses only the single factor $X-\alpha$. The monomial shapes under the stronger corank hypothesis follow from R1273. No bound on their leading scalar at infinitely many study primes has been obtained.

## Part III. Simultaneous nonvanishing in characteristic zero

Use the [exact characteristic-zero unary squares of the complete minus-seven masses](../notes/2026-12-07-the-two-original-minus-seven-central-period-rows-as-single-unary-theta-coefficients.md), with $f=2024$, $\epsilon=0,1$, $F_\epsilon(z)=\sum_m\chi_\epsilon(m)m^\epsilon e^{2\pi i m^2z}$ of weight $\epsilon+1/2$, and the fixed marked CM point $\tau$ of discriminant $-7$. Each $F_\epsilon$ has a simple zero there, so its algebraically normalized first covariant derivative $Z_1$ is nonzero. The [full Honda period calculation](../notes/2026-12-07-the-honda-period-rows-and-an-exact-first-shell-root-of-the-original-normal-mass.md) gives $\mathcal R_{p+1,+}=m_{p+1,+}$ and $\mathcal R_{p,-}=m_{p,-}$, using $m_{0,+}=0$. This argument only needs the characteristic-zero square identity; the withdrawn second-root assertion plays no part.

There is a single arithmetic progression of inert primes of positive density on which the two native coefficients $m_{p+1,+}$ and $m_{p,-}$ are both nonzero in characteristic zero. This assertion controls the two coefficients themselves and does not bound their valuations at $p$.

For each sign, choose a large auxiliary prime $\ell$ split in $K$, prime to the level and all denominators of the fixed CM frames, and not dividing the norm of the nonzero algebraic number $Z_1$. The marked CM elliptic curve has good ordinary reduction at $\ell$. Its complementary CM line equals the unit-root line, so Maass–Shimura and Katz ordinary raising at the marked CM point give the same algebraic coefficient up to powers of a unit period. For the ordinary operator and comparison see [Katz, *p-adic L-functions for CM fields*, Lemma 5.1.27](https://doi.org/10.1007/BF01390187) and [Andreatta–Iovita, §§1 and 5](https://ems.press/content/serial-article-files/48931). The square-root Hodge frame is obtained by the étale square-root construction in characteristic different from two; the induced derivation on it is half the logarithmic derivation on its square. The effect on the Tate expansion is $q\,d/dq$, hence
$$
             \theta^j F_\epsilon(q)=
                  \sum_m \chi_\epsilon(m)m^{2j+\epsilon}q^{m^2}.
$$
If $2j+\epsilon\equiv2+\epsilon\bmod(\ell-1)$ with $j\ge1$, this is coefficientwise congruent modulo $\ell$ to $\theta F_\epsilon$. The terms with $\ell\mid m$ vanish for both. The ordinary $q$-expansion principle gives the same congruence upon evaluation in the Igusa frame at the actual marked ordinary CM point. To avoid half-weight multiplier choices in this step one can take eighth powers on the common tower, obtaining honest integral-weight functions with trivial multiplier. Unit-root raising preserves holomorphy on that tower. The right hand value is a unit by our choice of $\ell$. Thus $Z_j$ is nonzero whenever the congruence on its weight holds.

Choose first $\ell_+\equiv2\bmod7,\ 3\bmod4$ outside the finite exceptional set for the positive source. Choose $\ell_-\equiv2\bmod7,\ 3\bmod4,\ 2\bmod3$ outside the negative exceptional set, with $\ell_-\equiv-1$ modulo every odd prime divisor of $\ell_+-1$. These conditions are compatible: $7$ does not divide $\ell_+-1$ and the condition at $3$, when present, agrees. Dirichlet's theorem supplies both primes. They are split since $2$ is a square modulo $7$. The two moduli $\ell_\pm-1$ have gcd two, are prime to seven and have exact $2$-adic valuation one. Also $3\nmid\ell_--1$. Consequently the conditions
$$
 p\equiv1\pmod{\ell_+-1},\quad p\equiv3\pmod{\ell_--1},\quad
 p\equiv3\pmod7,\quad p\equiv1\pmod4
$$
define a reduced residue class. Its primes are inert in $K$ and have positive density. For large $p$ in it the chosen auxiliary congruences apply to the positive weight $n=p+1$ and negative weight $n=p$, respectively. Their two $Z_j$ are nonzero. The exact characteristic-zero square identity and the genuine short Honda formula therefore prove the simultaneous assertion. Neither auxiliary prime supplies a valuation bound at the moving study prime $p$.
