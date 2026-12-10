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


## 补证：A uniform ordinary tail and one genuine cubic elliptic-division trace

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md)。以下保留全部证明正文。

# A uniform even-sphere bound and a single cubic trace on one elliptic division direction

Let $B=K+jK$, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. Keep the original definite old marks of $E:y^2=x^3+225$. Fix a sufficiently large split ordinary study prime $p$ on the old ray, the original unit root $\alpha$ and $\beta=p/\alpha$. Choose a single split prime $l$ as in [the prime companion construction](../notes/2026-12-10-one-moving-split-prime-for-the-positive-rank-cubic-companions-of-the-original-ordinary-period.md), with $d=1$, $u=l$, $l$ a cube in $\mathbf Q_p$ and $p\nmid l(l-1)$. The curve $E_l:y^2=x^3+225l^2$ has a rational point of infinite order. Let $\nu$ be the cubic Kummer character of $l$ and use $\Pi_\nu=\mathrm{AI}_K(\vartheta\nu)^B$, $\Omega_\nu=\nu^{-1}$. Its two primitive curves are $E$ and $E_l$. Choose one split mark $\lambda\mid l$ and put $\nu_l=(\theta,\theta^{-1})$. The character on units is nontrivial of order three, with conductor $l$. Write $U=\mathbf Z_l^\times$.

We give a common integral second-moment congruence as $l$ varies and remove the full first-coordinate sum from the auxiliary test. The resulting expression consists of an actual cubic character sum along **one** $l$-division direction. It involves the original fixed theta sections at torsion points; their values still depend on the whole section.

## A uniform ordinary estimate using even vertices

For an integral study-spherical class vector $v$ in the stated toric character away from $p$, let $D_n(v)$ for $n\ge1$ denote the sum over the twelve generators per cyclic unit-slope image of norm $p^n$. Give each generator the weight $v(v_{n,t})\log_p(t)^2$, where $t$ is its selected lift of the slope. As usual take the first column if both entries are units, and the second otherwise. For every even $n\ge4$ one has
$$
 D_n(v)-\beta^2 D_{n-2}(v)
    \equiv 12\alpha^n(1+\beta/\alpha)
                 \int_\Gamma\log_p(t)^2\,d\Theta_v(t)
                                                    \pmod {p^{n+1}}. \tag{1}
$$
The bound is uniform in all the away-from-$p$ smooth data when the study-tree values are integral. Indeed the depth-$j$ terminal-parent identity of [the full norm-one shell calculation](../notes/2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md) gives
$D_j-\beta D_{j-1}=12\alpha^j\int\log_p^2\,d\Theta_v\bmod p^{j+1}$ for $j\ge2$. The logarithm-squared at two lifts agreeing modulo $p^j$ differs by a multiple of $p^{j+1}$. In summing the parent Taylor expansion the sums of the first and second powers of child digits both have a factor $p$, including the boundary $j=2$. Add the equation for $j=n$ and $\beta$ times that for $j=n-1$. This proves (1). For a binomial quadratic coefficient with zero mass and first coefficient, division by $2\log_p(1+p)^2$ costs two digits. Uniformity in (1) concerns the terminal values of the normalized global automorphic vectors. It does not follow from congruent eigenvalues at finitely many good primes.

We use only even shells to put the estimates in a single integral theta frame. For an even shell choose the norm-one rational element $q/p^{j/2}$ at a generator $q$ of norm $p^j$. Rational left reduction of its study vertex gives the inverse norm-one matrix at the other places. At the good places outside $l,p$ it fixes the spherical vacuum. At the original bad places its action belongs to the fixed compact old alphabet, and the compact archimedean target acts on the weight-two line. The $p$-part after reduction is spherical. Write $k_q=(q/p^{j/2})^{-1}$ in the split coordinates at $l$.

Use the algebraic normalization of the positive-weight-two compact unitary theta construction. Concretely the norm-one source has representatives in the product of the finite compact units and the real circle, modulo $\mu_6$, by principality of all split ideal ratios. Take the same probability volume, the same old Schwartz preimages of the original toric lines and the same archimedean Gaussian throughout. The global compact source character at a split unit $(s,s^{-1})$ at $l$ has extra factor $\theta(s)^2$. Each Schwartz test below has the inverse simultaneous-dilation character. They cancel in the integral, also after the norm-one target action. At the other finite compact units the extra source character is trivial; the old and archimedean source characters already match. Thus the global source integral is the theta functional on the full test with its common volume. This is the compact calculation of [the integral Jacobi realization](../notes/2026-12-09-a-finite-elliptic-section-forced-by-all-balanced-conductor-seven-tests-on-one-hamilton-shell.md), applied to the definite Hermitian form $|x|^2+|y|^2$ and its original old vectors. The unitary theta identification is [Chan, §6.1 and Theorem 6.15](https://doi.org/10.1017/fms.2020.21): at three the transfer and torus line are the original ones, and the only altered source or target type is at the split place treated explicitly below.

Here are the integral features needed from this construction. The fixed finite old alphabet gives theta sections on the same CM abelian surface with a fixed polarization, after one old scalar normalization. To obtain this normalization compare the finite Schrödinger representation of the chosen lattice with the algebraic theta group on its space of sections: the nonzero theta intertwiner is unique up to one common scalar. Away from finitely many fixed primes the sections and their rigidifications are integral. The symmetric theta structure at prime-to-$p$ torsion is integral on the ordinary good model after unramified extension; one may evaluate in an integral fiber frame, with root-of-unity transition factors. Equivalently use the canonical lattice lifts on the split isotropic direction and its finite theta group. Prime-to-$p$ torsion is finite étale there, and its roots of unity are units. Translates by all the $l$-primary Heisenberg elements below therefore have integral evaluations, including when the prime and the depth vary. A discrete Fourier transform at $l$ contributes only powers of $l$ as denominators. This produces one normalization of the **actual lifted vectors**, with integral values on all even study vertices. The values at the odd vertices are integral as well: every adjacent vertex is even and the spherical adjacency eigenvalue $a_p=\alpha+\beta$ is a $p$-unit. The degree-one old scalar and the finite exceptional primes depend only on the original lattice and old tests. No division by the Petersson norm of a varying new vector is required for (1).

## Two genuine toric vectors separate the axis from the full column

Use the Fourier convention $\psi_l(A/l^h)=\zeta_{l^h}^A$ compatibly on rational integer labels. On a split row let $M_{A,B}^{(h)}$ denote multiplication by $\psi_l((AX+BY)/l^h)$ on the vacuum $\Phi^{\rm vac}=1_{\mathbf Z_l^2}$. The conductor-one indicator test of the companion comparison is
$$
       \Phi_{\rm ann}(X,Y)=1_U(X)1_U(Y)\theta(Y)^{-2}.
$$
Its exact additive Fourier expansion is
$$
 \Phi_{\rm ann}
  =\frac{\tau(\theta^{-2})}{l^2}
        \sum_{B\in\mathbf F_l^\times}\theta^2(-B)
             \left(lM_{0,B}^{(1)}
                        -\sum_{A\in\mathbf F_l}M_{A,B}^{(1)}\right)
                      \Phi^{\rm vac}.                                \tag{2}
$$
Here $\tau(\theta^{-2})=\sum_{v\in\mathbf F_l^\times}\theta(v)^{-2}\zeta_l^v$; its product with the inverse-character Gauss sum is $l$, so it is a unit at $p$. The zero Fourier frequency of the $Y$-factor is exactly zero. The two coefficients $l-1,-1$ of the $X$-factor in (2) come from its full unit mask.

One can use a different local vector in the very same representation and with the very same toric character. For every $r\ge0$ take
$$
 \Phi_r(X,Y)=1_{\mathbf Z_l}(X)\,1_{l^rU}(Y)\,
                                      \theta(Y/l^r)^{-2}.
$$
Its normalized homogeneous section is obtained by the same Godement integral as for $\Phi_{\rm ann}$. Write $\alpha_l=\mu_1\theta$ for the unitary inducing character at the first split place. In the torus open orbit use the matrix with bottom row $(t,1)$ and determinant $t$. The integration scalar is $l^r u$ with $u\in U$; the first coordinate condition says $v_l(t)\ge-r$. The $\theta(u)^2$ from the induction cancels $\theta(u)^{-2}$. For the toric character $\xi=(\Omega_\nu\chi)_l$ at a finite study specialization, $\alpha_l\xi$ is unramified. Put $z=(\alpha_l\xi)(l)/\sqrt l$. The *ratio* to the unit-annulus period is exactly
$$
                  \frac{(\alpha_l(l)^2/l)^r z^{-r}}{1-z}.           \tag{3}
$$
Indeed the section value is $(\alpha_l(l)^2/l)^r\alpha_l(t)|t|^{1/2}$ on that range, and the torus sum runs over all valuations $-r,-r+1,\ldots$. Neither the numerator nor the denominator of (3) vanishes at the trivial character, since $|z(0)|_\mathbf C=l^{-1/2}$. The compact unit eigencharacter remains $\theta$ on the target and $\theta^{-2}$ on simultaneous source dilation. For the complementary test $1_{l\mathbf Z_l}(X)1_U(Y)\theta(Y)^{-2}$ the corresponding ratio is $z/(1-z)$. Thus (2) separates into two actual toric tests whose difference is $\Phi_{\rm ann}$.

Local uniqueness gives the same ratios of global toric measures on primitive study characters whenever the initial period is nonzero; equivalently use the equality of toric linear functionals with the denominator cleared, which also covers zero values. The factor $z$ varies by a single unramified study group element. Comparing bounded measures gives the equalities after clearing $1-z$. Therefore under the original infinite-primary hypothesis every measure with one of the $\Phi_r$ has vanishing quadratic moment. The disk test removes the entire first-coordinate sum in (2), independently of any estimate on that sum. Even without the hypothesis the mass and first moment vanish: the first primitive Katz factor has order at least two for the original rank-two curve, the second has zero augmentation by its actual rational point, and the order of their product square is even. In particular (3) makes the quadratic moments at successive $r$ scalar multiples of the one at $r=0$; deep traces are exact alternate readings of the same projected coefficient.

## The single-direction congruence

On the coordinate group modulo $l^{r+1}$ let $\theta(B)$ on a unit depend on its residue modulo $l$. The exact Fourier expansion of the disk test is
$$
 \Phi_r=\frac{\tau(\theta^{-2})}{l^{r+1}}
          \sum_{B\in(\mathbf Z/l^{r+1})^\times}
                 \theta^2(-B)\,M_{0,B}^{(r+1)}\Phi^{\rm vac}.        \tag{4}
$$
Indeed the only nonzero $Y$-classes in the test are $Y=l^r v$ with $v\in\mathbf F_l^\times$. At a nonunit frequency the sum over $v$ vanishes; at a unit frequency it is the indicated primitive Gauss sum. The first variable is the whole integral vacuum. All factors outside the sum are $p$-units.

For an even index $j$ put $J_j(R)$ equal to the true weighted sum over all the primitive study generators, using the original old letter of each generator and the theta-functional evaluation of the one-column modulation indexed by $R$. In this notation $R=B/l^{r+1}$ records the chosen split dual additive direction. More explicitly, at $l$ use $\omega(k_q)M_{0,B}^{(r+1)}\Phi^{\rm vac}$ and at the original bad places use their actual transforms under $(q/p^{j/2})^{-1}$. Multiply that theta value by the chosen $\log_p(t_q)^2$ and sum. Each term is an evaluation of the corresponding old Jacobi section at the transported division point, with its Heisenberg frame: right action on the row sends the modulation column $(0,B/l^{r+1})^{\rm t}$ to $k_q(0,B/l^{r+1})^{\rm t}$. The modular parameter and Gaussian are the fixed ones. The source projection is taken on the *complete* sum in (4); the individual modulations need not have source character $\nu$.

Combining the common compact source evaluation, (1), (3) and (4) gives the following simultaneous necessary condition for the original usual primary group to be infinite:
$$
 \sum_{B\in(\mathbf Z/l^{r+1})^\times}\theta^2(-B)
       \bigl(J_n(B/l^{r+1})-\beta^2 J_{n-2}(B/l^{r+1})\bigr)
                 \ \in\ p^{n+1}\mathcal O_{\mathbf C_p}
           \qquad(n\ge4\ {\rm even},\ r\ge0).                      \tag{5}
$$
The bound is uniform in both $r$ and the new prime in the prime companion family. All torsion arguments occur on one fixed CM-coordinate direction before transport by the rational generator. The full first-coordinate compensator from (2) has its own congruence by using the complementary $X$-disk test. Thus it is possible to examine (5) without assuming cancellation against that column or transfer of a raw local point into the global theta functional.

The arithmetic support of the prime-values construction gives $30\in(\mathbf F_l^\times)^3$. Hence the residual angular weight in (5) is unchanged by $B\mapsto30B$ at every depth. The group $\langle30\rangle$ in $(\mathbf Z/l^{r+1})^\times$ has order prime to the study prime since $p\nmid l(l-1)$. Formula (5) may equivalently be written using probability averages on each such orbit, multiplied by its unit size. The cubic sum still has zero total weight and excludes the zero frequency. Congruence of finitely many Frobenius values of the normalized modular eigenform controls neither these whole orbit averages nor the moving division values. In particular the uniform tail in (1) applies after evaluating the true theta input. It does not assert continuity of toric periods merely from finite agreement of good-prime Hecke coefficients. Establishing a nonzero reading of (5) modulo its indicated precision for infinitely many study primes would give the desired nonvanishing for those primes.



## 补证：A fixed coefficient field and explicit local denominator for the moving cubic trace

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-cubic-field-and-the-two-local-denominators-of-the-moving-division-trace.md)。以下保留全部证明正文。

