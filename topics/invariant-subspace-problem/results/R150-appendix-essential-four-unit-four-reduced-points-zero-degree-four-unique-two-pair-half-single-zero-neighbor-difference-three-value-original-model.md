# R150：唯一 2+2 单同块零差面的实际三邻值坐标与完整普通二次恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：纯证明，数学程序零次；本篇不继续 3897 的任何未返回计算。

## 1. 原图与本篇的增量

采用已刊七值原模型

R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-single-zero-neighbor-difference-seven-low-original-values.md，

其最终全文 blob 为 240e8ef95fda89eaa9a1f0c257c7a9c074febfd8，已于 3905 刊入 main 58a6e658523cca852ac7428039ffed1ae2345850。

范围仍是完整唯一 2+2 四邻物理图新增的准确闭面

$$
\xi=0,\qquad U_A-U_B=0.
\tag{1}
$$

M 与图的缩放单位已付，故两式等价。没有假设另一同块差先为全图单位；是在本闭面由已刊全局单位
$A\xi^2-By^2$ 得到 y 单位。旧 3830 的等块内边分量不用于本证明。

权、实际零点四值以及原节点仍是

$$
a+b=c+d=\frac12,\quad A=ab,\quad B=cd,\quad
h=b-a,\quad k=d-c,\quad q=k^2=\frac14-4B,
$$

$$
v=\frac{u}{2M},\qquad
p_i=P(G_{i\bullet}),\quad n_i=N(G_{i\bullet}),\quad
T_N=\tau n_i.
\tag{2}
$$

四个物理支持点 A、B、C、D 始终保留。即使 vA=vB，也不能把这两个不同的原曲线点合成一个支持点，或套用三邻、unit211 的结论。

本篇只进一步把七值模型中已经由原 H 平均恢复的零点坐标换成一个实际邻值 x。全部普通误差、C/D 两个根、原三次尺度以及七值的非约化厚度均保留。

## 2. 原三矩与 H 的准确输入

为保定义误差，暂用独立 M，置

$$
J_0=\tau u-M,\quad
H_i=n_i+Mu_i^2,\quad C_i=p_i+u_i^3,
$$

$$
E_w=\tau u^2-2M^2,\quad
P_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3,\quad N_w=N(u).
\tag{3}
$$

已刊原恒等式为

$$
q_M=M^3+\frac{T_N}{2}=\frac{\tau H-ME_w}{2},
$$

$$
E_{\rm tr}:=\tau p_i-2T_N
=\tau C-2\tau H-2P_w-ME_w.
\tag{4}
$$

特别，本篇不把原 $E_w=\tau u^2-2(\tau u)^2$ 的定义误差删掉：独立 M 版本与该真定义相差
$2J_0(\tau u+M)$。施 $J_0$ 后两者相同；在未施定义商的普通来源中保该倍数。

在 (1) 面，原 Pw、第二矩给

$$
L_P=3\mu_0-ky,\quad J=1+2B,\quad q_y=Jy^2-9,
$$

$$
q_y=36Q_0-4L_P(3\mu_0+ky),
$$

$$
Q_0=\frac{E_w}{4M^2}
-\frac{J_0}{2M}\left(\lambda_0+\frac12\right),\qquad
-By^2L_P=\frac{P_w+J_0\mathcal J_P}{2M^3}.
\tag{5}
$$

其中 $\mathcal J_P$ 是已刊的完整定义误差。$Jy^2/9=1+q_y/9$ 在本面支付 J；没有把 J 当作全图旧权单位。

令

$$
\omega=ky,\qquad Q_\omega=J\omega^2-9q=k^2q_y.
\tag{6}
$$

沿 $J_0=L_P=0$ 的同点四值为

$$
v_A=v_B=\frac12+\frac{\omega}{3},\quad
v_C=\frac12+\frac{\omega}{6}+\frac{\omega}{4k},\quad
v_D=\frac12+\frac{\omega}{6}-\frac{\omega}{4k}.
\tag{7}
$$

每次施 $J_0,L_P$ 的差均有 (5) 给出的普通原乘子；没有新增任意参数偏导条件。

## 3. 实际邻值 x 与未取 Qω 商的四条恒等式

定义真正的同点邻值

$$
x:=v_A=v_B=\frac12+\frac{\omega}{3},\qquad
\Delta_x:=4x^2-4x+9=8+\frac{4\omega^2}{9}.
\tag{8}
$$

只用 $q=1/4-4B$、$J=1+2B$ 和 $y=\omega/k$，未施 $Q_\omega$ 即有

$$
\boxed{
y^2-\Delta_x=\frac{8Q_\omega}{9q},
}
$$

$$
\boxed{
B\Delta_x-2x(1-x)=\frac{2Q_\omega}{9},
}
$$

$$
\boxed{
J\Delta_x-9=\frac{4Q_\omega}{9},
}
$$

