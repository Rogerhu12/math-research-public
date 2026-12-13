# R3256. A polynomial test for both signs of the complete material price

**Proved test.** The proposal motions of R3204 have a pronounced difference between spatial grids on intervals 190 and 191. Here is a test on the spatial cells themselves. It retains both derivative squares, the entire material label projection, and all nineteen degrees in physical time. The only scalar approximation required to remove the Gram denominators is to the area of the **fixed initial** surface. It can be checked without a square root. The test is sufficient for passing to continuum prices. It has not yet been applied to all the spatial cells.

## Removing the projected label

Write $N=10^9$, $X=F_0$ and take $A=P$ of R3116, or the Cartesian base $A=P+U$ in R3244. Use any common oriented directional frame on a regular chart, with the same directions for the initial and moving coframes. Take derivative vectors as **columns**. Write
$$
 E=dX,\qquad G=E^TE,\qquad J=E_1\times E_2,\qquad D=J^TJ=\det G .
$$
For any position $Y$ use the symmetric matrix
$$
 T_Y(i,j)=(Y_1\times Y_2)\cdot Y_{ij}
$$
in this frame. Any reference connection works since the changes of second derivatives are tangent to $Y$. The triple product used in the normalized price on a general frame is $T_A/\sqrt D$ as a quadratic form. The denominator comes from changing the two cross-product directions to a positive orthonormal basis for $g_*$.

Measure $h,W,V$ in nanounits, with $V=\Pi_X W$ and $h$ the material height on $A$. Set
$$
 s=W^TJ,\quad B=D E^TdW+sT_X,\quad
 z=W^TE\,\operatorname{adj}(G)\,T_X,\quad
 L=\begin{pmatrix}B\\z\end{pmatrix},\qquad
 K=\operatorname{diag}(DG,D^2).
$$
Then
$$
 E^TdV=B/D,\qquad
 D\,dV^TdV=L^TK^{-1}L.                                     \tag{1}
$$
Indeed $V=W-(W\cdot n)n$ with $n=J/\sqrt D$. We have $E^Tdn=-T_X/\sqrt D$ and $dn=-EG^{-1}T_X/\sqrt D$. This gives the first identity. Differentiating $n^TV=0$ gives $n^TdV=z/D^{3/2}$. The two orthogonal parts of $dV$ therefore give $B^T\operatorname{adj}(G)B/D^3$ and $z^Tz/D^3$ in the square. In particular (1) uses no derivatives of the area ratio.

## The signed tests

Choose a positive function $p$ on the initial spatial cell satisfying
$$
 (1-\eta)^2D\le p^2\le (1+\eta)^2D,\qquad 0<\eta<1 .
$$
Write
$$
 C=N D\,(dA^TdA-G)-B-B^T-2h p T_A+D\,dh^Tdh/N .
$$
Here $dh$ is a row. Dividing $C-N^{-1}L^TK^{-1}L$ by $D$ gives exactly the R3188 polynomial comparison in ppb with the substitution $1/\sqrt D\mapsto p/D$. For testing both signs against $a$ ppb one may use just two by two matrices:
$$
 -aD^3G \preceq D^2 C-(B^T\operatorname{adj}(G)B+z^Tz)/N
 \preceq aD^3G .                                               \tag{2}
$$

The following alternative reduces spatial degree. For contraction require
$$
 \begin{pmatrix}
 aDG+C & 10^{-5}L^T\\
 10^{-5}L & K/10
 \end{pmatrix}\succeq0 .                                        \tag{3}
$$
Its Schur complement is exactly the lower test. For expansion take any three by two matrix function $Z$ and require
$$
 aDG-C+(Z^TL+L^TZ-Z^TKZ)/N\succeq0 .                           \tag{4}
$$
The omitted positive term is $(Z-K^{-1}L)^TK(Z-K^{-1}L)/N$. Thus (4) is sufficient and the loss is **quadratic** in the approximation to $K^{-1}L$. The choice $Z=0$ is always available. A more precise simple choice on a spatial subcell uses the two endpoint values of $K^{-1}L$ at one spatial center, rounded to dyadics and linearly interpolated in time. No accuracy assumption on this proposal enters the proof of (4).

If the base directional derivatives through order two and the field jets have spatial polynomial degrees at most $d$ in a coordinate, and $p$ has degree at most $2d$, then (2) has degree at most $14d$. The matrices in (3) and (4) with this spatially constant $Z$ have degree at most $8d$. In fact the bounds for $D,T_Y,B,z,K,C$ are $4d,3d,6d,7d,8d,6d$. In physical time, $K$ and $D$ are constant, $L$ and the proposed $Z$ affine and $T_A$ of degree at most eighteen. All tests therefore have degree at most nineteen on every interval. Both signs hold throughout a polynomial cell if the Bernstein matrices of the respective positive differences are positive semidefinite on every control index, with numerical remainders subtracted first.

For continuous spatial jets with strictly positive Gram there is no fixed positive cost from (3)–(4) in the limit. On regular closed subcells the constant choices $p\approx\sqrt D$ and the time-affine choices of $Z$ above approximate their true values uniformly as the spatial diameter and rounding error tend to zero. This follows from uniform continuity and affinity of $K^{-1}L$ in time. With strict positive margin, the polynomial coefficient tests also eventually pass on sufficiently small subdivisions of exact polynomial cells. For fixed degrees, on boxes shrinking to a point the coefficients approach the value there, by the finite expansion of the polynomial at a corner. For the actual splines with harmonics and the inverse collar, enclosures of those factors are still needed.

On a disk patch one may use the radial direction and $r^{-1}\partial_q$ with the flat polar Hessian. The mixed and last entries of the latter use $(Y_{rq}-Y_q/r)/r$ and $(Y_{qq}+rY_r)/r^2$. The added tangent terms leave $T_Y$ unchanged. Use the compatible Cartesian two-jets at the center for the directional limits. This frame has an angle-dependent limit there, and all limiting directions must be covered. There is no division in (2)–(4) by an unregularized area vanishing at the center.

## Charge in the original metric

With the R3228 or R3244 geometric bounds, $|h|\le100$ in nanounits, the curvature bound is $3.025$ and the base Gram differs from $g_*$ by at most $e=1.7\cdot10^{-6}$ relatively. Hence
$$
 |T_A(\xi,\xi)|/\sqrt D\le3.025(1+e)^2
$$
for every initial unit direction. Replacing $p/D$ by $1/\sqrt D$ increases the numerator price by at most $606\eta$ ppb. For the unmodified base of R3228 the final whole-motion price is therefore at most
$$
 \frac{a+606\eta+.00067}{.99979}
$$
when the tests hold throughout and the hypotheses of that transfer hold. For instance $a=.00925$ and $\eta=10^{-7}$ would suffice for $.01$ ppb. On the signed Cartesian family of R3244 use $(a+606\eta+.0017)/.99998$ with its degree-nineteen version. These are implications from verified premises. No sampled price is substituted into them.
