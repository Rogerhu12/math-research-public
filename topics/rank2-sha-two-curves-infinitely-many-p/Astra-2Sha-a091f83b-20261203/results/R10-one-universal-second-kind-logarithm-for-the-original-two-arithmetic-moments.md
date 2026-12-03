# One universal second-kind logarithm for the original two arithmetic moments

**Status: proved.** The exact original moments are retained. Their joint nonvanishing for infinitely many primes remains open.

Use the [fixed Fourier formula](R7-fixed-dual-functions-for-every-original-additive-division-packet.md) and [the original Mellin trace on the universal vector extension](R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md). Let $dz=\omega=dx/(2y)$, $t=-x/y$ on $E_1:y^2=x^3-x$, $p\equiv3\bmod4$ sufficiently large, and $N=p^2-1$. There is one fixed odd Laurent series $Q(t)\in\mathbf Q((t))$ and one fixed rational marking $H$ such that the second original Mellin coefficient, and after it vanishes the third, are recovered with the explicit nonzero normalizations below from limits of
$
             (-p)^{-n}\sum_{P\ {\rm of\ exact\ order}\ p^n}
                      H(P)\,(\log_p Q(P))^s,\qquad s=2,3.                 \tag{1}
$
The coefficient field, logarithmic differential and Laurent series are independent of $p$. The specified $p$-adic evaluations in (1) use convergent series at all sampled points. The second-kind primitive is evaluated on the elliptic curve itself.

## The fixed Lie line and its torsion samples

Define $Q$ by $dQ=-x\,\omega$, with odd parity and principal part $1/t$. Invariance of $-x\omega$ under pullback by $[-1]$ with the differential sign reversed makes its residue zero. This gives the unique indicated primitive. At all good primes outside fixed denominators, $-x\omega$ is a Laurent series with integral coefficients and pole order two; integration divides the regular coefficients only by their positive integer indices. Thus $Q$ converges on $0<|t|<1$. In characteristic zero its Laurent expansion agrees with $\zeta_\Lambda(z)$ in the elliptic logarithm variable $z$, by their derivative and principal part. This equality of formal series is not used to substitute a boundary torsion point into $\zeta(\log_E P)$.

For any integer $h>1$, $E_1^*(hZ)-hE_1^*(Z)=\zeta(hZ)-h\zeta(Z)$ is an elliptic rational function $\rho_h$ over the model field, by the zeta multiplication formula. The formal identity $Q([h]t)-hQ(t)=\rho_h(t)$ follows at the identity. If $h$ is a $p$-adic unit, $[h]$ is an integral automorphism of the formal disk with no nontrivial zero there, and the equality of the convergent series holds on its punctured disk. At a point $P$ of exact order $p^n$, take $h=1+p^n$. Then $[h]P=P$, and $P$ lies at none of the poles of $\rho_h$. Comparing the two evaluations yields
$
              Q(P)=E_1^*(P;\Lambda)=u(P^\natural).
$
Here $u$ is the zeta fiber coordinate of the algebraic universal vector extension and $P^\natural$ is its unique torsion lift from the cited trace formula. The graph of $Q$ is the characteristic-zero formal subgroup with tangent line $(Z,0)$ in the periods/quasiperiods uniformization. In particular its tangent direction is invariant under translation. In the zeta chart its horizontal derivation is $\mathcal D=\partial_E-x\partial_u$, with $\omega(\partial_E)=1$.

## Removing the marked fiber correction in the actual limit

In the cited notation $H=H_1,\ J=J_1,\ W=J/H-iM u$, where $M$ annihilates the entire marked divisor. The identities $r_{-pT}=r_T,\ r_{-T}=-r_T$ imply $H_{p^n}=(-1)^n H,\ J_{p^n}=(-1)^nJ,\ W_{p^n}=W$. The formulas for $J$ show that it is regular at $O$. Indeed $A_S(Z)=E_1^*(Z+S)-E_1^*(Z)$ has principal part $-1/Z$ and constant $E_1^*(S)$. The order-two and order-one poles in the weighted sum of $A_S^2$ vanish by $\sum R^\vee=0$ and $\sum R^\vee(s)E_1^*(S)=iM H(O)=0$. Thus $J$ is integral on the formal disk away from finitely many fixed primes.

For the point $P_a$ corresponding to a unit additive label $a\bmod p^n$, take any Gaussian integer lift of $a$. The previous centered-moment formulas give
$
 v(H(P_a))=\epsilon_n=\nu/((p^2-1)p^{2(n-1)}),\qquad
 p^nW(P_a^\natural)=\Omega x_a^*,\qquad
 v(x_a^*-a)\ge n-v(\Omega)-\epsilon_n .
$
Here $\nu=\operatorname{ord}_O H$ is fixed. Put $U=-iM u$ and $L_a=\log_p W(P_a^\natural)$, with $\log_p p=0$. For large $n$, $U(P_a^\natural)\ne0$ and
$
 v\left(\frac{W-U}{W}(P_a^\natural)\right)
                         \ge n-v(\Omega)-\epsilon_n .
