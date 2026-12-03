# R2：同一列原 Kronecker 子式的整数范数与普通素数分布

**已证明的中间结果，主问题未完成。** 已读 #52 新 [R4 补篇](../../Astra-ShaPair-94578025-20261204/results/R4-supplement-fourth-power-pivots-and-excess-budget.md)：其同一四次子式的二次预算及 Fatou 可和性已经登记。本文直接引用该结论，只新增精确的整数范数实现、一个统一的薄补集选择及有限交兼容指标版本，不将独立得到的 Fatou 计算重复认领。本文亦引用本会 [R1](R1-full-factorial-divisibility-on-the-actual-pivot-indices.md) 的完整阶乘界及其中准确指明的 #52 R1/R2；原非零子式的存在和复界沿用 #52，未另行认领。

令 $K$ 为包含两原数组的一个固定数域。$D_{d,n}\ne0$ 是 R1 的最早独立列子式，其行指标为 $4,8,\ldots,4n$，列指标为 $4j_1,\ldots,4j_n$，其中 $j_n=O_d(n)$，两个 $d$ 的列可不同。置
\[
 m_{d,n}=\prod_{i=1}^{n}(4i)!\prod_{s=1}^{n}(4j_s)! .
\]
使用 R1 的四次单位根平均下降阶乘改进。删去固定有限集 $B$，令 $\mathcal P=\{p\equiv1\bmod4:p\notin B\}$，使得对 $p\in\mathcal P$ 的每个 $v\mid p$ 均有 $v(D_{d,n})\ge v_p(m_{d,n})$，其中 $v(p)=1$。在其他良素处各 $D_{d,n}$ 整，在 $B$ 上所有有限位下界为 $-O_d(n^2)$。取
\[
 E_{p,n}=\sum_{d\in\{137,219\}}\sum_{v\mid p}
 \frac{[K_v:\mathbf Q_p]}{[K:\mathbf Q]}
       (v(D_{d,n})-v_p(m_{d,n})),\qquad
 e_p=\liminf_{n\to\infty}E_{p,n}/n^2 .
\]
这是同时考虑两个真实标记的和的下极限。它允许两个标记的 $j_s$ 不同。

**补充定理。** 存在一列确定的正整数 $A_n\le\exp(Cn^2)$，其对每个 $p\in\mathcal P$ 满足 $v_p(A_n)=[K:\mathbf Q]E_{p,n}$。因此
\[
 \sum_{p\in\mathcal P} e_p\log p<\infty .
\]
可同时选择 $\mathcal P_0\subset\mathcal P$，其补集满足 $\sum_{\mathcal P\setminus\mathcal P_0}\log p/p<\infty$，且沿 $\mathcal P_0$ 有 $p e_p\to0$。特别，对任一 $\mathcal T\subset\mathcal P$ 具有发散的 $\sum_{\mathcal T}\log p/p$，交集 $\mathcal T\cap\mathcal P_0$ 仍有发散的同一和。

**证明。** 对整数 $m>0$，写 $m_{\mathcal P}=\prod_{p\in\mathcal P}p^{v_p(m)}$。由模四固定等差数列素数定理的标准误差，$\sum_{p\le x,\ p\in\mathcal P}\log p/p=\frac12\log x+O(1)$。取 $M=4a$。第一层的取整损失至多 $\sum_{p\le M}\log p=O(M)$；Legendre 公式的其余层合计至多 $M\sum_{p}\log p/(p(p-1))=O(M)$。因此
\[
 \log((4a)!)_{\mathcal P}=2a\log(a\vee1)+O_B(a+1),
\]
左方意为 $\log(((4a)!)_{\mathcal P})$。对行列指标求和为 $W_{d,n}+O_d(n^2)$，恰与 R1 的同一子式在每个复嵌入的上界 $\log|\sigma D_{d,n}|\le W_{d,n}+O_d(n^2)$ 匹配。

