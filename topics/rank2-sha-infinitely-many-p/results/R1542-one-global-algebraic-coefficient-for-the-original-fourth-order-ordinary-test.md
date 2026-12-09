# R1542 — 一条全局代数系数读取原普通四阶门

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# A single cyclotomic Fourier coefficient detecting the fourth-order ordinary condition on the curve with coefficient 225

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $G$ be the original invariant rational function on the 648 primitive conductor-$90$ marks for $E$. Use $t=-x/y$, $J=1/t=-y/x$ and the derivation $D$ dual to $dx/(2y)$. In the additive elliptic variable put $G(\exp_Ez)=\sum a_nz^n$, $zJ(\exp_Ez)=\sum H_nz^n/n!$. The fixed function
$$
 S(z)=\frac d{dz}\sum_{n>0}a_n(H_n/n)^4z^n
$$
has the geometric parameter $L_Y$ from [the top formal group and its differential action](../notes/2026-12-09-the-top-formal-group-of-a-fivefold-and-its-integral-differential-action-on-the-original-elliptic-factors.md). At each sufficiently large good split prime $p$ fix the original embedding over the connected prime $\mathfrak p$, $\pi=\psi(\mathfrak p)$ and $\pi\bar\pi=p$. Let $C_p$ be the trivial tame part of the unit measure of $G$, and write $h_p=\operatorname{ord}_{X=0}C_p$ with $h_p=\infty$ allowed. We use the unconditional bound $h_p\ge2$ and the implication $h_p<4\Rightarrow\#\Sha(E/\mathbf Q)[p^\infty]<\infty$. These refer to the original curve and the usual primary group; see [the ordinary marked comparison](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md).

The following single sequence of algebraic numbers detects $h_p<4$. All five factors in its finite sums are evaluated on the original $E$.

## The finite coefficient and its field

Let $N=p^m$, $m\ge1$, $\lambda=\pi^m$, $\gamma=1+p$. Use a compatible generator $P_m$ of $E[\lambda]$ and a compatible primitive $N$th root $\zeta_N$. They are matched by the ordinary Igusa marking: $P_m=\iota(\zeta_N-1)$. The $P_m$ are compatible under $[p]$ on the full local Tate module. This is also a global algebraic choice up to the fixed embedding. Simultaneously replacing the generators by the same unit multiple preserves this matching. For $f=DG$ or $J$ set
$$
 \beta_{f,m}(a)=\frac1N\sum_{b\bmod N}\zeta_N^{-ab} f([b]P_m),
 \qquad
 R_m(u)=\sum_{\substack{a_0,\ldots,a_4\bmod N\\
                         a_0a_1a_2a_3a_4=u}}
           \beta_{DG,m}(a_0)\prod_{i=1}^4\beta_{J,m}(a_i).           \tag{1}
$$
In this formula alone put $J(O)=0$, the constant Laurent coefficient in the additive variable. Every other evaluation is at a regular point. Both functions are odd, so $\beta_{f,m}(0)=0$. Orthogonality shows that the arrays $\beta_{f,m}$ are compatible under ordinary reduction of their indices, including the anchor at zero. Multiplication commutes with reduction, so the same holds for $R_m$.

Let $\psi_\pi$ denote the character of $G_K$ on the connected Tate summand, reduced modulo $N$ when used in an index, and let $\chi_{\rm cyc}$ denote the cyclotomic character. Since the two functions are over $K$, for $g\in G_K$ a change from $b$ to $\psi_\pi(g)b$ gives
$$
 \begin{split}
 g\beta_{f,m}(a)&=\beta_{f,m}\big(a\,\chi_{\rm cyc}(g)/\psi_\pi(g)\big),\\
 gR_m(u)&= R_m\big(u\,\psi_{\bar\pi}(g)^5\big),\qquad
             \psi_{\bar\pi}=\chi_{\rm cyc}/\psi_\pi .                \tag{2}
 \end{split}
$$
The factor of five comes from all five Fourier transforms. Thus the values belong to $K(E[\bar\lambda])$, in fact to the subfield fixed by the kernel of the fifth power of its scalar action. At $\mathfrak p$ this is an unramified extension. The local arithmetic Frobenius $\sigma$ acts on this opposite Tate module by the ordinary unit root $b=\bar\pi$ in the marked embedding. This follows from good ordinary reduction and the characteristic polynomial $(X-\pi)(X-\bar\pi)$ on the $p$-divisible group: the opposite module maps to the étale part. In particular $b$ is not a root of unity, as its complex absolute value is $\sqrt p$.

For the next finite projection fix the roots of unity $\mu_{p-1}\subset\overline{\mathbf Q}$ whose marked local embedding gives the Teichmüller section of $\mathbf F_p^\times$. For a root $\epsilon$, use its reduction in $\mathbf Z/p^m$ in the argument of $R_m$, and use the algebraic number itself as a coefficient. With $M=p^{m-1}$, define for $j\in\mathbf Z/M$
$$
          r_m(j)=\sum_{\epsilon\in\mu_{p-1}}\epsilon^{-1}
                 R_m\big(\epsilon\,\gamma^{-1-j}\bmod p^m\big).
                                                                         \tag{3}
$$
The projection is an evaluation of the tame group algebra at a character and has no averaging denominator. The chosen finite roots are in $\mathbf Q_p$ at the marked place. Frobenius on its unramified closure fixes them. They may enlarge the global field of (3) by a subfield of $\mathbf Q(\mu_{p-1})$.

Our single-coefficient assertion is
$$
 \begin{array}{ll}
 h_p\ge4:&R_m(u)\text{ is integral at }\mathfrak p
                      \text{ for every }m,u,\\[2pt]
 h_p<4:&\displaystyle
    A=\lim_{m\to\infty}p^{m-1}r_m(0)\ne0,\qquad
    v_{\mathfrak p}(r_m(0))=1-m+v_{\mathfrak p}(A)
                      \quad\text{for every sufficiently large }m .
 \end{array}                                                            \tag{4}
$$
Consequently boundedness at $\mathfrak p$ of just the sequence (3) with $j=0$ is equivalent to the fourth-order condition. A nonintegral $r_m(0)$ suffices for finiteness of the usual primary group. The limit and its valuation are in the completed unramified field. Equation (4) does not assert that (3) has the same valuation at a prime above the opposite place.

## Removing the smoothing at each finite level

Fix an integer $c>1$ prime to the study prime. Replacing $J$ in (1) by the actual regular function $J_c=J-cJ\circ[c]$ gives its bounded ordinary Amice measure. The identity remains true at $b=0$ since the regular function is odd. On finite distributions this replacement applies the operator $1-c[c]$, where $[c]$ carries a mass at $a$ to a mass at $ca$. Thus the four replacements give $(1-c[c])^4R_m$. Equivalently this follows by forming the differential action of the fivefold on $(DG)\otimes J_c^{\otimes4}$ and evaluating its transform at $\zeta_N$. Every step takes place in the finite group ring. The operator $[c]$ permutes the full set $\mathbf Z/N$, hence $1-c[c]$ is invertible over characteristic zero there. This proves uniqueness of the finite inverse without claiming that its integral inverse exists.

