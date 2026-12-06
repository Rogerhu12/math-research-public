# R501. An exact self-adjoint Newton row by an angular change of the residual

Use the 7232-node, 96-mode physical field $v_b$ of R497, SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, at its own fixed metric $g_b$. Its physical parameters are $\eta=4.061398403453756\,10^{-6}$ and $\lambda=6.581255954053919\,10^{-7}$. Its finite augmentation has $\kappa=-4.361545677185582\,10^{-14}$. All coordinates below are the physical material coordinates $(\tau,\theta)$.

Write $g=w^2(d\tau^2+d\theta^2)$, $u=\partial_\tau\log w$, $k=-u_\tau=w^2K$, $p=v_\tau$, $a=v_\theta$, $W=2v-(p^2+a^2)/w^2$, and use orthonormal components
$$
 B=\nabla_g^2v-g=\begin{pmatrix}A&M\\M&C\end{pmatrix},
 \qquad F=AC-M^2-KW,\quad N=F/W^{3/2}.
$$
Take the fixed radial cutoff $\chi$ of [R499](R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md), equal to one across both turning circles and the negative band and identically zero near both finite cuts. Put $l=(-C)^{-\chi}$ on the right-half-plane logarithm. Subscript $b$ denotes the entire frozen material coefficient at $(v_b,g_b)$. On $v_0=v_b+c$, $|c|\le10^{-8}$, $C=C_b$, $l=l_b$, $W=W_b+2c$ and $F=F_b-2Kc$.

## The angular coordinate in the output equation

For $\Delta v=v-v_b$ form the angular vector field and scalar weight
$$
 X=-{\chi\over w_b^2 C_b}\Delta v_\theta,\qquad
 Y={\chi u_b\over w_b^2 C_b}\Delta v_\tau
  +{\chi(1-\chi)C_{b,\theta}\over w_b^2 C_b^2}\Delta v_\theta,\qquad m=e^Y .
$$
For each fixed $\tau$ let $\Psi_s$ solve $\partial_s\Psi_s=X(\tau,\Psi_s)$, $\Psi_0(\tau,\theta)=\theta$, for $0\le s\le1$. Write $\Psi=\Psi_1$. In expressions with $\circ\Psi$ only the angular argument changes. Multiplication by $m$ is afterwards in the original output coordinate. Define
$$
 {\cal J}(v,g)=m\,[(lN)\circ\Psi].
$$
For real data in the neighborhood proved below this has precisely the unaugmented zeros $F(v,g)=0$. Indeed the periodic lift of $\Psi$ has degree one, positive derivative $\exp(\int_0^1 X_\theta(\tau,\Psi_s)\,ds)$ and inverse the time-one flow of $-X$. Also $m,l,W$ are nonzero. Even threefold input gives odd $X$ and even $Y$, hence the flow commutes with the generating reflection and material period. On whole collars of both cuts $m=1$, $\Psi=\mathrm{Id}$, $l=1$. Every input trace, its normal derivative, both cap equations and every material gauge or anchor retain their original values.

On the **entire constant interval at $g_b$**, the actual scalar differential obeys the exact identity
$$
 l_b^{-1}D_v{\cal J}[z]=
 \operatorname{div}_{g_b}\!\left[(W^{-3/2}\operatorname{cof}B-\phi\Pi_\theta)\nabla z\right]
 -\left({2K\over W^{3/2}}+{3F\over W^{5/2}}\right)z=\widetilde Lz,\qquad
 \phi={\chi N\over C}.
$$
Here $\Pi_\theta$ projects onto the circular unit vector. The identity includes the full first-order and potential terms of the formally self-adjoint operator for physical area. Write $X_z,Y_z$ for the two displayed linear forms applied to $z$. At $v_0$, $D\Psi[z]=X_z$, $Dm[z]=Y_z$. R499 gives the excess over $\widetilde Lz$ from $lN$ as $w^{-2}(\phi_\theta z_\theta-u\phi z_\tau)$. The new terms after division by $l_b$ are
$$
 X_z(N_\theta-\chi NC_\theta/C)+Y_zN .
$$
The $N_\theta$ and $uN$ coefficients cancel separately. The coefficient of $NC_\theta z_\theta/(w^2 C^2)$ in the total is $-\chi+\chi^2+\chi(1-\chi)=0$. This uses neither $F=0$ nor division by $F$. Where $\chi=1$, the principal determinant after extracting $W^{-3/2}$ is $KW$, including at its simple zeros. The two optical slopes of this exact differential are $(-M\pm\sqrt{-KW})/C$. At a different nonconstant base one may freeze the construction anew with its own domain and estimates.

## Fixed forcing, physical controls and the zero sets

