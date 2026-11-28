# R150：W/b0 的 D 正阶完整单 mu 原参数图

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

## 1. 结论与当前范围

固定剩余特征 $1009$，在当前正确 W、$b_0=0$ 的原物理图中，使用已经完成的
[整个一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)、
[完整归一 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)
及[整个 P02 正阶排除](R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)。

所有明确归一的权、Gram 与值坐标都已整，$P_{02}$ 及此前明列纯权均为赋值单位。现在只研究新的整个 $v(D)>0$ 边界，允许原物理秩在剩余域下降；不把特征零 $D\ne0$ 图的结论直接套给剩余 $D=0$。

下文在同一个剩余域中书写，省略横线。定义
$$
\mu=2\lambda-3,\quad
A_2=\frac{\mu^2+4\mu+5}{2},\quad
B_3=\frac{\mu^3+6\mu^2+12\mu+7}{2}.
$$
那么整个原 $D=0$ 剩余支具有唯一单参数恢复
$$
\boxed{
\ell=\frac{A_2^3}{B_3^2},\quad
T=\frac{A_2^2}{B_3},\quad
\kappa=\frac{A_2^2}{\mu B_3},\quad
u=-\frac{A_2(2\mu+3)}{\mu B_3}.}
\tag{1}
$$
再置
$$
e=u-1,\quad
L_D=(4u-\ell)T-u\ell\mu,
$$
则
$$
\boxed{
Q=-\frac{2ueT}{L_D},\quad
k=Q/e,\quad V_{\rm bar}=uk+2,\quad
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2.}
\tag{2}
$$
这些分母在整个原支中非零，下文从完整原条件支付，不作泛型假设。

剩余权关系只有一个明确必要式
$$
\boxed{
W_D(\mu):=
\ell k(uk+2)-u\{(k+2)^2-2ek\}=0,}
\tag{3}
$$
其中全部量由 (1)、(2) 定义。式 (3) 的未剥因子普通分子是新的单变量输入；本篇未预报它的次数、模因子或排空。

真实值中心满足 $\sigma=0$，所以
$$
h_B=h_C=1+T/\ell,\qquad w=\lambda-1-T.
\tag{4}
$$
原几何变量 $f$ 完整保留。给定允许的同一个 $\mu$，全部原 Gram 是同一个 $f$ 的仿射多项式，完整均值、singleton N/P 与 NV 可以直接在该同点上构造。这里没有用仅保必要头的纯 N5 替代完整 NV。

## 2. 原单位与值碰撞

当前已经支付
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,\Phi,A_*,
$$
以及 $k+2,Q-2,k+4,T_0,J-Q,2u-1,P_{02}$。
这些准确来源和整个正阶边界均保在前述总证明及其引文中。原定义为
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=\frac{uQ\ell}{A_*},\quad T=\kappa\mu,
$$
$$
D=\ell A_2-T^2,\qquad
K_3=\ell^2B_3-3\ell A_2T+2T^3.
$$
$\kappa$ 是原权单位。

原完整二矩给
$$
M\sigma^2=D.
\tag{5}
$$
在 $D=0$ 的剩余**域**中，$M\ne0$，故 $\sigma=0$。这个推论用于赋值剩余点；没有宣称非约化商中 $(\sigma^2)=(\sigma)$。

完整三矩关系在同一约定 $h_B-h_C=2\rho\sigma$ 下为
$$
K_3+2mD\sigma
=\ell(3T-2m\sigma)E_2-\ell^2E_3.
\tag{6}
$$
因此原 $E_2=E_3=0$ 给 $K_3=0$。这正是 (4) 的全部值碰撞，不要求 $h_B-h_C$ 或某个 Gram 子式剩余非零。

## 3. mu、A2、B3、T 的分母全部支付

若 $\mu=0$，则原 $T=\kappa\mu=0$，而
$$
D=\ell A_2=\tfrac52\ell\ne0
$$
与当前 $D=0$ 矛盾。因为 $2,5,\ell$ 在剩余特征1009都非零，此论证覆盖整个 $\mu=0$ 纤维。所以 $\mu\ne0$，进而 $T=\kappa\mu\ne0$。

从 $D=0$，
$$
T^2=\ell A_2,
\tag{7}
$$
故 $A_2\ne0$。又有普通恒等式
$$
K_3=\ell^2B_3-T^3-3TD,
$$
所以 (6)、(7) 给
$$
T^3=\ell^2B_3.
\tag{8}
$$
因此 $B_3\ne0$。

两式只除刚才已付的非零量：
$$
\frac{T^3}{T^4}
=\frac{\ell^2B_3}{\ell^2A_2^2}
\quad\Longrightarrow\quad T=\frac{A_2^2}{B_3},
$$
再由 (7) 得 $\ell=A_2^3/B_3^2$，由 $T=\kappa\mu$ 得 (1) 的 $\kappa$。故所有上述恢复都在整个原支上成立，没有遗漏分母为零的分支。

## 4. 完整 q2 支付 u 与 2mu+3

记
$$
C_*=A_*m^2+J\delta\ell^2.
$$
当前原二次
$$
q_2=2C_*A_2+2M\ell Q(3-4\lambda)
       -8uQ\delta\ell T^2
$$
有普通恒等式
$$
\boxed{
q_2=-2M\{A_*A_2+\ell Q(2\mu+3)\}
       +8uQ\delta\ell D.}
