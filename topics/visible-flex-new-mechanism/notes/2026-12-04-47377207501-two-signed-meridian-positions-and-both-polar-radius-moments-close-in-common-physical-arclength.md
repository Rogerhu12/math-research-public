# Co-designing the signed meridians and radius closes the registered endpoints

The two actual terminal positions, headings and meridian curvatures are those of the larger $R=1.17$, $d=0.37$ marked shoulder. The new calculation varies both meridian turn rates, their common physical length $L$, the polar height and the signed curvature distribution in the same variables. Eight starting configurations all yielded stored spatial functions. Two reached small residuals in all four position equations and both radius equations on an independent integral evaluation. None passed the full set of held checks.

## Definition and endpoint constraints

Write $x=\rho/L$. Two cubic splines $\nu_i=d\theta_i/dx$ give true unit-speed spatial meridians by integrating $L(\cos\theta_i,-\sin\theta_i)$ over $x$. Each has the specified terminal heading, terminal meridian curvature $n_i=\nu_i/L$, and $n_i'(0)=0$. The independent cubic spline $\omega$ has $\omega(0)=0$, $\omega_x(0)=1$, and the terminal value $P_j K_j/(L n_{0,j}n_{1,j})$. With $g=\omega\nu_0\nu_1$, the common radius is
$$
 P(x)=L\left[x-\int_0^x (x-t)g(t)\,dt\right],\qquad
 P_\rho(x)=1-\int_0^xg(t)\,dt .
$$
The two transverse curvatures follow from $\ell_i=\omega\nu_{1-i}/P$, with their regular limits at the pole. Where $K>0$ the two meridian curvatures must have the same sign throughout that latitude. The numerical proposal penalized the product of the negative parts of $\omega$ and $n_0n_1$. A small residual for that product does not enforce the pointwise branch condition.

The independent centered finite difference for the common spatial and metric parameter direction gave maximum differences of $4.75\,10^{-9}$ for the six terminal rows and $6.98\,10^{-9}$ for the initial constraint rows. All accepted and rejected refinement directions, source parameter vectors and actual terminal parameters were saved.

## Working and independent reads

| Start | $L$ | $H$ | Maximum of six terminal residuals | $r\max|\kappa|-1$ on the two mirrors | Fourth quarter excess |
|---:|---:|---:|---:|---:|---:|
| 0 | 2.08252900 | 1.34309179 | 3.813e-5 | 2.769e-4 | 0.850889 |
| 1 | 2.16432864 | 1.37863262 | 5.207e-9 | 4.931e-9 | 0.278974 |
| 2 | 2.09316891 | 1.43543054 | 8.950e-13 | 5.692e-9 | 0.958797 |
| 3 | 2.17378084 | 1.56185773 | 1.617e-6 | 8.475e-6 | 0.822430 |
| 4 | 2.08136667 | 1.22261614 | 8.603e-6 | 1.073e-5 | 0.434597 |
| 5 | 2.08027648 | 1.36210224 | 5.126e-6 | 1.599e-5 | 0.852599 |
| 6 | 2.14369705 | 1.37300132 | 4.581e-8 | 1.522e-6 | 0.492818 |
| 7 | 2.02784085 | 1.14812896 | 9.449e-5 | 2.280e-3 | 0.768244 |

These rows use the final preliminary working grid before the physical refinement stage. Three candidates were independently read on 417 shifted interior radial stations, together with both ends. Their stored functions and merits differ.

| Held candidate | Radius budget | Maximum terminal residual | Relative shape excess | Four quarter excesses | Inward / outward sampled ball penetration |
|---|---:|---:|---:|---|---|
| 1 | 0.339 | $5.21\,10^{-9}$ | 0.00228136 | $(-0.081843,0.260648,0.247289,0.278968)$ | $5.69\,10^{-12}$ / $-2.28\,10^{-7}$ |
| 2 | 0.336 | $8.95\,10^{-13}$ | 0.0728261 | $(-0.081985,0.815986,0.767503,0.961039)$ | $5.29\,10^{-12}$ / $-2.55\,10^{-11}$ |
| 7 | 0.336 | 0.027648 | 0.097982 | $(-0.097055,0.420081,0.434832,0.592676)$ | 0.003014 / 0.003014 |

For held candidate 1, $L=2.1643286392224073$ and $H=1.3786326170065393$. The four Cartesian endpoint equations have maximum residual $1.35\,10^{-10}$. Its worst sampled radius divided by $r$ is $4.999994557$. It has $K\in[-5.51821,3.66897]$ on the held grid and peak quarter-frame defects near $\rho=1.21$ to $1.25$. On stations with $K>10^{-9}$, the maximal value of $[-n_0n_1]_+$ is $2.01317$ for candidate 1, $2.35447$ for candidate 2 and $0.56680$ for candidate 7. This detects a sign incompatibility, not the magnitude of positive Gaussian curvature on the incompatible stations. The full angle-dependent surface has yet to be constructed.

The signed ball penetrations use both spatial meridians, both reflected hemispheres and the sampled arrays from nine original hard stations. A negative value is clearance in that finite set. Curvature and quarter-frame targets are reported separately. In particular a centered spin or shape budget derived under $|K|\le1/r^2$ needs that hypothesis checked before treating a positive excess as a proof about another object.

## Receipt and restart

Run [47377207501, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47377207501), job `145195369143`, used main trigger `50d7063e1b3265b07bc5dc227c785530d52296fd`. The joint operator, entry, configuration and workflow are `e9f109046807d628b7c66ff80af606bfaba51208`, `b7dd50830bec4839fdf2645e7d6c61d9e6aee1eb`, `1dfa4ccb5fa2f93aa220cde13c9dabe1810f7516` and `3d8fe8430469106416c6fc04635032c7469e7511`. The parent signed-frame operator is `849f260a5b94a47324cf40f2ad6d382f15be2702`. The contained runtime was 6918376867 ns and the outer runtime including import was 7305717521 ns. The 47925-byte summary has SHA-256 `fbd991a9388c01b1481a5915f3b38c907938bd5567d594e4b4d0ba899678bcc7`. Artifact `15862355818` has 413391 bytes and SHA-256 `e97b42045dd980923545374e4ebfbb22622fe8b982beaf7c894a2a0083925b82`.

| Archive entry | Bytes | SHA-256 |
|---|---:|---|
| `new-joint-signed-physical-pair-01-held.npz` | 66032 | `11a24a67eb5e24b07a4d9750f861838e027947b5954703d4dece6c27c8ee8571` |
| `new-joint-signed-physical-pair-02-held.npz` | 65690 | `71e88e1d82469eeaf41f199671ce795d365fa67a323dafcd945be129d5f93a51` |
| `new-joint-signed-physical-pair-07-held.npz` | 66155 | `1efb2843601b0688f7b1f4347e618c1e994ba91ff87179ca6e9a5b2e1d7ec8df` |
