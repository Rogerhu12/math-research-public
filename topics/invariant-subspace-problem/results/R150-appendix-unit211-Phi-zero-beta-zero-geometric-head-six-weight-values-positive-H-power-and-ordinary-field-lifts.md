# 正确 Phi / beta 零面：整几何头零的六纯权原条件、正幂消头与全部常数域普通提升

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇继续[整 Hmix 与几何头零的精确商](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)。
研究的是整个
$$
g=1-\mathfrak h\zeta=0
$$
分支。它与 $H=0$ 分支不同：在 $g=0$ 的原商中，$\mathfrak h$ 的逆由原关系本身给出。
下面把这一事实变成普通多项式正目标身份，避免在终端把一个未付的 $Q$ 多项式当作可逆元。

本篇不给这个分支的预先空性结论。新增内容是：六个同点原纯权条件的分母清除可以先固定为六条普通八源身份；同 $Q$ 的完整 Bézout 返回一旦得到 $(WH)^r$，便能在普通原多项式环中消去 $H$，得到只有旧权支持的正目标。泛型阶段只从最终合并乘子的实际纯 $s$ 分母产生覆盖；每个覆盖常数域都保持全部 $Q$ 纤维，并以普通八原分子加定义多项式返回。整个证明保留重数、所有降头和零多项式。

## 1. 范围、旧单位与原八分子

沿已刊正确 Phi 的 beta 零图，置
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M=2u\ell-\ell^2Q-u^2,\quad bc=M/(4\delta),\quad
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,
$$
$$
B_M=QM=-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1),
$$
$$
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1),\qquad P_+=Q+2s^2.
$$
为明确普通清分母允许使用的全部支持，固定
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L B_M(Q+2s-2)\\
&\cdot[Q+4s(s-1)]\,J\,P_+P_\Delta,\qquad
\mathcal A=\mathbb Q[s,Q,W^{-1}].
\end{aligned}                                                     \tag{1}
$$
这些单位只用于当前正确 Phi / beta 零原商，来源沿前篇的旧权范围及已刊 $u=0$、$P_\Delta=0$、$P_+=0$ 排除。这里没有反演物理 $D$、$t$、$\lambda$、$\zeta$ 或 $H$。

七个真正原式按顺序记作
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F).
                                                                    \tag{2}
$$
其中 $E_1$ 是 dual germ 的真实交叉系数
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.              \tag{3}
$$
不使用把第 1 行代入普通平方均值的表达式。

为避免与前篇反齐次的 $d_2+\mathfrak h d_1+\mathfrak h^2d_0$ 混名，本篇把 $\mathfrak h$ 的已付分母写作
$$
\mathsf d=2uL^2s^2.
$$
固定完整多项式
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
-16s^3(s-1)(s^2+2s-1),
\end{aligned}
$$
$$
\mathfrak h=H/\mathsf d,\qquad
G=\mathsf d-H\zeta,\qquad g=G/\mathsf d.                    \tag{4}
$$
因此 $G$ 与 $g$ 给同一原分支，而 $G$ 是普通多项式。把前七式各写成约分后的 $F_j=f_j/e_j$，其中 $e_j$ 只有旧 $W$ 支持；第八对特意固定为
$$
f_7=G,\quad e_7=\mathsf d,\quad F_7=g.
$$
即使有理式内部能约去旧因子，也保留这一明确的原分子尺度。

## 2. 六条同点纯权条件与八源标签

由[完整中心化三均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)，
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d(\zeta),
\qquad
\mathcal L=(E_{B,o}+r_*E_1)/o_*
=(1-\mathfrak h\zeta)t+p(\zeta),
$$
$$
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1+
 \frac{\ell}{2c_R}E_{B,e}+
 \frac{m}{2c_R}E_{B,o}
