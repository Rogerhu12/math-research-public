# NEW FIRST 输入：整 Gamma0 的全十五原值、八个 QQ(x)[K] 来源与普通纯 x 覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。  
状态：**完整静态源码和数学输入；本目标数学调用 0 次。**

对应源文件：

`R150-unit32-entire-gamma-zero-full15-fixed8-QQxK-ordinary-first.py`

源文本 **29516 bytes / 854 lines**，SHA256：

`826fcb6c3433b4f5e58e6a5b5708d1e252e30545682a556c1a56511b0e2bdffb`

本输入不授权任何 pilot、预因式、预抽取系数或数学预运行。根线程在登记后唯一执行本 FIRST；本代理没有执行或导入源码。

## 1. 真正的新目标及已经支付的原范围

目标是在原全单位 rankH5 的 3+2 图上，处理整个
\[
\Gamma=2p(3x-1)-A=0
\]
面。它不是已执行 t0、p0 或 v=p 输入的重跑，也不调用那些源码的入口。

主纯证明为：

- [整 Gamma0 原两参数恢复](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-entire-gamma-zero-two-parameter-original-recovery.md)，不可变 blob **2c57cf06763787f06a1e160a51cfd71c5c658521**，11278B，SHA256 **5375079b971f761801b8da25cdf825bff4e2bb701d7f0c758c33ab1a7e6d98f7**；
- [一般 p 可逆的完整 P2/N2 与十个 V 来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终 blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**，主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**；
- [Delta 的两头普通覆盖](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，blob **12ddb641d54b4d47450bb3ddd991435f0f6f1534**，主提交 **08233ab66770d1515d7b0926bd5ed95e8db06b6e**；
- [整个 t0 的全 C39 字段及原重数排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**。

最后一项已经普通支付原 t 单位，再由真实 Delta·t 来源支付
\[
\Delta\in I_{\rm original}.
\]
新输入仍保 Delta 的完整恢复误差。

一般 p、A、c 和原 u、κ、η 已付。本文没有借用 Γ0 之外的 x、1−x、χ 或 D−1 单头。

本次成功的最大范围是：若最终纯 x 覆盖为非零常数，闭整个 Gamma0；若非恒数，只得完整必要纯 x 覆盖。无论哪种情况，都不能称整个一般 3+2 或普通 ISP 已完成。

## 2. 唯一资源预算及时间边界

唯一内预算 **120 秒 / 1 GiB address space**，外包装 **135 秒**。

第一处 START 时间记号之后立即设置绝对 deadline；signal 的剩余时间仍以同一 deadline 为准。此后所有 import、定义、参数恢复、完整原来源形成、分母支付、八源扫描、目标除法、普通清算和输出均包含在本次预算内。

依赖只含 Python 标准库和 python-flint 的 fmpq、fmpq_poly。不调用 Singular、外部 CAS、旧运行脚本或网络数学服务。

本包未作 AST、import、语法执行或数学试跑。静态文本复用与哈希不记为数学调用。任何实际后继调用都必须准确记实际次数、原因与范围；不能冒充首次或另开隐性时间窗。

## 3. Gamma0 的实际普通恢复

定义
\[
c=2x-1,\quad g=3x-1,\quad
R_2=24x^2-29x+9,\quad
N_3=108x^3-192x^2+106x-17.
\]

旧 P0 的完整式是
\[
p-xc^2+2(3x-2)A=f,\qquad f=2P_0.
\]
和 Gamma 的定义一起给
\[
9c^2(p-x/9)=f+2(3x-2)\Gamma.
\]
所以在准确原商中
\[
p=x/9,\quad A=2xg/9,\quad
v=2x(3x-2)/9,\quad b=2x(2-x)/3,\quad a=1-b.
\]

取商前全部差为
\[
\delta p=\frac{f+2(3x-2)\Gamma}{9c^2},
\]
\[
A-\frac{2xg}{9}=2g\delta p-\Gamma,
\quad
v-\frac{2x(3x-2)}9=(1-4g)\delta p+2\Gamma,
\]
\[
b-\frac{2x(2-x)}3=(4g-2)\delta p-2\Gamma.
\]

旧 p 单位支付 x，A=2pg 支付 g。准确 Gamma0 下
\[
J_0=c(1-x)-A=-R_2/9.
\]
旧 \((\Gamma,J_0)=(1)\) 普通覆盖支付 R2；没有删除 R2 的零点后仅做点集结论。

保留
\[
K=(1-x)D-F+A,\quad
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),\quad
\Delta=pAL_o-(2px-A)H_o.
\]
原全式中 K 系数是 \(-A\Gamma\)，不得在取 Gamma0 前漏掉。恢复后
\[
D=\frac{xN_3}{2gR_2},
\qquad
D-D_*=-\frac{9\Delta}{2pAR_2}.
\]
K 为真正的自由偶参数，未先设成非零。

## 4. 奇坐标、偶坐标与真实 P2 平方恢复

原
\[
U=\ell-xw,\quad S=r-vw,\quad t=U/c,\quad q=pw+U-S
\]
保持原定义。P1 的完整误差是
\[
\epsilon=S-2At=\frac{fw-\frac23P_1}{c}.
\]
N1 的完整原式给
\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA},
\]
\[
\chi=-\frac{H_o}{pA}
=\frac{8-15x}{2g}-\frac{9K}{x}.
\]
实际四个奇坐标因此为
\[
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad \ell=(x\chi+c)t.
\]

