# 正确 Phi 的 beta 零面：四个完整矩/NV 列的非零纯权原身份

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 新目标、已经证明的范围

在正确 $\Phi=0$、当前物理 $D\ne0$ 的第二完整 NV 头内，限制到整个 $\beta=b_N=0$ 支。本文给一个新的纯权必要函数
$$
F_{\rm mom}\in A\setminus\{0\},\qquad
F_{\rm mom}\in(E_2,E_3,NV)\subset A[\lambda].                  \tag{1}
$$
这里 $A$ 只是既有原权局部化，定义见 §2。函数由固定四列
$$
E_2,\quad\lambda E_2,\quad E_3,\quad NV                        \tag{2}
$$
的普通 $\lambda$ 系数矩阵行列式定义。伴随给完整原身份，合法有理权点 $(u,Q)=(2,2)$ 的手工计算给
$$
F_{\rm mom}(2,2)=21267\ne0.                                   \tag{3}
$$

这是完整原矩与完整 $NV$ 的新共同必要条件。它没有重算已经完成的两个均值 Sylvester 投影、$C_{37}$、旧 $E_2/a_N$ 同 $f$ gcd 或三规则证明门。全文是显示定义、代数恒等式及有理数纸面计算，未执行新的数学源。

非零只说明 (1) 确实定义纯权必要曲线；它不说明该函数在整个 $A$ 中为单位，不排除其零处的任何 $\lambda,t$ 原纤维。点 $(2,2)$ 只见证系数函数非零，并非原系统的物理解。

## 2. 系数环与原对象

沿[整个 beta 零面新均值支持](R150-appendix-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-finite-weight-support-and-length-22260.md)，记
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
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                            \tag{4}
$$
所有因子与前述整支相同；没有新增 $u,\lambda,t,D$ 或任何未知头的逆。$3Q-2L$ 只在第二头用已闭 $\ell=3/2$ 交集支付，$J$ 仍来自正确整个 A0 排除。

完整 $\beta=0$ 仿射恢复为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T.                                               \tag{5}
$$
这些函数对 $\lambda$ 至多一次。置 $a=\lambda-\tfrac32$、
$A_\lambda=2\lambda^2-2\lambda+1$、
$B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1$。原两矩是
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2-A_\lambda,
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3-B_\lambda.
\tag{6}
$$

使用[四原头及完整五生成证明](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)的完整原身份，定义
$$
r=\lambda^2+\lambda-\tfrac34-\delta\sigma^2,\qquad
R=a^2-\delta\sigma^2,
$$
$$
N^\sharp=2\{-rf+RE-w(ua+\theta\sigma)\}.
$$
它满足
$$
\boxed{N^\sharp=NV+2fE_2.}                                   \tag{7}
$$
式 (7) 是完整 $N_4(1,w,h,k)$ 的普通身份，保留 $E_2$ 误差；不是模矩方程的替代。其原证明包含真正 dual germ 乘法、全部 $t$ 消项，且不反演 $t,D$。故本图 $E_2$ 的 $\lambda$ 次数至多 $2$，$E_3,NV,N^\sharp$ 至多 $3$，全部不含 $t$。

## 3. 固定四列及伴随原身份

设 $e=(1,\lambda,\lambda^2,\lambda^3)^t$。令
$$
B_{ij}=[\lambda^i]P_j,\qquad
(P_0,P_1,P_2,P_3)=(E_2,\lambda E_2,E_3,NV),\quad 0\le i,j\le3,
$$
$$
F_{\rm mom}=\det B\in A.                                     \tag{8}
$$
这个普通系数定义没有取首一化、没有反演 $\lambda$ 首项，也没有去掉任何头零纤维。由
$$
(P_0,P_1,P_2,P_3)=e^tB,
$$
以及普遍伴随恒等式 $B\operatorname{adj}(B)e_0=F_{\rm mom}e_0$，若
$$
\omega=\operatorname{adj}(B)e_0,
$$
则完整原关系为
$$
\boxed{
F_{\rm mom}=(\omega_0+\lambda\omega_1)E_2+\omega_2E_3+\omega_3NV.}
\tag{9}
$$
全部 $\omega_j\in A$，所以三个原乘子只含旧权分母。在当前七原次序
$(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})$ 中，其余四个标签为零。

若以后选原多项式分子作为矩阵列，列的纯权分母只给 (8)、(9) 的已付单位倍，范围相同。进一步约除只能使用整个原身份的全部实际乘子共同因子，或已付权单位；本文未声称这种后继约除的结果已经计算。

写 $f=f_0+f_1\lambda$。由 (7)，把末列 $NV$ 换为 $N^\sharp$ 等于增加 $2f_0$ 倍第一列及 $2f_1$ 倍第二列。因此
$$
F_{\rm mom}
=\det\operatorname{coeff}_{1,\lambda,\lambda^2,\lambda^3}
 (E_2,\lambda E_2,E_3,N^\sharp).                              \tag{10}
$$
这是一项行列式不变的原列加法，不是将完整 $NV$ 从理想删去。

## 4. 一个完整有理权点见证

