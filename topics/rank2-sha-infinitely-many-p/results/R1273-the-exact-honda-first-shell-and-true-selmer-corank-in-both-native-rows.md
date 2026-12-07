# R1273. The exact first cyclic shell and true Selmer-corank vanishing of the two original Honda rows

**Proved.** Fix the two rational curves with CM by the maximal order of $\mathbf Q(\sqrt{-7})$ and twists $506,-506$. At each sufficiently large good inert $p$, the complete Honda periods give the common first-shell coordinate $\alpha$ and the simple divisibility $b_v(X)\in (X-\alpha)$ for every physical conjugate local unit $v$. For the actual global elliptic units, both normalized Taylor rows vanish at weight zero through degree $r-1$, where $r$ is the usual $p^\infty$-Selmer corank. For $a=p^t$, their valuations are at least $r(t+1)$. The short residual polynomials under the infinite-primary-group assumption are scalar multiples of $a^4$ and $a^5$ on the respective twists.

The common first-shell factor makes no assertion about exact multiplicity for an individual unit. The previous proof of universal double divisibility was retracted after correcting the numerator of the residue to $mA^n(AB'-A'B)$, as incorporated below. The leading scalars of the two short polynomials and the required infinitude of successful study primes remain open.

## I. The complete Honda periods and the first cyclic shell

Work at a sufficiently large good inert prime of either of the two elliptic curves over $\mathbf Q$ with CM by $\mathbf Z[(1+\sqrt{-7})/2]$ and twists $506,-506$ used in [the integral period bounds](../notes/2026-12-07-integral-divided-period-rows-on-the-two-native-classes-of-the-normal-mass.md). Write $F=K_p$, $\mathcal O=\mathcal O_F$, $\pi=-p$, $d=p+1$, $q=p^2$, and normalize $v(p)=1$. External unramified tensor coefficients may be extended linearly throughout. Use physical Coleman units over $F$ before this tensor extension.

### The crystal on the original deformation