代码没有在这里反演 χ 或 t，也没有删除 T1 的 \(-2p\epsilon\) 项。

偶坐标全部采用同一原恢复：
\[
F=(1-x)D-K+A,\quad h=D-a,
\]
\[
e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\quad M=2F-ax-bD-e,
\]
\[
s=M-ap-bh-j,\quad W=j-vh,\quad Z_G=s-2ph.
\]
这里 E0 的真实符号是
\[
e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0.
\]
未使用曾撤回的相反 E0 符号。

在该准确低源恢复中，
\[
\frac{P_2}{3}=\mathcal E(x,K)+C_VV,\qquad
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,
\]
\[
C_V=c(v-p),\qquad V=t^2.
\]
**代码的 CV 是 P2/3 的 V 系数，P2 的系数为 3CV。**

Gamma0 中 \(v-p=x(6x-5)/9\)。主纯稿已经用真实 PB 与 EB 的常数组合普通排除整个 \(6x-5=0\) 面，返回常数
\[
-\frac{47440953}{10628820}\ne0.
\]
因此本模型的 CV 确为原单位，不需要调用新 v=p FIRST 的结果作额外输入。

定义
\[
V_\Gamma=-\frac{\mathcal E}{C_V}.
\]
取商前完整 P2 的 \(2wP_1+\frac32f(h-w^2)\)、epsilon 差和偶恢复差全部保留。准确商中
\[
V-V_\Gamma=\frac{P_2}{3C_V}.
\]
\(\mathcal E\) 对 K 至多一次，实际 K 系数为
\[
[K]\mathcal E=2xc(1-x)-p.
\]
该系数没有被倒置。VΓ 可为零，所有这样的纤维仍先进入完整原值形成。

## 5. 真实系数环与唯一新增支持因子

物理形成在
\[
R_\Gamma=
\mathbb Q\!\left[x,\frac1{x c g R_2(6x-5)}\right][K]
\]
以及自由二次代数
\[
R_\Gamma[t]/(t^2-V_\Gamma)
\]
中进行。1,t 始终为自由基。

实现用 QQ(x) 保存实际系数，但逐个实际分母只允许五个已付 x 因子：
\[
S_x=x\,c\,g\,R_2(6x-5).
\]
每个实际系数分母都用 gcd/精确整除逐次返回到非零有理常数。未知 x 因子不得因此删除。

将 VΓ 写成代码真正形成的规范形式
\[
V_\Gamma=\frac{V_{\rm num}(x,K)}{V_{\rm den}(x)},
\quad V_{\rm num}\in\mathbb Q[x,K].
\]
Vden 只含五个已付 x 因子，先实际返回这一点。唯一目标的字面支持为
\[
\boxed{S(x,K)=S_x\,V_{\rm num}(x,K).}
\]

Vnum 的付款来源只使用4016的原 t 单位：
\[
V_{\rm num}
=V_{\rm den}t^2-\frac{V_{\rm den}}{3C_V}P_2
\quad\text{加完整低源恢复误差}.
\]
所以 Vnum 在原完整商中为单位。这是新的目标支持，**不是**在物理形成时倒置 VΓ、选择平方根或删 V0。

没有把 χ、D−1、1−x、K、任意 K 首项或未知 x 因子加入支持。

## 6. 全五行、真 Frobenius 算子和十五原源

物理乘法保
\[
\epsilon^3=0,\qquad \delta^2=0
\]
的直积；迹为
\[
\tau(z_0+z_1\epsilon+z_2\epsilon^2;\
y_0+y_1\delta)=a z_0+z_2+b y_0+y_1.
\]

完整五行是
\[
T_0=(p\epsilon^2;\,1+v\delta),\quad
T_1=(-2p\epsilon+q\epsilon^2;\,w+r\delta),
\]
\[
T_2=(p+q\epsilon+s\epsilon^2;\,h+j\delta),
\]
\[
T_B=(1+w\epsilon+h\epsilon^2;\,0),\quad
T_{B,1}=(v+r\epsilon+j\epsilon^2;\,k\delta).
\]

