# The original mean gauges of both R623 fields

At the R607 lock the original south-minus-north outer-cut mean satisfies
\[
 -.032966477<G_1(H_F)<.033024221,\qquad
 -.010534634<G_1(H_R)<.010550800 .
\]
These intervals refer to the physical wave trials with their **exact** complete Poisson extensions. The R623 amplitude gauge uses its separate interior material latitude.

Let \(f>0\) be the [R614 supersolution](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) on a positive annulus and its regular polar disk. Its value at the shared small cut is one. Its lower bounds throughout the southern and northern pieces are .40214326728 and .23261053485. Writing the true Poisson solution as \(H=fw\), the ground-state weak equation against \(f\phi\) has principal part \(\int f^2 A\nabla w\cdot\nabla\phi\) and zeroth part \(\int w\phi\,d\mu\). The radial Riccati reserve makes the annular measure nonnegative. The genuine polar supersolution has nonnegative interior measure and the two conormal traces at the small cut give a nonnegative interface measure. The disk includes its regular pole. All three contributions enter the comparison.

Let \(h\) be the complete turning height and \(m=\max(0,\sup h/f_{\rm turn})\). The truncation \(\phi=(w-m)_+\) has zero turning trace and belongs to the closed energy space by Lipschitz truncation. Substitution gives a sum of nonnegative gradient and measure integrals equal to zero. Connectedness and the zero turning trace force the truncation to vanish. Apply the same argument to \(-w\). Thus the outer mean is bounded above by \(\max(0,\sup h)/\inf f_{\rm turn}\) and below by \(\min(0,\inf h)/\inf f_{\rm turn}\), with the stated positive lower bounds for the denominator. This uses the full, angularly varying physical field.

| Wave and side | Complete turning height, enclosed | Physical outer mean, enclosed |
|---|---:|---:|
| Forward, south | \([-.001327900,.001327900]\) | \([-.003302056,.003302056]\) |
| Forward, north | \([-.006913689,.006900257]\) | \([-.029722165,.029664421]\) |
| Reverse, south | \([-.001940724,.001947225]\) | \([-.004825952,.004842118]\) |
| Reverse, north | \([-.001327900,.001327900]\) | \([-.005708682,.005708682]\) |

The reader takes every literal Fourier coefficient, including the mean, in the basis \(1,\sqrt2\cos(3j\theta)\). In \(X=3\theta\) it encloses the two extrema using 65,536 equally spaced samples. At an extremum the first derivative vanishes, so the nearest sampled value differs by at most \((\pi/65536)^2\sum j^2|c_j|/2\), where \(c_j\) denotes the ordinary cosine coefficient. The checked binary64 Fourier synthesis and the conversion to ordinary coefficients contribute a further \(10^{-11}\sum|c_j|+10^{-120}\). An independent absolute Fourier sum bounds both extremes. Subtract the northern interval from the southern interval using their full precision to obtain the two displayed gauges. The [earlier complete scalar rows](2026-12-09-e68bc6c3-R623-both-complete-scalar-material-columns.md) retain their volume and turning-port bounds.

The [consumer](r508_physical_material_integral/r623_remote_positive_trials.py) at 54185654e6ae3931f19f3b47f251f80dd5066a58 and workflow 010b873f61b36a690820c231840d0dfde87e1ed3 used the complete signed endpoint file of SHA256 9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276. [Run 48204135912, job 147963615717](https://github.com/Rogerhu12/math-research-public/actions/runs/48204135912/job/147963615717) produced artifact 16236418687 with ZIP SHA256 d73b7dbf49e9dbfe413485769b6b47169b0b3577d694e872717257a9f9c9ff15. Its pull on 2026-12-09 at 01:21:36.395943818 UTC reached dfbc500b88e05be9d8075c5a8fd2b788b0316333 and both rule files retained their registered blobs.
