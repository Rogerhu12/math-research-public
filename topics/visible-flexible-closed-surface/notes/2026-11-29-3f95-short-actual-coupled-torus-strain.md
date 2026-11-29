# Coupled normal and tangential corrections on the complete fixed torus

This computation starts from the physical nonzero annulus archive `915d2999fab325ba0e1835b227adc7cd3489a0fc6f02dcb6427725fd45fb89a0` and uses its entire original frozen metric `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275`. The new correction has support over the complete annulus. Its two jets vanish at both ends. It retains the true native extension, all previous position harmonics, the actual noncircular inner sleeve and its fixed angular material registration.

For a current physical surface with tangent vectors $V,U$, metric $I$ and oriented normal $n$, one seeks a displacement $aV+bU+hn$. Its first variation of metric is
$$
\delta I=\mathcal L_{(a,b)}I-2h\,II.
$$
All three components of the current $I,II,\partial_s I,\partial_u I$ come from its actual six jets. The first solve uses the weighted full Frobenius strain. A second solve rotates each residual into its principal axes and assigns the corresponding weights $.04+(|\lambda_j|/\max|\lambda|)^{12}$. Both use $44$ radial spans and material Fourier indices through $34$; the normal component is even, and the two tangential clock components have the reflection parity of their coordinates. The small explicit damping parameters are $.007$ and $.04$. LSMR takes $450$ and $640$ iterations respectively. The Frobenius operator's independently sampled adjoint identity has scaled error $2.82\cdot10^{-15}$.

The strain produces directions. The actual accepted correction is an ordinary Cartesian position tensor with $176$ radial spans and material group indices through $92$ in the rotating basis. Its quintic radial basis excludes the first and last three controls. A D3 Fourier projection followed by Greville interpolation defines each of the two true position proposals. Their raw NPZ files have SHA256 `ca44584d5380c6e0e699f95715b4da1656f7b2c25975b1d5ec95c9f0016d9486` and `79d2454e63e27f20a63bf61071630d345b035754e42e4af7bc09356480a4ff65`. The consolidated producer reproduced both byte-for-byte. The individual unpartitioned scalar trials did not produce simultaneous training and independent improvement. Radial and angular partitions of these two coefficient tensors gave $146$ real directions. A constrained linear solve and true nonlinear line searches on three grids accepted $12$ actual changes in $16$ trials.

An independent evaluator rebuilt the old physical position on the six original material grids before adding the new tensor, including the separate sixth grid. It verified the old peaks against the original archive and accepted the full physical step. The selected raw archive is `037c40f0b421afc02d48bf109c44fdd8474f56c49f003a283bf181efb5352bd6`, coefficient hash `a631bd969ab36a547d38e71732201f2f1c95a645cd5b790d823283a1207c9397`, and final receipt `3e589bbbc0feafa32b11aed6bea32dccf5aa97ba9df27cd91426500fdd3dbec8`.

| Unchanged material grid | Previous relative peak | New relative peak |
|---|---:|---:|
| Parent training | .001038742561 | .000913657702 |
| Child training | .001042543175 | .000918009832 |
| Original common | .001024653170 | .000916112321 |
| Independent full circle | .001039823140 | .000921429877 |
| Matched dense latitudes | .001041290893 | .000912477202 |
| Sixth grid | .001041718807 | .000924417629 |

The same evaluations gave zero sampled geometry violations, $|\kappa|<8.690348$ and toroidal support $>.14896652$. The curvature is close to $1/.115$ and this field requires its own continuous geometry certificate. The strict continuous geometry theorem on the earlier 48-span field refers to a different physical position. The six-grid figures above leave the $10^{-6}$ target open.

The source entries are `3f95_short_toroidal_chart_strain.py`, `3f95_short_toroidal_chart_mixture.py` and `3f95_short_toroidal_chart_six.py`. The first takes `--archive ARCHIVE --manifest MANIFEST --data DATA --out A --iterations 450 --power 0 --ridge .007` and then `--out B --iterations 640 --power 12 --ridge .04` with the same inputs. The mixture takes the same archive/manifest/data, a new output directory, `--positions A/position.npz B/position.npz --steps 16`. For the last command use `--position MIX/accepted.npz --searched MIX/result.json` with the three original inputs and a fresh output directory.
