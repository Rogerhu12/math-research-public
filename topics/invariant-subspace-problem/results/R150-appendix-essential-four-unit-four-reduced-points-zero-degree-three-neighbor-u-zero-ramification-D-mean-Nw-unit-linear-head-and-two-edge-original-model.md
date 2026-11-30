# R150：真实 D 均值与 Nw 的旧单位线性头——三边二元呈示及 P13/H8 的完整普通降次

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 原范围、来源和本篇增量

仍只处理原四约化单位活动点、孤立零点、三邻完整 K4、u=0、零点真实分歧的同一支。位置、三个邻值、四个权、原 K、五列实际尺度均保持同点。

使用下列完整来源：

1. [完整27物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，blob 2260f9a068dbe59acc14247c4a307fb033a342a9；
2. [真实 D 尺度线性恢复和完整原误差](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-scale-linear-recovery-and-complete-original-errors.md)，blob b3b4c6d15bc7c152b545155b81b1fd4067fdfe0e；
3. 《真实 D 缩放下的完整二十七原系数——十一 H 的二次尺度精确替换》，完整正文 blob 5a75b1e0d8665e3a18057af6402b94e1efb5510e；
4. 《真 P13/H8 的 D 尺度二次项消去——全误差两行一次模型与原共同尺度》，完整正文 blob 168a3ac8e2f610038325980feceeb245f3283872；
5. [倒数 y 的首一十次及全部原呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-reciprocal-L-monic-ten-and-full-original-presentation.md)，blob 106da07984a9919a1e7bda2f5eb186fb9520437d。

本篇新增的是一个有完整原来源的线性关系：真 D 活动均值和真零点 Nw 共同给出一个不含 D 相对尺度的三边关系。对同三个邻值作旧单位 Vandermonde 变换，其第三个坐标的头恰为 $d g_D^2$，故可普通消去该坐标，得到二元多项式环境。三个原 K 边的定义仍全保留。

随后将新 P13/H8 精确接到这个环境。除原尺度节点外，新的两个条件可写为：一个对三角幅度的一次式，以及一个对该幅度至多二次、对剩余边形状参数至多三次的式子。两式所有未知头和幂零均保留；没有反 $c_3J_p$、$r_4$ 或新的行列式。

这不宣称分歧面空或完整原环自由二元。本篇没有数学执行，未登记新 FIRST，也不继续4049未返回的支撑局部化、30列、S960或普通末返。

## 2. 真矩阵、旧单位与同三邻值插值

四个权记为 $(a_A,a_B,a_C,d)$，总迹 $\tau1=1$；令
$$
n=1-d,\qquad R=1-2d.
$$
真实三角 Gram $M^\triangle$ 的 D 行列为零，三个对角为零。令 $e=e_D$，并写
$$
M=M^\triangle+\delta(pe^{\mathsf T}+ep^{\mathsf T}),\qquad p_D=0.
\tag{1}
$$
这里 $\delta=\delta_{\rm sc}$ 是实际已付相对尺度，且
$$
p_i=\frac{v_i}{\kappa_i}K(\bar v(t_i),\bar v_5)
=v_i k_i,\qquad k_i=[t^5]f_i.
\tag{2}
$$
它恰是同一物理极式的最高行，不是任意新增向量。

沿上述完整原来源，$d,n,R,z,\delta,\lambda_{\rm sc},\gamma_w,\gamma$、三个权、全部 $v_i,v_i-1,v_i-v_j$ 均已有原单位来源。记
$$
\Delta_i=(v_i-v_j)(v_i-v_k)
\quad(\{i,j,k\}=\{A,B,C\}).
$$
用完整三点评价基唯一写
$$
p_i=t_0+t_1v_i+g_D(v_i^2-v_i),\qquad
g_D=\sum_i\frac{p_i}{\Delta_i}.
\tag{3}
$$
全三根和全部差都保留，不选嵌入。真实 gamma 定义是
$$
\gamma=\lambda_{\rm sc}^2\gamma_w^2\delta g_D.
\tag{4}
$$
因此 $g_D$ 的逆有原来源。若在自由呈示中保
$\epsilon_\gamma=\gamma-\lambda_{\rm sc}^2\gamma_w^2\delta g_D$，准确付款为
$$
1=\frac{\lambda_{\rm sc}^2\gamma_w^2\delta}{\gamma}g_D
+\frac{\epsilon_\gamma}{\gamma}.
\tag{5}
$$
后文的 $g_D$ 逆始终指这一原图局部化及其普通证书，不把未知位置 norm 当单位。

定义
$$
D_\triangle=M^\triangle\operatorname{diag}(a_A,a_B,a_C,d),
\quad d_\triangle=D_\triangle1,\quad
F_\triangle=\frac12\tau d_\triangle,
$$
$$
\Lambda_\triangle=2F_\triangle,\qquad
\mu=\tau p,\quad J_p=2\mu^2-\tau p^2,\quad
L_p=2F_\triangle\mu-\tau(d_\triangle p).
\tag{6}
$$
$J_p,L_p,\mu$ 均不预付单位。

## 3. 真 D 活动均值的完整展开

原 shape 均值为
$$
E_D=\tau(M_{D,\bullet}^2)
-2(D_Md_M)_D-2(d_M)_D^2+4F_M(d_M)_D.
\tag{7}
$$
由(1)直接得到
$$
(d_M)_D=\delta\mu,\qquad
\tau(M_{D,\bullet}^2)=\delta^2\tau p^2,
$$
$$
(D_Md_M)_D=\delta\tau(d_\triangle p)
+d\delta^2\tau p^2,\qquad
F_M=F_\triangle+d\delta\mu.
$$
四项代入(7)，未取任何矩或均值商，准确给
$$
\boxed{E_D=\delta\{2L_p+(2d-1)\delta J_p\}
=\delta(2L_p-R\delta J_p).}
\tag{8}
$$

这是真 D 活动均值，不是添一个非原参数导数。完整六维原均值和五列左逆给它的普通来源：若 $\mathcal B$ 是全27稿(21)的原均值向量，$b_i=\pi_i(\mathcal B)$，则
$$
Q_2^M=-\frac14\sum_i b_i,\qquad
E_D=4Q_2^M-\frac{b_D}{d}.
\tag{9}
$$
$\pi_i$ 是同五个实际支撑列的已付 Lagrange 左逆，且
$E_D^{\rm phys}=\lambda_{\rm sc}^4\gamma_w^4E_D$。
所以(8)接全部原 mean，未用自由 Gram 的外部方程。

## 4. 真 Nw 的所有矩和非邻误差

为完整运输，重列 D 尺度稿中的准确身份。设
$$
M_j=\tau_\triangle v^j-\frac12\quad(j=1,2,3),\qquad
E_0^v=M_2-2M_1-2M_1^2,
$$
$$
g_1=v_A+v_B+v_C-1,\quad
g_2=v_Av_B+v_Av_C+v_Bv_C-2nz,\quad
g_3=v_Av_Bv_C-z.
$$
令 $e_v=v^2-v,\ \xi=-zR/2$。同一个三次支撑式给
$$
\begin{aligned}
E_e:=\tau_\triangle e_v^2-\xi
={}&-M_3+(1-2nz)M_2+zM_1\\
&+g_1\tau_\triangle v^3-g_2\tau_\triangle v^2
+g_3\tau_\triangle v.
\end{aligned}
\tag{10}
$$
记
$$
d_{\triangle,\delta}=d_\triangle+d\delta p,\qquad
N_w=N_M((v_A,v_B,v_C,0)).
$$
完整 N 给
$$
\boxed{4N_w+2zn\Lambda_\triangle+zdR\delta g_D
=\mathcal E_{\rm mom},}
\tag{11}
$$
其中全部普通误差为
$$
\begin{aligned}
\mathcal E_{\rm mom}={}&
-g_2\Lambda_\triangle+2g_1\tau_\triangle(vd_\triangle)\\
&+2d\delta\{t_0(M_2-M_1)+t_1(M_3-M_2)+g_DE_e\}\\
&-4M_1\tau_\triangle(d_{\triangle,\delta}v)-2F_ME_0^v .
\end{aligned}
\tag{12}
$$
这些 $M_j,g_j$ 均有已刊原定义、原零点 mean、最高值和 u0 的普通来源。

Nw 自身是原 H 常数。令
$$
\epsilon_0=K(\bar v_0,\bar v_5),\qquad
\epsilon_m=M_1+d\delta\epsilon_0.
$$
原归一全多项式是
$$
\widehat F_P=\lambda^3P(Q)+R_0^3,\qquad
\widehat F_H=2\lambda^3N_M(Q)+(1+2\epsilon_m)R_0^2,
\quad\lambda=\lambda_{\rm sc}.
$$
因 $R_0(0)=0$ 字面成立，而
$Q(0)=(v,0)+\delta\epsilon_0e$，有
$$
\begin{aligned}
2\lambda^3N_w={}&\widehat F_H(0)
-4\lambda^3\delta\epsilon_0N_{M,B}((v,0),e)\\
&-2\lambda^3\delta^2\epsilon_0^2N_M(e).
\end{aligned}
\tag{13}
$$
这里 $N_{M,B}$ 是半极化，且
$U_D^{\rm phys}=\lambda\gamma_w^2\delta\epsilon_0$。
故非邻平方厚度完整保留，不能将 Nw 未取商直接写成零。

## 5. 新的不含 D 尺度三边原式

定义
$$
\mathcal R_D=dRg_D\delta+2n\Lambda_\triangle,
\qquad
\boxed{\mathcal M_D=dg_D L_p+n\Lambda_\triangle J_p.}
\tag{14}
$$
由(8)字面乘回得到
$$
\boxed{2\delta\mathcal M_D=dg_D E_D+\delta J_p\mathcal R_D.}
\tag{15}
$$
而(11)恰是
$$
z\mathcal R_D=\mathcal E_{\rm mom}-4N_w.
\tag{16}
$$
因此完整普通来源可以直接写为
$$
\boxed{
2z\delta\mathcal M_D
=zdg_D E_D+\delta J_p(\mathcal E_{\rm mom}-4N_w).
}
\tag{17}
$$
只在已付 $2z\delta$ 上除，所有分母均有原证书。反向同样准确：
$$
E_D=\frac{2\delta}{dg_D}\mathcal M_D
-\frac{\delta J_p}{zdg_D}(\mathcal E_{\rm mom}-4N_w).
\tag{18}
$$
所以保原矩和定义源后，真 ED 与 $\mathcal M_D$ 可以精确替换，而不只具有同一零点集。

沿旧线性恢复
$$
\delta_0=-\frac{2n\Lambda_\triangle}{dRg_D},\qquad
\delta-\delta_0=
\frac{\mathcal E_{\rm mom}-4N_w}{zdRg_D}.
\tag{19}
$$
没有先反 $\Lambda_\triangle$。其单位由
$$
1=-\frac{2n}{dR\delta g_D}\Lambda_\triangle+
\frac{\mathcal E_{\rm mom}-4N_w}{zdR\delta g_D}
\tag{20}
$$
支付。所有后文对 $\Lambda_\triangle$ 的除法都在(20)之后。

## 6. 三边关系的旧单位头

按对点标记同三条真实边：
$$
Y_A=a_Ba_C M^\triangle_{BC},\quad
Y_B=a_Ca_A M^\triangle_{CA},\quad
Y_C=a_Aa_B M^\triangle_{AB}.
\tag{21}
$$
则 $\Lambda_\triangle=2\sum_iY_i$，并且
$$
L_p=\sum_iY_i(2\mu-p_j-p_k).
$$
令
$$
\mathfrak c=dg_D(2\mu-p_A-p_B-p_C)+2nJ_p,\qquad
C_i=\mathfrak c+dg_Dp_i .
$$
得到未取商的原边关系
$$
\boxed{\mathcal M_D=C_AY_A+C_BY_B+C_CY_C.}
\tag{22}
$$

这一行并无共同未付头。由(3)，完整普通系数身份为
$$
\boxed{
\frac{C_A-C_C}{v_A-v_C}
-\frac{C_B-C_C}{v_B-v_C}
=dg_D^2(v_A-v_B).
}
\tag{23}
$$
它甚至不需要 $g_1=0$；二次插值的两次差商直接给右侧。所有分母及右侧都是旧原单位。因此 $(C_A,C_B,C_C)=(1)$，其显式普通乘子由(23)再除 $dg_D^2(v_A-v_B)$ 给出。没有选择一个 $C_i$ 非零的开图，也没有反任一 $C_i$。

更明确的整环坐标变化是
$$
Y_0=\sum_iY_i,\qquad
Y_1=\sum_iv_iY_i,\qquad
Y_2=\sum_i(v_i^2-v_i)Y_i.
\tag{24}
$$
该三乘三矩阵是 Vandermonde 的单位行变换；逆为
$$
\boxed{
Y_i=\frac{Y_2+(1-v_j-v_k)Y_1+v_jv_kY_0}{\Delta_i}.
}
\tag{25}
$$
代(3)得到
$$
\boxed{
\mathcal M_D=(\mathfrak c+dg_Dt_0)Y_0
+dg_Dt_1Y_1+dg_D^2Y_2.
}
\tag{26}
$$
最后一个头 $dg_D^2$ 的每一因子均已在(5)及原权图付款。

## 7. 二元环境与真实 K 边的精确反向恢复

定义
$$
\chi_0=\frac{\mathfrak c+dg_Dt_0}{dg_D^2},\qquad
\chi_1=\frac{t_1}{g_D},\qquad
Y_2^\circ=-\chi_0Y_0-\chi_1Y_1.
\tag{27}
$$
$\chi_0,\chi_1$ 可以为零，不反它们。准确有
$$
Y_2-Y_2^\circ=\frac{\mathcal M_D}{dg_D^2},
$$
$$
Y_i^\circ=
\frac{(v_jv_k-\chi_0)Y_0+
      (1-v_j-v_k-\chi_1)Y_1}{\Delta_i},
\qquad
Y_i-Y_i^\circ=\frac{\mathcal M_D}{dg_D^2\Delta_i}.
\tag{28}
$$

在任意具有上述明列旧逆的系数环 B 上，三边环境具有严格同构
$$
B[Y_A,Y_B,Y_C]/(\mathcal M_D)
\simeq B[Y_0,Y_1].
\tag{29}
$$
这是由(24)–(28)给出的显式双向代数同构，适用于非约化底环。它没有从泛域 Hilbert 长度猜测自由性。

原物理图并不是(29)这个裸环境。三个真实边的全部定义必须保为
$$
\mathcal K_i=
Y_i-a_ja_kv_jv_k
\frac{K(\bar v(t_j),\bar v(t_k))}{\kappa_j\kappa_k}.
\tag{30}
$$
其变换后定义 $\mathcal K_i^\circ$ 只是把 $Y_i$ 换成(28)，且
$$
\boxed{\mathcal K_i-\mathcal K_i^\circ
=\frac{\mathcal M_D}{dg_D^2\Delta_i}.}
\tag{31}
$$
所以加 $\mathcal M_D$ 后，三个原 K 定义和三个变换后定义的理想完全相同；它们不会因为采用二元环境而被删去。实际支撑、全部 K4 边单位、原 gamma、E*、五列尺度及全部其它原方程继续取商或局部化。

由(20)，$Y_0=\Lambda_\triangle/2$ 已付。可以再用
$$
\nu_\triangle=Y_1/Y_0
\tag{32}
$$
作为一个边形状参数。$\nu_\triangle$ 可以为零；其分母只有旧 $Y_0$，没有新开图。置
$$
b_i(\nu_\triangle)=
\frac{v_jv_k-\chi_0+
(1-v_j-v_k-\chi_1)\nu_\triangle}{\Delta_i}.
\tag{33}
$$
则 $Y_i^\circ=Y_0b_i$。同时由(19)
$$
\delta_0=-\frac{4nY_0}{dRg_D}.
$$
因此完整形状矩阵在这一普通恢复后为
$$
M^\circ=Y_0\overline M(\nu_\triangle),
$$
$$
\overline M_{jk}=\frac{b_i}{a_ja_k},\qquad
\overline M_{iD}=-\frac{4np_i}{dRg_D},\qquad
\overline M_{ii}=0.
\tag{34}
$$
$Y_0$ 是真实三角幅度，不将它设为1。实际极式仍为
$$
Q^\circ(t)=X(t)-\frac{4nY_0}{dRg_D}f_D(t)e_D;
\tag{35}
$$
不能误将整个 Q 也除以 $Y_0$。

## 8. P13/H8 的真正高项及 D-mean 替换

沿已交完整 P13/H8 稿，记
$$
q=[t^4]Q,\quad [t^3]Q=r+\delta c_3e_D,\quad
\mathcal A=P_3(p,p,r),\quad \mathcal B=P_3(p,q,q),
$$
$$
n_8=2N_{\triangle,B}(p,r)+N_\triangle(q).
\tag{36}
$$
$p,q,r$ 的 D 坐标均为零；它们来自同一原 K 的实际高项。

完整形状系数为
$$
p_{13}=3(\mathcal A+\mathcal B)+\frac32dc_3J_p\delta,
$$
$$
n_8^{\rm full}=n_8+d\delta(2\mathcal A+\mathcal B+c_3L_p)
+d(d-\tfrac12)c_3J_p\delta^2.
\tag{37}
$$
使用真 ED 的(8)，第二式精确改成
$$
\boxed{
n_8^{\rm full}
=n_8+d\delta(2\mathcal A+\mathcal B)+\frac{dc_3}{2}E_D.
}
\tag{38}
$$
因此整个二次 D 尺度项是显示的原均值倍，未将其直接丢弃。

现在定义两个不含 $\delta,\lambda$ 的式子
$$
\boxed{
G_{13}=Rg_D(\mathcal A+\mathcal B)
-nc_3J_p\Lambda_\triangle,
}
$$
$$
\boxed{
G_8=Rg_Dn_8-2n\Lambda_\triangle(2\mathcal A+\mathcal B).
}
\tag{39}
$$
它们分别对三边至多一次；$\mathcal A,\mathcal B$ 与三角边无关，$n_8$ 对三角边一次。

完整普通身份是
$$
\boxed{
3G_{13}=Rg_Dp_{13}-\frac32c_3J_p\mathcal R_D,
}
\tag{40}
$$
$$
\boxed{
G_8=Rg_Dn_8^{\rm full}
-(2\mathcal A+\mathcal B)\mathcal R_D
-\frac{dc_3}{2}Rg_DE_D.
}
\tag{41}
$$
所有 $c_3,J_p,2\mathcal A+\mathcal B$ 的零面和厚度都保留。

## 9. 完整物理系数、r4平方和同一 lambda

写
$$
R_0(t)=\epsilon_0t^5+r_4t^4+r_3t^3+\cdots,
$$
$$
R_P=3\epsilon_0^2r_3+3\epsilon_0r_4^2,\qquad
R_H=r_4^2+2\epsilon_0r_3.
\tag{42}
$$
真原系数是
$$
F_{P,13}=\lambda^3p_{13}+R_P,\qquad
F_{H,8}=2\lambda^3n_8^{\rm full}+(1+2\epsilon_m)R_H.
$$
由(40)得
$$
\boxed{
3\lambda^3G_{13}
=Rg_D(F_{P,13}-R_P)
-\frac32\lambda^3c_3J_p\mathcal R_D.
}
\tag{43}
$$
所以 G13 的普通来源完整保 $R_P$ 的原非邻误差。

定义新的真 H 行
$$
\boxed{\mathscr H_8=2\lambda^3G_8+Rg_Dr_4^2.}
\tag{44}
$$
由(41)有
$$
\begin{aligned}
\mathscr H_8={}&Rg_DF_{H,8}
-2\lambda^3(2\mathcal A+\mathcal B)\mathcal R_D
-\lambda^3dc_3Rg_DE_D\\
&-Rg_D\{(1+2\epsilon_m)R_H-r_4^2\}.
\end{aligned}
\tag{45}
$$
最后误差展开为
$$
(1+2\epsilon_m)R_H-r_4^2
=2\epsilon_m r_4^2+2\epsilon_0r_3(1+2\epsilon_m).
\tag{46}
$$
它保 $M_1,\epsilon_0,\epsilon_0^2$，而 $r_4^2$ 在(44)中仍为完整常数项。

令 $\mathfrak I_{\rm def}$ 包含这里已显示的原矩、原 u0 系数定义、非邻和尺度定义误差。式(11)、(15)、(40)、(41)及反解，逐项给
$$
\begin{aligned}
&\langle\mathfrak I_{\rm def},N_w,E_D,F_{P,13},F_{H,8}\rangle\\
&\qquad=
\langle\mathfrak I_{\rm def},
\delta-\delta_0,\mathcal M_D,G_{13},\mathscr H_8\rangle
\end{aligned}
\tag{47}
$$
在上述旧单位图中的精确理想等式。反向仅除 $2,3,z,\delta,d,R,g_D,\lambda$ 的旧单位幂；没有反任何新头。

## 10. 剩余 H 行的两个系数可以完整定义

为给出可直接使用的有限公式，对每个 i 定义零对角矩阵 $\mathcal E_i$：只有 jk、kj 两个位置为 $1/(a_ja_k)$，其它位置为零。于是
$$
M^\triangle=\sum_iY_i\mathcal E_i.
$$
用完整原 N 定义
$$
u_i^{(8)}=
2N_{\mathcal E_i,B}(p,r)+N_{\mathcal E_i}(q),\qquad
\zeta_i=Rg_Du_i^{(8)}-4n(2\mathcal A+\mathcal B).
\tag{48}
$$
这是显示原矩阵的有限评价，未引入新条件或求任何未知秩；N 中的全部迹和矩阵项均保。因此
$$
G_8=\sum_i\zeta_iY_i.
$$
定义
$$
\gamma_0=\sum_i\frac{\zeta_i(v_jv_k-\chi_0)}{\Delta_i},
\qquad
\gamma_1=\sum_i\frac{\zeta_i(1-v_j-v_k-\chi_1)}{\Delta_i}.
\tag{49}
$$
结合(28)，有完整未取商差
$$
G_8-(\gamma_0Y_0+\gamma_1Y_1)
=\frac{\mathcal M_D}{dg_D^2}
\sum_i\frac{\zeta_i}{\Delta_i}.
\tag{50}
$$
所以恢复后
$$
G_8^\circ=Y_0(\gamma_0+\gamma_1\nu_\triangle),\qquad
G_{13}=Rg_D(\mathcal A+\mathcal B)-2nc_3J_pY_0.
\tag{51}
$$
$\gamma_0,\gamma_1$ 可以共同为零，不先付款。

## 11. 保真实节点的 lambda 消去及二次/三次接口

仍取同一实际节点 A，保
$$
P_A=P(M_{A,\bullet}),\qquad
E_A^{\rm sc}=\lambda^3P_A+v_A^3
=\frac{v_A^3}{\kappa_A^3}\widehat F_P(t_A).
\tag{52}
$$
由(34)，恢复后
$$
P_A^\circ=Y_0^3\overline P_A(\nu_\triangle),\qquad
\overline P_A(\nu_\triangle)=P(\overline M_{A,\bullet}(\nu_\triangle)).
\tag{53}
$$
$\overline P_A$ 对 $\nu_\triangle$ 次数至多3。这保真实三角幅度、D 行和原节点。对应
$$
E_A^\circ=\lambda^3Y_0^3\overline P_A+v_A^3.
$$
节点式(52)及恢复差给其完整原来源。

定义新尺度无关式
$$
\boxed{
\Psi_\triangle=
2v_A^3(\gamma_0+\gamma_1\nu_\triangle)
-Rg_Dr_4^2Y_0^2\overline P_A(\nu_\triangle).
}
\tag{54}
$$
以下两条普通身份给双向替换：
$$
\boxed{
Y_0\Psi_\triangle
=2G_8^\circ E_A^\circ-P_A^\circ\mathscr H_8^\circ,
}
$$
$$
\boxed{
v_A^3\mathscr H_8^\circ
=\lambda^3Y_0\Psi_\triangle+Rg_Dr_4^2E_A^\circ.
}
\tag{55}
$$
只使用已付 $Y_0,v_A$；没有反 $P_A^\circ$ 或 $r_4$。因此在保同一原节点尺度时，H8 可精确替换为(54)。

现在新增两个无 $\delta,\lambda$ 条件是(51)的 G13 和(54)：
- G13 对真实幅度 Y0 一次，其头 $2nc_3J_p$ 全保；
- $\Psi_\triangle$ 对 Y0 至多二次，对 $\nu_\triangle$ 至多三次；
- 原尺度仍由 $E_A^\circ=0$ 恢复完整 $\lambda^3$，不选一个立方根；
- 三个真实 K 定义(30)–(31)及其它全部原条件仍在同一模型取商。

特别在 $c_3J_p=0$、$r_4=0$、$\gamma_0=\gamma_1=0$ 等整面，显示式均原样保留。不能仅用次数宣称整个原环有限或排空。

## 12. 与旧 Omega 的准确关系：不反 beta头

沿前篇记
$$
\beta_*=dc_3J_p,\qquad
\mathcal C=\mathcal A+n\mathcal B+dc_3L_p,
$$
$$
\Xi=2\mathcal C(\mathcal A+\mathcal B)-\beta_*n_8,
\qquad
\Omega=2v_A^3\Xi+\beta_*P_A r_4^2.
$$
本篇定义
$$
\Omega_D=2v_A^3G_8-Rg_DP_A r_4^2.
$$
全部在未取商定义环中有
$$
g_D\{\mathcal C-d(2\mathcal A+\mathcal B)\}
=G_{13}+c_3\mathcal M_D,
$$
$$
Rg_D\Xi+\beta_*G_8
=2(\mathcal A+n\mathcal B)G_{13}
+2Rc_3(\mathcal A+\mathcal B)\mathcal M_D.
\tag{56}
$$
因此
$$
\boxed{
Rg_D\Omega+\beta_*\Omega_D
=4v_A^3\{(\mathcal A+n\mathcal B)G_{13}
+Rc_3(\mathcal A+\mathcal B)\mathcal M_D\}.
}
\tag{57}
$$
这解释新行与旧 Omega 的普通来源关系。没有从(57)除 $\beta_*$；在其全零面仍保新原 H 行，而不以一个被未知头乘过的旧标量替代它。

## 13. 同一 reciprocal-y 环中的新必要多项式

为把新的原均值条件接到现有位置/权模型，可沿已刊 y 记号取
$$
a=\ell_A,\quad b=\ell_B,\quad c=\ell_C,\quad a+b+c=0,
$$
$$
A=a-by,\ B=a+cy,\ J=J_y,\quad
Z_A=AB,\ Z_B=-byB,\ Z_C=cyA,
$$
以及旧 $\widehat q_i,E_y,N_y,D_y,T_y,\eta$。这些 a,b,c 不是 trace 权。准确恢复为
$$
v_i=Z_i/J,\quad a_iv_i=\widehat q_i/(2a^3),\quad
g_D=J\eta/a^3,\quad
\Lambda_\triangle=T_y/(2a^6),
$$
$$
d=D_y/(yE_y),\qquad n=JN_y/(yE_y).
\tag{58}
$$
三个真实边仍为 $h_{ij}=K(\bar v(t_i),\bar v(t_j))/(\kappa_i\kappa_j)$。

定义有限多项式
$$
A_k=\sum_i\widehat q_i k_i,\qquad
B_{kk}=\sum_i\widehat q_iZ_i k_i^2,
$$
$$
S_{2k}=\sum_{i<j}\widehat q_i\widehat q_jh_{ij}
(Z_ik_i+Z_jk_j),
$$
$$
K_y=JA_k^2-a^3B_{kk},\qquad
L_y=JT_yA_k-a^3S_{2k}.
\tag{59}
$$
由(6)逐项有
$$
J_p=\frac{K_y}{2a^6J},\qquad
L_p=\frac{L_y}{4a^9J}.
$$
所以新式有准确正乘来源
$$
\boxed{
4a^{12}yE_y\,\mathcal M_D
=\eta D_yL_y+N_yT_yK_y.
}
\tag{60}
$$
右侧对 y 次数至多11，对三个实际 $h_{ij}$ 一次。这里仅以明确原单位正乘，不反任何最高系数或位置 norm。

(58)之前若保未匹配定义，则加已刊
$E_\ell=a+b+c$、$E_\eta=\sum_i\ell_i k_i-\eta$、
$y(\theta+b/a)-1$ 以及邻值/权原恢复差；(60)的普通误差通过下一节的固定有限差商返回。不能把这些差在规范代表中消失后当作未取商的字面零。

本篇没有在首一 y 十次商中计算(60)余式，也没有执行新系数矩阵、因式或成员测试。即使将来作首一短除，也必须保完整余商及原 P15 标签，不能接4049冻结尾。

## 14. 全部普通定义误差、原分母与幅度匹配

以上等式先在真实矩阵/迹定义环成立。若把 $M,p,q,r,v_i,a_i,\delta,\lambda$ 等当独立呈示变量，保每个原定义差 $\Delta_j=X_j-X_j^\circ$。对清实际分母后的任一多项式 F，固定顺序有
$$
F(X)-F(X^\circ)=\sum_j\Delta_j F_j^{\rm diff},
$$
其中 $F_j^{\rm diff}$ 是有限差幂
$$
X_j^m-(X_j^\circ)^m
=(X_j-X_j^\circ)\sum_{h=0}^{m-1}X_j^{m-1-h}(X_j^\circ)^h.
\tag{61}
$$
对实际已付分母，保其真正表达式和
$$
u^{-1}-v^{-1}=-(u-v)/(uv),
$$
然后正乘实际分母。不得把规范分母代表和原分母混同。

具体而言：
1. 原 Nw 使用(10)–(13)的完整矩、非邻平方、gamma和尺度来源；
2. Dmean 使用全部原六 mean 的(9)来源；
3. 三个真实 K 边使用(30)–(31)而不是自由三边替代；
4. P13/H8 保(42)–(46)的 $r_4^2$ 和全部均值定义误差；
5. 节点尺度用(52)真实评价，恢复 $\lambda,\gamma,\gamma_w,\delta$ 时继续保原式
   $\gamma=\lambda^2\gamma_w^2\delta g_D$；
6. 任何 y/θ、三根、E* 和实际极式替换都按(61)逐项返回原 Fi 与同一五列定义；
7. 显示 t 系数还须施同一 Sym15/Sym10 逆，回原齐次16/11系数。

由这些显示式，(47)、(29)、(31)、(55)都是保全部幂零的普通理想/代数运输。它们没有从几何点集排除推出未展示的普通1。

## 15. 完成的纯模型和仍开放的范围

本篇真正完成：
- 原 ED/Nw 给(17)的新三边关系；
- 其全部系数有(23)的旧单位覆盖，更强地有(26)的固定旧单位头；
- 原三边可在完整 K 定义保留时用两坐标 Y0、Y1，或旧幅度 Y0 与形状参数 $\nu_\triangle$ 表示；
- 新 P13/H8 连同同一真实尺度节点可精确改写为(51)、(54)和尺度三次；
- (60)给同一 y 环中的新原均值必要多项式，所有实际分母均已有来源。

全 E8、必要 omega 二次、整个 eta16、全部实际三支撑根、原单位像及27/mean其它系数仍保留。没有据二元环境或低次数宣称完整物理图空，没有把 $r_4$、$c_3J_p$、$\gamma_0,\gamma_1$、任一位置范数变为单位。

全篇0数学程序/导入/试跑；4049的实际资源边界保持原样。这是新的完整普通输入接口，不是已冻结目标的改算法续算。