Write $b=-w^2\sqrt W\,Z/(4v^2)$, with the full R499 frozen $Z=(-2A_0/\mathrm{ref})\chi\tanh(H_{C^9}-5.436612632223241)$, $A_0=16.75080411098405$, $\mathrm{ref}=16.755160819145562$. The original discretization used $-w^2N+\kappa b$. The R499 augmented model uses ${\cal E}_\chi=-w^2lN+\kappa l_b b$. Consider the two output equations
$$
 {\cal B}_1=-w^2{\cal J}+\kappa l_b b,\qquad
 {\cal B}_2=m\,({\cal E}_\chi\circ\Psi).
$$
At $\kappa=0$ either has exactly the physical nonlinear zeros. At nonzero $\kappa$, ${\cal B}_2=0$ is exactly equivalent to ${\cal E}_\chi=0$ on its entire domain. Both maps at every $(v_b+c,g_b)$ have the same values and multiplier columns as ${\cal E}_\chi$. The scalar differential there, divided by $-w^2l_b$, equals
$$
 \begin{array}{ll}
 {\cal B}_1:&\widetilde Lz-\kappa D_vb[z]/w^2,\\[2pt]
 {\cal B}_2:&\widetilde Lz-{\kappa\over w^2}
 \left(D_vb[z]+bY_z+{(l_b b)_\theta\over l_b}X_z\right),\\
 &D_vb[z]=b[(z-\nabla v\cdot\nabla z)/W-2z/v].
 \end{array}
$$
The frozen multiplier contributes terms of order at most one. R499 gives the real physical weak $H^1$ price $1.004\,10^{-12}$ for the common $\kappa D_vb$ term. A pointwise analytic bound for the other terms is given below. One can set $\kappa=0$ at this unchanged finite trial when developing a projected iteration. If an auxiliary multiplier is used inside a linear solve, discarding it at the end of a step requires a separate compatibility or quadratic error estimate.

For a pure material metric increment let $\gamma=\delta\log w=(\int c_1)\delta\eta+h\delta\lambda$, using the R487 primitive and compact log-radius bump, $\dot u=\gamma_\tau$, $\dot k=-\gamma_{\tau\tau}$, $\dot K=\dot k/w^2-2\gamma K$. Both $\dot X$ and $\dot Y$ vanish because their entire coefficients were frozen and the scalar is held fixed. At any anchor the two normalized columns are consequently
$$
 W^{-3/2}\dot F+N(2\gamma-3\dot W/(2W)-\chi\dot C/C)
 -\kappa\dot b/w^2,\qquad \dot b=b(2\gamma+\dot W/(2W)).
$$
Here $\dot A=-2\gamma(A+1)-\gamma_\tau p/w^2$, $\dot M=-2\gamma M-\gamma_\tau a/w^2$, $\dot C=-2\gamma(C+1)+\gamma_\tau p/w^2$, $\dot W=2\gamma(p^2+a^2)/w^2$ and $\dot F=C\dot A+A\dot C-2M\dot M-K\dot W-W\dot K$. The independent multiplier column is $-b/w^2$. The cutoff and $Z$ stay fixed in material coordinates.

## An explicit analytic neighborhood and its nonlinear price

Let $\mathcal A_r$ be the Banach space of functions continuous on the full compact cut-to-cut time interval and closed physical strip $|\Im\theta|\le r$, periodic in $\Re\theta$, holomorphic in its interior, with uniform norm. Take scalar inputs twice differentiable in material time whose following jets extend continuously to $\mathcal A_{.005}$. The norm $\epsilon$ of $z=v-v_0$ is the maximum of the norms of
$$
 z,\quad z_\tau/w_b,\ z_\theta/w_b,\ z_\tau/w_b^2,\ z_\theta/w_b^2,\quad
 (\nabla^2_{g_b}z)_{ss},\ (\nabla^2_{g_b}z)_{s\theta},\ (\nabla^2_{g_b}z)_{\theta\theta}.
$$
This graph norm is complete by uniform convergence of derivatives and integration in time. The physical width $.005$ is contained in the certified $|\Im(3\theta)|\le.017$ strip. The [two-sided transfer](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json), its N64 anchor and R499 give on that strip
$$
 \Re W_0>.56890,\quad \Re(-C_b)>.24325,\quad
 |W_0|<7.002,\quad |p/w_b|<1.511,\quad|a/w_b|<.512,
 \qquad |A|<8.152,\ |M|<1.141,\ |C|<7.525 .
