# The fixed CM scalar and the complete first Cartier reduction of the third tame coefficient

Use the [fixed quadratic pair](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) on the common $a=21d,b=112d^2$ model ($d=506$), or the earlier $d=11$ model for the scalar identity. Write $P=1+at^2+bt^4$, $h=P^{-1/2}$, $I=\int h$, $\Delta=a^2-4b$, $\mathscr H=[t^{p-1}]P^{(p-1)/2}$ and $D=\partial_a\mathscr H\bmod p$. Here $p$ is sufficiently large and inert in $K=\mathbf Q(\delta)$, $\delta^2=-7$. In the [sectional calculation](2026-12-07-the-whole-high-correction-on-the-quadratic-CM-source.md) there was a scalar $s$ defined by $C_{p-1}(h)/p=s h-h_a/D\bmod p$. Evaluating at zero shows $s=[t^{p-1}]h/p\bmod p$. In fact
$$
 \boxed{\,sD=\kappa=\frac{5}{14d}\pmod p.\,}                       \tag{1}
$$
This fixes the complementary differential in the original height-two coordinate. We give the full reduction of $h_3$ below as a statement about the original integral series, retaining its other-curve term. Any application of a signed Selmer criterion additionally requires matching that criterion's original tame distribution.

## The scalar using a fixed degree-seven endomorphism

On the quartic $C:w^2=P(t)$ use $O=(0,1)$, $B_0=(0,-1)$, $\eta=dt/w$ and $z=I(t)$. Put $x_C=(1+w)/(2t^2)+a/12$ so that its cubic is short and its invariant differential is $\eta$. For this quartic the $j$-invariant is $16581375$; its CM order has discriminant $-28$ and is $\mathbf Z[\delta]$. The original $X(X^2+aX+b)$ curve has the maximal order and $j=-3375$. These two orders have the same completion at odd $p$. Let $A_C$ be the coefficient of $z$ in the period-linear correction to Weierstrass zeta, so $a_U=\zeta(z)-A_C z-B_C\bar z$ at fixed torsion. The function
$$
 H_\delta(U)=a_{[\delta]U}-\bar\delta a_U
             =\zeta(\delta z)-\bar\delta\zeta(z)-A_C(\delta-\bar\delta)z
$$
is elliptic. In the notation below its exact rational expression is $\delta^{-1}D\log F(4x_C/d)$, with $D=d/dz$ in this formula. Indeed at each nonzero kernel point both functions have residue $1/\delta$ as coefficients of $dz$, and their common principal part at $O$ is $-6/(\delta z)$. Their difference is holomorphic on the proper curve and odd, hence zero. For an explicit evaluation, write $u=4x_C/d$; the corresponding scaled cubic is $v^2=u^3-595u-5586$. The three abscissas in the $\delta$-kernel have polynomial
$$
 F(u)=u^3+63u^2+1211u+7357 .
$$
Indeed in $\mathbf Z[u]/F$, $\psi_7=0$ and $(4v^2)^3 F(u([2]P))=0$ by the standard division polynomials and duplication; the [short exact check](../scripts/check_minus_seven_complementary_scalar.js) verifies both identities. The cubic is separable, its roots are not $2$-points, and doubling permutes the three abscissas of any cyclic group of order seven. Thus they specify one such subgroup. Their first three power sums are $-63,1547,-43239$. Vélu's formulas give the quotient coefficients $49(-595),-343(-5586)$. This gives a degree-seven self-isogeny after scaling by $\delta$, so identifies the unique norm-seven kernel (the norm form of the order of discriminant $-28$ is $m^2+7n^2$). Equivalently this endomorphism is the one induced from $\delta$ on the $2$-isogenous curve. It fixes $B_0$, the unique rational nonzero point of order two; its kernel is rational and conjugation changes $\delta$ only by sign.

For completeness, the zeta distribution $\sum_{S\in\ker\delta}\zeta(z+S)=\delta\zeta(\delta z)+\lambda z+\mathrm{const}$ follows by comparing poles and the elliptic logarithmic derivatives. The coefficient of $z$ at zero yields $\lambda=-\sum_{S\ne O}x_C(S)$. Comparing quasi-periods yields $\lambda=(7-\delta^2)A_C=14A_C$. Thus $\sum_{S\ne O}x_C(S)=-63d/2$, $A_C=9d/4$, and $x_C(B_0)=-a/6$. In particular $\kappa=2(x_C(B_0)+A_C)/\Delta=5/(14d)$.

