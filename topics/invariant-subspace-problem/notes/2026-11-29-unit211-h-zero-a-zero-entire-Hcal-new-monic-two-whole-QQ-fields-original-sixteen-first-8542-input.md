# unit211 的 a=h=0：整 Hcal 零面、新首一 t²、全部整 QQ 域与十六原返回的唯一首次输入

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：预注册完整新输入，数学执行次数 0。** 本次只有一个源；尚未导入或运行，没有数学 preflight、pilot、特化试算或小预算探测。执行只能由 root 在登记并发布固定字节后进行一次。

固定源：

- 文件：2026-11-29-unit211-h-zero-a-zero-entire-Hcal-new-monic-two-whole-QQ-fields-original-sixteen-first-8542.py；
- Git blob：f7c4dff181db47cf6361e4825d9876ec518201b4；
- 大小：42048 B；
- SHA256：5248269d6a3d174de72a556aacab84bd269826fa8541efe0ca82f138cb034804。

唯一预算为 **120 秒、1 GiB，外层 135 秒**。源在导入 python-flint 之前设置一次绝对时钟和 SIGALRM；原定义构造、全部普通标签、投影、因式分解、整域和终端回代全部计入。依赖仅 Python 标准库和已固定 python-flint 0.9.0；不读取旧源、旧结果系数或外部 coefficient payload。

## 1. 本次新对象及冻结边界

本次针对真实 simple-B 分歧、a=h=0、p−q=1 图中完整 NV 的**整个真一次头 Hcal=0**。此前此图已有纯证明的非零必要行列式定义及有限核心，没有运行本次整 Hcal 有限输入。

本次使用新近已付的全局首一 t²，保同一点全部九原条件和九原乘全基的完整有限理想，最后回到原十二条件、三矩和 Hcal 共十六原。这些首一二次及完整九原基列未在旧冻结尾中执行。此前 W/f0 二行二十列、Phi 联合余式、g0 NP 联合尾、CNP/C7 联合尾全部保持冻结；本源不装载、不重排、不拆列、不续算它们。

已成整 v=0 八值也不重跑，只使用已付 v 单位和已刊三矩普通 DAG。全 p+q=0 早有原来源关闭，本源不另设该支；首一 t² 本身不反 p+q。

主要来源：

1. [整 v 零面八值、十六原实际排除](../results/R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
2. [完整 NV 真头、Kcal 单位及四次环境](../results/R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)；
3. [整 Hcal 图的 Lcal 单位](../results/R150-appendix-unit211-h-zero-a-zero-true-NV-head-zero-L-unit-and-four-dimensional-ordinary-certificate.md)；
4. [固定非零必要权支持与有限核心](../results/R150-appendix-unit211-h-zero-a-zero-true-NV-head-zero-nonzero-weight-support-and-PB-four-coefficient-finite-core.md)；
5. [三个真二次头、首一 t²与十八列](../results/R150-appendix-unit211-h-zero-a-zero-paid-v-three-true-quadratic-heads-global-monic-t-square-and-eighteen-original-columns.md)；
6. [完整简单点 N/P/mean 差及 true-dual trace](../results/R150-appendix-unit211-h-zero-a-zero-full-simple-NP-mean-weighted-difference-quadratic-and-true-dual-trace.md)。

不预报排空。即使所有终端实际成功，也只关闭当前原图的 Hcal=0；Hcal 非零余图、完整位置、U0 尺度和 ISP 均不因此完成。

## 2. 真 dual、完整 N/P 与固定十六原

先在普通环
$$
\mathbb Q[k,u,\lambda,c,w,A,z,H,t]
$$
构造全部原式。H=ps−qr 是 Gram 坐标，与 Hcal 不同。置
$$
b=1-c,\quad d=c-b,\quad B=bc,\quad
p=u+c,\quad q=u-b,\quad r=pz+H,\quad s=qz+H.
$$
所以 p−q=1、z=r−s、H=ps−qr 是未取商普通恒等式。

真实行是
$$
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),\quad
g_B=(p,r,0,t),\quad g_C=(q,s,t,0).
$$
始终使用
$$
xy=(x_0y_0,x_0y_1+x_1y_0,x_By_B,x_Cy_C),\quad
\mathbf1=(1,0,1,1),\quad \tau(y)=y_1+by_B+cy_C,
$$
$$
D_Gx=x_1g_0+x_0g_1+bx_Bg_B+cx_Cg_C,\quad
\mathbf d=D_G\mathbf1,\quad F=\tau(\mathbf d).
$$
完整多项式为
$$
P(x)=\tfrac12\{\tau(x^3)-3\tau(x)\tau(x^2)+2\tau(x)^3\},
$$
$$
4N(x)=2\tau(\mathbf d x^2)-F\tau(x^2)
-4\tau(x)\tau(\mathbf d x)+2F\tau(x)^2+\tau(xD_Gx).
\tag{1}
$$
特别首项系数为 2，F=2f。

