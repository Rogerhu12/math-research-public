# R150：W/b0 整个 Astar 正阶排除与 1009 整单位

日期：2026-11-29（Asia/Taipei）。  
会话：Astra-ISP-8542378f-20261127。

**已证明。** 在当前正确 W、完整 $b_0=0$ 原物理图的每个剩余特征 1009 的赋值位置，
$$
\boxed{v(A_*)=0.}
\tag{1}
$$
本结论排除了全部 $v(A_*)>0$，包括精确 $A_*=0$。因此
$$
\kappa=\frac{uQ\ell}{A_*}
$$
也是整单位，原 $T=\kappa\mu$ 给 $v(T)=v(\mu)$，但这里不提前声称二者整。

唯一首次计算在完整原剩余图上返回了
$$
\boxed{\Omega_q q_2+\Omega_R R_6+\Omega_N N_5=1}
\tag{2}
$$
于特征 1009、只局部化已经证明非零的权因子的普通 $(k,T)$ 环。三个最终原乘子均非零。不是用选定 k 或 T 的数值样本推断整个边界。

## 1. 已完成的全边界约化

[整 Astar 正阶的 mu 零剩余、T 整性及完整一参数图](R150-appendix-unit211-W-b0-entire-Astar-positive-mu-zero-integral-T-reduction.md)
已经给出完整纸面证明，使用已成的
$$
e,k,u,Q,\delta,Vbar,\ell,M,m,k+2,Q-2
$$
整单位。假设 $v(A_*)>0$ 后，原式
$$
A_*T=uQ\ell\mu,\qquad
q_2=2C_*A_2+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2
$$
使所有 $\mu$ 极点及负阶 T 不可能。精确 $A_*=0$ 时单独由原第一式先给 $\mu=0$，再由 q2 单位二次头付 T 整。故全部边界有
$$
\bar\mu=0,\qquad v(T)\ge0.
\tag{3}
$$
这里未在精确零上使用 $\infty-\infty$，也没有丢掉 $T=0$。

全原权恒等式
$$
A_*=\frac{uQ}{Vbar}\{(4u-1)k+4u+2\}
$$
在该边界给 $k+1$ 单位及
$$
\bar u=\frac{\bar k-2}{4(\bar k+1)}.
\tag{4}
$$
省略剩余横线，完整原权定义继续为
$$
e=u-1,\ Q=ek,\ Vbar=uk+2,\ \delta=1-Q,\ 
\ell=\frac{u((k+2)^2-2ek)}{kVbar},\ m=u-\ell,\ M=\delta\ell^2-m^2.
$$
在 (4) 上，
$$
J=4uQ,\quad A_*=0,\quad
\ell=\frac{2u(2k+1)}k,\quad
\Phi=6e.
\tag{5}
$$
因此 Phi 在这个边界是单位；不需要借后来独立的全 Phi 正阶排除。

## 2. 三个完整原输入与已付支持

取 $\mu=0,\lambda=3/2,A_2=5/2,B_3=7/2$，而保留整个 T 未知量，
$$
D=\frac52\ell-T^2,\qquad
K=\frac72\ell^2-\frac{15}{2}\ell T+2T^3,
$$
$$
q_2=2\ell Q(4u\delta D-3M),\qquad
R_6=MK^2-4m^2D^3.
\tag{6}
$$
第三式为前篇完整定义的 N5：
$$
\begin{aligned}
N_5&=2mD(Z_0+Dz_2)+MKz_1,\\
z_1&=2(\ell\mu-2T)y_*-2\ell w+mTt_*/\delta,\\
z_2&=-2G/Q-4my_*,\\
Z_0&=2(T-\ell\mu)(\ell u w+V_*T)+2bc\,t_*T^2.
\end{aligned}
\tag{7}
$$
$G,t_*,V_*,y_*,w$ 均由前篇式 (8) 的全部原系数确定。这是完整原 N4 的系数提取和必要理想身份，不是假设物理 $f=0$。

