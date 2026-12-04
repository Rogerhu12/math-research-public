# Carrying the short first turn reduces the whole-frame curl on the existing smaller-core metric

**Numerical result.** The first intrinsic turn lasts only 0.0005444642 in the conformal radial coordinate. Continuing the measured shoulder density across it reduced the maximum sampled curl from 5930.3724 to 72.17344. Two accepted changes to the full inverse angular label further reduced that maximum to 61.82656. The preferred pole height remained 1.76747, above the allowed upper height of 1.17.

| Independent read, 314 radii and 277 angles | Carried initial frame | Selected frame |
| --- | ---: | ---: |
| Peak curl | 72.17343862816703 | 61.82656238517729 |
| RMS curl | 2.9700818259227133 | 2.942215086825474 |
| Maximum normal derivative | 803.8819981629001 | 665.5078355016088 |
| Maximum angular period defect | 0.00010901334479427247 | 0.00042070361501409155 |
| Signed Gauss area error | 2.3669954885008337e-13 | 1.0302869668521453e-13 |
| Independently integrated pole height | 1.768311210754316 | 1.7674701119479113 |

The numerical peak now lies at $y=0.02167627341654471$, $u=2.7525341900925215$. The chart remained positively oriented on the held layout and the smallest sampled angular density was 0.07838801091229686. The two hard six-jet donors and fixed 59903 metric were inherited unchanged. The two full frames have different interior inverse labels. The odd, half-turn-periodic controls preserve the mirror conditions of the underlying construction. Finite source interpolation and finite angular quadrature contribute to the reported small angular period readings.

Six linear programs in 36 variables and 24 finite two-grid trial shapes were paid. The first two selected factors 0.67 and 0.15. The following four used different objective weights or trust radii and rejected all their finite steps. The spatial curl and normal derivative are properties of the Gauss frame. They still require integration to an actual surface with the two fixed boundary data. Preferred height, the actual metric and the normal tube remain open.

Run 47304531281, job 144944069470 first verified the input files and then raised a path indexing error before entering any mathematical construction, linear program or control trial. It returned a 540-byte diagnostic, SHA-256 `0013b0534a86da7c91d0fe1b1905adadd6686a6e9dd918c0327024f3b343c306`, in 1500934 ns inside the entry and 608485360 ns in the wrapper. Correcting the input path operation led to run 47304800268, job 144944977943, trigger `73302f6fe35665086a62894976a1deedf87d26e2`, source `423dfbb2feb1c0ce3346c6b162557dc51b11a4c8`, source SHA-256 `33b47364ee2d91dee1c40b2617a47c324d969554587dbb4181a4d647d8c50d89`, configuration SHA-256 `94555e2d688c9e1129a79564baee84e13d0fd29fb039da4565b7cafc20c701d4`. Inner time 12787305540 ns, outer time 13413823432 ns. Artifact 15826300811, 35119613 bytes, SHA-256 `a0a13f6a9bcc1d40ab0c1f1601c104374b7b34650f1672c27b4b12627979d78d` contains a 11261-byte summary with SHA-256 `08ba514736dc2e2037e58f9c3006ca2dd5bc92919fa83d9996b263059c70d205`.

| Returned object | Bytes | SHA-256 |
| --- | ---: | --- |
| carried-hard-density-before-new-angular-controls.npz | 1771 | `5d22e453084a29b246987e9af120c7af35569fdf4d7979d7714ca81e26c25d81` |
| selected-complete-period-preserving-gauss-frame.npz | 1873 | `90a51da85708da4ff83b785fcdaecd2fe88e5f5937f9049b8604ed04a2eb46c5` |
| true-material-gauss-frame-carried.npz | 17500998 | `cc6a2c13e4db6934389cf1d43634f1dedfb7675ab54fb85796452ca25e563bbf` |
| true-material-gauss-frame-selected.npz | 17622708 | `0eeeb82a9170c0da1caea288e928b2ac8dd61ac1119a72892714830ec1742771` |

Both complete definitions reuse the fine registered source frame from run 47301215597 and can be evaluated at the original labelled material angle. [Successful run](https://github.com/Rogerhu12/math-research-public/actions/runs/47304800268) · [Input diagnostic](https://github.com/Rogerhu12/math-research-public/actions/runs/47304531281)
