# The full physical parameter column at the locked annular field

This uses only the completed 7185-cell comparison of [R513](../results/R513-the-physical-irrational-rotation-and-two-complete-weak-projections-at-one-parameter.md). The scalar, original material clock, physical metric and source identities are unchanged. All output angles in this note are normalized by $3$; to convert a derivative in the scalar constant of the one-foot angle to physical radians, divide by $3$. The incoming Möbius change depends only on the material angle. It has no scalar-parameter derivative.

## A signed tangent on every real material angle

Write $Y,Z$ for the finite base and parameter trial lifts at the southern turn, with $Z=\bar Z+Z^\circ$. The original final positive-frequency coefficients are enclosed by independent Q128 boxes. The printed midpoint of the real mean coefficient of $Z$ is $-1.4974017047780317$. Its interval width was not printed. It is nevertheless bounded from that same observer: the complete finite real even-defect bound $e_0$ at the fitted nonzero constant $a$ holds for **every selection** from the coefficient boxes of $Y+aZ$. At the reflection axis $y=0$ the even lift reduces to $H(Y(0)+aZ(0))$ minus the target. Hold all coefficients but the chosen real mean of $Z$ fixed and select the two endpoints of its original box. Both function values lie within $e_0$ of the same target. Since $H'\ge h_->0$, the mean-value theorem bounds the half-width by $e_0/(|a|h_-)$. An additional $10^{-14}$ covers the conversion of the printed midpoint: it was computed as a single nearest binary64 conversion of the sum of two integers, followed by exact binary exponent shifts, with reported magnitude below $1.5$. Thus $-\bar Z>1.4845903922$ on the entire rectangle of finite coefficient choices.

Let $d=3\sum j|h_j|$ so $h_\pm=1\pm d$. The reported real nonconstant first-column cost is an upper bound for $S+d(|\bar Z|+S)$, where $S$ is the sum of the absolute nonconstant Fourier amplitudes of $Z$. This follows directly from the two calls to `size` with zero strip, with and without the constant coefficient, in the whole-clock source. Hence $S<.531476573$ and $Z(y)<-.9531138199$ on every real angle. Along the finite affine family $Y+cZ$, the label $H$ decreases in $c$ with derivative magnitude $>.8224461715$ at each point; the same holds for the average at the two reflected inputs.

Let $B_i$ be the three integrated material coefficients of R513. For a uniform parameter extent $R\ge10^{-8}$ use
$$
 B(R)=B_0+R B_1+R^2[1+(R-10^{-8})]B_2.
$$
The last factor follows from the original square-root Taylor and uncovered cut-gap estimates, as proved for the smaller window in the [physical-clock extension](2026-12-06-e68bc6c3-amplitude-extended-physical-clock.md). Here the same formula applies also for complex $c$ with $R\le.0000331$, since $\Re W>.5689$ there before adding $2c$, and the bounds $1.34$ for $|(W+2c)^{-1/2}|$ and $1.18|c|^2$ for the Taylor remainder of the square root still hold on the entire disk. Subdivision and residual arithmetic for $B_0,B_1,B_2$ are unchanged.

Set $D=3.9119440\cdot10^{-8}$ and $R=|a|+D$. At $c=a\pm D$ the finite signed change dominates $e_0+h_+B(R)$ on the entire real circle, by more than $2.85\cdot10^{-16}$. Each exact physical endpoint map therefore has the required strict side of the target. Inside this verified bracket one can use the same uniform true error and the signed finite slope on a slightly shorter interval: a larger distance than $[e_0+h_+B(R)]/.8224461715$ already forces one strict sign over the real circle, contradicting the exact irrational rotation. Using the actual constants yields $|c_*|<3.912942417\cdot10^{-8}$.

## Actual derivatives of the physical foot

Fix any real $|c_0|\le10^{-7}$. Take the complex parameter disk $|c-c_0|\le r=.000033$ and $R=.0000331$. This complexification concerns only the characteristic field on the negative band. No polar extension to such a complex Dirichlet mean is needed. The original complete strip has width $b=.004$; write $m=.39652928\ldots$ and $M=2.51971188\ldots$ for the certified lower bound on $\Re Y_y$ and the upper bound on $|Y_y|$, and let $Z_{\max}<2.030407$ be the complete strip norm of the tangent trial. For the full disk $B(R)<6.496011\cdot10^{-8}$. The quantity
$$
 \Delta_b=mb-2RZ_{\max}-B(R)
$$
is greater than $.0014516392665$. Put $b_{\rm in}=.999\Delta_b/M>.0005755370816$.

An exact characteristic starting on $|\Im y|\le b_{\rm in}$ remains in the original strip for all times: the initial imaginary magnitude of $Y+cZ$ is at most $M b_{\rm in}+RZ_{\max}$. Before a first exit its variation is bounded by the integrated parameter residual. On either boundary of the material strip the real-part derivative bound on $Y$ implies $|\Im(Y+cZ)|\ge mb-RZ_{\max}$. These inequalities rule out a first exit. The same comparison works on the residual clock gaps, which are part of $B(R)$. The true characteristic depends holomorphically on $c$ and the interior initial angle by analytic dependence for the ordinary differential equation with its bounded continuous time coefficients and analytic angular coefficients; equivalently use Picard iteration on a finite partition inside the above open corridor. The regularized time and the principal square root supply the same determinations on all the pieces.

The true output lift $f_c(y)$ differs from $Y(y)+cZ(y)$ by at most $B(R)$ throughout this product domain. Cauchy's formula in $c$ bounds the first, second and third derivatives of this difference at $c_0$ by $B(R)/r$, $2B(R)/r^2$, and $6B(R)/r^3$. For real initial angles, combining the first bound with the signed finite tangent gives on the whole real interval
$$
 .9511453318<|\partial_c f_c|<2.032374828,\qquad
 |\partial_c^2 f_c|<119.303,\qquad |\partial_c^3 f_c|<10845665 .
$$
The estimate for the difference of the first derivatives, $<.001968489$, applies also on the stated complex incoming strip. The first derivative has the original negative-foot sign.

The [Q160 postprocessor](2026-12-06-e68bc6c3-amplitude-verified-physical-constant-derivatives.mjs) consumes the completed weighted receipt directly. The [short prices](2026-12-06-e68bc6c3-amplitude-verified-physical-constant-derivatives-receipt.json) include the directed face margin, the compensated whole-circle interval and the complex-parameter starting strip.


## Independent complete real comparison

The separate whole real comparison in run 47688920586 covered 14359 closed cells in the same 3673 original parents, for the same state, clock and physical metric. At $c=0$ its own finite odd output label has real derivative $>.86290446568$, and its complete true even defect on the whole circle is $<1.965607229\cdot10^{-8}$. It has no angular translation in the evaluated lift. The preceding derivative bound applies to the *physical map itself*, so it also applies after composition with this independently fitted odd label, at every material angle and every real $|c|\le10^{-7}$. The clock defect therefore has pointwise derivative of one sign and magnitude $>.82074755435$. Opposite strict signs at $c=\pm2.394898673\cdot10^{-8}$ prove
$$
 |c_*|<2.394898673\cdot10^{-8}.
$$
The two finite labels need not coincide: they are monotone coordinate changes of the same physical return on the same material region. The complete rotation is physical and its irrational root is unique. The real-only run's old gate used $10^{-8}$ as its entire admissible parameter interval; the present calculation uses the already proved larger interval. [Independent 14359-cell receipt](2026-12-06-e68bc6c3-amplitude-real-one-foot-receipt.json).
