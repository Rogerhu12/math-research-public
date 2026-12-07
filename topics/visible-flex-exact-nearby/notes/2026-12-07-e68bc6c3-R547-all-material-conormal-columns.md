# All 34 material conormal columns and their two-cap product

At either R540 double lock take the 17 material incident heights of R547, indexed by $j=8,\ldots,24$. Set $P=\{10,13\}$ and let $Q$ consist of the other 15 orders. With normalized physical circle measure the conormal errors of the true raw graphs satisfy the following operator norm bounds, from Euclidean incident coefficients to the full material $L^2$ output.

| End | $P$ | $Q$ |
|---|---:|---:|
| South | .00446312 | .02130435 |
| North, adjoint incident | .00279872 | .01572107 |

Use the original [four-column proof](2026-12-07-e68bc6c3-R547-strong-polar-conormals.md) on each additional trace. The six jobs of run 47775591796 cover all other orders on 1,790 southern and 5,135 northern closed time cells, with the same 4,096-node angular integration and complete tail bound. Each tested raw extension includes all intermediate modes and the mean. The northern turning momentum discrepancy for mode 24 is charged in full. The complete column bounds for this mode are .00829846 south and .01151467 north.

For each end and incident subspace sum the squares of the column prices before taking the square root. The complete momentum-to-height propagator has norm below 85.826 by R558. Thus the four operator norms of the double-error term on southern row spaces $P,Q$ and northern column spaces $P,Q$ satisfy
$$
\|\Delta_{S,i}^*T_{12}^*\Delta_{N,j}\|\ \le\
\begin{pmatrix}.00107206&.00602198\\ .00511736&.02874544\end{pmatrix}_{ij}.
$$
The complementary blocks of the physical Wronskian also contain the central propagation and the two mixed terms. Their pricing and coupling to incident orders outside 8–24 remain separate.

[Directed Q220 calculator](2026-12-07-e68bc6c3-R547-all-material-conormal-columns.mjs) · [Full inputs and integer output at scale $10^8$](2026-12-07-e68bc6c3-R547-all-material-conormal-columns-receipt.json)
