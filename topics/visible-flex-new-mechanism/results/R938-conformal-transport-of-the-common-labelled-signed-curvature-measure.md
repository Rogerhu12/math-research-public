# Conformal registration of a common labelled signed curvature measure

Let $g_0,g_1$ be two metrics on the same oriented sphere with equal total area and the same signed curvature measure $\mu=K_0\,dA_0=K_1\,dA_1$ at their common labels. Fix three distinct material labels and three distinct points on the unit sphere. Take the conformal charts $w_j:(M,g_j)\to S^2$ carrying those labels to those points with the chosen orientation. We assume the pushed-forward total variations have densities bounded by $B_j$ with respect to round area. This holds in particular for smooth metrics on a compact sphere. The argument also applies to bounded curvature densities and continuously differentiable conformal charts with nonvanishing Jacobian when the conformal curvature identity holds weakly.

Putting the two metrics in their common round coordinates gives $\bar g_1=e^{2u}\bar g_0$. Define
$$
T=\int_M |w_1(p)-w_0(p)|\,d|\mu|(p).
$$
Here and below the spherical distances inside logarithms and in $T$ are ordinary chord lengths. For every $0<a\le2$,
$$
\operatorname{osc}_{S^2}u\ \le\ \frac{1}{\pi}\left[\frac{\pi a^2}{2}(B_0+B_1)+\frac{T}{a}\right].
\tag{1}
$$
Separate couplings of the two positive parts and of the two negative parts also work. One can replace $T$ by the sum of their transport costs for chord distance. An estimate of transport cost alone leaves the logarithmic singularity uncontrolled.

## The estimate

Use the conformal curvature identity in the [round Green formulation](R940C-a-bipolar-Green-function-for-the-two-spatial-directions-of-a-closed-material-sphere.md). On round area, $-\Delta u$ has signed measure $\nu=(w_1)_*\mu-(w_0)_*\mu$. The kernel $-(2\pi)^{-1}\log|x-y|$, up to an additive constant, inverts $-\Delta$ on measures of total mass zero. Indeed its singular part is the planar fundamental solution and its Laplacian off $y$ is $1/(4\pi)$. Replace the logarithm by $\log\max(a,|x-y|)$. The new kernel before multiplication by $-1/(2\pi)$ is $1/a$-Lipschitz in the source position. Its difference under the labelled transport is bounded by $T/a$ at each $x$. Its truncation error for the $j$-th measure is bounded by
$$
B_j\int_0^a\log(a/r)\,2\pi r\,dr=B_j\pi a^2/2,
$$
using the exact round area $\pi r^2$ of the chord-radius-$r$ cap. Doubling the resulting bound for $|u-\mathrm{constant}|$ proves (1). Equal total areas give $\int (e^{2u}-1)\,dA_{\bar g_0}=0$. Consequently $\min u\le0\le\max u$, and the full relative Gram error of this three-marked registration is at most $\exp(2\operatorname{osc}u)-1$.

## The two compression tips

For the [closed equal-area strip](R938-a-thick-area-preserving-contraction-that-retains-the-labelled-Gaussian-curvature-measure.md), mark both axial tips and any third distinct label. The [two-tip intrinsic path](R938-the-intrinsic-diameter-of-the-terminal-equal-area-strip-under-any-registration.md) has terminal length less than $.442$. The initial Euclidean chord exceeds $.988$. The map $w_1^{-1}w_0$ preserves the two markings. Thus $e^{\min u}<.442/.988$, by pulling the terminal path back to the initial surface. Equal area gives $\operatorname{osc}u>\log(.988/.442)$. In particular its transported positive and negative measures must satisfy
$$
\frac{\pi a^2}{2}(B_0+B_1)+T/a>\pi\log(.988/.442)
$$
at every admissible truncation scale. This gives a quantitative distinction between preserving the signed curvature density at the original labels and aligning its measure in the conformal coordinates of the two physical shapes. The application is to the analytic compression image. The Cartesian updates change that image and require their own distance and curvature comparisons.
