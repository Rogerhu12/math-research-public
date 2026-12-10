# The free polar jet on the actual one-seat band

Run 48619173713, [script](../scripts/r940_solve_the_full_periodic_nonmirror_disk_in_actual_material_with_a_free_spatial_pole_and_signed_jacobi_law.py) and [settings](../computations/20261210-full-material-disk-on-the-one-swept-seat-without-mirror-constraints.json). Use the nonmirror strong-arc terminal state from run 48612747214. Recover material angle as 2π times the sum of the initial primitive and transported shift divided by the period 6.522958813869795. The measured minimum sample gap is .000059747628. Apply periodic fifth degree interpolation, then retain all real harmonics on the 65536 lattice. The maximum first angular discrepancy for position and the inward trace against the frame are 2.315e−10 and 1.971e−9. No mirror averaging. At the terminal latitude C=1.06512850970, C'=.14989779769.

Fit the entire disk by a Cartesian Taylor polynomial with arbitrary spatial center, proper frame, full symmetric second form and length, plus a harmonic endpoint lift and a periodic 19 by 64 spline grid. The signed radial shape density eliminates both terminal moments and the determinant at the pole. In the scaled polar Hessian the numerator is cx cy − cm². There are 3484 free parameters. All three Gram entries enter, with focal, size, flow and Gauss prices.

|stage|trained spectral error|independent spectral error|independent focal ratio|radius|
|--|--:|--:|--:|--:|
|45 steps|.13281140|.13284382|1.2795205|1.511777|
|40 further|.11953334|.11971078|1.0779494|1.496204|

The independent sets include five special rings of 32768 azimuths, 497664 sites in total for each stage. The last spectral peak is near (.7365745,3.1411133); the last focal peak near (.9853888,5.8320032). Final center (−5.27e−8,1.20285e−5,1.45811855), length 1.92619148. Scaled Hessian entries .03819432, −.65572605, .43548867 give **negative** polar curvature, even though the starting pole was positive. Hence positive pole exclusions alone do not control this design. Minimum area .913622 and flow .173952. No global thickness or common metric follows. Artifact 16439038860, nonsymmetric-physical-1.npz SHA256 8322c7010b3c5f1120cc5a7d000b30afbd6a0271c98b26e014e4a8f3a21d63f3.
