# A power lower bound for the modular orbit of the complete signed 137-genus Hall trace

**已证明。** 对短分裂素数对定理给出的同一个原始点 $Y$，其在固定数域的最大阿贝尔扩张中模 $p$ 的循环模长度满足 $L\gg p^{2/13}/\log p$。证明在整条 $p$ 轨上计算稀疏子集和的 Néron–Tate 高度均值，并用 Baker–Silverman 高度下界排除不同稀疏和的模 $p$ 碰撞。全部 $136$ 个属标记、两个 $32$ 定向和素于 $p$ 的 Hall 迹先组成原点 $Y$，再取轨道。

## The point and the ambient module

Use the pairs $(p,q)$ and the point $Y$ in [Short split primes with a nontorsion complete 137-genus Hall trace](R1082-short-split-primes-with-a-nontorsion-complete-137-genus-hall-trace.md). In particular $p$ is odd, $p\parallel q-1$, $h=(q-1)/p\ll p^{12/13}$ and $p<q\ll p^{25/13}$. Write $E$ for the fixed elliptic quotient used there and $F$ for the fixed base field with $Y\in E(F^{\rm ab})$ and with the indicated cyclic degree-$p$ action over $F$. For example one may take the fixed genus field over the original CM field. The point $Y$ is nontorsion and $\hat h(Y)\le C_1h^2\log q$. An automorphism $\sigma$ of $F^{\rm ab}/F$ acts as a generator on its cyclic degree-$p$ layer, so $\sigma^pY=Y$. Tracing over $C_p$ and the Hall subgroup restores every descending line. The Hecke relation subtracts the two horizontal lines from $T_q$, each term being a translate of the original maximal genus point killed by the fixed torsion multiplier. Hence
$$
                     \sum_{i=0}^{p-1}\sigma^iY=0.                    \tag{1}
$$
The height argument also applies if the sum is torsion. Let $M$ be the orbit span in $E(F^{\rm ab})/pE(F^{\rm ab})$. Its dimension $L$ measures divisibility allowing division points in the entire abelian extension. Any smaller field containing the orbit has dimension at least $L$ for its corresponding span. The ring $\mathbb F_p[C_p]=\mathbb F_p[X]/X^p$, with $X=\sigma-1$, acts on $M$. Cyclicity gives $M\simeq\mathbb F_p[X]/X^L$; equation (1) gives $L\le p-1$.

## A bound for any nontorsion trace-zero orbit

Let $b=b(E,F)>0$ be a Baker–Silverman lower bound for the canonical height of a nontorsion point in $E(F^{\rm ab})$. For every integer $1\le s<p$ with $8s\hat h(Y)<bp^2$, we have
$$
          p^L\ \ge\ \tfrac12 \binom{p}{s}.                           \tag{2}
$$
To prove this, put $Y_i=\sigma^iY$ and $Q_S=\sum_{i\in S}Y_i$ for a uniformly chosen $s$-element subset of $\{0,\ldots,p-1\}$. Normalize the Néron–Tate pairing by $\langle P,P\rangle=\hat h(P)$. Galois invariance and (1) give $\hat h(Y_i)=\hat h(Y)$ and
$$
                  \sum_{i\ne j}\langle Y_i,Y_j\rangle=-p\hat h(Y).
$$
A single index has inclusion probability $s/p$ and an ordered pair of distinct indices has inclusion probability $s(s-1)/(p(p-1))$. Consequently
$$
             \mathbb E\,\hat h(Q_S)=\frac{s(p-s)}{p-1}\hat h(Y).
$$
At least half the subsets satisfy $\hat h(Q_S)\le2s\hat h(Y)$. For any two of them, the triangle inequality for $\sqrt{\hat h}$ gives $\hat h(Q_S-Q_T)\le8s\hat h(Y)$.

For $S\ne T$ this difference is nontorsion. The rational cyclic span of the $Y_i$ modulo torsion is a nonzero quotient of $\mathbb Q[C_p]/(1+\sigma+\cdots+\sigma^{p-1})=\mathbb Q(\zeta_p)$. It is therefore faithful over that field. A polynomial of degree at most $p-1$ with coefficients $1_{i\in S}-1_{i\in T}$ cannot annihilate $Y$ modulo torsion. Such a polynomial would have constant coefficient vector, and the sum of its coefficients is zero. Distinct subsets give a nonzero vector. If $Q_S-Q_T=pR$ for any $R\in E(F^{\rm ab})$, then $R$ is nontorsion and $\hat h(Q_S-Q_T)=p^2\hat h(R)\ge bp^2$. This contradicts the strict bound in (2). The indicated subsets thus give distinct elements of $M$, proving (2). [M. Baker and J. Silverman, *A lower bound for the canonical height on abelian varieties over abelian extensions*](https://arxiv.org/abs/math/0312393)

## The exponent on the original split pairs

The point-height bound gives $\hat h(Y)\le C_2p^{24/13}\log p$ for a fixed $C_2$. Take $s=\lfloor c p^{2/13}/\log p\rfloor$ with $0<c<b/(8C_2)$. For large $p$, $1\le s<p$ and (2) applies. Since $\binom{p}{s}=\prod_{j=0}^{s-1}(p-j)/(s-j)\ge(p/s)^s$, it yields
$$
                 L\ \ge\ s(1-\log_p s)-\log_p 2
                      \ \gg_{E,F}\ \frac{p^{2/13}}{\log p}.
$$
In particular $(\sigma-1)^jY\notin pE(F^{\rm ab})$ for $0\le j<L$. The first augmentation coefficient of the original norm-zero parent would be detected by $j=p-2$. Estimate (2) proves the stated family of lower powers and leaves the final test open.
