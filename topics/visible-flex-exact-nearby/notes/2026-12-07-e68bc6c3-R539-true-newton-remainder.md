# The actual complete radial Newton step has a smaller nonlinear residual

Fix the two pairs of control parameters from [R540](2026-12-07-e68bc6c3-R540-first-order-physical-foot.md). Use the smooth comparison field $X_0=(v_b-q_m+\Gamma a_m,\eta,\kappa)$ with the R540 metric, and additional $\eta=\kappa=0$. Let $\mathcal N$ be the actual annular density, the two exterior slope primitives of [R539](2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md), and the linear material gauges. The genuine R484 caps take the whole Dirichlet trace. Retain physical cosine harmonics $0,3,\ldots,3m$ in the tests and scalar directions and freeze the complete exterior auxiliary profile at the original positive-quintic R540 input. See the [physical source sign and shooting coordinates](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md). Let $L=D\mathcal N(X_0)$ and $h=(z,\delta\eta,\delta\kappa)=-L^{-1}\mathcal N(X_0)$, including the two parameters. In the material $H^1(d\tau\,d\theta/(2\pi))$ product with parameter norm $|(16\delta\eta,\delta\kappa)|$, one has

| $m$ | $\|h\|$ | $\|\mathcal N(X_0+h)\|_{*}$ |
|---:|---:|---:|
|3|$2.259053\,10^{-9}$|$3.2370\,10^{-14}$|
|7|$4.439324\,10^{-9}$|$1.9748\,10^{-13}$|

All entries are strict upper bounds. The first column of prices is the [actual signed linear recovery](2026-12-07-e68bc6c3-R539-signed-first-projection.md). Each second entry concerns one new scalar and metric, with its new true cap traces and outward slopes. The original values of the two physical phases concern the positive-quintic R540 input. The remaining weak projections, a nonlinear zero, and retention of the phases after the step require further work.

## Field and metric terms

Write $W=2v-|\nabla v|^2$, $J=W^{-3/2}$, $B=\nabla^2v-g$ with unit-frame entries $X,M,C$, and $D=-CJ$, $S=MJ$. Let $N=w^2FJ$. Along the segment indexed by $t$ the log-metric increment is $t\gamma=t g\,\delta\eta$, $g'=c_1$, and $k$ changes by $-t\,g''\delta\eta$. Use $|g|<1.234$, $|c_1|<13.261$, $|c_1|/w<14$ and $|g''|/w^2<2499.092$. The derivative of the actual weak row has gradient matrix with entries $D,S,-XJ$, and potential $2kJ+3N/W$, with the raw signs of R539. The pure metric differentiated-test coefficient has absolute value $|c_1|W^{-1/2}$ and its value coefficient is
$$c_1[-J(pC-aM)]+g w^2[-2J(X+C+2Kv)]+g N(1-6v/W),\qquad p=v_\tau,\ a=v_\theta.$$
The last term uses $-2-3(2v-W)/W=1-6v/W$. The frozen auxiliary profile and both linear gauges have zero Taylor remainder.

Use the [middle 96 intervals](2026-12-07-e68bc6c3-R539-middle-radial-strong-recovery.md) and the [two 240-interval full positive collars](2026-12-07-e68bc6c3-R539-outer-polar-strong-recovery.md), allowing overlap in integral majorants. Their already proved bounds for this particular $z$ are returned by optional directional exports in the original rational kernels. On one interval denote by $H_s,H_a$ the bounds on $|z_\tau|/w,|z_\theta|/w$ and by $H_{ij}$ the three unit Hessian bounds. With $p_0=1.514$, $a_0=.514$, put
$$
 e=2p_0 H_s+2a_0 H_a+H_s^2+H_a^2,\qquad d_W=2|z|+e+2.00002|\gamma|(2.56+e).
$$
Then $|\Delta W|\le t d_W$. All intervals satisfy $d_W/W<.000004$, and $|\Delta J|/(tJ)\le r=1.5002\,d_W/W$. For example
$$
 |\Delta D|/t\le1.0001[J(H_{aa}+|c_1\delta\eta| (p_0+H_s)/w)
 +2.00002|\gamma|(|D|+J)+|D|r].
