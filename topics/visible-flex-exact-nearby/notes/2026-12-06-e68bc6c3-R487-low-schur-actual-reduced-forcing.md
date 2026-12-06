# The actual residual after exact elimination of all zero-nodal meridional modes

Use the final physical scalar field with SHA256 **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203** and clock **86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8**. On the whole physical two-cut annulus give $H^1$ the norm from $d\tau$ and normalized $d\theta$. The actual scalar source is $f=w^2W^{-3/2}F$. Its sign can be reversed throughout. The meridional zero-nodal space $Z$ is the one in R496, with angular index $j$ in physical frequency $3j$ and mesh size $h_j\le(4000+12000|j|)^{-1}$. The result is independent of how finely each mesh is further subdivided. The meridional endpoints are nodes.

The scalar source has norm below $6.340\,10^{-13}$ as a functional on $Z$ with energy norm $\|y_\tau\|$. The genuine radial solution $y=A_{ZZ}^{-1}f_Z$ satisfies $\|y\|_{H^1}<3.081\,10^{-11}$ with every angular mode included. Its weak feedback to the surviving nodal functions has norm below $4.671\,10^{-10}$. The exact reduced scalar source has $H^1$ dual norm below $6.402\,10^{-9}$, or $6.409\,10^{-9}$ including the actual trial's frozen KW force. The annular source here is independent of the two nonlinear cap residuals, the material gauge discrepancies and the optical equation.

**Coercivity and weak coupling.** For $y\in Z$ the interval Poincaré inequality in each material meridional panel, with $\pi>3$, gives $\|y\|,\|y_\theta\|\le b\|y_\tau\|$, $b=1/12000$. The real exact annular form of R496 has radial coefficient $D=-B_{\theta\theta}W^{-3/2}$, mixed coefficient $S$, corrected angular coefficient $G$, and potential of either sign bounded by $V$. The complete true transfer and R497 give
$$
 D\ge .38823342/7.000362^{3/2},\quad
 |D|<14.992,\quad |S|<2.272,\quad |G|<37.721,\quad
 |V|\le(19.086+8.898\,(1.885\,10^{-9})/.63157593)/.63157593^{3/2}.
$$
The last identity uses the actual off-shell conformal potential $(2k+3w^2F/W)W^{-3/2}$. Absolute values of possible sign conventions in the mixed and potential entries have no effect here. Thus the exact form on $Z$ is bounded below by $a\|y_\tau\|^2$ with
$$
 a=D_{\min}-2b\,S_{\max}-b^2(G_{\max}+V_{\max})>.02058181560 .
$$
On the full real $H^1$ space $|A(y,x)|\le c\|y_\tau\|\|x\|_{H^1}$ where
$$
 c=\big[(D_{\max}+bS_{\max})^2+(S_{\max}+bG_{\max})^2+(bV_{\max})^2\big]^{1/2}<15.163840 .
$$
The cap terms vanish exactly whenever $y$ is a zero-nodal test, since both cut traces then vanish.

**Physical forcing.** The complete full-angle density certificate gives $\|W^{-3/2}F\|_{L^2_{\tau,\theta}}<2.565\,10^{-9}$. Since $w^2<2.966$, the $L^2$ bound on $f$ is $7.6077901\,10^{-9}$. Hence $\|f_Z\|\le b\|f\|_{L^2}$. Lax--Milgram on $Z$ now gives $\|y_\tau\|\le b\|f\|/a$ and $\|y\|_{H^1}\le\sqrt{1+2b^2}\|y_\tau\|$, and the previous mixed estimate gives the claimed feedback. To price the uncondensed $f$ in the weaker dual norm, use the R497 radial integral $\int\sup_\theta|F|\le1.004317\,10^{-9}$. On a cylinder of clock length $T>11.8$, the squared norm of evaluation at any time $t$ is at most $[\tanh t+\tanh(T-t)]^{-1}\le1/\tanh T$. This follows by minimizing the one-dimensional Dirichlet-plus-mass energy separately on both sides of $t$. The same estimate holds for values in $L^2_\theta$. In particular
$$
 \|f\|_{(H^1)^*}\le 1.000009\,2.966\,(1.004317\,10^{-9})/.63157593^{3/2}<5.935\,10^{-9}.
$$
Subtracting $A_{NZ}A_{ZZ}^{-1}f_Z$ gives the stated reduced answer. The test norm on the nodal space here is its ordinary material $H^1$ norm, independent of basis and of the number of meridional and angular modes. The realized frozen KW multiplier has absolute value below $4.362\,10^{-14}$ and the frozen density is bounded by $42.218$. Substituting their product times $\sqrt{12}$ as a bound on both its $L^2$ and bare dual norms gives an additional reduced cost below $6.771\,10^{-12}$. No estimate of an unknown Green derivative enters this last fixed-source statement.

[Real and complex annular coefficients](2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json) · [Continuous residual receipt](2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) · [Full density in physical coordinates](2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) · [Physical norms receipt](2026-12-06-e68bc6c3-R497-complete-physical-forcing-receipt.json) · [Complete radial Schur](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Directed scalar audit](2026-12-06-e68bc6c3-R487-low-schur-actual-reduced-forcing.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-actual-reduced-forcing-receipt.json)

## Distant physical modes of the actual reduced sources

