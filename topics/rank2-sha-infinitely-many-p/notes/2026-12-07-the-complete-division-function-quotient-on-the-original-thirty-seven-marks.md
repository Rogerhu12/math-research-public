# The complete division-function quotient on the original thirty-seven torsion marks

Use $E:y^2=x^3+1$, $\eta=dx/(2y)$, $D=d/\eta$, $\delta=\sqrt{-3}$, $R=(0,1)$, and $H=E^{\rm col}_{1,1}$ in the normalization of [Bannai–Furusho–Kobayashi, Theorem 1.2, §5 (18) and Definition 5.1](https://arxiv.org/abs/0807.4007). From [the native quadratic coefficient at conductor $2\delta\,37$](https://github.com/Rogerhu12/math-research-public/commit/f4601144d903fe7fea7553a55c66c9c49cd05cc3) retain $d=222$, the actual primitive $T\in E[d]$, and
$$
 \gamma_T=D\psi_d(T)/d,\quad
 \xi_T=\gamma_T^2/x_T^{d^2},\quad
 f_d(P)=\psi_d(P)^2/x(P)^{d^2},\quad
 \Xi_T(Z)=f_d(Z+T)/f_d(Z).
$$
The point $T$ has nonzero primitive $37$-component and $x_T\ne0$. We use a good $p>3$, $p\nmid d$. The original characteristic-$p$ application to the quadratic coefficient has the additional restrictions made in the cited note.

## One identity of Coleman functions

For every such $T$, as functions wherever the displayed evaluations are regular, with continuation across removable singularities,
$$
 \frac1{d^2}\log_p\Xi_T(Z)
  =H(Z+T+R)+H(Z+T-R)-H(Z+R)-H(Z-R) .                             \tag{1}
$$
Equivalently the right hand side is
$$
 H([\delta](Z+T))-H(Z+T)-H([\delta]Z)+H(Z).
$$
In particular at the removable point $Z=O$,
$$
 \frac1{d^2}\log_p\xi_T
   =H(T+R)+H(T-R)-2H(R)
   =H([\delta]T)-H(T)+\log_p\delta .                              \tag{2}
$$
Both sides of (1) retain the full marked germs.

Indeed write $\theta_X(z)$ for the translated reduced theta in BFK (18), with linear term one for $\theta_O$. The squares of
$$
 \psi_d(X+z),\qquad \frac{\theta_{dX}(dz)}{\theta_X(z)^{d^2}}
$$
agree, for any tame torsion lift $X$. The translated exponential factors cancel since $d$ is a rational integer. For the remaining unshifted quotient, the quadratic exponential between the reduced theta and sigma cancels as well; the sigma quotient gives the division function up to its normalization sign, fixed by the leading term at the origin. Changing the lattice lifts changes the corresponding root of unity, which has zero logarithm. In particular for $X=T$, $\theta_{dT}(dz)=\pm\theta_O(dz)$ and $\gamma_T=\pm\theta_T(0)^{-d^2}$ with the matching lifts. The algebraicity of the series and the precise interpretation on the residue discs are BFK §5.1. The second limit formula gives the global logarithmic identity
$$
 \frac1{d^2}\log_p f_d(P)=2H(P)-\log_p x(P)-\frac2{d^2}H([d]P)
                    +\frac{1-d^{-2}}6\log_p\Delta,\qquad\Delta=-432.
$$
In the difference for $P=Z+T$ and $P=Z$, the $[d]P$ terms agree literally. The [normalized two-translation formula](2026-12-07-the-two-cubic-translates-of-the-fixed-coleman-dilogarithm.md) gives $2H(P)-\log_p x(P)=H(P+R)+H(P-R)-(2/3)\log_p2$. This proves (1) with all constants canceled. Summing $H$ over $E[\delta]$ gives the equivalent form by its distribution relation. At $O$, $f_d$ has leading term $d^2z^2$ and $f_d(T+z)$ has leading term $d^2\xi_T z^2$. Also $2H(R)=-\log_p\delta$, giving (2).

## The primitive three-torsion pair

Write $T_\pm=Q\pm R$ with the dyadic and $37$-components of $Q$ unchanged, and $t=(1-y_Q)/2$. With compatible tame torsion lifts the two actual values are
$$
 \begin{aligned}
 d^{-2}\log_p\xi_{T_+}&=H(\delta Q)-H(Q)+\log_p\delta+\tfrac13\log_p(1-t),\\
 d^{-2}\log_p\xi_{T_-}&=H(\delta Q)-H(Q)+\log_p\delta+\tfrac13\log_p t .
 \end{aligned}                                                       \tag{3}
$$
Here $[\delta]T_+=[\delta]T_-$ and $H(Q+R)-H(Q)=-(1/3)\log_p(1-t)$, $H(Q-R)-H(Q)=-(1/3)\log_p t$. Thus the ratio alone has logarithm $d^2\log_p((1-t)/t)/3$. The two original weights in the quadratic coefficient involve $a_{T_\pm}\sigma(x_{T_\pm})$, in addition to opposite signs at $R$ and $-R$. For example put $A=a_Q+y_Q/x_Q$, $B=1/x_Q$, $X'=\sigma(x_Q)$ and $Y'=\sigma(y_Q)$ for the chosen arithmetic Frobenius on the mark field. The two weight factors are
$$
 (A-B)\,2(1-Y')/(X')^2,\qquad (A+B)\,2(1+Y')/(X')^2 .
$$
Their difference is $-4(AY'+B)/(X')^2$. Hence the common $H(\delta Q)-H(Q)$ term cannot be dropped simply by the opposite signs in the primitive three-component. When (3) is applied after $\sigma$, $Q$ is replaced by $\sigma Q$ inside its Coleman values and $R$ stays rational; the possible sign change of $\delta$ has no effect on the even function $H$ or its logarithm.

## The valuations above two

Each of these fixed $\xi_T$ is a unit at every prime above $2$. Take $\alpha^3=2$ and use the good model $Y^2+Y=X^3$ with $x=\alpha^2X$, $y=2Y+1$. Its invariant form satisfies $\eta=\alpha^{-1}\eta'$. For the normalized division functions on the two models $\psi_d=\alpha^{d^2-1}\psi'_d$ up to the harmless common sign. It follows that
$$
 \xi_T=(D'\psi'_d(T)/d)^2/X_T^{d^2}.
$$
The point reduces to a finite point with order divisible by $37$, since its prime-to-two part includes its primitive $37$-component. The points $X=0$ have order three, so $X_T$ is a unit. Define $\phi'_d=X(\,[d]P)\psi'_d(P)^2$. Expansion at $T$ in the invariant parameter and the division polynomial recursion give
$$
 (D'\psi'_d(T)/d)^2=\phi'_d(T)=-\psi'_{221}(T)\psi'_{223}(T).
$$
Both division polynomials have odd index coprime to $37$, thus define the prime-to-two division loci on the good model. Neither can vanish at the reduction of $T$. This proves the valuation assertion, including the effect of the original nonminimal model at $2$.

For all but finitely many $p$ the same fixed algebraic numbers are $p$-adic units. Then $2$ is multiplicatively independent modulo torsion of the subgroup generated by them, by its valuation above $2$. The corresponding statement for their $p$-adic logarithms over algebraic coefficients follows by Baker–Brumer, on choosing a rational basis of the logarithms of the units. Consequently the isolated fixed logarithms in (2) cannot give a nonzero algebraic multiple of $\log_p2$ by a characteristic-zero linear identity. This leaves the residue of the complete marked expression and the other vertical coefficients open.

## Eliminating the elliptic dilogarithm at the remaining order-74 marks

For the [surviving native marked sum](2026-12-07-the-surviving-linear-lame-term-as-one-fixed-elliptic-dilogarithm-sum.md) write $J=E^{\rm col}_{2,1}$. Use tangential value zero at $O$ for the two Coleman primitives
$$
 dL_r=-\tfrac13\log_p((y-1)/(y+1))\eta,\qquad
 dL_x=\log_p(x/2^{2/3})\eta.
$$
They obey
$$
 J(P+R)-J(P-R)=L_r(P),\qquad
 \delta^{-1}J([\delta]P)-3J(P)=L_x(P).
$$
For the first equality differentiate and use (3) of the two-cubic-translate calculation; both values at the tangential origin are zero because $J(R)=J(-R)=0$. For the second use $DJ=-H$ and $H(\delta P)=3H(P)-\log_p x(P)+(2/3)\log_p2$ from the exact distribution and symmetric translate. The tangential constants again agree. Also $\delta^{-1}J(\delta P)-J(P)=J(P+R)+J(P-R)$ by the BFK distribution of $J$.

For each remaining $Q$ write $w_{Q+R}=w_Q^+$, so $w_{Q-R}=-w_Q^+$ in the true residue character. Oddness of $J$ and the marked abscissa formula give
$$
 \sum_T w_T x_T J(-T)
 =-2\sum_Q\frac{w_Q^+}{x_Q^2}
 \Big\{L_r(Q)-y_Q\big[\delta^{-1}J(\delta Q)-J(Q)\big]\Big\}.     \tag{4}
$$
All $Q$ now have annihilator dividing $74$ and nontrivial $37$-part. Choose $h$ with $\delta^h\equiv1\bmod 74\mathcal O_K$. On this set the previous identity has the finite inverse
$$
 J(Q)=-\frac{1}{3(1-(3\delta)^{-h})}
       \sum_{k=0}^{h-1}(3\delta)^{-k}L_x([\delta^k]Q).              \tag{5}
$$
Applying the same formula at $\delta Q$ disposes of both $J$ terms in (4). Equations (4)–(5) retain every original $x_T,w_T$ factor. At these torsion endpoints changing the constant in the integrand defining $L_x$ does not change its value, since the integral of $\eta$ is the elliptic logarithm and vanishes on torsion. The formulas still use logarithmic Coleman integrals of length two; they do not replace them by values of their logarithmic integrands.