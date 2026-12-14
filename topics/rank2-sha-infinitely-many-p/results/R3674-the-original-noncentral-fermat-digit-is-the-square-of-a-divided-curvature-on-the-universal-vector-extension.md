# R3674 — The original noncentral Fermat digit is the square of a divided curvature on the universal vector extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-noncentral-fermat-digit-is-the-square-of-a-divided-curvature-on-the-universal-vector-extension.md)。以下保留全部证明正文。

# The original noncentral Fermat digit is the square of a divided curvature on the universal vector extension

For the original fixed rank-two Fermat markings $q=19,37$, the noncentral test $A_{q,p}$ at each sufficiently large inert $p$ is the value of an operator on a single characteristic-zero rank-three connection. Write $E:y^2=4x^3-g_3$, $\omega_E=dx/y$, $D=d/\omega_E$, $u=-2x/y$, $L=1/u$, and $w^3=0$. On the fixed affine opens on which the displayed coefficients are regular set
$$
             \nabla_D=D+w k,\qquad k=-x-DL.
$$
The coefficient $k$ is regular at $O$ since $L=z^{-1}+O(z^5)$ for the algebraic invariant logarithm $z$. The global group behind this description is the universal vector extension of $E$.

For $p\equiv5\bmod6$ let $b=[t^{p+1}](1-g_3 t^6/4)^{-1/2}$, $t=x^{-1/2}$ in the local ring as in the [simple-pole Cartier formula](../notes/2026-12-14-a-cartier-differential-with-only-simple-poles-on-the-fixed-old-conductor-for-the-original-noncentral-fermat-digit.md). Write a bar for reduction when necessary. The integral operator
$$
                   U=(\nabla_D^p-bw)/p
$$
acts on the fixed old section $s_\nu$ below. The original test is
$$
          2\overline{C_{\eta;0,0} A_{q,p}}=[w^2](\bar U^2s_\nu)(O).
                                                                         \tag{1}
$$
Its two restricted powers on the full three-component module satisfy
$$
                     \bar U^p=\nabla_D,\qquad
                     \bar U^{p^2}=\bar b\,w.                            \tag{2}
$$
The section $s_\nu$ generates a single Jordan block of exact length $3p^2$ for $\bar U$. Even the scalar readings with the same fixed functional on the right of (1) have Hankel rank exceeding $2p^2$ for all sufficiently large $p$. In this entire orbit there is just one possibly nonzero entry of the full tame weight of (1), namely its displayed second entry. This determines precisely the geometric operator one must control, as well as the extent to which its other nonzero readings can be used.

