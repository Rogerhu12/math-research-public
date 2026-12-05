# R1332. The total area of the 0280 body excludes one ppm for every material map

For the 0280 physical core of [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md), every parametrization on the complete fixed R1324 metric has relative operator Gram error greater than \(67.53\cdot10^{-6}\). This holds for every smooth cap replacement whose two boundary curves and the intervening physical surface below the cuts remain the specified ones. In particular, changing only the transverse roll on the R1324 body preserves the obstruction. This statement fixes the physical core. A different core requires its own physical integration.

Let \(dA_X,dA_*\) denote induced and target area. An everywhere relative Gram bound \(\epsilon\) puts both relative eigenvalues below \(1+\epsilon\). Taking the square root of their product and integrating yields \(A_X\le(1+\epsilon)A_*\), independently of the material chart. We prove
\[
 A_X/2>8.612866353353,\qquad A_*/2<8.612284761757 .
\]

## Physical lower bound

Both reflected shoulders agree with the specified world up to the true partition cut \(t_c\in(.9939,.994)\). This follows from \(v_t>.671\), \(v(1,u)=1\) and the R1324 physical gate beginning at \(v=.9965\). If \(C=X(t_c,\cdot)\), Stokes' theorem bounds the area of each whole subsequent polar disk below by its oriented planar projection \(\frac12\oint_C(y\,dz-z\,dy)\) in the inherited orientation. Folding, the particular polar interpolation and a marker on the disk can only increase the area above this signed projection. Reflections give all four native quadrants and the other shoulder. The two polar fillings can differ.

On an interior parameter rectangle let \(s\) be the local packet radial coordinate, \(u\) native radians, and \(B=X_s\times X_u\). At the midpoint choose the vector of componentwise midpoints of the enclosed \(B\), divided by an outward upper bound on its norm. The resulting constant \(n\) has norm at most one. The area of the rectangle is at least the integral of \(f=n\cdot B\). Applying the one-dimensional midpoint remainder in each coordinate gives the lower bound
\[
 |Q|\left(f(c)-\frac{(\Delta s)^2\sup_Q|f_{ss}|+(\Delta u)^2\sup_Q|f_{uu}|}{24}\right).
\]
For instance \(B_{ss}=X_{sss}\times X_u+2X_{ss}\times X_{su}+X_s\times X_{ssu}\). The authenticated third-order Cartesian jet supplies both bounds over the entire rectangle. Piecewise third derivatives suffice since the second jets are Lipschitz. The one-dimensional boundary flux uses the same remainder on \(y z_u-z y_u\), with second derivative \(y_u z_{uu}-z_u y_{uu}+y z_{uuu}-z y_{uuu}\). All dyadic subdivisions and selected centers are exactly representable. The outward angular widths and sums use the original interval arithmetic. The width of each radial subcell is at most .0015 in native \(t\).

## Fixed metric upper bound

On the modified terminal span [R1329](R1329-a-compulsory-bend-and-a-constructive-gram-correction-at-the-rolled-axes.md) gives \(r_{58}-(\rho+\int_v^1 A)=x^3(B-Cx/4)\ge0\), where \(x=1-v\le.0035\). Thus the beta blend satisfies \(r_*\le r_{58}\) and leaves \(A\) unchanged. On all 129 fixed reference cells the authenticated generator encloses the exact coefficients in local \(z\in[0,1]\). Multiply each coefficient pair from \(A,r_{58}\), divide by \(i+j+1\), sum, and multiply by the cell width. Directed endpoint arithmetic followed by rational summation bounds the integral from above. On either original cap the three marks of height \(10^{-8}\) and radius at least .0006 give \(|\nabla B_{mark}|\le3(5\cdot10^{-8}/.0006)=1/4000\), including the unmarked case. Each target cap contributes at most \(\pi\rho^2(1+(1/4000)^2/2)\). This gives the claimed upper bound even if both caps receive the larger allowance.

## Actual receipt and replay

The original 8,426,911-byte physical packet has SHA-256 `4462ac696f8d71f9db4d89e51bd0540faf5ab07c1dafe6ad42702f49e812bf9a` and is the member `physical.packet` of [R1320's original artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47479330098/artifacts/15915213652). Use the same extracted, authenticated inputs as R1324. Build in `computations` and give each shard the full packet. The cut is after the dyadic fraction chosen by the program in piece 187. The printed lower endpoint of its native coordinate is .99398408843785035.

```sh
g++ -O2 -std=c++17 -ffp-contract=off 199e704e_projected_area.cpp -o projected-area
for j in $(seq 0 15); do
    ./projected-area physical.packet "$((16*j))" "$((16*j+16))" 1 .0015 994 > "part-$j.log"
done
OPENBLAS_NUM_THREADS=1 python 199e704e_fixed_area.py INPUTS
```

Each entry is the program's lower binary64 endpoint, printed with round-trip precision, including the four-quadrant factor. All 256 angles returned. Sum with exact rationals using `Fraction(float(word))`.

```text
0.55122666482812444 0.54854761450934886 0.54598644842383559 0.5435169808023641
0.54223473542489564 0.54169453953674696 0.54319975481452931 0.54227526138230708
0.5376963837315335 0.5355437636483602 0.5341685779791181 0.52992824961217344
0.52884983529379659 0.52704026029067441 0.52635924115939625 0.53459804191679861
```

The independent floating three-grid shoulder integration gave +89.649931626, +89.649931764 and +89.649931767 ppm before the attached caps. The certified whole-surface bound above uses the projected polar fillings and directed remainders. The remaining construction requires spatial variation in the shoulder; a normal perturbation supported away from the cuts changes area at first order by the integral of its speed against the signed twice-mean-curvature density.
