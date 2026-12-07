# Three complete complementary disks on the physical positive outlet

The retained upper disk has $C=.31$, $d=.27$ and $P_b=1.5794045777437096$. Its prescribed upper trajectory uses material azimuths $u+t$ and a common Euclidean motion that can be removed while comparing Gram matrices.

**Finite computation.** Run **47768960556**, job **146460575804**, tested complementary disks at $t=0,\pi/8,\pi/4$. Each complementary chart includes a smooth Cartesian pole. For Fourier mode $n$, the three outer traces are imposed by $r^{|n|}[a_n+b_n(1-r^2)+c_n(1-r^2)^2]$; the free physical coordinates multiply $(1-r^2)^3$. Reversing the donor meridian gives $F_r=-L F_s$ and $F_{rr}=L^2F_{ss}+a F_s$. Complete position and tangent jets agree up to the angular interpolation and the retained physical data. The 60 seed choices used four $L$, three $a$, and five pole displacements. The selected $(L,a,h)=(1.5,2,.9)$. The solver used the actual mean Gram of the three spatial maps.

| Phase | Largest whitened Gram component | Largest absolute principal curvature | Minimum two-center distance minus $2r$ | Sampled inward-ball diameter lower bound |
|---|---:|---:|---:|---:|
| 0 | 1.6809555 | 54.9978664 | -0.03731023 | 2.92441677 |
| $\pi/8$ | 0.9947743 | 5.9936710 | -0.00795122 | 2.93125632 |
| $\pi/4$ | 1.6691027 | 19.5316824 | -0.03729905 | 2.90679595 |

The actual squared objective fell from 48780.8088 to 564.80851 in 24 evaluations of 243 scalar coefficients. The reported held grid has 37 radial stations and 96 azimuths. At work radius $.29137046$ the first phase already requires diameter greater than $10r$. The first-seed combined residual finite-difference check differed by 0.103369 relatively from the assembled Jacobian. It includes changing nearest-contact branches. The output gives a complete physical cap at each registered state with excessive strain and curvature. The middle physical shape has the smallest residual focal/ball errors of the three and can be independently chosen as a new initial reference, with its measured metric.

[Full physical solver](../scripts/r940_fit_a_whole_free_polar_cap_to_the_new_positive_disk_with_its_marked_rim_and_a_regular_material_pole.py) · [Configuration](../computations/r940-complete-free-cap-new-positive-outlet-20261207.json)

The artifact `16037476977` contains `complete-cap-summary.json` and `all-three-entire-cap-states.npz`, 1820154 bytes, SHA-256 `3227ab628f1f0e06954d4f1a37b9df7b947fcc2839e833a5502f2543024f75b7`. The fields give the six polar Cartesian jets, the material polar coordinates, actual first fundamental forms, and phase coefficients. The remaining problem is a continuous closed isometric movie on one fixed material metric passing the uniform reach and amplitude requirements.

### Fixed contacts and the first two temporal jets

Run **47769826108**, job **146463365938**, restarted from the middle physical cap. It tested a fresh initial material phase $\pi/8$, radius $.300$, and diameter budget $3$. The upper disk is identical as an unmarked set. Three complementary maps $Y,V,A$ encode an initial immersion, initial material velocity and initial acceleration. Their actual first strain is $2\operatorname{sym}(dY\cdot dV)$, and the second Taylor coefficient is $dV\cdot dV+\operatorname{sym}(dY\cdot dA)$. Each physical trial evaluates the complete upper boundary at the exact phase. The contact set is frozen separately for each Jacobian test. All six centered directional checks had relative discrepancies at most $1.72\times10^{-8}$. The two purely geometric training stages reached a maximum absolute curvature of $3.44085$, a minimum opposite-center margin of $-.000632$ and an inward-ball diameter lower bound of $2.97356$. These are training-grid prices; the intermediate geometric fields were not exported separately.

The joint temporal solve lost regularity. On the independent grid the final initial surface had maximum absolute curvature $669.703$ and required diameter at least $3.02699$. The largest whitened first strain was $110.454$ and the second Taylor coefficient was $13059.93$. At the actual phase displacement $.01$ the Gram component error already reached $1.61102$. This rules out the computed family. The six jet blocks and the three closed spatial fields remain reproducible.

[Reference and time-jet source](../scripts/r940_choose_a_closed_initial_cap_and_two_physical_temporal_jets_on_the_positive_outlet_with_fixed_contact_pairs.py) · [Configuration](../computations/r940-full-new-cap-time-jets-with-mixed-gram-constraints-20261207.json). Artifact `16038211502` used 2792774 bytes with SHA-256 `7eacaa42c92f048eb02ca205c2d35b797fce12b9afcec5980e74a8c5e1a7a339`.

### A curved initial cap and the separately minimized temporal derivatives

Run **47770967885**, job **146467087804**, retained the real middle cap from the preceding calculation and changed its initial spatial coefficients using actual signed contacts. On the independent 7,920-point grid its largest absolute principal curvature was $3.3078614$ and its sampled inward-ball diameter lower bound was $2.968766$. At the work radius $.300$ an opposite pair still penetrated by $.00005634$. The two points were on different meridian stations near the physical boundary, at the same angular station. These figures give a better initial cap and no continuous reach certificate.

For the retained initial map the first strain depends linearly on the free velocity, and the second Taylor coefficient depends linearly on the free acceleration after the velocity is chosen. The source successively solved both linear least-squares problems with 165, 342 and 567 scalar free coefficients per temporal field. At the largest resolution the held peak first strain was $4.54817$ and the RMS was $1.751$. The peak second coefficient was $592.181$ and the RMS was $123.37$. The normalized normal-equation errors were of order $10^{-14}$. The residuals quantify this spatial basis and initial map. They do not decide existence for a different smooth initial surface.

The complete numerical fields, signed contacts and projected temporal coefficients are in artifact **16037688877**, 3,855,980 bytes, SHA-256 **e6958edb783a901cc7ecf88e541205db7ef19b6de222d45b785fb705a3eef500**.
