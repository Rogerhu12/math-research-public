# The direct angular shells of the physical rotation differential

At the exact R516 lock and the associated R511 pair $(\nu_*,\kappa_*)$, the direct physical rotation row restricted to material harmonics $|j|\ge J$ in the whole $H^1$ norm obeys
$$
 \|\Phi_v Q_{\ge J}\|\le\min\{150.926687,\ 84628.24e^{-.0002476J},\
                  .008214643+191849.01e^{-.00315J}\}.
$$
In particular its norms on $J=4097,6144,8192,65536,131072,262144$ are bounded by $.484811,.008970,.008216,.007592,6.811\,10^{-10},5.481\,10^{-24}$, respectively. With one additional physical angular derivative on the test field the respective high-shell bounds at $131072$ and $262144$ are $.000267795$ and $4.311\,10^{-18}$. The normalization is the original $\theta$ in radians, $x=3\theta$, normalized angular measure, and $\Phi$ in physical radians. These are direct-row prices before adding the independently paid R517 head feedback.

## Removing the transported Jacobians from the integrand

Use the notation of the [full material covector](2026-12-07-e68bc6c3-R487-true-physical-rotation-weak-covector.md). Let $h_t$ be the true label on the current leg and $J_t=\partial_{\theta_b}\theta_t$ the angular Jacobian from the chosen base. Real derivatives of normalized labels with respect to $x$ equal physical-label derivatives in radians. On each leg $h'_t(\theta_t)J_t=h'_b(\theta_b)$; end rotations add constants to the labels. Also $h_b'(R)R'=h_b'$. Substitution into the exact volume formula and the change of angular variable $d\theta_b=d\theta_t/J_t$ give
$$
 \Phi_v z=\sum_{\rm legs}\int_{\rm oriented}
       \left\langle (h'_t)^2\,B_c\cdot(z,z_\tau,z_\theta)/\Omega\right\rangle_\theta d\tau .
$$
Here $c=c_*$, and the material-coordinate coboundary has already canceled at the two ends. The two visits to each interior latitude are counted. The same argument applies to $B_{\rm metric}$ for real metric controls. In the real R505 flux variables, $h_t'=Q_t e^{I_{t,N}}(H_N'/Q_N)\circ f_{t,N}$ on the northern suffix, also using reflection and an irrelevant additive constant on the other branch. As $Q_t^2/\Omega=-C/W_c$, all $1/C$ terms of the scalar coefficient cancel after this substitution. The estimates below use the holomorphic label itself in the first formula. For estimates with any real scalar multiplier $b$ of the integrand, the absolute integral is at most $150.926687\sup|b|\,\|z\|_1$; the R496 weighted radial proof used the absolute values of the jet vector, of the oriented densities, and of each leg's integral before applying Cauchy--Schwarz.

## A complex latitude-to-north label on both legs

Let $Y(t,y)$ denote the finite R516 backward transported angular coordinate including its finite constant tangent at $c_*$. Its argument is the Möbius angle $y$ and its value is the northern normalized *physical* angle. The finite northern data are the truncated physical inverse warp, whose full tail is included in the R516 comparison. Denote its true counterpart by $F_t$. On the whole meridian the real slope of the comparison is $>.39464$, its absolute derivative on the $.008$ Möbius strip is $<2.531$, and its full integrated defect is $E<4.0047\,10^{-11}$. These are the all-time bounds in run 47700644878; each remaining suffix costs at most the total absolute defect. More explicitly, applying the R516 target-coordinate argument to the interval from the chosen section to the north, the integrated error costs $E$, while at the boundary $|\Im y|=.008$ the signed imaginary displacement of $Y$ from the real axis is at least $.008(.39464)$. Thus real degree one and the same strip-invariance proof give $|F_t-Y|\le E$ on $|\Im y|\le.0012463$, since $2.531(.0012463)+E<.008(.39464)$. One can use the sharper input numbers $2.530464$ and $.39464036$ in this last comparison. The complex real-part slope lower bound on the whole original strip, integrated vertically, is the R516 material slope bound. Both branches have these estimates by reflection. On the inner $|{\rm Im}\, y|\le.0006231$ the derivative of $F_t$ is bounded by $2.532$, by Cauchy on $F_t-Y$; its imaginary value is bounded by $2.532(.0006231)<.00158$.

