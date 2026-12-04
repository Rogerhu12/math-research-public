# Two true rim fluxes on the frozen spindle metric at 165 interior stations

GitHub Actions [run 47296279409](https://github.com/Rogerhu12/math-research-public/actions/runs/47296279409) completed job 144916510950 on commit `d1eeb3e2d16543e1c0991c541a556174be5ef532`. It restored the selected metric `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`, its endpoint corrections and the previously enclosed two Fourier fluxes on the true expanded cap. The source blob was `97023c0c930e5b5c38c72c964e8b67e5efa04f3a`, configuration `ff30bf51c71da12c82ad8bf9ccd3865b49daf6cb` and workflow `eb9e6ce715cb39e01d067e266c753f5b445a3110`. The configuration SHA-256 is `dfc120a2b522d03bc80a97896caa4ab2e56e6bd54660f03f6267fa210aab8663`.

At each starting latitude the two test functions use a total of 13 real coefficients up to Fourier order 12. They cancel the unknown mixed curvature in the two Codazzi integrals. The program searched 165 distinct starting parameters and retained the twelve largest computed scores. The two highest were -0.054564559719975425 and -0.056979310928896076. Both optimizations reached 90 steps. These scores rank proposed tests. A strict positive lower bound for boundary flux minus the integrated support is required to exclude the curvature budget.

| Lower pole height | Starting parameter | Radial cells | Angular subdivisions on a quadrant | Lower bound for the gap, rounded down |
|---|---|---:|---:|---:|
| 1.22 | A | 24 | 48 | -0.242474 |
| 1.22 | A | 72 | 144 | -0.115715 |
| 1.22 | B | 25 | 48 | -0.189132 |
| 1.22 | B | 75 | 144 | -0.099088 |
| 1.205 | A | 24 | 48 | -0.252568 |
| 1.205 | A | 72 | 144 | -0.125341 |
| 1.205 | B | 25 | 48 | -0.199871 |
| 1.205 | B | 75 | 144 | -0.108816 |

The exact starting parameters were $A=4093686357501529400903898290769/5070602400912917605986812821504$ and $B=462853630038672303/576460752303423488$. All eight certified lower bounds were negative. This search supplies no exclusion of the common reference at either pole height. Whether all tests admit one compatible curvature field and whether a complete thick isometric bridge exists remain open. The analytic cap fluxes apply at every proper pose. A phase shift transports the test functions with the cap.

The run performed zero earlier shape steps and zero cap quadratures. The scientific timer recorded 3305313317 ns and the enclosing process recorded 4024701536 ns. Artifact `15821528094` contains 7084 bytes with SHA-256 `1ad81697f8faaa026aaa5fd847242f7efd0cb728e48679885bd09d3f0db66244`. The 10,400-byte `summary.json` has SHA-256 `e20bf7ae664d6176367279c5aaf05ffff61fdf7b239d47b404a7550776a565ef` and includes the test coefficients and interval endpoints.