$$
\boxed{
4q\Delta_x-9(2x-1)^2=-\frac{32Q_\omega}{9}.
}
\tag{9}
$$

例如第二式的左端直接等于
$8B-1/2+(4B+2)\omega^2/9=2Q_\omega/9$；
因此其尺度与原第二矩相连，而不是只在约化点集上成立。

由 (5)–(6)，(9) 的每个误差都是完整原 $J_0,E_w,P_w$ 的普通组合，所有分母 q、M、B、y 均为已声明单位。特别没有用一个未知首项或参数范数来替代原付款。

在完整原商中，(9) 得

$$
\Delta_x=y^2=\frac9J,\quad
B=\frac{2x(1-x)}{\Delta_x},\quad
q=\frac{9(2x-1)^2}{4\Delta_x}.
\tag{10}
$$

其中 x 是原 $U_A/(2M)$，所以为单位；由 B 和 $\Delta_x$ 单位，$1-x$ 也为单位。又 $\omega=ky$ 单位，故 $2x-1=2\omega/3$ 为单位。准确支付的是

$$
x,\quad x-1,\quad 2x-1,\quad \Delta_x
\quad\text{在本闭面内的单位性。}
\tag{11}
$$

不把 (11) 外推到没有施 (1) 的一般图。

## 4. 完整 C/D 二次与全部差单位的本面来源

由 (7)–(8)，未取 $Q_\omega$ 商即有

$$
v_C+v_D=x+\frac12,
$$

$$
v_Cv_D-\frac{x-1}{2}=-\frac{Q_\omega}{18q},
$$

$$
\boxed{
(x-v_C)(x-v_D)=-\frac12-\frac{Q_\omega}{18q},
}
$$

$$
(v_C-v_D)^2=\frac{\Delta_x}{4}+\frac{2Q_\omega}{9q}.
\tag{12}
$$

所以在原商中，C/D 两个实际邻值是完整首一二次

$$
\boxed{
F_x(Z)=Z^2-\left(x+\frac12\right)Z+\frac{x-1}{2}
}
\tag{13}
$$

的两根，判别式为 $\Delta_x/4$。因为 $\Delta_x$ 已付，该二次是无分歧二次环境；全部两个根及任意系数环上的非约化部分一起保留。

更明确地，令 y 保持原有标签方向，则

$$
v_C=\frac{2x+1+y}{4},\qquad
v_D=\frac{2x+1-y}{4},\qquad y^2=\Delta_x.
\tag{14}
$$

(12) 给普通原单位证书

$$
(x-v_C)(x-v_D)=-\frac12,\qquad
v_C-v_D=\frac y2.
\tag{15}
$$

因此 x、vC、vD 是三个位值两两不同的邻值。两个乘积的右端都已付，故这里每一差因子确实为单位；这不是借用范围仅为旧 U0 的同块差稿。A/B 的差依然准确为零。

同时 $v_Cv_D=(x-1)/2$ 是单位，完整保留四邻条件。没有挑选一个 C/D 根，亦没有把原四点的秩、极式或节点梯度缩成三点模型。

## 5. 权的同点恢复及双向二次环境

由 $\tau v=1/2$ 和 $c+d=1/2$，

$$
c(v_C-v_D)=\frac{1-x-v_D}{2},\qquad
d(v_C-v_D)=\frac{v_C+x-1}{2}.
\tag{16}
$$

因此同点权准确恢复为

$$
c=\frac{1-x-v_D}{2(v_C-v_D)},\qquad
d=\frac{v_C+x-1}{2(v_C-v_D)}.
\tag{17}
$$

结合 (14)，

$$
\boxed{
k=d-c=\frac{3(2x-1)}{2y},\qquad
c=\frac14-\frac k2,\quad d=\frac14+\frac k2.
}
\tag{18}
$$

这些分母仅 y 与常数。直接乘回得到

$$
cd=\frac1{16}-\frac{k^2}{4}
=\frac{2x(1-x)}{\Delta_x}=B,\qquad
1+2B=\frac9{\Delta_x}.
\tag{19}
$$

反向构造也完整：先把 B、J 按 (10) 换成 x 的显示有理函数，保 A/B 第一块权以及其余原 Gram/物理坐标；这里“第一块权”指 a、b，不是把乘积 B 当作另一个自由参数。以所得坐标环为 $R_x$，在 (11) 的局部化上取首一环境

$$
R_x[y]/(y^2-\Delta_x),
\tag{20}
$$

按 (14)、(18) 恢复 C/D 值和权，再保原 A/B 权、真实 Gram 及所有其他原条件。则 (13)、$\tau v=1/2$、$\tau v^2=\tau v^3=1/2$ 和 (5)–(7) 的零点三矩都恢复。后一断言也可直接由已刊精确矩

