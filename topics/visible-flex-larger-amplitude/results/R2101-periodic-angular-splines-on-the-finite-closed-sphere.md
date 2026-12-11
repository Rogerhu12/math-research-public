# R2101. Periodic angular splines on the finite closed sphere

Fix the full R2118 first form at $t=0$ and use that single metric as target. Keep the prescribed terminal map at $t=1$ as the initial iterate at every resolution. This test examines the terminal slice of the whole closed surface. It does not assert an extension of the corrections to other times.

Use independent uniform scalar quintic B-splines of the two physical radii, with clamped endpoints. Each Cartesian component has a tensor product with a uniform quintic angular spline, reflected with the physical signs at both meridians. The first and second coordinates have opposite parities at the two mirrors, the vertical one is even at both. The reflections are enforced by reflecting the control coefficients about the mirror knot, with a zero central coefficient for odd parity. At the waist remove odd radial derivatives up to order two for horizontal components and even derivatives for the vertical one. If $U,V$ are the two correction fields, the band coefficients at its other end are eliminated by
$$
 U=V,\qquad U_x=r_x V_y,\qquad U_{xx}=r_x^2 V_{yy}+r_{xx}V_y
$$
using the stored R2118 seam data.

Set the first three radial coefficients at the pole to zero for each tensor product, then add separate functions with polar jets
$$
 (0,\cos q,0),\qquad (0,\sin q,0),\qquad
 (1,0,0),\ (0,0,1),\ (0,0,\cos 2q).
$$
These supply the first, second and third Cartesian components respectively, with the last three all vertical. The indicated jets are in normalized polar radius and are supported on the first three radial basis functions. They are Cartesian polynomials through order two. The residual terms are $O(y^3)$ with angular derivatives through order two of the same order, and each radial derivative loses at most one power. Hence the corrections are genuinely $C^2$ at the pole.

Let $B$ be the two position derivatives in an initial orthonormal frame. Use the polar derivative divided by $y$, with the radial limit at zero, before whitening. Fit the Frobenius residual $BB^T-I$ by sparse Gauss–Newton. At every step scale the columns by the inverse square roots of their squared norms, subject to a relative floor $10^{-8}$ of the mean squared norm. Apply diagonal regularization $10^{-8},10^{-11},10^{-13},10^{-12}$ in that order. At the last solve multiply squared residual weights by $1+30(e/e_{\max})^2$ using the current spectral errors $e$. Compare the zero update with the eight dyadic steps from $1$ through $1/128$. Training uses three equally spaced midpoints per cell per coordinate. The separate test uses four equally spaced points with offset .239 of a subcell, plus both endpoints of both radial charts and both mirror meridians. The reported ppm values use the relative spectral norm.

## Results

Run 48831337284, job 150146284317. Restore [angular_panels.py](../notes/r2101-151.json) with the R1839 loader, place the R2118 coupled-state.npz from run 48822680241 artifact 16543322183 in the same directory and run that source with Python 3.11, NumPy 2.2.6, SciPy 1.15.3, one BLAS thread. The input file SHA-256 is `99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6`.

All twelve solves completed. Values below are sampled on the independent test grids. Displacement is in the original length units, before rigid alignment.

| Band, cap, angular cells | Unknowns | Original RMS ppm | Final RMS ppm | Original max ppm | Final max ppm | Largest displacement |
|---|---:|---:|---:|---:|---:|---:|
|24, 14, 12|1509|.20984|.20009|.72301|.80264|.0000152|
|40, 22, 19|3755|.21040|.12769|.76236|.80670|.0002785|
|56, 32, 26|7167|.21102|.07700|.75704|.82149|.0000418|

On the finest grid the maximum moved from the cap to the band at $x=3.18913$, $q=1.18171$, close to the seam at 3.2. The finest training maximum was .59240 ppm before the last weighted solve, then .82976 ppm. Thus endpoint RMS improves substantially with refinement, while even the sampled peak fails to improve. The changed embeddings have no inherited tube certificate.

The untracked outputs in artifact 16547471325 are angular_panels.json with SHA-256 `4ea079d2011b3ec6a8db06a99351b2cba3bbf5e2b4169cd8c060d300a07eacf5` and angular_panels.npz with SHA-256 `ea043621542b4f069e5f4641c1f4847022ead2e47924105ae8f95189414635ef`.
