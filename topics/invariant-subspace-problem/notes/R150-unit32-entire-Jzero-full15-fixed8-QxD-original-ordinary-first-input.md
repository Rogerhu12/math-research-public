# R150 NEW FIRST：整个 J0=0 原图的十五真源、固定八序与 QQ(x)[D] 普通纯 x 覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。  
状态：完整静态首源与输入；本代理数学执行、import、AST、pilot 均为 0 次。  
本输入只对应本篇固定的新整个 J0 图目标，不调用任何旧数学入口。

## 0. 冻结文件、字节与预算

建议同 stem 文件：

- source：R150-unit32-entire-Jzero-full15-fixed8-QxD-original-ordinary-first.py；
- input：R150-unit32-entire-Jzero-full15-fixed8-QxD-original-ordinary-first-input.md。

source Git blob：

**293ace3d265bdb1322a79104ce4971af23aafb41**。

source **32974 bytes / 933 lines**，SHA256：

**6acdfec672ccce8878ebee362202a10588f6c49e0a74af3a908213648ce13bdc**。

create_blob 后已 fetch 回全部原字节一致。该核对只有文本操作，不是数学执行。

整个新目标一次内预算为：

- 120 秒绝对数学时间，包括 import、全部原定义、原十五值形成、所有支持检查、八源扫描、普通返回与输出；
- 1 GiB 地址空间；
- 外层 135 秒。

source 第 24 行 import time，第 25 行立即记 START，第 26 行定 DEADLINE，随后开启剩余绝对时间的 SIGALRM。最终成功输出后第 932 行才关闭闹钟。提前未决退出不取消已消耗的预算，也不续开另一目标。

root 在正式登记后统一启动一次。本代理只交静态源与输入。任何数学断言、资源或固定目标未达时，记录真实已返边界；本输入没有提供备用来源、备用顺序、增幂或挑根续行。

## 1. 准确原作用域与已刊来源

始终在原全单位 rank H=5、长度分拆 3+2 的实际原图上。普通原理想记 I。其物理 Gram、原 P/N/mean、原尺度与自由二次下降沿用：