$
In particular replacing $W$ by $U$ in the degree-$s$ logarithmic trace, for fixed $1\le s\le3$, changes it by
$
 (-1)^n\frac{s}{\Omega}\sum_{a\ {\rm unit}}J(P_a)
       \frac{(\log_p\Omega+\log\langle a\rangle)^{s-1}}{a}
                +O_v(p^{\,n-O_{p,s}(1)}).                                  \tag{2}
$
For this expansion use $\log U=L_a+\log(1-(W-U)/W)$, take the difference of powers, and keep the linear term with its indicated sign for the $W$-trace minus the $U$-trace. The error from powers at least two has the asserted valuation after multiplication by $(-p)^{-n}$. In the linear term $H(W-U)=J$ and $p^nW=\Omega x_a^*$; replacing $x_a^*$ by $a$ in its bounded unit logarithm and inverse costs at most the same error. The bounds are uniform over all these unit classes for fixed $p,s$.

The sum in (2) tends to zero. More generally, for $h$ integral on the formal disk and a bounded Lipschitz $g$ on $\mathcal O^\times$,
$
 v\left(\sum_{a\ {\rm unit}\bmod p^n}h(P_a)g(a)\right)
                      \ge\min(k,n-k)-O_{p,g}(1),\qquad 1\le k<n.            \tag{3}
$
Partition by $a\bmod p^k$. Up to an error of valuation $k-O_{p,g}(1)$, replace $g$ by its chosen representative value on each class. The remaining sum of $h$ over each class is an entire fiber trace for $[p^{n-k}]$. Its valuation is at least $n-k$: the Weierstrass equation of the finite flat formal cover has derivative $p^{n-k}$ times a unit and its integral trace is divisible by $p^{n-k}$, by the top-coefficient trace formula. In applying this assertion the finite-level labels in (1) commute with the multiplication transition in the division tower. This proves (3). The function in (2) is Lipschitz on each unit residue disk with a uniform constant, and is bounded, so (3) applies. Take $k=\lfloor n/2\rfloor$. In particular this proof controls the effect of the first-order marked fiber correction; discarding it solely because $(W-U)/W\to0$ would not suffice in a trace divided by $p^n$.

Write $\lambda_p=\log_p\Omega-\log_p(-iM)$ for the change in the constant kernel shift. The preceding calculation with $u=Q(P)$ implies
$
 \lim_n(-p)^{-n}\sum_{P\ {\rm primitive}}H(P)(\log_p Q(P))^s
    =\mu_f\!\left(1_{\mathcal O^\times}
                  (\lambda_p+\log\langle x\rangle)^s\right),                \tag{4}
