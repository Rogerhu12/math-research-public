# 三邻 u=0：整个 κjet 零面的三条真实边线性恢复与原 P/N/mean 普通等价

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为0。** 本篇研究已有因子关系中的整个 $\kappa_{\rm jet}=0$ 面，不预先排除真实 D 分歧面或两面的相交厚度。新增结果是：三个真实三角边各有一个完整线性恢复；原四个条件 $(E_D,\Pi,\mathcal N,\kappa_{\rm jet})$ 精确等价于 $(E_D,\Pi,F_A,F_B)$。再保已有的真实 $w$ 均值/二次值来源，整个矩阵可写为同一个实际尺度 $\delta$ 乘显示矩阵，所有三条固定 K 边继续保留。

本篇不把 $\delta$ 规范成1，不反任何单个 $p_i-p_j$，不称整个 κ 面已经有限或为空。普通复 Hilbert ISP 仍未完成。

## 1. 原范围与已付单位

继续原四个约化单位活动点 A/B/C/D、孤立零点 w、恰三邻、活动 K4、$u=0$、真实 w 分歧的同一个图。所有位置、权、真实列、尺度、原 P/H 系数和 mean 均保留。

使用已刊完整来源：

- [4067 真 P14/H9 法向头与 D 分歧模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-P14-H9-unit-normal-head-and-D-cusp-original-model.md)，blob 6facc853c51258e17b8316bf981cec938e7bc54f。沿用完整梯度、$E_D$ 误差、两差理想付款、$\kappa_{\rm jet}$ 的准确原定义。
- [4063 最高 P/N、D mean 与 Jp/Cp 的普通付款](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-highest-PN-D-mean-Jp-unit-and-P13-linear-scale-recovery.md)，blob 399de54313590a7c3339b06689ed4e71255c4541。
- 4060 同一真实 $E_D,N_w$、三根插值和全部三角 K 边的完整来源，blob 93b3b20fb570381bab51fc07c49ddfc4f4f5d1b7。这里沿用其完整矩误差与 $\mathcal R_D$ 身份，不重新执行任何旧输入。

写活动权为 $a_A,a_B,a_C,d$，其和为1，令
$$
n=1-d,\qquad R=1-2d,\qquad c_d=1+2d.
$$
原矩阵和最高行仍为
$$
M=M_\triangle+\delta(pe_D^{\mathsf T}+e_Dp^{\mathsf T}),\qquad
p_D=0.
\tag{1}
$$
$M_\triangle$ 的 D 行、D 列及对角均为0。所有 $a_i,d,n,R,\delta,p_i$ 都有本图的旧原单位来源。

令 $\tau X=\sum_{i=A,B,C}a_iX_i+dX_D$，$D_MX=M\operatorname{diag}(a_A,a_B,a_C,d)X$，$d_M=D_M1$，$F_M=\tau d_M/2$。原三次和二次是
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N_M(X)=\frac12\tau((d_M-F_M)X^2)
-\tau X\,\tau(d_MX)+F_M(\tau X)^2+\frac14\tau(XD_MX).
\tag{2}
$$
定义
$$
\mu=\tau p,\quad J=2\mu^2-\tau p^2,\quad
\sigma_1=p_A+p_B+p_C,\quad C_p=\sigma_1-2\mu,
$$
$$
\Lambda=\tau d_\triangle,\qquad
L=\Lambda\mu-\tau(d_\triangle p),\qquad
\Pi=P(p),\quad\mathcal N=N_M(p).
\tag{3}
$$
4063 已用完整原 P15/H10、真实 $E_D$ 与全部非邻误差普通支付 $J,C_p,\Lambda$；它没有支付 $\mu$ 或任何单个 p 差。本文只使用已付 $d,\delta,J,C_p$ 等逆。

## 2. 同三条实际边的完整梯度

