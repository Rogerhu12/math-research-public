# R1545 — 普通素数的完整七族 theta 与精确剩余两环

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-full-seven-adic-family-and-the-two-surviving-split-ordinary-annuli-on-every-even-hamilton-shell.md)。以下保留全部证明正文。

# The full seven-adic family and the two surviving split ordinary annuli on every even Hamilton shell

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $B=K+bK$ with $b^2=-2$ and $bt=\bar t b$. Use the complete Hamilton theta lift with old tests at $2,3,5,\infty$, the marked split seven $7=\lambda\bar\lambda$, and characters $\vartheta=\theta_{300}$, $\Omega=\theta_{225}/\vartheta$, $\vartheta/\Omega=\theta_{400}$. Here $\theta_d$ denotes the unitary normalization of the arithmetic CM character $\varphi_d$. We work at a sufficiently large good **split** study prime $p=\mathfrak p\bar{\mathfrak p}$. Choose the marked $p$-adic embedding so that the arithmetic parameter at $\mathfrak p$ has valuation one. Write $\beta_0=\varphi_{300}(\mathfrak p)$ and $\alpha_0=\varphi_{300}(\bar{\mathfrak p})$, so $\alpha_0\beta_0=p$.

Take every anticyclotomic ring class character $\nu$ of $7$-power order unramified outside seven, including $1$. Its marked split seven unit character is $\theta$. The target form has representation $\Pi_\nu=(\mathrm{AI}_K(\vartheta\nu))^{B^\times}$, torus character $\Omega/\nu$, and seven input $1_U(X)1_U(Y)\theta(Y)^{-2}$ with $U=\mathbf Z_7^\times$. Use the *joint* integral algebraic theta normalization of [the finite-section construction](../notes/2026-12-09-a-finite-elliptic-section-forced-by-all-balanced-conductor-seven-tests-on-one-hamilton-shell.md), including its finite Weil actions and common algebraic period. Write $f_\nu$ for this class vector and
$$
  \alpha_\nu=\alpha_0\nu(\bar{\mathfrak p}),\qquad
  \beta_\nu=\beta_0\nu(\mathfrak p),\qquad \alpha_\nu\beta_\nu=p .
$$
Let $\Theta_\nu$ be its ordinary stabilized torus measure, using target slopes given by first over second coordinate. Write $J_\nu=\int_{\mathbf Z_p^\times}\log_p(c)\,d\Theta_\nu(c)$. This is the trivial tame branch with the usual logarithm, so a logarithm of a principal generator is included. A fixed reversal of the slope reverses all the logarithms. All valuations below use $v(p)=1$.

We give an integral section $\mathcal H_m$ on a single elliptic curve for each $m\ge1$ and compute its coefficient content through $p^{2m}$. Its two maps have the same degree $D^2d_2p^{2m}$ even though they come from different spheres. At the study place the associated source combination has an exact expression on just two outer annuli in the actual split Schrödinger space. The section retains the complete seven-family, including its unit-annulus trivial branch.

## Ordinary comparison for every member of the family

The primitive factors of the torus period at study character $\chi$ are $\theta_{225}\chi$ and $\theta_{400}\nu^2\chi^{-1}$. At $2,5$ a rational uniformizer has trivial value under the unramified anticyclotomic $\nu$. At $3$ the ramified uniformizer $\delta$ also has value one since $\delta^2$ is rational and $\nu$ has odd order. This keeps the entire old compact lines and the archimedean vector. At $p$ the unramified characters on the two components of $K_p$ are generally nontrivial on their uniformizers. The ordinary comparison must retain their values.

Here are the local changes in [the ordinary Hamilton square](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). At a primitive $\chi$ of conductor $p^n$, $n\ge2$, the parent term has zero sum on the children of each vertex. Its ordinary period is
$$
     \alpha_\nu^{-n}\sum_{c\in(\mathbf Z/p^n)^\times}
                       \chi(c) f_\nu(v_{n,c}).
$$
The matrix for the primitive split torus test is $\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$. In the spherical Whittaker computation it gives the additive phase on the single shell of valuation $-n$ after the primitive unit character integral. The inverse pair of primitive probability Gauss sums contributes $p^n/\varphi(p^n)^2$, with the value at $-1$ if that phase is included in the character convention. The two raw counts restore $\varphi(p^n)^2$. The unramified twisting thus changes the stabilization and its square to $\alpha_\nu^{-n}$ and $\alpha_\nu^{-2n}$. On the CM interpolation side the two ordinary unit roots satisfy
$$
 \varphi_{225}(\bar{\mathfrak p})\,
 \varphi_{400}(\bar{\mathfrak p})\nu(\bar{\mathfrak p})^2
               =\alpha_\nu^2 .
$$
Consequently the pair of primitive local epsilon factors supplies the same $p^n\alpha_\nu^{-2n}$. The ramified study characters in the two factors have opposite orientations. The action of $b$ sends the study slope to $-2/c$ and supplies the corresponding single group translate when the conjugate period is brought back to the original orientation. This calculation uses the square of the pure eigenperiod.

