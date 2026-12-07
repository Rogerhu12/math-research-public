# Four complete radial response certificates at the two physical phase locks

At each smooth R540 point write $\Gamma=x d_1+y d_2$ and let $r_{\rm shell}$ be its finite projected physical Gauss weak load minus that at $v_b+q_m,w_b$. The poles and gauges are identical along this compact deformation. The normalized row here is $w^2F/W^{3/2}$ and $L$ denotes the complete radial derivative including the two true cap rows, both scalar rows and the original two parameter columns. The two moderate-shell controls are frozen in $L$. Use the complete material $H^1$ product with coordinates $(16\,\delta\eta,\delta\kappa)$. Then
$$
 \|L^{-1}r_{\rm shell}\|<5.628\,10^{-10}\quad(m=3),
 \qquad \|L^{-1}r_{\rm shell}\|<4.644\,10^{-10}\quad(m=7).
$$
For the entire remaining signed physical load, including the shell-free Gauss load and both genuine polar discrepancies and gauges, the linear Newton correction at these smooth states has norm below $2.976\,10^{-8}$ and $2.352\,10^{-8}$. A smooth state is used before making any piecewise Dirichlet replacement. These are two finite angular projections with every radial frequency included.

## Full signed residual of each selected column

For each control and cutoff, reconstitute an actual dyadic nodal vector and the corresponding globally $C^2$ piecewise quintic trial, with common two-sided slopes and accelerations even at the scalar gauge anchor. The two additional coordinates are included without an angular restriction on the exterior cap graphs. The norms below are directed upper bounds for these specific trials $h_i$ and their weak residuals. The samples in the earlier [selection receipt](2026-12-07-e68bc6c3-R540-selected-radial-response-receipt.json) are superseded for this comparison.

Write $B$ for the R512 continuous normalized, bordered operator. Let $b_i$ be the $i$-th compact load obtained by averaging the exact physical derivative along the full straight control homotopy. This gives $r_{\rm shell}=xb_1+yb_2$. The interval widths include every homotopy level and the whole wider R540 rectangle. The four individual errors bound $B h_i+b_i$. The coefficient stream stores $CJ$ as its zeroth channel, with $J=W^{-3/2}$. The field radial weak term is $-\int CJ z_\tau\phi_\tau$, positive when the two arguments agree. This fixes the relative sign between the trial and the physical compact load.

| $m$ | Control | $\|h_i\|$ | $\|Bh_i+b_i\|$ |
|---:|---:|---:|---:|
| 3 | 1 | $.000013634$ | $1.138971\,10^{-7}$ |
| 3 | 2 | $.000013732$ | $1.202798\,10^{-7}$ |
| 7 | 1 | $.000012435$ | $1.157712\,10^{-7}$ |
| 7 | 2 | $.000012540$ | $1.221120\,10^{-7}$ |

The [physical compact-load models](r508_physical_material_integral/moderate_response_weak_models.py) use the [two exact integrations by parts](2026-12-07-e68bc6c3-R540-signed-primitive.md). With a constant material moment vector $Q$ they enclose $-A d_i'-Qd_i$ multiplying the radial derivative of the test, and $(B_1-Q)d_i'+Gd_i$ multiplying the test, where $B_1=\beta-A_\tau$. The models retain their signed time-linear parts and a uniform remainder on 1613 closed pieces. Their physical angular moments include both signs of the complete quadrature alias on the $.045$ Möbius strip.

For the normalized bump density put $y=1/[s(1-s)]\ge4$ and $\rho=\exp(4-y)$. For $k=0,1,2$, $|(\rho s^k)''|\le482$ because $|\rho'|\le16$ and $|\rho''|\le256+128+32$. The $32768$-part composite trapezoidal rule for every prefix moment therefore costs at most $482/(12\cdot32768^2)$. Linear interpolation between prefix nodes costs at most $18/(8\cdot32768^2)$, and the source encloses the remaining input, normalization and accumulation roundoff. The two derivatives of the shape needed in its time remainder satisfy $|d_i''|\le1$ and $|d_i'''|\le 2(2.65)/(H e)$ with $H=1/64,e=1/32$. These computations fix the actual unit-mass smooth kernel.

The [radial verification](2026-12-07-e68bc6c3-R540-verify-selected-columns.py) intersects all source, field, coefficient and node intervals. It uses the R512 complete Fourier coefficient enclosures and the R487 exact held-chart conversion on both cuts. It encloses the quintic trial and its derivatives on every segment, integrates the signed zero-order term and combines the result with the radial test flux before paying any absolute value. The endpoint estimate retains the north terminal integration error, both cap principal errors and the true physical amplitude correction. The six global and polar trial jet bounds in the receipt include the effect of the metric scale on the true orthonormal frame. They apply to the displayed trial, whereas the proved true-solution error uses its own material energy norm. The radius observer uses the exact binary64 physical refit parameters at the verified state.

## Transfer to the actual smooth and primitive-node equations

Use the [smaller true R540 control rectangles](2026-12-07-e68bc6c3-R540-first-order-physical-foot.md). It suffices to substitute $(|x|,|y|)<(6.317\,10^{-8},4.803\,10^{-7})$ and $(6.180\,10^{-8},4.669\,10^{-7})$. On $h=xh_1+yh_2$ the norms are $<7.457\,10^{-12}$ and $6.624\,10^{-12}$. The remaining signed loads $\|Bh+r_{\rm shell}\|$ are $<6.497\,10^{-14}$ and $6.417\,10^{-14}$. The full [previous node comparison](2026-12-07-e68bc6c3-R539-moderate-shell-node-transfer.md) bounds $\|L-B\|<.000098,.000184$. The smooth comparison uses the same positive majorants with all changes from the cell corrector and its slopes set to zero. Substitution of the new sums $|x|+|y|<5.435\,10^{-7},5.287\,10^{-7}$ and the on-support strong input $5.59948\,10^{-9},5.52433\,10^{-9}$ in that calculation gives $\|L^{-1}\|<8452.69,7000.82$. Its entire inverse bound for the broken-state primitive-node Jacobian is $8486.37,7065.66$. Thus
$$
 \|L^{-1}r_{\rm shell}\|\le\|h\|+\|L^{-1}\|
  \big(\|Bh+r_{\rm shell}\|+\|L-B\|\|h\|\big).
$$
The shell-free complete weak residual costs $3.454\,10^{-12}$ and $3.292\,10^{-12}$. This proves the two smooth-state estimates above. The explicit combined trial's radial Hessian costs $9.515\,10^{-9},9.292\,10^{-9}$ globally and $9.680\,10^{-13},8.660\,10^{-13}$ on the $w<.3$ panels.

Independently, applying only the signed primitive estimate on these smaller controls and then solving the zero-node interiors gives genuine primitive nodal loads $<6.46014\,10^{-12},6.28164\,10^{-12}$. Their full radial tangent corrections are $<5.47143\,10^{-8},4.41798\,10^{-8}$. The different base fields account for the two sets of correction prices. The control-phase equations apply to the starting smooth R540 states. Enforcing the complete nonlinear nodes while retaining those phases remains open.

[True coefficient stream and radius inputs](2026-12-07-e68bc6c3-R540-verify-selected-columns.mjs) · [Short directed receipt](2026-12-07-e68bc6c3-R540-four-certified-material-responses-receipt.json)
