# R1348. Continuous one-ppm Gram bound for the extended middle shoulder

For the R1346 Fourier/quintic-Hermite map `435b9cb5ab9b246be28459689fb70dca0bac6995bab3d29c387f5c0a7cceba03` and its prescribed metric `61eac05bf02afe9bf64999cec839fff548cf632ce9ee84c29c2f928cf94d6511`, the relative Gram error has spectral norm strictly less than one part per million at every material angle over the whole closed shoulder band between the stored binary64 endpoints .169 and .440. This concerns the same physical map as R1346, including the C² seam at .224.

Let $D=\operatorname{diag}(A,r)$ and $I_X=DX^{\mathsf T}DX$, with derivative columns in the order $v,q$. The quantity bounded is $\|D^{-1}I_XD^{-1}-I\|_2$. The state stores 713 radial knots, both radial derivatives through order two, three Cartesian coordinates and radial Fourier coefficients from 0 through 128. The real Fourier evaluation uses single weights at zero and Nyquist and double weights at every interior frequency. All real and imaginary components from the stored state enter the calculation. Tiny roundoff left over after reflecting a quarter surface thus carries through the proof.

**Radial certificate.** On each of the 712 physical intervals, let $P,V,S$ denote position and the first two radial derivatives of one endpoint coefficient and $U,W,Z$ those of the other. If $h$ is the span, the six position Bernstein controls are
$$
P,\quad P+hV/5,\quad P+2hV/5+h^2S/20,\quad U-2hW/5+h^2Z/20,\quad U-hW/5,\quad U.
$$
The five velocity controls follow by differences. In particular the middle one is $5(U-P)/h-2(V+W)+h(Z-S)/4$. Multiplication by $ik$ gives the angular derivative of Fourier mode $k$. All these operations and radial restrictions use rational arithmetic on the exact binary inputs. A physical span is subdivided at every interior exact reference, R1339, or additional compact-cubic breakpoint. The R1339 correction uses its rational design coordinates and coefficients, and the final compact correction uses its archived binary64 coordinates and coefficients. The prescribed $A,r$ on each resulting span are evaluated as exact rational polynomials.

Let $a,b$ be downward-rounded lower bounds on the Bernstein controls of $A,r$. Both exceed or equal $1/2$ on every accepted interval. Form the error matrix using constant normalization $D_0=\operatorname{diag}(a,b)$,
$$
M=D_0^{-1}\bigl(I_X-\operatorname{diag}(A^2,r^2)\bigr)D_0^{-1}.
$$
The target relative error equals $(D_0D^{-1})M(D_0D^{-1})$, and both diagonal factors have norm at most one. Each product of degrees $m,n$ is evaluated by the Bernstein weights $\binom{m}{j}\binom{n}{i-j}/\binom{m+n}{i}$. Elevating the three entries to one common degree expresses $M$ as a convex combination of symmetric two-by-two Bernstein control matrices. The kernel checks that the common degree is at most 16.

**Angular certificate.** For any one control matrix and any fixed real unit vector, its quadratic form $f$ is a real trigonometric polynomial of degree at most $d=256$. Write $M_f=\max_q|f(q)|$. The polynomial $z^df(z)$ has degree at most $2d$. Applying the disk maximum principle to it and its reversed polynomial gives $|f(q+it)|\leq M_f\exp(d|t|)$. Cauchy's estimate on a complex circle of radius $2/d$ gives $\|f''\|_\infty\leq e^2d^2M_f/2$. At an angular extremum of absolute value $M_f$ the first derivative vanishes. The nearest of $N=8192$ angular nodes lies at distance at most $\pi/N$. Therefore
$$
\max_{j}|f(2\pi j/N)|\ \geq\ M_f\{1-e^2\pi^2(d/N)^2/4\}\ \geq\ M_f\{1-20(d/N)^2\}.
$$
This bound is independent of both the polarization and the radial control. It is sufficient to verify both signs of the matrix comparison to $B I$ on the finite angular grid, with the **rational** threshold $B=10^{-6}\{1-20(256/8192)^2\}$.

**Arithmetic certificate.** The kernel encloses each root of unity in the first quadrant by repeated bisection of arcs, using the normalized sum of the two endpoint vectors. The coordinates are intervals of integers in units of $2^{-88}$. Exact integer square root floors and upper ceilings enclose the normalization. The code checks that each coordinate interval has diameter below $10^{-17}$. Quarter turns supply the entire grid. Its binary64 table entries are within $3\cdot10^{-16}$ of the exact sines and cosines.

Conversion of the exact rational derivative coefficients to binary64 and a real trigonometric dot product use the following absolute allowances. The checked real-plus-imaginary coefficient $\ell^1$ norm is below 31 after conversion, hence below 32 before rounding. There are at most 129 terms in either real dot product. With $u=2^{-53}$, the product-and-sum bound $260u/(1-260u)$ times 32 is below $10^{-12}$. Including the table, coefficient conversions, the final subtraction and underflow gives less than $10^{-11}$ per evaluated derivative coordinate. Each such coordinate is checked below 3.999 in absolute value. A three-coordinate dot product then acquires less than $2.5\cdot10^{-10}$ of absolute error from its inputs. The positive Bernstein product and elevation weights have sum one. Through degree 16 their conversion and summation contribute less than $2\cdot10^{-12}$ even with all product magnitudes bounded by 48. The two exact target-square controls have checked binary64 magnitudes at most 32. Subtraction and normalization by constants at least $1/2$ keep the total absolute error of each matrix entry below $2\cdot10^{-9}$, the allowance used by the kernel. The final comparison takes each sign, reduces each diagonal margin by this allowance, increases the absolute off-diagonal by it and checks both positive diagonals and a strictly positive determinant with outward binary64 operations. Nonfinite arrays are rejected.

The completed checks covered the physical index ranges [0,80), [80,160), [160,320), [320,400), [400,480), [480,560), [560,680), and [680,712). Their respective numbers of nonempty target-piece intersections were 80, 80, 167, 97, 93, 80, 120, and 32. This covers all 712 physical spans and 749 nonempty radial subintervals. Every scaled positive-semidefinite test passed. By the angular estimate and radial convexity this proves the claimed strict spectral bound over every angle and every latitude of the band. R1346 gives the two-jet data at its interfaces. The question of extending this physical surface all the way to the marked and unmarked caps, and the global reach of any complete extension, remain open.

Reproduce from the R1346 inputs with the published computations on `PYTHONPATH` and one OpenBLAS thread.

```sh
python 199e704e_normal_shoulder_gram.py 61e-central-169-440-j44.npz full-q3.npz
```