\tag{9}
$$
证明只需 $3-4\lambda=-2\mu-3$ 及
$$
C_*-4uQ\delta\ell^2
=A_*(m^2-\delta\ell^2)=-A_*M.
$$
所以 $D=q_2=0$ 后，
$$
A_*A_2=-\ell Q(2\mu+3).
\tag{10}
$$
左侧非零，故 $2\mu+3\ne0$。由 $A_*=uQ\ell/\kappa$，
$$
u=-\frac{\kappa(2\mu+3)}{A_2}
=-\frac{A_2(2\mu+3)}{\mu B_3}.
$$
这给 (1) 的最后一式，没有倒任何未付几何头。

$e=u-1$ 仍是先行已付原单位；若单参数恢复的某个 $\mu$ 使它为零，该整个剩余常数域即不允许，而非另选一个根避开它。

## 5. b0 支付 Q 恢复中的完整头

将原
$$
A_*=Q(4u-\ell)+2ue
$$
代入 $A_*T=uQ\ell\mu$，准确得到
$$
\boxed{Q\,L_D=-2ueT.}
\tag{11}
$$
右侧由第3、4节和旧权单位非零；$Q$ 也是旧单位。因此 $L_D\ne0$，且整个原支满足 (2)。

这一步使可能降头的整个 $L_D=0$ 图由原式直接矛盾，不是用 (2) 的分母把它静默删除。源码会先检查完整原强迫单位 $\mu,A_2,B_3,2\mu+3$，再检查旧 $e$，再检查 (11) 的 $L_D$，最后才恢复 $Q$ 和其余旧权。

原 W 定义
$$
\ell=\frac{u((k+2)^2-2ek)}{k(uk+2)}
$$
的分母已付，所以它在这个单参数图中准确等价 (3)。使用 (3) 的普通分子时，其全部原分母仅来自上述逐项支付；没有把清分母产生的零层当成新的物理解。

## 6. 同一个 f 的全部真实原恢复

在 (1)–(3) 的同一点定义
$$
T_0=2u-\ell Q-2u^2,\quad
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,
$$
$$
G=\lambda P_{02}-(1-u)T_0,\quad
P_f=T_0(J-Q),\quad
P_c=QP_{02}(\ell+T)-GT_0.
$$
真实自由 $f$ 图为
$$
t=-\frac{P_ff+P_c}{bcQ\Phi},\quad
V=\frac{Jf+bcQt-G}{Q},\quad
W_1=2uf+\frac{T_0}{2},\qquad bc=\frac{M}{4\delta}.
\tag{12}
$$
取完整二次代数 $\rho^2=\delta$，
$$
p=1+\rho,\quad q=1-\rho,\quad
b=\frac{\ell+m\rho/\delta}{2},\quad
c=\frac{\ell-m\rho/\delta}{2}.
$$
不选某个 $\rho$ 根，直接用原单位写
$$
X=\frac{c\rho(W_1-qV)}{2bc\delta},\qquad
Y=\frac{b\rho(pV-W_1)}{2bc\delta},
$$
$$
A_1=2f-2V+2bc\,t,\quad
r_B=X-(1-\ell)p-ct,\quad
r_C=Y-(1-\ell)q-bt.
\tag{13}
$$
原四行
$$
(0,0,p,q),\ (0,A_1,r_B,r_C),\
(p,r_B,0,t),\ (q,r_C,t,0)
$$
用真实 dual 乘法
$$
(vw)_1=v_0w_1+v_1w_0
$$
以及原迹 $\tau(v)=(1-\ell)v_0+v_1+bv_B+cv_C$ 构造。特别真 E1 必须保留 $(d^2)_1=2d_0d_1$。

令 $V_{\rm val}=(1,w,h_B,h_C)$，其中 (4) 的完整 $1$ 不省略。对同一个 $f$，固定十二条原式为
$$
q_2,\ E_2,\ E_3,\ E_1,\ E_{Be},\ E_{Bo},\
N_1,\ N_{Be},\ N_{Bo},\ P_{Be},\ P_{Bo},\ NV.
\tag{14}
$$
这里 singleton 条件完整保留
$$
N_B=N_4(g_B)-2\lambda P_{02}h_B^2,\qquad
P_B=P_2(g_B)-P_{02}h_B^3,
$$
及共轭 C 条件；$NV=N_4(V_{\rm val})$ 是完整原式。前三条在参数图中归零，仍在原标签列表中明确记录；没有据此省去其他几何条件。

## 7. 首次输入与保留范围

首次源码为
[完整 D 正阶单 mu 域原输入](../notes/2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542.py)。
其19841 B，SHA256
2f18746c55edcf1b21434ede66d66b4789fdc293cb3d6f1b3c4c4a25c0032cbf，
Git blob d13bb94b36eb0f61e9cdd07824c54889f092bdfc。

固定120秒／1 GiB，外层135秒，零执行源码依赖；首次之前全文定义已写完。唯一投影是 (3) 的原单变量普通分子，全模因子逐个覆盖。每个允许完整常数域 $K_\phi$ 上，只对 (14) 按登记次序作一次同 $f$ 联合 gcd，逐步返回全部十二个原乘子；若已得到1则不再多作后续 gcd，其他已构造原式保零乘子。若 gcd 非常数，则整个同 $f$ gcd 及全部重数保留。

这不是旧一般极点、J−Q、P02、原 QQ D 零商或旧二维权结式的重算；没有第二投影、加时、换序或执行失败后的修正版。运行结果必须另记实际小回执，不能从本篇预先报告排空。

本篇本身已经证明整个新的 D 零剩余原参数化、全部分母支付和同点完整原输入。它没有证明 $D$ 为赋值单位，没有宣布 W 排空，也不把独立 $U_0$ 或原物理秩的剩余行为自动补齐。