$$
For $-XJ$ use $H_{ss}$ and $|XJ|$ in this formula. For $S$ use $H_{sa},a_0+H_a,|S|$, and drop the extra $J$ next to $|S|$. These follow by changing the conformal factor in each Hessian entry, with $u_t=u+tg'\delta\eta$. The larger eigenvalue of the two-by-two matrix of absolute differences bounds the gradient form. The mass variation without $N$ costs at most $2.0001Jw^2(|g''\delta\eta|/w^2+|K|r)$ per unit $t$.

For the metric row without $N$, vary the displayed products factor by factor. In particular, $|\Delta[-J(pC-aM)]|/t$ is at most $w[H_s(D+d_D)+p_0d_D + H_a(|S|+d_S)+a_0d_S]$, where $d_D,d_S$ denote the just-priced variations. For $KJv$ one uses $|K|J|z|+J(v_{\max}+|z|)(|g''\delta\eta|/w^2+2.00002|K\gamma|)+|K|Jv_{\max}r$, with the extra exponential factor bounded by $1.000025$. The $c_1$ and $g''$ terms are confined to their actual closed support. Integrate the squares of these coefficient bounds, use the material test norm, multiply by $|\delta\eta|$, and integrate $t$ from zero to one. The gradient, mass, and metric-row prices respectively are below $7.8350,4.0774,3.8936$ in units of $10^{-15}$ for $m=3$, and $70.379,21.651,28.578$ in those units for $m=7$.

## The density term before angular projection

The part multiplying $\Delta N=N_t-N_0$ uses a full test $H\phi$, where the two terms of $H$ have absolute factors $3z/W_t$ and $\delta\eta\,g(1-6v_t/W_t)$. The complement from $N_0$ uses the ordinary changes of $1/W$ and $v/W$. On the whole segment $|N_0|<10^{-5}$ by R540's unprojected residual, $1/W<1.588$, $v<2.214$, $\|\nabla_{\tau,\theta}v\|<2.77$, and $\|\nabla_{\tau,\theta}(1/W)\|<17.8$. For the last bound use the exact pair
$$\nabla(1/W)=2J[(Xp+Ma,Mp+Ca)]/\sqrt W,$$
with the actual $|XJ|,|S|,D<2.064,.423,3.212$, respectively, including the segment changes. The raw principal norm is $<4$ and the potential modulus is $<31$. Indeed the original unprojected density is small, and changing the two-by-two determinant factor by factor with the stated Hessian bounds gives $|N_t|<.01$ throughout. The original physical bounds $w<1.724,\ |K|<2.479$, or the sharper collar bound for $J$, suffice for this potential estimate. For a unit test in $E_m$ put $c=1.000008\sqrt{2m+1}$ and $E=\|h\|_{\rm upper}$. Define $i=1.588,\ d=17.8,\ v=2.214,\ B=1+6vi$. The following are direct product estimates:
$$
 H_0=3ci+.077125 B,\qquad
 H_1=3(i+d)+[1.454(13.261)B+6(1.234)(3.461)(2.77i+vd)]/16 .
$$
We have $\|H\phi\|_2\le H_0 E$ and $\|\nabla(H\phi)\|_2\le (H_0+cH_1)E$. This uses $\|\phi\|_\infty\le c$, $\|z\|_{H^1}\le E$ and $\|c_1\|_2\le1.454(13.261)$. The multiplier test may contain infinitely many harmonics. Apply the unprojected raw divergence identity on the segment from zero to $t$ to this fixed test. The energy coefficients of $\Delta N/t$ are bounded by $5.55 E$ for its differentiated test and $99.1 E$ for its value test. In detail $4+(13.261)(1.454)\sqrt{1.588}/16<5.55$. The value coefficient is bounded by $31+314\sqrt{11.971}/16<99.1$; the upper bound 314 follows by substitution in the displayed pure metric row, including its $N$ term. The exterior flux is bounded below in the separate price. Integration gives the main density fee $\frac12 E^2[5.55(H_0+cH_1)+99.1 H_0]$. The $N_0$ term adds below $4.43\,10^{-19}$ and $9.34\,10^{-18}$ respectively. No finite moment of the unprojected density has been identified with a pointwise value.

## Both complete polar outputs

The first box of each positive Green majorant yields the following actual material, normalized $L^2_\theta$ cut bounds:

