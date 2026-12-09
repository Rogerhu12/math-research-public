# R1539 — 仅检测原ordinary证书的固定椭圆Hurwitz级数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md)。以下保留全部证明正文。

# An elliptic Bernoulli–Hurwitz series with integral coefficients at inert primes and the original ordinary fourth-order test

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, the marked CM character $\psi$ and the differential $dx/(2y)$. Write $t=-x/y$, $z=\log_E(t)$ and $t_E(z)=\exp_E(z)$ in this coordinate. The original elliptic function and its coefficients are
$$
 G(P)=\sum_{A\in\mathcal A}
  \left(Z_A-\frac{x(A)^2y(A)}{x(P)^3-x(A)^3}\right),\qquad
       G(\exp_E z)=\sum_{n\ge1} a_n z^n .
$$
Here $\mathcal A=(\ker\eta)\Omega/90$ is the complete primitive orbit of 648 points. In particular $G(0)=0$, $a_n/\delta\in\mathbf Q$ and only $6\mid n$ occur. All local restrictions on this factor will use the original measure of $G$ and its primitive orbit. See [the ordinary Teichmüller comparison](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) and [the scalar Bernoulli and Gauss tests](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md).

Define rational elliptic Bernoulli–Hurwitz numbers by
$$
            J(z)=\frac{1}{t_E(z)},\qquad
              zJ(z)=\sum_{n\ge0} H_n z^n/n!,\quad H_0=1 .          \tag{1}
$$
The function in (1) is prescribed by the Néron parameter. The auxiliary logarithm used in the final answer is also independent of $p$. Let $A_m$ denote the coefficients of the classical Hecke series of $\psi^5$, with ideals prime to the fixed conductor, and put
$$
                l_5(T)=\sum_{m\ge1} A_m T^m/m .
$$
Its coefficients are rational and $A_m$ are integers by conjugate pairing and integrality. It has leading coefficient one. Removing the Euler factors of the fixed bad places throughout gives the same arguments. Our series is
$$
    \mathscr H(T)=\left.\frac{d}{dz}\sum_{n\ge1}a_n
                       (H_n/n)^4 z^n\right|_{z=l_5(T)} .             \tag{2}
$$
It belongs to $\delta\mathbf Q[[T]]$ and has constant term zero.

At every sufficiently large good split prime, with the original marked place and the unramified integer ring $I$, and at every sufficiently large inert prime, one has respectively
$$
 \begin{split}
     \mathscr H(T)\in I[[T]]
       &\quad\Longleftrightarrow\quad C_p(X)\in X^4 I[[X]],\\
     \mathscr H(T)/\delta&\in\mathbf Z_p[[T]]\quad
                                 \text{at inert }p.                 \tag{3}
 \end{split}
$$
Here $C_p$ is exactly the trivial tame component of the *original* unit-restricted measure, in the multiplicative coordinate $[\gamma]=1+X$ with $\gamma=1+p$. In particular every sufficiently large prime in the reduced denominator of a coefficient of $\mathscr H/\delta$ is a split prime of finite usual primary group. If only finitely many good split primes have finite usual primary group, then a single fixed finite set $S$ suffices for all the coefficients of $\mathscr H/\delta$ to lie in $\mathbf Z[1/S]$.

## The elliptic smoothing and its single ordinary pole

Fix a good split $p>5$, mark $\mathfrak p$, and write $\pi=\psi(\mathfrak p)$ with $\pi\bar\pi=p$ and $v_p(\pi)=1$. On the ordinary connected group use the Igusa isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over $I$, normalized so that $z=\Omega_p\log(1+u)$ with $\Omega_p\in I^\times$. For any integral power series in $u$ its bounded additive Amice measure on $\mathbf Z_p$ will be used with this same choice. We use $J$ also for the algebraic function $-y/x$ on $E$.

Take a positive integer $c>1$ generating $(\mathbf Z/p^2)^\times$. The series of $J_c=J-cJ\circ[c]$ at zero is integral: in the parameter $t$ its two simple singular terms cancel, and $[c]t/(ct)$ is a unit series. On $E$, the residues of $J(z)\,dz=-dx/(2x)$ are $1$ at $O$ and $-1/2$ at each of the two nonzero points of $E[\delta]$. Thus on the connected $p$-kernel the following meromorphic identity, including its scale, holds:
$$
       \sum_{V\in E[\pi]}J(P+V)=\pi J([\pi]P).                       \tag{4}
$$
Indeed $[\pi]$ permutes the two nonzero old poles, and at every pullback pole the two sides have the same residue for the invariant differential. Their difference is constant; inversion changes its sign, so it is zero. The same identity holds for $J_c$ because $[c]$ permutes $E[\pi]$. Thus the projection to units of the bounded measure $\beta_c$ of $J_c(\iota(u))$ has transform $J_c(P)-(\pi/p)J_c([\pi]P)$. This follows by averaging the $p$ translations of the multiplicative coordinate. This is the Euler operation on the auxiliary kernel. On $G$ itself it is still $G-(\pi/p)G\circ[\pi]$ with the original old orbit.

In the total quotient ring of the multiplicative measure algebra of $\mathbf Z_p^\times$ define
$$
        B_{E,p}=\frac{x^{-1}\beta_c|_{\mathbf Z_p^\times}}{1-[c]} .