原算子
\[
D_{\rm op}Z=T_0(az_0+z_2)+T_2z_0+T_1z_1+
T_B(by_0+y_1)+T_{B,1}y_0
\]
保完整 q/r/w/ell 和所有回项。

令 \(\mathbf d=D_{\rm op}1\)，并实际返回
\[
\mathbf d=(x+\ell\epsilon+M\epsilon^2;\,D+e\delta),
\qquad \tau\mathbf d=2F.
\]

原多项式为
\[
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
\]
\[
N(X)=\frac12\tau((\mathbf d-F)X^2)
-\tau X\,\tau(\mathbf dX)+F(\tau X)^2
+\frac14\tau(XD_{\rm op}X).
\]
真 mean 为
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2D_{\rm op}\mathbf d-2\mathbf d^2+4F\mathbf d.
\]

对 \(T_0+\zeta T_1+\zeta^2T_2\) 取 P/N 的前3个原系数，
对 \(T_B+\zeta T_{B,1}\) 取前2个原系数；再保 E 的全部5个真实坐标。

全十五源的固定顺序为
\[
[P_0,P_1,P_2,P_B,P_{B,1},
 N_0,N_1,N_2,N_B,N_{B,1},E_0,E_1,E_2,E_B,E_{B,1}].
\]
N2 包含完整 \(B_N(T_0,T_2)+N(T_1)\)，绝不删除 T1²。

## 7. 全来源先成、奇系数和零恢复

所有十五项先从第6节定义实际形成，才开始任何 gcd。

每项在1,t自由基上保两个系数，并全部实际返回15个 t 奇系数为0。准确恢复零项索引为
\[
[0,1,2,5,6,10,11].
\]
七项全实际返回0后，剩余八项固定为
\[
\boxed{[3,4,7,8,9,12,13,14]}
\]
即
\[
[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].
\]

每个实际来源写成
\[
{\rm RAW}_i=\frac{{\rm NUM}_i(x,K)}{{\rm DEN}_i(x)}
\]
的真正规范分子/分母。代码先形成各 K 系数的真实分母最小公倍数，再与所有分子系数的公因子同时约消。每次都返回
\[
{\rm RAW}_i{\rm DEN}_i={\rm NUM}_i,
\]
并支付实际 DEN 到五个 x 支持。

原物理分母不允许出现 K。QQ(x)[K] 的首项除法仅在随后泛域 Euclid 中使用，其产生的新 x 分母会在末端完整乘回。

纯稿已证明八项的 K 度不超过4，三个 mean 的 K 度不超过3。代码在完整形成后返回这些实际次数，不事前将系数截断到某个猜测次数。

## 8. 固定八源扫描、完整十五标签

唯一扫描顺序是
\[
3,4,7,8,9,12,13,14.
\]
整个扫描在 QQ(x)[K] 进行。每步保持十五项完整标签
\[
g_j(K)=\sum_{i=0}^{14}L_{j,i}(x,K)\,{\rm NUM}_i(x,K).
\]
源为0时记录而不换序；g 已为1后仍扫后续原来源，并返除法与同一十五标签。

若全部八项为0，则如实报告未解决，保所有 K 和 x 纤维，不产生存在或空性结论。

若非零，全 gcd 取首一 \(\mathfrak g\)，令唯一指数
\[
e=\deg_K\mathfrak g\le4.
\]
**只尝试一次**
\[
\boxed{S(x,K)^e.}
\]
没有升幂搜索、单独因式分支、选择某个根或额外新来源。

若 \(\mathfrak g\) 不整除该字面目标，准确返回余式、完整标签与未解决状态；本输入不改变目标或追加运算。

若 \(\mathfrak g\) 整除，实际返回
\[
\sum_i R_i\,{\rm NUM}_i=S^e
\quad (R_i\in\mathbb Q(x)[K]).
\]

## 9. 真 QQ(x) 清算与全部 RAW 回乘

Euclid 引入的 x 分母可能是未知头，不能称其已付。

取所有 Ri 的全部 K 系数真实分母的最小公倍数
\[
D_{\rm clear}(x)\ne0.
\]
实际形成
\[
A_i=D_{\rm clear}R_i\in\mathbb Q[x,K]
\]
并逐项返回其分母为1，以及普通身份
\[
\boxed{\sum_i A_i{\rm NUM}_i=D_{\rm clear}(x)S^e.}
\]

随后用每个真正 DEN 乘回全部十五来源：
\[
\boxed{\sum_i A_i{\rm DEN}_i\,{\rm RAW}_i
=D_{\rm clear}(x)S^e.}
\]
这既在 QQ(x)[K] 中返，也在完整自由二次代数中返同一个字面目标和零 t 系数。

全部十五项标签仍在，包括恢复为0或最终乘子为0的来源。不得只输出泛域 gcd=1 或若干非零标签作为成功。

## 10. 必要纯 x 覆盖与未知 x 零面