At seven the original vector and its conjugate intertwiner are exactly those of [the oriented seven-factor computation](../notes/2026-12-09-a-family-of-definite-toric-periods-fixing-the-curve-with-coefficient-225-and-the-oriented-euler-factor-at-seven.md), equations (3)–(7). If $e>0$ is the conductor exponent of $\theta$, $z=\varphi_{225}(\lambda)\chi(\lambda)/7$, and $z'=1/(7z)$, their period quotient is $z^e(1-z')/(1-z)$. The normalized Hermitian local factor contains $(1-z)(1-z')$. Dividing leaves $z^{-e}(1-z)^2$. Thus with $\iota$ denoting inversion, the primitive comparison on nontrivial wild seven branches gives, up to a nonzero algebraic-period scalar and a group translate,
$$
 \Theta_\nu^2 \ \doteq\
  (1-\varphi_{225}(\lambda)[\lambda]/7)^2\,
   \mathscr L_{225}\,\mathscr L_{400,\nu^2}^{\iota}.              \tag{1}
$$
The ordinary Katz series have their respective actual finite characters and unit roots. This follows by the ordinary interpolation on primitive study characters in the cited ordinary square, with the change of the three places just computed. Equivalently one may cross-multiply (1) with the untwisted ordinary identity before matching the period scalar. All finite character formulas come from the same global Waldspurger normalization for each fixed vector. If the product vanishes identically then so does the period, by interpolation. Otherwise a nonzero finite specialization fixes the scalar algebraically, and the equality of bounded measures follows from their primitive character evaluations and Weierstrass preparation. No uniform assertion on these period scalars is needed. For $\nu=1$ the actual seven input is the unit-annulus cutoff. Its comparison with the unramified spherical input has nonzero augmentation by the explicit integral $(1-1/7)/((1-z)(1-z'))$ of the seven-factor computation.

The mass of each period is zero by the original $L(E,1)=0$, and the untwisted rank-zero reference has nonzero Katz augmentation. The ordinary mixed-height and Selmer comparison for this curve gives $J_{\mathrm{sph}}=0$ precisely when the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite; see [the mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). In the infinite case the ordinary square for the spherical baseline forces $\operatorname{ord}_0\mathscr L_{225}\ge4$. Formula (1) gives $J_\nu=0$ for every $\nu$. Conversely $J_1=0$ suffices by the unit-annulus comparison. These claims concern the first derivative of the pure eigenperiod; the fixed comparison at $\nu=1$ connects it to the integral Hamilton weight.

## The unit chart as an integral quotient of the split source

For $c\in(\mathbf Z/p^n)^\times$ denote by $v_{n,c}$ the tree vertex whose image line modulo $p^n$ is $(c,1)$. Take $v_{0,c}$ to be the center. On this chart the ordinary measure has cylinder masses
$$
 \Theta_\nu(c+p^n\mathbf Z_p)=
   \alpha_\nu^{-n} f_\nu(v_{n,c})
       -\alpha_\nu^{-n-1} f_\nu(v_{n-1,c}).                       \tag{2}
$$
The parents and the spherical Hecke equation give compatibility. The compact even vertices all have integral values in the fixed common theta normalization: the sphere of radius $2d$ uses $p^d q^{-1}$ of norm one, the actual finite old alphabet and the integral seven-primary Heisenberg evaluations, precisely as in the finite-section construction. Every neighbor of an odd vertex is even, and its neighbors sum to $(\alpha_\nu+\beta_\nu)f_\nu(v)$. This eigenvalue is a unit, so the value at every odd vertex is integral too. This proves boundedness in (2) simultaneously at all levels of both primes.

There is an exact local source interpretation of every cylinder. Put $U_p=\mathbf Z_p^\times$ and let the $p$-spherical vacuum be $\Phi^0_p=1_{\mathbf Z_p^2}$ in the split row model. On varying this one Schwartz input, write $\mathscr T_\nu$ for the global theta functional with its original other components. For
$$
 L_n(c)=\{(X,Y)\in\mathbf Z_p^2:cX+Y\in p^n\mathbf Z_p\}
$$
one has $1_{L_n(c)}(r)=\Phi^0_p(rh)$ with $h=\left(\begin{smallmatrix}c/p^n&1\\1/p^n&0\end{smallmatrix}\right)$ and row $r=(X,Y)$. The homogeneous split model gives
$$
 v_{\Phi(\cdot h)}=\alpha_{\rm ind}(\det h)^{-1}
      |\det h|^{-1/2} R(h)v_\Phi,\qquad
 \alpha_{\rm ind}(p)=\beta_\nu/\sqrt p .
$$
Indeed this is the change of argument in the split homogeneous integral, with the factor $\alpha_{\rm ind}(\det h)|\det h|^{1/2}$ included. For the displayed $h$ the scalar is $(\beta_\nu/p)^n=\alpha_\nu^{-n}$. Its integral representative $p^n h$ has primitive image line $(c,1)$, so its class gives $v_{n,c}$. This calculation works with the actual spherical vacuum, without normalizing its image at the identity to one. The ratio of the two inducing characters at $p$ is $\beta_\nu/\alpha_\nu$. A common row dilation $\Phi(pr)$ acts on their quotient by $p\alpha_\nu/\beta_\nu=\alpha_\nu^2$, and $\Phi(p^{-1}r)$ acts by $\alpha_\nu^{-2}$. Finally
$$
 1_{U_p^2}(X,Y)1_{\{-Y/X=c\bmod p^n\}}
                 =1_{L_n(c)}(X,Y)-1_{pL_{n-1}(c)}(X,Y).
$$
The last identity tests the rows with both entries divisible by $p$ separately. Applying the preceding two scalar calculations proves (2) directly from the global source. Thus $\mathscr T_\nu$ on functions $1_{U_p^2}F(-Y/X)$ has an integral bounded extension to continuous $F$ on $U_p$, and
$$
 J_\nu=\mathscr T_\nu\bigl(1_{U_p^2}(\log_p Y-\log_p X)\bigr).       \tag{3}
$$
Only the quotient functions are needed for this extension. In particular the two separate logarithms in this expression have no asserted independent bounded source evaluations.

To see the integral distinction, take $\gamma=1+p$, write $\operatorname{ind}(c)=\log_p(c)/\log_p\gamma$, and let $\ell_n(c)$ be $\log_p\gamma$ times the symmetric integer representative of this index modulo $p^{n-1}$. Put $\ell_1=0$. Then $\ell_n(c)\equiv\log_p c\bmod p^n$ and the sum of $\ell_n$ over the $p^j$ descendants of any unit residue at level $n-j\ge1$ is exactly $p^j\ell_{n-j}$. The sum over all unit residues is zero. This uses centered lifts of each principal exponent and the fact that the centered lifts of its descendants are obtained by adding a centered interval of multiples of $p^{n-j-1}$. The three-term difference
$$
 \ell_n(Y/X)-\ell_n(Y)+\ell_n(X)
$$
is $p^{n-1}\log_p\gamma$ times an integer in $\{-1,0,1\}$. The source quotient averages over the common unit dilation. The averages of the two individual centered logarithms are exactly zero, whereas the ratio logarithm is invariant. The average of this integer-valued difference divided by $p^{n-1}\log_p\gamma$ therefore carries the original ratio value divided by the same scalar. The unit average at this finite principal level has denominator $p^{n-1}$. It cannot be discarded before projection.

## Exact cancellation of the inner annuli

Set $N=p^{2m}$. A primitive Hurwitz generator $q$ of norm $N$ gives a matrix $M(q)$ with primitive cyclic image modulo $N$ at the split study place. Range over the nonaxial target lines, namely both coordinates units, and use the unique $c(q)\in(\mathbf Z/N)^\times$ with line generated by $(c(q),1)$. This definition uses the entire image; either individual column may vanish modulo $p$. There are 24 generators per line. Define
$$
 M_n(\nu)=\sum_{c\in(\mathbf Z/p^n)^\times}
                 \ell_n(c) f_\nu(v_{n,c}),\qquad M_0(\nu)=0 .
$$
Integrating the locally constant approximation $\ell_n$ in (2), with the exact centered descendant sum, gives for $n\ge2$
$$
 M_n(\nu)-\beta_\nu M_{n-1}(\nu)
                    \equiv\alpha_\nu^n J_\nu\pmod {p^n}.              \tag{4}
$$
We have $M_1=0$ and $J_\nu\in p\mathcal O$. Applying (4) twice yields
$$
 M_{2m}(\nu)-\beta_\nu^2 M_{2m-2}(\nu)
       \equiv\alpha_\nu^{2m}(1+\beta_\nu/\alpha_\nu)J_\nu
                                          \pmod {p^{2m}}             \tag{5}
$$
for $m\ge2$: the error on the odd layer gains one power from $\beta_\nu$. With $m=1$, (4) gives the same formula since the added term lies in $p^2$.

The left side of (5) has a second, exact description before any $p$-adic limit. Move $g_q=p^m q^{-1}$ across the global theta functional by rational left invariance. All other good finite components are integral spherical, and its norm-one infinite component fixes the Gaussian. The seven-displacement stays in the initial test before moving the target action. In the split study slot the inverse is $M(q)/p^m$, of determinant one. Hence the source for $24 M_{2m}$ at this place is
$$
 \Psi_m(r)=\sum_{q}\ell_{2m}(c(q))\,1_{\mathbf Z_p^2}(rM(q)/p^m).
$$
Equivalently one can obtain the same local representative from the lattice calculation preceding (3). With $(u,v)=p^m(X,Y)$ the displayed indicator requires $(u,v)\in\mathbf Z_p^2$ and $u c(q)+v=0\bmod p^{2m}$. In fact the entries of $p^{2m}M(q)^{-1}$ are integral and the image of $M(q)$ modulo $p^{2m}$ is the indicated direct cyclic line. When $v(u)=v(v)=j<2m$, exactly $p^j$ unit residues $c$ occur and their centered logarithms sum to $p^j\ell_{2m-j}(-Y/X)$. If both coordinates vanish modulo $p^{2m}$ the sum is zero by the full unit average; unequal valuations below $2m$ give no terms. Consequently
$$
 \Psi_m(r)=24\sum_{j=0}^{2m-1}p^j
     1_{\{v_p(X)=v_p(Y)=j-m\}}\ell_{2m-j}(-Y/X).                   \tag{6}
$$
Take $\Psi_0=0$. On the split source quotient $p^2\Psi_{m-1}(p^{-1}r)$ gives $\beta_\nu^2$ times the original lower-shell value, since $p^2\alpha_\nu^{-2}=\beta_\nu^2$. The $j$th shell with $j\ge2$ in (6) is identical as a function to shell $j-2$ in this rescaled lower input. We have the exact identity of finite locally constant Schwartz functions
$$
 \Psi_m(r)-p^2\Psi_{m-1}(p^{-1}r)
   =24\sum_{j=0}^1p^j\,1_{\{v_p(X)=v_p(Y)=j-m\}}\,
                          \ell_{2m-j}(-Y/X).                        \tag{7}
$$
For $m=1$ the second term of the sum is zero. In particular after division by $p$ the first shell at precision $p$ uses exactly the outer annulus of unit ratios. The equality is pointwise before passing to the source quotient; the interpretation of the second summand on the left as a $\beta_\nu^2$ multiple uses the actual source character.

## All seven displacements in one integral line

Retain the CM elliptic curve $C$, theta surface $A$, symmetric rigidified line $\mathcal L$, old letters $s_q$, and positive integer $D=2D_0$ of the finite-section construction. Thus in the marked split coordinates
$$
 M(x+by)=\begin{pmatrix}x&-2\bar y\\y&\bar x\end{pmatrix},\qquad
 M(g_q)=\operatorname{adj}(M(q))/p^m ,
 \qquad e_2=(0,1)^{\rm t}.
$$
The letter $s_q$ is defined by the action of $g_q$ on the *fixed finite* $2,3,5,7$ test, including the compact toric projection at the ramified uniformizer at three. For a lower-shell generator $q'$ its letter is defined using $p^{m-1}(q')^{-1}$. Denote by $d_2$ the degree of the line restricted to the second CM coordinate of $A$. With all signs of the seven character in the ideal-character convention above choose $\pi$ generating $\mathfrak p$. Then
$$
 \nu(\mathfrak p)=\theta(\bar\pi/\pi)
$$
in the marked seven component. Indeed the principal idele of $\pi$ identifies the value on the ideal with the inverse of its finite unit character at seven. The other unit factors, including the archimedean factor, are trivial for $\nu$. Global units and the seven Teichmüller part do not affect this $7$-power character. Set $c_\pi=\pi/\bar\pi$ in the same component. In the test $\Phi^0_7\theta(Y)^{-2}$ multiplication by $\nu(\mathfrak p)^2$ amounts exactly to replacing $\theta(Y)^{-2}$ by $\theta(c_\pi Y)^{-2}$. This makes a *first* power $c_\pi$ in the additive modulation. The cutoff $\Phi^0_7$ is preserved. Reversing both marked components conjugates the two occurrences of $\pi$ in the following maps.

For $z$ on $C$ put
$$
  I_q(z)=D\operatorname{adj}(M(q))e_2 z,\qquad
  K_{q'}(z)=D\pi^2\operatorname{adj}(M(q'))e_2 z.                   \tag{8}
$$
In the upper shell choose $R=[D p^m]z$ on the marked seven-primary subgroup, which maps surjectively onto itself. The transformed lower additive input is $[c_\pi]R$ there. Thus the displayed lower column is exact because
$p\,c_\pi=p\pi/\bar\pi=\pi^2$. The maps in (8) are actual integral CM homomorphisms. Each has degree $D^2d_2p^{2m}$ on pulling back $\mathcal L$: the upper column has Hermitian norm scaling $p^{2m}$, and the lower has scaling $\mathrm N(\pi^2)p^{2m-2}=p^{2m}$. The common factor $2$ in $D$ removes every possible symmetric degree-zero two-torsion ambiguity. There is therefore one common symmetric rigidified line $\mathcal M_m$ for all the maps and their six rotations, with those rigidified identifications extending over the integral good model. Functoriality of the unique symmetric splitting on the odd marked seven-primary subgroup makes all their evaluation frames agree. These are the integral line and evaluation arguments of the finite-section construction; they only require $p$ good and prime to seven and the fixed theta data.

Write $\sum_q^{(m)}$ for the sum over the nonaxial primitive norm-$p^{2m}$ generators. The desired integral section is
$$
 \begin{split}
 \mathcal H_m={}&
 \sum_q^{(m)}\ell_{2m}(c(q))
          \sum_{\epsilon\in\mu_6}(I_q\circ[\epsilon])^*s_q\\
 &-\beta_0^2\sum_{q'}^{(m-1)}\ell_{2m-2}(c(q'))
          \sum_{\epsilon\in\mu_6}(K_{q'}\circ[\epsilon])^*s_{q'} .
 \end{split}                                                        \tag{9}
$$
For $m=1$ the lower sum is omitted. All finite coefficient data for each displayed section belong to one good finite coefficient ring, with the $p$-adic logarithm scalar included. Its content is the minimum normalized valuation of its coefficients in an integral basis of $H^0(\mathcal C,\mathcal M_m)$. Use $+\infty$ for the zero section. The exact truncated content is
$$
 \min(2m,\operatorname{cont}_p\mathcal H_m)
       =\min\left(2m,\inf_{\nu} v_p(J_\nu)\right).                  \tag{10}
$$

We check the content without a division by the degree of a study-prime isogeny. At seven the six-term modulation associated to an additive parameter $a$ is the function $\sum_\epsilon\psi_7(a\epsilon Y)$ on the unit annulus. It is a finite integral Fourier combination of $\theta(Y)^{-2}$ on the principal group with denominators powers of seven. Conversely each $\theta(Y)^{-2}$, extended by zero off units, has a finite additive Fourier expression; averaging its additive terms over $\mu_6$ if necessary costs a factor six, again a study unit. All such characters $\theta$ occur, since the $7$-power ring class quotient for this class-number-one field is the principal split unit quotient at seven; the globally diagonal units are killed on this wild group. The substitutions by $c_\pi$ in the lower branch respect these same coefficients. The global source integral on its compact norm-one representatives cancels the additional source character by the $Y$-weight on each multiplicative branch. Thus the inverse transform is valid on the global theta values, with the same joint period that was used in (2). This is exactly the marked seven modulation in the finite-section construction.

It follows that the minimum valuation over the evaluations in the common frames of (9) on the marked seven-primary points equals the infimum over all $\nu$ of the valuations of
$24(M_{2m}(\nu)-\beta_\nu^2 M_{2m-2}(\nu))$.
For one direction use the finite integral Fourier expressions, and for the reverse use the finite inverse expressions. The additively parametrized points are all the points in the indicated one-dimensional divisible seven-primary direction. Reduction is injective on this prime-to-$p$ torsion. The minimum evaluation valuation equals the content: divide by a smallest-valuation coefficient; base change for the positive-degree line gives a nonzero residual section, which cannot vanish on that infinite set of distinct points. All evaluations have at least the least coefficient valuation by integral rigidification. Formula (5) and the fact that $\alpha_\nu$, $24$ and $1+\beta_\nu/\alpha_\nu$ are units now prove (10).

In particular divisibility $\mathcal H_m\in p^{2m}H^0(\mathcal C,\mathcal M_m)$ for an unbounded set of $m$ is equivalent to infinitude of the usual primary group of $E$, and then it holds for every $m$. If the primary group is finite, $J_1\ne0$ for the actual trivial cutoff, so the contents in (10) stabilize at a finite value as $m$ grows. Each of the first-shell columns from the nonaxial orbit of a split study prime is primitive in *both* local CM factors after the fixed calibration: in the first factor the first row of $M(q)$ is nonzero and in the conjugate factor this is equivalent to the second row being nonzero. This describes the two coordinate ideals. The complete sum on the ordinary special fiber still requires the original old and seven theta data. Formulas (7) and (10) identify the surviving local inputs and the precise size of that sum. Proving nonvanishing for infinitely many study primes remains open.

## 补证：两个整 unary theta 测度与同一固定系数序列

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md)。以下保留全部证明正文。

