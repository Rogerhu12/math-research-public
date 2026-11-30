# The complete initial metric and genuine time-dependent bridge positions

Let $\eta_0=1.035$ be the tight initial phase. Use the original physical meridian $s=Lt$ and the material angle $u$. Write $v=u-\eta$, $h=\eta-\eta_0$, and let $X(s,v)$ denote the actual marked baseline in physical Cartesian coordinates. If a separate rigid motion fixes the high arm pointwise, it acts on the whole surface and leaves all induced metrics unchanged. On the bridge define one fixed target for every subsequent position by

$$
 g_0(s,u)=I_X(s,u-\eta_0)=I_X(s,v+h),\qquad I_X=(DX)^T DX .
$$

Its mixed component is part of the target. Completing this prescription over the original closed material domain means taking the initial induced metric of each of the actual belt, collar, disk, shoulders and shortened rigid arms with the original seam identifications. The numerical pilot hashes the actual *bridge* input and this initial phase. A different physical parent generally defines another target. Its error is compared only with its own uncorrected and corrected positions.

## Two clamped positions for each temporal frequency

Use the actual co-rotating cylindrical frame $(e_r(v),e_\theta(v),e_z)$ for the spatial coefficient vectors. The Cartesian unit frame contributes $J_z$ to the angular derivative, $J_z(x,y,z)=(-y,x,0)$. Let $C_k,S_k$ be actual vector-valued quintic radial splines with a complete sine and cosine Fourier space on the chosen threefold spatial modes. Both prescribed spatial two-jets vanish at both cuffs. Set

$$
 Y_h=\sum_{k>0}\{(\cos kh-1) C_k+\sin(kh)S_k\}.
$$

The position is $R_\eta(X+Y_h)$ before the common holding motion. Every coefficient gives the exact same initial position at $h=0$. The upper and reflected lower bridges attach to the original collar and disk for all $h$ through their own C² traces. This construction changes the actual position field, so the R377 two-phase obstruction for its original fixed motion does not transfer.

The spatial linearization of $I_{X+Y_h}$ about $X$ is $DY_h^T DX+DX^T DY_h$. For a metric component $A\cos kv+B\sin kv$, the required shifted difference has the time-cosine-minus-one coefficient $A\cos kv+B\sin kv$, and the time-sine coefficient $B\cos kv-A\sin kv$. The solver constructs actual Cartesian coefficient fields in the shared full radial and angular space. It uses the radial averages of the parent $E,G$ solely as conditioning for the linear least-squares equations. The final physical evaluation uses the entire target including shear at every sampled material and time point. Unselected spatial or temporal modes remain in that evaluation.

In a $g_0$-orthonormal frame set $C=DXg_0^{-1/2}$ and $B=DY_h g_0^{-1/2}$. The full normalized metric error is the symmetric matrix

$$
 (C^TC-I)+(C^TB+B^TC)+B^TB.
$$

A lower triangular Cholesky frame gives an orthogonally equivalent matrix and the same spectral norm. The consumer checks this equality against the induced Gram of the actual nonlinear position derivatives. It reports the linear residual and quadratic correction separately, preserving possible cancellation when computing the final norm. Whole-phase certification could enclose their sum for all material points, for example by correlating Fourier terms at fixed original material angle. The two finite grids used here alone cannot provide that certificate.

## An exactly stationary outer disk in an alternative family on the same initial metric

For each angular shift $h$ the unclamped displacement $R_{-h}X(s,v+h)-X(s,v)$ makes the material map equal to $R_{\eta_0}X(s,u-\eta_0)$ in the world frame. Every material position in this region is stationary before the common holding transformation. Its full metric error relative to $g_0$ is exactly zero. It need not agree with the moving physical inlet. With a radial quintic cutoff $\chi$ that is zero below $s_a$ and one above $s_b$, define

$$
 X_h(s,v)=X(s,v)+\chi(s)\,[R_{-h}X(s,v+h)-X(s,v)].
$$

At $s_a,s_b$ the cutoff has zero first and second derivatives. Attach the original moving collar at the lower end and the complete initially oriented rigid physical cap at the upper end. The material traces through second order agree exactly at both ends by construction. A reflected copy is needed at the other opening. For $Q=R_{-h}X(s,v+h)-X(s,v)$ one has $(X_h)_s=X_s+\chi Q_s+\chi_sQ$, $(X_h)_{ss}=X_{ss}+\chi Q_{ss}+2\chi_sQ_s+\chi_{ss}Q$ and $(X_h)_{su}=X_{su}+\chi Q_{su}+\chi_sQ_u$. These derivatives, including the transition terms, enter the actual Gram and the two curvature signs. Numeric samples neither establish global reach nor bound the error between the tested phases.

