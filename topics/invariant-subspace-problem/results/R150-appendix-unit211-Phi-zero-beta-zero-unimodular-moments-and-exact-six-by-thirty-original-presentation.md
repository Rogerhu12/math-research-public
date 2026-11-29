# 正确 Phi 整个 beta 零面：原矩的幺模二次化与精确自由六元、三十列呈示

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：已证明，纯纸面。** 本篇在已实际返回的原首一 $\lambda^3$ 上给出一个新的全权幺模消元：不反演该三次原来源的任何单个乘子，就把三个原矩 $E_2,E_3,NV$ 换成 $E_2,q_\lambda$ 和一个二次余式。与原均值和 N1 合并后，整个七原必要商是一个真实自由六元环境的商，具有精确 $6\times30$ 原列呈示。所有新头零点、$H_{48}=0$ 及非约化纤维都保留。

本篇没有执行新数学源，也没有把 Fitting 理想与消去理想写成相等。

## 1. 同一范围与已成原定义

使用[实际 H48、原首一三次与长度界](R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-moment-H48-and-length-20160.md)的同一当前图：正确 $\Phi=0$、物理 $D\ne0$ 的第二 NV 头内 $\beta=b_N=0$。保持
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q,
$$
$$
A=\mathbb Q[u,Q,U^{-1}],\quad
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                          \tag{1}
$$
全部单位范围和来源均与所引实际论文相同；这里不另反演 $u,\lambda,t,D,H_{48}$ 或任何新几何头。

同点恢复为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad
w=\lambda-1-T,
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=(\theta V-mW_1)/M,\qquad y=(\ell W_1-uV)/M.                \tag{2}
$$
$f,\sigma,T$ 对 $\lambda$ 仿射且不含 $t$。原七式固定为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_7=(F)\subset A[\lambda,t].                                \tag{3}
$$

记
$$
c=\frac{2P_{02}}{T_0(J-Q)},\qquad
\mathcal H=
\begin{pmatrix}
\ell-2&0&\ell-4&c(J\ell-T_0)\\
-2m&\ell-2&-3m&-cJm\\
\ell\delta&-2m&3\ell\delta&-c\delta(J\ell-T_0)\\
0&\ell\delta&-m\delta&cJm\delta
\end{pmatrix},                                             \tag{4}
$$
$$
\Delta_H=2P_{02}m\delta(3-2\ell),\qquad
v=\operatorname{adj}(\mathcal H)e_0/\Delta_H.
$$
$\Delta_H\in A^\times$。四个原逆坐标及以下完整原式已由唯一 run 46203163894 实际返回：
$$
q_\lambda=\gamma E_2+v_2E_3+v_3NV
=\lambda^3+q_2\lambda^2+q_1\lambda+q_0,\qquad
\gamma=v_0\lambda+v_1\sigma+2v_3f,\quad q_i\in A.             \tag{5}
$$
$\gamma$ 对 $\lambda$ 仿射。本篇不重新计算该行列式、参数、原四列或因式分解。

## 2. 两个原三次乘子的全权单位组合

令
$$
Z=\ell\delta-2M.
$$
直接展开 (4) 中定义 $v_3$ 的那个三阶余子式，得到
$$
\det
\begin{pmatrix}
-2m&\ell-2&-3m\\
\ell\delta&-2m&3\ell\delta\\
0&\ell\delta&-m\delta
\end{pmatrix}
=2m\delta\{-2m^2+\ell\delta(2\ell-1)\}.
$$
因 $M=\ell^2\delta-m^2$，且该余子式的伴随符号为负，
$$
v_3=\frac{2m^2-\ell\delta(2\ell-1)}
           {P_{02}(3-2\ell)}
=\frac{Z}{P_{02}(3-2\ell)}.                                 \tag{6}
$$
同样，定义 $v_2$ 的余子式为
$$
\det
\begin{pmatrix}
-2m&\ell-2&-cJm\\
\ell\delta&-2m&-c\delta(J\ell-T_0)\\
0&\ell\delta&cJm\delta
\end{pmatrix}
=2cm\delta(JZ+\ell\delta T_0),
$$
故
$$
v_2=\frac{c(JZ+\ell\delta T_0)}{P_{02}(3-2\ell)}.
$$
于是得到完整纯权身份
$$
v_2-cJv_3
=\frac{c\ell\delta T_0}{P_{02}(3-2\ell)}
=\frac{2\ell\delta}{(J-Q)(3-2\ell)}
=:d.                                                       \tag{7}
$$
$d\in A^\times$，其显示逆为
$$
d^{-1}=\frac{(J-Q)(3-2\ell)}{2\ell\delta}.
$$
这只使用 (1) 的原单位，特别是 $J-Q=-4s^2$。没有反演 $Z,v_2$ 或 $v_3$。两者可以各自为零；(7) 保证它们的理想仍为全环。

## 3. 真幺模替换与一个二次原矩余式

