# R1565 — Cubic companion families and quadratic conditions on the original ordinary period

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-cubic-companions-with-an-explicit-rational-point-and-simultaneous-quadratic-period-conditions-for-the-coefficient-225-curve.md)。以下保留全部证明正文。

# Cubic companions with a rational point and simultaneous quadratic period conditions for the curve with coefficient 225

Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $E:y^2=x^3+225$. Write $\varphi$ for its arithmetic CM character, with CM acting on $dx/(2y)$ by the chosen embedding, and $\vartheta$ for the unitary normalization. Work with the original definite algebra $B=K+jK$, $j^2=-1$, of discriminant three. Its original toric row has representation $\mathrm{AI}_K(\vartheta)^B$ and trivial toric character, giving the two primitive factors of $E$. Fix a sufficiently large good split ordinary study prime $p$ on the full old ray. Use the principal anticyclotomic variable and the same marked ordinary place in both factors.

For every $b\equiv1\bmod90$ set
$$
 a=b+270,\qquad u=b^2+270b+24300=(b+135)^2+3\cdot45^2,\qquad
 E_u:y^2=x^3+225u^2.                                                \tag{1}
$$
We can impose that $u$ is a unit cube in $\mathbf Q_p$. Let $\nu$ be the cubic Kummer character of $u$ over $K$, with the arithmetic Artin convention. Consider the actual dihedral transfer and toric character
$$
              \Pi_\nu=\mathrm{AI}_K(\vartheta\nu)^B,\qquad
              \Omega_\nu=\nu^{-1}.
$$
At the new ramified split primes use the unit-annulus vectors below, at the original old places use the original toric vector, and at $p$ use the original spherical line with its terminal and parent stabilization. Denote the resulting bounded toric measure by $\Theta_\nu$. Its arbitrary nonzero algebraic vector scale can be fixed separately for each member.

If the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, all these measures satisfy
$$
       \operatorname{ord}_{T=0}\Theta_\nu\ \ge 3,\qquad
                \int_{\Gamma}\log_p(t)^2\,d\Theta_\nu(t)=0 .         \tag{2}
$$
Here $T$ is the principal weight variable. Infinitely many distinct members of this family can realize any prescribed cubic Frobenius values at finitely many marked split primes of norm at least thirteen, outside $2,3,5,p$. One can also prescribe new tame ramification of valuation one or two at a disjoint finite set of split primes. Thus every row in (2) has the same primitive first factor, and the zero in the second factor comes from an actual rational point on its own curve.

## The point and the full old local characters

Expanding $a^3-b^3=810u$ gives the rational point
$$
               P_u=\left(\frac{ab}{9},\frac{a^3+b^3}{54}\right)
                       \in E_u(\mathbf Q).
$$
Indeed the difference of the squares of $(a^3+b^3)/54$ and $(a^3-b^3)/54=15u$ is $(ab/9)^3$. Its $x$-coordinate has valuation $-2$ at three. The integral short Weierstrass model and the Nagell–Lutz theorem show that $P_u$ has infinite order. The analytic-rank-zero theorem for CM elliptic curves of Coates and Wiles therefore gives $L(E_u,1)=0$.

The integer $u$ is a unit at $2,3,5$, and $u\equiv1\bmod9$. Thus $u$ is a cube in $\mathbf Q_3^\times$, by the cubing map on principal units, and it is a cube in $\mathbf Q_2^\times$ and $\mathbf Q_5^\times$ since cubing is an automorphism on the respective unit groups. Also $\gcd(b+135,45)=1$. An inert prime outside $2,3,5$ dividing $u$ would divide both coordinates in the displayed norm of $b+135+45\delta$. Hence every prime dividing $u$ is split. At a split prime $l\mid u$ with $3\nmid v_l(u)$ the two local cubic characters are inverse and tamely ramified of conductor exponent one. At the other split primes they are unramified. At a nonsplit prime with unramified cubic Kummer character, its anti-invariance and the fixed prime ideal imply that the unramified character has order dividing two, hence is trivial. Complex conjugation acts on $\nu$ by inversion because $u$ is rational. The character is trivial at infinity and on the rational ideles. These observations retain all marks at the three original bad primes, including the torus uniformizer $\delta$ at three. In particular the local discrete series transfers at three as for the original form.

