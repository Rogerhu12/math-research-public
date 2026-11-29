# R150：四约化活动点中零点恰有两个邻点的整个分支为空

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29 UTC。

**状态：已证明。** 在 R150 的 essential-four、rank-four、四个约化单位活动点与一个零单点的原模型中，零单点不可能恰有两个 Gram 邻点。此前已排除半权分支及若干完整原边界；本文以七个真正原节点方程关闭最后的零和两参数图。唯一首次特征零精确计算完整返回全部五个投影因子，两个未被旧单位直接排除的整域均返回原理想中的 $1$；没有未返回域。证明包括原投影重数和原局部环的厚度。

这只关闭一个明确原分支。三邻、四邻分支、unit211、其它 R150 情形及 Hilbert ISP 主问题仍未解决。

## 1. 与此前完整分解的衔接

原五个物理点为四个活动点 $A,B,C,D$ 和零单点 $w$；活动权非零，和为一。恰有两个零点邻边时，可依标签置

$$
K(w,A)=U\ne0,\quad K(w,B)=V\ne0,\quad
K(w,C)=K(w,D)=0.
$$

[精确权分解](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)对两个真正零节点方程给出普通局部化理想等式

$$
(B_2,B_3)=(a+b,U-V)\cap(2a+2b-1,(U-V)^2).
\tag{1}
$$

[半权分支证明](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md)已经排除第二个完整因子，包括 $(U-V)^2$。因此只余

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\quad c+d=1,
\qquad U=V=g\ne0,
\tag{2}
$$

原零点平方系数 $m$ 在此恰为零。[邻边零面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)使 $s=K(A,B)$ 成为原单位。所有后续旧边界及其普通单位来源见[两参数四 mean / 四三次呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-three-mean-factors-and-two-parameter-four-original-cubics.md)。本文从该完整剩余图接续，不重新运行或重证这些边界。

该呈示保留 $\alpha=a^2$、$n=\delta^2$、$\delta=d-c$ 及所有平方根，且保持真正尺度 $\gamma=g/s$ 的关系

$$
\gamma^3=G(\nu,x),\qquad \gamma\text{ 为原单位}.
\tag{3}
$$

因此 $G$ 的分子只有在施加 (3) 的原图中才是单位。本文不在裸 mean 环里提前反演它。其它原物理五点、十一二次系数、十六最高系数、rank 与 essential-space 条件始终保留；由于其必要子理想已经为单位理想，无须将这些额外条件变为充分条件。

## 2. 固定七个同点原来源

设 $H_i$ 是真正原二次式在同一物理活动节点的归一化值，$\mathcal C_i$ 是独立第三普通节点矩的原偏导。沿用[四个真 H 值及十五偏导桥](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-four-true-H-node-values-and-all-fifteen-node-derivatives.md)，固定次序为

$$
\begin{aligned}
F_0&=(H_A-H_B)/a,&F_1&=(\mathcal C_A-\mathcal C_B)/a,\\
F_2&=H_A+H_B,&F_3&=H_C+H_D,\\
F_4&=\delta(H_C-H_D),&F_5&=(\mathcal C_C+\mathcal C_D)/\alpha^3,\\
F_6&=\delta(\mathcal C_C-\mathcal C_D)/\alpha^3.
\end{aligned}
\tag{4}
$$

原桥 $\mathcal B_i+3a_i\mathcal C_i=3H_i$ 和完整 mean 的普通来源保证 (4) 全为原必要方程。每个 $F_i=P_i/d_i$ 都使用本次短定义精确约分所得的真实分子、真实分母；分母的全部因子已在原图中支付。

为准确固定唯一结果式，记

$$
\begin{gathered}
A=2x+\nu+2,\quad B_0=2(\nu+2)x+(\nu-2)^2,\quad B=(\nu+2)B_0,\\
\Omega=x+\nu+1,\quad V=(\nu+4)x+(\nu+2)^2,\quad D=\nu B-AxV,\\
M_0=3\nu B+4\nu Ax-2Ax\Omega(\nu+2),\\
X_0=\nu(\nu-2)+2x(\Omega+\nu),\\
C_0=\nu^2(\nu-2)+\nu(2\nu+1)x-2x\Omega.
\end{gathered}
$$

两个普通九次式为

$$
\begin{aligned}
H_9={}&M_0^2-(5\nu B+4D)M_0+15\nu BD+8\nu AxD\\
&+\nu A(\nu-2)^2D+\nu Ax(\nu-2)M_0+ABX_0C_0,\\
C_9={}&-6M_0^2+24DM_0+2\nu BD-32D^2\\
&+3\nu ABX_0^2+\nu A(\nu-2)^2(\nu+4)D.
\end{aligned}
\tag{5}
$$

[首一 H 九次式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-original-H-degree-nine-parameter-curve.md)及[两个九次式的完整输入](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-two-original-nine-degree-curves-and-972-Gram-core-envelope.md)给

