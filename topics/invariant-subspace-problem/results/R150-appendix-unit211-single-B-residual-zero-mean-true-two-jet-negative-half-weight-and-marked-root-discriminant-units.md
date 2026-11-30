# unit211：单 B 余根零均值图的真实二 jet、负半权排除与 marked 二次判别式单位

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯手证明，数学程序执行 0 次。** 本篇继续同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling，施 $H_B=0$ 和 $x=\tau(g_B)=0$。新的普通付款是
$$
H'(B),\qquad \tau(g_B Z_2),\qquad 2b+1
$$
及真实归一切向系数 $\alpha$。其中 $Z_2$ 是实际 B 参数的二阶 jet，绝非自由 Gram 变量。

这还支付整个余二次 H 的判别式，并在本图唯一恢复其另一根 S。S 与 A、B、C、Z、R 都分离。本篇不宣称 HB0/x0 全空，不反未付的正半权头 $2b-1$，也不使用任何被冻结数学尾。

## 1. 来源、原范围与常数尺度

使用：

- [原接触分类与精确二重图](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，4f4261aa4a1ffd99e6313e23381f521b56f47685，§2(8)定义 $R=[1:0]$ 及其消失线性坐标 $Y$；§2(13)的精确 $e=2$ 图是 $G=Y^2H_2$ 且 $H_2(R)$ 为原单位。这正是本文 $H(R)$ 最高系数单位的来源。
- [原梯度头 Lambda 单位与真实 B 切向恢复](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，**正确修订 blob a364c1bc9af2161cd1ed40bdda5d0f8878e63260**。其先前未刊27651尾已撤回；本文只用正确修订的二十二列普通证明。
- [一般 R 完整原 N/mean](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，最终 a5be88d5ad766175a70d02ef6157b602a98308e7。
- [同根三次及完整 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，3da43c8664ddb71b8362c3e689d868a55fec0ae6，§2–4保 $C_n=\upsilon a_RH$、全部二次重根与真实四列。
- [第二原中心、相位及位置恢复](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，c43abc1d8415df4ab1ca01ef0589f3000767de85，§7–8真实 ruling 基和原 Hermite 基之间可逆。
- [整 HA 原排除](R150-appendix-unit211-entire-single-A-residual-original-jet-quadratic-core-and-full-node-trace-unit-exclusion.md)，0d2b7a18a8df149fcda46248199bfeadc5c898d6，4004。
- [HB/HC 原交面排除](R150-appendix-unit211-exact-double-ruling-B-C-residual-original-exclusion-and-cyclic-active-intersection-module.md)，3e6458d55ce1116f9086c3909d5c8ed3f5a179a2，3980。

用适配 marked R 的真实局部坐标把 R 送至无穷远，**同时运输固定 K**。A、B、C、Z 与 R 的差均为已付旧几何单位，因而在本坐标中有限；不把原数值 R=∞ 的结论搬过来。

允许把同一真实曲线和零列除以 B 点的旧非零列尺度 $\omega_B$。以下记该共同规范后的真实函数为 $Q(s)$、$U(s)$，于是
$$
Q(B)=g_B,\qquad U(B)=U_B.
\tag{1}
$$
原最高梯度乘 $\omega_B^{-3}$，二阶梯度乘 $\omega_B^{-2}$；这两项都是原单位，全部参数导数按同一常数尺度运输。这里 $\omega_B$ 对曲线参数 s 是常数，不在求导时改变活动数据。

按既刊真实可逆基，可以取四个实际向量
$$
\mathbf e_0=1,\quad \mathbf e_1,\quad \mathbf e_2,\quad \mathbf e_3
$$
并写
$$
\boxed{
Q(s)=sF(s)\mathbf e_0+F(s)\mathbf e_1
+sH(s)\mathbf e_2+H(s)\mathbf e_3.
}
\tag{2}
$$
令 $\mathbf e_0=1$ 只吸收旧真实常数尺度到 F 及相应基，未引入新参数逆。
F 四次，H 二次，$F(R),H(R),\operatorname{Res}(F,H)$ 均为已付原单位，$H(B)=0$。所有基逆来自上述旧真实列，不凭逐点自由坐标替代。

本图沿用 $p=d=1$ 的原普通规范，
$$
\tau=(a,1;b,c),\quad
g_B=(1,s_0,0,l),\quad z=l-1,\quad s_0=-czl .
$$
这里 $s_0$ 是 Gram 项，区别于曲线参数 s。已有
$$
b,c,l,z,f,P_B,U_B,\Lambda\in R^\times,\qquad
x=\tau g_B=0,\quad e_B=\tau g_B^2=0,\quad J_B=0.
\tag{3}
$$
本篇的 $e_B^{\rm id}$ 表示 B 点幂等元；不与二矩 $e_B$ 混写。

## 2. 原自极一阶值直接付 H'(B)

在 $H(B)=0$ 上，(2)给
$$
g_B=F(B)(B\mathbf e_0+\mathbf e_1).
\tag{4}
$$
原无基点 Bézout 身份 $I_FF+I_HH=1$ 在 B 评价，支付 F(B)。

记 $\varepsilon_B$ 为实际活动代数的 B 评价。原固定核自极
$k(B,B)=\partial_1k(B,B)=0$ 给
$$
\varepsilon_B(Q(B))=\varepsilon_B(Q'(B))=0.
\tag{5}
$$
它是原真实 K 的恒等式，不是新 mean。由于
$\varepsilon_B(\mathbf e_0)=1$，(4)先给
$\varepsilon_B(\mathbf e_1)=-B$。再按 s 真求导 (2)，(5)准确给
$$
\boxed{
F(B)+H'(B)\,
\varepsilon_B(B\mathbf e_2+\mathbf e_3)=0.
}
\tag{6}
$$
因此 H'(B) 为单位，其普通 inverse 明确为
$$
\boxed{
H'(B)^{-1}=-\,\varepsilon_B(B\mathbf e_2+\mathbf e_3)/F(B).
}
\tag{7}
$$
若尚未取 $H(B)=0$ 或 (5)原商，则导数式额外保
$F'(B)\varepsilon_B(B\mathbf e_0+\mathbf e_1)$ 与
$H(B)\varepsilon_B(\mathbf e_2)$；两项都有前述原值的普通标签。没有在含 nil 环用“简单根”口头替代 (6)。

## 3. 真双线性极式的二阶值单位

定义实际线性泛函
$$
\varphi(h)=\tau(g_Bh).
$$
由 (3)、(4)，
$$
\varphi(\mathbf e_0)=0,\qquad \varphi(\mathbf e_1)=0.
$$
所以原五次截面准确为
$$
\boxed{
\Phi(s):=\varphi(Q(s))=H(s)(A_0s+B_0),\quad
A_0=\varphi(\mathbf e_2),\ B_0=\varphi(\mathbf e_3).
}
\tag{8}
$$
这里 $A_0,B_0$ 是真实基上的系数，不能改成自由参数。

$p=d=1$ 给 $\varphi(n_A)=1$。以旧基逆写
$n_A=\sum h_i\mathbf e_i$，便有
$$
h_2A_0+h_3B_0=1.
\tag{9}
$$
所以 $(A_0,B_0)$ 的单位理想有实际普通来源。

前篇正确 Lambda 付款和原 P/N 一阶 jets 已给
$\Phi'(B)=\tau(g_BQ'(B))=0$。完整未取商差为
$$
\Phi'(B)-H'(B)(A_0B+B_0)=H(B)A_0.
\tag{10}
$$
用 (7)支付实际余式后，得 $B_0=-BA_0$。由 (9)随之
$$
\boxed{A_0^{-1}=h_2-Bh_3.}
\tag{11}
$$
这不假设某个任意首项非零，而是先付整个两系数理想，再用原 marked 一阶源。

再真求二阶导数，完整差式为
$$
\Phi''(B)-2A_0H'(B)=H''(B)(A_0B+B_0).
\tag{12}
$$
于是
$$
\boxed{\Phi''(B)=2A_0H'(B)\in R^\times.}
\tag{13}
$$
这是原双线性极式在 B 的二阶值，**不是**固定核的自极曲率
$\partial_1^2k(B,B)$；后者的特殊零面没有在这里被删除。

## 4. 固定 beta 的真实 covariant jets

设
$$
\beta=\frac{U'(B)}{U_B},\qquad
Z_j=(\partial_s-\beta)^jQ(s)\big|_{s=B},\qquad
u_j=(\partial_s-\beta)^jU(s)\big|_{s=B}.
\tag{14}
$$
在每个基参数点，beta 对 s 取常数。这里没有把 beta 再作为 s 的函数求导。
$u_1=0$ 是定义恒等式。

原全系数来源允许所有这些真实 jets。固定定义
$$
\widehat F_{P,j}=(\partial_s-3\beta)^j
\{P(Q(s))+\rho U(s)^3\}\big|_B,
$$
$$
\widehat F_{N,j}=(\partial_s-2\beta)^j
\{N(Q(s))+\rho mU(s)^2\}\big|_B .
\tag{15}
$$
指数3、2分别来自原齐次度，不能都用同一个导数算子。

由前篇的真实切向式，
$$
Q'(B)=\beta_0g_B+\alpha(1-e_B^{\rm id})
\pmod I,
$$
其中
$$
\beta_0=\frac{Q'_C(B)-Q'_A(B)}z,\qquad
\alpha=\frac{lQ'_A(B)-Q'_C(B)}z .
\tag{16}
$$
不先假设 alpha 为单位。更完整地，在尚保
$\delta=\varphi(Q'(B))$ 误差时，
$$
Q'(B)=\beta_0g_B+\alpha(1-e_B^{\rm id})+\delta n_A.
$$
由前篇完整原 P 的微分，
$$
DP(g_B)[1-e_B^{\rm id}]=0,\quad
DP(g_B)[g_B]=3P_B,\quad DP(g_B)[n_A]=3/2.
$$
故
$$
\boxed{
\beta_0-\beta
=\frac{\widehat F_{P,1}}{3P_B}-\frac{\delta}{2P_B}
}
\tag{17}
$$
模此前已列 $x,e_B$ 普通误差成立。因此，所有差都回原源，
$$
\boxed{Z_1=\alpha(1-e_B^{\rm id})\pmod I.}
\tag{18}
$$

因为 $\Phi(B)=\Phi'(B)=0$，(14)又给
$$
\boxed{\varphi(Z_2)=\Phi''(B).}
\tag{19}
$$
未取商时其差正是 $-2\beta\Phi'(B)+\beta^2\Phi(B)$。
所以 (13)支付真实 $\varphi(Z_2)$ 单位；没有把 Z2 当作另一个待选二阶向量。

## 5. 两个完整原二 jet 的普通消源

记 $e=1-e_B^{\rm id}$，$B_N=D^2N$。从前篇完整原 P/N 定义可直接计算
$$
D^2P(g_B)[e,e]=0,\qquad
N(e)=\frac{bf(2b+1)}2.
\tag{20}
$$
第二式也由
$N(1)=0$、
$N(e_B^{\rm id})=bf(b-1/2)$ 和
$B_N(1,e_B^{\rm id})=-bf$
直接给出。此处没有把 $2b+1$ 当作旧单位。

由 (14)–(15)和 $u_1=0$，
$$
\begin{aligned}
\widehat F_{P,2}
&=DP(g_B)[Z_2]+D^2P(g_B)[Z_1,Z_1]+3\rho U_B^2u_2,\\
\widehat F_{N,2}
&=DN(g_B)[Z_2]+2N(Z_1)+2\rho mU_Bu_2.
\end{aligned}
\tag{21}
$$
令
$$
K_B(h)=3P_BDN(g_B)[h]-2N_BDP(g_B)[h].
$$
完整未取商恒等式为
$$
\boxed{
\begin{aligned}
K_B(Z_2)+6P_BN(Z_1)
-2N_BD^2P(g_B)[Z_1,Z_1]
={}&3P_B\widehat F_{N,2}-2N_B\widehat F_{P,2}\\
&-6\rho U_Bu_2(mF_{P,B}-U_BF_{N,B}).
\end{aligned}}
\tag{22}
$$
因此 u2 不需取逆，也没有删去任何二阶目标项。

(18)的误差同样完整保留：设 $\zeta=Z_1-\alpha e$，则
$$
N(Z_1)-\alpha^2N(e)=\alpha B_N(e,\zeta)+N(\zeta),
$$
$$
D^2P(g_B)[Z_1,Z_1]
=2\alpha D^2P(g_B)[e,\zeta]+D^2P(g_B)[\zeta,\zeta].
\tag{23}
$$
$\zeta$ 的每个坐标由 (16)–(18)普通返回前篇一阶源。

前篇完整原梯度身份是
$$
K_B(h)=\frac{3P_B}{2lz}\Lambda\,\varphi(h)
\pmod I,
$$
其三方向和实际基逆误差均已给出。代 (20)–(23)后得到
$$
\boxed{
\Lambda\,\varphi(Z_2)+2bf\,lz(2b+1)\alpha^2\in I.
}
\tag{24}
$$
这里 I 包含真实原最高、二阶系数、mean 及本图定义；没有加外部 R mean。

由 (3)、(13)、(19)，(24)第一项是已付单位。因此普通给
$$
\boxed{(2b+1)\alpha^2\in R^\times.}
\tag{25}
$$
在任意交换基环，一个乘积为单位则每个因子均为单位；其逆例如直接用该乘积的逆乘另一个因子。故
$$
\boxed{2b+1\in R^\times,\qquad \alpha\in R^\times.}
\tag{26}
$$
这完整关闭 b=-1/2 的原整面，并保 alpha 的全部幂零边界。没有提前取二次根，也未把 $2b-1$、$1-b$ 或任一新 curvature 头取逆。

## 6. 余二次 H 的整判别式与另一根 S

将 H 用其旧最高系数归一首一：
$$
H(s)=s^2+h_1s+h_0.
$$
普通恒等式
$$
\boxed{\operatorname{Disc}(H)=H'(B)^2-4H(B)}
\tag{27}
$$
和 (6)–(7)支付整个二次判别式单位。该结论只在现在的 HB0 真实图中成立，不回写成一般 e2 的全 H 判别式单位。

令
$$
S=-h_1-B.
$$
完整未取商分解为
$$
\boxed{H(s)=(s-B)(s-S)+H(B).}
\tag{28}
$$
所以另一根 S 在原基环中唯一恢复，且
$$
B-S=H'(B)\in R^\times.
$$
没有通过取平方根选择两个根中的一个；B 本来就是已标记的实际活动点，(28)保所有原厚度。

整 HA 排除及 HB/HC 交面排除给 $H(A),H(C)$ 单位。用原活动差单位，(28)分别支付
$$
A-S,\ C-S\in R^\times.
$$
在真实适配图中 $H(R)$ 的最高系数已为单位，故 S 不等于 R。

Z 也不遗漏。旧原二重层有
$$
U=YV,\qquad V=\tau_0F+HL_2,\qquad \tau_0\in R^\times.
$$
这里 $\tau_0$ 是已刊原残余常数，区别于活动迹。$Y$ 是 marked $R$ 的消失线性坐标；在同一适配 frame 中，$Y(Z)$ 是原 $Z-R$ 差单位，而非仅由“Z 有限”的记号假设。准确来源是 c43abc1d8415df4ab1ca01ef0589f3000767de85 §2式(5)前的原位置差付款，以及 3da43c8664ddb71b8362c3e689d868a55fec0ae6 §4式(7)的齐次 $U=YV$。实际 $U(Z)=k(Z,Z)=0$，除已付 $Y(Z)$ 遂普通得到 $V(Z)=0$。
由原 $I_FF+I_HH=1$，
$$
1=H(Z)\left[I_H(Z)-I_F(Z)L_2(Z)/\tau_0\right].
\tag{29}
$$
因此 $H(Z)$ 单位，继由原 Z-B 差和 (28)支付 $Z-S$ 单位。

最终 S 与全部
$$
A,\ B,\ C,\ Z,\ R
$$
分离。原同根三次 $C_n=\upsilon a_RH$ 因三个实际根 R、B、S 分离，其判别式也在本图为单位；尺度 $\upsilon$ 与齐次位置因子均是已有原单位。这里没有把另一根 S 改成原活动点或任意自由参数。

## 7. 固定 K、无穷远与后继边界

所有函数 Q、U、$\Phi$、Z2 来自同一原 K 和同一点真实列。把 R 送至无穷远时，K 与活动 Hermite germ 同时变换；B 在原坐标为无穷远时仍因 B-R 原差单位落入本适配图。改局部参数使真实一 jet 乘单位，二 jet 另加一 jet 项；(10)、(12)、(19)保完整已知值和一 jet 误差，所以 marked 二阶单位不丢。

新增内容是一个实际负半权面排除、真实切向尺度付款，以及当前 HB0 图上余二次的全部根分离。下一仍须把这个真实 S、固定 K 以及完整原 P/N/mean 联结；本篇不把这些单位当作 HB0/x0 已经排空，也没有启动任何新的数学程序。
