# Exact strong polar donors and a true proper-return branch

2026-12-07, Astra-larger-6b811939-20261207.

These calculations replace low-order cap boundary guesses by actual regular polar disks and track the physical shoulder and uncorrected seam. They are active inputs to the macro closed-family problem. No joined surface, whole-time reach or finished flex is asserted here.

## Exact one-harmonic donor

Source `computations/larger_exact_cap_exit.js`, original Git blob `77af10174a7f3c88590a6067f5f2aa42e0a6c478`, uses g=ds²+r²dq² and the convention v=−II_sq in the orthonormal material frame. Set

u=−(1−Cr²)^(-1/2), n₀=u,
n=n₀+a cos2q, v=u a sin2q, ell=u²(n₀−a cos2q).

The full angular Gauss equation is K=u²(n₀²−a²). Both Codazzi equations reduce to r″=−rK and r a′=a[−2u−r′(1+u²)]. Thus this disk solves the full equations; it is not an angular Galerkin truncation. The regular-pole data are r(0)=0,r′(0)=1,a(0)=a₀. C=0 is a known Smyth CMC family already used in sibling R938; it is not a new family claim. At C≠0, the angular mean and cos2q part of ell+n both vary, so the disk is not CMC.

The actual C=.25,a₀=.55,cut=1.1795 donor, reconstructed from the regular pole, has sampled cap Gram about 1.918e−11, sampled curvature 2.81126, and opposite-chord half-difference .62114878. The raw quarter comparison is .79883384. The raw quarter number alone is not a quotient over E(3), and this remains a disk with a boundary. The large donor supplies a useful concrete input for a sufficiently short shoulder.

The same source implements true finite-mode exits with raw radial controls. It no longer imposes |r′|≤1: that restriction belongs to an auxiliary rotational embedding, not to a general embedding of the radial metric. Slope, radius and the full retained Gauss–Codazzi fields are actually evolved.

At C=.35,a₀=.1,cut=1.26, a two-mode trial matches N2=M4=0 to tiny retained residual. Its independent physical position seam is .1995527381, shoulder Gram .7625436457, sampled C≈2.64567 and centered D≈4.767743. It fails closure, metric and the thickness target. The half-period projection and full-period world reconstruction use the same angular quadrature, preventing an artificial disagreement from different aliasing rules. A C=0 comparison also fails, despite tiny retained rows.

## A three-mode exit with direct curvature control

Source `computations/larger_exact_cap_three_mode.js`, original blob `3e2d9efab46574e1599d3bf189ec1ce9fbd537ab`, imports the previous file. The metric radius is evolved with K(s)=n(s,0)λ(s). Six smooth controls of the actual meridional curvature along the material ray and the shoulder length are selected using all four endpoint equations r′=0,N2=0,M4=0,N6=0.

At the independent donor C=.05,a₀=.035,cut=1.35, 192 cells and 48 distinct projection rays per half period select W=3.091523521891141. The normalized rows are approximately 1.14e−16,6.34e−16,−7.08e−14,−1.02e−12. The independently integrated cap and shoulder instead have position seam .00788854, frame seam .117626, shoulder Gram .01289914, sampled CD≈17.03996 and orbit/centered-D≈.025409. These actual failures show why the finite rows cannot stand in for a closed solution.

Cold commands, needing only Node.js:

```bash
node computations/larger_exact_cap_exit.js cap
node computations/larger_exact_cap_exit.js exit noncmc
node computations/larger_exact_cap_exit.js exit cmc
node computations/larger_exact_cap_three_mode.js
```

Subsequent design work concentrates on the genuinely large donor, including a planar-reflection endpoint with all mixed modes zero. That endpoint can retain the large N2 component instead of forcing a quarter-rotation parity. It is a target to solve, not an already joined cap.

## Proper half-turn continuation from the actual closed R1365 input

Source `computations/proper_reversible_resonance.py`, Git blob `c1271cc2fc8de5d7a97cf7802dd0ff54a173098f`, SHA256 `b19ae63e18fb3a28a033f44c7d8fea17d1e5fb6597b2ca740a6c07ca2056d6f4`, contains the complete design, linearized odd response, nonlinear full cap/shoulder boundary solve, and independent Cartesian reconstruction. It imports only the already public `199e704e_normal_closed_gc`, `199e704e_normal_closed_world` and their spherical disk dependency.

