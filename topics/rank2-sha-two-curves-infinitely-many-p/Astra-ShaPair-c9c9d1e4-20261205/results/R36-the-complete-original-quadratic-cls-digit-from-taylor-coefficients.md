# R36. The complete original quadratic CLS digit from ordinary Taylor coefficients

**Proved intermediate result.** For both $d=137,219$, the whole first digit in [053b R14](../../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md) is a cyclic convolution of characteristic-zero Taylor coefficients on $y^2=x^3-x$. All the data for these coefficients are fixed up to a permutation of fixed old marks and explicit powers of $\bar\pi$. The two variable division groups, the Igusa period, the Teichmüller indexing and the moving division polynomials drop out of the formula. We obtain every nontrivial mode of the actual centered universal coordinate and of the actual marked linear coefficient, and the trivial mode of the marked quadratic coefficient. The first nontrivial mode of the universal coordinate is always a unit for large split study primes. The complete convolution can still vanish.

Use the invariant coordinate $z$ dual to $dx/(2y)$, the square lattice $\Lambda$, $\partial=d/dz$, $U(z)=\zeta_\Lambda(z)-\bar z/\mathcal A$, and the completed Kronecker kernel and normalized theta $\Theta(P,z)$ of [053b R11](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md). Here $\mathcal A=\mathrm{area}(\Lambda)/\pi_{\mathbf R}$. At a large ordinary $p=\pi\alpha$ with $\pi$ connected, $\alpha=\bar\pi$, put $n=(p-1)/4$ and $\chi=(p/d)$. Keep its actual $T=\iota(\zeta_p-1)$, formal isomorphism $z(\iota(X))=\Omega\log(1+X)$, and its étale frame $W_a=[a]W_1$ with $\langle \pi T,W_1\rangle=\zeta_p^{-1}$, where $\langle\, ,\,\rangle$ is the lattice pairing. Let $\omega$ be the Teichmüller character. Write $\tau_a=\omega(a)\tau_1$, $\tau_1^{p-1}=\alpha$, $\tau_1\equiv \Omega^{-1}\bmod\pi$, $a\ne0$. All reductions take place at this same embedding. Use $\delta=d(1+i)^3$, $V_a=[\delta^{-1}]W_a$ in the étale group and $X_a=\tau_a^4$. The $n$ distinct nodes are exactly the roots of $X^n=\alpha$ after reduction. Let $\mathrm{CT}_\alpha$ take the constant coefficient of the unique remainder of degree $<n$ modulo $X^n-\alpha$. Let $A=(p-1)^2/2$.

### Coefficients and the original test

Let $f_d=\partial\log R_d$ be the actual signed Robert derivative and write $\zeta_\Lambda(z)=1/z-\sum_{4\mid k,\ k\ge4} G_k z^{k-1}$. Define in the residue field
$$
 L(X)=-\sum_{j=1}^{n-1}(4j-1)!G_{4j}X^{n-j},\qquad
 H(X)=\frac{\chi}{4}\sum_{j=1}^{n-1}(\partial^{4j}f_d)(0)X^{n-j}.       \tag{1}
$$
For $q=1,2$ use the **complete** fixed rational functions $g_{q,d}$ of [053b R12 (1)](../../Astra-ShaPair-053b0974-20261205/results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md). Expand their elliptic principal parts as
$$
 g_{q,d}(V)=C_q+\sum_{D,\ 0\le h\le q}c_{q,D,h}\,\partial^h U(D+V),
                   \qquad D\in E[\delta].                                  \tag{2}
