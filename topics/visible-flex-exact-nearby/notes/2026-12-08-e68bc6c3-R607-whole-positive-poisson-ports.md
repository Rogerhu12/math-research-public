# The whole positive Poisson map at the explicit rotation lock

Use the actual field, metric, compact corrected derivative, and two complete Cauchy caps of [R607](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md). Use the two actual R609 labels. On one positive annular wing let \(P\) keep material orders \(0,\ldots,354\), including the constant, with both Fourier signs upon complexification. In optical label \(Z\), let \(Q_J\) keep \(|j|\ge J\). All circle measures are normalized. The three inputs are a unit physical \(L^2\) height \(Ph\) at the turn, an arbitrary unit physical \(P(H^1)^*\) body load on the wing, and an independent unit \(H^{-1/2}\) load at the original polar cut including its mean. The output is the half-weighted exterior matching row of R530, including its actual root multiplier inside the projection. The last two columns also price testing the full high Poisson extension against the respective inputs.

| \(J\) | Height S | Height N | Body S | Body N | Cut S | Cut N |
|---:|---:|---:|---:|---:|---:|---:|
|65536|.000352277|.000102320|.014058|.081198|1.246e-6|5.552e-6|
|81920|1.428e-7|4.173e-8|5.698e-6|.000033114|5.046e-10|2.265e-9|
|98304|5.685e-11|1.669e-11|2.269e-9|1.325e-8|2.009e-13|9.054e-13|
|114688|2.235e-14|6.583e-15|8.918e-13|5.224e-12|7.898e-17|3.572e-16|
|131072|8.705e-18|2.571e-18|3.474e-16|2.041e-15|3.077e-20|1.395e-19|
|163840|1.295e-24|3.839e-25|5.167e-23|3.047e-22|4.576e-27|2.083e-26|
|196608|1.890e-31|5.620e-32|7.541e-30|4.460e-29|6.679e-34|3.050e-33|

Every entry includes all intermediate angular and radial components. The same bounds hold for the adjoint far graph. They allow either the regular graph or a perturbation of its complete cut map of norm at most \(10^{-8}\), with the annulus fixed. For a homogeneous material variational test in the full annulus, cancel its positive bulk and polar form against the Poisson equation. Both turns are then bounded by the Euclidean sum of the two height entries times \(1.041\), using the disjoint unit-interval material midpoint trace bound. The independent cut and body entries allow inhomogeneous tests. This result supplies the positive pieces of the matching equation. Negative propagation and the remaining finite Schur problem retain their own operators.

## Complex change of variables on the current field

