# R3198. A 20.18 ppb whole-movie bound on the twenty-one-position input

**Proved.** Change the labels in the rational-parent motion of R3173. On the very same R2698 initial map and metric the full-time full-sphere error is now below $20.18$ ppb. This retains all twenty-one indicated positions and their stated accurate neighborhoods including the whole R3165 arc, as well as R3126. The image of each frame is unchanged. The motion remains continuous into spatial $C^2$ through embeddings with reach $>.3307>.1D'_0$, $\delta_{\rm mat}>.66289$ and $\delta_E>.06459$. Its global error has not been shown below solver tolerance.

## Data and nodal test

Keep W and take Z from part 1 of [Run 49061626510 source](https://github.com/Rogerhu12/math-research-public/commit/6882be59073ec69260ccc89c38047c4f08ef5131), artifact 16656274606. ZIP and coupled-state.npz SHA-256 respectively

    2b53ac10dc8fe238d89bd0ed3d017e4ef109861b50674f9f9d3bd4d1e9e2d7da
    1b4929436dda48f7f5717029b42e02404d652a27d89ef5cfc72597da361651ab

Use the stored $(86,54,41)$ field at grading $.76$, in units of $10^{-9}$, with the same initial spline and pole conventions as R3162. Use [Run 49069768072 source](https://github.com/Rogerhu12/math-research-public/commit/792fa9b6008a432ded435e99b3a72f6a072c064d), parts 0–1, coupled-report.json SHA-256

    e3cefa6ca359b7b0ae90034113a83f7300c94857d625cfa9ba28d4897c096698
    d63d1278a391682a12f076ad9c357b79c507101f68fc25dbb1e8213a1bea9a51

Use $U,H,J,C,G,D,B$ of R3162. The tested residual is now $B+.38G$. The column for the derivative is the Frobenius norm of $JG^{-1/2}$, computed by the two-column inverse formula. At nodes the following bounds precede arithmetic allowances.

Chart | Cells | Least Gram eigenvalue above | $D$ above | Trace below | Relative residual below | Norm of C below | Derivative below
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 544 | .05299 | .04322 | 2.406 | 5.181 | 13.426 | 822.13
Disk | 370 | .732 | .688 | 9.486 | .649 | 1.398 | 3.770

The radial and longitude grids have full sizes $2N,4M$ with $N=384,M=720$. In each cell take two symmetric matrix polynomials $S,T$ in angle from fit_frame. These are defined by the returned binary64 least squares coefficients, with even cosines on the diagonal and even sines off the diagonal through frequency 16. The fit quality itself is not assumed. The reports bound the two extreme eigenvalues of
$$
 A_1=D S^T G S,\qquad A_2=T^T G T
$$
at the nodes, using the same polynomials at every radius of the cell. Each entry has coefficient sum in absolute value below 21 for $S$ and 4.49 for $T$. The spectra on both charts are in $(.493,1.040)$ and $(.790,1.023)$ respectively, before allowances.

Use the array error calculation of R3162. The four coefficient masses now fit $25,150,100001,1201$, respectively. Forming $C$ adds less than $10^{-10}$ in mass error by the two individual spline export bounds and the absolute sum checks before and after addition. Thus the nodal evaluation errors fit $1.3\cdot10^{-12},8\cdot10^{-12},6\cdot10^{-9},2\cdot10^{-10}$. The normal error is below $8\cdot10^{-12}$ as there. In the residual numerator use
$$
 2(100002\cdot1.3\cdot10^{-12}+25\cdot6\cdot10^{-9}
 +151\cdot2\cdot10^{-10}+1202\cdot8\cdot10^{-12}
 +2\cdot151\cdot1202\cdot8\cdot10^{-12})+10^{-5}<.000018 .
$$
This includes the dot products, $.38G$ and additions. With the R3162 triangular substitution and eigenvalue calculation take $.005$ for the relative residual at nodes and $.005$ for returning to true jets after extension. Here the off-grid stretch lower bounds $.228,.79$ of R3162 apply and no larger masses are needed. Take $.01$ for $C$ and $.03$ for the derivative at nodes and again on return. For the derivative, perturbing $G$ by $10^{-10}$ changes the norm relatively by less than $2\cdot10^{-9}$, and the three terms of its squared inverse formula have absolute sum below $4\cdot 10^8$ by the trace, nodal derivative and determinant bounds (equivalently bound $|J|$ from the trace and the computed norm by reversing the positive form). This leaves ample room also at zero. The matrix spectra cost less than $10^{-5}$ each. Indeed use the same $G$ allowance, $10^{-9}$ for $D$, matrix norms below 42 and 9, angular evaluation errors below $10^{-12}$ and $D<9$. For the $D$ error term use $\|S^TGS\|<25$ from the computed bound divided by the determinant lower bound. All tests here apply to the retained polynomial arrays of R2710, including on reflected grids by parity.

## Simultaneous denominator extension

For a scalar polynomial with $|P|\le mA$ and $a\le A\le b$ at nodes use (3) of R3162, then apply the same absolute norming factor $1+\theta$ to $A-(a+b)/2$. With $q=b/a$ this gives
$$
 A\ge a(1-\theta(q-1)/2),\qquad
 |P|\le mA\left(1+\frac{\theta q}{1-\theta(q-1)/2}\right).
$$
Use the product of the two secants at the indicated degrees $(d,e)$,
$\sec(d\pi/(2N))\sec(e\pi/(4M))$. For each unit vector take first the quadratic forms of $S^T D(B+.38G) S$ and $A_1$. The determinant clears the two normals. Each jet has radial degree at most 24 and angular degree at most 81. Thus $(144,518)$ suffice. Next take the forms of $T^TJ^TJT$ and $A_2$ with degrees $(48,194)$. Use the squared derivative bound in the latter test. The positive lower bounds extended in these tests ensure invertibility of both matrices of basis vectors. For each row the code uses the cell extrema enlarged by $10^{-5}$ and increases $\theta$ by $10^{-9}$, covering the scalar arithmetic. The largest multipliers in parentheses are below $1.461,1.045$ on the shoulder and $2.099,1.055$ on the disk. For $C$ the ordinary absolute factor at $(5,81)$ is below $1.005$.

Consequently the true price $T_Z$ of R3086 satisfies
$$
 |T_Z+.38|\ <\ \max(5.186\cdot1.461,.654\cdot2.099)+.005<7.60 .
$$
Also $|C|<14$ and the operator norm of $J$ in initial units is below 850. In particular the skew part from R3106 is bounded by this last estimate in the same units.

## Applying the transport

Use the sharper construction of R3106 with the symmetric allowance $[-7.98,7.98]$ and no dilation. At fraction $\rho$ the cost is below $7.98(1-\rho)+.0025$ ppb. For the supports of R3166 use its estimate with $7.98$ replacing $9.60$. The resulting upper bound is
$$
 (12.19+7.98)(1-s)+.12s+14.65s(1-s)+.003<20.18
$$
since it is decreasing on $[0,1]$. For the further chords of R3161, R3165, R3169 and R3173 their pretransport bounds are below $12.191$ ppb. Even $12.191+7.9825+10^{-5}$ including the product term suffices. At $\rho=1$ the change of labels is the identity, in particular on the indicated accurate neighborhoods and where R3126 starts. The remaining geometry and endpoint comparisons are therefore unchanged. No change to the initial metric was made.