=\zeta t+q(\zeta).                                         \tag{5}
$$
这里 $p,q,d$ 均至多二次；$a_E,o_*,c_R,\ell$ 都有已刊旧单位来源。具体为
$$
a_E=-\frac{bc\ell Q}{2\delta},\quad
o_*=\frac{\ell s^2}{\delta},\quad
r_R=\frac{2s(2u-3)}{\ell Q},\quad
c_R=-\frac{2bcP_\Delta}{u\ell Q}.
$$
记 $p_i,q_i,d_i$ 为三组普通系数，定义
$$
P_h=p_2+\mathfrak hp_1+\mathfrak h^2p_0,\qquad
Q_h=q_2+\mathfrak hq_1+\mathfrak h^2q_0,
$$
$$
\mathcal V=\mathfrak ht+Q_h,\qquad
E_h=Q_h^2-\gamma Q_h+d_2+\mathfrak hd_1+\mathfrak h^2d_0.
                                                                    \tag{6}
$$
其完整普通身份是
$$
P_h=\mathfrak h^2\mathcal L+
g\{p_2(\mathfrak h\zeta+1)+\mathfrak hp_1-\mathfrak h^2t\},
$$
$$
\mathcal V=\mathfrak h^2\mathcal M+
g\{\mathfrak ht+q_2(\mathfrak h\zeta+1)+\mathfrak hq_1\},
$$
$$
E_h=\mathfrak h^2q_E-\mathcal V(\mathcal V+\gamma-2Q_h)
+g\{\gamma(\mathcal V-Q_h)+d_2(\mathfrak h\zeta+1)+\mathfrak hd_1\}.
                                                                    \tag{7}
$$
每条右边均有 (5) 所给的真实七原标签，再添第八原式 $g$。

其余四式取
$$
a_N=N_1-2sE_1,\qquad (F,d)=(E_2,2),(a_N,2),(E_3,3),(NV,3).
$$
这些原式在本图不含 $t$。对固定容量 $d$，定义
$$
F_h=\sum_{i=0}^d F_i\mathfrak h^{d-i}.
$$
包括降次、零项在内，都有普通身份
$$
F_h=\mathfrak h^dF+
g\sum_{i=0}^dF_i\mathfrak h^{d-i}
 \sum_{j=0}^{i-1}(\mathfrak h\zeta)^j.                      \tag{8}
$$
固定六式及顺序为
$$
R=(P_h,E_h,(E_2)_h,(a_N)_h,(E_3)_h,(NV)_h).
                                                                    \tag{9}
$$
每个 $R_i$ 只含 $s,Q$。全部构造和原标签都在 $\mathcal A[\zeta,t]$ 中，不需要反演 $\mathfrak h$。

反方向由前篇的普通身份也成立。例如
$$
\mathcal L=\zeta^2P_h+
g\{t+p_0(1+\mathfrak h\zeta)+p_1\zeta\},
$$
$$
\mathcal M=\zeta^2\mathcal V+
g\{\zeta t+q_0(1+\mathfrak h\zeta)+q_1\zeta\},
$$
$$
\begin{aligned}
q_E={}&\zeta^2E_h+
(\zeta\mathcal V+gt)(t-\zeta Q_h+\gamma\zeta)\\
&+g\{d_0(1+\mathfrak h\zeta)+d_1\zeta\}.
\end{aligned}
$$
配合 (8) 的反向有限几何和，给精确商
$$
\frac{\mathcal A[\zeta,t]}{(I_7,g)}
\simeq
\frac{\mathcal A[\mathfrak h^{-1}]}{(R_0,\ldots,R_5)}.
                                                                    \tag{10}
$$
右边的 $\mathfrak h$ 仅由左边 $\mathfrak h\zeta+g=1$ 支付。其几何恢复是
$$
\zeta=\mathfrak h^{-1},\quad t=-Q_h/\mathfrak h,\quad
\lambda=\lambda_*-\kappa_\lambda/\mathfrak h,\quad
\lambda_*=\frac{J}{4\ell Q},\quad \kappa_\lambda=\frac{J}{4us}.
$$
这是原代数同构，保留非约化结构；不是独立标量零点的同根猜测。

## 3. 先把六个分子返回普通八源

写 $R_i=N_i/d_i^{\,R}$，并把由 (7)、(8) 得到的八源标签记为 $T_{ij}$：
$$
R_i=\sum_{j=0}^7T_{ij}F_j.
$$
于是
$$
N_i=\sum_{j=0}^7
 \frac{d_i^{\,R}T_{ij}}{e_j}\,f_j.                         \tag{11}
