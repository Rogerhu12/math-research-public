# Eight physical graph corrections on the third and terminal spindle surfaces

Run 47628957471 (job 146016803817) changed the actual physical surfaces while retaining the corrected initial sphere and its fixed first fundamental form. Four successive fields were accepted at each of two material times. The objective alternated between principal curvature and the relative Gram error on the two most recent material layouts. The evaluations also covered the four older layouts at the third anchor and the six older layouts at the terminal anchor.

| Third anchor | Before | After |
|---|---:|---:|
| Dense transverse curvature maximum | 2.928853918 | 2.885843645 |
| Maximum on reserved transverse indices | 2.887572179 | 2.885843645 |
| Two latest material Gram maxima | 0.263023378, 0.260825306 | 0.259954969, 0.255626495 |
| Largest signed reciprocal radius on measured short chords | 2.869065417 | 2.869065417 |
| Two largest distant signed ball penetrations | −0.00003920105, −0.00000031527 | −0.00003921386, −0.00001370770 |

| Terminal anchor | Before | After |
|---|---:|---:|
| Dense transverse curvature maximum | 2.825302286 | 2.810796133 |
| Maximum on reserved transverse indices | 2.824420497 | 2.809623073 |
| Two latest material Gram maxima | 0.617517166, 0.619569534 | 0.617517166, 0.618213300 |
| Largest signed reciprocal radius on measured short chords | 2.804202884 | 2.804202884 |
| Two largest distant signed ball penetrations | −0.00000009649711, −0.00015000 | −0.00000009649711, −0.00015000 |

A different terminal proposal lowered the dense maximum further to 2.810069170. Its complete ordered short-chord rescan returned 2.921169621. That proposal was rejected. The eighth saved terminal material layout still contains a point with absolute curvature 2.816714775, above the necessary value 2.810553224 from the established initial diameter lower bound. At the third anchor the largest remaining transverse value is shared by the patch and the reserved indices. A subsequent proposal must address those points as well as the actual chord endpoints.

Each physical field is a compact graph in a fixed horizontal direction. The displacement amplitude is a tensor product spline of physical height and the perpendicular horizontal coordinate. A depth window in the displacement direction equals one on its central subinterval. The first and last three quintic controls in both spline directions vanish. The extended spatial graph is twice continuously differentiable across its support boundary. The maximum derivative of the depth window is 15 divided by four times the depth parameter. Consequently a sufficient lower bound on the global speed along each complete line is one minus this factor times the largest absolute scalar control. With positive speed the map on every line is increasing and equals the identity outside a bounded interval. This gives a global diffeomorphism. For these eight accepted fields that lower bound was at least 0.97046875. The support and the separately applied axial height profile were guarded against the original waist and the moving complete hard cap.

The linear programs used 42 spatial coefficients per field. They included the physical normal variation at the source and the displacements of both endpoints of a signed normal ball. The nonlinear selection used both principal curvatures, the complete material spectra, signed short and distant chords, the full transverse field, area readings and closed mesh spectra. These finite checks do not establish continuous curvature or reach. The final two independent triangulated relative area differences were 0.00002341741 and −0.00002155492 at the third anchor and −0.00002980129 and −0.00000631767 at the terminal anchor. The fitted quadrature discrepancies, evaluated in the two latest material layouts, reached absolute values 0.000158792 and 0.000206389, respectively. A different static-area root fitted on an earlier physical world is not part of this family.

The two-dimensional physical source has blob `56255bc511a5c9f06c6117473faf59415108146c`, the fit-and-test driver has blob `520262318466937d920e225686a975c6da6494f7`, and the single trigger was `104cb3e8c3897c6c3a7d738217e4d01ce609acbb`. The last accepted field was recorded at 196.493826675 scientific seconds. The outer time was 206.789732408 seconds. Artifact 15979380667 contains 266690199 bytes with SHA-256 `d75b229c0edd9b6f679040e8219ce22ee3d20f9f5a503444a4a065870b552444`. It contains all eight control files `accepted-physical-graph-{j}-{step}.npz`, the retained material fields, both true transverse six-jets, closed meshes, and both final signed contact searches.

[The preceding complete physical source and compact similarities](R940-a-compact-similarity-removes-the-far-rolling-ball-penetration-of-the-full-third-spindle-source-and-lowers-the-terminal-focal-peak.md).

## Complete moving family

The eight accepted fields and their axial corrections were inserted in measured order in the preceding complete movie, with the saved time weights and cap clearance profiles. Run 47629606923, job 146018850082, evaluated 54 material locations at each modified anchor and 28 additional intermediate-time locations. Across all six Cartesian jet components, the largest discrepancies against the independently saved physical fields were $1.432\\times10^{-11}$ and $4.892\\times10^{-12}$ at the third and terminal anchors. The corresponding curvature discrepancies were below $7.360\\times10^{-12}$ and $3.373\\times10^{-12}$. These comparisons took 44.336220309 seconds including imports. The full time-dependent definition uses source blob `20c477b2021e50dddfb862dfeea7b6720781d47c` and configuration blob `12f3e3635a1498b217f74a86ef94ce5308bdf06e`. Artifact 15979496473 has 729 bytes and SHA-256 `9436ec0106423865b10d7daa1e97aa78e3d6ce216d7e13dd1d910c5582eaf91f`.
