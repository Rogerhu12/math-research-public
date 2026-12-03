# R286 — 六体试场的物理角后验传播与真实第二基本形式

**已证明。** 本条把 [R250](R250-complete-signed-body-residuals-in-the-original-angular-chart.md) 的六个有号试场用于实际曲率包围：先从同一完整分子界支付试场误差的一次物理角导数，再在真实曲面的正交切向基中计算第二基本形式。这里给出一般恒等式和可执行有向算术，不声明尚未全部计算的肩满足指定曲率、支撑或 reach。

## 1. 原变图的坐标导数交换

仍取同一固定物理度量和原参考图
$$
g=d\ell^2+r(\ell)^2du^2,\qquad
u=\xi+\eta(\ell)q(\xi),\qquad J=1+\eta q_\xi>0,\quad V=\eta' q.
$$
固定物理角的径导和固定径向的物理角导为
$$
\mathcal D=\partial_\ell-\frac VJ\partial_\xi,\qquad U=J^{-1}\partial_\xi.
$$
即使 J 依赖径向，也有
$$
[\mathcal D,U]=\frac{V_\xi-J_\ell}{J^2}\partial_\xi=0,
$$
因为 $J_\ell=V_\xi=\eta' q_\xi$。角微分没有漏掉变图交换子；单独的 $\partial_\ell$ 不能当作 $\mathcal D$。

取 R241/R250 的真六体 $e=(a,b,c)$、$v=(P,Q,S)$ 和连续、分段可微的试场 $\widetilde e,\widetilde v$。各径格覆盖完整角圆。本节使用的角导存在并跨格连续；本题有限 Fourier 试场在相邻格端点逐系数相同，故其角导也相同。令
$$
p=M/r,\qquad
\mathcal O=
\begin{pmatrix}0&0&L\\0&0&p\\-L&-p&0\end{pmatrix},
\qquad C(a,b,c)=(0,c,-b).
$$
这是六体方程中的斜对称矩阵，区别于 R241 右乘在空间标架上的矩阵。试场误差 $z=e-\widetilde e$、$w=v-\widetilde v$ 与按左侧减右侧定义的残差满足
$$
\mathcal D z=\mathcal O z-R_e,\qquad
\mathcal D w=\mathcal O w+Cz-R_v.
$$

## 2. 一次角导的整格后验传播

令 $z_1=Uz,w_1=Uw$。交换子为零以及 C 为常矩阵给出
$$
\mathcal D z_1=\mathcal O z_1+(U\mathcal O)z-UR_e,
$$
$$
\mathcal D w_1=\mathcal O w_1+(U\mathcal O)w+Cz_1-UR_v.
$$
斜对称齐次运输保持 Euclidean 范数，$\|C\|=1$，且
$$
\|U\mathcal O\|_2=\sqrt{L_u^2+p_u^2}.
$$
在准确宽度 h 的径格上，取完整径角域的常数上界
$$
\|R_e\|\le\epsilon_e,\quad \|R_v\|\le\epsilon_v,\quad
\|UR_e\|\le\epsilon_{eu},\quad \|UR_v\|\le\epsilon_{vu},\quad
\sqrt{L_u^2+p_u^2}\le T.
$$
初端四误差界为 $A_0,B_0,A_{u0},B_{u0}$。对 $0\le t\le h$，
$$
A(t)=A_0+t\epsilon_e,\qquad
B(t)=B_0+t(A_0+\epsilon_v)+t^2\epsilon_e/2.
$$
分别积分 $T A+\epsilon_{eu}$ 和 $T B+A_u+\epsilon_{vu}$，得
$$
A_u(h)=A_{u0}+h(TA_0+\epsilon_{eu})+\frac{h^2}2T\epsilon_e,
$$
$$
B_u(h)=B_{u0}+h(TB_0+A_{u0}+\epsilon_{vu})
+\frac{h^2}2(T\epsilon_v+2TA_0+\epsilon_{eu})
+\frac{h^3}3T\epsilon_e.
$$
三次项有两份同号贡献，故分母是 3。所有系数非负，终端值也控制本格中间径点。沿 $\mathcal D$ 特征线积分时，完整角圆包围自动覆盖特征段；局部角盒则必须另证特征段留在已付盒内。

初端角误差必须由真实初值与实际试场之差计算。一般自由赤道的真初值为 $e(0)=(0,M(0),0),v(0)=0$，不能抹去非零 M 初词，也不能未经核对把 $A_{u0},B_{u0}$ 设零。

## 3. 从完整分子界取得物理角残差界

