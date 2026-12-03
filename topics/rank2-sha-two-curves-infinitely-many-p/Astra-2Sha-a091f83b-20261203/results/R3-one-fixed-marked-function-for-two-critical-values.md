# One fixed marked function for the two original critical values

**Proved.** In one parameter on $E_1$ the two twists have the same inverse elliptic-logarithm kernel. Their complete signed orbits survive on disjoint pole sets. At every sufficiently large prime inert in $\mathbf Q(i)$ the valuation of a single, fixed linear combination equals the smaller valuation of the two specified critical values. The infinitude of small valuations remains open.

Put $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $\lambda=(1+i)^3$ and let $\beta>0$ generate the real periods of $dx/(2y)$ on $E_1:y^2=x^3-x$. Then $E_1(\mathbf C)=\mathbf C/\beta\mathcal O$. Write $v=y/x$. For $d\in\{137,219\}$ and $b\in\mathcal O/d$ define
$$
 P_{d,b}=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda},\qquad
 \gamma_{d,b}=\left(\frac{N(1+\bar\lambda b)}d\right),\qquad
 u_{d,b}=v(P_{d,b})/\bar\lambda .
$$
Use the Jacobi symbol, omitting its zero terms. Set
$$
 G_d(Y)=\sum_b\frac{\gamma_{d,b}u_{d,b}}{1-u_{d,b}^2Y^2},
 \quad G(Y)=G_{137}(Y)+(1+i)G_{219}(Y),\quad
 L=\mathbf Q(i,\sqrt{137},\sqrt{219}).
$$

## The actual poles and field of definition

All retained marks have exact annihilator $d\bar\lambda$ over $\mathcal O$. The function $v$ has degree two and deck involution $P\mapsto T_0-P$, $T_0=(0,0)=2\beta/\bar\lambda$: its simple poles are $O,T_0$, and the addition law gives $v(T_0-P)=v(P)$. Its zeros are the two other nonzero rational two-torsion points. The dyadic involution sends a numerator $1+\bar\lambda b$ to $2d-(1+\bar\lambda b)$. This preserves the congruence $1\bmod\bar\lambda$ and the sign $\gamma$, since the numerator is negated modulo $d$. Negation exchanges the distinct dyadic classes $1$ and $-1$. Consequently terms with the same $u$ have equal sign, with multiplicity two, and no mark with value $-u$ occurs. Equality up to sign of two $u$ from distinct $d$ would identify the odd annihilators of the marks. The pole sets are therefore disjoint and each pole is simple. These facts persist modulo $p\nmid2\cdot137\cdot219$ by injectivity on prime-to-characteristic torsion. There are respectively $136^2$ and $8\cdot72^2$ poles on the $Y$-line: the dyadic involution halves the number of invertible numerators and the two denominator signs double it. Here $137,73$ split and $3$ is inert in $I$.

For $137$ the rational descent and full lattice sum below are in [the original fixed rational torsion divisor](../../../rank2-sha-infinitely-many-p/results/R1082-one-fixed-rational-torsion-divisor-and-one-elliptic-logarithm-read-the-supersingular-critical-quotient.md). To verify both $d$, over $I$ the primary CM action on $E_1[d\bar\lambda]$ multiplies the torsion generator by a unit residue $a$ congruent to $1\bmod\bar\lambda$. It multiplies the Jacobi sign by $(Na/d)$. The same sign acts on $\sqrt d$: the cyclotomic quadratic generator is $\sqrt{137}$ for $137$, and $\sqrt{-219}=i\sqrt{219}$ for $219$. Its character is $(\cdot/d)$ and the cyclotomic action is the determinant $Na$ by the Weil pairing. Complex conjugation takes $P_{d,b}$ to $iP_{d,-i\bar b}$ and $v(iP)=-iv(P)$. Since $\bar\lambda/\lambda=i$, it permutes the $u$ and preserves the signs $\gamma$. Thus $G_d\in\sqrt d\,\mathbf Q(Y)$.

## Exact weight

