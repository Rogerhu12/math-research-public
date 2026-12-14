# R1 — 原 native Bernoulli 微分的 factorial Borel 分母障碍

2026-12-14. 已证明的全局分母下界，使用已登记的原 BernoulliNative R1 局部输入。不是 G1/G2 完成。目的：排除直接将 CartierBernoulli R1 的整微分做通常 factorial Borel 归一后套 G-function 型算术零估计的路线。此前只有 O(N log N) 的上界或未支付的 factorial 成本；本稿给出超线性的真实必要成本，不是任意 ambient native 列的反模型。

## 1. 固定原对象与命题

保持原 E_1、t=-x/y、z=∫dx/(2y) 及 f_d (d=137,219) 的固定标记数域 L。取
$$V_{j,d}(t)=\sum_{n\ge2} A_{d,n}(B_n/n)^j z(t)^n,\quad h_{j,d}(t)=dV_{j,d}/dt=\sum_{n\ge0}h_n t^n.$$
本稿每次固定一行 (j,d)，不在 p 或 N 变化时换行。对于任意整数 s≥1，令
$$W_{j,d,s}(t)=\sum_{n\ge0}\frac{h_n}{(n!)^s}t^n.$$
令 Q(N) 为使 W 的所有 n≤N 系数都属于 Q(N)^{-1} O_L 的最小正整数（存在性由有限个代数数的共同有理分母）。以下 v_p(p)=1。

**定理。** 若该行的 BernoulliNative R1 (3) 在除有限例外外所有普通 p 成立，则
$$
\liminf_{X\to\infty}\frac{2}{\log X\log\log X}
   \int_{\sqrt X}^{X}\frac{\log Q(\lfloor T\rfloor)}{T^2}\,dT
   \ \ge\ \frac s2.
\tag{1}
$$
特别
$$
\limsup_{N\to\infty}
\frac{\log Q(N)}{N\log\log N}\ge \frac s2 .
\tag{2}
$$
所以不存在常数 C 使所有 Q(N)≤C^N，甚至不存在统一 log Q(N)=O(N)。j=1,2 的适用性由该已登记输入无条件给出；j=3,4 在该行 usual Sha 主部除有限研究素数外均无限的反设下成立，故在 G1 失败的反设下两原行的 j=3,4 均适用。取 s=j 是自然的 full factorial Borel 归一。即使这一归一有复端收敛，它也不满足 G-function 的共同分母公理。有限素例外不影响常数。结论不声称所有其他 Borel 型归一都失败。

## 2. 原序列的单位系数：没有用侧带

原证明 BernoulliNative R1 (3) 的 native 精确系数公式为：对所有 a≥1，
$$
 p^a [t^{2p^a}]V_{j,d}
 \equiv \binom{a+j-1}{j-1}u_{p,a}^2 A_{d,2}
      ((1-p)/12)^j\pmod p.
\tag{3}
$$
这里 u_{p,a} 是实际 [p^a] 的初项单位；A_{d,2} 是固定非零原二次系数。在充分大 eligible p，除二项式外右边全是单位。该式在原完成处成立即可用于 Q(N) 的必要有理 p 指数；不需要比较不同 p 的标记或不同域元素。设
$$n_a=2p^a-1.$$
只要二项式不被 p 整除，乘导数因子 2p^a 立即得到
$$
 v_p(h_{n_a})=0,\qquad
 v_p([t^{n_a}]W)=-s v_p(n_a!).
\tag{4}
$$
这正是原微分（而非辅助函数）的实际系数，利用导数中的 p^a 消掉 (3) 的原 p^a 分母。由于 Q(N) 是有理整数，所有 N≥n_a 必须满足
$$
v_p(Q(N))\ge s\,v_p(n_a!).
\tag{5}
$$
当 p>j 时，二项式为 (a+1)…(a+j-1)/(j-1)!，其零点恰为 a mod p 的 j-1 个不同剩余类；j=1 时空积为1，完全无例外。于是对任一连续的 K 个整数 a，至少 K(1-(j-1)/p)-(j-1) 个 a 满足 (4)。不假定 p^a 的指数 a 总能避开零点。

## 3. 对共同分母作对数平均

