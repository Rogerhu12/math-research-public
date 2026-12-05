# R37. The primitive original quadratic reading on a complete supersingular point-trace kernel

**Proved intermediate result.** Fix either $d=137,219$. For each sufficiently large prime $p=3\bmod4$ put
$$
 M=\Phi_{2p}(p)=\frac{p^p+1}{p+1},\qquad R=\operatorname{rad}(M).
$$
The weighted finite-field sum (1) below is nonzero exactly when the indicated directional quadratic coefficient of the original Mazur–Tate element of $E_d$ at the squarefree conductor $R$ is nonzero. Its domain is the entire point-trace kernel over $\mathbf F_{p^{2p}}$, with a specified zero weight at its nonprimitive points. The full set of points and the summands are defined over that degree-$2p$ field. The proportion of its primitive Frobenius orbits making a nonzero contribution to the sum tends to one. Nonvanishing after adding the contributions is open.

## The auxiliary modulus and the direction

$M$ is positive and odd, $M=3\bmod4$ because $p=-1\bmod4$, and $M=1-p\bmod p^2$. Also $\gcd(M,p+1)=1$: the alternating expansion of $M$ evaluated at $p=-1\bmod(p+1)$ is $p\bmod(p+1)$. Each prime $\ell\mid M$ is odd, differs from $p$, divides $p^p+1$ and does not divide $p+1$. Thus $\operatorname{ord}_\ell(p)=2p$ and $\operatorname{ord}_\ell(-p)=p$. In particular $\ell\ge2p+1$. For $p$ large all these primes are good for both original curves. There is an inert $\ell=3\bmod4$ among them because $M=3\bmod4$. There is also a (possibly different) prime $\ell_0\mid R$ with $p\parallel\ell_0-1$, because otherwise $M=1\bmod p^2$.

For every $\ell\mid R$ take a nonzero homomorphism $\lambda_\ell:\mathbf F_\ell^\times\to\mathbf F_p$. Scale these homomorphisms by nonzero scalars so that
$$
 \lambda=\sum_{\ell\mid R}\lambda_\ell:(\mathbf Z/R)^\times\to\mathbf F_p,
 \qquad k=\lambda(p^2)\ne0 .
$$
Indeed $p^2$ has order $p$ modulo $\ell_0$, and its image in the order-$p$ quotient there is nonzero by the exact depth at $\ell_0$. Fix all the other nonzero scalars arbitrarily. There is at most one forbidden scalar at $\ell_0$ among $p-1\ge2$ choices. This allows an arbitrary number of prime factors of $R$. Define $\chi=\zeta_p^\lambda$. It is even and primitive of conductor exactly $R$. On Gaussian residues modulo $M$ its norm pullback is used only on $(O/M)^\times$, where $O=\mathbf Z[i]$. At a split $\ell$ both coordinates must be units. The norm on units modulo each residue prime is surjective in the inert case; in the split case it is the product of the coordinates, and restriction to either single coordinate is surjective. Thus the norm pullback is ramified at each Gaussian prime above $R$, including both places of every split factor.

Let $E_1:y^2=x^3-x$. Its reduction at $p$ has trace zero: in the quadratic-character point count the terms of $x$ and $-x$ cancel, since $(-1/p)=-1$. The characteristic polynomial of arithmetic point Frobenius $F:(x,y)\mapsto(x^p,y^p)$ therefore gives $F^2=[-p]$. Write $\sigma=F^2$. Over $\mathbf F_{p^{2p}}$ all points form $E_1[p^p+1]$, and over $\mathbf F_{p^2}$ they form $E_1[p+1]$, by the respective fixed-point equations. The point trace is $1+\sigma+\cdots+\sigma^{p-1}=[M]$, since $p$ is odd. Its kernel is exactly $E_1[M]$ of size $M^2$ and index $(p+1)^2$. Multiplication by $M$ maps onto the base group; the two torsion factors are coprime. Fix one good-reduction embedding and the labels $P_u=[\Omega u/M]$ from the square complex lattice $\Omega O$, as in R26. Prime-to-$p$ reduction identifies all of them with this full kernel. Frobenius $\sigma$ carries $P_u$ to $P_{-pu}$.

