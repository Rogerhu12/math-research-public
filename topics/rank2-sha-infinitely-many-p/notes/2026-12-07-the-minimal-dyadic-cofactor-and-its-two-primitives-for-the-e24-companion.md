# The minimal dyadic cofactor and its two primitives for the $E_{24}$ companion

Use the exact conductor-$72$ rows and notation of the [order-four translation](2026-12-07-the-primitive-four-torsion-translation-exchanges-the-full-e24-and-e-minus24-sources.md). In particular $w'=\chi w$, $\chi(b)=(-4/Nb)$, $Q_a=\Omega a/4$, and $\partial=d/dz$ for the invariant parameter on $E_1:y^2=x^3+1$. Put $X=x^3$ and $s_0=X(Q_1)+10$, so $s_0^2=108$. The sign follows the original period at the chosen embedding. The following comparison retains both the rank-zero and rank-two rows, their original primitive marks, and all new poles.

## A rational parameter containing the whole translated unit

Let $a=\delta\,24^{1/6}$ as in the [single rational unit](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). The isomorphism $E_1\to E'=E_{-648}$ multiplies $x,y$ by $a^2,a^3$. Write $Q'_1$ for the image of $Q_1$ and use the original rational unit $U$ on $E'$, with $U(O)=1$, $U(-P)=U(P)^{-1}$ and $N_{[2]}U=1$. Define
$$
 V(P)=\prod_{\nu\in\mu_6}U(P+\nu Q'_1).
$$
The two primitive four-orbits of $E'$ are distinguished by $x(P)^3=a^6(-10\pm6\sqrt3)$. Each is defined over $\mathbb Q(\sqrt3)$ and its conjugate is the other one. The product over all of $E'[4]$ is $1$ by iterating the product over $E'[2]$; the product over $E'[2]$ is itself $1$. Dividing these two identities gives $V^\tau=1/V$ for the nontrivial quadratic automorphism $\tau$. Also $V(-P)=1/V(P)$ and $V(O)=1$ by inversion of the six marks. Hence the fixed parameter
$$
 H=\frac{V-1}{\sqrt3(V+1)}\in\mathbb Q(E'),\qquad
 V=\frac{1+\sqrt3H}{1-\sqrt3H}
$$
is odd. The single-unit differential is $\partial'\log U=-a(G_{24}^-+G_{24}^+)$ in the identified variables. The order-four translation sums are $2G_{-24}^\pm$; $G_{-24}^-(O)=0$ by the unit action and $G_{-24}^+(O)\ne0$ by the central-value calculation. Thus $\partial' H(O)=-aG_{-24}^+(O)/\sqrt3\ne0$. Equivalently the quadratic descent of $V$ with inversion as cocycle is on the quadratic twist of $E'$ by $3$, isomorphic over $\mathbb Q$ to $E_{-24}$ since $(-648)3^3=(-24)3^6$.

## Interpolation with the smallest pole bound at level $36$

Put $Z(P)=X([18]P)$. The pole of the original $b$ summand is $T_b=-\Omega b/72$ and $Z(T_b)=-10+s_0\chi(b)$. Since the two values solve $Z^2+20Z-8=0$, the following function interpolates precisely the change of old character:
$$
 C(P)=\frac{-9+27/(Z(P)+1)}{s_0},\qquad C(T_b)=\chi(b),\qquad C(O)=-9/s_0. \tag{1}
$$
It has poles of order two at the inverse images under $[18]$ of the three nonzero two-torsion points, all in $E[36]$. There is no meromorphic function interpolating the same data with at most simple poles confined to $E[36]$. Indeed average any such function over $E[6\delta]$ and over $\mu_6$. Translation by the former changes $b$ by a multiple of $72/(6\delta)=-4\delta$, preserving the primitive support and its $\chi$ value; rotation by the latter also preserves both. Both actions preserve $E[36]$. The average still interpolates. It descends first along $[6\delta]$ and then along $X:E_1\to\mathbb P^1$. The only allowable poles on the intermediate curve lie in $E[2\delta]$. The zero, the nonzero two-torsion, and the nonzero $\delta$-torsion have stabilizer of order $6,2,3$, respectively, so a rotation-invariant function with at most simple poles is regular at them. The remaining points form one free orbit, with $X=8$ (for instance $(2,3)$ is the sum of a two-torsion point and a $\delta$-torsion point, up to sign). The quotient function has the form $u+v/(X-8)$. The primitive support maps onto primitive $E[4\delta]$, with $12\cdot2=24$ points in four free orbits. The two signs of $\chi$ each occur on two distinct orbits, by the surjection of the units modulo $4\delta$ onto the units modulo $4$. Neither a constant nor this degree-one map can interpolate them. This proves minimality.

For either sign abbreviate $G=G_{-24}^\pm$, $G_0=G_{24}^\pm$ and $g_i(\tau)=[z^i]G(\tau+P(z))$. Then $J=CG-G_0$ has no primitive $72$-poles by (1). For $D=(x_D,0)\ne O$, $[18]\tau=D$, the expansion $y(D+[18]P(z))=54x_D^2z+O(z^3)$ gives its entire principal part
$$
 l_D\big(g_0(\tau)z^{-2}+g_1(\tau)z^{-1}\big),
 \qquad l_D=(108s_0 x_D^4)^{-1}.
$$
The family of traces $\sum_{Q\in E[2]}G(P+Q)=0$ follows from $b\mapsto b+36h$: the ternary weight is unchanged and the last dyadic character acquires $(-1)^{\operatorname{Tr}_{\mathbb F_4/\mathbb F_2}(h/b)}$. Thus $\sum_{[18]\tau=D}g_i(\tau)=0$ separately for each $D$ and $i$. Write $E^*$ for the completed Weierstrass zeta function of this model and set
$$
 A_i(P)=\sum_D l_D \sum_{[18]\tau=D}g_i(\tau)E^*(P-\tau).
$$
The zero totals make these algebraic elliptic functions: the addition formula cancels the common $E^*(P)$, and its remaining constants are the algebraic torsion values $E^*(-\tau)$. Subtracting all principal parts proves the exact identity
$$
 CG-G_0=-\partial A_0+A_1+c.                                      \tag{2}
$$
The sign of the double pole is fixed by $\partial E^*=-x$ after a common constant is removed by the same zero totals. The constant $c$ is determined at $O$ and is zero in the minus row by the nontrivial rotation type. For either row $c$ makes no contribution in positive Taylor degree.

## Two fixed primitives and the exact remaining term

On $E_1$ one has $\partial(x/y)=-1+3/y^2$. Also, as meromorphic elliptic functions,
$$
 \frac{x}{y}=\frac16\sum_{D\ne O,\ [2]D=O}x_D^{-1}\partial\log(x-x_D).
$$
At $D$ the two residues are $1/(3x_D)$; at $O$ the residues on the right sum to zero. Both sides are odd, which fixes the constant. Thus for the power-series logarithm at $O$, the fixed functions
$$
 L(P)=\frac{x([18]P)}{2s_0y([18]P)},\qquad
 B(P)=\frac1{216s_0}\sum_D x_D^{-1}
          \log\!\left(1-\frac{x_D}{x([18]P)}\right)
$$
satisfy $B(O)=0,\ \partial B=L,\ \partial^2 B=C$. Replacing $x-x_D$ by $(x-x_D)/x$ changes nothing in the sum since $\sum_Dx_D^{-1}=0$.

Let $p$ be sufficiently large inert, and take either embedding of the fixed coefficients at $p$. The indicated $A_i,G,G_0$ are integral near $O$ in an integral parameter at all such primes. With $s=1/\sqrt x$ and the sign $z=s+\cdots$, $dz=(1+s^6)^{-1/2}ds$; the logarithm and its inverse have integral coefficients through degree $p+1$ because $p\equiv5\bmod6$. The three logarithm arguments in $B$ are $1+O(z^2)$; their nonconstant coefficients through degree $p+1$ use only logarithm denominators at most $(p+1)/2$. In particular all extracted coefficients below are integral; derivatives of the rational functions are taken before their expansion. From (2) and two applications of the product rule, for the original minus row one obtains
$$
\begin{aligned}
 B_{p,24}^-(O)
   ={}&[z^{p-1}]\big(B\,\partial^2G-A_1\big)\\
     &+p\big\{(p+1)[z^{p+1}](BG)-2[z^p](B\,\partial G)+[z^p]A_0\big\}. \tag{3}
\end{aligned}
$$
Here $G=G_{-24}^-$ and $B_{p,24}^-(O)=[z^{p-1}]G_{24}^-$. In particular (3) uses both a logarithm times the second derivative of the companion and its actual lower-level simple-pole correction. A pole-order bound of two in (1) does not provide a loss of at most two powers of $p$ between the two global unit projections.

## The primitive $72$ poles of the logarithmic term

Take the Iwasawa logarithm on algebraic $p$-adic units, so that every value of the displayed $B$ at a tame mark is specified. Write $h=s_0/6$, $h^2=3$. Since $[2]Q_1=(-1,0)$, the duplication formula gives $x(Q_1)=-1+h$. If $\omega^{i(b)}\equiv b\bmod2$, the whole set of marked values is
$$
 B(T_b)=k_p\,\chi(b)\omega^{-i(b)},\qquad
 k_p=-\frac{\log_p(2+h)}{432s_0}.                                  \tag{4}
$$
Indeed $[18]T_b$ has $x$-coordinate $\omega^{i(b)}(-1+\chi(b)h)$, by rotation and the two orbit values. For $u=-1+h$, put $r=(u+\omega)/(u+\omega^2)$. Then $r+r^{-1}=-h$ by $u^2+2u-2=0$, and $r^4-r^2+1=0$, so $\log_p r=0$. Thus the two logarithms with numerators $u+\omega,u+\omega^2$ agree. Using $(u+1)^2/(u^2-u+1)=2+h$ gives (4) on the first orbit. The other orbit replaces $h$ by $-h$, hence inverts $2+h$. Rotation of $u$ by $\omega^i$ multiplies the indicated linear combination of logarithms by $\omega^{-i}$. The fixed Pell unit $2+h$ has infinite order, so $k_p\ne0$ at every $p>3$. This assertion concerns the full logarithm.

For the minus row set $\upsilon(b)=w(b)^{-1}\omega^{-i(b)}$. At every original pole, in its invariant local coordinate $t$, the full Laurent part of $B\,\partial^2G$ is
$$
 2k_p\upsilon(b)t^{-3}+2w'(b)^{-1}L(T_b)t^{-2}+w(b)^{-1}t^{-1}.     \tag{5}
$$
This follows by multiplying $2w'(b)^{-1}t^{-3}+O(1)$ by the Taylor expansion of $B$. In particular the cubic-pole row equals the principal part of $k_p\partial^2G_\upsilon$, where $G_\upsilon=\sum_b^*\upsilon(b)E^*(P-T_b)$. Concretely $\upsilon=\mu(\delta/(b))_3^{-1}(-8/Nb)$, the native positive row of the sextic parameter $8/3$ (a sixth root is $\sqrt{-2}\,\delta^{-1/3}$). Its three-isogenous curve $E_{-72}$ has nontorsion point $(6,12)$: doubling gives $x=33/4$, which precludes torsion by Nagell–Lutz. Thus the principal contribution to the coefficient in (3) is
$$
 k_p\,p(p+1)[z^{p+1}]G_\upsilon.
$$
There are two further pole orders in (5). For example write $V_1=\sum_b^* w'(b)^{-1}L(T_b)E^*(P-T_b)$. Its weights sum to zero, since $L(T_b)$ depends only on $b\bmod4$ and the ternary primitive character cancels on each dyadic class. The difference
$$
 B\,\partial^2G - k_p\,\partial^2G_\upsilon + 2\partial V_1 -G_0
$$
is analytic at **every** primitive $72$ mark. It still contains the logarithms at the lower $36$ marks. In particular the simple-pole coefficient in (5) returns precisely the original rank-two row. Removing all three pole orders in (3) removes that same row from the left, so pole subtraction on its own does not turn $k_p\ne0$ into horizontal nonvanishing.

One can check that the simple residues in (2) are genuinely present even on the primitive four-orbits. Work over $\mathbb F_{71}[\omega]$. Use the native top-normalized points $P_8=(272270,61918+123836\omega)$ and $P_9=(86756,331103+304295\omega)$ reduced modulo $71$, so $[4]P_8=(-1,0)$ and $[-3-6\omega]P_9=(0,1)$. The generator $P_8-P_9$ gives a primitive $72$ labeling; changing it by a unit of $\mathcal O/72$ only permutes the four-orbits and multiplies the rows by units. With $Q=2P_8$ the following are the two coefficients $g_1^+(\tau),g_1^-(\tau)$.

| $\tau$ | $\tau$ coordinates | $g_1^+$ | $g_1^-$ |
|---|---|---:|---:|
| $Q$ | $(27,36+\omega)$ | $25$ | $42$ |
| $[\delta]Q$ | $(42,65)$ | $33+66\omega$ | $70+69\omega$ |

For an exact reproduction, sum $-w'(b)^{\pm1}x(\tau+[b](P_8-P_9))$ for $b=u+v\omega$, $0\le u,v<72$, omitting the rows with $\gcd(u^2-uv+v^2,6)>1$. Use $[\omega](x,y)=(\omega x,y)$. Choose $i$ with $b\equiv\omega^i\bmod2$, $\epsilon\in\mu_6$ with $b\equiv\epsilon\bmod3$, and write $\epsilon^{-1}b\equiv1+3A+3B'\omega\bmod9$. Then $w'(b)=\mathrm{sgn}(u+v\bmod3)\,\omega^{i-B'}(8/Nb)$, with signs $+,-$ at $1,2\bmod3$. This is the [native cubic calibration](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md) and the changed quadratic factor of the companion. The sum has $2592$ terms. A common additive constant in $\partial E^*$ disappears because the weights sum to zero. The table checks nonvanishing of fixed algebraic residues; it makes no assertion about the valuation of (3) as $p$ varies.