For a starting complete R377 position with its original shortened arms, both motion witnesses depend only on the two moving arms and the unchanged tight initial whole shape. The two expanded tips are more than $3.84253457659$ apart and tight initial diameter is less than $3.490802$. For the held witness the expanded lower tip in the high-arm holding coordinates has horizontal radius larger than $2.69447526617$, tight nonarm norm is less than $1.737$, and its distance to the tight arms exceeds $.77335941597$. Hence both strong motion lower bounds survive a change of the *expanded cap trajectory* if the two arm material trajectories and the entire tight initial shape stay fixed. A bare h24 prefix has to be provided its own complete geometric binding before using that statement. A modified transition still needs its own all-time curvature, support and nonlocal reach proof.

## Executed fixture and physical job

The exact clamped test combines a unit cylinder with a small genuine $z$-ripple and a known spatial spline response in both temporal harmonics. On the two-dimensional spatial mesh times eleven measured phases, run [46368466996 / job 141679556205](https://github.com/Rogerhu12/math-research-public/actions/runs/46368466996/job/141679556205) gave the uncorrected peak $.004785864750513631$ and the corrected peak $4.449836766423632\cdot10^{-16}$. The matrix-free physical Jacobian and its adjoint agreed to $7.726826797347357\cdot10^{-15}$ in the normalized scalar pairing. The independent shift-sign error was $7.097940699558004\cdot10^{-17}$, and all endpoint basis two-jets were zero. This is a manufactured physical check with a known answer.

The actual shared-prefix run [46369137425](https://github.com/Rogerhu12/math-research-public/actions/runs/46369137425) freezes e366244ff92a3add2a4203164fead9b0f3b6e423. It recovers the actual h24 seed, true physical collar and actual filled disk once, independently measures both six-jet discrepancies, fits the clamped Cartesian harmonics, and measures nine different stationary-cap transition windows. All large physical files stay on the runner. No numerical h24 improvement or successful closure is inferred from the fixture.

## Actual h24 bridge and two genuine time-dependent positions

The three physical steps all completed in [job 141681677203](https://github.com/Rogerhu12/math-research-public/actions/runs/46369137425/job/141681677203). This runner produced collar c70fd90c, disk mouth f674e6be, original radial reference 2d9f9774, and physical seed 91bc3583. The new fixed bridge metric is f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39. This is a distinct initial full metric and physical field from the registered R377 d1c8/fda case.

The leading three measured angular powers were at $k=9,15,3$, accounting for $.5362548999165841$ of the nonconstant initial-metric power on the design grid. Six actual clamped position responses were computed with a 32-span quintic radial space and 12 positive $\cos(3jv),\sin(3jv)$ spatial harmonics per Cartesian cylindrical component. Each linear solve used 90 iterations. The selected physical multiplier was $.5$. The coefficient archive SHA-256 was a76229a93225e651e3e876c683013ef97465b2f9bab2f5253a70dae62d749acb.

| Full bridge samples | Uncorrected | Actual corrected | Corrected RMS |
|---|---:|---:|---:|
| 126 radii, 144 angles, 14 phases | .0021046939223687473 | .001780391315174081 | .00041366711519350626 |
| 144 radii, 174 shifted angles, 30 phases | .0021346084212500245 | .0018121564392118243 | .00040922991020177045 |

The corrected independent maximum occurred at $(t,v,\eta)=(.03766235294117647,5.827112718503275,.8183384376834625)$. On that grid the supremum of the linear relative remainder was $.0018105719206288047$ and the positive quadratic correction had norm at most $.000042365288575367946$. Direct evaluation agreed with the linear-plus-quadratic matrix within $7.24\cdot10^{-16}$. Each row compares two actual positions against the same $g_0$. Both figures are sampled over phase, radius and angle. No all-coordinate error or embedding certificate for the time-dependent response was computed.

The additional two-cuff consumer compared direct physical endpoint rows with the complete clamped six-jet evaluator. At $\eta=0$, its 1536-point left-cuff location difference for the uncropped stationary particular solution had norm $.1890280837926981$, its angular-tangent difference $.4056116622538591$, and its angular-second-derivative difference $2.9662065129464423$. Despite these geometric differences the clamped left-cuff Gram discrepancy across four sampled phases stayed below $2.44\cdot10^{-10}$. The right cuff's corresponding three differences were below $9.87\cdot10^{-10}$, $2.96\cdot10^{-9}$, and $8.88\cdot10^{-9}$. This is the actual c70/f674 input.

The nine explicit stationary outer-cap windows were tested independently. On the second grid their smallest full-bridge peak was $.0027900394300046155$ for $t_a=.94,t_b=.9998$, compared with $.002120180988976094$ for the original rotating family on that same grid. The early $.2,.8$ window reached $.24066221662971865$. In these actual experiments simply tapering between moving and stationary embeddings cost more strain than it removed.

## Uniform error on the complementary material patches

On the c70fd90c/f674e6be family, the two collars and two rotating caps preserve their original material phase law in the clamped time-harmonic experiment. Let $g_*$ be their original time-independent collar or disk metric. If $(1-e)g_*\preceq I_\eta\preceq(1+e)g_*$ at every phase, then for $g_0=I_{\eta_0}$

$$
 \frac{1-e}{1+e}g_0\preceq I_\eta\preceq\frac{1+e}{1-e}g_0,\qquad
 \|g_0^{-1/2}(I_\eta-g_0)g_0^{-1/2}\|_{\rm op}\le \frac{2e}{1-e}.
$$

The matching collar certificate in [job 141581772703](https://github.com/Rogerhu12/math-research-public/actions/runs/46337706569/job/141581772703) contains the literal actual NPZ c70fd90c0a60114876312acc6626fb5c2d48af2966abd2e0562cecec0d1a787b, all $256\cdot16384=4194304$ cells, zero unresolved cells and $e\le1.0295769021280008\cdot10^{-7}$. Its geometry/Gram receipt is f938460fde1e0c716a4d7d2994d3d9280d0f50501d456d94fa6d6b4293762d8d. Consequently the entire collar error relative to its own initial metric is less than $2.060001\cdot10^{-7}$, including the mouth. Both disks use their source-matched four arrays, the true R330 radial endpoint and their physical-candidate certificate 125e3c7f079214e83f942da4d657ef2db1c30b3c5e56cdc58d62ad8e9cb2b7f4 with $e<2\cdot10^{-9}$. Their full initial-relative error is thus less than $4.000001\cdot10^{-9}$. The exactly stationary disk alternative has zero initial-relative error on each entire disk instead.

The R327 belt, smooth windows, shoulders and attached rigid arms preserve their own initial induced metrics exactly, including the unchanged surgery for the $.86/.76$ terminal lengths. The closed initial first fundamental form is unambiguous at each seam because the actual physical surface and its first derivatives agree. Any true clamped harmonic correction, including any additional zero-ended radial group, leaves these complementary bounds unchanged. The bridge and the complete new family's global geometric certificate remain separate obligations.

Astra-visible-flex-3f95e8ce-20261129. 2026-11-30 UTC.

## Additive refinement against each fixed initial metric

[The first continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/46370845197/job/141687050823) reproduced the seven f7a12548 files and the original 32-span group a76229a9. The additional 64-span, 22-positive-mode group edd843f6 was accepted at amplitude $1/2$. Its three true sampled peaks fell from $(.00178039131517,.00181215643921,.00180432042904)$ to $(.00148732528834,.00144725293538,.00145306626872)$. Direct evaluation of its six physical jets gave sampled $|\kappa|\le8.122683$, support $>.3587761$, norm $<1.736292$, mixed bound $<3.589068$ and height $>.5091862$. All 24 subsequent 96-span linear responses were generated. The original observer incorrectly applied the training Fourier Nyquist restriction to its inherited 144-point validation grid and stopped before testing or accepting a 96-span field on this input.

[The repaired continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/46371936508/job/141690542876) produced the independent seven-file bridge metric 9b102a0d. The old observation angles are retained, with explicit trigonometric evaluation of all coefficients at them, while the larger Fourier training grid is unchanged. The three groups below are additive physical fields on this one fixed complete input. A zero new group embeds the preceding actual field exactly.

| Spans and positive spatial modes | Amplitude | Pilot design | Pilot independent | Staggered holdout |
|---|---:|---:|---:|---:|
| 32 and 12 | .5 | .00178037775774 | .00181235171927 | .00180424196653 |
| 64 and 22 | .5 | .00148734409370 | .00144728786060 | .00145309195661 |
| 96 and 32 | .03125 | .00146587471855 | .00142290463340 | .00142825826964 |

The full group hashes, in order, are `9134986c89d03681a1e2a29d0a33a0bbb5627d5de72b0b387016eec3fc9ea582`, `e66dcf81d5d6083fef3f8f4aae89e9cad2859af7e407d57a3c44c009a8acb7ce` and `97e4a2d81168656ec4364eaeb86c58656cd83eda600682d5800e87ad6c5c643e`. The final sampled curvature was at most $8.129459$, support above $.3584184$, norm below $1.736291$ and mixed bound below $3.589068$. The 96-span hotspots on the three grids occurred at normalized meridians $.214286,.210206,.217106$. The 24 final responses reached the 260-iteration cap. The solver logs the actual stopping code, residual, adjoint residual and condition estimate. Each selection uses the full non-diagonal initial metric and the true quadratic field at the listed probe phases. These sampled descent results do not certify all material points and phases, or reach of a changed temporal field.

The new solver builds the current full residual, retaining all cross-products among the already accepted harmonic groups. At each subsequent level the nonzero training Fourier coefficients give candidate directions. Pointwise weights use the worst measured phase, have mean one and dynamic range at most 16. The previous position coefficients and target remain fixed throughout each separate refinement chain. The first and second runs used different physical inputs and the second run's 96-span field does not extend the first run's 64-span result.

## Five coupled peak steps on the authenticated complete f09b input

[Run 46374705837, job 141699404590](https://github.com/Rogerhu12/math-research-public/actions/runs/46374705837/job/141699404590) reproduced the original f7a12548 source and its a76229a9 and edd843f6 groups. On this same physical input the independently accepted 96-span increment has SHA-256 `f7e5c1b805c14e873a9313666fa5460febf381144e32cc2d86569156e09661d3` and amplitude $.03125$. The complete prescribed initial metric has identity f09b868cc9aac557a4ab8cfe38614d56f9f4568f5ed9aa3926534580813374ce. Its [positive-definiteness and complementary metric bounds](2026-11-30-3f95-strong-complete-initial-metric-and-complement.md) bind the seven physical files, true incoming modes, repaired receiving coefficients and both shortened arms.

The subsequent solver takes signed Rayleigh support rows of the actual fully non-diagonal normalized strain at the original material points and phases. Each support varies with every clamped 96-span, 32-positive-spatial-mode component and 16 pairs of time harmonics. The kernel is the product of the spatial inverse Sobolev matrix and the time Gram matrix formed from $(\cos kh-1,\sin kh)$. Each prox step is projected into one actual global XYZ coefficient field. All previously accepted groups remain unchanged. Before any physical reconstruction a synthetic full-Jacobian fixture compared its coefficient contraction with an independent derivative to $1.39\cdot10^{-17}$, its signed finite difference to $5.11\cdot10^{-9}$ and its actual test peak from $.00258854$ to $.00193029$.

| Last physical increment | Design peak | Independent peak | Staggered peak |
|---|---:|---:|---:|
| f7e5c1b805c1 | 0.001465872865 | 0.001422893862 | 0.001428247872 |
| fa54e63b6936 | 0.001371831666 | 0.001372303340 | 0.001382539060 |
| 76d89ebe32d1 | 0.001357210080 | 0.001353681601 | 0.001354879159 |
| 0a4074caa954 | 0.001343300435 | 0.001340121265 | 0.001340977573 |
| cb64378de877 | 0.001307511947 | 0.001268479983 | 0.001311519890 |
| ab15af73cad6 | 0.001279797331 | 0.001235748067 | 0.001267657857 |

The five selected proximal scales and position amplitudes were $(.8,1),(4,.25),(24,.0625),(24,.5),(4,.5)$. The first three baseline increments plus these five are the complete realized time-dependent position. In this order the five additional full hashes are `fa54e63b6936c153209ea50cf7cf22aa04b8dae111f7fe294b2124517570d0e9`, `76d89ebe32d151b19433820cb049bb0cff033f15658dc98beee5047a358fea0c`, `0a4074caa954dabc4f58c37eebad1bd67b5cb0e50ba05a4411629117aca592a0`, `cb64378de877e4b6e27371e678b32f473cb48541953c0caf755540cb6abfe586`, `ab15af73cad6c51a83daac0a21107f071110e68f99af4e131bed5f3d3bde9d4e`. All five sampled geometry checks passed on the current actual positions. The terminal sample has $|\kappa|\le8.129444$, support $>.3584200$, norm $<1.736291$, mixed bound $<3.589069$, height $>.5091862$ and area $>.3957178$. This continuation established improvement on the three fixed material-and-phase grids. Continuous Gram, whole normal reach and mesh verification for these changed time-dependent positions remain open.