## The fixed coefficients

Let $m=4d$, $\mathfrak f=(1+i)^3$, and take $\kappa=(137/\cdot)$ for $d=137$ and $\kappa=(-219/\cdot)$ for $d=219$. With the CM character $\psi((\alpha))=\alpha$ for the unique primary odd generator, the Hecke series of $\psi\cdot(\kappa\circ N_{K/\mathbf Q})$ is $L(E_d,s)$. Indeed these are quadratic twists of the conductor-32 form; changing the sign of the quadratic twisting discriminant by the Gaussian character has trivial pullback on odd Gaussian norms. At each odd prime of $d$ the indicated primitive quadratic character is ramified after norm pullback, and at the dyadic prime the primary CM character is ramified. Write $C_c=[\Omega c/m]$, $Z=\mathcal E_1^*(\,\cdot\,,\Omega O)$ and
$$
 H_d(P)=\sum_{\substack{c\in(O/m)^\times\\c=1\bmod\mathfrak f}}
                 \kappa(Nc)Z(P+C_c).
$$
The old weights sum to zero by orthogonality on the odd part. Accordingly the zeta addition law identifies this expression with the sum with the same weights of $Z(C_c)+(Y(P)-Y(C_c))/(X(P)-X(C_c))$, in coordinates $Y^2=X^3-X$. It is a rational function of fixed finite degree $D_d>0$. Its simple poles at the distinct $-C_c$ have nonzero residues. The marked orders are prime to the large $p$ and coprime to $M$, so they reduce distinctly and none is a pole at a point of $E_1[M]$. The constants $Z(C_c)$ are algebraic and integral in the unramified torsion ring at $p$: the zeta addition law applied to successive multiples of a point of order $t$ expresses $-t Z(C_c)$ by the sum of nonsingular chord and tangent slopes, as in R26. This formula is equivariant under Frobenius because the curve, group law and arithmetic differential are defined over $\mathbf F_p$. Applying $\sigma$ to the coefficients replaces $C_c$ by $[-p]C_c$. Multiplication by $-p$ permutes the primary residues ($-p=1\bmod4$) and preserves $\kappa(Nc)$. Thus $\bar H_d$ is defined over $\mathbf F_{p^2}$, has degree at most $D_d$, and remains nonconstant by its distinct marked poles. No large residue extension for the old marks is required for evaluating this function.

For the following sum assign the value zero to every nonunit label, without taking a logarithm there. For the other labels use the norm modulo $R$. The complete original test is
$$
 {\cal S}_{d,p}(\lambda)
       =\frac12\sum_{P_u\in\ker\operatorname{Tr}}
             {\bf1}_{u\in(O/M)^\times}\,\lambda(Nu)^2\,\bar H_d(P_u)
                      \quad\text{in }\mathbf F_{p^{2p}}.                 \tag{1}
$$
In fact (1) is fixed by $\sigma$, by the vanishing of the two lower moments established below.

## Primitive conductor, Euler factors and normalization

Use $\Omega$ for the positive real period of the arithmetic differential of $E_1$ as in R26 and $\Omega_d=\Omega/\sqrt d$ for the positive real period in the displayed twist model. Splitting the primary Gaussian generators into their classes modulo $mM$, R26 (3) gives the following characteristic-zero equality:
$$
 {\cal V}=\sum_{u\in(O/M)^\times}\chi(Nu)H_d(P_u)
       =-\frac{mM}{\Omega}\,\chi(m^2)^{-1}L(f_{E_d}\otimes\chi,1).       \tag{2}
$$
Indeed in the residue-class Hecke sum write $c=-\bar a/M\bmod m$, $u=-\bar a/m\bmod M$. These independent variables recover exactly its primary unit labels. The old condition $c=1\bmod\mathfrak f$ follows from $M=-1\bmod4$, $\kappa(Nc)=\kappa(Na)$ since $M^2$ is a square, and $\chi(Na)=\chi(m^2)\chi(Nu)$. The old analytic argument $[\Omega\bar a/(mM)]$ is $-C_c-P_u$ and $Z$ is odd. The norm-pulled-back character has already removed every prime over $R$, so even if $M$ has higher prime powers the Hecke series omitting the primes of $mM$ is the *primitive* twisted series. With $\chi$ replaced by the trivial character it is imprimitive at $R$ and vanishes since $L(f_{E_d},1)=0$, a fixed original central vanishing. In particular $\sum H_d(P_u)=0$ over the unit labels in characteristic zero. This is the only use of the trivial-character value in the expansion.