For the earlier scalar ordinary divided curvature and its Cartier residue at the different split curve see the [ordinary rational-function calculation](../notes/2026-12-14-one-residue-of-the-divided-p-curvature-on-the-original-rational-function-and-an-explicit-polynomial-primitive-gives-the-native-ordinary-digit.md). The height-two congruence for the elliptic quotient of (2) is in [Katz, Divisibilities, congruences, and Cartier duality, (2.4), (2.5.3) and §IV](https://web.math.princeton.edu/~nmk/old/divcongCartier.pdf). Here the vertical invariant vector and its divided power are needed before specializing to the true old vector and the third component.

## The fixed section and the coefficient

Use the three rational functions $F_{\alpha,0},F_{\alpha,1},F_{\alpha,2}$ of the preceding Cartier calculation, with the primitive finite coefficient $c_\alpha(R)$ for $\alpha=\nu,\eta=\nu^{-1}$. Set
$$
                  s_\alpha=e^{wL}(F_{\alpha,0}+wF_{\alpha,1}
                                      +w^2F_{\alpha,2})\pmod{w^3}.
$$
The meromorphic old Poincaré section truncated in its second logarithmic variable is
$$
          G_\alpha(z,w)\equiv e^{w(\zeta(z)-L)}s_\alpha(z,w)
                       \pmod{w^3}.
$$
Both $s_\alpha$ are regular at $O$: in each translated summand $L+k_R$ is regular, with $k_R=\zeta(z+R)-\zeta(z)-\bar R/A$. The scalar $\zeta-L$ vanishes at $O$, has derivative $k$ in the algebraic differential, and the degree-zero component of $s_\alpha(O)$ is $C_{\alpha;0,0}$. It follows, in characteristic zero, that for every $n\ge0$ and $0\le j\le2$,
$$
                 n!C_{\alpha;n,j}=[w^j](\nabla_D^n s_\alpha)(O).
                                                                         \tag{3}
$$
The regularization at $O$ and the choice of the algebraic differential fix the evaluation functional.

On the good characteristic-$p$ fiber, $D^p=0$ by supersingularity. The preceding Cartier calculation gives $D^{p-1}x=-\bar b$. The characteristic-$p$ identity $(D+f)^p=D^p+D^{p-1}f+f^p$ for a derivation and a multiplication operator in a commutative algebra gives $\nabla_D^p=\bar b\,w$: the term with $DL$ has $D^pL=0$, and $w^p=0$. Thus $U$ preserves the integral local rings on which this frame is defined. It descends to an additive linear operator on their reductions. Choosing a different lift of $\bar b$ changes $\bar U$ by a constant multiple of $w$.

For an exact check of (1), let $d=(p-1)!$, $e=(2p)!/(2p^2)$ and let $n_\alpha=[w](U s_\alpha)(O)$. Then
$$
 C_{\nu;p,1}=n_\nu/d,\qquad
 C_{\eta;p,1}=(b C_{\eta;0,0}+pn_\eta)/(pd),\qquad
 C_{\nu;2p,2}=b n_\nu/(pe)+[w^2](U^2s_\nu)(O)/(2e).
$$
These use $C_{\nu;0,0}=0$ and the commuting operators $w,U$. The [two arithmetic axes](../notes/2026-12-14-a-single-integral-poincare-germ-on-both-local-directions-and-a-noncentral-critical-value-test-for-each-original-fermat-curve.md) give $n_\nu\in p\mathcal O_p$ unconditionally. Also $e/d^2=\prod_{i=1}^{p-1}(1+p/i)\equiv1\bmod p^2$, and $e\equiv1\bmod p$. Insert these identities into the actual numerator $C_{\nu;2p,2}-C_{\nu;p,1}C_{\eta;p,1}/C_{\eta;0,0}$ to obtain (1). The same formula is unchanged by adding any fixed multiple of $w$ to $\bar U$.

## Restricted powers on the group

Use the vector extension $\mathcal G$ of $E$ with vertical coordinate $v$ over the affine Weierstrass curve. Its extension law on this chart has added term $(y(P)-y(Q))/(2(x(P)-x(Q)))$, the zeta addition formula. A chart at the identity uses $v-L(P)$; the vector subgroup is additive. Equivalently this is the vector extension uniformized in characteristic zero by $z$ and a linear coordinate plus $\zeta(z)$. Its class is a nonzero generator of $H^1(E,\mathcal O_E)$, as one also sees from its simple polar term at $O$. This model and its invariant vector fields spread out after finitely many old primes. For the general algebraic universal extension and its analytic description see [Fonseca–Matthes, §2](https://doi.org/10.2140/ant.2025.19.1369).

Take its two commuting invariant derivations $X,Y$ with $X|_E=D$, $Xv=-x$, $Y=\partial_v$. On functions $e^{w(v-L)}s$, truncated modulo $w^3$, these induce $\nabla_D$ and multiplication by $w$, respectively. The restricted powers on the group in characteristic $p$ are $X^p=\bar bY$ and $Y^p=0$. Indeed both sides are derivations, agree on the function field of $E$, and on $v$ the first value is $-D^{p-1}x=\bar b$. Consequently
$$
       U_{\mathcal G}=(X^p-bY)/p,\qquad V_{\mathcal G}=Y^p/p
$$
are integral invariant distributions. One can work at the formal identity: divisibility of every value follows from the two restricted-power equalities, and then translation gives the operator on every integral regular chart. Their orders are finite, so the integral evaluations define distributions on the smooth formal group.

For an invariant distribution let $\Delta$ denote the coproduct describing its action on a product of functions. Modulo $p$ the coproduct of $\bar U_{\mathcal G}$ has the two primitive terms and reduced part
$$
 \sum_{j=1}^{p-1} \overline{\binom pj/p}\,X^j\otimes X^{p-j}.
$$
The group is commutative. Taking the $p$th power in the distribution algebra and using $X^p=\bar bY$ gives precisely the reduced coproduct of $\bar b^p\bar V_{\mathcal G}$. The difference $\bar U_{\mathcal G}^{\,p}-\bar b^p\bar V_{\mathcal G}$ is primitive, hence a tangent vector at the identity: its functional on the local ring vanishes on products in the square of the augmentation ideal. The action of $\epsilon\in\mu_6$ on the group is $(P,v)\mapsto(\epsilon P,\epsilon^{-1}v)$. On invariant tangent vectors $X,Y$ it has weights $1,-1$. Since $\epsilon^p=\epsilon^{-1}$ even for the characteristic-zero lift, the primitive difference just obtained has weight $1$. Thus it is a multiple of $X$.

Its coefficient on the elliptic quotient is one. For completeness use the integral strict coordinate $T$ with $[-p]T=-pT+T^{p^2}$. The exponential $T(z)$ for the normalized algebraic differential is $z+(p-p^{p^2})^{-1} z^{p^2}+O(z^{p^2+1})$ by that multiplication identity. On the quotient the distribution is $D^{p^2}/p^p$; applying at the identity to $T$ gives $(p^2)!/(p^p(p-p^{p^2}))\equiv1\bmod p$. Here the unit part of $(p^2)!$ reduces to $((p-1)!)^{p+1}=1$. This also follows directly from Katz's height-two congruence with $[p]T=pT-T^{p^2}$. We have proved on the group
$$
                       \bar U_{\mathcal G}^{\,p}=X+\bar b^p\bar V_{\mathcal G}.
$$
The vertical operator $Y^p/p$ is zero on the actual degree-two vertical polynomials already in characteristic zero. This gives both identities (2).

## The actual cyclic orbit and its full tame reading

All linear dimensions in what follows are over the field of constants of the special fiber. For $0\le a,h<p$, put $j=ap+h$. On the degree-zero component, (2) gives
$$
     [w^0]\bar U^j s_\nu
          =\overline{D^a(D^p/p)^h F_{\nu,0}} .
$$
At any one primitive old pole $S$, write the leading coefficient of $F_{\nu,0}$ as $r_S\ne0$ in the invariant local parameter. The pole of this function has exact order $hp+a+1$, with leading coefficient $(-1)^{hp+a}r_S(hp+a)!/p^h$, a unit. Indeed the characteristic-zero operator is $D^{hp+a}/p^h$. Its leading coefficient at $S$ is obtained by differentiating the simple principal term; all lower terms have smaller pole order. One can perform this step in an integral local parameter with normalized differential at $S$, using integrality of the iterated operators before reduction. For $h,a<p$ the unit assertion follows from the factorial valuation, even when $hp+a=p^2-1$.

The $p^2$ resulting orders are all distinct. Since $\bar U^{p^2}=\bar b w$ with $\bar b$ a unit, the next two sets of $p^2$ iterates have their first nonzero vertical components in degrees one and two respectively, with the same pole-order independence there. All $3p^2$ iterates of $s_\nu$ are therefore linearly independent, and the next iterate vanishes. This proves the exact single-block assertion.

Let $u_j=[w^2](\bar U^js_\nu)(O)$. Choose the finite positive vanishing order $a$ of the nonzero characteristic-zero function $F_{\nu,0}$ at $O$. It is independent of $p$ and is a multiple of six. For all sufficiently large study primes,
$$
          u_{2p^2+ap}=\bar b^2 D^a F_{\nu,0}(O)\ne0.
$$
At every $j\ge3p^2$ one has $u_j=0$. If $J$ is the last nonzero entry, the matrix $(u_{i+j})_{0\le i,j\le J}$ is anti-triangular with nonzero anti-diagonal, and has rank $J+1\ge 2p^2+ap+1$. In particular no system of linear transformations of bounded rank with one iterated transformation can realize this whole original scalar sequence as its matrix coefficients across these primes. This rank assertion concerns the complete sequence and allows a different geometric description of its single central tame entry.

In fact the full tame restriction of this sequence is particularly short. Before reducing, the binomial expansion of $U^j=(\nabla_D^p-bw)^j/p^j$ and (3) give in the component $w^2$ only the old coefficient positions
$$
               ((j-k)p,\ 2-k),\qquad 0\le k\le\min(2,j).
$$
They all have the same two-variable tame weight $p(j-2)$ modulo $p^2-1$, in precisely the convention of the Poincaré comparison. Consequently among $0\le j<3p^2$ the trivial full tame weight occurs precisely at
$$
                         2,\quad p^2+1,\quad 2p^2,\quad 3p^2-1 .
$$
By (2) the second and third readings are $\bar b[w](\bar U s_\nu)(O)=0$ and $\bar b^2F_{\nu,0}(O)=0$. The last one is
$$
           \bar b^2\,\overline{(D^{p^2-1}/p^{p-1})F_{\nu,0}(O)} .
$$
It vanishes as well. Indeed $F_{\nu,0}$ is the original complete weight-one Eisenstein function, regular and integral on the residue disc of $O$. Its full $p$-torsion distribution has sum zero since
$$
 \sum_{P\in E[p]} F_{\nu,0}(P)
      =p\sum_R c_\nu(R) E_1^*(pR)
      =p\,c_\nu(p)^{-1}F_{\nu,0}(O)=0 .
$$
The equality uses the periodic completion $E_1^*$ and the fact that its nonholomorphic contribution cancels in the marked sum. Expand in the integral strict Lubin–Tate parameter $T$. The nonzero $p$-torsion parameters are precisely the roots of $T^{p^2-1}=p$. Since the constant vanishes, the distribution identity gives $[T^{p^2-1}]F_{\nu,0}\equiv0\bmod p$. Logarithmic and strict coefficients agree up to this degree, and $(p^2-1)!/p^{p-1}$ is a unit, proving the last vanishing.

Thus
$$
       \sum_{j\equiv2\ (p^2-1)} u_j X^j
                   =2\overline{C_{\eta;0,0} A_{q,p}}\,X^2.             \tag{5}
$$
The earlier fixed-divisor Cartier differential gives this same coefficient on the elliptic curve. The high nonzero readings of the complete divided-curvature orbit lie outside (5). A nonzero value in (1) or (5) suffices for finiteness of the entire usual $p$-primary group of $F_q$. Proving it at infinitely many primes still requires control of this particular matrix coefficient.
