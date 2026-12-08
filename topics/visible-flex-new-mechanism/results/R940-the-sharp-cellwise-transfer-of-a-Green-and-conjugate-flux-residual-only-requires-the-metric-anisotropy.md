# Transferring a Green residual from a reference metric to the true physical metric

Fix an oriented material chart with coordinate area \(dx\). Let \(G\) be the true first fundamental form and \(A=\sqrt{\det G}\,G^{-1}\). For a reference metric define \(\bar A\) the same way. Suppose \(K^{-1}\bar A\preceq A\preceq K\bar A\) at a point, where \(K\ge1\). The two matrices have determinant one. Let \(D\) have rows formed by the trial potential and conjugate one-forms, using their prescribed singular parts and harmonic periods. Choose the signs in \(D\) so that the desired orientation subtracts \(2\det D\) in the squared residual. Define \(s_1\ge s_2\ge0\) as the singular values of \(D\bar A^{1/2}\) and \(\epsilon=\operatorname{sgn}\det D\). Then
\[
\mathrm{tr}(DAD^T)-2\det D
\;\le\;
(\sqrt K\,s_1-\epsilon s_2/\sqrt K)^2.
\]
At determinant zero the formula means \(s_2=0\). This is a sharp pointwise upper bound over the allowed physical coefficient matrices. To verify it, diagonalize \(D\bar A^{1/2}\) on the left and right. The eigenvalues of \(\bar A^{-1/2}A\bar A^{-1/2}\) are \(k\) and \(k^{-1}\) with \(1\le k\le K\). Pairing the largest eigenvalues maximizes the trace at \(ks_1^2+k^{-1}s_2^2\). This expression is increasing for \(k\ge1\). The signed wedge product \(\det D\) is independent of \(A\).

The following cell form uses integrals available with conforming polynomial pairs. Write \(b=s_1-\epsilon s_2\), \(c=s_1+\epsilon s_2\) and \(\ell=\tfrac12\log K\). With an upper bound \(K_C\) on a whole cell, the triangle inequality gives
\[
\|{\rm CR}_G\|_{L^2(C,dx)}
 \le \cosh(\ell_C)\|b\|_{L^2(C,dx)}
       +\sinh(\ell_C)\|c\|_{L^2(C,dx)}.
\]
For constant \(\bar A\), both squared integrands are polynomials whenever \(D\) is polynomial on that cell. They are exactly the two traces \(\mathrm{tr}(D\bar A D^T)\mp 2\det D\). For a periodic conjugate coordinate include its known constant derivative before forming \(D\). A reference residual of zero contributes squared error proportional to \(\sinh^2(\ell_C)\), retaining the cancellation of the leading conformal term.

One possible certificate for \(K_C\) needs just the tangent matrix and a bound on its variation. Write the physical world tangent matrix as \(E\in\mathbb R^{3\times2}\). At a reference point take \(G_0=E_0^TE_0\) and \(P=G_0^{-1/2}\). If \(\|(E-E_0)P\|_2\le q<1\) on the cell, the singular values of \(EP\) lie in \([1-q,1+q]\). In this frame the eigenvalues of the energy coefficient relative to \(\bar A\) are the ratio of these singular values and its reciprocal. Consequently \(K_C\le (1+q)/(1-q)\). For a rectangular cell, \(q\) can be obtained by integrating upper bounds on each column of \(\partial_i E\,P\) over two coordinate segments, with the same fixed \(P\). A metric enclosure that eliminates tangential rotations and isotropic scaling can further improve this sufficient \(q\) bound.

The finite physical certificate sums the squares of the cell bounds. At a logarithmic pole the individual reference and conjugate Dirichlet energies can be infinite. Use the exactly common polar chart, or retain the pointwise weight before integration. An anisotropy error \(O(\rho^\beta)\), \(\beta>0\), makes its product with a \(1/\rho\) pole gradient square-integrable against planar area. This result estimates the flux error for the submitted conforming fields. To obtain a continuous numerical bound for a particular surface one still needs interval enclosures of its physical chart metrics and of the singular-region contribution. Obtaining more Gaussian samples or an exact nested Galerkin identity on one quadrature table does not supply those enclosures.
