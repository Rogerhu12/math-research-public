# R198. Full row rank of the two stored high annular linear systems with common outer height free

At the two M40/M48 paid positive partials on the original 977-node annulus of run 46880133796, free all $m$ outer physical Dirichlet height coefficients $H$ in the **existing** boundary equation. At fixed metric and fixed actual high native affine cut, the resulting original finite Jacobian has full row rank. More precisely, append the $m$ equations prescribing an arbitrary linear increment of the inner nonzero height coordinates $u_0$. This square system in $(Y_i,V_i,H)$ is invertible, including the actual node, midpoint, inner physical cut and outer Dirichlet rows. Every specified original-row load therefore has a solution even if the inner $u_0$ increment is prespecified. This certifies the assembled finite matrices at the two named states; nonlinear unit solutions and a same-height shoulder matching problem are separate.

| true partial | M40 | M48 |
|---|---:|---:|
| original node / midpoint / end rows | 158,274 | 189,538 |
| right block dimension $2k$ | 162 | 194 |
| number of certified square blocks including the inner end | 977 | 977 |
| maximum exact Neumann defect below | .025762 | .030781 |
| largest scaled inverse infinity norm below | 20,471 | 20,577 |
| largest unscaled inverse infinity norm below | 335,388,872 | 674,251,177 |

## Explicit right inverse

Here $k=2m+1$, $Y_i=(u_i,p_i)$ and $V_i=Y'_i$. Freeze the original binary64 node Jacobian blocks $(F_{i,Y},F_{i,V})$ and the original binary64 midpoint blocks $(J,K)=(F_{c,Y},F_{c,V})$ at the cubic Hermite midpoint. The original affine cut has incremental rows $\delta p_0-J_{\rm cut}\delta u_0$. The physical $J_{\rm cut}$ is reconstructed from the complete analytic native slope response by the production reordering and radius normalization, preserving all columns. First solve the inner $2k$ equations in $(\delta Y_0,\delta V_0)$. These are the original $k$ node rows, the prescribed $m$ entries of $\delta u_0$, and the $m+1$ native cut rows. Call the corresponding square matrix $A_0$.

On each subsequent cell, the right-node equations and this cell's midpoint equations have the following square right block, with the displayed operations evaluated in the same order and binary64 arithmetic as the original assembly:
\[
 A_{i+1}=
 \begin{pmatrix}
 F_{i+1,Y}& F_{i+1,V}\\
 J/2+3K/(2h)&-hJ/8-K/4
 \end{pmatrix}.
\]
The previous-node midpoint contribution is $L_i=(J/2-3K/(2h),\ hJ/8-K/4)$. Therefore one may successively solve $A_{i+1}$ against the given next node rows and the given midpoint rows minus $L_i(\delta Y_i,\delta V_i)$. Finally solve the actual $m$ outer rows
\[
 \delta u_{n-1}-(R W)^{-1}\delta H=b_{\mathrm{out}}
\]
by $\delta H=RW(\delta u_{n-1}-b_{\mathrm{out}})$ for the exact physical normalization. If the outer Jacobian instead stores $\gamma=\mathrm{fl}(1/(RW))$, use the precise inverse $\delta H=(\delta u_{n-1}-b_{\mathrm{out}})/\gamma$ for that binary64-word matrix. Both scalar normalizations are nonzero. The numerical perturbation diagnostic below forms the product $RW\,\delta u_{n-1}$ and independently checks the outer row. This is an exact algebraic inverse for the stated finite matrix once the 977 right blocks are known to be invertible. In particular a nonzero left-null vector of the fixed-height system cannot remain a left-null vector after the $H$ columns are included. The theorem allows the whole physical trace and does not select a particular subset of new high modes.

## Certificate for all 1,954 right blocks

For each right block $A$ the checker scales its state columns by the dyadic floor reciprocals of the modal weights $((2j)^2,1,2j)$, its derivative columns by the same factors times a dyadic reciprocal of $h$, and every row by a dyadic reciprocal of its own largest entry after column scaling. Call the resulting matrix $M$. Every scale is nonzero and power-of-two. An exact round-trip word-value check on every entry detects any loss through underflow before certification. All remaining inverse estimates apply to the literal original floating-point words interpreted as real numbers.

Set $a=2^{27},c=2^{15}$ and let $P=\lfloor aM\rfloor$, $C=\lfloor c\,\mathrm{binary64Inverse}(M)\rfloor$. The candidate inverse is merely a source of integers. With $d=2k$ rows,
\[
 \left\|I-(C/c)M\right\|_\infty
 \le \eta=\frac{\|acI-CP\|_\infty+d\|C\|_\infty}{ac}.
\]
Indeed $\|M-P/a\|_\infty\le d/a$ by entrywise floor. The checker bounds the signed-64-bit range of the integer dot products and absolute row sums, then calculates $\eta$ rationally. Every $\eta<1$, so $\|M^{-1}\|_\infty\le\|C\|_\infty/[c(1-\eta)]$. Undoing the diagonal scales gives the unscaled bound in the table. The worst scaled bound in each case occurs at the inner block. This proves invertibility without a globally accumulated floating-point transfer product. It also gives an open neighborhood of the discrete matrix coefficients: if every scaled right block receives a perturbation of infinity norm less than $1/20577$, each right block stays invertible, with the separated boundary structure intact.

## A physical perturbation and its conditioning

As a diagnostic, prescribe unit inner physical cosine frequency 66 in the normalized $u_0$ coordinate and zero loads in the original annulus. Solve these same $2k$ systems, transferring the right-hand side across each cell. Store each computed vector as a binary mantissa and an integer exponent so that exponential growth cannot overflow. Finally reconstruct the associated outer physical trace. Reinsert both neighboring state directions separately into the original midpoint rows using extended precision, along with the node, inner fixed height, inner native and outer-height rows. The maximum groupwise backward errors among the independent reinsertion rows are $7.98\,10^{-15}$ (M40) and $5.44\,10^{-15}$ (M48); the receipt records all five groups. The largest computed terminal $|\delta H|$ has base-ten logarithm 473.016 (dominant physical frequency 62) or 485.780 (frequency 74). These large values are finite-precision propagation diagnostics, without a certified forward accuracy claim. They distinguish exact solvability of the free-height finite row system from a useful small-control or uniform inverse estimate for the coupled geometry.

Both exact base-source digests from the original fold artifacts are reproduced before the checker reads any derivative block (M40 Haswell with the seven NumPy AVX512 dispatch flags disabled, M48 SkylakeX with default NumPy dispatch; both one-thread NumPy 2.3.5 and OpenBLAS 0.3.30). The complete exact ratios, original right and left matrix-word digests, actual native response digest, perturbation-profile digest and physical terminal mantissas are in `true-angular-free-height-inverse.json`. The verifier is `scripts/resume_a1252693/geometry/fixed_native_free_height_blocks.py`.

Verifier SHA-256 `fca91c0d4e8fe1831f218553173ddc18a34e3b93554ed1591a5a911badae1522`. Receipt SHA-256 `64e2f94b0981c8efe42a657fbe10641aab94ddeeaea45eb24114dd830ac44345`.
