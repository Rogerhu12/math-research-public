# Mirror length control and angular flux at the twelve numerical parabolic sections

Use the [eighteen tapered shoulders](2026-12-10-eighteen-continuations-of-the-three-whole-shoulders-choose-a-new-true-parabolic-port-with-negative-angular-rotation.md) retained at the twelve passing sections. The [actual donor and flux computation](../scripts/r940_produce_two_sided_mirror_donors_and_price_the_phase_flux_at_all_twelve_actual_ending_rims.py) uses [these parameters](../computations/20261210-twelve-parabolic-rim-donors-and-whole-rotation-prices.json). With inward unit normal $N$ use the convex hull of all sampled $X+.295N$ plus one donor family, then add radius .295. Each family uses mirror pairs of centers on an axial vertical plane, with the greatest allowed horizontal width at successive heights below a cutoff. Enforce the .0018 support gap against the whole sampled rim, and bound the donor norms by $1.470-.295-.0018$. The length statistic integrates support plus ball radius along the corresponding quarter normal arc, with its full tangential endpoint correction. The cutoff is selected among 785 heights to favor the indicated sign. This is a support estimate without a smooth seam.

Set $J$ equal to the radius at the port. For rotation $h$ put
$$
 A(h;P)=J\int (X-P)\cdot[-k(\phi+h)V(\phi)+b(\phi+h)T(\phi)]\,d\phi .
$$
The last column minimizes $[A(0;P)-A(h;P)]/(1-\cos(2h))$ over the actual rim points $P$ and nonzero half-period shifts $h=2\pi i/4096,\ 1\le i<2048$. Use the physical second form, not its stored powers of $J$. Results of the finite sweep:

|slope|taper|long donor $L_x-L_y$|short donor $L_x-L_y$|minimum|
|---:|---:|---:|---:|---:|
|2.600|0.0180|0.7832700|-0.1098267|0.6554498|
|2.600|0.0630|0.7320223|-0.1208398|-0.5348195|
|2.600|0.1100|0.6730617|-0.1280165|-0.5349800|
|2.260|0.0180|0.8108789|-0.0761408|0.7222491|
|2.260|0.0630|0.7638370|-0.0845106|-0.3810077|
|2.260|0.1100|0.7103273|-0.0892102|-1.1667320|
|2.260|0.1640|0.6403742|-0.0889371|-0.5800058|
|1.890|0.0180|0.8415650|-0.0369367|0.6934146|
|1.890|0.0630|0.7989644|-0.0419314|-0.0384673|
|1.890|0.1100|0.7511766|-0.0438140|-1.1271127|
|1.890|0.1640|0.6895670|-0.0406773|-1.5870618|
|1.890|0.2200|0.6239403|-0.0317502|-0.7354809|

The earlier .110 choice for 2.26 has room in both meridian lengths but performs poorly near the identity (shift 2047). The .018 candidate at 2.26 retains opposite length signs: use cutoff .7504877551 or 1.0329193878 and get length pairs (1.879175518,1.068296608), (1.770637316,1.846778159). The largest sampled rim center norm is 1.107745629. Choose this physical mouth for continuation. Donor arrays are in artifact 16425740618. These are numerical discriminators only. In particular the small-angle quotient magnifies entry and quadrature error; no exclusion for the exact mouth, positivity on continuous shifts, or full-disk C² isometry follows.