$$
从这八个实际有理系数的约分后分母取最小公倍式 $D_i$。所有分母都只有旧 $W$ 支持，故有完全普通的身份
$$
\boxed{D_iN_i=\sum_{j=0}^7 A_{ij}f_j,\qquad
 A_{ij}\in\mathbb Q[s,Q,\zeta,t],\quad
 D_i\in\mathbb Q[s,Q].}                                   \tag{12}
$$
每条 (12) 都逐系数乘回；这里只清实际标签分母，不从裸标量分母推断八源正则性。

再取 $D_*=\operatorname{lcm}(D_0,\ldots,D_5)$。
每个 $D_*/D_i$ 都是准确多项式商，并且 $D_*$ 仍只有旧 $W$ 支持。
后续同 $Q$ 算法只输入六个 $N_i$；不把 $D_iN_i$ 膨胀成新的高次种子，也不再进入形式有理函数域 $K(Q)$ 构造几何乘子。

## 4. 同 Q 的正目标与普通消头恒等式

令系数域 $K$ 是 $\mathbb Q(s)$，或某个完整不可约域
$$
K_\phi=\mathbb Q[s]/(\phi).
$$
在 $K[Q]$ 中，始终按 (9) 顺序计算完整 gcd 及六个来源乘子。首项在实际域中先精确 trim；零多项式保留。只有实际 gcd 为常数时才按预定规则提前停止。

设得到
$$
b(Q)=\sum_{i=0}^5\alpha_i(Q)N_i(Q),
$$
且完整主分量剥除证明 $b$ 的全部不可约支持都在 $WH$ 中。取 $r=\deg_Qb$，其中常数情形取 $r=0$。直接短除验证
$$
b\mid(WH)^r,
$$
因而有普通 $Q$ 多项式乘子 $\beta_i$ 满足
$$
(WH)^r=\sum_i\beta_iN_i.                                  \tag{13}
$$
这里验证的是整除，包括每个重数；不是只检查根集。

由 (12) 合并成
$$
D_*(WH)^r=\sum_{j=0}^7 B_jf_j,\qquad
B_j=\sum_i\beta_i(D_*/D_i)A_{ij}.                          \tag{14}
$$
设 $G=\mathsf d-H\zeta$。有限几何和给全普通身份
$$
\mathsf d^r-(H\zeta)^r
=G\sum_{j=0}^{r-1}\mathsf d^{r-1-j}(H\zeta)^j.              \tag{15}
$$
因此 (14) 正乘 $\zeta^r$，再加 (15) 的原 $G$ 倍数，得到
$$
\boxed{
D_*W^r\mathsf d^r
=\sum_{j=0}^7\zeta^rB_jf_j+
D_*W^rG\sum_{j=0}^{r-1}\mathsf d^{r-1-j}(H\zeta)^j.
}                                                         \tag{16}
$$
$r=0$ 时有限和为空。左边只有旧权支持，是原系数环的单位。
右边仍是八个原分子的普通多项式组合；最后一项合并到第八乘子中。
没有反演 $H$ 或任何非常数 $Q$ 多项式。

如果完整 gcd 剥去 $WH$ 支持后仍非常数，则该整 $Q$ 多项式及其重数继续保留。
如果六个 $N_i$ 全为零，则保留整个 $Q$ 纤维。
这两种情形均不声称 (16) 已得到，也不更换种子、次序或目标。

## 5. 泛型阶段：只从最终八乘子的纯 s 分母取覆盖

当 $K=\mathbb Q(s)$，(16) 的所有乘子都属于
$$
\mathbb Q(s)[Q,\zeta,t].
$$
其 $Q,\zeta,t$ 都是普通多项式变量；唯一新分母是纯 $s$ 多项式。
令 $\Delta(s)$ 是合并完全部八乘子之后的实际分母最小公倍式。
普通提升给
$$
\Delta(s)D_*W^r\mathsf d^r
=\sum_{j=0}^7\Omega_j(s,Q,\zeta,t)f_j.                     \tag{17}
$$
(17) 在完整 $\mathbb Q[s,Q,\zeta,t]$ 中乘回验证。

