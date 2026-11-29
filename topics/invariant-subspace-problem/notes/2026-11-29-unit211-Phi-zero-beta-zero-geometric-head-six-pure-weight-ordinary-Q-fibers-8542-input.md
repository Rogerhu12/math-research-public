# 正确 Phi / beta 零面：整几何头 g=0 的六纯权原同 Q 输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

## 1. 唯一新目标、源码身份与一次预算

本输入只处理整个几何头
$$
g=1-\mathfrak h\zeta=0
$$
上的六个同点纯权条件。它是已刊普通精确商的首次完整同 $Q$ 原目标，不是整 $H_{\rm mix}=0$ 九维输入的续算，也不是旧 C37/H48/W71 或 ab032d 同 Q 冻结尾的改写。

冻结源：

- notes/2026-11-29-unit211-Phi-zero-beta-zero-geometric-head-six-pure-weight-ordinary-Q-fibers-8542.py
- Git blob：0b9c58eb0f2e66eefb5cc792b049c1d4a1d6b9a9
- 字节数：31834
- SHA-256：8a43ca59ed41edc72dc6975ce7b2a8660b9eeb9c6ff9f99ac2f9a4183514637d
- 依赖数学源：零。全部需要的原权和真 Gram 定义在本文件中。
- 创建时只对源码字符串作 AST 语法读取及统计键静态检查；没有导入 flint 或执行该数学源。

唯一首次预算是内层 120 秒、地址空间硬限 1 GiB，外层 135 秒。绝对截止在 flint 导入前设置；没有内层重新计时或关闭 alarm 的路径。预定 python-flint 0.9.0。源失败、触界或尚未达到终端时，整个未返回尾冻结，不改次序、算法、种子、目标或资源重试。首次执行由主线程统一进行；本输入不是执行成功回执。

配套完整纯证明：

- results/R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-six-weight-values-positive-H-power-and-ordinary-field-lifts.md
- blob 1220ced3f8b5c0801af7076da00f131e285fbda8
- 12772 B，SHA-256 4d19c2b1f2576d5b97a5a018fd7d396b08ede35fffb06e7ebb554a01412adad5。

它给八源清分母、正幂消 H、泛型实际分母覆盖及完整常数域普通提升，不预报覆盖次数或空性。

## 2. 原图及全部已付支持

取
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M=2u\ell-\ell^2Q-u^2,\quad bc=M/(4\delta),\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL.
$$
令
$$
B_M=QM=-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1),
$$
$$
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1),\qquad P_+=Q+2s^2.
$$
唯一旧权支持乘积明确为
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L B_M(Q+2s-2)\\
&\cdot[Q+4s(s-1)]\,J\,P_+P_\Delta .
\end{aligned}
$$
系数环是当前正确 Phi / beta 零原商已支付的
$$
\mathcal A=\mathbb Q[s,Q,W^{-1}].
$$
$u=s+1$、$P_\Delta$、$P_+$ 的来源为已刊整支原排除；其余沿原 beta 图。它们没有从 W/b0 的其他分支转入。几何 $D,t,\lambda,\zeta,H$ 不在这个旧支持清单中。

完整范围与前两篇相同：

- results/R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md，原 blob ce73cc7ea299ebe3712e9d325b99e7d5ed52a802；
- results/R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md，blob 7884f8db9261146ce19a5f702fa0c757b8fd27b0。

本源只重建本次六个新纯权目标所需的参数定义和普通来源；不重建旧 C3/C4、原矩三次 qζ、旧四列 determinant、H48/C37/W71 或任何旧证明检查矩阵。

## 3. 同点中心、真 Gram 与七原式

记 $K_q=Q+2s-2$、$v=2u-3$、$\theta=u-\ell Q$，中心恢复固定为
$$
f=u-\frac12-\frac{K_q}{2u}\zeta,\qquad
x=u-\frac12-v\zeta+\frac{\theta t}{4\delta},\qquad
y=\frac12+\zeta-\frac{ut}{4\delta},
$$
$$
\lambda=\frac{J}{4\ell Q}-\frac{J}{4us}\zeta,\quad
V=\ell x+my,\quad E=f-V+bct,
$$
$$
A_1=2E,\quad T=T_0E/P_{02}-\ell,\quad
\sigma=\frac{\ell(\lambda-3/2)-T}{m},\quad
w=\lambda-1-T.
$$
这些式子是同一点的正反恢复，源逐式检查原权线，并确认 $f,E,\sigma$ 不含 $t$。其中正确 N0 常数是 $(1-u)T_0=-sT_0$；没有错误的 $1+u$ 或 $1-\ell$ 替代。