$$
For every integer $n>0$ its value at the character $x^n$ is
$$
 B_{E,p}(x^n)=
    \Omega_p^{n-1}(1-\pi^n/p)H_n/n.                                \tag{5}
$$
In fact the $(n-1)$st moment of the unprojected $\beta_c$ is $\Omega_p^{n-1}(1-c^n)H_n/n$ by (1); (4) gives just the displayed Euler factor, while $1-[c]$ evaluates to $1-c^n$. This shows independence of the smoothing in the total quotient ring by uniqueness on each component.

One also has an exact integral comparison that pays the polar residue of (5). In the Igusa variable write
$$
 J(\iota(u))=\Omega_p^{-1}u^{-1}+R(u),\qquad R(u)\in I[[u]] .
$$
This follows by inverting $t(\iota(u))/u$, with constant term $\Omega_p$. Write $\mu_R$ for the bounded measure of $R$. Denote by $B_{\mathrm{cl},p}$ the ordinary Bernoulli pseudomeasure obtained, with the same smoothing, from $1/u-c/((1+u)^c-1)$. Restriction to the units and division by $x$ transform the contribution of $R(u)-cR((1+u)^c-1)$ into $(1-[c])x^{-1}\mu_R|_{\mathbf Z_p^\times}$. Consequently
$$
 B_{E,p}=\Omega_p^{-1}B_{\mathrm{cl},p}
                            +x^{-1}\mu_R|_{\mathbf Z_p^\times}.       \tag{6}
$$
The classical pseudomeasure is integral on the nontrivial tame components and is $X^{-1}$ times a unit on the trivial component. For the last assertion its smoothed moments $(1-c^n)(1-p^{n-1})B_n/n$ at $n=(p-1)p^j$ are units by von Staudt–Clausen and the valuation of $1-c^n$; taking the limit preserves their nonzero reduction. The denominator $1-[c]$ has exactly a simple zero there. It is a unit on every other component because $c$ is primitive modulo $p$. Equation (6) gives precisely the same simple pole with unit polar coefficient for the *elliptic* pseudomeasure, without assuming any equality of two $p$-dependent periods. In particular on positive multiples of $p-1$ it gives $v_p(H_n/n)=-1-v_p(n)$: $1-\pi^n/p$ is a unit, and the integral error in (6) cannot cancel the polar term. This is the needed ordinary von Staudt type denominator statement in the Néron marking. For the wider setting of elliptic Kummer congruences see [Katz, The Eisenstein Measure and $p$-adic Interpolation](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf).

## A fixed logarithm absorbing all five Igusa factors

Let $\sigma$ be the arithmetic Witt Frobenius of $I$. We first record the convention
$$
                    \Omega_p/\sigma\Omega_p=\bar\pi .               \tag{7}
$$
The reduction of $[\pi]$ on the ordinary CM curve is the arithmetic $p$-power Frobenius. Thus $[\pi]\circ\iota$ and $\sigma(\iota)\circ[p]_{\widehat{\mathbf G}_m}$ have the same reduction: in the Néron coordinate it is $\sigma(\bar\iota)(u^p)$. Reduction on these homomorphisms is injective. Indeed after composing with the inverse of an Igusa isomorphism it is reduction on endomorphisms of the formal multiplicative group, and a nonzero $b\in\mathbf Z_p$ gives nonzero $[b]$ after reduction, with first degree $p^{v_p(b)}$. The two homomorphisms are equal in characteristic zero. Taking their derivatives gives $\pi\Omega_p=p\sigma\Omega_p$, proving (7).

For $m$ prime to $p$ and $j\ge1$ the Euler factor of $\psi^5$ gives
$$
     A_{p^jm}-\bar\pi^5 A_{p^{j-1}m}=\pi^{5j} A_m .
$$
It follows coefficientwise after division by $p^jm$ that $l_5(T)-(\bar\pi^5/p)l_5(T^p)\in\mathbf Z_p[[T]]$. Put $H=l_5/\Omega_p^5$. Equation (7) implies $H-p^{-1}\sigma(H)(T^p)\in I[[T]]$. The Dieudonné–Dwork exponential criterion now gives the integral invertible parameter
$$
              u_5(T)=\exp(l_5(T)/\Omega_p^5)-1\in T I[[T]],
                          \qquad u_5'(0)=\Omega_p^{-5}.              \tag{8}
$$
See [Hazewinkel, Functional Equation Lemma, §§2.2–2.3](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf). In particular $l_5^{-1}(l_5(T)+l_5(S))$ is an integral formal group in the ordinary lattice and every scalar in $\mathbf Z_p$ induces an integral endomorphism by (8). This proves the requisite period relation directly. An arbitrary rescaling of the Néron parameter by an unramified unit would not justify the descent in (8).

Let $\mu^\times$ be the original bounded measure of $G$ restricted to $\mathbf Z_p^\times$. By (6) the product $\lambda=\mu^\times B_{E,p}^4$ is integral on the full multiplicative measure algebra exactly when $X^4$ divides $C_p$. When integral, extend it by zero to $\mathbf Z_p$ and take its additive Amice transform in the coordinate (8), writing $z=l_5(T)$. Its positive coefficient of degree $n$ in $z$ is
$$
    \Omega_p^{-4} a_n (H_n/n)^4
                 (1-\pi^{n+1}/p)(1-\pi^n/p)^4 .                    \tag{9}
