# Two complete world collars reduce the wide annulus curvature and expose two moving contact pairs

Public run [47275076244](https://github.com/Rogerhu12/math-research-public/actions/runs/47275076244), job 144846753984, selected collar 2. On the independent ordinary fixed-world grid the maximum absolute principal curvature fell from the previous 15.57124 to **13.41060**. The mirror value at normalized meridian coordinate 0.993 fell from 14.79030 to **4.19764**. The new largest signed curvature is at $(x,\phi)=(0.94,0.174550)$, with radial, mixed and angular contributions $13.4014191,0.0090875,0.0000889$. The working curvature budget is 3.2658393. The fine ordinary material Gram error rose from 0.5084351 to 0.5432296, and the ordered angular error from 1.1000826 to 1.3313459.

The incoming world position `db76ea5bd2fb68af81f7aa94fdb028444c9a9b7c5fd61d446671ce434e8230f1` and material coordinates `aa4630ef63c65a2bc1ad88de2822fff996c160bf4acda6613e8c6ab24937a811` came from 47273577157. On both archived layouts the incoming fixed-world position and all five derivatives agreed exactly. The largest material two-jet replay difference was $1.10\,10^{-14}$. The present correction acts on the physical radius. The two material registers retain their global lower bounds $a_s>0.70951$, $\Phi_u>0.39787$, and $\eta_s|_\phi>0.22749$. The complete radius stays inside the centered ball of radius $6895011029504229/4503599627370496$. Each of the two nonnegative cubic tensor-product spline fields has 29 by 11 coefficients and vanishing end two-jets. For $y=r/r_{\rm ceil}$ the new ratio is $y[1+(1-y)h_+-h_-]$ with both fields in $[0,0.88]$. Its positivity and strict upper bound one follow from the convex bounds on the spline coefficients. The 10% metric-window excess at fixed labels remains 0.08323896 on the fine supplementary grid.

Each of four seed pairs was built from two physical meridian collars at 44 independently solved world azimuths per collar. Every one of the 352 sampled azimuthal generators closed and had positive height speed at its sampled sites. The selected pair used end ramps on $[0,0.13]$ and a quartic tangent on $[0.85,1]$. The generator's position, radius derivative and second derivative were projected into the bounded spline field. Each of the four seed projections and three subsequent signed-contact fits reached the 46-iteration limit. The three contact fits each used 49,506 rows and 638 columns. Their weighted residuals decreased from 5.7024 to 1.6420, 6.5704 to 1.3805, and 6.6887 to 2.1039. None of their 15 whole-field trials improved the selected score. The centered physical differential had relative error $2.23\,10^{-11}$.

The table takes the larger value over the two separate working and guard layouts in each column. The nonlinear alternatives and the returned world fields remain archived.

| Candidate | Largest world curvature | Material Gram | Ordered phase | Negative ball | Positive ball |
|---|---:|---:|---:|---:|---:|
| Incoming | 15.571237 | 0.509226 | 1.097019 | 0.101014 | 0.137585 |
| Collar 0 | 15.911221 | 0.546575 | 1.392720 | 0.102227 | 0.142170 |
| Collar 1 | 14.187374 | 0.573223 | 1.575815 | 0.095665 | 0.144115 |
| Collar 2 | 13.402404 | 0.544075 | 1.325980 | 0.100873 | 0.139595 |
| Collar 3 | 1396.340203 | 33.959582 | 143.557267 | 0.190733 | 0.293582 |
| Fit 0, 1 | 296.961037 | 3.282126 | 8.746635 | 0.126497 | 0.287166 |
| Fit 0, 0.64 | 190.429343 | 1.789622 | 3.857582 | 0.107936 | 0.290488 |
| Fit 0, 0.37 | 110.885091 | 0.923050 | 1.825466 | 0.098360 | 0.165082 |
| Fit 0, 0.19 | 58.023846 | 0.522359 | 1.224241 | 0.091664 | 0.151821 |
| Fit 0, 0.08 | 25.785863 | 0.534959 | 1.271786 | 0.093192 | 0.143306 |
| Fit 1, 1 | 291.149652 | 1.314362 | 9.981646 | 0.128482 | 0.301801 |
| Fit 1, 0.64 | 186.736461 | 0.722709 | 4.033994 | 0.099084 | 0.174537 |
| Fit 1, 0.37 | 108.761550 | 0.572677 | 1.860218 | 0.089680 | 0.160004 |
| Fit 1, 0.19 | 56.937273 | 0.518428 | 1.229813 | 0.087279 | 0.149605 |
| Fit 1, 0.08 | 25.329359 | 0.532723 | 1.247639 | 0.092908 | 0.142442 |
| Fit 2, 1 | 275.396979 | 3.761881 | 9.644762 | 0.111231 | 0.288652 |
| Fit 2, 0.64 | 176.988265 | 2.005389 | 4.268024 | 0.086057 | 0.294202 |
| Fit 2, 0.37 | 103.270068 | 1.021477 | 1.969208 | 0.079521 | 0.164166 |
| Fit 2, 0.19 | 54.166585 | 0.524168 | 1.229562 | 0.081167 | 0.151190 |
| Fit 2, 0.08 | 24.175413 | 0.535997 | 1.282716 | 0.092512 | 0.143196 |

The fine supplementary grid measured world curvature 13.4096511, Gram error 0.5441340 and ordered angular error 1.3403179. The negative normal ball penetrated by 0.1025784, with source $(0.2600,0.700832)$ and target $(0.620908,0.6300)$, chord 0.39775895. The positive ball penetrated by 0.1397523, with source $(0.9954,0)$ and target $(0.735098,0)$ on the reflected mirror, chord 0.31233830. Both pairs join points of the adjustable annulus. The alternate shape with the smallest summed working-ball penetrations was contact fit 2 at amplitude 0.19. Its working curvature reached 54.16659. The independently stored physical alternatives have SHA-256 `daf77a05654f3128fb355ddd614d94b2b2b7727bffaee89c20fa36fdc1a85148` for curvature and `e680eacac52ceabb472d8b51a37ba5a377cc7d3d308609c72d9a3ac3493e1692` for ball score.

The ordinary fine material grid measured maximum absolute curvature 13.04630, minimum area 0.3442924, positive transverse support 0.07394866 and sampled antipodal diameter 3.0489700. The largest seam difference against the raw stored input fields was $3.742\,10^{-5}$ in a second derivative. These finite metric, curvature and ball measurements leave the complete common metric and normal tube open.

The selected file has 8628 bytes and SHA-256 `ee24fe9b5d004523189e43f898fccef20be06129e88500357e2bd4ddb47dcbd2`. The two independent world/material map files have 2054933 and 4357960 bytes and SHA-256 `40a3234cc56bd704f5761c444f2fffcd44bf5c45bb2ef2daacb5b2baa5bc3863` and `ac4072d41bd08565f2133c59daa84bb79fcc8ab728288909c69d35efbe6897bb`. Artifact 15811894840 has 6,611,536 bytes and ZIP SHA-256 `1aa18204105e6659b84c6a1e8c6b9117dd6b0543f89d7b088f38c1d65bb0ecff`. The summary has 280220 bytes and SHA-256 `6484dfbaa185b0cef327b925f6a8324faabac08abda2e19265b0655bf453d866`. Scientific execution took 231457579954 ns internally and 232186545612 ns externally. No earlier fit, amplitude or boundary enclosure was repeated.
