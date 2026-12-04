# Access to opposite rims excludes every rotational reference for the saved wide area root

Public [run 47317523855](https://github.com/Rogerhu12/math-research-public/actions/runs/47317523855) and [job 144988249779](https://github.com/Rogerhu12/math-research-public/actions/runs/47317523855/job/144988249779) completed both directed world-distance calculations before the Cauchy resolution check stopped the job. The object here is the finite Cartesian annulus `fef81fcb8ce30d443b46cafaecb8d7d54dde1798212f589099939c67b051b630`. For any rotational annulus metric and any diffeomorphism mapping its two end circles onto the corresponding ends of this fixed surface, the relative metric error must exceed **0.08777755**. The result permits arbitrary angular registrations on each boundary and an arbitrary positive proper length. It uses no reach hypothesis.

For a target $ds^2+p(s)^2d\theta^2$ with $0\le s\le L$, each boundary point lies at intrinsic distance $L$ from the opposite circle. A radial curve realizes $L$ and every crossing costs at least $L$. The [previous spatial path](2026-12-04-47314790957-the-free-end-shortcut-on-the-wide-area-root-and-nine-physical-shoulder-steps.md) provided an upper length $U=1.3632275553591584$ on an actual crossing of the fixed annulus. Conversely, to reach the opposite rim from a prescribed boundary point, every continuous curve in the annulus must cross the intervening closed native latitudes in increasing order at some sequence of times. The sum of the Euclidean chords between those crossings lower bounds the physical path length.

Both directions used eleven interior native latitudes between the hard rims. The Cartesian Fourier data are read at true defining knots. Bounds on the entire angular cells use the exact stored dyadic coefficients, directed trigonometric endpoint arithmetic and an angular Taylor remainder. Folding the horizontal coordinates by absolute values cannot increase a chord; any angular parity remainder is included in the resulting boxes. At each intermediate circle the calculation minimizes the sum of lower distances between all candidate boxes, then maximizes over source boxes on one boundary. Nonmonotone physical paths are included by the first-crossing argument. The material knot coordinates were 0, 0.06026312439675546, 0.11845796590009672, 0.1928936436551661, 0.28040170557631483, 0.3772572564296004, 0.4793375128755933, 0.5618463156346737, 0.6623497346023417, 0.7734740790612133, 0.8535533905932737, 0.9295269771849426, 1.

| Cells per quarter | Lower distance for a point on the left | Lower distance for a point on the right | Relative error lower bound for every rotational target |
|---:|---:|---:|---:|
| 384 | 1.4876713148351477 | 1.4550143358329388 | 0.08713539333164183 |
| 1024 | 1.488634316939683 | 1.4577957334918048 | 0.08777755618077149 |

Let $H$ denote the greater certified lower distance in a row. If $(1-\epsilon)g\le I\le(1+\epsilon)g$, then $H\le\sqrt{1+\epsilon}\,L$ and $\sqrt{1-\epsilon}\,L\le U$. Elimination of $L$ gives $\epsilon\ge(H^2-U^2)/(H^2+U^2)$. The fine result was rounded down from the exact rational number
\[
\frac{7253856988230793848010723375917}{82639085705370994751736574462325}.
\]
For the specific fixed reference `a6fae966` the earlier known value of $L$ already implies the larger lower bound 0.15472. The new bound applies even after changing that reference.

The first Cauchy resolution was configured with 512 angular nodes. The source checked the actual retained mode count and stopped before constructing the initial field. No new Cauchy evolution, clamped negative band, complete spatial candidate or post-Cauchy held grid was computed in this run. The successor restores the two interval distance calculations from the artifact and sets both angular resolutions from the actual Fourier bandwidth.

Trigger `faac8e06fd105b8831947b7ea4ff81bfbfd31a51` used configuration SHA-256 `30b96d673c3878532fafb555169b3dc1fddb5826a57bc7916fb3947b86723d0b`. The saved partial summary has 3443 bytes and SHA-256 `5c5da98f4a69bbc77c3974f9f5ef1ca0b932b5dde3053cfde44c83f0db3a9928`. Artifact 15832505045 has 3225 bytes and SHA-256 `217e59ae58c7f8fc9794810f6a480de688d0a2697ac48f5a271f40ea112cb9f6`. The scientific stage used 2103332670 ns within 2870590375 ns measured outside it.