Take the complete annular meridional elimination and the actual raw polar interfaces. The two separated tails of the **resulting** linearized rows have the following directed prices. Each one-loss norm adds one physical angular derivative to the high-frequency projection.

| Source on the surviving nodal space | $j>2048$ in the energy dual | With one derivative | $j>4096$ in the energy dual | With one derivative |
| --- | ---: | ---: | ---: | ---: |
| Actual scalar residual, frozen KW and both polar forces | $<3.234\,10^{-15}$ | $<1.989\,10^{-11}$ | $<7.272\,10^{-21}$ | $<8.939\,10^{-17}$ |
| Physical amplitude column, including the northern cap port | $<.000986764$ | $<6.067$ | $<2.225\,10^{-9}$ | $<.00002734$ |
| Actual compact phase metric column | $<.000190762$ | $<1.173$ | $<4.300\,10^{-10}$ | $<.000005286$ |

The table uses the full material annulus, physical modes $3j$, and the fine R496 radial grids. The large one-loss costs of the parametric columns at 2048 remain part of any cutoff decision.

For a complex angular translate at width $s=.0062,.0064$ use R496's bounds on the coercivity of the full radial block and on the two mixed blocks. Write $a_z=cD_*$ and $M_B=(C_t^2+C_a^2+C_v^2)/c$ in that proof's notation. Then for any translated source $g_Z$,
$$
 \|A_{NZ} A_{ZZ}^{-1}g_Z\|_{(H^1)^*}
 \le\sqrt{M_B/a_z}\,\|g_Z\|_{(\|\partial_\tau\cdot\|)^*}.
$$
Indeed the mixed block costs at most $(C_t^2+C_a^2+C_v^2)^{1/2}$ against the weighted radial derivative norm, the inverse in that norm costs $1/c$, and the conversion from the unweighted source norm costs $1/\sqrt{D_*}$. The two factors $\sqrt{M_B/a_z}$ are below $315.609,527.768$.

For the actual scalar source improve the complex radial $L^2$ budget by the signed angular three-lines estimate on the *true residual*. Set $F_0(t)=\sup_\theta|F(t,\theta)|$ and $\delta=s/.017\le.4$. On either translate, $|F_s|\le F_0(t)^{1-\delta}F_*^\delta$ with $F_*=2.7927\,10^{-8}$. Thus
$$
 \|F_s\|_{L^2_{\tau,\theta}}\le
   (F_*/F_{0,\max})^\delta
   \sqrt{F_{0,\max}\int F_0},\qquad F_{0,\max}=1.885\,10^{-9}.
$$
Here $2(1-\delta)\ge1$ and the ratio raised to $\delta$ is below three. Using $w^2<2.966$ and $\Re W>.56890833$, the total volume force with its actual frozen KW component has translated $L^2$ norm below $2.854\,10^{-8}$. Its zero-nodal derivative-dual norm is at most $1/12000$ times this price.

For each true physical parameter the earlier weak formula has coefficients $g=CW^{-1/2}$ against a radial derivative and $f_0$ against the value. A zero-nodal test has vanishing cut traces, so its derivative term can be integrated once more by parts. In the complex strip use
$$
 \|\partial_\tau g\|_2\le{\|C'\|_2\over\sqrt{W_l}}+
 { \|C\|_\infty\sqrt{T_C}\over 2W_l^{3/2}}\,
 \sup|W_\tau|,\qquad
 |W_\tau|\le 2w(|P B_{ss}|+|A B_{s\theta}|),\quad W_l=.56890833 .
$$
The amplitude $C=c_1$ has support length below $2.126$. The true directed curvature-column receipt gives $\sup|c'_1|<7260$ and $\int|c'_1|<607$, so $\|c'_1\|_2<\sqrt{7260\cdot607}$. For the physical compact bump $C=h'$ both $C$ and $f_0$ are supported within length $1.435$, and $|h''|<203$. For the last bound put $y=(1-x^2)^{-1}$ in the prescribed support and use $e^{1-y}y^2|4y^2-12y+6|/.7173^2$ and $\sup_{y\ge1} y^k e^{1-y}=k^k e^{1-k}$. The earlier uniformly paid $|f_0|$ bounds $1427.391,880.740$ apply in this strip. Combining the derivative and value terms gives translated $Z$ derivative-dual norms below $.727344,.140611$ per unit input.

For each scalar input the two opposite translates bound the projected correction by $\sqrt2 e^{-s(n+1)}$ times its translated norm. Add the bare row at the wider width $.017$. In the zeroth-order part its dual norm saves the high-frequency Poincaré factor $1/[3(n+1)]$. The genuine polar contributions are unchanged by radial elimination. Their complete material Wiener bounds from the two actual raw ports cost the additional factor $1.01^{-(n+1)}$. At both cuts the weighted functions $(1+3j)e^{-s j}$ decrease over the stated tails. These steps give the one-loss bounds in the table.

[Directed calculation](2026-12-06-e68bc6c3-R487-low-schur-reduced-forcing-tail.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-reduced-forcing-tail-receipt.json) · [Weak metric columns](2026-12-06-e68bc6c3-R487-low-schur-weak-material-borders.md) · [Genuine raw polar ports](2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports.md) · [Complex radial and mixed blocks](2026-12-06-e68bc6c3-R487-low-schur-complete-eliminated-angular-decay-receipt.json) · [Physical curvature derivative](2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column-receipt.json)