To keep track of periods and the two-to-one orbit convention, write $P_d^+$ for the actual Néron half-real-period denominator of R88. Take path sign $2\pi i\int_\infty^{a/R} f_{E_d}(z)\,dz$ and denote its real part by $J(a/R)$. In this convention the once-per-$\pm$-orbit evaluation is
$$
 \Theta_{d,R}(\bar\chi)
 =\frac{1}{2P_d^+}\sum_{a\bmod R}^{*}\bar\chi(a) J(a/R)
 =\frac{\tau_R(\bar\chi)}{2P_d^+}L(f_{E_d}\otimes\chi,1)
 =-\frac{\Omega}{2P_d^+mM}\,\chi(m^2)\tau_R(\bar\chi)\,{\cal V}.        \tag{3}
$$
Here $\tau_R(\bar\chi)=\sum_a^*\bar\chi(a)e^{2\pi i a/R}$. The middle equality follows by the finite primitive Gauss transform on the Abel-regularized Fourier expansion of the path integral. Evenness gives the same transform after taking the real part. Reversing the path convention reverses the entire sign; inverting group coordinates exchanges $\chi$ and $\bar\chi$ and preserves the quadratic coefficient. The ratio $\Omega/P_d^+=\sqrt d\,(\Omega_d/P_d^+)$ is a $p$-unit outside a fixed finite set: the second factor is fixed nonzero rational because the quadratic-twist change of integral differential differs from a minimal one by a rational scaling and the real-component factor is fixed. All $q$-dependent factors in (3), here the factors belonging to primes of $M$, are accounted for. In particular $\tau_R(\bar\chi)\bmod(\zeta_p-1)=\sum_a^*e^{2\pi i a/R}=\mu(R)=\pm1$ in an unramified extension, by squarefreeness of $R$ and finite inclusion-exclusion. Also $mM$ is a $p$-unit.

It matters that the Mazur–Tate conductor in (3) is $R$. For the same $\bar\chi$ inflated to $M=Re$, summing the additive exponential over the lifts modulo $M$ yields zero unless $e\mid n$ and yields $e\tau_R(\bar\chi)\chi(n/e)$ otherwise. The Fourier expansion therefore gives precisely
$$
              \Theta_{d,M}(\bar\chi)=a_e(f_{E_d})\Theta_{d,R}(\bar\chi).
$$
Indeed $\chi(k)\ne0$ implies $(k,e)=1$, and $a_{ek}=a_ea_k$. This factor can vanish, for example if an inert good prime occurs to odd exponent in $e$. The kernel in (1) retains the entire $M$ even when (3) is applied at $R$.

Let $\varpi=\zeta_p-1$, $v_\varpi(\varpi)=1$. R88, as applied to the two actual curves in R1 §4, gives $\Theta_{d,R}\in I^{s_d(p)}$, $s_d(p)=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)\ge2$. This uses usual local conditions and applies to this squarefree modulus, with no splitting assumption on its factors. Thus (2)–(3) give $v_\varpi({\cal V})\ge2$. For integer lifts $e_u$ of $\lambda(Nu)$, the constant in the expansion $\sum_u(1+\varpi)^{e_u}H_d(P_u)$ is zero. Its linear coefficient lies in an unramified $p$-integral ring and is divisible by $\varpi$, hence by $p$. Its linear term contributes zero modulo $\varpi^3$ since $p\ge5$. Also the reduction of that coefficient is zero, so the quadratic divided residue is exactly (1). Consequently
$$
 {\cal S}_{d,p}(\lambda)\ne0
 \quad\Longleftrightarrow\quad
 v_\varpi(\Theta_{d,R}(\bar\chi))=2
 \quad\Longleftrightarrow\quad
 [\Theta_{d,R}]_{\,-\lambda}\ne0\text{ in }I(C_p)^2/I(C_p)^3.           \tag{4}
