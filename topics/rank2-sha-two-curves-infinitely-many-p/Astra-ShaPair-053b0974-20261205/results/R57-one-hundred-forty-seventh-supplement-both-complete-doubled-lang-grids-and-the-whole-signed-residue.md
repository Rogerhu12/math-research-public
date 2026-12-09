# Both complete doubled Lang grids give the same collision-free Miller coordinate

**已证明的中间结论；两个原目标均未完成。**

Work on the original ray $q=a^2+b^2,\ q\equiv13\bmod24,\ (73/q)=-1$, with the primary $\pi=a+bi$, the chosen Gaussian embedding $I=i\bmod\mathfrak q$, and the fixed good-prime exclusions of R57.126, R57.128 and R57.134. Retain the dyadic choice $\pi\equiv3+2i\bmod8$ on the subray where it was imposed. The statements below use no additional choice of an odd Frobenius digit. Omit the fixed primes where a stated constant or one of the fixed distinct marked points degenerates. Let $d=219$, $E:y^2=x^3-d^2x$, $D=iP$, $S=Q+D,\ S'=Q-D$, $P=(-144,1980), Q=(507,10296)$. Write $N=\#E(k)=q+1+2a$, $k=\mathbf F_q$, $\Phi=-\pi$ on this twist, and use the orientation of R57.128:

$$

 Y=\rho_S/\rho_{S'},\qquad C_q^N=Y^{2b}.

$$

Here $\rho_T$ is the leading coefficient at $T$ of the monic function $F_+$ with divisor $\sum_{A\in E(k)}[A]-N[O]$, using the translated parameter $-x/y$. The untwisted curve $E_1:y^2=x^3-x$ has the two complete Lang groups $E_1^+,E_1^-$ of R57.134. After twisting, $E_1^-$ corresponds to $E(k)$ and $E_1^+$ to $\ker(1+\Phi)$. Use the letter $B$ for an abscissa coordinate, to distinguish it from $b=\operatorname{Im}\pi$.

For each sign, $P_\pm(B)$ is the monic polynomial with one root $x(V)^2$ for each free $\mu_4$-orbit in $2E_1^\pm$. These are the complete polynomials of R57.136. Define the two fixed marks and the fixed rational function

$$

 B_S=(x(S)/d)^2,\qquad B_{S'}=(x(S')/d)^2,\qquad
 f(B)=\frac{B-B_S}{B-B_{S'}} .

$$

In particular these two marks are evaluated before doubling. Neither is a root of either polynomial. In the entire finite multiplicative group,

$$

 Y=\left(\frac{P_-(B_S)}{P_-(B_{S'})}\right)^4
   =\left(\frac{P_+(B_{S'})}{P_+(B_S)}\right)^4.                 \tag{1}

$$

This uses ordinary values in both signs, including when the original three doubled points of R57.136 met a whole-grid divisor.

## The old elliptic pencil and the common nonzero two-torsion mark

Let $\delta=1+\pi,\ \nu=\delta/2,\ m=N/4$. The integer $m$ is odd: on the primary ray $a\equiv3\bmod4$ and $q\equiv5\bmod8$, hence $N\equiv4\bmod8$. On the reduced curve $\delta=1-\Phi$, and $\ker\nu=2E(k)$: the latter group is contained in the kernel and the two orders agree, since the four two-torsion points are rational and $\nu$ is separable. For an isogeny $\alpha$ whose geometric kernel has sum zero use the monic $F_\alpha$ with divisor $\alpha^*[O]-\deg(\alpha)[O]$. We use these functions for $\delta,\nu,[2]$ in characteristic zero and in the chosen residue field, where they are all separable. Monic refers to initial coefficient one at $O$ in $-x/y$.

Put $z=-x/y,\ t=y/x,\ \gamma=1+i,\ \lambda=\delta/\gamma$. The collision-free characteristic-zero function $V_\delta=F_\delta/(z\circ[\delta])$ has

$$

 \operatorname{div}V_\delta
 =\delta^*\big([T_+]+[T_-]-[T_0]\big)-N[O],
 \qquad T_{\pm}=(\pm d,0),\quad T_0=(0,0).                        \tag{2}

$$

At reduction $V_\delta(T)=\rho_T/d\delta$ for $T=S,S'$, where $d\delta$ denotes the tangent scalar of $[\delta]$, not the product of the integer $d$ with $\delta$. It is one in the residue field. Indeed at a nonzero kernel point both factors being divided have order one, and the translated tangent parameter gives this formula directly. The good characteristic-zero representative gives these same reductions; the kernel is finite étale and the monic normalization has no vertical zero or pole. For example, $F_\delta$ is $-y$ times the monic product of abscissa factors from the other opposite pairs, since the whole two-torsion is in its kernel.

Equation (2) has an interpretation on the actual old elliptic pencil with coordinate $t$ and pole divisor $[O]+[T_0]$. The three pullbacks by $\gamma$ of $O,T_0,\{T_+,T_-\}$ are respectively the pole fibre, the zero fibre $\{T_+,T_-\}$, and the ramification points $[2]^{-1}T_0$. The ramification follows either from the involution $T_0-X$ or from $dt/\omega=x+d^2/x$, $\omega=dx/(2y)$. The addition chord from $X$ to $iX$ has slope $(1-i)t(X)/2$, giving

$$

 x(\gamma X)=-i\,t(X)^2/2,\qquad
 t(\gamma X)=(1-i)\,\frac{(dt/\omega)(X)}{2t(X)} .

$$

Thus $\delta^*[O]$ is the pullback by $\lambda$ of the literal pole fibre of the R57.93 old pencil on its square elliptic axis. Keeping all three translates in (2) is important.

The ordinary two-descent criterion gives $D\in2E(k)$: its three abscissa differences are $144,-75,363$, all nonzero squares on this ray. For $Q$ they are $507,288,726$, with square classes $+,-,-$. Here $(3/q)=1,\ (2/q)=-1,\ (-1/q)=1$. In particular $Q\notin2E(k)$. Both $Q,D$ are in $\gamma E(k)$: their nonzero abscissas are squares. To check the latter criterion on this model, $x(\gamma X)=-i\,t(X)^2/2$ and $-i/2$ is a square for $q=5\bmod8$. Conversely for a nonzero target abscissa choose such a $t$; the second displayed formula recovers $x(X)$ from $t(X)=t$ and $t(\gamma X)$, and then $y(X)=tx(X)$. Equivalently this is the index-two isogeny descent map given by the abscissa square class.

It follows that $S,S'\in\gamma E(k)$, neither lies in $2E(k)$, and $\nu S=\nu S'$, since $S-S'=2D$. Their common image lies in $E[2]$, is nonzero, and is killed by $\gamma$: if $S=\gamma V$ then $\gamma\nu S=i\delta V=O$. Hence $\nu S=\nu S'=T_0$. The monic distribution formula and $F_{[2]}=-y$ yield the actual global identity

$$

 F_\delta(X)=\nu^3 F_{[2]}(\nu X)\,F_\nu(X)^4,\qquad
 V_\delta(X)=\nu^3\,\{y\, (t\circ[2])\}(\nu X)\, F_\nu(X)^4.       \tag{3}

$$

The first equality follows from its divisor and the leading term at the origin: $F_{[2]}(\nu X)$ has leading coefficient $\nu^{-3}$. In the braces in (3) the value at $T_0$ is $d^2/2$. Indeed $y(T_0+X)=-d^2z(X)+\cdots$, and $t(2X)=-(2z(X))^{-1}+\cdots$. The same nonzero factors therefore cancel in $V_\delta(S)/V_\delta(S')$. The odd kernel of $\nu$ has only free $\mu_4$-orbits away from $O$; its opposite-pair abscissa polynomial is $F_\nu$. Under the twist it equals a constant times $P_-((x/d)^2)$. This proves the first reading in (1). The two marked values avoid its roots since neither marked point is in $2E(k)$. They avoid the $P_+$ roots as well, since a point in both opposite Lang groups is two-torsion, and $\pm,\,\pm i$ preserve each group.

## An exact evaluation over both complete grids

Let $U=x(Y_0)$ denote the raw untwisted abscissa in $\mathbf P^1(k)$. Every such abscissa away from the branch locus has both ordinates in exactly one of the two Lang groups. Doubling and quotienting by $\mu_4$ gives

$$

 B(U)=x(2Y_0)^2=\frac{(U^2+1)^4}{16U^2(U^2-1)^2}.

$$

A free orbit in either doubled group has eight rational raw abscissas: take its four points, all four preimages under doubling in their Lang group, then identify opposite points. The fibre at $B=\infty$ comprises $0,\pm1,\infty$, and the one at $B=0$ comprises $\pm I$; the latter corresponds to the unique short nonzero orbit $T_0\in2E_1^+$. These account for every raw abscissa, using the actual disjointness of the free orbits in R57.134.

For $z=x(S)/d$ or $x(S')/d$, set

$$

 G_z(U)=(U^2+1)^4-16 z^2 U^2(U^2-1)^2.

$$

Its eight simple roots all satisfy $U^q=-1/U$. Indeed after twisting they are the scaled abscissas of the halves of the four $\mu_4$-translates of the indicated mark on $E_d$. For each such half $A$, $\Phi A-A=-\nu(2A)=T_0$. Translation by $T_0$ carries the abscissa to $-d^2/x(A)$, proving the formula. The simplicity and lack of zeros in the denominators follow from the fixed nondegeneracy of the marks. We get

$$

 \prod_{u\in k} G_z(u)
  =\prod_{G_z(\alpha)=0}(\alpha^q-\alpha)
  =G_z(I)G_z(-I)=2^{12}z^4.

$$

Here the eight sign factors cancel, the product of roots is one, and $G_z(\pm I)=64z^2$. Taking the ratio for $S,S'$ gives $(B_S/B_{S'})^2$. This is exactly the contribution $f(0)^2$ at the short fibre; the four poles of $B(U)$ give $f(\infty)^4=1$. Writing $R_\pm=P_\pm(B_S)/P_\pm(B_{S'})$ therefore gives $(R_+R_-)^8=1$. Since $q=5\bmod8$, $R_+R_-\in\mu_4(k)$. Raising to the fourth power gives the second reading in (1), including its orientation. One can use the unscaled polynomial identity at each root without any choice of a half or square root in $k^\times$.


## The six source zeros and poles on exactly the same full domain

On a free orbit $B=Z^2$ use the fixed old function

$$

 J(B)=G(w(Z))G(w(-Z)),\quad w(Z)=-Z/(Z-1),\quad
 G(w)=\frac{49-121w}{25-169w}
       \frac{(25+187w)^2-104^2w}{(97+187w)^2-40^2w}.

$$

It is independent of the chosen $Z$. It retains all six zeros and poles of the old single-abscissa factor in R57.136. The original selected product is $B_*=s_0\prod_{\rm sel}J(B)$, where $s_0=-35/97$ is the nonzero short orbit. The selected free orbits are those from $\mathcal K_+$ and $\mathcal K_-$ together, using the actual colour $\mathbf k$. The old function also has an exact evaluation on the two *complete* grids:

$$

           \prod_{P_+(B)P_-(B)=0}J(B)=-\frac1{s_0\,G(-1)},
 \qquad G(-1)=\frac{17^2\cdot109}{97^2}.                             \tag{4}

$$

This evaluation includes the original signs before taking any even power.

To prove (4), use the raw conic coordinate $z$ of R57.126 and its involution $v:z\mapsto-2/z$. On $k^\times$ it has no fixed point. Put $s=z-2/z$; write $\zeta=(-1+\sqrt{-3})/2$. The pullback to this torus of the old rational function is

$$

 R(s)=\frac{f_k(z)}{f_0(z)}
      \frac{f_i(\zeta^2z)}{f_0(\zeta^2z)}
      \frac{f_j(\zeta z)}{f_0(\zeta z)}
 =\frac{(1+3s)(3s^2-21s+55)}{(1-3s)(9s^2+3s+55)}.

$$

Every factor used on a rational line is a unit because $(-219/q)=-1$. The map $z\mapsto-z$ commutes with $v$ and induces $s\mapsto-s$ on its orbit set. It inverts the first ratio. Thus its product over the $v$-orbits cancels, including any fixed value $s=0$, where that ratio is one. The last two ratios are interchanged by $v$, so their product over the orbits is exactly the product of $f_i/f_0$ over all $k^\times$. In the original frames it is $3$: the two entire products in R57.126 are $-73/6$ and $-73/18$. This last argument pays the sign of the half-orbit product. At the two other lines of the raw conic the parameter $s$ has a pole, and the value of the rational function is $-1/3$. The involution interchanges these lines (in the $V=1$ frame their $W$'s are opposite). They give one further $v$-orbit. Thus the product on the entire quotient of the rational projective line by $v$ is $-1$.

Identify this raw line with the actual $U$-line via R57.134. On a free $B$-fibre, translation by $T_-$ gives $v$, with no rational fixed point, so there are four orbits. For a fixed representative $Z$ of a sign-pair, translation by $T_0$ gives the two coordinates $c,-c$, $c^2=w(Z)$, and their values multiply to $G(w(Z))$. Applying this to $Z$ and $-Z$ gives the factor $J(B)$ exactly once. No replacement of an unselected label is involved: (4) is an evaluation of the same rational function on the full domain. At the $B=0$ fibre the two raw lines give the single factor $s_0$. At the $B=\infty$ fibre with raw $U=0,\pm1,\infty$, the values of $U'=U+2/(U+1)$ on the two orbits are $2,\infty$; thus $c=-I(U'-1)/(U'-3)$ takes the values $I,-I$. The product there is $G(-1)$. Dividing these two contributions from $-1$ gives (4). None of the individual nonshort values in (4) has a zero or pole: the preceding covering realizes it pointwise as a product of nonzero original column ratios.

## The remaining two signed products

For every $B$ in the union of the two complete monic root sets, define $\epsilon_c(B)=1$ when the orbit is selected and $-1$ otherwise. This is well defined even on the nonselected orbits: translations generating the fibre and the action of $\iota$ preserve the predicate $h=\mathbf k$. Let $\epsilon_L(B)=1$ at the roots of $P_+$, and $-1$ at the roots of $P_-$. Equations (1) and (4) imply the following exact equality in $k^\times$:

$$

 \left(\frac{\mathcal B_q}{C_q^{12}}\right)^N
   =\left(\frac{3395}{31501}\right)^{48N}
      \left[
       \prod_{P_+(B)P_-(B)=0} J(B)^{N\epsilon_c(B)}
                                  f(B)^{b\epsilon_L(B)}
      \right]^{48}.                                                   \tag{5}

$$

Indeed $\mathcal B_q=B_*^{96}$ and $C_q^N=R_-^{8b}$, so the left side is $(B_*^N/R_-^b)^{96}$. The first signed product inside the brackets, without the exponent $N$, is $(B_*/s_0)^2/\prod J$, while the second without $b$ is $R_+/R_-$. The missing factor from the latter is in $\mu_4$ by the full resultant, and the power $48$ removes it. Finally $s_0^2\prod J=-s_0/G(-1)=3395/31501$. This calculation uses both entire Lang groups and all complementary-colour orbits. On a generic study projection the coefficient $b/N$ is also $(\pi-1)/(2i(\pi+1))$ modulo the study modulus when $q\equiv1$ there and $N$ is a unit.

For example at $(q,I)=(157,28),(2293,600),(2437,398),(3037,281)$ the degrees of $P_-$ are $11,146,146,191$, and its two ordinary values are $(41,23),(1181,1411),(1426,448),(880,1653)$. The fourth powers of their ratios give the original $Y$'s $130,556,602,2708$. Formula (5) removes the unweighted part as a single fixed rational phase. Its remaining product uses two different actual signs on the same abscissas. A proof that the complete signed product has the restricted fixed-phase form of R57.146, or an independent nonvanishing of the original product, remains necessary.


## Reproduction and source scope

The exact [r147-both-complete-grids-and-the-signed-residue.mjs](../scripts/r147-both-complete-grids-and-the-signed-residue.mjs) reconstructs the norm-$q$ Hamilton kernels of the true colour, enumerates both complete doubled Lang grids, checks all eight raw lifts of every free orbit, and verifies (1), (4), (5). Its four input tuples and expected original Miller values are in the script; the latter are the already registered R57.126 finite checks. The script reconstructs the colour and grids independently of those expected scalar values. The root executed it in the JavaScript runtime at 2026-12-09 01:20:01 UTC; all assertions passed. No generated grid or output data file is retained. These finite checks verify the implementation of the displayed identities; their proof on the entire ray is given above.

The fixed factor in (5) is an allowed phase in [R57.146](R57-one-hundred-forty-sixth-supplement-fixed-multiplicative-phases-and-fixed-abelian-frobenius-data.md). The two signed factors together must still be controlled. In particular the Lang-signed factor already contains the original mixed Kummer value $Y$; it is not merely a point-count coefficient of a fixed pure abelian representation.
