# R2 — 原二次类的阶：有限素支撑的分数矩上界

**已证明（中间结果）。** 本稿为 R1 后的原对象给出一个允许稀疏非零的水平充分条件。下文的上界无条件成立于有限素支撑情形；需要的新下界尚未取得，不把充分条件当作主目标完成。

## 1. 原对象和结论

对每个 $q\nmid2\cdot137\cdot219$、$q\equiv3\pmod4$，沿用 [R1](R1-all-odd-primes-and-full-progression-original-cycle.md) 的同一个绝对类

$$
C_q\in H_1(X_0(32)(\mathbb C),\mathbb Z/n_q),\qquad n_q=(q-1)/2.
$$

令 $h_q=\operatorname{ord}(C_q)$，零类的阶取一。因此 $h_q\mid n_q$。在任意整同调基的坐标 $(c_1,c_2)$ 下，

$$
h_q=\frac{n_q}{\gcd(n_q,c_1,c_2)}.
\tag{1.1}
$$

**定理。** 如果原题的第一目标不成立，那么对每个固定 $0<\alpha<1$，有

$$
\sum_{\substack{q\le X,\ q\ {\rm prime}\\q\equiv3\ (4),\ q\nmid2\cdot137\cdot219}}
 h_q^\alpha\ll_\alpha \frac{X}{\log X}.
\tag{1.2}
$$

这里隐含常数允许依赖反设下有限的成功研究素数集，不能当作已知有效统一常数。特别，下列任一原对象下界足以完成题面第一目标：

- 对某个固定 $0<\alpha<1$，$\limsup_{X\to\infty}\frac{\log X}{X}\sum_{q\le X}h_q^\alpha=\infty$；
- $\limsup_{X\to\infty}\frac{\log X}{X}\sum_{q\le X}\log h_q=\infty$。

所有求和都只取上面规定的好惰辅助素数。这里允许多数 $C_q=0$，也不需预先选中一条曲线或一个研究素数。两种下界均尚未证明。

## 2. 有限素支撑的数论估计

设 $S$ 是任意固定有限素数集，$\mathcal M_S$ 是所有素因子在 $S$ 中的正整数（包含一）。给每个素数 $q$ 一个正整数 $h(q)$，满足

$$
h(q)\mid q-1,\qquad \operatorname{Supp}h(q)\subset S.
\tag{2.1}
$$

证明对每个 $0<\alpha<1$，

$$
\sum_{\substack{q\le X\\q\ {\rm prime}}}h(q)^\alpha
 \ll_{S,\alpha} X/\log X.
\tag{2.2}
$$

因 $h(q)$ 自身是 $\mathcal M_S$ 中的一个 $q-1$ 因子，

$$
h(q)^\alpha\le\sum_{\substack{m\mid q-1\\m\in\mathcal M_S}}m^\alpha.
$$

交换两个非负有限求和，得到

$$
\sum_{q\le X}h(q)^\alpha
 \le\sum_{\substack{m<X\\m\in\mathcal M_S}}
       m^\alpha\pi(X;m,1).
\tag{2.3}
$$

$m=1$ 的项是 $O(X/\log X)$。对 $1<m\le\sqrt X$，Brun–Titchmarsh 不等式给

$$
\pi(X;m,1)\le \frac{2X}{\varphi(m)\log(X/m)}
 \le\frac{4X}{\varphi(m)\log X}.
\tag{2.4}
$$

这里使用 H. L. Montgomery、R. C. Vaughan，*The large sieve*，Mathematika **20** (1973), 119–134，Theorem 2, (1.10), p.121；[作者提供的原刊全文](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)。它适用任意 $m<X$，不要求随 $m$ 一致的素数定理。

固定有限 $S$ 的级数收敛：

$$
\sum_{m\in\mathcal M_S}\frac{m^\alpha}{\varphi(m)}
 =\prod_{r\in S}
 \left(1+\frac r{r-1}\sum_{a\ge1}r^{-a(1-\alpha)}\right)
 <\infty.