$$
For the last step project to $C_p$ by $-\lambda$; $I^2/I^3=\mathbf F_p(g-1)^2$ by R1 §3 and evaluation at $g=\zeta_p$ takes its coefficient to the divided residue modulo $\varpi$. The lower-moment assertions imply $\sigma$ fixes (1), since $\sigma$ translates $\lambda(Nu)$ by $k$. A nonzero (4) forces $s_d(p)=2$ and usual $\Sha(E_d/\mathbf Q)[p^\infty]$ finite by the usual Kummer exact sequence. This is an original composite-conductor test on the given curve.

## What happens on the actual Frobenius orbits

On unit labels $\sigma$ has order $p$ and acts freely: $(-p)^p=1\bmod M$, while $(-p)^j\ne1$ already modulo any $\ell\mid R$ for $1\le j<p$. Let $P$ be a representative, $H=\bar H_d(P)$ and $b=\lambda(Nu)$ its initial exponent. Without the common $1/2$, its contribution to (1) is
$$
                      \sum_{j=0}^{p-1}(b+jk)^2\sigma^j H.
$$
In $\mathbf F_p[T]/(T^p-1)$ this operator is $(T-1)^{p-3}$ times a unit. Indeed $\sum T^j=(T-1)^{p-1}$, its first $T\,d/dT$ derivative is $-T(T-1)^{p-2}$, and the second is $2T^2(T-1)^{p-3}-T(T-1)^{p-2}$. The remaining factor has value $2k^2$ at $1$. Vanishing of an orbit's actual contribution is consequently equivalent to $(\sigma-1)^{p-3}H=0$. On $\mathbf F_{p^{2p}}$, this last operator is a nonzero monic additive polynomial in $H$ of degree $p^{2(p-3)}$. Each of its roots has at most $D_d$ geometric preimages under $\bar H_d$. The number of unit labels is
$$
 |(O/M)^\times|=M^2\prod_{\mathfrak l\mid M}(1-1/N\mathfrak l)
      \ge M^2(1-1/(2p+1))^{2p}\gg M^2 ,
$$
because $\omega(M)<p$ follows from $M<p^{p-1}$ and $\ell\ge 2p+1$. Since $M\asymp p^{p-1}$, at most $O_d(p^{-4})$ of the primitive points, and the same fraction of their free orbits, have zero contribution. This concerns the actual orbit summands of (1). It gives no bound on cancellation between different orbits.

One can obtain arbitrarily many different first-depth primes with a common linear bound on the field degree. Fix distinct odd squarefree $h_i\ge1$, take $p$ larger than all $2h_i$, and use $M_i=\Phi_{2ph_i}(p)$. If $\ell\mid M_i$, then $\ell\ne p$ and $\operatorname{ord}_\ell(p)=2ph_i$: for $\ell\nmid2ph_i$ this follows from separability of $X^{2ph_i}-1\bmod\ell$; if $\ell\mid2h_i$, then modulo $\ell$ the roots of $\Phi_{2ph_i}$ have order $2ph_i/\ell$, by the squarefree cyclotomic identity $\Phi_{\ell n}(X)=\Phi_n(X^\ell)/\Phi_n(X)$, $(n,\ell)=1$. Such order is divisible by $p>\ell-1$, impossible. The identity $\Phi_n(X)=\prod_{a\mid n}(1-X^a)^{\mu(n/a)}$ for $n>1$ gives $M_i=1-\mu(2ph_i)p\bmod p^2$ with nonzero linear coefficient. Thus each $M_i$ has an $\ell_i$ with $p\parallel\ell_i-1$, and distinct $i$ give distinct primes by their orders. For $h=\operatorname{lcm}_i h_i$, the complete $E_1[\prod_i\ell_i]$ is defined over $\mathbf F_{p^{2hp}}$ since $-p$ has order $ph_i$ modulo $\ell_i$. This last supply statement is independent of the nonvanishing requested in (4).

[R1 and its exact usual-Selmer input](R1-all-odd-primes-and-full-progression-original-cycle.md) · [R26, residue-class Hecke formula (3)](R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md) · [Bannai–Kobayashi, Eisenstein–Kronecker series](https://arxiv.org/abs/math/0610163)
