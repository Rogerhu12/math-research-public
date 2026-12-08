# The finite-quintic radial correction and the physical control tangent

In the explicit R607 family let \(c_B=t-h_0-\xi h_1\). Each actual Bernstein correction is a piecewise quintic on the 19,601 original cells, with \(\|c_B\|_{H^1}<7.704\,10^{-16}\) and \(h_{\min}>.000384395\). These bounds hold on the whole parameter interval by convexity. On a cell write \(p=\partial_\tau c_B\) in shifted Legendre orders zero through four. For each angular mode the derivative-evaluation norm on this degree-four space is at most
\[
 h^{-3/2}\Big[\sum_{k=1}^4(2k+1)k^2(k+1)^2\Big]^{1/2}=\sqrt{4800}\,h^{-3/2}.
\]
The undifferentiated evaluation norm is \(5h^{-1/2}\). The material angular masses are \(1,\frac12,\ldots,\frac12\). Real angular point-evaluation has norm \(\sqrt{93}\), giving \(|c_{B,\tau\tau}|<6.829860\,10^{-8}\) and \(|c_{B,\tau}|<1.894694\,10^{-12}\) on both closed sides of every node. With \(1/w_b<1.112,\ |u_b|<1.003\) on the negative band, \(|H_{ss,b}c_B|<8.445657\,10^{-8}\). At physical angular width .002352 multiply by \(\sqrt{(1+2\sum_{j=1}^{46}\cosh^2(3j\cdot .002352))/93}<1.018166\), yielding \(8.599074\,10^{-8}\) using the unrounded expression. [Five actual meridians](2026-12-08-e68bc6c3-R596-centered-meridian-rotation.mjs) · [Mesh and field](r508_physical_material_integral/material_terminal_explicit_trial.py)

For the physical \(\xi\) derivative of \(t\), on \([4.29,7.11]\) and across both moving turning times, the absolute upper bounds at \(|\Im\theta|\le .002352\) are as follows. Derivatives here use the material scalar before conformal rescaling.

| Derivative | \(t_\xi\) | \(t\) |
|---|---:|---:|
| value | \(1.791115\,10^{-6}\) | \(2.866985\,10^{-12}\) |
| \(\tau\) | \(9.334734\,10^{-5}\) | \(3.529709\,10^{-11}\) |
| \(\theta\) | \(1.011885\,10^{-6}\) | \(1.306349\,10^{-12}\) |
| \(\theta^2\) | \(1.851463\,10^{-5}\) | \(4.448937\,10^{-11}\) |
| \(\tau\theta\) | \(3.317612\,10^{-4}\) | \(8.014090\,10^{-11}\) |
| \(\theta^3\) | \(1.337195\,10^{-3}\) | \(4.012507\,10^{-9}\) |
| \(\tau\theta^2\) | \(2.469542\,10^{-3}\) | \(1.257084\,10^{-9}\) |
| \(\tau^2\) | \(.05524724\) | \(1.200056\,10^{-8}\) |

Each reported width bound is a sum of positive coefficient bounds times \(\cosh(3j\sigma)\). Hölder interpolation between \(\sigma=.00225,.005\), with exponent \((.002352-.00225)/(.005-.00225)\), yields the displayed bounds. The original source files include every endpoint and the Bernstein derivative controls. The full time table has SHA256 `a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd`. [Directed input](r508_physical_material_integral/r596_explicit_family_tangent.py) · [Run 48057339051](https://github.com/Rogerhu12/math-research-public/actions/runs/48057339051)

## Complex transport at the two turns

For \(|\delta\xi|\le3.104\,10^{-8}\), transport the physical angle by \(V_e=-h_\theta/(w^2 C)-(M/C)R'_e\). At \(|\Im\theta|\le.00236\) each of the seven endpoint slots of \(s_\xi\) is below .179274 by interpolation of the three Bernstein states at real angle and width .005, followed by their derivative factor \(2/S\). Use the root boxes in southern/northern order \(W_{\rm low}=.52/.93,\ |C|_{\rm low}=.449/.400,\ |C|_{\rm up}=4/1.32,\ |M|\le6.1/1.52,\ |X|\le11.2/16.2,\ |p|/w<11/12,\ |a|/w<2.3/1\). Here \(X=H_{ss}-1\). Differentiating \(\log(Q\circ T\,T_\theta)\) cancels \(h_{\theta\theta}\). Its remaining terms are
\[
 \gamma+(u h_\tau+\gamma_\tau p)/(w^2 C)-2\gamma(C+1)/C-\dot W/(2W)
 +h_\theta W_\theta/(2w^2CW)+(uX/C+Fp/(CW))R'_e .
\]
Use \(|W_\theta|\le2(|pM|+|a|(|C|+2))\), \(w\le1.726\), \(|\eta'|<5.544\,10^{-7}\). The three absolute costs per unit parameter are less than \(4.951,107.216,.007766\) south and \(2.877,17.934,.001555\) north. Starting on .002352, the two physical angular displacements are below \(1.240\,10^{-8},1.392\,10^{-8}\), remaining inside .00236. The log-density changes are below \(3.4820\,10^{-6},6.461\,10^{-7}\).

The [R549 clock enclosure](2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) covers \(|\xi|\le6\,10^{-6}\). Its interval transport factor contains 1 and its symmetric regular term contains 0, so its signed averaged interval also contains \(I(\xi,0)=\int d''/(2n)\). For \(|\eta|<10^{-11}\), the [support bounds](2026-12-08-e68bc6c3-R596-uniform-direct-phase-retraction.md) give \(|g''|<5.484,\ J_2<6.872682,\ J_0<.076398\). Thus \(|I(\xi,\eta)|<.006783502108+5.484\,10^{-11}J_2<.006783503\), and the integral with \(|d''|\) is below .076398.

For the tentative label \(Z+k(Z)\) with \(|k_Z|\le2.02\,10^{-5}\), the [R605 real north comparison](2026-12-08-e68bc6c3-R605-explicit-phase-reset-budget.md) gives \((Z+k)_\theta/Q_p\ge(1-2.02\,10^{-5})[3(.87443078)/.919527625130]e^{-.00003}>2.85272631\). The tentative root seven-jet change is within \(2\,10^{-6}\), with \(|\delta\eta|<7.922\,10^{-14}\).