$$
Also $|K|<9.582$, $|u_b|<1.001$, $w_b<1.722$ and, by the whole-radial Fourier envelope of R497, $|F_0|\le2.20\,10^{-7}$, including $2|Kc|$. On the real line $v_0>.58741$; since $|v_\theta|<1.722\cdot.512$, $\Re v_0>.5829$ on width $.005$. The [frozen-profile certificate](../notes/2026-12-07-e68bc6c3-R487-frozen-kw-angular-bounds.mjs) gives $|Z|<1.99948$, $|Z_\theta|<.361774$ there. The angular norm imposes no radial analyticity on this $C^9$ profile.

Cauchy's estimate for $(1/C_b)_\theta$ between widths $.005$ and $r=.003$ and $\chi(1-\chi)\le1/4$ yield
$$
 \|X_z\|_r<4.112\epsilon,\qquad \|Y_z\|_r<519\epsilon .
$$
Take $\epsilon\le10^{-5}$ and $d=.00025$. Then $\|X_z\|<d$. Every trajectory from width $r-3d=.00225$ stays within displacement $d$ for unit time. Picard iteration on a closed intermediate strip is contractive on short times by Cauchy's estimate for $X_\theta$. The displacement bound extends the solution to unit time, including complex scalar parameter values in the same norm ball. The same proof applies to $-X$. Holomorphic dependence follows from uniform Picard iteration on the shorter steps.

For the fixed metric set $H=\nabla^2z$, $W_1=2z-2(pz_\tau+az_\theta)/w^2$, $W_2=-(z_\tau^2+z_\theta^2)/w^2$. Then $W=W_0+W_1+W_2$ with $|W_1|\le6.046\epsilon$, $|W_2|\le2\epsilon^2$. The exact linear and quadratic changes of $F$ are
$$
 L_F=C H_{ss}+A H_{\theta\theta}-2M H_{s\theta}-K W_1,\qquad
 R_F=H_{ss}H_{\theta\theta}-H_{s\theta}^2-KW_2
$$
of norms $\le76\epsilon$ and $\le21.164\epsilon^2$. Put $G=lN$, $E_0=\|G_0\|$, $E_1=\|DG_0z\|$, $E_2=\|G(v_0+z)-G_0-DG_0z\|$. The binomial series for $lW^{-3/2}$ is majorized relative to $\|l_b W_0^{-3/2}\|<9.6$ by
$$
 P=(1-b_C)^{-1}(1-b_W)^{-3/2},\quad b_C={\epsilon\over.24325},\quad
 b_W=b_1+b_2={6.046\epsilon+2\epsilon^2\over.56890}.
$$
Here $E_0\le9.6(2.20\,10^{-7})$, $E_1\le730\epsilon$, $E_2\le29600\epsilon^2$. For the last bound multiply the quadratic, linear and constant pieces of $F$ by $9.6$ times $P$, $P-1$, and $P-1-b_C-\tfrac32b_1$, respectively. These factors before $9.6$ are at most $2$, $40\epsilon$ and $1400\epsilon^2$. For the higher-degree tails use the positive coefficients of $(1-4.112\epsilon)^{-1}(1-10.64\epsilon)^{-2}$ after subtracting **its own** constant and linear terms, adding $\tfrac32 b_2$ for the intrinsically quadratic denominator increment. The [rational checker](../notes/2026-12-06-e68bc6c3-amplitude-angular-residual-coordinate.mjs) evaluates the normalized positive majorants at $\epsilon=10^{-5}$.

Set $x=\|X_z\|_r/d$ and $y=\|Y_z\|_r$. The second-order error on width $r-3d$ satisfies
$$
 \left\|{\cal J}(v_0+z)-{\cal J}(v_0)-l_b\widetilde Lz\right\|
 \le e^y\!\left[E_2+(x+y)E_1+
          \left(\tfrac32x^2+xy+\tfrac12y^2\right)E_0\right]
 \le1.25\,10^7\epsilon^2 .
$$
Indeed the first derivative of $f\circ\Psi_s$ in $s$ is $(X f_\theta)\circ\Psi_s$. Its second derivative is $(X X_\theta f_\theta+X^2 f_{\theta\theta})\circ\Psi_s$, bounded by $3x^2\|f\|_r$ on the smaller strip. Apply the first estimate to $DG_0z$, the integral second estimate to $G_0$, and use $|e^Y-1-Y|\le e^y y^2/2$. For an actual Newton step with defect $D=G_0+l_b\widetilde Lz$, the uncomposed Gauss output also satisfies $\|G(v_0+z)\|\le\|D\|+(x+y)E_0+E_2$. The same argument at any admissible $r,d$ costs $d^{-2}$ for the quadratic composition and requires $\|X\|<d$.

