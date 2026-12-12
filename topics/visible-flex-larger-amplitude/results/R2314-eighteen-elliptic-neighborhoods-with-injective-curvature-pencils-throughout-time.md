# R2314. Eighteen elliptic neighborhoods with injective curvature pencils throughout time

**Computer-assisted theorem on the physical R2151 movie.** At all eighteen labels specified below, and on some open neighborhood of each, the upper-half-plane root of the material second form traces a simple rectifiable arc for the entire time interval. This is a continuum-in-time test for the hypothesis in R2286. There is no claim that these neighborhoods meet every positive component.

In native meridian and longitude coordinates write the scalar second form as $(L,M,N)$ in the convention $L+2Mz+Nz^2$. Put $u=L/N$ and $v=M/N$. In each row the form is definite and the listed scalar function is strictly **increasing** with positive one-sided time derivatives on every time slab. A list of radii means one label per radius. Use the binary64 parameters of the code, with the disk radius obtained by multiplying the listed fraction by the physical chart radius. The disk derivatives are with respect to physical radius, including its scale.

|Longitude|Chart|Radii|Increasing function|
|---:|---|---|---|
|.16|Shoulder|$.92 X,.99 X$|$u$|
|.16|Disk|$.05,.30,.60,.92$|$u$|
|.77|Shoulder|$.92 X,.99 X$|$v$|
|.77|Disk|$.05,.30,.92$|$-v$|
|1.32|Shoulder|$.92 X,.99 X$|$v$|
|1.32|Shoulder|$.20$|$v-u$|
|1.32|Disk|$.05,.30,.60,.92$|$-u$|

Indeed for the upper root $\zeta=-v+i\sqrt{u-v^2}$, these coordinates are $|\zeta|^2$ and $-\operatorname{Re}\zeta$. Strict increase rules out a repeated value, including visits on different time slabs. Continuity and piecewise analyticity give rectifiability. At the finitely many radial seams the two second jets agree throughout each clock segment, including their time derivatives. Strict inequalities on the compact slabs persist on small fixed material neighborhoods by continuity. One may shrink and move into an adjacent open cell to have arbitrary spatial smoothness as required for the waves.

### Proof of the clock bounds

Use the exact repaired R2151 basis action. Each coefficient is its stored dyadic value before repair. For the shoulder subtract the degree-five interpolation of all prescribed two-end discrepancies. At the disk edge use the physical radius derivatives and both chain rule coefficients. In the disk the radial polynomial is $y^m P_j^{(0,m)}(2y^2-1)$ with $y=r/R$. The explicit coefficient on $y^{m+2l}$ is $(-1)^{j-l}\binom jl\binom{j+m+l}j$. Derivatives at the selected interior labels follow by polynomial differentiation.

On each of the three original time slabs use the increasing affine coordinate $s\in[-1,1]$. Clear the common denominator of the degree-25 rational basis and the two cardinal systems. For nodes $t_i$ the numerator weights are $w_i\prod_{j\ne i}(t-t_j)$ with alternating half-end weights. The two node counts are 17 and 97. Thus every component of each cleared spatial jet has degree at most $25+16+96=137$. Contract each second derivative with the unnormalized cross product of the first derivatives, using the same clearing factor for the three jets. These three resulting polynomials $a,b,c$ have degree at most 411 and ratios $u=a/c$, $v=b/c$. The common scale used to keep the products finite is immaterial. The physical denominators are the nonvanishing ones of R2151.

Interpolate at the 412 cosine extrema of order 411 by the exact discrete cosine identity, with endpoint factors on both the samples and the extreme modes. Compute $s$-derivatives by the Chebyshev coefficient recurrence. For every resulting series $f(\cos\theta)=\sum c_j\cos(j\theta)$ partition $[0,\pi]$ into 1536 bins. At the centers use its value and angular derivative. For half-width $r=\pi/3072$ the enlargement
$$
 r\left|\sum j c_j\sin(j\theta_{\rm center})\right|
 +\frac{r^2}2\sum j^2|c_j|
$$
covers every value. This applies also to each $s$-derivative series. Directed Arb operations at 320 bits give $ac-b^2>0$ throughout every reported row and verify the sign of the selected combination of
$$
 u_s=(a_s c-a c_s)/c^2,\qquad
 v_s=(b_s c-b c_s)/c^2.
$$
The code uses flags 0 through 3 for positive derivatives of $u,v,u+v,u-v$ and 4 through 7 for their negatives. Only the strict flags common to the entire interval are used here. The other trial labels do not enter the proof.

[pencil.py](../scripts/r2314/pencil.py) prints the program. Run SECTION 0–5 with the R2162 dependencies and python-flint 0.8.0. [Run 48920949473](https://github.com/Rogerhu12/math-research-public/actions/runs/48920949473), ZIP identifiers and SHA-256:

~~~text
Pencil2 0 16594442860 1e2d6aa93c9ae9b3b7bb53839079deaec4c7d5d2d0964cbea969f65f12e4dd56
Pencil2 1 16593868320 ccb4472c7954b534fdf793dff7c424fa0ce2d7b0804ca04497aace16d7383315
Pencil2 2 16593922187 74a4a5b45371303c3133c4cd7d30d761884e910a5d4c76f88022d44eba001f47
Pencil2 3 16594472851 fb19d34fbffa7768e75ed6844fefe50c7bc91609c877a7c0926f393e2bf23ffd
Pencil2 4 16593492952 8636598cae76bfd1ab988d3edd6eac48eb2b9182cf0ff0acccb3df8a3478e51a
Pencil2 5 16593432910 54de68d128ff777756c23bd6345bd46456bdc2780d8fdade6e32ca99440d4e78
~~~