# Two integral unary theta measures and the first logarithmic moment of the original coefficient-225 section

Use the curve $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large good split prime $p=\mathfrak p\bar{\mathfrak p}$. Retain the two coordinate elliptic curves of the positive Hamilton theta space and the marked embedding in which a generator $\pi$ of $\mathfrak p$ is a nonunit. Write $U_p=\mathbf Z_p^\times$. Write $U$ for the original first unary theta section of coefficient $225$ and $V$ for the original second section of coefficient $400$. They include the unit-annulus cutoffs at seven. The toric tests at $2,3,5$, including the class of $\sqrt{-3}$ at three, are the compact matching projections of [the two old slots in the complete Hamilton shell](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md). Its proof uses the two matching similitudes separately, Hilbert 90, and [Yang, Lemma 2.3 and Corollary 2.4](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). The projected nonsplit one-coordinate spaces are lines. Thus one may take the original **identity-state** to be $U\otimes V$. The compact archimedean Gaussian and all other unramified vacua are likewise products. The first value is $U(0)=0$, while $V^{(6)}(0)=6V(0)\ne0$, with $V^{(6)}=\sum_{\epsilon\in\mu_6}[\epsilon]^*V$. The latter fixed algebraic theta value is a unit outside a finite set. A fixed common algebraic normalization and the rigidified identifications of the symmetric lines are understood throughout. One may use the fixed even change of elliptic lattice in the cited construction to identify each line with $\mathcal O(d[O])$. A change by a fixed study unit in an Igusa coordinate amounts to scaling its measure variable by that unit.

For every wild ring class character $\nu$ at seven use the same family, orientation and ordinary torus measures $\Theta_\nu$ as in [the two outer ordinary annuli](../notes/2026-12-09-the-full-seven-adic-family-and-the-two-surviving-split-ordinary-annuli-on-every-even-hamilton-shell.md). We construct two bounded unary measures by evaluation in the *identity theta sum*. The first is attached to the one fixed $U$ and is written $\mu_{U,p}$. Put
$$
                       A_p^{\rm ord}=\int_{U_p}\log_p(x)\,d\mu_{U,p}(x).
                                                                      \tag{1}
$$
This superscript distinguishes the scalar from the supersingular signed coefficient. With the original common theta normalization the truncated content of the whole seven-section in that construction is
$$
            \min(2m,\operatorname{cont}_p\mathcal H_m)
                      =\min(2m,v_p(A_p^{\rm ord})).                  \tag{2}
$$
In particular $A_p^{\rm ord}\ne0$ if and only if the usual $p$-primary Tate–Shafarevich group of $E/\mathbf Q$ is finite. The proof of (2) includes the reference normalization at all sufficiently large split primes. It does not require a particular seven-character to have unit reference value.

## Identifying the connected modulation and its integral frame

In the split Schrödinger representation with row variables $(X,Y)$, multiplication by the additive character at denominator $p^n$ in either variable acts by translation at the corresponding $p$-primary Jacobi point in the dual column, with its actual Heisenberg lift. This is the covariance $M_c\mapsto M_{gc}$ already used at seven. We determine its CM direction at $p$. For a primitive cube root $\omega\in K$ the Hamilton element $\omega$ has matrix $\mathrm{diag}(\omega,\bar\omega)$. On the second elliptic coordinate it acts by the algebraic endomorphism $[\bar\omega]$, and on the local modulation label it multiplies by $\bar\omega_{\mathfrak p}$. On $C[\bar{\mathfrak p}^n]$ that endomorphism would instead act by $\omega_{\mathfrak p}$. The two differ by a unit at $p>3$. Thus this label lies in $C[\mathfrak p^n]$. The first coordinate has the same conclusion with the two displayed roots interchanged. Primitivity of the local additive character and the fixed lattice, self-dual at $p$, give compatible generators of these cyclic groups. Indeed its modulations at conductor $p^n$ are distinct modulo the integral lattice, and the indicated group has order $p^n$. On the good ordinary CM elliptic curve $[\pi]$ has differential $\pi$, so its degree-$p$ reduction is purely inseparable. Its conjugate is separable. The marked modulation therefore runs through the **connected** finite flat tower. The marking can be rescaled by a $p$-adic unit provided it is used on both the Fourier labels and the Mellin variable.

Here is the integral frame used on this tower. Let $\mathcal M$ be either rigidified symmetric line on $C$, and $H_n=C[\mathfrak p^n]$. Work over the completed strict unramified base of the good coefficient field and choose an Igusa identification $H_n\simeq\mu_{p^n}$ compatible over $n$. The rigidified line $[p^n]^*\mathcal M$ has $H_{2n}$ in its theta kernel, by symmetry and $[p^n]^*\mathcal M\simeq\mathcal M^{p^{2n}}$. The commutator restricts trivially there: it does so on the cyclic generic fiber and equality extends by finite flatness. Let $\iota$ be the involution of the theta group coming from $[-1]$, which fixes the central $\mathbf G_m$. On this commutative preimage the unique symmetric splitting is given over the base by the formula
$$
                         s(x)=g\,\iota(g)^{-1},
           \qquad g\text{ any fppf lift of }x/2.                    \tag{3}
$$
Multiplication by two is invertible on $H_{2n}$. Changing $g$ by a scalar does not change (3), giving descent. Commutativity makes it a homomorphism, and the ratio of two symmetric splittings is a character equal to its own inverse on an odd-order group. The splitting is therefore compatible with tensor product, pullback and rigidified symmetric isomorphisms. These constructions use the theta group and rigidified line operations of [Mumford, *On the equations defining abelian varieties I*, §1](https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf).

Evaluate $[p^n]^*W$ for an integral section $W$ of $\mathcal M$ in this frame on $H_{2n}$. On the kernel $H_n$ of $[p^n]:H_{2n}\to H_n$, the rigidified descent splitting agrees with (3), so the resulting regular function descends to $H_n$. These evaluations agree under the inclusions of the $H_n$. To check this using different pullbacks, pass to a common higher multiple, where the pullbacks of the two splittings agree by their symmetry; fppf descent gives the same frame after restriction. On prime-to-$p$ seven translates one uses the product of (3) with the rigidified odd seven splitting. The mixed commutator is trivial because it has order dividing powers of two distinct primes. This yields integral evaluations at the translated fiber with its original seven-marked frame. No $p$th roots of a nonunit rescaling enter this step.

The coordinate ring of the connected finite group is the integral group algebra of its character group. The regular function just constructed determines coefficients $\mu_{W,p}(a+p^n\mathbf Z_p)$ by expanding in its characters, with the sign fixed so that its value at the modulation point $b$ is
$$
     \sum_{a\bmod p^n}\mu_{W,p}(a+p^n\mathbf Z_p)\,\zeta_{p^n}^{ba}.
$$
These coefficients are integral and compatible under summing over the children, by restriction of the regular functions. Over characteristic zero Fourier inversion identifies them with the identity theta sums for the physical test $1_{a+p^n\mathbf Z_p}(X)$ in that slot. In fact the finite Fourier expansion of that indicator is the sum of the modulations of the spherical vacuum divided by $p^n$, and theta translation is precisely the action used to construct the frames. Thus the division by $p^n$ in numerical Fourier inversion extracts an integral character coefficient. The arguments apply to $U$, $V$ and all the finite seven modulations or their integral Fourier combinations, producing bounded measures on $\mathbf Z_p$. For each result at a fixed character of finite conductor, one may extend the coefficient field unramified at $p$.

## The common source projection and the surviving reference

For the multiplicative seven branch write $V_\nu$ for the unary second old input with $1_{\mathbf Z_7^\times}(Y)\theta(Y)^{-2}$, including the same source phases as the prescribed branch. The first old input remains $U$. For any locally constant $F$ of the unit ratio, the unit torus at the study prime acts trivially on $F(-Y/X)1_{U_p^2}$. On the compact representatives of the global norm-one source integral the other local unit characters cancel in exactly the marked projected inputs. Therefore that integral equals the identity theta functional on this ratio test, with the common normalized volume. The identity-state is a simple tensor. On finite separated tests its theta **sum** factors, either by the two independent lattice sums and the product Gaussian, or by product Heisenberg covariance applied to all pairs of additive modulations of the spherical vacuum. Finite Fourier expansion and the bounded measures just proved give
$$
 \int F(c)\,d\Theta_\nu(c)
       =\int_{U_p^2}F(-y/x)\,d\mu_{U,p}(x)\,d\mu_{V_\nu,p}(y).
                                                                      \tag{4}
$$
The left equality with the true stable ordinary measure on the unit chart is the cylinder-by-cylinder Godement computation in the outer-annuli proof. Equation (4) extends by boundedness to continuous $F$. It does not evaluate the two separate factors by a common-source Haar average: that average can annihilate each centered one-slot logarithm at finite level. The identity sum agrees with the source integral on the invariant **ratio**. Its bounded extension by the two unary identity measures is what permits the separated evaluation in (4).

