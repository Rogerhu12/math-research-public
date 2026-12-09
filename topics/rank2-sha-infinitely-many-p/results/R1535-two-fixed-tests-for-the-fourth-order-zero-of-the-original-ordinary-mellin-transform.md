# R1535 — 两个固定构造读取原ordinary Mellin四阶零

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md)。以下保留全部证明正文。

# Two fixed integrality tests at all ordinary primes and the inert radii of the marked elliptic function

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and use the differential $dx/(2y)$, the Néron coordinate $t=-x/y$ and the additive uniformizer $z=\log_E(t)=t+\cdots$. Let $\Lambda=\Omega\mathcal O_K$ with $\Omega$ purely imaginary and keep the primitive conductor $(90)$ and the character $\eta$ of the original arithmetic Grossencharacter $\psi$. With the original 648 points $\mathcal A=(\ker\eta)\Omega/90$ put
$$
 G(P)=\sum_{A\in\mathcal A}\left(Z_A-\frac{x(A)^2y(A)}{x(P)^3-x(A)^3}\right),
 \qquad G(\exp_E z)=\sum_{n\ge1} a_n z^n .
$$
Here $Z_A=\zeta(z_A)-\bar z_A/A_\Lambda$ are the completed torsion zeta values. Their sum vanishes by the central zero of $E$. The series has terms only at $6\mid n$ and $a_n/\delta$ is rational. Indeed the orbit is defined over $K$, conjugation sends its initial mark to its negative, and $x(-A)^2y(-A)=-x(A)^2y(A)$. Its coefficients in $t$ are integral at good primes outside a fixed finite set, as all marked points retain their exact order. At $6\mid n$, $n>0$, its additive coefficient is $(90/\Omega)^{n+1}L(\bar\psi^{\,n+1},n+1)$. The lattice series here is absolutely convergent. In particular these $a_n$ are nonzero, and $\log |a_n|=O(n)$ in both directions by the absolutely convergent Euler product, which tends to one after removing its displayed period. These assertions and the following precise marking are proved in [the ordinary comparison for the complete marked function](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md).

At a sufficiently large split prime $p$ use the marked embedding into the completed unramified ring $I$, $\pi=\psi(\mathfrak p)$ for the connected prime, $\gamma=1+p$ and the ordinary differential normalization $z=\Omega_p\log(1+u)$ with $\Omega_p\in I^\times$. The additive Amice transform of the original measure $\mu$ is $G(\iota(u))$. For $\rho_\alpha f=f\circ[\alpha]$ the transform of its restriction $\mu^\times$ to the units is $G^\circ=(1-(\pi/p)\rho_\pi)G$. Write $C_p(X)$ for the trivial tame component of that multiplicative unit measure, identifying $[\gamma]=1+X$. The exact comparison with the one-sided characteristic series, including the translated origin, gives
$$
 \operatorname{ord}_{X=0} C_p(X)\ge 2+
   \operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