对 $\{i,j,k\}=\{A,B,C\}$，置
$$
Y_i=a_ja_k(M_\triangle)_{jk},\qquad
\beta_i=1-2a_i,\qquad
r_i=p_i^2-2\mu p_i+J.
\tag{4}
$$
三个 $Y_i$ 始终来自同一个实际三角 K 矩阵，不能改成三个独立自由边。直接逐边有
$$
\Lambda=2\sum_iY_i,\qquad
\tau(d_\triangle p)=\sum_i(p_j+p_k)Y_i,
$$
$$
\sum_i p_iY_i=L+\frac{C_p\Lambda}{2}.
\tag{5}
$$

令 $g_i=DP(p)[e_i]$、$h_i=DN_M(p)[e_i]$，并令
$h_i^\triangle=DN_{M_\triangle}(p)[e_i]$。原(2)给
$$
g_i=\frac32a_ir_i.
\tag{6}
$$
对三角二次，完整梯度为
$$
h_i^\triangle
=a_i\left[(d_{\triangle,i}-\Lambda/2)p_i
-\tau(d_\triangle p)-\mu d_{\triangle,i}
+\Lambda\mu+\frac12(D_\triangle p)_i\right].
\tag{7}
$$
这里最后一项保留。利用
$$
a_i d_{\triangle,i}=\Lambda/2-Y_i
$$
及(5)，逐边化简得到一个未取任何 P/N/mean 商的短身份：
$$
\boxed{4h_i^\triangle
=\beta_i(\Lambda p_i-2L)-2C_pY_i.}
\tag{8}
$$

(1) 的交叉块在对 X 求梯度时保持 p 固定。对 $X_D=0$，其二次函数准确为
$$
N_{pe_D^{\mathsf T}+e_Dp^{\mathsf T}}(X)
=d\left[\frac12\tau(pX^2)-\frac{\mu}{2}\tau X^2
-\tau X\,\tau(pX)+\mu(\tau X)^2\right].
$$
在 $X=p$ 求导，得
$$
\boxed{h_i=h_i^\triangle+\frac{2d\delta}{3}g_i.}
\tag{9}
$$
因此没有把依赖 p 的矩阵一起对 p 求导。

## 3. 原 D mean 的全部误差

原 $E_D$ 的既刊完整身份是
$$
E_D=\delta(2L-R\delta J).
\tag{10}
$$
取
$$
G=\sum_i g_i=-\frac32dJ,\qquad H=\sum_i h_i.
$$
由完整原梯度而非只在 $E_D=0$ 的点集，4067 给
$$
\boxed{H=-\frac{\delta J}{4}-\frac{c_d}{4\delta}E_D.}
\tag{11}
$$
定义同一原法向行
$$
\ell_i=Gh_i-Hg_i.
\tag{12}
$$
于是 $\sum_i\ell_i=0$ 字面成立。由(9)、(11)，
$$
h_i^\triangle-\frac{\delta Rc_d}{6d}g_i
=\frac{\ell_i}{G}-\frac{c_dE_Dg_i}{4\delta G}.
\tag{13}
$$

现在定义三个新的完整行
$$
\boxed{
F_i=2dC_pY_i-d\beta_i(\Lambda p_i-R\delta J)
+\delta Rc_d a_ir_i.}
\tag{14}
$$
代(8)、(10)、(13)，得到
$$
\boxed{
F_i=\frac8{3J}\ell_i
-\left(\frac{d\beta_i}{\delta}
+\frac{c_da_ir_i}{\delta J}\right)E_D.}
\tag{15}
$$
不带任何这些逆的版本为
$$
\boxed{
3\delta J F_i
=8\delta\ell_i-3(dJ\beta_i+c_da_ir_i)E_D.}
\tag{16}
$$
这是整个原参数环中的普通恒等式，包含全部 D mean 误差。

## 4. κjet 与两差理想：不反任何单差