$$
Indeed the original $n$th moment is $\Omega_p^n n!a_n(1-\pi^{n+1}/p)$. The four moments (5) introduce $\Omega_p^{4n-4}$ in addition, and a coefficient in the new chart divides the product by $(\Omega_p^5)^n n!$. In particular the scalar remaining in (9) is a single unit independent of $n$.

Take the invariant derivative $d/dz$, integral on the chart (8) since it is $\Omega_p^{-5}(1+u_5)d/du_5$. If $\rho_\pi$ now denotes the scalar endomorphism of this chart, the differentiated transform multiplied by $\Omega_p^4$ is
$$
           (1-(\pi^2/p)\rho_\pi)(1-(\pi/p)\rho_\pi)^4
                                                     \mathscr H(T). \tag{10}
$$
On series of zero constant the two operators have integral inverses on every finite jet: $\rho_\pi$ is triangular with positive-degree diagonal values $\pi^i$ and is topologically nilpotent there. The inverses are compatible under truncation. This proves integrality in (3) when the original divisibility holds.

Conversely, assume $\mathscr H(T)$ integral at this split prime. Let $\nu$ be the bounded additive Amice measure in $u_5$ whose transform is $\Omega_p^{-4}$ times (10); define its moments without presuming $\lambda$ integral. By comparison of coefficients of degree $n-1$ in $l_5(T)$ the $(n-1)$st moment of $\nu$ is exactly the formal product $\mu^\times(x^n)B_{E,p}(x^n)^4/\Omega_p^5$, for all $n>0$, using (9) and its factor of $n$. These moments are bounded. If the order of $C_p(X)$ were less than four, taking $n=(p-1)p^j$ and using the simple pole in (6) would make their valuations tend to minus infinity. This proves the reverse implication.

## The entire integer lattice at inert primes

Let $p>5$ be inert and $q=p^2$. Then $A_{p^{2j+1}}=0$, $A_{p^{2j}}=(-p^5)^j$ by the good Euler factor of $\psi^5$. Multiplicativity shows directly that $l_5(T)\in\mathbf Z_p[[T]]$. Its inverse for composition is integral as it has unit linear coefficient.

The original curve at this prime has $[-p]$ lifting $q$-power Frobenius. Its formal group over the unramified quadratic ring is a Lubin–Tate group for the uniformizer $-p$. In a strictly isomorphic integral parameter its logarithm is the Honda logarithm $\sum_{j\ge0}t^{q^j}/(-p)^j$. See [Hazewinkel, §8.3, in particular Proposition 8.3.6](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf). The marked differential is unchanged by the strict isomorphism; an additional integral unit scaling would also preserve the following valuations. In a finite extension take $\varrho$ with $v_p(\varrho)=1/(q-1)$. Scaling the Honda log by $t=\varrho X$ and dividing by $\varrho$ makes every coefficient integral since $(q^j-1)/(q-1)\ge j$. Its inverse has the same property. Integral strict changes of parameter preserve it, so $t_E(\varrho X)/(\varrho X)$ is a unit in the integral power-series ring. Formula (1) then gives
$$
 \begin{split}
   v_p(a_n)&\ge-\lfloor n/(q-1)\rfloor,\\
   v_p(H_n/n)&\ge v_p((n-1)!)-\lfloor n/(q-1)\rfloor.              \tag{11}
 \end{split}
$$
The first estimate uses $G\in\mathcal O_p[[t]]$, since the marked points have exact order prime to $p$. It uses the integral value group of the original coefficients to take the floor. For the second estimate invert $t_E(\varrho X)/(\varrho X)$ and take the coefficient of $X^n$. This treats $n$ divisible by $p$ without losing a further power of $p$.

Set $d=\lfloor n/(q-1)\rfloor$. Then $\lfloor(n-1)/p\rfloor\ge(p-1)d$ for $d\ge1$, since $d(p^2-1)-1\ge dp(p-1)$. The coefficient of $z^{n-1}$ before composition in (2) satisfies
$$
     v_p\{n a_n(H_n/n)^4\}
       \ge v_p(n)+4v_p((n-1)!)-5d\ \ge 0 .                          \tag{12}
$$
For $d=0$ the last inequality is immediate. Composing with the integral $l_5$ proves the inert assertion of (3). In fact in the additive variable the liminf of the valuation divided by $n$ is at least $4/(p-1)-5/(p^2-1)>0$; integrality in the fixed $T$-coordinate follows without requiring its logarithm to converge beyond the open unit disc.

## The complex size and the arithmetic consequence

The auxiliary factor also has a classical description in the same hexagonal lattice $\Lambda=\Omega\mathcal O_K$ with the specified differential. With $\zeta_\Lambda$ its Weierstrass zeta function,
$$
 J(z)=\tfrac32\zeta_\Lambda(z)-\tfrac{\delta}{2}\zeta_\Lambda(\delta z),
 \qquad
 \frac{H_n}{n}=(n-1)!\,\frac{\delta^n-3}{2}
            \sum_{0\ne L\in\Lambda} L^{-n}\quad(6\mid n,\ n>0).      \tag{13}