Let $\psi_d$ be the Grossencharacter of $E_d$ and for odd $n>2$ put
$$c_n(d)=(\beta/\sqrt d)^{-n}L(\bar\psi_d^{\,n},n).$$
For $219$ the restriction to $I$ of the rational quadratic character for $219$ equals that for $-219$: their quotient is the quadratic character of $I/\mathbf Q$. The character of fundamental discriminant $-219$ is unramified at $2$, so the conductor exponent of the original primary Gaussian character at $2$ is unchanged by this twist. For $137$ the rational twist is unramified at $2$ as well. At each odd prime above a factor of $d$ the residue-unit norm from the unramified local Gaussian algebra is onto, so the pullback of the quadratic character remains ramified there. Odd powers preserve these inertia characters. Thus the primitive summation for each $d$ is over odd primary generators with precisely the Jacobi weights above; the norm of such a generator is $1\bmod4$, so quadratic reciprocity gives the displayed sign for either $d$.

Splitting the absolutely convergent Hecke series into its residue classes gives
$$
 c_n(d)=(\bar\lambda\sqrt d)^{-n}\sum_b\gamma_{d,b} E_n(P_{d,b}),
 \qquad E_n(P)=\sum_{\omega\in\beta\mathcal O}(P+\omega)^{-n}.
$$
Indeed conjugating ideals uses the inverse $n$th power of the primary generator, and each odd Gaussian ideal has exactly one such generator. The scale of the lattice sum in a residue is $(\beta/(d\bar\lambda))^n$ before inserting the real period. The completed zeta addition formula is $E_1^*(P)+E_1^*(T_0-P)=-v(P)$. Differentiate $n-1$ times, using the even sign and dividing by $(n-1)!$. The antiholomorphic correction drops out. Pairing the full marked orbit gives
$$
 c_n(d)=-\tfrac12(\bar\lambda\sqrt d)^{-n}
 \sum_b\gamma_{d,b}[z^{n-1}]v(P_{d,b}+z).
$$
Define
$$
 C(S)=\left(\sum_{j\ge0}\binom{-1/2}{j}\frac{4^jS^j}{4j+1}\right)^{-1},
 \qquad W(Y)=C(-Y^4/64).
$$
For $t=-1/v(z)$ one has $t'(z)^2=1+4t^4$ and $t/z(t)=C(t^4)$. The addition formula
$$
 v(P+z)=\frac{v(P)t'(z)+v'(P)t(z)}{1-v(P)^2t(z)^2}
$$
follows by differentiation using $(v')^2=v^4+4$ and the value and first derivative at zero. Its second summand is odd. In the coefficient residue of the first summand use $t'(z)\,dz=dt$ and then substitute $t=Y/\bar\lambda$, with $\bar\lambda^4=-64$. The result is
$$
 J_n=-\tfrac12[Y^{n-1}]G(Y)W(Y)^n
 =137^{n/2}c_n(137)+(1+i)219^{n/2}c_n(219). \tag{1}
$$
On each summand separately this formula and the descent of $G_d$ show that $c_n(d)$ is rational.

## Valuation at every inert prime

At any prime of $L$ above $p\equiv3\bmod4$, $p\nmid137\cdot219$, consider the ratio $a=(1+i)(219/137)^{n/2}$ of the two unit prefactors in (1). Residue Frobenius satisfies
$$
 \mathrm{Frob}(\bar a)/\bar a=-i\left(\frac{137\cdot219}{p}\right)\ne1 .
$$
Here $(1-i)/(1+i)=-i$ and the radical contributes its rational quadratic sign. Thus $1,\bar a$ are independent over $\mathbf F_p$. Dividing the pair of rational scalars by $p$ to the smaller valuation and reducing proves
$$
 v_p(J_n)=\min\{v_p(c_n(137)),v_p(c_n(219))\}.
$$
This holds for every odd $n>2$, including all the original integral-depth weights $1+(p^2-1)m$, and at each individual place above $p$. It is an equality for the two actual specified values. Nonvanishing of the rational function $G$ alone gives no upper valuation bound in this formula.