# Descent and both local denominators of the moving cubic division trace

Let $E:y^2=x^3+225$ with its marked CM field $K=\mathbf Q(\sqrt{-3})$ and arithmetic Hecke character $\varphi$. Retain the ordinary prime $p$, its marked unit root $\alpha$ and $\beta=p/\alpha$, the split auxiliary prime $l=x^3+30y^3$ with $l$ a cube at $p$, and all the finite old theta data of [the one-direction trace](../notes/2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md). The character of the reference is obtained from the arithmetic Kummer character $\nu$ of $l$. Its two local components at $l$ are $\theta,\theta^{-1}$. Use the selected split polarization and its actual dual CM torsion direction, denoted by $\mathfrak d$; write $\mathfrak d^c$ for the other prime of $K$ over $l$. The labeling of the toric inducer remains the labeling used in the one-direction trace. The following calculation over a number field keeps the Gauss factor in that trace.

Fix an even $n\ge4$. In shells $j=n,n-2$ choose rational integers $b_q$ congruent to the actual $\log_p(t_q)^2$ modulo $p^{n+1}$, with the unit-slope selection and column rule of that trace. The same $b_q$ are used at all auxiliary levels. The arithmetic ordinary roots lie in $K$. Take a fixed number field $F$ containing $K$, the CM models, the fixed old sections and the finite rigidifications, and a fixed finite exceptional set of rational primes $S$ for their integral models. We exclude $l$ in $S$ or ramified in $F$. For $h=r+1$ let $R_h$ be the chosen primitive $\mathfrak d^h$-division point in the original CM direction. The compact source integral and its fixed volume are as in the one-direction trace. In its common algebraic normalization, put
$$
 \begin{split}
 H_j(P)&=\sum_{q} b_q\,\operatorname{ev}(s_q,k_qP),
 \qquad k_q=(q/p^{j/2})^{-1},\\
 H(P)&=H_n(P)-\beta^2 H_{n-2}(P),\\
 X_r&=\frac{\tau(\theta^{-2})}{l^{r+1}}
       \sum_{B\in(\mathbf Z/l^{r+1})^\times}
                          \theta^2(-B)H([B]R_h).
 \end{split}                                                        \tag{1}
$$
Here $s_q$ is the actual finite old letter on the abelian surface and $\operatorname{ev}$ uses the canonical symmetric Heisenberg lift on the isotropic CM direction. The display defines evaluations at torsion points, so it requires no identification of line bundles of different degrees in the two shells. Each $k_q$ acts on the indicated primary subgroup; rational denominators from the study place are invertible there. If the usual primary group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, the one-direction congruence gives
$$
                              v_p(X_r)\ge n+1.                       \tag{2}
$$
The use of integer weights in (1) preserves this congruence; the Gauss, Fourier and torsion factors are all integral at this $p$. In what follows the assertions on algebraic fields and on denominators are unconditional.

## The Galois action after retaining the Gauss sum

Let $\rho_{\mathfrak d},\rho_{\mathfrak d^c}$ denote the two $l$-adic Galois characters on the marked elliptic CM Tate module. Their product is the cyclotomic character $\kappa_l$, by the Weil pairing. This applies equally to the CM curve giving the old coordinate after choosing a fixed isogeny over $F$ and excluding its degree. Define the order-dividing-three character of $G_F$ by
$$
                   \chi_l(\sigma)=\theta^2(\rho_{\mathfrak d^c}(\sigma)\bmod l).
$$
For every $r$, $\sigma X_r=\chi_l(\sigma)X_r$. In particular $X_r$ belongs to the same at most cubic extension $F(\chi_l)$ for all $r$, $X_r^3\in F$, and any ratio of two nonzero such $X_r$ lies in $F$.

Indeed the symmetric splitting on the marked odd isotropic subgroup is canonical. Its Galois conjugate is again the symmetric splitting, so $\sigma\operatorname{ev}(s_q,k_qP)=\operatorname{ev}(s_q,k_q\sigma P)$ for $\sigma\in G_F$. Equivalently carry out the evaluation on $[l^h]^*\mathcal L$ using a lift to the isotropic $l^{2h}$ group and descend through the kernel; the resulting scalar is independent of the lift. Thus $H([B]R_h)$ goes to $H([B\rho_{\mathfrak d}(\sigma)]R_h)$. Reindexing gives the multiplier $\theta^{-2}(\rho_{\mathfrak d}(\sigma))$. On the other hand $\sigma$ fixes $\mu_3$ and sends $\zeta_l$ to $\zeta_l^{\kappa_l(\sigma)}$. In $\tau(\theta^{-2})=\sum_v\theta(v)^{-2}\zeta_l^v$ this gives $\theta^2(\kappa_l(\sigma))$. The product is the asserted character at the *opposite* CM direction.

## Integral at the connected direction at every depth

