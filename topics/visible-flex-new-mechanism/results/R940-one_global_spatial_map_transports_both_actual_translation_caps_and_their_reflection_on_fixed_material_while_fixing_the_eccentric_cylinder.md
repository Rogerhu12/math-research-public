# One ambient map for the entire moving upper disk, its reflected lower partner and a stationary round port

Take the genuine translation disk with \(X=3.30,\ Y=1,\ m=128,\ \lambda\in[.02,1]\) and reflection plane height \(h=-1.015\), from the [common-metric disk construction](R940-one-complete-positive-curvature-metric-disk-unfolds-by-a-large-finite-amount-without-material-relabeling-and-fits-a-true-reflected-hard-window.md) and its clipped two-generator source `scripts/r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk.py`. This result provides a single material map on three-space. The free surface and its induced metric still depend on the initial shape and on the extension.

Write \(A_\lambda(\xi),B_\lambda(\eta)\) for the strictly increasing horizontal primitives, and \(U_\lambda(\xi),V_\lambda(\eta)\) for the corresponding vertical primitives. The initial upper surface is \((A_1,B_1,U_1+V_1)\). Its outward normal is opposite the upward cross product. The lower surface is its true reflection. On the upper patch's horizontal range let \(\xi=A_1^{-1}(x)\), \(\eta=B_1^{-1}(y)\). For the ambient extension cap the input coordinates beyond \(\pm A_1(3.30),\pm B_1(1)\) before taking the inverse. The two odd caps \(\bar x,\bar y\) equal the original coordinate on its hard interval. At distance \(s\) beyond the endpoint their derivative is \(1-S_5(\min(s/\delta,1))\), with \(S_5=10t^3-15t^4+6t^5\), and \(0<\delta\le.09\). In particular their values saturate just \(\delta/2\) beyond that endpoint. Take the inverse at these capped coordinates and write \(D=U_1(\xi)+V_1(\eta)-h\), \(\Delta=U_\lambda(\xi)+V_\lambda(\eta)-h-D\). Let \(w(y)=1-S_5(\operatorname{clip}((y-y_0)/(3.20-y_0),0,1))\), \(1.03\le y_0\le1.10\). Define the first two coordinates by
\[
 x'=x+w(y)[A_\lambda(\xi)-\bar x],\qquad y'=y+w(y)[B_\lambda(\eta)-\bar y].
\]

