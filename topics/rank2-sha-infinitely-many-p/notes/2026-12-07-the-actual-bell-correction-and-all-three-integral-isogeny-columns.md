# The actual Bell correction and a common integral formula for all three 37-isogeny columns

Use the original [ordered six-point chart](2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md) and the [exact positive-real radical](2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md). Write $p\equiv5\bmod222$ for a good admitted prime, $d^6=37$, $M=m\lambda$, $\tau=\lambda^6$, with base value $M(d)=7+9d+4d^2+d^4$. We keep the central normalization of $W_p$ in [the full native calculation](2026-12-07-the-entire-third-coefficient-reader-and-its-frobenius-at-227.md). The assertions about the scalar polynomials on the six-point chart below apply to every inert $p>5$.

## A polynomial Bell correction before the 37-specialization

Let $P=P_p^-$, $Q=P_{2p-1}^+$, $R=P_{3p-2}^-$ be the odd, even, odd parts under $\lambda\mapsto-\lambda$. These are precisely the parts used after zero, one and two original Serre derivatives. Write $H(\lambda)$ for the usual multinomial lift of the Hasse invariant on the target dimensionless model, in which the tangent slope is $1$. On the entire chart,
$$
 H(-\lambda)=-H(\lambda)\pmod p .
$$
Indeed the marked three-isogeny of the ordered-chart note has differential multiplier $\delta=\sqrt{-3}$. The further normalization from slope $-1$ back to slope $1$ may multiply that by $-1$, immaterial at this even weight. For an isogeny with pullback of the chosen differential $c\eta$, the Cartier identity gives $H_{\rm target}=c^{1-p}H_{\rm source}$. For $c=\pm\delta$ this factor is $-1$. This compares the two universal central six-point charts by the genuine marked three-isogeny; no CM isogeny of a generally varying source elliptic curve is presumed. Define the integral Laurent lift
$$
                A(\lambda)=(H(\lambda)-H(-\lambda))/2 .
$$
The complete Bell identity in (3) of the native calculation now implies
$$
 F=\tfrac34\lambda^{-p}P=1+pL_p(\tau^{-1}),
                  \qquad L_p(X)\in\mathbf Z_{(p)}[X].                \tag{1}
$$
Indeed $H(\lambda)/\lambda$ is even modulo $p$, so its entire contribution to $P_p^-$ disappears. Every Laurent exponent of $P$ equals $p\bmod6$ and is at most $p$ and at least $-p$; hence $\deg L_p\le\lfloor p/3\rfloor$. Equality modulo $p$ holds on the entire chart and therefore coefficientwise in the Laurent ring.

There are also integral Laurent polynomials
$$
 D_p=\tfrac34\lambda^{-p}(Q-AP)/p,\qquad
 J_p=\tfrac34\lambda^{-p}(R-2AQ+A^2P)/p^2 .                         \tag{2}
$$
In the unsymmetrized six-mark trace apply the operator $(D^p-AD)/p$ to the scalar $D^{p-1}\log Y$, and its square to $D^{p-2}\log Y$, where $Y$ is the target Weierstrass coordinate. The differentiated inputs are rational, integral and regular at the prime-to-$p$ marked sections on the smooth chart. The operator preserves the integral local algebra because $D^p=H D$ on its reduction and $A$ lifts $H$. As $A$ does not depend on the fibre variable, the numerator powers expand without extra terms. Take respectively the even and odd parts in $\lambda$; $A$ is odd already in characteristic zero. The denominators of the explicit unnormalized Laurent recurrences away from $p$ are powers of $2,3$. Since their cleared numerators are regular Laurent polynomials and the smooth chart is dense also after reduction, divisibility by $p$ and then by $p^2$ there implies coefficientwise divisibility. This proves (2).

## Transport through both divisions on the actual relative source

Along the marked $37$-kernel family let $H_s$ be the source multinomial Hasse lift, and put
$$
 H_q=m^{p-1}A(\lambda),\quad \gamma=(H_q-H_s)/p,\quad
 D_a=m^{p-1}D_p,\quad J_a=m^{2p-2}J_p .
$$
These are integral in the local marked base at the given prime: the degree-$37$ normalized quotient identifies the pullbacks of the invariant differential and hence its Hasse invariant in characteristic $p$. The true smooth markings, $\lambda$ and $m$ are units where needed. For the last two, the minimal polynomial of $\tau$ and the norm of $M$ below show this at every conjugate on the progression. Thus $\gamma$ and its Serre derivatives are integral. No pointwise, kernel-dependent change of the native Hasse lift has been made in the actual operator.

