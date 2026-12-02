# R9030. 原冻结度量的精确中央环带可嵌入同一厚闭体

**已证明。** 这是保持全时10% reach、5%材料位移与严格像变化的完整闭体上的正宽精确中央环带；原完整度量的外域误差尚未消除，本题仍未完成。

## Statement

Use the complete original body of R9009 and its original fixed registered tensor $e(y)\,dy^2+\rho(y)^2d\theta^2$. This construction attaches a positive-width smooth embedded exact isometric annulus of that tensor through its actual central parabolic latitude to a complete connected $C^2$ body. Both original cylindrical collars survive, including the two distinct image marks. For sufficiently small surgery widths the phase family has material displacement at least .06910, different endpoint images and reach greater than .1258275. Its marked diameter is less than 1.25795. The unchanged exterior retains the original fixed-metric error; the theorem gives no global one-ppm estimate.

## True central scalars and period

The original target already has a unique transverse zero on the R9023 central belt. Tighten it to the interval of halfwidth $1/(8\,10^9)$ around .5000615498329183. The speed is evaluated from the literal bf907 256-span original controls with the normalized angular-registration transverse derivative. Throughout this smaller enclosure,
$
 |\rho-.358080077628|<3\,10^{-10},\qquad
 |\rho_s-1.0000284840576|<4\,10^{-11}.
$
Write $r=\rho(\xi),p=\rho_s(\xi)$. The smaller endpoint curvature signs follow independently of the scalar fit.

For the periodic integration error put $v=3u$, take $|\operatorname{Im}v|\le1$ and use 256 equally spaced real nodes. On this strip each native harmonic is bounded in modulus by 8. The source checks the absolute coefficient sums of $V=X_y, A=X_{yy},W=X_u,W_y,W_{yy}$ componentwise below 100 and checks $|W_r|,|W_z|<.03,\ |W_\theta-r_\text{meridian}|<.01,\ .35<r_\text{meridian}<.37$. Thus $W\cdot W$ stays in the right half-plane, and its holomorphic square root satisfies $.3<|s|<.5$. From $s_y=W\cdot W_y/s$ and $s_{yy}=(W_y\cdot W_y+W\cdot W_{yy}-s_y^2)/s$ use bounds $10^5,4\,10^{10}$. Along a complex path from zero a physical longitude has length below $(2\pi+1)/3$. The normalized speeds $U_u,U_{uy},U_{uyy}$ are bounded by $2,10^6,2\,10^{12}$, the two primitives by $3\,10^6,5\,10^{12}$. These bounds, the formulas in the consumer and $|1/U_u|\le2$ give $10^{27}$ as a common upper bound on the absolute values of the final metric-moment integrands including the first meridional derivative. If $f$ is periodic analytic there and $|f|\le M$, its Fourier coefficients are bounded by $M e^{-|k|}$. The full-period trapezoidal mean error is at most $2M/(e^{256}-1)$. For the even mean-zero speed derivatives, summing the omitted and aliased coefficients of their primitives gives at most $8 M e^{-128}/(1-e^{-1})$, including normalization by $1/(3k)$ and the value at the origin. For the means use $M=10^{27}$, for which $2M/(e^{256}-1)<10^{-48}$. For the two primitives use their own input bound $M\le 2\,10^{12}$, for which $8M e^{-128}/(1-e^{-1})<10^{-37}$. The consumer adds these respective allowances outside its directed arithmetic. The exact meridian positions use directed Simpson with 16384 panels per nonempty half. A central point bound on $p$ transfers to the root by $\partial_y \rho_s=-\sqrt e\,\rho K_g$, the existing bound $|K'_g|<59$ and the refined root width.

