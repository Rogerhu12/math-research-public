# A strictly ordered physical foot on the nonlinear four-mode solution graph

Here $z$ denotes displacement from the negative-quintic comparison field; the external auxiliary column is frozen at the historical positive-quintic input. The correction gives both coordinate radii and verifies the unchanged shooting and rotation estimates. [Source sign and corrected shooting coordinates](../notes/2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

On the whole closed R549 rectangle
$$
 |x|\le6.317\cdot10^{-8},\qquad |y|\le4.803\cdot10^{-7},
$$
fix $y$ and vary $x$. There are odd, orientation-preserving charts on the two moving turning circles in which the **actual positive physical foot of the nonlinear solution** strictly increases at every angle. In physical radians, its infinitesimal displacement after removing the two chart velocities, multiplied by its true outgoing $Q_N$, exceeds $.0007062$ per unit $x$. The complete return is therefore strictly ordered in these charts. Its rotation number is continuous and nondecreasing, and two distinct parameter values cannot have the same irrational rotation number. Bracketing $\alpha_{1693}$ or excluding a rational plateau on the entire interval requires additional estimates.

The solution field is $v=v_b-q_3+(xd_1+yd_2)A+z(x,y)$, with the solved physical amplitude $\eta_b+\delta\eta(x,y)$ and auxiliary $\delta\kappa(x,y)$. The radial variable is continuous, the field and tests have physical frequencies $0,3,6,9$, and both ends use their original genuine nonlinear caps and projected slope primitives. The graph includes the center and material amplitude gauges. [R549 equation and domain](R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Current raw derivative and its inverse](../notes/2026-12-07-e68bc6c3-R549-regular-shooting-graph.md)

## The signed response on the entire meridian

Write $B$ for the R512 material operator, $S$ for the result of eliminating all zero-nodal meridional functions, and $h_i$ for the two matched R540 quintic comparison responses including their two scalar coordinates. At the smooth state let $b_i$ be its geometric weak load under $(\dot v,\dot{\log w})=(A d_i,d_i)$. The R540 time enclosures cover every current control on the closed rectangle. They give $\|Bh_i+b_i\|_*<1.138971\cdot10^{-7},1.202798\cdot10^{-7}$ and $\|h_i\|<.000013634,.000013732$. Norms use $H^1(d\tau\,d\theta/(2\pi))$ and $(16\dot\eta,\dot\kappa)$. [Complete signed trials and both caps](../notes/2026-12-07-e68bc6c3-R540-four-certified-material-responses.md) · [True reduced singular gaps and reconstruction](R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md)

The first R512 left and right Ritz directions $\ell,u$ have $\sigma=.000426481091$, left defect $e_L<.000041492$, angle to the first left line with sine $<.021199$, and Gram error below $4.3\cdot10^{-11}$. The first left quintic produces signed source pairings $(5.02365764444\pm1.338595156)\cdot10^{-9}$ and $(5.00557227100\pm1.409227967)\cdot10^{-9}$. Both use the exact frame hashes and 1657 intersections of the source and finite-element cells. Evaluation multiplies each radial panel by its own length inside the scalar test, with a shape assertion before the summation. In the preliminary run a broadcast between a two-dimensional scalar test and three-dimensional widths corrupted its two scalar pairings. Only the separately computed dyadic right inner products and zero-nodal source bounds from that run enter here. [Corrected signed-test source](../notes/2026-12-07-e68bc6c3-R549-projected-compact-loads.py) · [Hashes, run IDs and original signed intervals](../notes/2026-12-07-e68bc6c3-R549-solved-first-foot-receipt.json)

Put $y_i=(b_i)_{\rm eff}+S(h_i)_N$. The two complete zero-nodal adjoint-lift errors in the measured source pairings cost $2.729851\cdot10^{-10},3.289453\cdot10^{-10}$. Indeed the derivative-dual norm of each source on zero-nodal tests is obtained from the two weak coefficients $p_i,q_i$ by $\|p_i\|_2+(1449\cdot3.14)^{-1}\|q_i\|_2$, with the inverse physical cosine masses inside both norms. Multiply by the measured left zero-nodal defect $.000021361660$ divided by the true coercivity $.09738581$. The signed nodal cross term is $\sigma\langle u,(h_i)_N\rangle$, using the original dyadic coefficients, exact element lengths and the full piecewise-linear $H^1$ sums. It cancels the two nominal source centers to within $1.4\cdot10^{-16}$. Its remaining error is at most $e_L[1+\sqrt{82}/(1449\cdot3.14)]\|h_i\|$. This gives
$$
 |\langle \ell,y_i\rangle| <2.178409\cdot10^{-9},\quad 2.309076\cdot10^{-9}.
$$
In addition, for $r_i=Bh_i+b_i$, the actual zero-nodal derivative dual costs $z_i\le H_Z\|r_i\|_*$, $H_Z<1.000003$. Thus $\|y_i\|\le\|r_i\|_*+.304343z_i$. Bound its projection onto the first true left line by $(|\langle\ell,y_i\rangle|+.021199\|y_i\|)/\sqrt{1-4.3\cdot10^{-11}-.021199^2}$. Apply the separate singular lower bounds $.00036448590,.00261975141$ to this projection and its complement in quadrature. The R512 reconstruction adds $H_Zz_i/.09738581$ and multiplies the nodal answer by $1+H_Z\sqrt{.304343^2+.004130^2}$. In particular
$$
 \|B^{-1}r_i\|<.000077557,\quad .000081911.
$$
[Left singular projection and exact radial extension](../notes/2026-12-07-e68bc6c3-R539-signed-first-projection.md)

Let $L_*$ be the full nonlinear derivative at the actual solved point. R540 and R549 give $\|L_*-B\|<.000098+.000083366$, $\|L_*^{-1}\|<28621$. The geometric source changes by less than $1.761602\cdot10^{-10}$ in either unit column. The additional profile term must be retained because $\delta\kappa$ at a projected nonlinear zero can be nonzero. The exterior column at the fiber is $l_b b_b/l_\Gamma$, $l_\Gamma=(-C_\Gamma)^{-\chi}$ fixed at the smooth state of that fiber. Its derivative costs at most $|\delta\kappa|\sqrt{.0171}\cdot10\,|\partial_i C_\Gamma|/.474$ on the support. Here $|\delta\kappa|<3.006\cdot10^{-9}$, $|\partial_i C_\Gamma|<.00417$ by the formula below, and $|l_b b_b/l_\Gamma|<10$ by $b_b=-w_b^2\sqrt{W_b}Z/(4v_b^2)$, $|Z|<2$, $v_b\ge W_b/2>.574$, and the relative factor $|l_b/l_\Gamma|<1.01$ on this shell. It vanishes at both cuts, as does the entire direct geometric column. The resulting extra weak cost is $<3.456\cdot10^{-11}$. With $L_*^{-1}B=I-L_*^{-1}(L_*-B)$ and $\|B^{-1}b_i\|\le\|h_i\|+\|B^{-1}r_i\|$, the solved response therefore satisfies
$$
 \|(\partial_i z,16\partial_i\delta\eta,\partial_i\delta\kappa)\|
 <.000570582,\quad .000598143 .
$$
[Scope and normalization of the profile](../notes/2026-12-07-e68bc6c3-R536-recentered-radial-inverses.md) · [Geometric shell-column difference along the solved graph](../notes/2026-12-07-e68bc6c3-R549-solved-shell-columns.md)

## Direct differentiation at the solved field

For the positive foot use $c=-M/C+n/Q$, $n=\sqrt{-k}$, $Q=-wC/\sqrt W$, $(X,M,C)=(B_{11},B_{12},B_{22})$, $p=v_\tau,a=v_\theta$. At fixed solved increment and fixed additional $\eta$, the $x$ column sets $\dot v=A d_1$, $\dot{\log w}=d_1$, holding both turns fixed. Writing $d=d_1$, differentiation gives
$$
 Q\dot c=\frac{d''}{2n}
 +\frac{w}{\sqrt W}\left(\dot M-\frac{M}{C}\dot C\right)
 +n\left(-d-\frac{\dot C}{C}+\frac{\dot W}{2W}\right),
$$
where
$$
 \begin{aligned}
 \dot C&=(d A''+uA d'+p d')/w^2-2d(C+1),\\
 \dot M&=(A'd'-uA'd-ad')/w^2-2dM,\\
 \dot W&=2Ad-2(pAd'+aA'd)/w^2+2d(2v-W).
 \end{aligned}
$$
The physical first variation multiplies this integrand along the actual foot by $\exp\int_\tau^N A_0$, $A_0=uX/C+Fp/(CW)$. The shell's distance from the old north turn is between $.0009765625$ and $.01515$. In it $w>1.5816$, $W>1.1488$, $-C>.474$, $|M|,|a|<.1781$, $|p|<2.096$, $|u|<.391$, $v<1.552$ and $w<1.594$. These follow from the R540 closed shell boxes and the R549 solved jet changes; in particular $-C=D W^{3/2}$ with old $D>.38682848$. With $h=1/64,\ \ell=7/32$, use $|d|\le(h\ell)^2$, $|d'|\le h\ell$, $|d''|\le1$, $|A|,|A'|,|A''|<2.319475,.788364,3.131726$. The fixed quadratic metric germ $-k=2.27351126354\,t-47.8596306641\,t^2$ here, including the two bounded shell corrections to $-k$ and then the extra $\eta$ error $<1.032\cdot10^{-9}$, gives $.002<n^2<.19^2$. The quoted decimal germ coefficients denote the intervals in the R540 source. The exponential on this entire suffix is in $[1/1.00056,1.00056]$, using the old all-angle $.030364$ envelope, the true R549 transfer $<.006$ and length $<.01515$ including the moved north turn. The two regular terms together consequently cost $<.000107488$.

The R540 bound $.005173085$ holds also for the singular term alone on the original smooth metric, uniformly over every allowed path weight in the original exponent interval. In its computation the regular interval is centered at zero, and the positive and negative parts of each translated $d''$ pulse are separately bounded for arbitrary such weights before taking the common bump average. Clip the current weight to that same interval. Its discrepancy costs at most $.000104\cdot .01515/(2\sqrt{.002})$. Changing the metric in $1/(2n)$ costs at most $1.00056\cdot .01515\cdot1.032\cdot10^{-9}/(4\cdot.002^{3/2})$. Thus the fixed-field part of $Q_N(f)\partial_x f$ exceeds $.0050479384$. [Original two-shell exponential and translated pulse bounds](../notes/r508_physical_material_integral/moderate_shell_lock.py) · [Same shell angular moments and frame](../notes/2026-12-07-e68bc6c3-R540-angular-moment-residual.md)

## Removing the endpoint chart terms

The additional solved response has the same volume formula as the R549 rotation-drift estimate. That estimate gives $7.565466\|\partial_x z\|_{H^1}+13.026531|\partial_x\delta\eta|$ on each physical ray, uniformly on the entire solved tube, using the actual signed meridional amplitude primitive and moving-turn coordinates. The resulting cost is $<.004341640$. For either endpoint set $e_i=\partial_x z_\theta/(w\sqrt W Q)+c_0\partial_x t_i$, $c_0=-M/C$. These odd fields exist and are continuous in the control, with continuous angular derivatives, by the finite angular shooting graph and the simple two turns. The prescribed field $A d_1$ vanishes near the endpoints. The calculation proves the uniform pointwise bound
$$
 Q_N(f)[\,\partial_x f-e_N(f)+f'e_S\,]>.0007062.
$$
For each fixed $y$, integrate $T_i'=e_i\circ T_i$ in the parameter $x$ from the left face, starting at the identity, at both ends. The odd flow charts commute with reflection. The reparametrized foot $T_N^{-1}fT_S$ has positive parameter derivative everywhere by the displayed strict bound and positivity of the chart derivative. The other foot is its reflected partner, decreasing in $x$. Composing the first with the inverse of the second gives a strictly increasing family of return lifts on the fixed north circle. At each parameter this conjugates its physical return by the corresponding north chart.

For completeness, if $F<G$ are two strictly ordered orientation-preserving lifts with period $P$ and $\rho(F)=\alpha$ irrational (in cycles), their rotations are distinct. Set $H(t)=\sup_{n\in\mathbb Z}[F^n(t)-n\alpha P]$. Each displacement $F^n(t)-t$ oscillates by at most $P$ and its extrema enclose $n\alpha P$ by iteration. Thus $H$ is finite, nondecreasing, of degree one, and $H(Ft)=H(t)+\alpha P$. Any jump of $H$ would have the same positive size along the entire nonperiodic $F$ orbit, contradicting finite variation on a period. Thus $H$ is continuous. Were $\rho(G)=\alpha$, a $G$-invariant probability would give $\int[H(Gt)-H(Ft)]\,d\mu=0$. The continuous integrand is nonnegative. On the support, every interval $[Ft,Gt]$ would be contained in one fiber of $H$. Its length is uniformly bounded below by $\min(G-F)>0$, so only finitely many distinct fibers can occur. But $H(Gt)=H(t)+\alpha P$ there, making their cyclic label set invariant under the irrational rotation, a contradiction. This proves the claim about irrational plateaus. A strictly ordered family can have rational plateaus. The original R540 lock and the R549 nonlinear equation still describe different fields until an equality of actual rotation numbers is proved. [Moving-turn first variation](../notes/2026-12-07-e68bc6c3-R549-projected-rotation-drift.md) · [Directed R553 arithmetic](../notes/2026-12-07-e68bc6c3-R549-solved-first-foot-prices.mjs)
