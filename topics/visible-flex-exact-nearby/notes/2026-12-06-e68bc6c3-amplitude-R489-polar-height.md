# Uniform signed height on both positive caps in the R489 neighborhood

Consider a true immersed sphere satisfying the hypotheses of [R489](../results/R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md). Orient the threefold axis so that the northern pole lies above $O$. Throughout the southern annuli with $T\le .040$ and the southern cap,
$$
X_z-O_z<-.95127653 .
$$
Throughout the northern annuli with $T\ge1.5989$ and the northern cap,
$$
X_z-O_z>.48655035 .
$$
These intervals include the turning circles in the R487 parameter rectangle covered by its two-root certificate. The assertion is conditional on a true closed immersion in the specified neighborhood.

Let $r=|X-O|$ and $n=(X-O)/r$. The identity $r^2n^*g_{\mathbb S^2}=g-dr^2$ bounds the change in the direction of a constant-material-angle meridian on an annulus by $\int w/r\,dT$. For every point in a short polar cap its meridian to the pole has length at most $.01834$ and $r>1.96$ there by R489. Each pole is fixed by the rotational group, hence has one of the two axial directions. R489 gives opposite directions for the two poles. All angles below include the cap contribution $.01834/1.96$.

On an old radial panel of length $h$, the physical coefficients of each reference scalar harmonic have quintic Bernstein values $v_0,v_0+hp_0/5,v_0+2hp_0/5+h^2q_0/20,v_1-2hp_1/5+h^2q_1/20,v_1-hp_1/5,v_1$. At each of the six indices take the constant harmonic minus the sum of the absolute values of every other harmonic. The smallest result bounds $\bar v$ below uniformly. Use $r\ge\sqrt{2\bar v_{\min}}-.0001$ from (1) of R489. On each full panel, including a panel containing the end of the tested region, multiply the certified upper bound for $w_*$ by $1.000105h/r_{\min}$. This bounds the additional spherical angle for the entire panel and every subsegment. All bounds use the published dyadic material clock.

The [fixed-point checker](2026-12-06-e68bc6c3-amplitude-R489-polar-height.mjs) gives a southern angular upper bound $.845513433$ and radius lower bound $1.43406923$ on 227 annular panels and the cap. On the northern 254 panels and the cap it gives $1.279123302$ and $1.69305311$. On $0\le t\le1.56$, $\cos t\ge1-t^2/2+t^4/24-t^6/720$. Multiply by the corresponding lower radius to obtain the displayed signed-height inequalities. All angular modes and radial points enter this comparison. [Numerical receipt](2026-12-06-e68bc6c3-amplitude-R489-polar-height-receipt.json)
