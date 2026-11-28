# 原 Haar 标量移位平方根的真实图：统一逃逸柱估计与强图零极限

日期：2026-11-29（Asia/Taipei）  
会话：Astra-ISP-8542378f-20261127

## 1. 对象与结论

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$；这里不是负整数边界移位。对 $\lambda\ne0$，取任一标量平方根 $\rho_\lambda^2=-\lambda$，定义同一原算子的解析芽平方根
$$
R_\lambda=\rho_\lambda\sum_{n=0}^{\infty}
\binom{1/2}{n}(-C/\lambda)^n,\qquad R_\lambda^2=C-\lambda I.                 \tag{1}
$$
每个级数都在原算子范数中收敛；两个分支只差符号。本文的图顺序是
$$
\mathcal G_\lambda=\{(h,R_\lambda h):h\in H\}\subset H\oplus H.              \tag{2}
$$

**定理。** 对每个固定 $\xi\in H\oplus H$，两个分支同时满足
$$
\liminf_{\lambda\to0,\ \lambda\ne0}
\operatorname{dist}(\xi,\mathcal G_\lambda)\ge \frac18\|\xi\|.              \tag{3}
$$
特别地，任意 $\lambda_n\to0$，若
$$
h_n\longrightarrow h,\qquad R_{\lambda_n}h_n\longrightarrow q
\quad\text{均为强收敛},
$$
则 $h=q=0$。结论允许相位任意变化、源 $h_n$ 随参数移动。

本文只排除 (1) 的原解析移位根图来源；不把它外推为原 $C$ 不存在其他闭稳定平方根，也不把已有有限循环块根的图极限用作这里的证明。

## 2. 原权、真回绕与切口

记该原尾的 ruler 权为 $0<a_j<1$。原权及有限头定义见
[R9 原 Haar 加一模型](R9-radial-odometer-and-nilpotent-approximants.md)，
尤其其权公式及 §3 的真实头尾截断；原全幂范数与无进位乘法另见
[R13 全归一化幂](R13-all-normalized-powers-and-binary-cluster-set.md)。令
$$
\beta_0=1,\qquad \beta_n=\prod_{k=1}^n a_{v_2(k)},\qquad
d_j=-\log\beta_{2^j}.                                                     \tag{4}
$$
原权给 $-\log a_j=\kappa_0 16^j+O(8^j+j+1)$，其中固定尾的
$\kappa_0=(1400/15)16^{m_0}>0$。周期计数直接给
$$
d_j=-\log a_j+\sum_{i<j}2^{j-i-1}(-\log a_i)
=\frac{15\kappa_0}{14}16^j+O(8^j),\qquad
\frac{d_j}{d_{j-1}}\longrightarrow16.                                    \tag{5}
$$
这里只使用正首常数，不改变原权的归一化。

对 $0\le r<2^j$，ruler 身份还给
$\beta_{2^j+r}=\beta_{2^j}\beta_r$，故
$$
\log\beta_i=-\sum_{j:\ i_j=1}d_j
\quad\text{当 }i=\sum_j i_j2^j.                                         \tag{6}
$$

取 $D=2^L$，用归一化柱基 $e_0,\ldots,e_{D-1}$ 分解
$H=\mathbb C^D\otimes H_{\rm tail}$。原 $C$ 的所有内部边为
$$
e_i\otimes x\longmapsto
\frac{\beta_{i+1}}{\beta_i}e_{i+1}\otimes x\quad(i<D-1),
$$
末边为 $e_{D-1}\otimes x\mapsto e_0\otimes C_{\rm tail}x$，且
$\|C_{\rm tail}\|=a_L$。因此
$$
C/\lambda=S_\lambda J_Q S_\lambda^{-1},\quad
S_\lambda=\operatorname{diag}(\beta_i/\lambda^i),\quad
Q=\frac{\beta_{D-1}}{\lambda^D}C_{\rm tail},                               \tag{7}
$$
其中 $J_Q$ 的内部边为恒等，末边为 $Q$；特别地
$$
J_Q^D=I_D\otimes Q,\qquad
\|Q\|=\frac{\beta_D}{|\lambda|^D}.                                       \tag{8}
$$
这个 $Q$ 是完整原尾，不是删去 carry 的有限矩阵。

写 $t=\log(1/|\lambda|)$。固定一个足够大的起始 $L_0$。对充分小的 $|\lambda|$，取 $L\ge L_0$ 中首个满足
$$
Dt\le(1-D^{-1})d_L                                                     \tag{9}
$$
的切口。由 (5)，切口存在，$\lambda\to0$ 时 $L\to\infty$，故此时 $L>L_0$。
上一切口不满足 (9)，所以
$$
\frac D2t>(1-2/D)d_{L-1},\qquad
\|Q\|\le e^{-d_L/D}.                                                     \tag{10}
$$
并且存在只依赖原尾的常数 $c_1,c_2>0$，使
$$
c_1D^4\le Dt\le c_2D^4,\qquad d_L/D\ge c_1D^3                            \tag{11}
$$
对全部充分大的这些切口成立。

