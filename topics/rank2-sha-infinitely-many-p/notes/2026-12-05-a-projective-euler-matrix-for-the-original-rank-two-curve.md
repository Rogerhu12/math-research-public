# A projective Euler matrix for the original rank-two curve

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Put $K=\mathbf Q(\sqrt{-3})$, $E_+:y^2=x^3+17$, $E_-:y^2=x^3-17$. Use the periods, rational sources $g_\pm$, and Hecke characters $\psi_\pm$ of the [rank-zero denominator construction](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md). Define
$$
 R_n=b_{-,4n},\qquad P_n=-2(-64)^{4n}b_{+,4n},\qquad P_n/R_n=A_{4n}\quad(n\ge1).
$$
Every $R_n$ is nonzero. Let $\mathcal S$ be the monoid of integral ideals supported over the primes $r\equiv7\bmod12$, away from the conductors, and put
$$
 x_a=\psi_-(a)^{-24},\qquad w_a=2^{\omega(a)}(-1)^{\Omega(a)}/\psi_-(a).
$$
The functions $\omega,\Omega$ count different prime ideal divisors and prime ideal divisors with multiplicity. We have $x_{ab}=x_ax_b$, $|x_a|=(Na)^{-12}$, and distinct ideals have distinct nodes. In the chosen complex embedding
$$
 V_n=\sqrt3 A_{4n}=\sum_{a\in\mathcal S}w_ax_a^n .
$$
The absolute weights after a shift by one are summable.

Fix a prime ideal $q_0\mid7$ and a finite nonempty set $T\subset\mathcal S$ of ideals prime to $q_0$. Write $d=|T|$, $s=2d$. With consecutive row indices $n=u,\ldots,u+s-1$, $u\ge1$, form the square matrix
$$
 \mathcal M_{u,T}(n,a,0)=R_nx_a^n,\qquad
 \mathcal M_{u,T}(n,a,1)=P_nx_a^n\qquad(a\in T).
$$
It is defined over $K$. Taking $T$ stable under conjugation and prime to both primes above $7$ gives a rational determinant. Indeed, conjugation permutes both sets of columns identically, so the two signs multiply to one. One can take all such ideals up to any norm threshold.

## A specified full spectral minor and an archimedean estimate

In the complex analysis divide each row by $R_n$ and multiply each column of block one by $\sqrt3$. The resulting columns are evaluations of $x_a^n$ and $x_a^nV_n$. For a formal label $[c]$ with evaluation $x_c^n$, their spectral coefficient vectors are those of
$$
 [a],\qquad [a]V,\qquad V=\sum_{b\in\mathcal S}w_b[b],\qquad [a][b]=[ab].
$$
Use the $s$ spectral rows $T\sqcup q_0T$, ordering $T$ by nondecreasing norm. The upper left block is the identity and the lower left is zero. In the lower right block the row $q_0b$ and column $a$ have entry zero unless $a\mid b$. When $a\mid b$ the entry is $w_{q_0}w_{b/a}$, since $q_0\nmid b$. This block is lower triangular with diagonal $w_{q_0}=-2/\psi_-(q_0)\ne0$. The full spectral minor is exactly $w_{q_0}^d$, using labels of norm at most $7\max_{a\in T}Na$. In particular the $s$ formal columns are independent over $\mathbf C$.

Order all nodes in $\mathcal S$ by nondecreasing norm. The rank-zero denominator construction gives $|x_j|\ll j^{-12}(\log(2j))^{-6}$. The Cauchy–Binet expansion for successive rows contains one Vandermonde in the selected nodes. For $j_1<\cdots<j_s$ it satisfies
$$
 |\Delta(x_{j_1},\ldots,x_{j_s})|
 \le (2C)^{s(s-1)/2}
 \prod_{i=1}^{s}i^{-12(s-i)}(\log(2i))^{-6(s-i)} .
$$
The sum of the absolute spectral minors weighted by the product of the nodes' absolute $u$th powers is at most $C_1^s$, uniformly in $T$ and $u\ge1$. Expanding each minor bounds the sum by the product of the weighted column sums. Each column sum is at most $\max(1,\sum_b|w_bx_b|)$ because $|x_a|\le1$. The coefficient formula for $R_n$ and absolute convergence at $n=1$ give $|R_n|\le C_2^{n+1}$. Restoring the row and column scalars gives
$$
 \log|\det\mathcal M_{u,T}|
 \le -6s^2\log s-3s^2\log\log s+O(s^2+su).
$$
This is uniform in $T$ of size $s/2$. It bounds the unnormalized determinant.

## Nonzero consecutive row determinants

For each fixed $T$, nonzero consecutive row determinants occur at arbitrarily large starting indices, with bounded gaps depending on $T$. A nonzero coefficient minor alone would leave possible cancellations between different spectral contributions in the evaluated determinant.

