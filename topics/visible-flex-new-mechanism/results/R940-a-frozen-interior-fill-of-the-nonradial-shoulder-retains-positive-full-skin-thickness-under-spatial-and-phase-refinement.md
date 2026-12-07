# One frozen interior fill on the nonradial shoulder survives spatial and phase refinement

Use the true native disk and its positive-width nonradial continuation of width 0.030. The two extra radial layers are read directly from the existing physical world field. A fill search across three widths, three tangent radii and five spatial prescriptions selected \(R=0.88\) and 610 supplementary centers. The algorithm first samples triangular hull faces and their interior homothetic copies, then retains spatially distinct candidates whose distance to every one of the nine exterior-center clouds exceeds \(2R+0.045\) on the selection grid. It freezes the resulting 610 actual positions before evaluating independent higher resolutions. No coefficient or fill is changed from one time to another.

The tested quantity for the complete finite level surface is \(\sqrt{R^2-V_{\max}/2}\), where \(V_{\max}\) ranges over every feasible zero-level mixed cell. The diameter column comes from the underlying unperturbed physical inside centers and the same static fill. The mixed-cell dissection has explicitly stored perturbations of less than \(5.2\,10^{-7}\) per position, permitting at most twice that change in diameter.

| Native radial and angular samples | Phases | Sites including fill | Smallest gradient radius | Largest diameter | Smallest thickness margin |
|---|---|---:|---:|---:|---:|
| 17 × 128 | All nine | 2,915 | 0.8533647505 | 7.8124987556 | 0.0721148749 |
| 33 × 256 | Initial, middle, terminal | 9,315 | 0.8559077420 | 7.8145992298 | 0.0744478190 |
| 65 × 256 | Initial and terminal | 17,507 | 0.8559077335 | 7.8145992298 | 0.0744478105 |

At the finest initial state the surface has gradient radius 0.8559077346799829. The terminal value is 0.8559077335776724. The two fine levels give the same smallest signed clearance, 0.043120843585936486, for the added fill sites against the exterior balls. The fourteen mixed-complex checks all report \(b_0=1,b_1=b_2=0\). At each endpoint on the finest grid the alpha complex gives exactly one boundary component. The eight physical material marks have the independently proved lower displacement bound 2.452416319041. At diameter 7.81459923 this exceeds three tenths of the diameter by more than 0.10803.

Run 47757089801, job 146422806441, used 140.410681688 seconds in its scientific computation. Source blob 2c036a2287b3154eda9a6d18983a355b6531a93c, configuration 20b5bc6ff4a7407fc720a730671cb5676a843cb3, trigger c83dc299118e1f01db43d2984d8961d27edcccc9. Artifact 16032556962 contains 6174315 bytes, SHA-256 2a3e73ad797d49a72d16e57456b70bfa8a47f8705339427cbe669567f35e70b5. Its two endpoint files retain the actual original positions and normals, exterior centers, 610 fill points and all perturbed sites, tetrahedra, triangles and edges. The summary preserves the search history, full refinement metrics and leading limiting cells.

The prescribed common metric is known on the true donor and shoulder. The compact surfaces assessed here are discretely supported \(C^{1,1}\) finite envelopes. A theorem for the continuous hard support still needs an outward full-domain check of the opposite balls and a continuous-support comparison. Smoothing relative to a hard open collar and construction of the same metric on the exterior cap at all phases remain open.

[Envelope and continuous transfer](R940-opposite-tangent-balls-determine-a-bounded-Wells-envelope-with-an-exact-diameter-and-a-global-variance-thickness-test.md)

[Directed eight-point material displacement](R940-admissible-interior-balls-give-one-connected-finite-twisted-disk-skin-with-positive-diameter-and-marked-margins.md)
