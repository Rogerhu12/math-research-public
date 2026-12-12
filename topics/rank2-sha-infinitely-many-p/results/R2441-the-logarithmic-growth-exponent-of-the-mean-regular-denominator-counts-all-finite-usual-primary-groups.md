# R2441 — The logarithmic growth exponent of the mean regular denominator counts all finite usual primary groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-logarithmic-growth-exponent-of-the-mean-regular-denominator-counts-all-finite-usual-primary-groups.md)。以下保留全部证明正文。

# The logarithmic growth exponent of the mean regular denominator counts all finite usual primary groups

Fix $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Fix once and for all a sufficiently large lower cutoff for the study primes. For each good split rational auxiliary prime $q$ take the integer $B_2(q)$ of [the integral toric ideal](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md). Take the denominator of $B_2(q)/(q-1)$ in lowest terms and retain just its factors above the cutoff prime to $\#E(\mathbf F_q)$. Denote the resulting positive integer by $\Delta(q)$. Define
$$
        M(X)=\frac{\sum_{q\le X,\ {\rm good\ split}}\Delta(q)}
                         {\#\{q\le X: q\ {\rm good\ split}\}}.
$$
The statistic uses no choice of study primes or depth parameters beyond the cutoff.

**Theorem.** In the extended real numbers,
$$
 \lim_{X\to\infty}\frac{\log M(X)}{\log\log X}
      =\#\{r\text{ above the cutoff}:
              \Sha(E/\mathbf Q)[r^\infty]\text{ is finite}\}.       \tag{1}
$$
In fact any fixed $k$ such primes force $M(X)\gg(\log X)^k$. If there are exactly $k\ge1$, then $M(X)\ll(\log X)^k\log\log X$. The implicit constants may depend on the fixed primes and their actual primary orders. No bound on their sparsity or orders enters (1).

## Uniformity in the depths for a fixed support

Fix a nonempty finite set $S$ of successful primes and put $t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ for $r\in S$. For $d=\prod_{r\in S}r^{h_r}$ with all $h_r\ge1$ put $N=d\prod_{r\in S}r^{t_r}$. We claim that for some $\eta>0$ depending on $S$ and all sufficiently large $X$,
$$
      \#\{q\le X:\ q\ {\rm good\ split},\ d\mid\Delta(q)\}
                      \gg_S \frac{X}{N\log X}
                 \qquad(N\le X^\eta).                              \tag{2}
$$
Use the governing extension $L_N/K$ of [the simultaneous size bound](../notes/2026-12-12-a-uniform-single-auxiliary-size-bound-for-the-truncated-orders-of-arbitrarily-many-original-primary-groups.md), including the residual primitives, point evaluations and old radicals. There is a conjugacy class acting trivially on $\mu_N$, regularly at every $r$, and with all residual point pairings nonzero. At degree-one primes of this class the squared point formula gives $v_r(B_2(q))=t_r$ since $v_r(q-1)\ge t_r+h_r$. Hence $d\mid\Delta(q)$.

Let $N_0=\prod_{r\in S}r$. We have $L_N=L_{N_0}(\mu_N)$, so $[L_N:K]\ll_S N$. The abelian subgroup $H_N$ with determinant one modulo each $r$ and zero point evaluations is the full inverse image of $H_{N_0}$. Its fixed field $B$ is independent of $N$. It meets the specified class, and the maximum absolute conductor norm $\mathcal Q_N$ over its characters satisfies
$$
          \log(d_B\mathcal Q_N n_B^{n_B})\ll_S\log(2N)
$$
by the discriminant estimate in that proof. Here $d_B$ and $n_B$ are the absolute discriminant and degree. Every real character of $H_N$ factors through $H_{N_0}$ since the kernel has odd order. Thus only a fixed finite list of primitive Hecke $L$-functions over $B$ occurs in the possible exceptional term. Their real zeros in the exceptional range are bounded away from one, so any $\operatorname{Li}(X^{\beta_1})$ there is $o_S(\operatorname{Li}(X))$ uniformly.

Apply [Thorner and Zaman, Theorem 1.4](https://arxiv.org/pdf/1803.02823) over $K$ with this subgroup. The range condition is fulfilled for $\eta$ sufficiently small, and the relative error is bounded by
$$
      C\big(\exp(-c_S\log X/\log(2N))+
                              \exp(-c_S\sqrt{\log X})\big).
$$
With $\eta<1/3$ sufficiently small this is below $1/2$ for large $X$. The class proportion is at least $1/[L_N:K]$. Discarding the $O(\sqrt X)$ primes of higher residue degree, omitting finitely many bad primes and allowing multiplicity two for rational norms gives (2). A least-prime estimate alone would not give this lower bound.

## Counting the divisors with their exact weights

Write $\Delta=\sum_{d\mid\Delta}\varphi(d)$. In this identity keep all $d$ with
$$
    1\le h_r\le \left\lfloor\frac{\eta\log X}{2k\log r}\right\rfloor,
                    \qquad r\in S,\quad k=|S|.
$$
For $X$ sufficiently large they all satisfy the size condition in (2). After division by the number of good split primes, asymptotic to $X/(2\log X)$, each contributes at least a fixed positive constant times $\varphi(d)/N=\prod_{r\in S}(1-r^{-1})r^{-t_r}$. There are $\gg_S(\log X)^k$ choices. This proves the lower bound.

Suppose now the full successful set $S$ above the cutoff has size $k<\infty$. By the integral ideal theorem every $\Delta(q)$ is supported on $S$ and divides $q-1$. For $k=0$ it is identically one. Otherwise for every $S$-supported $d\le X$ the total contribution before normalization is at most
$$
      \varphi(d)\pi(X;d,1)\ll\frac{X}{1+\log(X/d)}.
$$
Use Brun–Titchmarsh for $d\le X/2$ and the elementary count of representatives for $d>X/2$. For each integer $0\le j\le\log X$ there are $O_S((1+\log X)^{k-1})$ such $d$ with $j\le\log(X/d)<j+1$, by fixing $k-1$ exponents and counting the last in an interval of bounded length. Summation and normalization give the claimed upper bound. This proves (1) for finite $S$. For an infinite successful set apply the lower bound for each fixed $k$ and then let $k$ grow.

Thus a super-polylogarithmic mean in (1) would suffice even if the successful primes had convergent reciprocal sum. Proving that growth for the actual moments remains open.