Put \(x=Z/3,\ l=.005999,\ s=.000161\). Use the real physical drift \(\Theta(t,x)\) of \(c=-M/C\) into the positive wing and its complexification only where \(0\le t\le l\). With \(q=\langle Q_e\rangle,\ Q=-wC/\sqrt W,\ E=\int H,\ H=uS/C+pF/(WC)\), the density identity gives \(J=\Theta_x=q\psi'(3x)e^E/Q,\ A=q\psi'e^E/(wW),\ D=(q\psi'e^EwW)^{-1}\). The positive principal form is \(A|\partial_t h|^2+kD|\partial_x h|^2\) there. The cutoff \(\chi\) equals one on these two collars. Translate \(x\) by \(\lambda\sigma(t)\), with \(\sigma=s(1-(t/l)^{3/2})\) on this collar and zero beyond it. At every real \(\lambda\) this is a change of variables, equal to identity at the polar cut. Continue along the imaginary segment \(-i\le\lambda\le i\) by local inversion of bounded forms. This construction requires holomorphy only in angle and leaves a nonsymmetric far graph unchanged. For the analytic family each radial factor carries the same complex \(\lambda\), before taking its real part.

The [R608 whole-cylinder comparison](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) on physical \(|\Im\theta|\le R=.005\) gives \(\Re W>.612,\ |W|<7.278,\ |S|<8.218,\ |M|<1.477,\ |C|<12.252,\ |p|/w<1.531\), and \(-\Re C>.242\) on these collars. Indeed the changes from R497 in \(S,M,C,W\) are below \(.0103,.000018,.000010,.000002\), the compact positive-wing control vanishes, and the listed scalar first slope follows from the same finite quintic/three narrow responses and two end lifts. The determinant expansion about \(F_b\), with \(|F_b|<8\,10^{-8},\ |\delta K|<10^{-7}\), gives \(|F|<.14\). On the real sides use the [full R607 weights and cut traces](2026-12-08-e68bc6c3-R607-positive-form-weights.md), in particular \(W<4.427,\ W>.6443/1.1245,\ -C>.5506/.4723\). The fifth stored prefix in artifact 16176081441 gives \(k<.125856/.03163\) and \(k/t>19.17/2.167\). The root slopes and the corresponding derivative-of-\(k/t\) bounds \(694.040/9347.281\) give \(k/t<25/60\). On these collars \(.995<w<1.010,\ 1.58<w<1.61,\ |u|<.086/.391\) from the scalar clock. R612 supplies \(q\) and \(|k'_e|>2.19\). The [physical root comparison](2026-12-08-e68bc6c3-R607-wide-joint-feet.md) on \(|\Im\theta|\le.0024\) gives \(|W_e|<2.2,\ |C_e|<4/1.3,\ -\Re C_e>.454/.404\), hence \(q/|Q_e|<3.75\).

Use the [actual real jets and their two analytic factors](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md). Write \(\psi'=(\psi_A'\circ z)e^g\), with \(|\Re g|<d=.006027,\ |z'|<1.006\) on \(|\Im Z|\le r=.0004869\). The hyperbolic density of a horizontal strip is \(\pi\sec(\pi v/(2r))/(2r)\). Its target vertical strip has density at least \(\pi/(2d)\). Schwarz–Pick and concavity of cosine give
\[
 |g'(Z)|\le d/(r-|v|),\qquad |g(x+iv)-g(x)|\le d\log[r/(r-|v|)] .
\]
For \(Z\)-height \(a=3s\), set \(b=1.006 a,\ r_b=.0032\). Cauchy at width \(.00384893\) for \(\psi_A'\), then three lines on \(\psi_A''\), gives \(B(b)=B_0[1.671/(B_0(.00384893-r_b))]^{b/r_b}\), \(B_0=8.248127/1.057009\). Thus the displaced \(\psi'\) differs from its value at the same real center by at most
\[
 d_\psi=e^d b B(b)+M_\psi\{\exp(d\log(r/(r-a)))-1\}<.054788/.035325 .
\]

To continue the drift without a uniform radial derivative of the narrow Hessian, let \(h(y)=(R+y)/(R-y)\). The Cayley disk estimate on \(W,-C\) and the density identity give, at physical displacement at most \(y\),
\[
 |J|\le J_+(y)=q(M_\psi+d_\psi)e^{lH_b}
 \sqrt{\min(7.278,4.427h(y))}
 \min(h(y)/b_0,1/.242)/w_{\min},
 \quad H_b=(|u|\,8.218+w_{\max}1.531(.14)/.612)/.242.
\]
Here \(b_0\) is the corresponding real lower bound for \(-C\). At a first exit the total complex displacement from the real angle is at most the scalar solution of \(dy/dv=J_+(y)\) with \(y(0)=0\), uniformly in all earlier radial times. The outward right Riemann sum of \(1/J_+\) with step .000005 proves \(\int_0^{d_\theta}dy/J_+(y)>s\) for \(d_\theta=.001565/.000655\). This also bounds the displacement for finite-Fourier Taylor composition. The input height at the turn alone has physical analytic displacement at most \(s\,3.75(M_\psi+d_\psi)<.000957/.000710\).

## Complete zero-trace inverse and forced tests

Apply the [whole coercive contour calculation](2026-12-08-e68bc6c3-R596-positive-cap-analytic-ports.md) with the foregoing actual inputs. In its real ground estimate a rate-free bound for the extra derivative of \(f\) is \(b_f=l g_f e^{lg_f+lH_b}\sqrt{w_{\max}4.427/(w_{\min}W_{\min})}\), since at fixed real \(x\) the factor \(\psi'(3x)\) cancels in \(A(t)/A(t')\). Use the actual whole grounds \(f>.402/.232,\ |\partial_t\log f|<g_f=1.276/3.043\). The arguments of \(A,D\) are bounded by \(d_\psi/(m_\psi-d_\psi)+2d_\theta/R+lH_b\). The normalized imaginary shear is at most \(3s q(M_\psi+d_\psi)e^{lH_b}/(2 l^{3/2}\sqrt{\inf k/t})\). The exact real two-gradient eigenvalue bound, both potential terms and the far cut losses \(.000123029/.004863755\) give coercivity \(>.22269789/.32604093\) relative to the R614 real natural energy. The collar energy embedding has \(K_0<7.069/10.230\), collar form norm \(<30.639/19.108\).

For the multiplier \(m_e=(\psi')^{-1/6}(\beta a_0\circ\psi)^{-1/2}\), \(a_0=q/(wW_e),\ \beta=(|k'_e|/q^2)^{1/3}\), use \(m_A-b B(b)>0\) and
\[
 |\partial_x\log\psi'(3x)|\le3[1.006 B(b)/(m_A-b B(b))+d/(r-3s)] .
\]
The right-half-plane disk estimate for \(W\) gives
\(|\partial_\theta\log W|\le2/(R-d_{\rm root})\).
Consequently \(|m_e|<1.370/1.716,\ |\partial_xm_e|<3086/3090\). The high tent lift with \(n=3|j|\) and length \((6/((\sup k/t)n^2))^{1/3}\) pays both terms of the derivative of \(m_e h\). The signed contour pair gives \(\sqrt2 e^{-3Js}\); together with the actual Airy multiplier the exterior price carries at most \((3/2)^{1/3}1.05\sqrt{6J}\) before this exponential. The bound applies to the product followed by the high projection.

For the whole annular body use all three physical Riesz slots against the solution, its time derivative and its angular derivative. In the real far portion, \(|\partial_\theta c|\le (1.477+(1.142/b_0)12.252)/(R b_0)\) by Cauchy on the two numerator functions at real centers. In the translated collar its bound is \((1.477/.242)/(R-d_\theta)\). Integration by parts only in angle retains both physical derivatives and the translated \(\sigma'\) term. For the full drift value estimate take \(L=4.672/5.75,\ |u|<1.002\), adverse log actions .017084/1.303431, giving \(C_y<104.131/646.515\). The independent original cut costs \(\sqrt{U_e+8.108405}\), using \(U_e<12294.741/486367.293\). With these inputs the [three-slot polar/volume test identity](2026-12-08-e68bc6c3-R596-positive-material-weak-crossing.md) gives the table. The [directed Q160 reduction](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.mjs) includes the low-height density Jacobian, the physical-to-optical derivative in its lift, and the complete high multiplier in every column. All entries decrease above their listed threshold.

## Unprojected parameter columns

For the unit coordinate \(16\dot\eta\), take the actual strip bounds \((G_t,G_\theta,G_v)=(1.934144,0,188.511489)\) from R608, and the full northern cut bound \(G_c=.000034432437\) including the mean. For the frozen \(\dot\kappa\) take \((0,0,66)\) and \(G_c=0\). The \(\xi\) support is strictly inside the negative band. No angular projection is applied to these physical columns.

In the real far region, with \(c_0=1.142/b_0,\ c_1=(1.477+c_0\,12.252)/(Rb_0)\), replace the three finite-band norms by their strip suprema. The bound on a zero-turn test of unit energy becomes
\[
 B_G=\sqrt L\{C_y[G_v+G_\theta/R+G_t(g_f+c_1+c_0/R)]
              +G_tW_{\max}^{3/4}/\sqrt{b_0}\}.
\]
In the translated collar put \(c_c=1.477/.242,\ d_c=c_c/(R-d_\theta)\) and \(v_0=\sup|\sigma'|/\sqrt k\). Angular integration by parts on the complete physical densities gives
\[
 D_G(a)=\sqrt a\,J_b
 \sqrt{\{G_t+a[G_v+(G_\theta+c_cG_t)/(R-d_\theta)+d_cG_t]\}^2+(v_0G_t)^2}.
\]
The known densities on the two disjoint intervals cost \(B_G+\sqrt{K_0}D_G(l)\); add \(G_c\sqrt{U_e+8.108405}\) for the actual cut. In the direct lift use \(D_G(l_{3J})\). All other factors are precisely those of the volume row.

| \(J\) | \(16\dot\eta\), S | \(16\dot\eta\), N | \(\dot\kappa\), S | \(\dot\kappa\), N |
|---:|---:|---:|---:|---:|
|65536|.050238|.328312|.000166756|.000814516|
|81920|.000020361|.000133889|6.759e-8|3.322e-7|
|98304|8.106e-9|5.355e-8|2.691e-11|1.329e-10|
|114688|3.187e-12|2.113e-11|1.058e-14|5.240e-14|
|131072|1.242e-15|8.250e-15|4.121e-18|2.047e-17|

The material part of the source also accepts any \(0\le N\le4096\); replace 1062 throughout those Riesz and height estimates by \(3N\). At \(N=4096,J=131072\) the height entries are below \(4.508\,10^{-12}/8.364\,10^{-14}\), and the body entries below \(5.260\,10^{-9}/2.368\,10^{-14}\).