# R2169. Four unchanged angular coefficients control every finite additive spline correction

**Computer-assisted algebraic assertion.** Let $F_t$ be the exact R2118 movie with $g=F_0^*e$. Add any spatial-$C^2$ vector field $V_t$ that on each of finitely many meridian-angular rectangles is a polynomial in the angular variable with radius-dependent coefficients. One may also include terms polynomial in angle times harmonics up to order 18. Assume the differentiated field has this same representation on each open rectangle. The initial material form remains $g$. For each fixed positive time, any real $\lambda$ and each original meridian cell, the set of material labels with $\det((F_t+V_t)^*e-\lambda g)=0$ has surface measure zero. This includes the additional order-0,1,2 harmonics used to tie the true Cartesian polar jet. The conclusion concerns fixed positive time sections.

## Protected angular coefficients

On an open material rectangle, put $A=dF_t$, $H=dF_0\,dF_0^T$, and $B=dV_t$ in tangent-row notation. A term in the determinant of $(A+B)(A+B)^T-\lambda H$ has four vector factors. The original factors have angular order at most 25. A term involving $B$ has order at most $3\cdot25+18=93$, with a polynomial coefficient in the angular variable. Consequently the four highest even frequencies $k=100,98,96,94$ are independent of $V_t$. Their coefficients are exactly those of $\det(AA^T-\lambda H)$. Distinct exponential frequencies remain independent over polynomials in the angular variable; apply sufficiently many factors $(d/dq-i\ell)$ for each unwanted frequency $\ell$.

In one original radial cell the four protected coefficients are polynomial in radius after clearing fixed nonzero chart factors. To prove the zero-area claim, it suffices to exclude simultaneous vanishing at the cell midpoint. If one coefficient is nonzero there for the fixed $(t,\lambda)$, it can vanish at only finitely many radii in the cell. At any other radius the determinant on each angular subinterval is a nonzero exponential polynomial, with finitely many zeros on its closure. Fubini's theorem and the measure-zero grid boundaries prove the assertion. This part does not require radial analyticity of the perturbation.

## Midpoint and time elimination

For each Cartesian harmonic and time control of one radial cell, denote the two endpoint radial jets by $(a,b,d)$ and $(e,f,h_2)$, and the cell width by $l$. The exact quintic midpoint value multiplied by 64 is
$$
 32(a+e)+10l(b-f)+l^2(d+h_2).
$$
The radial derivative multiplied by $64l$ is $120(e-a)-28l(b+f)+2l^2(h_2-d)$. Use the exact disk-based transition for the final shoulder endpoint. The angular derivative multiplies the value by its frequency. In positive Fourier coefficients one common factor $1/2$ and the common angular-derivative phase $i$ can be suppressed by a constant congruence on both forms. The sine in the second Cartesian component supplies a minus sign in its square or product. These choices and the radial scaling preserve the determinant zeros for all four frequencies.

In each of the three time slabs, write the normalized time as $u$. Use the unnormalized positive-weight degree-25 Bernstein numerator of each tangent. Its angular frequencies $25$ down to $19$ suffice. Let $G_{ab,j}(u)$ be the corresponding degree-at-most-50 numerator of its Gram term of frequency $50-j$, for even $j=0,2,4,6$. Odd deficiencies vanish because horizontal and vertical coordinates have opposite parity. The initial coefficients $H_{ab,j}$ are obtained at $u=0$ of the first slab from the same convention, including the square of its initial weight. The real generalized eigenvalue is changed by a common nonzero scalar after suppressing the time denominators; call the resulting scalar $\mu$.

For each deficiency $d=0,2,4,6$, form $f_d(u),b_d(u),c_d$ as the angular coefficients of $\det G,\operatorname{cross}(G,H),\det H$, respectively. Here $\operatorname{cross}(G,H)$ is the polarization of the two-by-two determinant, so that the coefficient equation is
$$
 f_d(u)-\mu b_d(u)+\mu^2 c_d=0 .
$$
Their degree bounds in $u$ are $100,50,0$. If all four equations hold, then each of the four three-row determinants of the $4$ by $3$ matrix $[f,b,c]$ vanishes. Each such determinant has degree at most 150. In the first interval there is an exact factor $u^3$ in every minor: $G(0)=H$, the first column replacement $f-b+c$ is the coefficient of $\det(G-H)=O(u^2)$, and the second replacement $b-2c$ is the coefficient of $\operatorname{cross}(G-H,H)=O(u)$. The two replacements preserve the determinant. Remove this factor on the first interval; its only excluded phase is the initial one.

## Exact arithmetic and scope

Interpret the stored R2118 binary mantissas and exponents as dyadics and reduce them modulo the trial-division-checked prime $10000019$. The certificate converts time Bernstein polynomials to powers by the integer binomial transform. It computes the harmonic and time convolutions and the four determinants modulo that prime, then their gcd by Euclidean division. The reduced minors have constant gcd in every cell and slab, and at least one has the full degree bound (147 in the first slab and 150 in the others). A characteristic-zero common factor would persist under reduction. Indeed the full-degree minor has unit leading coefficient in the local ring and may be made monic; a common monic factor and the cofactors then reduce by Gauss's lemma and monic division. It would give a nonconstant common factor modulo the prime.

All intermediate convolution products of two reduced coefficients are below $10000019^2$. At most 51 are summed per convolution, at most 14 such sums are accumulated in a Gram term and at most eight in any determinant row. The three triple-minor convolution sums also fit in signed 64-bit arithmetic. Modular gcd divisions use Python integers. Direct bounds on the short scaled Hermite sums and 26-term Bernstein transform are smaller. Positive time denominators, nonzero seam derivative and actual parity are checked from the exact input. The certificate reports 1,056 band cells paired with time slabs and 672 cap cells paired with time slabs, with no failures across all 1,728 pairs.

R2173 gives the stronger finite-graph and repeated-descent consequence when the radial correction is itself piecewise polynomial. The present assertion does not exclude approximation with increasingly subdivided rectangles.

## Reproduction

Restore [high.py](../notes/r2169-172.json) with the R1839 loader. Supply the original R2118 coupled-state.npz from run 48822680241, artifact 16543322183. Use Python 3.11 and NumPy 2.2.6 with one BLAS thread and run high.py. Run 48857530403, job 150239229966, artifact 16561027006. The SHA-256 of upper.json is 554500618f3565da26594b94a9800a61e5bc3fd3731278bfe9049d5a1529ca8b.
