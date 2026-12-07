# Two complete radial borders with the actual physical rotation row

At the R516 physical rotation lock, add a compactly supported log-radius control at the northern end of the negative band to the two R517 linear systems. Adjoin the derivative of the **actual lifted angular rotation** in physical radians to each system. On each even material angular sector $0\le j\le m$, $m=3,7$, the resulting operator is bijective for all $H^1$ meridional variations. The inverse norms are below $805966$ and $452440$ in the product norms specified below. The two true polar Dirichlet-to-conormal rows, the material center and the fixed interior amplitude gauge are those of R517.

Fix the R497 state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` with the R516 shift $|c_*|<8.959390\,10^{-11}$ and the R511 choices $|\nu_*|<7.860204\,10^{-10}$, $|\kappa_*|<5.019300\,10^{-14}$. The latter two parameters do not enter the optical foot on the negative band. The new control has base value zero, so the rotation and the two previously vanishing complete weak projections refer to this same point. The original R487 compact control stays at its existing physical value. The amplitude parameter $\eta$ and the frozen auxiliary amplitude $\kappa$ are unknowns in each linear system.

## Genuine metric column

Let $R$ denote the actual northern turning latitude of this metric, $h=2^{-18}$, $a=1/1024$, $x=(R-\tau)/h-a$. Define
$$
 \psi(x)=\frac1{32}\exp\!\left(4-\frac1{x(1-x)}\right)\quad(0<x<1),
 \qquad d=h^2\psi(x),\qquad w_\xi=w_* e^{\xi d},
$$
extending $\psi$ by zero. The shell is disjoint from both gauges, both cuts, and the southern parameter. Both true metric germs are unchanged on open neighborhoods of the two turns. The bound $2.23\le k_b'\le2.317$ holds throughout the old closed $.0004$ northern window; the [two interval endpoints](../notes/2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices-receipt.json) are recorded in Q160. On the new shell $2.23(a+x)\le-k_b/h\le2.317(a+x)$. For
$$ |\xi|\le .00002\, h/(1/3072)=2.34375\,10^{-7},$$
the ratio $|\xi|/h$ is no larger than in [R507](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md). Its positive lower check for $2.23(a+x)-(|\xi|/h)|\psi''|$ applies on every cell. Hence the perturbed metric has precisely the original two turns. The log-radius, weighted slope and weighted curvature-numerator changes throughout this interval are respectively below $1.067\,10^{-19},7.465\,10^{-14},9.423\,10^{-8}$. The shell radius exceeds $1.589$.

## Direct phase and weak feedback

Hold the scalar fixed. The complete R507 positive-foot derivative, with no constant compensator, has a leading $\psi''/\sqrt{-k}$ integral. Its same 8192 closed $x$-cells give positive lower $p>.28637612745$ and negative upper $n<.26046835910$ after the divided-curvature weights. Put $L=22h(1+a)$. On the shorter shell the two oriented exponentials are bounded by $e^{\pm L}$ at the R516 constant. The universal constants $39,109$ of R507 for the $d',d$ terms apply since the shift stays in the displayed $W$, $v$, and determinant bounds there. With $\int|\psi'|<.062666146$, $\int\psi<.012008602$ and $Q_N<1.154693$, one obtains on every starting angle
$$
 |D_\xi f_+|>
 \frac{\sqrt h\,\big(e^{-L}p-e^Ln\big)/2-
       e^L\big(39h^2\!\int|\psi'|+109h^3\!\int\psi\big)}
      {1.154693}>2.1872184\,10^{-5}.
$$
The sign is the same at every angle. The value here is already in physical radians. Reflection gives the other leg, and integration against the probability $dH_S$ and $H_N'>.88967364$ gives $|\Phi_\xi|>3.8918212\,10^{-5}$ for the complete return. This calculation uses the invariant labels of [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md); no nearby differentiability of KAM coordinates is needed.

Write $b_d$ for the R517 weak derivative in the metric direction $d$ at fixed scalar. The R501 auxiliary output flow equals the identity there for **every** metric at fixed $v_*$. Its exponential multiplier is one, and R517 freezes the full external KW profile. After differentiating the metric in the Gauss row, the integration by parts of the curvature variation yields, with the fixed weak orientation, a derivative-test coefficient $-d'/\sqrt W$ and a value-test coefficient $D_gd'+G_gd$. These are exactly the last three metric functions of the [R522 row evaluator](../notes/2026-12-07-e68bc6c3-R487-locked-metric-response-rows.mjs). The term in $\chi F/C$ stays in both applicable value coefficients. The complete bounds $W>.63144$, $|D_g|<420$, $|G_g|<1700$ hold on the full material circle. A compact variation has zero boundary and gauge columns. For an arbitrary test function the time-slice inequality
$$ \sup_\tau\|\varphi(\tau,\cdot)\|_{L^2_\theta}
 \le\sqrt{\coth T}\,\|\varphi\|_{H^1}<1.000000001\,\|\varphi\|_{H^1}
$$
follows by the Neumann evaluation kernel for $1-\partial_\tau^2$ on the cut-to-cut interval of length $T>11.96$. Thus the full weak price, including every angle, obeys
$$
 \|b_d\|\le
 \frac{h^{3/2}}{\sqrt{.63144}}\sqrt{.132662520\int|\psi'|}
 +1.000000001\left(420h^2\int|\psi'|+1700h^3\int\psi\right)
 <1.237904\,10^{-9}.
$$
The same bound holds for both finite angular projections, with all radial functions.

The [signed density and scalar covector proof](../notes/2026-12-07-e68bc6c3-R487-locked-phase-volume-and-signed-density.md) supplies $\|\Phi_z\|<2.254315$, $|\Phi_\eta|<3.7$ and $\Phi_\kappa=0$ at the same physical point. In the R517 product norm on $X_m=(z,16\delta\eta,\delta\kappa)$ this gives $\|\Phi|_{X_m}\|<2.266145$.

## Bordered inverse and physical parameter size

Let $B_m$ be the complete R517 operator with inverse norm $M_m$ and set $H_m=-B_m^{-1}b_d$. For the augmented data $(f,s)$ the solution is
$$
 \delta\xi=\frac{s-\Phi_X B_m^{-1}f}{S_m},\qquad
 X=B_m^{-1}f+H_m\,\delta\xi,\qquad
 S_m=\Phi_\xi+\Phi_X H_m.
$$
The two rows in the following table include the response of all meridional functions, including traces on the actual raw cap graphs.

| $m$ | $M_m$ | $\|H_m\|$ upper | $|\Phi_X H_m|$ upper | $|S_m|$ lower | $|S_m|/\sqrt h$ lower |
|---:|---:|---:|---:|---:|---:|
| 3 | $4690.576$ | $5.806479\,10^{-6}$ | $1.315833\,10^{-5}$ | $2.575989\,10^{-5}$ | $.01318906$ |
| 7 | $3091.614$ | $3.827119\,10^{-6}$ | $8.672806\,10^{-6}$ | $3.024540\,10^{-5}$ | $.01548564$ |

For the inverse bounds use the Euclidean product of the R517 Riesz norms with $|\sqrt h\,\delta\xi|$ on the input and the absolute physical phase in radians on the output. Put $A_m=\|H_m\|/\sqrt h$, $V_m=\sqrt h/|S_m|$, $P=\|\Phi_X\|$. Componentwise solution bounds are given by the positive matrix
$$ \begin{pmatrix}M_m(1+A_m V_mP)&A_m V_m\\ V_m P M_m&V_m\end{pmatrix} .$$
Its Frobenius norm gives the stated estimates.

For the specific old weak Newton datum the [signed singular directions](../notes/2026-12-07-e68bc6c3-R487-transported-particular-traces.md) give $\|B_m^{-1}f\|<3.264217\,10^{-8},\,3.908859\,10^{-8}$. The actual phase deficit of the anchor is zero. The resulting estimates for $|\delta\xi|$ are $.002872$ and $.002929$, while the old $X_m$ block of that particular solution has norm below $4.931601\,10^{-8}$ and $5.029716\,10^{-8}$. These physical $\xi$ estimates exceed the proved preserving window $2.34375\,10^{-7}$. They leave the size of an admissible nonlinear correction open. Angular modes $j>m$, their coupling through this inverse, stronger field regularity, and the full nonlinear root remain to be verified.

[Directed calculation](../notes/2026-12-07-e68bc6c3-R487-thin-turn-physical-phase-border.mjs) · [Price receipt](../notes/2026-12-07-e68bc6c3-R487-thin-turn-physical-phase-border-receipt.json) · [R517 physical low blocks](R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md) · [R522 actual weak metric rows](R522-the-physical-log-metric-column-can-replace-the-amplitude-column-in-two-complete-radial-borders.md)

## A compact trial on the wider physical shell

Use the same profile at $h=1/3072$ and $a=1/1024$. The complete type-preserving interval is now $|\xi|\le 2\,10^{-5}$. There is no need to bound the weak response by $M_m\|b_d\|$ on this wider support. In the physical nonorthonormal basis $\cos(3j\theta)$, let $D,S,L$ be the matrices such that the field part pairs with a test $\varphi$ as
$$
 \int\{(D z'+S z)\cdot\varphi'+(S^Tz'+Lz)\cdot\varphi\}\,d\tau .
$$
In particular $D_{ij}=\langle(-C/W^{3/2})\cos(3i\theta)\cos(3j\theta)\rangle$. The three weak metric moment vectors $b_0,b_1,b_2$ multiply respectively $d'\varphi',d'\varphi,d\varphi$, with $b_{0,i}=\langle-W^{-1/2}\cos(3i\theta)\rangle$. Select at the northern true root a fixed real dyadic vector $a_m$ approximating $-D^{-1}b_0$ and a dyadic vector $q_m$ approximating $S^Ta_m+b_1$. The selected numbers and their actual residual bounds are in the receipt. The trial is $z_{\rm tr}=d\,a_m$, $\delta\eta_{\rm tr}=\delta\kappa_{\rm tr}=0$. It vanishes in neighborhoods of both cuts and gauge rows. One integration by parts of $q_m d'\cdot\varphi$ gives
$$
 \begin{aligned}
 p&=(Da_m+b_0)d'+(Sa_m-q_m)d,\\
 q&=(S^Ta_m+b_1-q_m)d'+(La_m+b_2)d .
 \end{aligned}
$$
These formulas test the selected trial directly, including the actual $\chi F/C$ terms. No claim of exact angular divisibility by $C$ is used.

Write $H=\operatorname{diag}(1,\tfrac12,\ldots,\tfrac12)$ and measure each of the four vector coefficients in the dual norm with weight $H^{-1}$. The verified maxima on the complete shell are $(.000466248,.894899,.000773837,2.116690)$ for $m=3$ and $(.000572897,.894905,.001180150,2.116697)$ for $m=7$. To obtain them, reconstruct the actual balanced physical scalar on every meridional interval in the shell and near the true root, and evaluate $\cos$ and $\sin$ moments through index $14$ on 1024 true angular nodes with the full $.045$-strip alias bound of R522. All 30 closed meridional pieces in the padded shell contribute. The full locked interval for $c_*$ and the off-shell determinant error $2.34\,10^{-9}$ are included. Denote the four bounds by $P_1,P_0,Q_1,Q_0$. Then
$$
 \|B_mz_{\rm tr}+b_d\|\le P_1\|d'\|_2+P_0\|d\|_2+
 1.000000001\big(Q_1\|d'\|_1+Q_0\|d\|_1\big).
$$
Here $\|d'\|_2^2\le h^3\|\psi'\|_\infty\|\psi'\|_1$, $\|d\|_2^2\le h^5\|\psi\|_\infty\|\psi\|_1$. The full projected weak residuals are below $2.888497\,10^{-10}$ and $3.486580\,10^{-10}$, respectively. Both trial product norms are below $1.119431\,10^{-6}$. Use $2.254315$ on this explicit scalar and $2.266145M_m$ on the remaining weak residual. This gives phase feedback smaller than $5.593884\,10^{-6}$ and $4.966264\,10^{-6}$. Against the direct two-foot value $>.0003052636555$, the actual unscaled Schur lower bounds become
$$
 |S_3|>.00029966977,\qquad |S_7|>.00030029739.
$$
For the particular currently known old-block corrections the corresponding bounds on $|\delta\xi|$ are $.000247$ and $.000296$. The available finite physical interval here is $.000020$ in each direction.

[Complete compact trial and signed moment validator](../notes/2026-12-07-e68bc6c3-R487-compact-primal-phase-column.mjs) · [Projected vectors and true full shell receipts](../notes/2026-12-07-e68bc6c3-R487-compact-primal-phase-column-receipt.json)


## A common smooth control whose two particular metric steps stay inside the type window

Use a single log-radius direction $d=h^2\psi((R-\tau)/h)$ with $h=a=1/256$, $\ell=7/32$ and $\epsilon=1/1024$. In the dimensionless variable take the piecewise constant function $s$ with successive values $+1,-1,+1$ on intervals of lengths $\ell,2\ell,\ell$ starting at $a$, zero elsewhere. Convolve $s$ with any fixed nonnegative smooth unit-mass kernel supported in $[0,\epsilon]$ and let $\psi$ be its double primitive from the left. Both moments $\int s$ and $\int y s$ vanish. Hence $\psi$ is smooth and supported in $[a,a+4\ell+\epsilon]$. The unsmoothed primitives are nonnegative for the second primitive and have one interior sign change for the first. Direct integration and contraction under convolution give
$$
 \|\psi''\|_\infty\le1,\quad \|\psi'\|_\infty\le\ell,\quad
 \|\psi'\|_1\le2\ell^2,\quad \|\psi'\|_2^2\le4\ell^3/3,\quad
 \|\psi\|_\infty\le\ell^2,\quad \|\psi\|_1=2\ell^3,\quad \|\psi\|_2^2\le2\ell^5 .
$$

For the singular optical term use the same true north endpoint and R516 endpoint derivative as in the first part. For each of the three constant intervals divide into 256 equal pieces and enlarge each integration argument on the right by $\epsilon$. Evaluating $1/\sqrt{-k(R-hy)/h}$ on those closed boxes encloses every translated step entering the convolution. On the whole interval up to the genuine root, the bound for $|uX/C+Fv_\tau/(CW)|$ is $.022666998$ by the full angle boxes, so the positive and negative mass in the leading integral can respectively be multiplied by $\exp(-A h(a+4\ell+\epsilon))$ and $\exp(A h(a+4\ell+\epsilon))$. The regular terms are bounded by
$$
 e^{Ah(a+4\ell+\epsilon)}\left(39h^2\cdot2\ell^2+109h^3\cdot2\ell^3\right).
$$
Multiplication by the genuine two-foot endpoint weight $2\cdot .88967364/1.154693$ gives the physical direct lower bound $.01160106138$. In the actual support $w>1.59065983$ and $-k>.00003360192$. Thus every $|\xi|\le.000024$ preserves negative sign there and the unperturbed metric and germs elsewhere.

The compact trial from the previous section, tested on all 65 intersecting meridional pieces, gives the following estimates. The Riesz norm is the material $H^1$ norm including both real raw caps, two gauges and the normalized $\eta,\kappa$ unknowns.

| actual finite angular block | compact-trial residual upper | phase feedback upper | signed Schur absolute lower | particular $|\delta\xi|$ upper |
|---|---:|---:|---:|---:|
| $j=0,\dots,3$ | $1.538362\,10^{-7}$ | $.001771126$ | $.0098299358$ | $7.525166\,10^{-6}$ |
| $j=0,\dots,7$ | $1.795445\,10^{-7}$ | $.001393818$ | $.0102072440$ | $8.678192\,10^{-6}$ |

Write $E_m$ for the compact-trial residual upper and use that its $\eta$ coordinate vanishes. The added $\eta$ component costs at most $|\delta\xi|M_mE_m/16$ above the earlier particular bound. Therefore $|\delta\eta|<1.941667\,10^{-9}$ or $2.115303\,10^{-9}$, respectively. Since $\sup |c_1'|/w^2<1833.044332$, the combined normalized logarithmic second metric derivative is below $6.534\,10^{-6}$ or $7.308\,10^{-6}$ after adding $|\delta\xi|/(1.59065983)^2$. Even on the shell, using the global $w<1.722$ gives the conservative unweighted change $|\delta k|\le1833.044332(1.722)^2|\delta\eta|+|\delta\xi|<.0000203$, below the proved local negative margin. Off the shell there is only the original allowed R487 $\eta$ change, and the southern parameter stays fixed. Thus the entire linear metric step stays in the two-turn family in both cases.

These statements concern the particular Newton directions of the two finite angular systems at the R516 anchor. They use the same actual profile, with each system's own solution and scalar parameters. A nonlinear zero and the untruncated angular equations remain open.

[Complete signed profile selection and compact trial](../notes/2026-12-07-e68bc6c3-R487-broad-positive-negative-positive-phase-column.mjs) · [Selected true full-shell receipt](../notes/2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json)

## Two derivatives of the original unbordered particular field on the negative band

For the R517 correction before the new $\xi$ direction is added, the complete meridional weak equation also yields
$$
 \sup |z_\tau|/w <1.842\,10^{-7},\ 5.253\,10^{-7},
 \qquad \sup |z_{\tau\theta}|/w^2 <1.227\,10^{-6},\ 7.784\,10^{-6},
$$
respectively. These are uniform over the true negative band and all angles. To evaluate $p(t)=D z'(t)+S z(t)$, use a test vanishing at both outer cuts whose one-sided limiting values differ by one at $t$. The left and right profiles at distance $d_s$ from the corresponding cut are proportional to $\pm e^{-\lambda|s-t|}(1-e^{-2\lambda d_s})/[2(1-e^{-2\lambda d_t})]$. The two integrations by parts retain the true signed metric and KW source projections and the derivative-test coefficient at $t$. Eliminate the remaining value $z(t)$ with the Neumann Green evaluation profile for $-\partial_\tau^2+o_j^2$, where $o_0=1,o_j=3j$ otherwise. Propagate the entrywise Gram matrix of these two tests over all 11906 radial leaves using the exponential recurrences with exact dyadic rates. Use the $1+9j^2$ material norm in the Gram integrand. The small matrix $D(t)$ is inverted by a full interval Neumann check before applying the angular evaluation vectors. The 4789 retained leaves cover both true endpoint circles. The body is written for $n_*+c_*1+\kappa_*e_\kappa$ to keep the two known source directions out of the estimate. The [transport checker](../notes/2026-12-07-e68bc6c3-R487-left-singular-particular-at-the-lock.mjs) bounds its product norm by the term called field there, before adding the positive constant-shift price. Both reported derivatives are unchanged by the shift. The actual body input is $7.620\,10^{-9}$ in the normalized material $L^2$ norm. The four rate choices are separate valid enclosures, so their cellwise minimum is valid.

[Directed jumped tests and full angular cells](../notes/2026-12-07-e68bc6c3-R487-meridional-jump-dual.py) · [Two meridional receipts](../notes/2026-12-07-e68bc6c3-R487-meridional-jumps-receipt.json)

The pure finite log-metric remainder of these two phase-selected steps, with the scalar and original metric parameter held at the anchor, is below $8.580\,10^{-15}$ and $1.142\,10^{-14}$ in the full material weak norm. [Exact determinant expansion and rational prices](../notes/2026-12-07-e68bc6c3-R487-broad-phase-gauss-remainder.md)

The full phase-bordered corrections now have all three negative-band physical Hessian entries enclosed on every meridian. The combined scalar and metric jet norm is below $7.205\,10^{-6}$ at $m=3$ and $1.451\,10^{-5}$ at $m=7$. The actual localized nonlinear area contribution of the phase shell costs $2.362\,10^{-12}$ and $5.480\,10^{-12}$ respectively. [Continuous physical Hessians and complete weak northern remainder](../notes/2026-12-07-e68bc6c3-R487-negative-strong-phase-step.md)