取 $(u,Q)=(2,2)$。由 (4)：
$$
s=1,\quad\delta=-1,\quad L=2,\quad\ell=m=1,\quad
M_n=-4,\quad M=-2,\quad bc=\tfrac12,
$$
$$
T_0=-6,\quad J=-2,\quad P_{02}=4,\quad\theta=0,\quad U=768\ne0.
\tag{11}
$$
因此这是系数环 $A$ 的合法有理点；没有为它选择任何 $\lambda$ 或 $t$ 解。

式 (5) 逐项给
$$
f=1-2\lambda,\quad E=-1-2\lambda,\quad
T=\tfrac12+3\lambda,\quad
\sigma=-2-2\lambda,\quad w=-\tfrac32-2\lambda.                 \tag{12}
$$
将 (12) 代入两条原矩 (6)，得到
$$
E_2=-\lambda^2-11\lambda-\frac{35}{4},
$$
$$
E_3=-17\lambda^3-\frac{81}{2}\lambda^2-\frac34\lambda+\frac{169}{8}.
\tag{13}
$$
另外
$$
r=5\lambda^2+9\lambda+\frac{13}{4},\qquad
R=5\lambda^2+5\lambda+\frac{25}{4}.
$$
由 (7)：
$$
N^\sharp=4\lambda^2-46\lambda-28,\qquad
NV=-4\lambda^3-38\lambda^2-59\lambda-\frac{21}{2}.
\tag{14}
$$
因此 (10) 的实际矩阵为
$$
\begin{pmatrix}
-35/4&0&169/8&-28\\
-11&-35/4&-3/4&-46\\
-1&-11&-81/2&4\\
0&-1&-17&0
\end{pmatrix}.
\tag{15}
$$
按末行展开，两个小余子式分别为
$$
\det\begin{pmatrix}
-35/4&169/8&-28\\
-11&-3/4&-46\\
-1&-81/2&4
\end{pmatrix}=\frac{23103}{4},
$$
$$
\det\begin{pmatrix}
-35/4&0&-28\\
-11&-35/4&-46\\
-1&-11&4
\end{pmatrix}=\frac{6363}{4}.
$$
所以
$$
F_{\rm mom}(2,2)
=-\frac{23103}{4}+17\frac{6363}{4}
=\boxed{21267}.
\tag{16}
$$
这证明 (1) 的函数确实非零。没有把手工见证记为脚本输出或新增执行回执。

## 5. 保留全部重数的常数域入口

本节只固定后继所需的完整原环境，不执行任何新消元。

令 $H$ 是已刊四条三次
$\lambda E_2,\sigma E_2,E_3,N^\sharp$ 对
$\lambda^3,\lambda^2\sigma,\lambda\sigma^2,\sigma^3$ 的头矩阵。
其显示定义见所引五生成稿 (18)、(17)，并且
$$
\det H=2P_{02}m\delta(3-2\ell)\in A^\times.
$$
设
$$
v=H^{-1}e_0.
$$
于是
$$
q_\lambda=
(v_0\lambda+v_1\sigma+2v_3f)E_2+v_2E_3+v_3NV                 \tag{17}
$$
在代入 (5) 后仍是真正首一 $\lambda^3$。理由是代入前 (17) 的最高三次恰为 $\lambda^3$，其余总 $(\lambda,\sigma)$ 次数至多二；$\sigma,f$ 都仿射于 $\lambda$，故代入不会再产生三次误差。

这给了只用三个当前完整原式的系数定义，不需重放旧四头证明或泛型矩阵逆。相同原点的
$$
q_t=E_1/a_E=t^2-c_2t-c_0,\qquad
a_E=-bc\ell Q/(2\delta)\in A^\times                           \tag{18}
$$
已经实际返回。

因此，对任意完整 QQ 常数域 $K$ 与任意保留重数的单首一权商
$A_K=K[Q]/g(Q)$，只要全部 (4) 中的真实单位已在整个 $A_K$ 内返回逆，顺次环境
$$
A_K[\lambda,t]/(q_\lambda,q_t)                               \tag{19}
$$
在 $K$ 上自由维数 $6\deg g$，其基可取全部 $Q^i\lambda^jt^k$，
$0\le i<\deg g,\ 0\le j<3,\ 0\le k<2$。不要求 $A_K$ 是域；$Q$ 重根、全部复嵌入及 $\lambda,t$ 幂零都保留。

七条原式的全部基倍随后给真正的有限代数理想。只有完整原坐标返回 $1$ 或合法正幂目标，才可关闭相应整域；某个非单位不能被当作可逆主元。QQ 因子及 primary 的覆盖与提升也必须由相应原纯权身份给出，不能只凭有限性或单个复根。

## 6. 当前边界

本文新支付的是固定四列 (8) 的完整原身份及其非零性。它可与已成 $C_{\rm cross},C_{\rm norm}$ 的必要支持共同使用，但本文没有重新计算二者、没有计算新的共同 gcd、没有声称 $F_{\rm mom}$ 的不可约因子或全图单位。

下一计算若需要这些已成纯权对象，只能恢复必要系数定义、核其既有 profile，并将全部工作计入一次预定预算；不得把旧证明、旧比较或失联的原执行再次启动。整个剩余 $\beta=0$ 支仍需在完整同 $\lambda,t$ 环境中继续处理。