$$
The right side of the first identity is elliptic since $\eta(\delta L)=\bar\delta\eta(L)$ for the quasi-period map. The residues and parity agree with $-y/x$, proving the identity. The second follows by Laurent expansion at zero. The lattice sum is absolutely convergent. Factoring out $\Omega^{-n}$, its six shortest terms have sum six and the remaining absolute sum tends to zero as $n\to\infty$ through multiples of six. Likewise $|a_n|$ has an exponential upper and lower bound on this subsequence by the original absolutely convergent primitive Hecke series. It follows that
$$
      \log\left|n a_n(H_n/n)^4\right|=4n\log n+O(n),
                                 \qquad 6\mid n,\ n\longrightarrow\infty .
$$
The coefficients of $l_5$ grow at most polynomially by their ideal sum, so it and its inverse converge at the complex origin. In particular (2) still has zero complex radius; local invertible substitution cannot change zero into positive radius.

The ordinary equivalence in (3) and the one-sided Selmer bound for the original $C_p$ now give the denominator implication stated after (3). It concerns the usual primary group of $E_{225}/\mathbf Q$. The antecedent of the finite-$S$ assertion allows finitely many exceptional ordinary primes and the fixed finitely many bad primes; (12) removes every sufficiently large inert prime from $S$. The arithmetic property which would finish this approach is that the denominators of the fixed rational coefficients of (2) divided by $\delta$ use infinitely many distinct primes. Neither (12) nor the complex factorial size in (13) proves that property.


## 补证：真实五维顶形式群、原微分作用与Borel首分母

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-top-formal-group-of-a-fivefold-and-its-integral-differential-action-on-the-original-elliptic-factors.md)。以下保留全部证明正文。

# A geometric formal group and its integral differential action on the five marked elliptic factors

Let $E$ be $y^2=x^3+c_0$, with $c_0=225$, and let $D$ be differentiation in the invariant differential $\omega=dx/(2y)$. Put $K=\mathbf Q(\delta)$, $\delta^2=-3$. The parameter at the identity is $t=-x/y$, and $z=\log_E(t)$ has differential $\omega$. Use the original elliptic function
$$
 G(P)=\sum_{A\in\mathcal A}\left(Z_A-
       \frac{x(A)^2y(A)}{x(P)^3-x(A)^3}\right),\qquad
 G(\exp_Ez)=\sum_{n\ge1} a_n z^n,
$$
on the 648 primitive points of the original conductor-$90$ orbit. In particular $G(O)=0$, $a_n/\delta\in\mathbf Q$, and only multiples of six occur. Use $J=-y/x$, $zJ(\exp_Ez)=\sum H_nz^n/n!$. The series whose integrality detects fourth-order ordinary vanishing is
$$
      S(z)=\frac d{dz}\sum_{n\ge1}a_n(H_n/n)^4 z^n,\qquad
      \mathscr H(T)=S(l_5(T)),\qquad
      l_5(T)=\sum_{m\ge1} A_m(\psi^5)T^m/m .
$$
Here $\psi$ is the arithmetic CM character of $E$. At every sufficiently large good split prime, integrality of $\mathscr H$ is equivalent to $X^4\mid C_p(X)$ for the trivial tame component of the original unit measure. At good inert primes $\mathscr H/\delta$ is integral. The ordinary comparison uses the genuine local period $\Omega_p$, with $\Omega_p/\sigma\Omega_p=\bar\pi$, $\pi\bar\pi=p$, where $\pi=\psi(\mathfrak p)$ is the connected factor. These are the conclusions and conventions of [the elliptic Bernoulli–Hurwitz comparison](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md).

We construct a five-dimensional projective scheme whose one-dimensional top multiplicative formal cohomology carries the same integral test. Its normalized parameter also acts on functions on the five original elliptic factors. A fixed algebraic input for this action gives all the coefficients of a fourfold difference of $S$, including the lower Taylor terms created by changes of elliptic coordinates. We then locate the first ordinary denominator and the full ordinary radius after four scalar Borel divisions.

## Top formal cohomology of a fixed double cover

Work over $R=\mathbf Z[1/30]$. Let $B=(\mathbf P^1_R)^5$, with homogeneous pairs $(X_i,Z_i)$, and put $L=\mathcal O_B(2,2,2,2,2)$. Define the finite flat double cover $Y\to B$ by the algebra $\mathcal O_B\oplus L^{-1}$ with multiplication determined by the section of $L^2$
$$
        v^2=\prod_{i=1}^5 Z_i(X_i^3+c_0 Z_i^3).
$$
Indeed the individual double covers of $\mathbf P^1$ with these branch polynomials are $E$, with the deck involution $[-1]$. Tensoring their direct-image algebras and taking the invariants under the sign changes of total product one leaves exactly the two summands just displayed. Thus $Y$ is the finite quotient of $E^5$ by this group. The scheme is allowed to have singularities over crossings of the branch divisor.

For a nilpotent $R$-algebra $I$, consider the group $\Phi(I)=H^5(Y,1+I\otimes_R\mathcal O_Y)$ on the Zariski site, with multiplication of sections. On the product of the five usual torus charts set
$$
                 U=\frac{v}{\prod_{i=1}^5 X_iZ_i}.
$$
The top Čech class of $1-TU$ for $T\in I$ is a coordinate for $\Phi$. Here are the cohomology and the normalization. Use the iterated Čech complex, taking the two standard affine opens of each $\mathbf P^1$ successively. Their intersections and their inverse images in the finite cover are affine. For a square-zero layer the complex computes quasi-coherent cohomology. For the multiplicative nilpotent sheaf the same acyclicity on each intersection follows by the finite filtration by powers of $I$. The total complex computes its cohomology by the successive exact two-open resolutions. Its last term is the group of sections over the single product of the five intersections. Thus any element of this term supplies a top cocycle.

