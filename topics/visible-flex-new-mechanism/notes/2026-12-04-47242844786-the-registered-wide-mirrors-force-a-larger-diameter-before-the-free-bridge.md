# The registered wide mirrors force a larger diameter before the free bridge

**The two fixed meridians and their registered symmetric copies force $D\ge3.05335557$.** A sphere retaining them must therefore have reach at least $.305335557$ to meet the one-tenth rule. The last diameter certificate $D\le3.05038116$ belonged to a different whole position. Any origin-radius compression imposing that smaller diameter must change at least one of the new meridian points. The separate $.30505$ test in this run is slightly weaker than the necessary radius. [Official run 47242844786, job 144737625109](https://github.com/Rogerhu12/math-research-public/actions/runs/47242844786/job/144737625109)

The meridians are the two unit-speed turning integrals at the returned quarter-turned disk placement. The target is the original certified shared radius, member `hard-radius-at-the-original-two-turning-curves.npz`, 228,745 bytes, SHA-256 `fd36893fbaa6747f800d323d0ae85a16894c828bbdcc2886b2135a4bd3bcdb56`. With the full reflected geometry, each retained meridian point has its opposite in the same sphere. Twice the greatest certified station norm gave the exact diameter lower bound $225297875582442926415/73786976294838206464$. The two poles alone give $D>2.81997853$. The two registered finite shoulder and disk rims give smaller actual opposite-point chords, so the radius calculated with those rims equals the meridian-and-pole radius.

Each of 512 equal radial cells was split into two physical midpoint integrations. Both meridians' 513 positions, signed normals, componentwise error boxes, and the corresponding exact $p,p',p''$ were saved before either hard rim was evaluated. The stopped run 47241528362 had computed a coarser enclosure on these stations but had saved neither the curves nor a pair decision. The recovery used the tighter quadrature and evaluated 96 points on each of the two registered finite Fourier rims by direct real Fourier sums over reduced-angle unit roots. It repeated no Cauchy solve, mirror or radius fit, and built no new free surface. There were **514 new numerical direction/split searches** for the latitude tangent test, one at each of 257 stations for each of the two distinct radii. Each proposed separator was then enclosed outward.

| Largest lower bound for the indicated obstruction | Necessary $r=.305335557$ | Historical $r=.30505$ |
| --- | ---: | ---: |
| Ordered frozen-axis to frozen-axis ball penetration numerator | $-2.377343\cdot10^{-6}$ | $-2.384271\cdot10^{-6}$ |
| Ordered axis/rim or pole comparisons | $-1.834189\cdot10^{-23}$ | $-1.834189\cdot10^{-23}$ |
| Conditional retained-donor ball, position/normal component radii $10^{-5},10^{-3}$ | $-3.539584\cdot10^{-10}$ | $-3.539584\cdot10^{-10}$ |
| Quarter-latitude endpoint-turn excess | $-.01560635$ | $-.01570978$ |
| Integrated transverse-shape excess, including a projected-normal bound | $-.08659279$ | $-.09132114$ |

The axis pair with the largest certified lower numerator was the second meridian at indices 280 and 281. The leading rim comparison was its initial point against the shoulder rim at angular index 24. Both turning probes peaked at the initial station. The largest transverse-frame lower bounds were at index 212, material fraction $.4140625$. At the necessary radius the unprojected bound there was $-.18330441$, and the upper bound on the average absolute normal projection was $.93640104$. A strictly positive lower bound would have excluded the stated retained data. None was found by these selected pairs and directions. No continuum tube or exact isometry follows from these negative lower bounds.

The signed-ball numerator was $2r|N_x\cdot(y-x)|-|y-x|^2$. The finite Fourier hard rims have their own rigorous normal enclosures. The separate retained donor interior values use the component boxes stated in the table. The all-latitude input and proof of the transverse criterion are in [the two-frame integral](../results/a-mixed-curvature-integral-compares-the-two-fixed-spatial-frames-on-a-whole-material-latitude.md). The full two-column operator and the lifted frame period were not computed by this run.

The run completed at source head `fb691bb78269f4a2f59fd806928af4a71647ebad`. Its kernel blob is `535584ab6f21b1a6e419a2c1a66ac0223b5aa4cc` and its entry blob is `67bc27409d3f42e87ff326dd3cdbf26da8038fc8`. Configuration SHA-256 is `933abc68ec5e190af4aa5d0054c219eb3ebe9a07d2db269d8ae35ce4d9236527`. The outer 7,637,018,289 ns includes the inner 6,892,425,407 ns. [Artifact 15792116255](https://github.com/Rogerhu12/math-research-public/actions/runs/47242844786/artifacts/15792116255) has 406,324 ZIP bytes, SHA-256 `326e65b44093cd17cfb5fc658ead1af542ebd2d6a7a2ded411ea7b6aebb01d34`. The summary has 13,330 bytes, SHA-256 `0ad53a56fd89067af680be0abda4072129b9fa92a2073798ddb153835e3ea020`.

| Archive member | Bytes | SHA-256 |
| --- | ---: | --- |
| `directed-fixed-mirror-and-radius-boxes.json` | 1236832 | `d6c2817a1d7c41c81aac5d0a5c26a9e7be69fc10a89769e9fad8076b8f392049` |
| `early-mirror-and-pole-balls.json` | 24881 | `703f3afc091d9d0f7b47deb51445be424c37621783f6ca624af0d805167ec94b` |
| `rim-normal-boxes-1.json` | 69729 | `e3b0bf32a3eb11efc3ab8e48f994ee11586944d58da7e61005ebeb19ee417863` |
| `rim-normal-boxes-2.json` | 69917 | `6e5339c8a820d11f4460da96ba9b8f56b486d793908d48fafe60e369b7d166f0` |
| `fixed-both-sided-ball-witnesses.json` | 33353 | `e05efa06327020d30abbe1a6b018ca9dc0759b2fba7fa33f7ffbe09bb042d80d` |
| `fixed-latitude-turn-witnesses-0.json` | 92987 | `ff1bd0aa6352190a1d6da643df07d2cbe9ee6f472b9b30b967cc53bafe7bbf35` |
| `fixed-latitude-turn-witnesses-1.json` | 92987 | `1557520e83589fca63222ba5f627143646fd5f8bdcfa5027825fe0ac66a70836` |
| `conditional-donor-witnesses.json` | 8125 | `145fbed1e0d8a397bbd529dfb72514db59a4d1b5b49932ec6f526892df9e4dc6` |