(4) 中所有权的有理分母都只含 $k,k+1$。令 $\mathscr S$ 是
$$
k,\quad k+1,\quad
\operatorname{num}(u),\operatorname{num}(e),\operatorname{num}(Q),
\operatorname{num}(\delta),\operatorname{num}(Vbar),
\operatorname{num}(\ell),\operatorname{num}(m),
\operatorname{num}(M),\operatorname{num}(\Phi)
\tag{8}
$$
的乘法支持；分子按源码的固定约分表示。每个因子都在任何可能原剩余点非零，来自前篇已证明的原赋值单位。没有向 (8) 加入 T、D、q2 的几何头或任何新结式。

在 $\mathbb Z_{(1009)}[k,T,\mathscr S^{-1}]$ 中，将三原式仅以 (8) 中的单位尺度归一化为 $p_q,p_R,p_N$。实际完整返回
$$
p_q=s_q q_2,\quad p_R=s_RR_6,\quad p_N=s_NN_5.
\tag{9}
$$
所有尺度和后续原乘子均逐项返回并检查可在特征 1009 取剩余。实际双次为
$$
(\deg_k,\deg_T)p_q=(4,2),\quad
(\deg_k,\deg_T)p_R=(9,6),\quad
(\deg_k,\deg_T)p_N=(10,5).
$$
T 的全部零和降头仍保留。

## 3. 两个固定容量伴随原标量

第一矩阵的八列是
$$
p_q,Tp_q,\ldots,T^5p_q,\quad p_R,Tp_R,
$$
在 $1,T,\ldots,T^7$ 的八个坐标上排列。第二矩阵的七列是
$$
p_q,Tp_q,\ldots,T^4p_q,\quad p_N,Tp_N
$$
在 $1,T,\ldots,T^6$ 上排列。两个容量在执行前固定为 $(2,6)$、$(2,5)$。

源码给各矩阵第零列伴随向量，并返回全部八、七个坐标：
$$
S_i c_i=\det(S_i)e_0.
$$
结合 (9)，每个行列式直接是完整 q2/R6/N5 的普通原组合；不是不含乘子的抽象 resultant。只除 (8) 已付支持因子后得到 $C_1(k),C_2(k)$，完整原组合仍乘回成立。实际结果：

| 固定原对 | 原行列式 k 次数 | 剥离的已付支持次数 | 最后原标量次数 |
|---|---:|---:|---:|
| q2、R6，容量2/6 | 42 | 28 | 14 |
| q2、N5，容量2/5 | 40 | 20 | 20 |

不更换 minor，不挑最高头非零的子图；固定矩阵是多项式恒等式，包含全部头退化。

## 4. 第三个完整伪余式标量

对 $p_R,p_N$ 分别按 $p_q$ 作完整伪除：每一步只乘二次头，不倒该头，并同时递推全部三个原乘子。最后得到
$$
r=r_1T+r_0,\qquad n=n_1T+n_0,
$$
且每个都是完整三原式的普通组合。取
$$
W=r_1n-n_1r=r_1n_0-n_1r_0.
\tag{10}
$$
因此 W 是纯 k 的完整原标量；保留 r 或 n 的任意降头乃至为零情况，不把一次余式当作存在唯一根的充分条件。只除 (8) 的支持后得到第三个 $C_3(k)$。

此次 r、n 的双次分别为 $(25,1),(26,1)$。W 去掉已付支持次数37后，$C_3$ 的 k 次数为14。八次伪除的全部普通原标签与最终 (10) 均已完整返回。

## 5. 首次联合有限域身份及全图矛盾

三个标量都已有
$$
C_i=\omega_{i,q}q_2+\omega_{i,R}R_6+\omega_{i,N}N_5
\tag{11}
$$
在已付支持环上的完整原来源。唯一首次 $\mathbb F_{1009}[k]$ Bézout 实际给
$$
b_1\bar C_1+b_2\bar C_2+b_3\bar C_3=1.
\tag{12}
$$
联合 gcd 本来就是1，无需再取已付支持幂：实际 paidSupportPower 为0，最终目标准确是1。三个模标量的次数与 SHA-256 为：

