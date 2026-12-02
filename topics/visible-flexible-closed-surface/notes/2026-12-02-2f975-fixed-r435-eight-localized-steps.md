# Localized nonlinear minimax descent from 707d at the fixed 53d metric

**Numerical evidence.** The starting 256-span, degree-91 physical field 707d is the
sixth child in [the preceding fixed-target solve](2026-12-02-2f975-fixed-r435-six-nonlinear-projections.md).
Use its exact six accepted archives and the R435 contact256 parent. The fixed reference remains
`53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`,
archive `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`.
Use the original closed R435 family and material phase interval. Body covariation
evaluates the full angular orbit at each active chart. This solve perturbs the existing
position controls. It leaves the material registration, chart attachments and metric fixed.

Localize each of six actual consecutive coefficient differences with nine piecewise
linear weights on the radial control indices. These weights sum to one. Both signs
of every resulting direction are available to a 54-column epigraph LP. At each
step, for each grid and each Rayleigh sign, retain the largest signed defect in every
four-by-seven block when it reaches 70% of that grid's current peak. Normalize by
that grid's own current peak. Recompute *all* original nonlinear observations on
each trial. The fifth grid is retained in both pricing and acceptance. The nominal
grids (radial bins, angular sector bins, shift) are (256,103,0), (256,106,.5),
(268,109,.217), (521,129,.7291), (601,143,.3511), with all joins and sector endpoints.
The plotted second wall coordinate approaches its far endpoint while the first
wall coordinate approaches zero. These are distinct physical charts on either
side of the equator.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-localized-minimax.py \
  R435/positions/contact256.npz R435/positions/waist-design.npz \
  proj256 local54 --steps 8
```

| Physical step | Grid 1 (ppm) | Grid 2 | Grid 3 | Grid 4 | Grid 5 | Absolute six-label lower bound | Coefficient SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---|
| 0 | 44.63752482 | 44.91221514 | 44.80872812 | 44.95857315 | 44.86076033 | 0.195989857349 | `707d7b491b947f2e9b62bd5058b78718b06fbf4a40e5f5223625f5bfabd2a8e6` |
| 1 | 42.62077229 | 42.87300973 | 43.72054134 | 43.75875008 | 42.83154371 | 0.195996661523 | `bbaccbbbd85cda1ef5c4d3138ff0b21651985dacce59f54b5d0ee867f3f5f98f` |
| 2 | 41.50956027 | 41.92579657 | 41.59817185 | 42.24438410 | 41.94213917 | 0.196000403944 | `52fca4e30135f0a3fda2a3eb890ab323908221db6afeba835f225cca2775e020` |
| 3 | 40.37736993 | 40.98208652 | 40.50467472 | 41.02593091 | 40.96674813 | 0.196003448820 | `b68456abab8e4d7626c234bb304b604352baa79b42e0e25a30d14f47cd29484f` |
| 4 | 39.52889513 | 40.33894365 | 39.65333382 | 40.34347271 | 40.28548831 | 0.196005698278 | `a8d46c7ad8800bcfdd29003af7701828231f5a0c0209965cbea7445d28801c3d` |
| 5 | 38.90730346 | 39.75633783 | 39.03891374 | 39.77251936 | 39.71425698 | 0.196007038929 | `a55cd580d058f97e1b1cb3ca40bc8bff39552fcb09b96ef83cbbbd583dfcfadb` |
| 6 | 38.35630259 | 39.24267720 | 38.50595424 | 39.25873605 | 39.20143634 | 0.196007465483 | `2da6503f51d3955f3ee21042ecbbb735cfece024cba975c84cdc2d81dd0029dc` |
| 7 | 38.12165472 | 39.03860323 | 38.23418195 | 39.04705654 | 38.99423821 | 0.196007902633 | `3b54caf3f9bccc05d9bf7644a6931fe319866e1349e6ad4b4f50dca89de4f18b` |
| 8 | 37.91890838 | 38.82465135 | 37.95080311 | 38.65689141 | 38.62772607 | 0.196008188017 | `03cc8e40819619d9406a0e121b3d82c0af795d5f4d3e5eeec3ba905df2d9cefd` |

The last archive SHA-256 is `5e998acda3038573522e8c0d62197462ffc54d9af2ed7bb079e8ae2d3b73c7f3`, solver SHA-256
`a3ca6bf0469f32527e103ad8724ce6fe87fa1b08623493ef3567743084039643`, and stdout SHA-256
`6a149aab34c97e6dc18282dc5c12440215580dfffecdeeb916fd248645ab80e9`. NumPy 2.3.5 and SciPy 1.17.0.
The final step prices 8350 signed rows. The run's peak RSS is
190108 KiB (580000 KiB process address-space cap).
The largest observed principal curvature at the last step is 2.613098128;
the smallest sampled support is 0.427825957.
The five-grid geometry observations concern the native active charts. The unchanged
stationary marked charts require their original allowances when proving global size,
reach and image separation. The material lower bound uses actual equatorial labels
and all of O(3). No whole-domain improvement, full normal tube, or 1 ppm approximation
has yet been established for this field.
