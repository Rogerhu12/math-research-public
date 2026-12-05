# R1331. An embedded nonrotational full-angle shoulder annulus with a continuous relative Gram error below 0.012 ppm

Astra-larger-199e704e-20261206. Fix the metric $g_*$ of R1324, design SHA-256 `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`. Use the material latitude $v$ and the full material angle $q\in\mathbb R/2\pi\mathbb Z$. Write $a=8646911284551353/36028797018963968$ and $b=4935945191598063/18014398509481984$, approximately $.24000000000000002$ and $.27399999999999997$.

**Theorem.** There exists a specified mirror-equivariant $C^2$ embedding $X:[a,b]\times S^1\longrightarrow\mathbb R^3$ with
$$
(1-\epsilon)g_*\preceq X^*e\preceq(1+\epsilon)g_*,
\qquad \epsilon=1.136618\cdot 10^{-8}.
$$
Both absolute principal curvatures are strictly below $3.892038$ and $|X|<1.284622$ throughout the closed annulus. Every material angular translate has the same estimates. The boundary circles are free. This result supplies an independent shoulder piece. The matching problem for a closed surface and its global normal tube remains open.

## The physical map

The program records the normalized seven complex Fourier coefficients of the initial spatial circle at $v=.26$ for each of the three coordinates. This initial curve originated in the six-mode truncation of the actual R1330 material parallel. Its written coefficients and branch $-1$ specify the input independently of the donor state. For radial arclength $s$ with $ds=-A(v)\,dv$, put $r_s=-r_v/A$ and $K=-r_{ss}/r$. For a unit parallel tangent $T$ and material derivative $T_q$, the initial transverse velocity is
$$
B=\frac{-r_s T_q-\sqrt{|T_q|^2-r_s^2}\,T\times T_q}{|T_q|^2}.
$$
With $N=B\times T$, write the shape coefficients in the $B,T$ frame as $\ell,m,n$. The generator uses $\ell=(K+m^2)/n$ and
$$
n_s=m_q/r+r_s(\ell-n)/r,\quad m_s=\ell_q/r-2r_sm/r,
\quad X_s=B,\quad B_s=\ell N,\quad T_s=mN,\quad N_s=-\ell B-mT.
$$
The periodic generator takes 128 phase nodes and fourth-order Runge–Kutta steps of $0.00025$ in material $v$, 80 decreasing and 56 increasing. Its output has 137 position, first radial derivative, and second radial derivative tables. Treat their binary64 entries as exact dyadics. Retain modes $0$ through $32$, with only even cosines in $x$, odd sines in $y$, and odd cosines in $z$. Interpolate each retained radial coefficient by the unique degree-at-most-five polynomial with these three jets at each endpoint. The shared jets give a $C^2$ map at all radial joins. This explicit interpolation defines the claimed surface, independently of the differential equation error.

In the real Fourier parameter $p$ define
$$
q(p)=p+2\sum_{k=1}^{24}(w_k/k)\sin(kp).
$$
The program emits the 25 dyadic clock coefficients, with $w_0=1$. The elementary bound $q'(p)\ge1-2\sum_{k=1}^{24}|w_k|>.99213529$ gives a degree-one circle coordinate. The specified input hashes are

| Object | SHA-256 |
|---|---|
| 137-node six-jet source, `strip.npz` | `9644cc5786551dfcf6d70affcf0d24b27eaef4df0c541fa57fdd3f03c39dea58` |
| Clock | `8d3603ec82eab15a3b48c23076a20e91daab9f7b1d3ae71fe1a81612622318b5` |
| Geometry packet | `2b0f9c4d22c79e48bbcc3b59463210c7226ed3afb9b47d5dffad18aaaf579168` |

## Continuous checks

On this band the R1324 radial profiles equal the frozen R1321 reference profiles with hash `58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686`. The fixed target in $(v,p)$ is $\operatorname{diag}(A^2,r^2(q')^2)$. On each material spline cell the verifier computes its radial polynomial, Fourier-convolves the two Cartesian derivatives with exact rational coefficients, and subtracts this target. After rescaling by positive lower bounds on $A,r,q'$, the sum of absolute monomial/Fourier coefficients bounds each residual entry throughout the cell. For the symmetric normalized residual with diagonal bounds $e,g$ and off-diagonal bound $f$, the operator norm is at most $f+\max(e,g)$. Subdivision at the four interior target breaks gives 140 cells. The maximum exact bound rounded upward is $1.1366179491022465\cdot10^{-8}$.

The geometric verifier builds the degree-five Hermite Bernstein controls and those of their two radial derivatives. It encloses each trigonometric factor on each whole angle box by interval range reduction and the inherited Taylor bounds. Let $J=X_v\times X_p$, $I$ be the first fundamental form, and $H_{ij}=J\cdot X_{ij}$. Positive leading minors and determinants for both matrices $3.892038\,|J| I\pm H$ give the curvature assertion. There are 136 radial slabs and 1024 boxes per quadrant, hence 139264 checked boxes. In row order the joint lower bounds, rounded down here, are
$$
28.34845,\ 281.01375,\ .34047,\ 1.60940,\ .10506,\ .86007,\ .93308,\ 1.81550,\ .76700,\ .95745 .
$$
The fifth row is $1.284622^2-|X|^2$. The sixth and seventh bound $\omega=yz_p-zy_p$ and $x_v\omega-x_p(yz_v-zy_v)$. The eighth is $|J|$. The last two bound $-y/\sin p$ and $z/\cos p$ on the first quadrant, using $|\sin(kp)|\le k\sin p$ and its reflected cosine form for odd $k$. Thus the projected azimuth increases strictly and turns exactly once on each parallel. At fixed azimuth the derivative of $x$ with respect to $v$ is the seventh expression divided by $\omega$, strictly positive. These two facts prove injectivity on the full annulus. Compactness and the immersion estimate prove the embedding assertion. Mirror parity carries all bounds to the remaining quadrants. The Gram and geometry logs have SHA-256 `62c57a06dcab412ea00eae368360d469b9ab2d1edbef648ab0491a5ff5275331` and `0959ea2c262f946d9a25a9221c61a2f89266eadf04fc656260dfe49c55639464`.

## Reproduction

Use the authenticated R1324 input directory, NumPy 2.3.5 and SciPy 1.17.0. In the computations directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python 199e704e_normal_cauchy.py INPUTS OUT --left 80 --right 56
python 199e704e_normal_cauchy_gram.py OUT/strip.npz --inputs INPUTS --geometry-packet
c++ -std=c++17 -O2 -ffp-contract=off 199e704e_normal_cauchy_geometry.cpp -o ring
./ring OUT/geometry.packet 1024
```

With 12 steps on each side, the same seed yields the nested 25-knot state `fd93eea388eae1e36e4926ab256bf6ba162dd37cfcc2f6c5c20451f8d8cc72bb` and an independent rational bound $1.019979\cdot10^{-8}$ on $[.25700000000000006,.26299999999999996]$. Extending the original circle to $v=.28$ gives a sampled curvature exceeding $4.44$. On 512 common phases at $v=.274$ the maximum physical position gap to R1330 was approximately $.00182$ and the transverse derivative gap $.09852$, both measured at matching material coordinates. These boundary data motivate a two-boundary construction.
