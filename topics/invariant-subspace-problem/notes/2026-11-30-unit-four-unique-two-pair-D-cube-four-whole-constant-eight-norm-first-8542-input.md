# FIRST 输入：唯一 2+2 半权整 D³=4 常数域、平方零厚度与八个新原 norm

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
状态：数学执行 0 次，导入执行 0 次；没有运行 AST、rank、gcd、因式、求根或 pilot。

## 1. 唯一身份与固定预算

建议源码路径：notes/2026-11-30-unit-four-unique-two-pair-D-cube-four-whole-constant-eight-norm-first-8542.py。

冻结 Git blob：9ab5e6c94ae49942e44b5d5651ca5d5ae26dd87d。  
准确字节数 25,738；693 行。SHA256：

504ebfb12b50737b87a04e203110aaa07a6b2b34124a551558a6fc253550e1ae

数学运行只由 root 真实登记、发布并唯一启动。固定预算：

- 源码最初时钟起 120 秒，包含导入与全部原定义。
- 地址空间 1 GiB，外层总限至多 135 秒。
- Python 与 python-flint 版本由实际驱动登记；本源使用 fmpq、fmpq_poly 的普通精确算术。
- 全八源形成后，固定原顺序进入一个整 K[t] extended gcd。
- 唯一目标 1，或字面 W_old 的 deg(g) 次方。
- 不抽样、不预试、不选根，不临时追加投影或其他目标。
- 根规则 12 下，已知实现错误若修复，保原失败并另记实际身份和次数；未返范围始终如实保留。

本源没有调用任何旧数学源或取回旧大输出、gcd、因子系数。

## 2. 真正新范围与全常数域

新范围是四约化活动点、孤立零点四邻、m 非零的唯一 2+2 半权原图之整闭面

$$
D^3-4=0.
$$

已完成 U0、T0、S0、h0/k0 的实际结果只提供原单位，不重跑它们。

定义及双向来源：

1. [一般 weighted trace 与倒数二次模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)；
2. [完整 N trace 和 D−2 单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-N-trace-and-center-moment-units.md)；
3. [全常数域及平方零模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-D-cube-four-whole-constant-field-and-square-zero-model.md)，blob 6f9fe513c5c45500dfe629df420e53294627b355；
4. [新 h/k 单位、真八元与八 norm 原输入](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-D-cube-four-eight-original-norm-model.md)，blob a771c643bae26dff7b78e75e5f33217611d8902b。

采用整个

$$
K=\mathbb Q[\theta]/(\theta^3-2),\qquad D=\theta^2.
$$

三次由 Eisenstein 不可约。源码在整个三维常数域工作，不选择实根或复嵌入；全部三个共轭保留。这不是有限特征计算，不把模空性提升 QQ。

## 3. 双重退化与全部参数分母

置 $x=t^2,L=x-1,\eta=x-D,\sigma=t-D\rho$。准确普通身份是

$$
\sigma^2=DQ_\rho-\frac{\eta}{4}(D^3-4),\qquad
Q_\rho=D\rho^2-2t\rho+1+\eta D^2/4.
\tag{1}
$$

整面保 $\sigma^2=0$，绝不直接设 $\sigma=0$。

全图旧单位 $H=hkz$ 与恢复

$$
H_0=-\frac{\eta(4t^2-D)}{2Lt},\quad
H_1=\frac{D(2t^2-D)}{2Lt^2},\quad H=H_0+\sigma H_1
$$

给 $H_0(H^{-1}+\sigma H_1H^{-2})=1$，所以整条件图支付
$4t^2-D$ 及 $2t\pm\theta$。此处使用真实 h0 actual
run46325247808/job141542415613，不重建或执行它。

记 $c_D=3D-4,\ell_\pm=c_Dt\pm2$。源码全部参数分母只能使用九个已付线性因子：

$$
t,\ t-1,\ t+1,\ t-\theta,\ t+\theta,\quad
t-2/c_D,\ t+2/c_D,\quad t-\theta/2,\ t+\theta/2.
\tag{2}
$$

$t^2-1$ 来自原 $\alpha,\beta$；$t^2-D=\eta$ 来自 S0；
$\ell_\pm$ 来自旧 X、Y 与有限平方零逆；最后两因子来自 H 单位。
$c_D(c_D^2+12c_D+48)=44$ 给常数逆。

Loc 系数类只记录这些线性因子的非负指数分母，并按固定因子普通精除规范化。定义层没有源理想 gcd，也没有反演 $K/\mathbb Q$ 的系数范数。每个 old_inverse 必须把给定分母完整乘回这九因子与非零 K 常数；残余非恒式是实际断言边界。