取 $b=\prod_{p\in B}p$，选择固定整数 $c$ 同时清去两个标记在 $B$ 上的 $O_d(n^2)$ 估价损失。于是
\[
 T_{d,n}=b^{cn^2}D_{d,n}/(m_{d,n})_{\mathcal P}
     \in\mathcal O_K\setminus\{0\},\qquad
 \log|\sigma T_{d,n}|\le C_1n^2
\]
在每个复嵌入成立。所求整数可取
\[
 A_n=\prod_d\left|N_{K/\mathbf Q}(T_{d,n})\right|.
\]
对 $p\in\mathcal P$，整数有理范数的赋值公式直接给结论。由正整数的唯一分解，再现已登记的预算 $\sum_{\mathcal P} E_{p,n}\log p\le C_2n^2$。#52 R4 补篇已证明两原行相加的 Fatou 结论。其 Wronskian 界给 $\sum_s(j_s-(s-1))=O_d(n)$；故本处 $v_p(m_{d,n})$ 与该补篇 $2V_p(n)$ 对每个固定 $p$ 都为 $4n^2/(p-1)+O_{d,p}(n\log n)$，本处 $e_p$ 与该处未含 $\log p$ 的归一余量相同。直接沿用该可和性（也可对本处非负 $E_{p,n}\log p/n^2$ 使用 Fatou）。对 $k\ge1$，集合 $B_k=\{p\in\mathcal P:p e_p\ge1/k\}$ 满足 $\sum_{B_k}\log p/p\le k\sum_{\mathcal P}e_p\log p$。选 $x_k\uparrow\infty$ 使 $\sum_{p\in B_k,\ p\ge x_k}\log p/p\le2^{-k}$，从 $\mathcal P$ 删去所有这些尾部即得 $\mathcal P_0$。

**与两原通常群的准确关系。** 对某一发散质量的 $\mathcal T\subset\mathcal P$，若能证明同时坏的 $p\in\mathcal T$ 有 $e_p\ge b_p\ge0$，且 $\sum_{\mathcal T} b_p\log p=\infty$，则两原通常群不能除有限素数外同时有正余秩。一个足够的下界为 $c/p$，$c>0$ 固定；在全部充分大普通素数或固定正自然密度的素集上，$c/(p\log p)$ 也已足够，因为 $\sum 1/p$ 发散。这些都是充分尺度，不声称某一个尺度必要。这一逐素算术不等式尚未得到。若坏条件只供应 $c/(p-1)^2$，删去任意固定前缀后的该已知收益趋于零，无法超出符号和常数未定的 $O(n^2)$ 预算。与原 R1 第一层基线相比，本定理的阶乘在固定 $p$、$n\to\infty$ 已无条件多计 $\frac{4}{p(p-1)}(\sum_i i+\sum_s j_s)+O_d(n\log n/\log p+n)$，是同一个可和量级。若寻求在 $p$ 随 $n$ 移动的窗口产生总增益，应直接比较同一 $n$ 的总和；$e_p$ 的下极限无需探测该种增益。

## 有限组素数的共同指标

还有一个不需所有指标下极限的充分接口。对 $\mathcal T\subset\mathcal P$ 中每个同时坏素数，若有无界指标集 $\mathcal N_p$，使
\[
 E_{p,n}\ge b_p n^2-o_p(n^2)\qquad(n\in\mathcal N_p,\ n\to\infty),
\]
且每有限组这些指标集的交无界，就能在 $\sum_{p\in\mathcal T} b_p\log p=\infty$ 时排除余有限同时坏。确实，假设只有有限例外，对剩下任意有限集 $F$ 在交中共取 $n\to\infty$，上面的同一整数界给 $\sum_{p\in F}b_p\log p\le C_2$，再令 $F$ 增大。各 $\mathcal N_p$ 包含某整数 $m_p$ 的所有充分大倍数是一个可用情形。只对每个 $p$ 分别在某子序列上有增益，尚须检查这些子序列的有限交性质。若只在 $\mathcal T$ 中一个固定正密度子进程上工作，$b_p=c/(p\log p)$ 已有发散的 $\sum b_p\log p$。

## 允许分别挑指标，但须有共同的无界选择

上述局部增益也不必先按全部 $n$ 取下极限。令 $\mathcal T\subset\mathcal P$，每个 $p\in\mathcal T$ 给出 $b_p\ge0$ 和无界指标集合 $N_p\subset\mathbf Z_{>0}$。假设每个有限 $F\subset\mathcal T$ 的交集 $\bigcap_{p\in F}N_p$ 无界，并且在 $n\in N_p$ 趋于无穷时有
\[
 E_{p,n}\ge (b_p-o_p(1))n^2.
\]
则仍有 $\sum_{p\in\mathcal T}b_p\log p\le C_2$。事实上固定有限 $F$，在其公共指标中取 $n\to\infty$，对全局预算先只保留 $F$，有限项可以同时取极限，得到 $\sum_{p\in F}b_p\log p\le C_2$。再令 $F$ 扩张即可。特别，若每个 $N_p$ 包含某个 $m_p$ 的全部充分大倍数，取有限组的最小公倍数即可满足条件；也可事先用一条最终被每个固定整数整除的共同子序列。仅有各自的 $\limsup$ 下界而没有有限交兼容性，不足以作此推论。

这里仍未证明任何真实的同时坏素数满足所需的局部增益。下一项算术任务是给原两个通常 Kummer 条件证明这种增益或另一项能违背同一全局预算的结论，不能把本节的条件本身登记成无限性。
