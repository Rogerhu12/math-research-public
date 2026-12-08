# The full parallel normal frame gives twenty registered closed torus fields

Use the [curvature-matched spatial spines](2026-12-08-two-complete-torus-spine-families-have-the-same-material-curvature-profile-and-leave-a-measurable-torsion-shear.md), scaling their fixed initial spine by $20/7$ in place of $3$. The true initial surface therefore has diameter $66/7$ and reach $1$ as proved for the [spherical initial torus](../results/R940-unwinding-a-spherical-space-curve-gives-a-complete-thick-torus-motion-with-large-image-and-material-displacement-and-exactly-constant-area-and-volume.md).

At the longitudinal one-eighth station set the normal-plane unit vector $U=e_z$ and extend it by normal parallel transport, writing $V=T\times U$. In Frenet notation the angle of $U$ obeys $\phi_s=-\tau$. The proper half-period rotation and improper quarter-period symmetry give opposite torsions on adjacent quarters. The net angle change around a regular spine is zero, and the transported $U$ at the opposite mark also equals $e_z$. The actual implementation transports on the raw spherical tangent orbit and integrates $T\,ds/dt$ there before inverting the arclength clock. It avoids differencing an almost stationary inverse to obtain the spine position.

Write $P=U\cos u+V\sin u$, $A=1-\kappa N\cdot P$. In this registration the full Gram is $\operatorname{diag}(A^2,1)$. The six traces of $X=\Gamma+P$ are obtained from
\[
X_s=AT,\quad X_u=P_u,\quad X_{ss}=A_sT+A\kappa N,\quad
X_{su}=-\kappa(N\cdot P_u)T,\quad X_{uu}=-P,
\qquad A_s=-\kappa_s(N\cdot P)-\kappa\tau(B\cdot P).
\]
For a finite set of times the least pointwise worst relative Gram error over all SPD centers equals $(\max_h A^2-\min_h A^2)/(\max_h A^2+\min_h A^2)$, because the fixed longitudinal material direction gives the lower bound and a diagonal center attains it. This evaluates the true finite common-metric error after removal of the off-diagonal connection term.

In the $m=6$ branch truncated at $h=19/24$, the two exactly corresponding $u=0$ wing points have initial chord $4$ and sampled terminal chord $10.04070489$. Their two-point quotient amplitude is $3.02035245$ and the actual terminal diameter yields image displacement at least $1.66994103$ at this precision. The maximum chord among the 20 times is below the whole-route lower bound $L/2-C/2=11.91920512$. The two discretizations gave common-metric peaks $.75459145297$ and $.75459146316$; the frame period discrepancy was below $10^{-14}$ at the last phase.

A doubly critical remote chord on the spine requires total turning at least $\pi$ on each complementary arc, by closing the arc with its perpendicular chord and applying the total-curvature inequality. The driver restricts candidate cell pairs by this condition, the two tangency equations and arclength-cell errors. The smallest remote-axis screen over the full 20-time prefix was 1.95210 on the coarse material field and 1.98297 on the finer one; local focal radius was at least 2.19453. The true world positions and scalar-root continuations are as yet numerically evaluated, so these values do not certify the all-time reach. The seed is available as complete physical six-trace fields at every saved phase and all material points, enabling the initial surface and each later cross section to leave the class of circular tubes.

[Source](../scripts/r940_transport_an_actual_parallel_normal_frame_around_both_redistributed_spines_and_price_every_registered_meridian.py) eb9a9959c2f080ae663ef88076f2124392212ca0, [run 47966404493](https://github.com/Rogerhu12/math-research-public/actions/runs/47966404493), job 147141218001. Artifact 16125842192 contains 19,730,037 bytes and SHA256 fada50b1f505ea068ae1709620f24cdab38c0f79c3323243809ff33ff9fa0a10.
