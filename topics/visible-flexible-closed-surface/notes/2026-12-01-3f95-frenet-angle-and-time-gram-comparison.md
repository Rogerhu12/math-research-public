# Full-angle and full-time Gram on the exact-foot field

The position archive `f1058e0d5df175ffb5a9d9b5ad0d7a16873488c490c0eacf987190d40033662d` has 512 angular modes, time degree 16 and 328 quintic meridian cells. Its fixed full target is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. This calculation uses the literal stored finite correction and the true R449 curve and frame.

For $v\ge 3/50$, the material angle of the ruling foot equals the body angle. Write $g$ for the even R449 angular transition and $R=51/50$. In the orthonormal basis $e,T,n$ write $c=\lambda\beta$ and $A$ for the stored correction. The two physical derivatives of the position are

$$
 V=(r',0,z')+A_v,\qquad U=(-cz,r-\lambda z,c(r-R))+A_\theta+\Omega A,
$$

where $\Omega(x,y,z)=(-y-cz,x-\lambda z,cx+\lambda y)$. These formulas use material radial and angular derivatives of one position. Ambient rotation of the entire wedge and reflection at the other shoulder preserve its Gram matrix.

The finite comparison truncates the degree-nine gate at angular mode 3072. Only multiples of three occur. Six transition arcs each contribute the endpoint jumps of its fifth through ninth derivative. Integrating the Fourier coefficient piecewise and summing a decreasing tail gives

$$
 \|g-g_P\|_\infty\le\sum_{j=5}^9
 \frac{6\left(|H^{(j)}(0)|+|H^{(j)}(1)|\right)}
 {3\pi j (11/100)^j P^j},
$$

with $H(x)=126x^5-420x^6+540x^7-315x^8+70x^9$. The native coefficient $c_0$ is analytic on $|\operatorname{Im}\theta|\le0.1$. Indeed the real speed has positive principal square root and the complex extension on $|\operatorname{Im}\xi|\le0.2$ satisfies $|w/k-1|<0.006$. Invert the primitive about each material angle with a contraction on a radius-$0.05$ disk. On the resulting strip $|c_0|<0.25$. Truncating at 288 costs at most $0.5\exp(-28.9)/(1-\exp(-0.1))$. The real root in the R449 shooting law differs by at most $1.35703\times10^{-8}$ from the degree-seven Chebyshev polynomial in the coefficient source. This is the directed 1024-panel, 40-angle, degree-19 residual check in `3f95_strong_waist_rim_shooting_polynomial.cjs`. Its minimum derivative was $4.18863352800752\times10^{-5}$ and its full-parameter residual upper bound was $5.684058894265874\times10^{-13}$. Together these estimates give $|\delta\lambda|<2.938\times10^{-11}$ and $|\delta c|<6.858\times10^{-10}$. The true shooting root and the literal position remain unchanged.

Every coefficient failing the D3 period or the reflection parity is retained in an error bound for the literal file. For each temporal coefficient and radial Bernstein control, evaluate the entire omitted trigonometric polynomial. At an arbitrary time fix its time weights and a unit supporting vector. The angular Bernstein inequality, then the convex hull in the common radial control index, bounds its full norm. This is considerably sharper than summing the absolute values of all omitted angular coefficients.

On each radial cell the degree-seven Taylor approximants of $r,r'$ use the radius-$1/5$ complex disk. The height is quadratic on this region. In the Gram difference the degrees are at most 14 radially, $2(16+7)$ temporally, and twice the combined frame and stored angular degrees. At the global norm maximum of either sign fix a unit Rayleigh direction. The three one-dimensional Bernstein norming factors multiply. The coefficient enclosures above, the componentwise control arithmetic, and the omitted material coefficients enter the tangent matrix comparison on both sides of the sampling inequality.

The complete cells 324, 325, 326 and 327 cover $0.81\le v\le0.82$ at every angle and every phase. Their joint bound is **$7.893015671\times 10^{-7}$**. The largest underlying sample was $2.464579737\times10^{-7}$. The comparison used 38 meridian subdivisions, 16,384 angular nodes in the period-three variable, and 104 time subdivisions. The norming factor was $1.80441422$. Sources are `3f95_strong_waist_straight_frenet_gram.py` (SHA-256 `8bcf35d702d3e41e3f2b15f304cba32bae31a2550c96f7e07968fc087ad5e3f9`) and `3f95_strong_waist_finite_frenet_coefficients.py` (`91a58a43ab862c49ee66366dc52d2c7bfc741c1dcaefd58baa9203aa662d61cb`).

Near the rim the material foot and longitude differ. A separate rational control estimate for its actual implicit coordinate gives $6.53588087855\times10^{-7}$ on the union of the first two radial cells, $0\le v\le 1/200$, including the exact moving interface and its two derivatives. On the third cell that elementary estimate exceeds the tolerance. The remaining subdomains require their own enclosures.

```sh
node scripts/3f95_strong_waist_rim_shooting_polynomial.cjs 1024 40 19
python scripts/3f95_strong_waist_straight_frenet_gram.py foot-straight-512.npz --cache c.npy --start 324 --end 328 --grid 38 16384 104 --gate 3072
python scripts/3f95_strong_waist_rim_control_strip.py foot-straight-512.npz --cache c.npy --cells 5
```