取 $u_p=p_C$，$\Delta_A=p_A-p_C$，$\Delta_B=p_B-p_C$。这里 $u_p$ 与原图的条件 $u=0$ 不同。置
$$
T_c=P(u_p,u_p,u_p,0)=-\frac{dnR}{2}u_p^3.
$$
它是旧单位。用有限多项式差商定义 $C_A,C_B$：
$$
P(p_A,p_B,p_C,0)-P(p_C,p_B,p_C,0)=C_A\Delta_A,
$$
$$
P(p_C,p_B,p_C,0)-T_c=C_B\Delta_B.
$$
这两式用差幂定义，不反 $\Delta_A$ 或 $\Delta_B$。令
$$
U_A=-C_A/T_c,\qquad U_B=-C_B/T_c.
$$
准确有
$$
\boxed{U_A\Delta_A+U_B\Delta_B=1-\Pi/T_c.}
\tag{17}
$$
旧 $\kappa_{\rm jet}$ 的原定义正是
$$
\kappa_{\rm jet}=U_B\ell_A-U_A\ell_B.
\tag{18}
$$

对齐次 P/N 用 Euler，且 $p_D=0$，得到
$$
\mathcal E=2G\mathcal N-3H\Pi
=\Delta_A\ell_A+\Delta_B\ell_B.
\tag{19}
$$
于是
$$
\boxed{
\ell_A=U_A\mathcal E+\Delta_B\kappa_{\rm jet}
+\frac{\Pi}{T_c}\ell_A,}
$$
$$
\boxed{
\ell_B=U_B\mathcal E-\Delta_A\kappa_{\rm jet}
+\frac{\Pi}{T_c}\ell_B,\qquad
\ell_C=-\ell_A-\ell_B.}
\tag{20}
$$
右端含 $\Pi\ell_i/T_c$ 是合法的普通原来源乘子，不是循环求逆。特别
$\ell_i\in(\Pi,\mathcal N,\kappa_{\rm jet})$，且没有支付任何单差。

## 5. 两个字面兼容式与完整四理想等价

由(4)及 $a_A+a_B+a_C=n$，
$$
\sum_i\beta_i=c_d,\qquad
\sum_i\beta_ip_i=C_p,\qquad
\sum_i a_ir_i=-dJ,\qquad
\sum_i a_ip_ir_i=2\Pi.
\tag{21}
$$
因此从(14)或(15)逐项得
$$
\boxed{\sum_iF_i=0,}
$$
$$
\boxed{\sum_i p_iF_i
=2\delta\Pi-8d\mathcal N-\frac{dC_p}{\delta}E_D.}
\tag{22}
$$
第二式同样可正乘 $\delta$ 成无逆多项式身份。

由 $\sum_iF_i=0$，
$$
\boxed{
\mathcal N=
\frac{2\delta\Pi-dC_pE_D/\delta-\Delta_AF_A-\Delta_BF_B}{8d}.}
\tag{23}
$$
逆回 κ 时，不需要求新的二乘二 determinant。由(15)，
$$
\ell_i=\frac{3J}{8}F_i+
\frac{3(dJ\beta_i+c_da_ir_i)}{8\delta}E_D,
$$
故
$$
\boxed{
\begin{aligned}
\kappa_{\rm jet}={}&
\frac{3J}{8}(U_BF_A-U_AF_B)\\
&+\frac{3}{8\delta}
\left[U_B(dJ\beta_A+c_da_Ar_A)
-U_A(dJ\beta_B+c_da_Br_B)\right]E_D.
\end{aligned}}
\tag{24}
$$
这里 $r_A,r_B$ 是(4)的二次值，不是 D 分歧的两个原子式。

(15)、(20)给一个理想方向；(23)、(24)给另一方向。因此在仅有旧单位的原局部化中，
$$
\boxed{
(E_D,\Pi,\mathcal N,\kappa_{\rm jet})
=(E_D,\Pi,F_A,F_B)
=(E_D,\Pi,F_A,F_B,F_C).}
\tag{25}
$$
它保所有幂零厚度，且没有使用 $\kappa_{\rm jet}$ 或真实 D 分歧行的逆。

## 6. 三条边逐个恢复，保持同一个 Λ

因为 $2dC_p$ 是旧单位，定义
$$
Y_i^\circ=
\frac{d\beta_i(\Lambda p_i-R\delta J)-\delta Rc_da_ir_i}
{2dC_p}.
\tag{26}
$$
字面
$$
\boxed{Y_i-Y_i^\circ=\frac{F_i}{2dC_p}.}
\tag{27}
$$
由(22)第一式，
$$
\boxed{2\sum_iY_i^\circ=\Lambda}
\tag{28}
$$
在未施 $F_i=0$ 前就成立。因此恢复不制造另一自由 $\Lambda$，也不移动同一真实矩阵的迹。