令
$$
E(x)=\tau(x^2)-2\tau(\mathbf d x)-2\tau(x)^2+2F\tau(x).
$$
E0、EB、EC 是相应真实行的 E；真实 dual 条件单独取
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)
-4\tau(g_0)\tau(g_1)+2F\tau(g_1),
\tag{2}
$$
绝不取 E(g1)。源字面保留两 cross。

令
$$
P_0=P(g_0)=Bd/2,\quad P_1=[\epsilon]P(g_0+\epsilon g_1),\quad
N_1=N(g_0+g_1)-N(g_0)-N(g_1),
$$
$$
F_N=N(g_0)-\lambda P_0,\quad F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
$$
$$
C_P=P(g_C)-k^3P_0,\quad C_N=N(g_C)-\lambda k^2P_0,\quad
NV=N(1,w,0,k).
$$
固定三矩是
$$
M_1=w+ck-\lambda,\quad M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{3}
$$
十六标签顺序固定：
$$
(E_0,E_1,E_B,E_C,F_N,F_P,F_1,P_B,N_B,C_P,C_N,NV,
 M_1,M_2,M_3,\mathcal H_{\rm raw}).
\tag{4}
$$
最后一项用第 4 节公式、先保未恢复的原 lambda,c,w。所有十六项先在普通环构造，源断言分母均为 1。每次返回均回乘同一 (4)。

## 3. 三参数 DAG 与同点差商

写 j=k−2。规范参数为
$$
\bar\lambda=\frac{2k-3}{2j},\quad
\bar c=\frac{2k-3}{2kj^3},\quad
\bar w=\bar c\,k(k-1)(k-3).
\tag{5}
$$
设
$$
Q_m=k(3-2k)M_1+(k^2-3)M_2+(2-k)M_3.
$$
首先实际返回
$$
Q_m=\lambda(k-2\lambda)\{2(1-\lambda)k+4\lambda-3\},
$$
$$
\lambda-\bar\lambda=-\frac{Q_m}{2j\lambda(k-2\lambda)},
$$
$$
c-\bar c=
\frac{M_2-2M_1+2(\lambda+\bar\lambda-1)(\lambda-\bar\lambda)}{kj},
$$
$$
w-\bar w=M_1-k(c-\bar c)+(\lambda-\bar\lambda).
\tag{6}
$$
全部分母在本原图已付。对每个原式依次沿 lambda,c,w 作普通差商，完整保留原式减其参数恢复值的十六标签。

恢复后以下系数取 (5)。令 T=B−u²、v=u+d、C=ck。真实同点仿射式为
$$
A_*=\frac{2Bd(C-vt)}T,\quad z_*=\lambda+C-2vt,
$$
$$
H_*=udt-A_*-\frac{T(1-2z_*-2dt)}{2u},\quad
r_*=pz_*+H_*,\quad s_*=qz_*+H_*.
\tag{7}
$$
三矩恢复后准确原标签为
$$
A-A_*=(4F_N-\tfrac43F_P)/T,\quad
z-z_*=(4F_N-\tfrac23F_P)/(Bd),
$$
$$
H-H_*=\frac{E_0}{2u}-(A-A_*)+\frac Tu(z-z_*).
\tag{8}
$$
未恢复时前两式另有 −2BdM1/T、−M1，均已由 (6) 的标签保留。

所有十二原值按 A,z,H 顺次短除；每个完整差商返回 (8) 和 (6)。E0、FN、FP 的同点值精确为零。其余九值顺序固定：
$$
(E_1,E_B,E_C,F_1,P_B,N_B,C_P,C_N,NV).
\tag{9}
$$
不因某个中间组合提前为 1 而跳过后面的原值。

## 4. 完整 NV、首一 u⁴ 与新首一 t²

