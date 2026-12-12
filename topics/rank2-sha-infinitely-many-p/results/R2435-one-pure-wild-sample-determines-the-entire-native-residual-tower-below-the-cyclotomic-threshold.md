# R2435 — One pure wild sample determines the entire native residual tower below the cyclotomic threshold

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-pure-wild-sample-determines-the-entire-native-residual-tower-below-the-cyclotomic-threshold.md)。以下保留全部证明正文。

# One pure wild sample determines the entire native residual tower below the cyclotomic threshold

Let $E:y^2=x^3+225$, let $K=\mathbf Q(\sqrt{-3})$ and take any sufficiently large split original prime $r$. Let $N_\infty/K$ be the anticyclotomic $\mathbf Z_r$-extension with layers $N_n$ of degree $r^n$. Put
$$
 S=\operatorname{Sel}_r(E/\mathbf Q),\quad s=\dim S,\quad
 U_n=\operatorname{Sel}_r(E/N_n),\quad U_\infty=\bigcup_n U_n
$$
using restriction. This union is the direct-limit residual Selmer group. Write $\vartheta_r(T)$ for the genuine ordinary native trivial-branch theta element, and $\bar\lambda=\operatorname{ord}_T(\vartheta_r\bmod r)$, including the value infinity. Then
$$
                     \dim_{\mathbf F_r}U_\infty=2\bar\lambda,     \tag{1}
$$
with either side allowed to be infinite; each split CM component has dimension $\bar\lambda$.

Choose any $n\ge1$. Let $v_n$ be the valuation at $\zeta_{r^n}-1$ of the actual unaveraged period at any primitive character of $N_n/K$; write $v_n=\infty$ if it vanishes. There is an effective criterion at a **single prescribed layer**:
$$
 \begin{split}
  v_n<\varphi(r^n)+s-1 \quad\Longrightarrow\quad
  U_\infty=U_n,\qquad\dim U_n=2v_n,\qquad\bar\lambda=v_n .
 \end{split}                                                     \tag{2}
$$
The bound involves the original residual dimension, without an assumed upper bound on the Iwasawa invariant or a prior nonvanishing statement at any other layer. In particular a single primitive native sample of valuation two is equivalent to $\bar\lambda=2$ for sufficiently large $r$: in the reverse direction $\varphi(r^n)>2$ for every $n\ge1$, so in fact every primitive native sample has valuation two. Then $s=2$ and the entire original primary Tate–Shafarevich group vanishes.

## The number and total length of the primitive chains

Put $\phi_n=\varphi(r^n)$, choose a compatible generator $\sigma$ and write $\pi=\sigma-1$. By ordinary nonanomalous local norms, restriction identifies $U_m$ with $U_n[\pi^{r^m}]$ for $0\le m\le n$. Indeed $U_m$ is the fixed space of $\operatorname{Gal}(N_n/N_m)$, whose generator minus one is $\pi^{r^m}$ in characteristic $r$. The same holds for the union. Over $K$ the CM idempotents at the split prime give two summands exchanged by reflection, which sends $\pi$ to a unit times $\pi$.

Suppose first that $v_n$ is finite. Let $M_n$ be the primary group of the cyclic top augmentation variety over $K$. The [genuine wild valuation formula](../notes/2026-12-12-the-ordinary-wild-discriminant-exactly-cancels-the-gauss-factor-in-the-genuine-toric-order.md) gives $\ell_r M_n=2v_n$, and this finite group is a module over $\mathcal O_n=\mathbf Z_r[\zeta_{r^n}]$. Each of the two CM summands has $\mathcal O_n$-length $v_n$. In this ring $r$ is a unit times $\pi^{\phi_n}$. The norm-kernel Selmer identification on finite coefficients gives
$$
                        M_n[r]=U_n[\pi^{\phi_n}].                 \tag{3}
$$
In particular the $\pi$-socle of either summand is precisely the corresponding original residual space of dimension $s$, so each summand has exactly $s$ positive elementary lengths. Under the inequality in (2) their sum $v_n$ forces every length to be strictly less than $\phi_n$: one length of $\phi_n$ would already give at least $\phi_n+s-1$.

Consequently $M_n[r]=M_n$ and $\pi^{\phi_n-1}$ kills it. Formula (3) now implies $U_n=M_n$ under the actual inclusion. Indeed a Jordan block in $U_n$ of length at least $\phi_n$ would give one of length $\phi_n$ on its $\pi^{\phi_n}$-kernel. In particular every block of $U_n$ has length less than $r^n$. For any $m\ge n$, invariant descent identifies $U_n$ with $U_m[\pi^{r^n}]$. A genuinely longer block upstairs would give a block of length $r^n$ on this subspace. Therefore $U_m=U_n$ and $\dim U_\infty=2v_n$.

## The infinite alternative and the exact reduction order

For any nonzero reduction order $\bar\lambda<\infty$ (also for zero order), the integral series evaluated at $\zeta_{r^m}-1$ has normalized valuation exactly $\bar\lambda$ for all $\phi_m>\bar\lambda$, by the first coefficient which is a unit. The ordinary stabilization at these primitive wild characters affects the raw sum by a unit. Taking $m$ large enough in the preceding calculation gives $U_\infty=U_m$ and $\dim U_\infty=2\bar\lambda$.

Conversely suppose $U_\infty$ has finite dimension. It is already equal to some $U_j$, so for every $m>j$ the residual group over $N_m$ is fixed by $\operatorname{Gal}(N_m/N_j)$. On the free quotient of the dual of the full discrete Selmer group this finite $r$-group therefore acts trivially modulo $r$ and then trivially in characteristic zero, because the principal congruence subgroup at odd $r$ is torsion free. For each $m>j$ the top primitive Bloch–Kato spaces vanish. [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5) gives actual primitive central nonvanishing, and the wild period formula applies. For large $m$, $\phi_m$ exceeds $\dim U_\infty$. By (3), $M_m[r]=U_\infty$; a chain of length at least $\phi_m$ in $M_m$ would already contribute $\phi_m$ to the dimension of this $r$-socle. Thus $M_m=M_m[r]$ and $2v_m=\dim U_\infty$ for all sufficiently large $m$. If $\vartheta_r$ were zero modulo $r$, its nonzero evaluations would have normalized valuation at least $\phi_m$, contrary to this bounded value. Hence $\bar\lambda$ is finite. This proves (1), completes (2), and includes the identically zero series in the infinite alternative.

These equalities reduce the desired infinitude to a genuine arithmetic bound on pure native valuations or original residual groups. They supply a stabilization test at one layer and do not give the required bound at infinitely many distinct primes.