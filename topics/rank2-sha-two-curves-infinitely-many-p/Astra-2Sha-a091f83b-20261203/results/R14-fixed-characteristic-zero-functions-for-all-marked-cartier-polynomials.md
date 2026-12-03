# R14：全部固定阶原标记 Cartier 多项式的特征零提升

**已证明（中间结论）。** 2026-12-03。连同全纯项和原点纤维的固定函数构造；后续随素数变化的算子尚无无穷非消失结论。

Let $f=(d\log R_*)/\omega$ on the fixed $E:y^2=x^3-x$, with actual residual integers $r_T$ and nonzero marked support inside $E[M]$. Write $G=E^\natural$ for the universal additive extension in the rational zeta chart $u$ above $E-\{O\}$. Its multiplication uses the rational slope $c(X,Y)=\zeta(X+Y)-\zeta(X)-\zeta(Y)$. The fiber chart at $O$ is $v=u-1/t$ with $t=-x/y$. The differential $\omega$ below is pulled back from $E$. The fixed horizontal invariant vector field is $\mathcal D=D-x\,\partial_u$, $D=\omega^{-1}d$. The canonical lift of a marked torsion point has coordinate $u_T=E_1^*(T)$, algebraic in the fixed frame. Choose $b=1+M>1$.

For each fixed $a\ge0$ there is a unique rational function $F_a$ on $G$ of fiber degree at most $a$, over a fixed number field containing the marking, satisfying the following conditions:
* It is regular on $G$ away from the marked fibers. Its poles there are at most simple in the base parameter, with the full residual polynomial of $F_a\omega$ equal to $r_T(u-u_T)^a$.
* Its finite trace under multiplication on the entire additive extension satisfies
$
                   [b^\natural]_*(F_a\omega)=b^{-a}F_a\omega .
$
Here and below the trace of $F\omega$ is the sum of the values at its $b^2$ preimages divided by $b$, in the invariant frame. The covering is finite étale where $b$ is a unit. There is no exceptional fiber at $O$.

For all sufficiently large good inert $p$ (depending on $a$), these same fixed functions have a concrete Cartier description. Write $q=p^2$, $A_l(Z)=\zeta(lZ)-l\zeta(Z)$, and let $g$ be the $p$th root of the reduction of $A_p$ on $E_{\mathbf F_p}$. Then
$
   \overline{F_a}=\sum_{j=0}^a\binom aj C_j u^{a-j},\qquad
                C_j=\mathscr C(g^j f\omega)/\omega .                        \tag{1}
$
In particular *all* regular and holomorphic additions in these coefficient functions are included. The equality extends to the chart at $O$. The families satisfy $\partial_u F_a=a F_{a-1}$ for $a\ge1$, and $F_0=f$. Differentiation of (1) proves the recursive identity over the characteristic-zero field by reduction at infinitely many places.

## The exact primitive of the invariant differential on the special fiber

Write $a_p\in\mathbf F_p^\times$ for $\mathscr C(x\omega)/\omega$, the explicit nonzero binomial coefficient of R10. On the good special fiber, $[p]$ on $G$ kills its additive kernel and descends to a group map $j:E\to G$ by fppf descent along the additive torsor. Since the differential of $[p]$ is zero and the projection is smooth, $dj=0$. Over the perfect residue field this factors through the relative Frobenius $F$ of $E$; this follows locally from the kernel of the field derivation being precisely the $p$th powers and normality, or the universal property of relative Frobenius for a smooth curve. In our model $F^2=[-p]$. In the zeta chart $[p](Z,u)=([p]Z,pu+A_p(Z))$. Thus after composing the descended factor with group negation there is an everywhere regular homomorphism
$
                    \kappa:E\longrightarrow G,\qquad
                        Z\longmapsto(FZ,-g(Z)),\quad g^p=\bar A_p .