We use valuations with $v(l)=1$. For each $w\mid l$ in $F$, write $a_w\in\{(l-1)/3,2(l-1)/3\}$ for the exponent such that $\theta^{-2}(v)$ reduces to $v^{a_w}$ at $w$ on $\mathbf F_l^\times$. Then
$$
 v_w(\tau(\theta^{-2})/l)=-\frac{a_w}{l-1}.                         \tag{3}
$$
Expand the Gauss sum in powers of $\zeta_l-1$ using $\zeta_l^v=(1+(\zeta_l-1))^v$ for $1\le v\le l-1$. For $i<l-1-a_w$ the sum of $v^{a_w}\binom vi$ vanishes in the residue field. At $i=l-1-a_w$ it is $-1/i!$. The lower coefficients belong to $l$ times the unramified integers and do not affect this first nonzero term. This gives (3).

Each individual scalar in $H([B]R_h)$ is integral at every good place, including the places over $l$. For a symmetric rigidified line the integral isomorphism $[l^h]^*\mathcal L\simeq\mathcal L^{l^{2h}}$ identifies that power of the torsion fiber with the rigidified fiber at zero. Its value on an integral section is integral. The symmetric scalar has that integral power up to a root of unity, which preserves the valuation. This argument uses the good model of the line and the cubical metric, including at a connected torsion point.

At $w\mid\mathfrak d$ one gains $r$ entire digits even before (3). The opposite CM Tate character at $w$ is unramified. Make a finite unramified extension $F'_w$ killing it modulo $l^h$, so the connected character agrees with $\kappa_l$ modulo $l^h$. The field of $R_h$ is now $F'_w(\zeta_{l^h})$; the inertia image is the full unit group since $F_w/\mathbf Q_l$ was unramified and $\kappa_l$ has full unit image there. For each nonzero $B_0\bmod l$ the sum of $H([B]R_h)$ over $B\equiv B_0\bmod l$ is a relative field trace onto $F'_w(\zeta_l)$. The relative integers are free on the powers of $\zeta_{l^h}$ of degrees $0,\ldots,l^r-1$ over that base. This follows from the integral cyclotomic power basis over the unramified ring and the relation $\zeta_{l^h}^{l^r}=\zeta_l$. The trace is zero on all those powers except the constant, where it is $l^r$. Consequently each such cluster sum is divisible by $l^r$. Its angular coefficient $\theta^2(-B_0)$ is constant on the cluster.

This cancels the entire depth denominator in (1) at $w\mid\mathfrak d$. The remaining bound from (3) is strictly greater than $-1$. Since $F(\chi_l)/F$ is unramified at $w$, the valuation of $X_r$ is an integer. We have proved, also allowing $X_r=0$,
$$
 \begin{array}{ll}
       v_w(X_r)\ge0                                      & (w\mid\mathfrak d),\\
       v_w(X_r)\ge-r-a_w/(l-1)                           & (w\mid\mathfrak d^c).
 \end{array}                                                            \tag{4}
$$
The second estimate uses the integral terms and (3) directly. Outside $S$ and $l$ the quantities (1) are integral. Here the old normalization is fixed, $(p,l)=1$, and $\beta$ is an algebraic integer. The information in (4) concerns valuations in the at most cubic field, including the case where a fractional denominator occurs.

In particular take a generator $b$ of $\mathfrak d^c$ and put $e=3a_w/(l-1)\in\{1,2\}$ for $w\mid\mathfrak d^c$. All these $w$ give the same $e$ since $\mu_3\subset K$. Then
$$
                    b^{3r+e}X_r^3\in\mathcal O_F[S^{-1}].             \tag{5}
$$
Under the original infinite-primary hypothesis the specified valuation at $p$ of this fixed-field number is at least $3(n+1)$. At $r=0$ the only possible new denominator of $X_0^3$ is at the opposite prime of $K$, with exponent at most $e$. No ramification degree of a growing division field enters this assertion.

## One fixed field after an explicit cubic scaling

The new prime can also be removed from the *field* and from the denominator at once. Enlarge $S$ by the primes over $3$ and all the fixed ramified primes of $F$. There is a finite extension $F_*/F$, independent of the auxiliary prime, the study prime and the shells, such that for any choice of a cube root of the generator $b$ above,
$$
                          Y_r=b^r(\sqrt[3]b)^e X_r
                                  \in\mathcal O_{F_*}[S^{-1}].       \tag{6}
$$
Moreover $v_p(Y_r)\ge n+1$ under the hypothesis in (2). This gives a single fixed coefficient field for the integral test even before cubing.

To prove this, let $\chi_b(\sigma)=\sigma(\sqrt[3]b)/\sqrt[3]b$. At a place $w\mid\mathfrak d^c$ the tower on that CM Tate direction is the connected one, so its reduction on inertia is $\kappa_l\bmod l$. In a maximal unramified extension of $F_w$, the elements $\sqrt[3]b$ and $(\zeta_l-1)^{(l-1)/3}$ differ by a unit fixed by tame inertia up to its action on the residue. More precisely their ratio is a unit, every inertia element acts trivially on its reduction, and $\mu_3$ injects into the residue field. Thus $\chi_b$ on inertia reduces to $\bar\kappa_l^{(l-1)/3}$. The character of $X_r$ reduces there to $\bar\kappa_l^{-a_w}$. As $e(l-1)/3=a_w$, the product $\chi_b^e\chi_l$ is unramified at $w$. At $w\mid\mathfrak d$ both characters are unramified; for $\chi_b$ this follows from its being a Kummer character of a unit in residue characteristic different from three. At every other prime outside $S$, the unramifiedness of the CM Tate module of the good elliptic curve and the same unit calculation apply. Therefore the order-dividing-three character $\chi_b^e\chi_l$ is unramified outside the fixed $S$.

There are finitely many elementary cubic characters of $G_F$ unramified outside $S$. Indeed $\mu_3\subset F$ and the Kummer classes have valuations divisible by three outside $S$; their quotient by $S$-units modulo cubes embeds into the three-torsion of the $S$-ideal class group. Both groups are finite. The compositum of their fields gives a valid $F_*$. This proves the field claim in (6). Its integrality and the asserted study divisibility follow from (4), since the scaling has valuation $r+e/3$ at the opposite prime and zero at the connected prime. Changing the cube root multiplies all the readings by the same element of $\mu_3$.

## The normalized sequence consists of right translates of one vector

There is a separate exact calculation of the cost as $r$ grows, using the homogeneous split-row map itself. Write $D_0(X,Y)=1_{\mathbf Z_l}(X)1_U(Y)\theta^{-2}(Y)$ and $d_r=\operatorname{diag}(1,l^{-r})$. Then $D_r(z)=D_0(zd_r)$ is precisely the local disk input at depth $r$. In the normalized Godement section with prefactor $\alpha_l(\det g)|\det g|^{1/2}$, right translation gives the exact equality
$$
            v_{D_r}=z_*^{\,r}\,R(d_r)v_{D_0},
              \qquad z_*=\frac{\alpha_l(l)}{\sqrt l}.                 \tag{7}
$$
Here $R(d_r)v(g)=v(gd_r)$, and the other inducing character is $\alpha_l^{-1}$. To check (7), substitute $(0,t)gd_r$ in the same integral defining $v_{D_0}(gd_r)$ and take its determinant factor outside. The ratio is $\alpha_l(\det d_r)^{-1}|\det d_r|^{-1/2}=\alpha_l(l)^r l^{-r/2}$.

For $u=l$, $\theta(l)=1$: under local reciprocity a norm from $\mathbf Q_l(\sqrt[3]l)$ acts trivially on this extension, and the norm of $\sqrt[3]l$ is $l$. Thus $z_*=\mu_1(l)/\sqrt l$ is the marked arithmetic CM Euler root divided by $l$ and lies in $K$. In the disk toric ratio (3) of the one-direction trace the unramified variable at the augmentation equals this same $z_*$. With numerator and denominator cleared as in that comparison, the ratio between depth $r$ and depth zero is $z_*^r$ at the augmentation. Both the mass and first moment of the native measure are zero for all companions considered, unconditionally. The product rule therefore gives a ratio $z_*^r$ for the quadratic moments as an equality allowing zeros. Applying the even-sphere approximation in the algebraic normalization gives
$$
                        X_r-z_*^r X_0\ \in\ p^{n+1}\mathcal O_{\mathbf C_p}.
                                                                         \tag{8}
$$
Both terms use the same fixed truncations $b_q$. The scalar $z_*$ is a study unit.

For fixed $l$ the numbers $z_*^{-r}X_r$, as $r$ runs, form a finite set for each fixed study shell pair and fixed integer weights. Indeed use (7) in the globally normalized tensor with the other local factors fixed. The contribution at each generator is a value of the *one* automorphic function with local vector $v_{D_0}$ at a right-translated argument. This is a weight-two definite quaternionic function with trivial central character, invariant by an open compact subgroup at finite level and trivial on the derived real compact group. Its values form a finite set by finiteness of the definite ideal class set at that fixed level. A finite sum with the prescribed weights still ranges over a finite set. The character descent above applies term by term to (1), and $z_*\in K$. This explains why unbounded depth at a single auxiliary prime does not on its own produce infinitely many independent quadratic readings.

