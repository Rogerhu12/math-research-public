# A codimension-four lower bound for the complete meridian operator

At the original R607 phase lock there are four explicit continuous observations in the domain of \(B\) and four in its range. The original R608 four-port operator satisfies
\[
 \|Bx\|\ge 10^{-6}\|x\| \quad\text{if }R_D^*x=0,\qquad
 \|B^*y\|\ge 10^{-6}\|y\|\quad\text{if }R_R^*y=0.
\]
Each kernel has codimension exactly four. The spaces contain the full continuous radial fields in angular orders \(0,\ldots,354\), the original physical parameter coordinates \(16\eta,\kappa\) in the domain, and the two original gauge coordinates in the range. Both polar maps and their means are present. The previously proved unrestricted lower bound remains \(10^{-8}\). The exterior angular problem and the independent compact phase border retain their own estimates. [Original unrestricted inverse](2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md)

### The four true observations

The first two observations are the original flat material \(H^1\) Riesz pairings with \(q_1,q_3\), with zero Euclidean coordinates. The other two are the first two signed nodal covectors in the domain or range array of global-node-proposals.npz. For such an array entry \(p_{\ell j}\), its action is \(\sum_{\ell,j}2^{-38}p_{\ell j}x_j(\tau_\ell)\) on the original, unnormalized physical cosine amplitudes. The 98 nodes are the endpoints of the 97 successive material intervals. The two orientations use their own signed integer arrays. No derivative of a physical trial is inferred from a node value.

The selector uses all 97 condensed panels on each face, the two polar endpoint terms, the original gauges, calibration and physical parameters. On both faces it eliminates the complete block chain, and subtracts the contribution of the eight existing coupled terminal coordinates before finding additional directions. A numerical search at \(s/c=64\) gives leading values near 103910.04, 54206.68, 2161.27 and 2042.03 on either orientation. These values select explicit integer trial covectors. The directed comparison below uses those integers afresh on both faces. The first two each have material coefficients above \(10^{-6}\) at 52 interfaces. The additional four candidates remain in the output and were also tested in groups of four and six. [Search](r508_physical_material_integral/r633_global_material_observation_search.py)

For each angular order \(j\), put \(k_j=\sqrt{1+9j^2}\), \(m_0=1\), \(m_{j>0}=1/2\). The exact flat \(H^1\) minimum energy on an interval of length \(h\) with endpoint amplitudes \(x,y\) is
\[
 \frac{m_j k_j}{2}\left[\tanh(k_jh/2)(x+y)^2+\coth(k_jh/2)(x-y)^2\right].
\]
It follows by solving the scalar Dirichlet minimum problem. Summing these energies gives a positive tridiagonal matrix \(K_j\) on all 98 nodes, with free ends. For the six physical nodal columns \(p_j\) including their scale, the true joint trace Gram is \(\sum_j p_j^{\mathsf T}K_j^{-1}p_j\). Its entries coupling these columns to the two original waves are the exact evaluations on the stored original physical node values, member 7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad. Here q1 and q3 mean columns 1 and 3 of the original stored degree-six physical trace trial, exactly as defined in the [R581 two-wave construction](2026-12-08-e68bc6c3-R581-two-critical-radial-schur-tests.md); their five element bubbles vanish at the nodes. Thus evaluating a dyadic nodal covector on these binary node values is exact. The separately estimated weak defects of these trials do not replace their node values by those of an unknown inverse.

Use 80-bit directed fixed-point bounds for the two hyperbolic coefficients to form \(K_j^-\preceq K_j\preceq K_j^+\). For each specified dyadic trial \(X\), the lower Gram contribution is \(X^{\mathsf T}p_j+p_j^{\mathsf T}X-X^{\mathsf T}K_j^+X\). The upper uses \(K_j^-\) in the same expression and adds \(\|p_j-K_j^-X\|_F^2/\lambda_{\min}(K_j^-)\) times the identity. The included diagonal bound follows by summing \(2\min(S,D)\) from each incident interval, where \(S,D\) are its positive sum and difference coefficients. Thus both enclosures apply to the genuine continuous norm including all endpoint correlations. The six-column trace matrices lie between bounds of operator width below \(1.478\,10^{-17}\) and \(1.701\,10^{-17}\) for domain and range, with least eigenvalue \(>.999999998\) in both cases. Using the original two-wave lower Gram \(57.19330967I\), and the exact cross block above, gives least eigenvalues \(>.916324582\) and \(>.916324583\) for the complete eight-column Grams. All their principal four-column submatrices are therefore positive definite. The independent rational Gram output has SHA-256 c97b9d6118660405f1f5b449a11210584bbb2e307673f3dd6ebd919f91d61e99. [Directed trace Gram](r508_physical_material_integral/r633_global_material_trace_gram_bounds.py)