Set $c=-.0015(1+.1\cos3\theta)$, $\tau=B\sin3\theta$, $k_g=-p/r$ and $\kappa=(k_g^2+c^2)^{1/2}$. The Frenet equations in $\theta$ have angular velocity $\omega=(rB\sin3\theta,0,\sqrt{p^2+(rc)^2})$. The reflection argument of R9027 applies, since curvature is even and torsion odd about each symmetry meridian. Trace zero over $L=2\pi/3$ makes the product of the two plane reflections a genuine 120-degree rotation, so the frame and position close after three sectors. Tangent comparison to the round curve proves embeddedness as in R9027. For $n=e_{\rm rad}\times T$,
$
 e_{\rm rad}=(k_gN+c\mathcal B)/\kappa,\quad
 b=-\left(B-\frac{.00045p}{p^2+(rc)^2}\right)\sin3\theta,\quad a=b^2/c.
$
The old wide test $B\in(.074,.095)$ gives the uniform parabolic shape-operator bound $ |c+b^2/c|<6.69$.

The fine 65536-step 80-bit fixed-point period at the nominal $r,p$ brackets $B$ between .08452545 and .08452745, with nominal traces $-2.4717599337\,10^{-9}$ and $+2.4428428017\,10^{-9}$. For $\omega$ and its first two derivatives use $M_0<1.01,\ M_1<.104,\ M_2<.31$. The midpoint Duhamel bound on the trace is $3L h^2(M_2/24+M_0M_1/6)<2.1\,10^{-10}$, $h=L/65536$. Perturbing the two target scalars contributes at most $3L\sqrt{(.095\,3\,10^{-10})^2+(4\,10^{-11}+.36(.00165)^2\,3\,10^{-10})^2}<3.2\,10^{-10}$. The fixed-point cosine, square-root and exponential estimates of R9027 apply to the smaller entries and step, with residual below $10^{-9}$ on the trace. The signs remain opposite.

## Whole-angle jet comparison

Define $d_0=\Gamma-X(\xi,\theta)$, $d_1=\sqrt{e(\xi)}e_{\rm rad}-X_y(\xi,\theta)$ in registered coordinates. Rotate the initial threefold axis onto the original vertical axis and align the initial tangent with the positive $y$-direction. Set the mean central height equal to the original registered mean. Choose any root in the fine bracket. All such roots obey the following bounds:
$
 \begin{array}{c|ccc}
 &\|d\|_\infty&\|d_\theta\|_\infty&\|d_{\theta\theta}\|_\infty\\ \hline
 d_0&.000009&.00008&.001\\
 d_1&.00043&.0015&3.5
 \end{array}
$
The numbers are Euclidean vector-norm upper bounds.

Here is the error allowance for the integer Frenet integration used in this comparison. The broad scalar and fine-period enclosures give
$\|\Delta\omega\|<3.59\,10^{-7}$ from the exact nominal $r,p,B_0=.08452645$. Orthogonal Duhamel propagation to $\theta\le L$, the midpoint error and fixed-point arithmetic give frame norm error less than $7.56\,10^{-7}$. Position accumulation uses the trapezoidal integral of $rT$; $\|T''\|<2$, so its quadrature adds at most $rLh^2/6$. Integration of the frame error linear in $\theta$ gives total raw position error below $2.86\,10^{-7}$, including the negligible integer rounding of positions. Integrating the raw positions once more for their sector mean gives the same bound plus $Lh^2/8$. The true rotation axis is $(M_{32}-M_{23},M_{13}-M_{31},M_{21}-M_{12})/\sqrt3$. Its error is at most $2/\sqrt3$ times frame error. The initial tangent is perpendicular to that axis by the initial reflection symmetry. Alignment with rows $T_0\times\text{axis}, T_0,\text{axis}$ therefore has operator error below $1.24\,10^{-6}$. Raw positions have norm below .751. The horizontal origin is obtained by dividing the complex aligned terminal displacement by $e^{iL}-1$; the height offset subtracts the aligned sector mean. These operations give position error below $3\,10^{-6}$. The table consumer adds $2\,10^{-6},2\,10^{-6},4\,10^{-6},6\,10^{-6}$ to the nominal angular first and second, transverse first and mixed derivatives respectively, plus the angular-registration uncertainties displayed in the code. Those allowances include the frame and alignment errors, $B$'s effect on $b$, division by positive $\kappa$, and binary64 conversion. The independent consumer recomputes every nominal Cartesian entry with directed intervals, starting with the dyadic integer frame and position values. It uses directed trigonometric functions at every exact angular node, positive square roots and full interval alignment, translation, averaging and Darboux formulas. It compares the actual binary64 outputs to these enclosures. The largest discrepancy in any of the five arrays is below $5.0\,10^{-15}$, within the $10^{-13}$ padding.

