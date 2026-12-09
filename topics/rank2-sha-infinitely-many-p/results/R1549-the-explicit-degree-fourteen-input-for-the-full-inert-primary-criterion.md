# R1549 — 完整惰性主部判据的显式十四次多项式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md)。以下保留全部证明正文。

# The fixed degree-fourteen polynomial of the coefficient-225 theta section and its full inert order

Work on $E_1:y^2=x^3+1$ with differential $dz=dx/(2y)$, $x=\wp(z)$, $y=\wp'(z)/2$, $\sigma'(0)=1$ and $\delta^2=-3$. The signed arithmetic target throughout is the curve $E_{225}:y^2=x^3+225$. The coordinate curve $E_1$ is the scalar-five oscillator curve. Let $p$ be a sufficiently large good inert prime, $r=p+1$, and use the marked signed anticyclotomic series $\mathscr L_{225}$ with group coordinate $T=\gamma-1$. We give one polynomial $P\in\mathbf Z[s]$ of exact degree fourteen for which a convergent interpolation of the coefficients of a fixed characteristic-zero germ has
$$
            2\operatorname{ord}_{X=0} M_p(X)
                 =\operatorname{ord}_{T=0}\mathscr L_{225}(T).
                                                                  \tag{1}
$$
The same $P$ works at every such prime. In particular the finiteness of the entire usual $p$-primary group is equivalent to $M'_p(0)\ne0$. The equality specifies orders beyond the quadratic term in the signed series as well.

## The polynomial with its original old tests

Put $X_0=x^3$, $s=1/X_0$, and define
$$
\begin{aligned}
 L_0(X_0)&=X_0^3-96X_0^2+48X_0+64,\\
 B_5(X_0)&=32(X_0+1)^2(X_0^2+20X_0-8)-27X_0(X_0+4)^3,\\
 B_7(X_0)&=7X_0^2-4X_0+16,\\
 P_{225}(X_0)&=X_0(X_0+1)(X_0-8)^2(X_0+4)L_0(X_0)B_5(X_0)B_7(X_0),\\
 P(s)&=s^{15}P_{225}(1/s).
\end{aligned}                                                        \tag{2}
$$
The original $\mu_6$-invariant spherical-at-seven section in this normalization is
$$
 S(z)=\sigma(z)^{90}P_{225}(x(z)^3)
     =(x(z)\sigma(z)^2)^{45}P(s).
