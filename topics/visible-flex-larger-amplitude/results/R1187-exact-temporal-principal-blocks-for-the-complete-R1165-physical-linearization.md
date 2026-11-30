# R1187. An exact temporal-block change of coordinates for every physical row of the R1165 Cartesian solve

The Run150 source changes the finite linear solver for the frozen Run148 physical model. It uses every actual linearized row to form the complete temporal principal block belonging to each spatial Fourier mode and Cartesian component. It then solves the original damped least-squares problem in the resulting coordinates. Neither the physical objective nor the coefficient-space damping is replaced by a diagonally approximated objective. The off-block couplings remain in every matrix-vector product.

This is an algebraic solver construction and a complete new numerical input. There is no claim yet of a better fitted word, uniform metric accuracy, a signed smooth tube or convergence to an exact flex.

## 1. The actual word and fixed physical row operator

The frozen world module r1165_cartesian_world.py has three-component coefficients \(z_{dkc}\), where \(d=0,\ldots,D\) is the temporal degree, \(k\) is one of its actual spatial Fourier words and \(c=1,2,3\) is a world-coordinate component. At physical phase \(t_p\) the correction six-jet at vertex \(i\) is
\[
 \delta F_{pjc}(i)=\sum_{d,k}\tau_{pd}B_{ijk}z_{dkc},\qquad
 \tau_{pd}=t_p^2T_d(2t_p-1),\quad j=0,\ldots,5.
\]
Here \(B\) is the same full spatial six-jet table including the original open-grip cutoff. The initial carrier and its three Gram entries are evaluated at time zero independently of every fitted coefficient. The true initial six-jet and target digest of each original family remain recorded throughout its nested levels and refits.

There is an observed cross-machine distinction that must not be erased: in original Run148 the cap-and-rim initial target digest differs from the joint-cartesian and signed-sheets digest although all returned CLOCK fields and the target witness mesh topology match. A hash difference supplies no estimate of the numerical difference or its cause. Run150 uses the same frozen initial source and arithmetic model, and each original family uses its own actual frozen initial target. It does not assume previously observed cross-machine digests are equal or combine evidence from different targets.

At one iteration freeze the exact selected row objects returned by the original Rows constructor. These include all three normalized Gram rows at every training vertex, the original selected spectral-peak rows, active principal-curvature rows, full selected chord derivatives including the two signed-ball queries, the terminal whole-initial-PL distance residual if active, and any enabled global volume row. The current task has volume weight zero. The derivation still handles that row when it is present.

For a local row \(r\) with the original vertex address \(i_r\) and six-jet derivative \(H_{rjc}\), define
\[
 C_{prkc}=\sum_j H_{rjc}B_{i_rjk}.
\]
For a two-end chord row this definition is instead the sum of **both** endpoint contributions,
\[
 C_{prkc}=\sum_j\big(H_{rjc}B_{i_rjk}+
                         \widehat H_{rjc}B_{\widehat i_rjk}\big).
\]
The two endpoint terms must be added before squaring. A global scalar row likewise first sums its complete vertex derivative. All row weights are already included in the original \(H\). This is the derivative of the frozen row operator actually passed to Gauss--Newton; no uniqueness of a selected eigenvector at a repeated eigenvalue is assumed.

Let \(n_p\) be the number of training phases. The operator \(J\) also includes the original coefficient regularization rows \(\rho_{dkc}z_{dkc}\), and the physical rows have their original common divisor \(\sqrt{n_p}\). Write \(b\) for its actual residual and \(\mu>0\) for the declared physical damping. The original linear subproblem is
\[
           \min_{\Delta z}\;\|J\Delta z+b\|^2+
                                      \mu^2\|\Delta z\|^2.             \tag{1}
\]
This statement distinguishes regularization already in \(J,b\) from the added damping of the step.

## 2. Complete temporal principal blocks

Set
\[
 D_{pkc}=\sum_{\text{all physical rows }r} C_{prkc}^2,\qquad
 H^{kc}_{de}={1\over n_p}\sum_p\tau_{pd}\tau_{pe}D_{pkc}
                  +\delta_{de}(\rho_{dkc}^2+\mu^2).                 \tag{2}
\]
Each \(H^{kc}\) is the exact principal block of \(J^TJ+\mu^2 I\) for all temporal coefficients with this fixed spatial word and world component. It includes their off-diagonal temporal entries. Indeed differentiating the physical row with respect to \(z_{dkc}\) gives \(\tau_{pd}C_{prkc}/\sqrt{n_p}\); multiply its two derivatives and sum over all rows and phases. The regularization and damping give precisely the last term. Different spatial words and components need not be orthogonal. Their cross terms are not being asserted zero.

