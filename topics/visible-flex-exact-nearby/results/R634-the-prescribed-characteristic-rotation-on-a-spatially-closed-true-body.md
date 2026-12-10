# A spatially periodic nonlinear body with the prescribed characteristic rotation

The material metric below agrees with R607 from the south pole up to a short final part of the negative band. The middle data are **unchanged**, including the exact spatial closing correction. On this new metric there is a true spatially single-valued isometric annulus between two simple turning circles, also possessing the characteristic rotation number of the original [locked R607 trial](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md). The rotation assertion is for the **true** characteristic flows of the immersion. It asserts neither that the original fixed metric has this additional property on the true immersion nor the quantitative label conjugacy of R609 for the modified metric.

## Order in the original physical angle

Use $q=1/d$, $k=u'$, $n=\sqrt k$ in the [two-turn physical equations](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md). Write $s_\pm=c\pm nd$ in increasing meridian time. Use capital subscript $A$ for the R607 trial, with the same $n$ until the splice. Its cumulative angular mass at time $t$ is $Y_A(t,\theta)=\int_0^\theta q_A(t,\vartheta)\,d\vartheta$ on the full real lift. Angular mass here is **unnormalized**. The reference equations imply
$$
 \partial_t q_A+\partial_\theta(q_A c_A)=q_A f_A,
 \qquad
 f_A=uX_A/C_A+F_A p_A/(C_AW_A).
$$
Here $X_A,C_A$ are the two diagonal scalar Hessian entries minus the metric, and $p_A=(v_A)_t$. This follows by differentiating $q_A=-w C_A/\sqrt{W_A}$ or by the first off-equation conservation law. For instance $- (p_A/w)N_A/q_A=F_Ap_A/(C_AW_A)$. Also $X_A/C_A=s_{+,A}s_{-,A}+F_A/C_A^2$. The actual source bounds in R607 give $|F_Ap_A/(C_AW_A)|<.00832$, $|F_A|<.000763$, $|C_A|\ge.386$, $0<u<.391$. Thus
$$
 \int \sup_\theta |f_A|\,dt \le \int u\sup_\theta|s_{+,A}s_{-,A}|\,dt+.017.
$$
The integral may be restricted to any subinterval since the error allowance covers the full length.

Let $G_{\pm,A}$ and $G_\pm$ be the reference and spatially closed true flows from the same southern turn to a time $t_*$ prior to the northern turn. In the $Y_A$ coordinate the reference equations are
$$
 y'=\pm n+g_A(t,y),\qquad (g_A)_y=f_A .
$$
Indeed $c_A(t,0)=0$ by reflection and $g_A=\int_0^\theta q_A f_A$. The true equations in these **same** coordinates have the extra term $q_A(s_\pm-s_{\pm,A})$. Let $L$ be an upper bound for the full integral of the supremum of $|f_A|$. By scalar comparison the two final $Y_A(t_*,\cdot)$ values differ by at most
$$
 \epsilon_*=e^L(.00018840+.00001626)
$$
by the two nonnegative frame budgets of the [spatial proof](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md), since the angular cost on a cell is at most $h E/d_{A,\rm lo}$. We will use the following **smaller** upper bound for the same comparison,
$$
 \epsilon_* = .0000188\qquad (L=.270).
$$
In detail, reanchor at the [original scalar on the actual metric](../notes/2026-12-10-e68bc6c3-R634-a-bare-reference-comparison-for-the-closed-physical-middle.md), denoting this latter trial by a star. Its two frame-coordinate budgets sum to less than $.00002670$. They include the nonnegative terms $2.701h E_*/d_{*,\rm lo}$ on every cell, where $E_*$ bounds either true speed difference against the star. In the original slope columns the denominator used here is $\inf d_A-10^{-7}$, hence no larger than the pointwise $d_A$. The two trial speeds differ by less than $5\,10^{-7}$, and the actual physical comparison gives $d_A>.1884127-.0101443>.178$ on the entire band. Thus in these same mass coordinates a sufficient error bound is
$$
 e^{.270}\left(\frac{.00002670}{2.701}
                  +\frac{1.56(5\,10^{-7})}{.178}\right)<.0000188 .
$$
No bound on the derivative of the unknown angular flow is needed.

For the remaining reference interval up to its true northern root, postcompose the two terminal maps by the inverse of the **same** drift flow $\theta'=c_A$ on that interval. This leaves the relative return on the southern turn unchanged. Measured back at the splice in $Y_A(t_*,\cdot)$, the signed extra displacements of the two maps have respective signs $+,-$ and magnitudes between $e^{-L}I_A$ and $e^L I_A$, where $I_A=\int_{t_*}^{t_N} n\,dt$. Indeed differentiate the inverse drift applied to the perturbed orbit in mass coordinates. Its derivative in the second argument lies in $[e^{-L},e^L]$ by the bound on $(g_A)_y$.