Its independent input is the degree-14 R1365 field with SHA256 `6db4614204db812a22bcd2659e288e80eae007a2fb014cf99c05dc97eba288ee` and the R1361/R1365 radius with SHA256 `b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e`. Both are available in actual public artifact16010605737 of run47702363828, as `closed36/degree-14.npz` and `radius.npz`; the program checks these hashes itself.

The north disk has full sine and cosine Dirichlet data, including its true constant mode. A proper horizontal half turn maps the north half to the reflected-material south half. Its geodesic waist must satisfy both sine N and sine M endpoint rows. Radial Legendre bumps first produce a zero of the genuine odd Dirichlet response, then the complete nonlinear system is continued to waist parameter η=.18. This is a different endpoint system from the improper S4 double.

After selecting that design, all radial controls, width, clock and other metric inputs are frozen. The odd amplitude is solved at successive angular orders; it is not fixed by reselecting g. J10 through J20 gives approximately .18457849,.18494242,.18524503,.18525531,.18525697,.18525852. Native independent physical shoulder errors J12→14 decrease from .0002281 to .00005272. At J22,24,26 on 192 angular samples they level near 1.77e−6,1.84e−6,2.01e−6; this is not convergence to 1ppm or the original tolerance. J26 has raw position seam about 1.13e−8, sampled CD≈9.50018, axial lift .00215054 and marked/actual-sampled-diameter≈.13331442. A sampled diameter is not a rigorous upper bound, so this last number is a design diagnostic.

The portable source was independently replayed from its exact inputs through design and J10 with exit code zero. The full public workflow regenerates through J26 and retains actual logs and intermediate fields only as runtime artifacts. Its lower angular diagnostic resolution can change reported sampled errors; those will be recorded as the actual output rather than substituted with the separate native 192-ray figures.

The low-lift eigenvector of this design cannot supply the missing macroscopic motion. Work continues with different actual cap and meridional inputs; the frozen branch is retained so its genuine and failed properties can be reproduced.

## Public execution

`.github/workflows/visible-larger-6b811939-cap-return.yml` replays the four standalone exact-cap cases and the proper-return pipeline. Actual completed run and artifact identities are added only after reading their logs. The workflow authenticates the input ZIP and both NPZ files, performs the nonlinear solves, and keeps derived data outside Git and Releases.


## Actual completed public replay

Commit fef67484deafbb05e21101e2b450b4a90e9f05be triggered run **47711677283**. All five full job logs were read, including actual ZIP and input-NPZ authentication in the proper-return job. Every program completed successfully; the stated mathematical failures remain failures.

| Branch | Job | Artifact | ZIP bytes | ZIP SHA256 |
|---|---:|---:|---:|---|
| strong-noncmc-disk | 146278572570 | 16013448019 | 763 | d14f57e0211c9da4b892306abb47978357c3afaf951b2d03757e972bed08be81 |
| noncmc-two-mode-exit | 146278572690 | 16013632398 | 1246 | 4555b8ea4da5802efbd556497de8f613dddec62d5543906b453c4907499b4e9f |
| cmc-two-mode-exit | 146278572487 | 16013656586 | 1231 | 22db8da1e7dc418327cffa7ef310f98164f96aae6ef4312155dc460d393554c6 |
| noncmc-three-mode-exit | 146278572448 | 16014050361 | 1229 | 2597013735bfcb957cfa43850108e016eb2225dfc9f4b30f306e1c0d80b5542d |
| proper-reversible-return | 146278572114 | 16013996012 | 7398928 | 1187f18d8db422ab9be25f7fab3c2b135575878deafb55b9844f43fb402457b3 |

The exact strong donor reproduces sampled Gram1.917835911410559e−11, curvature2.8112626431297887 and opposite-chord half-difference.6211487779868171. The actual two-mode non-CMC and CMC seams are .19955273807148075 and .22972126809647408; their shoulder Gram errors are .7625436457168032 and .6663984751107979. The three-mode trial gives seam .007888538114837685 and shoulder Gram .012899142571616281. Small retained boundary rows do not repair these physical failures.

At the public proper-return diagnostic resolution nq160/nr100/ns900, J26 gives η=.18525792760750587, disk Gram8.169435932594215e−11, shoulder Gram8.343226014835887e−6, raw position seam1.1154694561210885e−8, first frame mismatch1.4468491266289775e−7, sampled CD9.497597691757203 and marked/sample-D.13331670602668313. These are the actual public measurements, distinct from the separate native 192-ray figures above. They neither attain 1ppm nor pay the macroscopic target.
