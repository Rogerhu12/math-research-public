# The cylindrical bridge has a certified material chart and misses the metric and curvature budgets

Run `47264826429`, job `144812786077`, trigger `23080b3fccb9db1b39394b3e3906cac2ede1961c` returned one embedded annulus with both finite hard rims and released mirror curves. The directed proof covers the full material domain. Two independent Cartesian reads locate the largest sampled curvature in the last 1.1% of the bridge. The largest curvature across the separate optimization guard was 116.64479.

## Surface and continuous bounds

The three clamped fields are the azimuth correction, orbit height $\eta=zR^{-0.23}$ at fixed azimuth, and $\log(M(\eta)-\log R)$, where $M$ is the log horizontal radius at the enclosing sphere. Both end triples come from the same finite Cartesian Fourier positions and their two radial traces. The left raw angular second derivative differs from the derivative of the chosen traces by up to $3.742\times10^{-5}$. The comparison with the underlying smooth donors remains open.

The first knot layout passed with 1,536 directed cells per quadrant and 144 retained modes in the point enclosures, with the remaining modes bounded. At the initial state, the derivative of material azimuth exceeds .546069 and the physical-height derivative at fixed azimuth exceeds .656200. The hard log-radius gap exceeds .0100868. At the selected state the two derivative bounds exceed .336442 and .00322218. The log horizontal radius exceeds −2083.629 and the log area density exceeds −4653.770. The strictly increasing angular and height maps give global injectivity of this annulus. Its exact enclosing radius is $6895011029504229/4503599627370496$. The inverse design radius is 3.26583932070542. The parked shoulder has a sampled focal-curvature witness of 3.26243751960745.

The original integral radius from register `6c0c6be9149ac10b0fda50b9c0c0894b831c16995907d88dbe0519371a6ac954` supplies the reference, with meridian length 1.55708542935718. The upper pole height is 1.46653450308495. The older independent quintic differs from the integral reference by up to .000001444, .00003381 and .017640 in its value and first two physical derivatives, respectively. The integral reference gave sampled intrinsic curvature from −4.773584 to 2.493296. The preserved radius and poles alone do not supply a normal tube for the assembled sphere.

## New directions and held Cartesian reads

Each of four new directions used 8,719 residual rows and 84 interior coefficients. The largest relative discrepancy in the centered Cartesian derivative check was $3.96\times10^{-9}$. The table gives all 16 fractions. A dash indicates that the directed lower bound on height speed fell below zero before a nonlinear geometry read. The numerical entries are the actual two-layout costs.

| Direction | Full step | .50 | .22 | .07 | Selected |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | — | 5.57218346 | 5.59522477 | 5.60107109 | .50 |
| 2 | — | — | 5.56084440 | 5.57264034 | .22 |
| 3 | — | — | 5.54362655 | 5.55529823 | .22 |
| 4 | — | — | — | — | 0 |

Seven trials received both nonlinear geometry reads. The other nine received a directed-domain check. In the last stage the height-speed lower bounds were −.61537, −.30608, −.13287 and −.04008. These bounds concern the sufficient coefficient estimate. No previous curve master, curve trial or Cartesian shape trial was repeated.

| Independent physical read | First layout | Second layout |
| --- | ---: | ---: |
| Maximum relative Gram error | 1.193153615 | 1.195320297 |
| Maximum absolute principal curvature | 86.673272 | 99.084031 |
| Peak in (normalized meridian, original angle) | (.99506118, 0) | (.98915453, .08155114) |
| Maximum ordered phase error | 5.41304294 | 5.42102991 |
| Minimum area density | .26077108 | .26044090 |
| Minimum transverse support at the inner parallel | .07394866 | .07394866 |
| Minimum height speed at fixed azimuth | .55721390 | .55644451 |
| Sample penetration of negative-radius normal ball | .04694955 | .04710028 |
| Sample penetration of positive-radius normal ball | .17467092 | .17472917 |

The antipodal point pair gives sampled diameter 3.03491518. The two actual mirror curves move by up to .2258333 and .1110240 from the former Bézier positions. On the second layout their lengths are 1.43438581 and 1.55194614. The normalized frame test against the fixed radius gives a positive-branch four-column excess of −.15860597, a positive-branch spin excess of .01365993 and a transverse-curvature excess of .6399588. These tests use measured normalized directions on a surface whose Gram tensor differs from the prescribed one. The actual Cartesian curvatures and normal-ball penetrations already exceed the design limits.

## Returned objects

| Member | Bytes | SHA-256 |
| --- | ---: | --- |
| `registered-cylindrical-boundaries-and-original-spectrum.npz` | 69443 | `a01768ffbbd5f55f910788fc5ebc0cf820b7c883942055a3c2a7c5a73e0814ca` |
| `actual-cylindrical-controls.npz` | 27747 | `bc9aafba2cd3329a4fbcd50574bef2e62e20650e6d5c1a884d1d327523508d93` |
| `independent-registered-cylindrical-map-0.npz` | 808532 | `47ab8772d5fd83fcc6b6100e2acb7e0d3571bcbae334023e5a2c8c479873a7a2` |
| `independent-registered-cylindrical-map-1.npz` | 1741156 | `38a4b772b998513c9289d54887c884ba11110bddf65b33e88e53ff8c8c3c3aeb` |
| `summary.json` | 22176 | `b375a5e481f5009c5f9ee6daf9afbaf3c1364cef153ccc85231a5f4121c30df8` |

Artifact `15808287275` has 2,659,836 bytes and SHA-256 `fe72eadc184edb934442e972f3e47cb040cc5b7b06fdaf2f9733a1c1ca2688f0`. The outer timed command took 21,961,345,633 ns including 21,178,420,299 ns inside the scientific entry point.
