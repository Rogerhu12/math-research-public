# Sharp complex growth and a common heat transform for the two native derivatives

For the exact series $\mathcal V_d(t)$ in R58 write $c_{d,j}=[t^j]\mathcal V_d(t)$ and $G_d(z)=\mathcal V_d(L_3^{-1}(z))$. Let $\beta>0$ be the real primitive period of $y^2=x^3-x$ with $dz=dx/(2y)$. Write $\Lambda=\beta\mathbf Z[i]$ and $\tau=\beta/(1-i)$. The following statements concern the original two marked rows $d=137,219$.

$$
 \limsup_{j\to\infty}
 \left({|c_{d,j}|\over (j!)^{3/2}}\right)^{1/j}
       ={2\sqrt{\pi d}\over\beta^3}=:T_d.                             \tag{1}
$$
For any nonzero constant linear combination of the two rows the same limit superior is $T_{d_0}$ with $d_0$ the largest participating degree. In particular each native series, and each nonzero algebraic constant combination, satisfies no nontrivial linear differential equation over $\overline{\mathbf Q}(t)$.

## Actual degrees and coefficients

The period multipliers are calculated in the R43 fixed-polynomial supplement, “Divisors and degree bounds”. The matrix attached to each old summand satisfies $g^*g=dI$. In period units $w=z/\beta,\ h=u+iv\in\mathbf Z[i]$ this gives the multiplier of the full section $P_d(\beta w)$ under $w\mapsto w+h$,
$$
 \chi_d(h)\exp(\pi d\bar h w+\pi d|h|^2/2).
$$
The signs are $\chi_{137}(h)=(-1)^{uv}$, $\chi_{219}(h)=(-1)^{uv+u+v}$. Consequently $e^{-\kappa_d|z|^2}|P_d(z)|$ is lattice periodic, $\kappa_d=\pi d/(2\beta^2)$. It has positive value at some $z_0$, as $P_d^{(4)}(0)\ne0$, and is globally bounded. Its value along $z_0+n\beta$ proves that $\limsup_{R\to\infty}\log\max_{|z|=R}|P_d(z)|/R^2=\kappa_d$. Cauchy's bound optimized over $R$ yields $\limsup(|P_d^{(n)}(0)|/\sqrt{n!})^{1/n}\le\sqrt{2\kappa_d}$. Conversely if its left side is at most $a$, Cauchy–Schwarz gives, for every $b>a$ and every $\eta>1$,
$$
 \sum_{n\ge0}|P_d^{(n)}(0)|R^n/n!
 \ll_{b,\eta}\bigg(\sum_{n\ge0}{(\eta b R)^{2n}\over n!}\bigg)^{1/2}.
$$
It follows by letting $b\downarrow a,\eta\downarrow1$ that equality holds.

On $4\mid n$, the nearest four poles of the R58 kernel give $(|\nu_n|/(n-1)!)^{1/n}\to\sqrt2/\beta$. Its exact invariant coefficient is $[z^{n-1}]G_d=P_d^{(n)}(0)\nu_n^2/(n-1)!$, and all other coefficients vanish. This proves (1) for $G_d$. If $L(t)=t+O(t^2)$ is an analytic germ, $L^k$ has degree-$j$ coefficient bounded by $C^{j-k}\binom{j-1}{j-k}$ for $j\ge k\ge1$, by majorizing $L/t$ coefficientwise by $(1-Ct)^{-1}$. For $s\ge1$ this bound multiplied by $(k!/j!)^s$ is at most $C^{j-k}/(j-k)!$. Thus substitution by $L$ preserves every bound $|a_j|\le H b^j (j!)^s$ up to the harmless constant $e^{C/b}$. Apply this in both directions to $L_3$. The distinct types give the asserted linear-combination formula by the two triangle inequalities for the normalized coefficients.