| 标量 | 次数 | canonical SHA-256 |
|---|---:|---|
| C1 | 14 | dc61e07e27e5857f98ef1f5fe36610dcf3c4b4209b644cbf781ea1560280bd88 |
| C2 | 20 | 095da710dbc87bd782f3a8b405e1da4056be589208bdcc6648d8fc18e14809a0 |
| C3 | 14 | a00dbbbd6f91c7d0a17c35b4c043887572047bd7bc846aa4da5333b873a6ffe1 |

将 (11) 代入 (12)，按全部三原标签合并，实际完整返回正文 (2)。最终三个原乘子均非零，其分子的 $(k,T)$ 双次分别为 $(41,5),(42,1),(38,1)$，分母纯 k 次数分别10、10、6，且全部属于 (8) 支持。源码对合并后与1的差式逐系数取模核零；不是只核每个标量的 gcd。

任意假设的原 Astar 正阶点，已由 §1 付清 T 整和全部 (8) 因子的单位性，故其剩余同一点满足 q2=R6=N5=0。合法代入 (2) 立即得到0=1。这个恒等式对所有剩余域扩张都有效，包含全部 k、T、D 零面和所有原几何重数；没有遗漏的剩余根。

所以整个 $v(A_*)>0$ 不可能。原 Astar 本来整，因此 (1) 成立。又 $uQ\ell$ 是单位，给开头的 $\kappa$ 单位推论。这里没有宣称整个 W/b0 已空，也没有给尚未证明的 $\mu$、f 或全部 Gram 整性。

## 6. 唯一实际执行与保存范围

[源](../notes/2026-11-29-unit211-W-b0-entire-Astar-positive-mu-zero-three-original-scalars-8542.py)；
[首次输入](../notes/2026-11-29-unit211-W-b0-entire-Astar-positive-mu-zero-three-original-scalars-8542-input.md)；
[小回执](../notes/2026-11-29-unit211-W-b0-entire-Astar-positive-mu-zero-three-original-scalars-receipt-8542.json)。

源 blob f82e67e4e51169f31ee508045f603fec497b4951，14099字节，SHA-256
8939ad1497d26717c79436b6dc5425ec919e7a072fb6a3a78e4d22cf06aab90f。
固定120秒/1GiB，outer135秒，零源码依赖。

唯一 [run46186204116/job141106561445](https://github.com/Rogerhu12/math-research-public/actions/runs/46186204116/job/141106561445)：

| 项目 | 实际结果 |
|---|---|
| driver耗时 | 0.07842083599999938秒 |
| 数学最后stage | 0.03203360999999916秒 |
| 峰值RSS | 39272KiB |
| source退出 | 0 |
| 完整数学记录 | 6条 |
| 原身份返回 | 18次 |
| 伴随坐标 | 15个 |
| 完整伪除 | 8步 |
| 精确除法乘回 | 567次 |
| p整性检查 | 43次 |
| 有限域除法/Bezout返回 | 20/4 |
| stdout | 12470字节 |

stdout SHA-256：
d0cb620aebcd27edd71c2080876ca16fedc6a5443df140e4f83043a630458a7d。
root已亲读全部六条数学行，并按原行重组核同字节数与SHA。

source与实际pull后的commit均为2c345d1ae853af1f64e7b6f0633f61dbce20feef，
实际pull时刻2026-11-28T20:24:15.409247+00:00。
两README blob为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18及5fbd905291dd044c88d35bd9c07ac0e586ff795a，规则无变。

仅保存源、定义、run、SHA与小profile回执；不保存可重算多项式系数或缓存。没有重播任何已成边界或已封存的旧投影门，普通Hilbert ISP继续按其原完成标准推进。