1. [一般 p 可逆完整第二 jet 与十个 V 来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终 blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**，3993 主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**。
2. [Delta 两原头普通覆盖](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，blob **12ddb641d54b4d47450bb3ddd991435f0f6f1534**，4001 主提交 **08233ab66770d1515d7b0926bd5ed95e8db06b6e**。
3. [整个 t0 原图的 C39 全字段与原重数排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016 主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**。
4. 4020 整个 v=p、Delta=0 的十五原来源普通排除，主提交 **4b37f43d82e1de6630665d757e7fd70fa6f9461f**。
5. [整个 J0 的两参数原恢复与首一 PB 三次](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-two-parameter-original-recovery-monic-PB-cubic.md)，blob **653560e9ec8a8ad5de58227378e047949e311f86**，4034 已刊。
6. [J0 与 chi 同零的真实 PB/EB 十阶常数伴随排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-chi-zero-true-PB-EB-ten-constant-adjugate-exclusion.md)，blob **a554c15f70f1025d21072ab808dda7547ffdfb48**，4036 已刊。

由这些完整普通来源：

\[
p,A,c\ \text{是原单位},\qquad t\ \text{是原单位},
\qquad \Delta\in I,\qquad v-p\ \text{是原单位}.
\tag{1}
\]

本次附加的整个闭面是

\[
J_0=c(1-x)-A=0.
\tag{2}
\]

旧 Delta 两头覆盖在这个面支付 Gamma。4036 只需给

\[
1\in (I,J_0,\chi),
\tag{3}
\]

所以在整个 J0 面支付 chi。程序不需要后来整个 chi0 排空的结果。

已单独完成的 J0=x0 纯排除不并入本次固定支持。x 的零纤维全部保留。Gamma、chi、D−1 或某个 D 系数也不成为物理模型中新增的分母。

## 2. 由 P0、J0、Delta 的完整原误差恢复偶参数

记

\[
c=2x-1,\quad y=1-x,\quad g=3x-1,\qquad f=2P_0,
\]
\[
B=8x^2-11x+4,\qquad R_2=24x^2-29x+9.
\tag{4}
\]

原恒等式，而不是点集近似，是

\[
p-xc^2+2(3x-2)A=f,\qquad
v=xc+p-2A,\qquad b=x-p-v.
\tag{5}
\]

取 J0 商之前保留全部有限差：

\[
A-cy=-J_0,
\]
\[
p-cB=2(3x-2)J_0+f,\qquad
v-2c^3=2gJ_0+f,
\]
\[
b-\{x-cB-2c^3\}=-6cJ_0-2f,
\]
\[
\Gamma-c^2R_2=9c^2J_0+2gf,\qquad
v-p=c(3x-2)+2J_0.
\tag{6}
\]

因此准确模型取

\[
A=cy,\quad p=cB,\quad v=2c^3,\quad
b=x-p-v=-32x^3+54x^2-30x+6,\quad a=1-b.
\tag{7}
\]

令 D 完全自由，并保持

\[
K=yD-F+A,\quad
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),\quad
\Delta=pAL_o-(2px-A)H_o.
\tag{8}
\]

未取商时的精确 Delta 分组是

\[
\Delta=-A\Gamma K+2pAJ_0D+\mathcal D_0,
\]
\[
\mathcal D_0=pAc(2p-3x+2A)+2pA^2(1+x)
-(2px-A)(pxc-Ap/2).
\tag{9}
\]

不能把含 D 的 J0 误差提前删掉。将 (6) 作有限差回填后，在准确 f/J0 商中定义

\[
H_4=-112x^4+278x^3-263x^2+110x-17,
\]
\[
K_*=\frac{BH_4}{2yR_2},\qquad
\Delta=-c^3yR_2(K-K_*).
\tag{10}
\]

程序形成全部这些式子并核完整恒等式，包括

\[
H_4=2B(-7x^2+7x-2)-y(12x^2-9x+1).
\tag{11}
\]

本次模型于是设 K=K*，F=yD−K*+A。没有选择 D 值，没有反 D 或其多项式。

## 3. 真实奇坐标及原 N1 差

原

\[
U=\ell-xw,\quad S_o=r-vw,\quad t=U/c,
\]
\[
\epsilon=S_o-2At=\frac{fw-\frac23P_1}{c}.
\tag{12}
\]

为免与下面支持 S 混淆，本节把原 r−vw 写成 So。原 N1 完整误差是

\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA},
\qquad \chi=-H_o/(pA).
\tag{13}
\]

设

\[
J_3=4x^3-5x+2.
\]

原恒等式

\[
H_4+cgR_2=4cJ_3
\]

给

\[
\chi=-\frac{2J_3}{yR_2}.
\tag{14}
\]

四个真正的奇坐标全部保留：

\[
w=\chi t,\quad
q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t.
\tag{15}
\]

这些是原 P1/N1 恢复，不是将 q、r、w、ell 或原 T1 平方置零。程序会在完整自由二次代数中形成它们。

## 4. 原 E0、N0、P2 与全部偶坐标

真正的偶坐标取

\[
h=D-a,\qquad
e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,\qquad
j=e-av-k,
\]
\[
M=2F-ax-bD-e,\qquad
s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\tag{16}
\]

原恢复误差的符号保持

\[
e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0.
\tag{17}
\]

完整 P2 的准确原身份是

\[
\begin{aligned}
P_2-2wP_1-\frac32f(h-w^2)
={}&3As+3(A-c/2)W\\
&+3pA(a-h)-9xp^2+3xU^2-3US_o.
\end{aligned}
\tag{18}
\]

以 U=ct、So=2At+epsilon 改写，令

\[
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,\quad C_V=c(v-p),
\]

得到