Cover a full $2\pi/3$ sector by 8192 native longitude cells. Use the exact rational spline controls and enclosed true meridian on the refined radial root interval. The side computations enclose $|U-u|$ by $(22/21)\sup|U_u-1|$, and $|U_y|$ by $(22/21)\sup|U_{yu}|$; both primitives vanish on the two original reflection planes. Use the fixed normalized speed and its derivatives to evaluate all registered derivatives. Each exact angular node lies within the stated shift of the integer frame sample. To pass to whole-angle bounds, $|X_{\theta\theta\theta}|<1.05$ and $|X_{y\theta\theta}|<2$ for the original registered central trace. The new corresponding bounds are .5 and 1.4, directly from Frenet and Darboux differentiation. The nearest periodic registered node is at distance less than $1.001(22/21)/8192$. Integrate the second and third derivative bounds successively; the old registered mean-height difference from the meridian is below $.001\sup |U_u-1|$. The whole-angle table follows.

## The finite closed surface and its reach

Write $h=y-\xi,\ W=.04$. The radial cutoff $w$ equals one on $|h|\le W/10$ and zero on $|h|\ge W$. In between, $w=(1-v)^3(1+3v+6v^2)$, $v=(|h|/W-.1)/.9$. First consider $\overline Y=X+w\,d_0+hw\,d_1$. On the entire supported belt the original registered shell has $|X_y|>.85,\ |X_\theta|>.30,\ |\cos\angle(X_y,X_\theta)|<.1$, Hessian vector norms bounded by $14,3,1$ in the order $yy,y\theta,\theta\theta$, and both principal curvatures have absolute value less than 6.2. These estimates use the complete physical original field on the belt and its full angular-registration terms. They include both reflected halves.

The rational cutoff computation gives
$
 |hw|<.013,\ |w+hw'|<1.01,\ |2w'+hw''|<141,\ |w'|<53,\ |w''|<4500 .
$
It follows that $\|\overline Y-X\|<.00002$ and the operator norm of its differential change measured in the original physical metric is below $a=.0016$. For example the two coordinate differential errors are at most $53\|d_0\|+1.01\|d_1\|$ and $\|d'_0\|+.013\|d'_1\|$. The squared norm is bounded by the sum of their squares divided by $.85^2,.30^2$, respectively, all divided by .9. The surface-normal difference is at most $a/(1-a)$ by projecting the new tangent plane onto the old one. For second-form estimates, the norm of a form with coordinate bounds $A,B,C$ in the old metric is bounded by $(A/.85^2+2B/(.85\,.30)+C/.30^2)/.9$. Apply this to the Hessian change and to the old Hessian multiplied by the normal difference. Finally divide by $(1-a)^2$ for the new metric. The resulting curvature bound on $\overline Y$ is strictly below 7.93.

At the central ring correct the remaining pure radial second jet. Put $d_2=Y^{\rm CK}_{yy}(\xi,\theta)-X_{yy}(\xi,\theta)$, where $Y^{\rm CK}_{yy}=(e_y/(2\sqrt e))e_{\rm rad}+ea n$. For small $\delta>0$ add
$
       w(h)d_2(\theta)\int_0^h(h-t)(1-(t/\delta)^2)_+^3\,dt .