$$
H_9=16D^2F_0,\qquad C_9=32D^2F_1.
\tag{6}
$$

本次实际返回还在普通多项式环核实 $h=16D^2/d_0$、$c_*=32D^2/d_1$ 的精除及 $H_9=hP_0,C_9=c_*P_1$。两个 $x^6$ 首项分别为

$$
-32(\nu+2)(\nu+4),\qquad16(\nu-2)(3\nu^2+16\nu+28).
$$

只有第一首项是旧单位；第二首项的零面没有删除。

## 3. 一个准确结果式和第一伴随列

定义 $12\times12$ 矩阵 $\mathcal S$：坐标行为 $x^0,\ldots,x^{11}$，列依次为

$$
H_9,xH_9,\ldots,x^5H_9,\quad C_9,xC_9,\ldots,x^5C_9.
$$

唯一结果式为 $R(\nu)=\det\mathcal S$。本次带精除回乘的增广 Bareiss 运算完整返回

$$
\mathcal S\operatorname{adj}(\mathcal S)e_0=R e_0.
\tag{7}
$$

第一伴随列全部十二坐标的 $\nu$ 度为

$$
61,60,59,58,57,56,61,60,59,58,57,55.
$$

将前六和后六坐标分别组为 $A_H(\nu,x),A_C(\nu,x)$，得到普通身份

$$
R=A_HH_9+A_CC_9=(A_Hh)P_0+(A_Cc_*)P_1.
\tag{8}
$$

同时实际返回乘各原 $d_i$ 后的七原有理式身份。因此在保留全部旧单位的原参数环中，记 $I=(F_0,\ldots,F_6)$，有 $R\in I$。

实际 $R$ 的度为 $66$，有 $47$ 个非零项，首系数为 $4947802324992$。完整有理不可约因式分解及原重数如下；五因子已实际乘回原 $R$。

| 因子 | 次数 | 原重数 | 完整终端 |
|---|---:|---:|---|
| $\nu$ | 1 | 20 | 字面旧单位 $\nu$ |
| $\nu-2$ | 1 | 9 | 字面旧单位 $\nu-2$ |
| $\nu+2$ | 1 | 10 | 字面旧单位 $\nu+2$ |
| $L(\nu)$ | 1 | 2 | 普通七原加 $L$ 返回 $1$ |
| $F_{25}(\nu)$ | 25 | 1 | 普通七原加 $F_{25}$ 返回 $1$ |

这里 $L$ 准确定义为 (5)–(7) 所定结果式中除前三者外的唯一首一线性因子，$F_{25}$ 为唯一首一二十五次因子。因此

$$
R=4947802324992\,\nu^{20}(\nu-2)^9(\nu+2)^{10}L^2F_{25}.
\tag{9}
$$

定义没有选择一个数值近似根。系数全部由已刊短定义和固定矩阵确定；不为转录未打印系数而重跑已完成的运算。精确系数协议身份如下：

| 对象 | SHA-256 |
|---|---|
| $R$ | `77d71bdccf8c6a9ca432415e9a69e4a3208d1a068d2b94c97b918aba985e7dd5` |
| 首一 $R$ | `0a24781b8f007c9f77d5f51d630a650b4ac547d83e131208c46b5597c6a0b8ce` |
| $L$ | `63a0a2469b02f3eb24e42f6a6a8eb262810b63234404022f6a8cfdcc74b8a2ca` |
| $F_{25}$ | `346063317a5d094bce98353d3c4303814da6cba2c5ce58ecc4cae9166a245f07` |

这些是确定性精确运算的对象身份，不能单独代替普通来源 (7)–(8) 及下一节的回返。

## 4. 全部数域、全部六次根和真实末端身份

对每个首一不可约因子 $\phi_j$，本次都保留整个 $K_j=\mathbb Q[\nu]/(\phi_j)$，没有选择一个复嵌入。

前三个域中，所列字面旧单位作为整个 $K_j[x]$ 多项式恒零。源码直接返回其在 $\mathbb Q[\nu,x]$ 中的 $\phi_j$ 倍数身份，而不是根据一个 $x$ 根筛除该域。

其余两个域中，$H_9$ 的六次头非零，故 $H_9$ 首一化给完整六次环境。所有六个根连同重数保留。固定 (4) 次序的实际 Euclid gcd 度依次为：

| 完整域 | 依次投入的原式 | gcd 度 |
|---|---|---|
| $\mathbb Q[\nu]/(L)$ | $F_0,F_1,F_2,F_3,F_4,F_5$ | $6,1,1,1,1,0$ |
| $\mathbb Q[\nu]/(F_{25})$ | $F_0,F_1,F_2$ | $6,1,0$ |

达到 $1$ 后其余标签为零，这是原先固定的成功停止规则。没有更换原式次序、目标、算法或预算。两域均不需要输入中允许的旧单位乘积六次幂目标；实际 support-primary 除法次数为零。

