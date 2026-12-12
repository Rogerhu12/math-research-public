# R2990. Strict simultaneous refinement on the entire terminal interval of the thirteen-pose reference

On the R2918 terminal interval $[.972,1]$ with its one fixed initial metric $g'$, write $E_{j,h}$ for the supremum over time, material and directions of the relative spectral error in ppb. Then
$$
 E_{0,4}>3.471,\qquad E_{1,4}>3.495,\qquad .55384<E_{1,8}<2.15.
$$
This is a strict simultaneous improvement of radial, angular and time resolution and a strict improvement on the middle spatial grid alone. The two meshes have distinct moving positions, and the assertion leaves their geometric connection to the rest of the movie open.

The lower bounds are R2918. For the upper bound on mesh $(244,142,69)$ use the same two displacements and seven interior fields of that result. Use exactly the stored cosine-cardinal position correction, with the background $P$ of R2151 unaltered. Test 85 times with $u=(1-\cos(j\pi/84))/2$ rounded as in the script, $u$-error below $10^{-13}$. The R2698 signed spatial tests at multiplier $10^9$ with the actual combined coefficients give error below 1 ppb on the entire material sphere for each time. Both signs pass every cell of each chart with post-reserve margins greater than .03077. The script checks mass and radial tails before the same integer convolution as R2698.

**A lower degree norming test.** For an arbitrary $g'$-unit vector use R2618 on the unbroken interval and transfer from $g$ by R2818. It gives approximants $A,B$ to $dP$ on that vector with degrees 31,27 and errors below $1.002\cdot10^{-13},1.002\cdot10^{-9}$ respectively. Let $V$ be the correction tangent of degree eight. Test
$$
 H=|A+V|^2-1-|A-B|^2.
$$
This has degree at most 58, since the term quadratic in $A$ cancels. The subtracted square costs below $1.01\cdot10^{-9}$ ppb. The full replacement cost at the test times is below $.000201$ ppb since the true tangent has length below $1.000001$. By R2558, the norming factor is bounded by
$$
 \sec(58(\pi/168+10^{-6}))<2.145.
$$
Indeed the nearest exact cosine angle is within $\pi/168$, and by the cosine difference identity rounding in $u$ changes the angle by less than $\pi\sqrt{10^{-13}}$. Hence $|A+V|<1.000001$ throughout. Restoring the square and the true tangent gives error below $2.145(1+.000201)+.000201<2.15$ ppb.

[Run 48994293165 source](https://github.com/Rogerhu12/math-research-public/commit/27d6d064fa5a51b8ad8b681deaf5e81969a3be26), level 1, $h=8$, all six parts. Input array of R2918 from run 48986320968, archive 16625405627, state SHA-256 `a66514bc7a310f572b7bbb03a95675c99dd436a7f25ec81cf8e7f8e31acd4b87`. Report SHA-256 in order

```
0cde48be02dabde04d536ac99628d90d49659df7d7ec0364a7d78b72fff0c165
ca9b00c7eb96e6e9b0dc2d493a7f6f54e8fe4da9e8631e9f5bf6df280fe7ccbc
5775077462588ea65e24808199da2268f61024707bc1b29de13490ab6d0444d3
35c3cd13142318b80963e7a001de94735f5ddef3494a4892e21cd7b7bca5cb45
56235b445d3740978d6e3af7d0ad7d6156a0888259319d5ab37fe18a0b5fd1f2
02db0010ce1ab2b0c32d33eb0fdf36d25c99ef0bf4a3255bb1944dd09125e6ac
```