Choose the height-two Honda deformation of formal $\mathbf Z_p$-modules of [Hopkins–Gross, §§21–25](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf#page=32) with their uniformizer $\pi=-p$, their residue cardinality $p$, and parameter $u$. At $u=0$ its formal $\mathcal O$-module is a Lubin–Tate group for $\pi$. The original formal CM elliptic group is another such group: absolute Frobenius squared on its special fiber is $[-p]$, and in a coordinate over $\mathcal O$ its reduction is $Y\mapsto Y^q$. Multiplication by $\pi$ on its tangent line is $\pi$. The derivative-one Lubin–Tate isomorphism identifies the two central formal groups after choosing invariant differentials. Fix the induced identification on the special fiber. The Lubin–Tate deformation theorem and Serre–Tate then identify the complete marked elliptic deformation disk with the Honda disk. Prime-to-$p$ level lifts uniquely, including every point of the old signed divisor after its fixed unramified extension. Pull the full original Coleman function back by this identification.

Use the Honda invariant differential $e=dg_0$, where $g_0$ is its logarithm. In particular $g_0(Y)=Y+(u/\pi)Y^p+O(Y^q)$, so the parameter defined by $p[Y^p]g_0$ in this frame is $-u$. If another tame eigenframe and normal parameter are used, the ratio of the two frames and the ratio of the parameters are integral units in $\mathcal O[[u^d]]$. This follows from their exact Teichmüller characters and their invertible constant or linear term, respectively. The scalar coefficients below use the stated Honda frame.

Let $A,B$ be the scalar coordinates of $e$ in the horizontal basis dual to the two normalized crystal vectors $c_0,c_1$ of Hopkins–Gross. Their (21.6), (21.13), (22.5), and Proposition 23.2 give $A=c_0(g_0)=\phi_0$, $B=c_1(g_0)=\phi_1$. In particular $c_1$ uses $\lim_{k\to\infty}\pi^{k+1}[Y^{p^{2k+1}}]g_0$ and $B'(0)=1$. Their determinant $AB'-A'B$ is an integral unit with constant one, by (21.16)–(21.18). We use this horizontal determinant as the polarization normalization. In an initially different symplectic normalization the projected $n$th raised value is scaled by the corresponding constant unit to its $n$th power.

The height-two formula (25.5)–(25.7) gives
$$
         A(u)=1+u^d/\pi+O(u^q),\qquad B(u)=u+O(u^q).              \tag{1}
$$
One can also see these terms by tiling an interval of even or odd length by singletons and adjacent pairs in the height-two logarithm recursion. A pair at places $i,i+1$ contributes no power of $u$, and a singleton at $i$ contributes $u^{p^i}$. In the even limit the singleton positions $i_1<\cdots<i_{2j}$ alternate in parity starting with even, and the coefficient per tiling after taking the limit is $\pi^{-j}$. In the odd limit there are $2j+1$ singleton positions with the same alternating rule and normalized coefficient $\pi^{-j}$. All finite lists satisfying this rule occur, with a unique tiling after pairs have been inserted in the gaps. The empty even list, the even list $(0,1)$, and the odd list $(0)$ give (1); the next possible odd singleton alone occurs at position $2$. This is also the explicit series description in §25 of the cited source.

For a scalar mass $m(u)$ of weight one, put $R_n(m)=[\tau^n]A(u(\tau))m(u(\tau))$, where $\tau=B/A$. This is its true covariant divided derivative $\mathrm{GM}^n m(0)/n!$ in these normalized horizontal coordinates, by (2) of the integral period note. For $0\le n<q$, (1) allows us to use $u=\tau(1+u^d/\pi)$ up to the required degree. Since $A(u)u^h=u^{h+1}/\tau$ in this truncated model, Lagrange inversion gives the exact formula
$$
 R_n(m)=\sum_{0\le i\le n/d}
 \pi^{-i}\left\{\binom ni-p\binom n{i-1}\right\}m_{n-id}.
                                                                    \tag{2}
$$
Here $\binom n{-1}=0$. Indeed the bracket equals $(h+1)\binom{n+1}i/(n+1)$ for $h=n-id$. Substitution by the true $u(\tau)$ differs from the truncated model beginning at degree $q$ and has no effect in this range. In particular the $u^p$ coefficient of $A'/A$ is exactly $d/\pi$. For $n=ad$ or $ad-1$ with $1\le a<p$, each bracket in (2) reduces respectively to $\binom ai$ or $\binom{a-1}i$ and is a unit. This determines the constants in both short native period rows. An estimate obtained by improving their displayed denominators needs information on the input mass.

### The first cyclic isogenies of the actual Coleman unit

Let $C$ range over the $d$ lines in the $p$-torsion of the central elliptic group. The isogeny $\lambda_C$ reduces, in the relative Frobenius framing of the target, to the single relative Frobenius of degree $p$. In the horizontal period coordinates each target has $\phi_0=0$. Indeed the period point of the central source is $[1:0]$, and the Frobenius matrix in (23.10) takes it to $[0:1]$. Proposition 23.11 applies to the actual deforming isogeny. Write $u_C$ for its target parameter. Its valuation is $1/d$ by the degree-$p$ Hodge-height calculation in [the cyclic-shell note](../notes/2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md), or by the first family of simple zeros in Hopkins–Gross (25.8) and the order-$p$ quasi-canonical lift.

For $t\in\mu_{p^2-1}$ the source isomorphism $[t]$ carries $C$ to $tC$ and induces an isomorphism between the two quotient **formal groups**. On their special fibers the latter has framing element $\bar t=t^p$, because relative Frobenius composed with $[t]$ is $[\bar t]$ composed with relative Frobenius. In Honda coordinates change of framing by the Teichmüller element $b$ gives the isomorphism $Y\mapsto bY$ from $u$ to $b^{1-p}u$. This follows directly from $g_{0,b^{1-p}u}(bY)=b\,g_{0,u}(Y)$ in the logarithm recursion; the alternating singleton exponents give the same identity in each degree. Uniqueness of the isomorphism lifting the prescribed framing gives this action also on the quotients. Set $\lambda_C^*e_C=c_C e_0$. Taking derivatives in the commuting square of isogenies now gives the exact equalities
$$
         u_{tC}=t^{p-1}u_C,\qquad t c_{tC}=\bar t c_C.              \tag{3}
$$
Thus $c_C/u_C$ has the same nonzero value on all lines. The $\mathcal O^\times$ action on the lines factors through the transitive quotient $\mu_{p^2-1}/\mu_{p-1}$. This calculation uses the formal isomorphism only to compare the deformation parameters and the invariant differentials.

For arbitrary physical $v$ write $m_v(u)e$ for the weight-one mass of its universal Coleman lift. The norm of this lift along $\lambda_C$ is the universal lift of $v^\varphi$ at the quotient, where $\varphi$ is the unramified $p$-power coefficient Frobenius. The proof in [the full local divided-derivative note](../notes/2026-12-07-a-divided-central-derivative-on-the-entire-local-unit-module-at-an-inert-prime.md) applies before specializing the cyclic subgroup. It uses uniqueness of norm-compatible lifts and relative Frobenius on the special fiber. For the geometric unit this norm transports the entire old divisor by $\lambda_C$. In particular (3) does not require $[t]$ to act globally on those old points. The norm identity and the excess multiplicity $p$ of the origin among the lines give
$$
 \sum_C c_Cm_{v^\varphi}(u_C)
     =p\,m_v(0)+(-p)m_v(0)=0.                                     \tag{4}
$$
The coefficient Frobenius on the physical ring has order two. Accordingly (4) is valid with any prescribed physical target unit, by replacing the input by its inverse Frobenius conjugate. The identity extends linearly to external coefficients.

Put $\alpha=u_C^d$. It is independent of $C$ by (3). Moreover $\alpha\in\mathbf Q_p$ and
$$
            \alpha=-\pi+O(\pi^{p^2-p+1}).                           \tag{5}
$$
For completeness, at $v(u)=1/d$ the terms of the even singleton-pair expansion of $\phi_0$ beyond $1+u^d/\pi$ have valuation at least $p^2-p$. For two singleton positions different from $(0,1)$ the smallest exponent is $1+p^3$; for $2j\ge4$ the exponent is at least $d(1+p^2+\cdots+p^{2j-2})$, and the denominator is $\pi^j$. These lower bounds tend to infinity. The coefficients of $\phi_0$ are rational over $\mathbf Q_p$ and occur only in degrees divisible by $d$. Substitute $u^d=\pi z$ in its series. It becomes an integral restricted series $1+z+\pi^{p^2-p}H(z)$, whose reduction has one simple zero. Hensel's lemma gives the claimed scalar and congruence.

For any of the target masses in (4), including the complete original one, form the integral series
$$
     b(X)=\sum_{a\ge1}m_{ad-1}X^{a-1}\ \in\mathcal O[[X]].
$$
Sum (3)–(4) over the $d$ different roots of unity. After division by the common nonzero factor $d(c_C/u_C)\alpha$, this says precisely $b(\alpha)=0$. In particular
$$
                     b(X)\ \in\ (X-\alpha)\mathcal O[[X]].          \tag{6}
$$
Indeed the coefficient of $X^j$ in the quotient is $\sum_{i>j} b_i\alpha^{i-j-1}$, an integral convergent sum, where $b_i=[X^i]b$. This proves, for example, the local congruences $m_p\equiv0\bmod p$ and $m_p/\pi\equiv m_{2d-1}\bmod p$ in the Honda frame. The second congruence uses (5). Combining it with (2), for $2\le a<p$ one obtains
$
       \pi^{a-2}R_{ad-1}(m)\equiv a\,m_p/\pi\pmod p .
$
Indeed the $i=a-1$ term has coefficient congruent to one times $m_p/\pi$, the $i=a-2$ term has coefficient congruent to $a-1$ times $m_{2d-1}$, and all the other terms are zero modulo $p$. For the first extra divided row to kill the native residual finite Kummer line one would still need a vanishing statement about this common residue on that line. A sphere of deeper cyclic isogenies includes a wild trace; (6) uses the first shell alone. Neither formula (2) nor (6) supplies the required infinite set of primes.

## II. True Selmer-corank vanishing of the two normalized rows

Work on either original twist by $506,-506$ of the rational minus-seven CM elliptic curve, at a sufficiently large good inert prime $p$. Write $d=p+1$, $\pi=-p$, $v(p)=1$. The weight-one mass of a physical local norm unit $v$ is $m_v(u)e$ in the [full Honda frame](../notes/2026-12-07-the-honda-period-rows-and-an-exact-first-shell-root-of-the-original-normal-mass.md). Form both sectors
$$
 b_+(z)=\sum_{j\ge0}m_{jd}z^j,\qquad
 b_-(z)=\sum_{j\ge0}m_{(j+1)d-1}z^j .
$$
The subscripts here name the exponents, and both operations make sense on every local unit. Apply the positive sector to the actual positive twist or the negative sector to the actual negative one. Let $r$ be the $\mathbf Z_p$-corank of the usual $p^\infty$-Selmer group, including the divisible part of the usual primary group. Our vanishing uses the *characteristic-zero* rank $r$, in contrast with the residual dimension $s$. We prove that the two normalized rows in (1) have vanishing asymptotic Taylor coefficients through degree $r-1$ on their respective actual source. This also gives the specific two monomials in (5).

### Exact extraction and bounded first differences on the complete local module

Set $X=u^d/\pi$, write $A=\mathcal A(X)$, $B=u\mathcal B(X)$, $K=A B'-A'B$ (primes on the horizontal periods are $u$-derivatives). Put $\beta=\alpha/\pi$, where $\alpha$ is the common first-shell $d$th power, and $L(X)=\mathcal A(X)/(1-X/\beta)$. We use the [corrected residue](../notes/2026-12-07-a-second-zero-of-the-negative-original-mass-at-the-first-cyclic-shell.md):
$$
          \mathcal R_n=\operatorname{Res}_0 m(u)A(u)^nK(u)B(u)^{-n-1}du .
$$
Indeed $\mathcal R_n=[\tau^n]A m$, $\tau=B/A$, and $d\tau=K\,du/A^2$. At integer $a\ge1$ set
$$
 T_+(a)=\frac{\pi^a\mathcal R_{ad}}{(-1/\beta)^a\binom{ad}{a}},\qquad
 T_-(a)=\frac{\pi^{a-1}\mathcal R_{ad-1}}{(-1/\beta)^{a-1}\binom{ad-1}{a-1}}.        \tag{1}
$$
These are linear functionals of the input before specializing to the global source. Define the analytic coefficients
$$
 H_+(X,a)=b_+(\pi X)K L^{ad}\mathcal B^{-ad-1},\qquad
 H_-(X,a)=b_-(\pi X)K L^{ad-1}\mathcal B^{-ad}.
$$
The exact extraction gives
$$
 T_\pm(a)=\sum_j(-\beta)^j P_j^\pm(a)[X^j]H_\pm(X,a),\qquad
 P_j^+(a)=\frac{a(a-1)\cdots(a-j+1)}{\prod_{i=1}^j(pa+i)},\quad
 P_j^-(a)=\frac{\prod_{i=1}^j(a-i)}{\prod_{i=1}^j(pa+i)}.          \tag{2}
$$
The upper limits are respectively $a,a-1$, including $P_0=1$. The binomial normalizations in (1) are essential.

We record explicit norm bounds. Take the Gauss norm at radius $R=p^{1/3}$ in $X$, extending affinoid scalars to realize the radius if desired. The singleton expansions in the Honda note give $\mathcal A=1+X+E_A$ and $\mathcal B=1+E_B$, with $\|E_A\|_R,\|E_B\|_R\le p^{-2}$ for large $p$. Indeed an even list of $2k$ singletons gives degree $j\ge1+p^2+\cdots+p^{2k-2}$ and coefficient $\pi^{j-k}$; the first $(0,1)$ is the removed $X$. Every other two-singleton term has degree at least $(1+p^3)/d$. For an odd list of $2k+1$ singletons with $k\ge1$ the degree is at least $p(1+p^2+\cdots+p^{2k-2})$, and the coefficient again has valuation $j-k$. A singleton past position zero first occurs at degree $p-1$ with valuation $p-1$. These bounds give the claimed inequalities termwise, also after $X\partial_X$. Since $\beta=-1+O(\pi^{p^2-p})$, the error $\mathcal A-(1-X/\beta)$ has norm $\le p^{-2}$ and vanishes at $\beta$. Division by $1-X/\beta$ by its convergent tail formula gives $\|L-1\|_R\le p^{-2}$. Finally
$$
 K=\mathcal A\mathcal B+dX(\mathcal A\mathcal B'-\mathcal A'\mathcal B)
            =1-pX+\text{terms of norm at most }p^{-2}R
$$
where the derivatives on the middle expression are $X$-derivatives. Thus $\|K-1\|_R\le R/p$. All powers depending on the variable $a$ are analytic with norm $\le1$ on $|a|\le1$, by $\exp(ad\log(L/\mathcal B))$.

The first-shell identity for every physical unit gives $b_-(\alpha)=0$, whence $b_-(0)\in p\mathcal O$. Therefore $\|H_-\|_R\le R/p$, while $\|H_+-m_v(0)\|_R\le R/p$; these estimates hold on the entire $a$-disk. At $a=0$ the negative limiting sum is $H_-(\beta,0)=0$; the positive limit is $H_+(0,0)=m_v(0)$. For $a=p^t$, $t\ge1$, and $1\le i<a$, $v(a-i)=v(pa+i)=v(i)$. Therefore for $1\le j<a$
$$
 \left|\frac{P_j^-(a)-(-1)^j}{a}\right|_p
       \le p^{\lfloor\log_p j\rfloor}.
$$
This follows by telescoping the unit factors $(1-a/i)/(1+pa/i)$, since their deviations from one divided by $a$ have absolute value at most $p^{v(i)}$. Likewise $|P_j^+(a)/a|_p\le p^{v(j)}$ for $1\le j\le a$ by separating $a/j$, with all numerator factors for $i<j$ units after normalization; the factor $1+pa/j$ is a unit also for $j=a$. In both cases all terms after dividing the first difference by $a$ have valuation at least one. Indeed the Gauss estimate gives $1+(j-1)/3-\lfloor\log_p j\rfloor\ge1$ for $j\ge1$ and large $p$. The negative difference of $H_-(X,a)$ and $H_-(X,0)$ divided by $a$ has the same bound (and zero constant term). The negative tail for $j\ge a$ divided by $a$ has valuation at least $1+(a-1)/3-t\ge1$. The positive constant term is exactly $m_v(0)$, independently of $a$. This proves, uniformly on the entire physical local norm module and by scalar extension on its external coefficient module,
$$
       T_-(p^t)/(p^{t+1})\text{ is integral},\qquad
       (T_+(p^t)-m_v(0))/(p^{t+1})\text{ is integral}.              \tag{3}
$$
The second difference is an estimate of linear forms in a fixed local basis; the difference is not asserted to be an eigenrow. For each fixed $t$ the normalized eigenrow itself is continuous, since finite Taylor coefficients of the universal Coleman lift are continuous.

### The actual global integral lattice

Use [R1262, pure two-variable augmentation and its second external-coefficient twist](R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). The physical raw Coleman unit is the same norm of the $5$-smoothed Kato unit. Full-character covariance of $\mathcal R_n$ on physical units is $\rho^{n+1}\bar\rho^{-n}$. The positive specialization divides this by the true original $\rho$, the negative one by $\bar\rho$. More precisely one uses the coefficient-conjugate global complex in the negative case: R1262 keeps each actual unit in the raw integral inverse limit fixed and applies conjugation only to the *external* coefficient ring and Tate basis. Its true twist is $\bar\rho^{-1}(1)$ and its usual finite Kummer spaces are the coefficient conjugates of the same original curve. After the physical derivative scalar and Tate twist cancel as in R1262, both specializations on the wild group are exactly
$$
                    \gamma\longmapsto(\rho/\bar\rho)(\gamma)^{ad}.
$$
The raw unsmoothed complete divisor is recovered in the full inverse limit, precisely as in R1262, §“Recovering the original marked function”: the shift of old labels by $(-p)^{-n}$ in the tower fixes their signed family since $\varepsilon(-p)=1$, and the change of new generator by $\mathfrak f^{-1}$ is a group action by a unit. On either odd tame component twice the smoothed norm has signed divisor $-25\operatorname{div}\Phi(P)-\operatorname{div}\Phi([5]P)$ and the constants are normalized at the origin. The mass of $\Phi([5]P)$ is exactly $5$ times that of $\Phi(P)$, as a weight-one mass on the universal elliptic deformation. Thus taking the base derivatives preserves this same scalar. On (1) the smoothing gives $\pm(25+5)/2$, up to the unit from the fixed generator and the invertible tame trace normalization; equivalently the ratio $\rho/\bar\rho$ is one on the rational unit $5$. These translations and basis units preserve each $I$-power and evaluate to units for all weights.

In either complete local module R1262 proves integrally that $\operatorname{loc}\mathbf z$ belongs to $I^{r-1}$ times the free local module, where $I$ is the wild augmentation ideal. At $a=p^t$ its image under the indicated specialization is in $p^{(r-1)(t+1)}$ in every local basis entry, as $\rho/\bar\rho\in1+p\mathcal O$ there and $p\nmid d$. The negative integral row in (3) thus gives $v(T_-(p^t)(\mathbf z))\ge r(t+1)$.

For the positive row choose a local Iwasawa basis $v_i$ and define the $\Lambda$-row $A$ by the constant coefficients $m_{v_i}(0)$. Its exact augmentation is the central weight-one Coleman mass, proportional to the Bloch–Kato dual exponential and killing the finite Kummer space, as proved in R1262. The paragraph after (5) in R1262, §“Pure two-variable augmentation at the actual infinite Selmer corank”, applies the augmented determinant to every integral local $\Lambda$-row whose exact augmentation kills $H^1_f(K_p,V)$ and gives $A(\operatorname{loc}\mathbf z)\in I^r$. Equivalently use that proposition for one such lift of the mass; another lift differs by an $I$-valued row, whose product with $I^{r-1}$ is in $I^r$. After specialization the scalar product of the entries of $\mathbf z$ with these constants is in $p^{r(t+1)}$. The error uses (3) on each $v_i$ times the entries in $p^{(r-1)(t+1)}$. We have proved for the respective true sources
$$
                         v_p(T_\pm(p^t))\ge r(t+1).                   \tag{4}
$$

### Taylor coefficients on this sequence and the two short polynomials

We specify the Taylor statement on the sequence $a=p^t$ and do not assume that all local functionals are analytic on a disk containing the accumulating apparent poles $a=-m$. For either sign the coefficient of $a^k$ at zero in the $j$th expression in (2) is bounded by $p^{k\lfloor\log_p j\rfloor}$ times the Gauss bound for $[X^j]H_\pm$ (use $j=1$ for this estimate if $j=0$). This follows from the product of the factors $1-a/i$ and $(1+pa/i)^{-1}$ and, for the positive row, the additional factor $a/j$. The polynomial loss in $j$ leaves a convergent sum for every fixed $k$. These coefficients are the true asymptotic coefficients of (2) on $a=p^t$. To verify this, retain $j<p^{t/2}$, where every factor has a converging power expansion. After truncating at any fixed $k$, the remainder in that sum is bounded by a constant times $|a|^{k+1}\sup_j j^{k+1}R^{-j}$. For $j\ge p^{t/2}$ the previous unit/truncation bounds on the actual ratios and the polynomial bounds on the first $k$ coefficients give an exponentially small error even after division by $|a|^k$. Thus (4) forces every coefficient of degree below $r$ to be zero, by successive passage to the limit along $a=p^t$.

Fix $h$ and write $\mu_j=\pi^{j-h}m_{jd,+}$ in the positive case, $\mu_j=\pi^{j-h}m_{(j+1)d-1,-}$ in the negative. Assume these are integral for $0\le j\le h$. For the rescaled input divided by $\pi^h$ the Gauss bound for $b_\pm(\pi X)/\pi^h$ is now $R^h$: each $j\le h$ is integral by hypothesis and terms $j>h$ have valuation at least $j-h$. For every fixed $k\le h$ and all sufficiently large $p$, the contribution from $j>h$ to the $a^k$ coefficient vanishes modulo $p$. Indeed $(j-h)/3-k\lfloor\log_p j\rfloor>0$ for all $j>h$, since $h$ is fixed. For $j\le h$, $L,\mathcal B,K$ reduce to one, their positive $a$-degree terms vanish modulo $p$, and the denominators $pa+i$ give $i$ modulo $p$. As $\beta\equiv-1$, the reduced coefficients are precisely those of $\sum_{j=0}^h\binom aj\bar\mu_j$ or $\sum_{j=0}^h\binom{a-1}j\bar\mu_j$. In particular if $h\le r$, in the residue coefficient field
$$
 \sum_{j=0}^h\binom aj\bar\mu_j=\frac{\bar\mu_h}{h!}a^h
 \quad\hbox{or}\quad
 \sum_{j=0}^h\binom{a-1}j\bar\mu_j=\frac{\bar\mu_h}{h!}a^h .        \tag{5}
$$
If $h<r$ the leading coefficient vanishes as well. The comparison of Taylor coefficients here is stronger than merely comparing polynomial values at positive integer weights.

If the usual primary group is infinite, the Selmer-corank parity theorem used in [R1252](R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md), applied to these two twists with root numbers $+1,-1$, makes $r$ even on the positive curve and odd on the negative one. Their proven rational ranks are at least two and three, and infinite usual primary Sha increases $r$ by at least one. Hence $r\ge4,5$ respectively. The even $p$-rank of the finite quotient of primary Sha accounts only for the separate residual parity comparison. The integral hypotheses on $\mu_j$ follow at $h=4,5$ from the proved integral divided local period bounds with $s\ge r$. In (5), putting $a=1$ consequently gives the actual necessary congruences
$$
 \pi^{-3}m_{d,+}\equiv m_{4d,+}/4!,\qquad
 \pi^{-5}m_{p,-}\equiv m_{6d-1,-}/5!\pmod p .
$$
All coefficients are before any replacement of the complete source, in its Honda Hodge frame. These retain the leading scalar of each original short polynomial. No nonzero value of those moving scalars modulo the study prime has yet been proved on infinitely many primes.