| $m$ | south $|z_{\theta\theta}|/w^2$ | north $|z_{\theta\theta}|/w^2$ | south $|z_\tau|/w^2$ | north $|z_\tau|/w^2$ |
|---:|---:|---:|---:|---:|
|3|$9.287\,10^{-8}$|$9.972\,10^{-8}$|$5.990\,10^{-8}$|$5.202\,10^{-8}$|
|7|$1.981\,10^{-7}$|$2.381\,10^{-7}$|$1.071\,10^{-7}$|$1.118\,10^{-7}$|

Let $Y$ denote the relevant second-angular-derivative bound, $A=1.01^m\sqrt{2m}\,Y$. The angular input has weighted Wiener norm $\|z_{\theta\theta}\|_{\mathcal A}/w^2\le A$. On $|\zeta|\le1000$, write the analytic slope as
$$
 P(\zeta)=e^{2\zeta\gamma}P_w(e^{-2\zeta\gamma}(v_0+\zeta z)).
$$
The southern $\gamma$ vanishes. The reference trace at the same cap center satisfies $\|T\|<.0013$ on the R514 complex center disk; including $q_m$ and homothety gives a constant part $<.00131$. Throughout that disk take $|d_0|>2.06$ and $\rho/w>.633$. The added angular norm is at most $1001.1 A/(.633\cdot2.06)$; the largest total is $.002044$. Both complex mean increments after homothety are $<.00002$. The original R514 mean contraction stays inside $|d-d_b|\le.03$: its nonconstant change adds less than $.000426(2.15)^2\|\Delta T\|$ to the value and its $d$ differential remains bounded by $.016$ after division by $d_b$. Thus both full R484 maps and their recovered means are holomorphic on this line.

The R484 differential gives throughout the disk
$$
 \|P'(\zeta)\|_{\mathcal A}/w^2
  <.366 A+.522(1.000008)E+16|\gamma|.
$$
For the field part the principal $|D|z^\circ$ costs at most $A/3$ and the angular and mean remainders contribute $(.0431/3+.0141/.9997)A$. The mean coefficient is at most $(1.001/.9997+.00027/3)\,(\rho/w)/|d_0|$. The scale derivative is $2P-2DP[v]$; the explicit R484 mean formula gives $|P|/w^2<3.3$ and the same differential at $v$ gives $|DP[v]|/w^2<1.3$ on the complex disk. The slack includes the homothety exponentials. In the exterior integral of the highest-slope coefficient the multiplier at the genuine slope is $D(P)=Q/(wW)$ in absolute value; the associated complex coefficient norm is $<.24$ from $Q=\rho(1+a_0+A_{\rm cap})$, $W=d_0^2(1+D_{\rm cap})^2$. Cauchy on the analytic product $D(P)P'$ prices its integral minus the value at zero by $.24\sup\|P'\|/(2\cdot999)$, using the full returned angular series.

After combining the annular boundary term with the derivative of the slope primitive, the remaining terms at the cut are $S(p_a)z_\theta$ and the integral between $p_a$ and $P$ of the derivative of $D$ at fixed slope (with the appropriate orientation). For the latter keep the angular second derivative on the finite input, before any angular integration by parts. Throughout the short real intervals the integrand is bounded by
$$
 .60|z|+.002|z_\theta|/w^2+.121|z_{\theta\theta}|/w^2+51|\gamma|.
$$
These follow by direct differentiation of $D=-CJ$ using $W>4.39,\ |p|<.00121,\ |a|<.0000031$, as in R539. The original full normalized slope gaps are bounded by $.0000690,.00000722$ in the two polar orientations [R544](../results/R544-the-complete-raw-polar-graphs-at-both-moderate-double-locks.md). Add $|z_\tau|+\sup\|P'\|$ to their unnormalized values. Two copies of this integral price the difference of the two derivatives. The variation in $S$ at either cut is $<.00002$ by the cofactor estimate above, with the first collar-box jets. Finally the exterior flux from testing $\Delta N$ costs at most $(.25|z_\tau|+.02|z_\theta|)H_0 E$ per cut. The material trace factor is below $1.000008$. This yields the table after adding the individual terms. The auxiliary column stays frozen; the entire new weak residual is exactly the Taylor remainder because $Lh=-\mathcal N(X_0)$.

[Directed calculation](2026-12-07-e68bc6c3-R539-true-newton-remainder.mjs) · [Short receipt](2026-12-07-e68bc6c3-R539-true-newton-remainder-receipt.json)