只用第5节的五个实际 x 支持，从 Dclear 逐次剥去公共因子，形成
\[
D_{\rm clear}=K_{\rm paid}\,C(x).
\]
每次精确整除、最终乘法以及 Kpaid 的原支持付款都实际返回。

**不从 Vnum 猜新的纯 x 单位，不剥任何其它 x 因子，不做 QQ 分解。**

完整普通目标保持为
\[
K_{\rm paid}(x)\,C(x)\,S(x,K)^e.
\]
因 Kpaid、S 都有原单位来源，C 是整个 Gamma0 原商上的真正必要纯 x 覆盖，保其全部重数。

若 C 为非零常数，则本 FIRST 实际关闭整个 Gamma0。
若 C 非恒数，则只登记必要 C；全部未知 x 零纤维及原重数继续保留，未进行任何字段计算。

## 11. 模型误差、自由二次与原尺度下降

普通返回先在恢复模型中形成。以下来源负责回到原环：

1. P0 与 Gamma 的(第3节)完整四个坐标差；
2. 原 Delta 的 \(-A\Gamma K\) 全项及 D−Dstar；
3. 原 P1 的 epsilon 和 N1 的 w−χt；
4. 原 E0/N0 的真实符号及所有偶坐标差；
5. 原 P2/3 的 CV(V−VGamma) 及未取商的 f/P1/epsilon 误差；
6. 原 E1 与 Delta·t 的完整普通组合。

对任意多项式，逐变量有限差幂给模型替换差属于这些原来源。对有理表达，先用实际已付分母清算，再作同一有限差；没有借 radical、只看点集或选支开根。

恢复环在1,t基上自由。所有乘子和最终目标先保两个基系数，取常数系数给原普通下降；没有将 V0 约化掉。

原 u、κ、η 的单位规范与 \(\rho^2=\kappa\) 的自由二次扩张继续按一般 punit 原稿处理，保两个系数再取常数系数下降。不得凭原整环或选定平方根假设替代这一点。

若最终 C 恒数，目标在原 I+(Gamma) 中成为单位，所以给整个 Gamma0 的普通1；若 C 非恒数，只给该面的必要覆盖。它们都不直接关闭 Gamma 非零的另一图。

## 12. 必须实际返回的记录

正常完成必须依次保留：

- START 与同一绝对资源预算；
- 全十五真 Quad 值和同一物理 d/F 返回；
- 全15奇系数、7个零恢复、八个实际 NUM/DEN 与五支持付款；
- 固定8步完整 QQ(x)[K] gcd、每步全15标签；
- 一次固定 S^deg(g) 的 quotient/remainder；
- 若目标整除，真正 Dclear 与十五项普通 NUM 身份；
- 全十五实际 DEN 乘回 RAW/Rat/Quad 的同一目标；
- Dclear=Kpaid*C 的全部精确剥离；
- 最终唯一普通证书及准确 scope。

输出仅有次数、项数、确定 SHA、来源计数、完整15标签 profile 和资源记录，不输出大系数 payload。所有哈希只作输出身份，不能替代实际算术返回。

异常或资源结束时只记录已完成 checkpoint，不能由前面泛 gcd1 冒称全普通目标或面空。

## 13. 精确代码复用范围

本源只复用已经成功的4019源中通用、物理定义的文字，不调用它的入口。

旧源不可变 blob：
**1b4efb342d3843183158d6f79b77d1e9ffd2d225**。

两段逐字复用如下：

- 旧 **Rat 类**：原源码79–145行；新源码84–150行。
  从 `class Rat:` 到该类 `__eq__` 的完整返回行，文本逐字相同。
- 旧 **Loc 类、五原行、tau/Dop、完整原 jet 生成与十五 RAW 形成**：
  原源码315–442行；新源码455–582行。
  从 `class Loc:` 到 `eqq(tau(d0), Quad(2*FF))`，文本逐字相同。

实际行号以随源的 BEGIN/END BYTE-IDENTICAL 标记和上述两个精确端点为准。新参数恢复、QQ(x)[K] 类、Quad系数环适配、实际 ordinary NUM/DEN、固定8源 Euclid、纯 x 清算及最终输出是本目标新增文本，须完整静读，不能用旧成功替代。

未复制或调用旧 v=p 的扫描、目标、执行入口；也没有重建已完成 C39、C43 或4+1来源。

## 14. 未付事项

此输入不预断言 gcd 为1、不预断言唯一目标整除，也不预断言 C 为常数。

未知 x 和 K 纤维、χ=0、D−1=0、1−x=0 都保留到实际全源/普通返回；V0 先保在自由二次物理形成中，最后只凭4016真实 t 单位支付 Vnum 的支持目标。

整个一般3+2与普通ISP仍未完成。本源码在交付时数学调用数为0。
