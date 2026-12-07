# The entire high correction is a single normal derivative of the original low coefficient

This applies to the [fixed twist by 11](2026-12-07-a-rank-two-quadratic-CM-source-on-the-projective-line.md) and to both [reciprocal twists by $506,-506$](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md), with the two latter functions transported to their common positive model. The reference for the sectional computation is [the complete high term](2026-12-07-the-whole-high-correction-on-the-quadratic-CM-source.md).

In the family with $b$ fixed, let $a$ vary and continue all signed prime-to-$p$ conductor points as torsion sections. Write
$$
 P(t)=1+at^2+bt^4,\quad \Delta=a^2-4b,\quad h=P^{-1/2},\quad I(t)=\int_0^t h,\quad B=I/t,\quad
 J=\partial_t\log\phi_a(t),\quad f_n=[t^n]J B^{-n-1}.
$$
The letter $P$ is also used for a point when its meaning is indicated. In the two applications $\Delta b\ne0$. At the indicated fixed CM fiber, $J(0)=0$ and $f_{p-1}\in p^2\mathcal O$ for sufficiently large inert $p$ by the original lower Selmer bound. Let $q=p^2$, $\mathscr H=[t^{p-1}]P^{(p-1)/2}$ and let $\sigma$ act by residue-field Frobenius on the unramified tame coefficients. Then the *complete* high coefficient in the true third local digit satisfies
$$
 \boxed{\quad f_{q+p-2}\equiv
  \frac{1}{\partial_a\mathscr H}\,\sigma\!\left(\frac{\partial_a f_{p-1}}p\right)\pmod p.\quad}                 \tag{1}
$$
The derivative is taken on the tame torsion family before evaluation at the fixed fiber. It acts on the marks as well as on the quartic differential. In particular the positive and negative twists retain their respective Frobenius actions. The denominator $\partial_a\mathscr H$ is a unit.

## The quartic primitive, including all four poles

On $C:w^2=P(t)$ choose $O=(0,1)$ and $\eta=dt/w$. Write $B_0=(0,-1)$, an order-two point. Indeed inversion is $(t,w)\mapsto(-t,w)$, as follows from its action on the differential and its fixed origin, and the hyperelliptic involution is $P\mapsto B_0-P$. Thus the four points $D$ with $w(D)=0$ are precisely $2D=B_0$. The map
$$
 C\longrightarrow E,\qquad (t,w)\longmapsto(X,y)=(t^{-2},w/t^3)
$$
is a degree-two isogeny since it takes $O$ to the origin. In particular either choice $Q_\beta=(1/\beta,w_\beta)$ above an original signed root $\beta$ is a fixed tame torsion point: its image is one of the original doubled conductor marks or its negative. None of these $Q_\beta$ or $2Q_\beta-B_0$ meets the poles below.

Put $H=P^{(p-1)/2}$ and
$$
 T(t)=\sum_{i\ne p-1}\frac{[t^i]H}{i+1}t^{i+1}\quad\text{in characteristic }p .
$$
Use the single-pole primitive $S$ on $C$ with $dS=c_p\eta$ and $S(U)=a_U^p$ at tame torsion. Here $a_U$ is the completed Weierstrass zeta value for the differential $\eta$. The single-pole proof in [the division-polynomial calculation](2026-12-07-the-whole-high-correction-on-the-quadratic-CM-source.md) applies on $C$ itself: it only uses the good short model, $[p]=-\operatorname{Fr}_{p^2}$ and supersingularity. These hold on $C$ by the displayed rational isogeny of degree two. In the coordinate $z=\int\eta$, that proof gives the single pole of order $p$, oddness, and $c_p\eta=-\mathcal C(x_C\eta)$, where $x_C=z^{-2}+O(1)$ has only the pole $O$. A constant change of $x_C$ does not affect $c_p$ because $\mathcal C\eta=0$.

The following is an identity of entire rational functions on the special fiber:
$$
 \frac{T(t)}{w^p}=\frac{1}{4c_p}\sum_{2D=B_0}S(P-D).                \tag{2}
