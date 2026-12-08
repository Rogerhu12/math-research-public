# The endpoint images of the thick spline torus require a physical change

The explicitly prescribed closed spline torus has uniform reach at least $0.2658$, initial diameter at most $2.658$, material motion greater than $0.313656D_0$ modulo rigid motions, and physical Hausdorff motion greater than $0.06754069776$. On its original labels one material tangent already requires common relative metric error above $0.46121210204$. The calculation below uses only the two complete endpoint images. Their metrics require relative error above **2636.58 ppm even under independently chosen endpoint diffeomorphisms**. When the diffeomorphisms form a continuous family the bound increases to **2636.77 ppm**. The [world and material spline definition](R940-a-positive-whole-time-material-chart-and-an-outward-space-time-focal-test-on-a-complete-spline-torus.md) fixes the two arrays used here.

## Two trial forms enclose the entire harmonic matrix

Use positively oriented periodic physical parameters $x\in\mathbb R^2/\mathbb Z^2$. For a cohomology class $a\in\mathbb R^2$, let $a^THa$ be the minimum of $\int |\alpha|_g^2\,dA_g$ over closed one-forms with periods $a$ in this basis. The minimum is attained by the harmonic representative. If $\alpha_1,\alpha_2$ are the unit-period harmonic forms, their intersection matrix is the standard antisymmetric matrix, since $\int\alpha_1\wedge\alpha_2=1$. The Hodge star preserves the harmonic forms, squares to minus the identity there, and has determinant one. Pairing $\alpha_i$ with $*\alpha_j$ consequently gives $\det H=1$.

Choose the globally defined closed forms $dU_1,dU_2$ from the actual degree-one chart of the spline torus. They have the same prescribed periods. Let $M$ denote their physical energy matrix. Variational minimality gives $H\preceq M$. Both eigenvalues of $H^{-1/2} M H^{-1/2}$ are at least one and their product equals $\det M$, whence
$$
 M/\det M\preceq H\preceq M .
$$
This bounds the exact continuous minimization over all periodic corrections, including corrections of arbitrarily high spatial frequency.

## Directed quadrature on both complete physical images

The frozen binary64 controls are interpreted as exact dyadic rationals. On each original cell, add the two affine identity coordinate controls to the periodic displacement controls before differentiating. Write $x,v$ for the local unit-square coordinates and $Y$ for the physical quintic map. Define
$$
 J=|Y_x\times Y_v|,\qquad Z_i=(U_i)_xY_v-(U_i)_vY_x .
$$
Each trial energy integrand is $Z_i\cdot Z_j/J$. The unit-square formula includes its own area scaling after every subdivision.

The code integrates this function by the tensor product of four-point Gauss quadrature. The positive quadrature weights sum to one. On each unit interval the error is at most $(4!)^4/[9(8!)^2]$ times the supremum of the eighth derivative divided by $8!$. Indeed the square of the monic shifted Legendre polynomial of degree four integrates to $1/[9{8\choose4}^2]$, and the degree-seven Hermite remainder contributes the factor $f^{(8)}/8!$. Expanding the error of the tensor product into a single-coordinate integration error and a positively weighted single-coordinate quadrature error gives the sum of the two bounds. Bernstein differences bound every polynomial tangent derivative on the entire cell. Interval series multiplication, square root and division then bound the two eighth derivatives of the quotient. Cells with a wide remainder or denominator enclosure are subdivided. Every final cell has a strictly positive lower denominator bound.

| Exact endpoint | Final cells | $M_{11}$ | $M_{12}$ | $M_{22}$ | Upper $\det M$ |
| --- | ---: | --- | --- | --- | ---: |
| Initial | 7,177 | $[.293871121,.293871275]$ | $[-.296045782,-.296045452]$ | $[3.701086393,3.701088575]$ | $1.000000705$ |
| Terminal | 6,395 | $[.292325296,.292325358]$ | $[-.294536123,-.294535986]$ | $[3.717609508,3.717610424]$ | $1.000000350$ |

## A necessary change to the images

For $a=(95,96)$ the lower terminal energy divided by the upper initial energy exceeds $1.00528748254587$. This uses the unrounded interval records. A time-continuous family of material diffeomorphisms acts constantly on integral cohomology. Changing the initial choice of basis simply pulls back $a$ along the same isomorphism at both endpoints.

There is also a basis-independent obstruction. At either endpoint $0<H_{11}<1$. For any integers $(p,n)$ with $n\ne0$, completion of the square gives
$$
 (p,n)^TH(p,n)
 =H_{11}\bigl(p+nH_{12}/H_{11}\bigr)^2+n^2/H_{11}>1.
$$
The shortest nonzero integral cohomology class therefore has energy $H_{11}$, attained by $(\pm1,0)$. Its initial-to-terminal energy ratio exceeds
$$
 \frac{0.293871121}{1.000000705\cdot0.292325358}>1.00528710828092 .
$$
Any diffeomorphism, including orientation-reversing maps, permutes the nonzero integral classes.

If $(1-\varepsilon)g\preceq G_i\preceq(1+\varepsilon)g$ for both images in their proposed material registration, the Dirichlet energy distortion for one image against $g$ is at most $\sqrt{(1+\varepsilon)/(1-\varepsilon)}$ in either direction. This follows by diagonalizing $G_i$ relative to $g$ and retaining the area factor in dimension two. Minimizing over representatives, or over all nonzero integral classes, preserves the inequalities. An endpoint energy ratio $s>1$ forces $\varepsilon\ge(s-1)/(s+1)$. Thus the continuous registration bound is $\varepsilon>0.00263677033437$. With independently chosen endpoint registrations the unmarked bound is $\varepsilon>0.00263658418741$.

The [source](../scripts/r940_enclose_the_actual_endpoint_marked_dirichlet_energies_of_the_proved_thick_torus_on_every_quintic_cell.py) is commit f2a75a5a28bec18ea9c403acddc706d160ff8557, blob 658567b2a298173796f1fcd3f56af26f8b5b0216. It restores the two original frozen coefficient files from artifact 16161484349. [Run 48053874607](https://github.com/Rogerhu12/math-research-public/actions/runs/48053874607), job 147434226371, trigger 48673d314cb21a13340ecd61b7d13d539cc5a5b5, produced artifact 16165102090, 461 bytes, SHA256 **cc4cf37cfcee40fd5b05e1f839959ce3e2edf19bfce590e86b9490555ab5403b**.
