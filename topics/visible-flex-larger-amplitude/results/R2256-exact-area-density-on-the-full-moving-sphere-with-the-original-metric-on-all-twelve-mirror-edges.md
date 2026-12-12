# R2256. Exact area density on the full moving sphere together with the original metric on all twelve mirror edges

On the R2204 three-length calibrated physical sphere, a fourth scalar ambient deformation gives exactly the area of the initial sphere at every time. There are two certified choices of its width. After a single family of marked $C^2$ material registrations the area element then equals the original area element on the entire fixed material sphere, and the full original metric holds on every one of the twelve mirror edges and all six vertices. The images have reach greater than .33079, material displacement greater than .6636536, and Euclidean image displacement greater than .0653536. These exceed the required geometric thresholds for the original diameter $D_0<3.30655$. The two traceless components of the registered interior metric still need full control.

## Positive physical area response for every clock

Let $P=D_tF_t$ be the [R2236 three-length calibrated sphere](R2236-the-complete-three-length-calibrated-thick-sphere-stays-within-35.751-ppb-of-its-original-metric.md), and write $A_t$ for its area. With $w=.18$ or $.29$, apply the R2232 ambient map
$$
 \Psi_\sigma(P)=e^{\sigma\beta(P)}P,\qquad
 \beta(P)=\prod_{i=1}^3 P_i^2/(P_i^2+w^2).
$$
Both $\beta$ and its gradient vanish on each coordinate plane. Every $\sigma$ therefore fixes those physical curves and their complete first jets. For a unit normal $n$, put $g=\nabla\beta$, $V=(P\cdot g)n-(P\cdot n)g$. The pointwise area multiplier is $e^{2\sigma\beta}|n+\sigma V|$. The program encloses its derivative at zero, weighted by the actual surface area of each cell. It includes the complete diagonal calibration in the interval data, both native spatial charts, all three physical time slabs, all longitude sectors, and both limits at the poles. The area weights are directed integrals in physical shoulder radius or polar $r\,dr$ and the native tangent-half-angle coordinate. [R2232 finite physical deformation and five meshes](R2232-five-physical-meshes-with-the-three-calibrated-mirror-lengths-and-a-fourth-independently-tested-area-constraint.md)

| Width | Minimum lower bound on $A_t^{-1}\partial_\sigma A_t(0)$ over the twelve time intervals | Uniform root bound | Relative Gram bound before the area registration |
|---|---:|---:|---:|
| .18 | .18943703 | $1.89\,10^{-7}$ | $1.83\,10^{-6}$ |
| .29 | .07964309 | $4.50\,10^{-7}$ | $3.13\,10^{-6}$ |