每个残差分量为 $\mathcal P_i/D$，$D=Jr^2N^2>0$。固定径点时 $\mathcal P_i$ 是有限的 **$\xi$ 角多项式**；真实 r 及其径导只改变径向系数。设最高 $\xi$ 频率不超过 $\nu$，各完整绝对界为 $U_i$，本格有 $D\ge D_*>0,J\ge j_*>0,|N|\ge n_*>0$。本节
$$
\epsilon=\sqrt{\sum_iU_i^2}/D_*
$$
必须来自同一个分子界，不能只用未记录分子的商函数上界替代。Bernstein 角导不等式、商法则和
$$
D_\xi/D=J_\xi/J+2N_\xi/N
$$
给出
$$
\left\|U(\mathcal P/D)\right\|
\le\frac{\epsilon}{j_*}
\left(\nu+\frac{\|J_\xi\|}{j_*}+\frac{2\|N_\xi\|}{n_*}\right).
$$
两组三分量分别应用即可。可直接支付各 $\mathcal P_{i,\xi}$ 来收紧。这里从未对只有函数范数控制的余项作径向微分。T 则由同一个实际场支付：
$$
p_u=\frac{M_\xi}{rJ},\qquad
L_u=\frac{2MM_\xi N-(M^2-rr'')N_\xi}{JN^2}.
$$
所有原模、真实 r、J、N 及全场均值修正须与原证书完全相同。

## 4. 真法向与三项第二基本形式

在实际正交标架 $(A,T,n)$ 中，
$$
X_\ell=A,\qquad X_u=P A+(r+Q)T+S n.
$$
记 $W_0=r+Q$、$h_*=\sqrt{W_0^2+S^2}>0$，选择连续单位法向
$$
\nu_X=(W_0n-ST)/h_*.
$$
六体定义和原标架方程给
$$
A_u=(r'+c)T+(M-b)n,\quad
T_u=-(r'+c)A+(N/r+a)n,
$$
$$
n_u=-(M-b)A-(N/r+a)T,\qquad X_{\ell\ell}=Ln.
$$
因此第二基本形式的准确分量为
$$
b_{\ell\ell}=\frac{LW_0}{h_*},\qquad
b_{\ell u}=\frac{W_0(M-b)-S(r'+c)}{h_*},
$$
$$
b_{uu}=(N/r+a)h_*+P b_{\ell u}
+\frac{W_0S_u-SQ_u}{h_*}.
$$
最后一式直接微分 $X_u$ 再投影到 $\nu_X$。$P_u$ 所在的 A 分量正交于法向，所以它准确消失，并非被估小或截去。一次物理角误差 $B_u$ 足以包围这里的 $Q_u,S_u$，无需为这个曲率公式支付试场二次角导。

用整格试场范围加 $A,B$ 包围真 $a,b,c,P,Q,S$；用真实 $J^{-1}\widetilde v_\xi$ 的范围加 $B_u$ 包围真角导。$\widetilde v_\xi$ 本身不能当作 $\widetilde v_u$。

## 5. 真正交基中的主曲率矩阵

真实第一基本形式和正交单位切向基是
$$
G_X=\begin{pmatrix}1&P\\P&P^2+h_*^2\end{pmatrix},\qquad
E_1=X_\ell,\quad E_2=(X_u-PX_\ell)/h_*.
$$
故实际形算子在此基中的对称矩阵为
$$
\mathcal K_{11}=b_{\ell\ell},\quad
\mathcal K_{12}=\frac{b_{\ell u}-Pb_{\ell\ell}}{h_*},
$$
$$
\mathcal K_{22}
=\frac{b_{uu}-2Pb_{\ell u}+P^2b_{\ell\ell}}{h_*^2}.
$$
两个实特征值就是所选法向下的主曲率。此式保留混合度量 P 的全部影响。若整盒绝对分量界为 $k_{11},k_{12},k_{22}$，则
$$
\max_i|\kappa_i|\le\max(k_{11},k_{22})+k_{12}.
$$
也可直接包围准确特征值式。另一条有效路线是在目标 g 的正交标架中支付 $\|b\|_g\le C_b$，同时已有真实全 Gram 误差 $\varepsilon<1$，则由 $G_X\ge(1-\varepsilon)g$ 的 Rayleigh 商，
$$
\max_i|\kappa_i|\le C_b/(1-\varepsilon).
$$
两条路线都不把原 L、M、N 直接冒充实际有限空间发展的第二基本形式。

## 6. 可执行算术及独立核对

**posterior_signed_geometry.cjs** 的四误差递推采用现有 $2^{-240}$ 向外整数算术；准确格宽作有理数输入。第二基本形式函数接受调用者的准确或向外算术，普通浮点调用不自行构成证书。源 SHA256：

**b2dfa661a9b45a53f729dc0e2eb829985b205ef0bf309b5e3005817374ef3905**。

**verify_posterior_signed_geometry.cjs** 对 32 组非正交材料切向、非零六体和非零角导作独立精确检查。从三维叉积构造单位法向，再微分归一化法向取得形算子，与上述公式比较；另将误差 ODE 逐级作有理多项式积分，核对整数递推在上方。共 **224** 个精确等式与 **160** 个上界检查全部通过。检验源 SHA256：

**ec5708753db1875af72bfc646110a0c71068f58a9b88fdb54518c82da054148c**。

本次在终端 unavailable 时用仍可用的 code-mode V8 实际执行同一完整源，载入有向核 SHA 为 **4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88**；没有伪称本机或云完成了实际肩格。公式另经独立代理从交换子、变分常数及归一化法向重新核对。

后续须在实际原场全部径角域支付 T、四残差界、初端角误差和 h 正下界，再取全域主曲率最大值；支撑、直径、嵌入、接缝及全时 reach 仍分别计算。本条不更新 R222 完整闭族的数值。