For joint parameter and scalar Taylor estimates let $\epsilon_*$ be the maximum of the scalar norm and $\|\gamma\|$, $\|\gamma_\tau/w_b\|$, $\|\gamma_{\tau\tau}/w_b^2\|$, $|\delta\kappa|$. Use $w(t)=w_b e^{t\gamma}$ with $\chi,Z$ fixed. For complex $|t|\epsilon_*\le10^{-5}$ one has $|A_t-A_b|,|M_t-M_b|,|C_t-C_b|\le22|t|\epsilon_*$, $|K_t-K_b|\le22|t|\epsilon_*$, $|W_t-W_0|\le12|t|\epsilon_*$. For example,
$$
 C_t+1=e^{-2t\gamma}
 \left(C_b+1+tH_{\theta\theta}+t\gamma_\tau p/w_b^2+
                     t^2\gamma_\tau z_\tau/w_b^2\right).
$$
Use the minus sign for the $\gamma_\tau$ term of $A,M$, $K_t=e^{-2t\gamma}(K_b-t\gamma_{\tau\tau}/w_b^2)$, and the defining expression for $W_t$. Thus $\Re(-C_t)>.2430$, $\Re W_t>.5687$, $\Re v_t>.5828$, $|F_t|<131$ and $|b_t|/w_b^2<4$. Both augmented outputs divided by $w_b^2$ have norm $<1400$ on width $.00225$, including the complex flow. Their joint Taylor error after the linear terms at $t=1$ is $\le 2800(\epsilon_* /10^{-5})^2$ whenever $\epsilon_*\le5\,10^{-6}$, by Cauchy's coefficient bounds on that parameter disk. This gives a quadratic estimate for mixed scalar, physical metric and auxiliary directions. At the anchor, the pointwise cost of the two extra $\kappa$ terms of ${\cal B}_2$ on width $.003$ is $<1.13\,10^{-8}\epsilon$ for nonzero $z$. Indeed $|b|/w_b^2<4$, $|l_b|\le4.112$, $|l_b^{-1}|\le7.525$, giving $|(l_b b)_\theta/l_b|/w_b^2<7.525(4.112)(4)/.002$. The [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-angular-residual-coordinate-receipt.json) records the directed rational arithmetic.

## Compatibility of the material forcing profile

For a real field in the above ball write $R=\sqrt W/v^2$. At a zero of ${\cal B}_i$, the original material equation is $N=-\kappa R Z_{\rm eff}/4$. For the second variant the whole output change is invertible and
$$
 Z_{{\rm eff},2}(\theta)=l_b(\theta)Z(\theta)/l(\theta).
$$
For the first let $\theta'=\Psi^{-1}(\tau,\theta)$. Then
$$
 Z_{{\rm eff},1}(\theta)=
 {l_b(\theta')\over m(\theta')\,l(\theta)}
 {R(\theta')\over R(\theta)} Z(\theta').
$$
These expressions apply for every material time and include the compact transition in $\chi$. They are exactly $Z$ along the entire scalar-constant interval at fixed $g_b$.

For a real perturbation let $e=\epsilon_*\le10^{-5}$. From $|C-C_b|\le22e$ and $\Re(-C_b)>.24325$,
$|\log(l_b/l)|\le100e$. From $\sup|Y|\le519e$ and the inverse displacement $|\theta'-\theta|\le4.112e$, the first variant requires two further angular estimates. Cauchy's estimate between the real axis and width $.005$, and the real lower bound $-C_b>.38823$, give $|\partial_\theta\log l_b|<3880$. Likewise
$$
 |\partial_\theta\log R|
 \le {|W_\theta|\over2|W|}+{2|v_\theta|\over|v|}<1240
$$
using $|W|<7.003$ on $.005$, the half-plane lower bound $.5687$ and $|v_\theta|\le1.722(.512+10^{-5})$. Thus on real angles
$$
 \|Z_{{\rm eff},2}-Z\|_\infty\le2(e^{100e}-1),\qquad
 \|Z_{{\rm eff},1}-Z\|_\infty\le2(e^{22000e}-1)+1.5e\,e^{22000e}.
$$
For the last term use the genuine real bound $|Z_\theta|<.360958$. If a Green identity at the *same* scalar and metric has a bounded linear pairing on profile functions of norm at most $B$ in this sup norm and has $|\Lambda(Z)|>g$, then the corresponding effective profile has nonzero pairing whenever $B$ times the stated price is $<g$. This condition accounts for the change of profile. Variation in the Green functional with the metric or scalar, if needed for a uniform claim, must also be estimated. The exact cancellation of the Gauss drift does not by itself supply this compatibility test, a full high-frequency inverse, a nonlinear zero, or a closing correction after grip implantation.