The expressions (2), (5) and (6) give a fixed-field algebraic integer test with an explicit moving local cost, and (8) compares the genuine read across depths without dividing by a varying automorphic period. A violation of the indicated $p$ divisibility would prove finiteness of the original usual primary group at that $p$. No such violation for infinitely many study primes follows from the valuation bounds or the finiteness of the translated alphabet.


## 补证：Two tame Mellin branches at the study prime and their full original theta trace

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-pair-of-tame-ordinary-mellin-branches-and-a-uniform-two-digit-trace-on-the-original-theta-surface.md)。以下保留全部证明正文。

# Two tame Mellin branches at the study prime and a two-digit Fourier formula on the original theta surface

Let $K=\mathbf Q(\sqrt{-3})$, $B=K+jK$, $j^2=-1$, and let $\varphi$ be the arithmetic CM character of $E:y^2=x^3+225$. The central character of $\mathrm{AI}_K(\varphi/|\varphi|)$ is trivial. Take the original trivial toric lines at $2,3,5$, including the ramified torus uniformizer at three, the integral spherical lines at the other good places, and the weight-two line at infinity. Denote the original ordinary unit root by $\alpha$, with $\beta=p/\alpha$.

There are infinitely many sufficiently large split primes $p$ on any prescribed fixed full old ray which are themselves positive prime values $p=x^3+30y^3$. Indeed in the affine-congruence binary cubic prime theorem used in [the one-prime construction](../notes/2026-12-10-one-moving-split-prime-for-the-positive-rank-cubic-companions-of-the-original-ordinary-period.md) take $x=1,y=0$ modulo the full fixed modulus, with $9$ included. Impose only the congruences in this sentence, with no separate local cube condition at the prime to be produced. The proof there gives $xy\ne0$ and an actual nontorsion point on $E_p:y^2=x^3+225p^2$. Now the varying ramification is **at** the study prime. We compute the change in the ordinary vectors and the physical test.

Use the Kummer character $\nu$ of $p$, trivial at the old places and with components $(\theta,\theta^{-1})$ at the study prime in the chosen order. Choose the order in which the original first inducing character $\mu_1$ has $\sqrt p\,\mu_1(p)=\alpha$. Thus $\mu_2=\mu_1^{-1}$ and $\sqrt p\,\mu_2(p)=\beta$. On units $\theta$ has order three and conductor one, and $\theta(p)=1$ since the norm of $\sqrt[3]p$ from its local cubic extension is $p$. Let $\eta$ be the cubic Dirichlet idelic character of conductor $p$ whose local unit character is $\theta^{-1}$. It is even, unramified off $p$, and $\eta_p(p)=1$. Since $p\equiv1\bmod9$, $\theta$ kills the global $\mu_6$. Write $\eta_K=\eta\circ N_{K/\mathbf Q}$. Below all character indices $a,i,k$ are in $\mathbf Z/3$.

Let $A_i$ be the anticyclotomic restriction of the original primitive Katz measure of $E$, evaluated on the finite branch $\nu^i$ and the same varying principal character. Its primitive Hecke factor is $\varphi\nu^i$. In particular $A_0$ is the native one, and $A_2$ interpolates the character of $E_p$. The finite branch is incorporated at $p$ before interpolation. The order at augmentation is denoted $d_i$, including infinity for an identically zero series. The original Selmer bound gives $d_0\ge2$, and $d_0\ge4$ when the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite. Also $A_2(1)=0$: the infinitely many rational multiples of the above point give $L(E_p,1)=0$ by the CM analytic-rank-zero theorem, and the Katz interpolation at that finite character has a finite local factor. No rational point or rank is assumed on $E_{p^2}$.

## One ordinary vector and its two actual angular labels

For $a=1,2$ define
$$
 \sigma_a=\mathrm{AI}_K\bigl((\varphi/|\varphi|)\nu^a\bigr)^B
                      \otimes(\eta^a\circ\det),\qquad
 \Omega_{a,i}=\nu^{\,i-a}\eta_K^{-a},\qquad k=2a-i.                 \tag{1}
$$
The determinant outside the split realizations means reduced norm. The restriction of $\Omega_{a,i}$ to the rational ideles is the inverse central character of $\sigma_a$. Its two unit components at $p$ are $\theta^i,\theta^k$ and both take value one on the rational uniformizer. At the old places transport the original toric vectors by the unramified norm twist; the Kummer part at $2,3,5$ is locally trivial. At infinity use the original line. Choose a single vector $f_a$ for all $i$ in (1).

Locally at $p$ the representation is the normalized principal series with inducing characters $\mu_1,\mu_2\theta^{-2a}$. Use the Godement map
$$
 v_\Phi(g)=\mu_1(\det g)|\det g|^{1/2}
       \int_{\mathbf Q_p^\times}\Phi((0,t)g)
                  (\mu_1^2\theta^{2a})(t)|t|\,d^\times t,
 \qquad C_a(X,Y)=1_{p\mathbf Z_p}(X)1_{\mathbf Z_p^\times}(Y)\theta^a(Y).
                                                                         \tag{2}
$$
Take unit mass on $\mathbf Z_p^\times$. On the maximal compact, $v_{C_a}$ is supported on $K_0(p)$ and has value $\theta^{-2a}(d)$ there, where $d$ is the lower-right entry. Indeed the integration is then over $t\in\mathbf Z_p^\times$ and the characters of $t$ cancel. This gives the conductor-one newvector, normalized by $v(1)=1$. It has $U_p$ eigenvalue $\alpha$ in the counting convention with right matrices $\left(\begin{smallmatrix}p&b\\0&1\end{smallmatrix}\right)$. At the identity their sum gives $\sqrt p\,\mu_1(p)=\alpha$; on the other Bruhat cell the unit contributions sum a nontrivial cubic character and the remaining term evaluates to zero. In particular this vector has no spherical parent correction.

Use $t(u)=\operatorname{diag}(u,1)$ and $g_n=\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$. Define the bounded measures $B_{a,i}$ by the stabilized masses $\alpha^{-n} f_a(t(u)g_n)$ on $u+p^n\mathbf Z_p$, with angular weight $\theta^i(u)$, then push to the principal unit coordinate. Multiplication of $g_n$ by the $p$ matrices above gives the children $u(1+p^n b)$, with right factor $\operatorname{diag}((1+p^nb)^{-1},1)$ fixing the test. Congruent lifts of $u$ give the same value. This proves compatibility from $n=1$ onward. The global function has finitely many values on the fixed definite class set for this $p,a$, so the measures are bounded in a discretely valued coefficient ring up to a common scale. We use full unit sums, keeping the same fixed Haar index in all branches.

For a deep primitive principal character $\chi$ these two measures have the bilinear comparison
$$
 B_{a,i}(T)\,(\iota B_{a,k})(T)
       = c_{a,i,p}[u_{a,i,p}]\,
                     A_i(T)\,(\iota A_k)(T),\qquad c_{a,i,p}\ne0.    \tag{3}
$$
Here $\iota$ inverts the principal character and the group-like factor permits a fixed change of conductor origin. The identity is of bounded measures after one scalar denominator. We give details about the ramified study test. On the dual side take $f_a^\vee=(\eta^{-2a}\circ\det) f_a$ in the contragredient, using self-duality before the Dirichlet twist. In the toric period against $\Omega_{a,i}^{-1}\chi^{-1}$ this gives the branch $k$ of the same $f_a$, since its additional unit factor on $t(u)$ is $\theta^{2a}(u)$. The dual vector has $K_0(p)$ character $\theta^{2a}$ on the *upper-left* entry. Its $U$ normalization on these cells is still $\alpha$ because $\eta_p(p)=1$. The conventional lower-right newvector of the dual representation would have the other unramified inducing character and would change the root.

For the newvector in (2), the normalized Kirillov function on diagonal arguments of nonnegative valuation is the unramified inducing character times the square root of the absolute value, and is zero on negative valuations. Equivalently its unit invariance follows from (2), its unit value from the Whittaker normalization, and its geometric nonnegative coefficients from the degree-one newvector local $L$-factor. Translation by $g_n$ contributes $\psi(t)$ and evaluates this function at $p^n t$. With unit Haar probability the Mellin integral at a character of conductor $p^n$ then reads only $v_p(t)=-n$ by unit Gauss orthogonality. At this valuation the Whittaker argument is a unit. The dual vector contributes the extra unit character $\theta^{2a}$ just computed, with the opposite additive character. Thus after the two counting indices cancel the Haar denominators, the study factors in the bilinear Waldspurger formula are
$$
              \alpha^{-2n}
                    G_n(\theta^i\chi)\,G_n(\theta^k\chi^{-1}),
 \qquad G_n(\xi)=\sum_{v\bmod p^n}^{\times}\xi(v)e^{2\pi i v/p^n}.
                                                                         \tag{4}
$$
All the characters here are even, so the sign on the dual additive character is immaterial. The global unramified-on-units parts of the two torus characters at the uniformizer cancel. The split torus bilinear local factor is the product of the two Kirillov Mellin integrals, with a fixed nonzero scalar for chosen models and Haar measures. This is the unnormalized bilinear formula; one need not divide by the pairing of the two particular translated vectors. The other local factors are the same nonzero full-old pairings as in the [original definite two-sector comparison](../notes/2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md), with the inverse twists removed in the bilinear pairing. At other good primes the full spherical interpolation factors are retained.