To check the twist direction, choose $c^3=u$ and transport $E$ to $E_u$ by $(x,y)\mapsto(c^2x,c^3y)$. If $\sigma c/c=\zeta$, the transported cocycle on $E$ scales the invariant differential by $\zeta^{-1}$. Hence the arithmetic character of $E_u$ is $\varphi\nu^{-1}=\varphi\nu^2$. With an additional study character $\chi$, the two primitive characters in the new period are exactly $\vartheta\chi$ and $\vartheta\nu^2\chi^{-1}$. The root sign of the second curve is also unchanged: at the two new split places each pair of unitary local characters is mutually dual, and the product of its two epsilon factors is its value at $-1$, which is one. The original old and infinite signs persist.

## Ordinary comparison at the new tame split primes

Here we give the local checks for the vanishing orders, including the conductor-one case. Let $l$ be a ramified split prime, and write $\nu_l=(\theta,\theta^{-1})$ in the chosen split order. In the normalized principal series let $\alpha_l=\mu_1\theta$, $\beta_l=\alpha_l^{-1}$, where $\mu_1$ is the original unramified unitary character. Use the actual unit-annulus Schwartz input and homogeneous section
$$
 \Phi(X,Y)=1_{\mathbf Z_l^\times}(X)1_{\mathbf Z_l^\times}(Y)\theta(Y)^{-2},\qquad
 v(g)=\alpha_l(\det g)|\det g|^{1/2}
       \int_{\mathbf Q_l^\times}\Phi((0,t)g)
              (\alpha_l/\beta_l)(t)|t|\,d^\times t .
$$
The unit group has multiplicative volume one. On a bottom row $(X,Y)$ this is supported on $|X|=|Y|\ne0$, with value
$\alpha_l(\det g)|\det g|^{1/2}\alpha_l(Y)^{-2}|Y|^{-1}$.
It has the desired compact eigencharacter $\theta$, inverse to $\Omega_\nu$ there. On the split torus open orbit its period has unit-annulus support and value one for every unramified study twist. This verifies the discrete valuation part of the local test as well. The normalized Hermitian matrix integral on this vector equals one, since nonunit translates have disjoint support.

