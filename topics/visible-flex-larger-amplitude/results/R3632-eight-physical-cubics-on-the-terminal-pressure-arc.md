# R3632. The terminal increment can follow all eight physical cubics

On arc 61 of R3608 use the additional interior fields in [49214163466](https://github.com/Rogerhu12/math-research-public/actions/runs/49214163466), part 3, at clock indices $61+j/8$, $1\le j\le7$. Interpret the rows as in R3552, interpolate the extra physical increments by the cubic spline with no third derivative jumps at the first and last interior knots and zero endpoint values, and retain the full affine increment of R3608. This preserves the R3532 geometry, including in combination with the twenty-three R3552 cubics.

For the spline in eighth-arc units, use rational vector values $y_0=y_8=0$ and $y_1,\ldots,y_7$ the seven unit vectors. The second derivative rows $B_j$ are determined by
$$
 B_{j-1}+4B_j+B_{j+1}=6(y_{j-1}-2y_j+y_{j+1}),\qquad
 B_0-2B_1+B_2=B_6-2B_7+B_8=0 .
$$
These impose first derivative matching and the two third derivative matches. The one-sided derivatives on interval $j$ equal $y_{j+1}-y_j$ with corrections $-(2B_j+B_{j+1})/6$ and $(B_j+2B_{j+1})/6$. Use R3552's Bernstein controls and four times the sum of the larger affine endpoint allowance and the absolute weighted interior allowances. This covers rounding the exact rational weights and the seven products and additions as in R3552.

[49217944465](https://github.com/Rogerhu12/math-research-public/actions/runs/49217944465) tests these total controls. The position, first and second column bounds in R3516 order are below
$$
 (4.700\cdot10^{-9},9.977\cdot10^{-7},1.866\cdot10^{-7},
 .00064341,.00008078,.00002098).
$$
On 758 strips use R3532's absolute test with its original differential and Hessian caps, retaining the better signed margins of the second run where available and using $.206$ for old stretch. The remaining margins exceed $.00002364$. On the other 23 strips use R3608, taking all time controls and increasing the normalized radial restriction allowance to $2\cdot10^{-9}$ before derivative factors. These margins exceed $.00002175$. The disk is unchanged. This establishes the geometry, with the new metric test separate.

SHA-256 of the interior archive member and curvature report

    654875cfdda8b0802e09e193f6548dfb8271112f6c61b5ffafc5c37814b8e4fb
    68c816d469017984a6e36cf3ed5ef9cdbf08999f480659f7a2c9f72d703ded53