\[
P_2/3
=\mathcal E+C_Vt^2-ct\epsilon
+\frac23wP_1+\frac12f(h-w^2).
\tag{19}
\]

程序在前述准确恢复后令

\[
V_J=-\mathcal E/C_V,\qquad C_V=c^2(3x-2).
\tag{20}
\]

同时独立形成并核对仿射 D 表示：

\[
Q_3=8x^3-3x^2-9x+5,
\]
\[
P_5=-192x^5+472x^4-420x^3+\frac{305}{2}x^2
-\frac{29}{2}x-\frac32,
\]
\[
V_J=\frac{Q_3D+(5x-4)K_*-P_5}{3x-2}.
\tag{21}
\]

完整 P5 恒等式另写为

\[
P_5=y^2(5-6x)+\frac{4x-3}{2}(cy-xB)
+yB(5x-2)-3xB^2.
\tag{22}
\]

Q3、5x−4、VJ 的 D 头、D−1 等不被反演。Q3=0、D=0 及所有其余 x/D 纤维都在实际多项式中。

## 5. 唯一物理分母支持与实际支持目标

固定

\[
S_{\rm phys}=cyBR_2(3x-2).
\tag{23}
\]

每个因子都有原普通来源：

| 因子 | 在整个 J0 原面上的实际付款 |
|---|---|
| c | 3993 所沿用的原单位 |
| y | A=cy 与原 A、c 单位 |
| B | p=cB 与原 p、c 单位 |
| R2 | (Gamma,J0) 普通覆盖与 Gamma=c²R2 |
| 3x−2 | v−p=c(3x−2) 与已刊 v−p、c 单位 |

原物理系数环严格是

\[
R_J=\mathbb Q[x,1/S_{\rm phys}][D].
\tag{24}
\]

source 的 paid_den 只对 Sphys 作逐次 gcd/整除返回。它不检查 J3，也不检查 VJ 分子。所有实际模型系数、五行系数、十五原式两自由系数及最后每个真实 DEN 都在此物理检查下。

将实际已形成 VJ 写成真正公共分母约分后的形式

\[
V_J=\frac{N_V(x,D)}{D_V(x)},\qquad
N_V\in\mathbb Q[x,D],\quad D_V\in\mathbb Q[x]\setminus0.
\tag{25}
\]

程序实际返回 DV·VJ=NV，并只用 Sphys 支付 DV。

额外两个支持因子的来源为：

- J3：由 (3) 在 J0 面付 chi，再用 (14) 与 y、R2 单位付款；
- NV：原 P2 给 VJ=t²，已刊 t 是原单位，DV 已付，因此 NV 是原单位。

它们只是普通目标的支持，不是物理源形成时的分母。固定字面支持恰为

\[
\boxed{S(x,D)=S_{\rm phys}(x)\,J_3(x)\,N_V(x,D).}
\tag{26}
\]

后面的纯 x 头剥除只允许

\[
\boxed{S_{\rm pure}(x)=S_{\rm phys}(x)J_3(x).}
\tag{27}
\]

NV 的纯 x 内容不另提取为已付因子；也不使用本次之外新获得的 x 条件单位。

## 6. 完整自由二次与真实原五行

整个模型是

\[
\mathcal Q_J=R_J[t]/(t^2-V_J).
\tag{28}
\]

基 1,t 自由，t²−VJ 首一；VJ=0 的全部幂零厚度保留。程序没有选正负根、没有取单个根域，也没有在物理构造中反 t 或 NV。

在

\[
\mathcal A=\mathcal Q_J[\epsilon]/(\epsilon^3)
\times\mathcal Q_J[\delta]/(\delta^2)
\]

中，真原迹为

\[
\tau(z_0+z_1\epsilon+z_2\epsilon^2;\ y_0+y_1\delta)
=az_0+z_2+by_0+y_1.
\tag{29}
\]

五个原行完整为