定义新的完整原组合
$$
W=NV+cJ E_3.
$$
对三次原式的一次系数变换是
$$
\binom{q_\lambda-\gamma E_2}{W}
=
\begin{pmatrix}v_2&v_3\\cJ&1\end{pmatrix}
\binom{E_3}{NV},\qquad
\det\begin{pmatrix}v_2&v_3\\cJ&1\end{pmatrix}=d\in A^\times.  \tag{8}
$$
所以在整个 $A[\lambda,t]$ 中
$$
(E_2,E_3,NV)=(E_2,q_\lambda,W).                              \tag{9}
$$
这是精确理想等式，不只是固定复点零集等价。

由完整 $\beta=0$ 恢复，$E_3,NV$ 均不含 $t$，且 $\lambda$ 次数至多三。令
$$
w_3=[\lambda^3]W,\qquad r_W=W-w_3q_\lambda.
$$
则 $\deg_\lambda r_W\le2$，并有全部原标签
$$
r_W=-w_3\gamma E_2+(cJ-w_3v_2)E_3+(1-w_3v_3)NV.             \tag{10}
$$
逆向公式也完整：
$$
E_3=d^{-1}\{(1-v_3w_3)q_\lambda-\gamma E_2-v_3r_W\},
$$
$$
NV=r_W+w_3q_\lambda-cJ E_3.                                 \tag{11}
$$
因此
$$
(E_2,E_3,NV)=(q_\lambda,E_2,r_W)                             \tag{12}
$$
在所有权点同时成立。没有除 $w_3$、$1-v_3w_3$ 或 $r_W$ 的首项；即使 $W$ 实际降次，定义仍不变。

## 4. 其余原式的同点低次代表

由[原 beta 零面均值呈示](R150-appendix-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-finite-weight-support-and-length-22260.md)，原 $E_1$ 的 $t^2$ 头为
$$
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times,\qquad
q_t=E_1/a_E=t^2-c_2(\lambda)t-c_0(\lambda),                  \tag{13}
$$
其中 $\deg_\lambda c_2\le1$，$\deg_\lambda c_0\le2$。

原仿射恒等式
$$
N_1-2sE_1=a_N+b_Nt
$$
在当前 $\beta=b_N=0$ 上成为不含 $t$ 的多项式。它的 $\lambda$ 次数至多三，直接来自完整 N1 的三次性和 (2) 的仿射恢复。令
$$
\nu=[\lambda^3](N_1-2sE_1),\qquad
r_N=N_1-2sE_1-\nu q_\lambda.                                \tag{14}
$$
则 $\deg_\lambda r_N\le2$。若该三次系数本来为零，定义就是 $\nu=0$，不另开分支。

两个真正偶、奇均值的总 $(\lambda,t)$ 次数均至多二。令
$$
k_e=[t^2]E_{B,e},\quad k_o=[t^2]E_{B,o},\qquad k_e,k_o\in A,
$$
$$
r_e=E_{B,e}-k_eq_t=p_e(\lambda)+h_e(\lambda)t,
$$
$$
r_o=E_{B,o}-k_oq_t=p_o(\lambda)+h_o(\lambda)t.                \tag{15}
$$
这里
$$
\deg p_e,\deg p_o\le2,\qquad\deg h_e,\deg h_o\le1.
$$
这只是单首一 $t^2$ 的普通除法；不倒 $h_e,h_o$。

记五个种子
$$
\mathcal R=(E_2,r_W,r_N,r_e,r_o).                             \tag{16}
$$
由 (10)、(14)、(15) 正向原标签，及 (11)、$E_1=a_Eq_t$、
$N_1=r_N+2sE_1+\nu q_\lambda$、两个均值的逆向恢复，完整得到
$$
I_7=(q_\lambda,q_t,E_2,r_W,r_N,r_e,r_o).                      \tag{17}
$$
每个方向都在同一个 $A[\lambda,t]$ 内，不通过点集推理。

## 5. 自由六元环境的真实两个动作

先令
$$
C=A[\lambda]/(q_\lambda),\qquad
S=C[t]/(q_t).
$$
由于两个除式顺次首一，$S$ 确为 $A$ 上自由六元代数。固定基序
$$
\mathcal B=(1,\lambda,\lambda^2,t,\lambda t,\lambda^2t).       \tag{18}
$$
这不是说原七式商自由。

对前三基，乘 $\lambda$ 的实际矩阵是
$$
L=
\begin{pmatrix}
0&0&-q_0\\
1&0&-q_1\\
0&1&-q_2
\end{pmatrix}.
$$
令 $C_0=c_0(L)$、$C_2=c_2(L)$。在 (18) 上两个乘法动作为
$$
\Lambda=
\begin{pmatrix}L&0\\0&L\end{pmatrix},\qquad
\mathcal T=
\begin{pmatrix}0&C_0\\I_3&C_2\end{pmatrix}.                   \tag{19}
$$
方向可直接从
$$
t(x+ty)=c_0y+t(x+c_2y),\qquad x,y\in C
$$
读出。由于 $C_0,C_2$ 都是 $L$ 的多项式，
$$
[\Lambda,\mathcal T]=0,\quad q_\lambda(\Lambda)=0,\quad
\mathcal T^2-c_2(\Lambda)\mathcal T-c_0(\Lambda)=0.
$$
这些是自由六元环境里的真实乘法，不借用非自由三元余商的任意矩阵提升。