真实边的恢复误差为
$$
(M_\triangle)_{jk}-\frac{Y_i^\circ}{a_ja_k}
=\frac{F_i}{2dC_pa_ja_k}.
\tag{29}
$$
所有三条实际 K 边必须同时保留，不能恢复两条后丢掉第三条。

## 7. 真实 w 来源再给整个矩阵的同尺度模型

沿同三个实际邻值 v 的插值，p 的唯一表达是
$$
p_i=t_0+t_1v_i+g_D(v_i^2-v_i).
\tag{30}
$$
这是原三乘三 Vandermonde 的 Cramer 定义，分母只含已付邻值差。真实尺度定义保
$$
\epsilon_\gamma=\gamma-\lambda^2\gamma_w^2\delta g_D.
$$
已有普通付款不把 $g_D$ 当自由非零头。

4060 的完整原行是
$$
\mathcal R_D=dRg_D\delta+2n\Lambda,\qquad
z\mathcal R_D=\mathcal E_{\rm mom}-4N_w,
\quad N_w=N_M((v,0)).
\tag{31}
$$
所有原误差在下一节重列。令
$$
\Lambda_\delta=-\frac{dRg_D\delta}{2n},
$$
$$
\boxed{
\overline Y_i=
-\frac{R}{2dC_p}
\left[d\beta_i\left(J+\frac{dg_Dp_i}{2n}\right)
+c_da_ir_i\right].}
\tag{32}
$$
代(26)、(31)直接有
$$
\boxed{
Y_i-\delta\overline Y_i
=\frac{F_i}{2dC_p}
+\frac{\beta_ip_i}{4nC_p}\mathcal R_D.}
\tag{33}
$$

定义显示矩阵 $\overline M$：对角为0，D 边为
$\overline M_{iD}=\overline M_{Di}=p_i$，三角边为
$\overline M_{jk}=\overline Y_i/(a_ja_k)$。那么(33)准确给整个
$M-\delta\overline M$ 的每个条目：D 边与对角误差为0，三角边误差为(33)除以 $a_ja_k$。
所以只有在保全部这些原行后，才有
$$
\boxed{M=\delta\overline M.}
\tag{34}
$$
这是同一实际尺度的恢复，绝不是把 $\delta$ 或物理 K 共同缩放规范成1。

活动 K4 的三条原三角边均为旧单位，故 $Y_i$ 为旧单位。在此 κ 面及 $\mathcal R_D=0$ 上，每个 $\overline Y_i$ 都可普通付款：若 $u_iY_i=1$ 表示旧付款在原商中的像，则(33)给
$$
1=(u_i\delta)\overline Y_i
+u_i\left(\frac{F_i}{2dC_p}
+\frac{\beta_ip_i}{4nC_p}\mathcal R_D\right).
\tag{35}
$$
若旧付款带恢复误差，把该误差完整加回右端即可。这里没有按点挑某一边或某个未知线性头。

## 8. 全部真实 P/H、mean、矩与尺度费用

原多项式的准确规范为
$$
\widehat F_P(t)=\lambda^3P(Q(t))+R_0(t)^3,\qquad
\widehat F_H(t)=2\lambda^3N_M(Q(t))+C_mR_0(t)^2,
$$
$$
R_0(t)=\epsilon_0t^5+r_4t^4+\cdots,\qquad
C_m=1+2\epsilon_m,\quad\epsilon_m=M_1+d\delta\epsilon_0.
$$
于是
$$
\boxed{
\Pi=\frac{\widehat F_{P,15}-\epsilon_0^3}{\lambda^3},
\qquad
\mathcal N=\frac{\widehat F_{H,10}-C_m\epsilon_0^2}{2\lambda^3}.}
\tag{36}
$$
原非邻行是
$$
U_D^{\rm phys}=\lambda\gamma_w^2\delta\epsilon_0.
\tag{37}
$$
故所有 $\epsilon_0$、平方与立方项都有同一原来源，不裸删 $\epsilon_m$。