$
The resulting maps have the full Cartesian two-jet of the original-metric Cauchy solution at the ring. They converge to $\overline Y$ in $C^1$. Outside $|h|\le\delta$ the added second derivatives tend uniformly to zero. Inside it, the shape operator tends uniformly to a convex interpolation between the limiting central shape operator and the exact parabolic operator, since first and mixed jets match there. Operator-norm convexity, the parabolic bound 6.69 and the global old reach therefore give $|\kappa|<7.93$ for sufficiently small $\delta$. Now insert the actual noncharacteristic analytic Cauchy continuation of the original metric on a still narrower core. Equal two-jets make a compact tapered replacement arbitrarily small in $C^2$. Compactness in angle gives a positive common width. Both first-order budgets and the strict curvature bound survive. All changes vanish on the original collars.

To see that the complete unmarked surface has reach at least $r_*=.1259$, fix the original reach $R=.1265$, displacement bound $d_*=.00002$, and differential difference $a=.0016$. For an old chord of length $d\ge.15$ the new tangent-ball margin is at least
$
       (d-2d_*)^2-2r_*\left(\frac{d^2}{2R}+\frac{a}{1-a}d+2d_*\right)>0 .
$
The exact rational expression is positive at .15 and increasing thereafter. For $d\le.15$, project its straight segment onto the original body. At parameter $t$, the distance $b$ to the old surface satisfies $(R-b)^2+t(1-t)d^2\ge R^2$: average the squared distances of the endpoints from the radius-$R$ tangent-ball center on the side of the point's projection. The projected path has length at most $2R\operatorname{atanh}(d/(2R))$, by the nearest-point derivative bound $R/(R-b)$. The new intrinsic distance is at most $1+a$ times this quantity, less than $\pi/(2k)$, $k=7.93$. A minimizing unit-speed surface geodesic of length $s$ has ambient acceleration at most $k$. Its chord has length at least $2\sin(ks/2)/k$ by integrating $\gamma'(v)\cdot\gamma'(s/2)\ge\cos(k|v-s/2|)$. Its component in either initial surface normal is at most $(1-\cos(ks))/k$, by integrating $|\gamma'(v)\cdot n(0)|\le\sin(kv)$. These give the tangent-ball inequality with radius $1/k>r_*$, and also exclude coincident points. The complete compact immersion is therefore embedded with the asserted reach.

The directed original diameter bound is $D_X<1.2579$. The new unmarked diameter is less than $1.2579+2d_*$. The same two rigidly transported R9009 marks contribute at most $2\,10^{-9}$ to diameter. Their existing transfer bound gives $\operatorname{reach}\ge r_*(1-3\,10^{-6})^2/(1+3\,10^{-6}+.0045r_*)>.1258275>.1D$. The old outer centered triples remain physically unchanged, hence retain their displacement lower bound .06910. The two inner distinguished Hölder exponents and their different marked chord lengths retain strict image change. The original separation of marker supports from the shells survives the uniform positional perturbation. Compact angular translation gives the required spatial $C^2$ time continuity.

## Reproducibility and complete receipt

The immutable R9009 source commit is `4ceb0a5d2070bc7b3352780d797f506f4acaae02`. The 256-span coefficient SHA-256 is `bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411`. All predicates completed together on GitHub Actions run `46907971407`, attempt 3, job `143559108086`, at event `88d4126074c2f4cb4eacd401aae82f1f6b46e5fe`. The public pull at 14:59:29.927688 UTC reached `77b7b115e9928a55086d1174ee67f9fdd5f687c2` with both rule blobs unchanged.

The original refined radius enclosure was [0.35808007749306703, 0.35808007776271705] and the derivative enclosure [1.0000284840528473, 1.0000284840624056]. The fine nominal period traces were the integers `-2988174403767423` and `2953215736203611` over the common denominator `1208925819614629174706176`.