$$
Here $-D$ is the pole. Indeed R12 gives each $g_q$ as a sum of fixed rational $g_{0,P}$ and their invariant derivatives multiplied by rational functions and algebraic torsion constants. The old function $g_{0,P}$ is elliptic in $V$ because $\bar\delta P$ is a period. Their poles lie at $E[\delta]$ and have order $\le q+1$ by R11. The coefficients in (2) are fixed by the Laurent principal parts, since $\partial^h U(D+V)$ has pole term $(-1)^hh!(z_V+z_D)^{-h-1}$. For $h=0$ the sum of the pole coefficients is zero by the residue theorem. Therefore the antiholomorphic terms in the sum cancel up to a constant, and its lattice multipliers cancel. For $h\ge1$ the functions are meromorphic and elliptic. The difference in (2) is a constant. These principal coefficients are algebraic, determined using the invariant differential at an old torsion point. No value of $C_q$ is needed below.

For each $D$ put $D'=[\alpha]D$. This permutes fixed finite $E[\delta]$ according to $\alpha\bmod\delta$. With compatible complex lifts define
$$
 K_{h,D'}(z)=
 \begin{cases}
 e^{-\bar D' z/\mathcal A}\,\partial_P^h\Theta(P,z)|_{P=D'},&D'\ne O,\\
 h![P^h]\Theta(P,z),&D'=O .
 \end{cases}                                                               \tag{3}
$$
For $D'\ne O$ use one lift of $D'$ chosen once for each point. The phase and the derivative transform inversely under $D'\mapsto D'+\ell$, since the theta multiplier is $e^{\bar\ell z/\mathcal A}$, independent of $P$. For $D'=O$ the extraction is the finite part after differentiating the Laurent series. All these germs have at most a simple pole in $z$. At $D'\ne O$ its leading term for $h=0$ is $1/z$; $h\ge1$ differentiates a principal part independent of $P$. At the double origin $\Theta(P,z)-1/P-1/z$ is holomorphic in $(P,z)$, by the odd theta quotient. Algebraicity of (3)'s Laurent coefficients also follows from the rational expansions in the proof below, together with the algebraic coefficients of $\zeta_\Lambda(z)$.

For $q=1$ and $k=4,8,\ldots,p-5$, or for $q=2$ and $k=p-1$, put $m=k-q$ and
$$
 B_{q,k}=\bar\delta^{\,m}m!\,[z^{m}]
                  \sum_{D,h} c_{q,D,h}\alpha^{h+1} K_{h,[\alpha]D}(z).       \tag{4}
$$
All reductions in (1),(4) are integral at the designated prime; the proof gives this also at the upper endpoint $m=p-3$. Set
$$
 H_1(X)=-\alpha^{-1}\sum_{j=1}^{n-1}B_{1,4j}X^{n-j},
       \qquad H_2=-\alpha^{-1}B_{2,p-1}.
$$
The first possible digit of the left side in 053b R11 (8), in its stated normalization, equals
$$
 \boxed{\quad -A\,\mathrm{CT}_\alpha\big(L(X)^2 H(X)-2L(X)H_1(X)+H_2\big)
                     \pmod\pi .\quad}                                        \tag{5}
$$
Its nonvanishing proves finiteness of the original usual $p$-primary group by 053b R6/R11. Formula (5) determines the first of two digits; R34 continues to compute both.

### Fourier transfer with the actual torsion generators

We give the coefficient calculation, including the upper-end Fourier precision. Set $\xi=\zeta_p$, $\varpi=\xi-1$. For $1\le m\le p-3$ let $\mathcal G_m^-=\sum_{a\ne0}\omega(a)^m\xi^{-a}$. Binomial expansion through degree $p-1-m$ gives
$$
 \mathcal G_m^-\equiv
   -\frac{(-1)^{p-1-m}}{(p-1-m)!}\varpi^{p-1-m}
       \pmod{\varpi^{p-m}}.                                                   \tag{6}
$$
Indeed the sums of every lower power polynomial in $a$ vanish modulo $p$. Their possibly nonzero integral multiples of $p$ have $\varpi$-order $\ge p-1$, strictly larger than $p-1-m$. For an integral regular germ $S(z)$, or an integral germ with a simple pole in the formal multiplicative coordinate, one similarly has
$$
 \sum_{t=1}^{p-1}\omega(t)^{-m} S\big(\iota(\xi^t-1)\big)
   \equiv -\Omega^m [z^m]S(z)\,\varpi^m \pmod{\varpi^{m+1}},                 \tag{7}
$$
provided the coefficients through degree $m$ in the invariant coordinate are integral and $m+2\le p-1$. Here $S(z)$ denotes its invariant-coordinate expansion. To see (7), work with the formal parameter $u$ first. Substitution $X=(1+u)^t-1$ into the Laurent expansion gives to degree $m$ the terms $[z^j]S(z)(\Omega t\log(1+u))^j$ for $-1\le j\le m$. The inverse logarithm at $j=-1$ needs the logarithm only through degree $m+2\le p-1$. Except at $j=m$ the $t$-sums of $\omega(t)^{-m}t^j$ are in $p$ since $-1\not\equiv m\bmod p-1$. Even for $j=-1$ this leaves order $\ge p-2>m$. Integral Laurent tails evaluated at $\varpi$ have order $\ge m+1$. This calculation uses a finite formal jet before substitution; the torsion logarithm is never substituted into a characteristic-zero analytic Taylor series. Together (6), (7), $\varpi^{p-1}/p\equiv-1\bmod\varpi$, and Wilson's formula give
$$
 \frac{\mathcal G_m^-}{p}
      \sum_{t\ne0}\omega(t)^{-m} S\big(\iota(\xi^t-1)\big)
            \equiv m!\,\Omega^m[z^m]S(z)\pmod\varpi.                         \tag{8}
$$
We use this for quantities already unramified, so their reductions modulo $\varpi$ are their reductions modulo $\pi$.

For $t\ne0$, reverse R11's lattice transform, now on the étale line. At generic $P$ it gives
$$
  \sum_{a\bmod p}\xi^{at} U(P+W_a)=\alpha K_1(\alpha P,tT,1).
                                                                            \tag{9}
$$
The positive sign is essential. If $\alpha W_1$ is the period defining the reversed generator, $\langle\alpha W_1,T\rangle=\langle W_1,\pi T\rangle=\xi$; this fixes the sign and the same connected generator. Equation (9) follows by the index substitution of R11 (2), or by continuation from the absolutely convergent lattice sum. Differentiate $h$ times in $P$ and put $P=D$; at $O$ use the finite part. The right side has scalar $\alpha^{h+1}$. For $D\ne O$ write $\alpha D=D'+\ell$ for the chosen lift. With a fixed ordinary integer $N$ killing the old marks, the translation factor is $\langle-\ell,tT\rangle=\langle ND',[N^{-1}]tT\rangle$, since $[\pi]tT=0$. In R11 (3) this gives
$$
  \alpha^{h+1}\sum_{r=0}^h {h\choose r}
       U(tT)^{h-r} h_{r,D'}([N^{-1}]tT) .                                    \tag{10}
$$
The $h_{r,D'}$ are precisely the R11 rational coefficients using this $N$. At $D=O$ (9) instead gives the constant in the $h$th $P$ derivative of $e^{-P\overline{tT}/\mathcal A}\Theta(P,tT)$. The dummy $a=0$ term on the left, defined by its generic finite part, does not affect the nontrivial multiplicative Fourier coefficient below.

Here is a rational realization that justifies (7) for (10) and its finite part. For the given $p$ select an integer $b\equiv i\bmod\pi^M$ for arbitrarily large $M$, using $K_\pi=\mathbf Q_p$. Write
$$
 A_b(Z)=\frac{k_b(Z)}{-i-b},\qquad k_b(Z)=U([b]Z)-bU(Z).
$$
On all the actual $tT$, $A_b(tT)=U(tT)$ since $[b]tT=[i]tT$ and $U(iZ)=-iU(Z)$. The denominator $-i-b$ is a unit. These rational germs at the formal origin have an integral Laurent expansion with at most a simple pole, since $b$ is prime to $p$, $k_b=b^{-1}\partial\log\psi_b$ for the normalized division function, and its other prime-to-$p$ division poles specialize away from the origin. In invariant $z$, its coefficients in exponent $j=-1,3,7,\ldots$ are
$$
 [z^j]A_b(z)=\frac{b^j-b}{-i-b}[z^j]\zeta_\Lambda(z).
$$
For every fixed finite jet, at the given $p$, these tend $p$-adically to the coefficients of $\zeta_\Lambda(z)$ as $M\to\infty$ (also at $j=-1$). All other coefficients are zero. This controls even the finite list of coefficients which could have a denominator at the endpoint, since $b$ can approximate $i$ to arbitrary precision.

In (10) replace $U(tT)$ by $A_b$ and take the formal $[N]^{-1}$ branch at the origin for the rational coefficients. This gives a genuine integral Laurent germ in $X$ with pole order bounded by $h+1$, evaluating exactly the same expression. At $D=O$ write
$$
 B(P,z)=e^{-P\zeta_\Lambda(z)}\Theta(P,z).
$$
Its coefficients in $P$ are elliptic in $z$ with algebraic Laurent coefficients: the two multipliers cancel, and its coefficients are polynomials in $\wp,\wp'$ and their derivatives and the fixed sigma coefficients (expand $\log(\sigma(z+P)/\sigma(z))$). The constant term after $h$ differentiations is $h![P^h]\exp(PA_b(z))B(P,z)$. It gives the same exact evaluations and the same bounded-pole integral germs away from fixed bad primes. Replacing $A_b(z)$ formally by $\zeta_\Lambda(z)$ recovers $h![P^h]\Theta(P,z)$. For $D'\ne O$ the analogous replacement in (10) gives exactly (3), because its $h_{r,D'}$ are the phased $(\partial_P-\zeta_\Lambda(z))^r\Theta(P,z)$. Thus the finite jets in either the invariant or the multiplicative coordinate tend $p$-adically to the jet of $K_{h,D'}$, through any specified finite degree. This proves algebraicity of (3) in the fixed invariant coordinate as well.

For clarity about evaluation precision, fix $p,m$ before taking these finite jets. In the multiplicative coordinate the coefficients of powers below $-1$ tend to zero and those from $-1$ to $m$ tend to the required values; these limits are integral since the exact rational germs have integral coefficients. Choose $M$ so large that deleting the higher pole terms and replacing coefficients through degree $m$ changes every evaluation at $\xi^t-1$ by an element of $\varpi^{m+1}$, even after the bounded pole-order loss. All higher positive tails of each exact rational germ are integral. The limiting invariant coefficients through $m$ are integral too: the inverse coordinate change $X=\exp(z/\Omega)-1$ with at most a simple pole needs denominators only through $(m+2)!$, a unit. Formula (7) applies and (6) raises its error to order at least $p$ before the division by $p$. This is why $m=p-3$ is allowed. Nothing at order $\varpi^{p-1}$ in the product has been dropped.

Combining (8)–(10) with inverse additive Fourier and the partial fractions (2) yields for $1\le m\le p-3$
$$
 \sum_{a\ne0}\omega(a)^m g_{q,d}(W_a)
 \equiv \Omega^m m![z^m]\sum_{D,h}c_{q,D,h}\alpha^{h+1}K_{h,[\alpha]D}(z).
                                                                            \tag{11}
$$
The same single-column identity holds with $g=U$, $D=O$, $h=0$, and $K_{0,O}=\zeta_\Lambda$. Integrality of this last nontrivial sum follows from the Fourier estimate itself. In (11) the unknown $C_q$ contributes $C_q\sum_{a\ne0}\omega(a)^m=0$ exactly even at the quadratic mean, since there $m=p-3$ represents $-2$, a nontrivial character. For $V_a$ replace $W_a$ in (11) and multiply by $\omega(\bar\delta)^m$: the scalar index of $[\delta]$ on this line is $\bar\delta\bmod\pi$.

### Inversion on the actual nodes

Write $\mathcal L=(\kappa-Y_a/\tau_a)/\pi$ with $\kappa$ constant and $Y_a=\pi U(W_a)$ as in 053b R14. For $4\mid k$, $4\le k\le p-5$ its $k$th Mellin sum on the $n$ nodes is therefore $-(4\tau_1)^{-1}\sum_a\omega(a)^{k-1}U(W_a)$. Substituting (11) gives $\alpha\Omega^k(k-1)!G_k/4$. The first such sum is $\alpha\Omega^4/10$, since $G_4=g_2/60=1/15$. Fourier inversion with $n^{-1}\equiv-4$ proves that $L(X_a)$ in (1) is exactly $\mathcal L(a)-n^{-1}\sum_s\mathcal L(s)$.

For $J_0$ let $S(z)=\sum_b\gamma_b U(P_b+z)$. Its constant is zero, its even part is $-f_d/4$, and the signed residues sum to zero, so the invariant Taylor series is algebraic up to its fixed constant. R11 (2) gives $\chi\pi\,g_{0,d}(V_a)=\sum_t\xi^{-at}S(tT)$. Multiplicative Fourier summation, (6)–(8) and $p/\pi=\alpha$ give $\sum_s\omega(a)^k J_0(s)=-\chi\alpha\Omega^k(\partial^k f_d)(0)/16\bmod\pi$. Its mean is zero exactly by R11 (6). Fourier inversion proves $J_0(s)=H(X_a)$.

In general $J_q(s)=\frac14\sum_{\epsilon\in\mu_4}g_{q,d}([\epsilon]V_a)/\tau([\epsilon]W_a)^q$ with the exact dyadic sums. Its $k$th Mellin sum is $(4\tau_1^q)^{-1}\sum_{a\ne0}\omega(a)^{k-q}g_{q,d}(V_a)$. Use $k=p-1$ for the trivial node character. By (11) this equals $\Omega^k B_{q,k}/4$ modulo $\pi$. Since $\tau_a^{-k}=\alpha^{-1} X_a^{n-k/4}$, inversion gives $J_1(s)-\mathrm{mean}(J_1)=H_1(X_a)$ and $\mathrm{mean}(J_2)=H_2$. Mean $J_1$ drops on multiplication by $L$. The centered shift of $\mathcal L$ preserves the first-digit value: the linear error is a multiple of $\sum(\mathcal L J_0-J_1)=0\bmod\pi$ and the squared scalar multiplies $\sum J_0=0$ (053b R12 (3),(6) and R14). Finally, the sum over all nodes is $n\mathrm{CT}_\alpha$, giving (5) since $4n\equiv-1$.

### Collapse of the old pole transform to the original signed marks

One may compute (4) without a partial-fraction tabulation. For each actual mark $P=P_b$ set $P'=[\pi^{-1}]P$ on its old group $E[\bar\delta]$. Use $U_P=U(P)$, $x_P=\wp(P)$, and the three fixed germs
$
 u(z)=\zeta_\Lambda(P'+z)-\bar P'/\mathcal A,\quad
 x(z)=\wp(P'+z),\quad x'(z)=\wp'(P'+z).
$
The quasi-period of $\zeta_\Lambda$ makes $u$ independent of the lift of $P'$. Its constant and all derivatives are algebraic. Formula (4) becomes
$
 \begin{split}
 B_{1,k}&=\sum_P\gamma_P\,\partial^{k-1}
    \left[\tfrac12\alpha^2(u^2-x)-\alpha U_P u\right](0),\\
 B_{2,p-1}&=\sum_P\gamma_P\,\partial^{p-3}
    \left[\tfrac16\alpha^3(u^3-3ux-x')
        -\tfrac12\alpha^2 U_P(u^2-x)
        +\tfrac12\alpha(U_P^2+3x_P)u\right](0).
 \end{split}                                                              \tag{12}
$
Here the functions in each bracket use the $P'$ paired with that specific $P$.

At $V=-D$ use $\Delta=\delta(z_V+z_D)$ and
$\epsilon_D=\langle-\bar\delta P,D\rangle$. The principal part there for $g_{1,P}$ is $\epsilon_D(-\Delta^{-2}-U_P\Delta^{-1})$. For $g_{2,P}$ it is $\epsilon_D(\Delta^{-3}+U_P\Delta^{-2}+(U_P^2+3x_P)\Delta^{-1}/2)$. Indeed the local $g_0$ is $\epsilon_D(1/\Delta+U_P+(U_P^2-x_P)\Delta/2+\cdots)$, and the old slope is $-1/\Delta-x_P\Delta+O(\Delta^2)$; its $P$-derivative has zero constant. The $\epsilon_D$ factor is shared by all $g_{r,P}$ by the periodicity of the slope.

The finite sum of the old kernels in each principal coefficient may be evaluated exactly. In the continued lattice sum, Fourier orthogonality gives
$
 \sum_{D\in E[\delta]} \epsilon_D K_1(z,[\alpha]D+v,1)
 =\delta\,\langle\bar\delta P',v\rangle
                 K_1(z/\bar\delta+P',\,\delta v,1).
$
Indeed $D'=[\alpha]D$ permutes the kernel and $\epsilon_D=\langle-\bar\delta P',D'\rangle$. The surviving indices are $\gamma=\bar\delta(P'+\ell)$, $\ell\in\Lambda$, with scalar $N\delta/\bar\delta=\delta$. The equality first holds in the absolute domain before specializing to $s=1$. Take $h![v^h]$ of the holomorphic Laurent part at $v=0$, i.e. coefficient of $\bar v^0 v^h$. By the completed theta expression the left is $\sum_D\epsilon_D K_{h,[\alpha]D}(z)$. On the right the holomorphic part, in $s=\delta v$, is
$
 \delta^{h+1}h![s^h]e^{-\bar P's/\mathcal A}
                         \Theta(P'+z/\bar\delta,s).
$
The coefficients $h=0,1,2$ are respectively $u,(u^2-x)/2,(u^3-3ux-x')/3$, evaluated at $z/\bar\delta$, times $\delta^{h+1}$. This uses $\theta=\sigma$ in the square-lattice normalization, whose expansion at zero has no $s^3$ term. In (2), a double pole contributes the negative of its leading coefficient to $c_1$, and a triple pole contributes half its leading coefficient to $c_2$. Substitution cancels the $\delta$ powers and cancels $\bar\delta^m$ against the rescaling $z/\bar\delta$, giving (12). This also describes the residual polynomial (5) as a polynomial of degree at most two in $\alpha$ after fixing its action on the old marks: the three-factor constant term introduces only $\alpha,\alpha^2$, and the two-factor constant term introduces one further $\alpha$ into $H_1$. Its coefficients still use the prime-dependent truncations in (1),(5),(12).

As a normalization check, specialize the single-column identity to $g(V)=x(V)=-\partial U(V)$, $\delta=1$, $q=2$, $p=5$ on $y^2=x^3-x$. This tests the transform, without invoking CLS at $5$. Here $\alpha\bmod\pi=-2=3$ and $[P]\Theta(P,z)=(\zeta_\Lambda(z)^2-\wp(z))/2$ has $z^2$ coefficient $-1/6$. Equations (3),(4) predict $\mathrm{mean}(x(W)/\tau(W)^2)=-\alpha/3=4\bmod5$. Directly, the étale points satisfy $x([2]W)=-x(W)$, giving $x^2=1/2=3$ in the special fiber and $y^2=2x$. The étale $x$-division polynomial is $X^2-x(W)^2$, so 053b R11 (5) gives $Y=-\alpha^{-1}/y=3/y$. Thus $x/Y^2=x^2/2=4$ as predicted.

The input to (5) is the CLS digit already selected by 053b R6 (1),(3), R11 (8) and R14. Its new information is the full interpolation polynomial at the actual nodes, its fixed-coefficient convolution, and the complete endpoint contribution from (2),(4). It does not supply a horizontal valuation bound for the resulting scalar.