If $h_p\ge4$, the full series $S(L_Y(T))$ is integral. In the ordinary coordinate $\exp(L_Y(T)/\Omega_p^5)-1$ it is a bounded integral additive measure. Equation (3) of the top-formal-group comparison says that its fourfold difference is precisely the preceding smoothed measure. The finite inverses are unique, so its actual masses modulo $N$ equal (1). This proves the first line of (4) on all residues and all tame components. The original elliptic pseudomeasure is integral on every nontrivial tame component; the check on the trivial component is what makes this argument apply to the full additive measure.

For the opposite implication it suffices to work with units. Denote the original unit measure of $G$ by $\mu^\times$, and the elliptic Bernoulli–Hurwitz pseudomeasure by $B_{E,p}$ in [the integral elliptic comparison](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md). Let $x\nu$ mean multiplying a measure on units by its argument. The unit measure of $DG$ is $\Omega_p^{-1}x\mu^\times$, by the invariant derivative in the ordinary chart. The unit measure of $J_c$ is $x(1-[c])B_{E,p}$. In the multiplicative algebra the entire smoothed unit row in (1) consequently equals $(1-c[c])^4$ times
$$
                     \Lambda=\Omega_p^{-1}x\big(\mu^\times B_{E,p}^4\big).
                                                                         \tag{5}
$$
Multiplication by $x$ carries $[c]\nu$ to $c[c](x\nu)$, and it commutes with multiplicative convolution when applied to all factors simultaneously. The formulas include the true original unit restriction; in moment degree $n$ its factors are $1-\pi^{n+1}/p$ for $G$ and $1-\pi^n/p$ for the four pseudomeasures. The coefficient $\Omega_p^{-1}$ in (5) is a single unit.

Write $Y=[\gamma]$, $y=\gamma^{-1}$. Before multiplication by $x$ the only possible pole is at $Y=1$ in the trivial tame component. After multiplication by $x$ it is at $Y=y$ on the component (3). Its order is $k=\max(4-h_p,0)\le2$ since $B_{E,p}$ has a simple pole with unit leading coefficient. Thus in the completed local group algebra of this component
$$
       \Lambda(Y)=H(Y)+\frac{u_1}{Y-y}+\frac{u_2}{(Y-y)^2},
             \qquad H\in I[[Y-1]],\quad u_1,u_2\in I,               \tag{6}
$$
where $I$ is the completed unramified integer ring. The polar terms are both zero exactly for $h_p\ge4$. Integral coefficients follow by expanding the integral numerator at $Y=y$, since $y-1\in p\mathbf Z_p$. For $k=1$ the second coefficient vanishes.

In the finite quotient $Y^M=1$, $Y-y$ is invertible over the fraction field. Reducing (6), including the bounded part via continuous group-algebra projection, gives the actual row (3): the smoothed finite quotient agrees, and $1-c[c]$ is invertible there. This argument avoids division of individual character values at an augmentation zero.

## The polar limit and its Frobenius translation

For $0\le j<M$ the coefficient at $Y^{M-1-j}$ of $(Y-y)^{-1}$ in the finite quotient is $-y^j/(y^M-1)$. The coefficient for $(Y-y)^{-2}$ is its derivative with respect to $y$. Since $(y^M-1)/M\to\log_p y$, for any such $j_m\to j\in\mathbf Z_p$ we obtain
$$
 \lim_m M r_m(j_m)=y^j(A+Bj),\qquad
 A=-\frac{u_1}{\log_p y}+\frac{u_2}{y(\log_p y)^2},\qquad
 B=-\frac{u_2}{y\log_p y}.                                         \tag{7}
$$
Indeed the bounded coefficients of the finite projection of $H$ disappear on multiplying by $M$. In the derivative, the factors $j_m y^{j_m-1}$ and $y^{M-1}$ converge to $jy^{j-1}$ and $y^{-1}$. The limiting affine polynomial is zero exactly when both polar coefficients vanish. It remains to check that its value at $j=0$ suffices.

Set $\alpha=b^5$, $\theta=\omega(\alpha)$ its Teichmüller part, and $d=-\log_p\alpha/\log_p\gamma\in\mathbf Z_p$. The CM unit $b$ has infinite order, so $d\ne0$. Equation (2), the fixed local Teichmüller coefficients and the substitution $\epsilon'=\epsilon\theta$ give the exact finite rule
$$
                       \sigma r_m(j)=\theta\,r_m(j+d\bmod M).         \tag{8}
$$
The inverse of $\gamma$ in (3) determines the sign of $d$. Representatives of $j+d\bmod M$ converge to $j+d$ in $\mathbf Z_p$, even when their integer sizes grow with $m$. Arithmetic Frobenius acts by a continuous isometry on the completed unramified field and fixes $M$. Passing to the two limits in (7) gives
$$
                  \sigma B=\alpha B,\qquad
                  \sigma A=\alpha(A+Bd),                             \tag{9}
$$
since $\theta y^d=\alpha$. In particular $A=0$ implies $B=0$. If $k>0$ then $A\ne0$, and convergence determines the exact eventual valuation in (4).

The Frobenius normalization in this calculation may also be checked against the original Igusa period. Using $\sigma\Omega_p=\Omega_p/b$, (7) and (9) give $u_2\Omega_p^5\in\mathbf Q_p$. When $u_2\ne0$ they give
$$
          \frac{u_1}{u_2}-\frac{5\log_p\Omega_p}{y\log_p\gamma}
                    \in\mathbf Q_p .                                 \tag{10}
$$
Here the logarithm on an unramified unit kills its Teichmüller part. To verify (10), use $A/B=yu_1/u_2-1/\log_p y$ and $\sigma(A/B)=A/B+d$. The fixed field of arithmetic Frobenius in the completed unramified field is $\mathbf Q_p$, as is seen from the Witt expansion. Formula (10) accounts explicitly for the unramified period which need not belong to a finite extension.

## Which global estimates follow from the finite sums

At all good places away from $p$ and the old data the powers of $P_m$ retain their exact orders, and poles supported on old torsion are disjoint from them. The Fourier denominator $N$ is a unit there. At fixed bad places there is a uniform denominator after a fixed extension of potential good reduction and a fixed scaling of the functions. Indeed the pole divisors are fixed torsion and their closures can meet a nonzero point of $p$-power order only if their prime-to-residue-characteristic reductions have compatible orders. Outside the fixed old primes this already gave disjointness; at the fixed bad places the $p$-power torsion still reduces injectively and its order is coprime to the old torsion. The assigned values at $O$ are fixed. This bounds the bad-place loss independently of $m$ and of all sufficiently large $p$. All such statements persist under Galois conjugation.

One direct archimedean estimate for every unit $u$ is $|R_m(u)|\ll N^2(1+\log N)^2$ on all complex conjugates. In the elliptic period lattice the kernel is a triangular lattice of mesh proportional to $N^{-1/2}$. A nonzero distance to a fixed old division point is bounded below by a fixed multiple of this mesh, by multiplying the difference by the old conductor. Summing over lattice annuli shows that the restriction of $DG$ to the kernel has Euclidean norm $O(N)$, using its double poles. For $J$ with the assigned zero it is $O((N(1+\log N))^{1/2})$, using its simple poles. Normalized Fourier transformation divides both Euclidean norms by $\sqrt N$. On the unit group use two factors in the Euclidean norm and the other three in the sum norm, which costs at most $\sqrt N$ on each. Cauchy–Schwarz and convolution give the claimed bound.