The ordinary generating series $\sum_{k\ge1}c_{d,4k-1}X^k/(k!)^6$ has finite radius with reciprocal $4^6T_d^4=2^{16}d^2\pi^2/\beta^{12}$, by Stirling and fourfold support. The reciprocal is transcendental. Nesterenko, *Modular functions and transcendence questions*, Sbornik Math. 187 (1996), p.1321, Corollary 4, gives algebraic independence of $\pi,\beta$ for this CM curve; the same page gives $\beta=\Gamma(1/4)^2/\sqrt{8\pi}$ explicitly. The primary article and its Corollaries 4–5 were checked in the [publisher's full text](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=158&what=fullteng). If the native series were D-finite, its step-four section would be D-finite, by roots-of-unity filtering followed by the algebraic fourth-root substitution (equivalently restrict the coefficient recurrence to an arithmetic progression). Division of the $k$-th coefficient by $(k!)^6$ preserves a polynomial-coefficient recurrence, by substituting and clearing the finite factorial ratios. A convergent D-finite series over $\overline{\mathbf Q}$ with positive finite radius has a singular point of that modulus among the algebraic zeros of its leading coefficient. This contradicts the computed radius. The same argument applies to the algebraic constant combinations above.

## The same Gaussian divisor sum of two original heat transforms

Define $H_d(u)=\sum_{m\ge0}P_d^{(2m)}(0)u^m/m!$, $R_d=\beta^2/(2\pi d)$, and
$$
 B_d(w)=\sum_{m\ge1}
     {[z^{2m-1}]G_d\over(2m-1)!\,m!}\,w^m.
$$
The nonzero sectors have even $m$; $H_d$ starts at degree 2. For $[\gamma]\in(\mathbf Z[i]\setminus\{0\})/\mu_4$, let $d_K(\gamma)$ count the integral ideal divisors of $(\gamma)$. In both original rows one has
$$
 B_d(w)=16\sum_{[\gamma]} d_K(\gamma)\left[
 H_d\!\left({(1-i)^4w\over\beta^4\gamma^2}\right)
 -4H_d\!\left({(1-i)^2w\over\beta^4\gamma^2}\right)
 +4H_d\!\left({w\over\beta^4\gamma^2}\right)\right].                 \tag{2}
$$
Indeed R58 gives $\nu_n/(n-1)!=((1-i)^n-2)\,4\beta^{-n}\sum_{[\gamma]}\gamma^{-n}$. At $4\mid n\ge4$ the Dirichlet product is absolutely convergent, with coefficient $d_K(\gamma)$. Substitution of $n=2m$ gives (2), and invariance under changing the Gaussian unit representative follows from even $m$. Normal convergence on compact subdisks follows from $\sum d_K(\gamma)|\gamma|^{-4}<\infty$ and the double zero of $H_d$. The single $[\gamma]=[1]$ term $16H_d(-4w/\beta^4)$ is the whole contribution at the closest circle; the remaining terms are analytic for $|w|<\beta^4R_d/2$, compared to the first radius $\beta^4R_d/4$.

For completeness the entire first circle is a natural boundary. Put $A_d=\pi d/(2\beta^2)$. The above translation at $\beta$ gives the Fourier expansion
$$
 e^{-A_d z^2}P_d(z)
   =\sum_{\ell\in\mathbf Z+\eta_d} C_{d,\ell}
             e^{-\pi\ell^2/d}e^{2\pi i\ell z/\beta},
 \qquad \eta_{137}=0,\quad\eta_{219}=1/2 .
$$
Translation by $i\beta$ in the same multiplier shows $C_{d,\ell+d}=\chi_d(i)^{-1}C_{d,\ell}$, so these coefficients are periodic of period $2d$. The Fourier series converges normally on compact sets. It is nonzero, and even under $\ell\mapsto-\ell$, by the original evenness. The elementary heat equation on $e^{A z^2+Bz}$ gives the value $(1-4Au)^{-1/2}\exp(B^2u/(1-4Au))$ at $z=0$. Termwise use near zero, then analytic continuation, gives
$$
 H_d(u)=(1-u/R_d)^{-1/2}
 \sum_\ell C_{d,\ell}\exp\!\left[-{\pi\ell^2\over d}
                  {1+u/R_d\over1-u/R_d}\right].                       \tag{3}
$$
At a rational imaginary value $ir$ of the Cayley variable, approach it along $y+ir,\ y\downarrow0$. The coefficients $C_{d,\ell}e^{-\pi i r\ell^2/d}$ are periodic on the shifted integer lattice. Poisson summation separately on each of its finitely many residue classes gives a term $c y^{-1/2}$ from the zero dual frequency plus an $O(y^{-1/2}e^{-a/y})$ remainder, for some $a>0$. If $c\ne0$ the function is unbounded there. If $c=0$ it is flat to all orders along that transverse arc; a holomorphic extension would then vanish identically. The scalar outside the sum is holomorphic and nonzero near each finite such Cayley value. These values correspond to a dense subset of $|u|=R_d$. Formula (2) now gives a natural boundary on $|w|=\beta^4R_d/4$ for the genuine transform $B_d$. The different two radii also give this conclusion for their constant linear combinations, with the smaller participating radius.

The $(2m-1)!\,m!$ in (2) is an actual Borel normalization and all Gaussian dilates, including the archimedean period, remain present. R58 under a finite-success hypothesis bounds denominators in the original native ordinary coefficients. It does not give the same finite-support assertion after this transform, nor does the natural boundary imply infinitude of successful primes.

# Native heat transform and its finite places

Keep the two series $B_d$ in the preceding heat calculation, formed in the invariant variable. Write
$$
 a_{d,m}=\frac{[z^{2m-1}]G_d(z)}{D_m},\qquad
 h_{d,m}=\frac{[t^{2m-1}]\mathcal V_d(t)}{D_m},\qquad
 D_m=(2m-1)!\,m!,\qquad H_d^{\rm nat}(w)=\sum_{m\ge1}h_{d,m}w^m.
$$
Thus $B_d(w)=\sum a_{d,m}w^m$; $H_d^{\rm nat}$ denotes this normalized native transform only, not the Jacobi heat function $H_d$ used inside the divisor sum.

**Complex continuation in the actual native coordinate.** The native transform has the same natural boundary $|w|=r_d=\beta^6/(8\pi d)$. Here is a direct proof that treats also cusps at which the unary theta is flat. For any of the mutually inverse analytic substitutions $L=L_3,L_3^{-1}$, write $L(t)/t=1+K(t)$, $K=O(t^4)$ supported on multiples of four, and set $q_{j,s}=[t^{2j}]K(t)^s$. Then $|q_{j,s}|\le C^j$ simultaneously for $0\le s\le j/2$ by Cauchy's estimate on a fixed small circle (enlarge $C$). Let $D=w\,d/dw$, $(Z)_{\overline a}=Z(Z+1)\cdots(Z+a-1)$. On any positive-order normalized series $f=\sum f_m w^m$, the exact action of substitution before the normalization is
$$
 \mathcal T_L f
   = f+\sum_{j\ge1}w^j\sum_{0\le s\le j/2}q_{j,s}
 \frac{\binom{2D-1}{s}}{(2D)_{\overline{2j}}(D+1)_{\overline j}}\,f .
                                                                    \tag{4}
$$
This follows by applying it to each monomial $w^m$; the coefficient of $w^{m+j}$ receives the factor $[t^{2j}](L/t)^{2m-1}D_m/D_{m+j}$.

On a bounded star-shaped domain where $f$ is holomorphic with $f(0)=0$, use the sup norm of $f(w)/w$ on smaller compact star sets. The integral operator
$$
        (aD+b)^{-1}f(w)=\int_0^1 t^{b-1}f(t^a w)\,dt
$$
has norm at most $1/(a+b)$ for $a>0,\ b\ge0$. Pair the first $s$ denominator factors with $2D-1-h$, $0\le h<s$; each ratio is $1-(1+2h)/(2D+h)$ with norm at most 3. The rest, including $1/s!$, have norm at most $(s+1)/((2j+1)!(j+1)!)$. Formula (4) therefore converges normally on every such domain, and sends continuations to a star-shaped cap to continuations on that cap. The same formula for the inverse substitution gives the converse. The ordinary disk radii agree by (4) and its inverse, and a hypothetical continuation of $H_d^{\rm nat}$ through any point of the first circle would imply one of $B_d$. The statement holds likewise for nonzero constant linear combinations, using the smaller of the participating radii.

**Ordinary study places.** At every good split $p$ the invariant transform has *exactly* $p^{-5/(p-1)}$ as its $p$-adic convergence radius in $w$, independently of the usual Selmer outcome. At a successful place the native transform has the same exact radius, whereas at every unsuccessful place its radius is at least $p^{-3/(p-1)}$. To verify the first assertion, use the exact coefficients
$$
 a_{d,m}=\frac{P_{d,2m}\nu_{2m}^2}{(2m-1)!^2\,m!}.
$$
From R58 the numerator is always of valuation at least $-O(1+\log_p m)$. On the original principal sequence $2m=(p-1)p^e$, $M_{d,p}$ is a nonzero Iwasawa series: its $(p-1)$-st moment equals $P_{d,p-1}$ times the true nonzero Euler and period factors, and the original integer is nonzero by R49. For $s_p=\operatorname{ord}_0 M_{d,p}\ge1$, the true unit-shell moment gives
$$
 v_p(P_{d,2m}\nu_{2m}^2)=(s_p-2)(1+e)+O_{p,d}(1)
                      \qquad(e\longrightarrow\infty).
$$
The $p$-adic radius formula and Legendre's formula now give the exact invariant radius. For the native coefficients use the R58 radius of $\mathcal V_d$. In the successful case fourfold support gives $\limsup(-v_p c_{d,2m-1})/m=2/(p-1)$, and $v_p D_m/m\to3/(p-1)$. In the unsuccessful case $c_{d,2m-1}\in\mathbf Z_p$, which gives the stated bound.

**Inert places and global normalization.** At any good inert $p$, $v_p(h_{d,m})\ge-v_p D_m$ by native integrality in R58, while the stronger invariant estimate is
$$
             v_p(a_{d,m})\ge-v_p(m!)-2\lfloor 2m/(p^2-1)\rfloor .
$$
Thus the analytic equality of the natural boundaries does not identify their ordinary or inert local costs. If the good success set is finite, the fixed R58 integer $C$ can be increased so that $C^{2m}D_m h_{d,m}\in\mathbf Z$ for both rows and every $m$. The actual factorial budget of this conclusion is $\log D_m=3m\log m+O(m)$. In particular it does not make the finite-support claim for the unnormalized $\mathcal V_d$ into one for its analytic native heat transform. For a genuine exterior coefficient of two normalized rows at indices $m,n$ the corresponding unconditional denominator factors under this hypothesis are $D_mD_n$, since they multiply the rows in the exact determinant; no second gain from coefficient normalization is implicit.

# Differential algebraic independence of the two native derivatives

Write $G_d(z)=\mathcal V_d(L_3^{-1}(z))=\sum b_{d,n}z^n$. Use the exact old heat transform and all its Gaussian terms from the preceding calculation. Its series
$$
 B_d(w)=\sum_{m\ge1}\frac{b_{d,2m-1}}{(2m-1)!\,m!}w^m
$$
has the full circle of radius $r_d=\beta^6/(8\pi d)$ as natural boundary. We prove that the two $\mathcal V_d$ are differentially algebraically independent even over the field of convergent meromorphic germs in the native parameter $t$. Any differential field containing both native transforms has differential transcendence degree at least two over the convergent meromorphic germs. In particular no differential extension of finite ordinary transcendence degree over that base can contain either native transform.

**Pass to ordinary Borel convolution.** Set
$$
 Y_d(x)=x^{3/2}G_d(x^{3/2})=\sum_{m\ge1} b_{d,2m-1}x^{3m},
 \qquad \Phi_d(w)=\sum_{m\ge1}\frac{b_{d,2m-1}}{(3m)!}w^m .
$$
The fractional exponents give an ordinary formal series in this display. The radius of $\Phi_d$ is $27r_d/4$ by Stirling. It is again a natural boundary. Indeed
$$
  (4/27)^m\binom{3m}{m}
       =\frac{(1/3)_m(2/3)_m}{(1/2)_m(1)_m}.
$$
The right side is the product of the $m$-th moments of two probability measures on $[0,1]$, namely beta distributions with parameters $(1/3,1/6)$ and $(2/3,1/3)$. Thus with these measures and $D=w\,d/dw$,
$$
 B_d(w)=2D\iint\Phi_d\bigl((27/4)uv w\bigr)\,d\mu_1(u)\,d\mu_2(v).
$$
Any analytic cap crossing the circle of $\Phi_d$ yields a smaller star-shaped cap, together with its original disk. On compact subsets the integral is of uniformly bounded analytic functions, so $B_d$ would extend at the corresponding boundary point. Consequently the standard, constant-free Borel transform $\mathfrak B Y_d=(d/d\xi)\Phi_d(\xi^3)$ has the full circle of radius $\rho_d=(27r_d/4)^{1/3}$ as natural boundary. Differentiation preserves this assertion by local integration. In particular $\rho_{219}<\rho_{137}$.

**An elementary first-boundary lemma.** Use $\mathfrak B f=\sum_{n\ge1}f_n \xi^{n-1}/(n-1)!$, discarding the constant only. Suppose its circle of finite positive radius $R$ is a natural boundary. Then $f$ satisfies no nonzero polynomial differential equation whose finitely many coefficient series have Borel transforms holomorphic on disks of radius greater than $R$, provided the polynomial of smallest order and highest-derivative degree can be taken over a differential coefficient field with this property. Equivalently it is enough to use an integral differential coefficient ring with this property, clear rational denominators, and require a separant which is nonzero on the solution. The relevant coefficient rings below enjoy this property: products are Borel convolutions together with constant multiples, derivatives and multiplication/division by finite powers of $x$ preserve analytic Borel disks. For instance $\mathfrak B(f/x)=(\mathfrak Bf)'$ for $f(0)=0$, and $\mathfrak B(x^2 f')=\xi\mathfrak Bf$. The Borel transform of any convergent coefficient is entire. Rational coefficient denominators in the differential indeterminates which are nonzero after evaluation may simply be cleared.