For \(s=|z-h|/D\), one vertical map is \(z'=h+(z-h)(1+w\Delta/D)\). Another gives unit vertical speed on the outside of each graph:
\[
 z'=z+\operatorname{sgn}(z-h)\,w\Delta\,U(s).
\]
Here \(U(0)=0\). Its derivative is \(c=1/(1-d/2)\) up to \(s=1-d\), then \(c[1-S_5((s-1+d)/d)]\) to \(s=1\), then zero, for \(0<d\le.30\). This gives \(U(1)=1\); the odd extension across \(z=h\) is linear in a neighborhood of that plane. All maps are \(C^2\) in space and depend continuously on \(\lambda\), including at the cap boundaries.

The Jacobian factors into three positive diagonal entries. First \(A_\lambda'\ge A_1'>0\) and \(0\le\bar x'\le1\). For the second entry, \(B_\lambda'>0\), and the additional \(w'(B_\lambda-\bar y)\) is nonnegative, since \(w'\le0\) only on \(y>0\) and \(B_\lambda'\le B_1'\). In the vertical entry the ratio \(1+w\Delta/D\) lies between one and \((U_\lambda+V_\lambda-h)/D\). Both vertical primitives are nonnegative. In the clipped generator \(A_1'>1/13\) on the needed window, as its hyperbolic argument has magnitude below \(3.19\). Hence \(|\xi|<3.30+.045\cdot13\). Similarly \(B_1'>.99\), \(|\eta|<1+.045/.99\). The vertical speed of the initial \(A\)-generator is at most one, and that of \(B\) at most \(1/75\). Together these bounds give \(D<4.92\) and \(1+w\Delta/D>.206\). For the second choice of vertical map the derivative is \(1+(w\Delta/D)U'\), bounded below by \(\min(1,(.206-d/2)/(1-d/2))>0\). The horizontal displacements are bounded and the vertical slope has a positive uniform lower bound. Solving successively for \(y,x,z\) proves that this is a global diffeomorphism.

Both actual hard disks have \(s=1\), \(w=1\). The image of either disk is its prescribed true motion with its original material parameters. The entire fixed cylinder has \(y\ge4.4-1.15=3.25\), so all its positions and derivatives are fixed. For the unit-speed extension, a vertical translate on the outer side of either disk follows the same vertical translate of that disk. If a material upper-side surface is written with excess height \(v=z-U_1-V_1\ge0\) in the region \(w=1\) with both input coordinates inside their hard ranges, its full metric difference is exactly
\[
 dv\otimes d(U_\lambda+V_\lambda-U_1-V_1)
 +d(U_\lambda+V_\lambda-U_1-V_1)\otimes dv .
\]
This identifies the actual free gradient that couples to the moving height. On an arbitrary initial embedded surface the transported tangent metric must instead be read from \((D\Phi_\lambda T)^\top (D\Phi_\lambda T)\) in its actual material tangent frame. The ambient diffeomorphism gives embeddedness and a fixed material movie. Quantitative reach, marked and unmarked budgets, the common metric away from the hard pieces and resolution convergence remain separate tests.

## A whole connected initial body at thirteen material times

Run 47674192259 used the \(A=2.16\) true U-shaped initial body from run 47673095463. It froze the original coordinates, connectivity and spatial tangent planes before moving any point. Three choices of extension were evaluated at thirteen material times each. The independently evaluated donor points and their two true material derivatives reproduced both analytical moving hard disks to \(2.85\,10^{-15}\) in position and \(1.17\,10^{-14}\) in metric. Across the entire sampled cylinder all three extensions gave zero position and derivative change. The following entries are finite complete-surface observations.

| Extension | Terminal generalized Gram spectrum range | Terminal area / initial area | Largest material displacement under identity alignment |
|---|---:|---:|---:|
| Unit exterior speed, height ramp .20 | [.47127, 18.70650] | 1.317294 | 3.17008 |
| Unit exterior speed, height ramp .30 | [.47177, 18.70650] | 1.317095 | 3.17020 |
| Linear signed height | [.10852, 11.56910] | 1.281418 | 3.21264 |

The first two worst points start near \((-1.44754,-.84001,3.04534)\). The third starts near \((1.37655,1.47025,2.83509)\). The minimum sampled three-space Jacobians were .98606, .98606 and 1.00000 respectively. The global orientation assertion follows from the triangular proof above. The free surface area changed by at least 28 percent on these layouts, so changing material labels alone cannot repair the observed metric error.

The original closed mesh and each set of thirteen registered positions, unit normals, ambient determinants and both generalized Gram eigenvalues are retained. The latest numerical source is commit 0089dade05675e03829894e911a1d78f074884e8, blob 363aa0ff494ab1bba813443f47af3cb0ecc91cd8. Its single trigger a6d18b957dfe500f1982d01d20f34d3954733f76 yielded artifacts 15998466142 (19,422,132 bytes, SHA256 756a5b4819e6a86a4d796036866c82689b9ab41d678f9a7b0f816bb088c6a2ea), 15997972283 (19,572,225 bytes, SHA256 aad745a540b3148280f79b83f167d5b2704eaeda3002d058ad790d4a24730456) and 15998525072 (19,605,043 bytes, SHA256 6245beb72e0b737576ead9e7c434a4a31e579f8587d2e11021723327fc1efa15). These provide fixed-material inputs for simultaneous physical shape correction.
