# Positive meridian transport and eleven physical updates on the five restored spheres

The two held material grids now give maximum relative errors $1.17448$ and $1.17903$ across the five frames, down from $2.24490$ and $2.24418$ in [the parent calculation](2026-12-05-47510244146-two-released-outer-meridians-match-at-smaller-diameter-and-five-complete-positive-surfaces-pass-the-sampled-ball-orders-as-their-metrics-move.md). The reference is the updated initial physical surface at the same material points. The measured curvature at $t=.75$ is still too large for the requested reach.

## Physical result

| Time | Frozen-map minimum radial derivative on second grid | Relative metric error on second grid | Maximum measured absolute curvature on second grid with targeted stencils | Annular area | Sampled diameter |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.00000 | 0 | 2.760285 | 12.877838 | 3.558013 |
| .25 | .72279 | .929677 | 2.788912 | 12.805159 | 3.567019 |
| .5 | .60994 | 1.179034 | 2.775757 | 12.922139 | 3.576017 |
| .75 | .52381 | 1.106347 | 2.823306 | 12.939739 | 3.585028 |
| 1 | .52989 | 1.014712 | 2.794946 | 13.242942 | 3.594027 |

Both measured $t=.75$ maxima occur at physical height $1.28453718$ and normal angle $3.91441935$. With the measured initial diameter $D_0\ge3.55801$, the permitted principal curvature is at most $10/3.55801<2.811$. The twenty signed $.36$-ball maxima from the two geometry layouts are negative. The shallowest sampled margin is $5.31\times10^{-6}$. The local curvature exceedance remains decisive. The initial strong and terminal weak mirror lengths agree to $1.3\times10^{-9}$ on the second grid. The other two agree to $2.8\times10^{-10}$. All numerical endpoint discrepancies of the six Cartesian traces are below $7.2\times10^{-12}$ with the polished physical bearing. Their original finite donor definition is still part of the comparison. The terminal annular area exceeds the initial one by $2.83513\%$ on this layout. The annulus includes both actual rim-to-horizontal-cut pieces. The other pieces have their separately prescribed common intrinsic geometry.

## What moved

For each longitude the positive cubic meridian speed fits $d_i$ and $d_0$ are integrated on the full registered interval. A quintic cutoff $\chi$ vanishes on both open collars. The positive target speed at amplitude $s\in[0,1]$ is
$$
 (1-s\chi)d_i+s\chi c_i d_0,\qquad c_i(u)=\frac{\int\chi d_i\,dx}{\int\chi d_0\,dx}.
$$
Its total equals $\int d_i\,dx$ on the same longitude. The unique inverse cumulative map consequently equals the identity on both open collars. The moving multispline is differentiated through this inverse twice, with the full mixed material terms. All four moving frames selected $s=1$ from five amplitudes under the combined score. On the terminal frame the working radial log-Gram RMS drops from $.355408$ to $.074072$ through this material change alone. The independent discrepancies $|\log(d_i/|\partial_x X_i|)|$ reach $.14013$ for the fitted densities. All induced spectra in the table use the true Cartesian tangents.

A second, independently clamped field moves the two material coordinates. The new physical fields also change all five supports, including the initial one, with signed angular terms $\sin^2(2\phi)\cos(2m\phi)$. The actual four mirror arcs survive each step. The Cartesian shape derivative compared with a central difference gives relative error $5.12\times10^{-10}$. The two finite-difference checks of the material Hessian give maximum absolute discrepancies $1.08\times10^{-9}$ and $2.54\times10^{-10}$. Eleven new directions accepted positive amplitudes and reduced the working merit from $1.66796$ to $1.59381$. For the twelfth direction every tried amplitude exceeded the imposed $.28$ global loss bound on horizontal curvature radius. The $t=.25$ bound in the last accepted field is $.279739$, while the minimum actual horizontal curvature radius sampled on that frame is $.364107$. The last rejection tests the sufficient bound on the correction. It does not establish a loss of convexity of the physical support.

## Archive and restore check

Attempt 47511501304, job 145647570379, stopped after 2.41 seconds at its parent replay check. Its reconstructed nearest-neighbor seed changed the result of the parent's bearing inverse, whose stopping tolerance was $2\times10^{-8}$ radians. At newly solved angles the initial positions, tangents and metrics differed from the archived values by $9.39\times10^{-9}$, $3.16\times10^{-8}$ and $6.28\times10^{-8}$. The new shape solve had not started. The failure receipt is artifact 15929017059, 476 bytes, SHA-256 `7a42115767371f7e339b3ea671c3544b360d254e4783ebcf293f04da12afceec`.

Run 47511735711, job 145648339057, trigger `a5e80a51f9203e1b658901a9287bf80c617dfc29`, first replays every parent grid at its saved normal angles. Across the five frames the maximum replay discrepancy of $X,T,I$ is $1.53\times10^{-14}$. It then solves each new bearing to a measured residual below $2.53\times10^{-14}$. The largest change in $I$ from independent angular polishing is $2.88\times10^{-7}$. The parent geometry, its seven accepted directions, and its two physical meridian solves were recovered from the archived definitions. The new computation took 344.606 seconds. Its 32 NPZ files include the five positive mass maps, the actual physical and material updates, all twelve proposals, and two held meshes for every frame with their inverse labels and all Cartesian second derivatives. Artifact 15929178933 has 12,171,049 bytes and SHA-256 `9d3d139e742ae519043d28af8f15655cecc9f8abf1e3c4a65536d0a6d456e01b`.

[Configuration and source pins](../computations/20261205-positive-registered-meridian-speed-transports-and-signed-off-mirror-outer-support-corrections-on-the-five-complete-bounded-surfaces-with-exact-foot-replay.json). [Source for the physical and material update](../scripts/r939_transport_the_registered_lengths_of_every_true_meridian_then_move_five_physical_supports_both_material_coordinates_and_the_same_initial_induced_metric.py).
