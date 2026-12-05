# The two whole spindle caps are separated at every time

**Proved for the registered disks at every time.** Every point of one hard disk is more than \(26405011/16777216>1.5738\) from every point of the other. The required comparison is \(2r=1.432\). Together with the [same-disk bound](./R939-all-times-of-the-explicit-spindle-sphere-have-enclosed-meridional-Fourier-controls-and-two-uniformly-thick-hard-caps.md), every ordered pair from the union of the two closed hard disks clears both signed tangent balls of radius 0.716. This also applies to subsequent registered changes that fix the disks. Contacts with the rest of the sphere are a separate question.

For a spherical disk with polar normal \(n\), material angular cut \(\alpha\), sphere radius \(S\), and its pole taken as origin, put \(c=e\cdot n\). Its support in a unit direction \(e\) equals \(S(1-c)\) when \(c\ge\cos\alpha\), and otherwise equals
\[
 S\bigl(\sqrt{1-c^2}\sin\alpha-c(1-\cos\alpha)\bigr).
\]
The true spindle differs from this round comparison in the same polar frame. Write \(h_-\le h\le h_+\), \(h_m=\min(1,h_-)\), and \(d=(1-h_+^2\sin^2\alpha)^{1/2}\). The three absolute component differences are bounded by
\[
 S\max|h^2-1|\frac{\alpha^3}{3(d+\cos\alpha)},\qquad
 S\max|h-1|\frac{(\alpha/h_m)^3}{3},\qquad
 S\max|h-1|\frac{(\alpha/h_m)^2}{2}.
\]
For the first, rationalize the difference between the elliptic integrand and \(\cos v\), and use \(|\sin v|\le |v|\). For the second, the derivative of \(h\sin(\phi/h)\) has magnitude at most \(|\phi/h|^3/3\) by one integration. For the third, \(\cos w+w\sin w-1=\int_0^w v\cos v\,dv\) lies between 0 and \(w^2/2\) on the verified cap range. This bounds the derivative of \(h(\cos\eta\cos(\phi/h)-1)\) in absolute value by the larger of \(\eta^2/2\) and \((\phi/h)^2/2\). The Euclidean combination of the three errors bounds the support loss.

The weak interval of the preceding calculation was the first of sixteen cubic time cells. The new calculation chose one spatial direction, stored it as a rational vector, and normalized it using directed arithmetic. On the entire cell it bounded the pole difference projected onto that direction, both round-disk supports using the normalized quaternion controls, and both nonround errors. This closed the first cell with no subdivision. The other fifteen directed inequalities were recovered without repeating them.

## Interior curvature coverage

For the specific physical correction in run 47495688726, **379275 spacetime parameter boxes now have a rigorous upper bound below 1.3875 on both absolute principal curvatures**. Each box covers all intermediate values. The partition uses 32 time cells and 96 angular sectors and the applicable fine radial intervals of the saved Fourier body. The integer Bernstein control arrays from the preceding result were bisected in time. Each cubic bisection level adds at most one integer numerator unit to the inherited coefficient error. Fixed-point trigonometric tables at the sector centers enclose finite Fourier sums for the required derivative and its first angular derivative. The full sector enclosure adds half-width times the first derivative and a quadratic remainder from the frequency-weighted second derivative bound.

Write \(C=X_s\times X_u\), \(I=(X_i\cdot X_j)\), \(M=(C\cdot X_{ij})\). On each certified box the code proves \(|C|>0\) and the positivity of both two-by-two forms \(B|C|I\pm M\), using directed coordinate intervals and both determinants. This establishes the curvature bound for every tangent direction. The first pass checked 573968 pure-core boxes in which the compact physical corrections vanish identically. It saved 194693 unresolved tested boxes and 496 further pure-core boxes whose support could intersect a correction, for 195189 saved addresses. A further 36864 angular–radial–time boxes touching the spindle blending collar were not part of this interior pass. The counts refer to parameter boxes; their radial widths vary. The full surface curvature and normal tube remain open.

Run `47498993428`, job `145608501288`, trigger `34d49b542aef6d8ad0f843001c28fc906f2ccf24`. Entry blob `7215b4e13d996eba14e544cb3ce1d77aab20920b`, cap-comparison blob `ea9794c1f436cd63241649f6de1de7131bd7e47d`, interior curvature blob `0bb6afea5aef7fc9a10a942f587cac18fa263fe3`. Configuration `computations/registered-first-spindle-interval-curvature-boxes-and-missing-two-cap-support-20261205.json`, SHA-256 `0c7d9d0629121c66c1743113c8b2c75f5ef8d0b1d3960a86fc27b5acb465d302`. The directed atlas source is archive `15923392138`, SHA-256 `e8caf504b8dd4254fbf54a0ecaa58cd38732069351b3c839e8524b184ee9115a`. New archive `15923931374` has 183633 bytes, SHA-256 `b9d179719ffba56c271b433e1c18136ae4e175b72fd37007ec7ec052255cae63`. The 2929-byte summary has SHA-256 `715123b3c76eb38dd63c67fad93ce9d465e8db9e6ba8b2f42590efb3ba003c8f`. Measured entry duration including imports was 17.296648732 seconds.