## 4. 真八元与全部普通基乘法

令

$$
a_0=-\frac{(t+\theta)(2t-\theta)^2}{4\ell_-},\quad
a_1=\frac{2L(Dt-1)}{\ell_-^2},
$$

$$
b_0=-\frac{(t-\theta)(2t+\theta)^2}{4\ell_+},\quad
b_1=\frac{2L(Dt+1)}{\ell_+^2}.
$$

固定三角首一关系

$$
q_\sigma=\sigma^2,\quad
q_h=h^2-a_0-a_1\sigma,\quad
q_k=k^2-b_0-b_1\sigma .
\tag{3}
$$

全部八基为 $\sigma^\epsilon h^i k^j$。先短除 k²，再 h²，最后 sigma²；全部 64 个基乘积各保三个普通商并乘回。所有实际原运算留有限 DAG，原乘子由这 64 个已返基商双线性合成。

K 的全部九个常数基乘积也保普通商。未约化乘积
$\sum_{i=0}^4c_i(t)\theta^i$ 除以 $\theta^3-2$ 的准确商为
$c_3(t)+c_4(t)\theta$。常数求逆固定用

$$
(a+b\theta+c\theta^2)^{-1}
=\frac{a^2-2bc+(2c^2-ab)\theta+(b^2-ac)\theta^2}
 {a^3+2b^3+4c^3-6abc}.
\tag{4}
$$

分母是非零有理常数，不是未知 t 多项式的 norm。全部常数三次误差仍由普通基商给出。

定义
$I_h=(a_0-a_1\sigma)/a_0^2$、
$I_k=(b_0-b_1\sigma)/b_0^2$，则

$$
h^{-1}=hI_h,\quad k^{-1}=kI_k,\quad
z=(H_0+\sigma H_1)hkI_hI_k.
\tag{5}
$$

(5) 回原 $hkz=H$，并完整返回 $4ABz^2=\eta$。没有选择独立 z 根。三角关系普通回到原四 mean、weighted 节点 trace、权恒等式及本次 D³−4。

## 5. 完整真实 Gram、四 mean 与四 P/N

$r,d,H,X,Y$ 保前稿全部 sigma 一次项。活动块是
$G_{AB}/g=(t+1)X$、$G_{CD}/g=(t-1)Y$；cross 四系数全部用一般 mean 的真实恢复，任何零 cross 边均保留。

源码先形成四权、四真行、四 mean，并返回原 Qrho、HKz、权平方、J、旧线性 weighted trace 和完整参数恢复。真型为

$$
P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$

$$
N(Z)=\tau[(d_{\rm vec}-f)Z^2]/2-\tau Z\,\tau(d_{\rm vec}Z)
+f(\tau Z)^2+\tau(Z\widehat DZ)/4.
$$

每个 $p_i,n_i$ 都是同一真行的完整 P、N。源也返回
$T_N=\tau n_i$ 的准确原式及 $\tau p_i-2T_N=0$。
没有用错误 dual mean、半个节点或某个最高项替代全值。

## 6. 八个新来源与十五个明确原标签

原定义 $M=\tau u=m/g$。全部普通原标签明列：

- 四 mean $E_A,E_B,E_C,E_D$；
- 四 C 节点 $C_i=p_i+u_i^3$；
- 四 H 节点 $H_i=n_i+Mu_i^2$；
- 零点 $E_w=\tau u^2-2M^2$；
- 零点 $P_w=\tau u^3/2-3M\tau u^2/2+M^3$；
- 零点 $N_w=N(u)$。

共十五源；$M=\tau u$ 是原定义，不冒充额外新方程。

前四值先取 $S_i=2n_i^3-T_Np_i^2$，其完整普通来源是

$$
S_i=2H_i(n_i^2-Mu_i^2n_i+M^2u_i^4)
+2M^3C_i(p_i-u_i^3)-p_i^2(\tau H-ME_w).
\tag{6}
$$

固定

$$
F_1=(S_A+S_B)/2,\quad F_2=h(S_A-S_B)/2,\quad
F_3=(S_C+S_D)/2,\quad F_4=k(S_C-S_D)/2.
\tag{7}
$$

再令
$\Lambda=\prod_i(2n_i)$、
$R_i=\prod_{j\ne i}(2n_j)$、
$V_i=p_iR_i$。准确同点桥是

$$
2M V_i-\Lambda u_i=2MR_iC_i-2u_iR_iH_i.
\tag{8}
$$

后四值固定为

$$
F_5=\tau V-\Lambda/2,\quad
F_6=\tau V^2-\Lambda^2/2,\quad
F_7=\tau V^3-\Lambda^3/2,\quad F_8=N(V).
\tag{9}
$$

