# R1204 — 原完整 $Y$ 代入第一真实对数后在密度一的第二导子有大量非零素理想赋值

设 $K=\mathbf Q(\sqrt{-3})$，$E:y^2=x^3+17$。采用 [R1194](R1194-the-fixed-old-brandt-vector-and-one-s3-theta-convolution.md) 的实际阶三环类特征 $\rho$、旧权 $V_\delta$ 及 [R1200](R1200-the-two-original-convolutions-cannot-cancel.md) 的完整卷积
$$
 Y(q_1,q_2)=\sum_{n=1}^{Q-1}V_\delta(n)a_1(n)a_2(Q-n),\qquad Q=q_1q_2,\qquad \delta=Q\bmod17 .
$$
这里 $q_1,q_2\nmid102p$ 是不同的惰素，$v_p(q_i+1)=1$，$\ell_i$ 是原非分裂环面的阶 $p$ 加性对数，$a_i(n)=\sum_{N\mathfrak a=n}\rho(\mathfrak a)\ell_i(\mathfrak a)$。非互素的新旧特征取零，$p$ 排除以下固定有限例外。

**定理。** 对每个充分大的 $p$ 及每个固定的合格 $q_1$，有一个从完整 $Y$ 及指定 $\ell_1$ 明确构造的
$$
 U_{q_1,q_2}\in K^\times/(K^\times)^p,\qquad
 dY(q_1,q_2)=-\tfrac34\,\ell_2(U_{q_1,q_2}) ,                  \tag{1}
$$
$d$ 是固定正整数，$U$ 在 $q_2$ 是单位。对合格 $q_2$ 的相对密度一，至少
$$
                 \gg_{p,q_1} Q/(\log Q)^2
$$
个不同的有理分裂素数 $s$ 在 $K$ 中的两素理想对 $U$ 给相反且非零的模 $p$ 赋值。这适用于 R1200 的四种相邻秩零曲线定位的每个正密度 Chebotarev 子集。特别，(1) 的同一完整乘法类在全局已有大量素支撑；其在**指定 $q_2$** 的剩余类还须另作检测。所有密度按先固定 $p,q_1$ 再令 $q_2$ 增大的次序理解。

## 1. 两个单素导子的完整乘法读数

取三次单位根 $\omega$，固定 $\rho$ 使其值在 $\{1,\omega,\omega^2\}$。对 $m\ge1$ 定义
$$
 B_m=\prod_{\substack{N\mathfrak a=m,\;(\mathfrak a,17)=1\\
                         \rho(\mathfrak a)=\omega}}
                \frac{b_{\mathfrak a}}{\bar b_{\mathfrak a}}
      \pmod{\mu_6},\qquad \mathfrak a=(b_{\mathfrak a}).
$$
$K$ 类数一；每个因子有范一，每个生成元选择只改变单位。因 $p>3$，在 $K^\times/(K^\times)^p$ 中单位歧义消失。若 $m$ 与 $q_i$ 互素，则
$$
   a_i(m)=\frac{\omega-\omega^2}{2}\ \ell_i(B_m).
$$
确实，$\rho=1$ 的理想被共轭配对而其对数抵消；每个 $\rho=\omega$ 的理想和共轭理想一起贡献 $(\omega-\omega^2)\ell_i(b_{\mathfrak a})$。在同一范壳中，若 $q_i\mid n$，且 $n$、$Q-n$ 都是理想范数，则两者均被 $q_i^2$ 整除，因为 $q_i$ 惰性；这与 $v_{q_i}(Q)=1$ 矛盾。故可仅取 $(n(Q-n),q_1q_2)=1$。

选 $d$ 清除全部 $V_\delta$ 的固定分母。取 $e_n$ 为 $d V_\delta(n)\ell_1(B_n)\in\mathbf F_p$ 的任一整提升，令
$$
 U_{q_1,q_2}=\prod_{\substack{1\le n<Q\$n(Q-n),q_1q_2)=1}}B_{Q-n}^{e_n}
                         \pmod{(K^\times)^p}.
$$
这给出 (1)，因为 $(\omega-\omega^2)^2=-3$。素 $q_2$ 处每个乘数均为单位。该类使用全部 $n$，先做了一个原对数的真实收缩。

## 2. 在全乘积中只由一个指数读出的素理想

固定一个 $m_0\in\mathbf F_{17}^\times\setminus\{-1\}$ 使 R1194 的 $A(m_0)\ne0$。这样的 $m_0$ 存在，因为该有限 $GL_2$ 旧矩阵系数非零，且两坐标之一为零时它消失。增大初始有限例外集，使 $dA(m_0)$ 为 $p$-单位。考察
$$
 Q=4r+3s,\qquad Q/4<s<Q/3,\qquad
             3s/(4r)\equiv m_0\pmod {17}.                         \tag{2}
$$
要求 $r,s$ 为 $K$ 分裂素数，$\rho(\mathfrak r),\rho(\mathfrak s)$ 均非平凡，且 $\ell_1(\mathfrak r)\ne0$；这些条件在共轭素理想互换后仍成立。排除 $r,s\in\{2,3,17,q_1,q_2,p\}$，可从后述每个 $Q$ 的计数中删去 $O(1)$ 项。

