# R150. An actual analytic waist branch crosses the change of type with its full turning trace

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** On the original fixed $\eta_0,\nu_*$, take the physical waist data (1) of [the negative Cauchy theorem](R150-nonlinear-exact-full-negative-Codazzi-family-from-the-waist.md) with $p=t\cos(4\phi)$, $|t|\le10^{-9}$. Its true unweighted turning trace extends analytically to $|\Im\phi|<.00056$, with $|u|<3.2,\ |v|<11$. In addition to [the ordinary real root estimates](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md) (OT), both ordinary angular derivative differences from the selected trial are $<3.41$ at the root. This *same solution*, including its existing waist and root world frame, solves the full nonlinear Codazzi system on $[0,r_*+1.8\,10^{-7}]$, with both ordinary components within $10^{-4}$ of the original candidate throughout. No new root condition is prescribed. The positive extension is a local analytic Cauchy construction. It does not match the distant cut at $9/10$.

## Angular analyticity of the actual, infinite negative evolution

Use OT's notation. For every order $n\ge1$ write $b_n=\max_\sigma\|\partial_\phi^n R_\sigma\|_\infty/n!$. Initially, at $\tau_0=.002$, the full sum $Z=\sum_{n\ge1}b_n\tau_0^n$ is $<.009405$. In fact the exact $u(0)=0$, $q(0)<1.03$, the old raw even component has physical degree 128 and derivative $<4.005978$ by [A.6](R133-supplement-exact-waist-grid-and-complete-canonical-alignment.md), and the genuine mean shift has zero derivative. The derivative repair and selected term cost $<2\,10^{-17}+83|\delta_*|$, with physical degree at most 384, by [D.6](R133-supplement-exact-selected-parameter-core-differences-and-finite193-transfer.md). Iterated real trigonometric Bernstein gives
$$
  Z(0)\le1.03\left[\frac{4.005978}{128}(e^{128\tau_0}-1)
  +\frac{2\,10^{-17}+83\,10^{-10}}{384}(e^{384\tau_0}-1)
  +10^{-9}(e^{4\tau_0}-1)\right]<.009405 .
$$
Beyond initial time all derivative sums concern the complete nonlinear solution.

Here are the analytic estimates without truncating the PDE. For each finite derivative sum $Z_N=\sum_{n=1}^N b_n\tau^n$ use the *true* real transports $V_\sigma=d-\sigma\gamma qm$ of the exact negative solution and its amplitudes $A=\max_\sigma\|R_\sigma\|_\infty<3.1$. For a differentiated term $V R_\phi$, the unchanged $V\partial_\phi^{n+1}R$ is in real transport. The $j=1$ commutator is $n d_\phi$ times the $n$th derivative and thus costs $\|d_\phi\|\tau\partial_\tau Z_N$. For $j\ge2$, $\partial_\phi^jV=-\beta\partial_\phi^{j-1}(R_+R_-)$; the differentiated scalar mean vanishes. Factorials divide the derivative of this product by an extra $j$. Dropping that favorable divisor, its total coefficient is at most $|\beta|\tau(2A+Z_N)Z_N$. The remaining derivative costs $\partial_\tau Z_N$. Positivity of the coefficient convolution makes dropping terms above $N$ harmless.

In differentiating $T_\sigma=-\beta(R_\sigma^2R_{-\sigma}+R_{-\sigma})$, retain $DT(R)\partial_\phi^nR$ with its actual *signed* matrix. The ordinary part with at least two differentiated factors has sum bounded by $|\beta|(3A Z_N^2+Z_N^3)$. The same radial term $q_r(R_\sigma-R_{-\sigma})/(2q)$ applies at every order. In max norm, OT's strict reaction proof without its extra drift derivative gives the integrated bound $1.415\exp(.847+c[.423/2+.0001+.801])$ for the signed reaction plus radial term, on every strict subinterval. Here this is an integral of a *pointwise common scalar Dini rate*, which is needed when adding the nonlinear term in the same norm. More explicitly on the strict interval put $p(r)=\max(0,F_{\rm loc}(r)+N_z(r))$. It dominates $F_{\rm loc}$ at every radius. It is the $(2,2)$ diagonal of SP.17's original nonnegative nonradial comparison matrix, whose fundamental matrix $U$ starts at identity. The second column is nonnegative, so $U_{22}'\ge pU_{22}$; equivalently on each original constant enclosure row the same bound follows from the nonnegative exponential series and then the chronological product. The actual product has $U_{22}(c)<1.415$, giving $\int_0^c p<\log(1.415)$. For *each derivative order in our scalar supremum norm*, its instantaneous strict homogeneous upper rate is $p+(q_r/q)_++ .423/2+.0001+.801$. Multiplication by $\tau^n$ and summation leaves this identical coefficient on $Z_N$, to which the nonlinear coefficient is added **before** scalar integration. No propagator condition number multiplies the nonlinear source or its exponent. The remaining length $\le.005$ costs $\exp(.005\,2[1+3(3.1)^2])$, since the radial term is dissipative. Their product is $<5.634$. This uses the complete real state including its mean, and the sign of the actual terminal $q_r$.

