# Four complete material conormal columns on the nonlinear projected sphere

On the R556 physical \(P_3,\alpha_{1693}\) solution, let \(\Delta_{e,j}\) be the difference between the genuine complete raw conormal and the R547 compact trial conormal for the prescribed incident height at the actual turning section. The norm uses \(d\theta/(2\pi)\) and includes the mean and the full angular output.

| Incident \(j\) | South \(\|\Delta_{S,j}\|_2\) | North \(\|\Delta_{N,j}\|_2\) |
| --- | ---: | ---: |
| 10 | \(<.001905182\) | \(<.000397841\) |
| 13 | \(<.002337966\) | \(<.000450825\) |

These are the actual signed, projected-field material operators. The proof uses the absolute jet differences from \(v_b\) and the bound on the nonlinear correction around \(-q_3\) from the coordinate correction 29272de3. The Hamiltonian endpoint shear is a separate local multiplication. By the complete R556 two-root zero-height response \(<111.477129\), the Wronskian term bilinear in \(\Delta_S,\Delta_N\) costs \(<.000118\) for each of these four mode pairs.

Use the two reference positive-cap Dirichlet trials and the actual positive energy/Robin estimates of R559. For a source at root-distance \(t\) write \(A_{\min}(t)\) for the radial mass lower bound on its closed latitude interval, \(M_0\) for its bound at the turning root, \(\ell\) for the integrated positive log variation and \(g\) for the ground-state growth exponent. The earlier positive-cap Poisson estimate, stopped at the source latitude, gives
\[
 P(t)\le e^{\ell/2}\left[\min(f_{\max},e^{gt})\sqrt{M_0/A_{\min}(t)}
      +d\,f_{\max}\sqrt{t/A_{\min}(t)}\right].
\]
Here \(d\) is the previously priced contribution of the raw outer graph. One may also take the minimum with the full-collar Poisson bound. The values \((M_0,\ell,f_{\max},g,d,P_{\max})\) are \((1.550122,.00030815,2.49,1.276,.098902,6.707250)\) and \((.485473,.322645,4.30,3.043,.066405,10.523659)\).

Multiply the strong volume residual on every closed radial panel by its own \(P\), and every seam slope jump by \(P A_{\max}\). The true conormal discrepancy at the moving root is evaluated independently. Every tail of the incident height is restored with the compact cubic lift \(1-3x^2+2x^3\), \(x=t/L\). Its derivative vanishes at both ends and the integrals of the magnitudes of its first two derivatives are \(1,3/L\). Directly add its conormal and weighted volume error, taking the best separately priced \(L\) for each column. In the radial drift use the exact identity
\[
 \partial_\tau(-C W^{-3/2})+\partial_\theta(M W^{-3/2})
 =-W^{-3/2}\bigl[u(S-C)+(2K+3F/W)v_\tau\bigr].
\]
This follows by differentiating \(C,M,W\) in the original physical material coordinate. It cancels the two third angular-radial derivatives before enclosing the drift. Each closed interval encloses the complete Möbius-coordinate trigonometric polynomial by its centered 4,096-node enclosure and the Bernstein derivative bound. The scalar, metric, trial and permissible root-position seams are included. The two trials produce 1,791 and 5,136 closed radial leaves. No propagation of a trial through the negative band enters this conormal calculation.

The [source](r508_physical_material_integral/weighted_projected_polar_columns.py) and [receipt](2026-12-07-e68bc6c3-R556-localized-raw-conormals-receipt.json) give the four signed endpoint, volume, seam and trace-repair costs and both trial identities. The computation prices the two polar graphs on these incident columns. Matching their interior waves additionally requires the signed body and mixed interaction terms.