Use the ring of all complex formal sums on $\mathcal S$ under Dirichlet multiplication. Order labels by norm and resolve ties lexicographically on the exponents in a fixed enumeration of the permitted primes. Each bounded-norm set is finite, the order is compatible with multiplication, and the least label of a product of two nonzero sums is the product of the least labels. The ring therefore has a fraction field. The map $\sigma([a])=x_a[a]$ is an automorphism. Its fixed field is $\mathbf C$. In fact, invariance of $U/W$ gives $\sigma(U)W=U\sigma(W)$. Comparison at the least label gives $x_{a_U}=x_{a_W}$, hence $a_U=a_W$. Subtract the ratio of the two leading coefficients from $U/W$. If the resulting fixed element were nonzero its numerator would have a larger least label than $W$, contradicting the same comparison.

If $s$ elements $F_j$ are independent over the fixed field then the difference determinant $\det(\sigma^iF_j)_{0\le i<s}$ is nonzero. Divide each row by $\sigma^i F_1$, then subtract each preceding row working from the bottom upward. Expansion in the constant first column reduces the determinant to that of $(\sigma-1)(F_j/F_1)$, $j>1$. These $s-1$ elements are independent, since a constant linear dependence would make a combination of $F_j/F_1$ fixed and contradict the original independence. Induction proves the assertion.

Apply this to $[a],[a]V$. The determinant is a nonzero formal series $H=\sum h_c[c]$ satisfying $\sum|h_cx_c|<\infty$ by absolute convergence of the finite products in the determinant. Its evaluation gives the consecutive row determinant after the complex scalings above. Let $B$ be the least norm having at least one nonzero coefficient, and let $t$ be the number of nonzero coefficients on that shell. After division by $B^{-12u}$ the first shell contributes $\sum_{j=1}^t h_jz_j^u$ for distinct $z_j$ of modulus one. All remaining terms are $O_T(\rho^u)$ for some $\rho<1$, by the gap to the next norm and absolute convergence after one shift. The $t$ consecutive first-shell evaluations starting at $u$ are obtained from the vector $(h_jz_j^u)$ by the invertible Vandermonde matrix $(z_j^i)_{0\le i<t}$. Their maximum absolute value is bounded below by a positive $T$-dependent constant, uniformly in $u$. For large $u$ the same conclusion holds for the normalized full series on that block. Since $R_n\ne0$, at least one of the $t$ starting indices gives a nonzero determinant of the original matrix. Neither the threshold nor the bound on gaps has been bounded uniformly in $T$.

## Denominators, both alternants, and the original local condition

At finite places all entries can be formed directly from $R_n,P_n$. Row clearings need only take account of the two original sources, including their common $(24n)!$ Taylor normalization. Away from a fixed finite set the coefficients multiplied by $(24n)!$ are integral: they are actual invariant derivatives at the origin on a good smooth model, and the prime-to-residue-characteristic conductor poles are separated from the origin. The finite-place cost of the remaining column factors is explicit. Set $y_a=1/x_a=\psi_-(a)^{24}$ and $n_{\max}=u+s-1$. Multiplying each column by $y_a^{n_{\max}}$ changes its geometric factors to the integral powers $y_a^{n_{\max}-n}$, and $|N_{K/\mathbf Q}y_a|=(Na)^{24}$. There is no division by the numerator of any moving rank-zero derivative.

For any row clearings that make $R_n,P_n$ integral, introduce independent node variables in the two column blocks. The determinant is an alternating polynomial in each block over the integer coefficient ring, so it is divisible there by $\Delta(X_0)\Delta(X_1)$. Specializing gives the factor $\Delta(x_T)^2$. Its size is already included in the archimedean estimate. Dividing by it changes the logarithmic bound by $-2\log|\Delta(x_T)|$. Alternatively, first multiply both copies of each column by $y_a^{n_{\max}}$. The resulting row-cleared determinant is an alternating polynomial in the two blocks of $y$ variables, divisible there by their Vandermondes. With $\Delta(t)=\prod_{a<b}(t_b-t_a)$ in a fixed order one has
$$
 \Delta(y_T)^2=\Delta(x_T)^2\prod_{a\in T} y_a^{2(d-1)} .
$$
The alternant-divided expression in the $y$ description therefore equals the $x$-alternant quotient times $\prod_{a\in T} y_a^{2(n_{\max}-d+1)}$, with identical row clearings. These are two descriptions of a single normalization.

Finally consider a sufficiently large ordinary nonanomalous study prime $p$, and put $h=(p-1)/6$. On the rows $h\mid4n$, the rank-zero unit theorem makes $(24n)!R_n$ a $p$-unit. If the whole usual $\Sha(E_+/\mathbf Q)[p^\infty]$ is infinite, then on these rows
$$
 v_p(P_n/R_n)\ge4\bigl(1+v_p(4n/h)\bigr).
$$
For $p$ outside the norms of the column labels these statements apply to the two blocks after the original row normalization. Moreover $x_a^n\equiv1$ at the selected prime of $K$ on all these rows. The strengthened condition is on the indicated original moments. The coefficient minor and bounded-gap nonvanishing do not imply an extra divisibility of a specified evaluation minor; a compatible determinant divisibility and a net global estimate remain open.