For a true continuation from $t_*$ perform the identical construction with **its own** drift and mass $q$. Now $f=u s_+s_-$ by exact Codazzi. If $\int\|f\|_\infty\le L_1$ on the new terminal interval, and $1-\delta\le q_A/q\le1+\delta$ at the splice, the returned extra displacement magnitudes in the original $Y_A(t_*,\cdot)$ lie between
$$
                 (1-\delta)e^{-L_1}I,\quad(1+\delta)e^{L_1}I ,
 \qquad I=\int_{\rm new} n\,dt .
$$
Although mass primitives at different times have different periods, both returned comparisons are at one splice and use one increasing coordinate. The returned physical angle maps all commute with translation by $2\pi/3$.

Thus the two true choices bracket the reference relative rotation provided their new masses satisfy
$$
 \epsilon_*+(1+\delta)e^{L_1} I_{\rm short}<e^{-L}I_A,\qquad
 (1-\delta)e^{-L_1} I_{\rm long}>\epsilon_*+e^L I_A .
 \tag{1}
$$
On the short choice the $+$ map lies below the reference $+$ map and the $-$ map lies above its reference, and on the long choice both inequalities reverse. Taking the inverse of the $-$ map composed with the $+$ map preserves this order. The opposite convention gives the inverse order and the same bracketing of the corresponding R609 rotation. Conjugating to the other endpoint does not change any rotation number. Continuity of lifts in the parameter and monotonicity of translation number for ordered lifts now give the exact target on an intermediate body.

## True terminal intervals

Write $n_*=n(t_*)>0$. Keep $k$ unchanged to the splice, flatten it smoothly to a constant $n_\epsilon^2$ on an interval of length $\epsilon$, insert a constant interval of variable length $0\le l\le l_{\max}$, and taper over length $\epsilon$ to a simple zero with a continuation to negative $k$. For example, on the first interval use the old $k$ at the time $t_*+\epsilon\int_0^{(t-t_*)/\epsilon}\chi(v)\,dv$ with a smooth cutoff equal to one near zero and zero near one, between zero and one throughout. On the last multiply the positive constant by a smooth nonincreasing function of the unit interval coordinate equal to one near zero, positive before one and decreasing linearly through zero near one. Then $n_\epsilon\to n_*$ and the integrated positive variation of $\log n$ on the new interval tends to zero, uniformly in $l$. Integrate $u'=k$ and $(\log w)'=u$ from the old values. The masses at the two extremes tend respectively to zero and $n_* l_{\max}$. Only strict inequalities on the limiting budgets are used.