令
$$
w_i=\log(\beta_i/|\lambda|^i)
=\sum_{j:\ i_j=1}b_j,\qquad b_j=2^jt-d_j.                                \tag{12}
$$
由 (10)，$b_{L-1}\ge-2t$。由 (5) 可先取固定起点，使
$d_j/d_{j-1}\ge12$；再令切口足够大，即得所有 $j<L-1$ 的 $b_j>0$。
有限多个更低 $j$ 也因 $t\to\infty$ 而为正。

对 $r=2,3,4$，(10) 与连续的比率 $12$ 给
$$
b_{L-r}\ge Dt\left(2^{-r}-12^{-(r-1)}\right)\ge Dt/18.                    \tag{13}
$$
以下均取 $D\ge128$ 并使上述有限起点条件成立。

## 3. 一个实际可逆的图坐标块

定义
$$
F=\{0\le i<D:w_i\le Dt/32\},\qquad k=|F|,\qquad
E=\{D-k,\ldots,D-1\}.                                                    \tag{14}
$$
因为 $w_i\le it$，$F$ 含 $0\le i<D/32$。如果第 $L-2,L-3,L-4$
位中任何一位等于 $1$，则由 (13)
$$
w_i\ge Dt/18-2t>Dt/32.
$$
故
$$
D/32\le k\le D/8,\qquad \max F<9D/16,\qquad \min E\ge7D/8.                \tag{15}
$$
所有 $e\in E$ 的第 $L-2$ 位为 $1$，且
$b_{L-2}\ge Dt/6$，所以
$$
w_e-t/2\ge Dt/6-\tfrac52t\ge Dt/8>Dt/32.                                \tag{16}
$$

先令 $J_0$ 为长度 $D$ 的普通幂零移位，并置
$$
H_0=(I-J_0)^{1/2}=\sum_{n=0}^{D-1}c_nJ_0^n,\qquad
c_n=(-1)^n\binom{1/2}{n}.                                                \tag{17}
$$
$c_0=1$，而对 $n\ge1$，
$$
c_n=-\frac{\operatorname{Cat}_{n-1}}{2^{2n-1}}
=-\frac1\pi\int_0^1 x^{n-3/2}(1-x)^{1/2}\,dx.                            \tag{18}
$$
$H_0[E,F]$ 的每个指标差均严格正。因为 $E$ 是连续的 $k$ 个整数，
其行列式经积分行列式恒等式写成两个广义 Vandermonde 行列式的积分：
一个的指数为 $0,\ldots,k-1$，另一个的指数为
$f_{\max}-f$（$f$ 遍历 $F$）。公共积分权是
$x^{D-k-f_{\max}-3/2}(1-x)^{1/2}/\pi$，由 (15) 为有限正权。
这些指数互异、非负。
在 $0<x_1<\cdots<x_k<1$ 上，两个行列式各有固定非零符号。
后一事实也可直接由 Rolle 归纳证明：含 $k$ 个互异非负整数幂的
非零线性组合至多有 $k-1$ 个正零点。故
$$
M_0:=H_0[E,F]\quad\text{可逆}.                                         \tag{19}
$$

这里还保留一个明确的费用。每个 $c_n$ 的分母整除 $2^{2D}$，
所以非零 $\det M_0$ 的绝对值至少 $2^{-2Dk}$。
又 $\sum_{n\ge0}|c_n|=2$，故 $\|M_0\|\le2$。奇异值乘积给
$$
\|M_0^{-1}\|\le2^{2Dk+k-1}\le 2^{3D^2}=:A_D.                             \tag{20}
$$
这一步没有把原物理相似度量替换为无权范数；它只是随后图坐标
中未加行权的有限系数块估计。

## 4. 保留完整 tail 的图行估计

由 (8)、(10)，$J_Q$ 是收缩。定义
$$
H_Q=(I-J_Q)^{1/2}=\sum_{n\ge0}c_nJ_Q^n.
$$
该级数绝对范数收敛，$\|H_Q\|\le2$。当 $n<D$，
$\|J_Q^n-J_0^n\|\le n\|Q\|$；当 $n\ge D$，
$J_0^n=0$ 且 $\|J_Q^n\|\le\|Q\|$。因此
$$
\|H_Q-H_0\otimes I\|\le2D\|Q\|.                                        \tag{21}
$$
由 (10)、(11)、(20)，$2D\|Q\|A_D\to0$。Neumann 公式于是使
$M_Q=H_Q[E,F]$ 在真实尾空间上可逆，且
$$
\|M_Q^{-1}\|\le2A_D.                                                    \tag{22}
$$