### Two directed forms at the larger shift

Let \(R\) denote the applicable matrix of Riesz representatives as a map from four real coordinates to the material space. Let \(\overline G\succeq R^*R\) be the complete measured upper Gram. Then \(J=R\overline G^{-1}R^*\) is a positive contraction, with the same kernel as \(R^*\). Set \(c=10^{-6}\). The domain dilation has diagonal blocks \(-cI_X+sJ_D,-cI_Y\) and off-diagonal blocks \(B^*,B\); the range dilation instead uses \(-cI_X,-cI_Y+sJ_R\). When their negative index attains the original half dimension, Schur elimination gives respectively
\[
 \|Bx\|^2+cs\langle x,J_Dx\rangle\ge c^2\|x\|^2,\qquad
 \|B^*y\|^2+cs\langle y,J_Ry\rangle\ge c^2\|y\|^2 .
\]
This yields the asserted lower bounds on the two kernels. A comparison with \(s>c\) leaves the indicated full quadratic term on vectors outside the kernel.

Use the two original assembled material shifts \(2.13\,10^{-6}\). Add each new column at each interface exactly once at scale 4096, before the two original gauges. All four joined matrices retain the original lower scalar count 50,589 and upper count 50,584, the original signed witnesses and their Gram. Keep the original directed port radii and \(\delta=1/1024\); the new auxiliary diagonal is \(-\overline G/[4096^2s(1-\delta)/2]\). Both finite Riesz coefficient errors and the \(P_5\)-orthogonal continuous radial errors are charged at \(2s(1/\delta-1)\) divided by the Schur lower bound of the two original coordinates in \(\overline G\). A nodal value functional contributes zero on the zero-end derivative complement. No original port, assembly shift or zero-end error is dropped. [Directed four-face computation](r508_physical_material_integral/r633_global_material_observation_certificate.py)

At \(s/c=64\), using only the first two extra columns, the common upper-Gram Schur lower bound is \(>55.76439970\). With \(\rho=4.79154174\,10^{-10}\), both positive field rooms exceed \(1.0434504217\,10^{-6}\); the required debit is below \(1.0002253532\,10^{-6}\). The remaining radial coercivity exceeds .09988616369. The exact certified negative count is 8,773,827 in each orientation. In the full matrix of 504 tests, 234 attain all three conditions. The counts at half dimension plus \(0,1,2,3,4\) occur 234, 18, 108, 18, 126 times. On the grid \(1,4,16,64,256,1024,16384\), the first passing \(s/c\) for \(c=10^{-6},6\,10^{-7},3\,10^{-7},10^{-7}\) is respectively \(64,64,256,1024\), in each orientation, for two, four and six additional directions and all three reserves \(0,2.43\,10^{-10},4.79154174\,10^{-10}\).

A separate exact evaluation of the two extra columns at \(c=10^{-6}\), with all four saved directed terminal matrices and the larger common reserve, gives a passing comparison in each orientation at \(s/c=36.927315\); at 36.927314 each count is 8,773,828. Both field rooms at the passing value still exceed \(1.0434504217\,10^{-6}\) and the radial coercivity exceeds .09988616369. This locates a change of index of the certified comparison on this rational grid. The complete finite-output SHA-256 is 6a10ec749c8ace3ea71981256292bc4ae201d92dac375c4472840c51c8c0c559. [Refined terminal](r508_physical_material_integral/r633_distributed_material_feedback.py)

### Consequence for the original Gauss source

