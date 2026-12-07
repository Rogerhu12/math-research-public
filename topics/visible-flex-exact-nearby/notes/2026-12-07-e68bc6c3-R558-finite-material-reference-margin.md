# An exact tolerance for the complete material compression from order 8 through 24

On either R540 medium, use the R558 Dirichlet data for 10 and 13 and the original R547 finite material Dirichlet polynomials for the other fifteen orders. Let $M$ be the exact matrix of the two raw graphs and the complete central propagation, with southern inputs as rows and northern tests as columns. Normalize the material circle as in R558. The reference matrix $B$ has entries given by the integers in the [exact checker](2026-12-07-e68bc6c3-R558-finite-material-reference-margin.mjs) divided by $10^8$. Let $P$ select indices 10 and 13.

For every matrix $C$ obtained from $B$ by replacing its four $P$-entries by any values in the proved R558 intervals,
$$
\sigma_{\min}(C)>.02453217.
$$
Consequently a sufficient remaining physical estimate is
$$
\big\| M-B-P(M-B)P\big\|_2<.02453217 .
$$
This estimates the error in 285 entries together. The finite reference alone supplies no bound on these physical errors or on modes outside this compression.

To prove the stated tolerance, evaluate all sixteen vertices of the four-dimensional interval rectangle. With the common denominator cleared, fraction-free Gaussian elimination gives positive determinants at every vertex. For the Gram matrices of those integer vertices, the same elimination proves positive leading principal minors after subtracting $2453217^2 I$. Indeed the sixteen strict lower singular-value counts, in units of $10^{-8}$, are
$$
2537019,2537819,2585602,2584028,2574530,2573595,2453217,2458697,
5392431,5393494,5439833,5438603,5426767,5426393,5298521,5305480 .
$$
Both the determinant and each cofactor are affine separately in the four entries. By multilinear interpolation, $C^{-1}$ is a convex combination of the sixteen vertex inverses, with weights proportional to the ordinary multilinear weights times the positive vertex determinants. Convexity of the operator norm now gives the uniform result. For the actual matrix use $C=B+P(M-B)P$ and the perturbation bound for the smallest singular value.

The reference was selected by two independent integrations on the material time interval. Run 47773900969 evolved the fifteen additional columns at each end, using 18,113 steps and a 268-mode angular cutoff. Run 47774611829 reused these endpoint files and the two R547 endpoint files, reading the stored value row with both components $(h,p)$. An earlier diagnostic indexed the derivative row in that splice. On correction the two endpoint Wronskians differed by less than $1.168\cdot10^{-8}$ in numerical operator norm. The numerical reference before integer rounding had singular values $.0396758178,.229485229,.245363275$ at the bottom of its spectrum. The exact integer tolerance above uses no numerical singular-value assertion. [R558](../results/R558-the-complete-material-10-and-13-polar-pair-on-both-double-locks.md) · [Endpoint assembly](r508_physical_material_integral/complete_material_block_design.py)

## Separate allowances for weak and complementary directions

Let $D=I-P$ denote the other fifteen indices. For every allowed $C$ the four blocks of its inverse satisfy the following upper bounds in Euclidean operator norm, with block rows and columns ordered $P,D$:
$$
K=\begin{pmatrix}42.16560&7.90753\\6.40189&5.53141\end{pmatrix}.
$$
For each of the sixteen vertices the checker computes the complete integer adjugate by fraction-free Gauss–Jordan operations. It checks every entry of the product with the integer input against its determinant times the identity. For each inverse submatrix it bounds its spectral norm by the square root of the product of its maximum absolute row and column sums. The division, square-root ceiling and maxima are exact integer tests. The same convex interpolation of full inverses transfers these separate block bounds to every interior matrix.

Set $\beta=\|P(M-B)D\|$, $\gamma=\|D(M-B)P\|$, $\delta=\|D(M-B)D\|$. To certify invertibility it is enough that
$$
T=K\begin{pmatrix}0&\beta\\\gamma&\delta\end{pmatrix}
$$
have diagonal entries below one and $\det(I-T)>0$. These conditions give a positive weighted contraction for $C^{-1}(M-C)$ by the two-dimensional Schur test. In particular the allowances $(.02,.02,.10)$ and $(.03,.03,.06)$ work, with $\det(I-T)>.08762$ and $.07448$ respectively. They specify tolerances for the three physical comparisons still to be made.