去掉 (7) 的对角相位及 $\rho_\lambda$ 的全局相位只需两个酉变换；
它们均与每个柱坐标投影交换。变换后的真实图具有参数式
$$
(h,q)=
\begin{pmatrix}
D_w\\ |\lambda|^{1/2}D_wH_Q
\end{pmatrix}z,\qquad
D_w=\operatorname{diag}(e^{w_i}).                                     \tag{23}
$$
选定的图行是全部输入行 $F^c$，再加输出行 $E$。未加行权的映射
$$
z\longmapsto(z_{F^c},(H_Qz)_E)
$$
由 (22) 可逆，逆范数至多 $8A_D$：先恢复 $z_{F^c}$，
再用 $M_Q^{-1}$ 恢复 $z_F$。由 (14)、(16)，所有选定行的真实行权
至少 $e^{Dt/32}$。

令 $G_L$ 为输入柱 $0\le i<D/64$ 的正交投影。这些行满足
$w_i\le Dt/64$，故从上述同一图行逆直接得到
$$
\boxed{\quad
\|G_Lh\|\le\varepsilon_\lambda\|(h,R_\lambda h)\|,\qquad
\varepsilon_\lambda=8\,2^{3D^2}e^{-Dt/64}\longrightarrow0.
\quad}                                                                 \tag{24}
$$
这已经是原 Hilbert 范数下的估计；(7) 中所有巨大相似因子都已作为
(23) 的真实行权参与了比较。末列 carry 则保留在 (21)–(22) 内。

## 5. 逃逸柱与强图零极限

$G_L$ 正是第 $L-6,\ldots,L-1$ 位全为 $0$ 的乘法柱投影。对固定
有限柱函数，足够高的这六个位独立，故
$$
G_L\longrightarrow 2^{-6}I\quad\text{弱算子拓扑}.                         \tag{25}
$$
通过密度，此式对整个原 Haar 空间成立。

设 $(h_n,R_{\lambda_n}h_n)\to(h,q)$ 强。由 (24) 得
$\|G_{L_n}h_n\|\to0$，故 $\|G_{L_n}h\|\to0$；但 (25) 给
$\|G_{L_n}h\|^2\to\|h\|^2/64$，所以 $h=0$。
由于
$$
(R_{\lambda_n}h_n,(C-\lambda_n)h_n)\in\mathcal G_{\lambda_n},
$$
且第二列有界，同样应用 (24) 得 $q=0$。

进一步，令 $P_\lambda$ 为 $\mathcal G_\lambda$ 的正交投影，
$x_\lambda=P_\lambda\xi$。由 $\|x_\lambda\|\le\|\xi\|$，对其两坐标分别
应用 (24) 及平方身份，得到
$$
\|(G_L\oplus G_L)x_\lambda\|
\le\varepsilon_\lambda
\sqrt{1+\max(1,\|C\|+1)^2}\,\|\xi\|.
$$
而 (25) 给 $\|(G_L\oplus G_L)\xi\|\to\|\xi\|/8$。因此
$$
\|\xi-P_\lambda\xi\|
\ge\|(G_L\oplus G_L)\xi\|-\|(G_L\oplus G_L)x_\lambda\|,
$$
证明 (3)。

## 6. 对当前同分母移动来源的准确后果

[统一平滑费用的原移位图必要条件](R267-appendix-uniform-smoothed-source-graph-necessity-and-original-shifted-roots.md)
保留了同一实际 $u(s),v$、所有整数平滑尺度 $r$ 及真实常数 $A_r$。
那里证明：若这些来源在某个固定非零第一目标 $p$ 与固定第二目标 $q$
上支付全部费用，就产生
$$
(h_n,R_{\lambda(s_n^2)}h_n)
\longrightarrow(g_0(C)^{-1}p,g_0(C)^{-1}q)
$$
的原强图极限。因为 $g_0(C)$ 是有界单位，本文定理使该条件不可能。

更定量地，保留前稿的 $D_s,K_1,K_2$，有
$$
\operatorname{dist}\bigl(
(g_0^{-1}p_*,g_0^{-1}q),\mathcal G_{\lambda(s^2)}\bigr)
\le\max(1,K_1)\sqrt{D_s\,m_{s,r}(q)}
+K_2|s|^2\|q\|.
$$
由 (3)，对每个固定 $q$，
$$
\liminf_{s\to0}\ \inf_{r\ge1}m_{s,r}(q)>0,                               \tag{26}
$$
因为 $p_*\ne0$，且 $D_s$ 有界。该结论关闭的是这条实际加权平方曲线
及其全部已支付整数逆平滑来源；不是原 $C$ 的任意平方分子、任意 flat
分母、任意闭稳定根或普通 ISP 的排除定理。后续须更换实际平方来源。
