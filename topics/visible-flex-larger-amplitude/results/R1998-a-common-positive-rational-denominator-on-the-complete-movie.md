# R1998. A common positive rational denominator on the complete Cartesian motion

**Exact reduction and numerical evidence from the three degree-eight sections.** The measured maximum over the three normalized entries drops below 142 ppm on the larger spatial input. This remains a large metric error. The parameters of the time law and the initial surface are chosen jointly.

## Finite formula

Use the two charts of [R1942](R1942-cartesian-displacements-through-the-whole-disk-and-the-actual-shoulder.md), the analytical linear interpolation $P_0+t(P_1-P_0)$ and the global linear position operator $U$ there. Take position interpolation times $t_i=(1-\cos(i\pi/n))/2$ and Lagrange polynomials $\ell_i$. Write
$$
  D(t)=\sum_{j=0}^k b_j {k\choose j}t^j(1-t)^{k-j},
  \qquad b_0=1,\quad b_j=\exp(3\tanh p_j)\quad(j>0).
$$
The field is
$$
 X(t)=P_0+t(P_1-P_0)+U\sum_{i=0}^n w_i(t)c_i,\qquad
 w_i(t)=\ell_i(t)D(t_i)/D(t).
$$
The denominator is at least $\min b_j>0$. Since $k+1\le n$, the numerator of the **whole position** has degree at most $n$. The weights sum to one by interpolation of $D$. At every position node they still select just the corresponding row, independently of the denominator. Thus the seed of [R1966](R1966-free-intermediate-material-amplitude-in-the-complete-movie.md) is included exactly by evaluating its degree-six correction at these nodes and setting all $p_j=0$. The rational positions satisfy the same homogeneous two-jet constraints for every time.

In the nonlinear solve use the $2n+1$ degree-doubled time nodes, including both ends. When $h=\partial_p\log D$ the differential rule is
$$
                      \partial_p w_i=w_i(h(t_i)-h(t)).
$$
For the local spatial coefficient vector let $B=\sum_i c_i \partial_p w_i$ with column vectors $c_i$. In the normal equations the local derivative block $A$ therefore contributes $AB$ to the new columns. This includes its cross products with the signed initial block. The denominator does not vary the initial position at fixed coefficients. The same compression as R1962 applies before adding each time to the normal matrix.

## Error test

Use each output's own first form at zero and the diagonal normalizations $E_0,\sqrt{E_0G_0},G_0$ for the radial, mixed and angular entries. For any signed normalized error $e$ at a fixed material point put $A=eD^2$, $B=D^2$. Both are polynomials of degree at most $d=2n$. With $t=(1-\cos\theta)/2$, recover their cosine coefficients $A_j,B_j$ from the $d+1$ extrema. For $M=16d$ let $p$ be the largest $|e|$ at $\theta=i\pi/M$ including the ends. Then
$$
 \max|e|\le p+\frac{\pi^2}{8M^2(\min b_j)^2}
             \sum_{j=1}^{d}j^2(|A_j|+p|B_j|).
$$
Indeed both signs of $\pm A-pB$ are nonpositive on the grid. At each one's maximum the derivative vanishes, including at the ends by the cosine representation. Taylor comparison with the nearest grid angle bounds the positive part using the indicated second derivative sum. Divide by the lower bound for $B$. This is exact for exact inputs and arithmetic. [R2026](R2026-a-rational-phase-grid-for-the-full-space-time-relative-gram-operator.md) also gives a multiplicative test of the full operator.

## Actual continuations

Native run 48778304572 at 5c197b1c41d3d58aacd8df7b4cec2806e5d87fcd. Use [the source expansion](../scripts/r1998/source.py) with R1966 dependencies, WORD 0, PART waist, SECTION as listed. Keep its spatial discretizations, endpoint chord residuals with weight .64, zero interior chord weight, and soft guards. Use the indicated scale $\eta$ of $v\sqrt{1+(v/\eta)^2}$ in the design objective with fixed seed normalization. Use 119 shoulder and 62 disk radii and 288 full-circle angles for the independent time check.

| Section | R1966 source | $n,k$ | $\eta$ | Accepted | Measured radial, mixed, angular in ppm | Time estimate in ppm |
|---|---|---|---|---|---|---|
| 0 | 0 | 8,6 | .000094 | 78 | 247.04,139.76,166.73 | 247.32 |
| 1 | 0 | 8,1 | .000094 | 78 | 252.11,129.32,167.39 | 252.16 |
| 2 | 2 | 8,6 | .000130 | 64 | 141.58,69.61,87.66 | 141.66 |

The centered differential checks at step $10^{-8}$ have scaled errors below $2.09\cdot10^{-8}$. All three peaks occur in the radial entry on the disk side of the seam. Their $(t,y)$ are respectively $(1,.983514)$, $(.432710,.989428)$, $(.438795,.958158)$. At the seam itself the corresponding estimated maxima over the entries are 100.13, 104.48 and 45.82 ppm. Improving just the boundary data would leave substantial interior error. The last film has sampled initial diameter 3.29768 and the two marked half-chords 1.33349983 and .66650020. This is separate from a continuum diameter or tube proof. These designs do not demonstrate fixed-metric refinement. The degree-ten section of the same run is separate from the three degree-eight comparisons.

Uncommitted output archives in table order with ZIP SHA256

- 16521345239  a22bd21cdec63693ff156bff9d17cb174595c234b829d726a3553260798e05d3
- 16520151236  54b20b2b8ef6976bdba833d0edaa5eeee773d3d940fc98f6e2a68854f105ca61
- 16522180438  65805c7d3fd0200d2afa6efb332cf05d02cd64a4b4ea265524985c3b32593fa0