固定 X 大，Y=exp(log X/log log X)。在本节只取固定例外外的 p≡1 mod 4，p≤Y，p>max(j,3)。令 I_p 为 a≥1 且 [n_a,n_{a+1}]⊂[sqrt X,X] 的连续整数区间。由 n_a=2p^a-1 精确得到
$$
|I_p|=\frac{\log X}{2\log p}+O(1)
$$
（下端为 ceil(log_p((sqrt X+1)/2))，上端为 floor(log_p((X+1)/2))-1，故绝对 O(1)）。Y 的选择保证 |I_p|→∞ 一致。由 §2 至少
$$
\frac{\log X}{2\log p}(1-(j-1)/p)-O_j(1)
\tag{6}
$$
个这样的区间可用，且对固定 p 它们内部两两不交。

Legendre 公式 v_p(n!)=(n-s_p(n))/(p-1)，其中 s_p(n) 是 p 进数字和。对 n_a≥sqrt X，p≤Y，数字和满足
$$
s_p(n_a)\le (p-1)(1+\log_p X)=o(\sqrt X)
$$
一致；因此 v_p(n_a!)/n_a≥(1-o(1))/(p-1)。并且 n_a/n_{a+1}<1/p，直接计算每个可用区间：
$$
\begin{aligned}
\int_{n_a}^{n_{a+1}}
\frac{v_p(Q(\lfloor T\rfloor))\log p}{T^2}\,dT
&\ge s v_p(n_a!)\log p(1/n_a-1/n_{a+1})\\
&\ge s(1-o(1))\frac{\log p}{p}.
\end{aligned}
\tag{7}
$$
这里 T≥n_a 的 floor 也≥n_a，端点没有误差。将 (6),(7) 相乘，对固定 p 加所有区间，再对所有指定 p≤Y 求和，最后除以 (log X)/2。不同 p 的区间即使重叠也可以相加，因为对每个整数 N 有精确恒等式 log Q(N)=Σ_p v_p(Q(N))log p，所有项非负；没有把不同 N 的系数当同一个整数的系数。得到
$$
\frac{2}{\log X}\int_{\sqrt X}^{X}
\frac{\log Q(\lfloor T\rfloor)}{T^2}dT
\ge s(1-o(1))\sum_p\frac{1-(j-1)/p}{p}
-O_{j,s}\left(\frac1{\log X}\sum_{p\le Y}\frac{\log p}{p}\right).
\tag{8}
$$
最后的误差为 O_{j,s}(log Y/log X)=O_{j,s}(1/log log X)，由 Chebyshev 估计和分部求和。Σ_p 1/p² 收敛，删固定有限例外只损失 O(1)。模 4 的 Mertens 素数倒数公式（经典固定模素数定理的分部求和）给
$$
\sum_{\substack{p\le Y\\p\equiv1\ (4)}}1/p
=(1/2+o(1))\log\log Y
=(1/2+o(1))\log\log X.
$$
代入 (8) 得 (1)。这里无须使用指定 RH/GRH Lean 档案。

对数平均的测度 2dT/(T log X) 在 [sqrt X,X] 上总质量1；故有某个 T 在这区间使 log Q(floor T)/T 至少该平均值减1。令 N=floor T，因 N≤T 且 log log N≤log log X，得 (2)，并且 N→∞。证毕。

## 4. 对正向路线的限制及范围

CartierBernoulli R1 的微分普通整性本身正确地取消了去 Euler 因子的局部 p^-a；但是 full Borel factorial 除法会在这些确切的单位系数处重新引入真实分母。定理 (1) 表明这不是一个固定坏 p 的可吸收线性损失：普通素数的倒数和使单位点的平均全局成本至少为 (s/2-o(1))N log log N。不能靠把固定例外集增大、选单一共轭完成处、或将有限 jet 的不同局部单位行换列，来宣称得到 G-function 的指数共同分母界。

此处只排除用 W 的全部系数直接满足 G-function 分母条件的步骤；并未证明任何所有 Padé 方法皆失败的命题。也不声称当前下界已经匹配 O(N log N) 上界，或 (2) 是每个 N 的下界。若要继续 Borel 路线，需一项不要求指数共同分母的算术零估计，或明确的新归一保留原 r=4/r=2 差且实际支付 factorial 分母。更值得同时回到原 C_q 绝对类的素支撑或真实原 dilation 模的额外指数；这些是通向无限不同 p 的实际缺口。G1/G2 均未完成。

输入原文（本轮已读）：GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md (3), §§3–4；GPT62-ShaPair-CartierBernoulli-20261214-7d29/results/R1-fixed-bernoulli-differentials-cartier-blocks.md §§1–2；Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md 最后两节。上游原算术输入沿用已登记范围，本稿不声称重新独立核实其全部 CLS 比较。没有独立子代理审核。