每一步携带全部七个原分子标签，所有除法乘回。每一域的最终目标 $T_j$ 在全环直接取字面旧单位或 $1$，而非其模 $\phi_j$ 的任意代表。本次五个域全部实际完成

$$
T_j=\sum_{i=0}^6 b_{ji}P_i+Q_j\phi_j
\quad\text{in }\mathbb Q[\nu,x].
\tag{10}
$$

$Q_j$ 是全环中对 $T_j-\sum_i b_{ji}P_i$ 的实际精除结果。随后全部 $5\times7=35$ 个真实原分母逐个乘回，实际完成

$$
T_j=\sum_{i=0}^6(b_{ji}d_i)F_i+Q_j\phi_j.
\tag{11}
$$

域内的系数逆由扩张域 Euclid 及回乘得到；没有把未知 $x$ 多项式、某个投影 norm 或第二六次首项添为原单位。(10)–(11) 的全环身份也覆盖这些多项式的零面。

## 5. 回到原重数和全部厚度

这是普通理想论证，并不要求原商约化。由 (11)，在原商 $A/I$ 中

$$
T_j=Q_j\phi_j.
$$

每个 $T_j$ 是已付原单位或 $1$，故每个 $\phi_j$ 都是单位，其逆准确为 $Q_j/T_j$。另一方面，(8) 给 $R=0$，而 (9) 是这些单位的乘积，矛盾。

显式保留原重数 $m_j=(20,9,10,2,1)$ 也可写成

$$
\prod_jT_j^{m_j}
\equiv\left(\prod_jQ_j^{m_j}\right)\frac{R}{4947802324992}
\equiv0\pmod I.
\tag{12}
$$

左端是旧单位。因此 $I=(1)$。式 (12) 只用有限次普通乘法和 (8)、(11)，给出完整全局提升。未声称机器展开或打印了这个可能很大的乘积乘子；实际机器终端是五份 (10)、(11)，全局结论是本节的完整普通证明。

通过此前四 mean 双向呈示，所有新坐标和逆都返回原图。两平方关系、(3) 的三次尺度、完整真实物理条件以及任意非约化系数环均不能使单位理想重新产生解。结合 (1) 及已闭边界，整个零点 degree2 分支为空。

## 6. 唯一实际运行身份

完整输入及源在提交 `641acf159252d644fdfc158507144772e929c40f` 中先行登记：

- [七原短定义源](../notes/2026-11-29-unit1111-zero-degree-two-H9-C9-seven-original-QQ-field-first-8542.py)：21218 B，SHA-256 `07fde4b37d9e882067805498b50a70aaeac275fa546d199e9bb414fcb4f2bec1`。
- [完整输入与普通返回规则](../notes/2026-11-29-unit1111-zero-degree-two-H9-C9-seven-original-QQ-field-first-8542-input.md)：16547 B，SHA-256 `5a8e55695e268f4fa2fbb612ecafb4aba0d54518483a6e92e11d3aacea30bc2d`。
- [一次外驱](../notes/2026-11-29-unit1111-H9C9-first-driver-8542.py)：5071 B，SHA-256 `d034c9c254a81857c05b321edce16f7ff9a7887d5042fca786b8317ef6adcf3a`。
- [实际运行回执](../notes/ISP-8542-20261129-H9C9-3505-first-execution.json)。

实际 invocation 为 `ISP-8542-20261129-H9C9-3505-first`，只运行一次。Python 3.12.14、python-flint 0.9.0，原预算 120 秒 / 1 GiB，外部 135 秒。

开始 `2026-11-29T13:10:37.763176+00:00`，结束 `2026-11-29T13:10:39.595410+00:00`；实际耗时 `1.8309360949933762` 秒，退出码 0，峰值 RSS 33376 KiB，未触外部超时。

stdout 为 45481 B、20 条完整 JSON 记录，SHA-256 `a66e7f02bfaf5aa3d852967c116931cd29d1659c65dab01b184dc52a37a804c1`；stderr 为 0 B。最终记录明确 `paidForbidden=[0,1,2]`、`closed=[3,4]`、`retained=[]`。

实际累计包括 584 次 Bareiss 精除、十二个第一伴随坐标、五份普通七原加因子末端、35 份实际分母回返。完整临时输出、系数 profile 和可再生数据不入库；以上脚本、输入、运行身份、输出哈希及本证明记录实际所得范围。没有重跑已完成源，也没有续接任何旧 unit211 冻结尾。

## 7. 后续范围

结合此前零点孤立情形及整个零叶排除，当前四约化单位活动点模型中的零单点只可能有三个或四个 Gram 邻点。三邻图的 $m=0$ 与 $m\ne0$ 情形及四邻图仍按原 open 条目继续；三邻非零 $m$ 的已闭碰撞、相对缺边和其它来源保留。

本次没有完成整个 $1^4$ 模型、unit211、R150 或普通 Hilbert 空间 ISP。它完成的是明确的整个 degree2 原分支，随后继续其余原分支。
