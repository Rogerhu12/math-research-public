# 正确 Phi / beta 零面：整 Hmix 曲线的新 C3、C4 与完整九维原纤维——唯一首次输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

**状态：未执行输入。** 本文件不预报秩、单位、参数因式或整支空性。新目标是在整 $H_{\rm mix}=0$ 上加入真正三均值种子 $C_3,C_4$，保全部权头与几何重数，尝试返回原单位。旧 C37/H48/W71、旧四列目标、冻结 ab032d 同 Q Euclid 和已闭奇均值头曲线均不重新执行。

## 1. 源身份、固定次序与预算

唯一源文件：
2026-11-29-unit211-Phi-zero-beta-zero-entire-Hmix-new-C3-C4-nine-dimensional-original-fibers-8542.py。

- Git blob：373436270b705acf932530a01de51cf175b3fcd7。
- UTF-8：38321 bytes。
- SHA-256：b31a8144c4af8b2041ed0bf5c92a175bafc887ef645fa8f09792d4147bdc69b6。
- 数学文件依赖为零，只用标准库和既定 python-flint 0.9.0。
- 从导入 flint 前起，一次绝对 **120 秒、1 GiB**；外层 driver **135 秒**。所有域、因式分解、普通回代共用一个预算，不按域重置。
- 准备阶段仅 AST 语法读取及文本 SHA，没有导入、调用或运行数学源。

固定处理次序：

1. $s=-1/3$ 的完整二次 Q 纤维。
2. $\mathbb Q(s)$ 上的整 Q 三次及六种子有限原商。
3. 仅当第 2 步真实得到终端纯 $s$ cover 后，按“次数、字符串”固定次序处理全部 QQ 因子；第 1 步同因子复用已返回身份，不执行第二次。

每个有限商唯一目标是 **1**。不因失败另换 D 幂、改次序、加资源或续跑残余域。触界时准确记录最后实际 checkpoint，整个未返尾冻结。

本次纯证明来源：

- [完整中心化及全部头零纤维](../results/R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)，blob ce73cc7ea299ebe3712e9d325b99e7d5ed52a802。
- [整 Hmix 六个原值和几何头零精确商](../results/R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)，blob 7884f8db9261146ce19a5f702fa0c757b8fd27b0。
- [原矩幺模二次化与六元环境](../results/R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)，blob c7bf9852c7f98127d64f81e23a993daaed9ca324。

最后一篇已成首一 $\lambda^3$ 仅按显示公式恢复必要参数。源不生成旧 H48，不做旧四列伴随返回、旧因式或证书比较。本次新返回是它经新中心变换后的首一 $\zeta^3$ 和本次原标签。

## 2. 原图与全部允许的权单位

范围仍是正确 $\Phi=0$、物理 $D\ne0$ 图内第二 NV 头的整个 $\beta=b_N=0$ 必要商。不向 W、其他 Phi 分支或未分支原权环转移单位。定义
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P=2sL,\quad
K_q=Q+2s-2,\quad v=2u-3,
$$
$$
P_\Delta=JL-2svT_0=Q^2-2s^2Q+8s^2(s^2+s-1),\qquad P_+=Q+2s^2.
$$
原七式和旧权环固定为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\quad I_7=(F),
$$
$$
A=\mathbb Q[u,Q,U^{-1}],\quad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J.
$$
以下已刊完整排除支付同一原商内的 $u,P_\Delta,P_+$：

- [整个 u 零面](../results/R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-original-exclusion-and-u-unit.md)，formal 70349078ff4e3d7adab72e05c427b29355154bb2。
- [整个均值头四次曲线](../results/R150-appendix-unit211-Phi-zero-beta-zero-entire-mean-head-quartic-exclusion-and-length-7821.md)，formal 402a15188d11815515907d3365158a9d21b53bb9。
- [整个奇均值 t 头曲线](../results/R150-appendix-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-curve-original-exclusion-and-quadratic-head-unit.md)，a418 唯一实际两整域普通原返回。