For applying a global height argument the connected and opposite primes are different. The denominator of (1) on the opposite CM side contributes positively to the nonarchimedean height. A bound from above on the positive archimedean part alone does not force this denominator to vanish. Nor does the Galois rule (2) exchange the two primes. In particular (4) is a single exact local reading by global algebraic numbers, and proving that it is unbounded for infinitely many different study primes requires an additional arithmetic argument.

## 补证：同一原系数的反侧准确分母与全复大小

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md)。以下保留全部证明正文。

# The denominator at the opposite ordinary place and the archimedean size of the native fivefold Fourier coefficient

Use $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, the marked lattice $\Lambda=\Omega\mathcal O_K$, conductor $M_0=90$, and $A_\Lambda=\mathrm{area}(\Lambda)/\pi$. Put $Z(z)=\zeta(z)-\bar z/A_\Lambda$. With $\chi=\eta^{-1}$, the inverse of the primitive finite part of the CM character, the original function is
$$
 G(z)=\sum_B w_B Z(z+B),\qquad
 B=b\Omega/M_0,\qquad w_B=\chi(b)/6 .
$$
The character is zero on nonunits, and $\chi(v)=v$ on $v\in\mu_6$. This formula includes the 648 actual marks and all six rotations of each. In particular $\sum_B w_B=\sum_Bw_BZ(B)=0$. Conjugation sends $\chi$ to its inverse on arguments because the CM character comes from $E/\mathbf Q$ and its finite part has values in $\mu_6$. The derivative $D$ uses $dx/(2y)$ and $J=-y/x$.

We use the exact finite coefficients $R_m(u),r_m(0)$ of [the single-coefficient comparison](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md), (1) and (3), with $p>5$ good split, $N=p^m$, $\lambda=\pi^m$ and $\gamma=1+p$. At the marked place $\pi$ is nonunit. At the opposite place $\bar\pi$ is nonunit. For (3) take the opposite embedding obtained from the marked embedding by complex conjugation. In particular if the marked image of $\epsilon\in\mu_{p-1}$ is the Teichmüller lift of $a\in\mathbf F_p^\times$, its inverse has opposite image equal to that same lift of $a$.

For all sufficiently large split $p$ there are nonnegative integers $\mu_p,\ell_p$ such that
$$
 v_{\bar{\mathfrak p}} r_m(0)=-3m+\mu_p+\ell_p/\varphi(p^m)
                  \quad\text{for all sufficiently large }m.          \tag{1}
$$
The valuation gives $p$ value one. For the raw unit entries $v_{\bar{\mathfrak p}}R_m(u)\ge-3m$ for $m\ge2$. For $5\nmid p-1$ and fixed $u\in\mathbf Z_p^\times$, there is the sharper $-3m+\ell_{p,u}/\varphi(p^m)$ for all large $m$, with $\ell_{p,u}$ bounded by an absolute constant. At every complex embedding and for every unit index, independently of the two generators at $p$,
$$
                   |R_m(u)|\ll_\varepsilon N^{1/2+\varepsilon}.
                                                                         \tag{2}
$$
No assumption on the vanishing order of the ordinary measure at the marked place enters either result.

## Exact old Fourier transposition

Use
$$
 \Psi_B(w)=e^{-w\bar B/A_\Lambda}
      \frac{\sigma(w+B)}{\sigma(w)\sigma(B)},\qquad
 e^\lambda(P,Q)=\exp\big((\lambda P\bar Q-\bar\lambda\bar P Q)/A_\Lambda\big).
$$
The second expression, on $P\in E[\lambda]$, $Q\in E[\bar\lambda]$, is well-defined using lifts. It changes trivially on adding a lattice vector in either slot. It is a perfect pairing, for example it is $e_N(P,[\lambda]^{-1}Q)$ with the inverse on $E[\bar\lambda]$. Choose $Q_0$ such that $e^\lambda(P_m,Q_0)=\zeta_N^{-1}$. For a unit $a$ set $Q=[a]Q_0$ and $R=[M_0]^{-1}Q$ within $E[\bar\lambda]$. Use the convention of summing $e^\lambda(P,Q)f(P)$ as in the preceding note. Translation of the variable $z$ by $P$ in this weighted sum acts by the inverse pairing.

For $Q\ne0$ the sum $\sum_{P\in E[\lambda]} e^\lambda(P,Q)Z(z+B+P)$ is holomorphic away from its poles. It is $\lambda\Psi_Q(\lambda(z+B))$ by the residues at $-B$ and its translates and the indicated quasi-periods. After matching the poles a holomorphic difference is constant and has nontrivial translation character. At $z=0$ the two arguments of the Kronecker function can be exchanged in $\Psi_Q(\lambda B)$: the extra phase is one because $M_0B$ and $\bar\lambda R$ are periods. Equivalently the exponent is an integral lattice pairing between those periods. The resulting finite transform of $G$ is $\bar\lambda^{-1}F_\lambda(R)$ where $F_\lambda(R)=\sum_Bw_B\Psi_{\lambda B}(M_0R)$. These are rational functions of $R$ over a fixed number field since the old order clears each multiplier. This is the split-isogeny form of [the original addition-matrix formula](../notes/2026-12-09-integral-fourier-matrices-for-the-original-elliptic-traces-and-the-complete-angular-weight-of-the-quadratic-robert-test.md), (3).

Here the old factor is an actual unit, with no growing residue at either prime. On the finite additive lattice $\mathcal O_K/(M_0)$ put $\mathcal F(\chi)(x)=M_0^{-1}\sum_b e_{M_0}(x\Omega/M_0,b\Omega/M_0)^{-1}\chi(b)$. The pairing is alternating, hence $\mathcal F^2=1$ with this normalization. At a nonunit frequency primitivity kills the sum by varying the last conductor kernel at a place where this frequency is a nonunit. At a unit $x$, $e_{M_0}(x,b)=e_{M_0}(1,\bar x b)$ in index notation, so the coefficient equals $\chi(\bar x)^{-1}\mathcal F(\chi)(1)=\chi(x)\mathcal F(\chi)(1)$. Thus $\mathcal F(\chi)(1)=\pm1$. The residue of $F_\lambda$ at $x\Omega/M_0$ is the Fourier sum divided by $6$, with index change $\chi(\lambda)^{-1}$. That of $G$ is $\chi(-x)/6=-\chi(x)/6$. Their ratio is $c\chi(\lambda)^{-1}$ with $c=-\mathcal F(\chi)(1)\in\{1,-1\}$. The remaining constant is zero by the finite parts at the origin, $\sum_Bw_BZ(\lambda B)=0$ and $G(0)=0$. This proves the exact identity
$$
                      F_\lambda=c\chi(\lambda)^{-1}G.                 \tag{3}
$$

Differentiate in the first Kronecker variable before transposing it. The logarithmic derivative of $\Psi_Q(w)$ equals $Z(w+Q)-Z(w)$, and the residue calculation used the full completed $Z$. Permuting the $B$ by $\lambda$ now gives
$$
 \begin{split}
 \beta_{DG,m}(a)&=(\lambda/\bar\lambda)\chi(\lambda)^{-1}H(R),\\
 H(R)&=\sum_B w_B\Psi_B(M_0R)\big(Z(M_0R+B)-Z(B)\big)\\
 &=cG(R)Z(M_0R)+(c/M_0)DG(R)-\sum_Bw_B Z(B)\Psi_B(M_0R).            \tag{4}
 \end{split}
