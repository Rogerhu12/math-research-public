# One nonzero bordered determinant divisible at every tagged bad prime of a window

Use $E:y^2=x^3+17$ and the actual coefficients $b_n=[w^{6n}]g(w)$. Let $n_0$ be sufficiently large, $2\le s<n_0/8$, and $0\le i,j<s$. Put
$$
 h_i=n_0+2i,\qquad L_i=6h_i+1,\qquad H_{ij}=b_{4(n_0+i+j)}.
$$
Let $C$ be the $s$ by $s-1$ integer matrix with columns $e_i-e_{i+1}$, $0\le i<s-1$. Define
$$
 U=\operatorname{diag}(L_0^5,\ldots,L_{s-1}^5)\,C,\qquad
 M=\begin{pmatrix}H&U\\U^{\mathsf t}&0\end{pmatrix}.
$$
This is a single rational matrix for the whole window. Its determinant is nonzero. For each index $t$ for which $p=L_t$ is prime, its determinant is integral at $p$ if the whole usual $\Sha(E/\mathbb Q)[p^\infty]$ is infinite, and in that case
$$
                     v_p(\det M)\ge1 .
 \tag{1}
$$
More precisely there is a signed cofactor $\ell_t$ of $U$, a unit at $p$, for which
$$
 \det M-(-1)^{s-1}\ell_t^2 b_{4h_t}\in p\mathbb Z_p .
 \tag{2}
$$
This difference statement also applies when the central sample has negative valuation.

Indeed let $\ell_i=(-1)^i\det U_{\widehat i}$, with row $i$ removed. The incidence matrix has signed maximal minors all equal up to one common sign, so
$$
 \ell_i=\pm\prod_{k\ne i}L_k^5
$$
with the same sign at every index. Expansion by the last $s-1$ rows and columns gives $\det M=(-1)^{s-1}\sum_{i,j}\ell_i H_{ij}\ell_j$. For $p=L_t$ and $i\ne t$, $L_i-L_t=12(i-t)$ is nonzero of absolute value less than $p$. Thus $\ell_t$ is a unit and every $\ell_i$ with $i\ne t$ lies in $p^5\mathbb Z_p$. On the formal disk $g$ and $D_\varpi$ are integral outside the fixed bad set, so $v_p(b_{4n})\ge-v_p((24n)!)$. Throughout the matrix $24n\le24(n_0+2s-2)<30n_0<5p<p^2$ for these large primes. Every $H_{ij}$ consequently has valuation at least $-4$, and all terms except $i=j=t$ disappear modulo $p$. This proves (2). Since $h_t=(p-1)/6$, the [four-sample Selmer consequence](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) gives $b_{4h_t}\in p\mathbb Z_p$ if the whole usual primary group is infinite. This proves (1).

To see nonvanishing, the [pure fourth-subsequence pole formula](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) gives a genuine simple pole for each primitive Eisenstein lattice orbit modulo $\mu_6$. The six unit lattice elements form exactly one nearest orbit. Its pole in the variable $w^{24}$ is $\rho=(\Omega_\infty/f)^{24}>0$. Indeed both the period lattice and the conductor ideal are stable under complex conjugation, so the conjugate of $\Omega_\infty/f$ divided by itself is a sixth root of unity. The next possible lattice modulus is strictly larger. Removing the simple principal part at $\rho$ therefore leaves a function analytic on a strictly larger disk. Its coefficients are real, and there is a nonzero real constant $c$ such that $b_{4n}=c\,\rho^{-n}+O(R^{-n})$ for some $R>\rho$. All the $H_{ij}$ have the same strict sign when $n_0$ is sufficiently large. The signed cofactors also have constant sign, giving the claimed nonzero determinant.

The two diagonal factors in each cofactor product have total logarithmic size $10(s-1)\log n_0+O(s)$, since every $L_i$ is between $6n_0$ and $8n_0$. After removing the known common scalar $(\prod_i L_i^5)^2$, the remaining quantity is precisely the weighted sum $\pm\sum H_{ij}/(L_i^5L_j^5)$. Thus this construction places the actual bad-prime divisors in the same nonzero determinant but pays for its diagonal weights. It proves one factor at each tagged bad prime and gives no net product-formula inequality.

One may also take any $s$ by $s-1$ rational matrix $C$ of full column rank integral at the tagged primes. Choose fixed row signs so that its nonzero signed maximal minors have the same sign; each row sign changes all signed minors except the one skipping that row by the same factor. Formula (2) and nonvanishing still follow, although $\ell_t$ can now be a nonunit. If $C$ is obtained from low-index elliptic Hankel rows, their rational cofactor heights enter under the same scaling as their archimedean decay. No additional height saving follows from the two appearances of $C$ alone.