For every $R$-module $M$, the direct-image decomposition and the standard cohomology of the two line bundles on each $\mathbf P^1$ give
$$
 H^4(Y,M\otimes\mathcal O_Y)=H^6(Y,M\otimes\mathcal O_Y)=0,\qquad
 H^5(Y,M\otimes\mathcal O_Y)=M[U].
$$
These statements hold without a flatness condition on $M$. They follow also by the Laurent-monomial splitting of the product Čech complexes. In the summand from $L^{-1}$ one takes the constant Laurent coefficient after extracting $U$. The summand from $\mathcal O_B$ has zero top cohomology. For $I^2=0$ the coordinate maps $T$ to $-T[U]$. In a succession of square-zero extensions through the quotients by the powers of $I$, the degree-four nilpotent cohomology vanishes by induction, and the obstruction in degree six vanishes. Changing $T$ by $b\in I^j/I^{j+1}$ changes the class on that layer by $-b[U]$. Induction gives a bijective coordinate, functorial in $I$. This proves both formal smoothness and representability in the needed degree.

Over $\mathbf Q$, apply $-\log$ to the top cocycle and keep its $[U]$ coefficient. Even powers of $U$ lie in the first summand, and for odd $m$ the coefficient of $U^m$ is the product of the five constant coefficients of
$$
    \frac{\{Z(X^3+c_0Z^3)\}^{(m-1)/2}}{(XZ)^{m-1}} .
$$
Write $d_{6j+1}=\binom{3j}{j}c_0^j$ for $j\ge0$, and put $d_m=0$ at the remaining positive integers. The normalized formal logarithm in the displayed coordinate is consequently
$$
                  L_Y(T)=\sum_{m\ge1} d_m^5 T^m/m .                 \tag{1}
$$
This is the product-base version of the top-cohomology calculation in [Stienstra, *Formal Group Laws Arising from Algebraic Varieties*, Theorem 2 and §5](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/stienstra1.pdf). The calculation above gives the actual cocycle and establishes its coordinate property on this particular base.

The individual numbers $d_m$ also have an intrinsic elliptic interpretation with no period factor. Let $w=x^{-1/2}=z+\cdots$ at $O$. Then
$$
    y=-w^{-3}\sqrt{1+c_0 w^6},\quad
    \omega=\frac {dw}{\sqrt{1+c_0w^6}},\quad
    t=\frac{w}{\sqrt{1+c_0w^6}}.
$$
Lagrange inversion gives $m[t^m]\log_E(t)=[w^{m-1}](1+c_0w^6)^{(m-1)/2}=d_m$. In the parameter $w$, let $e_{6j+1}=\binom{-1/2}{j}c_0^j$, with $e_m=0$ in the other degrees. Then $\log_E(w)=\sum e_m w^m/m$, where the argument now denotes the $w$ coordinate. The change between $w$ and $t$ and its inverse are strict integral power series over $R$.

## Comparison with the Hecke parameter

Let $L_w(T)=\sum e_m^5 T^m/m$. Both $l_5^{-1}\circ L_Y$ and $l_5^{-1}\circ L_w$ are strict integral changes of coordinates outside the fixed bad primes, and so are their inverses. We give the argument at each reduction type, accounting also for the integral changes before taking fifth powers.

At an ordinary prime use the inverse Igusa chart from the elliptic Bernoulli–Hurwitz comparison. For $D_0(T)=\sum b_mT^m/m$ equal to either individual elliptic logarithm, $\exp(D_0(T)/\Omega_p)-1$ is an invertible integral parameter. Dieudonné–Dwork and $\Omega_p/\sigma\Omega_p=\bar\pi$ therefore give, for $(u,p)=1$,
$$
          b_{p^ju}\equiv\bar\pi b_{p^{j-1}u}\pmod {p^j}\qquad(j\ge1).
$$
Taking fifth powers preserves each congruence, with unit root $\bar\pi^5$. Applying Dieudonné–Dwork again makes both $\exp(L_Y(T)/\Omega_p^5)-1$ and $\exp(L_w(T)/\Omega_p^5)-1$ integral invertible parameters. The identical assertion for $l_5$ was proved from the good Hecke Euler factor. Composing these charts proves the strict integral assertion, without changing the differential by a $p$-dependent rational scalar.

At an inert prime the elliptic formal group is Lubin–Tate for $-p$ over the unramified quadratic ring. In either of the two parameters one can write
$$
        D_0(T)=\sum_{j\ge0}\frac{h(T)^{q^j}}{(-p)^j},\qquad q=p^2 ,
$$
with $h$ strict integral over the unramified quadratic integers, using the marked differential. The coefficients of $h$ are fixed by the square of arithmetic Frobenius. Consequently $h(T)^q\equiv h(T^q)\pmod p$, and raising congruent integral series to $q^{j-1}$ improves their congruence to at least $p^{2j-1}$. This gives $D_0(T)+D_0(T^q)/p\in\mathcal O_{K_p}[[T]]$, by cancellation of successive terms in the displayed logarithm. Thus $p\mid b_{pu}$, and
$$
              b_{p^ju}+p b_{p^{j-2}u}\equiv0\pmod {p^j}
                     \quad ((u,p)=1,\ j\ge2).