记
$$
\ell=1-2\lambda,\quad
\mathcal K=k+\ell,\quad \mathcal L=\ell+C\mathcal K,\quad
\mathcal E=1-2C\mathcal K,
$$
$$
z_0=\lambda+C,\quad
\mathcal B=\mathcal Kz_0+w,\quad
\mathcal M=z_0\mathcal L+w(1+\ell+C).
$$
真头与常数分子为
$$
\mathcal H=uT\mathcal K(bk-1)
+v(2kuT\mathcal K-T\mathcal L-ud\mathcal E),
$$
$$
\mathcal J=2BdC\mathcal E\,u+\mathcal L(2C-\ell)T^2+
2\mathcal M u^2T-2bC\mathcal B\,uT.
\tag{10}
$$
源返回完整
$$
4uT\,\overline{NV}=\mathcal J+2B\mathcal Ht.
\tag{11}
$$
J 标签就是 4uT 倍 NV 标签减 2Bt 倍 Hcal 标签，未删 t 项或以中心值替代。

Kcal、Lcal 只在整个 Hcal 原商中使用各自已刊单位证明。由真 u⁴ 头 −2kKcal，
$$
q_u=-\frac{\mathcal H}{2k\mathcal K}
\tag{12}
$$
为首一四次；源逐次回乘其十六原来源。

新首一 t² 的全部乘子如下。置
$$
S=p+q,\ R=pq,\ D=T-2uv,\ W=-BdD/(uT),\ h_1=2R+W,
$$
$$
K_h=-u^2S+2BR/u+2Bd,
$$
$$
\alpha_D=-\frac{R-BS^2/(2T)}{R^2},\quad \beta_D=\frac{u^2}{4dR^2},
$$
$$
\alpha_H=\frac{2T-K_hS^2/(4vR)}{u^2},\quad
\beta_H=\frac{K_h}{8uvR},
$$
$$
K_e=\beta_D+\alpha_DD\beta_H,\quad
\Omega_B=K_e/c,\quad \Omega_C=-K_e/b,\quad
\Omega_1=\frac{2T\alpha_D\alpha_H}{Bd}.
\tag{13}
$$
已刊普通头恒等式给
$$
\Omega_B[t^2]\overline E_B+
\Omega_C[t^2]\overline E_C+
\Omega_1[t^2]\overline F_1=1.
$$
所以源直接构造
$$
q_t=\Omega_B\overline E_B+\Omega_C\overline E_C+\Omega_1\overline F_1
\tag{14}
$$
并断言真实 t 次数为 2、头为 1、完整十六原返回成立。其所有低项保留；S、D、h1 和各单独头均不反演。本次 t² 与全部九原乘全基不是任何旧冻结目标的重放。

## 5. 旧支持及真正几何单位像

纯权支持固定：
$$
k,k-1,k-2,k-3,b,c,d,\lambda,w,k-2\lambda,\mathcal K,\mathcal L.
\tag{15}
$$
k−1、k−3 由 w=ck(k−1)(k−3) 与旧 w,c,k 支付。Kcal、Lcal 只用整 Hcal 图的条件单位。u 支持固定：
$$
u,T,v,p,q,\qquad S_u=uTvpq.
\tag{16}
$$
原标签还允许 (6) 的 2(k−2)lambda(k−2lambda)。规范原子分母也全部验证。没有预先反演未知纯 k 或 u 因子。

固定九个旧几何单位的同点像：
$$
t,A_*,r_*,J_B,\Theta_B,L_B,U_B,H_*,uA_*+Bd\,t,
\tag{17}
$$
其中
$$
X_B=p-r_*-ct,\quad J_B=X_B^2+2btX_B+r_*^2+Bt^2,
$$
$$
\Theta_B=d(2r_*X_B-2cr_*t-cdt^2),\quad
L_B=2X_B+t,\quad U_B=A_*+2cs_*.
\tag{18}
$$
它们只使用同图已刊的真实 A1/t、NB/PB/mean 联合头、Theta 整图、L/U 整图、T0/u 后 H 与乘积单位。来源包括：

- R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md；
- R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md；
- R150-appendix-unit211-h-zero-a-zero-complete-means-original-Theta-unit.md；
- 同图已刊 L/U 排除，以及 R150-appendix-unit211-h-zero-a-zero-complete-dual-N1-three-moments-T0-unit.md 与 R150-appendix-unit211-h-zero-a-zero-complete-N1-means-three-moments-u-unit.md。

源从每个原坐标版本出发，再逐次作 (6)、(8) 差商，实际返回“原单位减同点像”的全部十六标签，不能仅把分子名字当作已付。

