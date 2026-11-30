# unit211：完整 B 梯度降低原加权三阶迹，并给实际位置的一次 rest 行

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯证明；数学程序、数学 import、AST 执行次数均为 0。**

范围是同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。本文接已经普通支付的原 B 行值、两个半值差及实际三参数恢复。新增输入是：把完整 $\tau(P-2N)$ 用完整 B 梯度和真实三条 mean 降成 rest 的一个一次行，并显示全部普通误差与固定位置回填。该一次行的头不取逆；整个头零面保留。

这里不重新登记已有三参数呈示，不声称实际位置图有限或为空，也不以一个 resultant 替换全原理想。

## 1. 原来源、实际归一与记号

使用以下完整来源。

1. [原 J 支付 B 行值及三个真实 mean 排除相等行值面](R150-appendix-unit211-marked-cubic-entire-zero-original-J-B-row-value-units-and-equal-row-value-exclusion-by-three-means.md)，blob **1d8f409cd1fecb9e998728b66004c48968c4b03f**。
2. [两个真实 mean 产品及完整加权迹](R150-appendix-unit211-marked-cubic-entire-zero-two-B-trace-value-difference-units-and-original-weighted-trace-compatibility.md)，引用修正 canonical blob **beafd81fa116074175a26b351f53c325230c3d64**。其 §2–4 给两个产品及原单位，§5–6 给实际 C 梯度与三参数恢复，§7–8 给完整节点/三矩到加权迹、五迹和 mean 费用。
3. [原 B 节点与 rest 总均值](R150-appendix-unit211-marked-cubic-entire-zero-original-B-node-rest-total-mean-and-quadratic-factor-units.md)，blob **8bfd42686d6fdc9b8e7b9830ab40e42fcf1e24b5**。
4. 两个原梯度头的共同零面完整稿，blob **e837df81f7bbcb270676d98ffec7f283eec01f28**；本文只调用其 §2 式 (5) 的完整 B 梯度普通返回。引用以该不可变 blob 为准。
5. [完整原 N/mean 与六 Gram](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，尤其 §2(9) 的完整 N 定义。
6. [真实 Y 的三矩与生成元](R150-appendix-unit211-marked-cubic-entire-zero-two-zero-value-thick-face-exclusions-and-actual-zero-row-generator.md)，blob **9352372dd6ac6d3bb409293b3b4d4c5b855fb270**，以及原 $U_B-2m$ 返回 blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**。

第一篇的真实运输是
$$
\bar G=T_dGT_d/p,\qquad \bar\tau=(a,1;b,c),\qquad
T_d=\operatorname{diag}(1,d,1,1).
$$
$p,d$ 均为同图已付旧单位。以下省横线，所有实际 K、value/germ 与物理尺度关系继续保留：
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r&w&t\\
1&w&0&l\\
q&t&l&0
\end{pmatrix},\qquad
\tau=(a,1;b,c),\qquad a+b+c=1.
\tag{1}
$$
设
$$
\begin{gathered}
n=1-b=a+c,\quad R_b=1-2b,\quad h=l-1,\\
x=a+w+cl,\quad z=2x-1,\quad
s=aq+t,\quad \omega=cq,\\
\Lambda=r+2cs,\quad f=\Lambda/2+bx,\quad
\Sigma=l+1-z,\quad H_g=l(z-1)-z^2.
\end{gathered}
\tag{2}
$$
这里 $z$ 不是实际几何点 Z，$s$ 是实际 C 行在 rest 的值。$b,c,n,R_b,p,l,h,\Lambda,\Sigma,H_g$ 以及前篇已经支付的 $z,l-z-1,q,r,\Lambda-2cq$ 均只在本原图使用。

原 $P,N,E,J$ 的定义不变。记完整原理想为 $\mathcal I$。特别，原全系数 P/N、三个活动 mean、A 双点一阶 mean、实际 K 与全部位置/尺度定义均属于保留模型。

## 2. 完整原梯度误差

把完整空间按 rest=$(A0,A1,C)$ 与 B 排序。原 Frobenius 矩阵和原 D 的分块为
$$
H_\circ=\begin{pmatrix}a&1&0\\1&0&0\\0&0&c\end{pmatrix},\qquad
D=\begin{pmatrix}A&b\,g\\ \tau_\circ(g\,\cdot)&0\end{pmatrix},
\qquad g=(1,w,l).
\tag{3}
$$
$\tau_\circ$ 的总权是 n。设
$$
\mathbf s=A\mathbf1,\qquad
\tau_\circ\mathbf s=\Lambda,\qquad \tau_\circ g=x.
$$
这里 A 是实际 rest 算子，不是独立自由矩阵；其具体值见 §5。

令
$$
Q_g=\tau_\circ g^2-2x^2=E_B+4J_B,\qquad
\delta_m=U_B-2m,\qquad \lambda_m=2m/U_B.
$$
旧完整泛函 $3U_BDN(g_B)-2mDP(g_B)$ 经原 Frobenius 逆所得的普通向量为 $\mathcal W_B$。上述 e837 §2(5) 的未取商身份是
$$
\begin{aligned}
\mathcal R_B
&=Dg_B+2(\mathbf d-f)g_B-2x\mathbf d-g_B^2+2xg_B\\
&=\mathcal W_B-\lambda_mE_B\mathbf1
 -(4\lambda_m-4)J_B\mathbf1
 -\frac{\delta_m}{U_B}(g_B^2-2xg_B).
\end{aligned}
\tag{4}
$$
因此每个实际坐标均有原标签，且没有把 $\lambda_m$ 提前置为 1。

其 rest 部分准确为
$$
\boxed{\epsilon=Ag-R_bg^2-(\Lambda-2R_bx)g-2(x-g)\mathbf s.}
\tag{5}
$$
定义两个原误差
$$
E_s=\tau_\circ(\mathbf s\epsilon),\qquad
E_g=\tau_\circ(g\epsilon).
\tag{6}
$$
它们是 (4) 的实际坐标线性组合，故在 $\mathcal I$；所有 $\delta_m,Q_g,J_B$ 费用保留。

以下同时记
$$
\begin{gathered}
G_2=\tau_\circ g^2,\quad G_3=\tau_\circ g^3,\quad
S_g=\tau_\circ(\mathbf s g),\\
S_2=\tau_\circ\mathbf s^2,\quad S_3=\tau_\circ\mathbf s^3,\quad
S_{2g}=\tau_\circ(\mathbf s^2g),\quad
S_{g2}=\tau_\circ(\mathbf s g^2),\\
SAg=\tau_\circ(\mathbf s Ag),\quad
SAs=\tau_\circ(\mathbf s A\mathbf s),\quad
K_{gg}=\tau_\circ(gAg).
\end{gathered}
$$
由 (5) 有字面等式
$$
\begin{aligned}
SAg&=R_bS_{g2}+(\Lambda-2R_bx)S_g+2xS_2-2S_{2g}+E_s,\\
K_{gg}&=R_bG_3+(\Lambda-2R_bx)G_2+2xS_g-2S_{g2}+E_g.
\end{aligned}
\tag{7}
$$
另由完整原 J 定义，
$$
2J_B=S_g-\Lambda x+bQ_g.
\tag{8}
$$

## 3. 全加权迹的原节点、三矩与 mean 费用

实际 $Y=U/U_B$，记
$$
\varepsilon_j=\tau Y^j-\frac12,\qquad j=1,2,3.
$$
令原节点向量，包括 A 一阶 germ，为
$$
F_P=P(g_i)+\rho U_B^3Y_i^3,\qquad
F_N=N(g_i)+\rho mU_B^2Y_i^2.
$$
原三矩给以下完整普通源：
$$
\boxed{
T_0:=\tau(P-2N)
=\tau F_P-2\tau F_N-\rho U_B^3(\varepsilon_3-\varepsilon_2)
-\rho U_B^2\delta_m\left(\frac12+\varepsilon_2\right).
}
\tag{9}
$$
不把 Y 的四基或其 moment 误差自由化。

设 $\mathbf d=D\mathbf1$，完整 kernel 逐点立方迹为 $K_3=(\tau\otimes\tau)(G^3)$。前篇的完整 N 定义给
$$
T_0=T_{\rm red}+f\,\tau E-\frac52\tau(\mathbf dE),
\tag{10}
$$
$$
T_{\rm red}=\frac{K_3}{2}-3\tau(\mathbf dD\mathbf d)-4\tau\mathbf d^3
+12f\tau\mathbf d^2-8f^3-\frac12\operatorname{tr}D^3.
\tag{11}
$$
其中
$$
\begin{aligned}
\tau E&=aE_A+E_{A1}+bE_B+cE_C,\\
\tau(\mathbf dE)&=(a d_A+d_1)E_A+d_AE_{A1}
 +bxE_B+c d_CE_C,
\end{aligned}
\tag{12}
$$
$d_A=b+cq,\ d_1=\Lambda-cs-acq+bw,\ d_C=s+bl$。这些都是实际活动/confluent mean，没有增加外部点 mean。

## 4. 完整分块消去：真正的 Tlow

令 $K_3^\circ=(\tau_\circ\otimes\tau_\circ)(G_\circ^3)$。定义
$$
T^\circ=\frac{K_3^\circ}{2}-3SAs-4S_3+6\Lambda S_2-\Lambda^3
-\frac12\operatorname{tr}A^3.
\tag{13}
$$
实际分块 (3) 给全部所需原迹：
$$
\begin{aligned}
K_3&=K_3^\circ+2bG_3,\\
\operatorname{tr}D^3&=\operatorname{tr}A^3+3bK_{gg},\\
\tau\mathbf d^2&=S_2+2bS_g+b^2G_2+bx^2,\\
\tau\mathbf d^3&=S_3+3bS_{2g}+3b^2S_{g2}+b^3G_3+bx^3,\\
\tau(\mathbf dD\mathbf d)&=SAs+2bSAg+b^2K_{gg}
 +2bxS_g+2b^2xG_2.
\end{aligned}
\tag{14}
$$
把 (7) 逐项代入 (11)，先消去 $S_{2g}$，再消去 $S_{g2}$，最后用
$$
2P_B=G_3-3xG_2+2x^3,\qquad G_2=2x^2+Q_g
$$
和 (8)，得到未取商身份
$$
\boxed{
T_{\rm red}=T^\circ+\frac32bR_bK_{gg}-4bnR_bP_B
+12b\Lambda J_B-3b\Lambda Q_g-6bE_s-3bE_g.
}
\tag{15}
$$
该式没有作任何位置特化，也没有除梯度的新头。

旧 B 节点返回记为
$$
R_\Lambda=\Lambda H_g-2R_bP_B.
$$
其原普通源已在上述 8bfd §3 给出；在实际 G 定义环内可写成
$$
\begin{aligned}
R_\Lambda={}&2(2N_B-P_B)-4(2+l-2x)J_B\\
&+\bigl[\Lambda+2b(2+l-2x)\bigr]Q_g,
\\
2N_B-P_B={}&2F_{NB}-F_{PB}+\rho U_B^2\delta_m.
\end{aligned}
\tag{16}
$$
若在旧较大的呈示中暂时把 kernel 的对角定义当独立变量，应仍加该篇的 $-R_g$ 原定义误差；本篇 (1) 已字面实行其零对角定义。

定义新增原行
$$
\boxed{T_{\rm low}=T^\circ+\frac32bR_bK_{gg}-2bn\Lambda H_g.}
\tag{17}
$$
则
$$
\boxed{
T_{\rm red}=T_{\rm low}+2bnR_\Lambda+12b\Lambda J_B
-3b\Lambda Q_g-6bE_s-3bE_g.
}
\tag{18}
$$
所以 (9)、(10)、(12)、(16)、(4) 已给 $T_{\rm low}\in\mathcal I$ 的完整普通乘子，不借 radical 或逐点关系。

## 5. 实际 dual rest 的立方消去

实际 rest 的完整矩阵是
$$
\boxed{
A=\begin{pmatrix}0&0&\omega\\r&0&ct\\s&q&0\end{pmatrix},
\quad
\mathbf s=(\omega,\Lambda-cs-a\omega,s),\quad
r=\Lambda-2cs,\quad t=s-aq.
}
\tag{19}
$$
这里第二坐标是 A 的 nil 坐标。它不需要非零。

由实际 $\tau_\circ=(a,1;c)$ 直接得到
$$
\begin{aligned}
S_2&=2\Lambda\omega-2cs\omega-a\omega^2+cs^2,\\
S_3&=3\Lambda\omega^2-3cs\omega^2-2a\omega^3+cs^3,\\
SAs&=r\omega^2+2\Lambda\omega s-2a\omega^2s,\\
\operatorname{tr}A^2&=4\omega s-\frac{2a\omega^2}{c},\qquad
\operatorname{tr}A^3=\frac{3r\omega^2}{c},\\
\frac{K_3^\circ}{2}&=\frac{3\omega^2s}{c}-\frac{2a\omega^3}{c^2},\\
K_{gg}&=\Lambda+2ch\,s+2lw\omega.
\end{aligned}
\tag{20}
$$
所有 c 逆均是原权单位；没有使用 q、s 或实际 nil 坐标的额外逆。

设
$$
\sigma_1=2\omega+s,\qquad \sigma_2=\omega^2+2\omega s.
$$
实际 dual 元素 $\mathbf s$ 被 $(X-\omega)^2(X-s)$ 杀掉。因此
$$
S_3=\sigma_1S_2-\sigma_2\Lambda+n\omega^2s.
\tag{21}
$$
此外由 (19)、(20) 直接相乘，
$$
\boxed{SAs+2S_3=2\sigma_1S_2-\sigma_2\Lambda.}
\tag{22}
$$
这是任意原系数环中的实际矩阵恒等式，不使用三个 distinct rest 点、不反 $\omega-s$，也不删除 A 块的 nil。

旧三个 mean 的真实加权组合是
$$
\begin{aligned}
M&=\operatorname{tr}A^2-4S_2+2\Lambda^2\\
&=aE_A+E_{A1}+cE_C-b(1+4b)E_B+8b(1-2b)J_B\\
&=2\Lambda^2-8\Lambda\omega-4cs^2
 +4(1+2c)\omega s-\frac{2a(1-2c)\omega^2}{c}.
\end{aligned}
\tag{23}
$$
从 (21)、(22) 代入 (13)，再只用 (23) 的字面定义，得
$$
\begin{aligned}
T^\circ={}&\frac{K_3^\circ}{2}
+\left(\frac{3\Lambda}{2}-\sigma_1\right)\operatorname{tr}A^2
+2\Lambda^3-2\sigma_1\Lambda^2+\sigma_2\Lambda\\
&+2n\omega^2s-\frac12\operatorname{tr}A^3
-\left(\frac{3\Lambda}{2}-\sigma_1\right)M.
\end{aligned}
\tag{24}
$$
尤其 s 的三次项已经用真实 mean 消去，而不是删去一个可能的最高系数面。

## 6. 新的一次原行及全部来源

置
$$
K_M=\frac{3\Lambda}{2}-2\omega-s.
$$
将 (20) 代入 (24)，再减 $\omega M/c$，其 $s^2$ 项和纯 $\omega^3$ 项都字面取消。得到
$$
\boxed{F_T:=2c\left[T_{\rm low}+
 \left(K_M-\frac{\omega}{c}\right)M\right]=A_Ts+B_T,}
\tag{25}
$$
其中
$$
\boxed{
A_T=-4c\Lambda^2+16c\Lambda\omega
 +2\{c(R_b-14)+R_b\}\omega^2+6bR_bc^2h,
}
\tag{26}
$$
$$
\boxed{
\begin{aligned}
B_T={}&4c\Lambda^3-4(2c+1)\omega\Lambda^2
 +(8c+10-3R_b)\omega^2\Lambda\\
&+3bcR_b\Lambda-4bcn\Lambda H_g+6bcR_blw\omega.
\end{aligned}
}
\tag{27}
$$
两者都没有 s。用 $a+c=n,\ R_b=2n-1$ 收项即可得到上述系数。

为明确未取商的原返回，(25) 等于
$$
\begin{aligned}
F_T=2c\bigg[&
T_0-f\tau E+\frac52\tau(\mathbf dE)
-2bnR_\Lambda-12b\Lambda J_B+3b\Lambda Q_g\\
&+6bE_s+3bE_g+
\left(K_M-\frac{\omega}{c}\right)M\bigg].
\end{aligned}
\tag{28}
$$
结合 (9)、(12)、(16)、(4)、(23)，每一项都落原全节点、三矩、UB−2m、完整梯度及真实 mean 标签。没有只在某个域上先消 source 再回填。

**这里不支付 $A_T$。** 若它为零，原一次行仍精确保留 $B_T=0$ 及其全部厚度。

## 7. 同一实际位置上的新行

原 J 的实际坐标恒等式为
$$
ch\,s-\{\Lambda(x-1)-w\omega\}=E_J,\qquad
E_J=2J_B-bQ_g.
\tag{29}
$$
本式从完整 J 定义直接得到，符号与前篇实际 s 恢复一致。令
$$
\beta_s=2ch,\qquad
N_s=\Lambda(z-1)-2w\omega.
$$
则 $\beta_ss-N_s=2E_J$。定义不含 s 的新位置行
$$
\boxed{\Pi_T=A_TN_s+\beta_sB_T.}
\tag{30}
$$
其完整 ordinary 身份是
$$
\boxed{\Pi_T=\beta_sF_T-2A_TE_J.}
\tag{31}
$$
$\beta_s$ 是旧 c 与已付 $h=l-1$ 的乘积；没有选择 $A_T$ 图。

同理写 $M=m_2s^2+m_1s+m_0$，其中
$$
m_2=-4c,\quad m_1=4(1+2c)\omega,\quad
m_0=2\Lambda^2-8\Lambda\omega-\frac{2a(1-2c)\omega^2}{c}.
$$
实际位置上的 mean 为
$$
\Pi_M=m_2N_s^2+m_1\beta_sN_s+m_0\beta_s^2.
$$
精确差商是
$$
\boxed{
\Pi_M=\beta_s^2M
 -2E_J\{m_2(\beta_ss+N_s)+m_1\beta_s\}.
}
\tag{32}
$$
因此 $\Pi_T,\Pi_M$ 是同一实际位置模型的两个明确低源；其余两个真实 mean 及完整原 P/N、A²、K 条件仍保留。

前篇的实际坐标可仅作字面简记
$$
v=l-z-1,\quad h=z+v,\quad \Sigma=v+2,\quad
H_g=v(z-1)-1,\quad V=vz^2+lR_b,
$$
$$
c_*=\frac{z^2+R_b}{2h^2},\quad
\Lambda_*=\frac{R_bV}{2H_g},\quad
\omega_*=\frac{R_b(V-2H_gz)}{2H_g\Sigma},\quad
w_*=\frac{z-R_b}{2}-c_*h.
\tag{33}
$$
本篇没有为换坐标增加结论。把星号式代入 (30)、(32)，必须同时保留前篇全部恢复误差。例如
$$
c-c_*=\frac{Q_g}{h^2},\qquad
\Lambda-\Lambda_*=
\frac{R_\Lambda+R_b(l+2-3x)Q_g}{H_g},
$$
$$
\omega-\omega_*=
\frac{G_0+\Lambda-\Lambda_*}{\Sigma},\qquad
w-w_*=-h(c-c_*),
\tag{34}
$$
其中 $G_0=\Sigma\omega-\Lambda+R_bz$ 为真梯度行。
由固定有限差幂，(30)、(32) 的星号值与实际值之差均是这些原误差的普通组合。其分母仅由既有 $h,H_g,\Sigma,c$ 等旧单位组成。

实际 K 和 $p\bar G=T_dG_{\rm physical}T_d$ 关系始终保留，故 (33) 没有把自由 Gram、一个 RZ 图或一个复根代替原图。

## 8. 未知头零面也有效的普通消元

不论 $A_T$ 是否为零，都有
$$
\boxed{
\begin{aligned}
\mathcal R_T
&=m_2B_T^2-m_1A_TB_T+m_0A_T^2\\
&=A_T^2M-
 (m_2A_Ts+m_1A_T-m_2B_T)F_T.
\end{aligned}
}
\tag{35}
$$
这只是二次和一次的固定乘法恒等式，不是一次新运行。

实际原模型仍保留 $(M,F_T)$ 或等价的旧单位位置恢复形式，不能只用 $\mathcal R_T=0$ 替代它们。特别在 $A_T=0$ 时，原 $F_T=B_T$ 保留的是整 $B_T$，不能把 $\mathcal R_T=m_2B_T^2$ 的平方零条件误作等价源。

从本篇 (28)、(31)、(32)、(35) 到所有原标签均为 ordinary 有限和、乘积与旧单位逆。没有反未知头，没有选根，没有跨 nil 分层拆解。

## 9. 结论与保留范围

新增原输入是完整梯度降低后的 (17)、真实 dual rest 一次行 (25)，以及同一实际位置的 (30)。它们的所有节点、三矩、mean、梯度和恢复费用已在 (28)、(31) 中明列。

原三均值及固定 K、A²、位置和全 P/N 的共同相容仍待继续。本篇没有宣称整个当前图有限或为空，也没有要求任何数学程序、数学 import 或 AST 执行。