$
The rational functions $A_p$ specialize on the affine generic point by the smooth addition law; $[p]Z$ there is away from $O$. The fiber chart at $O$ now implies $g=-t^{-p}+B(t)$ with $B$ regular. For every nonzero prime-to-$p$ torsion $T$, uniqueness of the prime-to-$p$ torsion lift above $FT$ implies $g(T)=-u_T^p$: Frobenius of the lift of $T$ and $\kappa(T)$ have the same projection and both are prime-to-$p$ torsion. In the integral group model the lift is integral, as follows by lifting any point and dividing the discrepancy of its torsion multiple by its prime-to-$p$ order.

The differential $dg$ is regular since the only pole has principal part $-t^{-p}$. Thus $dg=c\omega$. The function is odd by the negation identity; hence $B(0)=0,\ B'(0)=c$. The differential $gx\omega$ has just one possible pole. Its residue at $O$ is $-[t^{p-1}](x\omega/dt)+c=-a_p+c$, using the leading coefficient one of $t^2x\omega/dt$ and the Cartier expression for $a_p$. Its sum of residues is zero, so
$
                              Dg=a_p .                                    \tag{2}
$
Also $g(bX)=b\,g(X)-A_b(X)^p$ because $\kappa$ is a group homomorphism and $A_b$ is over the prime field.

Let $T_1=D^p/p$ be the integral operator of [the integral double-Frobenius identity](R13-integral-double-frobenius-operators-on-the-original-derivation.md); the subscript distinguishes it from a marked point $T$. Commutation with $D$ and (2) show $T_1g=w^p$ for a rational $w$. Lift $g$ integrally with pole at most $p$ at $O$, possible using the ordinary Weierstrass monomials $x^i,yx^i$ as a basis of this Riemann–Roch space. Then $T_1g$ has no pole away from $O$ and pole order at most $2p$ there; the integral coefficients after division by $p$ follow from the invariant-operator lemma, and the pole-order bound persists under reduction. Hence $w=c_0+c_1x$. The CM action gives $g(iZ)=i g(Z)$, either from $A_p(iZ)=-iA_p(Z)$ or the above formula for $\kappa$. Consequently $T_1g(iZ)=-T_1g(Z)$, killing $c_0$. By $T_1^p=D,\ T_1(h^p)=-(Dh)^p$ and $D^{p-1}x=-a_p$, one gets $a_p=T_1^p g=(-c_1a_p)^p$. Thus
$
                              T_1g=-x^p .                                 \tag{3}
$

## Construction, including the origin and the holomorphic coefficient

Fix $a<p$. At a marked $T$, the logarithmic differential $f\omega$ has at most a simple pole and $\mathscr C$ carries its residue multiplied by $g(T)^j$ to the $p$th root. The resulting residues are $r_T(-u_T)^j$. At $O$, consistently substituting $u=v+1/t$ into (1) rewrites its polynomial of differentials as
$
 \sum_{j=0}^a\binom aj v^{a-j}\,
                 \mathscr C((g+t^{-p})^j f\omega).
$
This follows from $\mathscr C(h^p\alpha)=h\,\mathscr C(\alpha)$. Every form inside Cartier here is regular at $O$, since $f$ is regular there and $g+t^{-p}$ is regular. Thus the *entire* polynomial (1) satisfies the asserted pole restrictions, including its constant in the integral chart $v$.

Next $[b]_*(f\omega)=f\omega$: the norm of $R_*$ has the same divisor since $[b]T=T$ on all the original markings, and the quotient is constant. To check the trace on (1), write the target fiber variable $V$ and the preimage fiber variable $(V-A_b(X))/b$ above $bX=Y$. Viewing $V$ as a polynomial parameter, use the Cartier projection formula, its commutation with finite separable trace, and $bg(X)-A_b(X)^p=g(Y)$. In detail, collecting powers of $V$ amounts to first taking Cartier coefficientwise in the polynomial in $V^p$:
$
 [b^\natural]_*\left(\sum_j\binom aj C_j u^{a-j}\omega\right)
  =b^{-a}\mathscr C\!\left((V^p+g(Y))^a[b]_*(f\omega)\right)
  =b^{-a}\sum_j\binom aj C_j(Y)V^{a-j}\omega(Y).
