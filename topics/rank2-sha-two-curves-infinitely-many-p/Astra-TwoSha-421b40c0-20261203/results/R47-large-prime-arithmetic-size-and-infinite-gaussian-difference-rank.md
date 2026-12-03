# R47. Arithmetic size and multiplicative translates of the fixed Gaussian difference germ

**已证明；全局中间结果。** Fix one of the two matched, nonzero, weight-one cuspidal theta sections of R23. In the marked reference chart let \(B=B(t)\), \(T=tU(t)\), \(X=T/B=t+O(t^2)\), and write
\[
 g(X)=B(t(X))F_\theta(t(X))=\sum_{m\ge1}\kappa_m X^m,\qquad
 H_\alpha(t)=\sum_{j\ge1}h_jt^j
 =B(t)^{-1}\sum_{m\ge1}\frac{\kappa_m X(t)^m}{\gamma^m-1}.
\]
Here \(\alpha\) is a fixed Gaussian split prime respecting the tame marking, and \(\gamma=\alpha/\bar\alpha\) or its inverse according to the chosen angular orientation. In particular \(\gamma\) has infinite order. All coefficients in these formal series are in a single number field \(K\). Its choice is fixed throughout. The angle \(X\) and the original algebraic coordinate \(t\) play different roles in the two statements below.

## 1. The entire part of the denominator at rational primes larger than the truncation

Use valuations \(v(p)=1\) at \(v\mid p\), set \(w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]\), and write \(|a|_{v,*}=p^{-w_vv(a)}\). Use the corresponding degree weights at infinity, so these absolute values satisfy the product formula. Put \(\log^+0=0\) and \(v(0)=+\infty\). There is a fixed finite set \(S\) of rational primes such that, for every \(n\ge1\), \(p\notin S\), \(p>n\) and \(v\mid p\), one has
\[
 \boxed{\quad
 \max_{j\le n}\log^+ |h_j|_{v,*}
 = w_v\log p\,\max_{1\le m\le n}
       \bigl(v(\alpha^m-\bar\alpha^m)-v(\kappa_m)\bigr)_+ .
 \quad}                                                        \tag{1}
\]
Consequently the sum of the right-hand sides over \(v\mid p,\ p>n,\ p\notin S\) is exactly the corresponding part of the logarithmic least common denominator of the first \(n\) coefficients, normalized by \([K:\mathbf Q]\).

**Proof.** Spread out the smooth original marked chart, the marked point, its étale parameter \(t\), its Hodge frame and the regular algebraic theta section, removing finitely many primes. At these good places the Taylor series of \(F_\theta(t)\) has integral coefficients, by completion of the étale chart at the point. Include the ramified rational primes of \(K\), primes over \(6N(\alpha)\) and the primes of the fixed markings and scaling constants in \(S\).

The actual Gauss–Manin solutions here are the two fixed hypergeometric series of R17/R21, with \(z=c t^2\) for a fixed \(c\in K^\times\):
\[
 B={}_2F_1(1/12,5/12;1/2;ct^2),\qquad
 T=t\,{}_2F_1(7/12,11/12;3/2;ct^2).
\]
Thus the coefficients at degrees \(2k\) of \(B\) and \(2k+1\) of \(T\), respectively, are
\[
 \frac{c^k\prod_{a=0}^{k-1}(12a+1)(12a+5)}{36^k(2k)!},
 \qquad
 \frac{c^k\prod_{a=0}^{k-1}(12a+7)(12a+11)}{36^k(2k+1)!}.
\]
This follows from \((1/2)_k k!=(2k)!/4^k\) and \((3/2)_k k!=(2k+1)!/4^k\). It proves integrality of both truncations modulo \(t^{n+1}\) if \(p>n\). The unit \(B\) has constant coefficient one, \(X=T/B\) has linear coefficient one, and their multiplicative and compositional inverses, respectively, are integral to the same order by recursion. The map on coefficient vectors \((u_m)_{1\le m\le n}\mapsto [t^{\le n}]B(t)^{-1}\sum_{m=1}^nu_m X(t)^m\) consequently has matrix and inverse in \(\mathrm{GL}_n(\mathcal O_{K_v})\). It preserves the maximum norm. Taking \((u_m)=(\kappa_m/(\gamma^m-1))\) gives the equality of the two maximum norms, including their positive logarithms. Applying the inverse change to \(F_\theta(t)\) also shows \(v(\kappa_m)\ge0\) for every \(m\le n\). The factors \(\alpha,\bar\alpha\) are units at \(v\), so \(v(\gamma^m-1)=v(\alpha^m-\bar\alpha^m)\) in either orientation. This proves (1).