$$
It follows inductively that $v_p(b_{p^ju})\ge\lceil j/2\rceil$. The fifth-power logarithms $L_Y,L_w$ are therefore integral series with unit linear term. The same holds for $l_5$ by its inert Euler factor. The local conclusions descend coefficient by coefficient since all three logarithms have rational coefficients. In particular the formal group $\Phi$ has height one at ordinary primes and is isomorphic to the additive formal group over the inert integer rings. These properties are for this fivefold and its specified parameter.

The invariant differential of the resulting $w$ chart has an explicit differential equation. With $x=-c_0^5 T^6$ it is
$$
 \frac {dL_w}{dT}=
 {}_5F_4\left(\tfrac12,\tfrac12,\tfrac12,\tfrac12,\tfrac12;
                                    1,1,1,1;x\right),\qquad
 \{\theta^5-x(\theta+\tfrac12)^5\}\frac{dL_w}{dT}=0,\quad
 \theta=x\frac d{dx}.
$$
This follows by comparing successive coefficients. Geometrically the series is the diagonal of the five algebraic elliptic differentials $(1+c_0w_i^6)^{-1/2}dw_i$ after extracting their scalar factors. The marked function $S$ will enter by a different operator below.

## The action on actual elliptic functions

On $E^5$ let $D_i$ act by the invariant derivation on the $i$th factor and put $\mathcal D=D_1D_2D_3D_4D_5$. For a power series $F$ integral in the five Néron coordinates at $(O,\ldots,O)$ define the linear operator
$$
                   \mathcal U_T F
                  =\sum_{m\ge0}\frac{L_Y(T)^m}{m!}\mathcal D^mF .    \tag{2}
$$
It defines an integral series in $T$ and the five variables at every good prime. The operators give an action of $\Phi$ on this module with $\mathcal U_T\mathcal U_V=\mathcal U_{L_Y^{-1}(L_Y(T)+L_Y(V))}$. It is a linear action. The differential operator $\mathcal D$ generally does not act as a derivation on a product.

To see the ordinary integrality, retain the five variables as parameters $P_i$. Expand $F(P_1+\iota(u_1),\ldots,P_5+\iota(u_5))$ as a bounded multivariate Amice transform. Each coefficient as a series in the $P_i$ gives an integral bounded measure on $\mathbf Z_p^5$. Its moments at $x_1^m\cdots x_5^m$ are $\Omega_p^{5m}\mathcal D^mF(P)$. Push the measure forward by the continuous map $(x_i)\mapsto\prod x_i$ and use the single integral parameter $\exp(L_Y(T)/\Omega_p^5)-1$. Expanding its transform in $L_Y(T)$ gives exactly (2). This argument keeps all five original translations in the elliptic group law.

At an inert prime each coefficient of the Taylor expansion of $F(P_1+\exp_E z_1,\ldots,P_5+\exp_E z_5)$ at the monomial $\prod z_i^m$ has valuation at least $-5\lfloor m/(p^2-1)\rfloor$. Indeed in each variable the scaled exponential at $v(\varrho)=1/(p^2-1)$ divided by $\varrho$ is integral, and the integral-valued coefficient ring in the remaining variables permits the floor separately in each coordinate. This coefficient is $\mathcal D^m F(P)/(m!)^5$. After the single division in (2) the lower bound is $4v_p(m!)-5\lfloor m/(p^2-1)\rfloor\ge0$ for $p\ge5$, as in the elliptic Bernoulli–Hurwitz estimate. The final substitution is integral at this prime. Translation of the argument proves the same assertions on integral formal neighborhoods of other points wherever $F$ is regular. Integrality and the addition law are compatible coefficientwise with descent.

Choose a fixed integer $c>1$ and take
$$
    F(P)=(DG)(P_1)\prod_{i=2}^5 \bigl(J(P_i)-cJ([c]P_i)\bigr).
$$
It is regular at the product origin. Its germ is integral away from the fixed bad primes and the divisors of $c$, since the two polar terms cancel in the Néron coordinate. For this actual algebraic input the result is
$$
       (\mathcal U_TF)(O^5)
       =\bigl((1-c\rho_c)^4 S\bigr)(L_Y(T)),\qquad
                   (\rho_c S)(z)=S(cz).                              \tag{3}
$$
Indeed the single first derivative in $DG$ gives $(m+1)!a_{m+1}$, and each of the last four $m$th derivatives is $(1-c^{m+1})H_{m+1}/(m+1)$. Equation (2) supplies the remaining division by $m!$. These are additive derivatives in the five true Néron directions, so (3) includes the terms from all changes between the algebraic and additive coordinates. The four smoothing factors make the left side integral without any Selmer hypothesis. The original fourth-order condition is the integrality of its divided preimage $S(L_Y(T))$, by the strict comparison already proved. In particular a geometric interpretation of the smoothed side by itself supplies no division theorem for the preimage.

There is an elementary restriction in characteristic $p$. On the elliptic special fiber $D^p=hD$, because the restricted power is again an invariant derivation, and the invariant derivations form a line. The elliptic Hasse scalar $h$ is zero in the supersingular case. The commuting operators in (2) consequently satisfy $\mathcal D^p=h^5\mathcal D$. This is an identity for the action on functions. The displayed hypergeometric equation concerns the invariant differential of the parameter. It does not assert that the function in (3) is a solution of that order-five equation.

