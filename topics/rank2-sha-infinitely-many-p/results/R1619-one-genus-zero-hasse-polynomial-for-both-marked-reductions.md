# R1619 — One genus-zero Hasse polynomial for both marked reductions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-genus-zero-hasse-polynomial-and-a-seven-variable-rational-primitive-for-both-horizontal-tests.md)。以下保留全部证明正文。

# A single rational primitive on a genus-zero line for both marked CM reductions

Let $X$ be the fixed old Shimura curve, $\phi=\Phi_{225}-\Phi_{225}(x)$ its original map at the maximal-order CM point of discriminant $-3$, $\nu=\phi^*\omega_{225}$, and $G=\log_{225}\phi$ its primitive of order seven. We describe the full rational horizontal denominator on a fixed projective line. The old differential and the selected point still live on the old curve. No trace to level one is taken. In particular the old level and its character continue to enter the final evaluation.

All statements below concern sufficiently large primes in the two ranges of [the original horizontal residue](../notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md). A fixed number field contains all characteristic-zero data. The constructions after reduction may equivalently be made over a residue algebraic closure.

## A line unramified at the marked lift

The maximal-order discriminant-ten curve has coarse genus zero, four elliptic points of order three and no points of order two. These are its four points of discriminant $-3$; see [the genus-zero calculation](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/counting-points-on-some-genus-zero-shimura-curves/778AEFCE4EBB55AEA844AA66E40E7C33) or [Voight's signature tables](https://jvoight.github.io/shim-tables/index.html). Choose a Hauptmodul $u$ with the image of $x$ at zero and a second elliptic point at infinity. Pass to the fixed line $u=t^3$ and normalize its fiber product with the original neat old cover. Choose the branch at $x$. Locally the coarse map on the old curve is the cube of a uniformizer times a unit, so $t$ on that branch is a uniformizer. A fixed scaling makes $Z=t+O(t^2)$ for the marked horizontal projective coordinate. The remaining stack points of the line are the six roots of the monic polynomial $A(t)=(t^3-u_3)(t^3-u_4)$, with updated constants after scaling.

Use the Hodge square frame specified by $\mathrm{KS}(g^2)=dt$. It suffices to take a square root on a separable cover. Its sign does not enter the Hasse function $H_{\rm can}=\mathrm{Ha}/(g^2)^{(p-1)/2}$ on the line. On the generic level-one stack the only scalar stabilizers are $\pm1$, trivial on this even power. Pullback of Kodaira–Spencer and of the Hasse section from the quaternionic factor agrees with the old level, since only the prime-to-$p$ marking changes. In forming a genuine height-two factor one may use a constant integral Morita idempotent over $\mathbf Z_p$. Over an unramified coefficient extension this identifies with the chosen split-quaternion factor by a constant change of rank-two matrix coordinates. The horizontal projective coordinate and the polarization transport together, and the scalar of the Hasse function is fixed below by the marked initial value. This also accommodates Frobenius interchanging the two characteristic-zero CM eigenlines at inert primes.

In the horizontal CM axes write $g=Y_0e_0+Y_1e_1$ with $Y_0(0)=Y_1'(0)=1$, $Y_1(0)=0$, $Z=Y_1/Y_0$. The equality of the Kodaira–Spencer differential with $dt$ gives $Y_0Y_1'-Y_1Y_0'=1$. Thus both solutions satisfy $y''=Q(t)y$ for a fixed rational $Q(t)$ regular at zero: $\langle g,\nabla_t^2g\rangle=0$, so $\nabla_t^2g=Qg$. Changing the square root negates both sides and $Q$ descends to the line.

At an ordinary CM point the Frobenius image of the conjugate filtration is the non-Hodge CM line at the special fiber. At a supersingular CM point it is the Hodge line. Indeed at a split prime the ordinary CM group splits as its multiplicative and étale factors and Frobenius on de Rham cohomology kills the former Hodge line. At an inert prime the conjugate line pairs to zero with the Hodge line and is nonzero. The Frobenius image $s$ of the marked dual Hodge quotient is horizontal and the pairing $\langle g,s\rangle$ is the scalar Hasse invariant by adjunction. Horizontal lifting with fixed initials is unique through degree $p-1$ since $1,\ldots,p-1$ are units. Normalize $H$, a scalar multiple of $H_{\rm can}$, by $H(0)=1$ in the split case and $H'(0)=1$ in the inert case. Then modulo $t^p$
$$
 H=Y_i,\qquad i=0\ \text{in the split case},\quad i=1\ \text{in the inert case}. \tag{1}
$$
Also $H''=QH$ globally in characteristic $p$, since $\langle g,s\rangle$ satisfies that equation.

## The complete Hasse polynomial

Let $d=(p-1)/3$ for split primes and $d=(p-2)/3$ for inert primes. Then
$$
 H=P/A^d,\qquad
 s:=\deg P=\begin{cases}p-1&\text{split},\\p-4&\text{inert}.\end{cases}     \tag{2}
$$
At each remaining elliptic point $dt$ has order two in the orbifold parameter. The Hasse section has orbifold order zero at these ordinary points, or order one when they are supersingular, by its simple supersingular divisor. The order of $H$ in the coarse parameter is therefore $-d$ in both cases. Away from them and infinity the only zeros are simple supersingular zeros. At infinity the uniformizer on the new line is unstacked, $dt$ has a double pole and the underlying CM point is ordinary or supersingular respectively. Thus $H$ has order $p-1$ or $p$ there. These orders give (2), including coprimality of $P$ and $A$. In particular every coefficient of the full polynomial is recovered by the fixed geometric Taylor construction
$$
                     P=[A^dY_i]_{\le s}\pmod p.                       \tag{3}
$$
The right side is $p$-integral: the two initial values are integral at all sufficiently large primes, $Q$ is regular and integral in the marked disk there, and the computation below degree $p$ divides only by units. It has a characteristic-zero lift with a common coefficient denominator and all archimedean absolute values bounded by $\exp(O(p))$, by the linear geometric period estimates in [the joint denominator proof](../notes/2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md). The power of the fixed polynomial costs only $\exp(O(p))$.

## One primitive and its readouts

The Igusa calculation gives $\mathrm{Cart}(H_{\rm can}^{-2}dt)=dt$ in the compatible normalization; see [the conjugate Hasse line](../notes/2026-12-10-the-conjugate-hasse-line-and-a-fixed-pole-set-for-the-supersingular-horizontal-coefficient.md). Consequently there is $c_p\ne0$ such that $(H^{-2}-c_p t^{p-1})dt$ is exact, since $\mathrm{Cart}(t^{p-1}dt)=dt$. Integration by ordinary partial fractions on the line gives a rational primitive $B=S/P$. At a finite supersingular zero $z$ its polar part is $-1/(H'(z)^2(t-z))$. The zero residue of the exact differential also gives $H''(z)=0$. At infinity the polynomial part of $B$ has degree at most $2p-1$ in the split case, $2p+1$ in the inert case, by (2). All integration exponents divisible by $p$ may be omitted; their potential derivatives have zero coefficients by exactness. Hence $\deg S\le D$ with $D=3p-2$ or $3p-3$, respectively. The exact polynomial identity is
$$
                   PS'-P'S=A^{2d}-c_p t^{p-1}P^2.                   \tag{4}
$$
Normalize the constant Laurent coefficient of $B$ at zero to be $0$ in the split case, that of $-1/Z$ in the inert case. In the split case also prescribe $[t^p]S=0$, in the inert case prescribe $[t^{p+1}]S=[t^{2p+1}]S=0$. For fixed $c_p$, the remaining primitive ambiguity is a polynomial in $t^p$ of degree at most $2p-1$ or $2p+1$, since it can have no simple finite pole. In the ordinary case $P(0)\ne0$; in the inert case $P(0)=0,P'(0)\ne0$. These facts show directly that the prescribed coefficients fix the ambiguity. Also $c_p$ is unique by applying Cartier to (4) after dividing by $P^2$.

At the ordinary marking, $Z'=Y_0^{-2}$; at the supersingular marking $(-1/Z)'=Y_1^{-2}$. Equation (1) therefore gives $B=Z+O(t^p)$ in the split case and $B=-1/Z+O(t^{p-2})$ in the inert case. The constant at the simple pole was fixed above. The residue formulas at the marked old branch become
$$
 \begin{split}
 H_p&\equiv [t^{p-1}]\,G\, B'/B&&\text{split},\\
 H_{p+2}&\equiv \tfrac12[t^{p-1}]\, B^2\,\nu/dt&&\text{inert}.
 \end{split}                                                         \tag{5}
$$
In the first formula only the integral range of the primitive is needed. In the second use the rational supersingular primitive of $\nu$ furnished by the target curve, which agrees with $G$ to the necessary degree because $\phi$ has order seven. The Cartier operator kills $d(GB^2)$ in this calculation, so $-GB\,dB$ gives the displayed positive half. Fixed changes of the original tangent normalization produce the corresponding tangent scaling in both formulas.

## Geometric lifts of the full rational primitive

An arbitrary inverse of $P'$ modulo $P$ in (4) can introduce a full degree-$p$ discriminant into a characteristic-zero computation. We construct lifts of $S,c_p$ using a system with only seven scalar unknowns and coefficient logarithmic height $O(p)$. The inputs are (3) and the fixed periods. Bounds on common denominators below hold at all embeddings, and the lifts used before the last solve are integral at primes above sufficiently large $p$.

Set $Y=S/A^d=HB$. Differentiating its Wronskian gives the characteristic-$p$ equation
$$
 Y''-QY=c_p t^{p-2}(H-2tH').                                      \tag{6}
$$
In the construction of the linear equations use the characteristic-zero lift $\widetilde H=[A^dY_i]_{\le s}/A^d$. Its expansion through $3p+O(1)$ has common denominator and archimedean coefficient bound $\exp(O(p))$. Indeed $A$ is fixed, $A(0)$ is a fixed unit away from finitely many primes, and the truncated negative integral power $A^{-d}$ has the same bounds by the binomial expansion at $A(0)$ (or Cauchy's estimate on a fixed sufficiently small disk). Differentiation through that window preserves the bounds.

Write $Y$ in blocks starting at degrees $jp$, $j=0,1,2$, stopping at degree $D$. In each block the first two coefficients are variables; the seventh variable is $c_p$. Suppose the preceding blocks have been constructed as linear expressions in these variables. The forcing series in the new block is obtained by taking the relevant coefficients of $QY_{\rm prev}+c_p t^{p-2}(\widetilde H-2t\widetilde H')$. Derivatives of the preceding polynomial cannot contribute at a degree within the new block. Since $(t^{jp})'=0$ modulo $p$, the coefficient equations for the block through output degree $p-1$ (or the shorter final block) are those of the same equation $v''-Qv=F$. For its homogeneous solution use $Y_0,Y_1$ with the prescribed two initial values. For the particular solution use
$$
                 Y_1\!\int_0^tY_0F\,dt-Y_0\!\int_0^tY_1F\,dt .
$$
It has zero initial value and derivative and solves the equation since the Wronskian is one. The truncated integrations need no integer denominator larger than $p-1$. Their common denominator for integral inputs divides $\operatorname{lcm}(1,\ldots,p-1)$. All Taylor coefficients of $Y_0,Y_1$ below $p$ are integral at $p$ and have a common integer denominator of size $\exp(O(p))$. If a geometric denominator bound contains an unnecessary factor of $p$, it can be removed because of this integrality. Products and finite coefficient windows add at most $O(p)$ to the logarithmic bound for a fixed number of factors. There are only three blocks. Multiplying the assembled answer by $A^d$ and truncating at $D$ now expresses all coefficients of $S$ as linear forms in the seven variables, with the same simultaneous bounds.

For an uncomplicated finite system, substitute these linear forms into all coefficients of (4) and into the at most three local normalizations. Equation (4) remains linear in the seven variables, since $P$ is known. The local Laurent condition at the simple pole uses only two initial coefficients of $P,S$; clearing the known nonzero leading coefficient is sufficient. These equations are consistent modulo $p$ by the rational primitive already constructed. They have unique solution there: they determine $c_p$ by Cartier, then $B$ by its normalizations, then all six block initials by $S/A^d$. Some seven coefficient rows therefore have invertible determinant modulo the marked prime. Solve these rows in characteristic zero. The dimension seven is fixed, the rows have one common denominator of logarithm $O(p)$, and all their conjugates are bounded by $\exp(O(p))$. Cramer's rule gives lifts of $S$ and $c_p$ with simultaneous logarithmic height $O(p)$ and denominator a unit at the marked prime. For instance one may use the algebraic determinant as common denominator, clearing the original common integer once to a bounded power. This constructs lifts from the specified periods and equations. Only their reductions are asserted to satisfy (4).

One may use a fixed finite set of row templates in this last solve. After substituting $S=A^d Y$ in (6) the differential operator on $S$ is
$$
 \partial^2-2d\,\frac{A'}A\partial+
       d(d+1)\left(\frac{A'}A\right)^2-d\,\frac{A''}A-Q .
$$
Its right side is $c_p t^{p-2}((1+2dtA'/A)P-2tP')$. A fixed polynomial denominator, nonzero at zero, clears the operator and the right side. For all powers from zero through $D-2$ the block construction already gives the raw equation, except the four skipped equations of degrees $jp-2,jp-1$ for $j=1,2$. Impose those four equations, and the coefficients of the cleared polynomial equation from $D-1$ through $D+O(1)$, its maximum degree. This is a fixed number of conditions. It gives (6) identically in the residue field. The derivative of
$$
       K(t)=\frac{PS'-P'S+c_p t^{p-1}P^2}{A^{2d}}
$$
then vanishes by (6) and $H''=QH$. At each finite root of $A$ its possible pole has order at most $2d<p$, so the $p$-th power $K$ has no such pole. At infinity it has no pole by $s+D-1=12d$ and $p-1+2s\le12d$. It is therefore constant. Impose just $K(0)=1$ and the above normalizations to recover (4). The seven-row nonsingular subsystem can thus be selected from fixed templates with indices differing from $0,p,2p,3p$ by bounded integers. This includes all resonances; propagating one homogeneous solution through a multiple of $p$ without those two new initials would lose equations.

For split primes one may also replace $G$ in (5) by the Taylor polynomial of the native elliptic logarithm in a fixed rational parameter at $O$, through degree $\lceil p/7\rceil$, composed with $\phi$. The order-seven ramification makes the discarded terms invisible; in the required jet the target primitive only uses denominators below $p$. The Taylor polynomial is the integral of an algebraic series and has the same $\exp(O(p))$ simultaneous size bound. Thus both rational differentials for (5) can be presented on the fixed old cover by homogeneous numerators and denominators of degree $O(p)$ and logarithmic coefficient height $O(p)$. A finite product, derivative, or fixed algebraic pullback in their presentation preserves those estimates. Evaluating their specified Taylor coefficient can involve inversion of a power series. The bound for the full rational presentations does not assert a linear-height bound for that inverse coefficient, or nonvanishing at the marked point for infinitely many primes.
