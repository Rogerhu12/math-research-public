# R2172. A strictly elliptic central disk and a strictly hyperbolic point on each fixed physical polar cap

**Proved for the exact R2151 initial metric.** On each material cap $K>1.59\,10^{-6}$ throughout the complete closed disk $0\le r/R\le5/16$. At $r/R=13/16,\ q=\pi/4$,
$$
 -.025189895782750<K<-.025189895782748 .
$$
The pole has $.154092446549969<K<.154092446549971$. The rim has $K>.6677$ at $q=0$ and $K>1.0410$ at $q=\pi/2$. In particular each quadrant has an interior saddle point, separated from the pole by a concentric disk of provably positive curvature. A distinct negative component in each quadrant is suggested by the sampled map; its entire boundary is not certified here. The result concerns the fixed initial material metric used in the R2151 refinement.

The physical disk is the native dyadic polar quintic table at initial time together with the specified initial redesign. The shoulder endpoint amendment of R2151 leaves the complete disk unchanged. Reconstruct the native degree-five Hermite polynomial from its two endpoint positions, slopes and second derivatives on each radius interval. Contract the stored first-group binary64 projection matrices with the stored initial word by exact rational products. Expand each polar correction $y^m P_j^{(0,m)}(2y^2-1)$ using
$$
 y^m\sum_{k=0}^j {j\choose k}{j+m\choose j-k}(y^2-1)^{j-k} y^{2k}.
$$
These two pieces supply the actual finite harmonics of the fixed initial map. Treat each binary input as its exact dyadic value. [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md)

Work with the two first derivative rows $F_r,F_q/r$ and the three second derivative rows of the flat polar plane
$$
 F_{rr},\qquad F_{rq}/r-F_q/r^2,\qquad F_{qq}/r^2+F_r/r .
$$
In the first native strip divide algebraically in the radial monomials before interval evaluation. For a harmonic coefficient $p(r)$ the magnitudes required before its trigonometric factor or its angular derivative are $p',p/r,p'',(p'-p/r)/r,(p'-m^2p/r)/r$. The constant angular harmonic has zero angular derivative. All discarded constant or linear terms at a division are tested for exact vanishing. On the other native strips, shift the combined radial polynomial to the native midpoint before bounding on a smaller interval. With $N=F_r\times(F_q/r)$, and $(l,m_1,n)$ the dots of $N$ with the three second derivative rows, evaluate
$$
 K=(ln-m_1^2)/|N|^4 .
$$
The removable polar limit is included. Trigonometric ranges, jet contractions, divisions and signs are enclosed with Arb at 256 bits.

The [directed checker](https://github.com/Rogerhu12/math-research-public/blob/1bbbe5af9ae285b33c40584de01d527d8857c021/.github/workflows/larger-6b811939-osc-frozen-metric.yml) starts each native strip with 32 longitude intervals in the first quadrant and subdivides uncertain rectangles alternately in angle and native radius. All 9,767 terminal rectangles of the central closed disk certified $K>0$; their smallest lower bound exceeded $1.5930\,10^{-6}$. Reflection accounts for the other quadrants and hemisphere. At the signed interior mark the interval radius was below $5.4\,10^{-68}$. A separate $385\times257$ ordinary grid on the quadrant found one connected negative pixel component with $0.42708<r/R<0.88803$ and $.18749<q/\pi<.30860$; the grid alone does not exclude other components. The JSON and numeric grid are in output artifact 16593295086, ZIP SHA-256 716bcb6a207e61de40cb22a36b9bbd965001ac7f7fab92b1711b43a6a2efc2a8, job 150447613395. [Run 48917365226](https://github.com/Rogerhu12/math-research-public/actions/runs/48917365226)