The mass of $\mu_{U,p}$ on $U_p$ vanishes. Indeed removing the inner ball writes it as the spherical unary value $U(0)$ minus a scalar multiple of that same value. For the second term use the rational norm-one idele represented by $\rho=\pi/\bar\pi$ or its inverse. Its component of valuation $-1$ changes the indicator $1_{\mathbf Z_p}$ into $1_{p\mathbf Z_p}$ times a scalar, by the one-coordinate Weil action $\phi(X)\mapsto\eta(a)|a|^{1/2}\phi(aX)$ with $\eta$ unitary. The remaining $p$-unit acts on the vacuum by its unit scalar. At the other places the rational action preserves the projected old lines and spherical vacua, and the compact archimedean Gaussian changes by its splitting scalar. At seven the unit cutoff is preserved. The resulting scalar multiplying the fixed spherical value has complex absolute value $p^{-1/2}$. This argument is the unary ball-removal calculation of the complete-shell source, now at the split study place. For the first slot the variable is zero in both evaluations and $U(0)=0$. Taking $F=\log_p$ in (4) now gives
$$
                J_\nu=-A_p^{\rm ord}\int_{U_p} d\mu_{V_\nu,p}.       \tag{5}
$$

We compute the minimum content of the last factors rather than assigning unit value to one predetermined character. Invert on all the wild seven characters by the two integral Fourier transforms of the outer-annuli result. On their six-term additive modulations, the second-slot masses in (5) become
$$
             V^{(6)}(R)-c_p V^{(6)}([\rho]^{\pm1}R),                 \tag{6}
$$
in the canonical frames, for every point $R$ on the marked seven-primary direction. Here the sign of the Jacobi displacement is fixed by the chosen Weil realization and is the same for the entire family. To see the common scalar directly, apply the preceding rational transfer to the underlying fixed seven cutoff and its individual additive modulations. The rational old unit scales each seven frequency by the same $\rho^{\pm1}$; the characters at the remaining compact components and the splitting scalar are independent of that frequency. This proves (6), with $|c_p|_\mathbf C=p^{-1/2}$ in the complex normalization. The value $V^{(6)}(0)$ is a fixed $p$-unit. The inner-ball mass at $R=0$ is integral by the connected theta construction; hence $c_p$ is integral at the marked place. 

Clear the denominator of $\rho^{\pm1}$ by substituting $R=[\bar\pi]Z$ or $R=[\pi]Z$ on the seven-primary group, respectively. This is surjective there. After the fixed even calibration the two pullbacks of the reference section are sections of the same rigidified symmetric line of degree $p\deg(V^{(6)})$, where the degree denotes the degree of its line. Indeed their degrees agree, the quotient of the symmetric lines has order dividing two, and the fixed $[2]$ removes this quotient. The identifications of the evaluation frames are compatible by (3) and its seven analogue. These are integral equalities of lines. The residual $V^{(6)}$ is a nonzero section of fixed positive degree, since its value at zero is a unit. If $c_p$ has positive valuation, the first pullback in (6) already gives a nonzero reduction. Otherwise proportionality of the two residual pullbacks would equate their zero divisors. The purely inseparable isogeny multiplies every zero multiplicity by $p$. The separable isogeny preserves each zero multiplicity, and all of these are positive and at most the fixed degree, smaller than $p$. This rules out proportionality. The nonzero reduced section is detected on the infinite set of distinct reduced seven-primary points. Finite integral Fourier inversion then yields
$$
               \inf_\nu v_p\!\left(\int_{U_p}d\mu_{V_\nu,p}\right)=0.
                                                                      \tag{7}
$$
This establishes (2) by (5) and the truncated content in the outer-annuli computation. The inverse implication for finiteness uses the same original ordinary mixed-height comparison as there.

## The same fixed characteristic-zero derivatives at all ordinary places

Use the additive coordinate $z$ of a fixed algebraic CM differential and the reduced theta frame on the complex uniformization. Put $u_k=U^{(k)}(0)$ in that frame. These are derivatives rather than Taylor coefficients divided by factorials. We check the compatibility of this choice with (3). In an algebraic local frame at zero the integral frames on $H_n$ come from compatible invertible regular functions. The inverse limit of the coordinate rings of $\mu_{p^n}$ under restriction is the completed group algebra $\mathcal O[[T]]$. Thus they give an invertible formal frame in an Igusa coordinate. It is functorial under symmetric rigidified operations: this follows first on each finite group by (3), and then in the inverse limit. In particular it intertwines $[2]^*\mathcal M\simeq\mathcal M^4$ and $[\omega]^*\mathcal M\simeq\mathcal M$, where $\omega$ is a primitive cube root, on the fixed even pullback used above. The same identities hold in the reduced analytic frame. For the first, the Appell–Humbert multipliers under $z\mapsto 2z$ are the fourth powers, and the isomorphism preserves the frame at zero. For the second the Hermitian form of $\mathcal O(d[O])$ and its symmetric semicharacter are invariant under the rotation. These constructions use the rigidification to remove the constant scalar. If one works before the even pullback, pulling back by the fixed even integer first gives this argument and rescales the study coordinate by a unit.

Over characteristic zero, two frames with these properties and the same value at zero have ratio $r(z)$ satisfying $r(2z)=r(z)^4$ and $r(\omega z)=r(z)$. In the logarithm of this ratio the first equation allows only a quadratic and the second eliminates its coefficient. Thus the two frames give the same formal Taylor expansion. The comparison may be made coefficientwise over the field of the original algebraic data: compute the frame in an algebraic local trivialization recursively using $[2]$ at every degree other than two and $[\omega]$ at degree two. The two algebraic rigidified isomorphisms are fixed over that field; uniqueness proves agreement independently in the complex and $p$-adic embeddings. If the Igusa isomorphism gives $z=\Omega_p\log(1+T)$, its differential $\Omega_p$ is a unit. It follows that
$$
               \int_{\mathbf Z_p}x^k\,d\mu_{U,p}
                            =\Omega_p^k u_k\qquad(k\ge0).             \tag{8}
$$

One also has a unit Euler correction for every positive $k$ at all sufficiently large split study primes. Use $a=\bar\pi/\pi$, of valuation $-1$ at $\mathfrak p$. In the physical one-coordinate test for $1_{p\mathbf Z_p}(X)\psi_p(bX)$, the simultaneous change $X\mapsto aX$ replaces the vacuum by its rational torus translate and the modulation frequency inside that translate by $b/a$. At the remaining places the fixed first old eigenlines, the seven cutoff and the Gaussian give a scalar $c_{U,p}$ independent of $b$. This proves on every finite Fourier group, and then on bounded measures, that the inner-ball measure equals $c_{U,p}$ times the pushforward of the full one by $x\mapsto(\pi/\bar\pi)x$. The occurrence of the factor of valuation $+1$ also agrees with its support on $p\mathbf Z_p$. Thus
$$
 \int_{U_p}x^k\,d\mu_{U,p}
      =\Omega_p^k\bigl(1-c_{U,p}(\pi/\bar\pi)^k\bigr)u_k .
                                                                      \tag{9}
$$
The scalar is integral at all sufficiently large study primes even though $u_0=0$. Choose any fixed $k>0$ with $u_k\ne0$, which exists since $U$ is a nonzero section. The identity (8) makes its moment a unit after omission of the finitely many primes dividing this fixed algebraic number or its denominator. The moment on $p\mathbf Z_p$ is divisible by $p^k$, and $v_p((\pi/\bar\pi)^k)=k$. Therefore $v_p(c_{U,p})\ge0$. This proves the asserted unit status of the parenthesis in (9) for every $k>0$ at the remaining primes.

The fixed coefficients have a global Hurwitz lattice. For detail one may use the equianharmonic sigma function and a fixed nonzero odd torsion point $T$ with $2T\ne0$. Its translated reduced section is
$$
 S_T(z)=\exp(-\bar Tz/A_\Lambda)\,\sigma(z+T)/\sigma(T),
 \qquad A_\Lambda=\operatorname{area}(\Lambda)/\pi .
$$
With compatible lifts, $S_T^{2d}/S_{2T}^d$ gives a meromorphic section in the frame for $\mathcal O(d[O])$, regular and equal to one at $O$: its two flat multipliers cancel by the sigma transformation law. It is the algebraic section with this torsion divisor and this rigidified value. The quotient of $U$ by it is an algebraic rational function regular at $O$. In successive derivatives at $O$ the translated sigma factors and their inverses obey the polynomial differential rules
$$
 Dx=2y,\quad Dy=3x^2,\quad DZ=-x,\quad
 DS_T=ZS_T,\quad D(S_T^{-1})=-ZS_T^{-1},
$$
with $(x,y,Z)$ the respective translates. Their initial coordinates and $Z(T)=\zeta(T)-\bar T/A_\Lambda$ are algebraic in a fixed number field. For example if $T$ has odd order $l$, the simple-zero expansion of the multiplication function at $T$ gives $Z(T)=-\psi_l''(T)/(2l^2\psi_l'(T))$ in this additive coordinate. After a fixed scaling $D\mapsto B D$, the initial coordinates of weights $2,3,1$ and their differential rules are integral. For the rational-function factor use a fixed integral model near $O$ with any denominators cleared. More explicitly, write the smooth local parameter and the regular rational functions in an affine presentation with a unit denominator at $O$ after inverting a fixed integer. Scaling the parameter by a further fixed integer gives bounded integral coefficients for those local expansions, and the correspondingly scaled invariant derivative has integral power-series coefficient. Equivalently use the rational function, its denominator inverse and the invariant vector field in that fixed affine presentation, enlarging the weighted variable denominators by a fixed factor per differentiation. This proves that for one fixed positive integer $B$, enlarged to include the normalization of the section, all $B^{k+1}u_k$ are algebraic integers. The normalization is shared by (8) and the absolute values at the archimedean embeddings.

For each embedding the reduced entire theta section has a bound $C\exp(C|z|^2)$ from its fixed Hermitian multipliers and a compact fundamental parallelogram. The conjugate data have the same bound with a changed constant. Taking a Cauchy circle of radius proportional to $\sqrt{k}$ gives
$$
             \log^+|u_k| \ \le\ \tfrac12 k\log k+O(k+1).            \tag{10}
$$
This uses the entire theta section itself. The rational logarithmic derivative has a different growth estimate.

In this same global coefficient sequence the following divisibility now has both directions. At any of the indicated ordinary places, infinitude of the usual primary group implies
$$
 v_p(u_k)\ \ge\ 2\bigl(1+v_p(k)\bigr)
                    \quad\text{for every positive } k=0\bmod(p-1).  \tag{11}
$$
In fact the zeroth and logarithmic moments on $U_p$ both vanish by (1), (2) and the first-slot mass computation. Expanding $x^k=\exp(k\log_p x)$ on $U_p$ puts the remaining terms of the integrand in $p^{2(1+v_p(k))}$. Formula (9) transfers this to $u_k$ without any $p$-dependent denominator. Conversely it suffices that (11) hold along an unbounded subsequence $k=(p-1)p^a$. Indeed the integrals of $(x^k-1)/k$ then tend to zero by (9), while uniform convergence on units makes their limit $A_p^{\rm ord}$. Without the extra logarithmic vanishing the same expansion of $x^k-1$ gives the unconditional single factor $1+v_p(k)$ for the valuation.

For perspective the additional ordinary divisibilities of the individual coefficients $u_{6},\ldots,u_{6m}$ demand in total $(3+o(1))m\log m$ in log norm at the marked split places, before any multiplicities from a chosen determinant. The first powers contribute $\sum_{p\le6m,\ p=1\bmod3}\lfloor6m/(p-1)\rfloor\log p$, since $p-1$ is divisible by six there. The fixed-progression prime number theorem and partial summation give the indicated leading term, with a floor error $O(m)$. The additional powers in $v_p(6k)$ contribute $O(m)$ by summing $6m\log p/((p-1)(p-1))$. This count refers to the total exponents prescribed and does not require nonvanishing of each $u_{6k}$. The determinant of the fixed moments $(u_{6i+6j})_{0\le i,j<m}$ has archimedean log size at most $3m^2\log m+O(m^2)$ by (10). Divisibility of a single Mellin derivative on the trivial tame branch supplies no new matrix rank by itself. The arithmetic question is whether (11) fails for infinitely many of these split primes, or another arithmetic input supplies the missing infinitude.


## 补证：固定 unary 截面的全曲率递推与惰性角的全部倍数

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md)。以下保留全部证明正文。

