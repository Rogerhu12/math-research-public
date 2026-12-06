# One local coordinate at each covered precision of the original mixed table

**Proved intermediate result.** The infinitude target remains open.

**Scope.** This is a finite precision statement for the actual local Iwasawa module. It does not assert a common kernel at unbounded precision and it does not replace the original global elliptic unit by an adjustable local input.

Use the normalized table $S_{j,h}$ and its actual character $\rho_{j,h}$ from [the integral mixed table](../results/R102-supplement-the-two-variable-integral-mixed-critical-table.md). Its domain consists of $j,h\ge0$ with $j+h<p$. Let $\mathcal O$ be the unramified quadratic integer ring, let $\Lambda=\mathcal O[[\Gamma]]$ for $\Gamma=1+p\mathcal O$, and let $\mathfrak m=(p,\gamma_1-1,\gamma_2-1)$, where $\gamma_1=1+p$ and $\gamma_2=1+pi$. These are topological generators because their logarithms form a $\mathbf Z_p$-basis of $p\mathcal O$. On the original $\omega^p$ branch the actual local module $U$ is free of rank two. Its genuine residual finite row
$$
 F(f)=T_{0,0}(f)\bmod p
$$
is nonzero. This is the local row, not the choice of a new global source; see [the registered finite local row](../../../rank2-sha-infinitely-many-p/results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md).

Fix $0\le e<p$ and put $R_e=\Lambda/\mathfrak m^{e+1}$ and $U_e=U/\mathfrak m^{e+1}U$. Choose $v\in U$ with $F(v)\ne0$. Then for every $f\in U$ there is a unique $b_e(f)\in R_e$ such that, on the entire triangle,
$$
 S_{j,h}(f)\equiv \rho_{j,h}(b_e(f))S_{j,h}(v)\pmod {p^{e+1}}.       \tag{1}
$$
Here evaluation of a residue class modulo $\mathfrak m^{e+1}$ is well defined modulo $p^{e+1}$. The map $b_e:U_e\to R_e$ is split, surjective and $R_e$-linear, and its kernel is free of rank one over $R_e$.

## Proof

The integral-table theorem gives two facts for every actual local input:
$$
 S_{j,h}(af)=\rho_{j,h}(a)S_{j,h}(f),\qquad
 S_{j,h}(f)\bmod p=F(f),                                      \tag{2}
$$
and, for $t<p$, the table modulo $p^{t+1}$ is a polynomial of total degree at most $t$ in $j,h$. All scalar divisions here are already included in the proved normalization of $S$.

In degree zero set $b_0(f)=F(f)/F(v)$. Suppose a lift $b$ has attained (1) modulo $p^t$, where $1\le t\le e$. Apply the table theorem to the actual element $f-bv$. Its values are all divisible by $p^t$. Binomial interpolation on the points $j+h\le t$ shows that
$$
 p^{-t}S_{j,h}(f-bv)\bmod p                                  \tag{3}
$$
is a polynomial of total degree at most $t$: the interpolation matrix is unit triangular, so its integral coefficients before division are all divisible by $p^t$.

On $\mathfrak m^t/\mathfrak m^{t+1}$, normalized character evaluation substitutes
$$
 p,\ \gamma_1-1,\ \gamma_2-1
 \quad\longmapsto\quad
 1,\ -h-j,\ -ih+ij                                           \tag{4}
$$
after division by $p$ in each degree-one factor. This follows from the exact character in the table: $k=(j+1)p+h(p^2-1)$ and
$\rho_{j,h}(\gamma)=\gamma^k/\bar\gamma^{\,j}$, whence
$(\rho_{j,h}(1+pw)-1)/p\equiv-hw-j\bar w\bmod p$.
The determinant of the last two linear forms is a unit $2i$ up to sign. Consequently the degree-$t$ homogeneous forms in the three generators of $\mathfrak m$ map isomorphically to all polynomials of total degree at most $t$ in $j,h$. Their dimensions both equal $(t+1)(t+2)/2$. Their evaluations on the triangle are faithful, since $t<p$ and the binomial interpolation matrix has unit diagonal.

Multiplication by $F(v)$ is invertible. Thus there is a unique correction in $\mathfrak m^t/\mathfrak m^{t+1}$ that cancels (3), establishing (1) at the next precision. Induction proves existence and uniqueness through $e=p-1$.

Equation (2) and uniqueness give $R_e$-linearity. The identity $b_e(v)=1$ splits $b_e$. Its kernel is a projective rank-one summand of the rank-two free module $U_e$ over the local ring $R_e$, and hence is free rank one. The constructions for different $e<p$ agree upon reduction, again by uniqueness.

## Exact consequence for the nonvanishing question

Extend $v$ to a basis $(v,u)$, and adjust $u$ by a scalar multiple of $v$ so that $F(u)=0$. For every fixed $e<p$, choose a lift $\widetilde b_e(u)$ and set
$$
 f_e=u-\widetilde b_e(u)v .
$$
Since $b_0(u)=0$, this is a primitive element congruent to $u$ modulo $\mathfrak m$, and all its table values vanish modulo $p^{e+1}$. Thus the entire table at these precisions can vanish without detecting a second local coordinate or forcing $f_e\in\mathfrak m U$.

The element $f_e$ is a local test element. Nothing here permits changing the original Robert column $z_d$. Nor does compatibility only through $e=p-1$ produce a single $\Lambda$-kernel through all precisions at this fixed prime. A proof of nonzero original table values would still be useful; the number of entries in the table does not supply such a proof.
