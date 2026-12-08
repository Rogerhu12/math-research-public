# The first two radial reflections at the material interface

Use only the pure radial reflection of the [actual halfwave system](2026-12-08-e68bc6c3-R596-material-density-reflections.md), on the interval cut .00014 from both turns. At time \(t\) set \(s_t=g_+\circ g_-^{-1}\) in the raw northern angle. The one-flip matrix is the pushforward of density by \(s_t\), integrated against \(-d\log z/2\). In particular its \(jk\) integrand is \(\langle e^{ikg_- -ijg_+}(g_-)_X\rangle\).

| \(j,k\) | real | imaginary | disk radius |
|---|---:|---:|---:|
|354,354| .75976810 | .22385758 | .009540 |
|355,355| .83780535 | .29066598 | .009571 |
|356,356| .85142403 | .20443466 | .009603 |
|355,354| -.01426113 | -.02426396 | .009544 |
|356,355| .04814535 | .04475272 | .009576 |

The [directed consumer](r508_physical_material_integral/matched_radial_reflection.py) uses 58797 subintervals. Replacing the true feet by their Hermite trials costs \(|j|(1+\|\widehat g_{+,X}\|_2)1.970001\,10^{-6}\) by one angular integration by parts. It bounds the trapezoidal alias on a complex circle, linearly interpolates each angular integral using its second derivative, and integrates against the enclosed log curvature by parts. Multiply each half's maximum integrand error by its tabled log variation. Negate the output center. [Eight successful summaries](https://github.com/Rogerhu12/math-research-public/actions/runs/48041705574).

For the diagonal of the twice-ordered flip \(B\), \(2\Re B_{jj}=\sum_{m\ne0}(j/m)|I_{-,+}(m,j)|^2\): integration by parts exchanges the two orientations and the reversed ordering completes the square. The mean is zero. On \(\delta=.0072\) both partial northern switch maps and their inverses have derivative below 1.964 by R592's two-leg tube. Real symmetry and inverse continuation give \(\Im s_t(x+i\delta)\ge\delta/1.964\). By Parseval applied to \(e^{ijs_t}\), the negative weighted column norm is at most \(e^{-j\delta/1.964}/\sqrt{2ej\delta}\), using \(\sup_{n>0}ne^{-2n\delta}\). Multiply by 5.024269 and subtract its square from the squared diagonal lower bound. At 354,355,356 respectively \(\Re B_{jj}>.23821,.31748,.30840\), with all intermediate orders.