A positive excess is at least two. The one-sided extension, the rank and the parity are those of [Coates–Liang–Sujatha, §2, especially (24), (26)–(28), (32) and (37)](https://arxiv.org/pdf/0901.3832#page=6). We construct two different fixed series for which coefficientwise local integrality is equivalent to the single condition $C_p(X)\in X^4 I[[X]]$ at **every** such ordinary prime. No generation or Wieferich condition on a list of rational or CM numbers is required.

## An elliptic difference equation over a two-variable rational function field

Take the algebraically independent parameters $Z,W$. For $a\ge1$, $b\ge0$ set $\alpha=a+b\delta$. Define
$$
 \begin{split}
 L&=\sum_{a,b}Z^aW^b(\rho_\alpha-1)^4(\rho_{\alpha+1}-1)^4,\\
 \tau_n(Z,W)&=\sum_{a,b}Z^aW^b(\alpha^n-1)^4((\alpha+1)^n-1)^4,\\
 F(Z,W;t)&=\sum_{n\ge1}\frac{a_n}{\tau_n(Z,W)}
                 \bigl(\log_E t\bigr)^n .                         \tag{1}
 \end{split}
$$
Each sum defining a matrix entry of $L$ on a finite Néron jet is a rational function. Indeed $[\alpha](t)=\exp_E(\alpha\log_E(t))$ makes the fixed-degree entry a polynomial in $a,b$, with bounded degree for that jet. Summing integer powers uses only denominators which are powers of $1-Z$ and $1-W$. The matrices themselves have integral Gauss norm outside the fixed excluded primes. After multiplication by such powers, their finitely many numerator coefficients are integral, since the original $Z,W$-Taylor coefficients are all integral: both CM pullbacks act on the integral Néron parameter. In the additive coordinate the operator is diagonal on positive powers, with eigenvalues $\tau_n$. Each is nonzero even at $W=0$ by the coefficient $a=2$. Thus (1) is the unique zero-constant solution of $LF=G$ on all formal jets. It is defined over $K(Z,W)$ independent of the study prime.

Use the Gauss extension of the marked valuation, with both residue variables algebraically independent. Put $Q=p-1$ at a split prime and $Q=p^2-1$ at an inert prime. For all sufficiently large good $p$ one has the **exact** content
$$
 v_{\rm G}(\tau_n)=
 \begin{cases}
 0 & Q\nmid n,\\
 4(1+v_p n)&Q\mid n .
 \end{cases}                                                       \tag{2}
$$
The Gauss order is the minimum of the orders of the Taylor coefficients, since the denominators $1-Z,1-W$ and their constant terms are units. The values of $\alpha$ run over the whole residue field $k$, of cardinality $Q+1$. If $Q\nmid n$ let $H$ be the proper subgroup of $n$-th roots in $k^\times$. For index at least three the union $H\cup(H-1)\cup\{0,-1\}$ has size strictly below $\#k$. For index two, the quadratic character $\chi$ gives $\sum_{x\in k}\chi(x(x+1))=-1$, by counting the solutions to $y^2=x(x+1)$ after factoring $(2x+1)^2-(2y)^2=1$. Together with the two linear character sums this gives at least $(\#k-5)/4$ values with both $\chi(x)=\chi(x+1)=-1$. Thus one coefficient is a unit. When $Q\mid n$, at least one of $\alpha,\alpha+1$ is a unit. Its $n$-th power is $1$ modulo $p^{1+v_p n}$, by unramifiedness and the binomial theorem. At $a=p,b=0$, the coefficient has precisely four times this valuation by $v_p((1+p)^n-1)=1+v_p n$.

At an ordinary prime the equivalence is
$$
  F\in\mathcal O_{\rm G}[[t]]\quad\Longleftrightarrow\quad
                       C_p(X)\in X^4 I[[X]].                        \tag{3}
$$
Here one may extend scalars to the completion of $I[Z,W]_{(p)}$ with residue field $k_I(Z,W)$; coefficient integrality there detects exactly the original Gauss valuation. All the jet operations in the proof are on the fixed Néron lattice after this flat scalar extension. Tame idempotents with unit denominator split it. A parameter in which the tame action is diagonal is obtained integrally by averaging $\epsilon^{-1}[\epsilon](t)$ over $\epsilon\in\mu_{p-1}$. On the sum of the nontrivial summands, all diagonal entries of $L$ are units by (2). Hence this part of $L$ is integrally invertible on each jet and on the inverse limit.

On the tame invariant, zero-constant space set $N=(\rho_\gamma-1)^4$. For each $\alpha$ at least one of $\alpha,\alpha+1$ is a $p$-adic unit $c$. On this space $\rho_c=(1+(\rho_\gamma-1))^d$ with $d=\log\langle c\rangle/\log\gamma\in\mathbf Z_p$. The quotient $(\rho_c-1)/(\rho_\gamma-1)$ is therefore integral. This identity follows from integral binomial expansion and continuity in $d$; the difference operator is topologically nilpotent on each finite jet, being triangular with diagonal in $pI$. Consequently each summand defining $L$ factors through $N$ with an integral quotient. The summed quotient $U=N^{-1}L$ has rational matrix entries in $Z,W$ on the positive-degree jets: $N^{-1}$ is a fixed matrix over the fraction field on these jets and adds no horizontal denominator. The summed quotient is integral in Gauss order, by the same Taylor-coefficient argument as above. Its diagonal entries are $\tau_n/(\gamma^n-1)^4$ for $p-1\mid n$ and are Gauss units by (2). Thus $U$ is an integral automorphism of these jets, commuting with $N$ and with the CM endomorphisms. The decompositions and inverses commute with truncation.

For completeness, the tame part of $G$ lies in the image of $N$ on bounded additive transforms exactly when $X^4\mid C_p$. In the forward direction, restrict to the units after applying the tame projector; $\rho_\gamma$ preserves the unit restriction and induces multiplication by $[\gamma]$ on multiplicative measures. In the converse direction, lift $C_p/X^4$ from $\Gamma$ back to the units with the probability measure on $\mu_{p-1}$. Its integral additive transform gives the quotient for the tame part of $G^\circ$. One may subtract its constant, since $N$ kills constants. Recover the quotient for $G$ by the inverse of $1-(\pi/p)\rho_\pi$ on zero-constant integral series. This inverse exists compatibly on each jet, since $\pi/p$ is a unit, the diagonal of $\rho_\pi$ has entries $\pi^n$ at positive degrees, and its integral matrix is topologically nilpotent. This proves (3), including descent from the Gauss coefficient extension: the first four coefficients of $C_p$ vanish over that extension precisely when they vanish over $I$.

At an inert prime we obtain an unconditional radius for the original fixed coordinate without an ordinary unit-restriction argument. Solving the integral triangular system through degree $m$ costs at most the sum of its diagonal valuations. Therefore
$$
 v_{\rm G}([t^m]F)\ \ge\
   -4\sum_{j=1}^{\lfloor m/(p^2-1)\rfloor}(1+v_p j)
   \ \ge\ -\frac{4mp}{(p-1)(p^2-1)} .                              \tag{4}
$$
In particular the radius in $t$ is at least $p^{-4p/((p-1)(p^2-1))}$ there, and the sum of these logarithmic radius losses over all sufficiently large inert primes converges. Before degree $p^2-1$ every coefficient is Gauss integral. This gain uses the full two-dimensional residue range of $a+b\delta$.

## The complex growth and a remaining horizontal specialization issue

There exists an open complex neighborhood of $(Z,W)=(1/2,0)$ where the solution, viewed as a function of the additive complex variable $z$, is entire of order exactly $1/8$. Put $u=-\log Z$ near $\log 2$ and let $m_j=\sum_{a,b}Z^aW^b\alpha^j$. On a smaller neighborhood the exponential generating function is
$$
 \sum_{j\ge0}m_j\,s^j/j!
       =\frac{Ze^s}{(1-Ze^s)(1-We^{\delta s})}.
$$
There is a single nearest pole $s=u$, separated by a common circle $|s|=R>|u|$ from all the others. Thus $m_j/j!=(1-We^{\delta u})^{-1}u^{-j-1}+O(R^{-j})$ uniformly on smaller closed neighborhoods. The top term of the polynomial defining $\tau_n$ is $\alpha^{4n}(\alpha+1)^{4n}$ before expansion. Its moment is $\sum_{j=0}^{4n}\binom{4n}{j}m_{8n-j}$. The normalized $j$-th term tends to $(u/2)^j/j!$ after dividing by $(8n)!(1-We^{\delta u})^{-1}u^{-8n-1}$. The ratio $\binom{4n}{j}(8n-j)!/(8n)!$ is bounded by $1/j!$, giving uniform summability. The remaining finitely many binomial products have degree at most $7n$ and their moments total at most $O(C^n(7n)!)$ for a fixed $C$. Consequently
$$
 \tau_n(Z,W)\sim
 \frac{e^{u/2}(8n)!}{(1-We^{\delta u})u^{8n+1}}.                   \tag{5}
$$
For all small $n$ nonvanishing near $(1/2,0)$ follows by positivity at that point, after shrinking once more. Formula (5) and the growth of the actual $a_n$ give the stated order via $\limsup n\log n/(-\log|[z^n]F|)$. In the elliptic coordinate $t$ the substitution is $z=\log_E(t)$; (5) describes the entire function before that substitution.

The one-variable face $W=0$ illustrates the horizontal issue. Its rational coefficients again have exact order (2) at split primes. For $p-1\mid n$ the first nonzero layer has the following uniform reduction in $\mathbf F_p(Z)$:
$$
 \frac{\tau_n(Z,0)}{(pn)^4}\equiv
 (1+Z^{-1})\frac{Z^p(1+Z^p)(1+10Z^p+Z^{2p})}{(1-Z^p)^5}\pmod p.   \tag{6}
$$
Indeed at $a=pb$ and $pb-1$ the surviving coefficient is $b^4\bmod p$. At other $a$ both neighbors are units and a further four powers of $p$ are available. Now sum $\sum_{b\ge1} b^4 (Z^p)^b$. For example the displayed value at $Z=2$ is a unit for all sufficiently large $p$. On the other tame components, $\tau_n(Z,0)\bmod p$ depends just on the residue of $n$ modulo $p-1$ for positive $n$, and its zeros can recur at arbitrarily many indices. In both variables, multiplying $\tau_n$ by $(1-Z)^{8n+1}(1-W)^{8n+1}$ gives a polynomial of degree $O(n)$ in each variable. A common horizontal denominator for the solution through degree $m$ can include the product of the nonconstant numerators through $n=m$, of degree $O(m^2)$. Formula (4) is a vertical Gauss estimate. Controlling specialization at a fixed horizontal point, or taking a residue there with a denominator bound uniform in $m$, requires control of these other zeros and their collisions.

## A single Bernoulli series over the original coefficient field

Let $B_n$ be the Bernoulli numbers defined by $z/(e^z-1)=\sum B_n z^n/n!$. Consider the fixed univariate germ in the Néron coordinate
$$
 \mathcal S(t)=
  \left.\frac{d}{dz}\sum_{n\ge1}a_n(B_n/n)^4 z^n
             \right|_{z=\log_E(t)} .                               \tag{7}
$$
Its quotient by $\delta$ has rational coefficients. For every sufficiently large split prime,
$$
 \mathcal S(t)\in I[[t]]
       \quad\Longleftrightarrow\quad C_p(X)\in X^4 I[[X]].          \tag{8}
$$
The auxiliary integer in the following local proof can vary freely with $p$ and does not occur in (7).

Choose a positive integer $c>1$ primitive modulo $p^2$. The integral Amice series
$$
 b_c(u)=\frac1u-\frac{c}{(1+u)^c-1}
$$
defines a bounded measure $\beta_c$ on $\mathbf Z_p$. Indeed the unit $((1+u)^c-1)/(cu)$ has constant one, so the pole at zero cancels integrally. Substitution $u=e^z-1$ gives its $(n-1)$-st moment $(1-c^n)B_n/n$ for $n\ge1$. Averaging the series over all $p$-th roots in the multiplicative variable gives $b_c((1+u)^p-1)$, by the partial-fraction identity for the $p$-th roots and by $(c,p)=1$. Hence the contribution of $p\mathbf Z_p$ to this moment is $p^{n-1}$ times the original. On the units define the multiplicative measure $\theta_c=x^{-1}\beta_c|_{\mathbf Z_p^\times}$. In the product of the total quotient rings of the multiplicative tame components take
$$
             \mathscr B=\theta_c/(1-[c]).
$$
On every nontrivial tame component the denominator is a unit, since the residue of $c$ generates $\mathbf F_p^\times$. On the trivial component, $1-[c]$ is $X$ times a unit since $\langle c\rangle$ generates $1+p\mathbf Z_p$. The numerator is a unit there: at $n=(p-1)p^j$ the $n$-th moments of $\theta_c$ are $(1-c^n)(1-p^{n-1})B_n/n$, all $p$-adic units by $v_p(1-c^n)=1+v_p n$ and von Staudt–Clausen. Their limit at the origin is still a unit. For every $n>0$, evaluation of $\mathscr B$ at the algebraic character $x\mapsto x^n$ gives $(1-p^{n-1})B_n/n$, since $1-c^n\ne0$. This also proves independence of $c$ in the total quotient ring by uniqueness on each weight branch.

The product $\lambda=\mu^\times\mathscr B^4$ in the multiplicative measure algebra is integral if and only if $X^4\mid C_p$, by the simple pole with unit numerator just proved. In that event extend the resulting measure on the units by zero to $\mathbf Z_p$; write $A_\lambda$ for its additive Amice series expressed in the elliptic coordinate. At positive $n$, its coefficient in $z$ is
$$
 [z^n]A_\lambda
   =a_n(1-\pi^{n+1}/p)(1-p^{n-1})^4 (B_n/n)^4 .
$$
In fact an additive Amice series expressed at $z$ has coefficient the $n$-th moment divided by $\Omega_p^n n!$. The factor involving $\pi$ is exactly the unit restriction of the original measure. The unspecified constant of $A_\lambda$ disappears under the integral invariant derivative $d/dz=(dt/dz)d/dt$. Thus
$$
 \frac{d}{dz} A_\lambda
     =(1-(\pi^2/p)\rho_\pi)(1-\rho_p)^4\,\mathcal S.               \tag{9}
$$
The coefficient $\pi^2/p$ is integral. On zero-constant integral series $1-\rho_p$ and $1-(\pi^2/p)\rho_\pi$ have integral inverses on all jets by the same triangular nilpotence argument used in (3). The original series has no terms of degree one in $z$ and $\mathcal S(0)=0$. It follows that (9) implies the forward integrality assertion for $\mathcal S$. In particular the derivative in (7) removes the negative power of $p$ which would otherwise occur in the ordinary cyclotomic Euler operation $p^{-1}\rho_p$.

Conversely if $\mathcal S$ is integral, let $\nu$ be the bounded additive Amice measure with transform given by the right side of (9); at this point we do not assume $\lambda$ integral. Coefficient comparison gives, for all $n>0$,
$$
 \Omega_p\int_{\mathbf Z_p} x^{n-1}\,d\nu(x)
   =\left(\int_{\mathbf Z_p^\times}x^n\,d\mu^\times(x)\right)
             \left((1-p^{n-1})B_n/n\right)^4.
$$
The left side is bounded for all such $n$. On the right choose $n=(p-1)p^j$ with $j\to\infty$. The value is exactly $C_p(\gamma^n-1)\mathscr B_{\rm triv}(\gamma^n-1)^4$. Since $\mathscr B_{\rm triv}$ has a simple pole with unit numerator, an order less than four for $C_p$ would make valuations tend to minus infinity. This proves (8).

The complex behavior of this scalar germ is different from (5). For positive $6\mid n$, $\log|[z^{n-1}]\mathcal S(\exp_E z)|=4n\log n+O(n)$, by the classical Bernoulli evaluation $|B_n|=2n!\zeta(n)/(2\pi)^n$ for even $n$ and the nonzero primitive lattice moments above. Thus it has factorial growth of Gevrey order four and zero complex radius. Composition with the locally convergent invertible parameter $z(t)$ preserves zero radius.

A negative ordinary valuation of any coefficient of (1) in Gauss norm, or of (7) in ordinary scalar norm, therefore proves finiteness of the usual primary group at that very prime. A cofinite set of ordinary primes with infinite usual primary group would make one and the same rational scalar series $\mathcal S/\delta$ integral there. On the two-variable Gauss side the conditional ordinary radii and the unconditional inert radii have a summable vertical loss away from finitely many primes, and (5) gives the indicated complex growth on an open set of parameter values. An infinitude of split primes with nonintegral coefficients of either fixed solution has not been deduced. In particular a horizontal specialization bound for (1) and an arithmetic constraint on the denominators of the Gevrey-four germ (7) are separate missing inputs.


## 补证：真实水平特化分母与其无穷素因子

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-horizontal-cost-and-the-actual-new-denominator-primes-of-a-fixed-specialization-of-the-elliptic-difference-equation.md)。以下保留全部证明正文。

