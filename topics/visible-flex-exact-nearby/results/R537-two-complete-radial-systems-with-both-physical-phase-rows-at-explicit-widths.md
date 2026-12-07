# R537. Two prescribed phase differentials at both finite angular levels

At the physically locked R516–R517 point use the broad profile $d_B$ with $h=a=1/256,\ell=7/32$ from [R528](R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md), and the second profile $d_T=\delta^{9/2}\psi((r_N-\tau)/\delta)$, $\delta=2^{-24}$, from [R533](R533-a-quantitative-thin-physical-metric-column-for-the-second-phase.md). The two outputs are the actual physical rotation differential $\Phi$ in the normalization of R528 and the signed finite-part mean $b$ of [R529](R529-two-physical-annuli-prescribe-the-rotation-and-the-complete-signed-phase.md). Each entry below includes elimination of the complete radial field, both true raw caps and the original center, amplitude, metric $\eta$ and auxiliary $\kappa$ equations **in the indicated finite angular space**.

| material modes $\cos(3j\theta),0\le j\le m$ | broad $b$ entry | thin $b$ entry | absolute thin $\Phi$ upper | absolute broad $\Phi$ lower with $b$ held fixed |
|---|---:|---:|---:|---:|
| $m=3$ | $(4.7999\,10^8,1.116\,10^9)$ | $(.000214869,.012556971)$ | $4.348\,10^{-19}$ | $.00982767$ |
| $m=7$ | $(4.8023\,10^8,1.116\,10^9)$ | $(.000214869,.012556971)$ | $3.320\,10^{-19}$ | $.01020551$ |

Thus both actual two-by-two Schur matrices are nonsingular. Each assertion holds in its own angular space and includes every radial degree of freedom. No row of one space is used to solve the other. The entries are differential data at the same point. A finite metric step requires new curvature, phase and nonlinear residual estimates.

## Signed direct metric prices, including moving endpoints

The unit broad fixed-field entry is in $(483649708.567,1112231397.644)$. The signed, complete thin entry before field response belongs to $(.0002148710659885,.012556968921041)$ by R533. The perturbed field in either radial solve can use the original metric column $\eta$, which moves the turning circles. Its direct contribution must also be retained. [Broad direct physical calculation](../notes/2026-12-07-e68bc6c3-R529-broad-physical-mean.md)

Here are details of the new amplitude-column bound. On 7594 closed material intervals, the signed real base curvature and the first two derivatives of $c_1=\partial_\eta u$ are enclosed directly from the three exact cubic Hermite charts of R487. The real negative interval is contained strictly between each chart's first transition and its northern mass correction. The two companion cubics, the amplitude cutoff, and the physical logarithmic-radius bump therefore suffice on this interval. The south radius repair has disjoint support. The flat switch tail $0<y<1/64$ costs respectively $10^{-27},10^{-23},10^{-19}$ for the value, first derivative and half-second derivative in the dimensionless coordinate. These follow by differentiating the logistic switch and maximizing $y^{-j}e^{-1/y}$ at $1/64$, $j\le4$. Reflect at the other end. The physical bump tails $|y|\ge.995$ use its explicit exponential and derivatives, with $(1-y^2)^{-6}\exp[-1/(1-y^2)]$ increasing up to the inner endpoint there. The real primitive of $u$ gives a radius enclosure from the true southern turning-circle radius. The lower envelope satisfies $-k>4.50\,10^{-5}$ over the remaining middle interval. The two omitted inner lengths lie in $(1.98,2)\,10^{-5}$.
[Exact amplitude chart](../notes/r508_physical_material_integral/broad_amplitude_chart.py) · [Closed material grid](../notes/r508_physical_material_integral/broad_amplitude_grid.py)

On the middle intervals the exact density in the material coordinate is
$$
 a k_\tau^2/q^{5/2}+b_1 k_\tau/q^{3/2}+c/q^{1/2}+d q^{1/2},\qquad q=-k ,