随后只允许两种不损失原零面的方法：
先把左边和全部八个 $\Omega_j$ 的实际共同多项式因子同时精除，并再次完整乘回；
再从所得左边剥离旧 $W$ 支持。
因为原左边是纯 $s$ 的 $\Delta$ 乘旧权支持，剩余必为纯 $s$ 多项式 $C(s)$：
$$
U(s,Q)C(s)=\sum_{j=0}^7\Omega'_jf_j,\qquad
U\text{ 只有旧 }W\text{ 支持}.                             \tag{18}
$$
所以 $C(s)$ 是整个 $g=0$ 原商的必要权覆盖。
所有未付纯 $s$ 零点都在 $C=0$ 保留；中间主元的某个零点若不在最终 $C$ 中，原因只能是 (17)、(18) 的完整原身份已经消除了该极点。

本篇不预报 $C$ 是否为常数，也不预报它的次数或因子。
若泛型阶段根本没有 (16)，则没有有限纯 $s$ 覆盖，整个未处理几何头和所有未付极点均保留。

## 6. 每个完整常数域与普通九源提升

对实际 $C$ 的完整有理因式分解
$$
C=c\prod_\phi\phi^{a_\phi}
$$
逐项验证乘回；按次数、完整系数字符串的固定次序处理所有不可约因子。
每个 $K_\phi$ 保持全部共轭嵌入，后面的 $K_\phi[Q]$ 不选择一个 $Q$ 根。

有两种可直接完成的整域情况：

1. 若 $W$ 在 $K_\phi[Q]$ 中恒为零，则原普通多项式 $\phi$ 整除 $W$。准确返回 $W=\phi V$，由旧 $W$ 单位排除整个域。
2. 若 $W$ 非零而 $H$ 恒为零，则 $H=\phi V$，于是
   $$
   \mathsf d=G+\phi V\zeta .
   $$
   这是普通原 $G$ 与 $\phi$ 的单位目标，不需要计算任何 $Q$ 逆。

其余域保持六个普通 $N_i$ 的实际次数，按 §4 的同一固定过程。
若得到 (16)，把八乘子的每个域系数提升为次数小于 $\deg\phi$ 的有理代表。
取左边为同一个全局旧单位多项式 $D_*W^r\mathsf d^r$。
差式在 $K_\phi[Q,\zeta,t]$ 中为零，因此逐系数被 $\phi$ 整除，得到准确普通身份
$$
\boxed{
D_*W^r\mathsf d^r
=\sum_{j=0}^7\widetilde\Omega_j f_j+\Phi_0\phi
}
\quad\text{于 }\mathbb Q[s,Q,\zeta,t].                     \tag{19}
$$
所有乘子重新全式返回。没有把有限域或单个复点的空性直接升为有理空性。

(19) 证明 $\phi$ 在原商中为单位。
因此原覆盖中的整幂 $\phi^{a_\phi}$ 都可消去；等价地，可在相应主分量上用有限几何级数提升单位。
这保留所有原重数，不依赖仅 reduced 点集为空。
只有当实际覆盖的每个整域都有这样的普通原单位返回，才能结合 (18) 排除整个几何头。
若某个域留下非付费 $Q$ 因子，则该整域和全部残余重数继续保留。

## 7. 唯一新输入的边界

配套输入只定义这一新的六纯权目标和 §3–6 的普通原提升。
从源开始设置一次 120 秒、1 GiB 地址空间上限，外层 135 秒。
固定六式、完整常数域顺序、主分量剥除和正目标均在执行前给定。
源没有旧目标依赖，不运行旧 C37/H48/W71、冻结的同 Q Euclid，也不运行整 Hmix 的九维矩阵或其未返回尾。

若时间或资源触界，只登记最后完整返回的真实身份，未完成的整体尾冻结。
该输入没有改变已刊 Hmix 首次边界；其 $s=-1/3$ 特例的纸面单位证明也不被当作新执行结果。
本篇没有执行数学源，亦没有预报整个 beta 零图为空。
