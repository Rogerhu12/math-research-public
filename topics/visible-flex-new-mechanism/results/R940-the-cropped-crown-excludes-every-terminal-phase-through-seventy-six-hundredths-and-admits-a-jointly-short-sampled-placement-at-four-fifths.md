# Fixed material paths exclude every terminal phase through 0.76

Let the initial surface be the relative signed-distance smoothing at $\lambda_0=261125/262144$ and fix its material longitudes. If the two pullback metrics lie between $(1-\varepsilon)g$ and $(1+\varepsilon)g$, every two terminal marks satisfy
\[
 |F_1(a)-F_1(b)|\le k d_0(a,b),\qquad k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}.
\]
We take $\varepsilon=10^{-6}$. For this initial surface, the known two-sided reach gives a true material path of length at most $2r\arcsin(c/(2r))$ between the endpoints of each short initial chord $c$. Sum these costs over the actual points of a connected path. The original search graph supplies point labels. Each selected point is subsequently evaluated with ball arithmetic, including the displaced material labels at the physical transitions. For spherical stations the winding number of the true inner parallel about the horizontal foot is one.

| Terminal parameter | True path stations | Upper bound on initial path length | Lower bound on terminal chord minus $k$ times path length |
|---|---:|---:|---:|
| 0.40 | 64 | 11.777576 | 2.8557190 |
| 0.50 | 64 | 11.835374 | 2.3342866 |
| 0.60 | 73 | 11.951795 | 1.6293214 |
| 0.76 | 89 | 12.237941 | 0.0078110 |

The first 118 terminal-parameter intervals use the fixed witnesses and widths recorded in [the directed path check](../scripts/r940_verify_true_open_collar_shortcuts_between_return_shoulders_and_bound_the_same_terminal_chords_over_complete_time_intervals.py). The 13 remaining intervals have total width $481/320000$. Interval evaluation of both horizontal components of the two marked endpoints, followed by two further bisections in total, closes all 15 subintervals. Their smallest directed margin exceeds $0.00069838$. Together the covers have exact width $37/50$ and exclude **all** terminal parameters $[.02,.76]$ for this initial metric and the specified material boundary trajectories. The [four-fifths terminal object](R940-the-complete-area-preserving-rolling-spheres-on-the-four-fifths-range-have-a-radial-initial-reference-and-both-strict-motion-margins.md) retains both prescribed motion margins.

## The two physical poles of the smoothed initial sphere

The horizontal pole foot $(0,7803/2500)$ has winding number one in the inward offset of the fixed true longitude. The interval homotopy to a 1121-edge rational polygon has clearance greater than $0.59474267427$. Consequently the signed distance near each vertical pole coincides with the spherical signed distance, and the relative cutoff equals one. The smoothing kernel is proportional to $(1-|z/\epsilon|^2)^6_+$ in three dimensions, where $\epsilon=10^{-9}$. For $|X|=R>\epsilon$, the exact spherical-direction average of $|X+z|$ at fixed $|z|=s$ equals $R+s^2/(3R)$. The radial second moment of the kernel is $3\epsilon^2/17$. The two physical poles of the same smoothed zero level therefore have exact separation
\[
  (S+r)+\sqrt{(S+r)^2-4\epsilon^2/17},\qquad S+r=4.989 .
\]
This gives $D_0>9.97799999999999999997641870939$. The retained enclosing estimate gives $D_0\le9.978+4\cdot10^{-18}$.

## One simultaneous placement at terminal parameter 4/5

We retained 440 free material stations, 678 prescribed positions on three complete sampling circles, and 491920 upper edge budgets. The latter include same-side and reflected pairs. One conic objective minimizes the largest ratio and the second keeps positions close to the physical trial. Its outputs $Y_{\mathrm{safe}},Y_{\mathrm{fit}}$ share the same hard boundary. The binary64 array returned by rounding $.996Y_{\mathrm{fit}}+.004Y_{\mathrm{safe}}$ gives one simultaneous placement. Reinterpreting every returned ordinate and every stored budget as an exact binary rational and enclosing all squared ratios independently gives
\[
 \max_{ij}\frac{|Y_i-R_{ij}Y_j|}{U_{ij}}<0.999940511126451,
 \qquad \min_{ij}\left(1-\frac{|Y_i-R_{ij}Y_j|^2}{U_{ij}^2}\right)>0.0001189742081721 .
\]
Each $R_{ij}$ is the identity or the prescribed vertical reflection. This certificate concerns the retained numerical budgets and sampled coordinates. A smooth extension would also have to satisfy the local lower metric bound, both normal-ball families, and their continuous limits.

Directed path run 47734849085, artifact 16022998275, 28696 bytes, SHA-256 `9cfb0a881cbf550a47485666d8219414932a2f87e5c73227ad82523f2473452e`. [Full linear-conic edge model and two actual placements](../scripts/r940_couple_interior_crown_positions_to_all_three_true_terminal_circles_with_the_complete_retained_initial_distance_budgets_and_equilibrium_stresses.py), run 47734516812, artifact 16022444178, 12186773 bytes, SHA-256 `8c905fd9e83706f2f41ffdd5917a974bc5f5aebc9f55ce377daad18e1a988ec2`.

[Independent final cover, pole winding and all-edge verifier](../scripts/r940_enclose_the_last_thirteen_time_boxes_of_the_return_witness_and_certify_one_jointly_short_vector_placement_on_every_frozen_edge.py), [pinned inputs](../computations/registered-last-thirteen-crown-time-boxes-and-all-finite-short-map-edge-budgets-after-physical-convex-mixing-20261207.json), run 47736622521, job 146358052585. Scientific time 3.63155 seconds. Artifact 16024725152, 45960 bytes, SHA-256 `082c47a1a8bb34b309832c1cb8b3250751bf73e6fad88a80dda105ccc741395e`. The returned placement `full-sampled-crown-one-coordinated-strictly-short-spatial-placement.npz` occupies 45442 bytes, SHA-256 `abd537f4475b9297f647d17ccfa2466f200cd04db1ddd573fd8c0a895ec138cb`. It contains both the actual initial locations and their material labels.