$$
where $a=Q/32,\ b_1=-Qg/8,\ c=Qg^2/8-3w^3\det B/(2W^{3/2}),\
d=-w/(2\sqrt W)-(\partial_\theta\log W)^2/(8Q)$.
For $\gamma=\partial_\eta\log w$ use $|\gamma|<1.235$, $\dot u=c_1,\ \dot q=c_1',\ \dot k_\tau=-c_1''$. Insert these changes in the displayed expression, including the four coefficient derivatives. Per-cell absolute prices integrated over all 7594 intervals give $4.229875\,10^{10}$ after division by $3\pi$. For example $|g|\le |u|+2|p|(|k|/w^2+|F|/W)/|C|$, with $p=v_\tau,C=B_{\theta\theta}$. The bounds $W>.631,\,-C>.388,\ |B_{ss}|<8.16,\ |B_{s\theta}|<1.15,\ |C|<7.55$, $|p|/w<1.512,\ |v_\theta|/w<.513$ follow from R496 on the final annulus and R516's constant shift. The positive-cap metric control vanishes on the whole domain of integration. [Complete scalar-free direct middle price](../notes/r508_physical_material_integral/broad_amplitude_coarse.py)

Within each endpoint interval write $\tau=r+\epsilon t$, $\epsilon=\pm1$. Its actual speed is $r_\eta=-\partial_\eta k/k_\tau$. At fixed $t$ a coefficient therefore has variation $(\partial_\eta+r_\eta\partial_\tau)$. In particular for $\kappa=-k/t$, the $j$-th normalized coefficient of its variation lies in the range of
$$
 -\epsilon^{j+1}\left[(\partial_\eta k)_{j+1}+
     (j+2)r_\eta k_{j+2}\right],
$$
where subscripts on the right denote derivatives in $\tau$ divided by factorials. This follows by integrating along the interval from the true moving root, where the total variation of $k$ is zero. Apply this rule directly to the smooth density $t^{5/2}I(t)$ from R529, through its second time derivative. At the fixed outer material endpoint the length has derivative $-\epsilon r_\eta$. The exact additional boundary term is $-\epsilon r_\eta I(L)$. The two endpoint finite parts, including this term, cost at most $5.0260\,10^7$ and $2.405530\,10^9$. The two root motions are respectively in $(-.108139705082150,-.108139705082148)$ and $(-1.964729165811057,-1.964729165811056)$. Altogether
$$
                         |D_\eta b|<4.47546\,10^{10}.
$$
[Moving-root derivative](../notes/r508_physical_material_integral/broad_root_eta.py) · [Root Taylor data](../notes/r508_physical_material_integral/broad_root_metric.mjs)

## Field response of the full radial inverses

For the wide metric control the norms of the field responses are bounded by $.000781874,.000615376$. The non-field coordinates vanish in the explicit trial, so in the normalized product $(z,16\delta\eta,\delta\kappa)$ their joint norm is at most $M_m e_m$, with
$$
 (M_3,M_7)=(4690.576,3091.614),\qquad(e_3,e_7)=(1.538362,1.795445)10^{-7}.
$$
These are the R528 residual and inverse estimates. On the thin metric profile the exact fixed-scalar R517 weak differential has the form $f_2\gamma''+f_1\gamma'+f_0\gamma$, including all terms proportional to $F$; the frozen output flow has zero metric derivative. The complete angular root jets give $\|f\|_\infty<3.366\,10^{-16}$, $\|f_\tau\|_\infty<2.444\,10^{-7}$. Integrating against a normalized material $H^1$ test costs at most $1.415\delta\|f\|_\infty$. Consequently the normalized full product response is bounded by $1.331520\,10^{-19}$ or $8.77621\,10^{-20}$. [True thin weak source and two root responses](../notes/r508_physical_material_integral/thin_shell_field_response.py)