$
For the trace-commutation used here one may compute in a local parameter after an étale base change splitting the finite fibers; Cartier is functorial on étale maps and additive under the resulting sum. The factors $b^{-a}$ from the fiber substitution and $b^{-1}$ inside $[b]_*$ are both included.

In either characteristic zero or characteristic $p>a$, any global regular function on $G$ of fiber degree at most $a$ is constant. Indeed use affine fiber coordinates $u_i$ with differences $d_{ij}$ representing the nonzero universal extension class in $H^1(E,\mathcal O_E)$. The class remains nonzero away from finitely many primes by the fixed integral model. For a regular function of degree $m>0$, the top coefficient glues to a constant $c\ne0$; comparing the next coefficients represents $m c d_{ij}$ as a coboundary. This is impossible when $m$ is nonzero in the field. Thus the difference of any two candidate solutions with the same marked residual polynomials is constant; multiplication has trace eigenvalue $b$ on constant multiples of $\omega$. Unless $b^{a+1}=1$ in the field, this fixes that constant as well. Only finitely many $p$ are excluded.

For clarity, the existence over characteristic zero uses one fixed finite linear problem. The fiber-polynomial functions of degree $\le a$ form a rank-$a+1$ vector bundle on the proper $E$ by the affine translation transition rules. Twist it by $\mathcal O_E(\sum_T [T])$. Its section space is finite dimensional, and its sections specialize to the full space on all but finitely many fibers by coherent cohomology and base change (equivalently choose algebraic coordinates, clear denominators in the transition equations and discard the finitely many rank-changing primes). Taking marked residues is a fixed linear map to the degree-$\le a$ polynomials on the finite set of fibers. Trace by $b^\natural$ preserves the section space, since it sends every marked fiber to itself and is finite étale. All data and right hand sides are over a number field, including the $u_T$. After inverting finitely many primes, these conditions give a single matrix equation over its integers. There are solutions in algebraic residue fields over every remaining good inert rational prime by (1). If the characteristic-zero linear system were inconsistent the ranks of its matrix and augmented matrix would differ, and the same would hold after reduction at all but finitely many primes by nonzero minors. Thus a characteristic-zero solution exists over the number field. The uniqueness just proved identifies its reductions with (1).

## The order-$a$ part of the normalized derivations on the genuine marking

For the operators $U_a=T_1^{p-1}D^{p-1-a}$ of [the integral double-Frobenius identity](R13-integral-double-frobenius-operators-on-the-original-derivation.md), define the Frobenius-semilinear substitution
$
           \iota\!\left(\sum h_j(X)u^j\right)=\sum h_j(X)^p(-g(X))^j .
$
For fiber degree $<p$,
$
                 T_1\iota(G_0)=\iota(-\mathcal D G_0).
$
Indeed on $h^p$ the action is $-(Dh)^p$, and on $-g$ it is $x^p$ by (3). The intermediate terms of the product rule vanish when one factor is a $p$th power. For polynomials in $-g$ of degree $<p$, $Dg=a_p$ makes all cross terms requiring $p$ total differentiations vanish. These observations prove the identity on every monomial. The substitution is $\kappa^*$ after Frobenius on the coefficients.

To express the preceding derivatives, put $z=g/a_p,\ Dz=1$. At an ordinary point $P$ in this calculation (meaning off the poles), Leibniz gives $D^{p-1}((z-z(P))^a f)(P)=(-1)^a a!D^{p-1-a} f(P)$. The Cartier rule $D^{p-1}h=-(\mathscr C(h\omega)/\omega)^p$, followed by expansion of the power, now gives
$
 D^{p-1-a}f=\frac{(-1)^{a+1}}{a!\,a_p^a}\iota(\overline{F_a}),\qquad
 U_af=\frac{(-1)^{a+1}}{a!\,a_p^a}
                    \iota(\mathcal D^{p-1}\overline{F_a}).                \tag{4}
$
These are identities of rational functions and carry the whole residual divisor. Although the functions $F_a$ live in characteristic zero, the operations following them in (4) depend on $p$. In particular (4) alone gives no nonvanishing of an original moment.

