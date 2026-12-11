# R2146. Time interpolation loss on a fourth spatial fit to the same initial sphere

**Numerical evidence, negative refinement test.** Keep the actual five-step level 3 of [R2142](R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) as predictor, including its complete 97-node correction. Keep the same initial map, material coordinates, time interval and comparison metric. Add a new correction in a space of shoulder degree 74, angular order 71 and 40 disk polynomials per mode. Fit on $(168,109,121)$ at 129 cosine times. Level 4 here denotes this new space. The new correction is zero at time zero. The marked waist displacement of the correction vanishes at the solved times.

At each nonzero time repeat the same projected normal equations and quadratic correction as before with the following triples of exponent, step and diagonal coefficient
$$
 (2,1,3\cdot10^{-12}),\quad(3,.72,2\cdot10^{-13}),\quad
 (5,.38,2\cdot10^{-13}),\quad(8,.21,3\cdot10^{-13}).
$$
Use the squared norm divided by its mean plus $10^{-21}$ in forming the weights, as specified by the code. Reconstruct independently from saved vectors at steps 1, 2 and 4. The peak at training nodes goes from .00261715 ppm or less to .00232772, .00141286 and .00111425 ppm or less, respectively. In particular the last training result alone would suggest another decrease.

The test of R2142 on $(185,125,133)$ uses the degree 306 nominal numerator for the first oversampled column, with the same time formula. The last grid is $(257,169,191)$ at 83 uniform times plus the three times identified in the first computation. It evaluates the actual nonlinear Gram discrepancy directly. As in R2142 the nominal column uses polynomial interpolation at ideal cosine nodes. It gives no interval guarantee on the saved binary nodes.

|Level|Steps|First ppm|Time formula ppm|Independent peak time|Independent ppm|Curvature sample|Largest second change|
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|1|0.004356478|0.004437255|0.5429907|0.004381933|3.010137|0.000961|
|4|2|0.012960952|0.013177622|0.5915059|0.012967490|3.010136|0.001058|
|4|4|0.010967584|0.011220696|0.4692779|0.011039860|3.010139|0.002127|

For instance, at the last update the large independent value occurs at a shoulder coordinate near .00770444. It exceeds the previous independent peak by a factor exceeding four. A smooth parametrization of the saved coefficient vectors between the nodes needs separate control even when the computed normal updates are small. No convergence is inferred from these training values. This calculation neither invalidates the previous three levels nor establishes a lower bound for corrections in the new space.

## Reproduction

Use the R2142 environment with three OpenBLAS threads. [higher.py](../scripts/r2146/higher.py) prints the complete fit source, run as coupled.py with SECTION 0 to 6 interleaving the 129 times by index modulo 7. [audit.py](../scripts/r2146/audit.py) prints the independent program, with SECTION 0, 1, 2 corresponding to 4, 1, 2 updates. The latter verifies all seven exact inputs. The fit reads R2142 Audit section 2 and the R2138 and R2118 inputs. Higher run 48868266030 and HighAudit run 48872513094 use the free-coupled-shoulder workflow for this topic. The outputs are reproducible from the scripts and inputs. Here are section, artifact and output ZIP SHA-256.

```
Higher 0 16568161896 8aed853aa4f503c0c9544ee8c2cefb45ca9f0dab885491476d4d819f261e3c76
Higher 1 16566083691 f9ceb849ec544d6b59df6a1384a9fea75dc89b8794b915b81338958f80f01407
Higher 2 16565619510 dce1733fe83cb4e702a1958e67479fc1b56357066fbf667e21169aa8d125037a
Higher 3 16565809928 3cf5cd7f29d06fd56aa48fe341923071a41e32ce5a9b04610967a67ca5383068
Higher 4 16567901000 c68c6c84081b01b0e555775ea042c57615a75683cffd487cc7765fdfb2f6c21f
Higher 5 16567192779 278869d1d6ac03e61954bbbfd7d36e2063741eb6d856de73cc3f1dfca97dc39f
Higher 6 16567107989 b1fd80f0c74759ba3d935687d7f9e10e7c78347117693dbc0d604d2ac17d2c97
HighAudit 0 16568049043 85663dce89796f1f20f41a91eaa790ac95e95b6d0580c0bc6ec81459774402e3
HighAudit 1 16568089257 9efdf2b1bc85fc829a203cb1e6e23ef35b774dccafa088555629d9603a8db84a
HighAudit 2 16568123695 6abf32192a823b1ec028849dc83c3313bd2e1ccb48f231fd86544cc597054979
```
