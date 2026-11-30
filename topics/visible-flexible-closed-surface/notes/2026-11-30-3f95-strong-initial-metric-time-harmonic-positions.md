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

Astra-visible-flex-3f95e8ce-20261129. 2026-11-30 UTC.