Indeed write $\Delta=x^2d/dx$. After clearing finite powers of $x$, a relation would give $F(x,f,\Delta f,\ldots,\Delta^r f)=0$. Take one for which some $c_j=F_{Y_j}(x,f,\ldots,\Delta^r f)$ is a nonzero formal series. A minimal-order and then minimal-degree equation in the highest derivative has this property in characteristic zero. Let $v$ be the minimum $x$-order of these nonzero coefficients, after clearing coefficient poles. Choose $N>v+1$. Take $P$ to be the degree-$N$ polynomial truncation of $f$ and put $f=P+x^N u$, $u(0)=0$. Then
$$
 \Delta^j(x^Nu)=x^N(\Delta+Nx)^j u .
$$
The linearization coefficients at $P$ agree with the $c_j$ through degree $v$. Divide the substituted equation by $x^{N+v}$. The constant parts of the linear terms are $p(\Delta)u$, where $p(Z)=\sum_j[x^v]c_j Z^j\ne0$. Every other linear coefficient has positive order; all nonlinear terms have a factor $x^{N-v}$. The operators $(\Delta+Nx)^j$ introduce only coefficients vanishing at zero beyond $\Delta^j$. The source term is divisible by $x^{N+v}$ because the formal equation holds at $f$, and the remaining linear and nonlinear terms are all divisible by that power before division. Every new coefficient and source still has a Borel disk larger than $R$. The Borel transform $U=\mathfrak Bu$ has the same natural boundary, since it is the $N$-th derivative of $\mathfrak B(f-P)$.