Every block is positive definite, since for a nonzero temporal vector \(u\),
\[
 u^TH^{kc}u={1\over n_p}\sum_pD_{pkc}
                  \left(\sum_d\tau_{pd}u_d\right)^2+
                     \sum_d(\rho_{dkc}^2+\mu^2)u_d^2
               \ge\mu^2|u|^2>0.
\]
Let \(H^{kc}=L^{kc}(L^{kc})^T\) be its Cholesky factorization and define \(S\) as the block-diagonal map whose block is \((L^{kc})^{-T}\), retaining the true coefficient order \((d,k,c)\). Its adjoint has blocks \((L^{kc})^{-1}\). Both are invertible.

Solve instead
\[
 \min_x\left\|
   \begin{pmatrix}JS\\ \mu S\end{pmatrix}x+
   \begin{pmatrix}b\\0\end{pmatrix}
 \right\|^2,\qquad \Delta z=Sx.                                    \tag{3}
\]
The substitution is a bijection, so (1) and (3) have exactly the same minimizer in physical coefficient coordinates in exact arithmetic. The transformed normal matrix has identity temporal principal blocks, because \(S_{kc}^TH^{kc}S_{kc}=I\). Its full spectrum is not determined by this fact: all inter-mode and inter-component couplings remain. There is no asserted bound on its global condition number.

Using a built-in damping parameter \(\mu\) on the variable \(x\) would introduce \(\mu^2\|x\|^2\), which is generally a different model. The implementation therefore explicitly appends the rows \(\mu Sx\) and calls LSMR with built-in damping zero. The original unscaled residual and exact line-search geometry are still evaluated on each physical candidate \(z+\alpha\Delta z\). Trust scaling uses its actual largest Cartesian displacement, as before.

## 3. Complete implementation and original budgets

The new scientific inverse is [r1165_temporal_block_inverse.py](../scripts/resume_20261130/r1165_temporal_block_inverse.py), 8844 bytes, Git 8617535718902a0f3859e3d9697b7592dfcc0699, SHA256 82731ffb23af8a8b09dcd175093ff629f3e9da3acf5c20a80ed2e561d7492a25. It imports the frozen original inverse rather than replacing its physical rows. Its spatial-column-square calculation consumes every original local group and each active chord row; the optional global scalar is differentiated globally. Tiles of 64 rows only bound temporary memory and discard no row. It forms (2), symmetrizes its accumulated floating matrix, factors it and implements both applications in (3) with batched triangular systems. The source reports the actual block eigenvalue range, largest within-block condition number, block dimensions and every returned LSMR residual and stop code.

The driver [r1165_run150_temporal_blocks.py](../scripts/resume_20261130/r1165_run150_temporal_blocks.py) retains all original scientific stage, independent validation, frozen-word replay, fixed-initial refit and terminal loops. The complete settings are fixed in [the Run150 parameter file](../computations/run150-r1165-temporal-block-parameters.json). The four nested training levels have LSMR ceilings 128, 128, 192, 192; the three refits have ceilings 192, 192, 256. The declared absolute and relative inner solver tolerances are \(10^{-9}\). All ceilings exceed the original 12--24 iterations. They bound the inner algebraic iteration and do not shorten the original nonlinear iteration counts, family seeds or physical schedule.

Every family still executes six training stages, three independent unchanged-word evaluations, three refits against its fixed original metric, 69 complete terminal phases and seven doubled whole meshes. Across the original three independent jobs these are 18 training returns, 9 frozen returns, 9 refit returns, 207 terminal phases and 21 whole meshes. The original moving-front and current-prebend probes, every whole-mesh pair calculation, signed-ball witnesses, complete initial PL distance and full Euclidean quotient tests remain the original implementations. No complete runtime result is asserted by this source-only paper.

The declared physical damping, coefficient regularization, maximum physical step, all candidate line factors and geometry restoration logic remain unchanged. A different finite LSMR iterate can change which physical step is accepted; that is an actual measured outcome of the new solver, not an inherited improvement. The original Run148 processes continue independently and their true terminal states are not inferred from Run150.

The blocks in (2) are algebraically exact for the chosen row operator. Their floating implementation is an ordinary numerical evaluation, not an interval certificate of a continuum equation. Any final conclusion still requires the actual whole relative metric, one fixed input through refinement, all-time signed reach, held and grip ratios, noncongruence and the complete meshes specified by the topic README.
