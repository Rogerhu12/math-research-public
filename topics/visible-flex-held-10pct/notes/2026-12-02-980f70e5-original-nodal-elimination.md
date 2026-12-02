# Exact elimination of all original nodal derivative equations

At fixed physical parameters, the original collocation uses $n=977$ and $k=2m+1$, with $Y_i,V_i\in\mathbb R^k$. For a prescribed homotopy source $B$, let the node residual be $F_i(Y_i,V_i)-(1-\tau)B_i$. The first $m$ equations are the original kinematic ones with identity $V_u$ coefficient. In the remaining $m+1$ equations the sole derivative block is the cosine multiplication matrix $A_i=P_m(S\,\cdot)$. Thus
\[
 V_i=V_i(Y_i,\tau),\qquad
 (V_{i,Y},V_{i,\tau})=-F_{i,V}^{-1}[F_{i,Y},B_i].
\]
These formulas eliminate the **actual nonlinearly evaluated** original node equations at every trial iterate. R194 provides an open regular neighborhood of each saved field.

## Exact finite word check

The source `fixed_native_stored_annulus_multipliers.py` re-evaluates all original binary64 blocks at every node and midpoint of both saved lifts and the two genuine positive partials. The four full matrix streams reproduce the four SHA-256 values in the R194 receipt byte for byte. For each actual square binary64 matrix $A$ separately, put $Q=2^{24}$, $P=\lfloor QA\rfloor$ and choose an integer approximate inverse $C=\lfloor Q\,\mathrm{binary64Inverse}(A)\rfloor$. The proof is independent of how $C$ was chosen. From $\|A-P/Q\|_\infty\le (m+1)/Q$ it follows that
\[
 \|I-(C/Q)A\|_\infty\le
 \frac{\|Q^2I-CP\|_\infty+(m+1)\|C\|_\infty}{Q^2}=\eta.
\]
Original binary64 entries scale exactly by $Q$ in their checked range. Overflow checks precede the exact signed-integer matrix product and absolute row sums. Every $\eta<1$. The Neumann sum therefore gives the true inverse bound $\|A^{-1}\|_\infty\le(\|C\|_\infty/Q)/(1-\eta)$ and the corresponding true condition bound by multiplication by $(\|P\|_\infty+m+1)/Q$.

| order and state | all 1953 blocks, max $\eta$ below | max actual $\|A^{-1}\|_\infty$ below | max actual $\kappa_\infty(A)$ below |
|---|---:|---:|---:|
| 40 lift | .00004226 | 12.1830 | 30.4591 |
| 40 partial | .00004418 | 12.0924 | 30.9272 |
| 48 lift | .00005107 | 12.6836 | 31.7108 |
| 48 partial | .00005305 | 12.7403 | 32.2364 |

The exact rational bounds and original matrix identities are in `true-angular-stored-multipliers.json` (`b87b93fcf87be7293d90531aaf06c08285184c67e610b9fafb984f6ab082539d`). Its source SHA-256 is `21fcb35a0f78a12677df7b9c4256fcb3d160c5fb646e43ddca48d014c737baf4`.

## Original retained equations

For each cell write $h=x_{i+1}-x_i$ and evaluate the original Hermite midpoint,
\[
 Y_c=(Y_i+Y_{i+1})/2+h(V_i-V_{i+1})/8,\qquad
 V_c=3(Y_{i+1}-Y_i)/(2h)-(V_i+V_{i+1})/4.
\]
Retain every original $F_c(Y_c,V_c)-(1-\tau)B_c$ and every original end condition. This gives $nk$ scalar equations in the $nk$ nodal state values ($79{,}137$ and $94{,}769$). If $J=F_{c,Y}$, $K=F_{c,V}$, the left and right blocks in their state coordinates are
\[
 L=J/2-3K/(2h)+(hJ/8-K/4)V_{i,Y},\quad
 U=J/2+3K/(2h)+(-hJ/8-K/4)V_{i+1,Y}.
\]
The parameter column is $B_c+(hJ/8-K/4)V_{i,\tau}+(-hJ/8-K/4)V_{i+1,\tau}$. The endpoint retains its original physical native graph and prescribed outer height. Its parameter column is its original $B_\mathrm{end}$. A phase row on $(Y,V,\tau)$ is pulled back with the same nodal derivatives. The implementation solves the resulting regular or bordered system with radial orthogonal frames in fixed, weighted modal coordinates and reinserts every direction into the original unscaled node, midpoint, boundary and phase rows.

Four full-size independent diagnostics start with the genuine nonlinear high native endpoints and the hash-bound paid high annular states. The endpoint uses the complete physical analytic slope matrix from physical.npz, with the same mean/nonzero reorder and long-double radius normalization as the production high-order anchor; both resulting Jacobian digests are in the receipt. The 512-angle original source and every retained row agree under recomposition. The largest original nodal residual after graph evaluation at the saved offset is $5.51\,10^{-15}$. The retained midpoint and boundary values have maximum absolute difference zero. A heterogeneous deterministic direction with $d\tau=.137$ is tested over every node, midpoint and both ends by centered differences with $\epsilon=2^{-22}$. The maximum relative discrepancies are $6.56\,10^{-10}$ for the reconstructed nodal derivative and $1.43\,10^{-10}$ for the reduced midpoint/boundary equations. These are numerical directional tests. Their source `fixed_native_reduced_replay.py` has SHA-256 `7efc082502cb1cc89b84a0bb583188ef4518aab0d6c18a5e3f1d46ab702b1270` and `true-angular-reduced-replay.json` has SHA-256 `9610cdba5864e24019e20600289d324303d649a2d23177523f453ef32f426cd4`.

The new solver first sets the forcing to zero and tries the actual unit equations. If that Newton iteration stops, it takes the currently reached unforced nodal graph and recomputes its original midpoint and end defects. These defects alone define an independently sourced pseudo-arclength problem. Its node equations are physical along the full new curve. At unit parameter the remaining load vanishes as well. Every candidate unit return must pass the independent original `assemble` over all $2nk$ rows before the established response program can write a field or its complete physical derivative. Source files `fixed_native_reduced_annulus.py` and `fixed_native_reduced_continuation.py` have SHA-256 `5d8eeddcc0fbdceb02a2f4283132039bc0c8ac4ce62cc6fe2e58f24f1e91139a` and `7672c8e1de428e58ed010e1e0cfad74a8f70ac04816bfe5189b670fe1c466744`. A high-order unit annulus or an outer shoulder seam requires its own actual return.

The root independently reran the complete stated replay from the original downloaded artifacts and reproduced the small receipt byte for byte.