Borel transformation gives $p(\xi)U(\xi)$ equal to an analytic source plus finitely many convolution monomials. Their factors are coefficient germs analytic beyond $R$ and germs $\xi^j U(\xi)$. All monomials containing the unknown have at least two convolution factors: the omitted scalar one-factor terms are exactly $p(\xi)U(\xi)$. To verify local continuation pick any $|\xi_0|=R$ with $p(\xi_0)\ne0$. Take $1/2<s<1$ sufficiently close to 1, then a sufficiently small disk $D$ at $\xi_0$, so that $s|\xi|<R$ throughout $D$. The multiple convolution on the radial segment can be written as the integral over $t_i\ge0,\ \sum t_i=1$, with arguments $t_i\xi$. The portion where all $t_i\le s$ is analytic on $D$. The remaining portions are disjoint, each with a single $t_i>s$. A large coefficient factor, when present, has no obstruction on $D$; when the large factor is the unknown its portion is
$$
       \int_{s\xi}^{\xi} z^{j_i} U(z) K_i(\xi-z)\,dz ,
$$
with $K_i$ the convolution of the other factors, holomorphic near zero. This formula first holds inside the original disk. The lower endpoint may be replaced by a fixed $z_*\in D\cap\{|\xi|<R\}$ by adding an analytic term: the segment between $s\xi$ and $z_*$ stays in the original disk, and after taking $s$ close to 1 and $D$ small all its $\xi-z$ remain in the disk of $K_i$. Division by $p(\xi)$ now yields a linear Volterra equation of the second kind on $D$ with analytic coefficients and fixed initial point $z_*$. Iteration on a smaller convex disk containing $z_*,\xi_0$ converges normally, since the $l$-fold segment integral is bounded by $C^l|\xi-z_*|^l/l!$. Its unique solution agrees with the old germ near $z_*$. This continues $U$ across $\xi_0$, a contradiction.