设 $\rho^2=\delta$，
$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$
用真实 dual germ 乘法
$$
(a_0,a_1,a_B,a_C)(b_0,b_1,b_B,b_C)
=(a_0b_0,a_0b_1+a_1b_0,a_Bb_B,a_Cb_C).
$$
Gram 四行是
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$
$$
r_B=X-(1-\ell)p-ct,\qquad r_C=Y-(1-\ell)q-bt.
$$
令 $\tau(a)=(1-\ell)a_0+a_1+ba_B+ca_C$，
$d=DK(1,0,1,1)$、$F_2=\tau(d)$。
源显式使用真
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
$$
它绝不是普通 mean(row1)。$E_{B,e},E_{B,o}$ 由 singleton 两共轭原均值提偶奇。
完整原四次为
$$
N_4(a)=2\tau(da^2)-F_2\tau(a^2)-4\tau(a)\tau(da)
       +2F_2\tau(a)^2+\tau(aDK(a)).
$$
从完整极化构造
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}.
$$
$E_2,E_3$ 由同一 $h=\lambda-\tfrac12-\rho\sigma$、$k$ 共轭的原中心二/三矩；$NV=N_4(1,w,h,k)$。
固定七原顺序：
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).
$$
所有后继 source tags 均回到这七条完整式，不替换成分量、独立 norm 或某个错误 compact R。

## 4. 几何头、六个固定新种子与普通双向身份

固定
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
-16s^3(s-1)(s^2+2s-1),
\end{aligned}
$$
$$
\mathsf d=2uL^2s^2,\qquad \mathfrak h=H/\mathsf d,\qquad
G=\mathsf d-H\zeta,\qquad g=G/\mathsf d.
$$
第八原分子固定取未约掉旧因子的 $G$，其原分母固定为 $\mathsf d$。
$H=0$ 时 $G=\mathsf d$ 直接为旧单位；本输入不因此重跑 Hmix 曲线源。

由实际三均值构造
$$
q_E=t^2+\gamma\zeta t+d(\zeta)=E_1/a_E,
$$
$$
\mathcal L=(1-\mathfrak h\zeta)t+p(\zeta)
=(E_{B,o}+r_*E_1)/o_*,
$$
$$
\mathcal M=\zeta t+q(\zeta)=
-\frac{1+2r_R}{2c_R}E_1+\frac{\ell}{2c_R}E_{B,e}+\frac{m}{2c_R}E_{B,o}.
$$
所有系数只取旧权逆；源独立检查这些式子与真 Gram 的完整普通身份。
令
$$
P_h=p_2+\mathfrak hp_1+\mathfrak h^2p_0,\quad
Q_h=q_2+\mathfrak hq_1+\mathfrak h^2q_0,
$$
$$
\mathcal V=\mathfrak ht+Q_h,\quad
E_h=Q_h^2-\gamma Q_h+d_2+\mathfrak hd_1+\mathfrak h^2d_0.
$$
固定新六种子及唯一顺序：
$$
P_h,\ E_h,\ (E_2)_h,\ (N_1-2sE_1)_h,\ (E_3)_h,\ (NV)_h.
$$
最后四种子的反齐次容量固定为 $2,2,3,3$，实际降次或为零时也不更换容量。所有六式的完整八原标签都实构造并返回；同时检查已刊反向普通身份，以保持与原几何头商的准确关系。

该分支上 $\mathfrak h\zeta=1$，所以 $\zeta,t,\lambda$ 唯一恢复；其余六条件全部是同一点的纯权条件。没有把不同根的标量消失拼为同点解。

## 5. 六条普通八源清分母是新同 Q 目标的入口

写 $R_i=N_i/d_i^R$。设其八源标签为 $T_{ij}$，原八式为 $f_j/e_j$。
只从实际
$$
d_i^R T_{ij}/e_j
$$
的约分后分母取最小公倍式 $D_i$，检查每个分母仅有旧 $W$ 支持，然后全式返回
$$
D_iN_i=\sum_{j=0}^7 A_{ij}f_j
\quad\text{于 }\mathbb Q[s,Q,\zeta,t].
$$
取 $D_*=\operatorname{lcm}_iD_i$，逐一准确返回 $D_*/D_i$。
后续同 $Q$ 只输入六个普通 $N_i$。代码中不构造形式有理函数域 $K(Q)$ 的几何乘子，也不对 Q 商的非单位做逆运算。

## 6. 固定泛型与全部整域流程

唯一顺序是：

1. 在 $\mathbb Q(s)[Q]$ 中处理六个普通 $N_i$。
2. 若实际返回非零纯 $s$ 覆盖 $C(s)$，第一次完整 QQ 因式分解并乘回。
3. 按 $(\deg\phi,\text{全部系数字符串})$ 的固定顺序处理每个完整 $K_\phi=\mathbb Q[s]/(\phi)$，保留原重数。

