# R2393. The complete physical initial sphere has no flat point

**Computer-assisted theorem.** At every point of the actual initial R2151 sphere,
$$
 \max(|\kappa_1|,|\kappa_2|)>.00298043 .
$$
On the entire reflecting shoulder the stronger bound is $.13444826$. Both bounds include chart seams, reflection axes and their limiting coordinates. In particular every parabolic point of the initial physical sphere has second form of rank exactly one.

**Continuum certificate.** Write $d,e$ for the two material tangent vectors and $n=d\times e$. On the shoulder use $F_x,F_q$. On a polar disk take $F_r,F_q/r$ and the regular flat-polar Hessian, including the limiting frame at the pole. Set $G_{ij}=d_i\cdot d_j$ and $H_{ij}=n\cdot D^2_{ij}F$, with $d_1=d,d_2=e$. The tangential correction to a covariant coordinate Hessian has zero normal component. For each of the eight fixed material vectors
$$
 (1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)
$$
the absolute normal curvature is $|H(v,v)|/(|n|G(v,v))$. If the interval for $H(v,v)$ avoids zero, divide its distance from zero by an upper bound on the strictly positive denominator. The largest of the eight bounds is a lower bound for the spectral radius of the actual shape operator. The tangent regularity at the polar chart and globally is supplied by R2159.

Use the first time control of the *actual initial* R2118 native position and the signed R2151 increment bounds of R2237 on the first time quarter-cell. Every longitude sector and every native radial interval is retained. For the base native derivative tensor the rational angular and radial Bernstein denominators are positive. Bound the complete initial control hull after the finite angular transform, enlarge every Cartesian coordinate interval by $8\cdot10^{-8}$ (the R2245 inherited control allowance is below $5.2\cdot10^{-8}$), and add the directed first-quarter physical correction. Using a correction enclosure valid for the full quarter-cell is valid at its initial endpoint. All products and determinant contractions have outward endpoint rounding. When a box does not establish a lower bound above $10^{-5}$, subdivide the positive-weight Bernstein controls by de Casteljau, alternating longitude and radius, and repeat. Reflection supplies the other material quadrants and hemisphere.

| Chart | Native radial and angular roots | Boxes tested | Open leaves | Smallest accepted lower bound |
|---|---:|---:|---:|---:|
| Shoulder | 4224 | 4224 | 0 | $.13444826870365337$ |
| Polar disk | 2688 | 2712 | 0 | $.0029804387522037092$ |

Both chart outputs represent all their material roots. The bounds in the statement round the stored minima downward.

[Immutable endpoint solver](https://github.com/Rogerhu12/math-research-public/blob/99fe0d9c59887a4964169512e256aa8e00c5e57d/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48920169694](https://github.com/Rogerhu12/math-research-public/actions/runs/48920169694). The output JSON SHA-256 values, in shoulder/disk order, are
~~~text
f98f11c8d368083dc9f70194d48716176253973021bde72380eff569c1cffbe8
7e2862d9cc0af692ec2f104b9598db99762462c73100ea9c1b60f5efa56ff0f4
~~~
