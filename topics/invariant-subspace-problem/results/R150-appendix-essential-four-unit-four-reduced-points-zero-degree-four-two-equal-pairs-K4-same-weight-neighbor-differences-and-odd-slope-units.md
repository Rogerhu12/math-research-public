# R150：两对等权真实 K4 的两组同权邻值差与原奇斜率付款

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**当前范围更新（2026-11-29）：** [R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-entire-two-equal-pairs-original-weighted-node-unit-exclusion.md](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-entire-two-equal-pairs-original-weighted-node-unit-exclusion.md) 已用完整原加权节点普通单位恒等式排空整个两等对真实原图。本篇保留准确子系统的定义、运输和条件结构；下文关于七式未作计算或子系统仍待判断的文字仅描述其自身，不再构成对完整原图的待算请求。没有启动该七式的数学执行。

**状态：完整纯证明；没有数学程序执行。** 这是[两对等权 K4 完整节点与七纯参数模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-K4-complete-nodes-and-seven-original-two-parameter-model.md)的独立附页，不覆盖该稿原字节。新增结论是两个真实同权邻值差 $U_A-U_B$、$U_C-U_D$ 及七式中的两个原奇斜率 $r_+,r_-$ 为当前完整原商单位。它不支付四个邻值的其它差，也不支付 $p_1,n_1,s_\pm$ 各自的头。

## 1. 原范围与明确节点系数

本篇始终保持四邻、$m\ne0$、权 $(a,a,b,b)$、$a+b=1/2$、$d=a-b$、已闭边界后的真实 $X=Y$、全部六活动边非零图。原 $R,L,T,G_{AB}$ 和 $a,b,d,m,U_i$ 均为已付单位。置
$$
\chi=G_{AB}/R,\qquad l=L/R,\qquad t=T/R,\qquad
c=\frac{abR^3}{64d^2}.
\tag{1}
$$
原完整表为
$$
\begin{aligned}
P_A&=2c(p_0+p_1l),&P_B&=2c(p_0-p_1l),\\
N_A&=c(n_0+n_1l),&N_B&=c(n_0-n_1l),
\end{aligned}
\tag{2}
$$
另一权块准确由 $d\mapsto-d,l\mapsto t$ 恢复。所需两个实际奇系数是
$$
p_1=4\{(2d+3)\chi^2+d(3-20d-4d^2)\chi-4d^3(3+2d)\},
$$
$$
n_1=8\{(1+2d)\chi^2+d(1-6d-8d^2)\chi-4d^3(1+2d)\}.
\tag{3}
$$
(2) 的原 mean 普通误差与完整 N/P 来源均保留，不能把本篇运算移到任意四个数值的抽象模型。

## 2. 一个纯系数普通单位证书

直接按 $\chi^2,\chi,1$ 三个系数展开 (3)，恰有
$$
\boxed{(3+2d)n_1-2(1+2d)p_1
=-16d^2(1-2d)^2\chi.}
\tag{4}
$$
例如两边的二次与常数系数准确相消；一次系数为
$$
8d\{(3+2d)(1-6d-8d^2)
-(1+2d)(3-20d-4d^2)\}
=-16d^2(1-2d)^2.
$$
因此没有反演 $3+2d,p_1,n_1$ 的任何一个。

将 (4) 乘 $2cl$，用 $1-2d=4b$，得到真实节点的准确组合
$$
\boxed{
(3+2d)(N_A-N_B)-(1+2d)(P_A-P_B)
=-8ab^3RLG_{AB}.
}
\tag{5}
$$
右端是明确已付原单位，而不是某个未知系数的范数。在完整原坐标中，(5) 的差就是原节点表的已给 mean 标签；本篇没有添加额外参数偏导或重做旧投影。

## 3. 原 H/C 差迫真正邻值差单位

记
$$
\mathcal C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2.
$$
下列两式是未取商的普通分解：
$$
\begin{aligned}
N_A-N_B&=H_A-H_B-m(U_A-U_B)(U_A+U_B),\\
P_A-P_B&=\mathcal C_A-\mathcal C_B
 -(U_A-U_B)(U_A^2+U_AU_B+U_B^2).
\end{aligned}
$$
设
$$
B_{AB}=(1+2d)(U_A^2+U_AU_B+U_B^2)
 -(3+2d)m(U_A+U_B).
\tag{6}
$$
代回 (5) 得
$$
\boxed{
\begin{aligned}
-8ab^3RLG_{AB}={}&
(3+2d)(H_A-H_B)
-(1+2d)(\mathcal C_A-\mathcal C_B)\\
&+(U_A-U_B)B_{AB}.
\end{aligned}}
\tag{7}
$$
加上 (5) 的原 mean 误差，(7) 就是完整普通原来源。因此在同一原商中
$$
(U_A-U_B)B_{AB}=-8ab^3RLG_{AB}\in A^\times.
\tag{8}
$$
于是 $U_A-U_B$ 与 $B_{AB}$ **分别**为单位；例如前者的逆准确为
$-B_{AB}/(8ab^3RLG_{AB})$。

交换两个同权块，得到
$$
\boxed{
\begin{aligned}
-8ba^3RTG_{AB}={}&
(3-2d)(H_C-H_D)
-(1-2d)(\mathcal C_C-\mathcal C_D)\\
&+(U_C-U_D)B_{CD},
\end{aligned}}
\tag{9}
$$
其中
$$
B_{CD}=(1-2d)(U_C^2+U_CU_D+U_D^2)
 -(3-2d)m(U_C+U_D).
\tag{10}
$$
故 $U_C-U_D$ 与 $B_{CD}$ 也为原商单位。以上乘积付款保完整非约化厚度，不是仅证明几何纤维上的两个数不同。

## 4. 七纯参数模型中的两个实际奇斜率

沿用该模型的完整二次环境
$$
v_A=P_A/(2N_A)=s_++r_+l,\quad
v_B=s_+-r_+l,
$$
$$
v_C=s_-+r_-t,\quad v_D=s_--r_-t.
\tag{11}
$$
它们的分母只有已付真实 $N_A N_B,N_C N_D$；没有预设 $r_\pm$ 非零。

令
$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i.
$$
原普通运输给
$$
U_i-2mv_i=Z_i/N_i.
$$
所以准确有
$$
\boxed{
U_A-U_B=4mlr_++Z_A/N_A-Z_B/N_B,
}
$$
$$
\boxed{
U_C-U_D=4mtr_-+Z_C/N_C-Z_D/N_D.
}
\tag{12}
$$
由 §3 以及旧 $m,l,t$ 单位，$r_+,r_-$ 成为当前完整原商单位。它们不是因为某个固定根上取值非零而付，也不由裸参数范数自动付款。将来若把其分子加入已付支持，必须一同保 (7)、(9)、(12) 的这些原标签。

仍未支付 $U_A-U_C$、$U_A-U_D$、$U_B-U_C$、$U_B-U_D$。式 (7) 只给 $U_A-U_B$ 与所列二次括号的乘积为单位，不推 $U_A+U_B$ 或 $p_1,n_1$ 为单位；这些未知零面继续保留。

本篇只新增普通原单位证书 (7)、(9)、(12)，没有改变七式模型或任何已冻结源的目标、顺序、预算；没有数学程序运行。