$$
For the last equality differentiate (3) with $\lambda=1$ in $R$. The completed expression is globally bounded on the complex torus. Where $M_0R=0$ the bracket cancels the order of each pole in absolute value. Where $M_0R=-B$ its pole is canceled by the zero of the same Kronecker factor.

The original $J$ has residue one at $O$, and $-1/2$ at each of the two nonzero points $\pm A_\delta$ of $E[\delta]$. It is the corresponding linear combination of translates of $Z$, by oddness. The transform of the $B=0$ term uses the constant Laurent coefficient at $O$ and is $\bar\lambda^{-1}Z(Q)$. The other two terms are interchanged or preserved by $\lambda$. For these terms transpose using $[\delta]^{-1}Q$. The half sum of the two Kronecker functions $\Psi_{\pm A_\delta}(\delta z)$ equals $J(z)/\delta$: at $0$ the residue is $1/\delta$, at the other two points the nontrivial cubic phases sum to $-1$, and oddness fixes the constant. Consequently
$$
 \beta_{J,m}(a)=\bar\lambda^{-1}L(R),\qquad
       L(R)=Z(M_0R)-\delta^{-1}J((M_0/\delta)R).                     \tag{5}
$$
In particular the pole at the opposite connected origin cancels inside each actual transformed factor.

## The integral opposite germs and their positive moments

