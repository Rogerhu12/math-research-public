# Two admissible angular clocks with uniform waist curvature and a focal obstruction to the unit clock

**Status: proved within the stated scope.**

On all four explicit nonzero-waist metrics of R1736, the R1744 waist motions with $\epsilon=.55$ or $.95$ have both absolute principal curvatures below $2$ on the entire moving equator. Each therefore has a common positive-width true isometric waist collar with absolute curvatures below $2.05$. For $\epsilon=1$ the same clock violates the required reach at a specified middle-time material point. This distinction uses the actual nonzero negative waist curvature of these closed initial spheres.

## The exact bound at every longitude and time

Use $c=3e=.996$, $k=c/2$, $a=\alpha/2$, $v=(1+k^2\sin^22q)^{1/2}$ and $s=1-2t$. Put
$$
 A=\frac{c\cos2q}{1+k^2\sin^22q},\qquad B=-\frac{c\sin2q}{1+k^2\cos^22q},\qquad
 \tau=\epsilon(1-s^2).
$$
R1744's actual speed and tangent angle give $g_{qq}=v^2$, $n=v(1+sA+\tau B)$ and $m=g_{xq}=0$. The initial metric has intrinsic $K=-a(1-A^2)/L^2$, so the two principal curvatures at the moving waist are exactly
$$
 \kappa_q=\frac{1+sA+\tau B}{v},\qquad
 \kappa_x=-\frac{a v(1-A^2)}{L^2(1+sA+\tau B)} .
$$
We have $A^2+B^2\le c^2<1$ and $s^2+\tau^2\le1$, so $0<\kappa_q\le1+c<2$.

For $\epsilon\in\{.55,.95\}$ let $Y=\sqrt{1-A^2}>0$. The denominator in $|\kappa_x|$ is bounded below by $f(s)=1+sA-\epsilon(1-s^2)Y$. If its minimum lies at an endpoint, $Y^2/f(s)\le1+|A|<2$. Otherwise the minimizing point is $-A/(2\epsilon Y)$, and $Y\ge(1+4\epsilon^2)^{-1/2}$. To prove $f(s)\ge(1-\epsilon)Y^2$ there, multiply by $4\epsilon Y$ and factor the difference as
$$
 (1-Y)\big[4\epsilon(1-\epsilon)Y^2+(4\epsilon-1)Y-1\big].
$$
The bracket increases on the allowed range. For $.55$ use $Y>2/3$, and for $.95$ use $Y>.46$; each gives a strictly positive bracket. Thus $Y^2/f(s)\le1/(1-\epsilon)$ in both cases. All four real inputs have $a<.0053$, $L>.25$, and $v<1.118$, hence $|\kappa_x|<1.897$ even for $.95$. Compactness and the analytic noncharacteristic collar of R1744 now yield the claimed positive common width, retaining all times, the original material speed and the actual two endpoint germs.

At the unit clock take $s=0$ and $q=\pi/4$. There $A=0$, $B=-c$, and
$$
 |\kappa_x|=a\sqrt{1+k^2}/[L^2(1-c)]>15
$$
from $a>.0035$ and $L<.255$. The initial diameter is at least the genuine opposite axial distance $2(1+e)=2.664$. Reach at least $.1D_0$ would force every absolute principal curvature to be at most $10/D_0\le10/2.664$. This rules out any such complete motion retaining this unit waist clock, independently of how its polar data are chosen. The proof does not impose this exclusion on the two smaller clocks or on unrelated choices of boundary motion.

## Actual two-ended computation and axis-speed audit

The four original numerical words use the two smaller clocks, both sine and cosine families of every retained angular harmonic, moving polar Darboux boundary data, and an independent transfer on the true middle annulus. At the known nonrigid endpoint the finer transfers recovered the full normalized second form to $1.36\times10^{-8}$. Their response matched all 46 projected right-hand rows. At the half turn the true middle-form Gauss residuals lie between $.686$ and $1.075$ and the full right-hand second-form seam mismatch is below $1.21\times10^{-11}$. The [full original record](../notes/2026-12-11-r1748-open-angular-controls-and-axis-audit.md) identifies the raw inputs, results and the separate world-coordinate defect.

The new off-axis world development in these four words copied the R1724 development function's global namespace before entering the selected physical mother context. As a result its waist frame started with axial speed $.2415$ instead of the selected $L$. Already at the exactly known opposite endpoint, its waist-side $xx$ Gram discrepancy is approximately $.09$. The transfer matrices, actual computed forms and scalar Gauss outputs use the correct physical geometry. The raw world-position, shape and Gram ranges in this particular four-word result include the wrong waist initialization. The R1744 mirror-preserving developer called the original function directly inside the physical input context and its independently reported calibration there is unaffected.

For this discrepancy the fixed-form frame ODE is linear in the initial Cartesian data and acts independently on each world component. Only the initial vertical component of the waist meridian tangent has the wrong scale. Multiplying every waist-developed vertical component by $L/.2415$ gives the corrected fixed-form frame before any relative rigid alignment. The all-component check on the locked fields must recompute that alignment and the Gram and curvature diagnostics. These four numerical words provide no evidence for a global isometric continuation.