On $|\Im x|\le.0002476$ the exact disk automorphism has $|dy/dx|<2.516368$, so $|\Im y|<.0006231$. Use $h_t(x)=A(H_0(F_t(y(x))))+\mathrm{const}$, the finite real odd northern label $H_0$ and the R509 correction $A$. The material input of $H_0$ is in $|\Im x_N|<.002$, where $|H_0'|<1.137465$. Its image is inside the true $A$-strip of width $.00250257117$. The actual interval bound $|A'-1|<.028687267$ on that strip now gives $|h_t'|<7.45520$ for all sections of both legs.

Use the R496 whole-field band bounds $|W_c|<7.002$, $|M|<1.141$, $|X|<8.152$, $|P|<1.511$, $|u|<1.001$, $w\in(.9987,1.722)$ and $|m|<\sqrt{9.543}$. At this physical strip width the harmonic real-part bounds of R496 give $|C|>.38611$, $|W_c|>.63065$. Inserting them into $s_c,B_c$ gives
$$
 \sup_{t,|\Im x|\le.0002476}|(h_t')^2 B_c/\Omega|_{\ell^2}<23955.654 .
$$
The two translated Fourier Parseval inequalities give a shell factor $\sqrt2\,e^{-sJ}$ on each latitude. Apply Cauchy--Schwarz in time over $t_N-t_S<1.56$ and add the two legs to obtain the first exponential in the result. Since $\sqrt{1+9j^2}e^{-.0002476j}$ is decreasing for $j\ge4097$, the same proof on the translated Fourier sums gives the bound after one angular derivative by multiplying the first exponential at $J$ by $\sqrt{1+9J^2}$.

## A wider comparison and a real bound on its whole error

Set $\widehat h_t=H_0(Y(t,y(x)))$. On the wider physical strip $|\Im x|\le.00315$, direct differentiation of the same disk automorphism gives $|dy/dx|<2.53$. Hence $|\Im y|\le.0079695<.008$ and $|\Im Y|\le2.531(.0079695)$. The actual 76 nonconstant northern coefficients have $3\sum j|H_{0,j}|<.1371$, so
$$ |H_0'(Y)|\le1+.1371e^{76|\Im Y|},\qquad |\widehat h_t'|<10.470 .$$
At the wider strip the R496 real-part estimates give $|C|>.36136$, $|W_c|>.61994$. The preceding translated-vector calculation with these inputs has prefactor $<191849.01$ for the complete comparison row.

On the real axis $h_t'/\widehat h_t'$ is the product of $A'$, $H_0'(F_t)/H_0'(Y)$ and $F_{t,y}/Y_y$. From R516 the first factor lies in $1\pm .000027131$. The second differs from one by at most $76(.1371)E/(1-.1371)$. For the third, Cauchy at a real point gives deviation at most $E/(.0012463\cdot.39464)$. The same real $Y$-argument is used in each ratio; the derivative of the material warp cancels. Let $a,A_+$ be the products of the three resulting lower and upper endpoints. The squared coefficient replacement costs at most $\max(a^{-2}-1,1-A_+^{-2})$ relative to the *true* integral's absolute value at every point. Its whole weak error is therefore $<.008214643$. Adding it to the wider-strip shell gives the second exponential estimate.

The selected finite-angular material response and its coupling back into this phase row are separate from the direct row proved here. The large finite middle block and the nonlinear correction in the physical weighted second-derivative norm remain outstanding.

[R516 all-time receipt and actual labels](2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json) · [R496 field and strip bounds](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [R509 two-label construction](../results/R509-effective-analytic-odd-labels-on-the-physically-locked-threefold-return.md) · [Directed prices](2026-12-07-e68bc6c3-R487-direct-phase-angular-shells.mjs) · [Receipt](2026-12-07-e68bc6c3-R487-direct-phase-angular-shells-receipt.json)
