# Fixed-circle Neumann streams on the actual Gamma20 cap

Consider the full closed sphere of the [Gamma20 construction](R940-one-actual-negative-annulus-joins-the-exact-broader-product-waist-and-the-full-canonical-cap-with-all-position-two-jets.md), with the angular label on the joining circle held fixed up to a rotation and reflection. A radial disk with this boundary label has a conformal map onto the unit disk with boundary data $f=(\cos u,\sin u)$. If an arbitrary interior registration brought the physical metric within relative error $\epsilon<1$ of that metric, the harmonic extension energy on the true physical disk would obey $E\le\pi/\sqrt{1-\epsilon^2}$. The [complete disk criterion](R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md) and [physical Dirichlet dual](R940-a-physical-Dirichlet-flux-gap-can-validate-one-signed-complete-disk-shape-step.md) give these general estimates.

Here the trial pair $V$ is defined by a single binary coefficient table on the original complete $326\times256$ material mesh. The test streams interpolate bilinearly in physical meridian and angle. Each extends linearly in radius to its common zero at the planar pole. Three-point spatial Gaussian assembly of the two Neumann equations chooses the table. The later lower bound uses only the defining coefficient values and independently directed physical integrals.

Write $a=V_u,b=V_s$, $e=|F_u|^2$, $\alpha=(F_u\cdot F_s)/e$ and $\gamma=|F_u\times F_s|/e$. For orientation $(u,s)$ and $J(x,y)=(-y,x)$ the energy density in excess of oriented area is exactly $|b-\alpha a-\gamma Ja|^2/(2\gamma)$. Thus the dual lower value is
$$
\oint f\cdot dV-\frac12\oint(V_1dV_2-V_2dV_1)
-\int\frac{|b-\alpha a-\gamma Ja|^2}{2\gamma}\,du\,ds .
$$
The first two terms involve only the saved rim polygon and exact trigonometric coefficients. The integral on the flat centre sector is $\tfrac14\int|W'-JW|^2du$, where $W$ is the boundary polygon of that sector. The rest of the disk uses the actual Hermite–Fourier surface derivatives and the bilinear stream derivatives on each subrectangle. A broad terminal enclosure still contributes its entire upper bound. The four parts add the exterior boundary and the centre exactly once. Any positive resulting lower bound on relative error is specific to this physical cap with these boundary labels. Physical changes to its interior are being solved separately.

### First complete stream pair

The solved stream fields gave sampled dual value $3.154045696$, with sampled anti-conformal energy $0.012648512$. The first full directed enclosure used 25,679,636 rectangle tests. Its lower energy was $3.12181427196$ and gives no positive lower bound on relative distortion. The subsequent enclosure reuses the exact saved stream coefficients. It bounds the correlated degree-ten Gram polynomials, encloses the cancellation of the two stream derivatives at each cell corner, and limits work per individual physical rectangle. Every original rectangle now exports an integral enclosure suitable for further refinement.

Run 48325453324. Stream job 148379177815, artifact 16294952188 (880,165 bytes, SHA-256 `0c4e09d1b2e90444699aadadf401272a8260a9f134be0e9fad06ec9829cbe9a6`). The original complete lower-bound receipt is artifact 16297352306, SHA-256 `f5b344d565f6c301f04b77ac997de37ce30ae136ed08fbb372e971e4477bb0c5`.