\[
T_0=(p\epsilon^2;\ 1+v\delta),
\]
\[
T_1=(-2p\epsilon+q\epsilon^2;\ w+r\delta),
\]
\[
T_2=(p+q\epsilon+s\epsilon^2;\ h+j\delta),
\]
\[
T_B=(1+w\epsilon+h\epsilon^2;\ 0),
\qquad
T_{B,1}=(v+r\epsilon+j\epsilon^2;\ k\delta).
\tag{30}
\]

原 Frobenius 算子在这组实际行中定义：

\[
\mathcal D Z
=T_0(az_0+z_2)+T_2z_0+T_1z_1
+T_B(by_0+y_1)+T_{B,1}y_0.
\tag{31}
\]

先形成

\[
d=\mathcal D1=(x,\ell,M;D,e),\qquad \tau d=2F,
\]
\[
e_{\rm raw}=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1},
\]
\[
E=e_{\rm raw}-2\mathcal Dd-2d^2+4Fd.
\tag{32}
\]

完整保留 T1² 和所有 carry/jet 交叉项；没有用抽象自由矩阵替换真实五行。

## 7. 十五真源全部先形成

原泛式为

\[
P(Z)=\tfrac12\tau Z^3-\tfrac32(\tau Z)\tau Z^2+(\tau Z)^3,
\]
\[
N(Z)=\tfrac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathcal DZ).
\tag{33}
\]

程序对完整 A 端 jet

\[
T_0+zT_1+z^2T_2
\]

和完整 B 端 jet

\[
T_B+zT_{B,1}
\]

逐系数形成 P/N。N2 包括真实 N(T1)，不是只取 T0/T2 极化。

固定十五个标签次序为

\[
\begin{aligned}
[&P_0,P_1,P_2,P_B,P_{B,1},\\
 &N_0,N_1,N_2,N_B,N_{B,1},\\
 &E_0,E_1,E_2,E_B,E_{B,1}].
\end{aligned}
\tag{34}
\]

全部十五项在完整 Quad 中先成，之后才逐项核其 t 系数为零。再逐项核七个真正恢复零源

\[
[0,1,2,5,6,10,11].
\tag{35}
\]

八个活动原源的固定索引与次序为

\[
\boxed{[3,4,7,8,9,12,13,14]}
\]
\[
\boxed{[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].}
\tag{36}
\]

每个原源实际写为

\[
{\rm RAW}_i(x,D)=n_i(x,D)/d_i(x),
\quad n_i\in\mathbb Q[x,D],\quad
d_i\in\mathbb Q[x]\setminus0.
\tag{37}
\]

source 按所有 QQ(x) 系数的实际分母 lcm，再与全部分子共同约分，返回真实 ni=di RAWi。零源用 ni=0、di=1。所有 di 先按 Sphys 真正付款，不因泛域转换而丢掉任何 di。

## 8. 原 PB1 降次与 EB 二次头：只作恒等核对

整个 J0 纸证已给 PB 首一 D 三次、全部 P/N 的 D 次数不超过 3，mean 与 N2 次数不超过 2。这些度数只在全部原值形成以后核对。

额外完整原 B 一阶公式为

\[
\frac23P_{B,1}
=(1-2D)j+2(1-D)wr+(e-v)(2D^2-2D+a-w^2).
\tag{38}
\]

程序将右边在同一 Quad 中形成，与真正的 RAW[4] 比较，保所有原交叉项。

由真实 e 恢复及 (7)：

\[
[e]_{D}=p-xc=-4cA,\qquad
p-xc+4cA=0.
\tag{39}
\]

PB 仍由原五行和 P 泛式形成，其原三次头为 1。式 (38) 的三次头为 3[e]D。因此

\[
[D^3]P_B=1,\qquad
[D^3]P_{B,1}=-12cA,
\]
\[
\deg_D(P_{B,1}+12cA\,P_B)\le2.
\tag{40}
\]

原完整 mean 同时给

\[
E_B/2
=D(2F-x)-M-(D^2-D+a/2)-cw^2/2-wU,
\tag{41}
\]

