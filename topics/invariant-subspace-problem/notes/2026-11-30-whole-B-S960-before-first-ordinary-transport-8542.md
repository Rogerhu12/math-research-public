# S960 FIRST：执行前真实分母、目标与零底环普通运输修订

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 状态和字节身份

本说明只记录执行前的静态文本修订。旧稿没有登记或数学执行；新稿也没有运行、AST、导入、接口探测或数学 pilot。当前数学执行次数为 **0**。

| 文件 | 最终 Git blob | UTF-8 字节 | 行数 |
|---|---|---:|---:|
| 源码 | 68d22d0130f8de6851c0d9f29a378f7d7ea1b6d9 | 76,639 | 1,889 |
| 完整输入 | bdc16950fb49a686412ab32505cb27ec6e5f28c6 | 27,509 | 730 |
| 两文件精确 unified diff | b6024e32db0187d74f2ce4ea0f4b9432fee08f98 | 39,347 | 834 |

SHA256 分别为：

- source：4809ba824006d13876e8291c3f812c6ea4564e1dfdf0772985b88029db2de3dc；
- input：1e0878cc1d3af517fa5e2098ec63262272596d68e7451786d2119287698a5f9e；
- diff：d5f0f0e149136bd6defa839edc93667a5d8903d5fdafbdd4be1c660bc2244633。

原未执行 source 973db0bbdec452df5ca07b603c062f6c1b4aa1bc 和 input e53a8b2bfc760267044dacd7dabe4214a5424a4f 原样保留。diff 精确以这两个原稿为基线。中间零底环乘 TARGET 的文字方案没有解决 canonical TARGET 本身可为零的问题，已由本文完整方案替代，不登记为一次实际失败。

## 2. 数值数学对象未改

保持全 K8、原两行、eta 两头 Fitting 和幂零、同三次的全部六个排序、完整原单位局部化、四源顺序、30 列、唯一目标 S_y^960，以及 120 秒 / 1 GiB / 外层 135 秒。

原前 484 行（原 K、帧及 E8/两行必要定义）与 973 稿逐字相同。从 rebase_certificate 到 ZERO_BASE_COFACTOR 前的矩阵求解、全 B 单位主元、残余 QQ 流式列、固定目标及全部原 30 列乘子恢复代码也逐字相同。此比较只是文本比较，不是程序运行。

新增层只携带普通误差和原表达式，不改有限矩阵中的任一数值。没有增加另一个成员目标、目标幂或字段尾。

## 3. 发现的三个原运输缺口

旧稿末端把一个工作分母的规范多项式直接乘回真实原值，未带分母自己的普通余商。更早的 ell 及 q_y 首项正乘也使用了规范代表；若底环已为零，这些代表可能字面为零，不能称原图单位。最后，零底环若只把 canonical S_y^960 乘到一个 1 余商上，可能只得到没有排除意义的零身份。

本次一次性修复这些位置，并检查所有正乘确是原未取商表达式。

## 4. Ni/Di、真实系数及四原来源

每个 ell_i 保存真实 N_i/D_i，其中

$$
D_i=(\rho-s)^{10}(t_i-t_j)(t_i-t_k),
$$

$N_i$ 是原帧逆分子的三项 Lagrange 组合再乘原 $\kappa_i$。源码 1197–1216 行保留全部 $N_i-D_i\ell_{i,\mathrm{work}}$ 乘子。ELL 局部化仍对相同有限元素作原最小多项式，只把普通正乘改为真实 $\prod_iN_i$，并返回它与 $\prod_iD_i\prod_i\ell_{i,\mathrm{work}}$ 的差。不会反未知范数。

源码 1273–1347 行的 TrueFractionModel 为每个系数和复合表达式保

$$
D\,w-N=\sum_jE_jR_j,\qquad w-p=\sum_jC_jR_j.
$$

primitive 包括真实 ell、原 polar 的第五与第四系数，以及 $K_{ij}/(\kappa_i\kappa_j)$。加、乘分别用

$$
E_{X+Y}=D_YE_X+D_XE_Y,\qquad
E_{XY}=D_Yw_YE_X+N_XE_Y.
$$

因此四个分子和分母中所有 canonical 系数替换都有实际普通字典。不是仅在 metadata 中给它们起一个来源名称。

设 $X$、$Y$ 是一个工作分子、工作分母，真实 P/N 值为

$$
F=\frac{N_XD_Y}{D_XN_Y}.
$$

源码 1403–1430 行把真正根标签定义为未展开多项式表达式 $\mathcal N=N_XD_Y$，实际分母 $\mathcal D=D_XN_Y$，而工作规范分子 $p_X$ 只是以下派生关系：

