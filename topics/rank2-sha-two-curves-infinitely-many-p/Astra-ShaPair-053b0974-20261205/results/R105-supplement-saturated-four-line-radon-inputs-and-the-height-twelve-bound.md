# Integral four-line Radon lifts for the original positive middle Gram

**Proved intermediate result.** The lower order for the input norm is exact; the remaining determinant budget still does not prove the original infinitude claim.

Use the Gaussian convolution table, its positive operator \(K_d\), and \(A=\mathbf F_{p^2}[H]=\mathbf F_{p^2}[X,Y]/(X^p,Y^p)\) from [the positive middle Gram calculation](R105-a-positive-middle-gram-matrix-for-both-original-curves.md). Here \(H=\mathbf F_p^2\), \(I=(X,Y)\), and the two original curves retain their separate Gram matrices. We construct \(s=p-2\) integral vectors \(v_\lambda\) with coefficients bounded by an absolute constant. Their initial terms are a basis of \(I^{p-3}/I^{p-2}\). The new matrices have the same characteristic-zero positivity, the same all-entry vanishing modulo \(p\) when the original input lies in \(I^3\), and the same rank at least \(p-4\) modulo \(p\) when its actual quadratic term is nonzero. Their determinant bounds improve to
\[
             \log\det\mathcal G_d
       \le (p-2)(12\log p+3\log\log p+O_{137,219}(1)).                  \tag{1}
\]

**Four exact integer line sums.** From each line in \(H^\vee\) select one nonzero linear form. Fix three of them, \(\lambda_0,\lambda_1,\lambda_2\). Their squares are a basis of the binary quadratics over \(\mathbf F_p\), by the three-point Vandermonde determinant and \(p\ne2\). For each remaining form \(\lambda\), let \(A_\lambda=1\) and choose \(A_j\) so that
\[
                \lambda(x)^2+\sum_{j=0}^2 A_j\lambda_j(x)^2=0
                      \qquad(x\in H).
\]
For each selected coefficient \(A\), take integers \(w_A(t)\equiv At^2\bmod p\), \(t\in\mathbf F_p\), with \(|w_A(t)|\le2p\) and \(\sum_t w_A(t)=0\) in \(\mathbf Z\). For an explicit choice start with least centered representatives. Their sum is a multiple of \(p\) because \(\sum t^2=0\) in \(\mathbf F_p\). Its magnitude is at most \(p(p-1)/2\). Alter \(|\sum_t w_A(t)|/p\) different entries by the opposite signed \(p\). For \(A=1\) keep \(w_1(1)=1\); there are enough other entries. Define
\[
                 v_\lambda(x)=\frac1p\left(
                    w_1(\lambda(x))+\sum_{j=0}^2 w_{A_j}(\lambda_j(x))
                                          \right).
\]
The quadratic identity proves integrality pointwise, and \(|v_\lambda(x)|\le8\). Its total sum is zero. Write \(R_\mu v(t)=\sum_{\mu(x)=t}v(x)\) for its line sums. On a fiber of \(\mu\) every nonproportional linear form runs through \(\mathbf F_p\) exactly once. The chosen representatives therefore give the exact integer identities
\[
 R_\lambda v_\lambda=w_1,\qquad R_{\lambda_j}v_\lambda=w_{A_j},
 \qquad R_\mu v_\lambda=0\quad\text{on every remaining direction}.
\]
In particular \(v\mapsto(R_\lambda v(1))_\lambda\), using only the \(p-2\) private directions, is an integral left inverse to this entire column matrix. Its column lattice is saturated.

**The initial terms.** Reduction of \(R_\mu\) is the pushforward of group algebras. On the initial linear forms it sends \((X,Y)\) to \((\mu(1,0)Z,\mu(0,1)Z)\), with \(Z\) the augmentation generator for \(\mathbf F_p\). The vector \(t\mapsto At^2\bmod p\) has its first possible term \(-A Z^{p-3}/(p-3)!\), by the finite power sums. A nonzero homogeneous binary form of degree \(j<p-3\) cannot vanish on all \(p+1\) directions. The displayed Radon identities hence imply \(v_\lambda\in I^{p-3}\) modulo \(p\). In degree \(p-3\) their evaluation matrix on the private forms is a nonzero scalar times the identity. This proves the basis claim. It also preserves all rank and positivity conclusions from the indicated middle Gram theorem.

The squared norm \(\|v_\lambda\|_2^2\le64p^2\) has optimal order among integral lifts with a nonzero initial form in this degree. Indeed choose a direction \(\mu\) where that form does not vanish. In the cyclic group ring the subspace \((Z^{p-3})\) is the three-dimensional space of coefficient functions spanned by \(1,t,t^2\), as follows by their distinct initial degrees. Thus \(R_\mu v(t)\bmod p\) is an actual quadratic function with nonzero leading coefficient. For Gaussian integer coefficients take a real or imaginary coordinate on which that coefficient is nonzero. The resulting polynomial has at least \((p+1)/2\) distinct values in \(\mathbf F_p\). Any \((p+1)/2\) distinct integral residues have a sum of squared least representatives \(\gg p^3\). Hence \(\sum_t|R_\mu v(t)|^2\gg p^3\), whereas Cauchy–Schwarz on the \(p\) points of each fiber bounds the same sum by \(p\|v\|_2^2\).

**The complex estimate.** Pull all the columns back by a common uniformly random \(g\in\mathrm{GL}_2(\mathbf F_p)\), keeping the actual operator \(K_d\) fixed. This permutes the lines and preserves the degree filtration and its basis property. For any fixed convolution array \(b\) on \(H\) and any zero-mean vector \(v\), additive Parseval and transitivity on the \(p^2-1\) nontrivial frequencies give
\[
 \mathbf E_g\|M(b)g v\|_2^2
   =\frac{p^2}{p^2-1}\|v\|_2^2
      \left(\|b\|_2^2-\frac{|\sum_h b(h)|^2}{p^2}\right).
\]
In the original form \(K_d=M(c_d)^*M(c_d)+p^2\sum_\delta M(B_{d,\delta})^*M(B_{d,\delta})\), the preceding theorem gives
\(\sum_\delta\|B_{d,\delta}\|_2^2\ll_d p^8(\log p)^3\) and, for its mean-zero rounding of the angular lifts, \(\mathbf E\|c_d\|_2^2\ll_d p^{10}(\log p)^3\). Apply the formula conditional on those lifts, for all \(p-2\) columns. Taking the sum of the traces for both curves yields one choice of the lifts and of \(g\) for which each trace is \(O_d((p-2)p^{12}(\log p)^3)\). The arithmetic–geometric mean inequality proves (1). The basis change acts on the testing vectors. It requires no geometric action of the whole linear group on the marked curve.

With the common choices, the sum \(\mathcal G_{137}+\mathcal G_{219}\) is positive definite and satisfies the same bound (1), with a different fixed constant. If both original curves are bad, it is entrywise divisible by \(p\). The leading height constant is now 12 against the proved bad-divisor constant 1.