Set $X_1=m^pP$, $X_2=m^{2p-1}Q$, $X_3=m^{3p-2}R$. Substitution of (1)–(2) gives the following identity in the whole relative local algebra before taking a Serre derivative:
$$
 \frac{X_3-2H_sX_2+H_s^2X_1}{p^2}
       =\frac43 M(t)^p\big(J_a+2\gamma D_a+\gamma^2 F\big).          \tag{3}
$$
Indeed $X_1=(4/3)M^pF$, $X_2=(4/3)M^p(H_qF+pD_a)$ and $X_3=(4/3)M^p(H_q^2F+2pH_qD_a+p^2 J_a)$. Here $M(t)=m(t)\lambda(t)$ on the single marked branch. The relation to the original reader is at the centre: since $H_s=0,\ \mathscr S H_s=\kappa,\ \mathscr S^2H_s=0$ there, $\mathscr S^2$ of the left side gives (2) of the native calculation. More explicitly the central expressions for $\mathscr S,\mathscr S^2$ on each $m^kP_k$ are the true transported $\mathcal B_k,\mathcal B_{k+2}\mathcal B_k$ with their factors $(9\cdot37)^{-1},(9\cdot37)^{-2}$ and appropriate powers of $m$. The central involution reverses their parity once at each occurrence. This justifies the indicated projections in the central result without extending $J\mapsto\delta J$ as a CM action on the original deformation.

After reduction, **both** Serre derivatives of the $p$th power factor disappear and the integral term $\gamma^2pL_p$ disappears with all its derivatives. Thus the full central result is
$$
 W_p=\frac43\,\Phi(M)\left.\mathscr S^2
          \big(J_a+2\gamma D_a+\gamma^2\big)\right|_0\pmod p .        \tag{4}
$$
Here $\Phi$ is arithmetic Frobenius on the complete marked residue algebra. Formula (4) accounts for the first Bell remainder in all three columns at the required precision. The double-divided polynomial $J_p$, the single-divided $D_p$ and the difference $\gamma$ of the two actual Hasse lifts enter the remaining term.

## The full logarithm seen in the first column

On the product of the unramified local marked rings, write $\widehat\Phi$ for the coefficient Frobenius lifting $\Phi$. The Frobenius and the ordinary $p$th power agree on the residue field. Exact equality (1) gives
$$
 \log_p\frac{(3/4)X_1}{\widehat\Phi M}
      =(p-\widehat\Phi)\log_p M+\log_p(1+pL_p(\tau^{-1})).           \tag{5}
$$
All denominators here are units. This equality retains the true polynomial correction on the same ordered line. As (3)–(4) show, the logarithm of the principal unit in (5) is not a separate summand with its own nonzero coefficient in the final residue.

For reference the six actual $M_i=M(\zeta_6^i d)$ have independent multiplicative classes. The cubic norm gives
$$
 \prod_{i=0}^2 M(\omega^i d)=243(41+4\sqrt{37}).
$$
Take the norm of $7+(9+d^3)d+4d^2$ under $d^3=\sqrt{37}$ to get this formula; the product of the other three conjugates has $-\sqrt{37}$. Hence $N_{\mathbf Q(d)/\mathbf Q}M=3^{12}11^2$. The prime $11$ is unramified and the two rational roots of $t^6-37$ modulo $11$ are $4,7$, at which $M$ is respectively $0,5$. The norm shows the unique $11$-adic zero of $M$ in $\mathbf Q(d)$ has valuation two: a second prime of degree at least two would exceed the total degree-weighted valuation. Above the inert $11$ in $K$ all six roots split over $\mathbf F_{121}$. Rotating $d$ shows that the six $M_i$ have their valuation-two zeros at six different primes. Taking these six valuations proves multiplicative independence modulo roots of unity. At $p$ on the indicated progression all six are local units, so their $p$-adic logarithms are rationally independent; the $p$-adic Baker–Brumer theorem gives independence over $\overline{\mathbf Q}$ as well.

In the rational order-two character, the first term on the right of (5) has a simple form. Define $u=(41+4\sqrt{37})/33$. The ratio of the even and odd triples is $u^2$ since $41^2-16\cdot37=33^2$. Frobenius negates $\sqrt{37}$ at the primes on this progression. The unnormalized alternating projection of $(p-\widehat\Phi)\log_p M$ is therefore $2(p+1)\log_p u$. It is nonzero, because $u$ has unequal $11$-adic valuations at the conjugate primes and is a unit at $p$. The native order-two projection of (4) still depends on the complete twice differentiated expression there.
