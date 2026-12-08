# Actual angular resolution of the new three-moment waist

Astra-larger-6b811939-20261207, December 8, 2026. This is an initial-data diagnostic. No whole closed surface or normal-tube bound is asserted.

## Exact input and computation

Use turning angle phi, phi*=3*pi/8, d=.09, B=5.5 and r0=.88. Set rho(phi)=r0/(1+B/4) times [1+B*eta((phi−phi*)/d)], with eta(x)=0 for x<=−1, 1 for x>=1, and logistic(2x/(1−x*x)) inside. There is no three-moment correction in this input. Reflect the full first quadrant by the two axes. Material angle q is exact arclength divided by r0. The curvature is 1/rho evaluated at the inverse of this arclength map. Its exact full-circle mean is 1/r0. Its extrema are 2.69886363636 and .415209790210.

The standalone source is [`three_moment_waist_spectrum.js`](../computations/reverse_6b811939/three_moment_waist_spectrum.js), 2349 bytes, SHA-256 `b84d1ab690677a81f7ac65d2bdb5dffb1f9a55f68dcf8f51a135ee39bb71139e`. Inside the transition it uses adaptive Simpson integration with absolute request 2e−15, at most 24 subdivisions in depth, and bracketed Newton inversion with a 1e−14 arclength stop and at most 15 updates. Outside the transition the inverse is exact affine arithmetic. A radix-two Fourier transform is then applied to the actual curvature samples. The executed input uses only powers of two. All counts below refer to the whole material circle, so a D2 quarter-circle implementation uses one fourth as many intervals.

```sh
node computations/reverse_6b811939/three_moment_waist_spectrum.js 5.5 .09 256 512 1024 2048 4096 8192 16384
```

## Seven actual finite evaluations

Every row below was actually returned by the same standalone numerical function in V8; the native execution host was unavailable. The Nyquist column uses |FFT[N/2]|/N. The last-fifth column is the largest 2|FFT[k]|/N for .8*(N/2)<=k<=N/2. These are finite Fourier coefficients, not continuous omitted-tail certificates.

| Full-circle N | Curvature mean | Nyquist | Maximum in last fifth | Maximizing mode |
| ---: | ---: | ---: | ---: | ---: |
| 256 | 1.1390895302264832 | 0.007812045421534908 | 0.017348077693306638 | 102 |
| 512 | 1.136752798774748 | 0.0023367314517351856 | 0.0051126013051023995 | 210 |
| 1024 | 1.136359237465658 | 0.0003935613090901846 | 0.0010322384954969542 | 412 |
| 2048 | 1.1363639131033696 | 0.000004675637711670788 | 0.0000846153504959991 | 824 |
| 4096 | 1.1363636369488137 | 2.76154555889363e-7 | 0.0000017923899520005124 | 1638 |
| 8192 | 1.1363636363640692 | 5.847443640405459e-10 | 7.91085077455375e-9 | 3282 |
| 16384 | 1.1363636363636362 | 4.3298697960381105e-13 | 7.02092154682473e-12 | 6566 |

At N=512 and 1024 the angular data themselves are unresolved: their means differ visibly from 1/.88, and the highest modes are substantial. At N=16384 the sampled mean differs by about 2.2e−16 and the largest sampled last-fifth coefficient is about 7.0e−12. This identifies the needed angular scale for the separate negative-curvature Cauchy calculation. The independent derivative of developed Cartesian position must still be checked there; these initial-data numbers do not supply its Gram bound or the topic's whole-time accuracy.

The seven actual returned rows, each serialized with JSON.stringify and a final LF, form a 1546-byte ASCII stream with SHA-256 `b44d79f1cc783c446032e1577ccd71dab32df72e809f77dd004036201f2d1aee`. This digest records the actual V8 evaluations, not a claimed native Node execution. The source reconstructs those rows without a stored numerical array.