## A regular function from the finite part in the algebraic coordinate

The local operation of taking the constant Laurent coefficient in $t$ admits an exact calculation on the four singular factors. For $n>0$ divisible by six and $m=n-1$ one has
$$
 [t^0]D^mJ=m!\,[z^m]K(\exp_Ez),\qquad
 K=J-D\log t=-\frac{3c_0}{xy}.                                     \tag{4}
$$
Indeed the only singular term of $D^mJ$ in the $z$ variable is $(-1)^mm!z^{-m-1}$. Changing variables in its constant coefficient gives
$$
 [t^0]z(t)^{-n}=\operatorname{Res}_{z=0}z^{-n}\frac{dt}{t}
                            =[z^{n-1}]D\log t .
$$
Here $m$ is odd. The algebraic formula in (4) follows from $Dx=2y$, $Dy=3x^2$. Thus taking the finite part separately on the four factors gives the actual algebraic input $(DG)\otimes K^{\otimes4}$ in (2).

There is an exact scalar comparison in *all* the original nonzero degrees. Write $G_n(\Lambda)=\sum_{0\ne L\in\Lambda}L^{-n}$ for the hexagonal period lattice. The logarithmic derivatives of $x$ and $y$ in the additive coordinate are $\delta\zeta(\delta z)-3\zeta(z)$ and $2\zeta(2z)-4\zeta(z)$. This follows from the divisors of the two functions, cancellation of the quasi-periods and oddness. Using $J=-(D\log x)/2$ gives
$$
 \begin{split}
 j_n=[z^{n-1}]J &=\tfrac12(\delta^n-3)G_n(\Lambda),\\
 k_n=[z^{n-1}]K &=\tfrac12(3\delta^n-2\cdot2^n-1)G_n(\Lambda).
 \end{split}                                                        \tag{5}
$$
In particular $k_n/j_n=R_n=(3\delta^n-2\cdot2^n-1)/(\delta^n-3)$. These ratios are defined and nonzero for positive multiples of six. If $\delta^n<0$ the numerator is negative. If $\delta^n>0$, then $n\ge12$ and $3(\sqrt3)^n<2^{n+1}$ since $(2/\sqrt3)^{12}>3/2$.

This reference has a nonzero ordinary augmentation in the original elliptic frame. At split $p>5$, the meromorphic function $K$ is regular at $O$ and integral there. The simple residues of $K\,dz$ are constant on each of the two nonzero old torsion sets $E[2]-O$ and $E[\delta]-O$, as follows from (4) and the divisors of $x,y$. The connected isogeny $[\pi]$ permutes these sets and $K$ is odd. Comparing poles and then constants gives $\sum_{P\in E[\pi]}K(z+P)=\pi K(\pi z)$. Consequently, if $\kappa$ denotes the unit-restricted Amice measure of $K$ multiplied by $x^{-1}$ on the units, then
$$
        \kappa(x^n)=\Omega_p^{n-1}(1-\pi^n/p)(n-1)!\,k_n
                        = R_n B_{E,p}(x^n)                          \tag{6}
$$
on the stated degrees, with precisely the elliptic pseudomeasure $B_{E,p}$ from the comparison. Take $n=(p-1)p^j$ to read this on the trivial tame component at its origin. In the variable $X$ with $[\gamma]=1+X$, $\gamma=1+p$, equation (6) gives
$$
  \kappa(1)=
 -\frac{\log_p(-27/16)}{4\log_p\gamma}\,
                 (X B_{E,p})(0) .                                  \tag{7}
$$
Indeed $X=\gamma^n-1$ in this specialization. The first derivative of the numerator of $R_n$ at the origin of this branch in the weight $n$ is $3\log_p\delta-2\log_p2=\tfrac12\log_p(-27/16)$ and its denominator has constant $-2$. The remaining polar factor has unit leading coefficient. The rational $-27/16$ is a $p$-unit of infinite order, so (7) is nonzero. Its valuation can be positive. In particular (7) does not make division by $\kappa$ integral at every ordinary prime or on all tame components. It does exhibit the exact correction to the four regularizations in the marked coordinate, including its primitive differential scale.

## The Borel divisions in the fixed geometric parameter

Divide the coefficient of degree $m$ of $S$ by $(m!)^4$. Write the resulting additive series as $B_0(z)=\sum b_m z^m$ and set $\mathscr B(T)=B_0(L_Y(T))$. Thus
$$
 b_{n-1}=\frac{n a_n(H_n/n)^4}{((n-1)!)^4}=n a_n j_n^4 .
$$
For every sufficiently large good split prime, if $X^4\mid C_p$, then $\mathscr B(T)$ is integral through degree $p+3$. At the next degree,
$$
     v_p([T^{p+4}]\mathscr B)=-5,\qquad
       p^5[T^{p+4}]\mathscr B\equiv(-5)^5\bar\pi^5 b_5\pmod p .     \tag{8}
$$
The assertion at $p+4$ is unconditional. Indeed $b_5$ is a unit after excluding finitely many primes. Its factors are nonzero by (5) and the absolutely convergent primitive Hecke value for $a_6$. Up to $m<p$ the Borel divisors are units. The individual additive coefficients of $S$ below this bound are integral under $X^4\mid C_p$: $S(L_Y)$ is integral, and $L_Y$ and its inverse are integral truncated just before degree $p$. The first nonzero degree is five. In substituting $L_Y$, the first possible appearance of its denominator at degree $p$ is therefore in degree $p+4$. There are no intervening nonzero additive coefficients at $p,p+1,p+2,p+3$, by the angular support.

