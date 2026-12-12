# R2196. The marked conformal reduction on the complete fixed R2151 sphere preserves both displacements and the physical tube

For the actual R2151 initial map and its entire movement there is a material registration fixing both endpoints of the certified waist chord for every time. In this registration, after a uniform length rescaling by less than $4\cdot10^{-9}$, the induced metric is exactly $\lambda_t g_*$ on the whole sphere, where $\int_M\lambda_t\,dA_*=\operatorname{Area}(g_*)$ and $\lambda_0=1$. The registered physical family is continuous in spatial $C^2$, has reach greater than $.33079999$, material displacement greater than $.66365449$ and Euclidean image displacement greater than $.06535448$. All three original mirrors and their six intersections keep their material labels. This reduces the fixed-metric refinement on these actual images to the single positive function $\lambda_t$. Its uniform deviation from one still requires control.

## The normalized physical sphere

Write $g_t=F_t^*e$ for the original R2151 movie and $g_*=g_0$. Its two relative eigenvalues at each point lie in $[1-d,1+d]$ for $d=7.400849\cdot10^{-9}$ by [R2259](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md). In any $g_*$-isothermal chart the norm of the Beltrami coefficient of the identity from $(M,g_*)$ to $(M,g_t)$ is consequently bounded by
$$
 \frac{\sqrt{1+d}-\sqrt{1-d}}{\sqrt{1+d}+\sqrt{1-d}}
 =\frac{d}{1+\sqrt{1-d^2}}<3.701\cdot10^{-9}.
$$
The same formula holds at the native seams in regular material charts. For comparison, the identity's excess Dirichlet energy over the target area, divided by the reference area, is at most $1-\sqrt{1-d^2}<2.74\cdot10^{-17}$. Indeed the excess density is half the squared difference between the two singular values.

Let $z_t$ be the orientation-preserving conformal coordinate from $(M,g_t)$ onto the Riemann sphere sending the south pole to $0$, the north pole to $\infty$ and the positive horizontal $x$ waist label to $1$. The normalized Beltrami theorem gives existence and uniqueness. The native surface is $C^2$ and piecewise analytic on finitely many radial cells. Its third derivatives on the interiors are bounded in fixed compact regular charts. At a pole remove the Cartesian Taylor polynomial of degree two, after which the remaining radial orders start at three and their third derivatives stay bounded. Matching the second derivatives across each circle gives uniform $C^{2,1}$ bounds for this fixed family. Time continuity in spatial $C^2$ then implies time continuity in $C^{2,\alpha}$ for each $0<\alpha<1$ by interpolation. The corresponding Beltrami coefficients are continuous in $C^{1,\alpha}$. Normalized dependence on these coefficients and interior elliptic Schauder estimates in overlapping plane charts give continuity of $z_t$ and $z_t^{-1}$ in $C^2$. For the normalized plane theorem see L. Ahlfors and L. Bers, *Riemann's mapping theorem for variable metrics*, Ann. of Math. 72 (1960), 385–404, [original paper](https://doi.org/10.2307/1970141).

The material half-turn about the polar axis becomes $z\mapsto-z$. It is a nonidentity conformal involution fixing $0$ and $\infty$. The mirror through the positive $x$ label and the poles is anticonformal and fixes $0,1,\infty$, so it becomes complex conjugation. The waist reflection interchanges $0,\infty$ and fixes $1$, so it becomes $z\mapsto1/\bar z$. The second vertical mirror is the composition of the first with the half-turn. It follows that the two horizontal $x$ labels map to $\pm1$, the waist to $|z|=1$ and the two horizontal $y$ labels to $\pm i$ with the same choice for every time. In particular
$$
 \phi_t=z_t^{-1}\circ z_0,\qquad \phi_0=\mathrm{id},
$$
is a global $C^2$ diffeomorphism which commutes with the three mirrors and fixes all six specified points. The exact tensor identity $\phi_t^*g_t=\widetilde\lambda_t g_*$ follows from conformality. The general marked-sphere method for another physical input is developed in [R938 of visible-flex-new-mechanism](../../visible-flex-new-mechanism/results/R938-conformal-registration-with-fixed-material-witnesses-and-physical-normal-variations.md).

## Area and the geometric margins

Set $A_t=\int_M dA_t$, $s_t=\sqrt{A_0/A_t}$ and $Y_t=s_tF_t\circ\phi_t$. Pointwise, the product of the two relative singular values lies in $[1-d,1+d]$. Hence
$$
 (1+d)^{-1/2}\le s_t\le(1-d)^{-1/2},\qquad |s_t-1|<4\cdot10^{-9}.
$$
Now $\lambda_t=s_t^2\widetilde\lambda_t$ has the asserted exact mean. At zero the positions, metric and diameter are the original ones. The reach is $s_t\operatorname{reach}(F_t(M))\ge .3308(1+d)^{-1/2}>.33079999$, using [R2245](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md). This exceeds one tenth of the true initial diameter, which is less than $3.30655$ by [R2194](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md).

The original material witness uses only the waist labels $q=0,\pi$. Their final images were antipodal before the material registration and remain the same two physical points afterwards. The positive one has final radius below $.7102+.000670495<.711$ by [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md) and [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md). Global rescaling costs less than $.711(4\cdot10^{-9})$ per endpoint in that proof of the material bound $>.6636545$. The final diameter before rescaling is greater than $3.44-2(.000670495)$, whereas the initial diameter used in the original image certificate is below $3.30795$. Multiplying the former lower bound by $(1+d)^{-1/2}$ and dividing the diameter gap by two gives the stated Hausdorff bound against the full Euclidean group.

## The one scalar shape equation

The exact registered family has both trace-free components equal to zero. For a smooth one-parameter physical variation, let $S$ be the variation of the induced metric before a material adjustment. The compatible material velocity $V$ is the unique three-mark normalized solution of
$$
 (\mathcal L_V g)^{\mathrm{TF}}=-S^{\mathrm{TF}}.
$$
In an isothermal chart this is the real form of the inhomogeneous $\bar\partial$ equation for a tangent field. The cokernel on the sphere is the space of holomorphic quadratic differentials, which vanishes. Its six-dimensional real kernel consists of infinitesimal Möbius maps, and a member vanishing at three distinct points is zero. Under the three mirror symmetries normalization at the three marks above also enforces the other three marks. The logarithmic variation of the conformal factor is $\tfrac12\operatorname{tr}_g S+\operatorname{div}_gV$ before area rescaling. Rescaling subtracts its area mean. Thus a real Cartesian variation can be assessed through one mean-zero scalar function after solving a fixed elliptic equation for its two tangential components. For a normal variation $f n$ with $II_{ij}=n\cdot F_{ij}$ the physical contribution is $-2Hf$, $H=\tfrac12\operatorname{tr}_gII$.

The small identity Beltrami coefficient controls eccentricity. An estimate of the normalized map's derivative, or a direct physical registration computation, is still needed to bound the pointwise conformal factor and show fixed-input convergence of this scalar through the whole time interval.
