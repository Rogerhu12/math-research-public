# R1772 — Two fixed binomial prefixes and the complete supersingular trace without a moving harmonic matrix

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)。以下保留全部证明正文。

# Two fixed binomial prefixes and the complete supersingular trace without a moving harmonic matrix

Use the actual polynomial $\bar U=\overline{U_{n,c,\phi}/p}$ of [the harmonic matrix formula](../notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md) with $2n+1=p$ inert. The following fixed rational sequences suffice:
$$
 w_i=\binom{2i}i^2/16^i,\qquad
 V_i=\sum_{j=0}^i w_j,\qquad
 W_i=\sum_{j=1}^i\frac1{j^2 w_j}.
$$
Put $\epsilon=(-1)^n$. For $0\le k<n$ and $0\le t\le n$ define
$$
 b_k=\frac{1-\epsilon V_k}{(k+1/2)^2 w_k},
       \qquad b_{n+t}=\epsilon w_t\left(\frac{W_n}2-W_t\right).
                                                                    \tag{1}
$$
Set $b_{3n-k}=-b_k$ for $0\le k<n$. All entries in (1) are integral at $p$. Then
$$
   \boxed{\quad
     \mathcal B_{p,c}(\bar\phi)=
                 16\sum_{k=0}^{3n} b_k [x^k]\bar U\quad \text{in } k .
           \quad}                                                   \tag{2}
$$
In particular the entire coefficient vector on the polynomial side takes linearly many field operations and no extraction of supersingular points. In (2) one may replace $b_{n+t}$ by $-\epsilon w_t W_t$ if one first antisymmetrizes $\bar U$ under $U\mapsto x^{3n}U(1/x)$, retaining its minus part. This removes the only endpoint value $W_n$ from the weights. The two prefixes in (1) are taken in the indicated order and the actual old polynomial is retained.

## A recurrence before reduction

Put $J=J_n=\sum a_{n,j}x^j$ as in the harmonic matrix formula. Over the rationals write
$$
 I_k=\int_0^1 x^k J(x)\,dx,\qquad
 R_k=\sum_{j=0}^n a_{n,j}\frac{H_j-H_k}{j+k+1},
             \qquad H_k=\sum_{i=1}^k\frac1i .
$$
Write $\mathcal D f=(x(1-x) f')'$ and $N=n(n+1)$. The polynomial $F=\sum a_{n,j}H_j x^j$ satisfies
$$
                (\mathcal D+N)F=J'.
$$
Indeed the coefficient at $x^j$ on the left is $(j+1)^2 a_{n,j+1}(H_{j+1}-H_j)$ by the Legendre recurrence, equal to $(j+1)a_{n,j+1}$. Integrate against $x^k$ using self-adjointness and $\mathcal D x^k=k^2x^{k-1}-k(k+1)x^k$. The boundary term in integrating $J'$ is $(-1)^n-\mathbf1_{k=0}$. Since $R_k=\int_0^1 x^k F\,dx-H_k I_k$ and $(N-k(k+1))I_k+k^2 I_{k-1}=0$, the $-k I_{k-1}$ from this integration cancels exactly. Thus for every $k\ge0$
$$
             (N-k(k+1)) R_k+k^2 R_{k-1}
                               =\epsilon-\mathbf1_{k=0},           \tag{3}
$$
with negative-index terms omitted. There is no prescription of the missing value at $k=n$ in this recurrence alone.

## The missing value from the other cusp

For $0\le k\le3n$ the harmonic matrix proof gives integrality at $p$ and
$$
             2R_k=\sum_{J(r)=0}\frac{r^k}{D(r)^2 J'(r)^3},
                   \qquad D(x)=x(1-x),
$$
on reduction, with all roots simple. Modulo $p$, $J=\sum\binom nj^2 x^j$ is reciprocal. Inversion permutes its roots and gives
$$
 J'(1/r)=-r^{2-n}J'(r),\qquad D(1/r)=-D(r)/r^3.
$$
It follows that $R_{3n-k}=-R_k$ in the residue field for every index of the window.

There $N=-1/4$, so (3) becomes
$$
       (k+1/2)^2 R_k=k^2 R_{k-1}-\epsilon+\mathbf1_{k=0}.
$$
For $k<n$ multiply by $w_k$ and telescope using $k^2w_k=(k-1/2)^2 w_{k-1}$. This gives the first formula in (1). For $k=n+t$ with $1\le t\le n$, it gives
$$
                   R_{n+t}/w_t=R_n-\epsilon W_t .
$$
The final value $w_n$ is one modulo $p$ since $\binom{p-1}n=(-1)^n\bmod p$ and $16^n=1\bmod p$. As $R_{2n}=-R_n$, the missing value is $\epsilon W_n/2$. This proves (1) and (2). Also $w_{n-t}=w_t$ on reduction since $w_t=\binom n t^2\bmod p$, which proves the asserted cancellation after antisymmetrization. The recurrence and the reciprocal symmetry hold independently of the arithmetic of the original primary. It is the weighted sum (2) on the marked inputs that must be nonzero to give a certificate.
