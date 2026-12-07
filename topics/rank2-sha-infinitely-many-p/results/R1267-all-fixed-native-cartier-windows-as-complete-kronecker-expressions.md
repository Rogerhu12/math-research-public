# R1267: Every fixed native Cartier window as a complete Kronecker expression

**Status.** Both original strict coefficient windows have the complete expressions proved below. Every old mark, polynomial end, branch term, Frobenius permutation and potentially nonintegral normalizing coefficient is included. The expressions return explicit linear combinations of the genuine native Gauss–Manin rows from [R1266](R1266-integral-gauss-manin-rows-native-normal-jets-and-the-complete-second-square-compensation.md). They do not isolate a fixed higher-motive value as an independent obstruction to an infinite usual primary group.

The root reviewer read the full proof at \(\texttt{d1bee39c7702eab181f5e79d5e215a08fdf4397e}\) and the entire added strict-frame descent and complementary-window section at \(\texttt{1ba16dee1f3b0aeb8a5349c89601496902817a27}\). The complete second reader was also derived directly at the root from its residue before Cartier. The signs and factorials in the heat formula were checked against Bannai–Kobayashi Theorem 1.17 and Tsuji §1. Inert integrality is proved here from fixed rational functions and the true integral rows; no ordinary-only boundedness theorem for the full two-variable theta expansion is applied.

## Exact statements

Retain the notation of the proof below: \(q=p^2\), \(D=\partial_a\mathscr H\), \(Z\) is the actual complementary primitive and
\[
 \mathcal K(z,v)=\sum_Tm_T\Theta_{-T}(z,v),\qquad
 Q_j=j![v^j]e^{Z(z)v}\mathcal K(z,-2v).
\]
The entire sum includes both sheets over every old \(t\)-mark. Each \(Q_j\) is a fixed algebraic elliptic function, and for fixed \(j\)
\[
 (\Delta D)^j w^{1-j}W_j=Q_j^\sigma\bmod p.
\]
This equality is global. Its proof compares the complete generic-point Cartier identity with the single-pole Faber function at one fixed sufficiently large finite set of tame points. A pole bound independent of \(p\), for that fixed \(j\), pays all constants.

In any fixed range of length \(Lp\), the actual primitive satisfies
\[
 \Delta D\,g_0(t(z))=-Z^\natural(z)+d_1z^p\bmod p,\qquad
 Z^\natural=Z-b_pz^p,\quad b_p=[z^p]Z,\quad v_p(b_p)\ge-1.
\]
There are no additional independent \(z^{3p},z^{5p},\ldots\) terms in this range. This uses the genuine \(\sqrt{-7}\) endomorphism and its strict exponent restrictions. Write \(\widehat b_p=b_p+\widetilde d_1\), with the integral lift convention specified in the proof.

The two actual coefficients then satisfy
\[
 \begin{aligned}
 (\Delta D)^k h_{k+1}
 &=k![z^{(k+1)p-1}v^k]\,
       e^{\widehat b_pz^pv}\mathcal K^\sigma(z,-2v)\bmod p,\\
 (\Delta D)^l h'_l
 &=l![z^{lp}v^l]\,
       e^{\widehat b_pz^pv}\mathcal K^\sigma(z,-2v)\bmod p,
 \end{aligned}
\]
where
\[
 h_{k+1}=[Y^{(k+1)(q-1)}]g(\ell(Y)),\qquad
 h'_l=[Y^{p-1+l(q-1)}]g(\ell(Y)).
\]
The right sides are reduced only after their original integral combinations are formed.

For \(n=m+b\), \(m\ge2\), the exact characteristic-zero comparison is
\[
 [z^nv^b]\mathcal K^\sigma(z,v)
   =\frac{m!}{n!\,b!}\,\mathrm{GM}^{b}f_m^\sigma .
\]
In the first reader the relevant factorial ratio is a unit; in the second it has valuation exactly \(-1\), except for the term equal to the exact zero mass. Thus the first reader is a full combination of \(\mathrm{GM}^{l-1}f_{l(p-1)}\), and the second of \(\mathrm{GM}^{b}f_{b(p-1)}\). The corresponding term bounds are \(s-k\) and \(s-l\). This explains exactly how the original Selmer inequalities reappear in the two windows, including the division by \(2p\) previously computed separately.

