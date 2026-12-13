# The full pitch clock clears three closed parts of the original screw longitude

Keep the same second closed meridian, radius \(R=.866\), and old material footprint as in the [two endpoint-window proof](R940-the-entire-old-screw-and-the-second-convex-meridian-pass-both-center-tests-on-two-positive-pitch-windows.md). Throughout the full pitch interval \([-.245,1.557]\), all the old central feet with
\[
 w/(4\pi)\in[0,1/5]\ \cup\ [1/4,3/8]\ \cup\ [13/20,1]
\]
clear every point on the new meridian, in both orders of interior and exterior centers. Their distance lower bounds are \(1.7321320619\) and \(1.7320408324\), respectively. The total length of the three displayed intervals in the normalized latitude parameter is \(27/40\). The arclength density of the screw is variable.

The [existing integer polygon and physical meridian checker](../scripts/r940_compare_complete_clocked_convex_profiles_to_the_original_screw_and_the_wide_sweeping_material_tongue.js) encloses the two true old signed centers over each latitude cell and the complete time cell. The grid-polygon Hausdorff allowance, the signed planar distance, and the axial displacement together bound the distance to the whole new meridian. Every old grid cell intersecting any of the three closed intervals is included, with both incident cells at an aligned endpoint.

The [clock driver](../scripts/r940_cover_the_whole_pitch_clock_of_the_second_closed_convex_material_meridian.js) accepts \(\texttt{outer}\) followed by a clock group from 0 through 23. Groups 0 through 19 use 768 original latitudes. Groups 20 through 23 use 1,536. Both use 12 directed integration steps per latitude. The clock cover used 352 time visits, 188 accepted intervals, and 301,772 accepted latitude/sign checks. The accepted counts in successive groups were
\[
 (2,2,1,1,2,2,4,4,4,2,2,4,5,4,8,8,7,8,8,8,14,14,16,58).
\]
Every accepted inequality is a direct distance bound. No stationarity test is needed for these three sets.

Together with the endpoint windows and the [anchor neighborhood](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md), this localizes the open numerical question to the original central feet \(w/(4\pi)\in(1/5,1/4)\cup(3/8,13/20)\) away from the anchor and the two endpoint windows. The .805-wide swept tongue, the three polar components and the two compression disks have already been checked separately. The positive-width handle attachment and the two thick filling regions remain geometric steps beyond these numerical comparisons.