To check (4) against Katz, take $\psi=\varphi\nu^a\eta_K^a$, $\chi_0=\Omega_{a,i}^{-1}$, and the variable $\chi'=\chi^{-1}$ in [Burungale–Disegni, proof of Lemma 2.4, (2.12)–(2.13)](https://www.numdam.org/item/10.5802/aif.3381.pdf). The primitive characters in the two factors, after conjugating the second ideal argument, are $\varphi\nu^i\chi$ and $\varphi\nu^k\chi^{-1}$. Equivalently $\psi\chi_0^{-1}=\varphi\nu^i$ and $\psi(\chi_0^c)^{-1}=\varphi\nu^k$. They meet the two self-dualities in that local-factor computation. The ordinary unramified inducing root is $\alpha$. At conductor greater than the fixed tame conductors, the two epsilon factors in (2.13) have inverse unit characters $\theta^i\chi$ and $\theta^k\chi^{-1}$ in Tate's Gauss formula. They give (4), including both conductor powers. This is why one cannot replace their product by $p^n$ in general. The period comparison is at fixed weight and for fixed $a,p$; it provides a nonzero constant, with all test-dependent scalar normalizations retained. This proves (3) on primitive characters via the bilinear toric formula, as in [the original bounded ordinary interpolation](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). Bounded Fourier uniqueness proves the measure identity.

## The primitive rectangle restores the normalizer after stabilization

There is an exact interchange on the actual ordinary tests:
$$
                           B_{a,i}=\iota B_{a,k}.                     \tag{5}
$$
We use the stated coordinates and conductor origins for this equality. Let $n=2m\ge2$ and $\chi$ have exact conductor $p^{2m}$ and trivial tame part. Define $c_\chi\in\mathbf F_p^\times$ by $\chi(1+p^{2m-1}v)=e^{2\pi i c_\chi v/p}$. In the sum of right translates of (2), the central scalar $p^{-m}$ leaves the vector unchanged since its central character has value one on $p$. On the determinant-unit matrix $p^{-m}t(u)g_n$ the unramified determinant prefactor equals one. The resulting row coordinates for (2) are
$$
                         (p^m uX,\ p^{-m}(uX+Y)).
$$
Sum the test over $u\bmod p^n$ with weight $\theta^i(u)\chi(u)$. As a Schwartz function the sum depends on chosen unit lifts; on $v(X)\ge1-m$ changing a lift by $p^{2m}$ changes the second row coordinate by a multiple of $p$, hence preserves its unit mask and tame character. Summation over the last digits of $u$ kills all strata with $v(X)>1-m$, since the row is then unchanged and $\chi$ is primitive. The remaining conditions imply $v(X)=v(Y)=1-m$. Write $X_0=p^{m-1}X$, $Y_0=p^{m-1}Y$, $u_c=-Y_0/X_0$. On this stratum the allowed units are $u=u_c+p^{2m-1}v$, $v\in\mathbf F_p^\times$, in the finite sum. The last-digit Gauss sum gives exactly
$$
 G_1(\theta^a)\theta^{-a}(c_\chi)
  1_{(\mathbf Z_p^\times)^2}(X_0,Y_0)\,
       \theta^{-i}(X_0)\theta^{-k}(Y_0)\chi(Y_0/X_0).               \tag{6}
$$
Indeed the second-coordinate tame factor is $\theta^a(X_0v)$ and the Gauss character from $\chi$ is $e^{2\pi i c_\chi v/(p u_c)}$. Using $i+a=-k\bmod3$ gives the two displayed powers. All the signs at $-1$ are one.

The integral matrix for $j$ exchanges the two coordinates up to one minus sign. Under this exchange (6) becomes the corresponding formula for $(k,\chi^{-1})$, since $c_{\chi^{-1}}=-c_\chi$. This is an equality of the transformed *Schwartz functions*, hence also of their images in the ordinary packet. At all other places rational transfer by $j$ preserves the good spherical data and the real Gaussian. The product sign on the three original bad toric lines is $+1$ by [the calibrated rotary symmetry](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md); the present unramified norm twists do not change it since $\det j=1$. Rational left invariance now proves (5) at every primitive even conductor. A nonzero bounded series over a complete discretely valued ring, after division by its minimum coefficient valuation, is a unit times a distinguished polynomial by preparation. It cannot vanish at all these infinitely many distinct specializations. This establishes (5) at the full augmentation. It does not use an ordinary newvector for the opposite standard induction.

In particular (3) and (5) give
$$
                  2\operatorname{ord}_0 B_{a,i}=d_i+d_k.             \tag{7}
$$
The self branch $i=k=a$ is invariant under inversion. If it is nonzero its order is even, since inversion has derivative $-1$. Thus $d_a$ is even or infinite. In particular $d_2\ge2$ for the positive-rank companion; no information about the central value on $E_{p^2}$ is needed. For $a=1$, $i=0$ and $k=2$, both actual branches always have zero mass and first moment. If the original usual primary group is infinite, both also have zero quadratic moment. For $a=2$ the other paired labels are $0,1$ and retain the undetermined $d_1$. The $a=0$ row is the original spherical ordinary transform; its target branch and its inverse-pair branches use the original spherical parent. Spherical rotary symmetry and the same primitive comparison with the inverse characters give $2\operatorname{ord} B_{0,i}=d_i+d_{-i}$. The $a=1,2$ formula (2) for the newvector is not imposed at $a=0$.

## The fixed old theta input and the Fourier cost

Fix the positive Hermitian oscillator surface for $K+jK$ with form $|x|^2+|y|^2$, the common finite old Schwartz preimages and the archimedean Gaussian. The construction and algebraic normalization are the same as for [the one-direction trace](../notes/2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md). Circle and finite compact source representatives suffice by principality of the split ideal ratios. Their extra character at $p$ cancels the simultaneous unit character $\theta^a$ of each complete input in (6); at other finite compact units the extra character is trivial. The target twist is already incorporated in (2). Thus in this realization the value at the identity of the full input is the fixed old theta functional $\mathcal T$ applied to that input, with the same probability and old period. Use this normalization of $f_a$ here. The identity first applies to the whole matching test; its expansion into individual modulations is taken by linearity after the source integral has been removed. Write $S(P,Q)$ for evaluation of the fixed old section of this surface in the symmetric Heisenberg frame. The two CM torsion coordinates in the next formula are the two parallel *dual* coordinates of the chosen split row polarization. This identifies the kernel without replacing it by the formal logarithm of a torsion point.

First, simultaneous dilation of a test by $z\mapsto pz$ in (2) multiplies its homogeneous vector by $p/\mu_1(p)^2=\beta^2$. This follows by substituting $pt$ for the scalar $t$ in the integral, using $\theta(p)=1$. Accordingly (6) contributes $\beta^{2m-2}$ times the unit-square test on unscaled $(X,Y)$. Second, its two ordinary additive Fourier coefficients at unit frequencies $A,B\bmod p^n$ have combined constant
$$
 p^{-2n}G_n(\theta^{-i}\chi^{-1})G_n(\theta^{-k}\chi)
        =p^{-n}\theta^a(c_\chi).                                    \tag{8}
$$
To verify it, in $G_n(\chi)$ sum along the orbits of $v\mapsto v(1+p^{n-1}b)$. Only $v\equiv-c_\chi\bmod p$ survives, so inserting a tame character $\theta^j$ multiplies the sum by $\theta^j(-c_\chi)$. For $\chi^{-1}$ the residue is $c_\chi$. Also $G_n(\chi)G_n(\chi^{-1})=p^n$. Since $-(i+k)=a\bmod3$, this proves (8). Nonunit frequencies give zero by primitivity. The factor in (8) cancels the last-digit angular character in (6).

Take $P_n$ as the physical generator given by the additive modulation of conductor $p^n$ in either identical CM coordinate. Combining these calculations, the $U$ normalization, and the full two-variable Fourier transform gives
$$
 B_{a,i}(\chi)=
  \frac{G_1(\theta^a)}{p^2}\,\alpha^{2-2n}
       \sum_{A,B\in(\mathbf Z/p^n)^\times}
         \theta^i(A)\theta^k(B)\chi(A/B)\,
                             S([A]P_n,[B]P_n),\qquad n=2m.           \tag{9}
$$
The coefficient follows from $\alpha^{-n}\beta^{n-2}p^{-n}=p^{-2}\alpha^{2-2n}$. Right multiplication by an integral unit changing the additive convention changes the torsion generators simultaneously. Formula (9) uses the explicit convention $e^{2\pi i/p^n}$ in both coordinates. The evaluation at a torsion fiber is integral in the good cubical model, even in residue characteristic $p$: the $p^{2n}$-th power of the fiber identification is rigidified by $[p^n]^*\mathcal L\simeq\mathcal L^{p^{2n}}$. This bounds the denominator in (9) by two study digits at every even depth in the common normalization. The leading tame Gauss sum has positive fractional valuation. Its exact valuation depends on the chosen embedding and is not treated as a study unit.

This gives a complete low-order question on the actual original surface with no auxiliary division prime: a nonzero quadratic coefficient on the paired branches $(a,i,k)=(1,0,2)$ forces finiteness of the usual primary group at that study prime. The nonzero rational point was used on the curve with coefficient $225p^2$. The angular tests in (9) still sum over all ordered unit pairs, and neither the common surface nor its uniform two-digit cost proves that its indicated quadratic coefficient is nonzero for infinitely many of the prime values.


