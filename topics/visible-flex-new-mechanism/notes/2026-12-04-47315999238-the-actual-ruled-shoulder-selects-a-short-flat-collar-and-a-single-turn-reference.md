# A short physical ruled shoulder and a single-turn polar reference

On December 4, 2026, run [47315999238](https://github.com/Rogerhu12/math-research-public/actions/runs/47315999238), job 144983080156, attempt 1, selected a physical flat extension of length 0.008 and a new complete reference of total meridian length 0.96. The output contains both entire spatial rims in their original material angles. A spatial annulus between them is still required.

## The physical shoulder

The incoming rim came from the existing upright small-core registration and the sharp shoulder at physical length 0.24. Starting with the full shoulder rim, the run solved the negative-curvature taper on two levels, 1,536 angles with 12 radial steps and 3,072 angles with 30. The taper length was 1/4096. At its end the meridian slope was 0.0380527294896. The second level gave circumferential normal curvature between −3.391045 and −0.1960934 and ruling slope between −1.733972 and +1.733972.

The continuation used the spatial line through each attained point with tangent $T-\beta e$. It solved for the ruling parameter and the unwrapped inverse material angle and differentiated this one position for all six jets. On the sampled angle grid the minimum derivative of the map from ruling labels to material angle was 0.626703 at length 0.008, 0.0672965 at 0.02, −1.32840 at 0.05, −3.18308 at 0.09, −5.49146 at 0.14 and −8.70471 at 0.21. Length 0.02 missed the chosen 0.58 conditioning margin. The negative values at subsequent lengths exhibit a fold in the evaluated ruling map.

| At length 0.008 | Native material labels | Independently shifted labels |
| --- | ---: | ---: |
| Largest Gram component error | 9.14504e−6 | 8.51314e−6 |
| Largest absolute Gaussian curvature | 0.000233800 | 0.000154011 |
| Largest absolute principal curvature | 3.3897751 | 3.3897842 |
| Largest Euclidean radius | 1.138209 | 1.138199 |

The largest residual in the four angular connection equations at the end of the fine taper was 0.057853. Comparing the six spatial jets across the two resolutions at the start of the flat segment (zero ruling distance) gave 2.5407e-10, 2.7855e-6, 1.9492e-7, 7.4730e-3, 2.0487e-3, 1.5084e-4 in the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$. These measurements delimit the numerical accuracy of the left donor. Its metric residual already exceeds one part per million on both angle sets.

## The chosen radial reference

The input endpoints $(P,P_s,K)$ were $(0.819060593878,0.038044266930,-0.2116)$ and $(0.528945009662,-0.776919362627,1.4168)$. Each reference used the new negative taper, its actual flat length, a polynomial concave middle, and a final spherical collar of length 0.025. Two linear moments give the required terminal value and slope of $P$. The final two middle coefficients impose the spherical acceleration and its derivative. The unchanged upright receiving cap was placed at pole height 1.14.

| Total meridian length | Registered meridian chord and tangent excess | Upper estimate for absolute Gaussian curvature from the Bernstein coefficients |
| ---: | ---: | ---: |
| 0.84 | 0.0914648 | 2.902071 |
| 0.90 | 0.0314648 | 2.363229 |
| 0.96 | -0.0285352 | 2.273035 |
| 1.02 | -0.0885352 | 2.291322 |
| 1.10 | -0.1685352 | 2.354228 |
| 1.20 | -0.2685352 | 2.395244 |
| 1.30 | -0.3685352 | 2.495080 |
| 1.42 | -0.4885352 | 2.572643 |

The preferred admissible tested length was 0.96. Its middle acceleration coefficients were all nonpositive. Its sampled curvature ranged from −0.2116 to 1.6168362 and the largest numerical error in the three middle-to-sphere join conditions was 1.12e−16. The changing sign of $K$ occurs across the flat segment. The radius gives a new intrinsic design, distinct from the earlier changing-sign profile used for the small-core Gauss frame. The chord and tangent calculation is a finite endpoint screen. The eight new radial programs and two new taper developments are fully accounted for here.

## Reproduction

- Trigger `ad2b07e884b43e32967c5b42c564f7c25581660d`. Source blobs for the radial reference, physical taper and reader were `3fdbfbc7ee89c7db3be8e9359e6262f311c3b655`, `7d709bd9377466177f2bd040ea11ed368b35b911` and `cd66d15ad0ed5ba3b6a9ebe520c93543f783a327`. Configuration and workflow blobs were `821daaebd53e403a27b59ad45674a9e7df8c81d9` and `14a57962e42ce611942a5dbb293bcd6d40b6f52b`.
- Archive `15830998718` is 1,442,409 bytes with SHA-256 `d0f1d46d52799b50dbeda40c442f305a1d15437f5ee5186bcf8b396ba19188ad`. The shared rim file `resolved-ruled-shoulder-and-unaltered-positive-core-ports.npz` is 500,242 bytes, SHA-256 `a48c95ea6222b63bade6fe17029f032c77ecb7d61457b57c79a436a08845be64`.
- The selected reference `one-turn-reference-0.96.npz` is 1,933 bytes, SHA-256 `898100962c3508379ba76c659df400de3a5cc001826311ae97aeef087d9f4a03`. The fine taper file `taper-state-3072.npz` is 636,885 bytes, SHA-256 `2a882298f47903340a32ae30d026cebdaed9c213bd5b3fca552f24b6bf77e21a`. The summary is 16,060 bytes, SHA-256 `1b8778c43d5a3a90924a751d7ff1d6e0e0498ad9c0b8502a442fb89c6379265b`.
- The outer time including imports was 10,002,597,191 ns and contains 9,163,555,891 ns of scientific work. Previous Gauss-frame fits, characteristic rays and control programs were reused from their receipts with zero executions here. A directed error enclosure for the true shoulder, full spatial closure, and the required global normal tube remain open.
