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