# The horizontal cost and the actual new denominator primes of a fixed specialization of the elliptic difference equation

Use the ordinary marked elliptic function $G$, the Néron coordinate $t=-x/y$, and the additive coordinate $z=\log_E(t)$ of [the two fixed integrality tests](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md). For $6\mid n$, $n>0$, its coefficient $a_n=[z^n]G(\exp_E z)$ is nonzero and $a_n/\delta$ is rational, where $\delta^2=-3$. The coefficients satisfy $\log|a_n|=O(n)$ in both directions. The complete 648-element orbit remains in $G$ throughout.

Restrict the Gauss operator there to $W=0$. Write
$$
 P_n(x)=(x^n-1)^4((x+1)^n-1)^4,\quad
 \tau_n(Z)=\sum_{a\ge1}P_n(a)Z^a,\quad
 J_n(Z)=(1-Z)^{8n+1}\tau_n(Z)\in\mathbf Z[Z].
$$
Put $c_n=\operatorname{cont}(J_n)>0$. For the logarithmic Mahler measure one has
$$
                 \log M(J_n/c_n)=8n\log n+O(n).                    \tag{1}
$$
Moreover for any fixed rational $0<r<1$, the logarithm of the positive numerator of $\tau_n(r)$ in lowest terms is $8n\log n+O_r(n)$. On the subsequence $6\mid n$, at least $7n\log n-O_r(n)$ of this logarithmic numerator survives in the denominator after division of $a_n/\delta$ by $\tau_n(r)$.

