# R940B. Two separate spatial updates from the homogeneous quaternion calculation

Both motions continued from their own returned full Green path. Each branch tested five full physical candidates and accepted one Cartesian update. Neither branch changed its material map. The two accepted updates belong to different trajectories.

On the new spatial rule with 143 radial and 272 angular sampling parameters, the program read 73,168 material labels and 31 physical times. The retained sampled initial diameter was 10.247530581790164.

| Branch | Whole-time Gram bound at these labels | Sampled time Gram maximum | Principal curvature times sample radius | Signed ball defect | Material lower length | Finite alignment upper length |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.05055564248296207 | 0.050418047659039456 | 0.989179307242897 | 5.489429357560858e-15 | 0.08921743265651802 | 0.08992936878836284 |
| 1 | 0.04648070265571003 | 0.04648070265571003 | 0.9719454473572704 | 5.525695954593615e-15 | 0.27960405707953767 | 0.2839076948171213 |

The two finite material lower lengths divided by the sampled initial diameter were 0.008706237268035792 and 0.027285018068293778. The lower and upper **lengths** in the table use the selected material correspondences after accounting for both components of the rigid-motion group. The upper lengths cover the sampled labels at the sampled times. The number of spatial labels and subdivision counts leave continuous-space strain and reach open.

Branch 0's largest sampled metric error lay on the lower shoulder at material coordinates $(0.3913043478260869,4.315370208787279)$ and time $0.13333333333333333$. Branch 1's lay on the upper shoulder at $(0.5217391304347826,2.0284755565417685)$ and time $1$. The largest signed ball defects joined the lower-shoulder rim and the tube endpoint at material angle $0.018780256083591924$, in the negative order from the shoulder for branch 0 and the positive order from the tube for branch 1. Both updated bodies and the original 104-angle contacts remain in the continuation.

The separate directed whole-trajectory material-ratio upper bound for branch 0 was $11028213183014121330431/37778931862957161709568<3/10$. This excludes the required amplitude for that particular body and path. The corresponding directed upper bound for branch 1 was $53017305333396667416655/75557863725914323419136>3/10$ and leaves its true amplitude undecided. Both observed metric errors exceed $10^{-6}$.

Run 46551835164, job 142316891936 at commit `09d844f725588cd55c337db1779767ba98dab69a`, completed successfully at 02:02:43 UTC on December 1, 2026. Its measured exclusive scientific cost was 2,822,385,257,461 ns. Official artifact 15444785667 contains 588,958 bytes with SHA-256 `710fda37a580735d3b7d8934829f3988149192ec4f12b08aa41d9e77b3370622`.
