# R150：真 P13/H8 的 D 尺度二次项消去——全误差两行一次模型与原共同尺度

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 原范围与本篇新增来源

本篇仍在原三邻 K4、u0、孤立零点分歧图，使用同一个真实原核、五点支撑、三邻值、四权、D 列以及共同尺度。完整来源为：

1. [真实 D 点的最高三 jet 与 H 双 jet](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-highest-three-jets-and-H-two-linear-jets.md)，blob df10df743b08b711d622238cf963dc732bc32386；
2. 《真实 D 边的三次极化消去——四个无 D 尺度的同 theta 原系数》，完整正文 blob ebfddbdb441d2e12c5363a3c73184b809783af1e；
3. [完整27物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，blob 2260f9a068dbe59acc14247c4a307fb033a342a9；
4. 倒数 y 的完整首一十次/27呈示，blob 106da07984a9919a1e7bda2f5eb186fb9520437d。

前稿已给 P13 的 D 尺度一次行。本篇新增完整 H8，证明其 D 尺度二次项可以用同点 P13 普通消去。更准确地，真正的两个原系数经一个单位对角三角变换，成为同一 D 尺度的两条一次行，保原非邻误差及均值定义误差。

这两条系数没有进入已冻结四原源 P15/P14/H10/H9 的 S960 FIRST。本文不修改那次输入、顺序、目标或预算，不执行任何数学程序。下面的行列式只给必要条件，不声称非零或分支排除；两条原行及全部零头继续保留。

## 2. 同点原矩阵和最高三行

记真实形状尺度为 $\delta=\delta_{\rm sc}$，共同尺度为 $\lambda=\lambda_{\rm sc}$，四权为 $(a_A,a_B,a_C,d)$，总迹 $\tau1=1$。令 $e=e_D$，故 $\tau e=d$。

同一点的真实形状 Gram 准确分解为

$$
M=M^\triangle+\delta M^*,\qquad
M^*=p e^{\mathsf T}+e p^{\mathsf T}.
\tag{1}
$$

$M^\triangle$ 只有真实三邻块，D 行列为零。这里的 $p$ 不是任意新增参数：它恰是完整四极式 $Q(t)$ 的最高行，

$$
\begin{aligned}
p&=[t^5]Q=(v_Ak_A,v_Bk_B,v_Ck_C,0),\\
q&=[t^4]Q=(v_Al_A,v_Bl_B,v_Cl_C,0),\\
r&=(v_Am_A,v_Bm_B,v_Cm_C,0),\\
[t^3]Q&=r+\delta c_3e .
\end{aligned}
\tag{2}
$$

$k_i,l_i,m_i$ 分别为同一原 $f_i$ 的次数5、4、3系数，$c_3=[t^3]f_D$。原曲线的自极给 $[t^5]f_D=[t^4]f_D=0$，故(2)在完整原帧中成立。原 D 边 $M^*_{iD}=v_ik_i$ 也来自同一个原 $K$，因此(1)和(2)不是自由 Gram 假设。

本篇不反 $c_3$，也不假设它在任一位置分量非零。

原三次和完整二次函数为

$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
\tag{3}
$$

$$
N_M(X)=\frac12\tau((d_M-F_M)X^2)
-\tau X\,\tau(d_MX)+F_M(\tau X)^2
+\frac14\tau(XD_MX),
\tag{4}
$$

其中 $D_M=M\operatorname{diag}(a_A,a_B,a_C,d)$、$d_M=D_M1$、$F_M=\tau d_M/2$。矩阵末项全部保留。

用 $P_3$ 表示(3)的对称三线性极化，用

$$
N_{M,B}(X,Y)=\frac{N_M(X+Y)-N_M(X)-N_M(Y)}2
$$

表示半极化，避免把它和未除2的极化记号混用。

## 3. 三个需要的原极化恒等式

置

$$
\mu=\tau p,\qquad
J_p=2\mu^2-\tau p^2,\qquad
L_p=2F_\triangle\mu-\tau(d_\triangle p).
\tag{5}
$$

因为 $p_D=0$，三次极化直接给

$$
\boxed{P_3(p,p,e)=\frac d2J_p.}
\tag{6}
$$

对 $M^\triangle$，有 $d_{\triangle,D}=0$、$D_\triangle e=0$。代入完整(4)的半极化，得到

$$
\boxed{2N_{\triangle,B}(p,e)=dL_p.}
\tag{7}
$$

此式保 $F_\triangle$ 的完整真实值，未施任何 mean 或节点方程。

对 $M^*$，原矩阵作用准确是

$$
d_*=dp+\mu e,\qquad F_*=d\mu,\qquad
D_*e=dp.
$$

因此(4)逐项给

$$
\begin{aligned}
N_{*,B}(p,e)
&=-\frac{d\mu^2}{2}-\frac{d^2\tau p^2}{2}
+d^2\mu^2+\frac{d\tau p^2}{4}\\
&=\frac{d(d-\tfrac12)}2J_p,
\end{aligned}
$$

即

$$
\boxed{2N_{*,B}(p,e)=d(d-\tfrac12)J_p.}
\tag{8}
$$

另一方面，对 D 坐标为零的两个向量，前稿完整极化身份给

$$
N_{*,B}(p,r)=dP_3(p,p,r),\qquad
N_*(q)=dP_3(p,q,q).
\tag{9}
$$

(6)–(9)都是普通多项式恒等式，没有除新系数或只保约化点。

## 4. 完整 P13/H8 形状系数

为避免和原权、底环混用，记

$$
\mathcal A=P_3(p,p,r),\qquad
\mathcal B=P_3(p,q,q),\qquad
n_8=2N_{\triangle,B}(p,r)+N_\triangle(q),
$$

以及

$$
\beta_*=dc_3J_p,\qquad
\mathcal C=\mathcal A+(1-d)\mathcal B+dc_3L_p.
\tag{10}
$$

由三次中 $5+5+3$、$5+4+4$ 两类指数，完整形状系数为

$$
\boxed{
p_{13}:=[t^{13}]P(Q)
=3(\mathcal A+\mathcal B)+\frac32\beta_*\delta.
}
\tag{11}
$$

由二次中 $5+3$、$4+4$，再用 $N$ 对原矩阵的一次性，(7)–(9)逐项给

$$
\boxed{
n_8^{\rm full}:=[t^8]N_M(Q)
=n_8+d\delta(2\mathcal A+\mathcal B+c_3L_p)
+(d-\tfrac12)\beta_*\delta^2.
}
\tag{12}
$$

特别，最后一项来自真正的 D 交叉块和 $Q_D$；它不能从“最高两行 D 坐标为零”被省略。

现在取

$$
\alpha_*=\frac{2d-1}{3}.
$$

将(11)乘 $\alpha_*\delta$ 从(12)减去，二次项恰消：

$$
\boxed{
Z_8:=n_8^{\rm full}-\alpha_*\delta p_{13}
=n_8+\delta\mathcal C.
}
\tag{13}
$$

这里唯一常数除法是3。没有反 $2d-1$、$1-d$、$J_p$、$c_3$ 或 $\mathcal C$。

形状系数理想有精确三角替换

$$
\langle p_{13},n_8^{\rm full}\rangle
=\langle p_{13},Z_8\rangle.
\tag{14}
$$

这句话只讨论显示的两个形状函数；它**不**声称 $p_{13}$、$n_8^{\rm full}$ 自身在原图中为零。下一节把完整原 $R_0^3,R_0^2$ 项接回。

## 5. 真原两行与全部非邻、均值定义误差

写

$$
R_0(t)=\epsilon_0t^5+r_4t^4+r_3t^3+\cdots,
$$

并保准确原均值定义

$$
M_1=\tau_\triangle v-\frac12,\qquad
\epsilon_m=M_1+d\delta\epsilon_0.
\tag{15}
$$

真实27系数的归一多项式是

$$
\widehat F_P=\lambda^3P(Q)+R_0^3,\qquad
\widehat F_H=2\lambda^3N_M(Q)+(1+2\epsilon_m)R_0^2.
\tag{16}
$$

记

$$
R_{P,13}=3\epsilon_0^2r_3+3\epsilon_0r_4^2,\qquad
R_{H,8}=r_4^2+2\epsilon_0r_3.
\tag{17}
$$

所以

$$
\begin{aligned}
[\widehat F_P]_{13}
&=\lambda^3p_{13}+R_{P,13},\\
[\widehat F_H]_8
&=2\lambda^3n_8^{\rm full}+(1+2\epsilon_m)R_{H,8}.
\end{aligned}
\tag{18}
$$

$r_4^2$ 没有 $\epsilon_0$ 因子，绝不能并入非邻误差后删除。

真正普通三角变换定义

$$
\mathcal H_8=[\widehat F_H]_8
-2\alpha_*\delta[\widehat F_P]_{13}.
$$

由(13)、(15)、(18)，有完整未取商身份

$$
\boxed{
\begin{aligned}
\mathcal H_8={}&
2\lambda^3n_8+(1+2M_1)R_{H,8}\\
&+\delta\bigl[
2\lambda^3\mathcal C+2d\epsilon_0R_{H,8}
-2\alpha_*R_{P,13}\bigr].
\end{aligned}}
\tag{19}
$$

因此这两条**真正原系数**同为 $\delta$ 一次式。置

$$
\begin{aligned}
A_0&=3\lambda^3(\mathcal A+\mathcal B)+R_{P,13},&
A_1&=\frac32\lambda^3\beta_*,\\
B_0&=2\lambda^3n_8+(1+2M_1)R_{H,8},&
B_1&=2\lambda^3\mathcal C+2d\epsilon_0R_{H,8}
                 -2\alpha_*R_{P,13},
\end{aligned}
$$

就有

$$
[\widehat F_P]_{13}=A_0+A_1\delta,\qquad
\mathcal H_8=B_0+B_1\delta.
\tag{20}
$$

(18)–(20)保 $\epsilon_0^2,\epsilon_0\epsilon_m$、$M_1$ 和全部 $r_4^2$；不先施均值商，也不添任何非原偏导。

## 6. 必要标量与完整零头面

不反任一头，直接有

$$
\boxed{
A_1B_0-B_1A_0
=A_1[\widehat F_H]_8
-\bigl(B_1+2\alpha_*\delta A_1\bigr)[\widehat F_P]_{13}.
}
\tag{21}
$$

它给一个不含 $\delta$ 的普通必要标量；注意 $A_i,B_i$ 仍含同一个共同三次尺度 $\lambda^3$。原两行的理想准确是

$$
\langle[\widehat F_P]_{13},[\widehat F_H]_8\rangle
=\langle A_0+A_1\delta,\ B_0+B_1\delta\rangle.
\tag{22}
$$

不能只保(21)而把(22)的两行丢掉。特别在 $A_1=B_1=0$ 整面，仍须保 $A_0=B_0=0$ 及其厚度。本篇不支付这个新头理想，不宣称(21)非零或单位。

一个更紧的形状标量是

$$
\Xi=2\mathcal C(\mathcal A+\mathcal B)-\beta_*n_8.
\tag{23}
$$

由(11)–(13)有完整身份

$$
\Xi=\frac23\mathcal C\,p_{13}-\beta_*Z_8.
$$

令 $W_*=2\mathcal C+(2d-1)\beta_*\delta$，回(18)得

$$
\boxed{
6\lambda^3\Xi
=2W_*\bigl([\widehat F_P]_{13}-R_{P,13}\bigr)
-3\beta_*\bigl([\widehat F_H]_8-(1+2\epsilon_m)R_{H,8}\bigr).
}
\tag{24}
$$

因此，在真实原方程及 $\epsilon_0=M_1=0$ 的商中，仅能推出

$$
\boxed{2\lambda^3\Xi=\beta_*r_4^2,}
\tag{25}
$$

不是 $\Xi=0$。这保真实共同尺度和原常数项。

## 7. 可选的共同尺度消去：保整个原节点来源

在同一个实际 A 节点，前稿已有普通评价

$$
P_A=P(M_{A,\bullet}),\qquad
E_A=\lambda^3P_A+v_A^3
=\frac{v_A^3}{\kappa_A^3}\widehat F_P(t_A).
\tag{26}
$$

这是全部原 P 系数的一个真实节点评价，非新增条件；本节只乘 $P_A$，不反它的新头。定义

$$
\Omega=2v_A^3\Xi+\beta_*P_A r_4^2.
\tag{27}
$$

置完整误差

$$
\begin{aligned}
\mathcal E
&=-2W_*R_{P,13}
+3\beta_*\bigl((1+2\epsilon_m)R_{H,8}-r_4^2\bigr)\\
&=\epsilon_0\bigl[-6W_*(\epsilon_0r_3+r_4^2)
             +6\beta_*r_3(1+2\epsilon_m)\bigr]
 +6\beta_*\epsilon_m r_4^2 .
\end{aligned}
\tag{28}
$$

(24)、(26)逐项给

$$
\boxed{
\Omega=
2\Xi E_A-\frac23P_AW_*[\widehat F_P]_{13}
+\beta_*P_A[\widehat F_H]_8-\frac13P_A\mathcal E .
}
\tag{29}
$$

这是不用反 $\lambda$、$P_A$ 或新头的普通来源。$\Omega$ 不含共同尺度 $\lambda$，但仍含真实 $\delta$，因为 $P_A$ 是完整四活动节点三次。它对 $\delta$ 至多三次；整个降头和幂零都保。若随后按既刊完整 Nw 恢复 $\delta$，必须接它的真实定义误差与实际旧分母，不把(27)先当作裸位置方程。

本篇不把这一步加入正在冻结的四源 FIRST，也没有形成新的数值目标。

## 8. 原恢复误差和同一个 y 环境

上述 identities 先对(1)–(2)的真实形状数据成立；回未恢复原坐标时，保前稿所有原定义差，包括真实 gammaD、Fi、E* 六坐标、非邻 $\epsilon_D$、邻值矩误差及共同尺度定义。

为明确 ordinary 运输，设各原分量 $U_j$ 与其恢复表达 $V_j$ 的已刊差为 $\Delta_j=U_j-V_j$。对已清全部旧分母的任一多项式 $F$，固定变量顺序，有字面恒等

$$
F(U)-F(V)=\sum_j\Delta_j\,
\frac{
F(V_1,\ldots,V_{j-1},U_j,\ldots,U_m)
-F(V_1,\ldots,V_j,U_{j+1},\ldots,U_m)}
{U_j-V_j}.
\tag{30}
$$

显示的除号是多项式有限差商，逐单项式为有限几何和，不要求 $\Delta_j$ 为单位。这一规则应用于(3)、(4)及(15)–(29)的全部系数，因而每个恢复误差有完整普通乘子；没有以“模恢复相等”省略交叉项。

同一个 reciprocal y 代换只使用旧 L 单位，四源首一 $q_y$ 及其原 P15标签仍按已刊正文保存。新两行或(21)、(29)代入同一 y 后，可以清实际原分母并作首一除法；每一条都有

$$
F_{\rm new}=Q_{\rm new}q_y+\operatorname{rem}_{q_y}F_{\rm new}.
$$

必须同时保 $Q_{\rm new}$，再经真 q_y 头及其全部匹配误差回原。这里没有实施该计算，也没有由同一环境推测新余式的秩、互素性或空性。

最后所有 t 系数仍经同一实际 Sym15 / Sym10 逆返回原齐次 P/H 系数，分母仅原帧分离因子幂。不能把当前 t 系数直接叫作未变基的原齐次系数。

## 9. 本篇完成和仍保留的范围

本篇完成的是(19)–(22)的完整原两行一次呈示，以及(24)、(29)的普通必要标量来源。其新增来源为真 P13/H8，准确保原 $R_0^2$ 的 $r_4^2$ 项和共同尺度。

全部 $c_3$、$J_p$、$\mathcal C$、$A_1$、$B_1$ 的零面及幂零仍保。没有得到新单位、位置排除或整个分歧图排除；没有改动已冻结 S960 FIRST，更没有重开3971或3988。