Indeed $\deg J_n\le8n+1$ by finite differences. Its first nonzero Taylor coefficient occurs at degree two and equals $(2^n-1)^4(3^n-1)^4$, so $\log c_n=O(n)$. On multiplying out $(1-Z)^{8n+1}$, the sum of absolute values of the resulting coefficients is at most $(8n+2)2^{8n+1}(8n+3)^{8n}$. This bounds $M(J_n)$ from above. At each fixed $0<r<1$, the pole of the exponential moment generating function $re^s/(1-re^s)$ nearest zero is $u=-\log r$. As in (5) of the linked proof,
$$
                \tau_n(r)\sim e^{u/2}(8n)!\,u^{-8n-1}.
$$
The inequality $|J_n(r)|\le(1+r)^{\deg J_n} M(J_n)$ follows by factoring into linear factors. Taking $r=1/2$ proves (1). At rational $r=A/B$ in lowest terms the denominator of $\tau_n(r)$ divides $(B-A)^{8n+1}$, by homogenizing $J_n$ to degree $8n+1$. This gives the asserted numerator size.

There is a single integer $D\ge1$ for which $D^{n+1} n!a_n/\delta$ is integral for every $n$. To see this in the actual parameter choose an affine neighborhood of the origin, defined over a fixed number field, on which $G/\delta$ is a regular function and the invariant vector field $\partial_z$ acts on the coordinate ring. Clearing finitely many denominators gives a fixed finite-type integral model on which $D G/\delta$ and $D\partial_z$ are regular, after scaling generators and the evaluation at the origin if necessary. More explicitly one may take an affine open in a projective integral Weierstrass model over the integers with the chosen coefficient ring inverted at fixed primes, and invert a denominator of $G$ nonzero at the origin. Its generators and their invariant derivatives are rational functions regular on this affine open. Choose the model generated over the ring of integers by these finitely many functions, including the inverted denominator. Multiplying each generator by a fixed integer makes its evaluation at the origin integral without changing the generic affine ring. Multiplying $\partial_z$ by a common integer makes its images of these new generators integral polynomials in the same generators. After scaling $G/\delta$ once on this ring, iteration and evaluation at the origin prove the assertion. Rationality then descends it to $\mathbf Z$. It follows that the rational numerator of $a_n/\delta$ has logarithmic size at most $\log(n!)+O(n)$, proving the stated survival bound.

