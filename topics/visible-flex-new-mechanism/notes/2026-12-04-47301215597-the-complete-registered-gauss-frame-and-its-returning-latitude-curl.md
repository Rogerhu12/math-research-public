# The full registered Gauss frame resolves its area equation and has a large curl on a returning latitude

**Numerical result.** On the retained smaller-core metric, the complete Gauss map and both transported unit tangent vectors were reconstructed in the original material coordinates. The second definition gives a maximum sampled oriented area error of 2.08988e-12 and an orthonormal frame error of 8.88178e-16. The spatial curl reaches 40979.62033. Its peak lies at conformal radius 0.8438125323603339 and material angle 2.25908509406392. The frame is available as a function of both coordinates. Its actual integrability and height errors are large.

The reference was the saved finite reciprocal metric 59903ff80f277e1b5fbdb4a91233ce6e44af311067cdf37cca16006f4a4416f3 with the original registered 32768-angle shoulder field and posed analytic smaller core. The receiver pole was [0,0,1.14]. The distinct later analytic modification of the three endpoint clock coefficients has its own definition. No shoulder PDE, old normal moment fit, pose optimization or old rim Fourier transform was executed.

| Computed quantity | 768 hard labels | 1536 hard labels |
| --- | ---: | ---: |
| Angular polynomial breakpoints | 2041 | 4089 |
| Largest sampled curl | 41208.94106904773 | 40979.62032861201 |
| Area-weighted sampled RMS curl | 129.59607676365854 | 129.57813653241908 |
| Largest singular value of the normal derivative | 57527.49495775232 | 57157.89213156782 |
| Sampled angular period defect of the position column | 0.00012546279664596308 | 0.00010784874596110695 |
| Maximum left position-column error in $u$ | 0.0006472016622359358 | 0.000019201345555239382 |
| Maximum left position-column error in $y$ | 0.00007998823749409437 | 0.00000576972792857818 |
| Left normal derivative error in $u$ | 0.08443558226439303 | 0.014371263612291362 |
| Left normal derivative error in $y$ | 0.01225648806733228 | 0.002100242866609053 |

The final normal differed from the independently sampled left hard normal by 0.000023443647938013006. Its largest right hard-frame difference including both normal derivatives was 7.304626382357997e-10. Both levels used 193 offset material angles and 190 radii. Extra radial samples resolved crossings of the narrow angular-density layers and approached both endpoints. The finer field had a minimum sampled density 0.3599981331566984 and maximum 5.881158441438606. At the returning crossing of the original left scalar $t=-0.03804426693$, the interpolation carries the left angular density again through a window from -0.038101757025080084 to -0.03798677683487565. The two levels still differ by 2601.838621563824 in curl and by 3149.566109636596 in the radial normal derivative. The angular registration at longitude zero required zero frame correction in both cases. On its independent differential check the fine field's ten centered derivative discrepancies were below $2.1\times10^{-9}$.

The translation predicted by the integrated mean meridian column gives a pole [0.000002536101483227281,-0.00002317953258445383,1.7687309681289702]. Its vertical displacement from the registered cap was 0.6287309681289703. The predicted pole height exceeds the permitted 1.17. These measurements leave construction of a clamped thick isometric annulus open.

The trigger was `83e9495fc5ab32304d09f75b8d2024a580e52e34`, source blob `37d81f0c2219b2ec489762a07feecea7c9e9952f`, source SHA-256 `be28ca18f30da22217707490e3866d6a61b604151dd233b8e373046d2ca8de8e`, configuration SHA-256 `2e3b9272202a664058dbcda7aeb4431499f6b169d0312ea0a05603a172a6696f`. Run 47301215597, job 144932940696 completed successfully in 6101858346 scientific ns and 6728707304 ns including entry and imports. Artifact 15824386738 contains 16636567 bytes, SHA-256 `49251793377eda591a5de2fa8b6f8c680e0ec17fae387ccc96678a1eccb638f0`. The official summary contains 8592 bytes, SHA-256 `b54b07fc283d3229e1e9fd10d08a4aa455e50535a94a46f688e0b2fee4eef02f`.

| Complete retained object | Bytes | SHA-256 |
| --- | ---: | --- |
| original-small-core-and-shoulder-rim-six-jets.npz | 311672 | `7dcc8fee4363a99c39acfa75958cef4e4b4cc90f5bc3075ff0ad168549131b2c` |
| whole-registered-small-core-gauss-and-parallel-frame-0.npz | 429719 | `b2ed857e448ec16257638cfd0982681a743a839525138919074ec6f3b9393456` |
| sampled-complete-small-core-normal-and-frame-0.npz | 7506868 | `70b0b9e850df94605cd1e8e8ea1c527166509bdcf8a6ffe73175c001f66dc062` |
| whole-registered-small-core-gauss-and-parallel-frame-1.npz | 883479 | `1b13bcc41315943a4cec5289af61a6e53cb8af1fa70fd9e16fa12dc48c5f7eb7` |
| sampled-complete-small-core-normal-and-frame-1.npz | 7505891 | `e11a05ee8e51e0de1119194449baed950f3b2c1e53c4ab4040337a3ebdb6913f` |

Each frame definition stores its angular power coefficients, knots, both rim phases, radial phase correction, metric coefficients and the quadrature definition. Loading the fine definition reproduced the checked values exactly at the replay sites. The sampled field files contain the actual two tangent columns, normal and its derivatives, curl and divergence. The two hard six-jet arrays and their independent offset evaluations have also been retained. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47301215597)