## 补证：An integral measure on the physical division grid and six genuine quadratic trace sections

完整补证原稿见 [来源笔记](../notes/2026-12-10-an-integral-measure-on-the-original-split-division-grid-and-its-six-quadratic-trace-sections.md)。以下保留全部证明正文。

# An integral measure on the original split division grid and its six quadratic trace sections

Let $C$ be the CM elliptic coordinate of the positive definite theta surface $A=C^2$ for $K+jK$, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. Use the original curve $y^2=x^3+225$, the split prime values $p=x^3+30y^3$ on the full old ray, and the fixed old section $S$ of [the two tame branches](../notes/2026-12-10-a-pair-of-tame-ordinary-mellin-branches-and-a-uniform-two-digit-trace-on-the-original-theta-surface.md). All old components at $2,3,5$, the real Gaussian and the cubical rigidification are those of that source. Enlarge the fixed exceptional set to ensure good unramified integral models of the data. Let $\alpha$ be the arithmetic Euler root which is a unit at the study place, $\beta=p/\alpha$, and $P_n$ the additive modulation of conductor $p^n$ in either of the two parallel dual directions of $C$. Set $pP_n=P_{n-1}$. Let $\theta$ be the cubic character in the first component of the Kummer character of $p$. For $a=1,2$ and $i\bmod3$ set $k=2a-i\bmod3$. Write $\Gamma=1+p\mathbf Z_p$, $U_n=(\mathbf Z/p^n)^\times$, $D_n=\Gamma/(1+p^n\mathbf Z_p)$, and $\langle t\rangle=t/\omega(t)$ for removal of the Teichmüller part. In each $D_n$ use the Dirac group ring basis.

## Distribution before passage to primitive characters

With the symmetric splitting of the Heisenberg group on the marked CM division direction, put
$$
 Q_n=\sum_{A,B\in U_n}\theta^i(A)\theta^k(B)\,
       S([A]P_n,[B]P_n)\,[\langle A/B\rangle]\quad(n\ge1).
 \tag{1}
$$
The torsion scalars are integral at good places. This holds also for connected torsion by the rigidified isomorphism $[p^n]^*\mathcal L\simeq\mathcal L^{p^{2n}}$ on a symmetric line. Its isomorphism on a torsion fiber identifies the indicated power with the rigidified fiber at zero. The canonical symmetric splitting on the odd isotropic subgroup is compatible with restriction and with multiplication by units. These are the same evaluation scalars and the same embedding of the CM period as in the cited source.

Write $\operatorname{pr}$ for the quotient of adjacent finite group rings. The exact distribution and its continuous specialization are
$$
 \operatorname{pr} Q_n=\alpha^2Q_{n-1}\quad(n\ge2),\qquad
 \mathcal W_{a,i}=\lim_n\alpha^{-2n}Q_n
             =\frac{p^2}{G_1(\theta^a)\alpha^2}\, B_{a,i}.
 \tag{2}
$$
The integral measure on the left has no depth-dependent scalar at the study place.

Here is the computation on the physical test, including characters that are imprimitive at the indicated level. Pair (1) with an arbitrary function on $D_{n-1}$. For the input at the study place write the modulations as $e((AX+BY)/p^n)1_{\mathbf Z_p^2}(X,Y)$, with the fixed additive convention in the two-branch formula. Sum over the $p$ lifts in each coordinate of each pair at level $n-1$. The angular coefficients and the test on $D_{n-1}$ are constant over these lifts. Their two additive sums force $(X,Y)\in p\mathbf Z_p^2$ and supply $p^2$. What remains is the full level $n-1$ test evaluated at $(X/p,Y/p)$. It still has the required simultaneous cubic character, so the compact source integral and its original volume are unchanged. In the normalized Godement map of the two-branch formula the substitution $(X,Y)\mapsto(pX,pY)$ multiplies the homogeneous vector by $\beta^2$. The inverse substitution multiplies it by $\beta^{-2}$. This gives $p^2\beta^{-2}=\alpha^2$ for the **entire** matching test. The calculation does not apply the homogeneity to individual nonmatching Heisenberg letters. The primitive even conductor formula in that source now identifies the two sides of the measure identity at all its primitive even conductors.

For bounded Fourier uniqueness one may use a fixed discretely valued coefficient ring: for each fixed $p$, the coefficients in (1) themselves transform under $G_F$, with $F$ the fixed old field containing $\mu_3$, by the order-dividing-three character $\theta^{-i-k}(\rho_{\mathfrak d})$. Here $\rho_{\mathfrak d}$ is the CM character on this division direction. Indeed Galois acts on both indices through the same scalar, fixes their ratio, and preserves the symmetric splitting. Hence one finite extension contains these coefficients at every $n$. After adjoining the normalizations of $B_{a,i}$ and clearing fixed scalars, preparation in the one-variable Iwasawa algebra proves equality from the infinitely many primitive even conductors. This supplies (2) at all orders.

Let $d_n(t)\in[0,p^{n-1}-1]$ be the representative of $\log_p\langle t\rangle/\log_p(1+p)$ modulo $p^{n-1}$. For $j=0,1,2$ define
$$
 L_{n,j}=\alpha^{-2n}\sum_{A,B\in U_n}\theta^i(A)\theta^k(B)
                   \binom{d_n(A/B)}j S([A]P_n,[B]P_n).              \tag{3}
$$
It is congruent modulo $p^{n-1}$ to the $j$th power-series coefficient of $\mathcal W_{a,i}$ in the parameter $[1+p]-1$. Indeed the binomial test on any principal coset changes by an element of $p^{n-1}\mathbf Z_p$ there since $j!$ is a unit. In the paired branches $a=1,\ (i,k)=(0,2),(2,0)$ the first two coefficients vanish for all the chosen primes. If the original usual primary group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite the third vanishes as well. These assertions follow from the actual ranks and the product of the two different Mellin branches in the cited source. They retain the scalar in (2). The latter need not be a unit.

## Which direction the additive modulation selects

At the marked study place the $P_n$ are on the étale summand of the ordinary CM group. Consequently they reduce to points of exact order $p^n$. We give a calibration because interchanging the character on the inducing lines does not by itself identify a geometric Heisenberg direction.

Keep the very same Weil realization and degree, using its original spherical source at $p$ for this calibration. There exists a fixed translate of the original old tensor, unmodified at $p$ for all sufficiently large $p$, whose section $S_*$ satisfies $S_*(0,0)\ne0$. More explicitly one can use the class with $W(\delta,4)\ne0$ in [the norm-nineteen calculation](../notes/2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md). The underlying quaternion $q=\delta+4j$ has norm $19$. A nonzero such old reading, or either of its normalized conjugates giving a nonzero integral reading, is a value of the same spherical lift at a finite adelic argument supported at the fixed old places. The reduced norms there are $19$ or $19^{-1}$, which are norms from $K$ since $19$ splits and is principal. Choose a fixed generator above $19$ and its inverse at the required places to lift this argument to the unitary similitude pair. Away from these finitely many places keep the old data; a fixed ideal factor at $19$ is harmless and all its choices are independent of $p$. Thus, by the defining theta lift with the unramified study vacuum, the value is the fixed compact source sum of the corresponding old theta letters at zero. At least one matching old tensor sum has this nonzero value. Equivalently keep the whole compact old sum as $S_*$. Its old toric character is the one of the original spherical source at the study place. This uses a translate inside the original global theta realization, with its fixed complex period, and changes neither the local additively modulated vacuum nor the CM dual coordinates there. We use this letter only to determine the geometric direction. In the fixed algebraic normalization its nonzero center is a unit off a finite set of primes.

For the original spherical source, the transfer of $1_{p\mathbf Z_p^2}$ is $\beta^{-2}$ times that of $1_{\mathbf Z_p^2}$ by the same Godement substitution, now with trivial simultaneous character. The complete sum of both additive modulations of level one is exactly $p^2 1_{p\mathbf Z_p^2}$. It follows, with the same fixed old normalization on both sides, that
$$
 \sum_{A,B\bmod p} S_*([A]P_1,[B]P_1)=\alpha^2 S_*(0,0).            \tag{4}
$$
The unramified CM torus inducing data and the theta normalization in this argument are those of the original weight-two lift, not of an independently rescaled cubic lift.

Suppose $P_1$ specialized to zero at the study place. On the good model each torsion fiber in (4) would specialize to the rigidified fiber at zero. More precisely the $p^2$-power of its evaluated scalar reduces to $S_*(0,0)^{p^2}$ under $[p]^*\mathcal L\simeq\mathcal L^{p^2}$; both rigidifications at the origin agree and all permissible $p$-power roots of unity reduce to one. Frobenius squared is injective on the residue field, so **every scalar** in this sum reduces to the same $S_*(0,0)$. Its sum reduces to zero, contrary to the right side of (4). This proves the assertion for $P_1$. The split CM decomposition has exactly one connected and one étale summand and the chosen direction is a single CM summand. The compatibility $pP_n=P_{n-1}$ proves the exact reduction orders. At the place over the opposite prime of $K$ the same algebraic points are on the connected summand by the CM action on the tangent line. This last statement concerns the unchanged algebraic points.

