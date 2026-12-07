# Sparse half-turn indices at the nonlinear meridional solution

Use the actual rotation and coefficient of [R560](../results/R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md), with normalized angular periods \(2\pi\), and fix \(J\ge512\). Put \(g=.1464809701\). On the positive Hardy half let \(D e_j=j e_j\). In the double halfweight \(D^{1/2}(\cdot)D^{1/2}\) the diagonal model has entries
\[
d_j=j(1+\exp(2\pi i(j\alpha+b/j))),\qquad |d_j|>g.
\]
The other, conjugate Hardy half has the same singular values. This construction uses physical Fourier indices **in the true characteristic labels**. A coefficient or remainder estimated in a different basis enters only after a proven change of trace.

For every \(j\) choose an odd integer \(t_j\) minimizing \(|h_j-b|\), where \(h_j=-j(j\alpha-t_j/2)\). Split the full tail into \(E=\{j\ge J: |h_j-b|<2\}\) and its complement \(G\). On \(G\) the closest half-integer gives \(2\le |h_j-b|\le j/2\), and hence
\[
 |d_j|=2j|\sin(\pi (h_j-b)/j)|\ge2j\sin(2\pi/j)>12.56 .
\]
The final inequality follows from \(\sin t\ge t-t^3/6\) and \(j\ge512\). For distinct \(j,k\in E\), the difference of their half-integers is integral, so, writing \(l=|j-k|\),
\[
 .09615/l<\|l\alpha\|\le |h_j|/j+|h_k|/k
 < 2(2+.774973)/J,\qquad l>.01732J.
\]
Here the first inequality is the homogeneous arithmetic estimate in R509. In the union of the two Hardy halves the same-sign frequency differences obey this separation; opposite-sign differences have size at least \(2J\).

In particular every mean-zero multiplier with angular Fourier support \(|k|\le\lfloor.01732J\rfloor\) has **zero compression on \(E\)**, including the conjugate reflection block with Fourier index \(j+k\). This remains true after left and right multiplication by bounded diagonal phases. More generally, in a finite sum of Toeplitz, reflected Hankel and diagonal-phase terms, replace each symbol by any approximating trigonometric polynomial of that degree. Price the \(E\)-to-\(E\) block by the sum of the uniform approximation errors times their exterior factors, retaining any constant diagonal separately. For a complete multiplier of supremum \(B\), its full \(L^2\) operator norm is at most \(B\). A sum with several different exterior factors uses the corresponding sum or an independently established joint norm.

Suppose the double halfweighted row on **all** \(j\ge J\) is \(d+M+K\), where \(\|M\|\le B,\ \|P_E M P_E\|\le e\), and \(\|K\|\le c\). It suffices that
\[
B+c<12.56,\qquad
e+c+\frac{(B+c)^2}{12.56-B-c}<g.
\]
Indeed the closed \(G\) block has inverse norm at most \((12.56-B-c)^{-1}\) by composition with the bounded inverse of its diagonal. The Schur complement on \(E\) then has inverse norm at most the reciprocal of the remaining margin in the second displayed inequality. Reconstruction includes every intermediate \(G\) index. The same argument applies to the unbounded diagonal on its natural domain by factoring out its inverse. The two-block test works for nonselfadjoint rows.

For scale, if a **same-basis** full nonconstant part has \(B\le.25\), the cost of both cross terms for \(c=0\) is below .005078. With \(e\le.01,\ c\le.12\) the complete perturbation of the \(E\) diagonal is below .14124, leaving a positive margin. These are examples of sufficient norm conditions. R560 pays the diagonal gap on the actual nonlinear meridian. The same-meridian symbol approximation and the full polar and wave remainders in this trace must be estimated separately. Modes below \(J\), their coupling to the compressed tail and the remaining angular Gauss equations require their own Schur or nonlinear estimates.

Any fixed threshold \(T>0\) can replace 2, with complement gap \(2J\sin(\pi T/J)\) for \(J\ge2T\), and separation \(.09615J/(2(T+.774973))\). Thus the leading, zero-mean, same-direction symbol can also be removed qualitatively from the sparse subspace by uniform polynomial approximation of a continuous symbol. No regularity of a conjugating multiplier, cutoff suppression of intermediate angular modes, or summability of its Fourier series is needed for this argument.