故可用 $\mathcal A=A[u^{-1},P_\Delta^{-1},P_+^{-1}]$ 表示同一原商。所有允许分母的普通支撑是
$$
B_M=QM=-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1),
$$
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)[Q-2s(s-1)]B_M(Q+2s-2)\\
&\cdot[Q+4s(s-1)](Q-4s^2)(Q+2s^2)P_\Delta .
\end{aligned}
$$
终端只剥 W 支撑。$3s+1$、Hmix、新 Q/几何头和任一终端纯 $s$ 因子不预先反演。$D,t,\lambda,\zeta$ 均不反演。

本次不使用已撤回的 W/e207 普通 mean(1) 结论或其 Bv 单位。上述三份 Phi 旧源本来均显式使用正确 dual 交叉式。

## 3. 新中心、真 Gram 与显式 dual E1

新坐标
$$
\lambda=\lambda_*-\kappa_\lambda\zeta,\quad
\lambda_*=\frac{J}{4\ell Q},\quad
\kappa_\lambda=\frac{J}{4us},\quad c=\frac{K_q}{2u},
$$
$$
f=u-\frac12-c\zeta,\quad
x=u-\frac12-v\zeta+\frac{\theta t}{4\delta},\quad
y=\frac12+\zeta-\frac{ut}{4\delta},\quad\theta=u-\ell Q
$$
在普通有理函数环内返回
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=f-V+bct=\frac{P\lambda+4s^2f+sT_0}{Q},
$$
$$
V=\ell x+my,\quad W_1=T_0/2+2uf,\quad
T=T_0E/P-\ell,\quad
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad w=\lambda-1-T.
$$
这里 $\zeta$ 不是旧变量 $Qt$。

在整个 $\rho^2=\delta$ 代数中，
$$
b=\ell/2+m\rho/(2\delta),\quad c_{\rm wt}=\bar b,\quad
p=1+\rho,\ q=\bar p,\ X=x+\rho y,\ Y=\bar X,
$$
$$
a=1-\ell,\quad r_B=X-ap-c_{\rm wt}t,\quad r_C=Y-aq-bt.
$$
四行是
$$
(0,0,p,q),\quad(0,2E,r_B,r_C),\quad
(p,r_B,0,t),\quad(q,r_C,t,0).
$$
真正 dual 乘法为
$$
vw=(v_0w_0,\ v_0w_1+v_1w_0,\ v_2w_2,\ v_3w_3).
$$
记 $\tau(v)=av_0+v_1+bv_2+c_{\rm wt}v_3$、$d=K1$、$F_2=\tau(d)$。
源不调用普通 mean(1)，而直接写
$$
E_1=2\tau(g_0g_1)-2(Kd)_1-4d_0d_1+2F_2d_1.
$$
其他均值保真 $d\,d$。N1 用完整极化；E2/E3/NV 在同一
$h=\lambda-\tfrac12-\rho\sigma$、$k=\bar h$ 上构造。完整
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vKv)
$$
保留两个 F2 项，不将 f=0 特例移入当前自由 f 图。

## 4. 整 Hmix 三次及二次降头