由于 $s>Q/4$，只有 $s,2s,3s$ 可能作为 $Q-n$ 对 $U$ 的 $s$-赋值有贡献。$2s$ 在惰素 2 处赋值奇，故没有该范数的理想。若 $Q-n=s$，由 (2) 得 $n=4r+2s\equiv2\bmod4$，同样没有该范数的理想，故 $e_n=0\bmod p$。若 $Q-n=3s$，则 $n=4r$。理想 $(2)$ 的范数为四且有理生成元，故 $B_{4r}=B_r$。在 3 的分歧素理想由 $\sqrt{-3}$ 生成，其平方为有理理想；三次角色在它上取一，且生成元与共轭的比为 $-1$。遂 $B_{3s}=B_s\bmod\mu_6$。每个 $\mathfrak s\mid s$ 在 $B_s$ 上的赋值恰为 $+1$ 或 $-1$。由 $\ell_1(B_r)=\pm 2\ell_1(\mathfrak r)\ne0$，以及 R1194 的
$$
                 dV_\delta(4r)=\pm dA(3s/(4r)) ,
$$
得到 $\operatorname{ord}_{\mathfrak s} U=\pm dV_\delta(4r)\ell_1(B_r)\ne0\pmod p$。不同 $s$ 读不同赋值，不需假设不同范壳项的总和在指定 $q_2$ 处无抵消。

## 3. 带原环类标记的二素数均方计数

对每个 $\delta\in\mathbf F_{17}^\times$，规定
$$
    r\equiv \frac{\delta}{4(1+m_0)},\qquad
    s\equiv \frac{\delta m_0}{3(1+m_0)}\pmod {17}.                 \tag{3}
$$
令 $H_\rho/K$ 为三次环类域，$H_1/K$ 为实际 $q_1$ 环类群的阶 $p$ 商。二者在 $K$ 上线性不交。$H_\rho H_1/\mathbf Q$ 是 $C_{3p}\rtimes\{1,c\}$，$c$ 反演；其最大阿贝尔子域为 $K$。在其旋转子群选三次分量和阶 $p$ 分量均非零的元素，让 $r$ 的 Frobenius 位于该共轭类。在 $H_\rho/\mathbf Q$ 的三次旋转子群选非单位元作 $s$ 的 Frobenius 类。这正给 §2 所需的理想条件。两扩张各与 $\mathbf Q(\mu_{17})$ 的交是 $\mathbf Q$，因为该圆分域不含 $K$；故可同时指定 (3)。所得两 Galois 扩张各自的最大阿贝尔子域均为 $K\mathbf Q(\mu_{17})$。相应素数进程只有 $r,s\equiv1\bmod3$ 和 (3) 的阿贝尔限制，$Q=q_1q_2\equiv1\bmod3$ 满足相容。

使用 D. M. Kane，*An asymptotic for the number of solutions to linear equations in prime numbers from specified Chebotarev classes*，Int. J. Number Theory 9 (2013)，Theorem 2 末句 $k=2$。原定理对固定域、系数 $4,3$ 和两个共同上截 $T$ 的素数给主项，并按任意固定 $H>0$ 仅有 $O(T/(\log T)^H)$ 个整数 $Q$ 例外；在其余整数主项误差 $O(T/(\log T)^H)$。[论文原文，pp. 2–3](https://arxiv.org/pdf/1009.1368#page=3)；[发表版本](https://doi.org/10.1142/S1793042113500139)。

明确检查局部密度。原文中共同阿贝尔判别式可能高于导子 $51$；(3) 与模 3 是最大阿贝尔域的全部同余限制，而 $4$ 在该奇判别式的模数中可逆，可任意提升 $s$ 后取 $r=(Q-3s)/4$，因此原文的 $C_D$ 有固定正下界。素 2 只需 $s$ 奇，$Q$ 奇满足。对 $\ell\nmid 6D$，若 $\ell\nmid Q$，单位解恰 $\ell-2$ 个，归一因子为 $1-1/(\ell-1)^2$；若 $\ell\mid Q$，有 $\ell-1$ 个，归一因子为 $\ell/(\ell-1)$。无穷乘积有统一正下界。

取固定 $0<\varepsilon<1/4$，在 $X\le Q\le(1+\varepsilon)X$ 中将原定理分别应用于共同上截 $T_+=(X/3)$ 和 $T_-=((1+\varepsilon)X/4)$，再相减。在两素数为正的每个解中，$r<Q/4\le T_-$，故相减只限制 $T_-<s\le T_+$，并保证 $Q/4<s<Q/3$（端点相等至多一项，可删）。两主项除无穷因子外完全相同；在此区间 $r=(Q-3s)/4$ 非负且至多 $T_-$，无穷因子之差为 $(T_+-T_-)/4\gg X$。因此除 $O_{p,q_1,H}(X/(\log X)^H)$ 个 $Q$ 外，符合 (2)–(3) 的素数对的对数权计数 $\gg_{p,q_1} X$，去权即 $\gg_{p,q_1}Q/(\log Q)^2$。对十六种 $\delta$ 合并有限例外集。

固定 $p,q_1$，映射 $q_2\mapsto Q=q_1q_2$ 单射。合格素数 $q_2$ 在该比例区间有 $\asymp_{p,q_1}X/\log X$ 个，由素数等差数列定理；任一固定正密度 Chebotarev 子类也有此阶。取 $H>2$ 后例外只占趋零比例。按比例区间求和给所述自然相对密度一。每个允许的 $s$ 唯一决定 $r$，如此得到的全乘积原素理想赋值全部不消失。

式 (1) 留下单个物理剩余条件：$U_{q_1,q_2}\bmod q_2$ 在 $(O_K/q_2)^\times/\mathbf F_{q_2}^\times$ 的阶 $p$ 商须非零。这里的 Kummer 扩张依赖 $q_2$；上述固定 Frobenius 域只负责全局素理想赋值，未把它们的 Chebotarev 定理套到这个移动局部条件。