(8) 的有限幂差分别使用
$\tau u=M$、
$\tau u^2-2M^2=E_w$、
$\tau u^3-4M^3=2P_w+3ME_w$；
完整二次极化给 Nw 来源。没有除 Lambda 或先选某个节点比值。

唯一固定顺序是 FA0、FA1、FB0、FB1、M1、M2、M3、Nzero。
所有八值必须先完整形成，才开始源理想 Euclid。

## 7. sigma² 的实际 norm 与终端分母

两块真实换标给每个新值

$$
F_i=A_i(t)+\sigma B_i(t).
$$

源码逐一检查其余六坐标精确为零；若失败，不准把残余基分量当零继续。不能凭变量名判断纯性。

真正的普通 norm 身份是

$$
F_i(A_i-\sigma B_i)+B_i^2q_\sigma=A_i^2.
\tag{10}
$$

对实际 $A_i=N_i/D_i$，一元原分子为 $G_i=N_i^2\in K[t]$，返回

$$
G_i=D_i^2F_i(A_i-\sigma B_i)+D_i^2B_i^2q_\sigma.
\tag{11}
$$

八条 (10)、(11) 全部实际回乘。$B_i$ 和全部实际分母留在完整 DAG 中。G_i 的 K 标准代表与未约化字面 N_i² 的差由 theta³−2 普通商保留。

这只有必要性：没有把 A_i 当原生成元，也没有把 sigma² 换成 sigma。

## 8. 字面旧单位 W 与恒零例外

九个 (2) 因子之外，只加入三个完整实际旧单位
$\Lambda,\prod_i p_i,T_N$ 的常数分子。

每个实际值 $U=U_0+\sigma U_1$ 有有限付款

$$
U_0(U^{-1}+\sigma U_1U^{-2})=1\quad\bmod q_\sigma.
\tag{12}
$$

清实际已付分母后 U0 的分子是原单位。W 是这些三个实际分子与九个线性因子的字面乘积。未知 cross、F、新头或其范数不加入 W。

若某个 U0 在整个 K[t] 中恒零，必须先完整返回该原旧单位 U 的平方为零，才可报原单位矛盾。全部八源仍已形成；这种路径没有进入源理想 Euclid。

## 9. 整 K[t] 固定返回及全部厚度

只有完整定义、普通基乘法、八 norm 和实际分母全部返回后，才依固定顺序在 K[t] 做 extended gcd。每步实际验证

$$
g_j=\sum_{i\le j}U_iG_i.
$$

最终八分子恒等式与八条 (11) 合并，定义十五个原源、
$q_\sigma,q_h,q_k$ 和 $\theta^3-2$ 的完整普通 DAG；三角关系再按已刊原桥返回。

- gcd 为 1：全原返回 1。
- gcd 为 0：保留整个条件图，不宣空。
- gcd 非恒：唯一目标是字面 W 的 deg(g) 次方，经固定二分幂普通除法 DAG 检验。
- 幂余式非零：保留整个必要 gcd 的全部 t 根、原重数、三个常数共轭及 sigma 厚度；不再选因子、嵌入、pair 或目标。

deg(g) 足以覆盖“g 所有根都在 W 支持”情况下的完整重数；源码不预设这一事实，必须真的返回零余式。

常数域标准代表不被冒称字面旧单位。幂 DAG 逐乘保留 theta³−2 商，故最后普通目标是完整字面 W 乘积之幂。大乘子不必展开巨型数组；所有有限普通商与组合已经由源定义。

t 是原权比 T/U，不是物理曲线的局部参数。当前原 U 单位图每个代数点有有限 t；本输入不添加没有原来源的“t 无穷远图”。原物理活动点或零点处于无穷远的情形仍由真实 polars、节点与普通模型保留。

## 10. 输出、失败与未返边界

输出仅含实际阶段、耗时、规范 SHA/度/项数、ordinary 返回计数与目标状态。不预记尚未返回的 gcd、系数、互素性或空性。

保存范围为完整源、完整参数输入、真实 run/UTC/runtime/hash 及精简 metadata；可再生巨大系数输出不提交仓库。源码、原定义和普通表足以重建所声明的证书，但这不授权重复执行。

超时、资源、断言或实现错误发生时，只登记当次真实已经完成的输出前缀。未返阶段不能猜其内部进度；已知实现错误的修复按根规则 12 单独明记身份和次数。本说明不设置额外审批或复核门。

本次数学仍 0 次。文本拼接、字节与 SHA 保存不属于数学运行；没有执行 U0/T0/S0/h0 任何旧目标。