For $n\equiv6\bmod p-1$, the unit moments of $G$ and those of $B_{E,p}$ are integral and constant modulo $p$ on this class. For the latter, the tame component is nontrivial and hence integral, and $x^n\equiv x^6$ on the units. The Euler factors are one modulo $p$ and $\Omega_p^{-(p-1)}\equiv\bar\pi$. Thus comparison of the coefficient for $n=p+5$ with that for $n=6$ gives the leading ratio in (8), as $(p+4)!/p\equiv-4!\pmod p$. The individual additive coefficient at $n=p-1$ is the only earlier one that could have negative valuation without the fourth-order condition. Its valuation is at least $-4$, since $a_{p-1}$ is integral and $v_p(H_{p-1}/(p-1))=-1$. Its composition term contributing at $p+4$ uses no denominator of $L_Y$. The other earlier terms have integral coefficients and use at most one degree-$p$ denominator. Thus they cannot change (8).

In fact the ordinary radius of $B_0$ is exactly $p^{-5/(p-1)}$, with the normalization $|p|=p^{-1}$. For every $n=6+j(p-1)$ with $j\ge0$ one has $v_p(b_{n-1})=-5v_p((n-1)!)$ by the same two nontrivial tame moments. For all $n$ the moment $n!a_n$ is integral by Amice, up to the unit Euler factor and period. Away from the trivial component $H_n/n$ is integral, and on the trivial component its valuation is $-1-v_p(n)$. Hence the valuation of $(n-1)!^5 b_{n-1}=n!a_n(H_n/n)^4$ is bounded below by $-4(1+v_p(n))$. This proves the matching lower radius. The coefficients of $L_Y$ have denominator dividing their degree. It and its inverse preserve every disc of radius strictly less than $p^{-1/(p-1)}$ by the nonarchimedean inverse function theorem and the bound $v_p(m)\le(m-1)/(p-1)$. The same exact radius therefore holds in the fixed parameter $T$. Formula (8) locates an actual ordinary loss on a nontrivial tame component even when the fourth-order target vanishes.

At an inert prime the bound before composition from the five elliptic factors is $v_p(b_{n-1})\ge v_p(n)-5\lfloor n/(p^2-1)\rfloor$. The resulting possible logarithmic radius loss in the additive variable is at most $5\log p/(p^2-1)$, summable over inert primes. Substitution of the integral $L_Y$ preserves this lower radius bound. Thus the first ordinary loss in (8) has a different size and occurs on a specified nontrivial component.

For comparison, taking the fivefold coefficientwise product directly in the algebraic variables $w_i$ gives coefficients of $G(w)$ and four copies of $wJ(w)=\sqrt{1+c_0w^6}$. They are integral at all sufficiently large primes before any Selmer condition is imposed. In fact $G(w)=-\sum_A x(A)^2y(A)w^6/(1-x(A)^3w^6)$, since $\sum_A Z_A=0$, so this coordinatewise product is a finite sum of hypergeometric germs with coefficients in a fixed number field. The lower terms in changing those five variables to additive variables are essential by (8). Equation (3) retains them exactly. It does so on the fourfold smoothed side, where uniform integrality follows from the action.

Finally $B_0$ itself is meromorphic on the complex additive line. In the expansion $a_n$ one can sum over the poles of $G$ with their simple residues for $n\ge6$: after subtraction of finitely many Taylor terms on a fundamental cell the series is absolutely convergent, or one can use the equivalent absolutely convergent Hecke sum. These poles lie in $(\Omega/90)\mathcal O_K$ away from zero. The four factors $j_n$ are the differences of the two absolutely convergent lattice sums in (5). Their possible inverse powers are supported on $\Omega\mathcal O_K$ and $(\Omega/\delta)\mathcal O_K$. Products of the five pole locations therefore belong to the single discrete lattice
$$
                      \frac{\Omega^5}{90\delta^4}\mathcal O_K .
$$
There are only finitely many factorizations of each fixed nonzero lattice element, since the factors become nonzero algebraic integers with prescribed product after fixed scalings. Grouping the geometric series on $6\mid n$ and differentiating once yields poles of order at most two. The sums converge normally away from the poles: omit the finite products in any fixed disc, and dominate the tail by the product of the five absolutely convergent initial absolute-power sums at $n=6$. The square of the sigma function of this complex lattice consequently clears its poles. The differential marking has weight five. This complex clearing does not produce algebraic Taylor coefficients of sigma in the Néron differential of $E$, since the ratio of its lattice scale to $\Omega$ contains $\Omega^4$. The algebraic formal group comparison used here is (1), not a change of an elliptic period by that ratio.

The top cohomology model, the integral action and the algebraic reference (4) supply a fixed geometric setting for the original divided problem. A result dividing (3) in this setting at infinitely many ordinary primes with the required direction of failure, or a different argument giving infinitely many prime divisors of the denominators of $S(L_Y)/\delta$, would address the original infinitude problem. The restricted-power identity for $\mathcal D$ and the bounded integral jet before (8) by themselves do not decide it.