## A specialization with infinitely many primes of nonintegrality in the Néron coordinate

Take $r=1/2$ and let
$$
 f(t)=\frac1{\delta}\sum_{n\ge1}\frac{a_n}{\tau_n(1/2)}
                                  (\log_E t)^n .
$$
For **every** finite set $S$ of rational primes there is a prime $p\notin S$ for which $f(t)\notin\mathbf Z_p[[t]]$. This concerns one fixed rational specialization, with no hypothesis on any Tate–Shafarevich group.

Here $\tau_n(1/2)$ is a positive ordinary integer, by the denominator computation above. For any finite $S$, there are arbitrarily large positive multiples of six $n$ for which the valuations of $\tau_n(1/2)$ at all $p\in S$ are bounded by a constant depending on $S$. Fix a positive multiple of six $n_0$. At an odd $p$ take $n\to\infty$ through integers congruent to $n_0$ modulo $(p-1)p^h$, with $h\to\infty$. On $\mathbf Z_p$ there is a bounded measure giving the residue class $b+p^j\mathbf Z_p$, $0\le b<p^j$, mass $r^b/(1-r^{p^j})$ for $r=1/2$. These masses are compatible by finite geometric summation. The denominators are units since $r\not\equiv1\bmod p$. Its additive transform is $1/(1-r(1+u))$, by finite geometric summation and passage to the limit at $|u|_p<1$. Equivalently, integrating any polynomial restricted to a finite collection of residue classes gives the same rational number as its complex geometrically weighted sum on the corresponding nonnegative integers. This last statement follows by differentiation of the finite geometric generating functions on the residue classes; differentiation is in the additive exponential parameter at zero.

