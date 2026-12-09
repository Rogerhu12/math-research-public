# R624. Signed angular resolvents and the true northern Jost core

**已证明。** At the R607 lock the retained northern endpoint reference has a strictly negative true-Jost-to-plane correction on the complete space of both signed angular orders $|j|\ge355$, including every cross term. In its natural $|j|^{1/6}$ form norm, on the common optical collar $0<s_e\le .0000038249$, the negative margin is greater than **.1598**. This is the endpoint reference $p_0'$ defined below, not the whole regular potential or the complete matching operator.

The proof also identifies the exact Bessel root symbol for any real Lipschitz angular coefficient, with a complete operator remainder. It uses the signed angular derivative on the original foot. No independent positivity assumption is made for the two angular signs.

## 1. Complete angular root operator

Use normalized measure $du/(2\pi)$ on one fixed true foot. Let $P$ be any Fourier projection supported on $|j|\ge J>0$, put
$$
K=P(-i\partial_u)P,\qquad D=|K|,\qquad T_C=PM_CP,
\qquad C\in W^{1,\infty}(\mathbb S^1;\mathbb R).
$$
All operators below act on $P L^2$. In particular $[K,T_C]=-iPM_{C'}P$ as a bounded commutator. Its norm is at most $L=\|C'\|_\infty$, with the compression boundary included.

Set $\nu=1/6$ and
$$
a(x)=\sqrt{\pi x/2}\,H^{(1)}_{1/3}(x)
             e^{-i(x-5\pi/12)},\qquad
C_B=\frac{3\Gamma(2/3)^2}{2^{2/3}\pi}.
$$
For a fixed foot sign $\sigma\in\{-1,1\}$, let $A_s$ have entry $a(3|j|s)$ if $\sigma\,\operatorname{sgn}j=1$, and its complex conjugate otherwise. Then
$$
\mathcal K_C=\int_0^\infty s^{-2/3}
       (A_s^*T_CA_s-T_C)\,ds
 =-C_B(3D)^{-1/6}T_C(3D)^{-1/6}+E_C,
$$
where
$$
\boxed{\quad
 \|D^{1/6}E_CD^{1/6}\|<.86\,L/J,\qquad
 \|E_C\|<.86\,LJ^{-4/3}.
 \quad}                                                    \tag{1}
$$
When $L=0$ the remainder is exactly zero. The bounds apply equally to a finite mask and the whole infinite high space. The whole principal term is negative if $C$ is positive; its off-diagonal angular entries are retained.

For the finite-interval Jost amplitude on the same foot, with
$\kappa=3|j|/\Omega\ge1$ and $\theta=\Omega s_e\le1/2$, the uniform comparison is
$$
\boxed{\quad
 |a_{\kappa,\rho}(s_e)-a_{\mathrm B,\rho}(3|j|s_e)|
 \le \frac{53}{144\kappa}
       +\min\!\left(\frac{\theta^2}{6},
                    \frac{5\theta}{144\kappa}\right)
 <\frac{.386}{\kappa}.
 \quad}                                                    \tag{2}
$$
Here $\rho=\sigma\,\operatorname{sgn}j$. At the north, inward time reverses $\rho$; every assertion is invariant under that conjugation.

## 2. One common resolvent law for both signs

Let $Y$ and $T$ be independent, with laws
$\operatorname{Gamma}(5/6,1)$ and $\operatorname{Beta}(1/6,5/6)$, respectively. Directly from the Euler integral,
$$
 a(x)=\mathbb E_Y(1+iY/(2x))^{-1/6},\qquad
 (1+z)^{-\nu}=\mathbb E_T(1+zT)^{-1}.                       \tag{3}
$$
For the second identity, expand at $z=0$, use
$\mathbb E T^n=(\nu)_n/n!$, and continue analytically off the negative real cut. For the first, the integral is
$(-2ix)^{5/6}U(5/6,5/3,-2ix)$. The standard $U$–$K_{1/3}$ identity and the continuation of $K_{1/3}(-ix)$ to $H^{(1)}_{1/3}(x)$ give exactly the phase displayed above. Start with $\Re(-2ix)>0$ and take the continuous boundary value; the gamma-integral expression is dominated there and on the positive real $x$ axis. This fixes the normalization and the slow phase $-\pi/12$. [NIST DLMF 13.4.4](https://dlmf.nist.gov/13.4.E4), [13.6.10](https://dlmf.nist.gov/13.6.E10), [10.27.8](https://dlmf.nist.gov/10.27.E8).

With $b=YT/6$ and $\beta=b/s$, (3) becomes the single signed formula
$$
 A_s=\mathbb E R_{\sigma\beta},\qquad
 R_{\sigma\beta}=K(K+i\sigma\beta)^{-1}.                    \tag{4}
$$
Thus $\|A_s\|\le1$. For a scalar amplitude, integration of the derivative of $(1+it)^{-\nu}$ along the vertical segment also gives
$|a(x)-1|\le5/(72x)$. Near zero the amplitude is bounded. These estimates make the defining integral for $\mathcal K_C$ a norm-convergent integral.

The sign of $K$ in (4) is essential: it produces exactly the original temporal sign on each spatial group. The same positive random variable $\beta$ acts on both groups. No terms between positive and negative $j$ are discarded.

## 3. Exact Mellin coefficient

Nicholson's integral gives, for $x>0$,
$$
 |a(x)|^2=\frac{4x}{\pi}\int_0^\infty
       K_0(2x\sinh t)\cosh(2t/3)\,dt.
$$
Replacing the last factor by $\cosh t$ gives the order-$1/2$ expression, which is exactly one. Consequently $0<|a(x)|^2<1$. Since the difference of the two integrands is nonnegative, Tonelli's theorem applies without subtracting two divergent integrals. The Mellin integral of $K_0$ gives
$$
\int_0^\infty x^{1/3}K_0(2x\sinh t)\,dx
 =\frac{\Gamma(2/3)^2}{4(\sinh t)^{4/3}}.
$$
Finally
$$
\frac{\cosh t-\cosh(2t/3)}{(\sinh t)^{4/3}}
 =3\frac{d}{dt}\frac{\cosh(t/3)-1}{(\sinh t)^{1/3}}.
$$
The last quotient tends to zero at zero and to $2^{-2/3}$ at infinity. Therefore
$$
 \int_0^\infty x^{-2/3}(|a(x)|^2-1)\,dx=-C_B.              \tag{5}
$$
References: [NIST DLMF 10.9.30](https://dlmf.nist.gov/10.9.E30) and [10.43.19](https://dlmf.nist.gov/10.43.E19). These formulas concern the conventional Bessel functions; the scaling to the present angular operator was performed explicitly.

Log-convexity of the gamma integral between $1/2$ and $1$ gives
$\Gamma(2/3)\le\pi^{1/3}$, and hence $C_B<1.3$. No decimal approximation of a special function enters the error constants.

## 4. The complete weighted commutator

First replace $A_s^*T_CA_s$ by
$\tfrac12(T_CA_s^*A_s+A_s^*A_sT_C)$. Their difference is
$$
 \tfrac12\{A_s^*[T_C,A_s]+[A_s^*,T_C]A_s\}.                 \tag{6}
$$
Formula (4) and the bounded commutator with signed $K$ give
$$
 \|D^{1/6}[T_C,R_{\sigma\beta}]D^{1/6}\|
 \le L\beta\,\sup_{d\ge J}\frac{d^{1/3}}{d^2+\beta^2}.
$$
Because $A_s$ commutes with $D$, the weighted norm of (6) is bounded by the same right side after expectation. Integrating with $\beta=b/s$ yields
$$
 \int_0^\infty s^{-2/3}
  \|D^{1/6}[T_C,A_s]D^{1/6}\|\,ds
 \le \frac{L}{J}\,\mathbb E b^{1/3}
 \int_0^\infty t^{-1/3}
       \sup_{y\ge1}\frac{y^{1/3}}{y^2+t^2}\,dt.             \tag{7}
$$
The supremum is at $y=1$ for $t\le\sqrt5$ and at
$y=t/\sqrt5$ otherwise. The first part of the integral is at most
$\pi/\sqrt3$; the second is exactly $5^{1/3}/6$. Jensen's inequality gives
$\mathbb E b^{1/3}\le(\mathbb Eb)^{1/3}=5^{1/3}/6$.
Thus the constant in (7) is below .599.

After (6), equation (5) gives the exact anticommutator
$-\tfrac12C_B\{T_C,(3D)^{-1/3}\}$. To put this into a manifestly signed congruence, set $\gamma=1/6$. The elementary fractional-power integral for $K^2$ proves
$$
 \|[D^\gamma,T_C]D^{-\gamma}\|
 \le \frac{17}{60}\frac{L}{J}.                            \tag{8}
$$
Here are the full estimates for (8), including the spatial-sign interaction. Put $R_t=(K^2+t)^{-1}$. The commutator
$[K^2,T_C]=K[K,T_C]+[K,T_C]K$ gives a bound
$$
 \frac{2\sin(\pi\gamma/2)}{\pi}J^{-\gamma}L
 \int_0^\infty t^{\gamma/2}\|KR_t\|\|R_t\|\,dt.
$$
For $t\le J^2$ use $\|KR_t\|\le J/(J^2+t)$; for $t\ge J^2$ use
$\|KR_t\|\le1/(2\sqrt t)$. Always $\|R_t\|\le1/(J^2+t)$.
After $t=J^2z$, the two integrals are at most $1/2$ and
$1/(1-\gamma)$. The prefactor
$2\sin(\pi\gamma/2)/\pi\le\gamma$ yields
$\gamma[1/2+1/(1-\gamma)]=17/60$.

If $g=(3D)^{-\gamma}$, then
$$
 \tfrac12\{T_C,g^2\}-gT_Cg=\tfrac12[[T_C,g],g].
$$
After the two $D^\gamma$ weights its norm is at most
$3^{-1/3}(17/60)L/J$. Multiplication by $C_B$ costs less than .256.
The sum with (7) is less than .86, proving the first estimate in (1).
Multiplication on both sides by $D^{-1/6}$ proves the second.
For example the rational majorant
$$
\left(\frac{22/7}{1.73}+\frac{1.71}{6}\right)\frac{1.71}{6}
+\frac{1.3}{1.44}\frac{17}{60}
<.854766<.86
$$
uses only $\pi<22/7$, $\sqrt3>1.73$, $5^{1/3}<1.71$ and
$3^{1/3}>1.44$.

All commutator identities may first be proved on finite Fourier vectors and finite compressions. Their displayed uniform bounds extend them by closure. This also justifies the weighted integral and the infinite-mask limit.

## 5. Uniform comparison to the actual finite-interval amplitude

Use the actual beta representation from the [equal-foot dictionary](../notes/2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md):
$v\sim\operatorname{Beta}(\kappa+\nu,1-\nu)$ and
$$
 a_{\kappa,\rho}
 =\mathbb E\left[\frac{1+v}{2}
       +i\rho\frac{1-v}{2}\cot\theta\right]^{-\nu}.
$$
Let $a_0=\kappa+\nu$, $Y=a_0(-\log v)$, $t=Y/a_0$ and
$q(t)=(1-e^{-t})/t$. In the gamma law of (3), the actual density is tilted by
$w=q(t)^{-\nu}$ and normalized by $Z=\mathbb Ew$. Since
$e^{-t/2}\le q(t)\le1$,
$$
 1\le w\le e^{\nu t/2},\qquad
 0\le Z-1\le\frac1{12\kappa+1}.                           \tag{9}
$$
The last inequality follows by the gamma exponential moment and
$(1-z)^{-5/6}\le(1-z)^{-1}$.

Write
$$
 d_0=(1+e^{-t})/2,\quad \zeta=Y/(2\kappa\theta),\quad
 r=r_\kappa r_\theta,\quad
 r_\kappa=\frac{\kappa}{a_0}
       \frac{\tanh(t/2)}{t/2},\quad r_\theta=\theta\cot\theta.
$$
Both factors of $r$ lie in $(0,1]$. The true integrand is
$d_0^{-\nu}(1+i\rho r\zeta)^{-\nu}$ and the Bessel integrand is
$(1+i\rho\zeta)^{-\nu}$.

The change of probability density costs at most
$2\,2^\nu(Z-1)<3/(16\kappa)$. The expectation of $d_0^{-\nu}-1$ is below
$1/(12\kappa)$. For $F_r=(1+i\rho r\zeta)^{-\nu}$,
$|\partial_rF_r|\le\nu/r$. Since
$\tanh x\ge x/(1+x)$, the $r_\kappa$ change costs at most
$$
 \nu\log(1+\nu/\kappa)+\nu\,\mathbb Et/2
 \le\frac1{36\kappa}+\frac5{72\kappa}.
$$
For the remaining factor, $\theta\cot\theta\ge\cos\theta\ge1-\theta^2/2$.
The logarithmic estimate costs at most $\theta^2/6$. Alternatively,
$|\partial_rF_r|\le\nu|\zeta|$ costs at most
$\nu\,\mathbb E|\zeta|\theta^2/2=5\theta/(144\kappa)$.
Adding these four charges proves (2), because
$3/16+1/12+1/36+5/72=53/144$.
This estimate remains uniform down to the singular endpoint.

## 6. A finite-core signed criterion, with all angular cross terms

Suppose $C\ge c>0$ and $0<s\le s_0$. The following argument also applies when $C=C_s(u)$ varies measurably with $s$, provided the same $c$, $C_{\max}$ and $L$ bound every slice.

Positivity of $T_C$ and Jensen's quadratic inequality imply
$A_s^*T_CA_s\le\mathbb E R_{\sigma\beta}^*T_CR_{\sigma\beta}$.
The exact resolvent identity is
$$
 R_{\sigma\beta}^*T_CR_{\sigma\beta}-T_C
 =-(K-i\sigma\beta)^{-1}
    \{\beta^2T_C+i\sigma\beta[K,T_C]\}
   (K+i\sigma\beta)^{-1}.
$$
Consequently its expectation is bounded above by
$$
 -c\,\mathbb E\frac{\beta^2}{D^2+\beta^2}
 +L\,\mathbb E\frac{\beta}{D^2+\beta^2}.                   \tag{10}
$$
This is one full signed-$K$ statement, not a sum of two independently compressed statements.

The random variable $b=YT/6$ has
$$
 \mathbb Eb=5/216,\qquad \mathbb Eb^2=385/93312,\qquad
 (\mathbb Eb)^2/\mathbb Eb^2=10/77.
$$
Choose any $0<\vartheta<1$, and put
$$
 p=(1-\vartheta)^2\,10/77,\quad b_0=5\vartheta/216,\quad
 r=p\min\{J,\;5\vartheta^2/(432s_0)\}.
$$
Cauchy–Schwarz applied to the event $b\ge\vartheta\mathbb Eb$ gives
$\Pr(b\ge b_0)\ge p$. Also
$\mathbb E[\beta/(d^2+\beta^2)]\le
\min\{1/(2d),\,\mathbb E\beta/d^2\}$.
For $d\le b_0/s$, use the first bound; for $d\ge b_0/s$, use the second.
This proves, for all $d\ge J$ and $s\le s_0$,
$$
 \frac{\mathbb E[\beta^2/(d^2+\beta^2)]}
      {\mathbb E[\beta/(d^2+\beta^2)]}\ge r.               \tag{11}
$$
If $c-L/r>0$, integrate (10). On
$s\le\min(s_0,b_0/d)$ the event $b\ge b_0$ makes
$\beta^2/(d^2+\beta^2)\ge1/2$. Therefore
$$
 D^{1/6}\int_0^{s_0}s^{-2/3}
       (A_s^*T_CA_s-T_C)\,ds\,D^{1/6}
 \le -(c-L/r)\,q_0 I,
$$
where
$$
 q_0=\frac{3p}{2}\min\{(Js_0)^{1/3},\,b_0^{1/3}\}.        \tag{12}
$$

For the actual amplitudes, let $g=.386\,\Omega_{\max}/3$.
Equation (2) bounds the multiplier difference after the two $D^{1/6}$ weights by $gJ^{-2/3}$. The coefficient between them has norm at most
$$
 C_H=C_{\max}^{5/6}(C_{\max}+L/J)^{1/6}
 \le C_{\max}+L/J.
$$
Indeed $\|KT_CK^{-1}\|\le C_{\max}+L/J$.
Conjugation by $\operatorname{sgn}K$ gives the same bound for
$DT_CD^{-1}$, and the three-lines argument interpolates to $D^{1/6}$.
The reverse conjugation has the same norm by adjointness. Since
$\|A_{\kappa,s}\|\le1+g/J$, both product differences are paid by
$$
 \epsilon_\beta=
 3s_0^{1/3}\,gJ^{-2/3}(2+g/J)(C_{\max}+L/J).              \tag{13}
$$
Thus the actual finite-core correction has weighted upper bound
$-[(c-L/r)q_0-\epsilon_\beta]I$. Equations (10)–(13) retain the complete angular spectrum in the prescribed mask.

## 7. Application to the original northern endpoint reference

For the R607 northern root set $Z_c(u)=B_e(u)+9L_e^2/35$, with
$L_e=\mu'_0/\mu_0$. The [signed turning-density result](../notes/2026-12-09-e68bc6c3-R617-signed-turning-density.md) defines
$$
 p_0(s_e,u)=\frac{2Z_c(u)}{r_0(u)\sqrt{\mu_0}}
       \left(\frac{3s_e}{2r_0(u)\sqrt{\mu_0}}\right)^{1/3}.
$$
Its density is $p'_0=C(u)s_e^{-2/3}$, with
$$
 C(u)=\frac23(3/2)^{1/3}
             (r_0\sqrt{\mu_0})^{-4/3} Z_c(u).             \tag{14}
$$
The factor $1/3$ from differentiating the primitive is included.

The exact original endpoint data are:

| Quantity | Enclosure or upper bound | Existing physical source |
|---|---:|---|
| $\bar Q_N$ | $(.91952739486138,.91952739743839)$ | [R612](R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md), blob 0654d97eca6c1d7f55e0f2017cf6384d390346ff |
| $\Psi'_N$ | $(.9015611125,1.139416560)$ | [R616 true-label derivatives](../notes/2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md), blob 3fcea7fa742a3b5cacfc0f13fe09876413c3dd34 |
| $|\Psi''_N|$ | $<3.363889$ | Same true-label estimate |
| $\mu_0$ | $(2.273511263,2.273511265)$ | Directed root point in source 18c1f7a03c7899889a6b1d35078e4b7d07e55adb |
| $Z_c$ | $(110.09525,117.807162)$ | Signed turning density, including $|B_e|<3.855954$ |
| Physical $|B_\theta|$ | $<3.890296$ | [Original northern physical receipt](https://github.com/Rogerhu12/math-research-public/actions/runs/48106058654/job/147620789895) |
| Physical $Q$ | $>.16$ | [Original regular-potential core bounds](../notes/2026-12-08-e68bc6c3-R617-real-potential-mass.md) |

Here $r_0=1/(\bar Q_N\Psi'_N)$, and the physical-to-foot angular derivative contributes $1/(3Qr_0)$. Hence
$$
 \|C'\|_\infty\le
 \sup\!\left[\frac23(3/2)^{1/3}(r_0\sqrt{\mu_0})^{-4/3}\right]
 \left[\frac{3.890296}{3(.16)r_{\min}}+
 \frac43(117.807162)\frac{3.363889}{.9015611125}\right].
$$
It follows by exact directed rational arithmetic that
$$
 37.84<C(u)<55.34,\qquad \|C'\|_\infty<279.26.              \tag{15}
$$
The chosen $s_0=.0000038249$ is strictly inside the common .0003 material collar: its square is less than
$(4/9)(.7369748)^2(2.2447636438)(.0003)^3$.

Take $J=355$, $\vartheta=351/1024$ and $\Omega_{\max}=4.59$.
The same rational evaluation gives
$$
 r>19.914428289834,\qquad q_0>.009317803806,\qquad
 \epsilon_\beta<.062088997535,
$$
and
$$
 (37.84-279.26/r)q_0-\epsilon_\beta>.159833148788>.1598.
$$
This proves the opening assertion for both true northern feet and every original high-frequency mask. Inward phase conjugation does not change any estimate.

The [standalone exact-rational verifier](../notes/2026-12-09-e68bc6c3-R624-northern-root-gate.mjs) uses only BigInt arithmetic and rational lower/upper cube roots. The rational lower bound on the margin is exactly
$$
 \frac{110307356540103951038793128928695784126164495061}
 {690140670921475769462751232000000000000000000000}.
$$
No new physical PDE was solved and no prior numerical trajectory was regenerated.

## 8. Interface with the remaining full problem

The signed northern term is the specified true-Jost correction
$A_{\kappa,s}^*M_{p'_0}A_{\kappa,s}-M_{p'_0}$ on its finite collar. The difference between the actual regular potential and $p'_0$ retains the separate signed-primitive error already proved in the turning-density result. The southern endpoint has its own angular coefficient. Opposite-foot insertions, subsequent time-ordered histories, original Gamma and exterior port conjugations, and feedback through the full low operator still have their own places in the original matching problem.

In particular, (1) supplies an operator symbol with a quantified remainder, and (10)–(15) supply a real finite-core sign for one specified physical reference. Neither statement asserts a full meridional inverse, a uniform nonlinear ball, or an exact gripped Gauss zero.