将 (17) 各有理式在 QQ[k,u,t] 中约分后的实际分子取**字面乘积**
$$
G_{\rm geo}=\prod_{\alpha\in(17)}\operatorname{num}(\alpha).
\tag{19}
$$
各实际分母只含 (15)、(16)，并作旧支持正幂的完整整除检查。故 Ggeo 是原商的单位像；在未局部化的有限环境中它可能为零因子，本源不会把它或其 norm 取逆。

### 5.1 九个几何单位逐页的准确来源

以下均已读取原正文，使用的是真 dual 交叉式及完整原 N/P；没有借用被撤回的 W/f0 中 E1bad 链。表内的等式号属于相应原文。

| 本次字面原子 | 已刊规范 leaf、blob 与准确付款 |
|---|---|
| A1 | R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md；blob 4df85bc659fe9bdda640340fc45ac3b6f4e6e9da；§2，式 (7)，真实 A 曲率的四个完整零面逐 ordinary 常数付款。 |
| t | 同一 leaf/blob；§3，式 (8)–(14)，真实 B 分歧与 C 的两 polar 同点回返，保无穷远。 |
| r | R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md；blob d32c5f78fae70ff73d6fa6942dca92fdfc2a180e；§2，式 (8)：r(3X²−r²−3Bt²)−2PB=Bdt³。 |
| J_B | 上一 leaf/blob；§4，式 (19)–(26)，两条普通常数身份经真实 4NB+(2X+t)EB−4bPB 合成，完整保 J_B=0 厚度。 |
| Theta_B | R150-appendix-unit211-h-zero-a-zero-complete-means-original-Theta-unit.md；blob 9cd9030e09a8f1278e30cba49714df41fe8bbf9f；§5–6，式 (27) 返回 s²，再以式 (28) 原 q 单位合成 ordinary 1，得到式 (29)。 |
| L_B=2X+t 与 U_B=A1+2cs | R150-appendix-unit211-h-zero-a-zero-complete-original-N1-L-unit-and-U-recovery.md；blob ef6dd47eb208db28a242f9536c6413a3318644af；§5，式 (25)、(28) 保真 N1；§6，式 (31)–(36) 普通常数 −115245567；§7，式 (37)、(38) 支付整个 L_B 及由 J_BU_B=L_BTheta_B 得 U_B。 |
| H=ps−qr 与 uA1+Bdt | R150-appendix-unit211-h-zero-a-zero-complete-dual-N1-three-moments-T0-unit.md；blob d1d4166ada339d68a31055a6e997f8dbc226cbaa；§8 给下面完整原乘积身份，结合 §7 式 (37) 的 T0 单位、前列 A1 和原三矩的 lambda 单位，直接支付两个因子。 |

最后一行的完整原来源在 Delta=p−q=1 规范后是
$$
2F_1-4zF_N-\frac{4\lambda}{3}F_P-A_1E_0
=2\lambda TA_1+H(uA_1+Bd\,t).
\tag{19a}
$$
lambda 的普通逆同页来自
$$
M_3-(k+2)M_2+(2k+1)M_1
=ck-\lambda\{2k+1-2(k+2)\lambda+4\lambda^2\}.
$$
故 H(uA1+Bdt)=−2lambda T A1 在原商中是单位；没有只证明两头不同时为零就把它们各自当单位。

第 5 节所用 r、J、Theta、L、U 的来源均是同一 a=h=0 图的完整原式。其中 L/U 是独立整面证明；不引用仅排两 NV 头共同零的较弱论文作为 L/U 单位。所有同点单位像的普通差商在本源又实际返回一次，但这些已刊单位证明本身不重执行。


## 6. 固定 4+4 首投影：普通八列

唯一权投影使用已刊纯定义
$$
D_k=2k(k-2)^3,\qquad P=D_k^5\mathcal H,\quad Q=D_k^7\mathcal J.
\tag{20}
$$
P、Q 在 QQ[k,u] 中普通，u 次数至多 4。固定八列
$$
(P,uP,u^2P,u^3P,\ Q,uQ,u^2Q,u^3Q)
\tag{21}
$$
对应行 1,u,...,u⁷ 的 8×8 矩阵 M。即使降头，仍保容量 4+4，不按实际次数换投影。

令 R0(k)=det M。源用普通 Bareiss 精确除法和固定首伴随列，全部八坐标回乘
$$
M\omega=R_0e_0.
\tag{22}
$$
前、后各四乘子回到 (20)、(11)、(4)，再清实际分母并共同取消；完整十六原终端须先返回。原 R0 本身保留，断言已刊上界 deg R0≤200。