The functions $x^n$ converge uniformly on $\mathbf Z_p$ to $x^{n_0}$ on the units and to zero on $p\mathbf Z_p$. Apply this also at $x+1$. Thus the $p$-adic limit of $\tau_n(r)$ is a rational number whose real value is the sum over $a\ge0$ with weights $r^a$, using $(x^{n_0}-1)^4$ when $x=a$ or $a+1$ is a $p$-unit and the value $1$ when $p\mid x$. Every summand is nonnegative and there are strictly positive ones. The term at $a=0$ vanishes. This nonzero rational limit proves the required local bound.

At $p=2$ use even $n$. One has $P_n(-1-a)=P_n(a)$ and $P_n(0)=P_n(-1)=0$. Rational power-sum inversion thus gives $\tau_n(1/Z)=-Z\tau_n(Z)$: the inverted expansion is $-\sum_{a\ge0}P_n(-a)Z^a$. The $2$-adic expansion of $\tau_n(2)$ has a unique term of least valuation at $a=2$. Indeed each term with $a\ge2$ has an odd neighbor $b\ge3$ among $a,a+1$, with $v_2(b^n-1)\ge2+v_2n$, and equality holds for $b=3$. The factor $2^a$ then singles out $a=2$. In particular
$$
                  v_2(\tau_n(1/2))=11+4v_2n .