The directed norms for the zero-order jet, its first two angular derivatives, the first radial jet difference, and its first two angular derivatives were below 0.000007118526, 0.000023263028, 0.000323599, 0.0003070620, 0.0007080640 and 3.4 inclusive on the last upper bound. The old registered first-vector lower bounds were 1.0734173 and 0.31392417. The angle cosine was below 0.00425833. The three old Cartesian Hessian upper bounds were 7.984104, 1.153200 and 0.404740. The two positive-definiteness margins for curvature 6.2 were 1.489954 and 1.117177. The rational budget bounded the limiting perturbed belt curvature by 7.098635 and the near intrinsic distance by 0.177386. The far-chord margin at .15 exceeded 0.00002412012. The marked lower reach was 0.12582757950 and the marked upper diameter 1.257940002. The sharper original diameter audit itself gave 1.257334813518752.

At a specific finite quadratic-surgery scale of 0.00001, the separate sampled physical audit measured maximum supported Gram discrepancy 0.000103896044, whole-shell discrepancy 0.011690711472, largest sampled absolute principal curvature 6.6750890 and sampled twice-norm 1.25658132. The existential final analytic-core insertion does not identify this finite scale as a certified one.

All sources below reside in the [central-shoulder source directory](../Astra-visible-flex-fdae9923-20261202/central-shoulder/). The original three scalar and integer consumers and the complete command lines are pinned by the event workflow. Checked-in sources suffice to regenerate the checks; their outputs and arrays are unnecessary.

| Source | SHA-256 |
|---|---|
| audit_original.py | `90124145cb2e157d7aa54cabcaee101b6d0944b07ee0239d3c54fc7c1db2c7b1` |
| matched_center.py | `6d8484f18d3fc644312c1616ddc126d3bc014994e0070b31d13a5d3a93e49eaa` |
| matched_trace_interval.py | `15b2b672b3bb7dc0a65eb80372801a0534fcad3cb77b4bd4c9bf57e9c6a7e2e2` |
| original_diameter_interval.py | `26c5d89a2e9e555ee7131ecc62ac04a208ea6a39178c22988d60e034133452cc` |
| central_scalar_precision.py | `97d9a9e9b14863e3fa7a21a1616f720537a494cc7617fc8ed176f9e859dacf07` |
| matched_frame_interval.py | `73cc90fe4badc2710be771900e929c65ddfafd5f46561a675ae30dbb1ea52e6b` |
| central_jet_comparison.py | `3e231cb8bd5777385f45f862ea13974ba83b01e6cd9c68b03beeddc438844a10` |
| original_shoulder_interval.py | `cb4060713d54f9de3467139e2746d1672cb1bf2ec36316ade8c75cd025468edb` |
| matched_transfer_budget.py | `7f80aff9ca8245f99746641ad84d024103265627e3476f0700bc053f5a35e1bd` |

The independent post-integer guard SHA-256 is `1a115bfe8487096cf3a1a2b543a7679159b777a6971067b1ac84253d89331f5a`. Run `46910963519`, job `143565945156`, event `4b27d7d06ef079c97277cc07c0d5f240e4e886ed`, passed the guard and repeated the entire set of preceding predicates. Across all 8192 nodes its five maximum absolute component discrepancies were below 3.081e-15, 2.221e-15, 1.499e-15, 4.997e-15 and 2.887e-15. The public pull at 15:08:51.737775 UTC reached `dee2d5aa8a030cf6abeba98c997e7a96a14da837` with the same two rule blobs.

Published from the complete proof at commit `c46b1a7daebd606a25a7d7c03b8b6196986459e6` (blob `f5459aa0f504a46844186a589da577a5c8eec929`). Root read both the complete argument and the actual [final interval-consumer run](https://github.com/Rogerhu12/math-research-public/actions/runs/46910963519), including the directed nominal-value guard. The earlier [R9027 closed-circle argument](R9027-threefold-central-closed-cauchy-circle.md) supplies the reflection and no-screw closure used above.
