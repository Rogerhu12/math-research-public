# The two fixed wide mirrors exclude every positive middle radius

**Proved exclusion for the two registered physical curves.** Keep both spatial mirror meridians from run 47233858372, their prescribed spatially reflected copies, their common physical arclength and the radius and slope prescribed at both hard ends. There is no positive $C^2$ function $p(s)$ for which these meridians bound the quarter of a thick rotational-metric sphere required by R938. The calculation used the necessary normal radius $r=0.305335557$ forced by their own diameter. The contradiction already occurs with the unsigned relative frame rotation and the ordinary regular-pole condition on the full latitude. It does not require the two Cartesian mirrors to continue to the pole to fix a *quarter*-lift sign.

Write $L=7209647612822397/4503599627370496$ and $s_*=69L/512$. The final certificate localizes every putative $p''$ to one outward rational interval on each of 512 arclength cells. For $w(s)=s_*-s$, the value of $\int_0^L w p''\,ds$ forced by the two ends exceeds its **greatest** possible value on these acceleration intervals by at least
$$
 \frac{13822362749330474441633912854247442817585556050903}
 {748288838313422294120286634350736906063837462003712}
 >0.01847196168.
$$
The fixed end derivatives give $\int_0^L p''=v_1-v_0$ and $\int_0^L s p''=Lv_1-p_1+p_0$. The reported lower excess therefore rules out every such profile, independently of a spline basis, optimization result or choice of off-axis bridge. The difference between the required value and the interval can equivalently be read using the opposite weight and its lower support.

| Boundary datum | Exact value in the registered hypothesis |
| --- | --- |
| $p(0)$ | $2309452807480127/2251799813685248$ |
| $p'(0)$ | $6039111988660587/36028797018963968$ |
| $p(L)$ | $4252842539486373/9007199254740992$ |
| $p'(L)$ | $-4164626015559657/4503599627370496$ |

The proof uses whole cells of the two frozen cubic turning functions. The 513 saved position boxes were enlarged to cover the interposed arcs using unit speed. Exact integration of the turning splines supplies both frame angles throughout the cells. At positive curvature the two principal values have a common sign along a latitude. The two-column matrix, the relative rotation and the chord predicted from both prescribed physical frames restrict the possible positive curvature. The full-latitude odd-spin test uses the regular pole of the sphere. The curvature disk for a larger admissible positive $K$ is contained in the disk tested at smaller $K$. At every curvature sign the second matrix column supplies
$$
 p''\ \geq\ (4B/\pi)\left|\Delta T-(p'/p)\Delta Q\right|-B^2p,
 \qquad B=1000000000/305335557.
$$
Integration in both radial directions and the same two end moments tighten the interior $p,p'$ intervals. The terminal support calculation takes the exact maximum or minimum of the affine weight times each independently enclosed acceleration interval.

| Completed pass | Range enclosing the radius | Range enclosing its slope | Cells excluding $K>0$ | Greatest signed moment excess |
| ---: | --- | --- | ---: | ---: |
| 1 | 0.47215898 to 1.57232031 | −2.72431833 to 1.51508091 | 227 | −0.16728860 at 159/512 |
| 2 | 0.47215898 to 1.38493201 | −1.30036020 to 0.85393063 | 227 | +0.01847196 at 69/512 |

The earlier run 47245300808 excluded the particular radius with SHA-256 `fd36893fbaa6747f800d323d0ae85a16894c828bbdcc2886b2135a4bd3bcdb56` by four independent registered tests. That curve is used here only to authenticate the original meridians and hard end data. The new exclusion permits arbitrary positive $C^2$ middle radii. The stated fixed physical pair with those prescribed reflected copies, its material registration, its meridian length and the four boundary data specify the class. Changing the meridian geometry, length or boundary data produces another problem. This certificate establishes no quantitative finite relative-Gram threshold for nearby curves.

## Reproducibility

The investigation used public [run 47248974859, job 144759452106](https://github.com/Rogerhu12/math-research-public/actions/runs/47248974859/job/144759452106), main commit `f2fcad5dc2c011a271df180b1969f47b796539b1`. The entry blob was `9942b4e9f3e5cd41e7d27bb94a2e1372a9f6ea8a`, the interval core `5a9bab7d950a48e19ec6764c8fc136dce05e5a56`, the configuration `8c57d3e31e983d09585443d80c28081ffc84925b`, and the workflow `100911024ec5c33c23270ba75939c56288b04d16`. The configuration SHA-256 was `8cdde3c0ca12d4230ec769063ef34dde31729cca9f869448e712837936235b5f`.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| Two saved physical meridians | 1,236,832 | `d6c2817a1d7c41c81aac5d0a5c26a9e7be69fc10a89769e9fad8076b8f392049` |
| Previous exclusion summary | 7,169 | `d5e1af7732414ba811965871261ada3897bc4cdfc643a0afa6ccda67816b660b` |
| Final 512 whole-cell enclosures | 259,984 | `8cade56c090d4ec71ba581fcd5a8a42f80657b1cc298d9e7aba29923e1abb635` |
| New summary | 2,769 | `cbf632c838b5bd67e6d5850c1dfa64d07d068cd0f2f1f6239fe80736d1e5e9a4` |
| Artifact 15796915338 | 69,233 | `0c85d7c0a71e456d62b2f246d2feec4690389aab576a65e9bf0d15f8fec4fe40` |

The outer scientific command took 4,475,666,930 ns, including 4,149,075,064 ns inside the reader. It performed zero radius optimizations, repeated normal-ball comparisons, mirror-position integrations or prior direction fits. The stronger signed-quarter variant stopped before its first pass because the ordinary version had already furnished the rational contradiction.