# The curvature recurrences of the original unary theta section and all multiples of its supersingular angle

Let $U$ be the first elliptic theta section of the identity state for $E:y^2=x^3+225$, with all the old character projectors at $2,3,5$ and the original unit-annulus projector at seven. Use the fixed even pullback, the reduced theta frame and the algebraic differential of [the two integral unary theta measures](../notes/2026-12-09-two-integral-unary-theta-measures-and-the-first-logarithmic-moment-of-the-original-coefficient-225-section.md). On its coordinate curve $C$, write $\mathcal M=\mathcal O(d[O])$ after that pullback, with $d>0$. Choose the equianharmonic model $y^2=x^3+c$ in which the differential is $\nu=dx/(2y)$, over a fixed number field if necessary. Write $z$ for its additive parameter, $D=d/dz$, and
$$
                       u_n=(D^nU)(0),\qquad u_0=0 .
$$
All local assertions omit a fixed finite set, including ramification of the coefficient field and the divisors of $6cd$ and of the denominators of the fixed data. Normalize $v_p(p)=1$ and denote the local ring of integers by $\mathcal O$. The fixed Hurwitz derivatives $u_n$ are integral at all these places. We use precisely the first-slot divided coefficient $u_{p+1}/(p+1)!$ occurring with the nonzero reference section in [the reduced first Hamilton shell, equations (12) and (13)](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md). The seven cutoff remains in $U$.

At split primes let $a$ be the Hasse invariant in the specified differential, defined by $D^p=aD$ on the reduced function field. At inert primes put
$$
             r=p+1,\qquad q=p^2,\qquad
 \kappa=\binom{(p-1)/2}{(p-2)/3}\,c^{(p+1)/6}\pmod p .
$$
This last scalar is a unit. The same sequence satisfies both recurrences for all $n\ge0$:
$$
 \begin{aligned}
 u_{n+p}&= a u_{n+1}\pmod p &&(p\text{ split}),\\
 u_{n+r}&= d\kappa(n+1)u_n\pmod p &&(p\text{ inert}). 
 \end{aligned}                                                       \tag{1}
$$

## The invariant derivative and the two theta curvatures

On $C$ the $p$th iterate of an invariant derivation is again an invariant derivation. Evaluation of Cartier on $\nu$ gives $a=[x^{p-1}](x^3+c)^{(p-1)/2}$, which is zero exactly in the inert case here. Use the convention that $a$ is the scalar before taking the inverse Frobenius on coefficients. In either case $D(D^{p-1}x-ax)=0$. A rational function in the kernel of $D$ is a $p$th power over the perfect residue field. The parenthesis has only its pole at the origin, of order at most $p+1<2p$. A $p$th root would have at most a simple pole there, so it is constant. At split $p$ the character under multiplication of $z$ by a primitive cube root $\omega$ is $\omega^{-(p+1)}=\omega^{-2}$, forcing that constant to vanish. At inert $p$ one obtains $D^{p-1}x=-\kappa$. Indeed
$$
                x\nu=x(x^3+c)^{(p-1)/2}\,dx/(2y)^p .
