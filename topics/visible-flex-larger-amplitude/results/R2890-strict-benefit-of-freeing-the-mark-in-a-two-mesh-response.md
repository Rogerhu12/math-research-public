# R2890. Strict cost reductions by changing the response and freeing the mark on two initial meshes

**A strict gain in the stored linear response.** At the 21 clocks of R2722 use 125 shared initial directions on two meshes. For the stored dyadic residual matrices let
$$
 m_k=\inf_{x\in\mathbb R^{125}}\ \max_i (1,x)^T C_{ik}(1,x).
$$
These are squared Frobenius RMS model costs in units of $(10^{-11})^2$. The following strict brackets show that both changing the moving response and releasing the marked waist can matter even after full reoptimization of the same initial coordinates.

|$k$|Moving response|Lower|Upper|
|---:|---|---:|---:|
|0|original constrained solve|.67094|1.34262|
|3|fixed mark, .00025|.62546|.63420|
|4|fixed mark, 0|.6274189|.6274291|
|7|free mark, .00025|.62663|.62910|
|8|free mark, 0|.3907284|.3907392|

Thus $m_8<m_4<m_0$. The last entry is small enough to warrant actual nonlinear position tests. It does not control even the spatial maximum of the linearized residual.

**Construction.** The initial Cartesian controls are the two arrays F and E of archive 16617424638 on $(46,33,27),(96,69,47)$ with grading .76. Keep the higher B moving positions and R2622's full five-probe residual. Use the original pinned response $Y$ with diagonal penalty $P$ at multiplier $4\cdot10^{-14}$. Augment it by up to four blocks of twelve moving directions. Start with the constant response column and eleven leading right singular directions mapped by $\sqrt P Y$. Orthonormalize. At each step use the penalized normal inverse constrained to zero mark, premultiplied and postmultiplied by $\sqrt P$, twice projecting off previously retained blocks. Keep the eigendirections of the block Gram above $\max(10^{-28},10^{-20}\lambda_{\max})$, orthonormalize and undo $\sqrt P$ for the physical directions. The free case also uses the unrestricted inverse applied to the mark row. Eliminate these additional columns on the explicit residual plus the indicated multiple of the moving penalty by the program's diagonally scaled pseudoinverse. Evaluate the residual part alone on that response.

**Certificate.** Use the four initial penalties in order $10^{-4},10^{-6},10^{-8},10^{-10}$ on the penalized reduced objectives to propose vectors and dual weights. For each last proposal, bound every residual quadratic at the stored coordinate vector directly in 208-bit balls. For the other side round the nonnegative simplex proposal to multiples of $2^{-40}$ and renormalize. Subtract the proposed lower bound times $e_0e_0^T$ from the weighted symmetrized matrix. For each row in the table the R2842 congruence check gives maximum absolute row error below $.000004$ from identity. This proves the claims without assuming an accurate inverse or optimizer. The matrices themselves define the tested finite models.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/91e7a23cb3b97b6736822d22e4b895a5c5a501df/.github/workflows/larger-6b811939-broaden-the-physical-knots-for-both-common-mobile-responses.yml) · [Public run 48978232321](https://github.com/Rogerhu12/math-research-public/actions/runs/48978232321). The five NPZ hashes and archive identities are the signals argument in the second program. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/e10a2ac6415ebc480e419e66d68a801bd0f9469a/.github/workflows/larger-6b811939-price-free-125.yml) · [Public run 48988892081](https://github.com/Rogerhu12/math-research-public/actions/runs/48988892081). Its report and NPZ SHA-256 values are

```
8ab166ac0c172cb0ac3f283652160ca17848a476906f0b0fd9974b7e1c178f3d
e0378c7802282c14b9358afa96f5c0e7eaa184d2adf577cd73d99cecb5f05122
```
