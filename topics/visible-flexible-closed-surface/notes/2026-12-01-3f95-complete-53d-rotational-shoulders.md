# Exact rotational positions on both positive-curvature flat collars of the fixed 53d waist

The R434 metric permits exact surfaces of revolution on the two flat material collars from radius 1.02 through 1.069. Every point of positive intrinsic Gaussian curvature on the two active flat charts lies inside that interval. In particular a new complete position family can adopt a constant choice of the two endpoint curvature signs on these collars. The rest of this joined family has a measured Gram defect, with space available for subsequent position changes.

Write v=(r−1.02)/.1, let P be the literal world Cartesian Fourier series of the reference position, and let the inner product denote the full angular mean of componentwise scalar products. The entire radial interval of length .1 lies in a single endpoint quintic spline span because the true meridian period exceeds 3.21199 and the frozen reference has 32 spans. Its first three controls vanish exactly. Together with the quintic mark-free flat profile this gives the decomposition P=a(v)e_r+v³q(v)+constant, where q is quadratic and orthogonal to the unit radial field in the mean inner product. The integral of each coefficient of q against e_r vanishes, including after differentiating in v. Let b=3q+v q′, B=⟨b,b⟩, C=⟨q_u,q_u⟩, and H=⟨b,−q_uu⟩. Then E=a′²+v⁴B, G=a²+v⁶C and G′/2=aa′+v⁵H. This isolates the true fourth-order cancellation at the clamp:
```text
P4 = (E G − (G′/2)²)/v⁴
   = a²B + v² a′² C − 2v aa′ H + v⁶(B C − H²).
```
For the curvature sign, set J=EG. Where G′>0, the exact identity K=[v⁴P4/J]′/G′ gives sign K equal to the sign of (4P4+vP4′)J−vP4 J′ on v>0. The proof evaluates these true polynomials by outward interval arithmetic. It extracts each endpoint polynomial from the exact rational knot sequence, uses the actual enclosure of meridian length and the dyadic reference array, and takes the intersection of natural and centered Horner bounds. On 256 cells per interval the following directed bounds were obtained.

| Quantity | Upper flat chart | Lower flat chart |
| --- | ---: | ---: |
| P4 on [0,.49], lower bound | .00002844127298 | .00002843516880 |
| E on [0,1], lower bound | .009999999979 | .009999999994 |
| G on [0,1], lower bound | 1.04039999999 | 1.04039999999 |
| G′ on [0,1], lower bound | .20399999999 | .20399999999 |
| Scaled curvature numerator on [.49,1], upper bound | −1.16109060e−8 | −1.16158392e−8 |

The exact position has radius √G and height derivative ±v²√(P4/G). Its squared meridian speed is E and its mixed coefficient is zero at every material angle. Its height, first and second derivatives join the static plane continuously at the clamped rim. The positive factor is real analytic there. Using the upper sign on the upper sheet and the lower sign on the lower sheet gives distinct actual positions on the same complete metric. Keep this exact field to 1.069 and use its real differences in position and two radial derivatives against c493 at that circle as the inner data of a quintic patch ending at 1.17 with zero two-jet. This initial complete parent has physical identifier 17c4fb2f1492bcc3008f6ab10d074b9348f338d678ca2bacf77886eac23b6df0.

The actual 64-span, 37-mode correction b2c8ea02f10f2bf78a3a93f1fcd223a43fe323c65e8771d91a8e20093e009e52 passed five steps in the connected active meridian interval containing the equator. Its six-jet adapter gives the complete parent 13ed4aa123b36d8855ad0add24f8745e5e3f66009a5addf518df0e653288f2ea. The direct production and separate adapter agree to 4.45e−16 on all six Cartesian jets at the comparison points. An independent 150-radial by 167-angular by five-phase grid on all six charts gave 146.393 ppm and maximum principal curvature 2.545041. A 128-span grid found 154.210 ppm. Only the exact local shoulder and the full scalar target-sign coverage are certified here.

The input coefficient hash is 53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d with archive 275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5. Run `3f95_strong_waist_rich_revolution_extrema.py reference.npz --cap 49/100 --grid 256 --arc 32768`. The rotating-family evaluator is `3f95_strong_waist_rich_revolution_family.py`; it reads the literal c493 parent, reference and physical correction. In a full solution the nonaxisymmetric shape of these collars can vary as well.