There is also an exact grouping by Lucas divisors. For \(p>n\) and \(v\mid p\), set \(s_v=\operatorname{ord}(\gamma\bmod v)\). When \(s_v>n\), (1) is zero. For \(s=s_v\le n\), put \(\Phi_s(A,B)=B^{\varphi(s)}\Phi_s(A/B)\), using the ordinary cyclotomic polynomial on the right. At the good place \(v\), only \(\Phi_s(\alpha,\bar\alpha)\) among the factors \(\Phi_e(\alpha,\bar\alpha)\), \(e\mid s\), has positive valuation. This follows from the exact residue order and \(p\nmid s\). Inversion of \(\gamma\) preserves its order. For \(1\le k\le n/s\), the geometric sum \((\gamma^{ks}-1)/(\gamma^s-1)\) reduces to \(k\not\equiv0\pmod p\). Thus the right-hand side of (1) equals exactly
\[
 w_v\log p\,\left(v\bigl(\Phi_s(\alpha,\bar\alpha)\bigr)
             -\min_{1\le k\le n/s}v(\kappa_{ks})\right)_+.              \tag{2}
\]
In particular multiple indices with the same residue order count once, and the cancellation necessary at that prime involves the common divisor of **all** the indicated numerators. In the present signed packet the support restriction of R25 further allows the minimum to be taken over \(4\mid ks\), taking the empty minimum as \(+\infty\).

For \(n\) sufficiently large the finite exceptional rational primes are all \(\le n\). The unweighted upper bound obtained by discarding every numerator \(\kappa_m\) on the right of (1) and using a product in place of the least common multiple is \(O_\alpha(n^2)\) after summing the weighted logarithms. Indeed the nonzero Gaussian integers \(\alpha^m-\bar\alpha^m\) have norm \(\le4N(\alpha)^m\). André's zero-tail requirement implies that the sum in (1) over all \(p>n\), divided by \(n\), tends to zero. This is a necessary portion of the requirement. It neither estimates the other range \(l\le p\le n\) nor asserts a lower bound on the size of the true uncancelled denominators.

If \(p>n+1\), any positive contribution for \(v\mid p\) has \(\operatorname{ord}(\gamma\bmod v)\le n\). This order divides \(p-1\) for rational \(p\) split in \(\mathbf Q(i)\), and \(p+1\) for \(p\) inert. None of the indices \(1\le m\le n\) is a positive multiple of the corresponding full group order. Thus the existing central Hecke estimates at indices \(j(p\pm1)\) do not bound this part by direct substitution. A cancellation result for the actual \(\kappa_m\) at these generally noncentral indices, or a different arithmetic size argument, is required for such an application.

**A large prime at every supported degree and necessary divisibility at almost all these degrees.** Let \(s\ge4\) be divisible by four and put \(P_s=P(|\Phi_s(\alpha,\bar\alpha)|)\), the largest rational prime factor. The homogeneous cyclotomic value is a nonzero rational integer, since it is a symmetric polynomial in the two conjugate algebraic integers for \(s>1\). Theorem 1.1 of C. L. Stewart, *On divisors of Lucas and Lehmer numbers*, Acta Math. 211 (2013), 291–314, gives for every sufficiently large \(s\)
\[
                  P_s>s\exp\!\left(\frac{\log s}{104\log\log s}\right).
\]
Here \((\alpha+\bar\alpha)^2\) and \(\alpha\bar\alpha\) are nonzero integers and \(\alpha/\bar\alpha\) is not torsion, as required. For \(n/2<s\le n\) one therefore has \(P_s>n+1\), uniformly for large \(n\). At every \(v\mid P_s\) the residue order of \(\gamma\) is exactly \(s\), since \(P_s\nmid s\alpha\bar\alpha\) and \(\Phi_s\) has precisely the primitive roots modulo \(P_s\). Thus the \(P_s\) are distinct for distinct \(s\) in this interval. There is only \(k=1\) in (2).