At the opposite ordinary place let $Z_p$ be the logarithmic derivative in the invariant differential of the normalized ordinary sigma. Its weight-two correction vanishes by the cubic CM symmetry. In the algebraic parameter its only pole in the formal disc is $1/t$, by the integral unit $\sigma_p(t)/t$ and the integral invariant differential. Its additive Laurent expansion is precisely $\zeta$. The integral sigma input and its differential normalization are in [Mazur–Stein–Tate, Theorem 1.3](https://www.wstein.org/papers/pheight/pheight.pdf#page=4), with $c=0$ on this curve by its cubic symmetry. On a nonzero formal torsion point $T$ of order $p^m$, $Z_p(T)=Z(T)$ in the selected embedding. Indeed for the integer $n=1+p^m$ both satisfy
$$
     Z([n]T)-n Z(T)=\tfrac1n D\log\psi_n(T)
$$
by sigma multiplication; the antiholomorphic part of the completed complex function cancels. The same identity in the ordinary sigma germ holds on the entire formal disc where defined. The right side is algebraic and defined at $T$, and the left side is $(1-n)Z(T)$. This proves the comparison without exponentiating at a torsion logarithm. At a translate of such a $T$, the actual germ of $Z_p$ is represented in the additive variable by $\zeta(z+T)-\bar T/A_\Lambda$. This follows from the elliptic addition formula and the value just proved.

Use (4),(5) with $Z_p$ in place of the moving $Z$ in their last expressions, keeping every $Z(B)$ at fixed old torsion. They give bounded integral opposite germs $H_p,L_p$ outside a fixed set of primes. The finite $\Psi_B(M_0R)$ are rational functions of good integral reduction after removing their simple pole at the origin. In (4), $G$ has order six and $\sum w_B Z(B)=0$ removes the pole of the last sum. In (5) the two order-one poles have equal principal part. Thus the bounded integral measures in an opposite ordinary Igusa chart have Fourier transforms equal to $H,L$ on all the opposite torsion nodes, including at finite conductors. Denote the measures by $\mu_H,\mu_L$.

We will use their units-only moments at degrees $d\ge5$, $d\equiv5\bmod6$. Both moments are nonzero for every such $d$. Here this asserts a nonzero element in the coefficient field; a fixed $d$ gives a unit at all sufficiently large split $p$. For details, the holomorphic representation at zero of (4) uses $\zeta(M_0z)$ in place of $Z(M_0z)$ in the last expression. Call this germ $H^{\rm hol}$. The resulting meromorphic function on $\mathbf C$ differs from the bounded completed expression by $cM_0\bar z G(z)/A_\Lambda$. Thus it has only simple poles, at the actual poles $s$ of $G$ with nonzero residue $r_s$, with residues $cM_0\bar s r_s/A_\Lambda$. At any other apparent pole boundedness after removing the antiholomorphic term is removable. On expanding the contour over translated lattice parallelograms with edges at fixed positive distance from the old marks it is $O(1+|z|)$. Cauchy's formula and absolute convergence hence give
$$
 [z^d]H^{\rm hol}=-\frac{cM_0}{A_\Lambda}
            \sum_s \frac{r_s\bar s}{s^{d+1}} .                       \tag{6}
$$
Here $s=x\Omega/M_0$ and $r_s=-\chi(x)/6$ on the old units. The ideal sum is a nonzero constant times one absolutely convergent Hecke Euler product. The summand is independent of the choice of ideal generator because $\chi(v)=v$ and $d+1$ is a multiple of six. Its absolute size as a function of $x$ is $|x|^{-d}$. The analogous holomorphic expression for (5) is $\frac32(\zeta(M_0z)-\delta^{-1}\zeta((M_0/\delta)z))$. Indeed $\sum_{T\in E[\delta]}Z(z+T)=\delta Z(\delta z)$ by residues and oddness. Its coefficient at $d$ is $-\frac32M_0^d(1-\delta^{-(d+1)})\sum_{v\in\Lambda\setminus0}v^{-(d+1)}$, again nonzero by the convergent ideal Euler product. These coefficients are algebraic in the marked differential since the actual sigma germs and rational old terms have algebraic expansions.

To restrict to units one subtracts the average of the translates over $E[\rho]$, with $\rho=\bar\pi$ at the opposite place. For $H_p$ the holomorphic continuation of the germ translated by $P\in E[\rho]$ differs from the translated bounded completed function by $cM_0\bar zG(z+P)/A_\Lambda$. This uses the torsion comparison, so the variable is $\bar z$ here rather than $\overline{z+P}$. In (6) the residue becomes $cM_0\bar s r_{s+P}/A_\Lambda$. For a given $s$ in the enlarged pole lattice there is exactly one $P$ modulo $\Lambda$ with $s+P$ an old marked point modulo $\Lambda$, and $r_{s+P}=\chi(\rho)^{-1}r_{\rho s}$ since $[\rho]$ permutes the old level. Substitution $v=\rho s$ in (6) therefore multiplies its value for the sum over $P$ by $\chi(\rho)^{-1}\rho^{d+1}/\bar\rho$. For the two zeta terms of $L_p$ the sum acts by $\rho^{d+1}$ in degree $d$, using the zeta distribution or its residues; both old scalars permute $E[\rho]$. Division by $p$ for the average gives the units-only Euler factors
$$
                  1-\chi(\rho)^{-1}\rho^{d+1}/(p\bar\rho),
             \qquad 1-\rho^{d+1}/p .                                  \tag{7}
$$
Both are nonzero, and units at the opposite place. The full measure moments multiply the algebraic coefficients by $d!$ and the $d$th power of an Igusa unit. This proves all the moment assertions, including those with $d$ depending on $p$ where no valuation-zero assertion was made.

## The complete sum at the ramified side

Use opposite formal coordinate $\bar\iota$ and choose for each $m$ a primitive root $\xi_N$ satisfying $\bar\iota(\xi_N-1)=[M_0]^{-1}Q_0$. An arbitrary unit change in this primitive root is harmless below. In fact the relative pairing makes $Q_0$ compatible under $[\bar\pi]$ as $m$ varies; these points need not be compatible under $[p]$. All lower roots in the following level-$m$ computation are powers of the *same* $\xi_N$. Formulae (4),(5) show that
$$
 \chi(\lambda)\bar\lambda^5\lambda^{-1}R_m(u)
   =\int\sum_{\substack{x_i\in(\mathbf Z/N)^\times\\\prod_{i=0}^4x_i=u}}
                 \xi_N^{\,\sum d_ix_i}\,
                       d\mu_H(d_0)\prod_{i=1}^4d\mu_L(d_i).            \tag{8}
$$
For a fixed tuple of frequencies set $t=\min_i v_p(d_i)$. If $t\le m-2$, summing over lifts from level $p^{m-t}$ contributes $p^{4t}$. At that lower level, summing the last digit in each of four independent variables vanishes unless all $d_i/p^t$ are units: at a critical point all $(d_i/p^t)x_i$ must be equal modulo $p$. With $y_i=d_i/p^t$ units, the remaining sum is the ordinary five-variable Kloosterman sum $\mathrm{Kl}_5(u\prod y_i;p^{m-t})$, for the additive root $\xi_N^{p^t}$. When all frequencies are in $p^{m-1}\mathbf Z_p$, the integral sum is divisible by $p^{4(m-1)}$ by the number of lifts from the first layer.

For all units $D$ and $k\ge2$, with $\xi$ primitive of order $p^k$ and $p>5$,
$$
 \mathrm{Kl}_5(D;p^k)
     =p^{2k}(5/p)^k\sum_{s^5=D\bmod p^k}\xi^{5s}.                  \tag{9}
$$
Here $(5/p)$ is the quadratic symbol. To check the phase, parameterize the fifth argument by $D/(x_1x_2x_3x_4)$. For $k=2l$, the sum over the four upper blocks of $l$ digits imposes stationarity modulo $p^l$ and contributes $p^{4l}$. The solutions modulo $p^l$ have all five coordinates equal to $s$, where $s^5=D$; each root lifts uniquely through the higher digits. Using the lifted $s$ as center gives the phase $\xi^{5s}$. For $k=2l+1$, summing the four blocks beginning at digit $l+1$ first imposes the same stationarity modulo $p^l$. Writing $x_i=s(1+p^l z_i)$ at a lifted root leaves the quadratic phase $s((\sum z_i)^2+\sum z_i^2)/2$ on the four next digits. Its determinant modulo squares is $5$ and its four-dimensional Gauss sum is $p^2(5/p)$. This proves (9), including empty sums of roots.

There is one bounded Amice function for every $u\in\mathbf Z_p^\times$, independent of $m$. For $t\ge0$ restrict each of the five measures to $p^t\mathbf Z_p^\times$ and transport by $d_i\mapsto y_i=d_i/p^t$. On the product integrate the sum of point masses at $5p^t s$ over all $s\in\mathbf Z_p^\times$ such that $s^5=u\prod y_i$. This is continuous on each residue class by étaleness, with zero mass on residue classes having no fifth root. Multiply by $p^{2t}(5/p)^t$ and sum over $t$. The result is an integral measure, with transform $\mathcal A^u$. The factor $p^{2t}$ gives convergence in the norm of bounded measures. Equations (8),(9) imply
$$
 \chi(\lambda)\bar\lambda^5\lambda^{-1}p^{-2m}R_m(u)
       =(5/p)^m\,\mathcal A^u(\xi_N-1)+O(p^{2m-4})\quad(m\ge2).
                                                                         \tag{10}
$$
Indeed the low-conductor frequency block just omitted contributes an error of valuation at least $4(m-1)-2m$; adding the tail $t\ge m-1$ of the integral measure costs at most $p^{2m-2}$. These are valuation bounds uniform in all unit arguments. In particular (10) already gives the raw lower bound.

If $5\nmid p-1$, the fifth root is unique. In degree $5d$, the $t=0$ moment is $5^{5d}u^d\,\mu_H^\times(x^d)\mu_L^\times(x^d)^4$. For fixed $d=5$, (6),(7) make this a unit outside a fixed finite set of primes. The other $t$ are zero modulo $p$. Thus one of the first $5d+1$ Amice coefficients is a unit: the monomial $x^{5d}$ is an integral combination of the binomial polynomials up to that degree. An integral nonzero power series whose first unit coefficient is in degree $\ell$ has valuation $\ell/\varphi(p^m)$ at a primitive parameter $\xi_N-1$ for all large $m$, by its strictly smallest term. The estimates in (10) transfer this equality to the raw value after subtracting $3m$. This proves the asserted uniform bound $\ell_{p,u}\le25$.

For the actual projected coefficient, take
$$
      \mathcal A_*=\sum_{a\in\mathbf F_p^\times}\omega(a)
                              \mathcal A^{\omega(a)\gamma^{-1}}
                                                                         \tag{11}
$$
in the selected opposite embedding. The plus exponent on the prefactor is required by conjugating the true algebraic coefficients of the marked projection. We claim that (11) is nonzero for *every* sufficiently large split prime, including $p\equiv1\bmod5$. On the open-and-closed set of unit output variables it receives only $t=0$. Take $d=p-2$, which is $5$ modulo six. For a given unit product $\prod y_i$, exactly $(p-1)/g$ of the residue indices in (11) give a fifth power, $g=\gcd(5,p-1)$, each with $g$ distinct roots. The mass moment of degree $5d$ is independent of the choice of root and $\omega(a)^{1+d}=1$ for every $a$. Thus the units-only moment in (11) equals
$$
       (p-1)5^{5d}\gamma^{-d}\,
                    \mu_H^\times(x^d)\,\mu_L^\times(x^d)^4\ne0.     \tag{12}
$$
The nonvanishing is (6),(7); it does not assume these varying moments are units. Since the unit support is disjoint from the entire $t\ge1$ support, the full bounded measure is nonzero. The integral unramified coefficient ring is discretely valued. Let $\mu_p$ be the minimum valuation of the coefficients of (11), and $\ell_p$ the first index attaining it. At every primitive $p^m$ parameter with $\ell_p/\varphi(p^m)<1$ the value has valuation $\mu_p+\ell_p/\varphi(p^m)$. This remains true with the unit changes of generator described above. The error term in (10) tends to zero at unbounded valuation, so (1) follows. No uniform bound on $\mu_p,\ell_p$ from (12) is needed here.

## Archimedean cancellation in the original multiplicative convolution

For $f=J,DG$ and a character $\vartheta$ of $(\mathbf Z/N)^\times$ write $\Theta_{f,N}(\vartheta)=\sum_a\vartheta(a)\beta_{f,m}(a)$ over the units. The trivial character gives zero by oddness. If $\vartheta$ has conductor $Q=p^j>1$, pushing the Fourier array to that layer shows $\Theta_{f,N}(\vartheta)=\Theta_{f,Q}(\vartheta)$. In a unit fiber the pushout uses only units. At the primitive layer additive character summation yields, up to a phase of absolute value one,
$$
       |\Theta_{f,Q}(\vartheta)|
          =Q^{-1/2}\left|\sum_{b\bmod Q} \bar\vartheta(b)f([b]P_j)\right|.
                                                                         \tag{13}
$$
Characters are extended by zero. This formula uses the original Fourier denominator at the primitive level. In the fixed hexagonal lattice the subgroup has mesh comparable to $Q^{-1/2}$. Distances of its points from the double poles of $DG$ are bounded below by a fixed multiple of that mesh, on multiplying by $M_0$; none of those poles is at $O$. Summing the reciprocal squared distances in annuli gives $\sum_b |DG([b]P_j)|\ll Q(1+\log Q)$. Thus
$$
        \max_{\operatorname{cond}\vartheta=Q}|\Theta_{DG,Q}(\vartheta)|
              \ll Q^{1/2}(1+\log Q).                                  \tag{14}
$$

For the remaining factor we use
$$
       \sum_{\operatorname{cond}\vartheta=Q}
                   |\Theta_{J,Q}(\vartheta)|^4\ll_\varepsilon Q^{1+\varepsilon}.
                                                                         \tag{15}
$$
We give the old-level reduction and the mean estimate. Write $J$ as its three actual shifted $Z$ functions with residues $1,-1/2,-1/2$. In complex coordinates $P_j=\Omega z_0/\pi^j$ with $z_0$ a unit modulo $\pi^j$. For each old point $B=\Omega b_0/M_0$ the lattice points in its Eisenstein expansion at $bP_j+B$ have numerators
$$
   \alpha=M_0b z_0+\pi^j b_0+M_0\pi^j v,\qquad v\in\mathcal O_K,
$$
and common scale $\Omega/(M_0\pi^j)$. This applies for either complex CM orientation after conjugating the lattice. Group by $\alpha$ and sum over $b\bmod p^j$, identified with $\mathcal O_K/(\pi^j)$. The new character is a unit phase times $\bar\vartheta(\alpha)$, and the old indicator is $\alpha\equiv\pi^j b_0\bmod M_0$. No term at $\alpha=0$ survives. To justify the grouping for $Z$, first insert $|\alpha|^{-2s}$ in the weight $\alpha^{-1}$ for $\Re s$ large, then continue to $s=0$. The completed weight-one Eisenstein–Kronecker value is exactly $Z$ for the hexagonal lattice. One can see this from the constant coefficient in the second variable of Kronecker's theta identity (or its lattice-summed zeta relation), with the antiholomorphic term $-\bar z/A_\Lambda$. See [Bannai–Furusho–Kobayashi, §2](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf). Scaling the lattice multiplies the value by the inverse complex scale.

Each old congruence, including the one at $b_0=0$, divides out the fixed ideal $\gcd(\pi^j b_0,M_0)=\gcd(b_0,M_0)$, principal in $K$. It then prescribes a unit residue modulo a divisor of $M_0$, and finite Fourier inversion there uses only a fixed list of old characters. Multiplicative factors from the ideal just divided out are uniformly bounded. On quotienting generators of ideals by the six units the sum is zero unless the finite and infinite characters match on every unit. In a surviving term the factor $\alpha^{-1}$ equals $|\alpha|^{-1}$ times an angular character of absolute value one and fixed infinity type. We have therefore obtained a linear combination of a bounded number of $L(1/2,\nu_\vartheta)$ for primitive unitary Hecke characters of $K$ of conductors $(\pi^j)$ times fixed old conductors, up to Euler factors at the fixed old primes and phases from $z_0$. All coefficients have bounded modulus. The complex scale $|M_0\pi^j/\Omega|\asymp\sqrt Q$ cancels the $Q^{-1/2}$ in (13). Different character compatibilities impose at most finitely many unit restrictions on $\vartheta$.

For completeness the average for these Hecke values can be obtained with a lattice count. Split the characters into their finitely many old and archimedean types. The smoothed functional equation of $L(s,\nu_\vartheta)^2$ at $1/2$ gives two Dirichlet polynomials of length $O_\epsilon(Q^{1+\epsilon})$ with rapidly decaying tails, the dual one multiplied by a factor of modulus one. More explicitly insert $e^{s^2}/s$ into the integral of the ratio of the two completed gamma factors times $L(1/2+s,\nu_\vartheta)^2$ on $\Re s=2$. Shifting past zero and using the Hecke functional equation gives the dual integral. The conductor factor in the first integrand is $(c_0Q)^s$ with $c_0$ fixed within the old type. Moving the initial line to arbitrary positive real part gives the rapid cutoff in both sums; moving it a fixed small distance left gives bounded weight near zero. The gamma ratios and the weights are uniform because the angular type is fixed. This is the usual contour construction for imaginary quadratic Hecke values; see [Lavrik, An approximate functional equation for the Hecke zeta-function of an imaginary quadratic field](https://www.mathnet.ru/eng/mzm5510). The squared series has coefficients bounded in absolute value by $\tau_K(\mathfrak a)/\sqrt{\mathrm N\mathfrak a}$, with the varying finite character as one multiplicative factor. Replacing imprimitive old Euler factors contributes bounded factors directly to the original values.

Choose one generator of every ideal. For norms $\le Q^{1+\epsilon}$, a single residue class of generators modulo $(\pi^j)$ contains $\ll 1+Q^\epsilon$ representatives: it is a translate of a plane lattice of mesh comparable to $\sqrt Q$, in a disk of radius $Q^{(1+\epsilon)/2}$. On each of the two polynomials separately use character orthogonality after extending its nonnegative mean square to all characters of the residue group. Cauchy–Schwarz within each residue class bounds the mean by
$$
 \ll (1+Q^\epsilon)
                \sum_{\mathrm N\mathfrak a\ll Q^{1+\epsilon}}
                         \tau_K(\mathfrak a)^2/\mathrm N\mathfrak a
       \ll_\epsilon Q^{O(\epsilon)} .
$$
Phases from the choices of generators and fixed residue factors have absolute value one. The last estimate follows from the divisor bound and the plane lattice ideal count. Tails cost arbitrarily small powers by the rapid decay. Separate the two sums before taking absolute values of the root numbers. With $\epsilon$ reduced this proves (15). Finally multiplicative inversion in the *full* unit group gives
$$
       R_m(u)=\frac1{\varphi(N)}\sum_\vartheta\bar\vartheta(u)
                \Theta_{DG,N}(\vartheta)\Theta_{J,N}(\vartheta)^4 .
$$
Applying (14),(15) at each primitive conductor and summing the geometric series proves (2), uniformly in $m$ and $p$. The finite projected coefficient satisfies $|r_m(0)|\ll_\varepsilon(p-1)N^{1/2+\varepsilon}$ in all complex conjugates.

## The sign in the global norm comparison

At the marked place the fourth-order condition makes every raw $R_m(u)$ integral, because the trivial-tame component is the only possible polar one in the original multiplicative pseudomeasure, and the full additive integral solution specializes to the unique inverse of the finite smoothing operator. Its failure gives the exact marked valuation $1-m+O_p(1)$ of the *same* $r_m(0)$ used in (1). At the opposite place (1) is unconditional. Away from $p$ the fixed bad denominator is uniformly bounded as in the single-coefficient comparison. Thus for fixed $p$ the algebraic integer obtained, under the fourth-order condition, by multiplying $r_m(0)$ by a fixed bad denominator and by $\bar\lambda^3$ has archimedean size $O_{p,\varepsilon}(N^{2+\varepsilon})$, and bounded valuation at the chosen opposite embedding. Integrality of this last product at every place over $\bar{\mathfrak p}$ follows already from the uniform raw bound in (10) applied to the conjugate unit indices and the integral finite tame weights. The estimate controls the total possible positive contribution to its numerator, but places outside $p$ can supply that numerator. The negative valuation in (1) contributes *positively* to the nonarchimedean height of the original number. Comparing its size with the positive archimedean bound alone gives no norm contradiction. In particular neither (1) nor (2) decides unboundedness at the marked place for infinitely many study primes.


## 补证：原系数绝对高度的严格间隔与同曲线校准

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-strict-gap-in-the-absolute-heights-of-at-most-five-native-coefficients-at-an-ordinary-prime.md)。以下保留全部证明正文。

# A strict gap in the absolute heights of at most five native coefficients at an ordinary prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take $p$ sufficiently large and split. Put $N=p^m$, $U=\mathbf Z_p^\times$, $g=\gcd(5,p-1)$, and choose one unit representative $u_i$ in each of the $g$ cosets of $U/U^5$. Using the original fivefold additive Fourier arrays and their multiplicative convolution in [the single-coefficient criterion](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md), define a projective point
$$
       \mathcal P_{p,m}=[1:R_m(u_1):\cdots:R_m(u_g)].
$$
All its coordinates are algebraic. The height below is the usual absolute logarithmic Weil height with the maximum norm at every place. Write $h_p$ for the order at the origin of the original trivial-tame ordinary measure $C_p$ of $E$. Let $\theta<1/2$ be an available exponent towards Ramanujan over $K$ and put $\Delta=(1-2\theta)/16>0$. Then
$$
 \begin{split}
 h_p\ge4&\quad\Longrightarrow\quad
          \limsup_{m\to\infty}\frac{h_{\rm abs}(\mathcal P_{p,m})}{m\log p}
                         \le 2-2\Delta,\\
 h_p<4&\quad\Longrightarrow\quad
          \liminf_{m\to\infty}\frac{h_{\rm abs}(\mathcal P_{p,m})}{m\log p}
                         \ge 2 .                                      \tag{1}
 \end{split}
$$
In particular $\limsup h_{\rm abs}(\mathcal P_{p,m})/(m\log p)>2-2\Delta$ implies finiteness of the usual $p$-primary group of the stated curve. If $5\nmid p-1$ the point can be taken to be $[1:R_m(1)]$. The finite tuple uses raw coefficients at every split prime and requires no additional global field of Teichmüller coefficients.

## Uniformity of the two finite-place contributions

All absolute values may be taken in any number field containing $K$ and the coordinates. The Galois rule is $sR_m(u)=R_m(u\psi_{\bar\pi}(s)^5)$ over $K$. The possible marked-place pole is on exactly one tame component. We show that if its order is positive then
$$
               v_{\mathfrak p}R_m(u)=1-m+O_p(1)
                      \quad\text{uniformly for }u\in U .              \tag{2}
$$
Take $M=p^{m-1}$, $y=(1+p)^{-1}$ and the polar decomposition (6) in the single-coefficient criterion. For the coefficient of its finite quotient at $Y^{M-1-j}$, $0\le j<M$, multiplying by $M$ gives $y^j(A+Bj)+o_p(1)$, where the error tends to zero uniformly in this whole range. Indeed $M/(y^M-1)$ tends to $1/\log_p y$ and $y^{M-1}$ tends to $y^{-1}$, whereas $j,y^j$ are integral and the bounded part times $M$ tends uniformly to zero. If $B=0$ then $A\ne0$ when the pole has positive order. If $B\ne0$, arithmetic Frobenius sends $A/B$ to $A/B+d$ with $d=-5\log_p(\bar\pi)/\log_p(1+p)\ne0$. Consequently $A/B$ is outside $\mathbf Q_p$. The continuous affine function $A+Bj$ on compact $\mathbf Z_p$ has absolute value bounded above and bounded away from zero. This proves the claimed valuation uniformly for the polar tame projection.

Recover each raw mass by Fourier inversion on $\mu_{p-1}$. Its polar component has a coefficient of modulus one times $(p-1)^{-1}$. Every other tame component is integral by the original elliptic pseudomeasure, with the unit-restriction Euler factors included. Thus once the polar coefficient has negative valuation the bounded remainder does not change it. This proves (2). When $h_p\ge4$ the original full additive bounded measure gives integrality of all these masses. The same statements hold after every embedding over the marked prime, because Galois acts by unit reindexing.

At the opposite prime use [the opposite denominator comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (8)–(12). For $u,v\in U$ the bounded measure used there satisfies
$$
                          \mathcal A^{uv^5}=[v]_*\mathcal A^u .        \tag{3}
$$
This follows in every frequency block by the bijection $s\mapsto vs$ among all fifth roots, including when none exists. At least one coset has nonzero bounded measure: otherwise their weighted sum would have zero units-only $(5p-10)$th moment, contradicting (12) of that comparison. On a nonzero coset let $\mu$ be its minimum coefficient valuation and $\ell$ the first index attaining it in the Amice series for one representative. A unit change $T\mapsto(1+T)^v-1$ preserves $\mu$ and the order $\ell$ of the reduction after division by $p^\mu$. In particular, uniformly on this coset, the value of its bounded series at any primitive $p^m$ parameter has valuation $\mu+\ell/\varphi(p^m)$ for all large $m$. The raw coefficient differs after normalization from this value by $O(p^{2m-4})$, uniformly on units. All other cosets satisfy the general lower bound $v_{\bar{\mathfrak p}}R_m(u)\ge-3m$. Hence
$$
   \log\max(1,|R_m(u_1)|_{\bar{\mathfrak p}},\ldots,
                           |R_m(u_g)|_{\bar{\mathfrak p}})
                         =(3m+O_p(1))\log p .                         \tag{4}
$$
Under each embedding over the opposite prime the tuple still covers every fifth-power coset. Thus (4) computes the contribution at *every* such embedding. At fixed $p$ the remaining finite-place height contribution is $O(1)$ since the bad denominators away from $p$ are uniformly bounded in $m$. Only the marked prime can change branch. As $p$ splits in $K$, the averages of the two sorts of $p$-adic embeddings each have total weight $1/2$ in the absolute height.

## Mean archimedean height over the actual conjugates

Use the multiplicative transforms $\Theta_{DG,Q},\Theta_{J,Q}$ in (13)–(15) of the opposite comparison, with $Q=p^j$ the primitive conductor. There we proved $\|\Theta_{DG,Q}\|_\infty\ll Q^{1/2}(1+\log Q)$ and $\sum_{\operatorname{cond}\vartheta=Q}|\Theta_{J,Q}(\vartheta)|^4\ll_\varepsilon Q^{1+\varepsilon}$. The primitive transform of $J$ is a bounded linear combination, with bounded coefficients, of $L(1/2,\nu_\vartheta)$ for Hecke characters of $K$ of conductor norm $\asymp Q$ and fixed angular types. In particular their analytic conductors are also $\asymp Q$. [Han Wu, Burgess-like subconvexity for GL(1), Theorem 1.1](https://arxiv.org/pdf/1604.08551#page=3) gives
$$
                 \|\Theta_{J,Q}\|_\infty\ll_{\varepsilon}
                              Q^{1/4-\Delta+\varepsilon}.
$$
The estimate applies to all the surviving old characters. Fixed old Euler factors and generator phases are uniformly bounded. Combining the maximum and fourth moment gives $\sum_{\operatorname{cond}\vartheta=Q}|\Theta_{J,Q}(\vartheta)|^8\ll_\varepsilon Q^{2-4\Delta+\varepsilon}$.

Let $U_N=(\mathbf Z/N)^\times$. With the unnormalized multiplicative transform and its $1/\varphi(N)$ inverse, Parseval on the finite unit group gives
$$
 \frac1{\varphi(N)}\sum_{u\in U_N}|R_m(u)|^2
   =\frac1{\varphi(N)^2}\sum_{\vartheta}
           |\Theta_{DG,N}(\vartheta)|^2|\Theta_{J,N}(\vartheta)|^8
     \ll_\varepsilon N^{1-4\Delta+\varepsilon}.                       \tag{5}
$$
Indeed at conductor $Q$ the summands total $O_\varepsilon(Q^{3-4\Delta+\varepsilon})$. The imprimitive transform is the one at its primitive layer. The trivial term is zero by oddness. Summing over the powers of $p$ and using $\varphi(N)\asymp N$ gives (5).

Inertia at the opposite place has full image on the $\bar\pi$-torsion in $U_N$. On this connected ordinary line its action is cyclotomic times an unramified character by the determinant and the étale line. The local base field at the split good place is $\mathbf Q_p$, so cyclotomic inertia surjects onto $U_N$. Consequently conjugation over $K$ in the formula for $R_m$ applies the **same** fifth-power unit shift to all coordinates, uniformly over $U_N^5$. The average of $|R_m(u_i)|^2$ over embeddings extending either complex embedding of $K$ is at most $g$ times the mean in (5); a conjugate complex orientation has the same absolute values. This remains true if different indices happen to have equal values. Since $g\le5$, the sum of the average squares over the tuple has the same bound. Jensen's inequality and $\max(1,|z_1|,\ldots,|z_g|)^2\le1+\sum_i|z_i|^2$ give an average logarithmic positive archimedean contribution at most
$$
                (1/2-2\Delta+\varepsilon)\log N+O_\varepsilon(1).    \tag{6}
$$

For $h_p\ge4$ add (6), half of (4), and the fixed bad-place contribution. Dividing by $\log N$ and letting $\varepsilon$ decrease proves the first line of (1). For $h_p<4$, half of (2) as a denominator contribution and half of (4) already give $2\log N+O_p(1)$, and the archimedean terms are nonnegative. This proves the second line. The finite-place signs used here are the usual signs in the definition of a projective height and involve no assumption on the support of a numerator. To deduce finiteness at infinitely many study primes from this dichotomy one would still need an independent lower estimate excluding the smaller height growth along infinitely many of these native towers.

## A comparison on the same elliptic curve at exactly the lower geometric scale

The formal trace law, the fifth-power Galois action and the opposite denominator alone allow height growth $3/2$. Here is an actual elliptic example, retaining the curve and old division grid, on split primes with $5\nmid p-1$. It uses a different finite character from the one in the native convolution. For $M_0=90$, $B=b\Omega/M_0$ and the same primitive $\chi=\eta^{-1}$ set
$$
       G_4(z)=\frac16\sum_{b\bmod M_0}\chi(b)^4 Z(z+B),\qquad F=D^2G_4 .
$$
As above extend the character by zero off the original units, even if its fourth power has smaller minimal conductor. Its sum on the units is zero by its nontrivial restriction to $\mu_6$, so $G_4$ is elliptic. In fact $F=-\frac16\sum_b\chi(b)^4\wp'(z+B)$ is algebraic over $K$ with its original marking: Galois permutes the old points by multiplication by an element of $\ker\eta$. This follows also from the CM action $\eta(a)a$ modulo $90$ and $\eta(v)=v^{-1}$ on units. Its triple poles at the distinct old support have nonzero principal parts. At the origin it is regular and not identically zero. Since $G_4(vz)=v^3G_4(z)$ for $v\in\mu_6$, we have $F(vz)=vF(z)$. Its order $j$ at zero is positive, and its first coefficient in the algebraic parameter is a unit outside finitely many primes.

Put $\rho=\bar\pi$ and choose primitive $Q_m\in E[\rho^m]$ with $[\rho]Q_{m+1}=Q_m$. For a unit index $u\bmod p^m$ its fifth root $s$ is unique. In the same division field as the native opposite coefficient put
$$
       x_m(u)=\chi(\rho)^{4m}\rho^{-3m}F([s]Q_m).
$$
For each $u$, summing this over the $p$ lifts of $u$ at the next layer gives $x_m(u)$ exactly. Indeed their fifth roots give every lift of $s$. For the shifted zeta function the unweighted isogeny distribution is $\sum_{T\in E[\rho]}Z(z+B+T)=\rho Z(\rho(z+B))$: residues and the antiholomorphic terms agree and oddness fixes the constant in the untranslated formula. Changing $b$ to $\rho b$ and differentiating twice therefore gives
$$
             \sum_{T\in E[\rho]} F(z+T)
                       =\chi(\rho)^{-4}\rho^3 F(\rho z).
$$
Over $K$ the Galois action on $u$ is the same fifth-power shift as before. The six actual rotations match as well. In the native row, for a global unit $v$ with marked residue $v_{\mathfrak p}$, both input functions $DG,J$ have weight $-1$, so changing the argument of each Fourier coefficient by $v_{\mathfrak p}$ multiplies it by $v$. Hence $R_m(v_{\mathfrak p}^5 u)=v^5R_m(u)$. In the comparison, the integer index $v_{\mathfrak p}$ acts on the opposite $Q_m$ as $[\bar v]$, and $F([\bar v]Q_m)=\bar v F(Q_m)=v^5F(Q_m)$. This is why the fourth power of the old character occurs in this example.

At the marked place, $[s]Q_m$ reduces injectively on the étale $p$-torsion and cannot meet an old pole. The comparison is integral there. At the opposite place its valuation is $-3m+j/\varphi(p^m)$ for all sufficiently large split primes and $m$: a primitive formal ordinary torsion parameter has valuation $1/\varphi(p^m)$, and the remaining factor of $F$ is an integral unit near zero. This holds over every embedding at the opposite place. Finally $h_{\rm abs}(F([s]Q_m))=O(1)$ uniformly in these torsion points. Indeed the $x$-coordinate height differs from twice the canonical height by a bounded term, the latter vanishes on torsion, and a fixed rational function on a fixed elliptic curve has height bounded above by a fixed multiple of $1+h(x)$. The projective height inequalities for a product and its inverse factor then give
$$
                 h_{\rm abs}([1:x_m(u)])=\tfrac32 m\log p+O(1),
$$
since $h_{\rm abs}(\rho)=\frac12\log p$ and the multiplier $\chi(\rho)$ is a root of unity. These points realize the same trace and rotation laws with height below the upper cutoff in (1). Any use of the geometry to establish the larger growth for the native row must distinguish its original first-slot character and all five factors.