In the radius equation
$$
   \tau'=-\tau[\|d_\phi\|_\infty+2(6.2+.1)(.1)],\qquad\tau(0)=.002,
$$
the true real $\|d_\phi\|$ has integral $<.03701$. Indeed both old folded legs in RP.11 have the same spatial-derivative norm, so either old single leg costs $<.037$. OT.1--3 make the added cost at most $4(6.2)(1.64\,10^{-6})(.239)$. The radius thus stays $>.0014$ throughout. On $Z_N\le.1$ the two commutator terms are absorbed by this radius equation. The remaining nonlinear coefficient is $\le2(3(3.1)(.1)+.1^2)$. Gronwall with the signed gain yields
$$
            Z_N\le.009405(5.634)e^{.239\,2[3(3.1)(.1)+.1^2]}<.084 .
$$
It closes the simultaneous finite-order bootstrap. Let $N\uparrow\infty$ and then $r\uparrow r_*$, using the real limiting jets of the negative theorem. The uniform factorial bounds and Taylor's theorem on the real line give a holomorphic extension of $R_\pm$ to the strip $.0014$ with modulus $<3.2$.

## Unweighted analytic trace across the degenerate radial weight

At $c$, $q>.5338$, hence $v(c)$ extends to the same strip with modulus $<6$. On $[c,r_*]$, use the original scalar $v$ equation transported along $d$, *without dividing the limiting trace by $q$*. On $|\Im\phi|\le.0007$, the previous differentiated series gives $|u_\phi|<.1/.0014$, since $\sup_{n\ge1}n2^{1-n}=1$. Also $|d_\phi|\le |\beta|[(3.2)^2+(3.1)^2]<40$. The real mean is $|m|<1.246$ by OT. Backwards from any complex angular point of imaginary part at most $.00056$, both the real-line invariance and the Lipschitz bound of the analytic drift keep its entire characteristic at imaginary distance at most $.00056e^{.005(40)}<.0007$ from the real axis. The scalar equation along these characteristics gives
$$
 |v|<e^{.005\,2(1+3.2^2)}[6+.005(7)(1.246)(.1/.0014)]<11.
$$
The bounded holomorphic endpoint solution of this scalar equation agrees with the real solution by uniqueness; alternatively the uniform bound gives normal convergence on smaller strips as $r\uparrow r_*$. This also holds uniformly on $[c,r_*]$. Before $c$ the direct $q>.5338$ bound applies.

Let $h=Q-Q_b$, $Q_b=Q_0+\delta_*Z$. At every negative radius including the root, the component real supremum of $h$ is $<\varepsilon=5.5\,10^{-5}$ by OT (the comparison to $Q_b$ has its own slightly better bound). The finite background on $|\Im\phi|\le.00056$ has modulus $<7.01$: integrate its derivative bound $5.438e^{384(.00056)}$ from the real line. Thus the difference is bounded by 19 there. The periodic strip three-lines inequality gives
$$
       |h(x+iy)|\le\varepsilon(19/\varepsilon)^{|y|/.00056}.               \tag{1}
$$
At $y=.00056/\log(19/\varepsilon)$ this and complex Cauchy give $\|h_\phi\|_\infty\le e\varepsilon\log(19/\varepsilon)/.00056<3.41$, including the unweighted even derivative at the true root. At radius $s=.000056$ the bound in (1) is $<.000197$.