It follows unconditionally that the large-prime piece of the *uncancelled denominator* obtained by using the numerators \(1\) at the positive multiples of four has logarithm at least \((n/8+O(1))\log n\). For the actual coefficients a precise necessary condition is
\[
 \tau(H_\alpha)=0\ \Longrightarrow\
 \#\{\,n/2<s\le n:4\mid s,\ \exists v\mid P_s,\
       v(\kappa_s)<v(\Phi_s(\alpha,\bar\alpha))\,\}
          =o(n/\log n).                                                   \tag{4}
\]
Indeed each exceptional \(s\) contributes at least \((\log n)/[K:\mathbf Q]\) in (2), because \(P_s>n\) is unramified and at any failing place the valuation gap is a positive integer. Their contributions add over distinct rational primes. The sum is \(o(n)\) if \(\tau=0\). The number of supported residue classes in the interval was counted before imposing \(\kappa_s\ne0\); a zero coefficient automatically gives the required divisibility. The theorem gives neither \(\kappa_s\bmod P_s\) nor which of the split and inert cases occurs. It identifies large prime powers the true numerators would have to absorb and supplies no local-to-global assertion for the usual Tate–Shafarevich group.

Primary source: C. L. Stewart, Theorem 1.1, published pp. 294–295, [author-hosted published text](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf), https://doi.org/10.1007/s11511-013-0105-y .

## 2. Infinite linear independence in the coordinate where the Gaussian action is a dilation

For every finite set \(J\) of distinct nonnegative integers, the functions
\[
                         g(\gamma^j X),\qquad j\in J,
                                                                    \tag{3}
\]
are linearly independent over \(\mathbf C(X)\). In particular \(g\) satisfies no finite-order nonzero linear \(\gamma\)-difference equation with rational coefficients in \(X\). The normalized unknown \(y(X)=B(t(X))H_\alpha(t(X))\) satisfies \(y(\gamma X)-y(X)=g(X)\). It also belongs to no finite-dimensional vector space over \(\mathbf C(X)\) stable under \(u(X)\mapsto u(\gamma X)\), since such a space would contain all translates of \(g\).

**Proof.** Use the equality in the final paragraph of R27. With \(Z=(\tau-i)/(\tau+i)=c_0 X\), \(c_0\ne0\), and the nonzero weight-one cusp form \(f=F_\theta^{\rm per}\), it gives
\[
                  g(X)=\frac{f(\tau)}{k(0)(1-Z)}.
\]
The relation holds first as a germ and hence, in this variable, throughout its analytic Cayley disk. Its Taylor support is infinite. Otherwise \(g\) would be a polynomial. At \(\tau=iy\) and \(y\to+\infty\), holomorphic cuspidality at infinity gives \(f(iy)=O(e^{-c_1y})\) for some \(c_1>0\), while \(1-Z=2/(y+1)\). A polynomial in \(X=Z/c_0\) decaying faster than every power of \(1-Z\) at \(Z=1\) is zero, contradicting \(f\ne0\).