Here is a uniform extension from the certified derivative to the exact roots. For each factor $f_i=P_i^2/(P_i^2+w^2)$ one has $w^2(f_i')^2=4f_i(1-f_i)^3\le .46(1-f_i^2)$ on $[0,1]$. To verify the inequality divide by $1-f_i^2$ below one. The maximum of $4u(1-u)^2/(1+u)$ is at $(\sqrt{17}-3)/4$. The sum of $(1-f_i^2)\prod_{j\ne i}f_j^2$ is at most one, whence $|g|\le\sqrt{.46}/w$. Also $P\cdot g=2\beta(3-\sum_i f_i)\le.633$, by arithmetic–geometric mean and the maximum of $6u^3(1-u)$. Throughout $|P|<1.806$ after using the R2236 scale. Thus $|V|\le |P||g|=:B$ with the right side bounded uniformly in space. [R2371 complete Euclidean radius](R2371-unweighted-height-and-euclidean-radius-of-the-entire-physical-fine-movie.md)

On $|\sigma|\le h=5\,10^{-7}$ an upper bound on the absolute second derivative of the area multiplier is
$$
 e^{2h}\left[4(1+hB)+4B+B^2/(1-hB)\right].
$$
Indeed the derivative of the norm is at most $B$ in absolute value and its second derivative is at most $B^2/(1-hB)$. This bound is below 78 and 39 at the two widths, respectively. The logarithmic diagonal estimate in R2236 gives $|A_0/A_t-1|<3.576\,10^{-8}$. The uniform lower derivative from the table, reduced by $78h$ or $39h$, is still positive. The target $A_0/A_t$ lies strictly between the attained normalized areas at the two endpoints given by the root bound in the table. Strict increase yields the unique small root. Continuity of the data and this uniform lower derivative give continuity in time and $\sigma_0=0$.

## Retaining the geometry on the same images

For $a$ equal to the relevant root bound, the norm of $D\Psi_\sigma^TD\Psi_\sigma-I$ is at most
$$
 e^{2a}\{a(2+.633+1.806\sqrt{.46}/w)+a^2(1.806)^2(.46)/w^2\}.
$$
This follows from the explicit differential and $\|P\otimes g+g\otimes P\|=|P\cdot g|+|P||g|$. Composing with the R2236 bound gives the Gram bounds in the last column, on the original material coordinates. They refer to the same physical images used below.

On the whole ball of radius 1.806, $\|D^2\beta\|\le(2+54/64)/w^2$, since $|f_i''|\le2/w^2$ and $|f_i'|\le9/(8\sqrt3 w)$. With $G=\sqrt{.46}/w,\ L_2=(2+54/64)/w^2,\ R=1.806$, take
$$
 e_1=e^a a(1+RG),\qquad e_2=e^a[2aG+R(aL_2+a^2G^2)] .
$$
Then $\|D\Psi-I\|\le e_1$ and $\|D^2\Psi\|\le e_2$. For any two old surface points their new chord length is at least $1-e_1$ times the old length. In the normal projection at either end the contribution of the old normal chord is at most $1+e_1$ times its old value. Taylor's remainder is at most $e_2/2$ times the old squared chord. The two-point formula therefore gives reach at least
$$
 \frac{(1-e_1)^2}{(1+e_1)/.33079998+e_2}>.33079
$$
at both widths. The total displacement from the original R2151 image at the same material point is below $8.40\,10^{-7}$, including the R2236 diagonal. The marked antipodal waist pair still supplies the material lower bound. The same uniform positional change transfers the Euclidean image bound. [R2194 diameter and transfer](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md)

All three complete mirror lengths and the total area are now exactly their initial values. At the root the ambient deformation is the identity on all mirror points. Thus their marked distances can use the original diagonal estimate independently of the area correction. Apply the equivariant density transport and Hamiltonian edge extension of R2212 with its prescribed density equal to the original density everywhere. Its $C^2$ material maps fix the six vertices and give the arclength identification along each edge. Reflection forces the mixed metric component there to vanish, and the fixed area then determines the transverse component. The physical images, their reach and their Euclidean displacement are unchanged by this step. [R2212 simultaneous area and edge registration](R2212-the-original-area-element-on-99-percent-of-the-fixed-material-sphere-with-the-complete-mirror-metric-still-exact.md)

## Reproduction

Use the immutable program below with the four widths .18, .29, .44, .65, eight radial shards, twelve base longitude sectors, two subdivisions in each spatial variable and four time subdivisions per slab. The signed initial variations for widths .18 and .29 have strictly positive complete-time lower bounds. The final JSON covers the initial and terminal slices and all twelve closed time intervals. Its SHA-256 is 388b9782135666170f9d0252b53758cdb3e1b23ef265267a53f1b81750104cd0. The ZIP SHA-256 is 4563c08a4f1f013af06b3433a502caeecf9df2124066aad05c4453034ce8553b. See reducer job 150549886750. [Program, parallel.py and REDUCE](https://github.com/Rogerhu12/math-research-public/blob/348bac03acfa00daf744de21400ef204306ceb3f/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48935559496](https://github.com/Rogerhu12/math-research-public/actions/runs/48935559496) · [Complete interval report](https://github.com/Rogerhu12/math-research-public/actions/runs/48935559496/artifacts/16607110256)
