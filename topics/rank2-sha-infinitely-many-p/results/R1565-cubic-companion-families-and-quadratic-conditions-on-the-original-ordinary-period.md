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