R0 为零、断言失败、分母未付或资源触界时立即冻结全部未返尾，不换容量、列或目标。若为非零常数且完整终端已成，当前 Hcal 图直接关闭。

否则第一次计算 R0 的完整 QQ 不可约因式，回乘常数及每个因子的**原重数**。因子按“次数、字面字符串”固定排序，全部整域处理，不挑线性、实根、特定嵌入或较小因子。

这是首次实例化已刊纯必要定义以解本次新有限问题，不是重算旧 v=0 或冻结输入的证书。

## 7. 整常数域和全部 u 主分量

对每个 QQ 不可约因子 phi(k) 及其原重数 a，工作于整个
$$
K=\mathbb Q[k]/(\phi).
$$
每个 K 逆都由完整欧几里得身份回乘；不选嵌入。

先查看 (15) 的实际普通分子。若某个在**整个 K** 恒零，必须以该真旧单位为字面目标，返回
$$
\operatorname{num}(\text{该旧单位})=\phi\,Q
$$
的普通 QQ 身份和十六零乘子，记录原子名称；不是因为未知头或 norm 为零而删域。

其余域中 q_u 保首一四次。固定
$$
b_{\rm bad}=\gcd(q_u,S_u^4),\qquad
g=q_u/b_{\rm bad},\qquad P_{\rm bad}=S_u^4/b_{\rm bad}.
\tag{23}
$$
deg q_u=4，所以 S_u⁴ 包含全部共享主分量的**完整重数**。不作 u 因式分解或平方自由替换，不选择根。实际回乘
$$
S_u^4g=P_{\rm bad}q_u.
\tag{24}
$$
g=1 时 (24) 已给字面 S_u⁴ 的原来源，直接做普通十六原加 phi 返回。

其余保 1≤d_u=deg g≤4；K[u]/(g) 可非约化且不被当作域。原值 N/D 的系数逆只有在 K[u] 完整 xgcd 给 1 后才使用，并保 D·inverse−1 的 g 倍数。其原支持仍须来自 (16)。若不成立，则保余图并冻结；不能反未知 norm 或更换支持。

## 8. 新二次环境、全部九原基列和两个固定目标

在整个 K[u]/(g) 中取 q_t 的系数代表，得到普通 qA∈K[u,t]。保原 Nq、Dq 和完整差：
$$
D_q q_A-N_q=gQ_{\rm diff},\qquad q_t=N_q/D_q.
\tag{25}
$$
qA 仍首一二次。先按 t，再按 u 普通短除，每次回乘
$$
F=\operatorname{rem}F+Q_tq_A+Q_ug.
\tag{26}
$$
g 首一且只含 u，qA 在 K[u]/(g) 上首一于 t，故
$$
\mathcal A=K[u,t]/(g,q_A)
$$
确有基
$$
1,u,\ldots,u^{d_u-1},\ t,ut,\ldots,u^{d_u-1}t,\qquad
D=2d_u\le8.
\tag{27}
$$
自由的是环境；最终原商不被称作自由。

按 (9) 顺序，每个值乘 (27) 全部 D 个基元，构造完整 **9D 列**。每列保普通 qA/g 标签。所有列先构造完，之后才测试目标；不能因早期似乎已有 1 就跳过原值。

K 上列消元保每个基列和依赖列的完整实际线性组合。所有乘子均可在 (27) 展开，所以这些列确实表示九原理想；没有用 Fitting 理想或 rank 支持代替实际原组合。

目标在此一次固定：

1. 先测试 1；
2. 仅在 1 非成员时，测试字面 Ggeo 的 **D 次幂** Ggeo^D。

第二目标可在商内逐次取余，但成功后必须回到未约化的字面 Ggeo^D。不能把余式冒充物理旧单位。若最终商在 Ggeo 局部化后为零，Ggeo 在该至多 D 维 K 代数中幂零，指数至多 D；这解释预定次数充分，不预报本次必成功。

两个目标均非成员时，记录完整余向量并冻结整个未返输入，不另试第三个目标或幂次。非成员不等于有真实物理解。

## 9. 有限组合回到未约化字面目标及普通十六原

实际成员乘子为 Mi(u,t)，九个有理原值 Fi=Ni/Di，字面目标 T 为 1 或 Ggeo^D。先合全部九原，再取其实际分母 LCM Dc：
$$
N_{\rm diff}=D_cT-\sum_i M_i(D_c/D_i)N_i.
$$
由 (26)
$$
N_{\rm diff}=Q_tq_A+Q_gg.
$$
令
$$
W=D_qQ_g+Q_tQ_{\rm diff}.
$$
利用 (25) 得未经取商的
$$
D_qN_{\rm diff}=Q_tN_q+gW.
\tag{28}
$$