Here are continuation estimates in the same physical system. With $P=s_+s_-$, the regular reaction of $s_i$ is $-u(1+P)s_i$ and the exchange term is $(u+n'/n)(s_i-s_j)/2$. Thus when $|s_i|<1$, $u>0$, the regular term cannot increase the maximum speed norm. The exchange term costs at most $\int u+\int(n'/n)_+$ in its logarithm. For the maximum normalized first slope divided by $\bar q$, denoted $L_d=\max_i\|\partial_Y s_i\|_\infty/\bar q$ in the normalized mass coordinate of the two-turn theorem, an increasing-time bound for the logarithm is
$$
          \int (u+n'/n)_+ +\int u(5\|P\|_\infty+\max_i\|s_i\|_\infty^2).
$$
In particular if $u<U_*$ and $M_*<1$ bounds both speeds throughout, the endpoint slope bound can use the launch value times $\exp(U_*(1+6M_*^2)l_{\max}+o(1))$. The initial speed bound times $\exp(U_*l_{\max}+o(1))$ must be strictly smaller than $M_*$, which closes the speed comparison by continuity. The equation along $c$ is $D_c d=c_Y/\bar q-uPd$. Thus with $D_-,D_+$ bracketing $d$ at launch, and $\Lambda$ bounding the new $L_d$, the whole terminal interval satisfies
$$
 D_-e^{-L_1}-(l_{\max}+2\epsilon)\Lambda\le d\le
 [D_++(l_{\max}+2\epsilon)\Lambda]e^{L_1},\qquad
 L_1=U_* M_*^2(l_{\max}+2\epsilon).
$$
These bounds require no control on the negative part of $n'/n$ in the terminal taper. As long as the displayed lower bound is positive the normalized mass projection remains regular. The regular angular system for $c,d$ and the same slope argument as in the two-turn theorem continue the actual analytic data through each last simple root. One may also use the regular equations directly on the two arbitrarily short taper intervals, since $k$ itself stays bounded. For fixed $\epsilon$ the solutions are continuous in the plateau length by the ordinary interior characteristic dependence and the common taper applied to those data. The real frame and position satisfy the flat equations from the original periodic data. Their threefold period, including the actual spatial positions, persists by uniqueness.


## Strict bracketing at the measured cut

Take $t_*$ to be the binary64 number $6.23$ and $l_{\max}=.0013$. On the original reference the [cut calculation](../notes/r508_physical_material_integral/r634_northern_phase_cut.py) gives
$$
 \begin{aligned}
 &\int u\sup|s_{+,A}s_{-,A}|<.252835,\quad .00002753<I_A<.00002827,\\
 &.04459<n_*<.04577,\quad .8437<d_*<1.3682,\quad
 \max |s_{i,*}|<.29656,\quad L_d(t_*)<5.919 .
 \end{aligned}
$$
Here the last three comparisons use the **true** incoming data ($*$ in this display means the splice). The first bound permits $L=.270$. At the splice $d_A>.843$ by the same row and the reference lower bound, and $|d-d_A|\le .000087058/.04459<.001953$ by taking the difference of the two speeds. Take $\delta=.003$.

To reproduce, use the [same workflow as the reanchoring](../../../.github/workflows/exact-nearby-e68-r634-original-comparison-legs.yml) at c213cdfc7ec233134525b9b0ba426f655785ad8e, pinned physical slopes and R607 clock, CPython 3.12, NumPy 2.3.5. [Run 48641471282, job 149491875623](https://github.com/Rogerhu12/math-research-public/actions/runs/48641471282/job/149491875623), second computation, gave `phase-port.txt` SHA-256 `aee848524c0655ea4462fa868a1e304e772b0327a4cd9724a98f5742aaeaef70`, verified also on the LF-terminated lines of the job log. The integration uses the original integer outward operations. It splits both entire partitions at all nine candidate times. Column 19 (zero based) bounds the reference speed product. For $L_d$ the spatial launch costs at most $2.106092/.8959025+.000002<2.36$ and every further rate uses the full northern speed error $.000087058$. At launch the reciprocal-density interval uses the same speed difference divided by the lower square root. The printed remaining mass subtracts prefix sums of **the same** lower or upper increments, exactly in integers. Adjacent positive binary64 times have differences greater than $10^{-42}$, so the lower length is nonnegative. The outer clock endpoint is beyond the actual northern zero. Any excess length is below $6\,10^{-12}$ and even using $n<4$ this costs less than $3\,10^{-11}$ on the lower estimate, within the rounding of $.0000275370008$ to $.00002753$. The upper estimate covers the whole final cell.

Choose $U_*=.392$, $M_*=.298$, $\Lambda=6$, $L_1<.00005$. These are strict budgets for every sufficiently small fixed $\epsilon>0$:
$$
 .391+.0013(.04577)^2<.392,\qquad
 .29656 e^{.392(.0013)}<.297,\qquad
 5.919e^{.392(1+6(.298)^2)(.0013)}<5.93 .
$$
Throughout the new portion $.835<d<1.377$. For the short interval in the limit the left side of the first inequality in (1) is $.0000188$ and the right exceeds $.00002101$. On the long interval the limiting lower estimate on the left of the second exceeds $.00005779$ and the right is less than $.00005584$. Both persist for the indicated finite smooth splices. This proves the claimed simultaneous spatial and characteristic closure.

A smooth rotational metric on a full sphere can still be chosen. In polar arclength after the new northern root, $w'=u$ and $w''=k/w$ (primes here in arclength). Extend the initial strict decrease of $u$ to a small collar, then prescribe its negative derivative by a nonnegative smooth density equal to the given one near the cut and of total integral $1+u_{\rm cut}$, supported on a short further interval. This brings $u$ exactly to $-1$ before $w$ can reach zero. A final linear segment gives a regular flat pole. This statement concerns the metric only. The true immersion has a positive-curvature collar immediately beyond the new root but the whole northern disk is not supplied by this extension.

## Analytic labels of the new actual body

There is also a qualitative analytic pair of labels. Use the sector coordinate $X=3\theta$ and the labels of the two signs and lift choices of R609, transported without any integer jump. The equation on a characteristic has coefficients real analytic in angle on a common strip through each endpoint, with time dependence integrable there. Its finite transition in angle is analytic together with its inverse, by complex continuous dependence on a smaller strip about the compact real cylinder. Thus the actual northern relative return $f_+f_-^{-1}$ is an orientation-preserving analytic circle diffeomorphism. The argument above fixes its translation number to the reference value in this convention. Its rotation number is the quadratic irrational $\alpha=(-1114+3\sqrt3)/1693$ modulo integers. In particular it has bounded continued-fraction entries.

Apply the global analytic circle linearization theorem for Diophantine rotation number (J.-C. Yoccoz, [Analytic linearization of circle diffeomorphisms](https://link.springer.com/book/10.1007/b83847), Lecture Notes in Mathematics 1784, pp. 125–173). Take the conjugacy $H_N$ sending zero to zero. Reflection interchanges the feet and conjugates the return to its inverse. Therefore $X\mapsto -H_N(-X)$ is the same normalized conjugacy, by density of irrational rotation orbits. With the same lifts as in the reference set $H_S=H_N f_+-\pi\alpha$. Then
$$
 H_N f_\pm=H_S\pm\pi\alpha,
$$
and $H_S$ is odd by the same reflection. The labels and their inverses admit some common positive angular width. This conclusion gives no R609 numerical strip bound on the modified metric. It does not establish the two regular cap matches on this body.