## The actual nonlinear Cauchy extension on the positive side

Let $\mathcal A_z(F)=\sum_{n\ge0}\max_i\|\partial_\phi^n F_i\|_\infty z^n/n!$ for two components (use the scalar version for one component). We use it as a sum with nonnegative derivative coefficients, so that each product is bounded by its convolution. Write $w=\mathcal A_z(h)$ and $a=\mathcal A_z(Q_b)$. The root initial sum obeys
$$
             w(0,z)\le\varepsilon+.000197\,z/(s-z),\qquad 0\le z<s.       \tag{2}
$$
Here and below extension time is $r-r_*$. On all original core rows and $z\le s$, the finite degree gives $a<7.002$, $\mathcal A_z((Q_b)_\phi)<5.6$. The full selector residual $f_b$ has support through physical frequency 1152; its complete whole-core ordinary norm is $<4.849\,10^{-8}$ by [CRA.7](R133-supplement-actual-complete-core-residual-restriction-and-selected-ordinary-source.md). Thus $\mathcal A_z(f_b)\le g(r)e^{1152z}$ with $g(r)=\sqrt{577}\|f_b(r)\|_{L^2_\phi(\ell^2)}$ and $\|g\|_{L^2_r}<1.166\,10^{-6}$. This includes all means and selected changes on the actual positive side.

For clarity, local analytic existence for these continuous radial coefficients needs no radial analyticity. The difference equation is
$$
   h_r=F(Q_b+h)-F(Q_b)-f_b,\qquad
   F(Q)=[d\,I_2+\gamma mJ(K)]Q_\phi+\beta(-u,v)-\beta(u^2+Kv^2)Q .
$$
[TH.7](R144-supplement-complete-low-norm-tame-Hessian-and-mean-preserving-smoothing.md) gives $B=4.730$ for $|\beta|\max(1,|K|)$ and $G=13.862$ for $\gamma\max(1,|K|)$ on the core. In the time-integral equation multiply the entire integrand by a formal scalar $\lambda$ and solve successively by powers, starting with the true initial $h$. Every new coefficient uses only integrals and angular derivatives of preceding ones and the known analytic coefficients. For the sum of absolute angular derivative majorants through power $N$, at $\lambda=1$, multiplication and differentiation are bounded by nonnegative convolutions. If the sum is $w_N$, its differential majorant is bounded by
$$
       P(a+w_N)\partial_z w_N+Lw_N+g(r)e^{1152z},\qquad
       P(x)= (\pi/8)2Bx^2+Gx .
$$
Here $L=1800$ suffices when $a+w_N\le7.03$. In fact the principal coefficient difference acting on $(Q_b)_\phi$ costs at most $[(\pi/8)4B(7.03)+G](5.6)w_N$, and the reaction difference at most $[B+6B(7.03)^2]w_N$. The primitive is bounded by $\pi/8$ at every angular derivative. To justify the displayed differential inequality for the coefficient majorants, take each term's integrated nonnegative bound with initial terms only in power zero. Summing powers through $N$ only drops nonnegative convolution terms. This construction works for each analytic time coefficient with finite inputs and all angular orders strictly inside its available radius.

On a real radius moving as $z'=-282$, the derivative loss is absorbed since $P(7.03)<282$. Integrating the scalar inequality for all $N$ gives local uniform absolute convergence on a smaller positive radius, as long as its initial majorant and integrated source stay below the bootstrap. The positive radius supplies derivative convergence on a narrower strip and passage through the integral equation. The same estimates for differences (or the iterative Volterra uniqueness bound with an intermediate shrinking strip) give local uniqueness among analytic solutions: for zero initial difference and no source, the real analytic norm remains zero after absorbing its principal derivative, on a shorter interval. Original interfaces are crossed in this integral formulation. This argument restarts also from bounded analytic data on any uniformly positive smaller radius; for a small bootstrap use the existing initial bound and take the time length small, with the source integral bounded by its full $L^2$ norm times the square root of that length. In particular start at $z=.000054$ and take $T=1.8\,10^{-7}$. The final radius on this line is $.00000324$. Uniformly in $N$ the integrated upper is $e^{1800T}[.000055+.000197(.000054)/(.000002)+e^{1152(.000054)}\sqrt T(1.166\,10^{-6})]<.00538$. It closes $a+w_N<7.03$ and proves actual analytic existence on this entire positive window, with a strip at each radius at least $.000054-282(r-r_*)$.

