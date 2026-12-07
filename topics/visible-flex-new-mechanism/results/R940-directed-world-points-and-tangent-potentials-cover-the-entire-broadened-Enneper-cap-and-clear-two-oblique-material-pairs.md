# Directed world points and tangent potentials for the entire broadened Enneper closing cap

On the $q=43/40$ sphere containing the complete analytic hard disk, two formerly critical oblique material pairs have **free-cap** distance strictly above their largest hard chord through $t=.62$. The two lower bounds are $2.81761673628$ and $2.88187549012$. They apply to any path joining those marks while staying in the complementary cap. To treat paths that alternate between hard disk and cap for arbitrary endpoints one must check the entire rim-pair inequality. [Exact reduction to the closing-cap rim](R940-the-full-hard-disk-length-test-reduces-exactly-to-its-rim-and-an-Enneper-circle-has-a-uniform-free-near-angle-window.md)

| Rim indices in a 256-point period | Initial world chord | Directed lower bound for the true free-cap distance | Directed upper bound for the farthest hard chord on $[0,.62]$ |
|---|---:|---:|---:|
| $52,204$ | $>1.5320178$ | $120324298547/42704281600$ | $2.773035431$ |
| $56,200$ | $>1.4200662$ | $236481370927/82058149888$ | $2.812824250$ |

These material pairs have $u+v=2\pi$. The only time-dependent term of the squared chord is $-C\cos(4t)$ with $C>0$, so the maximum occurs at the displayed terminal time. The lower bounds are for the regular continuous-source initial cap. A sufficiently close relative $C^2$ smoothing preserves the fixed hard labels and distorts the metric arbitrarily little. Both strict comparisons persist. [Complete continuous-source sphere and smoothing](R940-the-entire-analytic-Enneper-disk-and-two-real-path-barriers-belong-to-one-certified-thick-initial-sphere.md)

### Whole world field

The directed scalar oracle uses a feasible integer probability as an upper witness and a global exact nearest-site lower witness for the continuum of hard centers and the actual finite obstacle and free centers. A signed line bracket and a positive lower directional derivative enclose an actual zero on each prescribed short world line. The same line interval and the Lipschitz bound on the scalar gradient give a Euclidean ball for $R\nabla F$ at that zero. The exact point is uniquely isolated within the bracket. Thus the existing complete material chart and closed body can be evaluated against the true analytic-hard zero surface.

The original whole-body layout has $32{,}751$ positions, including $541$ hard stations. The free material chart has $25{,}829$ vertices. The union gives $33{,}622$ distinct tested dyadic positions. Every position has a signed bracket. The largest root bracket extent from its stored base is less than $.00005295$, the largest original-to-true surface position error is $.00104355$, and the largest unit-normal chord error is below $.05817$. The archive supplies the index maps back to both original layouts. The original material mesh gives the connectivity; the directed vertex brackets do not certify all of its triangle interiors.

### Integer distances

The shell of $101{,}442$ Freudenthal tetrahedra contains the whole free cap. A quadratic Taylor bound in its signed coordinate interval excludes $37{,}163$ tetrahedra and bounds the normal direction on the remaining $64{,}279$. There are $29{,}853$ potential nodes. Each piecewise affine potential uses integer nodal values. The actual surface normal at a point of an active tetrahedron makes angle of sine at most $E/|A|$ with its recorded integer axis $A$, with sign immaterial.

For a tetrahedron derivative $d$, the projected derivative on every admissible tangent plane can be bounded using a lower bound for the absolute normal component. For $E<|A|$ this lower bound is the positive part of
$$
\frac{|A\cdot d|\sqrt{|A|^2-E^2}-E|A\times d|}{|A|^2}.
$$
Integer square-root bounds and integer division give a global upper integer for the tangential Lipschitz norm. If $E\ge|A|$, use the full three-dimensional norm. At the two endpoints the interpolation uses the full spatial norm times their world-coordinate uncertainty. It follows by integration that the scaled potential difference is a lower bound for the true free distance. Reusing the same enclosing volume with full spatial norms gave only $2.7233030025$ and $2.7857467422$. [Earlier volume calibrations](https://github.com/Rogerhu12/math-research-public/actions/runs/47778109425) · [Tangent verification on another complete cap](R940-tangent-lipschitz-potentials-and-intrinsically-protected-balls-bound-the-true-complementary-cap-distance-across-the-nonreal-donor.md)

Run $47779699049$, job $146495388228$, artifact $16040734750$ ($2{,}368{,}117$ bytes), SHA-256 `843555b3bd9c890299f3cc52e7a5ebe05c528cad9cc6f7ea01721bad6f6fe0d2`. The oracle and recovery blobs are `94f95216802658d3a770046ea054a67469beef57` and `0a640cd7e1da48cadd42892fc82c549fc50e4e25`. The archive contains both integer potentials, the whole true-world zero brackets and normal intervals, the complete tangent cone table and the two exact endpoint bounds. [Complete computation](https://github.com/Rogerhu12/math-research-public/actions/runs/47779699049)