For the domain orientation write \(T=cI-sJ_D\), \(S=B^*B-cT\) and \(Bz=r\). On the resolvent side of the certified comparison, direct Schur elimination gives
\[
 \langle(0,r),D^{-1}(0,r)\rangle
 =\langle z,Tz\rangle+c\langle Tz,S^{-1}Tz\rangle
 \ge c\|z\|^2-s\|\overline G^{-1/2}R_D^*z\|^2 .
\]
Use the limiting comparison from smaller \(c\) if necessary; both diagonal blocks gain the strict scalar margin when \(s\) is held fixed. The common zero-centered scalar source reserve is the original \(P_0/34+\rho I\) and \(306/.0998\) radial allowance, after the explicit new four-observation debits. The two field rooms and radial bound above leave that reserve in both complete faces. In particular its source square \(\sigma_r^2\) bounds the left side by the original ordered source Schur argument. The larger specialized ray weight, and the unprojected inverse at \(c=10^{-6}\), are not assumed.

For the original zero-phase R628 datum, remove the same known quintic, sleeves, trial and pulse comparison as in the unrestricted proof. Apply the displayed estimate to the combined **scalar** residual \(r_f-\xi r_p\); let \(z=B^{-1}(r_f-\xi r_p)\) for this scalar right-hand side, with zero gauge entries. The original common reserve bounds its square root by \(6.559012\,10^{-14}+1.503783\,10^{-9}\cdot3.479143\,10^{-6}<7.082200\,10^{-14}\). Bound the independent residual gauges by the existing unrestricted \(10^8\) gain, and restore the known comparison. This adds less than
\[
 D_0=2.259636\,10^{-12}
 \quad\text{from}\quad
 4.395\,10^{-17}+|\xi|T_p+
 10^8(2.241\,10^{-20}+|\xi|\,3.074358\,10^{-18}),
\]
with \(T_p=1.236115\,10^{-5}+3.358096\,10^{-11}(31.433103)+1.002192\,10^{-11}(95.329815)\). Therefore the unheld full response obeys
\[
 \|(h,16\delta\eta,\delta\kappa)\|\le D_0+
 \sqrt{(7.082200\,10^{-11})^2+36.927315\,\|\overline G^{-1/2}R_D^*z\|^2}.
\]
The held field adds \(.0036|\xi|\). A joint observation norm below \(1.10848\,10^{-11}\) suffices for an unheld bound \(10^{-10}\). The actual four observations of this source still have to be evaluated to claim that improvement. The unrestricted \(7.104796\,10^{-10}\) unheld and \(7.158933\,10^{-10}\) held bounds stay available without this condition. [Original source, phase and gauge data](2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md)

### Original computation

Run 48432631600 completed the selector, all four whole-chain faces and the terminal. The selected NPZ member SHA-256 is 48d0b7d64b7a849c2f483788e562149db0d4e8c112a011950aa0568b779cdaf0 in artifact 16349231714, ZIP 9afbdb06f098754850c9d876dc33066eb5ebfcc17c50e8bb89ea7dce0dd702ab. The scalar face inputs use all 48 original large-shift packets from run 48370656076. The final artifact 16349341950 has ZIP SHA-256 fe1ea149f7d729c2251b3c93d9b3de2afa7c5be5a11649c3a26fe49b839058ed. Its complete 504-row member distributed-node-material-comparisons.json has SHA-256 a46f57b3130f27ac3068b3559754f827ac601108fa1553046ccf2fc73e8dafd6. Each of the following actual pulls read the two original README blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. [Successful complete-chain run](https://github.com/Rogerhu12/math-research-public/actions/runs/48432631600)

| Operation | Job | Actual pull UTC, 2026-12-09 | HEAD | Artifact |
| --- | ---: | --- | --- | ---: |
| Candidate selection | 148763031617 | 23:40:21.603716 | 9f291ba6aeab57796ece930d5bae0c27f23e87cd | 16349231714 |
| Domain lower | 148766338977 | 23:46:25.220099 | 58535f67a9c1636ae21ceea5fd3393200af0133e | 16347826891 |
| Domain upper | 148766338930 | 23:46:23.946906 | 8a6dc46875b8b71605e9ae5cbdd0abc812554364 | 16348742633 |
| Range lower | 148766338813 | 23:46:20.252699 | 8a6dc46875b8b71605e9ae5cbdd0abc812554364 | 16347169445 |
| Range upper | 148766338941 | 23:46:19.133646 | 8a6dc46875b8b71605e9ae5cbdd0abc812554364 | 16349386471 |
| Terminal | 148767334880 | 23:48:18.077919 | e58e233a9835069c2e05e8af91d6324b188373fe | 16349341950 |