真实 D mean 沿原五列的旧单位左逆：若全部六 mean 的原向量为 $\mathcal B$，其恢复坐标为 $b_i$，则
$$
Q_2^M=-\frac14\sum_i b_i,\qquad
E_D=4Q_2^M-\frac{b_D}{d},\qquad
E_D^{\rm phys}=\lambda^4\gamma_w^4E_D.
\tag{38}
$$
这给(10)、(15)、(23)中的每个 $E_D$ 倍的准确原 mean 返回。

为明确(31)，沿4060定义
$$
M_j=\tau_\triangle v^j-\frac12,\quad
g_1=\sum_i v_i-1,\quad
g_2=\sum_{i<j}v_iv_j-2nz,\quad
g_3=v_Av_Bv_C-z,
$$
$$
E_{0v}=M_2-2M_1-2M_1^2,
$$
$$
E_e=-M_3+(1-2nz)M_2+zM_1
+g_1\tau_\triangle v^3-g_2\tau_\triangle v^2+g_3\tau_\triangle v.
$$
同一原有限矩返回为
$$
\begin{aligned}
\mathcal E_{\rm mom}={}&
-g_2\Lambda+2g_1\tau_\triangle(vd_\triangle)\\
&+2d\delta[t_0(M_2-M_1)+t_1(M_3-M_2)+g_DE_e]\\
&-4M_1\tau_\triangle((d_\triangle+d\delta p)v)-2F_ME_{0v}.
\end{aligned}
\tag{39}
$$
每个 $M_j,g_j$ 的原矩、特征式或定义误差来源沿4060保留。$g_D$ 的 Cramer 定义与 $\epsilon_\gamma$ 也保留；不能借把它们设成新的自由参数消去费用。

令 $B_N$ 是 $N_M$ 的对称半极化。因为 $Q(0)=(v,\delta\epsilon_0)$，真实 H 常数给
$$
\boxed{
2\lambda^3N_w=
\widehat F_{H,0}
-4\lambda^3\delta\epsilon_0 B_N((v,0),e_D)
-2\lambda^3\delta^2\epsilon_0^2N_M(e_D).}
\tag{40}
$$
(31)、(37)、(39)、(40)把 $\mathcal R_D$ 返回原 H 常数、原非邻行与实际矩/定义来源；不存在额外的 w 二次零假设。

## 9. 其余原式的有限运输，不丢固定 K 或厚度

令 $Y^*=\delta\overline Y$。对任意已按旧单位清分母的实际多项式
$F(Y)=\sum_\alpha c_\alpha\prod_iY_i^{\alpha_i}$，有字面有限差商
$$
F(Y)-F(Y^*)=\sum_i(Y_i-Y_i^*)D_iF,
$$
$$
D_iF=
\sum_\alpha c_\alpha
\left(\prod_{j<i}(Y_j^*)^{\alpha_j}\right)
\left(\prod_{j>i}Y_j^{\alpha_j}\right)
\sum_{r=0}^{\alpha_i-1}Y_i^{\alpha_i-1-r}(Y_i^*)^r.
\tag{41}
$$
空和为0。代(33)，每个差项都是 $F_i,\mathcal R_D$ 的显示普通倍数。

因此全部三条真实 K 边、所有其余 P/H 系数、原活动与零点 mean、物理尺度定义、邻值/权/位置关系均可依(41)同点运输。原等式和运输式在保这些完整恢复误差后双向等价，不能只留下抽取出的必要 scalar。对带已付单位逆的原表达，先取其实际旧单位共同分母再用(41)；旧付款的误差按有限差幂接回。

本次纯证明没有执行新的消元、范数、目标成员计算或旧冻结尾。新的整个 κ 面输入是(25)、(33)及全部仍在的原固定 K/位置/权/尺度/梯度条件。D 面的独立 FIRST 和 κ 面各自的普通范围保持明确；没有从 $\kappa_{\rm jet}D_{\rm det}\in I$ 直接删掉任何因子或相交幂零。
