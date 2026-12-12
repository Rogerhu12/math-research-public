# R2243. Three spatial refinements of one redesigned physical initial sphere

**Certified continuous geometry and one-ppm metric, with independent numerical refinement.** Let $P_t$ be the entire R2195 movie. On its initial sphere fit a single ambient displacement $U_*$ and fix $F_0=(I+U_*)P_0$ and $g_*=F_0^*e$. On the complete original interval $[0,1]$ three spatial resolutions of the moving correction give the following independent material-grid maxima over 88 times. Every maximum occurs at $5/256$.

| Movie and its reference | Relative spectral maximum (ppb) |
|---|---:|
| R2195 with its original metric | 1.635641229 |
| Redesigned sphere with the initial displacement faded in time | 1.572617528 |
| Add spacing .21 on the new metric | 1.571575453 |
| Add .105 | 1.567866320 |
| Add .0525 | 1.565512427 |

**Construction.** At 32 positive design times and twelve material directions on the $(111,79,89,.413)$ grid, find the directional maxima and minima of the original Gram increments. Fit the Gram increment of one physical initial displacement to this interval, including the quadratic term. The three compact Cartesian cardinal cubic grids have spacings $.20,.10,.05$. Freeze their summed field $U_*$. Its position, differential and Hessian bounds are respectively $.275,4.00001,82.899$ in units of $10^{-9}$, with the prescribed exact caps $(40,4,1500)10^{-9}$ enforced by normalization. For $\rho(t)=\max(1-256t,0)^2$ set
$$
F_t=(I+\rho(t)U_*+(1-\rho(t))V_t)P_t .
$$
At each positive spatial resolution $V_t$ is the accumulated R2215 regularized solution in the new initial Cholesky frame on the two design grids $(103,77,83,.183),(139,97,113,.367)$. It has the same three caps. Between design times the very same continuous regularized rule defines $V_t$. The independent material grid is $(241,171,173,.683)$. The tabulated decrease at fixed input remains above $.01$ ppb.

**Whole-domain transfer.** Each displacement is a convex combination of fields with caps $p=40\cdot10^{-9}$, $d=4\cdot10^{-9}$ and $h=1500\cdot10^{-9}$. These apply to all of ambient space and all times. For every level the movie is continuous in the spatial $C^2$ norm, and its reference is the actual common $F_0$. Since the R2195 full Gram error is below $e=.980\cdot10^{-6}$, the new relative squared tangent lengths are between $(1-e)(1-d)^2/(1+d)^2$ and $(1+e)(1+d)^2/(1-d)^2$, giving a uniform error below $.997$ ppm. With $r=.330796$, R2195's tangent-ball transfer gives new reach at least $r(1-d)^2/(1+d+rh)>.3307958$. The new initial diameter is $D_*<3.30795+2p$. Thus the entire embedded movie has reach $>.1D_*$. Both displacement witnesses change by at most $2p$, giving $\delta_{\rm mat}>.6633334>.2D_*$ and $\delta_E>.0650334$. The old and redesigned starting metrics give separate refinement sequences.

[Immutable fit and audit program](https://github.com/Rogerhu12/math-research-public/blob/e1f45c2220014c91934e63ebc4e01354a78e2f27/.github/workflows/larger-6b811939-common-physical-initial-sphere.yml) · [Run 48904160858](https://github.com/Rogerhu12/math-research-public/actions/runs/48904160858) · [Base envelopes and tangent-ball transfer](R2195-a-continuous-nonlinear-ambient-correction-on-the-fixed-fourth-level-sphere.md). ZIP SHA-256 for the initial coefficients followed by audit sections 0 through 9:

```
591a18696902fb7e5eb36581a37ec2082cbebd515a4f49fdeb714a303e128c11
30256e64031213e43b56d81e152a27a317b8b0b7b733ba64f616e682fc6a0291
db942f5e0ec6a8eabb9d958dc9ae431cf2f3327045b8913ea067f339808a4da0
a92e998a776d4819e3655b488f344c997b60bbf2f1804c13e8a22ea9a772c718
47caa9b21f400d53700aca7965288be4651c95334ddb11c604aa1ea81295a877
0d90dde0e57878880abfd7fb568c68d655c4835340f7cfa818f5f7ca976d4e59
89d2f19ef09abd35a321cf3a16270ba4125e571b797d55ccbecb1219feadadca
076337643061143544a62bfa7be3e6a93293032bd7ec64b7a3c54bd781df0741
da5b0090468493b3ef88e5d83591f41f5db2b930d088b45002d2a37d32fc05ec
5d9048ad53ec271d416c04bb1611e81b5cd0e99feccf891e291d9f188a95cc45
38b3aa10fe580fb65de11056bc0118d3968d2d9cbe610309428f2787ab2dbb63
```