$$
Both sides have differential $\eta$; on the left $\mathscr H=0$ and $T'=w^{p-1}$. Both have poles of order at most $p$ only at the four $D$. The left side is regular at the two points at infinity by the degree of $T$. The difference is a $p$-th power over the algebraic closure. Its root has at most simple poles at the four $D$ and is odd under both inversion and the hyperelliptic involution. Indeed the latter permutes the translated summands with a minus sign since $B_0-D=D$. A function with these two symmetries and this pole bound must be a multiple of $t/w$: multiplication by $w$ gives an odd polynomial of degree at most two.

Choose $c^2=b$ and $r(t,w)=(1/(ct),-w/(ct^2))$. This involution preserves $\eta$, so it is a translation by a point of order two for $p>3$, and it permutes the four $D$. It fixes the right side of (2). Since $H_{2p-2-i}=c^{p-1-i}H_i$, where $H_i=[t^i]H$, comparison of the two opposite terms and the omission at $i=p-1$ give
$$
 T(1/(ct))=-c^{-p}t^{-2p}T(t).
$$
Thus $r$ fixes the left side too, while it negates $t/w$. This proves (2) with no undetermined $p$-th power.

The completed zeta distribution is $\sum_{2D=B_0}a_{Q-D}=2a_{2Q-B_0}$. For example the difference is elliptic with poles and antiholomorphic parts cancelled, so is constant; evaluation at $O$ gives zero. This identity at fixed torsion reduces algebraically by the division-polynomial expression for $a_U$. Equation (2) now gives the full array
$$
 \beta^pT(\beta^{-1})
   =\frac{(\beta w_\beta a_{2Q_\beta-B_0})^p}{2c_p}.              \tag{3}
$$
Changing the sign of $w_\beta$ sends $Q_\beta$ to $B_0-Q_\beta$ and negates the zeta value. The product is independent of the choice.

To identify the factor, take $x_C=(1+w)/(2t^2)$ up to a constant, which has the required single double pole. Thus $c_p=-[t^{p+1}]h/2=-H_{p+1}/2$ by Cartier at $O$ and $h=Hh(t^p)$. For $m=(p-1)/2$ write $u=t^2$, $P=1+au+bu^2$, $V=[u^{m-1}]P^{m-1}$, $W=[u^m]P^{m-1}$. Reciprocity gives $\mathscr H=2W+aV=0$. From $(P^m)'=m(a+2bu)P^{m-1}$ one obtains $(m+1)H_{p+1}=m(aW+2bV)$. Since $\partial_a\mathscr H=mV$ and $m+1=1/2\bmod p$, this proves
$$
 2c_p=\Delta\,\partial_a\mathscr H.                              \tag{4}
$$

## The derivative of the actual tame marks

In characteristic zero let $z=\int_O^P\eta$ and let $\zeta$ have leading term $1/z$; its normalization uses the short Weierstrass coordinate for $\eta$. At fixed $t$ the connection gives
$$
 \partial_a\eta=-\frac{t^2}{2w^2}\eta
   =\frac1\Delta\,d\zeta(2P-B_0)+\frac{2x_C(B_0)}{\Delta}\eta, \tag{5}
$$
where $x_C$ in (5) is the short coordinate with $\zeta'=-x_C$. At $D$, $w=P'(t(D))(z-z_D)/2+\cdots$ and $P'(t(D))^2=4t(D)^2\Delta$. Both polar parts in (5) are $-dz/(2\Delta(z-z_D)^2)$; there are no residues by the local symmetries, and no other poles. The remaining holomorphic multiple is obtained at $O$, giving the constant shown.

For periods $\omega_i$ and zeta quasi-periods $\eta_i$, integration around a period gives $\partial_a\omega_i=(2\eta_i+2x_C(B_0)\omega_i)/\Delta$. On a flat torsion mark $Q$, write $z_Q=r_1\omega_1+r_2\omega_2$ with fixed rational coefficients. Integrate (5) from the origin and differentiate this period expression for $z_Q$. The endpoint correction is
$$
 \Delta\,\frac{\partial_at(Q)}{w(Q)}
  =2r_1\eta_1+2r_2\eta_2-\zeta(2z_Q-z_{B_0})-\zeta(z_{B_0})
  =-a_{2Q-B_0}.