On the middle region differentiate the density with respect to the six field entries $(z,z_\theta,z_{\theta\theta},z_\tau,z_{\tau\theta},z_{\tau\tau})$. The last component is estimated through the projected radial equation. Its positive time mass is $P_mDP_m$ with $D=-C/W^{3/2}$. Put $S_1=B_{s\theta}/W^{3/2},\ G=(-B_{ss}+F/C)/W^{3/2}$, $V_b=(2k+3w^2F/W)/W^{3/2}$ and $n=3m$. Then
$$
 \inf D\,\|z_{\tau\tau}\|\le
 (n\|(S_1)_\tau\|+n^2\|G\|+\|V_b\|)\|z\|
 +(\|D_\tau\|+2n\|S_1\|)\|z_\tau\|+\|f\|.
$$
To bound the time derivatives use the exact off-shell identities
$$
 C_\tau=(B_{s\theta})_\theta+u(B_{ss}-C)-kp/w^2,\qquad
 (B_{s\theta})_\tau=(B_{ss})_\theta-2uB_{s\theta}+k v_\theta/w^2,
 \qquad W_\tau=-2(pB_{ss}+v_\theta B_{s\theta}).
$$
The first two follow by differentiating the scalar definitions and commuting the two coordinate derivatives. The material angular Cauchy radius $.0056<.017/3$ and the complete R496 complex coefficient bounds given above price the two angular derivatives throughout this middle region. The same signed 7594 cells give middle field costs for broad $m=3,7$ below $1630317,1846769$, respectively. For the thin fields they are below $2.758\,10^{-10},2.619\,10^{-10}$. The thin compact source is supported entirely inside the northern omitted endpoint region. Each estimate integrates the $z$ term using the one-dimensional $1.415 H^1$ trace, the $z_\tau$ term using Cauchy–Schwarz in time, and the known metric/auxiliary sources in $L^1$. [Full radial field middle price](../notes/r508_physical_material_integral/broad_low_coarse.py)

The two true finite parts of the broad field response cost less than $2109+2130$ and $4053+5165$. For the thin field the same positive inequalities apply. In the northern interval the broad jump term had allowance $1/\sqrt{ha}=256$ in $\int|\gamma'''|\,dt/\sqrt t$; the thin profile costs at most $2(\sqrt2-1)18000\,\delta^2$. All the other forcing factors are bounded by their broad positive allowances times $2.074\,10^{-13}$, while the diffuse field and scalar parameters have smaller ratios. These estimates give total two-end thin-field costs below $4.421\,10^{-10}$ and $1.072\,10^{-9}$. [Finite part formula and full projected equation on the root collars](../notes/2026-12-07-e68bc6c3-R529-broad-field-root-finite-parts.md)

## Assembly at fixed $b$

Add the direct control derivatives, the middle and endpoint field costs, and $D_\eta b\,\delta\eta$ with the normalized parameter bounds. This proves the first two columns of the table. Write the resulting entries $B_W,B_T$ and the two true rotation entries $P_W,P_T$. The R528 complete product covector has norm $2.266145$. The direct physical thin rotation is less than $1.33\,10^{-19}$, so this covector times the corresponding product norm bounds its feedback. On the constraint $B_W\,d\xi+B_T\,d\zeta=0$, the broad rotation entry is
$$
                           P_W-P_T B_W/B_T.
$$
The correction to the known broad phase lower bound costs less than $2.258\,10^{-6}$ or $1.724\,10^{-6}$. This gives the last column of the table at the fixed, realized shell widths. [Decimal assembly with outward rounding](../notes/r508_physical_material_integral/two_phase_schur_prices.py) · [Short receipt and reproducibility parameters](../notes/2026-12-07-e68bc6c3-R537-complete-low-phase-prices.json)

The regular positive caps and the linearized raw matching in this calculation are those of the R517 and R528 low blocks. A complete deformation with two open grips still requires a full-angular nonlinear solution with its geometry and boundary data controlled.
