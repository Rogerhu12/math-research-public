# Physical closed-torus inputs for changing the mother in a common metric

The exact spherical-patch result in R1668 is a relative construction on the continuum R1640/R1644 body. The following finite inputs use their own physical mothers and independent dense comparisons of all three Gram entries. The actual programs are ordinary UTF-8 Python inside the `files` dictionaries under `scripts/r1668`. The original workflow at each trigger verifies all predecessor Git blobs by byte length and object ID. Shared producers are retained in their original locations, including the R1644 source pair. The native environment uses Python 3.12, NumPy 2.2.6, SciPy 1.15.3, python-flint 0.8.0, Numba 0.61.2 and CPU JAX 0.5.3.

## Relative shape development on one fixed original metric

Run [48655307575](https://github.com/Rogerhu12/math-research-public/actions/runs/48655307575) is the original three-word comparison at trigger `19128d020c51e724eccb10bf622396a2aa1e46a2`. The producer package is `c25fdd22a0f317beb488cad40f2a3155ac6738bb`, 10334 bytes. Two independent shape controls multiply $h$ and $h(1-h)$. The three training phases are $.25,.625,1$. The Gauss determinant, both Codazzi components, two rotation periods, the two spatial integration paths, actual periodic displacement and all three Gram entries share the fit. A closed oval cylinder supplies a nonrigid calibration. The analytic area and period constraints there are exact, and the sampled nonconstant tangent rotation error is $.000107099709$. Each word reproduces the initial positions exactly and the initial Gram within $4.5\times10^{-16}$. The independent physical evaluation has 17 times and a $112\times160$ material grid. Its sampled initial diameter is $2.957686329$.

| Word | Job | Archive, bytes and SHA-256 | Whole Gram operator | Final four-label ratio | Whole principal curvature |
| ---: | ---: | --- | ---: | ---: | ---: |
| 0 | 149541367678 | 16458854670, 1159839, `80e9cae82f1e292f00a6765a8c1352e352d874ad0de0b6b558bd1f261eba5c29` | 1.304534 | 0.067566 | 7.51498 |
| 1 | 149541369470 | 16460401116, 1175178, `e62733f2b5de397f6734e2dbbf773c84bbf953b2607579db369f8cb8e1c539bd` | 1.003052 | 0.179380 | 23.35691 |
| 2 | 149541368362 | 16459079575, 1175467, `5f5f4f009c6ac31db2f8793e79c05792d097db6439e94fd731969dcc64b0c13e` | 0.985328 | 0.197259 | 32.83219 |

## Direct normal and tangent corrections in a harmonic chart

Run [48656823699](https://github.com/Rogerhu12/math-research-public/actions/runs/48656823699), trigger `a1820cbec4c83a57213c33dcc8e1aeeb9541f582`, uses package `f62440dc1003ad9ccaff5198fd7198b4480f82d0`, 13137 bytes. Its five true center-speed inputs are $0,.02662,.05177,.07519,.097972$. Inverting the periodic charts supplies five arrays of physical positions. Their spatial Fourier cutoffs are respectively 12, 16 and 20 for the three independently chosen mothers. The mother and the spatial control directions are finite Fourier positions. A natural cubic time interpolates the mother. A free initial normal correction and two time coefficients per normal or tangent direction enter the fit, along with the entire initial Gram, the density variation, anisotropy, endpoint half-period chord and actual curvatures. The chart calibration uses the shear $(x,y)\mapsto(x+.065\sin(2\pi y),y)$, with physical interpolation error $.000002415$.

One original job (word 1, 149546774111) stopped before the physical fit. The branch computes a coordinate modulo one. On this runner a tiny negative coordinate rounded to the exact value one, which the periodic KD-tree rejects. Its [single-word continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48657612248), trigger `1bc56cb4b01d8363ac286ca4d67326132139e8da`, uses the same word with the two equal seam representatives identified. The 580-byte original correction package is `e89d6535942a921d7d3faea07af154f4f2a07b10`. The other two original jobs continued independently. 

| Word | Job | Archive, bytes and SHA-256 | Final Gram operator | Final marked pair / initial diameter | Initial curvature | Final curvature |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 0 | 149546774023 | 16460717949, 1157223, `fc8400dfde6d735c3f173ebc820f21c17ea34a999569de6c54599ed8f54bfb01` | 7.96673 | 0.462452 | 7.8706 | 27.2269 |
| 1 | 149549587273 | 16462171337, 1212476, `13bb308992ca228cad842b5380a87e48e2b15955f664a3b2036a8edc42acb705` | 10.31583 | 0.493691 | 5.6478 | 9.5824 |
| 2 | 149546773327 | 16461226551, 1202015, `76068d233d8e677f66f8f044f21ff4cd32938f358888cc8a26ca9a37f61b1c58` | 10.35930 | 0.511654 | 4.8503 | 6.4074 |

The interrupted pre-fit word also retains archive 16460725961, 160 bytes, SHA-256 `5b252667a04092b63e19ae5909556bbcd9bfe4ab7cae22783aec89c8dc2d448b`. All three completed physical mothers clear the sampled material target and exceed the required curvature ceiling on the initial surface. Their finite Gram errors also exceed the tolerance.

## Native-coordinate physical shapes fitted to harmonic area moments

Run [48663649842](https://github.com/Rogerhu12/math-research-public/actions/runs/48663649842) completed all three independent original words. The trigger is `da6c0a53c342cc469ae6cfe5207578e0c5467968`, the 17465-byte producer package is `52edfbe774a8ce0d7bf24415d87fd647f9c76eac`, and the workflow file blob is `667743ae20ac849566ba05fd1cd0c7e30e05d502`. Begin with nine physical native-coordinate positions evaluated on the fixed $64\times80$ source grid, the five center-speed values above interpolated in time, and the original R1607 cross sections. The mother is defined by the declared finite smooth Fourier filter in native coordinates and a natural cubic time interpolation. A new initial mother, two independent normal time controls, and a center-speed change participate in the fit. The total area is normalized exactly at the physical level by its uniform scale. The $32\times40$ fitting grid uses the analytic material derivative of the two periodic harmonic solves and every normalized complex area moment. The half-period pair is selected before fitting from a true physical chord and the low harmonic-density discrepancy, then the harmonic translation follows that pair. Both harmonic energies and their mixed product are evaluated. The outward-normal spatial cutoff of the mother and all position arrays are frozen in the archive. Spatial position jets are differentiated on the fixed Fourier source grid before the training observations. The independent $80\times100$ comparison increases harmonic degree by two, evaluates at 17 times, solves the actual inverse material charts, normalizes all three Gram errors with the new initial first form, and measures the registered physical chord.

| Word | Normal modes, harmonic and moment degrees | Job | Archive, bytes and SHA-256 | Initial / final objective | Finite-difference Jacobian check |
| ---: | --- | ---: | --- | --- | ---: |
| 0 | 2, 1, 3, 4 | 149570910597 | 16463119033, 1153091, `7843cbbde220411a5e0e4a267572f8af0e8ec495900da005c463c02b61bf83e9` | 0.139954 / 0.0567186 | 2.074e-9 |
| 1 | 2, 2, 4, 5 | 149570910035 | 16462842584, 1152317, `0c94c59849295e95418c783172f4834cba3817d7a7acfa1a3ec47928182fae3f` | 0.0502501 / 0.00298862 | 1.924e-9 |
| 2 | 3, 2, 5, 6 | 149570910548 | 16463372292, 1152370, `83c45b356f15ab53d0375e764c842d5d41a06035669e2beeb0d9c94077013390` | 0.0508277 / 0.00274076 | 3.607e-9 |

| Word | New initial diameter, sample | Initial curvature | Terminal Gram operator | Whole-time Gram operator, sample | Terminal marked pair / diameter | Terminal normalized density range | Terminal normal radius / diameter, sample |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 0 | 3.284707 | 10.07010 | 0.980619 | 1.254559 | 0.215494 | 0.63058 to 1.58870 | 0.071090 |
| 1 | 3.684024 | 4.53073 | 0.639620 | 0.708284 | 0.208366 | 0.65089 to 1.47342 | 0.068079 |
| 2 | 3.708400 | 4.14838 | 0.626974 | 0.626974 | 0.175173 | 0.68539 to 1.52692 | 0.066536 |

The numerical five-row shape response uses one angular energy, the real meridian modes $(1,0),(2,0)$ and both parts of $(0,4)$, in the program's coordinate order (meridian, longitude). Its smallest observed singular value across the five defining states is 0.034791, 0.168631, 0.507304 in word order. These finite calculations do not certify the singular values over an interval, the curvature between nodes, global reach, or a continuum common metric. The numerical word with the smallest terminal Gram misses the specified material threshold. The middle word passes the sampled material threshold and misses the Gram and tube thresholds.

