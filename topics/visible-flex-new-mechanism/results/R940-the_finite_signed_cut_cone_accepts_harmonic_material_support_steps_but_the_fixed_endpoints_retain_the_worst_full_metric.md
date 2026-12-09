# Finite signed-cut inequalities on a changing registered torus

On the [registered balanced parallel](R940-a-globally-invertible-harmonic-registration-changes-both-endpoint-motion-witnesses-and-the-full-spectrum-of-the-balanced-parallel.md) use 60 physical supports of the Gauss normal after the final parallel and conformal transformations. Their area-neutral combinations give the new positions $X+\alpha Z$ and tangents $T+\alpha B$, with the original outward normal $N$ wherever the regularity path persists. For an ordered pair put $x=X_j-X_i$ and $z=Z_j-Z_i$. For either sign $s$ the exact ball inequality has left-hand side
$$
|x|^2-2sr N_i\cdot x+2\alpha(x-srN_i)\cdot z+\alpha^2|z|^2 .
$$
Dropping the last term supplies an affine sufficient lower bound along the complete finite move. The two focal matrices $(T+\alpha B)(T+\alpha B)^T\pm r\,\mathrm{II}_\alpha$ have the positive semidefinite remainder $\alpha^2BB^T$ because the normal is unchanged. For two adjacent temporal directions it suffices to impose the affine inequality for each: their interpolated affine terms form a convex combination. We checked those inequalities at the specified finite stations and times, with an allowance where the parent was already beyond the cut and a further numerical safety margin. This finite implementation uses floating-point prices.

The 94 defining time controls accepted 445 local proposals. On 323 times and 2,767 sites the cap reduced 26 knot multipliers below .99, with lowest .2137196064. The independent 314-time, 2,861-site evaluation on the parent and proposed child returned:

| Physical input | Maximum relative metric error | Normalized focal maximum | Ordered ball maximum |
|---|---:|---:|---:|
| Parent, re-evaluated | .509077064 | .999184804 | .996126889 |
| Changed physical supports | .509077064 | 1.001949622 | .999416216 |

The shape changes vanish at the endpoints. The displayed global metric peak did not improve, and the new independent curvature exceeded the radius threshold. The accepted local proposals therefore furnish neither a better global metric nor an improved continuous geometric certificate. The certified material and image bounds at the two unchanged endpoints remain available for this same registration. The further direct harmonic-world calculation separately releases those endpoints.

[World fields and finite-step cone source](../scripts/r940_change_the_registered_harmonic_torus_by_area_neutral_physical_supports_with_simultaneous_whole_time_finite_step_rolling_cones.py), blob 68ad7bb5ac9732f1f9eb4f2f9bc7fef50f39daac. Run 48314185248 failed while normalizing the 60 input axes before proposing any control. Its corrected run was 48314557946, job 148340369384, artifact 16289474142 (49,632 bytes), SHA-256 86097f02d2c3ae98853afc7ad3d82082452a3d8bf0ff4591b29a4c0ca949e1ad.