$$
Its Cartier coefficient in $\nu$ before taking the inverse Frobenius is precisely the displayed $\kappa$. In this case $\nu$ has zero Cartier operator, so it is $dw$ for a separating rational function over the residue field. Expanding $x$ in the $p$-basis $1,w,\ldots,w^{p-1}$ shows that its coefficient at $w^{p-1}$ is $-D^{p-1}x$. This gives the sign. The same $p$-basis characterization is the usual dual Cartier formula $\langle C\theta,D\rangle^p=\theta(D^p)-D^{p-1}(\theta(D))$, used for $a$ with $\theta=\nu$. See [Quillen's notes on the Cartier operator](https://www.claymath.org/library/Quillen/Working_papers/quillen%201969/1969-23.pdf).

To work in the actual reduced frame take a fixed good odd torsion point $T$ with $T,2T\ne O$, and the local nonvanishing section
$$
 S_T(z)=e^{-\bar Tz/A_\Lambda}\sigma(z+T)/\sigma(T),\qquad
 W=S_T^{2d}/S_{2T}^{d},\qquad W(0)=1 ,
$$
where $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. The rational function $U/W$ is regular at $O$. These constructions and the algebraic initial values of $Z_T=D\log S_T$ are given in the unary comparison. Each successive derivative at zero can be computed in the integral differential algebra generated by the translated rational functions, the two $S$ and their inverses, and $Z_T,Z_{2T}$ with $DZ_T=-x(z+T)$. In particular the reduction of a differentiated identity means reduction of these integral expressions. This construction also works after adjoining any of the fixed rotated torsion translates. For any invertible section generator $S$ with $DS=ZS$, the differential-polynomial identity in characteristic $p$ is $D^p S/S=Z^p+D^{p-1}Z$. For example the Bell polynomial for $D^p S/S$ has all its other coefficients divisible by $p$.

Set $L=D^p-aD$. It is a derivation and vanishes on all rational functions of the curve. Put
$$
 \Xi_T=Z_T^p-D^{p-2}x(z+T)-a Z_T,\qquad
 \Xi=2\Xi_T-\Xi_{2T}.
$$
The product identity gives $LW=d\Xi W$ and $LU=d\Xi U$. The $D$-derivative of $\Xi_T$ is zero at a split prime and is $\kappa$ at an inert prime. The value $\Xi(0)$ is zero in both cases. Indeed $W(\omega z)/W(z)$ is an elliptic rational function regular and nonzero at zero. Its reduction and successive invariant derivatives are defined away from a fixed finite set, since the identical reduced multipliers cancel and the divisor and rigidification are algebraic. Thus $L$ applied to the ratio is zero. On pullback $D$ acquires $\omega$, and $L$ acquires $\omega^p$ (use $a=0$ at inert primes and $\omega^p=\omega$ at split primes). Evaluation at zero gives $d(\omega^p-1)\Xi(0)=0$. Now apply $D^n$ to $LU=d\Xi U$ at a split prime. At an inert prime apply $D^{n+1}$ and use $D\Xi=\kappa$, $D^2\Xi=0$. This proves (1).

## A unit and a radius in characteristic zero

At an inert prime define the algebraic number
$$
 b=p[z^r]\,d\cdot\log(\sigma(z)/z)
    =-\frac{d}{p+1}[z^{p-1}]x(z).                                    \tag{2}
$$
It follows from $D^2\log(\sigma(z)/z)=-x(z)+z^{-2}$. We prove $b=-d\kappa\bmod p$ and give simultaneous integral estimates in every positive degree.

Use $w=x^{-1/2}=z+O(z^2)$, $y=-w^{-3}\sqrt{1+cw^6}$. Then
$$
 z(w)=\sum_{i\ge0}\binom{-1/2}{i}\frac{c^i w^{6i+1}}{6i+1},
 \qquad t=-x/y=\frac{w}{\sqrt{1+cw^6}} .
$$
The coefficient of $w^{n-1}$ in $z(w)/w$, for $n=6i+1$, has valuation at least $-\lfloor(n-1)/(q-1)\rfloor$. To see this, if $p\mid n$ then $i\bmod p=(5p-1)/6>p/2$. Doubling $i$ has a base-$p$ carry, so $p$ divides $\binom{2i}{i}$ and also $\binom{-1/2}{i}$ in the local ring. If $v_p(n)=j\ge2$, the inequality $(p^j-1)/(p^2-1)\ge j-1$ gives the assertion; the cases $j=0,1$ are integral. Scaling $z,w$ by an element of valuation $1/(q-1)$ and formally inverting a series with unit tangent proves that all the coefficients of degree $n$ in $w(z)/z$, $z/t(z)$ and $z^2 x(z)$ have valuation at least $-\lfloor n/(q-1)\rfloor$. An unramified coefficient ring for the original series permits the floor after this temporary ramified scaling.

In particular the change between $z$ and $w$ is integral through the terms needed for $[w^0]z^{-p-1}$. In $D^{p-1}x$ the polar term in $z$ is $p!z^{-p-1}$ and does not contribute to the reduced Laurent constant in $w$. All terms of $x$ of degree between zero and $p-2$ have zero $(p-1)$st derivative. Thus $(p-1)![z^{p-1}]x=-\kappa\bmod p$. Wilson's theorem gives (2) with $b=-d\kappa\bmod p$.

Write $\mathfrak L(z)=d\cdot\log(\sigma(z)/z)$. Its nonconstant terms occur only in degrees divisible by six, by the equianharmonic rotation law and the normalization $\sigma'(0)=1$. The second-derivative equation and the preceding radius give
$$
 v_p([z^n]\mathfrak L)\ \ge\
       -\lfloor n/(q-1)\rfloor-v_p(n(n-1))\qquad(n\ge 2).
$$
For $n<q-1$ the first possible nonintegral degree is $r$. The next possible one is at least $6p$, by testing the multiples of six for $p\mid n(n-1)$. In that interval the possible denominators divide $p$. For $n\ge q-1$ one has $v_p(n(n-1))\le\log_p n\le 2n/(q-1)$. Scale $z$ by an element of valuation $1/(5(p-1))$. Every nonconstant coefficient of $\mathfrak L-bz^r/p$ in the scaled variable has valuation greater than $1/(p-1)$ for $p\ge17$. Up to the next possible denominator this follows from the minimum positive degree six. For $6p\le n<q-1$ use $6p/(5(p-1))-1>1/(p-1)$, and for $n\ge q-1$ use $n/(5(p-1))-3n/(q-1)\ge(p-14)/5>1/(p-1)$.

The formal exponential of this corrected series is integral on that scaled power-series ring, by the bound for the denominators of $j!$. In the same reduced frame the quotient $U/\sigma^d$ is an elliptic rational function with pole at most $d[O]$ and algebraic Laurent coefficients, by algebraic rigidification and the normalization of $\sigma$. Consequently $h(t)=t^d U/\sigma^d$ is a fixed element of $\mathcal O[[t]]$ outside a fixed finite set. Equivalently compare $\sigma^d$ to $W$ above: the ratio is the algebraic section quotient with prescribed divisor and leading coefficient one at $O$. Since
$$
          U(z)=e^{\mathfrak L(z)}(z/t(z))^d h(t(z)),
$$
the ordinary Taylor coefficients $w_n$ defined by
$$
          e^{-bz^r/p}U(z)=\sum_{n\ge0}w_n z^n
$$
satisfy
$$
                  v_p(w_n)\ge-\lfloor n/(5(p-1))\rfloor.               \tag{3}
$$
In particular $w_0=0$ and $w_r=u_r/r!$.

## One integral interpolation at the original angle

For the falling factorial $(Y)_j=Y(Y-1)\cdots(Y-j+1)$ with $(Y)_0=1$, put
$$
        N_p(X)=\sum_{l\ge1}(X-1)_{l-1}(p/b)^{l-1}w_{lr}.             \tag{4}
$$
This is an element of the restricted power-series ring $\mathcal O\langle X\rangle$. Indeed the Gauss valuation of the $l$th summand is at least $l-1-\lfloor l(p+1)/(5(p-1))\rfloor$, which tends to infinity. It is at least one for $l\ge2$ and at least two for $l\ge3$. Therefore
$$
 N_p(X)\equiv\frac{u_r}{r!}+(X-1)(p/b)w_{2r}\pmod {p^2}.             \tag{5}
$$
This congruence is coefficientwise, including at nonpositive $p$-adic integers. For every integer $a\ge1$ the following identity is exact:
$$
            N_p(a)=\frac{p^{a-1}(a-1)!}{b^{a-1}(ar)!}\ u_{ar}.       \tag{6}
$$
In fact multiplying $\sum w_nz^n$ by $\exp(bz^r/p)$ gives $u_{ar}/(ar)!=\sum_{l=1}^a w_{lr}(b/p)^{a-l}/(a-l)!$ because $w_0=0$. This proves (6), including multiples $a$ divisible by $p$ and all their factorials. At the first $p-1$ integers it also gives the simpler unscaled relation
$$
        u_{ar}/p\equiv a\,a!\,(d\kappa)^{a-1}\,(u_r/p)\pmod p
               \qquad(1\le a<p),                                    \tag{7}
$$
since $(ar)!/p^a\equiv(-1)^a(a!)^2$ and $r!/p\equiv-1$.

At all the sufficiently large inert primes covered by the Hamilton first-shell comparison, an infinite usual $p$-primary group forces $w_r\equiv0\bmod p$. Hence it forces the simultaneous bound
$$
       v_p(u_{a(p+1)})\ \ge\
            v_p((a(p+1))!)-a+2-v_p((a-1)!)
                    \qquad(a\ge1).                                  \tag{8}
$$
If $w_r$ is a unit, equality holds with $-a+1$ in place of $-a+2$ for every $a$, and the usual primary group is finite. Both assertions follow by reducing (4) modulo $p$ and using (6). In particular a unit in the normalization (6) at even one multiple reads the original divided Hamilton coefficient. Its normalized values as $a=p^h$ tend to $N_p(0)$ by restricted convergence. Formula (5) gives the next digit of that limit, with both terms and their signs.

At an ordinary prime the logarithmic integral on the original first slot has its own all-multiples implication $v_p(u_{a(p-1)})\ge2(1+v_p(a))$ when the usual primary group is infinite, as proved using the full unit measure in the linked unary theorem. At an inert prime formula (8) uses the actual angle $p+1$ in that same fixed characteristic-zero sequence. The neighboring residue classes in (1) instead propagate their own low-weight initial values. Determining whether the divided coefficient at angle $p+1$ is a unit for infinitely many inert primes, or the ordinary moment bound fails for infinitely many split primes, remains open.


## 补证：惰性原判据的整差分方程

完整补证原稿见 [来源笔记](../notes/2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md)。以下保留全部证明正文。

# An integral difference equation and the finite norm-one orbit sums for the supersingular unary theta section

Let $E:y^2=x^3+225$. Use the marked inert prime $p$, the elliptic coordinate curve $C$, the two symmetric lines and the reduced first-slot section $U$ of [the complete first Hamilton shell](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md). All assertions are at the sufficiently large inert primes specified there. In particular the fixed old character projectors and the two unit cutoffs at seven remain in the identity state $U\otimes V$. We work over a finite unramified coefficient integer ring $\mathcal O$ containing the original good data and $\mathcal O_{K,p}$, where $K=\mathbf Q(\delta)$ and $\delta^2=-3$. In the true sixfold second-slot sum $V^{(6)}(0)$ is a fixed unit and $U(0)=0$. All logarithms use the marked $p$-adic branch.

Write $t$ for the Néron parameter of $C$, $e$ for an integral algebraic frame of the first line at zero with rigidified value one, and $\mathcal M$ for its integral formal sections $\mathcal O[[t]]e$. The reduced analytic frame over the additive parameter $z$ represents $e$ by a formal series $e_{\rm hol}(z)$ of constant term one. The symbols $S_{\rm hol}(z)$ and $(S/e)(R)$ below denote, respectively, the reduced additive series of $S$ and its scalar in the integral frame at a formal point $R$. We write $S(R)$ in an evaluation formula when the latter frame is understood.

Let $\mathscr T=\mu_{p+1}$ and choose a topological generator $g$ of the principal norm-one units of $\mathcal O_{K,p}$. Put
$$
      c=-\frac{\log_p g}{p\delta}\in\mathbf Z_p^\times,\qquad
      \lambda=2\delta c=-\frac{2\log_p g}{p},\qquad r=p+1 .
$$
For $a\bar a=1$ there is an integral action $\rho(a)$ on $\mathcal M$ in which the reduced representative of $\rho(a)S$ is $S_{\rm hol}(az)$. Write $T=\rho(g)$ and $U_{\mathscr T}=\sum_{\epsilon\in\mathscr T}\rho(\epsilon)U$. We prove the following criterion. The usual $p$-primary group of $E/\mathbf Q$ is infinite if and only if there exists $F\in\mathcal M$ with $F(0)=0$ satisfying
$$
  (T-1)F=\lambda U_{\mathscr T},\qquad
       \sum_{j=0}^{p^{2h-1}-1}(T^j F)(R)=0
                   \quad (h\ge1,\ R\in C[p^h]).                       \tag{1}
$$
All points are evaluated in the chosen algebraic closure. There is at most one candidate with this initial value, even as a formal section over the fraction field. Its series is
$$
             F_{\rm hol}(z)=\lambda r\sum_{a\ge1}
                       \frac{u_{ar}z^{ar}}{(ar)!(g^{ar}-1)},\qquad
                       u_k=U_{\rm hol}^{(k)}(0).                       \tag{2}
$$
The orbit condition in (1) uses the action on the line as well as that on points.

## The integral norm-one action

For a ratio $a=c_0/\bar c_0$ with $c_0\in\mathcal O_K$ prime to $p$, the two pullbacks of the fixed symmetric line by $c_0,\bar c_0$ are canonically identified after rigidification. Indeed both identify with the same tensor power of the line, with exponent $\mathrm N(c_0)$, after the fixed even calibration. Division by $[\bar c_0]$ is an integral formal automorphism. Accordingly the action $\rho(a)$ on scalar series at $R$ is pullback by $[a]$ times the unit
$$
       \frac{[c_0]^*e}{[\bar c_0]^*e}([\bar c_0]^{-1}R).
$$
In the reduced additive frame this is exactly $S_{\rm hol}(az)$, by the equality of the two multipliers and the rigidified value at the origin. Such ratios are dense in the local norm-one group by Hilbert 90 and approximation at $p$. In characteristic zero every Taylor coefficient of $S_{\rm hol}(az)/e_{\rm hol}(z)$ in the parameter $t$ is continuous in $a$. Its values on the dense set are integral. This proves the required integral action on all of $\mathcal M$, including its group law. In the $e$ frame it has the form $K_a(R) (S/e)([a]R)$ for an integral unit $K_a$ independent of $S$.

For $R$ of order dividing $p^h$, the action on the line at $R$ factors through norm-one units modulo $p^{2h}$. To verify the scalar on a stabilizer, take a $p^h$-division point $P$ of $R$ in $C[p^{2h}]$. Formula (11) of the complete first-shell proof is the functoriality of the symmetric theta lift: in this frame $K_a(R)$ is the quotient of the rigidified first-slot evaluations of the lifts at $[a]P$ and $P$. Its proof applies to $[p^h]^*\mathcal L_1$ with arbitrary $h$ by the same rigidified pullbacks. It is also valid for any norm-one $a$ by approximation with $c_0/\bar c_0$ modulo $p^{2h}$ and continuity of evaluation. In particular $K_a(R)=1$ whenever $a\equiv1\bmod p^{2h}$. This proves the factorization with the full theta multiplier.

## Extracting the integrality on each shell

Take $n=p^m$, $L=p^{m-1}$, and a norm-exact $t_*$ as in the first-shell proof with $2t_*\bar t_*=-1$ and $\log_p(t_*/\bar t_*)=0$. Parametrize the coarse slopes modulo $n$ by
$$
                t_0=t_*\epsilon^{-1}g^{-j},\qquad
                \epsilon\in\mathscr T,\quad 0\le j<L .
$$
Write $B\in C[n]$ for the second-slot character and $R=B/t_*$ for the first-slot variable. Refining a slope by $t=t_0\exp(n\delta k)$ changes its theta vector at $B$ by $\xi_m(B)^k$, where $\xi_m(B)$ is the marked quadratic Weil character of equation (3) in the complete first-shell proof. It is an integral regular function on $C[n]$: it is a study-unit power of the Weil pairing $e_n(B,[\delta]B)$ in the given polarization, since both expressions have the same nonzero constant times the CM norm in a Tate basis. The character equals one precisely at those points of order $p^h$ with $2h\le m$, including the origin. If $m=2h$ the exponent $p^{2(m-h)}$ is divisible by $p^m$, so equality belongs to this case.

Here are the scalar functions whose integrality is tested by the finite flat trace. Remove the common scalar $24(-1)^m$ of the $24$ original generators and the even spherical coefficient. The canonical angular reps in the full depth $2m$ shell may replace the original ones modulo $p^{2m}$ in the original integral section. For the character $B$ extract its coefficient using the translated isogeny trace, divide by $n$ as in that proof, and divide out the common first-slot theta lift above $R$. Its remaining second-slot factor is exactly $V^{(6)}$, and one may read its scalar using its unit value at zero. The resulting function $F_m(R)$ on geometric points has the following two formulas:
$$
\begin{aligned}
 F_m(R)&=\frac{2\delta}{\xi_m(B)-1}\sum_{j=0}^{L-1}(T^jU_{\mathscr T})(R)
                                            &&(\xi_m(B)\ne1),\\
 F_m(R)&=\frac1n\sum_{j=0}^{L-1}
       (-2j\log_p g+\delta n(n-1))(T^jU_{\mathscr T})(R)
                                            &&(\xi_m(B)=1).
\end{aligned}                                                        \tag{3}
$$
Indeed the angular labels are $\log_p(t_0/\bar t_0)+2n\delta k$ and the refined vectors carry $\xi_m(B)^k$. Summing the $n$ refinements and the $(p+1)L$ coarse slopes gives (3) by the two geometric sums of that calculation. In applying the first-slot evaluation to a translate with first displacement $\epsilon g^jR$, its factor relative to the common lift is exactly $K_{\epsilon g^j}(R)$. This follows by the functoriality above on $C[n^2]$, and accounts for the $\rho$ rather than just the pointwise pullback in (3).

For completeness the same refinement law gives
$$
       (T^L S)(R)=\xi_m(B)^c S(R)\qquad(S\in\mathcal M,\ R=B/t_*).
                                                                        \tag{4}
$$
Multiplication of the first displacement by $g^L$ fixes its point modulo $n$. On the graph it corresponds to replacing the slope by $t\exp(n\delta c)$, since $g^{-L}=\exp(n\delta c)$. The second displacement is fixed. The half-Weil ratio of the two graphs is the phase $\xi_m(B)^c$ of the refinement law. After division by the common lift the remaining scalar is precisely $K_{g^L}(R)$, and the scalar acts on every section in that fiber. Using integral residues of $c$ modulo $p^m$ gives the same identity.

The marked integral content condition on the original logarithmic section at this $m$ is equivalent to extendibility of $F_m$ to a single regular integral function on the finite flat scheme $C[n]$. Indeed the trace of $[n]$ takes functions into $n$ times the target ring. Applied to a character coefficient it gives $n^2$ times that coefficient. The normalized trace and the symmetric theta lifts therefore give the required integral function if the original section is divisible by $n^2$. Conversely an integral function of these coefficients yields the integral family of translated sections on the graph; summing is the scheme trace and supplies the remaining factor $n$. These are exactly the two implications in the section on integral theta lifts of the first-shell proof. Scalar extraction is reversible here because the full second-slot vector is $V^{(6)}$ times the displayed function and has unit content. The reparametrization $B=t_*R$ is an integral formal automorphism at this inert prime.

## The bounded solution and its orbit means

Suppose all the logarithmic sections have the $p^{2m}$ content. Each $F_m$ in (3) extends integrally and has value zero at $O$. Since $C[p^m]$ is connected in the special fiber, it is cut out in the formal neighborhood by the distinguished equation for $[p^m](t)$. Its ring is a quotient of $\mathcal O[[t]]$. The formulas descend to the stated finite unramified ring: $g,t_*$ are CM-local units, the quadratic Weil character uses its marked CM form, the sums run over the whole specified fibers and all the graph splittings are rigidified. Equivalently one can check the extendibility after a finite flat splitting extension and descend the integral function by uniqueness from its generic values. Lift each $F_m$ to $\mathcal M$ in the $e$ frame. By compactness of the finite-extension integer ring and diagonal extraction, along an unbounded subsequence the coefficients tend to those of a single $F\in\mathcal M$. At any fixed torsion point of $p$-power order these values converge, since its parameter has absolute value strictly less than one and every tail is bounded uniformly. The same is true after any fixed power of $T$. We have $F(0)=0$.

Fix $R\in C[p^h]$ and take $m\ge2h$. On its entire finite $T$-orbit, including the line fibers, $T^L$ acts identically. In the second line of (3) the contribution with constant weight is killed by $T-1$. The identity
$$
       (T-1)\sum_{j=0}^{L-1}jT^j=L-\sum_{j=0}^{L-1}T^j
$$
holds on this orbit. Applying a second $T-1$ and recalling $L/n=1/p$ gives
$$
             ((T-1)^2 F_m)(R)=\lambda ((T-1)U_{\mathscr T})(R).
$$
Take the chosen limit, using evaluations on the finitely many neighboring orbit points and the integral multipliers $K_g$. The resulting equality holds at every $p$-power torsion point. A bounded nonzero scalar series in $\mathcal O[[t]]$ has only finitely many zeros in the open disk by Weierstrass preparation after removing its content. Thus the equality holds in $\mathcal M$. In the reduced additive coordinate every $T$-invariant formal section has constant series: $g$ has infinite order. The invariant section $(T-1)F-\lambda U_{\mathscr T}$ vanishes at zero, proving the first equation of (1) and (2).

Use that equation again at the same $R$. Now the second line of (3) gives the exact formula
$$
              F_m(R)=F(R)-L^{-1}\sum_{j=0}^{L-1}(T^jF)(R)
                         \qquad (m\ge2h).                             \tag{5}
$$
The constant-weight term is zero by telescoping. On this orbit the mean in (5) equals the mean for $m=2h$, by periodicity including the multiplier. As $F_m(R)$ tends to $F(R)$, that single mean must be exactly zero. This proves the second condition of (1). The limiting construction involved only bounded integral series when deducing an identity from values on torsion.

Conversely suppose (1) holds. At $\xi_m(B)=1$ use (5) and the orbit condition to obtain $F_m(R)=F(R)$. At $\xi_m(B)\ne1$ substitute the first equation of (1) into (3) and telescope, using (4). On the complete finite scheme the matching interpolant is
$$
           F_m(R)=
             \frac{\xi_m(t_*R)^c-1}{c(\xi_m(t_*R)-1)}\,F(R).           \tag{6}
$$
Indeed $((1+Y)^c-1)/(cY)$ belongs to $\mathbf Z_p[[Y]]$ with constant term one. Substitution of $Y=\xi_m-1$ converges on the complete finite ring because its reduction is nilpotent. The resulting power agrees with the indicated power on all characteristic-zero points and the factor equals one at the origin of the cyclotomic coordinate. This proves integral extendibility simultaneously for all the character coefficients. By finite flat trace (6) supplies the full content $p^{2m}$ at every $m$, including the error of replacing the original angular labels. The geometric input in the forward implication is the whole-section congruence of [the balanced finite elliptic section, equation (9)](../notes/2026-12-09-a-finite-elliptic-section-forced-by-all-balanced-conductor-seven-tests-on-one-hamilton-shell.md).

To pass back from this content condition to the usual group it suffices to evaluate at the trivial seven branch. At zero the six rotations give six identical terms. The even-shell determinant calculation [in the balanced comparison, equation (8)](../notes/2026-12-09-a-family-of-definite-toric-periods-fixing-the-curve-with-coefficient-225-and-the-oriented-euler-factor-at-seven.md) is
$$
        Z_m'(1)=p^{m-1}B_{\rm cut}'(0)\pmod {p^{2m-1}} .
$$
The angular logarithm contributes the fixed principal-generator logarithm of valuation one. The mass is zero, and the $24$ generators and six rotations are study units. Thus content $p^{2m}$ at all $m$ forces $B_{\rm cut}'(0)=0$. Its factor relative to the original signed derivative on this branch is nonzero, with local factor $(1-z_7)(1-z'_7)/(1-1/7)$ from the balanced comparison. The signed derivative vanishes exactly when the usual group is infinite by [the supersingular mixed regulator and signed Bockstein, (S4)](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). This proves the equivalence in (1) for the original curve.