Apply the lemma first to $Y_{137}$ over the convergent meromorphic germs. For $Y_{219}$, take the differential ring generated by those coefficients and $Y_{137}$. Every finite expression in this ring has Borel disk of radius at least $\rho_{137}>\rho_{219}$; a nonzero relation over its fraction field can be cleared in this ring. The first assertion ensures that a nonzero polynomial in the abstract derivatives of $Y_{137}$ remains nonzero after evaluation. Minimality then supplies the nonzero separant for $Y_{219}$, contrary to the lemma. The pair is differentially algebraically independent.

Finally an asserted relation for the native pair can be transported through the convergent substitution $t=L_3^{-1}(x^{3/2})$ and $\mathcal V_d(t)=x^{-3/2}Y_d(x)$. The change on differential indeterminates is invertible triangular at every fixed order over the convergent meromorphic Puiseux coefficient field. It gives a nonzero differential polynomial in the $Y_d$. Since its evaluated unknowns have integer powers of $x$, separate the coefficient field into its integer and half-integer Laurent parts. At least one nonzero differential polynomial with convergent meromorphic ordinary coefficients still vanishes. This contradicts the preceding independence.

This locates the effect of the common finite differential ring in R43: its two entire Jacobi inputs live in such a ring, while the genuine common coefficient multipliers and native composition of R58 send them to a differentially algebraically independent pair. This argument uses the strict ordering of the two original radii, and does not bound the global good denominators of an exterior minor.