\tag{2.5}
$$

故 (2.4) 的全部小模数贡献为 $O_{S,\alpha}(X/\log X)$。

对 $\sqrt X<m<X$，用初等界 $\pi(X;m,1)\le X/m$。令 $\delta=(1-\alpha)/2>0$，则

$$
\begin{aligned}
\sum_{\substack{m>\sqrt X\\m\in\mathcal M_S}}
 m^\alpha\pi(X;m,1)
&\le X\sum_{\substack{m>\sqrt X\\m\in\mathcal M_S}}m^{-2\delta}\\
&\le X^{1-\delta/2}\sum_{m\in\mathcal M_S}m^{-\delta}\\
&=X^{1-\delta/2}\prod_{r\in S}(1-r^{-\delta})^{-1}
=o_{S,\alpha}(X/\log X).
\end{aligned}
\tag{2.6}
$$

这证明 (2.2)。对于任意素数子集仍可用同一上界。

## 3. 从题面反设得到有限支撑

若不存在无穷多个成功研究素数，则

$$
T=\{p:\ \Sha(E_{137}/\mathbb Q)[p^\infty]\text{ 有限，或 }
             \Sha(E_{219}/\mathbb Q)[p^\infty]\text{ 有限}\}
$$

是有限集。取 $S=S_0\cup T$，其中 $S_0$ 是 R1 的固定例外。

若 $p\mid h_q$ 且 $p\notin S_0$，$C_q$ 的 $p$ 分量非零，R1(a) 便给 $p\in T$。因此每个实际 $h_q$ 都只有 $S$ 中的素因子，同时 $h_q\mid n_q\mid q-1$。用 (2.2) 即得 (1.2)。

又因对 $x\ge1$ 有 $\log x\le x^\alpha/\alpha$，原题失败也迫使

$$
\sum_{q\le X}\log h_q=O_{S,\alpha}(X/\log X).
\tag{3.1}
$$

取逆否命题便得到两种充分条件。

更定量地，题面反设对任意 $Y\ge1$ 迫使

$$
\#\{q\le X:h_q\ge Y\}
 \ll_{S,\alpha}\frac{X}{Y^\alpha\log X}.
\tag{3.2}
$$

因此可寻找足够多的、阶很大的稀疏原类，而不必逐一处理每个有限 $S$ 的不同辅助进程。单独的无界阶尚不够。

## 4. 为何不能把指数端点改成一

固定一个奇素数 $r$，在人为数列中取 $h(q)=r^{v_r(q-1)}$。它的素支撑永远只有 $\{r\}$，但无界。其一阶平均也无界，即使只对 $q\equiv3\pmod4$ 求和。

对任意固定 $J$，

$$
h(q)\ge1+\sum_{j=1}^J(r^j-r^{j-1})\,1_{q\equiv1\ (r^j)}.
$$

CRT 与固定模数素数定理给：在 $q\equiv3\pmod4$ 的素数中，$q\equiv1\pmod{r^j}$ 的相对密度为 $1/\varphi(r^j)$。故

$$
\liminf_{X\to\infty}
 \frac{\sum_{q\le X,\ q\equiv3(4)}h(q)}
      {\pi(X;4,3)}
 \ge1+\sum_{j=1}^J
        \frac{r^j-r^{j-1}}{\varphi(r^j)}
 =1+J.
$$

令 $J$ 任意大即得一阶平均无界。这不是原 $C_q$ 的模型或反例，只校准本命题的适用范围：证明原阶无界、或仅证明一阶平均无界，都不能用有限素支撑矛盾完成本题。真正可用的是 (1.2) 的分数矩，或 (3.1) 的平均对数。

## 5. 剩余任务

现在需要为实际固定旧字符、实际分母 $Aq$、实际二次指标权的 $C_q$ 提供上述任一种下界。完整模符号行的阶、忠实复角色非零或任意代替的群环元素，均不等于这个阶；本稿没有作这种替换。