$$
Choosing the congruences for the finitely many odd primes together and taking $n\equiv n_0\bmod 2^h$ and $n\equiv0\bmod6$ proves the simultaneous assertion.

Enlarge $S$ by the prime divisors of $D$ and by the fixed bad primes. For the indicated sequence of $n$, the part of $\tau_n(1/2)$ supported outside $S$ has logarithmic size $8n\log n+O_S(n)$. The absolute value of the nonzero integer $D^{n+1}n!a_n/\delta$ has logarithm at most $n\log n+O(n)$. Therefore at some $p\notin S$,
$$
             v_p\big(n!a_n/(\delta\,\tau_n(1/2))\big)<0.            \tag{2}
$$
If $f(t)$ were integral at this prime, repeated application of the integral invariant derivation $(dt/dz)d/dt$ would give $\partial_z^n f(0)\in\mathbf Z_p$. That derivative is exactly the argument of (2). This proves the claim in the Néron lattice and avoids identifying additive Taylor integrality with Néron integrality.

The fixed specialization in (2) can lose Gauss integrality through the moving horizontal factors. The proof gives no prescribed splitting type at the primes supplied by (2), and no nonintegrality of the generic Gauss solution at those primes. In particular the existence of these genuine scalar denominators does not prove any new prime of finiteness for the original usual primary group.

There is a simple comparison over $\mathbf Q(Z)$. The nonpolynomial series
$$
            H(Z,z)=\sum_{n\ge0}\frac{z^n}{\prod_{k=1}^n(Z-k)^8}
$$
has integral coefficients at every rational vertical Gauss valuation, since each denominator is monic. At every complex $Z$ outside the positive integers its specialization is entire of order $1/8$, by Stirling's formula or the consecutive-factor product. In particular $H$ is transcendental over $\mathbf Q(Z,z)$: an algebraic entire function of $z$ is a polynomial, whereas all these specialized coefficients are nonzero; a putative algebraic identity would specialize nontrivially at all but finitely many parameters. This illustrates the role of rationality over a number field and the full set of places in [Bost–Chambert-Loir, Theorem 6.1](https://arxiv.org/pdf/math/0702593). For the actual operator, (1) and (2) measure a horizontal cost which persists in its original elliptic coefficients.