## A quadratic trace in a vector bundle of rank six

We describe the full reduction of (3) for $n=2$, including its Teichmüller factors. Denote reduction at the marked prime by a bar, and work over an algebraic closure of its residue field. The degree-$p$ CM endomorphism $V$ cutting out the étale line $\langle\bar P_1\rangle$ is separable. Use the twofold product $v=V\times V$ on $\bar A$. Let $\mathcal L$ denote the symmetric rigidified polarization line of $S$. Its Hermitian form is diagonal of equal CM type; the entire calculation also works for the two separately fixed diagonal degrees. Thus $v^*\mathcal L$ and $\mathcal L^p$ have the same polarization. Their difference, being symmetric in $\operatorname{Pic}^0$, has order dividing two. If necessary use once and for all the line $[2]^*\mathcal L$ and $[2]^*S$, and replace each $P_n$ by $[2^{-1}\bmod p^n]P_n$. This changes none of the original values in (1), by functoriality of symmetric evaluation. On this line the difference disappears, giving the rigidified integral isomorphism $v^*\bar{\mathcal L}\simeq\bar{\mathcal L}^p$. In particular $\bar S^p$ gives a section of $v^*\bar{\mathcal L}$. Evaluating it at a selected lift of a base division point, in the fiber over that base point, gives exactly the $p$th power of the old evaluation. This follows either by pullback of the symmetric lift or by raising the torsion identification to its $p$-power order and using injectivity of Frobenius in the residue field. Consequently the deck translations used next put all terms in each sum in a common line.

Let $G=\ker v=(\mathbf F_p)^2$, with generators $\bar P_1$ on each axis. Set $I=(T_{1,0}-1,T_{0,1}-1)$ in the deck group algebra, where $T_{u,v'}$ translates the argument by $(u\bar P_1,v'\bar P_1)$. Define the subbundle
$$
             \mathcal D_2=(v_*\mathcal O_{\bar A})[I^3].
 \tag{5}