$$
Here the period-linear correction to $\zeta$ takes $\omega_i$ to $\eta_i$ and the completed zeta is zero at the nonzero half-period $B_0$. In particular $\Delta\,\partial_a\log\beta=\beta w_\beta a_{2Q_\beta-B_0}$.

With $m_\beta=\pm1$ the signed multiplicities, $\phi_a(t)=\prod_\beta(1-\beta t)^{m_\beta}$. The sum $\sum_\beta m_\beta\partial_a\log\beta=0$ by opposite roots. Hence the fixed rational function determined by (3) is
$$
 \sum_\beta\frac{m_\beta\beta w_\beta a_{2Q_\beta-B_0}}{1-\beta t}
      =-\Delta\,\partial_a\log\phi_a(t)                           \tag{6}
$$
with $t$ held fixed.

## The original special-fiber coefficient and integrality

The [sectional formula](2026-12-07-the-whole-high-correction-on-the-quadratic-CM-source.md) before substituting the particular Frobenius eigenvalue reads
$$
 f_{q+p-2}\equiv [t^p]\left(-\frac hB\sum_\beta
  \frac{m_\beta\beta^pT(1/\beta)}{1-\beta^pt}
  -\frac{t\,\sigma(J)}{\partial_a\mathscr H}\frac{\partial_a B}{B}\right)\pmod p .
$$
Indeed its exceptional section is $t\,C_{p-1}(J)C_{p-1}(B^*)$ with $C_{p-1}(J)=\sigma(J)$. Its constant-$s$ part is zero here by $J(0)=0$. The identical $f_{p-1}\in p^2$ bound removes the sole possibly nonintegral coefficient of $B$ at $q-1$. No sign assumption on the second character has been made.

Combining (3), (4), (6) gives $(\partial_a\mathscr H)^{-1}[t^p](h/B)\sigma(F(I(t)))$, where
$$
 F(z)=\left.\partial_a\log\phi_a(t(z,a))\right|_z,\qquad
 F(I(t))=\left.\partial_a\log\phi_a(t)\right|_t-\frac{J}{h}\partial_a I .
$$
The first summand is an integral rational function through degree $p$ at the fixed point: the tame torsion sections extend étale in $a$ and their finitely many evaluation denominators are units after fixed exclusions. In the second, $\partial_a I$ has only one potentially nonintegral coefficient through degree $p$, in degree $p$ itself. It is multiplied by $J/h$ with zero constant term. Thus all coefficients of $F(I(t))$ through degree $p$ are integral. At the special CM fiber $I$ and its inverse are integral through degree $p$, by supersingularity, and are odd. This proves independently that $[z^p]F=\partial_a f_{p-1}/p$ is integral, by Lagrange inversion applied in characteristic zero before the derivative.

Finally $h\,dt/B=t\,dz/z$. In the residue computing $[t^p](h/B)F(I(t))$, the Laurent factor $t(z)^{-p}$ can be replaced by $z^{-p}$ modulo $p$ through degree zero, since $t(z)=z+O(z^3)$ and the coefficients needed are integral (through degree $p+1$, where the even coefficient is zero). Therefore $[t^p](h/B)F(I(t))=[z^p]F\bmod p$, giving (1).

For an independent calculation, [the torsion check](../scripts/check_minus_seven_quartic_primitive_on_torsion.js) evaluates both sides of (3) using the actual division-polynomial logarithmic derivative at $2Q-B_0$ for the quartic coefficients $a=231,b=13552$ of the twist by $11$. Running it with Node gives $(96,96),(160,160),(192,184)$ for the numbers checked and nonzero at $p=13,17,19$, respectively. All 448 equalities hold; these finite checks supplement (2)–(6).

For the original third digit one must retain $f_{p-1}$ itself to precision $p^3$ and the indicated first derivative to its stated precision. Equation (1) removes the separate high coefficient and its moving weights. It supplies no assertion that the resulting complete combination is nonzero for infinitely many primes.