$
with error of valuation at least $\lfloor n/2\rfloor-O_{p,s}(1)$. In particular the $s=2$ limit equals $N^{-2}M_f''(0)$; the $s=3$ limit equals $N^{-3}M_f'''(0)+3\lambda_pN^{-2}M_f''(0)$, because the constant and linear primitive moments vanish. Only the linear weight $H$ in (1) carries the original two quadratic arithmetic components.

## Restricted tangent direction at the inert primes

The invariant derivation $\partial_E$ has $\partial_E^p=0$ on the supersingular reduction. In the zeta chart the vertical derivation commutes with $\partial_E$. The restricted power of the horizontal vector field is
$
       \mathcal D^{[p]}=-(\partial_E^{p-1}x)\partial_u
                       =a_p\,\partial_u,\qquad
       a_p=(-1)^{(p-1)/2-(p-3)/4}\binom{(p-1)/2}{(p-3)/4}\ne0
                       \quad\text{in }\mathbf F_p.                         \tag{5}
$
For the first equality, take the restricted power on the base field and on the coordinate $u$, where $\mathcal D u=-x$. For the second, Cartier applied to $x\omega$ equals $a_p\omega$: write $x\,dx/(2y)=x(x^3-x)^{(p-1)/2}dx/(2y^p)$ and extract the $x^{p-1}$ coefficient; no larger exponent congruent to $p-1\bmod p$ occurs. To relate this to the derivation, use a local formal parameter $w$ with $dw=\omega$ in characteristic $p$; it exists by vanishing of the Cartier image of the invariant differential and its unit constant coefficient. Then $\partial_E=d/dw$ and $(d/dw)^{p-1}x$ is minus the $p$th power of the coefficient of $\mathscr C(x\,dw)$ divided by $dw$, by the ordinary Laurent-series Cartier formula and $(p-1)!=-1$. This gives $-a_p^p=-a_p$ and proves (5).

The horizontal Lie line is therefore not $p$-closed at any of these inert primes. This geometric defect exists unconditionally, including on twists of higher rank. A vanishing scalar trace in (4) has not been shown to force the defect to disappear or to force an identity in the algebraic function field. Thus (1) identifies the precise constant-direction kernel on the genuine original coefficients, while their joint nonvanishing at infinitely many primes remains open.

## What the nonzero transverse crystalline coordinate does to the actual trace

For a fixed $p$, a nonzero scalar rescaling $Q\mapsto aQ$ adds $\log_p a$ inside the outer logarithm. Thus the second marked trace limit is invariant under this scaling since its constant and first moments vanish. The third limit has the same invariance once the second also vanishes. Adding a scalar multiple of the formal elliptic logarithm $L(t)=\int\omega$ has no effect at torsion. A shift $Q\mapsto Q+r$ also preserves the limits for $s\le3$ if $r$ is a fixed Laurent series with coefficients of bounded $p$-adic denominators and $Hr$ is regular and bounded on the open formal disk. Indeed $v(r(t_n))\ge-O_p(1)$ on all deep primitive points, so the identical linear expansion used in (2) applies with $Hr$ in place of $J$, and (3) kills the resulting sum. This argument concerns the original marked traces; an arbitrary choice of a transverse linear representative carries no additional nonzero scale in their second coefficient.

Apply the formal crystalline calculation of K. Bannai–S. Kobayashi–S. Yasuda, *The radius of convergence of the $p$-adic sigma function*, Math. Z. 286 (2017), 751–781, Corollary 3.8. The present conventions are also stated in R. Tajima, *The $p$-adic constant for mock modular forms associated to CM forms II*, Res. Number Theory 11, article 79 (2025), [DOI](https://doi.org/10.1007/s40993-025-00662-6); the cited §4, Proposition 4.1 and Theorem 4.3 refer to its arXiv v1. The model $y_{\rm new}^2=4x^3-4x$, $y_{\rm new}=2y$, has their parameter $-2x/y_{\rm new}=t$ and their differential $dx/y_{\rm new}=\omega$. At an inert good prime, write $\phi(t)=t^p$. With $\eta_0=x\omega-dt/t^2$, the theorem gives
$
        \eta_0=A_1\omega+(A_2/p)\phi^*\omega+dB,\qquad
        A_1\in\mathbf Z_p,\quad A_2\in\mathbf Z_p^\times,\quad
        B\in\mathbf Z_p[[t]].
$
Here the integral formal crystalline module is the module of second-kind formal differentials modulo $d\mathbf Z_p[[t]]$; at height two its basis is $\omega,p^{-1}\phi^*\omega$. Thus equality in that module gives exactly the displayed $dB$ with integral $B$, rather than an arbitrary primitive with growing denominators. The fixed supersingular-formal-group calculation applies to $E_1$ directly. [Bannai–Kobayashi–Yasuda](https://doi.org/10.1007/s00209-016-1783-x) and [Tajima, §4](https://arxiv.org/pdf/2412.12811)

Choosing $B(0)=0$ and integrating with the above principal part gives
$
       -Q(t)+1/t=A_1L(t)+(A_2/p)L(t^p)+B(t).                              \tag{6}
$
The series $r=1/t-B(t)$ has $Hr$ integral on the formal disk after the fixed exclusions, since $H$ vanishes at least to order two there. Thus (6), the torsion identity $L(t(P))=0$, and the preceding trace invariance replace the kernel $Q(P)$ in the second moment by $L(t(P)^p)$ exactly in the limit. For the third moment one either includes the constant shift $\log_p(-A_2/p)$ in the lower moments or assumes that the second moment also vanishes. This is an explicit connection to the transverse crystalline basis used in the mock modular calculation. The nonzero factor $A_2$ permits the replacement and scales out of the target second moment. The nonvanishing of a transverse coordinate in Tajima's different linear problem does not imply that the remaining marked trace is nonzero. [Tajima, *CM forms II*, Theorem 1.1](https://arxiv.org/pdf/2412.12811)

The new inner elliptic logarithm is itself nonzero at every sufficiently deep primitive division point. Indeed $v(Q(P))=v(\Omega)-n$ follows from the center formula, since the marked correction $J/H$ has valuation at least $-\epsilon_n$. In (6), $v(1/t(P)-B(t(P)))\ge-1/((p^2-1)p^{2(n-1)})$, strictly greater than $v(\Omega)-n$ for large $n$. Hence
$
                         v\bigl(L(t(P)^p)\bigr)=1-n+v(\Omega).
$
All series here converge at their indicated parameters. Equivalently the unique formal point on $E$ with parameter $t(P)^p$ is an algebraic non-torsion point; algebraicity follows from the finite map $t:E\to\mathbf P^1$. The ordinary $p$-adic logarithm of this nonzero elliptic logarithm is still weighted by the original $H(P)$ and traced over the entire primitive orbit. The linear nonvanishing above supplies no estimate precluding cancellation of that quadratic or cubic trace.