$$
\tau v^2-\frac12=\frac{Q_\omega}{36q},\qquad
\tau v^3-\frac12=\frac{Q_\omega}{24q}
\tag{21}
$$

和 (9) 得到。

由原坐标到 (20) 再返回，x 与 y 未变；由 (20) 到原坐标再取 x、y 同样逐项不变。故这是带标签的完整双向恢复。交换 $y\mapsto-y$、$k\mapsto-k$ 时仅交换 C/D 两个真实标签及其权，保持所有原方程。

(20) 在尚未施其他原条件时是首一的自由二元环境。其余原单位像必须按显示替换保留；如某一像仍含 y，随后在整个二次环境内局部化，不把其未知范数放进 $R_x$ 当作单位。加入这些局部化和完整原节点/Gram/物理条件之后，不宣称商仍自由，也不宣称整个权参数商已有限。原 $A,B-A,h$ 等像并不都由一个 x 自动决定。

## 6. 原 H 的单位线性恢复把 x 固定在同一个点

沿已刊七值模型，置

$$
n_0=\frac{n_A+n_B}{2},\quad p_0=\frac{p_A+p_B}{2},\quad
Z=Jn_0-(1-7B)T_N,
$$

$$
\Omega=\frac{3Z}{2JT_N},\qquad
F_Q=Z^2-4JqT_N^2.
\tag{22}
$$

完整 H 平均已经普通恢复 $\omega=\Omega$；其头 $-2T_N/3$ 是原单位。故本篇的实际坐标不是一个任意引入的新根，而是

$$
\boxed{
x_*=\frac12+\frac{\Omega}{3}
=\frac{Jn_0+9BT_N}{2JT_N}.
}
\tag{23}
$$

这里只反 J、TN，不反未知 $n_0$、$p_0$ 或某个 N 头。

已刊未取商身份

$$
Q_\omega(\Omega)=\frac{9F_Q}{4JT_N^2}
\tag{24}
$$

把 (9)、(12) 全部运输到同一个实际评价点。特别

$$
\boxed{
B\Delta_{x_*}-2x_*(1-x_*)=\frac{F_Q}{2JT_N^2},
}
$$

$$
\boxed{
J\Delta_{x_*}-9=\frac{F_Q}{JT_N^2},
}
$$

$$
(x_*-v_C(\Omega))(x_*-v_D(\Omega))
=-\frac12-\frac{F_Q}{8JqT_N^2}.
\tag{25}
$$

所以改用 x 并没有丢掉 $F_Q$ 的任何重根或幂零厚度。

另由完整原 H/P 节点，设
$\mathcal H_i=n_i-2T_Nv_i^2$、
$\mathcal C_i=p_i-4T_Nv_i^3$，则

$$
n_0-2T_Nx_*^2
=-\frac{F_Q}{2J^2T_N},
$$

$$
p_0-4T_Nx_*^3
=\frac{L_A}{J^2}
-\frac{1+x_*}{J^2T_N}F_Q,
$$

$$
p_0-2x_*n_0
=\frac{L_A}{J^2}-\frac{F_Q}{J^2T_N}.
\tag{26}
$$

最后一式由前两式普通相减；它保留准确的 $F_Q$ 倍，不能只因同点立方关系便在未取商时删去。

在七值原商中，(26) 恢复

$$
n_A=n_B=2T_Nx_*^2,\qquad
p_A=p_B=4T_Nx_*^3.
\tag{27}
$$

原 H/P 再由

$$
H_i=\mathcal H_i+4q_Mv_i^2,\qquad
C_i=\mathcal C_i+8q_Mv_i^3
\tag{28}
$$

逐一返回。全部首一三次 $q_M=M^3+T_N/2$ 仍保，不选尺度根。

## 7. 七个原低值的范围没有改变

继续保已刊固定七值

$$
F_Q,\quad L_A,\quad n_{1A},\quad p_{1A},\quad
L_{BN},\quad L_{BP},\quad L_N,
\tag{29}
$$

以及该稿给出的全部普通来源。特别 C/D 两 H/P 奇差、两加权均值和真 Nzero 均在同一个 $x_*$、同一对 (14) 上评价。

本篇没有以同 $m^3$ 的独立比值条件替代 (29)，没有只取二次范数，也没有添加固定 G 下的任意权导数。所有未使用的原 H/P 系数、物理极式、秩条件和旧单位像保持原范围。

准确新增结论是：在全局切向差单位已经付清的唯一 2+2 图的 $\xi=0$ 闭面，零点有且仅有上述三个不同的非零邻值；第二块权与两根由 x 的无分歧二次 (20) 双向恢复，原 H 平均又把 x 线性固定为 (23)。A/B 仍是两个原物理点。

这给后继七原值联合输入一个更低的实际同点表示，但尚未证明 (29) 的商为空。本篇没有运行任何结式、gcd、因式分解、样本或数学核验程序。