$$
It has rank six. Indeed, on an étale trivialization of this finite étale torsor the pushforward is the function algebra on a simply transitive $G$-set. Its functions killed by all third differences are the polynomials of total degree at most two in the two sheet labels. Alternatively the regular pairing gives the dual of $k[G]/I^3$, which has basis of degrees $0,1,2$ and dimension $1+2+3$. Descent gives the asserted bundle. For $h,l\ge0,\ h+l\le2$ put
$$
        M_{h,l}=\sum_{u,v'\in\mathbf F_p} u^h(v')^l\,
                   T_{u,v'}(\bar S^p)
       \in H^0(\bar A,\bar{\mathcal L}\otimes\mathcal D_2).          \tag{6}
$$
The third finite differences of the scalar polynomial vanish identically, proving the asserted inclusion even when some of these sections vanish.

For each $a_0,b_0\in\mathbf F_p^\times$, let $\hat a_0,\hat b_0$ be their Teichmüller lifts modulo $p^2$. Use the base point $v([\hat a_0]\bar P_2,[\hat b_0]\bar P_2)$ and the sheet $([\hat a_0]\bar P_2,[\hat b_0]\bar P_2)$. Evaluate (6) there and use the fixed torsion rigidification at the base point. For the coefficients of the six basis monomials use the polynomial
$$
                          \binom{a_0^{-1}u-b_0^{-1}v'}{j}.            \tag{7}
$$
Multiply the resulting value by $\bar\theta^i(a_0)\bar\theta^k(b_0)$ and sum over all $a_0,b_0\ne0$. The result is exactly $\overline{\alpha^{4}L_{2,j}}^{\,p}$. To see it write $A=\hat a_0(1+pt)$, $B=\hat b_0(1+pt')$. In characteristic $p$, $d_2(A/B)=t-t'$, and the deck shifts from the chosen sheet are $u=a_0t,\ v'=b_0t'$. Tame roots and coefficients of (7) lie in $\mathbf F_p$, so the $p$th power needed for the common fiber accounts for every term. This also shows why the distinguished lifts matter even though the vector bundle has small rank.

In particular the paired order-two test at level $p^2$ involves evaluations of six specific traces on the étale isogeny of the original surface. A nonzero result for $j=2$ at one such prime implies finiteness of its usual primary group by (2)–(3). The dimension of (5) counts the ambient sections at that prime. It gives no lower bound for this particular weighted trace and supplies no assertion of infinitely many nonzero primes.


## 补证：Wrapped opposite-prime traces and the exact critical archimedean scale

完整补证原稿见 [来源笔记](../notes/2026-12-10-opposite-prime-divisibility-of-wrapped-ordinary-moments-and-the-critical-archimedean-bound.md)。以下保留全部证明正文。

# Opposite-prime divisibility of wrapped ordinary moments and the critical archimedean bound

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and keep the prime values $p=x^3+30y^3$ on the full old ray, the fixed algebraic theta section $S$ on $C^2$, and the actual paired angular labels $(a,i,k)=(1,0,2),(1,2,0)$ of [the integral split division grid](../notes/2026-12-10-an-integral-measure-on-the-original-split-division-grid-and-its-six-quadratic-trace-sections.md). The proof of the valuation estimates works also for the other prescribed labels $a=1,2,\ i+k=2a\bmod3$. Use its notation $Q_n,\alpha,\beta,P_n,\theta$. Let $F$ be a fixed Galois number field containing $K$, the old models, the sections and their rigidifications. Enlarge a fixed finite exceptional set $S_0$ to clear their denominators, the bad primes, and the ramification of $F/\mathbf Q$. We use all sufficiently large primes in the given family. Normalize valuations by $v(p)=1$.

Set $n\ge2,\ M=p^{n-1}$ and $h=1+p$. For each principal ratio choose its exponent $d\in[0,M-1]$ modulo $p^n$, so its principal part is $h^d$. For $j=0,1,2$ form the genuine cyclic moment
$$
       L_{n,j}=\sum_{d=0}^{M-1}\binom dj\,c_{n,d},\qquad
       c_{n,d}=[h^d]\alpha^{-2n}Q_n .                               \tag{1}
$$
In particular $d$ is the representative of the **ratio**, including when two chosen input exponents wrap around. In (1), $[h^d]$ means to take that basis coefficient. The opposite of the marked study prime is the prime of $K$ generated by $\alpha$. The actual division points $P_n$ occurring on both coordinates of (1) are connected at this opposite place.

## Two trace factors at the connected place

One has
$$
 v_w(c_{n,d})\ge -n-1,\qquad
 v_w(L_{n,j})\ge-2-\frac{j}{p-1}
       \quad (w\mid (\alpha)).                                       \tag{2}
$$
In fact $v_w(L_{n,j})\ge-2$. The first factor in this double trace uses all simultaneous conjugates; the other comes from the arithmetic progression of possible ratio exponents and its actual additive phase. We give the proof.

The theta line on $C^2$ is the exterior product of the two fixed coordinate lines, after fixed old scaling and the fixed doubling if necessary. Its Hermitian form is diagonal. A residual $\operatorname{Pic}^0(C^2)$ factor also splits as a product from the two copies of $C$. Choose finite integral bases off $S_0$ and expand $S(P,Q)=\sum c_{uv}s_u(P)t_v(Q)$ with $c_{uv}\in\mathcal O_F[S_0^{-1}]$. The symmetric splitting on the isotropic grid is the product of the two symmetric splittings, so this identity holds on the actual evaluation scalars.

At $w\mid(\alpha)$ make a finite unramified extension $F'_w$ killing the opposite étale Tate character modulo $p^n$. In the division direction the Galois character then agrees modulo $p^n$ with the cyclotomic character by the Weil pairing. The field of the points is $F'_w(\zeta_{p^n})$, and the evaluation scalars for each factor in the product are in its integers by Galois equivariance and the integral torsion rigidification of the grid. The powers of $\zeta_{p^n}$ form an integral basis over the unramified integers in degrees $0,\ldots,\varphi(p^n)-1$. One can work in this extension without changing the normalized valuations. For fixed Teichmüller factors on the two indices, expand the two scalar values at those two torsion points in this integral basis. Multiplication of the indices by $h^{d_1},h^{d_2}$ acts on the two expansions by the respective cyclotomic Galois actions. Thus each term before the common $\alpha^{-2n}$ is a scalar integer combination over $\mathcal O_{F'_w}$ of sums with phases $\zeta_{p^n}^{t h^{d_1}+s h^{d_2}}$. The coefficients of the expansions are fixed throughout the two wild orbits. The tame factors in the given branch are constant on them.

For fixed $d=d_1-d_2\bmod M$ sum first over $d_2$. The map $u\mapsto(h^u-1)/p\bmod M$ is bijective, since $h$ generates the principal units. The complete sum is
$$
     M\,\zeta_{p^n}^{t h^d+s}\;1_{\{\,M\mid t h^d+s\,\}}.            \tag{3}
$$
This proves the first estimate of (2). For the second, sum (3) over $d$ with weight $\binom dj$. If $M$ divides both $s,t$, the phase is constant on the full range and $\sum_d\binom dj=\binom M{j+1}$ has valuation $n-1$ for these $j$. If just one valuation is less than $n-1$, they must agree below $n-1$ for the congruence to have a solution. Write $b=v_p(t)=v_p(s)\le n-2$. Upon dividing by $p^b$ the solutions, when nonempty, are exactly
$$
      d=d_0+p^{L}v,\quad L=n-2-b,\quad
      0\le d_0<p^{L},\quad 0\le v<p^{b+1}.
$$
This follows from the precise order of $1+p$ modulo $p^{n-1-b}$. On this progression the phase in (3) is a constant times $\epsilon^v$ for a primitive $p$th root $\epsilon$. In fact $v_p(t h^{d_0}(h^{p^L}-1))=n-1$, and the higher binomial terms have valuation at least $n$. Thus, including the case $L=0$, the constant term of $\binom{d_0+p^L v}{j}$ in $v$ contributes zero.

For $1\le l\le j$ its coefficient of $v^l$ has valuation at least $Ll$ as $j!$ is a unit. Also
$$
             v_p\left(\sum_{v=0}^{p^{b+1}-1}v^l\epsilon^v\right)
                        \ge b+1-\frac l{p-1}.
$$
Apply $(z\,d/dz)^l$ to $(1-z^{p^{b+1}})/(1-z)$ at $\epsilon$. In each surviving term at least one derivative strikes the numerator, giving a factor $p^{b+1}$, and at most $l$ powers of $1-\epsilon$ occur in the denominator. The second sum in (3) consequently has valuation at least $L+b+1-j/(p-1)=n-1-j/(p-1)$. Together with the first $M$ this proves (2), since $v_w(\alpha)=1$. In particular the estimate treats the carry region without passing to a difference of two unwrapped weights.

By the common Galois action on the two coordinates, every $c_{n,d}$ and $L_{n,j}$ transforms over $F$ by the same character $\xi=\theta^{-(i+k)}(\rho_{\mathfrak d})=\theta^a(\rho_{\mathfrak d})$, where $\mathfrak d$ is the direction of $P_n$. Hence its field has degree at most three over $F$. Its valuation group at $w$ is contained in $\frac13\mathbf Z$ (an order-dividing-three character cuts out a cyclic extension of degree one or three). For $p>7$ this improves the second estimate to $-2$.

## Fixed field and all local scales

There is a fixed number field $F_*/F$, independent of $p,n,j$, and an explicit $e_p\in\{1,2\}$ such that
$$
                 Y_{n,j}=\alpha^2(\sqrt[3]\alpha)^{e_p} L_{n,j}
                              \ \in\mathcal O_{F_*}[S_0^{-1}].         \tag{4}
$$
To choose $e_p$, at the prime $(\alpha)$ reduce $\theta^a(x)$ to $x^t$ on $\mathbf F_p^\times$, with $t=(p-1)/3$ or $2(p-1)/3$, and take $e_p\equiv-3t/(p-1)\bmod3$. Since $\mu_3\subset K$ the choice is the same at every extension of this marked prime of $K$. On inertia there the character of the varying cubic root is $\bar\kappa_p^{(p-1)/3}$, as one sees by dividing the root by $(\zeta_p-1)^{(p-1)/3}$ and reducing the resulting unit. The character $\xi$ restricts to $\bar\kappa_p^t$. At the prime $(\beta)$ both characters are unramified: the actual point direction there is étale, and $\alpha$ is a unit. At good primes away from $p$ both are likewise unramified. The product character has order dividing three and is unramified outside fixed $S_0$. The Kummer description by $S_0$-units modulo cubes and the three-torsion in the $S_0$-class group gives finitely many such characters. Take $F_*$ to contain all their fields.

The scale in (4) has valuation $2+e_p/3$ at $(\alpha)$ and zero at $(\beta)$. Thus (2) gives integrality at the opposite prime of $K$ even without cubing. At the marked study prime all the moments are integral to begin with. At the chosen embedding the hypothesis that the original usual primary group is infinite gives
$$
                            v_p(Y_{n,j})\ge n-1\qquad (j=0,1,2) .     \tag{5}
$$
For the paired branches (5) for $j=0,1$ is unconditional. All primes outside $p,S_0$ are integral termwise. The old line and its integral model give bounded old denominators for (1), independent of $n$ for fixed $p$. Reversing the marking to make the other root ordinary changes the division direction. The same $Y_{n,j}$ in (4) has only (2) at the place where its original division points are connected.

## An arithmetically equivalent representative at the critical height scale

There is a second, smaller representative with the same high study divisibility. All bounds in this paragraph are for each fixed admissible $p$, uniformly in the depth $n$. By the measure identity of the grid, its individual cylinder values have the exact form
$$
 c_{n,d}=\alpha^{-n}\,s_{n,d},\quad
 s_{n,d}=\frac{p^2}{G_1(\theta^a)\alpha^2}
       \sum_{\tau\in\mu_{p-1}}\theta^i(\tau)
                     f_a(t(\tau h^d) g_n).                           \tag{6}
$$
Here $f_a$ is the same globally normalized, conductor-one vector as in that identity. On the definite automorphic quotient it takes finitely many values for fixed $p$: the real weight-two component is one-dimensional, and the center acts by a finite character. Thus the $s_{n,d}$ range over a **single finite set** $\mathcal A_p$ independent of $n$, for every complex embedding. This assertion is about the normalized individual classes; the scalar in (6) is retained.

Group the integers $\binom dj$ by the exact same value $s_{n,d}=s$. For each group replace its total by the least absolute representative $r_{s,n,j}$ modulo $M$. Omit empty groups. Put
$$
 \widetilde L_{n,j}=\alpha^{-n}\sum_{s\in\mathcal A_p} r_{s,n,j}s,
 \qquad
 \widetilde Y_{n,j}=\alpha^2(\sqrt[3]\alpha)^{e_p}\widetilde L_{n,j}.
 \tag{7}
$$
This grouping by equality of algebraic values remains valid in every embedding. The difference between (7) and (1) is a sum of integer multiples of $M c_{n,d}$, choosing one occurring representative in each group. At any study place each difference is divisible by $p^{n-1}$, and by the first bound of (2) it has valuation at least $-2$ at every opposite place. Each chosen value in (6) has the very same Galois character as the raw cells, so (4)–(5) and the bound on old denominators hold also for (7). At every complex embedding one now has
$$
                   |\widetilde Y_{n,j}|\ll_p p^{n/2}.                \tag{8}
$$
Indeed $|\alpha|=\sqrt p$, each residue in (7) is at most $M/2$ in absolute value, and the finite set (6) and the scale in (4) are independent of $n$. Thus two bits of information which would be lost by bounding the individual torsion terms, namely the cylinder normalization and its finite set of class values, are material to the archimedean estimate.

One can also state the boundedness at the threshold as a lattice assertion. Up to one common nonzero scalar depending on $p$, the values of $f_a$ belong to $K$. To verify this, use the definite class model with a compact open kernel inside the prescribed level. Its finite space of functions and all translates have a $K$-structure, including the finite central character with values in $\mu_3$. Away from the level the Hecke eigenvalues before the finite norm twist are rational: $\varphi\nu^a$ is the character of the rational sextic twist with Kummer exponent $a$, and the finite norm twist multiplies its eigenvalues by powers of $\mu_3$. Strong multiplicity one and Jacquet–Langlands isolate this representation. At the fixed bad primes retain the original one-dimensional marked lines in the old types, with their ramified uniformizer conditions, transported by the finite norm twist. Their defining finite compact matrices and characters are over $K$, as in the original definite table. At $p$ impose the conductor-one $K_0(p)$ law with its specified lower diagonal character. Newvector uniqueness makes this a line. Thus the prescribed global line, being the intersection of these spaces of linear equations over $K$, has a $K$-valued generator. For the physical vector the remaining scalar is unchanged throughout (6). In particular there is a nonzero number $\lambda_p$ with $\mathcal A_p\subset\lambda_p K$. If the finite set contains a nonzero value take it as $\lambda_p$; it is algebraic by (1). The case of an identically zero set needs no normalization.

Suppose the relevant coefficient of $\mathcal W_{a,i}$ vanishes. With the choice just made,
$$
        z_{n,j}=\frac{\sum_s r_{s,n,j}\,s/\lambda_p}{p^{n-1}}
                         \in K                                       \tag{9}
$$
ranges over a finite set. At the study embedding (5) and the fact that $\alpha$ is a unit bound its denominator independently of $n$. Because (9) lies in $K$ this is a bound at the prime $(\beta)$ of that field. At the opposite embedding use the bound $v(\widetilde L_{n,j})\ge-2$ and $v(\alpha^n)=n$, giving $v(z_{n,j})\ge-1-v(\lambda_p)$. The other finite denominators are bounded since the finite set $s/\lambda_p$ is fixed and $p$ is a unit there. Both archimedean embeddings of (9) are bounded by the grouping in (7). A fixed fractional ideal of $K$ is discrete in its complex embedding, which proves finiteness. Conversely if (9) is finite then (7), and hence (1), have study valuation at least $n-O_p(1)$; (1) converges at that place to the actual measure coefficient, so this coefficient is zero.

The unconditional zeros of orders zero and one already obey this finite-set property. For order two it provides a test with a fixed number field and sharp enough control to reach a bounded lattice at each individual prime. The bound (8) and the lattice argument do not prove that the second moment escapes this finite set for infinitely many of the chosen primes.
