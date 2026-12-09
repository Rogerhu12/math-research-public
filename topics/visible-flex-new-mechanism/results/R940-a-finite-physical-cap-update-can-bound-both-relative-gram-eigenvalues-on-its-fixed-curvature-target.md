# Finite complete tangent updates on one clamped shoulder cap

Fix the marked comparison metric and its material chart. At a material point let $E=H^{-1/2}DF$ in a physical orthonormal frame and let $Z=H^{-1/2}D(\delta F)$, with the square-root on the material index. The three-by-two convention is its transpose. Both entries of the complete Gram tensor and its mixed entry enter through the symmetric matrices

$$M=EE^T,\qquad B=EZ^T+ZE^T.$$

For one physical update introduce $v,w,z$ with $vw\ge1$, $v,w>0$, $z\ge\|Z\|_F^2$, and impose

$$M+B-wI\succeq0,\qquad vI-M-B-zI\succeq0.$$

Then every generalized eigenvalue of the true updated metric lies in $[w,v]\subseteq[1/v,v]$. Indeed the exact remaining term is $ZZ^T$ and $0\preceq ZZ^T\preceq zI$. This supplies a finite upper and lower spectral check even at a repeated eigenvalue. Each symmetric two-by-two condition is one three-dimensional Lorentz cone. The auxiliary scalar bounds are $\|(2\operatorname{vec}Z,z-1)\|\le z+1$ and $\|(2,v-w)\|\le v+w$. At the unchanged world field one can choose $z=0$, and a trial may be tested directly on every retained site. The cones do not certify the continuum between those sites. Avoid replacing the last nonnegative term by its absolute first-order derivative on each singular eigenvector.

For the actual cap the positive material coordinates are $(\sigma,\omega)=\Phi(s,u)$. In its old material frame $(\partial_s,\partial_u/(S-s))$, the target is $D^TD$, where $D=\operatorname{diag}(A(\sigma),C(\ell(\sigma)))D\Phi\operatorname{diag}(1,1/(S-s))$. This chart leaves the original shoulder and a polar flat neighborhood fixed. The physical fields move all Cartesian components, with clamped jets at the original ring and a regular plane at the pole. Principal curvatures, diameter and the two kinds of rolling balls are re-evaluated on the resulting world positions, independently of the comparison metric. The final curve-radius certificate belongs to this frozen target. A physical closure still needs its full continuous tube and uniform metric control.


## A clamped comparison with Gaussian curvature bounded on every meridian length

The previous positive-clock comparison gave sampled Gaussian curvature from $-353.090$ to $313.246$. It cannot serve as the exact smooth metric of this radius-1.01 surface. The new comparison prescribes the true meridian speed as a positive 25-cell cubic spline and chooses $C(\ell)$ as a clamped quintic with 27 cells, followed by a genuine flat polar disk. Exact rational Bernstein extraction verifies all 324 signed curvature coefficient inequalities. The soft annular part has $C>0.1510310919$, its meridian speed is at least $0.31796019$, and the whole soft disk including the pole has $|K|<0.949999945<1/1.01^2$. Its full meridian length is $5.9929937760$ in the defining units. This proof covers the comparison tensor with the stated binary entrance data. It does not transfer geometry from the comparison to the physical shape, or replace the exact negative shoulder boundary proof. At 8,064 construction sites the maximum relative log error was $0.21414282$. Independent replay on 40,320 sites gave $0.22847461$ and RMS $0.12036235$. The new physical run fixes this tensor and the positive material chart. [Original curvature run 48300858666, job 148292449541](https://github.com/Rogerhu12/math-research-public/actions/runs/48300858666). Artifact 16285090345, 2672 bytes, SHA-256 `eb3f20e31b90c4696932694ecbc5f8a6b7780ae07a7c353827ec2b3e65cae940`.
