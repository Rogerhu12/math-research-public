# R500. An all-angle Cauchy estimate between the two genuine turning circles of the final scalar

On the complete negative band of the final physical R487 reference field of SHA256 
`27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, the forced fixed-type Jacobi equation has the following forward estimate, including both turning circles. Angular norms in this statement use material measure $d\theta/(2\pi)$; $H^1$ uses the physical derivative $\partial_\theta$. Write $y_S$ for the displacement at the south turn and $v_S=(\partial_\tau+c_0\partial_\theta)y|_S$ for its material common-drift velocity. The source density in material coordinates is $f_\theta$ and its dual kinetic norm is $f_*=\sup_\tau\|f_\theta/\sqrt{A}\|_2$, where $A=-B_{22}/W^{3/2}$. Put
$$
 M_*=1.141\,10^7\bigl(.712\|y_S\|_{H^1}+38.03\|v_S\|_{H^1}+1.362 f_*\bigr).
$$
Then at the true north turn,
$$
 \|\sqrt A\,(\partial_\tau+c_0\partial_\theta)y\|_2\le M_*,
 \qquad \|y\|_2\le27.32M_* . \tag{1}
$$
This is an a priori bound for the entire angular equation and all its smooth solutions. The proof also constructs finite-energy weak solutions for the stated initial data and bounded source by approximation. The signed equation is the self-adjoint fixed-type operator of R476 with cutoff one on the entire negative interval. The two exact polar boundary maps and the inverse of their joint return are separate input to the *closed* Jacobi problem. [Fixed-type equation](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md) · [Complete scalar residual](R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md)

## Equation and material norms

Use $g=w^2(d\tau^2+d\theta^2)$, $u=w_\tau/w$, $\kappa=-w^2K\ge0$, $b=-B_{22}>0$, $Q=wb/\sqrt W$, and $D_c=\partial_\tau+c_0\partial_\theta$, $c_0=-B_{12}/B_{22}$. Start the transported coordinate $\phi$ at the south turn by $\phi_\theta=Q/\langle Q\rangle$, $D_c\phi=0$. Write $J=\partial_\phi\theta$ and use normalized averages throughout. The physical kinetic and transverse coefficients are
$$
 A=b/W^{3/2},\qquad D=1/(w^2b\sqrt W).
$$
In the transported coordinate the coefficients are $a=JA$, $d=D/J$. Thus $T(p)=\langle |p|^2/a\rangle_\phi$, with $p=a\,\partial_\tau y|_\phi$, and $S(y)=\langle d|y_\phi|^2\rangle_\phi=\langle D|y_\theta|^2\rangle_\theta$. The complete equation has the form
$$
 p_\tau=\kappa\,\partial_\phi(dy_\phi)-V_f y+J f_\theta,\qquad V_f/a=( -2\kappa+3w^2F/W)/b .
$$
The sign of the independently prescribed source is immaterial. In particular $\|Jf_\theta\|_{1/a}=\|f_\theta/\sqrt A\|_2$; all changes between angular variables in (1) use their exact Jacobians.

Along this common flow $(\log a)_\tau=g_1+h$, $(\log d)_\tau=g_1-h$, where $g_1=-u-D_c\log W$, $h=uB_{11}/B_{22}-Fv_\tau/(Wb)$. The exact residual identity gives $|D_c\log W|\le 2|\nabla v|(\kappa+w^2|F|/W)/(wb)$. Also $B_{11}/B_{22}=(B_{12}/B_{22})^2+(-\kappa+w^2F/W)W/(w^2 b^2)$. Since $u>0$ and $u_\tau=\kappa$, the negative part of $h$ can be integrated without bounding the square of the mixed coefficient. On the entire strip one has $w>.9987$, $w<1.722$, $.6315<W<7.001$, $.3882<b<7.525$, $|B_{12}|<1.141$, $|B_{11}|<8.152$, $|\nabla v|<2.105$, $|F|<1.885\,10^{-9}$, length $<1.56$, and $.04466829380807395<u_S<u_N<.3895506599545689$. These give
$$
 \int_S^N\max(0,\sup_\phi(|g_1|-h))\,d\tau<7.842 . \tag{2}
$$
Indeed the integrals of the nonresidual terms are bounded by $.39(N-S)+2(2.105)(u_N-u_S)/(.9987\cdot.3882)+7.001(u_N^2-u_S^2)/(2\cdot.9987^2\cdot.3882^2)$. The additional pointwise bound is $|F|[2(2.105)w_{\max}^2/(w_{\min}b_{\min}W_{\min})+.39/b_{\min}^2+2.105w_{\max}/(W_{\min}b_{\min})]$. Each majorant is nonnegative and applies also to any subinterval. [Exact common-flow identities](R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md) · [Final whole-annulus coefficient bounds](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json)

## Energies at both types of endpoint

Take $\mu=.65$ and $H(y)=S(y)+\mu\langle |y|^2\rangle_\theta$. The last term uses fixed material measure even though $a,d$ use a transported coordinate. Continue the prescribed southern velocity by $V_0(\tau,\theta)=v_S(\theta)$ at fixed material angle. At bridge clock $T=.82$ change from
$$
 E_S=T(p-aV_0)/\kappa+H(y) \quad\text{to}\quad E_N=T(p)+\kappa H(y).
$$
In each half the kinetic/transverse cross derivatives cancel exactly. For the first energy the remaining derivative of $\kappa$ costs only $[-\kappa'/\kappa]_+$; for the second it costs $[\kappa'/\kappa]_+$. The initial translated momentum vanishes at the south turn, so $E_S(S)=H(y_S)$ for smooth data. Both rates containing the positive part vanish on a one-sided neighborhood of their adjoining simple root.

Here are the other coefficients in the squared energy inequality $E'\le L E+2\sqrt E\,G$. The diagonal kinetic and transverse terms contribute at most $\max(0,\sup(|g_1|-h))$. Write $x=W^{3/4}$ and take the extrema over the known scalar boxes. The interaction of the physical mass with velocity and of the curvature potential with velocity costs at most
$$
 \sqrt\kappa\,\sup\frac{2/(x\sqrt\mu)+x\sqrt\mu}{\sqrt b}
 +\frac{|F|}{\sqrt\kappa}\sup\frac{3w^2}{W\sqrt b\,x\sqrt\mu}.
$$
The supremum of the first coefficient is $<6.538$ by convexity in $x$ and the two endpoints. To differentiate physical mass use $\partial_\tau y|_\theta=D_c y-c_0y_\theta$. Its remaining term has squared-energy cost $\sup\sqrt\mu\, |c_0|/\sqrt D\le\sqrt\mu\,w_{\max}W_{\max}^{1/4}\sup|B_{12}|/\sqrt{b_{\min}}<4.136$. These estimates follow from $2st\le s^2+t^2$, with the appropriate scaled kinetic, gradient and mass energies. They include the angular constant mode.

On the south half $G$ can be taken as
$$
 \sqrt{H(V_0)}+
 \frac{\|[(g_1+h)V_0+c_0\partial_\theta V_0]\sqrt A\|_2+
       \|f_\theta/\sqrt A\|_2}{\sqrt{\kappa}} .
$$
The three lift terms come from the equation for $p-aV_0$, the spatial part of $\partial_\tau y|_\phi$, and the physical mass. In particular their bounds require just one spatial derivative of the prescribed southern velocity. On the north half take $G=\|f_\theta/\sqrt A\|_2$. At the switch, the triangle inequality gives $\sqrt{E_N}\le\sqrt{\kappa_*}\sqrt{E_S}+\|V_0\sqrt A\|_2$.

## Radial integrations and endpoint costs

Here $T$ is the exact physical conformal time minus the degree-96 field's true south-join time. The curve has precisely the two recorded simple roots. The entire negative interval, including both roots, has the following rounded upper bounds.

| Quantity | South root to $T=.82$ | $T=.82$ to north root |
|---|---:|---:|
| Adverse variation of $\log\kappa$ | $5.8620$ | $8.0229$ |
| $\int\sqrt\kappa$ | $.46382$ | $.19737$ |
| $\int\kappa^{-1/2}$ | $1.47089$ | $3.66030$ |

The switch has $.15579057<\kappa_*<.15579058$. Combining the directed values before decimal rounding gives $\int L<32.49957$ and $\exp(\frac12\int L)<11407506$. This bounds propagation of $\sqrt E$ over any subinterval, with the same positive integrands. In particular all source costs are finite up to the turning circles. With $g_0=2(2.105)/(.9987\cdot.3882)$ one may use $|g_1+h|\le .39(1+8.152/.3882)+g_0\kappa+|F|[g_0w_{\max}^2/W_{\min}+2.105w_{\max}/(b_{\min} W_{\min})]$ when estimating the south lift. Then its integrated norm is $<86.53\|v_S\|_{H^1}$. The supremum of $\sqrt{E_N}$ is bounded by $M_*$ after adding the initial and switch terms. Finally
$$
 \|y_N\|_2\le
 \left((\mu\kappa_*)^{-1/2}
       +|I_N|\sup A^{-1/2}
       +\sup(|c_0|D^{-1/2})\int_{I_N}\kappa^{-1/2}\right)\sup_{I_N}\sqrt{E_N}.
$$
This proves (1). For $f_\theta=w^2W^{-3/2}F$ alone, $f_*<1.2664\,10^{-8}$; the more precise directed factors give $M_*<.197$ for zero initial data when $M_*$ is evaluated before rounding its three coefficients. This coarse Cauchy error leaves the closed boundary problem's small-error condition open.

For smooth solutions, the proof first applies in the open halves and then passes to each true turn. One can also approximate arbitrary data in the stated norms by angular Galerkin solutions in $\phi$. Use smooth data first; when the velocity lift is prescribed, approximate **the entire prescribed lift** in the finite test space for each time, so its value, first spatial derivative and first time derivative converge uniformly. Equivalently use its Fourier projection in $\phi$, where $V_{0,\tau}=c_0v_{S,\theta}$ for smooth data. The projected weak equation tested with $y_\tau$ minus that lift yields the same energy bound up to vanishing lift errors. At the initial circle the projected initial velocity equals the projected lift there. With smooth prescribed data, the mass and spatial identities above then pass to a subsequential weak solution; the north displacement has a strong-in-time $L^2$ trace by the integrable bound on the material time derivative. Approximation of $H^1$ initial data follows from linearity and the same uniform difference bounds. The estimate (1) does not posit a bounded inverse for a two-sided space of Jacobi solutions.

## The principal-symbol-preserving nonlinear normalization

The same rounded inequality (1) applies at this fixed scalar to the actual scalar derivative of $(-B_{22})^{-\chi}F/W^{3/2}$ after division by the positive prefactor. On the negative band $\chi=1$. The extra material density, up to an overall sign, is $(\varphi_\theta+u\varphi c_0)y_\theta-u\varphi D_c y$, with real bounds $|\varphi_\theta|<2.451\,10^{-6}$ and $|u\varphi|<9.683\,10^{-9}$. Since $(AD)^{-1/2}=wW$, its additional contribution to $\int L$ in the two halves is at most
$
 (2.451\,10^{-6} +2.94\cdot9.683\,10^{-9})\,
         1.722\cdot7.001 \int\kappa^{-1/2}
 +2\cdot9.683\,10^{-9}\sup A^{-1}\,(N-S)<.000157 .
$
The southern lift pays in addition $9.683\,10^{-9}\sup A^{-1/2}\int_{I_S}\kappa^{-1/2}\|v_S\|_2<10^{-7}\|v_S\|_2$. The exponential with this correction is still $<1.141\,10^7$ and all three displayed coefficient roundings remain valid. This extension concerns the actual unaugmented scalar variation. [Normalization and whole-annulus directed coefficients](R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md)

## Directed radial proof

The verifier uses fourth-order Q160 models of the actual two-control metric and the two exact turning brackets. On each half it integrates a nonnegative upper bound for the *adverse* part of $\kappa'/\kappa$. Away from the two terminal intervals of length $.0001$ it also integrates bounds for $\sqrt\kappa$ and $\kappa^{-1/2}$. The terminal intervals have a certified fixed sign of $\kappa'$ and true slope magnitude between positive bounds $b_0,b_1$, giving endpoint contributions at most $2\sqrt{l/b_0}$ and $l\sqrt{b_1 l}$. The comparison encloses the entire true root brackets. There are 772 southern and 1210 northern interior leaves in addition to the terminal bounds.

For clarity, a normalized flat-switch Taylor surrogate from the metric oracle carries a small derivative discrepancy even on a cell where it is replaced by a constant. To bound $\kappa'$ from the first normalized Taylor coefficient of the *ranged* $k$ jet, the verifier adds $10^{-7}$ after division by the half-length. The following bounds justify that allowance. Throughout this band each chart uses only ordinary cubic pieces and their blends. In those blends the two participating cubics satisfy $|p|<1, |p'|<8, |p''|<100$; widths exceed $.00085$. The verifier checks these bounds directly on every relevant pair, also verifies the adjustment bump radius $>.12$ and amplitude $<.001$, and excludes the noncubic end-chart blends. Outside a blend the normalized cubic coefficients have magnitudes at most one and its time length exceeds $.016$.

For the step $\sigma(x)=(1+\exp(1/x-1/(1-x)))^{-1}$, the discarded endpoint margins $x\le1/64$ or $1-x\le1/64$ have errors in value, first and second normalized derivatives bounded by $10^{-27},10^{-23},10^{-19}$. For example at $0<x\le1/64$ use $\exp(64/63-1/x)$ times $1$, $x^{-2}+(64/63)^2$, and $(x^{-2}+(64/63)^2)^2+2x^{-3}+2(64/63)^3$, respectively. Every $e^{-1/x}x^{-j}$ here is increasing through $1/64$. In the remaining region $|\sigma'|\le8192$, $|\sigma''|<7\,10^7$ before physical rescaling. The correction bumps have the form $e^{a(1-y)}$, $y=(1-x^2)^{-1}$, $a=1$ or $4$. On the discarded $|x|\ge.995$ one has $y>100$. Differentiating through order three gives errors $<10^{-42},10^{-37},10^{-32},10^{-26}$ before radius rescaling, by bounding $e^{1-y}y^j$ at the lower endpoint for $j\le6$ (using $|x|\le1$). The physical phase bump has radius $>.71$, while the southern repair bump vanishes here. Thus an individual chart's errors through order two are $<3\,10^{-27},3\,10^{-20},4\,10^{-13}$, using the displayed cubic bounds in the formula $p_L+\sigma(p_R-p_L)$. The actual amplitude column multiplies a difference of two charts by $\eta\,16384$ and by a step of width at least $.046875$; the upper gate is identically one here. Its non-flat physical first/second gate derivatives are $<175000$ and $<3.2\,10^{10}$. The charts themselves satisfy $|u|<5$, $|u'|<3\,10^7$, $|u''|<4\,10^{14}$ by the same formulas; this also bounds discarded gate errors times chart derivatives by the product rule. With $|\eta|<.00001$, $|\lambda_m|<.000001$, the combined second-derivative discrepancy is $<10^{-7}$. All bounds apply on both sides of every cutoff threshold. On a cell the Taylor oracle chooses its surrogate from the whole input interval, so its entire range enclosure uses that same smooth local formula. [Metric, radial proof and energy calculator](../notes/2026-12-06-e68bc6c3-R500-whole-negative-cauchy.mjs) · [Outward-integer receipt](../notes/2026-12-06-e68bc6c3-R500-whole-negative-cauchy-receipt.json)

## Direct full-angle energy propagation at the final physical reference

The signed rate at each point can be bounded before taking its angular supremum. Use the kinetic, angular-gradient and mass components of the two squared energies above. For the homogeneous equation define $\delta=-\kappa'/\kappa$ on the southern half and $\delta=\kappa'/\kappa$ on the northern half. On the south the diagonal rate entries are $-g_1-h+\delta,g_1-h,0$. On the north they are $-g_1-h,g_1-h+\delta,\delta$. The two potentially nonzero off-diagonal absolute bounds, coupling the first and second components to the third, are
$$
 a=\sqrt{\kappa}\frac{\sqrt\mu\,W^{3/4}+2/(\sqrt\mu W^{3/4})}{\sqrt b}
       +\frac{3w^2|F|}{W^{7/4}\sqrt{\mu b\kappa}},
 \qquad b_1=\frac{\sqrt\mu\,wW^{1/4}|B_{12}|}{\sqrt b}.
$$
Use $\mu=.65$. These entries are upper bounds on the local energy production from the same differentiation and Cauchy inequality as above. If $l$ exceeds the three diagonal upper bounds $d_i$ and
$$
 (l-d_1)(l-d_2)(l-d_3)\ge a^2(l-d_2)+b_1^2(l-d_1),
$$
the complete real symmetric comparison matrix is at most $lI$. Each step checks this inequality by integer multiplication, regardless of the approximate initial proposal for $l$. The optional R499 first-order term is included in the rates. R501 identifies the normalized base scalar derivative with the self-adjoint operator itself.

On 2950 closed radial cells the verifier uses the complete angular range in 256 half-circle cells and the true metric and residual on the same final scalar. Within $.00010000001$ of either root, a separate signed derivative enclosure covers the whole interval, with $18<|\kappa'|<23$ at the south and $1.8<|\kappa'|<2.7$ at the north in their respective slivers. The adverse logarithmic variation is zero there and the source integral uses $\int_0^h\kappa^{-1/2}\le2\sqrt{h/b_0}$ for the corresponding slope lower bound $b_0$. The resulting logarithmic squared-energy gains are $<8.12878843$ and $<9.86443962$. The product of both homogeneous norm gains is $<8075.694$. With zero data at the south, the energy changes at the middle by $\sqrt{\kappa_*}<.4$ at norm level. Applying the source Duhamel inequality cell by cell to the physical Gauss error bounded by $1.885\,10^{-9}$ gives the true north-turn estimate
$$
 \|\sqrt A\,D_c y\|_{L^2(d\theta/(2\pi))}<4.606691\,10^{-6}.
$$
Indeed the conformal source $w^2F/W^{3/2}$ has dual kinetic cost $|F|w^2/(\sqrt b\,W^{3/4})$. In the southern energy the source also carries $\kappa^{-1/2}$. This number is a forward, zero-initial-data bound for the true material momentum after multiplication by $A^{-1/2}$. The joint incoming and outgoing critical trace norms of R508 use different weights. [Full angular comparison and endpoint checks](../notes/2026-12-06-e68bc6c3-R500-negative-arrow-prices.mjs) · [Directed receipt](../notes/2026-12-06-e68bc6c3-R500-negative-arrow-receipt.json)