For each \(j\), choose \(a,b\in\mathbf Q\) such that \(\beta_j=\left(\begin{smallmatrix}a&-b\\ b&a\end{smallmatrix}\right)\) sends \(Z\) to \(\gamma^j Z\). This is possible since \(\gamma^j=(a-ib)/(a+ib)\) for the appropriate Gaussian power. Also \(\beta_j\tau+i=(a+ib)(\tau+i)/(b\tau+a)\). The ratio \(g(\gamma^j X)/g(X)\) is therefore a nonzero constant times \((f|_1\beta_j)(\tau)/f(\tau)\). For a finite set of \(j\), all these ratios are meromorphic modular functions for a common finite-index subgroup \(\Gamma'\subseteq\mathrm{SL}_2(\mathbf Z)\): intersect the original congruence subgroup with its finitely many rational conjugates, and pass to the kernels of the finite multiplier characters. Denote the resulting modular function field by \(L\).

The function \(X\) is transcendental over \(L\). Otherwise the orbit of \(X\) under precomposition by \(\Gamma'\) would consist of roots of a single nonzero polynomial over \(L\), hence be finite. But \(X\) is a nonconstant Möbius function of \(\tau\), and precomposing it by the distinct positive powers of a nontrivial translation in \(\Gamma'\) gives infinitely many distinct functions. Now a rational-coefficient dependence among (3), after division by \(g(X)\) and clearing denominators, is a polynomial identity in \(X\) with coefficients in \(L\). Every coefficient must vanish. This produces a nontrivial constant-linear dependence among (3) if the original relation was nontrivial. For constant coefficients \(d_j\), the coefficient of \(X^m\) in that dependence is \(\kappa_m\sum_{j\in J}d_j(\gamma^m)^j\). The infinite support just proved and the infinite order of \(\gamma\) give infinitely many distinct roots of the polynomial \(\sum_{j\in J}d_jY^j\), a contradiction.

## 3. Exact scope of the published criteria

Tang, §3.1.3–3.1.5 (after André, Theorem 5.4.3 and Corollary 5.4.5), uses *meromorphic* uniformizations \(h(0)=0,\ h'(0)=1,\ g=y\circ h\). In product-formula normalization, the coefficient requirements include \(\tau(y)=\inf_l\limsup_n n^{-1}\sum_{v\mid p,\ p\ge l}\max_{j\le n}\log^+|y_j|_{v,*}=0\) and \(\rho(y)=\sum_v\limsup_n n^{-1}\max_{j\le n}\log^+|y_j|_{v,*}<\infty\), together with a strictly greater than one product of the uniformization radii. With unweighted local radii this product uses exponents \(w_v\). For the fixed \(H_\alpha(t)\), first-odd-shell pole removal under the usual-infinite assumption at tame-full inert primes improves **holomorphic** continuation. Its meromorphic continuation already reaches the open disk before the first even shell at every sufficiently large inert prime. Neither the required zero tail for (1) nor strict positivity of the global product follows by replacing meromorphic radii with the improved holomorphic statements. Bost–Chambert-Loir, Definition 3.7 and Theorem 6.1, use arithmetic sizes of germs and a strictly positive canonical Arakelov degree; their own example \(\log(1+t)\) has radius one at every finite place and fails A-analyticity.

Di Vizio, Theorem 7.1.1, proves rational triviality for a finite-rank arithmetic \(\gamma\)-difference module over a difference algebra in \(K(X)\), under an identity for the full reduction of the iterate of order \(\operatorname{ord}(\gamma\bmod v)\) at almost every finite place (the modulus uses \(1-\gamma^{\operatorname{ord}(\gamma\bmod v)}\)). In the diagonal coordinate \(X\), (3) rules out putting the actual forcing term, or \(y\), in such a finite-dimensional linear difference space. In the algebraic parameter \(t\), the Gaussian operator is an isogeny correspondence on moving markings, not the rational dilation \(t\mapsto\gamma t\). The \(p\)-line trace of the fixed germ is a separate operator. At an inert prime, the adjacent Gaussian CM quotient points have \(t_C(0)\ne0\); substitution into a formal power series at the center does not itself define their values. The true trace uses the established \(p\)-adic continuation there. Its vanishing at the original bad primes does not supply a finite rational difference system or the reductions required by the cited theorem.

Primary references: Y. Tang, *Algebraic solutions of differential equations over the projective line minus three points*, §3.1, https://web.math.princeton.edu/~yunqingt/p-curv.pdf . J.-B. Bost and A. Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, §§3,6, https://arxiv.org/abs/math/0702593 . L. Di Vizio, *Arithmetic theory of q-difference equations*, Theorem 7.1.1, https://arxiv.org/abs/math/0104178 .