每个系数域都按六种子的固定顺序做完整 Bézout gcd。只在实际 gcd 为常数时允许预定的提前结束；其余已构造种子的乘子为零。每一步同时返回六原 $Q$ 多项式的完整组合。
有限域不是模素数，而是真正 QQ 不可约常数域；保全部共轭嵌入。

每个域先检查旧 $W$ 是否恒零。若是，只返回准确普通 $W=\phi V$。若 $W$ 非零而 $H$ 恒零，则返回
$$
\mathsf d=G+\phi(H/\phi)\zeta.
$$
两者均是原旧单位目标。

其余域先实际 trim 每个 Q 多项式，保所有首项零和零种子。若六式全零，保整个 Q 纤维。若完整 gcd $b$ 剥去 $WH$ 的完整主分量后仍非常数，则保留下来的整个 Q 因子及其重数；没有另选目标或补投影。

只有完整 gcd 的所有支持都在 $WH$ 内时，才以 $r=\deg_Qb$（常数时 $r=0$）直接短除并返回
$$
(WH)^r=\sum_i\beta_iN_i.
$$
这一步保每个重数；没有用 radical gcd 代替整除。乘子只在系数域中做逆，所有 Q 变量始终是普通多项式。

## 7. 正幂消 H 与最终全八原返回

把 §5 的普通身份代入，完整合并出
$$
D_*(WH)^r=\sum_jB_jf_j,\qquad
B_j=\sum_i\beta_i(D_*/D_i)A_{ij}.
$$
然后使用
$$
\mathsf d^r-(H\zeta)^r
=G\sum_{j=0}^{r-1}\mathsf d^{r-1-j}(H\zeta)^j
$$
得到全普通原身份
$$
D_*W^r\mathsf d^r
=\sum_j\zeta^rB_jf_j
+D_*W^rG\sum_{j=0}^{r-1}\mathsf d^{r-1-j}(H\zeta)^j.
$$
最后项必须合入实际第八原乘子。
左边只有旧支持；没有 H、D、t、lambda 或其他几何头的逆。
源在 $K[Q,\zeta,t]$ 中完整乘回，而不是只看 gcd 为一或有限矩阵秩。

泛型阶段只从这八个最终合并乘子的实际纯 $s$ 分母取 $\Delta(s)$。
将整式提升到 QQ 普通多项式环后全返回，再把目标和全部八乘子的共同多项式因子同时约除并再次完整返回。
最后从目标剥离旧 $W$ 支持，必要剩余必须确为纯 $s$ 的 $C(s)$。
所有未付 $C=0$ 纤维完整进入后续，不能因中间分母较小就丢弃它们。
若 $C$ 为常数，才由实际普通原身份关闭此几何头；不关闭整个 beta 图。

每个完整 $K_\phi$ 的终端将八原乘子逐系数提升为 QQ 代表。取全局旧单位目标 $D_*W^r\mathsf d^r$，差式准确除以 $\phi$，再返回
$$
D_*W^r\mathsf d^r
=\sum_j\widetilde\Omega_jf_j+\Phi_0\phi
\quad\text{于 }\mathbb Q[s,Q,\zeta,t].
$$
这才是该域关闭的普通九源身份。零分母不会被默许为逆。

## 8. 重数、未付头与结果解释

完整因式乘回保 $C=c\prod\phi^{a_\phi}$ 的原重数。
每条普通九源旧单位身份使 $\phi$ 在原商内为单位；故能消去整幂 $\phi^{a_\phi}$，或等价地在对应 primary 上用有限几何级数提升。
不把 reduced 空点集直接当作非约化商为零。

本输入不使用 Fitting 支持等于原理想，也不把多变量 gcd 一当单位理想。
所有 Q 首项退化都在实际常数域中重新 trim；$3s+1=0$ 若出现在实际覆盖中也按整域处理，不借旧 Hmix 有限矩阵结果跳过本源来源。
所有 H 因子只通过 §7 的正幂身份消去；$H=0$ 的完整几何头冲突由原 $G$ 返回。

输出只有本次源、阶段、计时、计数和紧凑 profile。完整数学记录只作只读执行材料；公开保存应遵守当前仅小 metadata 的规则。这里不预写任何实际次数、因子、常数域数、Bézout结果或排空标志。

## 9. 去重与冻结边界

373436 的整 Hmix 首次已在 120 秒停止，机器只完成特殊 $s=-1/3$ 的自由六环境与三条记录；其整个未返回尾仍冻结。本输入既不加载它，也不恢复其有限矩阵、特殊终端、generic 或字段尾。
旧 C37、H48、W71、ab032d、已闭 odd-mean 头曲线、三规则或旧 cofactor 门全部不执行。

本次只是同一真实 Gram 的必要坐标定义加六个新的纯权原值、同 Q Bézout和普通正目标。
若本次时间/内存触界，结果稿只能报告最后完整真实记录；未返回的清分母、覆盖、因式或常数域不能补成成功，也不能据失败换算法续算。