故

\[
[D^2]E_B=-2c.
\tag{42}
\]

这些头均是旧已付单位，但程序不以降低后的组合替换原扫描，也不删去完整 PB1、EB 或其余源。(36) 保持原序。

## 9. 唯一泛域扫描与固定普通支持幂

只有全部十五真式、全部实际 NUM/DEN、七零源、全部度数与 (38)–(42) 真返回后，程序进入

\[
\mathbb Q(x)[D].
\]

固定按 (36) 扫全部八项 ni。每一步都保持完整十五标签

\[
g_{\rm sofar}=\sum_{i=0}^{14}a_i n_i,
\tag{43}
\]

并实际乘回检查。已得 gcd=1 后仍扫描全部余源并返回其除法，不提前跳出。原零标签继续保留。

若全八源为零，准确终止为未决，不执行另一个目标。

设全八 gcd 为首一 gD。由 PB 真首一三次，

\[
0\le d_g=\deg_D g_D\le3.
\tag{44}
\]

唯一事前目标固定为

\[
\boxed{S^{d_g}.}
\tag{45}
\]

程序只做一次完整除法

\[
S^{d_g}=Qg_D+R.
\tag{46}
\]

若 R 非零，报告这个真实余式、全部 gcd 标签与未决状态，不增幂、不改支持、不挑某个 x/D 根。如果 R=0，实际返回

\[
S^{d_g}=\sum_{i=0}^{14}r_i(x,D)n_i(x,D).
\tag{47}
\]

程序没有对 ni、gD、DCLEAR 或最终覆盖作不可约分解，没有挑字段，没有调用旧成功/失败源入口。

## 10. 泛域所有新分母完整清回普通原标签

泛域 Euclid 的新 QQ(x) 分母可以含未付 x 头。它们不被宣称单位。

取实际 r_i 全部系数分母 lcm：

\[
D_{\rm clear}(x)\ne0,\qquad
L_i(x,D)=D_{\rm clear}(x)r_i(x,D)
\in\mathbb Q[x,D].
\tag{48}
\]

必须实际返回

\[
\boxed{\sum_{i=0}^{14}L_i n_i=D_{\rm clear}S^{d_g}.}
\tag{49}
\]

再逐项用原 (37)，实际返回

\[
\boxed{\sum_{i=0}^{14}(L_i d_i){\rm RAW}_i
       =D_{\rm clear}S^{d_g}.}
\tag{50}
\]

最后在完整 Quad 中再次乘回同式。十五个标签、实际 di 与零乘子全部在 metadata 中保留。

纯 x 约简只循环：

\[
h_j=\gcd(C_j,S_{\rm pure}),\qquad C_{j+1}=C_j/h_j,
\]

每次检查真正整除及乘积身份，直到没有正次数共同因子。实际得到

\[
D_{\rm clear}=K_{\rm paid}C_{\rm open},
\tag{51}
\]

其中 Kpaid 只由 (27) 付款；程序另把 Kpaid 再按 Spure 逐次整除返回。

不会删除 NV 的新内容、x 或任何未知因子。Copen 保留全部真实 x 因子与重数；仅给 profile，不作下一字段目标。

最终字面普通式是

\[
\boxed{
\sum_i(L_id_i){\rm RAW}_i
=K_{\rm paid}(x)\,C_{\rm open}(x)\,S(x,D)^{d_g}.}
\tag{52}
\]

因 Kpaid 和 S 都在原 J0 商中有上述普通单位来源，(52) 给整个 J0 面的必要纯 x 覆盖 Copen。只有 Copen 是非零常数时，本次返回才排空整个 J0 面。

## 11. 全部恢复误差与原尺度下降

(52) 是同一实际原模型的证书，不是抽象函数域证书。

从原环回到该模型依次使用：