$$
\mathcal Dp_X
=Y\mathcal N+N_YE_X-N_XE_Y-\mathcal D(X-p_X).
$$

右侧每项都有更早的普通标签。新的 expression 根不会作为 NF 除式；只有有限工作多项式进入原求解器。

终端系数乘 $\mathcal D$ 的未规范 Expr。分母的规范多项式只用于 profile。真正原值的 $\lambda,\gamma_w,\gamma_D,F_i,\epsilon_0,\epsilon_m$ 及原系数基变换按 input §9 中完整已刊普通身份再组合，不伪记另一项机器全27展开。

## 5. q_y 真实首项付款

源码 1479–1493 行保

$$
H_*=-576N_B^5N_C^5\eta^3,\qquad
D_*=D_B^5D_C^5.
$$

实际先返回 $H_*-D_*\mathrm{HEAD}$，再返回

$$
H_*q_y=D_*N_{15,\mathrm{work}}+\sum_jQ_jR_j.
$$

$H_*$ 的单位来源是已经付款的真实 $N_B,N_C,\eta$；$D_*$ 只含旧位置差。有限 HEAD、全 B 逆、q_y 的十次容量及系数不变。即使 canonical HEAD 为零，普通正乘也不会变成该零代表。

## 6. 一般底环中的真实 S_y 目标

整个 support 也由相同 TrueFractionModel 构造：

$$
\mathscr S_y=N_S/D_S,\qquad
D_SS_{\rm work}-N_S=\sum_jE_jR_j.
$$

$D_S$ 只含已付原几何分母，保实际定义而非其 NF。目标仍只在原完整有限矩阵中测一次 $S_{\rm work}^{960}$。若返回 $\sum C_jR_j$，固定多项式差幂给

$$
N_S^{960}=\sum_j\left[
D_S^{960}C_j-H_{960}(D_SS_{\rm work},N_S)E_j
\right]R_j.
$$

$H_{960}$ 用倍增递推、没有除法。其幂数和定义事前固定，无第二次成员测试。源码 1807–1820 行保存全部误差节点后，才作普通反向消元。所得是实际旧分母乘同一个原目标。

## 7. 零底环的结构性单位证书独立保留

LinearQuotient 第一次从非零父环降到维数零时，立即存当时的普通 NF(1) 余商、标签和关系上界；见源码 795–802 行。它早于全部四个 P/N 根，代码对此作时间编号断言。

仍按注册要求形成全四源和30列。终端另把这个已有结构性 cofactor 完整反向消去，先得到

$$
W=\sum_jA_jR_j^{\rm original\ position}.
$$

$W$ 的每个因子都来自真实旧单位正乘，特别包括需要时的真实 ell 分子。这个独立证书保存全部原位置系数节点；它不使用后续 canonical S_y，也不拿零代数中的 0=1 作原证据。

随后只乘真实 $N_S^{960}$：

$$
WN_S^{960}=\sum_j(N_S^{960}A_j)R_j^{\rm original\ position}.
$$

左侧是 $WD_S^{960}\mathscr S_y^{960}$。底环已零时，排除依据首先是独立的 $W$ 身份；即使 canonical S_y 为字面零也不影响该论证。没有增加第二个目标试算。代码分别记录结构性 W 与目标正乘，见 1782–1805 行。

## 8. 反向普通消元与 QQ 列标签

ordinary_eliminate 保持以下不变量：当前 target 等于当前所有 relation 的系数和。替换 $u_jR_j=\sum_{k<j}c_{jk}R_k$ 前，把 target、尚待处理字典、已收集原字典全部乘 $u_j$，再加原系数乘右端。所有原重数与分母因子保留。

全 B 主元必须实际返回 $b\,b^{-1}=1$；非单位不删纤维。QQ 列依旧标为“原30列编号、整个B基编号”。反代用每个 pivot 的 lead 和所有早期 trace，最后在最初十个 B 坐标逐个回乘检查。GROUP_COEFF 按三个连续十列组恢复，所有 q_y 普通商留在同一 RETURN 中。新增运输没有改变这段代码。

## 9. 交付范围

本修订没有产生任何数学 actual。只有 source/input/diff 的文本哈希和 create/fetch 字节回读。原先已冻结的 3971 和已完成的 3988 目标都不重开。

root 可按最终全文登记唯一 FIRST。若资源未返回，按实际 prefix 记账；若已知实现错误，按根 README12 明确原运行及经登记的修复次数。任何结果都不把本四源必要模型的非空冒称 full27 非空，也不把命名分支排除冒称 ISP 完成。