## A zero forced in the interpolation of the positive-angle coefficients

Use $b$, $w_n$, and the bounded analytic function $N_p=N_p^U$ of [the curvature recurrences and all multiples of the supersingular angle](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). One consequence of (1) applies at every sufficiently large inert prime with infinite usual primary group:
$$
       N_p^U(X)\in p X\,\mathcal O\langle X\rangle,\qquad N_p^U(0)=0.
                                                                       \tag{7}
$$
For the proof the only new section needed is the integral formal $F$ just obtained. Its reduced representative is $e_{\rm hol}(z)(F/e)(t(z))$. The proof of the scaled sigma estimate (3) in the linked note applies to it: the fixed algebraic frame $e$ gives $e_{\rm hol}(z)=(\sigma(z)/t(z))^d h_e(t(z))$ with $h_e$ an integral unit, and $F/e$ is integral. Both the formal group coordinate $t(z)$ and the corrected exponential are integral on the same scaled disk. Thus (3) and (4) there construct $N_p^F\in\mathcal O\langle X\rangle$ with the same $b$ and $r$; the zero constant of $F$ is required here. Comparing the two exact interpolations using (2) gives
$$
      N_p^U(X)=\frac{g^{rX}-1}{\lambda r}\,N_p^F(X).                 \tag{8}
$$
It holds first at all positive integers and then as a restricted series. Since $v_p(\log g)=1$, $(g^{rX}-1)/(pX)$ is a unit in that ring. This proves (7). In particular the previous lower bound for the actual derivatives becomes
$$
  v_p(u_{ar})\ \ge\
       v_p((ar)!)-a+2-v_p((a-1)!)+v_p(a),\qquad a\ge1 .             \tag{9}
$$
Furthermore $N_p^F(X)$ has constant reduction by its own interpolation, so $N_p^U(X)/(pX)$ has constant reduction. Applying the precision-two formula for $N_p^U(0)$ and $w_{2r}=u_{2r}/(2r)!-(b/p)u_r/r!$ yields
$$
            \frac{2u_r}{r!}-\frac{p}{b}\frac{u_{2r}}{(2r)!}
                           =0\pmod {p^2}.                             \tag{10}
$$
The terms of (10) together have an integral value with this normalization.

A nonzero $N_p^U(0)$ at any finite precision now suffices to prove finiteness of the usual primary group at that inert prime. It is the exact limit of the normalized fixed derivatives $u_{(p+1)p^h}$ in the preceding note. Equivalence (1) has the additional integral-section and orbit-mean conditions. Whether the fixed characteristic-zero sequence violates (7) at infinitely many inert primes remains open.


## 补证：单个惰性 unary 期间与每层原 Hamilton 壳的完整 content

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-one-supersingular-unary-period-and-the-full-content-of-every-balanced-hamilton-shell.md)。以下保留全部证明正文。

# The one supersingular unary period and the full content of every balanced Hamilton shell

