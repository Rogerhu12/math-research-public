# A radial target compatible with the whole orbit and weak circular seat

On the twentieth physical sphere the new target passes both integrated waist tests on every latitude at the working radius. Its meridian curvature obeys $|K|<0.296288$. It retains the actual flat cylinder and a positive-definite regular metric at each pole. The [subsequent circular Cauchy test](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) excludes an exact realization at the required reach.

## The frozen metric

Write $R=P/(2\pi)=(\pi-6.20/300-0.12(1+1/300)+6.20+0.24)/\pi$. The waist has its full physical half-width $1.08$. On either end use a unit disk with $t=|q|^2$ and with $|q|=1$ at the end of this cylinder. The disk metric is
$$
 R^2e^{a(t)}|dq|^2,\qquad a(t)=\log5+2\log(1+\gamma t)+C(t),\qquad \gamma=0.0144\,(5R^2).
$$
Here $C$ is one fixed cubic spline with 24 spans. Its first three controls vanish, and $C=0$ for $0\le t\le2^{-20}$. Its last three controls impose $a(1)=0$, $a'(1)=-1$, $a''(1)=1$ exactly. The intrinsic polar core has curvature $-4\gamma/(5R^2)$ at its center. The boundary metric and its two derivatives agree with the product cylinder. The exact end controls follow `CurvatureMetric.last` with the displayed mathematical $R$. The archive stores the knots, the 21 independent binary controls and numerical values of the constrained controls.

For $0<t\le1$ the circumference factor is $J=\sqrt t\,e^{a/2}$, the meridian differential has magnitude $R e^{a/2}dt/(2\sqrt t)$ and the Gauss curvature is $K=-2e^{-a}(a'+ta'')/R^2$. Put $\ell_0=R(\pi/2-2\arctan\sqrt t)$. On all 8,213 terminal radial boxes, directed arithmetic gives
$$
 a(t)\ge2\log\frac{2}{1+t},\quad
 r_*^2 JK < \min\left(\frac{r_*}{R},\frac{r_*}{300}+\frac{(1-r_*^2 K_{\rm lim})\ell_0}{6.20}\right),\quad
 |K|<K_{\rm lim}.
$$
The implementation uses the exact binary inputs nearest $r_*=0.96$, $K_{\rm lim}=0.31$. Both flux reserves exceed $0.00215375$. At the exact waist, the first inequality is an equality and follows by the endpoint jets and a whole last-span second-derivative bound. The other cells use interval estimates for the function or its midpoint and derivative. Since $\ell\ge\ell_0$ and $\int_0^\ell K\,dl\le K_{\rm lim}\ell$, these estimates imply both [integrated Codazzi inequalities](R940-the-periodic-Codazzi-flux-from-a-real-weak-circular-waist-bounds-the-positive-curvature-of-any-thick-sphere-realizing-a-given-radial-metric.md). For $K>0$ their stronger sufficient inequalities persist at every smaller radius by division by $r^2$. The first inequality also gives the [round hemisphere comparison](R940-the-certified-antipodal-hard-waist-rules-out-every-positive-interior-local-minimum-for-the-fixed-sphere-metric.md) used for the antipodal waist distance. These tests impose necessary restrictions on a realization. They give no existence theorem.

An extra product cylinder of half-width $e$ can be inserted without changing the shape of the intrinsic end. Put $c=e^{-2e/R}$. The log disk density is $2\log R-\log t$ for $t\ge c$ and $2\log R-\log c+a(t/c)$ for $t\le c$. Both jets agree through second order at $c$. All the curvature and flux conclusions follow by using the end of this extra cylinder as the starting waist. Each half-area gains $Pe$. This last formula defines a different metric whenever $e>0$.

## Physical prices and reproduction

The directed intrinsic half-area is in $[104.64522561,104.74604611]$. On the same twentieth physical sphere the two curved material quadratures give half-areas $105.03208231$ and $105.05855884$. Using its retained Green solution, the two pairs of density norms are $(0.11531261,0.28375797)$ and $(0.11009612,0.23674931)$. The corresponding represented target half-areas are $104.71441443$ and $104.69564242$. Those four norms and physical areas are numerical. Satisfying the intrinsic tests did not perform a physical step.

The input physical field comes from run `48099052585`, artifact `16186975757`, SHA-256 `9e5246d4ca595f7c8fb8da122dd03372c88faf26604bf26d759f096b6eddd778`. Target selection and certification used source `09a7541a27f8b74edd9a56e36c014751462db70e`, trigger `5767e98240c0f3498d58048ee9be4ea2a5b52e52`, run `48102539883`, job `147605436003`. Artifact `16184489539` has 2,333 bytes and SHA-256 `1d3cea3c83ecaabe1362498bf2c43288a681386deb6b7287c0b23c6e7486f472`. Its retained member is `one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz`. Source, parameter file and output hash identify this metric independently of any subsequent physical optimization.
