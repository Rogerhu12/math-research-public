# Smoothing a returned two-leg position around an exactly reproduced affine field on its original material sphere

The four independently restored trajectories here have the same binary octic material tensor. Each has two independent arrays of spatial coefficients and may include reference patches with moving support. Previous returns located large principal curvatures both at new samples and at contacts retained from earlier jobs. The following operator acts on an entire trajectory. Its free coefficients produce new positions, including new physical endpoints. The positive rational endpoint approximation and its rotation-derivative argument are given in the B1 paper *Two freely moving endpoint surfaces on the registered B1 metric*. We use its positivity principle on both full legs, with exact affine reproduction, an optional exact initial velocity and an additional equation at collapsing tangents.

## Physical position and affine reproduction

Write \(n\in S^2\) for the material label, \(X(n)\) for the actual fixed middle, and \(t\in[0,1]\) for the native load of a leg. Choose finitely many \(|a_j|\le1\), \(0<\lambda<1\) and an integer \(d\ge1\). Use
\[
 w_j(n)=\frac{(1+\lambda a_j\cdot n)^d}{\sum_i(1+\lambda a_i\cdot n)^d}.
\]
The denominator is at least \(N(1-\lambda)^d\). Let \(B_{\ell K}\) be the degree \(K\) Bernstein weights. Set \(Y=X+\sum_{\ell=1}^KB_{\ell K}D_\ell\), where \(D_\ell=M_\ell X+c_\ell+\sum_j w_j r_{\ell j}\) on each leg separately. To initialize \(D_\ell\), fit an affine displacement \(M_\ell X+c_\ell\) to the true donor displacements at load \(\ell/K\) and the kernel sites, then set \(r_{\ell j}\) to the actual residuals at those sites. If those displacements are affine in \(X\) and the site positions affinely span three-space, the exact least-squares fit has zero residual and reproduces that displacement everywhere. A finite floating fit and its stored coefficients define the reported physical candidate. Free steps subsequently vary the affine and residual coefficients together. Since \(\sum_jw_j=1\), one may absorb \(c_\ell\) into all \(r_{\ell j}\).

The principal branch allows \(D_1\) to move. In a second branch \(D_1\) is exactly \(V/K\), with \(V=\partial_tY_{\rm donor}(0,\cdot)\) obtained from the saved linear coefficients. Every original compact patch vanishes on a whole load interval at zero. The bounded-response multiplier has value one there and the response it multiplies vanishes there to at least order one. Thus the archived polynomial's linear coefficient plus the free linear coefficient gives the true first velocity. Higher Bernstein levels remain free on this branch. A previously established image-invariant derivative transfers only when the corresponding donor actually had that witness. The unprotected branch measures its own endpoint image difference. Both legs start at \(X\). For \(R=\operatorname{diag}(-1,-1,1)\) and \(S_5(u)=10u^3-15u^4+6u^5\), the actual joined motion is \(Y_0(1-S_5(2u),n)\) up to \(u=1/2\) and \(R Y_1(S_5(2u-1),Rn)\) thereafter. Since \(X(Rn)=RX(n)\), positions agree there. Both temporal derivatives through order two vanish at the join.

## Material jets and a direction for reopening thin tangents

Along a unit-speed great circle put \(l_j=\log[(1+\lambda a_j\cdot n)^d]\), let \(\mathbb E\) have the weights \(w_j\), and write \(\mu=\mathbb E r_j\). Differentiating the quotient gives
\[
 \mu'=\mathbb E[(r_j-\mu)l'_j],\qquad
 \mu''=\mathbb E[(r_j-\mu)((l'_j-\mathbb E l')^2+l''_j)] .
\]
With \(v=n'\), \(g_j=\lambda(a_j\cdot v)/(1+\lambda a_j\cdot n)\), the actual factors are \(l'_j=dg_j\), \(l_j''=d[-\lambda(a_j\cdot n)/(1+\lambda a_j\cdot n)-g_j^2]\). These formulas stay regular at both poles. In particular
\[
 |\mu'|\le \operatorname{diam}\{r_j\}\,d\lambda/\sqrt{1-\lambda^2},\qquad
 |\mu''|\le \operatorname{diam}\{r_j\}
 [d^2\lambda^2/(1-\lambda^2)+d\lambda/(1-\lambda)+d\lambda^2/(1-\lambda^2)] .
\]
Here the maximum of \(|g_j|\) is bounded by \(\lambda/\sqrt{1-\lambda^2}\), as follows by maximizing \(\lambda^2(1-x^2)/(1+\lambda x)^2\) over \(x\in[-1,1]\). The variance in the second derivative is bounded by the square of this bound times \(d^2\). Polarization yields mixed derivatives. The numerical implementation differentiates numerator and common denominator before multiplying the spatial coefficients.

At an observed material point write \(T=L\,dY\), where \(L g L^T=I\) in the physical chart. For the current thin tangent pick an SVD \(T=U\Sigma V^T\). Along a finite Cartesian update add a directional equation
\[
 u_i^T(\delta T)v_i=1-\sigma_i .
\]
A small positive singular value has true simple-eigenvalue differential \(u_i^T\delta T v_i\). The same row at a multiple value requests recovery in the chosen frame. Its coefficient does not contain the small factor \(2\sigma_i\) present in the squared-Gram differential. It is a shape direction associated with the actual material tangent, not a lower bound on the singular values after the finite update. The physical two-jet, all Gram eigenvalues, curvature and both normal-ball orders are read again after each proposed change.

## Whole endpoint enclosure

For a material cell, bound the actual fixed-\(X\) affine contribution in each coordinate. Enclose each positive unnormalized weight between \(l_j,u_j\). For any fixed scalar \(c\), the numerator of \(\mu-c\) lies between \(\sum_j\min(l_j(r_j-c),u_j(r_j-c))\) and the corresponding sum of maxima. Divide by a positive lower or upper enclosure of the total weight according to the sign and intersect the result with the convex range of the residual controls. This bounds each coordinate on the complete cell. At the physical endpoint \(B_{KK}(1)=1\), so the enclosure uses only \(D_K\). Directed diameter, two-handed material bounds and terminal-chord image bounds then use the two separately changed positions. The working grid diameter provides a different, sampled normalization. The frozen metric and the previous acceptance counts remain those of the four actual sources.