此时才对**实际 DqDc** 付款：反复 gcd 只剥 S_u 支持，得到实际 r≥0 并完整返回
$$
Y D_qD_c=S_u^r.
\tag{29}
$$
这个 r 是已成功同一目标的分母清除次数，不是新成员目标。如果尚有未知因子，终端冻结。

合 (28)、(29)、(24) 得
$$
\boxed{
S_u^{4+r}T=
\sum_i S_u^{4+r}M_iF_i+
Q_tS_u^4YD_q\,q_t+
WY P_{\rm bad}\,q_u.}
\tag{30}
$$
这两个 q 乘子的正号及 Dq 因子不能省。源依 (30) 合九原、q_t、q_u 的十六标签后才清全部 QQ 原分母。

目标使用原 QQ 公式的字面
$$
S_u^{4+r}G_{\rm geo}^{\epsilon},\qquad \epsilon=0\ \hbox{或}\ D,
$$
不是 K 代表或 normal form。K 系数提升为次数小于 deg phi 的 QQ 多项式后，将整个差对 phi 作精确普通除法，返回
$$
T_{\rm ordinary}
=\sum_{j=1}^{16}A_j\,{\rm RAW}_j+A_\phi\phi.
\tag{31}
$$
先清所有实际分母，再一起取消目标、十六乘子、phi 乘子的共同多项式因子，最后对完整 (31) 再回乘。原未取消字面目标、实际 LCM、实际 common 均保身份。

所有最终分母均须真实整除全局旧支持的某个正幂。若 (31) 成立，原目标为旧单位；共同取消后的目标仍是单位，因为它是旧单位的因子。绝不以多变量 gcd=1 替代 (31)。

## 10. 全因子原重数及普通厚度提升

只有全部整因子都取得 (31) 或第 7 节字面旧单位返回后，才进入总终端。每个 phi_i 的实际 Ti 都是原旧单位，且
$$
T_i=I_i+\phi_i A_i,\qquad I_i\in I_{\rm sixteen}.
$$
因此在原局部化商里 phi_i 本身为单位；这是普通身份的直接结果，对任意非约化增厚都成立。

源已真实回乘
$$
R_0=c_0\prod_i\phi_i^{a_i}
$$
及 R0 的十六原来源。按已登记的原重数 ai 对上述单位身份取幂相乘，就得到原理想中的单位。这是保重数的有限普通 DAG，不用 bare reduced-variety 推理，不需要另跑 CRT/余域补轮。

只有全链实际完成，才输出 entireHcalExcluded=true。wholeAHZeroExcluded、originalISPClaim 始终 false。中途失败或触界时，已返定义、列和身份可以据实登记；未返整域和总终端全部保留，不以纸面的有限性或某个局部 rank 宣布空性。

## 11. 固定次序、失败冻结及调用

输出顺序固定：

1. 十六原定义、三参数 DAG、十二同点值及全标签、九个几何旧单位像差商、q_u/q_t；
2. 固定 4+4 八列、首伴随八坐标和十六原普通终端；
3. R0 的完整 QQ 因子、常数和全部原重数；
4. 每整域按固定顺序：旧权判断、bad/g 全主分量、q_t 代表差；
5. 全九原乘全基及真实组合、两个固定目标成员状态；
6. 普通十六原加 phi 全回代、实际分母/共同取消；
7. 全部成功才有的原重数单位乘积 DAG。

精确断言失败、未付分母、非零余图、超时或资源边界均停止全部未返尾。不换目标、次序、算法、字段或资源继续；后继若有真正新增原条件，另独立登记，不能包装为本尾续算。

复现调用由 root 一次 driver 负责：将已固定 runtime-deps 加入 PYTHONPATH，以 python3 -u 调用本稿首段的固定源码，源内 120 秒/1 GiB，外层 135 秒。不得为试算另运行此调用。

源码没有计时重置，不联网、不拉取旧证书系数。stdout 只含实际返回对象的维数、次数、项数、标签、SHA 与完成状态；真实 identity 在内存逐次全回乘。可再生系数 payload 不持久化到结果树。正式报告只据实际完成记录，并保源/输入/提交/run/job/原 stdout 身份及小元数据。

目前本稿和源码仍是冻结的首次输入，没有该输入的数学运行或结果。