$$
Its complete division divisor is $E[3\delta]+2E[2\delta]+E[5]+E[2+3\omega]+E[2+3\bar\omega]$, with $\omega=(-1+\delta)/2$; each kernel includes the origin. The degree is $27+2\cdot12+25+7+7=90$. The marked high row at three includes the $\delta$-character, the low row at two and the actual cubic test at five. The six-translate sum establishing this divisor and the four explicit division identities giving (2) are [the six-sigma calculation, (1), (2), (8a)](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Thus the two degree-seven kernels in the divisor are present even for the spherical local test at seven. The additional unit cutoff at seven is considered below.

The leading coefficient of $P_{225}$ is $35$ in degree fourteen, and its coefficient in degree one is $64\cdot4\cdot64\cdot(-256)\cdot16=-2^{26}$. Hence $P(s)=35s+\cdots-2^{26}s^{14}$ and $S(z)=35z^6+O(z^{12})$. The finite polynomial is determined over $\mathbf Q$ by the indicated divisor and its rigidification. More generally the $\mu_6$-invariant sections of this same line, divided by the unit frame $(x\sigma^2)^{45}$ at the origin, are polynomials in $s$ of degree at most fifteen: the quotient function field is $\mathbf Q(x^3)$ and poles are possible only over $x=0$. Formula (2) supplies the particular member and its actual lower degree.

## The fixed coefficients and their full arithmetic order

Use the branch $w=x^{-1/2}=z+O(z^7)$, so $s=w^6$ and $y=-w^{-3}\sqrt{1+s}$. The following four series are defined over $\mathbf Q$:
$$
 D=(1+s)^{-1/2},\qquad V=z/w,\qquad H=w\zeta(z),\qquad L=\sigma(z)/w.
$$
They have constant one. Integration of $dz=D\,dw$ and the equations $\zeta'=-x$, $\sigma'/\sigma=\zeta$ give
$$
             6sV'+V=D,\qquad 6sH'-H=-D,\qquad
                    6sL'/L=DH-1.                                   \tag{3}
$$
Consequently $S=L^{90}P$ in this parameter. Changing the coefficient residue using $z=wV$ and $dz=D\,dw$ gives the exact characteristic-zero formula
$$
         [z^{6k}]S=[s^k]P(s)L(s)^{90}D(s)V(s)^{-6k-1}
                          \qquad(k\ge0).                            \tag{4}
$$
This formula concerns the ordinary Taylor coefficient. The Hermite derivative is $(6k)!$ times this number.

Use the degree-$d$ curvature normalization
$$
 b_d=dp[z^r]\log(\sigma(z)/z),\qquad d=90.
$$
It is a $p$-adic unit by the supersingular Cartier calculation. For $a\ge0$ specify
$$
 M_p(a)=p^a a!\,b_d^{-a}[z^{ar}]S.
$$
These values extend to a unique restricted series on the closed unit weight disk. Explicitly if $w_i^S=[z^i]\exp(-b_d z^r/p)S(z)$, put
$$
           M_p(X)=\sum_{l\ge0}(X)_l(p/b_d)^l w_{lr}^S,
      \qquad (X)_l=X(X-1)\cdots(X-l+1).
$$
The corrected-sigma coefficient bound $v_p(w_i^S)\ge-\lfloor i/(5(p-1))\rfloor$ gives restricted convergence and termwise differentiation. Its proof works on this symmetric even-degree line in the specified Néron coordinate, since $S/(x\sigma^2)^{45}=P(s)$ is regular and integral at $O$ away from the fixed exclusions. See [the curvature proof](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). In particular $M_p(0)=0$ and $N_p=(b_d/p)M_p(X)/X$ is restricted integral. For $k=(p+1)/6$ the same series gives
$$
 N_p(0)\equiv [z^r]S\equiv[s^k]P L^{90}D/V^2\pmod p .              \tag{5}
$$
Indeed the $l=1$ term is $w_r^S=[z^r]S$ and the remaining derivative terms have at least one extra $p$. In (4), $V^{-p}\equiv1$ through degree $k$: all its coefficients in this range are integral, since $6j+1$ is never a multiple of $p$ there. The possible $p$-denominator of $H$ or $\log L$ in degree $k$ cannot appear on multiplying by $P(0)=0$; all lower nonconstant coefficients of $L$ are integral by (3), including their exponential factorials. Higher precision uses the full series $M_p$, not merely (5).

For (1) start with the actual degree-360 numerator $s_A(z)=-27S(2z)/64$ and the true reference on the coefficient-5625 row normalized at zero. Use the scalar $\beta_0=p[z^r]\log B$ of [the exact Newton weights, (2)–(7) and the comparison following (7)](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md), where $B=S_{(-1,0)}^{360}$. Its Newton transforms $\mathscr D_A,\mathscr D_0$ have, at every positive integer $a$, the equality
$$
 v_p\left(\frac{\mathscr L_{225}(\nu_{ra})}
                    {\mathscr L_{5625}(\nu_{ra})}\right)
       =2v_p\left(\frac{\mathscr D_A(a)}{\mathscr D_0(a)}\right).
                                                                    \tag{6}
$$
The reference signed series and $\mathscr D_0$ are units at the augmentation. This comparison uses the same old vectors at all $6\mid ra$, including both classes modulo twelve. The fixed algebraic scales and differential powers are units at every remaining $p$. The normalization uses the ordinary factorial $(ra)!$ on each individual section in the Newton weights. The link between the squares and the Euler-complete primitive complex values is [the absolute primitive-value formula (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md). No coherent square root of a ratio of central values across different weights is taken.

Now $b_{360}=4b_{90}$ and $\beta_0/b_{360}\equiv1\bmod p$ since the two frame units have the same Cartier residue $-360\kappa$. Thus
$$
 \mathscr D_A(X)=-\tfrac{27}{64}
         \left(2^r b_{90}/\beta_0\right)^X M_p(X).
$$
The base is one modulo $p$ since $2^{p+1}\equiv4\bmod p$. This follows first on the positive integers by the exact factorial formulas and then on the whole disk. In particular the two series have exactly the same order. Along $a=p^h$, the group coordinate of $\nu_{ra}$ has valuation $h+1$ for the primitive angular generator (and the same slope with any fixed nonzero normalization). For a nonzero integral power series of order $e$, its valuation along this sequence is $e(h+1)+O_p(1)$, since its residual factor has a nonzero constant term in characteristic zero. Both signed series in (6) are nonzero power series, by the signed characteristic series and the nonzero reference. In particular $\mathscr D_A$ is not identically zero. Taking the slopes of (6) establishes (1). The [signed Bockstein and mixed regulator of the two rational points](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md) give $\operatorname{ord}\mathscr L_{225}=2$ exactly when the usual $p$-primary group is finite. This proves the full assertion about $M'_p(0)$.

## The seven cutoff after a common isogeny

In the spherical scalar-five coordinate let $7=\lambda\bar\lambda$ with $\lambda\in\mathcal O_K$. Removing the inner ball in the first slot multiplies its $n$th Hermite coefficient by $1-\beta_7(\lambda/\bar\lambda)^n$ or by its counterpart with the marking inverted, where $|\beta_7|_\mathbf C=7^{-1/2}$. This is the actual split oscillator action and rational norm-one transfer; see [the connected-shell proof after (12)](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md). In this spherical coordinate one can clear the split denominator on the sections, without taking roots of their squared values. In one orientation the resulting analytic section is
$$
       S_{\rm cut}(z)=S(\bar\lambda z)-\beta_7 S(\lambda z).
                                                                    \tag{7}
$$
In the other orientation interchange $\lambda$ and $\bar\lambda$ throughout. Any further common normalization of the input section is retained as a scalar. The two pullbacks are sections of the same degree-630 line: the positive Hermitian forms scale by seven and the equal even powers have trivial semicharacter. With $\psi_\alpha(z)=\sigma(\alpha z)/\sigma(z)^{N\alpha}$ the numerator polynomial of (7) in the frame $(x\sigma^2)^{315}$ is therefore
$$
 P_{\rm cut}(s)=s^{105}\left\{
       \psi_{\bar\lambda}(z)^{90}P_{225}(x(\bar\lambda z)^3)
       -\beta_7\psi_\lambda(z)^{90}P_{225}(x(\lambda z)^3)\right\}.
                                                                    \tag{8}
$$
The braces are a rational function of $x^3$, regular except at the origin: the apparent other denominators cancel against the division functions. At a nonzero point of $E[\delta]$ each pulled-back section has order three, because both multipliers are units on $E[\delta]$ and $P_{225}$ has precisely one factor $x^3$. Their leading coefficients there have the same absolute value: one can take the two real points $(0,\pm1)$ on the given model, for which complex conjugation interchanges the two pullbacks in the real frame $\sigma^{630}$, equivalently interchanges the elliptic rational functions in braces before applying $\beta_7$. All remaining choices in the CM multiplication are conjugated as well. The inequality $|\beta_7|_\mathbf C\ne1$ keeps this vanishing order exactly three. As $s=x^{-3}$ has a pole of order three at these points and $(x\sigma^2)^{315}$ has zero of order 315 there, $P_{\rm cut}$ has degree 104. At the origin its linear term is $35(\bar\lambda^6-\beta_7\lambda^6)s$, also nonzero by the same absolute values. Thus both the polynomial requested by the spherical normalization and the additional seven cutoff are determined by fixed algebraic operations.

Finally with $b_{630}=7b_{90}$, integral interpolation on the positive integers gives
$$
  M_p^{\rm cut}(X)=
      \left((\bar\lambda^r/7)^X-\beta_7(\lambda^r/7)^X\right) M_p(X).
                                                                    \tag{9}
$$
Both bases of the $p$-adic exponentials are one modulo the inert prime, because $r=p+1$ and the residue norm of each multiplier is $7$. The multiplier at $X=0$ is $1-\beta_7\ne0$, a unit outside finitely many primes. In terms of the actual endpoint convention $N_p^S=(b_d/p)M_p^S/X$, (9) gives $N_p^{\rm cut}(0)=7(1-\beta_7)N_p(0)$, including the whole lift. The arithmetic comparison (6) independently calibrates the spherical section in (2) and its full order without needing the numerical value of this fixed phase. A proof that the explicit degree-fourteen input has $M'_p(0)\ne0$ at infinitely many inert primes is still required.


## 补证：两个独立原角的Mehler公式与固定三同源曲线

完整补证原稿见 [来源笔记](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md)。以下保留全部证明正文。

# Mehler's formula for the two separate coefficient-225 angles on a fixed three-isogeny curve

Let $S=\sigma^{90}P_{225}(x^3)$ on $E_1:y^2=x^3+1$ be the [degree-fourteen input in its normalized frame](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Write $u_n=S^{(n)}(0)$ in its fixed Néron coordinate $z$. In particular $u_6=35\cdot6!$ and $u_n=0$ unless $6\mid n$. We construct a fixed algebraic series $F_2(t)\in t^6\mathbf Q[[t^3]]$ with leading coefficient one. Put
$$
\begin{aligned}
 v&=-4t^3/27,\quad W=(1-v)^{-1},\\
 A(t)&={}_2F_1(1/12,7/12;2/3;v),\\
 B(t)&={}_2F_1(5/12,11/12;4/3;v),\qquad Z=tB/A.
\end{aligned}
$$
With $t$ reexpanded in $Z$ one has, for every $n\ge0$,
$$
       u_n^2=35^2\,6!\,(-540)^{n-6}n!\,[Z^n]\big(A(t)F_2(t)\big).
                                                                      \tag{1}
$$
Both derivatives on the left have order $n$. Thus for $r=p+1$ at a sufficiently large inert prime and every integer $a\ge1$, the interpolation in the degree-fourteen result satisfies
$$
 M_p(a)^2=\frac{35^2\,6!}{540^6}
 \frac{p^{2a}(a!)^2\,540^{ar}}{b_{90}^{2a}(ar)!}
              [Z^{ar}]\big(A(t)F_2(t)\big).                           \tag{2}
$$
In the algebraic coordinate $t$ the function $A F_2$ is an algebraic multiple of one period of a fixed rank-two Picard–Fuchs system. The coordinate $Z$ is the indicated quotient of its two solutions. Formula (2) preserves this coordinate and the factorials needed at every depth.

## The two Hermite indices

Choose a period basis $\Omega,\Omega\tau_0$ with $\tau_0=(-1+\sqrt{-3})/2$, $y_0=\operatorname{Im}\tau_0$, and put $d=90$. At this point the reduced degree-$d$ theta frame and the classical theta frame differ by $\exp(hz^2)$, where $h=\pi d/(2y_0\Omega^2)$. Indeed the Weierstrass quasiperiod of $\Omega$ is $\bar\Omega/A_\Lambda$, $A_\Lambda=|\Omega|^2 y_0/\pi$, and the even tensor power has trivial sigma semicharacter. The theta basis therefore gives
$$
 S(z)=C e^{hz^2}\sum_{n\in\mathbf Z}c_n
         \exp\!\left(\pi i\tau_0 n^2/d+2\pi i nz/\Omega\right),
             \qquad c_{n+d}=c_n.                                      \tag{3}
$$
Here the vector is the coordinate vector of the entire section (2) in the degree-fourteen input, up to a common scalar. One may fix it algebraically by the finite theta structure: choose the lifts of the two ordered $d$-torsion generators acting in this theta basis by cyclic shift and by the standard character, respectively. The finite-order lifts and the section in its algebraic line are defined over $\overline{\mathbf Q}$. Their intertwiner with the shift and character representation is unique up to scalar, so the homogeneous coordinates $[c_0:\cdots:c_{d-1}]$ are algebraic. This also gives a finite method to obtain them from the displayed polynomial and the fixed marked torsion. The underlying irreducibility and projective coordinates are [Mumford, *On the equations defining abelian varieties I*, Theorem 2 and the construction following it](https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf#page=11).

Use Hermite polynomials defined by $\exp(2xz-z^2)=\sum H_j(x)z^j/j!$. For $\alpha^2=-h$ and $X_n=\pi i n/(\Omega\alpha)$ equation (3) gives
$$
 u_j=C\alpha^j\sum_n c_n e^{\pi i\tau_0 n^2/d}H_j(X_n),\qquad
 X_nX_m=2\pi y_0 nm/d.
$$
In the two independent sums use [Mehler's formula, (18.18.28)](https://dlmf.nist.gov/18.18.E28),
$$
 \sum_{j\ge0}\frac{H_j(X_n)H_j(X_m)}{2^j j!}w^j
 = \frac{1}{\sqrt{1-w^2}}\exp\left(
       \frac{2wX_nX_m-w^2(X_n^2+X_m^2)}{1-w^2}\right).
$$
For $|w|$ sufficiently small all the Gaussian sums converge normally; equivalently each Taylor identity follows by a finite polynomial in $X_n,X_m$ with Gaussian decay. Define $\tau(w)=(\tau_0-\bar\tau_0 w)/(1-w)$. Combining the two old exponents and the displayed kernel and diagonalizing the two-variable quadratic form gives
$$
 \mathcal Q(w)=\frac{1}{\sqrt{1-w^2}}
  \sum_{\substack{k,l\in\mathbf Z\\ k=l\bmod2}}
      c_{(k+l)/2}c_{(k-l)/2}
    \exp\left(\frac{\pi i}{2d}
                  \big(\tau(w)k^2+\tau(-w)l^2\big)\right),\qquad
 u_j^2=C^2(-2h)^j j![w^j]\mathcal Q(w).                             \tag{3a}
$$
In fact the $n+m$ eigenvector has parameter $\tau(-w)$ and the $n-m$ eigenvector has parameter $\tau(w)$. Interchanging them replaces one original index by its negative. Since $S(-z)=S(z)$, uniqueness of its Fourier expansion gives $c_{-n}=c_n$, proving the formula as written. The parity restriction and the two individual old coefficients in (3a) retain the original lattice. Thus $u_j^2$ appears by a single coefficient, whereas an ordinary diagonal product of the univariate Taylor series would have a convolution.

## A weight-one form on a fixed modular curve

Let $H=\left(\begin{smallmatrix}-1&-2\\2&1\end{smallmatrix}\right)$. It fixes $\tau_0$, has determinant three, and $H\tau(w)=\tau(-w)$. In particular $2\tau(w)+1=(2\tau_0+1)(1+w)/(1-w)$. Let
$$
 f_2(\tau)=(2\tau+1)^{-1/2}
  \sum_{\substack{k,l\in\mathbf Z\\ k=l\bmod2}}
    c_{(k+l)/2}c_{(k-l)/2}\,
       \exp\!\left(\frac{\pi i}{2d}
              (\tau k^2+(H\tau)l^2)\right).                           \tag{4}
$$
A choice of the analytic square root fixes only a common scalar. Each variable in the coefficient is periodic modulo $2d$. Expansion in residue classes therefore expresses (4) as a finite combination of products of weight-one-half unary theta series, with the second slashed by this fixed three-isogeny. Poisson summation and the transformation $\tau\mapsto\tau+1$ act on the finite theta vector by finite Weil matrices and the weight-one-half automorphy factor. On a common finite-level modular curve the product has weight one; one can increase the level to remove the finite multipliers. More explicitly
$$
 H=\begin{pmatrix}-1&0\\2&-1\end{pmatrix}
   \begin{pmatrix}1&2\\0&3\end{pmatrix}.
$$
The first matrix gives a fixed finite change of theta basis. The second gives $\theta((\tau+2)/3)$ and its fixed phase. Hence at a cusp the relevant binary quadratic exponents have numerator $3k^2+l^2$. The CM norm field in this description is $\mathbf Q(\sqrt{-3})$. The point of the determinant-three map is that it gives both independent indices in (3a) on a one-dimensional modular curve. In these frames
$$
       \mathcal Q(w)=\text{constant}\cdot(1-w)^{-1} f_2(\tau(w)).
                                                                    \tag{4a}
$$

Consider $E_t:Y^2=X^3+tX+1$, $\omega_t=dX/(2Y)$, and mark the periods by analytic continuation from zero. Let $\tau(t)$ be their ratio and $\eta_{\rm D}$ the Dedekind eta function. On the chosen finite cover the expression
$$
   \left(\frac{4t^3+27}{27}\right)^{1/12}
                  \frac{f_2(\tau(t))}{\eta_{\rm D}(\tau(t))^2}        \tag{4b}
$$
is algebraic over $\overline{\mathbf Q}(t)$. For instance the quotient by $\eta_{\rm D}^2$ is a modular function on a fixed finite cover, meromorphic at the cusps, with algebraic Fourier coefficients after the common scalar in the $c_n$ is fixed. It is algebraic over the $j$-line by taking its finite set of transforms and the symmetric functions. The Weierstrass discriminant gives the displayed twelfth-root factor; all roots here are taken in their analytic germ at zero. We normalize (4b) by its first nonzero coefficient; the resulting series will be $F_2$.

## The horizontal coordinate and the numerical factor

Each period of $\omega_t$ satisfies
$$
         (4t^3+27)y''+12t^2 y'+(7/4)t y=0.                           \tag{5}
$$
For a direct check, applying four times the operator on the left to the relative form gives the exact $X$-differential of
$$
 (-7tX^4-5t^2X^2-10tX-9)/Y^3.
$$
Substitution of $v=-4t^3/27$ gives $A(t)$ and $tB(t)$ as the two solutions with initial values $(1,0)$ and $(0,1)$. Their Wronskian is $W=(1+4t^3/27)^{-1}$, by (5) and its value at zero. At $t=0$ one also has
$$
   \partial_t\omega_t=\big(X\omega_0-d(X^2/Y)\big)/6 .
$$
The periods of $X\omega_0=d(-\zeta)$ are $-\bar\ell/A_\Lambda$ on $\ell\in\Lambda$. Thus the transported period with original value $\ell$ is
$$
              \ell A(t)-\frac{\bar\ell}{6A_\Lambda}tB(t).
$$
It follows that the Cayley parameter of $\tau(t)$ is exactly $w=c Z$, where $c=\pi/(6\Omega^2 y_0)$, and the first transported period is $\Omega A(t)(1-w)$. These equalities fix the coefficient of the second horizontal direction, including its sign.

By the analytic discriminant identity for a Weierstrass model, the product of $(4b)$ with the first transported period divided by $\Omega$ is a fixed constant times $f_2(\tau(t))$. Hence (4a) on this family equals a nonzero constant times $A(t)$ times (4b). In (3a) the exponential scale in the $Z$-coordinate is exactly $-2h/c=-6d=-540$. As the first nonzero $u_j$ has $j=6$, the starting term of (4b) has order six. Normalize it to $F_2(t)=t^6+\cdots$; $Z=t+O(t^4)$ and $A(0)=1$. Now $u_6=35\cdot6!$ fixes the only remaining constant and proves (1), even at the zero indices. The rationality of the Taylor coefficients of $S,A,B$ and the inverse coordinate then gives $F_2\in t^6\mathbf Q[[t^3]]$. In particular this normalized series is algebraic over $\mathbf Q(t)$: a finite polynomial relation over $\mathbf C(t)$ for a rational-coefficient series descends by linear dependence over $\mathbf Q$ among its finitely many series $t^iF_2^j$. By the algebraic power series denominator theorem its coefficients are integral away from a fixed finite set. Equation (2) now follows by squaring the full, normalized interpolation of the degree-fourteen source.

For clarity, on the algebraic cover where $F_2$ is a function, $A F_2$ belongs to the rank-two system (5) conjugated by this algebraic scalar, meromorphically at its zeros and poles. The coefficient in (1) is still extracted after the nonalgebraic Schwarz change $Z=tB/A$. A Taylor congruence in $Z$ does not by this identification alone imply that the $p$-curvature of (5) vanishes.

## The first inert digit in the same system

The Wronskian gives $dZ/dt=W/A^2$. Changing the residue for each coefficient in (1) gives
$$
 [Z^n]A F_2=[t^n]F_2 W A^n B^{-n-1}.                               \tag{6}
$$
For $p$ inert and $n=p+1$, set $G=F_2 W A/B^2$, $L=\log(A/B)$, using the formal logarithm of a series of constant one. Both germs are fixed. Through the degrees entering the product at $n$ one has
$$
 [Z^{p+1}]A F_2 \equiv [t^{p+1}]G(1+pL)\pmod{p^2}.                 \tag{7}
$$
Indeed write $p=6k-1$. The series $V_0(v)={}_2F_1(a,b;c;v)$ has coefficient $(a)_j(b)_j/((c)_j j!)$, with rising factorials here. For $A$ the first possible $p$ in the denominator occurs at $j=(p+1)/3$, hence degree $p+1$ in $t$. For $B$ the first possible index from $4/3$ is $j=(2p-1)/3$; the factorial contributes only later in both windows used here. Since $F_2$ starts in degree six, all $A,B$ coefficients actually needed are integral. The logarithm starts in degree $3$ and uses only powers below $p$ in this range. This justifies the binomial expansion of $(A/B)^p$ in (6) at precision $p^2$.

There is a true Hasse polynomial on this base:
$$
       H_p(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}.
$$
Its term $h_1t$ has $h_1=(3k-1)!/((2k-1)!(k-1)!)$, a $p$-unit. Through the window in (7), $B(t)\equiv H_p(t)/(h_1t)\pmod p$. In fact only powers $t^{1+3j}$ enter $H_p$. The ratio of successive coefficients before the last term is
$$
 \frac{(2k-1-j)(k-1-2j)(k-2-2j)}
      {(3j+2)(3j+3)(3j+4)}.
$$
Since $k=1/6\bmod p$ this is precisely the ratio for $B$ including the factor $-4/27$. The first absent multinomial coefficient gives a zero numerator modulo $p$, and no denominator in this truncated window restarts the series. Thus the Hasse marking, its order-one zero, and the normalization of the complementary period have all been retained.

By (1), $[Z^{p+1}]A F_2$ has valuation $2v_p(u_{p+1})-1$. The spherical unary coefficient $[z^{p+1}]S$ is integral. In particular $[t^{p+1}]G$ is divisible by $p$. At the sufficiently large inert primes, (5) of the degree-fourteen source therefore yields the exact first-layer test
$$
 N_p(0)\in\mathbf Z_p^\times
 \quad\Longleftrightarrow\quad
   \frac{[t^{p+1}]G}{p}+[t^{p+1}]GL\ne0\bmod p .                   \tag{8}
$$
Higher orders use (2). The simple zero of $H_p$ and the rank of (5) give no value for the divided residue in (8). Proving its nonvanishing, or nonvanishing of the full endpoint, on infinitely many inert primes remains open.


## 补证：四个实际Hasse系数与首联合Hermite位的完整Frobenius校正

完整补证原稿见 [来源笔记](../notes/2026-12-09-four-hasse-coefficients-and-one-frobenius-correction-for-the-first-joint-hermite-digit.md)。以下保留全部证明正文。

# Four Hasse coefficients and one Frobenius correction for the first joint Hermite digit

Use the fixed weight-one section $F_2(t)$ and two period solutions $A(t),tB(t)$ of [the Mehler three-isogeny formula](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md). Put $W=27/(4t^3+27)$ and $Z=tB/A$. The equality of the two separate original order-$n$ angles gives the characteristic-zero coefficient $[Z^n] AF_2$. Here $F_2=t^6+O(t^9)$ is algebraic over $\mathbf Q(t)$. We compute its first inert digit at $n=p+1$ through $p^2$ using integer polynomial coefficients of the one Weierstrass family $Y^2=f(X)$, $f(X)=X^3+tX+1$. After this replacement the residue can be taken on the fixed algebraic curve on which $F_2$ is a function.

For every positive odd integer $M$ prime to three write
$$
 H_M(t)=[X^{M-1}] f(X)^{(M-1)/2}.
$$
These are also the coefficients $M[T^M]\log_E(T)$ in the parameter $T=-X/Y$ of the same family. Indeed put $w=X^{-1/2}$; $T=w/\sqrt{1+t w^4+w^6}$ and the invariant differential is $dw/\sqrt{1+t w^4+w^6}$. Changing the residue for the coefficient of the logarithm, or differentiating the inverse by Lagrange's formula, gives $[w^{M-1}](1+t w^4+w^6)^{(M-1)/2}$. Reversing the cubic gives the displayed $X$-coefficient.

## Two terminating parameter families

For $M=6h+1$ put $c_M=H_M(0)=(3h)!/((2h)!h!)$. For $M=6h-1$ put $d_M=[t]H_M=(3h-1)!/((2h-1)!(h-1)!)$. With $v=-4t^3/27$ there are equalities of polynomials
$$
\begin{aligned}
 H_M/c_M&={}_3F_2\left((1-M)/3,(1-M)/12,(7-M)/12;
                                     1/3,2/3;v\right),&&M=1\bmod6,\\
 H_M/(t d_M)&={}_3F_2\left((2-M)/3,(5-M)/12,(11-M)/12;
                                    2/3,4/3;v\right),&&M=5\bmod6.
\end{aligned}                                                        \tag{1}
$$
In the first case a term $t^{3j}$ uses $2h-j$ cubic factors, $3j$ linear factors and $h-2j$ constant factors. In the second case $t^{1+3j}$ uses $2h-1-j,1+3j,h-1-2j$ factors, respectively. Successive ratios give (1), including the first zero after the final nonzero multinomial coefficient. At parameter $M=0$ the first hypergeometric series cancels the common $1/3$ and gives $A(t)$, and the second cancels the common $2/3$ and gives $B(t)$. Here evaluation at zero refers to the coefficients as polynomials in the free parameter, before fixing a terminating integer.

Let $p=6k-1$ be a sufficiently large prime. Work first modulo $t^{p-4}$, retaining degrees at most $p-5$. Every coefficient on the right of (1), viewed as a polynomial in $M$, has coefficients in $\mathbf Z_p$ in this window. In fact $3j\le p-5$ guarantees that $j!$ and the factors from $(1/3)_j,(2/3)_j,(4/3)_j$ are units. It follows by linear interpolation in this parameter that
$$
 \begin{aligned}
 J&=\tfrac16\big(11H_{5p}/c_{5p}-5H_{11p}/c_{11p}\big)
                                   \equiv A\pmod{p^2},\\
 B_*&=\tfrac16\big(7H_p/(td_p)-H_{7p}/(td_{7p})\big)
                                   \equiv B\pmod{p^2}.
 \end{aligned}                                                       \tag{2}
$$
These are congruences in the truncated integral ring. The factors $11$ and $5$, or $7$ and $1$, cancel the actual linear coefficient of the corresponding parameter polynomial. In particular (2) pays the first-order parameter change in replacing an analytic period by a terminating Hasse coefficient.

Globally $H_p$ is the ordinary Hasse polynomial of the displayed cubic. Three other integer-coefficient identities modulo $p$ are
$$
          H_{5p}\equiv2t^p H_p,\qquad H_{7p}\equiv3H_p,\qquad
                      H_{11p}\equiv20t^p H_p .                       \tag{3}
$$
For $M=jp$ factor the exponent into $(p-1)/2+p(j-1)/2$, and apply the freshman's dream to the second factor. In the first factor the only available index congruent to $-1\bmod p$ is $p-1$, since its degree is $3(p-1)/2$. This leaves the coefficients of $X^{j-1}$ in $(X^3+t^pX+1)^{(j-1)/2}$, giving (3). The factorial formulas show $v_p(c_{5p})=v_p(c_{11p})=1$ (the respective triples of integer-part valuations in the factorials are $(2,1,0)$ and $(5,3,1)$). The integers $d_p,d_{7p}$ are units by their formula and (3). Thus we may, and now do, replace $H_{5p}$ in $J$ by $H_{5p}-2t^p H_p$ and $H_{11p}$ by $H_{11p}-20t^p H_p$. This gives a globally $p$-integral polynomial $J$ of constant term one with the very same coefficients in (2). The polynomial $K=t B_*$ has $[t]K=1$ and $K\equiv H_p/d_p\bmod p$ globally.

## A residue on the fixed algebraic base

Let $o$ be the branch of $F_2$ above $t=0$ defining the rational Taylor expansion. Its local parameter is $t$. For all sufficiently large $p$,
$$
 [Z^{p+1}] A F_2\equiv
    \operatorname{Res}_{o}\left(
              F_2(t) W(t)\frac{J(t)^{p+1}}{K(t)^{p+2}}\,dt\right)
                                                         \pmod{p^2}. \tag{4}
$$
To see the precision directly, change the residue by $Z=tB/A$ and $dZ=W\,dt/A^2$. The exact expression is $[t^{p+1}]F_2W A^{p+1}B^{-p-2}$. Since $F_2$ vanishes to order six, (2) provides every term of $A$ and $B$ that enters. Both constant terms are one. Replacing these units through $p^2$ and using $K=tB_*$ gives (4). No formal Schwarz differential or logarithmic kernel remains in this algebraic residue. One may alternatively take $[t^{p+1}] F_2 W J^{p+1} B_*^{p^2-p-2}$: the binomial expansion of $B_*^{p^2}$ is one modulo $p^2$ in the required window, since its positive terms start at degree three and fewer than $p$ such factors can contribute.

In particular the residue in (4) is in $p\mathbf Z_p$. Its quotient by $p$ is nonzero modulo $p$ exactly when $N_p(0)$ of the fixed degree-fourteen section is a unit. Indeed (1) of the Mehler formula gives $v_p([Z^{p+1}]AF_2)=2v_p(u_{p+1})-1$, and $v_p((p+1)!)=1$. The equality applies to the original full conductor and the normalized spherical angle. Its full seven-cutoff multiplicative factor at the endpoint is in the degree-fourteen proof.

## The same four coefficients from the first two Frobenius corrections

Put
$$
 Q(X)=\big(f(X)^p-(X^{3p}+t^p X^p+1)\big)/p\in\mathbf Z[t,X],\qquad
 I_{a,b}(t)=[X^{bp-1}]f(X)^{(p-1)/2}Q(X)^a .
$$
For $0\le a\le2$ the polynomials $\sum_{b\ge1} I_{a,b}Y^{b-1}$ have $Y$-degrees at most $3a$, independently of $p$. This follows from $\deg_X Q\le3p-1$ and $\deg_X f^{(p-1)/2}=3(p-1)/2$. They are the coefficient extractions at indices $-1\bmod p$ in the single, untwisted $X$-variable with the original family variable $t$ retained.

For clarity in this calculation we may work up to and including degree $p-4$ in $t$, still below $p$; the extra coefficient is available when dividing a polynomial by $t$. With $I_{0,1}=H_p$ the necessary formulas are
$$
 \begin{aligned}
 H_{5p}&=2p I_{1,2}+p^2 I_{2,5},\\
 H_{7p}&\equiv3H_p+3p(I_{1,1}+2I_{1,4})\pmod{p^2},\\
 H_{11p}&\equiv20p I_{1,2}
                       +10p^2(I_{2,2}+3I_{2,5})\pmod{p^3}.
 \end{aligned}                                                       \tag{5}
$$
The first equality is exact in the truncated ring. Write $m=(j-1)/2$ and expand
$f^{(jp-1)/2}=f^{(p-1)/2}((1+X^{3p}+t^pX^p)+pQ)^m$. In the specified $t$-window one may set $t^p=0$ throughout. At step $a$ the remaining coefficient is
$$
 \binom ma p^a
 [Y^{j-1}](1+Y^3)^{m-a}\sum_b I_{a,b}Y^{b-1}.
$$
Extracting the coefficients for $j=5,7,11$ proves (5). The first and third rows require precision through $p^3$ because their normalizing constants have valuation one. Only the indicated terms are used in (4). The $X$-dimension of these extractions stays bounded. The polynomials in $t$ still vary with $p$.

There is a geometric check on the complementary period at the first precision. Write $K_0=H_p/d_p$ over $\mathbf F_p$. It solves (5) of the Mehler formula, as follows directly from the coefficient ratio in (1) after the common parameter cancellation: when applying the second-order equation to the polynomial the terminating coefficient also kills the next term modulo $p$. At a simple zero $\xi$ of $K_0$ with $4\xi^3+27\ne0$, the double-pole differential $W\,dt/K_0^2$ has residue zero, since $K_0''(\xi)/K_0'(\xi)=W'(\xi)/W(\xi)$. This includes the marked simple zero at $0$. On the smooth locus all zeros are simple: the order of $K_0$ is less than $p$ and the regular second-order equation forbids any multiplicity between $2$ and its degree. At the three singular fibres $4t^3+27=0$, the cubic factors as $(X-b)^2(X+2b)$ with $b\ne0$; expanding $(X-b)^{p-1}(X+2b)^{(p-1)/2}$ after translation gives $H_p=(3b)^{(p-1)/2}\ne0$ there. The coefficient at $X^{p-1}$ is unchanged by translation for a polynomial of degree $<2p-1$ in characteristic $p$. Thus this complementary-period differential has its logarithmic residues only at the fixed singular fibres (with the point at infinity checked by degree).

In (4) the factor $F_2 J^{p+1}/K^{p+2}$ retains the actual section and the higher pole orders. Its poles above supersingular points cannot be discarded by the simple-residue check on $W\,dt/K_0^2$. Nonvanishing of (4) after division by $p$ for infinitely many inert primes would imply the requested infinitude of finite usual primary groups. The four polynomial reductions and their Frobenius corrections compute the specified residue and leave that nonvanishing to be proved.


## 补证：联合Hermite截面的六个完整旧标记Eisenstein项

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# The six marked Eisenstein terms of the joint Hermite section for the curve with coefficient 225

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\omega_3=(-1+\delta)/2$ in the fixed complex embedding, and $y_0=\operatorname{Im}\omega_3>0$. On $E_{225}:y^2=x^3+225$ and $E_1:y^2=x^3+1$ use the differentials $dx/(2y)$. Choose period generators $\Omega_E,\Omega_1=b\Omega_E$ with $b=225^{1/6}>0$. The finite data on $E_{225}$ are the actual 648 points $\mathcal A$ in the orbit of $\Omega_E/90$ under the kernel of the finite character of its arithmetic Hecke character $\psi$. Put $d_*=6b^2$.

On $E_t:Y^2=X^3+tX+1$ write $A,tB$ for the two [period solutions in the joint Hermite formula](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md), normalized by $A(0)=B(0)=1$, and put $Z=tB/A$. The solution $A$ and the series $B$ have powers of $t^3$. That formula fixes $F_2(t)=t^6+\cdots$ by both order-$n$ Hermite angles of the actual spherical section $S=\sigma^{90}P_{225}(x^3)$, with $u_n=S^{(n)}(0)$ in the $E_1$ variable. We identify all of $F_2$ from the 648 old points and one specified cyclic three-isogeny.

For integer $n\ge0$ use the [primitive horizontal coefficients](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md)
$$
 B_n^{E}=\frac{90}{\Omega_E}\,g^n
              L^{(90)}(\bar\psi^{\,2n+1},n+1),\qquad
 g=\frac{\bar\Omega_E}{\Omega_E A_{\Lambda_E}}
   =\frac{\pi}{\Omega_E^2 y_0},\qquad
 A_{\Lambda_E}=|\Omega_E|^2 y_0/\pi .
$$
Here the superscript distinguishes these numbers from the period solution $B$. For $6\mid n$ the finite character and conductor are unchanged and the primitive local factors at all good primes, including the research prime, are present. We prove the exact identities
$$
 \begin{aligned}
 A(t)F_2(t)&=\sum_{6\mid n}\frac{B_n^E}{B_6^E}\,d_*^{6-n} Z^n,\\
 u_n^2&=35^2\,6!\left(\frac{90}{225^{1/3}}\right)^{n-6}
                 n!\frac{B_n^E}{B_6^E}\qquad (6\mid n).
 \end{aligned}                                                        \tag{1}
$$
The initial coefficient satisfies $B_6^E\ne0$. The old-mark description below also computes it by a derivative of a finite algebraic trace.

## Recovering the geometric scale and the sign

For the family in the flat Hodge variable $s$ used in the primitive horizontal formula, set
$$
 U(s)=\frac{1}{91-91^2}\sum_{A'\in\mathcal A'}
        (d\log\Psi_{91}/\omega_s)(A'),\qquad
 \omega_s=e_0+s e_1 .
$$
Here $\Psi_{91}$ is the division polynomial for multiplication by 91 and $\mathcal A'$ is the transported full orbit. The periods of $\omega_s$ at a cycle with initial period $v$ are $v-s\bar v/A_{\Lambda_E}$. The cited formula proves $U(s)=\sum B_n^E s^n$, including its phase and regularization, by the logarithmic differential of this smoothing. It also identifies $B_6^E=\mathcal R^6 U(0)/6!$ with its explicit algebraic derivation $\mathcal R$ on the marked Weierstrass family. Define the sixth-root projection
$$
 T(w)=\tfrac16\sum_{\epsilon^6=1}U(\epsilon w/g)
          =\sum_{6\mid n} B_n^E(w/g)^n .
$$
Let $\mathcal Q(w)$ be the two-angle Mehler series of the joint Hermite formula (3a), so
$$
 u_n^2=C^2(-2h)^n n!\,[w^n]\mathcal Q(w),\qquad
             h=\frac{90\pi}{2y_0\Omega_1^2}.
$$
Its coefficients vanish outside $6\mid n$. The [absolute primitive comparison](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), (1), gives constants $c,d\ne0$ independent of the whole six-divisible index such that $u_n^2=c\,d^n n!B_n^E$. Indeed $H_{225}(n)=6n!B_n^E$ for the conductor generator 90 in these periods. A change of conductor generator multiplies this by a fixed constant times a fixed $n$-th power. The comparison there uses the fixed pullback and scalar of $S(2z)$, which likewise contribute only a fixed constant and a fixed $n$-th power. Therefore, for some constants $a,k\ne0$ one has $\mathcal Q(w)=a T(kw)$ as series.

Both nonzero series in this equality have radius one. Here is the modular argument with the finite levels specified by the constructions. Write $\tau(w)=(\omega_3-\bar\omega_3 w)/(1-w)$. The periods of the flat Hodge vector at $s=w/g$ are $\Omega_E(1-w)$ and $\Omega_E(\omega_3-\bar\omega_3w)$. Hence $U(w/g)$ is a fixed nonzero scalar times $(1-w)^{-1}f_{91}(\tau(w))$, where $f_{91}$ is a weight-one form with full 90-marking. To check regularity at cusps, in the uniformization with periods $1,\tau$ each summand is a constant times the reduced zeta value at $(i\tau+j)/90$. Formula (8) of the primitive horizontal calculation removes its quasiperiod. In the logarithmic derivative of the Jacobi sine product the linear quasiperiod term cancels, leaving the cotangent, bounded Fourier terms and a constant depending on $i/90$. Take $0\le i<90$. For $i=0$ the cotangent is finite because the point has exact order 90. For $0<i<90$ both series from the positive and negative exponents converge with positive powers of $|e^{2\pi i\tau}|$ at the cusp. Changing the cusp only permutes the level coordinates and changes the differential by the weight-one factor.

Every rotation $w\mapsto\epsilon w$ in $T$ is given on the half-plane by a rational fractional-linear transformation fixing $\omega_3$. In fact the matrices for multiplication by a unit of $\mathcal O_K$ on the lattice give the three rotations in $\mu_3$. Multiplication by $\delta$ supplies the factor $-1$. For a representative with lower row $(c_0,d_0)$ one has
$$
 c_0\tau(w)+d_0=(c_0\omega_3+d_0)\frac{1-\epsilon w}{1-w}.
$$
Thus $(1-w)T(w)$ is a finite sum of weight-one slash translates on the intersection of finitely many congruence subgroups. Rational matrices of bounded denominators conjugate principal congruence subgroups to groups containing a principal congruence subgroup of sufficiently divisible level. This proves the needed finite-level statement, including the determinant-three translates. The Mehler construction gives the same description $(1-w)\mathcal Q(w)=\mathrm{const}\cdot f_2(\tau(w))$ for its holomorphic weight-one form. Both are analytic on the open disk. At a rational cusp corresponding to $w_0\ne1$, the Fourier expansion of any nonzero such form has either a nonzero constant or a first strictly positive exponent. In the first case the weight-one factor has a pole as $\tau$ tends vertically to the cusp. In the second case the germ tends to zero faster than every positive power along that approach. A nonzero holomorphic germ across $w_0$ has neither behavior. These facts establish radius exactly one for each nonzero series and so $|k|=1$.

Two specific coefficients determine its sixth power. From the factorization of $P_{225}$ in [the fixed section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md), its top terms are $35X^{14}-1105X^{13}$. In detail the quintic division factor in that factorization has top terms $5X^4+380X^3$; multiplying the head terms in the other six factors gives the displayed coefficients. The equation $x'=2y$, $y^2=x^3+1$ gives $x=z^{-2}-z^4/7+\cdots$, and $\zeta'=-x$ gives $\sigma(z)^{90}=z^{90}(1+3z^6/7+\cdots)$. Consequently
$$
 S(z)=35z^6-1300z^{12}+\cdots,\qquad
 u_6=35\cdot6!,\quad u_{12}=-1300\cdot12!.
$$
The absolute comparison shows that both corresponding primitive central values are nonzero. Their signs are positive. Indeed the unitary inductions from $\bar\psi^{13}$ and $\bar\psi^{25}$ are cuspidal, since their archimedean characters differ from their conjugates. The unitary character for the elliptic curve restricts on rational ideles to the quadratic character of $K$, as follows from the trivial central character of its weight-two newform. This remains its restriction for either odd power. The induced central characters are therefore trivial. These representations are symplectic on $\mathrm{GL}_2$, and their central values are nonnegative by [Lapid and Rallis, Theorem 1 and p. 892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf). The archimedean factors at the critical points are positive. Hence the coefficient ratio $[w^{12}]T/[w^6]T=L^{(90)}(\bar\psi^{25},13)/L^{(90)}(\bar\psi^{13},7)$ is positive. The ratio for $\mathcal Q$ is positive as well: $u_{12},u_6$ are nonzero real numbers and $h^6>0$ because a sixth root of unity times $\Omega_E$ is purely imaginary. It follows that $k^6>0$, and $|k|=1$ now gives $k^6=1$. Thus $\mathcal Q(w)=aT(w)$ identically.

In the Mehler coordinate $w=c_1 Z$ one has $c_1=\pi/(6y_0\Omega_1^2)$, and hence $c_1/g=1/d_*$. The normalization $[Z^6]AF_2=1$ fixes the remaining scalar, giving the first identity of (1). The second follows from the Mehler formula since $(-540)^{n-6}=540^{n-6}$ on these indices. In particular
$$
 [Z^{12}]AF_2=\frac{1859}{3500\cdot3^{15}},\qquad
 \frac{B_{12}^{E}}{B_6^{E}}=\frac{148720}{1701}.
$$
The first cubic coefficients of $A$ and $B$ are $-7/648$ and $-55/1296$. The zero coefficient at $Z^9$ therefore gives $F_2(t)=t^6-(29/162)t^9+O(t^{12})$. These rational numbers use the same differential on the same curve in the two weights.

## The explicit isogeny in the six terms

On $Y^2=X^3+b^4tX+225$ with standard differential let
$$
 R(t)=\sum_{A'\in\mathcal A(t)}
       (d\log\Psi_{91}/\omega_t^E)(A').
$$
The 648 sections are the unique étale lifts of the indicated original points in the local family. Equivalently, every summand is $(2Y\partial_X\Psi_{91}+(3X^2+b^4t)\partial_Y\Psi_{91})/\Psi_{91}$ at its marked point. The function is algebraic on a fixed finite cover of the $t$-line. Its terms are regular along this family at $t=0$ since the marked points and the 91-division divisor have relatively prime orders. The isomorphism $(X,Y)\mapsto(b^2X,b^3Y)$ from $E_t$ pulls $\omega_t^E$ back to $b^{-1}\omega_t$. The periods of $\omega_t^E$ are precisely $A(t)$ times the periods of $e_0+(Z/d_*)e_1$ on the coefficient-225 family. Since scaling the differential in $d\log\Psi/\omega$ scales its value inversely, one gets
$$
               (91-91^2)U(Z/d_*)=A(t)R(t).                            \tag{2}
$$
For $\zeta^3=1$ the substitutions $t\mapsto\zeta t$ satisfy $A(\zeta t)=A(t)$ and $Z(\zeta t)=\zeta Z(t)$. The remaining substitution is algebraic as well. Let $\alpha(0)=0$ be the root of
$$
 3\alpha^4+6t\alpha^2+12\alpha-t^2=0,\qquad
 \ell^6=-27-70\alpha^3-42t\alpha,\quad \ell(0)=\delta,\qquad
 t_-=\frac{-9t-30\alpha^2}{\ell^4}.                                  \tag{3}
$$
The first equation is the 3-division polynomial for $E_t$. The derivative 12 at $(0,0)$ specifies the unramified branch lifting the subgroup $E_1[\delta]$. Its two nonzero elements have $X$-coordinate $\alpha$. The normalized quotient has coefficients $-9t-30\alpha^2$ and $-27-70\alpha^3-42t\alpha$: substituting this pair of points in [Vélu, formulas for the quotient with fixed differential](https://aghitza.github.io/publications/translation-velu.pdf#page=4) subtracts $10(3\alpha^2+t)$ from $t$ and $14(5\alpha^3+3t\alpha+2)$ from 1. Rescaling the quotient coordinates by $\ell^{-2},\ell^{-3}$ gives an isogeny $I_t:E_t\to E_{t_-}$ with $I_t^*\omega_{t_-}=\ell\omega_t$. At zero its differential is $\delta$, so its action there is multiplication by $\delta$.

On a simply connected disk transport cycles and the isogeny. For any initial period $v\in\Lambda_1$ the period identity is
$$
 \ell\left(v A(t)-\frac{\bar v}{6A_{\Lambda_1}}tB(t)\right)
       =\delta v A(t_-)
          -\frac{\bar\delta\bar v}{6A_{\Lambda_1}}t_-B(t_-).
$$
Comparing the two independent periods gives
$$
       A(t_-)=\frac{\ell}{\delta} A(t),\qquad Z(t_-)=-Z(t).           \tag{4}
$$
The marking of $R(t_-)$ is defined by the specified original point at the target. To obtain it by an isogeny from the source, choose on the special fibre a point $A_1$ with $[\delta]A_1=A'$ and transport $A_1$ first. The point belongs to $E[270]$ since $[90\delta]A_1=0$; two such lifts differ by a member of the kernel of $I_t$ after transport. Applying the isogeny to either therefore gives the same prescribed old section. This construction retains the old 3-primary component. On the three rotated families, transporting the target point with its prescribed value at zero similarly fixes its label. All six functions lie in a common finite extension obtained from (3) and the indicated level structures.

Combining (1), (2) and (4) gives
$$
 F_2(t)=\frac{d_*^6}{6(91-91^2)B_6^E}
   \left\{\sum_{\zeta^3=1}R(\zeta t)
             +\frac{\ell}{\delta}\sum_{\zeta^3=1}R(\zeta t_-)\right\}.
                                                                        \tag{5}
$$
The braces can also be divided by their own nonzero $t^6$ coefficient to fix the scalar in (5). Thus the complete algebraic function in the joint Hermite calculation can be built from division polynomials and one cyclic isogeny, without a table of theta coordinates. The two separate Hermite orders are retained through their exact square in (1).

For example modulo a sufficiently large inert prime, let $H_p(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}$. On the isogeny branch the Cartier identity gives $H_p(t_-)=\ell^{1-p}H_p(t)$: apply Cartier to $I^*\omega_{t_-}=\ell\omega_t$ on each geometric fibre and use $C\omega=H_p^{1/p}\omega$. At the marked supersingular point $H_p$ vanishes simply and $\ell(0)^{1-p}=-1$. The [modulo-$p^2$ residue for the original joint digit](../notes/2026-12-09-four-hasse-coefficients-and-one-frobenius-correction-for-the-first-joint-hermite-digit.md), (4), now uses the explicit algebraic function (5), including its order-six vanishing. The coefficient at $p+1$ of $A R$ alone agrees with that of its sixth-root projection in the $Z$ coordinate up to the given scalar. Replacing that projection inside a truncated mod-$p^2$ period formula requires the higher terms appropriate to the vanishing order of the unprojected $R$. Formula (5) keeps the cancellation before truncation. None of these equalities determines the nonvanishing of the divided digit for infinitely many primes.

## 补证：原两位期间的Jacobi多项式与固定Cauchy矩

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md)。以下保留全部证明正文。

# One terminating Jacobi polynomial and three fixed cusp integrals for the two periods of the joint Hermite test

Use the [joint Hermite formula](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) in the algebraic coordinate $t$ of $Y^2=X^3+tX+1$. Define
$$
 D=4t^3+27,\qquad W=27/D,\qquad \mathcal L_\lambda y=(Dy')'+\lambda t y.
$$
The periods $A$ and $K=tB$ are the solutions of $\mathcal L_{7/4}y=0$ with initial data $(1,0)$ and $(0,1)$ for $(y(0),y'(0))$. Their Wronskian is $AK'-A'K=W$. Set $Z=K/A$. The original section $F_2$ vanishes to order six. The first joint coefficient at an inert prime is $[Z^{p+1}]AF_2=[t^{p+1}]F_2W A^{p+1}B^{-p-2}$. We give a global characteristic-zero computation of both periods to its required precision using three fixed integrals with singularities only at the roots of $D$ and at infinity.

For $p>11$, $p\equiv5\bmod6$, put
$$
 d=\begin{cases}(p-1)/4,&p=5\bmod12,\\(p-7)/4,&p=11\bmod12,\end{cases}
 \qquad m=(d-1)/3,\quad \lambda_0=-4d(d+2),\quad e=7/4-\lambda_0 .
$$
Then $d=1\bmod3$, $1\le d<p/4$, and $e=(p^2+6p)/4$ or $(p^2-6p)/4$, respectively. Define the normalized polynomial
$$
 k=t\,{}_2F_1(-m,m+4/3;4/3;-4t^3/27),\qquad
 \gamma=(-1)^m m!/(4/3)_m .
$$
Define three fixed germs with constant terms zero by
$$
 L_*=\int_0^t\frac{s\,ds}{s^3+27/4},\qquad G=\log(D/27),\qquad
 J_*=\int_0^t(L_*\,dG-G\,dL_*).                                      \tag{1}
$$
Write $L=L_*/\gamma^2$ and $c=-1/[24(d+1)]$. We construct polynomials $P,V,P_1$ over $\mathbf Z_{(p)}$ of degrees at most $d$ and $b\in\mathbf Z_{(p)}$ such that in all powers entering the two-digit test
$$
 \begin{aligned}
 K&\equiv k+e(V+ckG),\\
 A&\equiv P+kL+e\{P_1+(V-bk)L-cPG+ckJ_*/\gamma^2\}\pmod{p^2}.
 \end{aligned}                                                        \tag{2}
$$
The terms of orders zero and one in $e$ are the exact solutions and their first parameter derivatives in characteristic zero.

## The complementary solution

The coefficients of a solution to $\mathcal L_\lambda y=0$ starting in degree zero or one satisfy
$$
 a_{n+3}=-\frac{4n(n+2)+\lambda}{27(n+3)(n+2)}a_n .                 \tag{3}
$$
Successive ratios show that $k$ is the degree-$d$ solution with $k'(0)=1$ at $\lambda_0$. At each root $t_i$ of $D$ one has $k(t_i)=\gamma t_i$. Indeed the terminating sum at 1 with parameters $(-m,\beta;\kappa)$ equals $(\kappa-\beta)_m/(\kappa)_m$. Integrating the binomial expansion of $(1-x)^m$ against the beta weight proves this first in its convergence range and then by a polynomial identity after clearing denominators. Take $\beta=m+4/3,\kappa=4/3$. The leading coefficient of $k$ and $\gamma$ are $p$-units: the factors from the rising factorials have numerators at most $6m+1<p$, and the factorial indices are below $p$.

All roots of $k$ are simple in characteristic zero and modulo $p$. The last evaluation excludes the singularities of the equation. At other points a zero of multiplicity at least two contradicts the regular second-order equation, using $\deg k<p$ in characteristic $p$. Define
$$
           \deg P<d,\qquad P\equiv W/k'\pmod{k}.                     \tag{4}
$$
The inverse exists over the $p$-local ring by separability and by the leading coefficient being a unit. The denominator $D$ is invertible modulo $k$. One has $P(0)=1$ and $P(\zeta t)=P(t)$ for every cube root $\zeta$ because $k(\zeta t)=\zeta k(t)$.

The differential $\eta=W\,dt/k^2$ has zero residue at each root of $k$. There the equation gives $k''/k'=W'/W$. Its double-pole term equals that of $-d(P/k)$. At $t_i$ its simple residue is $-t_i/(3k(t_i)^2)=-1/(3\gamma^2 t_i)$, the negative of the residue of $dL$. All three differentials are regular at infinity. Since the projective line has no regular differential,
$$
                         \eta=-d(P/k)-dL.                             \tag{5}
$$
Thus the normalized solution starting in degree zero at $\lambda_0$ is $a=P+kL$: one has $(a/k)'=-W/k^2$, and the threefold symmetry supplies $a'(0)=0$.

There is also a global Cartier identity for the unnormalized Hasse polynomial $H_p=[X^{p-1}](X^3+tX+1)^{(p-1)/2}$:
$
                     C\!\left(\frac{W\,dt}{H_p^2}\right)=W\,dt .
                                                                    \tag{5a}
$
Indeed $H_p/([t]H_p)=k\bmod p$ by (3), or by its multinomial coefficient ratios, including the terminating coefficient. Thus all its zeros on the smooth locus contribute zero residues and at most double poles, removed by Cartier. At $t_i=-3b_i^2$, $2b_i^3=1$, the cubic is $(X-b_i)^2(X+2b_i)$. Translation by $b_i$ gives $H_p(t_i)=(3b_i)^{(p-1)/2}$, since coefficients at $X^{p-1}$ are invariant under translation at this degree less than $2p-1$ in characteristic $p$. As $\operatorname{Res}_{t_i} W\,dt=b_i^2$, the residue before Cartier is $b_i^{3-p}=(b_i^2)^p$, using $b_i^{3(p-1)}=1$. Cartier takes the $p$th root of a logarithmic residue. The right and left sides now have precisely the same simple principal parts and are regular at infinity, proving (5a) on the entire projective line.

## First variation of each solution

Write a dot for differentiation with respect to $\lambda$ at $\lambda_0$, keeping the initial conditions. One has $\mathcal L_{\lambda_0}\dot k=-tk$, and
$$
               \mathcal L_{\lambda_0}(kG)=2D'k'+D''k=24t(tk'+k).
$$
Consequently $\dot k=V+ckG$, where
$$
      \mathcal L_{\lambda_0}V=\frac{t(tk'-dk)}{d+1},
                             \qquad V(0)=V'(0)=0.                    \tag{6}
$$
The term of degree $d+1$ on the right vanishes. Solving the inhomogeneous form of (3) upwards gives a polynomial of degree at most $d$. At the step from $d$ to $d+3$ both the multiplier and the source vanish. Every division up to degree $d$ is by a $p$-unit. The symmetry of $V$ is that of $k$.

For the other solution put $Y=P/k$ and let $R_\lambda$ denote the ratio of the degree-zero to the degree-one normalized solution. The Wronskian is independent of $\lambda$. At $\lambda_0$ this gives
$$
 d\dot R=2\eta(V/k+cG),\qquad
 d(\dot R+2cYG)=r\,dt-2cG\,dL,\qquad r=2WV/k^3+2cY G'.
$$
The residues of $r\,dt$ vanish at all zeros of $k$ in characteristic zero. Indeed continue the normalized solutions with their parameter on a regular disk at such a zero. Their ratio and its parameter derivative are meromorphic there. The logarithm $G$ has a regular branch on the disk and so does $G\,dL$. The displayed identity then gives zero residue, including the terms arising from the motion of the pole. At the other three finite poles the ratio of the residue to $\operatorname{Res}\eta$ is the same number
$$
 b=2V(t_i)/k(t_i)+2cY(t_i)/\operatorname{Res}_{t_i}\eta.
$$
Both differentials transform by $\zeta^2$ under $t\mapsto\zeta t$. Hence the expression is independent of $i$, is rational by Galois invariance and is $p$-integral by the unit evaluations at $t_i$. One has $r=O(t^{-2})$ at infinity. Define $R_1(\infty)=0$ by $dR_1=r\,dt+b\,dL$. The right side has zero residues and poles of order at most three at the simple roots of $k$. Thus partial fractions give $R_1$ with poles of order at most two. In a splitting ring unramified at $p$, the roots are separated by units and the principal parts are integral. Integrating each principal part divides only by 1 or 2. It follows by descent that $R_1$ has $p$-integral coefficients when written with denominator $k^2$. Its symmetry is $R_1(\zeta t)=\zeta^2 R_1(t)$.

Integration of the ratio identity gives $\dot R=R_1-bL-2cYG-2c\int G\,dL$. Its possible integration constant vanishes by this same symmetry. In $\dot a=\dot k(Y+L)+k\dot R$ the two length-two terms combine into $\int (L\,dG-G\,dL)=J_*/\gamma^2$. Therefore
$$
 \dot a=P_1+(V-bk)L-cPG+ckJ_*/\gamma^2,\qquad P_1=VP/k+kR_1 .        \tag{7}
$$
The rational expression $P_1$ is regular even at the zeros of $k$: the solution's parameter derivative is holomorphic on the regular disks above and so are the remaining terms of (7). There are no other finite candidate poles. Since $\deg V\le d,\deg P<d$ and $R_1=O(1/t)$, this is a polynomial of degree at most $d$. Division by the unit leading coefficient of $k$ preserves $p$-integrality.

## The fixed moment matrices underlying all four polynomials

The integer $m$ here equals $\lfloor p/12\rfloor$. The two terminating solutions are related to a Padé approximant for a single fixed integral, and the first variations use one confluent moment matrix as well. Set $\alpha=1/3$, $v=-4t^3/27$ and $y=1/v$. At infinity,
$
 L_*(t)=L_\infty-t^{-1}H(y),\qquad
 H(y)=\sum_{j\ge0}\frac{y^j}{3j+1}=\int_0^1\frac{ds}{1-y s^3}.
$
This follows by differentiating the Laurent series and choosing the integration constant on a fixed sector. The solution $P+kL-L_\infty k/\gamma^2$ is $O(t^{d-1})$. The two local exponents in powers of $t$ at infinity are $d$ and $-d-2$. The recurrence there moves in steps of three and $2d+2$ is not divisible by three, so the two solutions on a sector have convergent expansions in $t^{-3}$ times $t^d,t^{-d-2}$, respectively, without a logarithmic term. The growing coefficient has just been canceled. Thus
$
        P-\frac{k}{\gamma^2 t}H(1/v)=O(t^{-d-2}).
$
Reversing the two degree-at-most-$m$ polynomials in $v$ proves that $\gamma^2 tP/k$ is the type $[m/m]$ Padé approximant to $H(y)$ at $y=0$ with error $O(y^{2m+1})$. Its denominator at zero is nonzero by the degree of $k$.

To make the first-variation matrices explicit, vary a complex parameter $\beta$ near zero and put
$
 J_m^\beta(x)={}_2F_1(-m,m+1+\alpha+\beta;1+\alpha;x)
                =\sum_{i=0}^m a_i(\beta)x^i.
$
These polynomials are normalized by $a_0=1$. They are orthogonal through degree $m-1$ for $x^\alpha(1-x)^\beta\,dx$ on $[0,1]$. Indeed their Rodrigues identity, obtained by the product rule, is
$
 x^\alpha(1-x)^\beta J_m^\beta(x)
   =\frac{1}{(1+\alpha)_m}\frac{d^m}{dx^m}
                         \left(x^{m+\alpha}(1-x)^{m+\beta}\right).
$
For $\beta$ real and close to zero the moment matrices are positive definite. The linear system fixing the coefficients with $a_0=1$ is nonsingular: it is the moment matrix for the positive weight multiplied by $x$, in the columns of degrees one through $m$. Therefore Cramer's rule and its derivative at zero express $a_i(0)$ and $a_i'(0)$ by minors of fixed moment matrices and minors with one differentiated row. After dividing every moment by the common beta integral $\mathrm B(\alpha,\beta+1)$, their entries are $b_{-i-j-1}(\beta)$, using the bilateral sequence
$
 b_j(\beta)=\frac{\mathrm B(\alpha-j,\beta+1)}
                    {\mathrm B(\alpha,\beta+1)}
            =\frac{(-\alpha-\beta)_j}{(1-\alpha)_j},\qquad j\in\mathbf Z. \tag{7a}
$
The gamma quotient, or equivalently the bilateral rising factorial, defines values outside the integration range. In particular $b_j(0)=1/(1-3j)$ for every integer $j$. The differentiated entries are those of the same normalized weight with the factor $\log(1-x)$ and its scalar normalization derivative. All entries and their derivatives at zero are rational by (7a). The Cauchy kernel at negative indices is $1/(3i+3j+4)$.

Put $S_j^\beta=\sum_i a_i(\beta)b_{j-i}(\beta)$ and
$
 A_m^\beta(v)={}_2F_1(-m-\alpha,m+1+\beta;1-\alpha;v).
$
There is an identity of germs at zero
$
     A_m^\beta(v)=(1-v)^{-\beta}
            \sum_{j\ge0}\frac{S_j^\beta}{S_0^\beta}v^j.              \tag{7b}
$
To prove it, take first $\operatorname{Re}j<\alpha$ and integrate $x^{-j-1}$ against the Rodrigues formula. Integrating by parts $m$ times yields
$
 S_j^\beta=\frac{(1+j)_m}{(1+\alpha)_m}
   \frac{\mathrm B(\alpha-j,m+\beta+1)}{\mathrm B(\alpha,\beta+1)}.
$
The ratios of beta integrals give this identity by continuation at all nonnegative integers $j$ as well. Dividing by the value at $j=0$ gives the coefficients of the Gauss series with parameters $(-m-\alpha-\beta,m+1;1-\alpha)$. Euler's transformation gives (7b).

Finally allow the degree parameter $m$ in the normalized two Gauss solutions to vary continuously. Its derivative with respect to $\lambda=-4(3m+1)(3m+3)$ is exactly $c$. For a Gauss function $F(a,b_0;c_0;v)$ at $a+b_0=c_0$, Euler's transformation and symmetry in its first two parameters give
$
                 (\partial_a+\partial_{b_0})F=-F\log(1-v).
$
Hence the degree derivative $-\partial_a+\partial_{b_0}$ acts as $F\log(1-v)+2\partial_{b_0}F$ at this point. Applying it to both normalized solutions gives
$
 \dot k=c\big(kG+2t\,\partial_\beta J_m^\beta(v)|_0\big),\qquad
 \dot a=c\big(aG+2\,\partial_\beta A_m^\beta(v)|_0\big).             \tag{7c}
$
In particular $V=2ct\,\partial_\beta J_m^\beta|_0$. Equations (7a)–(7c) give every required coefficient of the companion derivative from the same two bilateral moment arrays as well. No independent moving collection of supersingular roots has to be specified to compute these four solutions. The finite size $m$ and the index of coefficient extraction in the physical section still depend on $p$.

## The precision in the complete marked coefficient

By (3) every Taylor coefficient up to degree $p-4$ of either solution is a polynomial in $\lambda$ over $\mathbf Z_{(p)}$. Indeed the largest denominator factor $n+3$ used up to that degree is at most $p-4$. Thus substitution of $\lambda_0+e$ has remainder divisible by $p^2$ after the first parameter derivative. The exact first variations above prove (2) throughout this window. For $B=K/t$ at least the powers through $p-5$ remain. The integral germs in (1) are also $p$-integral in this window by integration of regular power series at zero with exponents below $p$.

If the two displayed expressions on the right of (2) are $K_*,A_*$, the full joint coefficient satisfies
$$
 [Z^{p+1}]AF_2\equiv[t^{p+1}] F_2W A_*^{p+1}(K_*/t)^{-p-2}
                                                     \pmod{p^2}.       \tag{8}
$$
Here $F_2$ is the original two-angle section with the old marking and order six; all needed coefficients are covered by the indicated windows. Both $A_*$ and $K_*/t$ have constant term one. The three fixed cusp integrals in (1), together with the four polynomials $k,P,V,P_1$, give the periods in (8). The exponent $-p-2$ still acts on the full corrected series. The absence of logarithmic residues in (5) at moving supersingular zeros does not remove the high-order poles of the complete marked residue. Nonvanishing of its quotient by $p$ for infinitely many inert primes remains open.

## 补证：原单theta角与Jacobi双覆盖上的整两位约化

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md)。以下保留全部证明正文。

# The single marked theta angle and an integral reduction on its Jacobi double cover

Let $S(z)=\sigma(z)^{90}P_{225}(x(z)^3)$ on $E_1$ be the [spherical section with the original 225 marking](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md), $u_n=S^{(n)}(0)$. Its degree is $d_0=90$ and $u_6=35\cdot6!$. Use the [joint-angle coordinates](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) on $Y^2=X^3+tX+1$: $v=-4t^3/27$, $W=(1-v)^{-1}$, $Z=tB/A$, and $dZ/dt=W/A^2$. The purpose here is to retain the original single angle and compute its first divided digit with its correct factorial. All primes below are sufficiently large inert primes of $K=\mathbf Q(\sqrt{-3})$.

## The half-weight function and its factorial

Take the original finite vector $c_l$ of (3) in the joint-angle formula. Let $\tau_0=(-1+\sqrt{-3})/2$, $y_0=\operatorname{Im}\tau_0$, $\Lambda_1=\Omega\mathcal O_K$ and $h=\pi d_0/(2y_0\Omega^2)$. Define $T(\tau)=\sum_l c_l\exp(\pi i\tau l^2/d_0)$. The canonical theta frame gives $S(z)=C\exp(hz^2)\sum_l c_l\exp(\pi i\tau_0l^2/d_0+2\pi i lz/\Omega)$. For a heat parameter $s$ set $w=4hs$, $\tau(w)=(\tau_0-\bar\tau_0 w)/(1-w)$. Then
$$
 \sum_{j\ge0}\frac{u_{2j}}{j!}s^j
       = C(1-w)^{-1/2} T(\tau(w)).                                  \tag{1}
$$
Indeed applying $\exp(s\partial_z^2)$ to $\exp(hz^2+az)$ and evaluating at $z=0$ gives $(1-4hs)^{-1/2}\exp(sa^2/(1-4hs))$, by the heat equation with this initial condition. For $a=2\pi i l/\Omega$ the new quadratic exponential gives exactly the stated argument $\tau(w)$. Each coefficient of the lattice sum converges by Gaussian decay. Thus (1) uses $j!$, with the even derivative on the left of order $2j$.

In the fixed family $w=c_1Z$, $c_1=\pi/(6y_0\Omega^2)$, so $4h/c_1=1080$. There is a fixed algebraic function $f(v)$, on a finite marked cover, regular at its prescribed branch of zero and with $f(0)=1$, such that
$$
 u_{2j}=4200\cdot1080^{\,j-3}\,j!\,[Z^j]\,
                      A(t)^{1/2}\,t^3 f(v).                          \tag{2}
$$
For clarity, $T(\tau)$ is the finite linear combination of rational-characteristic unary theta constants from the true original congruence classes $l\bmod90$. Their weight is $1/2$ with a finite multiplier, by the theta transformation formula or Poisson summation on those classes. The ratio to the Dedekind eta function is a meromorphic modular function on a fixed finite level. Factoring out $A(t)^{1/2}$ from the right side of (1) on this family leaves a constant multiple of
$$
 (1-v)^{1/24}T(\tau(t))/\eta_{\rm D}(\tau(t)).
$$
This follows by taking the square root of the period and modular discriminant identity used for weight one in the joint-angle source, choosing the branches at zero. This function is algebraic over $\mathbf C(t)$ and regular over the smooth open locus after the finite old level, multiplier and discriminant roots are adjoined. The finite markings are étale on this locus. The coefficients of (1) occur only for $3\mid j$, since $S$ has its sixfold symmetry, and the first is $j=3$. As $Z=t$ times a unit series in $t^3$ and $A$ is a unit series in $t^3$, the remaining function has the form $t^3 f(v)$ up to scalar. Its leading coefficient fixes this scalar using $u_6/3!=4200$. Formula (2) determines rational Taylor coefficients of $f$ and its algebraicity descends to $\mathbf Q(v)$ by linear dependence; one may still work on the finite old cover. On its normalization ramification away from $v=0,1,\infty$ is unnecessary: in the smooth $t$ family the old theta levels are étale and the required nonconstant root comes from the invertible discriminant. In assertions about meromorphic forms it also suffices to include any fixed ramification or poles in a single fixed exceptional divisor. The half-power of $A$ in (2) is retained throughout.

## One integral double cover for the first divided digit

Put $j=(p+1)/2$, $M=(p-5)/6$, so $j=3(M+1)$. The change of residue gives
$$
 [Z^j]\sqrt A\,t^3f(v)
       =[t^j]t^3 f(v)W A^{p/2}B^{-(p+3)/2}.                         \tag{3}
$$
Both the exponent $p/2$ and $j!$ in (2) are important. The spherical endpoint gives $N_p(0)\equiv u_{p+1}/(p+1)!\bmod p$. In particular the coefficient in (3) is divisible by $p$ and its quotient by $p$ is tested below.

Use $m=\lfloor p/12\rfloor$, $d=3m+1$, $\lambda_0=-4d(d+2)$, $e=7/4-\lambda_0$ and $c=-1/[24(d+1)]$. Thus $M=2m$ or $2m+1$. Use the [Jacobi and confluent Cauchy calculation](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md) for these parameters. In particular
$$
 J(v)=J_m^0(v),\qquad J_m^\beta(v)={}_2F_1(-m,m+4/3+\beta;4/3;v),
 \qquad b(v)=J(v)+2ec\,\partial_\beta J_m^\beta(v)|_0 .
$$
The polynomial $b$ has degree $m$, $b(0)=1$. Its reduction $J\bmod p$ is separable with roots away from 0 and 1. Write $a(v)$ for the normalized complementary solution at $\lambda_0$. In the notation (4)–(5) of that source $a=P+tJ L$, or explicitly
$$
 a(v)=P(v)-\frac{vJ(v)}{\gamma^2}\sum_{j'\ge0}\frac{v^{j'}}{3j'+2},
       \qquad \gamma=(-1)^m m!/(4/3)_m ,
$$
viewing the invariant polynomial $P(t)$ as a polynomial in $v$. Put
$$
 Q(v)=1+\frac p2\left[\log(a/J)\right]_{\le M}
            -\frac{3ec}{2}\left[\log(1-v)\right]_{\le M}.            \tag{4}
$$
These are Taylor truncations at zero. All coefficients needed are $p$-integral by the coefficient recurrence for the two periods; integration and logarithmic denominators in this range are below $p$. They can alternatively be obtained from the two fixed bilateral Cauchy arrays (7a)–(7c) of the Jacobi calculation.

Let $v=w^6$, take the smooth branch $Y(0)=1$ of $Y^2=b(w^6)$ and pull the original branch of $f$ back to this cover. For a differential in the variable $w$ write $[w^n]\omega$ for the coefficient after division by $dw$. Define
$$
 \Omega_p=\frac{w^4 f(v)\,Q(v)}{(1-v)Y^3}\,dw,\qquad
 C_p=4200\cdot1080^{j-3}j!\,(-4/27)^M .
$$
The full original congruence is
$$
 \begin{aligned}
 [w^{p-1}]\Omega_p&\equiv0\bmod p,\\
 N_p(0)&\equiv- C_p\,\frac{[w^{p-1}]\Omega_p}{p}\pmod p .
 \end{aligned}                                                       \tag{5}
$$
All sufficiently large primes here have $C_p$ a unit. Indeed in (3) the factor $A^{p/2}B^{-(p+3)/2}$ is $B^{-3/2}(A/B)^{p/2}$. In the required window (2), (7c) of the Jacobi calculation give $B=b+ecJ\log(1-v)\bmod p^2$, and $A/B\equiv a/J\bmod p$. Since $(A/B)(0)=1$, its $p/2$ power agrees with $1+(p/2)\log(a/J)$ through the window modulo $p^2$. Expanding the remaining $-3/2$ power gives exactly $b^{-3/2}Q$. The conversion from $[t^j]t^3$ to $[v^M]$ multiplies by $(-4/27)^M$. Finally $p-1=6M+4$, while $(p+1)!/p\equiv-1\bmod p$. This proves (5) including its sign. The polynomial in (4) contains the complementary period as well as the variation of the Jacobi denominator.

## Removing every moving pole and retaining the exact part

All the interpolation in the following calculation is over the $p$-local integers. Define $U$ by
$$
             \deg U<m,\qquad U=-\frac{Q}{3v(1-v)b'}\pmod b,          \tag{6}
$$
where primes on functions of $v$ denote $d/dv$. The inverse exists since the leading coefficient of $b$ is a unit and its reduction has simple roots away from 0 and 1. Set
$$
 L_m=\frac{Q+3v(1-v)Ub'}{(1-v)b}-5U-6vU',
                 \qquad M_m=-6vU.                                    \tag{7}
$$
The polynomial in the first numerator is divisible by $b$. Its degree is at most $2m+1$, so after division the only finite candidate pole of $L_m$ is the fixed simple pole at $v=1$, and its growth at infinity is $O(v^m)$. The polynomial $M_m$ also has degree at most $m$. An exact identity of meromorphic differentials on the characteristic-zero cover, with integral expansions at the marked branch, is
$$
 \Omega_p=d\left(\frac{w^5f(v)U(v)}Y\right)
              +\frac{w^4}{Y}\big(f(v)L_m(v)+f'(v)M_m(v)\big)\,dw.    \tag{8}
$$
Indeed use $Y'=3w^5 b'(v)/Y$ in the $w$ derivative. The cubic-denominator terms have numerator $Q/(1-v)+3vUb'$ after extracting $w^4 f$. The rest of the derivative gives the last two terms of $L_m$ and the term $M_m f'$. Thus on the double cover all poles from the zeros of the Jacobi polynomial have been removed from the second differential in (8): at a simple zero $dw/Y$ is regular. This is an integral subtraction in the actual marked coordinate. The fixed poles or ramifications of the old function and the points at infinity are retained.

In the special fibre the nontrivial deck involution in $Y$ negates this differential. At any of the moving simple branch points the unreduced cubic-denominator form has at most a second-order pole and its Laurent series in $Y$ has even exponents times $dY$. Hence its residue is zero and Cartier removes its pole. At $w=0$ on the stated branch the value of Cartier is zero by the first line of (5). The divided digit in that equation is a further piece of information. Concretely (8) gives
$$
 \frac{[w^{p-1}]\Omega_p}{p}=
 [v^M]\frac{fU}{\sqrt b}
 +\frac1p[v^M]\frac{fL_m+f'M_m}{\sqrt b}.                           \tag{9}
$$
The last numerator is divisible by $p$ by (5) and exact differentiation. The first term is necessary because $[w^{p-1}]d(w^5 fU/Y)=p[w^p](w^5fU/Y)$. In particular, dropping exact differentials after the division by $p$ changes the native test.

The numerator of the second form in (8) lies in the span of two fixed functions $f,f'$ with polynomial degrees at most $m$ and the single fixed possible additional pole at 1. The cover $Y^2=b(w^6)$ and the two numerator polynomials depend on $p$. For example monomials $w^4v^j\,dw/Y$ at infinity have order determined by $w^{6j+4-3m}dw$ before adjoining the fixed old cover. Thus the computation has both a regular part and possible contributions at fixed poles and infinity. Formula (9) supplies the whole divided value at the original point; a proof that it is nonzero for infinitely many inert primes is still required.