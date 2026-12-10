# R1628 — A bounded dual Hermite reading for both study types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md)。以下保留全部证明正文。

# A single two-type Hermite reading with a uniformly bounded real value and a superexponential tail

Use the rational integral input $P_*$ and the primal lattices $\mathcal B_N\subset\mathcal M_N\subset W_N$ of [the simultaneous ordinary and inert comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Degree $N$ runs over multiples of six and $W_N$ has coordinates $w^6,\ldots,w^N$ in the marked rational frame $U=(\sigma/w)^{90}$. Let $c>0$ be the fixed integer for which $UP_*(w^6)=cC$, $C=s_{225}$. In the dual rational space use the basis
$$
    h_n(f)=n![z^n]U(z)f(w(z)^6),\qquad 6\mid n,\quad0<n\le N .
$$
These are coordinate functionals on *all* jets. In particular $h_n(P_*)=c\,h_n(C)$. Put $D_p(N)=\lfloor N/(p-\chi_K(p))\rfloor$, $e_p(N)=D_p(N)+v_p(D_p(N)!)$ and
$$
 J(n)=\prod_{\substack{p\notin S\\p\ {\rm split}}}
                    p^{e_p(n)-v_p(n!)} .
$$
The local constants $a_p^*$ are the original ordinary logarithmic moment or the marked inert first derivative in the normalization of the primal comparison. A zero is assigned infinite valuation.

For each $N$ there is one rational linear combination
$$
                  x_N=\sum_{\substack{0<n\le N\\6\mid n}} c_{N,n}\,h_n(P_*)
$$
with the simultaneous properties
$$
 \begin{split}
   {\rm den}(x_N)&=\prod_{p\notin S}p^{(e_p(N)-v_p(a_p^*))_+},\\
   |c_{N,n}|&\le [2\,n!J(n)]^{-1},\\
   \sup_N |x_N|&<\infty,\qquad
   \sum_{m<n\le N}|c_{N,n}h_n(P_*)|
        \le \exp\big(-\tfrac12 m\log m+O(m+1)\big).
 \end{split}                                                     \tag{1}
$$
The coefficients may be chosen without using $P_*$ or the values of its moments. A bound on the whole reading includes both reduction types in one rational number with an exact finite-place denominator.

For a full integral lattice $L$ in a rational space write $L^\vee$ for its $\mathbf Z$-valued dual. The finite pairing
$$
 \mathcal B_N^\vee/\mathcal M_N^\vee
      \ \times\ \mathcal M_N/\mathcal B_N \longrightarrow\mathbf Q/\mathbf Z
$$
is perfect by Smith form. The primal group is cyclic of order $\prod_{p\notin S}p^{e_p(N)}$. Choose a generator of its dual and any rational lift $\tau_N\in\mathcal B_N^\vee$. A generator of the character group of a finite cyclic group is faithful. The denominator of $\tau_N(P_*)$ is consequently **exactly** the order of $P_*$ in the primal group, including at the finite exceptional places, where it is one. This proves the first part of (1) using the actual order in R1585, not the order of the ambient cyclic group.

Here is the leading dual coefficient. The map $\mathcal M_n\to\mathcal M_{n-6}$ is onto and its kernel in the pure last $w^n$ line is $J(n)\mathbf Z$. This follows also by dividing the two determinant indices in the primal comparison. In the Hermite evaluation basis the diagonal at this pure last coordinate is $n!$. Hence
$$
                  [h_n]\mathcal M_n^\vee
                            =(n!J(n))^{-1}\mathbf Z .             \tag{2}
$$
Indeed integrality on the kernel forces that denominator. Conversely an integer linear form on the pure kernel extends to the whole lattice since its quotient is free. A lower-level dual functional, pulled back to level $N$, keeps its coefficients on $h_j$ for $j\le n$ and acquires no higher terms.

Reduce the coefficients of the chosen lift in descending order by (2), choosing at each step the representative in the half-open interval of length $1/(n!J(n))$ centered at zero. Each adjustment belongs to $\mathcal M_N^\vee$, so the same character is retained. Uniqueness for each dual class follows by considering the largest coefficient where two such representatives differ. This proves the second assertion in (1). In particular the inert places enter the leading dual basis through $v_p(n!)$ even though they impose no first primal lattice restriction. This is the difference from the only-ordinary dual estimate.

Finally on the complex plane the fixed degree-$90$ section has $|C(z)|\le A\exp(B|z|^2)$ in the reduced frame, by the Gaussian metric and compactness of a lattice fundamental parallelogram. Cauchy's inequality at radius proportional to $\sqrt n$ gives $|[z^n]C|\le\exp(-\tfrac12 n\log n+O(n))$. Since $J(n)\ge1$, (2) bounds each summand of (1) by $|c|\,|[z^n]C|/2$. The resulting series is absolutely summable and its tail has the last bound in (1).

If only finitely many study primes have finite usual primary group, then (1) puts $x_N$ on a rational grid of denominator at most $\exp(O_T(N))$, where $T$ is that finite set. The superexponential error in (1) measures approximation to the *actual low partial reading with the same $N$-dependent coefficients*. Those coefficients need not agree when $N$ changes. Bounding the distance to that partial reading is not a bound on the distance to an integer. This distinction persists even though the whole real reading is now bounded independently of the window.