普通新权关系为
$$
\begin{aligned}
H=\mathcal H=QH_{\rm mix}
={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
 -16s^3(s-1)(s^2+2s-1).
\end{aligned}
$$
$Q$ 已付，所以两者定义同一原闭支。
$s=-1/3$ 时
$$
H=-\frac4{729}(243Q^2-84Q-224).
$$
判别式是 $12^2\cdot1561$，故这是完整 QQ 二次域，不选根。
源先令 Base=$\mathbb Q[s]/(3s+1)$，保整个 Q 二次商。
统一实现不依赖该 Q 商为域。

一般部分取 Base=$\mathbb Q(s)$。以后每个常数域重新按实际系数 trim Q 次数，不把泛型首项当该域单位。H 若实际为零多项式就保整个 Q 纤维；非零常数只能以普通 H 乘子关闭。完整三次首项零纤维先行处理，后续同因子不重复执行。

## 5. 真正新增 C3、C4 的七原加 H 普通来源

沿完整系数表写
$$
E_1=a_Et^2+c_E\zeta t+A(\zeta),\quad
E_{B,o}=k_ot^2+(o_*+o_1\zeta)t+B(\zeta),
$$
$$
a_E=-bc\ell Q/(2\delta),\quad c_E=-2bcT_0/u,\quad
k_o=mP_+/(4\delta^2),\quad o_*=\ell s^2/\delta.
$$
源从真 Gram 返回全部二次和常数系数。
令
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d,\quad
\gamma=c_E/a_E,\quad d=A/a_E,
$$
$$
r_*=-k_o/a_E,\quad p=(B+r_*A)/o_*,\quad
\mathcal L=(E_{B,o}+r_*E_1)/o_*=(1-h\zeta)t+p,
\quad h=H/(2u\ell^2Q^2s^2).
$$
正确原组合
$$
2\mathcal R+E_1-\ell E_{B,e}-mE_{B,o}=0
$$
给
$$
r_R=2sv/(\ell Q),\quad c_R=-2bcP_\Delta/(u\ell Q),\quad
\mathcal M=(\mathcal R-r_RE_1)/c_R=\zeta t+q(\zeta),
$$
$$
\mathcal M=-\frac{1+2r_R}{2c_R}E_1+
             \frac{\ell}{2c_R}E_{B,e}+\frac{m}{2c_R}E_{B,o}.
$$
$c_R$ 的单位来自已成 PDelta 排除，不是新假设。
本次新种子是
$$
C_3=q-\zeta p,\qquad C_4=p^2-\gamma\zeta p+d.
$$
在未取 H 商前，源完整返回
$$
C_3=\mathcal M-\zeta\mathcal L
-\frac{\zeta^2t}{2u\ell^2Q^2s^2}H,
$$
$$
C_4=q_E-(t-p+\gamma\zeta)\mathcal L
-\frac{\zeta t(t-p+\gamma\zeta)}{2u\ell^2Q^2s^2}H.
$$
故整 H=0 七原系统精确等价于
$$
t+p,\quad C_3,C_4,E_2,a_N,E_3,NV,\qquad a_N=N_1-2sE_1.
$$
固定六种子次序
$$
\mathcal S=(C_3,C_4,E_2,a_N,E_3,NV),\quad
\deg_\zeta\mathcal S\le(3,4,2,2,3,3).
$$
两新种子真实进入全部基倍列。最终某乘子若为零则如实记，不预删种子。
这是新的完整原目标，不是旧 E2/$a_N$ 的 C37 门改名。

## 6. 必要原矩三次与真正九维环境

仅按已刊定义
$$
c_M=\frac{2P}{T_0(J-Q)},\quad
\mathcal H_M=
\begin{pmatrix}
\ell-2&0&\ell-4&c_M(J\ell-T_0)\\
-2m&\ell-2&-3m&-c_MJm\\
\ell\delta&-2m&3\ell\delta&-c_M\delta(J\ell-T_0)\\
0&\ell\delta&-m\delta&c_MJm\delta
\end{pmatrix},
$$
$$
\Delta_M=2Pm\delta(3-2\ell),\quad
\nu=\operatorname{adj}(\mathcal H_M)e_0/\Delta_M
$$
恢复四个必要三阶系数，不计算旧四阶支持。
取
$$
q_\lambda=(\nu_0\lambda+\nu_1\sigma+2\nu_3f)E_2+\nu_2E_3+\nu_3NV,
\qquad q_\zeta=q_\lambda/(-\kappa_\lambda)^3.
$$
源返回新 $\zeta^3$ 首一性及普通七原标签，不倒 $\nu_2,\nu_3$ 或未知个别头。

对 Base=$\mathbb Q(s)$ 或整 $K_\phi$，实际非零 H 首一化为 $H_0$。
循环真实 $\gcd(H_0,W)$ 并精除至
$$
H_0=B_{\rm bad}g_Q,\qquad \gcd(g_Q,W)=1.
$$
代码另返回
$$
B_{\rm bad}\mid W^{\deg H_0},
$$
故只删完整旧单位 primary。$g_Q$ 不取平方自由部分。
若 $g_Q$ 非常数，则
$$
S=(\mathrm{Base}[Q]/(g_Q))[\zeta]/(q_\zeta)
$$
是真实顺次首一商，Base 上自由维数 $3\deg g_Q\le9$。
Q 商允许非域、幂零；AQ 类型没有任意逆。所有旧分母均逐 xgcd 真逆乘回。

固定基 $Q^j\zeta^k$ 按 $k=0,1,2$、$j=0,\ldots,\deg g_Q-1$ 排序。
六种子乘全部基，恰 $18\deg g_Q$ 列。全部列先完成首一余式返回，再按固定顺序线性消元。
满秩时可停止增加线性基，不省略已经构造的全部原列。
唯一目标 1 不在列模就保完整纤维。

## 7. 泛型单位须落回八个普通原乘子

有限目标若返回，源恢复
$$
\sum_i\Omega_i\mathcal S_i-1=Kq_\zeta+g_Q\Lambda
$$
的普通首一除法；余式每个 ζ 系数的分子必须实际整除 $g_Q$。
由 $H=(\operatorname{lc}_QH)B_{\rm bad}g_Q$ 得
$$
1=\sum_i\Omega_i\mathcal S_i-Kq_\zeta
-\frac{\Lambda}{(\operatorname{lc}_QH)B_{\rm bad}}H.
$$
最后形式分式只作完整原来源恢复。$B_{\rm bad}$ 的 Q 支撑已由旧单位正幂支付；新纯 s 主元不能据此丢掉。

先把种子和 $q_\zeta$ 的标签合成最终七原加 H 的八个乘子，
再除以各原式的实际分母，转到普通原分子。
只从这些**最终约分乘子**取 LCM，完整普通乘回，统一约去目标和全部八乘子的共同因子，再只剥 W 并重新乘回。
剩余必须真正是非零纯 $s$ 多项式 C；否则不宣称 cover 完成。
实际成功只给
$$
C(s)\in(I_7,H)
$$
在已付环中的原来源。所有未付纯 s 极点都在 C=0 继续，不由泛型无解推整图空。
generic 的唯一目标没有返回，就不生成猜测 C 或伪造常数域尾。

## 8. 全常数域的普通 QQ 九源返回及重数

只对真实 C 作一次全 QQ factor 和完整乘回，保全部重数。
每个整个 $K_\phi$ 都从同一原定义重新取值，实际 trim Q，保好 Q 主分量的所有重数及首一 ζ 三次。
没有数值根、模 p 提升或单个嵌入。

1 在有限商返回后，仍先合八原乘子。
实际 Q 分母 LCM $D_Q$ 必须经真实 gcd/精除证明只由旧 W 支撑，再实际返回
$$
D_Q\mid W^r.
$$
于是整个 $K_\phi[Q,\zeta,t]$ 有
$$
W^r=\sum_{i=0}^6B_i\operatorname{num}(F_i)+B_HH.
$$
若分母常数，$r=0$，目标就是 1。
各系数取 QQ 多项式代表后，继续精确返回
$$
W^r-\sum_{i=0}^6\widetilde B_i\operatorname{num}(F_i)-\widetilde B_HH
=B_\phi\phi(s)
$$
及普通全乘回。
这才是七原、H、φ 共九源证书，不能用坐标余零替代。
若 W 在整域本来就是零多项式，直接以普通 $W=B_\phi\phi$ 返回旧单位禁支。

W 已付，所以每个闭域给 $(I_7,H,\phi)=1$。
若 $C=c\prod\phi_i^{e_i}\in(I_7,H)$ 且所有 $\phi_i$ 都在原商为单位，
则 C 也为单位，合成整个商为零。这保留所有 $e_i$ 厚度，不只是 reduced 点。
亦可逐 CRT primary 用有限几何级数提升。
只要任一域未返回，它必须全部保留，不能宣称整 Hmix 空。

## 9. 回执与结论的准确边界

源只输出统计、次数、项数、SHA 与小标签 profile，不保存可再生系数载荷。
阶段是新 C3/C4 原来源、每个整 Q 商、全部六种子有限列、唯一目标、最终八/九原普通式。
若停止在坐标、形式分式或中间 primary 步骤，只记真实最后阶段，不冒称原单位。

最大可能结论仅为当前正确 Phi / beta 原商内整 $H_{\rm mix}=0$ 排除，
从而 Hmix 在同一原商为单位。
它不是整个 beta 空，也不关闭全 Phi、全 unit211 或通常 Hilbert 不变子空间问题。
本输入不修改任何旧实际记录或冻结目标。

