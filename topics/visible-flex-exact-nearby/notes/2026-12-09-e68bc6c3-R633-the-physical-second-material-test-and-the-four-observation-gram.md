# The physical second material test and the four-observation Gram

For the R628 response on the two original nine-element intervals, the second projected source and the physical cost of replacing its comparison coefficient together contribute less than \(1.923805\,10^{-17}\) for \(q_1\) and \(1.893629\,10^{-17}\) for \(q_3\). These sums include all sixteen derivative jumps in the replacement. The angular return from the weighted projection and the other terms in the compensated identity retain their separate costs.

| Original test | Smooth projected source | Replacement in volume | At the jumps | Complete replacement |
| --- | ---: | ---: | ---: | ---: |
| \(q_1\) | \(<1.923055\,10^{-17}\) | \(\le6.3\,10^{-21}\) | \(\le1.2\,10^{-21}\) | \(\le7.5\,10^{-21}\) |
| \(q_3\) | \(<1.892919\,10^{-17}\) | \(\le6.0\,10^{-21}\) | \(\le1.1\,10^{-21}\) | \(\le7.1\,10^{-21}\) |

## Replacement in the full weak action

Use the original angular variable \(X=3\theta\) and normalized measure \(d\tau\,d\theta/(2\pi)\). Put \(g=\nabla h\) and \(\Delta U=\alpha(U-\widetilde U)\). On the open elements apply \(L_A q=\mathrm{div}(A\nabla q)\) to \(\chi g^\top\Delta U g\). Each interior node also supplies \(a[\partial_\tau q]\) because the same tangential trace occurs from both sides. The cutoff vanishes at all four patch endpoints.

On each common time piece the original physical boxes bound \(|a|,|b|,|c|\) for the raw symmetric material matrix. The Codazzi formulas bound the flat divergence by the metric contribution \(|u|(|a|+|c|,2|b|)\) plus \(J(2|K|+3|F|/W)(1.54w,.72w)\). Consequently the absolute body coefficient is bounded by
\[
 s=\chi_{\max}\|\Delta U\|_{\rm op}\big[
 |a|Q_{\tau\tau}+2|b|Q_{\tau\theta}+|c|Q_{\theta\theta}
 +|(\mathrm{div}A)_1|Q_\tau+|(\mathrm{div}A)_2|Q_\theta\big].
\]
Here the \(Q\)'s are the actual Bernstein and Fourier bounds on the indicated derivatives of the specified \(q\). The coefficient error uses the original endpoint and path enclosures with the original \(\alpha\) bound. The intersections of the physical and comparison intervals include all regular pieces and thin sleeves. Their widths must total the exact cell width.

For the piece energy \(E_i=\int_i |g|^2\), the true physical height-derivative bounds give \(E_i\le |i|w^2(1.00001)^2(H_s^2+H_\theta^2)\), and \(\sum_i E_i\le(7.158933\,10^{-10})^2\). Filling these capacities in decreasing order of \(s_i\) uses the common energy once for both patches. At each interior node the original signed radial polynomial gives
\[
 \|[q_\tau]\|_{L^1_\theta}\le\|[q_\tau]\|_{L^2_\theta}
 =\Big(\sum_{j=0}^{354}m_j|[q_{\tau,j}]|^2\Big)^{1/2},
 \qquad m_0=1,\quad m_{j>0}=1/2 .
\]
Multiply by the true cutoff at the node, by the squared pointwise gradient bound, and by the smaller of the two valid limiting bounds for \(|a|\|\Delta U\|\). Both patchwise jump sums are at most \(1.1\,10^{-21}\) in the first patch and \(10^{-22}\) in the second. The full price uses the unrounded sums.

The entries below bound the sum of the absolute angular coefficients of \(q\) uniformly on each original element. Rational conversion of the original two endpoint functions and five internal shape functions supplies the seven signed Bernstein controls. Each physical angular derivative brings a factor \(3j\).

| Element | \(q_1\) | \(q_3\) |
| ---: | ---: | ---: |
| 3031 | 0.305852 | 0.350550 |
| 3032 | 0.304637 | 0.351963 |
| 3033 | 0.304542 | 0.353894 |
| 3034 | 0.303292 | 0.355145 |
| 3035 | 0.301485 | 0.355090 |
| 3036 | 0.300611 | 0.354621 |
| 3037 | 0.299043 | 0.353340 |
| 3038 | 0.297741 | 0.351332 |
| 3039 | 0.296864 | 0.348155 |
| 3076 | 0.313728 | 0.278409 |
| 3077 | 0.313580 | 0.276532 |
| 3078 | 0.313020 | 0.275001 |
| 3079 | 0.311318 | 0.274283 |
| 3080 | 0.310574 | 0.274401 |
| 3081 | 0.308515 | 0.274676 |
| 3082 | 0.305799 | 0.277856 |
| 3083 | 0.303346 | 0.283193 |
| 3084 | 0.300857 | 0.288501 |

## A lower bound on the true Gram

Take the two original material \(H^1\) Riesz observations and the measured nodal covectors at nodes 1709 and 2822. The upper left block of their true Hilbert Gram dominates \(57.19330967 I_2\). The four cross entries come from exact rational dot products of the binary nodal covectors with the original 355-mode traces. For the remaining block restrict the radial fields to two disjoint subintervals, with zero endpoint values on each. The squared norm of the nodal observation inside its own interval equals
\[
 \sum_{j=0}^{354}{|p_j|^2\over m_j k_j(\coth(k_j d_-)+\coth(k_jd_+))},
 \qquad k_j=\sqrt{1+9j^2}.
\]
The distances run from the physical test node to its two interval endpoints. The function \(k\coth(kd)\) is increasing. A dyadic upper square root and a positive Taylor lower bound for \(\tanh\) give rational lower bounds on the summands. Disjoint supports give a diagonal lower matrix for the whole two-observation block, including its unrestricted off-diagonal coupling. Both lower diagonal entries exceed \(0.99999999999998\).

The resulting four-dimensional rational lower matrix has smallest Gershgorin endpoint greater than **0.92927671**. Thus the four genuine observations are linearly independent. The positive contraction in the [four-observation inertia test](2026-12-09-e68bc6c3-R633-two-directed-faces-at-one-millionth.md) uses a separate upper Gram. Its reported excess of two negative directions at the stronger tested penalties remains in force.

[Run 48422799118](https://github.com/Rogerhu12/math-research-public/actions/runs/48422799118), job 148728320411, read the six original packages. The actual pull was 2026-12-09 22:41:08.110404 UTC at 0c0799a8a781de9b99a1b77d94d367a1062d67f1. Root and topic rules had blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Artifact 16342847524 has ZIP SHA-256 0b87714235ccb02240a5fddbcbb86835f9de66781860f62705d6efcf9bbce1f5.

| Member | SHA-256 |
| --- | --- |
| second-projected-source.json | 83537a4ca6acf2e35fbff4f44383eb10ea3ef1fa0532572ca23045190fdabe9e |
| second-material-replacement.json | 6a67bfda9931d370c50495b63a3d86fa6882422e5c42deacd46d99774b349872 |
| four-true-trace-gram.json | 3bb303a490313238edaf1173c925e1d253a21a3394442aa1eb1aac264c39462e |
| rules.json | e2c38d071010766aa0a346e3e5d84cf7fdc9ecd29cd034ae79f93e98d86aa7b7 |

[Coefficient reader](r508_physical_material_integral/r633_second_material_replacement.py) · [True Gram reader](r508_physical_material_integral/r633_four_true_material_gram.py) · [Projected source reader](r508_physical_material_integral/r633_second_projected_material_source.py)
