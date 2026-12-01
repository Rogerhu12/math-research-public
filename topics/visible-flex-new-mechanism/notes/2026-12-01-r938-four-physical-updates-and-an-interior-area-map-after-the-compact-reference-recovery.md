# Four physical updates after restoring the two measured changes of the compact reference sphere

Actions [run 46699726784](https://github.com/Rogerhu12/math-research-public/actions/runs/46699726784) and [job 142829563795](https://github.com/Rogerhu12/math-research-public/actions/runs/46699726784/job/142829563795) finished successfully at 17:22:45 UTC on 1 December 2026, at commit `50af1a8fa1b99ad7eebc6d1e0bb9575ed4de45a9`. The original compact reference remains the metric induced at the physical initial time by the seven-update endpoint. The job read both previous accepted updates, their rows and their coefficients from the official failed-run archive. That earlier calculation used 378952032386 ns of exclusive scientific time for 42 trials in 15 visits. None of those two accepted updates is counted again here.

The continuation made 79 trials in 24 visits and accepted four new physical updates. Three moved only the spatial field. One simultaneously updated the spatial field and one interior material map. The retained map count rose from 25 to 26. Its new exclusive scientific time was 646184566284 ns. The final coefficient SHA-256 is `653f6afa6da53b6389075540ef892e837554afddd563393f236e32e96b8c2409`. Official artifact `15517467768` contains 103550 bytes with SHA-256 `24724333217b7043010ab639423b58b469eda7e993f75631110e82209c1ad94f`.

| Two-grid quantity | Restored | Final | Physical time of final maximum |
|---|---:|---:|---:|
| Relative Gram operator error | 1.8177354739119451 | 1.7850500738100235 | 0.875 |
| Maximum absolute principal curvature times the tested radius | 2.083273334011713 | 2.0796926272727245 | 0.32 |
| Maximum ordered sphere ratio | 1.9840174770117598 | 1.9767737646943866 | 0.22 |

The final minimum relative Gram eigenvalue was 0.45783836917880544. The two meshes recorded zero coincidences. The Gram maximum occurred on face 2, sign −1, coordinates (−0.593161386825295, −0.295037353770418). The principal-curvature maximum occurred on face 1, sign −1, at (−0.8926024664975557, 0.8147049589725232). The ordered-sphere source and target were on face 2, sign +1, at (−0.7699026741943047, −0.1252334085114689) and (−0.767676767676768, −0.1264).

The spatial and marked displacements of both endpoint fields from the restored comparison were zero. The complete initial diameter upper bound is $2116765298718559554144835406225458391/2585460251078059622400000000000000000$, the material lower bound is $146123251972169484389058947386941978138710141/594882172686868651143541555200000000000000000$ and the unlabelled whole-image lower bound is $521682146500826370156846919939599077/15512761506468357734400000000000000000$. The two amplitude comparisons remain positive at the stated reference scale. The measured Gram and thickness defects remain above the required tolerances.