To propagate the solution with its geometric error, use its **true real scalar transport $d$** for the differentiated difference; only the remaining principal term $\gamma mJ(K)\partial_\phi h$ still costs a full analytic derivative. Work while $w\le .001$ and $0<z\le 5\,10^{-6}$. The actual complete mean initially has $|m|<1.246$. Its exact scalar equation remains valid in the positive region; $|\beta(1-\langle S\rangle)|\le B[1+2(7.03)^2]$ here. Hence $|m|<1.247$ up to time $1.8\,10^{-7}$. The principal cost is consequently $<17.29\,\partial_z w$. For the scalar drift commutators of derivative orders $j\ge1$ use $\partial_\phi d=-\beta P_\perp S$, with the projection fee at most two. Thus
$$
  \sum_{j\ge1}\|\partial_\phi^jd\|_\infty z^j/j!
       \le z\,4B(7.03)^2<936z .
$$
Multiplying by $\partial_z w$ covers all differentiated drift terms except the unchanged real transport, which does not grow the supremum. The zero-order difference and the known source retain the $1800w+g e^{1152z}$ bound just proved. This calculation may first use finite derivative sums of the difference; the scalar commutator coefficient uses the full locally analytic state. Equivalently use the convergent analytic sums on every interior radius and pass to the limiting radius by monotonicity. Use
$$
          z(r)=5\,10^{-6}-17.31(r-r_*).
$$
Since $17.29+936(5\,10^{-6})<17.31$, this absorbs the entire additional derivative. At $T=1.8\,10^{-7}$ the terminal radius is still $>1.88\,10^{-6}$. Equations (1)--(2) and the full source yield on this interval
$$
 \begin{split}
 w&\le e^{1800T}\left[5.5\,10^{-5}
       +.000197\,\frac{5\,10^{-6}}{.000056-5\,10^{-6}}
       +e^{1152(5\,10^{-6})}\sqrt T(1.166\,10^{-6})\right]
       <7.44\,10^{-5}.                                                      \tag{3}
 \end{split}
$$
This strictly improves the bootstrap. The entire second radius line lies strictly inside the preliminary existence strip, since both are affine and the gap is positive at both endpoints. All differentiated analytic series used to get (3) therefore converge on a larger strip throughout. This step uses actual existence from the first majorant, independent of the improved estimate for the real drift. Continuous dependence of this waist family follows from local analytic stability on interior strips; alternatively the uniform real derivative bounds give compactness of all lower jets and the integral equation and analytic uniqueness identify every subsequential limit.

The chosen $|t|$ changes only the mean-zero waist shape. The same analytic negative estimate and the same positive ODE uniqueness supply the common branch for every such $t$. The change from $Q_b$ to raw is $<2\,10^{-9}$ by OT. Thus (3) supplies the claimed full physical $C^0$ ball, the sign of $v$, and a strictly positive chart density on the actual positive interval. The solutions on the two sides agree in all their root Cauchy data, and the original equations supply their common first radial derivatives. The same waist frame integration as in OT therefore gives a $C^2$ isometric immersion and a continuous family on the enlarged annulus.

The angular radius does not pay the positive interval up to the physical cut. For example on $[.85,.9]$ the [original collar scalar fee](R133-supplement-actual-selected-parameter-core-scalar-fees-and-collar-jets.md) gives $\gamma>2.8202,\ K>.11404$. In any solution retaining the required raw $10^{-4}$ ball and the [SM.23--24](R144-supplement-mean-exact-compact-centres-on-the-selected-metric.md) gap, $|m|>.0898$ there. The integral of the imaginary principal speed $\gamma|m|\sqrt K$ on just that collar is $>.0042$. A full forward elliptic Cauchy argument charging this speed to the presently certified ordinary root analytic width $.00056$ has insufficient budget. This is a limitation of this estimate, not an obstruction to the boundary-value solution. The remaining problem is to select the true waist shape and match the positive stable/unstable and physical-cap ports, phase, independent means and world conditions at one metric.
