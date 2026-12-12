# R2207/R2223. Three genuine time refinements of spline positions on the same complete sphere

On the fixed R2151 metric and physical interval $[0,1]$, retain spatial meshes $.26,.14,.085$ throughout. Three actual continuous movies linearly interpolate spatial coefficient vectors from 9, 17 or 34 time nodes, followed by the same continuous spatial acceptance rule. All have complete Gram error $<.998$ ppm, reach $>.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. The 9 and 17 controls are subsets of the same 34 fitted controls.

| Physical movie | Maximum on 342 independent-grid time probes, ppb | Time |
|---|---:|---:|
| R2195 Fourier input | 1.640157976 | .0196533203125 |
| 9-node interpolation | 1.640157976 | .0196533203125 |
| 17-node interpolation | 1.640157976 | .0196533203125 |
| 34-node interpolation | 1.539964880 | .013671875 |

The last maximum is between fit nodes. The 34-node rule improves on the input at 269 times, ties 60 and regresses at 13. At the extra phase $.0199404296875$ its independent score falls from $1.632487758$ to $1.515007352$ ppb. The plateau at the coarser clocks and the remaining gap above $.01$ ppb preclude a tolerance claim.

**Fitted controls.** At each of 34 fixed times solve jointly for the three spatial resolutions of tensor cubic fields. The sparse linear program adds the most strained material directions on two staggered design grids and has a small $\ell^1$ penalty on the unit-box coefficients. Each cut uses the true spectral extremal eigenvector at that point for the linearized metric. Move along the segment from the best earlier word toward each new solution by minimizing the full two-grid spectral error there. In an earlier trial all 34 complete unscaled steps were rejected by the whole-grid check. The segment search gives 33 nonzero controls. On the 34 fit times the independent peak falls from $1.635641229$ to $1.519837239$ ppb at $5/256$; the full cube coefficients before the final scalar acceptance give $1.502436073$ there.

**Between controls.** Linearly interpolate the stored actual words, with the zero word at time zero. Clip to the remaining displacement, derivative and Hessian budgets of R2203 at that real time. Apply R2203's tangent-net guard (also using the global differential bound when smaller) and a continuous positive-gain combination of four amplitudes. The current base allowance uses R2211's actual spectral weight sum. Thus every stage has the stated whole-material and all-time geometry and metric bounds, independently of the held readbacks. The independent material grid is $(241,171,173,.683)$ in every comparison.

[Fixed minimax fit, including all controls and budgets](https://github.com/Rogerhu12/math-research-public/blob/5c86f348c4377312eb4832c2bf974a2b37d6a2f8/.github/workflows/larger-6b811939-sparse-world-minimax-exchange.yml) · [Run 48897401363](https://github.com/Rogerhu12/math-research-public/actions/runs/48897401363) · [Time refinements and probes](https://github.com/Rogerhu12/math-research-public/blob/7f4ddba2665b006c666c69125cc38d405f86657a/.github/workflows/larger-6b811939-nested-physical-time-refinement.yml) · [Run 48900663409](https://github.com/Rogerhu12/math-research-public/actions/runs/48900663409). The first eight SHA-256 values identify the fit ZIPs containing both the JSON records and actual position words. The next twelve identify the uncompressed time-audit JSONs, in partition order.
```
526c100416b5e116131f002d5693525c23fdf3f478172630ae4d4dc8817e67d3
33fe99b4619469cd80a5689e0de0d47e7e43cc3bad3658644c2b9d543ba82696
16e04a0e5692fed207d44b30ec6f89575e7bec33766a3404ec1efeba7edaaa03
834d0e84baea9c72eb2342fe626ddd0861e2ec689277d7c3739e968b605f2754
3c5580230b3dad51dcf868859e6079b10c963963799d288bba6c2602a90d98e2
66e781b84c11028c887efb85ae07ad9fd468854d3ade3a07ff91feab3f3eccc3
30fb25bac49f2fd9ab32eb524f06cc3798e853c46f298ed922915e77b2e40284
1034cfd276fa52c2b6ed9191edc064016042eae0bad3f1f82ebfb536b5fff5b6

52c1597c35a7a0616476cd9787f9ef0d558c586e59ac01a0e3cb61d121f02c47
058261ae16362fe78b1083d5e21ed1a90666765c4b37d25019862b67ec6215d1
6781c09b307ee0c2a6da5feff7789bcdb30ec3d360c42aef4c1147a571235d27
6b1318fbd87b861f201e2c8e46d81aeca6726e0a805d351424c936b0e6514db9
0ddb7ce30441d1339d9208c4a7b400a08cd21a3f3f5ee986f96123034552866b
656a81c35ba3722984577487a2dacbea1b2930e24c2b23d2333a9375cdd23b4e
19e717e2de81915cf490468b340dfa4145376fe590007177bd616cb3a2ec3e70
6212ef546d2bcc14569aeaf8f91991c91e0190368cf2811440459f496d3ad587
294b6e638366c2b35b3b47250edc23aeac9cb8219397ef1b1b496963f9219b81
b01725a1df08a05f667ad4bce56f9662183da2766b981759a25efe7ac04e17fc
f593ae9cd931def0ed4c99607c1e186576913e09c107f17eeab0d902ac5ebe16
5c875bd6411d68debc803241dba2dc944d5d190eef0da4c05844d61797e4cde3
```