Write $R(U)=T(t)/w^p$, where
$$
 T(t)=\sum_{i\ne p-1} [t^i]P^{(p-1)/2}\,\frac{t^{i+1}}{i+1}.
$$
The [four-pole primitive identity](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gave $R(U)=a_{2U-B_0}^p/(2c_p)$ at tame torsion and $2c_p=\Delta D$. It implies the identity of full rational functions
$$
 R([\delta]U)-\delta R(U)=\frac{H_\delta(2U-B_0)^p}{2c_p}.       \tag{2}
$$
For instance both sides are $p$-th powers by their differentials, and their roots have bounded pole divisors (the four original poles and their preimages under a fixed degree-seven map, and the poles of the fixed rational function). One can therefore test on a fixed sufficiently large set of distinct tame marks away from these poles; the torsion identity, $[\delta]B_0=B_0$ and $\delta^p=\bar\delta$ give equality after fixed finite exclusions.

Let $Y=\ell^{-1}(I(t))$ be the strict Lubin–Tate coordinate from the original curve, with $\ell(Y^q-pY)=-p\ell(Y)$ and $q=p^2$. Then $Y=I(t)+O(t^q)$ in characteristic zero and $Y([\delta]U)=\delta Y(U)+O(t^q)$. Modulo $p$, $R(U)=T(t)h(t^p)$ agrees with $Y$ through degrees less than $p$ and has no term at $t^p$. Hence $Y=R+s t^p+O(t^{p+1})$. In (2) the coefficient of $t^p$ on the left is $(\delta-\bar\delta)s$. On the right it is the $p$-th power of $2H_\delta'(-B_0)$ divided by $2c_p$. Here $H_\delta'(-B_0)=(\bar\delta-\delta)(x_C(B_0)+A_C)$ since $[\delta]B_0=B_0$, and conjugation fixes the second factor. Cancelling $\delta-\bar\delta$ proves (1). This comparison is in a bounded-pole rational identity and does not require injectivity of de Rham cohomology on a punctured special fiber.

## The complete first Cartier section

For either normalized old unit $\phi$, put $J=\partial_t\log\phi$, $K(t)=Y(t)/t$, $M=q-1$, and
$$
 h_j=[Y^{jM}]\,(\partial_z\log\phi(t(z)))\big|_{z=\ell(Y)} .
$$
All coefficient statements below are in characteristic $p$. The functional equation gives $\ell'(Y)=(1-pY^M)\ell'(Y^q-pY)\equiv1$, hence one can equally use the derivative with respect to $Y$. Lagrange inversion and $K(t)^{-3q}=K(t^q)^{-3}$ give
$$
 h_2=[t^{2q-1}]JY ,\qquad
 h_3=([t^{3q-1}]-3K_2[t^{q-1}])\,JY^2,\qquad K_2=-a/6 .       \tag{3}
$$
In particular this represents the full expression which, if expanded in the separate characteristic-zero coefficients $f_n$, contains $f_{q-1}/p^2$.

Define $C_{p-1}F=\sum_{i\ge0}[t^{pi+p-1}]F\,u^i$ without conjugating coefficients and put $L=[u^{3p-1}]-3K_2[u^{p-1}]$. The reduction $Y'=h$ gives exactly
$$
 Y(t)=T(t)h(t^p)+g(t^p),\qquad
 h_3=L\big(h^2 W_2+2h g W_1+g^2\sigma J\big),\qquad
 W_j=C_{p-1}(JT^j).                                             \tag{4}
$$
Here $\sigma$ is residue-field Frobenius and $C_{p-1}J=\sigma J$. The polynomial $T$ has no terms with exponent divisible by $p$, so $g_i=[t^{pi}]Y$. Up to degree $3p-1$, $g$ is determined by
$$
 g'=(\kappa h-h_a)/D+Y^{p-1}h
$$
and its odd parity, except for the coefficient of $u^p$. Indeed $Y'\equiv h(1+pY^M)\bmod p^2$ in the needed range by the functional equation for $\ell'$; applying $C_{p-1}/p$ gives this formula using (1) and Cartier on $Y^{q-1}dY$. The coordinate series $Y,h$ have prime-field coefficients, so the differential Cartier expression equals the displayed linear section. Replacing $g$ by $g+\lambda u^p$ changes $h_3$ by $2\lambda h_2+\lambda^2\sigma^2J(0)$, exactly, by (3). Thus if $h_2=J(0)=0$, this coefficient is immaterial.

More explicitly put
$$
 Z(z)=\zeta(2z-B_0)+\zeta(B_0)-2A_C z,\qquad
 Z^\natural(z)=Z(z)-([z^p]Z)z^p .
$$
The [period calculation](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives $\kappa I-I_a=-Z(I)/\Delta$. The derivative of $Z$ is the Laurent expansion of a fixed elliptic function regular at the origin, and the inverse of $I$ is integral through degree $3p<q$. By oddness its only potentially nonintegral coefficient through $3p-1$ is the one removed. Moreover $p[z^p]Z\equiv\Delta D$: in $g'$ the degree $p-1$ coefficient must be zero in the integral coordinate $z=I(u)$, and $Y(u)=I(u)$ through this range. It follows by integrating $g'$ off exponents divisible by $p$ that
$$
 g(u)\equiv-Z^\natural(I(u))/(\Delta D)+\lambda u^p
                                      \pmod{u^{3p}}.              \tag{5}
$$
In fact the integral multiple of $I(u)^p$ in this expression differs from a multiple of $u^p$ only from degree $3p$ on.

## End contributions for the reciprocal pair

Write $t_i=1/\beta$ for the pole locations, $m_i=\pm1$ for the signed multiplicities, and $V_i=\partial_a t_i$ for their actual velocities. The normal derivative formula gives $T(t_i)=-\sigma(V_i)/D$. Polynomial division in (4) yields
$$
 W_1=\sigma(\partial_a\log\phi)/D,\qquad
 W_2=D^{-2}\sum_i\frac{m_i\sigma(V_i)^2}{u-\sigma(t_i)}
                   +A_\phi+B_\phi u^2.                           \tag{6}
$$
Here the first derivative fixes the variable $t$. The only possible polynomial part in $W_1$ is constant and its odd parity eliminates it. The polynomial part in $W_2$ has degree at most two and is even. The normalized logarithmic derivative in the first formula is the proper partial fraction since the sum of the logarithmic velocities of the signed roots vanishes by parity.

For the pair, put $c^2=b$ with the sign making $\phi_-(t)=\phi_+(1/(ct))$. The identity $T(1/(ct))=-c^{-p}t^{-2p}T(t)$ and differential Cartier under $t\mapsto1/(ct)$ give
$$
 W_{2,+}(1/(c^pu))=-c^{-p}u^{-2}W_{2,-}(u),\qquad
 B_\pm=-c^p[t^{p-1}]J_\mp T^2=-c^p f_{\mp,p-3}.
$$
For the last equality $T(t)\equiv I(t)\bmod t^p$; changing variable to $z=I(t)$ in the residue gives $[z^{p-3}]\partial_z\log\phi_\mp=f_{\mp,p-3}$ since $t(z)^{-p}=z^{-p}+O(z^p)\bmod p$ in the needed range.

For $p\equiv1\bmod4$ inert in $K$, the constant $A_\phi$ drops entirely from $L(h^2 W_2)$. Write $r_1,r_2$ for the roots of $X^2+aX+b$, take $\gamma_1^2=r_1,\gamma_2=c/\gamma_1$ and define $\epsilon$ by $\gamma_1^p=\epsilon\gamma_2$. Then $\gamma_2^p=-\epsilon\gamma_1$ since $c^p=-c$. The coefficient formula $[u^{2n}]P(u)^{-1}=(r_1^{n+1}-r_2^{n+1})/(r_1-r_2)$ gives
$$
 L(1/P)=0,\qquad L(u^2/P)=\epsilon(r_1-r_2)/(2c).
$$
Thus the only polynomial end contribution is the stated nonzero scalar times $-c^p f_{\mp,p-3}$ from the other actual row.

For any integral $F$ in this calculation, $L(F(u))=[z^{3p-1}](F/h)(t(z))$. Indeed the leading two negative powers of $t(z)^{-3p}$ are $z^{-3p}+3K_2z^{-p}$. Consequently (4)–(6), when $h_2=J(0)=0$, express $D^2 h_3$ as one full coefficient of fixed elliptic functions multiplied by $1,Z^\natural,(Z^\natural)^2$, together with the explicit other-row end. The coefficient and its regularization remain necessary. In particular (1) does not imply that this full value equals the transverse unit of the [fixed contact-order calculation](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md).
