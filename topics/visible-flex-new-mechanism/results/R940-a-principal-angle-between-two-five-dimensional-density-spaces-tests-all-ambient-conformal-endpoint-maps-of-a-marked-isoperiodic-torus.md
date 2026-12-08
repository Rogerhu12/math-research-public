# Two endpoint conformal maps and a free torus density

Consider two marked physical tori with the same conformal period, written in their harmonic coordinates on one flat torus with constant metric $H$ and unit normalized area measure. Write their metrics as $\rho_i H$ and their positions as $X_i$, for $i=0,1$. Independent regular spatial Möbius transformations are allowed on both endpoint surfaces. Every such transformation multiplies all tangent lengths at $X$ by the reciprocal of a positive function $a+b\cdot X+c|X|^2$. This follows by composing a Euclidean similarity with inversion about a sphere, or by the usual finite-pole representation of a spatial Möbius transformation. Similarities give the positive constants. Therefore the transformed metrics are $w_i^{-2}H$ where $w_i>0$ belongs to the real space
$$
V_i=\operatorname{span}(1,X_i^1,X_i^2,X_i^3,|X_i|^2)/\sqrt{\rho_i}.
$$
Allowing all real coefficients enlarges the admissible family. In particular the calculation below allows both endpoint maps and the common material density to vary.

## A fixed harmonic translation

Register the two tori through a translation $a$ of their harmonic coordinates. Use any finite positive measure common to both charts; for the translation-invariant comparisons below use flat area. Let $\theta$ be the smallest principal angle between $V_0$ and $V_1(\cdot+a)$ in that $L^2$ space. Suppose a common positive tensor lies within ordinary relative error $\epsilon$ of both induced metrics, in the sense $(1-\epsilon)g\preceq G_i\preceq(1+\epsilon)g$. The ratio $w_0/w_1$ lies in $[c^{-1},c]$ where $c=\sqrt{(1+\epsilon)/(1-\epsilon)}$. Hence
$$
\|w_0-w_1\|_2\le\frac{c-1}{c+1}\|w_0+w_1\|_2.
$$
For any nonzero vectors in the two spaces the quotient on the left divided by $\|w_0+w_1\|_2$ is at least $\tan(\theta/2)$, by the principal angle and $2\|w_0\|\|w_1\|\le\|w_0\|^2+\|w_1\|^2$. Solving gives $\epsilon\ge\sin\theta$. Thin orthonormal bases give $\cos\theta$ as the largest singular value of their cross matrix. This proof applies equally to finitely many chosen material points with positive weights, when their exact positions and densities are supplied.

## An arbitrary marking-preserving registration

Let an orientation-preserving degree-one diffeomorphism $\phi$ induce the identity on the marked homology. Its lift is $x+v(x)$ with periodic $v$. In the flat metric $H$ the ratio of the singular values of $D\phi$ is at most $K=c^2$, by applying the two metric inequalities to the largest and smallest directions. Use the flat Hilbert–Schmidt norm throughout. The integral of $D\phi$ is the identity, and the integral of its determinant is one. Consequently
$$
\|D\phi-I\|_{L^2}^2=\|D\phi\|_{L^2}^2-2
 \le K+K^{-1}-2 = d^2.
$$
Put $a=\int v$ and let $P$ be the flat Poincaré constant, so $\|v-a\|_2\le Pd$. For a fixed flat unit vector $e$ the metric inequalities give
$$
c^{-1}|D\phi\,e|\le w_1(\phi(x))/w_0(x)\le c|D\phi\,e|.
$$
The triangle inequality and the periodic lift imply
$$
\|w_0-w_1(\cdot+a)\|_2
 \le (c-1)\|w_0\|_2+c d\,\|w_0\|_\infty+
          Pd\,\mathrm{Lip}_H(w_1).
$$
Set $M_0=\sup_{f\in V_0,\|f\|_2=1}\|f\|_\infty$ and $M_1=\sup_{f\in V_1,\|f\|_2=1}\mathrm{Lip}_H(f)$. Both are finite for the given smooth positive densities and positions. Taking the ratio by $(\|w_0\|_2^2+\|w_1\|_2^2)^{1/2}$ proves the necessary condition
$$
\inf_a\sqrt{1-\cos\theta(a)}
 \ \le\sqrt{(c-1+c d M_0)^2+(P d M_1)^2}.
$$
Thus a positive uniform angle gives a quantitative obstruction even when the material registration varies freely in the identity homotopy class. All constants refer to the original surfaces and are independent of both ambient conformal maps, including sequences whose poles approach a surface. Exact common metrics have $d=0$ and force a nonzero common function at some translation. A continuous family of markings beginning at the identity induces that homology action at every phase.

## Prices on the completely thick 75-segment quartic family

The two corrected physical endpoints were sampled by evaluating the inverse harmonic chart, differentiating both Cartesian tangents there and using $\rho=\sqrt{\det G}$ in the determinant-one frame. At 4,087 and 8,633 true evaluated stations the estimated fixed-zero-translation bounds were $0.12561602$ and $0.12561607$. The smallest values over the discrete translation grids were $0.02924212$ and $0.03204325$. Optimizing the periodic cross-correlation of the sampled functions over continuous translations from eight seeds produced $0.02915789$ and $0.02915782$, around $(0.34480689,0.61080515)$. These last values are numerical search results. A rigorous numerical lower bound for all harmonic translations of the true continuous endpoints still requires a verified lower angle and, for near-isometric arbitrary registration, upper bounds for $M_0,M_1$. The original pure geometric tube, exact marked periods and area have their own full-time certificates. The principal-angle condition concerns the two-endpoint *ambient conformal* correction family. General normal deformations change the five functions and can alter its conclusion.

[Principal angle computation](../scripts/r940_eliminate_both_ambient_conformal_maps_and_the_common_density_by_the_actual_principal_angles_of_the_marked_quartic_torus.py), run 48108050241, job 147625105624, artifact 16189357556, 1,063,165 bytes, SHA-256 `2b65f97008e57411aba7fe88f5b68f657c8354372644c5b6979e7efb6d9592fa`.