The calculation of [the oriented local factor](../notes/2026-12-09-a-family-of-definite-toric-periods-fixing-the-curve-with-coefficient-225-and-the-oriented-euler-factor-at-seven.md) applies with the normalizer matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ here. In its open-orbit computation one replaces the entry $-2$ by $-1$ both in the bottom row and in the matching determinant. This changes only constants independent of the unramified study character. Explicitly, for the full toric character $\xi=(\Omega_\nu\chi)_l$, set $C=\alpha_l\xi$ unramified, $D=\alpha_l/\xi$ of tame conductor one and $z=C(l)/\sqrt l$, $z'=1/(lz)$. The opposite test divided by the initial one has, up to a nonzero fixed scalar, integral
$$
      \int_{\mathbf Q_l}|s(1+s)|^{-1/2}C(s)D(1+s)\,ds
           =-\frac1l+(1-l^{-1})\frac{z}{1-z}
           = z\frac{1-z'}{1-z}.
$$
For $v(1+s)>0$ the tame character has zero unit-shell sum, and the negative $v(s)$ shells vanish by the same ramified unit integral after translation on units. On the region where both $s,1+s$ are units one obtains $l^{-1}\sum_{t\in\mathbf F_l^\times,t\ne-1}D(1+t)=-1/l$. This last contribution is required at conductor one. The positive $v(s)$ shells give the displayed geometric sum. The normalized Hermitian Euler correction is $(1-z)(1-z')$. Dividing by the opposite-test ratio leaves $(1-z)^2$ times an invertible scalar and a single group translate. The augmentation of $1-z$ is nonzero because the complex absolute value of $z$ at the trivial study character is $1/\sqrt l$. The product over all new primes is finite for each $u$. At an unramified split place the original spherical test in the possibly unramified-twisted representation has normalized local factor one.

Let $\mathscr A_E,\mathscr A_{E_u}$ be the two primitive ordinary Katz measures with these actual characters. At $p$ our cube condition makes both arithmetic characters and both unit roots identical locally. The primitive probability Gauss pair, the parent cancellation and the two stabilization factors are consequently those in [the split ordinary comparison](../notes/2026-12-09-the-full-seven-adic-family-and-the-two-surviving-split-ordinary-annuli-on-every-even-hamilton-shell.md), with normalizer $t\mapsto-1/t$ on the original definite algebra. For primitive conductor $p^n$ the inverse unit characters cancel in the Gauss pair and the two arithmetic root factors give $\alpha^{-2n}p^n$. This is also the product of the two primitive Katz factors at the marked and opposite places. All other places have the unchanged old test, the normalized spherical test, or the just-computed ramified split test. Thus the primitive Waldspurger and Katz interpolations, with the conjugate period transferred by that normalizer, give
$$
          \Theta_\nu^2
              = U_{\nu,p}(T)\,\mathscr A_E
                         \,\iota\mathscr A_{E_u},\qquad
                          U_{\nu,p}(0)\ne0.                          \tag{3}
$$
The factor over the coefficient field consists of the fixed period scalar, one group translate, and the finite product of the oriented squared Euler factors just computed. The conclusion only uses its augmentation in characteristic zero. One can take the equality first on primitive finite characters. The global period scalar is fixed for the vector and, when the product is nonzero, is algebraic by evaluating at a nonzero primitive specialization in the algebraic models. If the bounded product is identically zero, finite-character interpolation gives zero for the period as well. The usual uniqueness from all sufficiently deep characters for bounded measures gives (3) with arbitrary fixed algebraic normalizations. The ordinary local and old interpolation details are as in the linked comparison.

The primitive central interpolation for the positive CM type gives $\mathscr A_{E_u}(0)=0$ from $L(E_u,1)=0$. The [ordinary rank and mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) and [the two-variable integral order](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md) give $\operatorname{ord}\mathscr A_E\ge4$ if the usual primary group of the original curve is infinite. Hence the right side of (3) has order at least five. The order of a nonzero square is even, proving (2), with the identically zero case included. This implication uses the original usual primary group alone.

## Independent finite cubic Frobenius observations

Fix a finite set of distinct split rational primes $l\ge13$ outside $30$, together with one prime of $K$ over each. Prescribe a value in $\mu_3$ for each $\nu(\mathrm{Frob}_\lambda)$. At $p$ prescribe the trivial value and require $p\nmid u$. At each $l$ this amounts to prescribing the cubic residue class of $u(b)$ in $\mathbf F_l^\times$. To realize it, let $\zeta_l$ be either of the two nontrivial cubic multiplicative characters on $\mathbf F_l$, extended by zero at zero. The polynomial $u(b)$ has two distinct roots modulo $l$ since it is the norm in (1), with discriminant $-4\cdot3\cdot45^2$. A linear change between its roots turns the sum of $\zeta_l(u(b))$ into a constant of modulus one times the Jacobi sum $J(\zeta_l,\zeta_l)$, whose absolute value is $\sqrt l$ as $\zeta_l^2$ is nontrivial. Each prescribed cubic class therefore occurs for at least $(l-2-2\sqrt l)/3>0$ choices of $b\bmod l$. Hensel's lemma turns the trivial class at $p$ into a local unit cube.

At a disjoint finite set of split primes outside $30p$ one can instead choose one of the two simple roots of $u(b)$ and prescribe $v_l(u)=1$ or $2$ by a congruence modulo $l^3$. These choices prescribe the corresponding nontrivial tame Kummer directions on units. All the conditions combine by the rational Chinese remainder theorem with $b\equiv1\bmod90$. Repeating with a fresh marked ramified prime outside the supports of all previously obtained members gives infinitely many different cubic characters for every fixed initial system of conditions.

In particular, for a finite set of unramified split sample primes the vector of Frobenius observations fills the full finite product $\mu_3^d$. Character orthogonality on that finite product separates Laurent monomials in the sample Frobenius values modulo third powers. The other ramified primes of $\nu$ vary with $b$, and their unit-annulus tests in (3) remain present in the actual automorphic vectors. Applying finite Fourier inversion to whole automorphic evaluations requires controlling these additional factors and their fixed-vector scales. The local prescription by itself supplies no such separation of individual quaternion-shell coefficients.


## 补证：A single moving split prime completes every prescribed cubic companion marking

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-moving-split-prime-for-the-positive-rank-cubic-companions-of-the-original-ordinary-period.md)。以下保留全部证明正文。

# A single auxiliary prime completes prescribed cubic markings with a positive-rank companion

Use $E:y^2=x^3+225$ and the split ordinary study prime $p$ of [the cubic companion comparison](../notes/2026-12-09-cubic-companions-with-an-explicit-rational-point-and-simultaneous-quadratic-period-conditions-for-the-coefficient-225-curve.md). Fix a positive cubefree integer $d$ supported on any prescribed finite set of split rational primes outside $30p$. Its nonzero valuations may be one or two. There are infinitely many single rational primes $l$ outside any further finite list such that $u=dl$ has all the following properties.

* The cubic character $\nu_u(\sigma)=\sigma(\sqrt[3]u)/\sqrt[3]u$ is locally trivial at $2,3,5,p$. Its new ramified rational primes are precisely those dividing $d$ and the one prime $l$. They all split in $K=\mathbf Q(\sqrt{-3})$.
* The curve $E_u:y^2=x^3+225u^2$ has a rational point of infinite order and $L(E_u,1)=0$. Consequently if the **original** usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, its balanced toric measure for $\mathrm{AI}_K(\vartheta\nu_u)^B$ and $\Omega=\nu_u^{-1}$ has zero mass, first derivative and second derivative, for the same split study prime and the complete old marks of the companion comparison.
* At each of finitely many distinct split sample primes $s\ge13$ outside $30dp$ the value $\nu_u(\mathrm{Frob}_{\mathfrak s})$ may be prescribed arbitrarily at one chosen mark. At $p$ one can take $l\not\equiv\pm1\bmod p$ while retaining the local cube condition there. For $d=1$, all three Frobenius observations at a chosen place over seven can also be prescribed.

In particular the family with $d=1$ has exactly one conductor-one local Godement input away from the original level and the study place. This addresses the contribution from additional unspecified ramified primes in the polynomial-norm family.

## The binary cubic providing the reference point

Put $N=30d$ and
$$
                    F(X,Y)=X^3+N Y^3.
$$
This is irreducible over $\mathbf Q$ because $v_2(N)=1$. Jha, Majumdar and Sury prove in Theorem 1.15 that $N F(x,y)$ is a rational cube sum whenever $xy\ne0$. Their Lemma 1.14 gives the intermediate identity: a rational number $rs(r-s)$ is a rational cube sum. Indeed take $r=x^3$ and $s=-Ny^3$. Then $rs(r-s)=(-xy)^3 N(x^3+Ny^3)$, and dividing a sum of two rational cubes by $(-xy)^3$ preserves that property. See [Jha–Majumdar–Sury, pp. 4664–4665, Theorem 1.15](https://www.isibang.ac.in/~sury/jms.pdf).

If $F(x,y)=l$ is a positive prime outside $30d$, then $xy\ne0$: $y=0$ gives a cube, and $x=0$ gives $Ny^3$ divisible by both two and three. Also $\gcd(x,y)=1$, since a common prime would divide $l$ to order at least three. The resulting nonzero rational cube sum is $30dl=30u$, which is cubefree and exceeds two. Thus the smooth plane cubic $X^3+Y^3=30uZ^3$ has positive rational Mordell–Weil rank. This last deduction follows also from the torsion statement for the cubefree cube-sum curve in the introduction of the same paper. Its short Weierstrass equation has coefficient $-432(30u)^2=2^6(-27)(225u^2)$. Rational scaling by two followed by the rational three-isogeny between the coefficients $225u^2$ and $-27\cdot225u^2$ identifies their rational ranks. The Coates–Wiles analytic-rank-zero implication for CM curves gives $L(E_u,1)=0$.

## Every congruence and the prime-value hypothesis

We apply [Heath-Brown and Moroz, *On the representation of primes by cubic polynomials in two variables*](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/on-the-representation-of-primes-by-cubic-polynomials-in-two-variables/D876CC6063060974062B67A8BA5733FE) in the affine-congruence form recalled in §1 of the Jha–Majumdar–Sury paper. The congruences imposed on $(x,y)$ are as follows.

At three require $l\equiv d^{-1}\bmod9$, so $u\equiv1\bmod9$. Because $d$ is a product of split primes, $d^{-1}\bmod9$ is one of $1,4,7$. Choose $x\equiv1\bmod9$. The three possibilities $y\equiv0,1,-1\bmod9$ give exactly $1,4,7$ since $N\equiv3\bmod9$. In particular $l$ is split. At two, five, and all primes dividing $d$, take $(x,y)\equiv(1,0)$ modulo the prime.

At any additional split $s\ge13$ outside $30d$, a specified nonzero target $t\bmod s$ is attained by $F(x,y)$ modulo $s$. Indeed $X^3+NY^3=tZ^3$ is a smooth plane cubic over $\mathbf F_s$. The Hasse bound gives at least $s+1-2\sqrt s>3$ points and at most three have $Z=0$. Dehomogenization supplies the required pair. For a prescribed cubic symbol of $u$ at $\mathfrak s$ choose $t$ with the required cubic residue class of $dt$ in $\mathbf F_s^\times$. At $p$ choose $t$ in $d^{-1}(\mathbf F_p^\times)^3$ and outside $\{1,-1\}$, possible for sufficiently large $p$. Hensel's lemma makes $u$ a cube at $p$. When $d=1$ and $s=7$ are requested, the cubes modulo seven are $0,1,-1$ and $N\equiv2\bmod7$, so $x^3+2y^3$ attains every residue. This permits either nontrivial cubic symbol and the trivial one at the indicated seven-mark, including for the norm-seven elements entering the fixed norm-nineteen shell.

Combine these conditions in $(x,y)\equiv(h,k)\bmod M$ with the Chinese remainder theorem. At every prime divisor of $M$ the value $F(h,k)$ is a unit. Thus the integral polynomial $F(h+MX,k+MY)$ has no fixed prime divisor: this is immediate at primes dividing $M$, and at any other prime take the two arguments equal to $(1,0)$ modulo that prime. Its content is one for the same reason and the underlying homogeneous form is irreducible. These are precisely the conditions of the binary cubic prime-values theorem, giving infinitely many positive primes in the required classes. Removing the finitely many unwanted primes leaves an infinite set.

Since $u=dl$ and all its prime divisors split, the unit-cube check at two and five follows from rational local cubing as in the companion comparison. At three the congruence $u\equiv1\bmod9$ suffices. At every new ramified prime the local character is exactly tame cubic: $v_l(u)=1$, and the valuations prescribed by $d$ are one or two. The old and study vectors, the two primitive characters $\vartheta\chi,\vartheta\nu_u^2\chi^{-1}$, the terminal and parent, and the oriented Euler factors of that comparison therefore apply verbatim. In particular the unit-annulus factor at the one newly chosen $l$ is calculated at conductor exponent one, including the contribution $-1/l$ of the two-unit region in the intertwiner. The common first character and the positive-rank reference prove the claimed second-derivative vanishing under the original bad condition.

There is a further exact restriction on the one moving local character. Neither $x$ nor $y$ vanishes modulo $l$, since $l\nmid N$ and the pair is coprime. From $l=x^3+Ny^3$ it follows that $N\equiv(-x/y)^3\bmod l$. Thus the local cubic residue symbol of the rational number $30d$ at either prime above $l$ is one. In the local Godement weight $\theta_l(Y)^{-2}$, changing a unit $Y$ by a power of $30d$ leaves that weight unchanged. The specified Frobenius observations at the fixed sample primes refer to the arithmetic value $(dl/\mathfrak s)_3$. They do not specify the whole function $Y\mapsto(Y/\lambda)_3$ at the moving mark $\lambda\mid l$. The latter angular factor remains in the full theta kernel.