将 (16) 的五个唯一代表写成六坐标列 $g_i$。每个标量二次的列形如 $(p_0,p_1,p_2,0,0,0)^t$；两个均值列为 $(p_0,p_1,p_2,h_0,h_1,0)^t$。定义完整三十列
$$
\mathcal M=
[\,g_i,\Lambda g_i,\Lambda^2g_i,
  \mathcal T g_i,\Lambda\mathcal T g_i,\Lambda^2\mathcal T g_i
 \ :\ 1\le i\le5\,].                                       \tag{20}
$$

**精确呈示：**
$$
A[\lambda,t]/I_7\ \cong\ \operatorname{coker}_A(\mathcal M).
                                                                    \tag{21}
$$
证明：由 (17)，左端是 $S/(\mathcal R)$。任意乘子在真实自由模 $S$ 中唯一写成六基 (18) 的线性组合，因此理想 $(\mathcal R)$ 恰为 (20) 的 $A$ 列模。不存在遗漏的高次倍数。这个列模也由真实 $\Lambda,\mathcal T$ 作用保持，因为它本来是 $S$ 的理想。

所有列的原来源可以按普通除法完整运输：乘 $\lambda$ 或 $t$ 后产生的 $q_\lambda,q_t$ 商，用 (5)、(13) 加回七原标签即可。这样无需假定某个三元重写系统合流，也无需把未知头列选作基。

## 6. 消去理想、Fitting 支持与固定权纤维

记
$$
B=A[\lambda,t]/I_7,\qquad
\mathfrak J=I_7\cap A,\qquad
\mathfrak F=I_6(\mathcal M).
$$
因为 $B$ 是含单位的 $A$ 代数，
$$
\mathfrak J=\operatorname{Ann}_A B.
$$
确切包含为
$$
\mathfrak J^6\subseteq\mathfrak F\subseteq\mathfrak J.        \tag{22}
$$
右侧由每个 $6\times6$ 子矩阵的伴随恒等式。左侧可直接看出：任取 $a_1,\ldots,a_6\in\mathfrak J$，每个 $a_je_j$ 属于 $\operatorname{im}\mathcal M$，因而有
$$
\operatorname{diag}(a_1,\ldots,a_6)=\mathcal M V.
$$
Cauchy–Binet 给 $\prod_j a_j\in I_6(\mathcal M)$；这些乘积生成 $\mathfrak J^6$。没有由此断言两个理想相同。

在任一复权点，$B$ 的纤维非零当且仅当 (20) 的秩小于六，也就是所有六阶最大子式同时为零。因它是有限维复代数，非零又等价于五个同点种子与两个首一式具有共同 $(\lambda,t)$ 根。该等价仅针对当前七原必要系统，不提升为完整物理系统的充分性。非约化长度由真实商保留。

## 7. 对下一整个常数域输入的用途

另行登记的同 $Q$ 唯一首次源尚未给出纯 $u$ cover；本节只说明未来获得新原 cover 时的完整接口。若下一真实返回给
$$
C(u)=c\prod_\nu\phi_\nu(u)^{e_\nu}
$$
及完整原来源，则逐整个 $K_\nu=\mathbb Q[u]/(\phi_\nu)$ 处理所有嵌入。对实际同 $Q$ 原 gcd 得到的首一 $g(Q)$，保完整代数
$$
R_\nu=K_\nu[Q]/(g),\qquad d_Q=\deg g,
$$
包括其全部重根；只有逐项真逆乘回后才使用旧权单位。

(18) 经基变换给 $R_\nu$ 上真实自由六元环境，展开为 $K_\nu$ 上 $6d_Q$ 元环境。精确原理想只需五种子乘这全部 $6d_Q$ 基，即 $30d_Q$ 个列；不必误当自由的原三元商，也不需额外反演任一 $Q$ 主元。

物理
$$
D=\ell(2\lambda^2-2\lambda+1)-T^2
$$
在 (2) 中是不含 $t$ 的二次多项式，其动作可由 $D(L)$ 给出。若在完整有限原商中，某个 $D^j$ 真正返回原列模，则仅在原 $D\ne0$ 物理范围关闭该域；没有倒 $D$ 的范数。若 $D$ 在该有限商上幂零，其幂零指数至多该商维数，因而至多 $6d_Q$。这为未来预先固定的正幂目标提供一个有限上界，不是已经完成的返回。

只有全部原列坐标及七原标签的实际单位或正目标返回，才能关闭对应整域。若有未返回的常数域或纯权极点，它们必须继续完整保留。本篇完成的是 (7)、(12)、(17)、(21)、(22) 的纯代数证明，不包含新的计算成功声明。