1. (6) 的完整 f/J0 误差；
2. (9) 的真实 Delta，包括 2pAJ0D；
3. (10) 的 K 恢复；
4. (12)–(13) 的 P1/N1 原误差；
5. (17) 的 E0/N0 真符号；
6. (18)–(20) 的完整 P2/epsilon 误差。

逐变量有限差恒等式

\[
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\]

将实际来源和乘子的替换差普通返回这些原标签。实际分母都已在原商付款；涉及分母倒数的差以

\[
u^{-1}-v^{-1}=(v-u)/(uv)
\]

返回，不产生未付头。J3 与 NV 只用于最终支持单位，物理定义不靠其逆。

原 u、kappa、eta 单位与 rho²=kappa 的规范化沿 3993、4034 的实际自由二次模型保持。没有挑 rho 的某个根。最后普通恒等式在基 1,rho 中取常数系数下降，系数身份的另一分量也保留。

整个步骤保 J0 闭面的所有幂零厚度；不以点集空性、根计数、只在约化商的结论代替普通原理想返回。

## 12. 输出、实际成功条件与未决边界

输出只含有界 profiles、计数、标签与 SHA，不输出完整多项式系数。成功路径固定有：

- START；
- 全十五 Quad 原值形成；
- 全十五实际 NUM/DEN、七恢复零源与真 PB1/EB 头返回；
- 八个固定源的全部十五标签 gcd 返回；
- 唯一支持幂除法；
- 全部实际清分母、十五 RAW 与 Quad 返回；
- 最终结果。

每个 polynomial profile 保实际次数、非零项数、规范稀疏编码 SHA；原普通乘子逐标签返回，零乘子也保留。输出与 profile 计算时间均计入 120 秒。

可出现的最终状态：

1. 全源零：未决；
2. 固定 S^deg(gD) 有真实余式：未决；
3. 全普通返回且 Copen 正次数：新的必要纯 x 覆盖，未排空 J0；
4. 全普通返回且 Copen 为非零常数：整个 J0 原面普通排除。

异常或资源中止只保最后实际完成的 checkpoint，不能把未返回的普通乘子/RAW 清算视作完成。一般 3+2 和普通 ISP 都不由“目标已登记”或必要覆盖自动完成。

## 13. 静态文本复用范围

只复用已经读过的算术和物理定义文本，没有调用任何旧入口。

唯一旧源：

**1ec2effdff563ae4b38207f34b6932251bf58d53**，854 行，旧 Gamma0 必要覆盖 FIRST 源。

精确范围：

| 旧源范围 | 新源范围 | 实际变化 |
|---|---|---|
| 59–287 | 71–299 | QQ(x) Rat、精确多项式、QQ(x)[K] 算术；KP/K 改名 DP/D，相关 helper 改名，数学算法不变 |
| 380–451 | 428–499 | 自由 Quad 与四奇坐标；KP 改 DP、变量说明 K 改 D |
| 455–582 | 504–631 | 原 Loc、五行、迹、Dop、完整 P/N/mean、十五原标签，逐字完全相同 |
| 645–854 | 717–930 | 十五标签 Euclid、一次支持幂、实际清算和输出；变量/图名适配，纯 x 剥除改为本输入固定的 Sphys·J3 |

这些范围之外为新启动头、整个 J0 模型、真实支持付款、PB1/EB 原恒等核对与新固定输出。原 Loc 块已作纯文本逐字比较一致；其他改名/支持变更如表明确，不声称全源码逐字复用。

源末只在完整最终输出后关闭本次闹钟。不存在旧入口的 START、独立预算或数学预运行。

## 14. 本次登记结语

本次新数学问题是：在整个 J0 原面、完整真实十五来源与所有原厚度下，固定八序的唯一支持幂是否给完整普通返回，以及其实际纯 x 清算留下什么必要覆盖。

目标、支持、源序、实际分母、恢复误差和停止边界在执行前全部固定。root 可以据以上源码/input 原字节登记一次 FIRST。本代理不执行该源，后继只按其真实返回范围继续。