The unfinished task is to prove that a controlled leading combination of these **original** rows is nonzero at sufficient precision for infinitely many study primes, or to prove the all-prime \(f_{p-1}\) test of [R1264](R1264-one-original-coefficient-at-all-large-primes-and-two-fixed-precision-series.md). A nonzero fixed Kronecker value from a different CM character is not such a proof.

## Complete proof: All fixed Cartier powers on the original minus-seven marks

Work with either full marked source of the [quadratic CM pair](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Write $P(t)=1+at^2+bt^4$, $w^2=P(t)$, $h=1/w$, $B=(0,-1)$, $z=I(t)=\int dt/w$, $\Delta=a^2-4b$, $D=\partial_a\mathscr H$, and let $\partial=d/dz$. Use the model in [the complete section calculation](../notes/2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md). On its CM fiber $\Delta,D$ are units at sufficiently large inert $p$; $q=p^2$. Let $\phi$ be the original unit in $t$, $J=\partial_t\log\phi$, $g=wJ$. On the elliptic curve let $m_T$ be its signed divisor multiplicities, including both points $T,B-T$ above every old $t$-mark. The section has no old poles at the four ramification points or the origin. In particular $\sum m_T=0$. The Frobenius on all reduced coefficients and old marks is denoted by $\sigma$. If a characteristic-zero lift of this permutation is used, it acts on the algebraic marked objects. The Frobenius-fixed base model and its rational differential are kept throughout.

### A fixed rational function for every Cartier power

Use the Weierstrass uniformization belonging to $dz$, with $x=\wp(z),\,y=\wp'(z)/2$, $A=\operatorname{area}(\Lambda)/\pi$, and $\zeta_c(z)=\zeta(z)-A_C z$. Thus $a_T=\zeta_c(T)-\overline T/A$ on tame torsion. Write $\Theta_T(z,v)$ for the reduced translated theta $\Theta_{T,0}$ of [Bannai–Kobayashi, Theorem 1.17](https://arxiv.org/pdf/math/0610163). Put
$$
 Z(z)=\zeta(2z-B)+\zeta(B)-2A_C z,\qquad
 \mathcal K(z,v)=\sum_T m_T\Theta_{-T}(z,v),\qquad
 Q_j(z)=j![v^j]e^{Z(z)v}\mathcal K(z,-2v).                          \tag{1}
$$
The $1/v$ terms cancel. We have $Q_0=g$: the finite part of the completed translates has the prescribed logarithmic principal parts, and the elliptic difference is constant. Its constant is zero since the divisor is principal and the completed logarithmic derivative of the product has zero period correction. Explicitly $\sum m_T T$ is a lattice vector; the logarithmic derivative of its reduced theta product contains exactly the character correction coming from that vector. Equivalently the difference has integral imaginary periods on both lattice generators, which forces it to be zero.

For each fixed $j$, $Q_j$ is elliptic. Under $z\mapsto z+\lambda$ the change $2\bar\lambda/A$ of $Z$ cancels the multiplier from the theta kernel. Its only old poles are simple, with residues $a_{2T-B}^j$: indeed $Z(T)-2\bar T/A=a_{2T-B}$. At the four branch points it has poles of order at most $j-1$ for $j\ge1$, because $Z$ has simple poles there and $Q_0=wJ$ vanishes there. Under the deck transformation $z\mapsto B-z$ the function has parity $(-1)^{j-1}$ by $Z(z)+Z(B-z)=2\bar B/A$, theta oddness, and $m_{B-T}=m_T$. These are algebraic meromorphic functions over a fixed number field. For instance their expansions at zero are algebraic by the translated Taylor formula and the expression for $Z$; expressing them in the algebraic space with the displayed poles then gives algebraic coefficients. All fixed-degree rational identities in this note omit the finite primes of bad coefficients or collision.

Use the strict CM parameter $Y$ and the primitive $T_0$ with $Y=T_0/w^p+g_0(t^p)$. Write $W_j=C_{p-1}(J T_0^j)$ as in the sectional calculation, where coefficient Cartier does not conjugate its coefficients. Then
$$
 \boxed{\,(\Delta D)^j\,w^{1-j}W_j(t)=Q_j^\sigma(z)\pmod p\,}        \tag{2}
$$
for each fixed $j$ and all sufficiently large good inert primes. Equality is on the complete curve, with the polynomial part of $W_j$ included.

Here is a proof with the constant terms retained. The single-pole Faber function $S$ with principal part $Y^{-p}$ and odd parity is $\partial^{p-2}x$. Thus $\partial S=k$ is constant. Cartier on $x\,dz$ gives $-k=[t^{p-1}]xh=[t^{p+1}]h/2$ on this rational model, using $x=(1+w)/(2t^2)+a/12$ and $\mathscr H=0$. For $n=(p-1)/2$, $c^2=b$, write $[t^{2n}]h=c^nP_n(-a/(2c))$ in terms of the Legendre polynomials. Their derivative and adjacent-degree recurrences at $P_n=0$ give $[t^{p+1}]h=-\Delta D/(2(n+1))=-\Delta D$. Consequently $2k=\Delta D$.

The addition formula for $S$ is the $p$th power of the slope formula for $\zeta_c$. At $O,-Q$ the two functions in $P$ given by $S(P+Q)-S(P)-S(Q)$ and $((y(P)-y(Q))/(x(P)-x(Q)))^p$ have equal principal parts, and comparison of constants at $O$ gives equality. The resulting additive difference $S(T)-a_T^p$ on prime-to-$p$ torsion is zero, since the additive group in characteristic $p$ has no prime-to-$p$ torsion. This proves $S(T)=a_T^p$ wherever the fixed tame values are reduced. Also $S_m=\Delta D T_0/w^p=S(2P-B)$. Indeed both sides have derivative $2k\,dz$ and their difference is a $p$th power, whose root has poles of order at most one at each of the four branch points and otherwise is regular. The [marked primitive](../notes/2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives the value $a_{2T-B}^p$ on both sides at more than four distinct fixed old points. Reduction preserves those distinctions outside finitely many primes, proving the global equality. See also [the fixed single-pole comparison](../notes/2026-12-07-the-higher-cm-selmer-line-and-the-complete-gauss-manin-reduction-of-both-windows.md).

For $0\le j$ fixed let $\mathcal B_j(s,x,y)$ be the coefficient of $v^j$ in the algebraic Weierstrass expansion
$$
 \frac{\sigma_{\rm W}(Z_0+v)}
      {\sigma_{\rm W}(Z_0)\sigma_{\rm W}(v)}
       \exp((s-\zeta(Z_0))v),\qquad x=\wp(Z_0),\quad y=\wp'(Z_0)/2 .
$$
Here $\sigma_{\rm W}$ is the Weierstrass sigma function. The finite expression is polynomial in $s,x,y$ and the fixed invariants, by logarithmic differentiation. On tame marks $\mathcal B_j(a_T,x(T),y(T))=[v^j]\Theta_T(0,v)$. Evaluate the polynomial at $(S,x^p,y^p)$ near $O$. Through the bounded orders of the auxiliary variable $Z_0$, one may take $Z_0=Y^p$ in the polar expansion: the complex formal logarithm equals the strict parameter through degree $q-1$, and only finitely many $Z_0$ terms affect the principal part for fixed $j$. The unshifted sigma quotient is $Z_0^{-1}+\zeta(v)+O(Z_0)$, while $S-\zeta(Z_0)=kY+O(Y^p)$. Hence the only negative term of $\mathcal B_j(S,x^p,y^p)$ is $k^jY^{j-p}/j!$. It follows that
$$
 F_{p-j}=j!k^{-j}\,\mathcal B_j(S,x^p,y^p)+\mathrm{constant}.       \tag{3}
$$
All possible constants disappear in the following divisor sum. For $P$ away from the old marks, residue against $g(P+\theta)d\theta$ on the elliptic curve gives
$$
 (\Delta D)^j[\theta^{p-1-j}]g(P+\theta)
   =-2^j j!\sum_T m_T\big([v^j]\Theta_{T-P}(0,v)\big)^p.            \tag{4}
$$
Use a tame $P$ for this evaluation. The minus sign is the sum of the residues away from the origin, with a minus sign by the residue theorem.

Set $A_j=(\Delta D)^j w^{1-j}W_j$. The generic-point Cartier formula [(4) of the characteristic-zero square note](../notes/2026-12-07-the-complementary-inert-coefficient-and-its-complete-characteristic-zero-normal-square.md) gives exactly
$$
 \sum_{i=0}^j {j\choose i}(-S_m(P))^{j-i}A_i(P^p)
          =(\Delta D)^j[\theta^{p-1-j}]g(P+\theta).                  \tag{5}
$$
Here $P^p$ denotes its geometric Frobenius image on the rational model. Compare (5) with
$$
 \sum_{i=0}^j{j\choose i}(-a_{2P-B})^{j-i}Q_i(P)
 =j![v^j]\sum_T m_T\Theta_{P-T}(0,-2v)
 =-2^j j!\sum_T m_T[v^j]\Theta_{T-P}(0,v).
$$
The first equality follows by inserting the actual translates, since $Z(P)-a_{2P-B}=2\bar P/A$. The second follows by simultaneous oddness. Taking $p$th powers, (4) and induction on $j$ prove $A_j(P^p)=Q_j(P)^p$. To globalize, choose a fixed finite set of distinct good tame test points larger than both pole-degree bounds combined. Such a bound is independent of $p$ for fixed $j$: $W_j$ has simple poles at old $t$-marks and polynomial part of degree at most $2j-2$, by $\deg T_0\le 2p-1$, $J=O(t^{-2})$ and coefficient Cartier. Multiplication by $w^{1-j}$ adds only bounded branch orders. The bounds for $Q_j$ were given after (1). Remove the finite primes of bad reduction for this one test set. This proves (2).

### The one exceptional coefficient in each fixed window

Fix $L$. All subsequent truncated identities of integral series hold through degree $Lp$ for sufficiently large $p$. The coefficient $b_p=[z^p]Z$ has valuation at least $-1$. All the coefficients of $Z^\natural=Z-b_pz^p$ in the stated window are integral. Indeed $Z'=-2x(2z-B)-2A_C$ is integral in the strict coordinate in this range. Cartier sends $Z'dz$ to $\Delta D\,dz$, by $C(x\,dz)=-k\,dz$, the prime-to-$p$ translation and multiplication by two, and $C(dz)=0$. Thus $[z^{ip-1}]Z'=0\bmod p$ for $2\le i\le L$, since the strict parameter and the invariant logarithm agree through all the required degrees. This pays every further potentially nonunit division in taking $Z$. The same reasoning for $\zeta_c'=-x-A_C$ applies after removing its pole.

In fact there is a single $d_1$ in the residue field such that
$$
       \Delta D\,g_0(t(z))=-Z^\natural(z)+d_1z^p\pmod p              \tag{6}
$$
in this entire window. For a proof put $H(Y)=(S-kY)^{1/p}$ in the completed Laurent field. The $p$th root exists because $\partial=d/dY$ on the central special fiber and $\partial S=k$. Here the strict coordinate itself descends to $\mathbf Z_p$. Indeed the original model, its parameter $t$, and its $[-p]$ series are defined there; at a good inert prime the square of absolute Frobenius on the special elliptic curve is $[-p]$, so that series reduces to $t^q$. It and $Y^q-pY$ are Lubin–Tate series for the same uniformizer $-p$ over the unramified quadratic ring. Their integral Lubin–Tate isomorphism of prescribed tangent one is unique. The unramified involution fixes both series and this tangent and hence fixes the isomorphism coefficientwise. Thus $Y(t)$ and its inverse have coefficients in $\mathbf Z_p$, and reducing or taking a $p$th root in this base coordinate retains the indicated prime-field coefficients. The elliptic function $D_0(z)=Z(z)-2\zeta_c(z)=\zeta(2z-B)+\zeta(B)-2\zeta(z)$ is a sum of two addition slopes. Hence
$$
 S_m(P)=2S(P)+D_0(P)^p,\qquad
 \Delta D\,g_0(t(P))=-2H(Y)-D_0(P).
$$
The second equality follows from the defining equation for $Y$ by taking a Frobenius root; the coefficients are in the prime field. The identity differentiating $g_0$, obtained by coefficient Cartier on the strict-coordinate equation in the [first section calculation](../notes/2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md), is valid throughout each fixed $Lp$ window:
$$
 \frac{d g_0}{dt}=(\kappa h-h_a)/D+Y^{p-1}h,\qquad
 \Delta(\kappa I-I_a)=-Z(I).
$$
For uniformity in the window, the exact functional equation of the LT logarithm gives $Y'\equiv h(1+pY^{q-1})\bmod p^2$ through degree $Lp^2$: in the next iterate the argument $Y^q-pY$ contributes a second correction starting at least at degree $q(q-1)$ after reduction and the first factor already contributes one $p$. Apply $C_{p-1}/p$ to obtain the displayed derivative as in the cited sectional calculation. After $z=I(t)$, $I_a'(t)=h_a$ and $Y=z$ in this range. Consequently $d(\Delta D g_0+Z^\natural)/dz=0\bmod p$; the $z^{p-1}$ term cancels because $p b_p=\Delta D\bmod p$. Parity removes the constant term. This leaves the coefficients at multiples of $p$.

Let $\delta^2=-7$ and $H_\delta=\zeta_c(\delta z)-\bar\delta\,\zeta_c(z)$, a fixed rational elliptic function as in the sectional calculation. The difference $S([\delta]P)-\delta S(P)-H_\delta(P)^p$ has zero derivative and is a $p$th power of a rational function with bounded polar degree (at most $2\deg[\delta]+2$ suffices). At any fixed prime-to-$p$ torsion point away from those poles it vanishes, by $S(T)=a_T^p$ and the characteristic-zero meaning of $H_\delta$. A single fixed set containing more points than that bound proves the equality outside finitely many primes. Taking $p$th roots gives
$$
 H([\delta]Y)=\bar\delta H(Y)+H_\delta(P)
                       + k^{1/p}(\delta Y-[\delta]Y)^{1/p}.
$$
Since the endomorphism commutes with the linear tame group, every exponent of $[\delta]Y$ is one modulo $q-1$. Its derivative is $\delta$ in the strict coordinate modulo $p$, so every nonlinear exponent is also divisible by $p$. The first possible such exponent is $q$ and the next is $(p+1)q-p$. After the $p$th root only a multiple of $Y^p$ can enter our window. Also $H([\delta]Y)=H(\delta Y)+O(Y^{q-2})$, including the pole term. At $n=ip$, $2\le i\le L$, comparison with the characteristic-zero identity for $H_\delta$ now gives
$$
 (\delta^n-\bar\delta)[Y^n]H =
 (\delta^n-\bar\delta)[z^n]\zeta_c\pmod p .
$$
The right coefficient of $\zeta_c$ is integral as shown above. The factor reduces to $\bar\delta^i-\bar\delta$, nonzero outside finitely many primes for these fixed $i$, since $\bar\delta$ is not a root of unity. The exact central logarithm has no correction below degree $q$, so this comparison uses the same parameter in the truncated integral Laurent series. Thus $\Delta Dg_0+Z^\natural$ has no further $z^{ip}$ terms. This proves (6). The true remaining scalar can be specified as $d_1=[z^p](\Delta Dg_0+Z^\natural)$; any integral lift $\widetilde d_1$ can be used below.

### The complete first-window coefficient and its covariant rows

For fixed $k\ge0$ put $h_{k+1}=[Y^{(k+1)(q-1)}]g(\ell(Y))$ in the original strict coordinate. Here $\ell$ is the LT logarithm. In characteristic $p$, $\ell'=1$. The residue formula and one application of coefficient Cartier give
$$
 h_{k+1}
 =\operatorname{Res}_{t=0}\frac{J(t)Y(t)^k}{Y(t)^{(k+1)q}}dt
 =[z^{(k+1)p-1}]\sum_{j=0}^k{k\choose j}
         h^{j-1}g_0^{k-j}W_j\bigm|_{t=t(z)}.                        \tag{7}
$$
For the second equality use $Y(t)^q=Y(t^q)$, insert $Y(t)=T_0h(t^p)+g_0(t^p)$, and change variables by $z=I(t)$ after the first Cartier. In the remaining denominator the strict parameter $Y(t)$ can be replaced by $I(t)$, because it occurs to power $(k+1)p$ and the coefficient is below $q-1$. This retains the coordinate corrections from the original source.

Let $\widehat b_p=b_p+\widetilde d_1$. Combining (2), (6) and (7) yields
$$
 \boxed{\;
  (\Delta D)^k h_{k+1}
   =k!\,[z^{(k+1)p-1}v^k]\,
             e^{\widehat b_p z^p v}\mathcal K^\sigma(z,-2v)
                \pmod p .\;}                                      \tag{8}
$$
First use the integral series $\widehat b_p z^p-Z$ and a characteristic-zero lift of each $Q_j^\sigma$, then use the exact multiplication identity (1) in characteristic zero, and finally reduce. This order pays the pole in $b_p$. The $Q_j^\sigma$ are integral on the indicated truncated disk for almost all these primes: they are fixed rational functions regular at the origin with finitely many denominators, and inverse uniformization is integral through the required degree below $q-1$. No ordinary theta boundedness is used on a supersingular curve. The right side of (8) is integral in this sense for the actual source. Changing the lift of $d_1$ by a multiple of $p$ does not change the result since the unexpanded shift is integral. If the lower $h_i$ are already zero, changing the first shift only yields their binomial combination. One can retain the specific $d_1$ of (6) without a lower vanishing assumption.

There is an exact heat calculation of the characteristic-zero coefficients in (8). In the period and polarization normalization of [Tsuji, Section 1, equations (1.1) and (1.5), with Proposition 1.7](https://swc-math.github.io/notes/files/DLSTsuji1.pdf), let $\mathrm{GM}$ denote CM covariant raising. If $n=m+b$, $m\ge2$, then
$$
 [z^n v^b]\mathcal K^\sigma(z,v)
      =\frac{m!}{n!\,b!}\,\mathrm{GM}^{b} f_m^\sigma.               \tag{9}
$$
Indeed Theorem 1.17 of Bannai–Kobayashi gives the left hand side as
$(-1)^{n+b}\sum_T m_T e^*_{b,n+1}(-\sigma T,0)/(b! A^b)$.
For $m\ge2$ the corresponding partial lattice sums are absolutely convergent. The period-pair expression for covariant differentiation in Tsuji Section 1 takes the sum of $(z_T+\lambda)^{-m-1}$, with $z_T$ kept at its fixed rational period coordinates, to $(n!/m!)A^{-b}$ times the sum of $\overline{(z_T+\lambda)}^b/(z_T+\lambda)^{n+1}$. The initial sign of $f_m^\sigma$ is $(-1)^m$, and $n+b=m+2b$, so the signs agree. The argument is linear in the full divisor. The analytic and horizontal $p$-adic covariant evaluations at CM agree by the CM eigenspace comparison in Tsuji, Proposition 1.7. Thus the equality concerns the original algebraic modular forms at their marked tame level.

In the term with $\widehat b_p^{\,a}$ in (8) take
$$
 l=k+1-a,\qquad b=l-1,\qquad n=lp-1,\qquad m=l(p-1).
$$
The scalar $m!/(n!b!)$ is a $p$-adic unit for fixed $k$ and large $p$, as the $b$ consecutive factors ending at $lp-1$ are all units. The additional exact factors are $k!(-2)^b/a!$. The [two native covariant rows](../notes/2026-12-07-separating-the-native-normal-jets-by-integral-p-typical-coordinates.md) give $v_p(\mathrm{GM}^{l-1} f_m^\sigma)\ge s-l+1$. Since $v_p(\widehat b_p)\ge-1$, each fully identified term has valuation at least $s-k$. In particular the first-window $h_4$ on the positive curve when $s\ge4$, and $h_5$ on the negative curve when $s\ge5$, reproduce bounds from the genuine covariant elliptic-unit rows. Formula (2) accounts for every marked polynomial end even before those Selmer bounds are invoked. An individual fixed critical value in one of these ends cannot be isolated by those two first-window tests.

### The entire complementary window

The second strict coefficient for fixed $l$ is $h'_l=[Y^{p-1+l(q-1)}]g(\ell(Y))$. Its starting residue is
$$
 h'_l=\operatorname{Res}_{t=0}J(t)\,Y(t)^l\,dt/Y(t)^{p+lq}.
$$
After the same first Cartier, the remaining denominator is $Y(u)^{1+lp}$: the original factor $Y(t)^p$ descends to $Y(u)$ and the original $Y(t)^{lq}$ to $Y(u)^{lp}$. Since $lp<q-1$ for the primes considered, the remaining coefficient uses $Y(u)=I(u)$ to sufficient precision. Consequently
$$
 (\Delta D)^l h'_l
  =l![z^{lp}v^l]e^{\widehat b_p z^p v}\mathcal K^\sigma(z,-2v)\pmod p.
$$
This uses the same integral lift convention as (8) and needs no preliminary lower-window vanishing. In the term with $a$ exceptional factors put $b=l-a$. For $b=0$ the coefficient is the original exact zero mass of the marked source. For $b\ge1$ use (9) with $n=bp$, $m=b(p-1)$. There is exactly one factor divisible by $p$ among $m+1,\ldots,n$, namely $bp$, and its valuation is exactly one for $b<p$. Thus $v_p(m!/(n!b!))=-1$. The first native row gives $v_p(\mathrm{GM}^b f_m^\sigma)\ge s-b+1$; after the factorial and the $a$ exceptional factors the lower bound on this term is $s-b-a=s-l$. In particular at $l=2$ this is the actual division by $2p$ in the complementary coefficient, with both native rows and all four branch contributions already accounted for.

