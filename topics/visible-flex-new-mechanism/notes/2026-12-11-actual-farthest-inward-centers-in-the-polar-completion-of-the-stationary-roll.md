# Opposing feet and free diameter on the whole cap of the stationary-junction roll

Use the [stationary-junction annulus](../results/R940-a-continuous-return-with-every-ruling-direction-and-material-junction-fixed-on-the-whole-time-interval.md) before appending any additional pieces. The [script](../scripts/r940_all_pairs_of_inward_centers_and_a_whole_polar_cap_on_the_frozen_junction_roll.py) and [parameters](../computations/20261211-fixed-junction-full-free-lid-with-opposite-foot-and-diameter.json) for run 48700230481 take the nine-amplitude input from run 48697010808, SHA-256 30e0869c78767917f2265d6d7ee0a96fdbc9d787511a1b6af8c6a39037603393. For each actual smoothed directrix use its center and frame for the roll coordinates. Apply the entrance translation to the entire return and correct the endpoint residuals in the nine amplitudes. The oblique central cut uses $u+q_9v=10.75$. The second half is a spatial half-turn with both parameters reversed. Lift the full upper graph to the regular disk as in the [moving-front fit](./2026-12-11-coupling-the-helicoidal-front-and-the-opposite-centers-to-the-full-rolling-disk.md), then reflect the opposite disk by the spatial half-turn. Training phases are 0, 512, 1024, 1536 and 2048 in the stationary table.

## Free initial diameter

Retain the contact cost on both orders of the offset surfaces, now at $R=.907$. At the initial phase form the inward centers of the reference annulus samples, free disk sites and their half-turns. For each free center $p$ choose a farthest point $q$ of this union by searching **all** vertices of its convex hull. With $l=9.045-2R$ charge the positive part of $(|p-q|^2-l^2)/(2l)$, using the two active feet, including $dq$ on the other disk through the half-turn. This avoids imposing a preselected enclosing ball. Pairs consisting entirely of the reference annulus are constant in the solve. Neither this energy nor the checks below enforce the continuum diameter.

## Independent grid

Each main phase has 5841 disk sites on the independent grid. The relative spectral peak uses the mean tensor on that grid. The focal column uses both principal curvatures and the chord uses only the initial cloud. The last column gives the largest ordered tangent-ball quotient times $R$ over the five reduced clouds.

|stage|relative peak|focal|minimum area factor|initial chord|two-point ratio|
|---:|---:|---:|---:|---:|---:|
|0|1.7130389|4.8219376|0.4265912|8.6965065|2.5494552|
|1|1.1945527|15.4704751|0.1713963|9.0091501|4.0835912|
|2|0.9818409|124.3887798|0.0842646|9.0724151|1.0320909|
|3|0.9283820|2.9258710|0.3496572|9.0717981|1.0652266|

At the four midpoints fitted by cubic interpolation of the free coefficients with the actual lifts and the final five-phase mean unchanged, the relative peak is .7865326 and focal ratio 3.1293173. The final main-phase peak occurs at the last phase and inward parameter .314, while the focal peak occurs at phase index 3 and inward parameter .014. The sample area factor recovers after stage 2, but sizeable strains remain in the interior. The chord at the last stage is already above the design target. Halving the lift resolution while fixing the final coefficients gives peak .9283978 but the mixed second derivative changes by as much as 274.60 on the grid. The returned fit is far from a common metric, with unresolved edge curvature as well.

The SHA-256 values for one-disk-0.npz through one-disk-3.npz in order are

- 4c886a5aa723f56980053830f5659723a6868a4a2359e2a147a96a581af43c59
- 5ce232b820542d81a3ca97320f683dc41c0bf7c3cc7a4773cbae1d4de42ae1a5
- ff6556c993b4491b7e9f9186a33e842de1c8c423f2ebccc261b14241b05ba88e
- deb339c5426b0bdb1294b058a9dd5ba2c2846924ae2c12bf26f670ca76ea9696
