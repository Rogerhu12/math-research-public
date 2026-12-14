# Material registration and curvature-controlled physical continuations

The earlier numerical inputs and their failures are retained in [the preceding volume](R940-signed-real-time-positions-on-changing-middle-spheres-and-off-grid-stress-tests.md). Each test here identifies its actual physical input and its fixed or changing comparison metric.

## An 86-piece physical correction at the true frozen middle

Numerical evidence. [The original-movie solver](https://github.com/Rogerhu12/math-research-public/blob/84cb39bdaf9f02942c3acc6ccfcd03f2a4cceb9e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/84cb39bdaf9f02942c3acc6ccfcd03f2a4cceb9e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49184670282 subdivides each of the first 43 affine pieces into two, allows independent actual Cartesian fields at the resulting 87 stations, and keeps the last station and the entire reference middle fixed. The other 28 first-half cubic pieces remain exactly as previously certified. The second half follows by exchange. All three extra polar columns are identically zero, as checked for every returned field. The new spatial layer uses 80 angular spans on the specified radial knots.

The comparison throughout is the actual original middle metric. At the 480-angle, ten-radial-offset material grid the degree-two time Bernstein bound on the entire first 86 pieces changes as follows. Curvature is measured at the two endpoints and the midpoint of each piece.

| Physical step | Time-continuous metric bound at material samples, ppm | Largest sampled R abs(kappa) |
|---|---|---|
| -1 | 102.398175 | 0.997683658 |
| 0 | 95.465945 | 0.999454541 |
| 1 | 94.567394 | 0.999605344 |
| 2 | 94.169086 | 0.999658440 |
| 3 | 93.309365 | 0.999397164 |

The final sampled initial radius is 1.493213207 or smaller and the sampled axial gap is .8964779088. These geometric values have no directed enclosure here. The new 228-piece whole movie is therefore a new numerical candidate. The untouched cubic portions retain their actual 96 ppm metric certificate, whereas the corrected affine portions still need spatial enclosures and whole-time tube tests. The first returned 93.309366 ppm diagnostic cannot be substituted for the original 106 ppm proof.

Outputs frozen-0.npz through frozen-3.npz have SHA-256

- Step 0 — 9cd8f534506dee1796549b720ec34a44e62d7de3c618d2f701dedcdd7389be03
- Step 1 — a6ec317b319db3ca544548f22d68b11470a9ad33878bfc515c7887c743b273f7
- Step 2 — a415bb0523cfa698b0ada09e133ee3123807e54db2c6e620ef1ed3d6d04c4c8b
- Step 3 — bcaa15e947c3c9d971597db028ccf8fd18442606d0f1367bc5cf9b232e074784

archive 16708396902 SHA-256 a2440d8bd93ca6e7818bad8abedd9cbff2cf227f11d6994a279b1130f371359e. The fields are reproducible from the committed source and parameters. An independent displaced material grid and more curvature times are the next calculation on these actual coefficients.

## A new grid finds a focal excursion on the corrected 228-piece movie

Numerical evidence, failure of the sampled tube margin. [The independent re-evaluation](https://github.com/Rogerhu12/math-research-public/blob/deab49dacde279c9f30d37adfdbc7da30307c440/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/deab49dacde279c9f30d37adfdbc7da30307c440/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49191542190 reads exactly frozen-3.npz of the preceding calculation, verifies its hash, and changes the material lattice to 584 angular intervals and eleven different radial offsets. It also evaluates nine actual times on each of the 86 affine pieces. The comparison remains the true original middle.

On this same new grid the old unmodified affine input has a time Bernstein metric bound of 100.825531 ppm and focal maximum .997466746. The corrected input has a metric bound of 93.399572 ppm, but its focal maximum is 1.002691574 at physical segment 60, radial parameter .019 and angle .053794394754. Thus the correction lowered the metric error at these sites while losing the proposed radius .298699. The three-time, 480-angle curvature result was incomplete. No full-domain reach conclusion is drawn for the corrected input.

The original 142-piece certificate is unaffected. Further physical corrections must include these newly exposed focal sites and control the curvature between samples. The saved coefficient layer may still be used as a numerical starting point with its failure explicit. The output curves.json has SHA-256 0e9ba02e6956ec54b8cabd14547efc3e62e2e91cbf73245fd9528b8a74937f58. archive 16708212845 SHA-256 347369d891cc1299e7f34829ea4b1de598851385f1d3706793262afaa8d7596c.

## The certified five anchors and the old seventeen poses have different intrinsic inputs

Numerical evidence. [The mixed-input comparison](https://github.com/Rogerhu12/math-research-public/blob/a5633ff12ce0d53cb419e91f057767cb40073ab8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a5633ff12ce0d53cb419e91f057767cb40073ab8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49190923588 places the three independent sixteen-layer certified spheres and the six remaining independent twelve-layer spheres on the union of all their original radial knots. It uses 432 angular intervals and six radial offsets, totaling 1223658 material sites. It does not alter any of their physical coordinates or apply a new material registration.

The common reference obtained from the certified five alone gives sampled errors at most .959180 ppm on those same five, with maximum focal ratio .996071865 at radius .298654. Against that reference the six old intermediate spheres have error about .847876. The actual initial, intermediate and central position differences between the two inputs reach .053443, .045796 and .044969 in the common world coordinates. Joint pricing of the mixed family gives a sampled pair lower bound .29772239. Thus these are substantially different inputs, despite their similar waist amplitudes. Transferring the five refined anchors directly into the old seventeen-pose construction is ineffective.

For the five-sphere branch we instead keep its own actual middle as the static target and attempt short physical continuation from that exact middle. Its target and all original source fields are distinct from the fixed middle of the 142-piece movie. This separate continuation preserves that distinction.

Output mixed.json SHA-256 4e5bd2aa7a0ec348fefd7282f591e6662cdd032971e83b29751b1efb71eb4f29. archive 16707693027 SHA-256 9c91a44853637524c31c8bbc5a2f54df9670bb6dc888b039d61f222ad4064a42.
