# Simultaneously centered Gaussian lifts for the original second-derivative correlations

Fix \(d=137,219\), \(E_d:y^2=x^3-d^2x\), and the full original smoothed odd Robert function \(f_d\). Let \(b=\partial^2\log f_d\), \(\tau=-x/y\), \(p\) a sufficiently large good inert prime, \(q=p^2\), \(m=q-1\), and \(G=(\mathbf Z[i]/p)^\times\). Use the fixed \(B_d\) and the complete original table of [the second-derivative theorem](R104-the-second-derivative-row-and-nonzero-original-correlations.md):
\[
 H_d(a)=\frac{B_d}{p}\sum_{c\in G}\tau(T_c)b(T_{ac})\in\mathbf Z[i].
\]
That theorem proves \(\widehat H_d(1)=\sum_a\omega(a)H_d(a)\ne0\), and \(\widehat H_d(1)\in p^4\mathbf Z_{p^2}\) when \(D_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\ge4\). The characteristic-zero nonvanishing uses the full original primitive Fourier component. Both curves may use the same residue labeling \(G\), with independent primitive points.

There is a **single** choice of Gaussian integers \(w(a)\equiv\omega(a)\pmod {p^4}\) for which every original translated correlation
\[
 Z_{d,s}=\sum_{a\in G}w(a)H_d(sa),\qquad d\in\{137,219\},\ s\in G
\]
satisfies
\[
 |Z_{d,s}|\ll_{137,219}p^6(\log p)^2. \tag{1}
\]
For each \(d\), some \(Z_{d,s}\ne0\). If \(D_d\ge4\), every \(Z_{d,s}\) is divisible by \(p^4\). The nonzero shifts may depend on \(d\); the common weights may depend on \(p\). This is an improved size bound for the actual integers, not a horizontal nonvanishing theorem.

## The norm of the actual table

Use counting measure on \(G\). The complex torus grid has mesh comparable to \(1/p\). Its distance from the fixed simple poles of \(\tau\) and fixed double poles of \(b\) is \(\gg_d1/p\), since these poles have bounded torsion order prime to \(p\). Counting points in disks gives the decreasing rearrangements
\[
 |\tau|^*(k)\ll_d p/\sqrt{k},\qquad |b|^*(k)\ll_d p^2/k,\quad 1\le k\le m.
\]
Consequently
\[
 \|\tau\|_2\ll_d p\sqrt{\log p},\qquad
 \|b\|_1\ll_d p^2\log p,\qquad
 \|H_d\|_2\le |B_d|p^{-1}\|\tau\|_2\|b\|_1
 \ll_d p^2(\log p)^{3/2}. \tag{2}
\]
For the convolution inequality, write the defining sum as a linear combination with coefficients \(b(T_c)\) of the permuted vectors \(a\mapsto\tau(T_{a^{-1}c})\). Thus the normalization by \(p\) and both original kernels remain in (2).

## Simultaneous rounding and nonvanishing

The reduction map \(\mathbf Z[i]/p^4\to\mathbf Z_{p^2}/p^4\) is an isomorphism. Write \(\omega(a)\bmod p^4=x_a+i y_a\), \(0\le x_a,y_a<P=p^4\). Independently in both coordinates and at every \(a\), replace \(x\) by \(x\) with probability \(1-x/P\) and by \(x-P\) with probability \(x/P\). Each coordinate is mean zero, has range length at most \(P\), and preserves its residue.

For a mean-zero real variable \(V\) in an interval of length \(L\),
\(\log\mathbb E e^{tV}\le t^2L^2/8\). Indeed its second derivative is the variance in a tilted probability measure, bounded by \(L^2/4\) by taking the midpoint as a candidate mean; integrate twice from zero. For either real coordinate of \(Z_{d,s}\), the sum of the squared lengths of the independent scaled intervals is at most \(P^2\|H_d\|_2^2\). Multiplying the moment bounds and optimizing exponential Markov gives
\[
 \Pr\{|Z_{d,s}|>tP\|H_d\|_2\}\le4e^{-t^2}.
\]
One coordinate must exceed \(tP\|H_d\|_2/\sqrt2\) in absolute value. A union bound over the \(2m\) pairs \((d,s)\), with \(t=\sqrt{\log(16m)}\), leaves probability at least \(1/2\) for simultaneous success. Equation (2) proves (1).

For every outcome, reduction gives
\[
 Z_{d,s}\equiv\omega(s)^{-1}\widehat H_d(1)\pmod {p^4}.
\]
Moreover
\[
 \sum_s\omega(s)Z_{d,s}
   =\widehat H_d(1)\sum_a w(a)\omega(a)^{-1}\ne0,
\]
because the last factor is \(m\bmod p^4\). Hence the **same** weights enjoying (1) still yield a nonzero correlation on each original curve. One of its real and imaginary coordinates is a nonzero rational integer with this bound and the stated divisibility. The remaining size gap is \(p^2(\log p)^2\). The probabilistic argument is a finite existence proof of weights; it is not a probability model for the original primes.

## An integral trace-one filter

Let \(S=\{x\in\mathbf F_{p^2}:\operatorname{Tr}(x)=1\}\) and
\(Ih(a)=\sum_{x\in S}h(ax)\). For \(N_Uh(a)=\sum_{u\in U}h(au)\),
\[
 I^\dagger I=p\,\mathrm{Id}+N_G-N_{\mathbf F_p^\times}. \tag{3}
\]
The number of \(x\) satisfying \(\operatorname{Tr}(x)=\operatorname{Tr}(tx)=1\) is \(p\) at \(t=1\), zero at other \(t\in\mathbf F_p^\times\), and one otherwise. This proves (3). Both norms annihilate \(H_d\), since \(H_d(-a)=-H_d(a)\), and the same is true of its \(I\)-iterates. Thus
\(\|I^4H_d\|_2=p^2\|H_d\|_2\).

At \(\widehat h(r)=\sum_a\omega(a)^r h(a)\), \(I\) acts by
\(J_r=\sum_{x\in S}\omega(x)^{-r}\).
Write \(1\le r<m\), \(r=r_0+pr_1\), \(0\le r_i<p\), and assume \(p-1\nmid r\).
If \(r_0+r_1>p-1\), then on \(S\)
\[
 x^{-r}=x^{p-1-r_0}(1-x)^{p-1-r_1}
\]
has degree \(<p-1\). Its sum over the affine \(\mathbf F_p\)-line is zero, so \(p\mid J_r\). Equation (3) gives \(J_rJ_{m-r}=p\); both factors are integral. Applying the same argument to \(m-r\) shows
\[
 v_pJ_r=1\ (r_0+r_1>p-1),\qquad
 v_pJ_r=0\ (r_0+r_1<p-1).
\]
The equality case is excluded by the central-character assumption.

Within \(r\equiv1\bmod(p-1)\), only \(r=1,p\) lie on the unit triangle. Changing \(T\) to \([i]T\) proves \(H_d(ia)=-iH_d(a)\); hence \(\widehat H_d(p)=0\) because \(p\equiv3\bmod4\). In that entire central class, the Fourier transform of \(I^4H_d\) modulo \(p^4\) is therefore supported at \(1\), with unit multiplier there. Its complex norm cost is exactly \(p^2\). Bound (1) already holds for the original table before applying this filter; no unpriced central-character projection is used to improve it.
