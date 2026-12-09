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