Fix the original coefficient-$225$ first-slot theta section $U$, the degree $d$ and differential, and the second-slot reference $V^{(6)}$ from [the integral theta difference equation](../notes/2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md). We use its true norm-one action on the integral formal line for $C$, with precisely the same mark and fixed old data. In particular $V^{(6)}(0)$ is a unit at the sufficiently large inert primes under consideration, $U(0)=0$, and the common fixed even pullbacks have already been absorbed in the two lines. Set $r=p+1$, fix the generator $g$ of the principal norm-one units, and put
$$
          T=\rho(g),\quad U_{\mathscr T}=\sum_{\epsilon\in\mu_r}
                     \rho(\epsilon)U,\quad
          c=-\frac{\log_p g}{p\delta},\quad\lambda=2\delta c .
$$
In these conventions there is an unconditionally defined integral unary period $J_p^{\rm in}$ with the following two exact descriptions:
$$
 J_p^{\rm in}=-\frac{2}{b}\,N_p^U(0)
       =\lim_{m\to\infty}
          \frac{(-1)^{m+1}\mathcal H_m(0)}
                     {24p^m V^{(6)}(0)}.                             \tag{1}
$$
Here $b=p[z^r]d\cdot\log(\sigma(z)/z)$ and $N_p^U$ come from the fixed characteristic-zero derivatives in [the two theta curvature recurrences](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md), and $\mathcal H_m$ is the actual complete angular-logarithm section at norm $p^{2m}$. Its angular convention is $\log_p(t/\bar t)$, $t=y/x$. For every $m\ge1$ the congruence holds on the whole elliptic curve:
$$
          \mathcal H_m\equiv
               (-1)^{m+1}24p^m J_p^{\rm in}\,[p^m]^*V^{(6)}
            \pmod {p^{2m}H^0(\mathcal C,[p^m]^*\mathcal L_2)}.       \tag{2}
$$
In particular $N_p^U(0)\ne0$ if and only if the usual $p$-primary Tate–Shafarevich group of $y^2=x^3+225$ over $\mathbf Q$ is finite. The entire normalized interpolation, including its value at zero, retains the first-slot seven cutoff.

## The integral inverse on the invariant formal line

Write $\mathcal O$ for the good unramified coefficient ring and $\mathcal M$ for the integral formal sections. Make an integral parameter $t$ linearizing $\mu_r$ by averaging against the inverse tangent character, starting from a fixed Néron parameter. Its linear coefficient is a unit. In the line take the invariant frame $e_* =r^{-1}\sum_{\epsilon\in\mu_r}\rho(\epsilon)e$, where $e$ was the integral frame with $e(0)=1$. This is an integral unit frame with the same rigidification. Thus
$$
     \mathcal B=\mathcal M^{\mu_r}=\mathcal O[[s]]e_*,\qquad s=t^r .
$$
On $\mathcal B$ the operator $T$ has scalar expression $f\mapsto K_g(s)f(s_g)$, where $K_g(0)=1$ and $s_g=([g]t)^r$ denotes the coordinate $s$ evaluated at the translated formal point. We show that $T-1:\mathcal B\longrightarrow s\mathcal B$ is an isomorphism of integral topological modules.

Since $g-1=p\gamma$ with $\gamma$ a CM unit and the special formal group has height two, $[g-1]t$ starts in order $p^2$ modulo $p$. The formal addition law then gives $[g]t=t+O(t^{p^2})\bmod p$. Commutation with $\mu_r$ yields $s_g=s+O(s^p)\bmod p$. Next take any $R$ of exact order $p$ and use $B=t_*R$ in (4) of the difference-equation calculation at $m=1$. The point $R$ is fixed by $[g]$ and its fiber multiplier equals $\xi_1(B)^c$, a primitive $p$th root of unity. This statement is independent of the choice of frame because the point is fixed. All nonzero $p$-torsion parameters have valuation $1/(p^2-1)$, by the height-two CM torsion equation, hence $v_p(s(R))=1/(p-1)$. Comparing with $v_p(\xi_1(B)^c-1)=1/(p-1)$ proves that $[s]K_g$ is a unit. Denote its reduction by $\kappa_*$.

It follows that on the invariant formal ring in characteristic $p$,
$$
 (T-1)(h s^j+O(s^{j+1}))
             =\kappa_* h s^{j+1}+O(s^{j+2}).
$$
Indeed substitution of $s+O(s^p)$ first changes $s^j$ in order at least $j+p-1$. This triangular calculation proves bijectivity onto $s\,k[[s]]$, by recursively solving in increasing degree; the constant of the inverse is determined by the linear term of the target. Over $\mathcal O$, the target always has zero constant. Solve modulo $p$, subtract an integral lift from the equation, divide the new target by $p$ and repeat. Completeness gives a solution. Reduction and iteration give uniqueness. The constructions give continuity in the coefficient topology, equivalently the $(p,s)$-adic topology on this ring.

Consequently there is exactly one integral invariant solution $F_*$ to
$$
                   (T-1)F_*=\lambda U_{\mathscr T}.                   \tag{3}
$$
Its initial value is free of an imposed boundary condition. Define $J_p^{\rm in}=F_*(0)$. There is no nonzero integral invariant frame section in the kernel of $T-1$, although an arbitrary formal solution over the fraction field in reduced additive coordinates permits an additive constant. An integral solution on the full formal line with prescribed zero constant, if it exists, equals its $\mu_r$-average by uniqueness of the formal solution with that initial condition.

## The single exceptional fiber

For a point $R$ of exact order $p^h$ use (4) of the difference-equation proof at $m=h$. It gives, for every section $S$ in the formal line,
$$
              (T^{p^{h-1}}S)(R)=\xi_h(t_*R)^c\,S(R).
$$
The phase is a primitive $p^h$th root of unity. In a marked CM basis an $R$ of exact order $p^h$ corresponds to a unit modulo $p^h$; its quadratic norm is a unit as well. The same relation holds after applying any power of $T$. Summing first along this stabilizer gives
$$
      \sum_{j=0}^{p^{2h-1}-1}(T^jS)(R)=0
                  \qquad(R\text{ of exact order }p^h>1).             \tag{4}
$$
This holds in characteristic zero, before any normalization by the orbit length. At the origin the corresponding mean instead equals $S(0)$.

Write $n=p^m$. In the preceding note $F_m(R)$ is the scalar of the normalized graph coefficient at $B=t_*R$, after the common factor $24(-1)^m$ was removed. The integral function
$$
            \widehat F_m(R)
              =H_c(\xi_m(t_*R)-1)F_*(R),\qquad
              H_c(Y)=\frac{(1+Y)^c-1}{cY}\in\mathbf Z_p[[Y]]^\times
$$
is written in the same integral first-slot frame as that coefficient. Substitution of $\xi_m-1$ is legitimate on the finite flat group since it is topologically nilpotent there. At $\xi_m\ne1$ telescoping (3) as in the previous note gives $F_m=\widehat F_m$. At $\xi_m=1$ a nonzero $R$ has order $p^h$ with $2h\le m$. Substituting (3) now gives $F_m=F_*-p^{1-m}\sum_{j=0}^{p^{m-1}-1}T^jF_*$. The sum vanishes at $R$ by (4) and periodicity. At the origin $F_m(0)=0$ by the original angular sum and $U(0)=0$, while $\widehat F_m(0)=F_*(0)$. Thus the discrepancy in the generic finite group is exactly $-J_p^{\rm in}\,1_{\{O\}}$.

The full-scheme graph descent and isogeny trace, applied to the integral $\widehat F_m$, produce a shell section divisible by $n^2$. Every scalar coefficient was normalized by dividing its original character coefficient by $n$ and by the common first-slot lift. Restoring these, the correction at $B=0$ contributes $-nJ_p^{\rm in}[n]^*V^{(6)}$; choose the lift $P=0$, for which both the symmetric translation and the first-slot rigidified scalar are one. Restoring the $24$ generators and the even spherical sign gives exactly (2). The use of canonical labels modulo $p^{2m}$ in constructing $F_m$ was made on the original integral sections, so it preserves this precision. The unit $V^{(6)}(0)$ now gives
$$
   \min(2m,\operatorname{cont}_p\mathcal H_m)
          =\min(2m,m+v_p(J_p^{\rm in})).                             \tag{5}
$$
It also gives the limit on the right of (1), with error in $p^m\mathcal O$ at depth $m$. The content at every $m$ equals $2m$ after truncation exactly when $J_p^{\rm in}=0$. The original signed Bockstein and balanced comparison in the preceding note prove that this happens exactly when the usual primary group is infinite.

## The limit in the actual derivative sequence

For any integral formal section $S$ of the first line, put $w_i^S=[z^i]e^{-bz^r/p}S_{\rm hol}(z)$. The corrected sigma estimate already proved applies to it with arbitrary constant: $v_p(w_i^S)\ge-\lfloor i/(5(p-1))\rfloor$. Indeed the fixed algebraic frame in reduced coordinates is $(\sigma(z)/t_0(z))^d h_e(t_0(z))$ for the fixed algebraic Néron parameter $t_0$; a section in any integral unit frame adds just an integral power series in $t_0$. Define
$$
             M_p^S(X)=\sum_{l\ge0}(X)_l(p/b)^l w_{lr}^S
                          \in\mathcal O\langle X\rangle .
$$
The estimate proves restricted convergence. Direct multiplication by the removed exponential gives $M_p^S(0)=S(0)$ and
$$
       M_p^S(a)=\frac{p^a a!}{b^a}\,
                    \frac{S_{\rm hol}^{(ar)}(0)}{(ar)!}
                      \qquad(a\in\mathbf Z_{>0}).
$$
Since $U(0)=0$, this interpolation satisfies $M_p^U(X)=(p/b)X N_p^U(X)$. At every positive integer (3) gives $(g^{ra}-1) M_p^{F_*}(a)=\lambda r M_p^U(a)$. As $g\in1+p\mathcal O_{K,p}$, $g^{rX}=\exp(rX\log g)$ is restricted analytic. The equality at positive integers gives the series identity. Comparing linear terms yields
$$
  \frac p b N_p^U(0)=\frac{\log g}{\lambda}F_*(0)
                              =-\frac p2F_*(0).
$$
This proves the first equality of (1). In particular the period is independent of the chosen generator $g$ with the angular normalization above. Explicitly it is read in the fixed sequence at indices $(p+1)p^a$ by
$$
 N_p^U(0)=\lim_{a\to\infty}
      \frac{p^{p^a-1}(p^a-1)!}{b^{p^a-1}((p+1)p^a)!}
                           u_{(p+1)p^a}.
$$
Infinitude of primes where this limit is nonzero remains to be established. For an individual inert prime a nonzero value of the limit in any precision now measures the true original angular period, including the full seven normalization, and (5) determines the content of every even shell.
