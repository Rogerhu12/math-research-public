# R150 新 FIRST：h0 的 C52 全部 QQ 常数域、十二原值与原重数普通返回

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
状态：源码及本输入仅完成文本静读与保存；数学执行 **0 次**，没有 import、AST、pilot、样本、因式预看或旧目标的单独运行。首次登记和实际执行由 root 统一完成。

## 0. 唯一新目标、固定资源与已经存在的结果

本输入只处理三邻完整活动 K4 的原
$$
n\ne0,\qquad u=0,\qquad \mathfrak h=4n\beta-c=0
$$
图。这里的 h0 不是 unit211 的同名符号，也不是四邻唯一 2+2 的某条 h0 面。

原先成功计算仅给这个图的必要纯 x 覆盖 C52，没有进入其任何常数域：

- 原源 blob：**1bfc3683b7acdcd1f23b5ed5566ba211d5740650**；
- 原输入 blob：**44dd902976e01ab25872ec85542eca3b0bfee9a9**；
- 实际 run **46353937249**，job **141633529229**；
- 实际 2.019327907 秒，exit 0；
- 全十二原值先成，支持十四项；固定 ND/Ev 的带十二标签 gcd 返回 1；
- 实际纯分母 Dx 次数 71、54 项，SHA256  
  **7cda84d7c2d34ca402a967c7d8862730ef7a7d656bb5512e5e87d3737afe2966**；
- 只剥真实已付纯 x 因子，removed 次数 19、20 项；
- 必要 C52 次数 52、35 项，SHA256  
  **69f552dca65ec91baa364a427f9d938c8980eecee1c5b922f50e6d003587f5d7**。

本次新目标是：在**一个共同的 120 秒 / 1 GiB、外层 135 秒**预算内，自含重建上述必要参数及其十二原普通身份，匹配实际散列；随后完整 QQ 因式分解 C52，保每个原重数，在每个完整
$$
K_\phi=\mathbb Q[x]/(\phi),\qquad K_\phi[y]
$$
中处理同一十二来源，并把成功证书提升到普通十二原分子加 phi、再乘回每个实际原分母，最后按 C52 原重数组合。

必要参数的重建只是此次新输入的定义部分，不是另一次旧成功目标、不另开计时，也不复测它。源内没有另一个进程、外部计算调用或旧数据系数文件。未见的因子、字段秩、空性和运行长度不预记。

计时在最早的 time import 后立即开始，之后的标准库和 python-flint import、完整原模型、支持、必要参数、因式分解、所有整域和普通回返均纳入同一预算。输出仅 profiles、散列、计数、阶段和实际计时，不输出可再生系数 payload。仅标准库与 python-flint；实际外层运行版本由 root 记录。

## 1. 原模型与全部旧单位的准确来源

直接引用完整原模型：

[R150 h0 完整双参数原模型与十二来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-head-zero-complete-two-parameter-original-model.md)，
blob **024dea47a3198e8a49a2650222a5ab85dfa1efa1**，9890 B，
SHA256 **160cd5053a0323ab9b79ef2ad0ad167e1b92133a0ad6847e525abfb196f36d91**。

其前置为完整三 mean、共同二次头 ordinary1、h0 中第一 mean 线性头 B0 单位、一般 n 非零完整原矩阵，以及 c0 头面排除。只使用那些论证的原作用域；一般 alpha 没有付款。本次不引入新的导数条件。

设
$$
f=3x^3+3x^2-3xy-2y-y^2,\qquad Y=y(y-1),\qquad
q=x(3x+2)-y,
$$
$$
W=9x^3+9x^2+6x^2y+3xy-y-2y^2.
\tag{1}
$$
同一恢复是
$$
d=\frac Y{2f},\quad n=1-d,\quad R=1-2d,\quad c=1+2d,
$$
$$
\beta=\frac c{4n},\qquad
\alpha=\frac{3cx}{8n^2},\qquad
z=-\frac{3c^2y}{32n^3}.
\tag{2}
$$
这里 x 不是旧单位。c 的付款只来自原 h0 与旧 c0 面，不移用无关图。

原 PD 的完整误差为
$$
\mathcal F=2df-Y=-\frac{2048n^5}{9Rc^3}P_D.
\tag{3}
$$
故恢复前后
$$
d-d_0=\frac{\mathcal F}{2f},\quad
n-n_0=-\frac{\mathcal F}{2f},\quad
R-R_0=-\frac{\mathcal F}{f},\quad
c-c_0=\frac{\mathcal F}{f}.
\tag{4}
$$
原 ND 给
$$
\mathcal H=2d^2W-q(x+y)
=\frac{2048n^5}{9Rc^3}(N_D-2dP_D),
$$
$$
\Theta=Y^2W-2f^2q(x+y)
=2f^2\mathcal H-(2df+Y)W\mathcal F.
\tag{5}
$$
在(2)恢复后
$$
\Theta=\frac{4096f^2n^5}{9Rc^3}N_D.
\tag{6}
$$
源码先从完整原四点算子形成 ND，随后才返回(6)。又有普通差商
$$
\Theta+2y^2(y-1)^3=(x+1)\Theta_1,
$$
因此 x+1 由原 ND 与旧 y(y-1) 付款。不是选择 x=-1 作为测试点。

令
$$
w=Rcq-2dcy-8d^2x,\quad U=w+2Rd,\quad
T_0=nq+d(1-y),\quad E=3U^2-8RdU+4R^2dT_0,
$$
$$
\omega=\frac{3cw}{64n^3},\qquad
B_0=-\frac{3RcU}{4n^2},\qquad
b_0=\frac{cE}{32Rn^2U}.
$$
真第一 mean 满足
$$
\mathcal M_0=\frac{3c^2}{128n^4}
\left(E-U\frac{32Rn^2b}{c}\right),\qquad
b-b_0=\frac{\mathcal M_0}{B_0}.
\tag{7}
$$
恢复顺序是先 d、再 b；后者对前者的误差也按(4)的普通差商运输。

## 2. 固定十四个真实支持，禁止未知 norm 付款

前十个实际多项式支持固定为
$$
\boxed{f,\ y,\ y-1,\ 2f-Y,\ f-Y,\ f+Y,\
\operatorname{num}U,\ q,\ x+y,\ x+1.}
\tag{8}
$$
每个均有第1节及原模型的付款。U 的分子是其实际约分分子，分母先由前六项支付。没有将某个方便表达式的分子自动视作单位。

全部十二原值先形成后，再生成四项实际物理单位：
$$
N_v=-4m^3,\qquad
\det A=2a_1a_2a_3G_{12}G_{13}G_{23},
$$
$$
\det M_T=\prod_i T(v_i),\quad T=\alpha+\beta v+e,
$$
$$
\mathcal D_v=z[-4+z(4n^2+36n-27)-32n^3z^2].
\tag{9}
$$
其来源分别是同一个原 m、内部三边和权、原 D 的三边、原邻值差。所有实际分母先由(8)支付，再将各实际分子加入支持。

记按(8)、(9)顺序的十四个多项式为 s0,...,s13，并令
$$
S_{\rm old}=\prod_{\ell=0}^{13}s_\ell.
\tag{10}
$$
只有这些真实原单位及其因子用于正幂目标。特别没有倒未知 x 头、y 多项式、共轭 norm、某个被选根上的数值或未付主元。后继所有实际 DEN 和已剥因子都逐次整除乘回，证明仅在这个支持上。

## 3. 同一真实四点模型与十二来源清单

原三点代数保持全部根，不拆分：
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne,
\qquad \tau1=n,\quad\tau v=\tfrac12,\quad\tau e=0.
$$
令
$$
a=-\frac d{2n},\quad J=\beta b+\omega,\quad
\lambda=Ra,\quad\mu=n\alpha+\beta/2,\quad
F=\lambda/2+d\mu.
$$
完整原矩阵为
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix},
$$
$$
H^{-1}=\begin{pmatrix}2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)\end{pmatrix},
$$
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,\beta,1)^{\mathsf T}\\
\mu&(\alpha+\beta)/2&-zR/2&0
\end{pmatrix}.
\tag{11}
$$
第四点末行第二项必须是 $(\alpha+\beta)/2$。所有原迹、row、mean、P/N 都按真实四点模型生成。

对四点向量 X，
$$
P(X)=\frac12\tau_4X^3-\frac32(\tau_4X)\tau_4X^2+(\tau_4X)^3,
$$
$$
N(X)=\frac12\tau_4[(d_{\rm vec}-F)X^2]
-(\tau_4X)\tau_4(d_{\rm vec}X)+F(\tau_4X)^2
+\frac14\tau_4(XD_{\rm full}X),
$$
$$
\mathscr E_i=\tau_4(G_i^2)-2(D_{\rm full}d_{\rm vec})_i
-2d_{{\rm vec},i}^2+4Fd_{{\rm vec},i},\qquad d_{\rm vec}=D_{\rm full}1.
\tag{12}
$$
固定所有十二标签：

| index | 完整原来源 |
|---:|---|
| 0 | $N_w^0$，真实零点二次值 |
| 1 | $E_D$，第四点 mean |
| 2 | $P_D$，真实 D 行三次值 |
| 3 | $N_D$，真实 D 行二次值 |
| 4 | $E_0=\tau\mathscr E$ |
| 5 | $E_v=\tau(v\mathscr E)$ |
| 6 | $E_w=\tau((e+2zn)\mathscr E)$ |
| 7 | $N_0$ |
| 8 | $N_v-N_e$ |
| 9 | $P_0-2zN_v$ |
| 10 | $P_v-2(1-2zn)N_v$ |
| 11 | $P_e-2N_v$ |

后三点系数在同一原基 $(1,v,e)$ 读取；始终保原 $N_v=-4m^3$。恢复后恒零的源保留原 index 和零乘子，不能从标签表删除。

另外两个前置普通误差是
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn},
\qquad
J-\beta b-\omega=\frac{E_D}{R}.
\tag{13}
$$
(3)、(4)、(7)、(13)及有限差商使恢复后任一普通证书回到原理想。所用规则是
$$
a^r-b^r=(a-b)\sum_{j=0}^{r-1}a^{r-1-j}b^j,
\qquad
\frac ab-\frac{a_0}{b_0}
=\frac{b_0(a-a_0)-a_0(b-b_0)}{bb_0}.
\tag{14}
$$
分母全部来自真实旧单位。此处引用已完整证明的原恢复，不把它冒称新增机器输出了未展开的原坐标巨大乘子。

## 4. 同预算内必要 C52 的定义与原普通身份

先形成全部
$$
RAW_i=NUM_i/DEN_i
$$
及真实 DEN 付款。反复只剥 NUMi 与同一 S_old 的公因子，得实际多项式
$$
NUM_i=U_i P_i.
\tag{15}
$$
零源约定 Ui=1、Pi=0。全部十二个(15)先乘回。

必要参数生成沿已注册次序
$$
3,\ 5,\ 6,\ 7,\ 8,\ 9,\ 10,\ 11,\ 0,\ 1,\ 2,\ 4
\tag{16}
$$
在 QQ(x)[y] 返回1；旧实际只用 index3、5，源码断言实际 used=[3,5]。这是固定 C52 定义重建，不能根据新结果改源对。

实际清全部返回系数的纯 x 分母，得
$$
\sum_i A_iP_i=D_x(x).
$$
设 Ugen 为所有非零 Ai 所对应 Ui 的乘积，保每项普通正乘标签 Oi，得到
$$
\boxed{\sum_iO_iNUM_i=U_{\rm gen}D_x.}
\tag{17}
$$
再只剥 Dx 中实际 S_old 因子，准确
$$
D_x=R_{\rm paid}C_{52}.
\tag{18}
$$
Dx、C52 的次数/项数/散列和 Rpaid 的次数/项数严格匹配第0节实际结果。任一不匹配是参数定义失败，停止并记录，不能据此改成另一必要覆盖。

因此新字段阶段的普通输入是
$$
\boxed{\sum_iO_iNUM_i=U_{\rm gen}R_{\rm paid}C_{52}.}
\tag{19}
$$
Oi、Ui、DENi 和整式乘法 DAG 保留；不打印系数、不另存可再生输出。全部未知纯 x 分母与其原重数已在 C52 中，没有被 QQ(x) 的临时算术付款。

## 5. 完整 QQ 因式与确定字段次序

一次完整 QQ 因式分解，写
$$
C_{52}=c\prod_i\phi_i^{e_i},\qquad c\in\mathbb Q^\times,
\tag{20}
$$
phi_i 规范为首一，保原 ei。源码完整乘回(20)及总次数52。字段次序固定为：

1. phi 次数从小到大；
2. 相同次数按首一 phi 的低次至高次 QQ 系数字符串 tuple 排序。

这是整个实际因式集合的确定顺序，不按成功率或样本挑字段。每个 Kphi 是完整 QQ[x]/phi，不选择实根、复根、嵌入或 y 根。每次常数域逆都有 QQ[x] 扩展欧几里得身份，最终所有代表差都回 phi。

在每个字段上，先生成十二个实际 NUM、DEN、Pi、Ui 的完整像，以及全部十四支持像；逐项核
$$
\overline{NUM_i}=\overline{U_i}\,\overline{P_i}.
\tag{21}
$$
因此新降头、零源、y 次数下降都进入原字段，不从旧泛域次数推测。

若某个实际旧支持 atom 在完整 Kphi[y] 恒为0，按十四项固定顺序取第一项 s，准确整除
$$
s=\phi B.
\tag{22}
$$
这直接给旧单位的普通 phi 标签；仍先完成全部十二像。不选择其部分 y 根。

若没有恒零支持，全部实际 DEN 和 Ui 像必须非零；否则断言失败。原 y 是由旧单位分母定义的完整仿射坐标，不在这一模型另选无穷远值。所有实际 y 多项式的根和重数均保留。

## 6. 每个完整 Kphi[y] 的全部十二联合来源

每个非禁字段严格按(16)处理**全部十二**源；即使早已 gcd1，也继续形成后面的原位返回，不换序。每次带十二标签满足
$$
g(y)=\sum_{j=0}^{11}t_j(y)\overline{P_j}(y).
\tag{23}
$$
每次多项式除法和(23)都完整乘回。

固定终端规则：

- g=0：十二原输入均零且没有恒零旧单位，完整字段保留。
- g 为非零常数：首一化为1，目标就是字面1。
- deg_y g>0：按十四支持的固定顺序，反复取 g 剩余与各 atom 的 gcd，记录准确乘回。若留未付因子，保整个该字段及该未付因子，不加新模块、不继续另一个目标。
- 若 g 的全部因子均来自这些实际旧支持，令所用 atom 的字面乘积为 Ssel，取固定幂
  $$
  a=\deg_y g,\qquad L=S_{\rm sel}^{a}.
  \tag{24}
  $$
  因 g 各不可约因子的重数至多 a，而 Ssel 含其每一因子，故 g 整除 L 的字段像。程序作完整整除，并把其商乘回(23)的十二标签。

没有将 Ssel 的 norm 取逆。L 是 **QQ[x,y] 中原 atom 的实际乘积**，不是某个模 phi 代表被误称全局单位。源码再次核 L 的字段像等于此前目标，且全 L 由原支持支付。这个幂保全部 y 重数，不只排约化点。

## 7. 十二普通分子加 phi、实际分母和正乘恢复

对某一成功字段，令目标 L 为1、式(24)的字面原单位，或(22)的字面原 atom。将十二字段乘子取标准 x 次数小于 deg phi 的普通提升 lj(x,y)。准确普通差商是
$$
L-\sum_jl_jP_j=\phi\,b.
\tag{25}
$$
直接在 QQ[x,y] 整除并展开乘回，不只保同余。

设 Uall 是全部十二个实际 Ui 的正 lcm。每次 lcm 的公因子和乘回关系都保留，Uall 是原旧单位。令
$$
A_j=l_j\,U_{\rm all}/U_j,\qquad
B=U_{\rm all}b,\qquad
L_{\rm old}=U_{\rm all}L.
$$
每个 Uall/Uj 都作准确普通整除，随后完整展开
$$
\boxed{L_{\rm old}=\sum_jA_jNUM_j+B\phi.}
\tag{26}
$$
所有十二乘子保留，含零项。最后形成实际
$$
\boxed{L_{\rm old}=\sum_j(A_jDEN_j)\,RAW_j+B\phi.}
\tag{27}
$$
源码以真实 Rat 同点运算完整返回(27)，并付款 Lold。至此才将该字段记为成功。任何只完成 gcd、未完成(26)/(27)的字段都不能记 closed。

(14)将这十二真实模型值再运输到原四点的 Nw、ED、PD、mean、N/P 理想。没有额外的均值条件、未付权分母或新的几何导数。

## 8. 原重数、完整全局普通返回与残留范围

若成功字段集合为 C，未闭字段集合为 R，保原重数写
$$
F_C=\prod_{i\in C}\phi_i^{e_i},\qquad
C_{\rm ret}=\prod_{i\in R}\phi_i^{e_i},\qquad
C_{52}=cF_CC_{\rm ret}.
\tag{28}
$$
每个成功字段(26)写
$$
L_i=\sum_j A_{ij}NUM_j+B_i\phi_i.
$$
全部 Li 是字面真实旧单位。用完整幂差
$$
L_i^{e_i}-(B_i\phi_i)^{e_i}
=(L_i-B_i\phi_i)
\sum_{r=0}^{e_i-1}L_i^{e_i-1-r}(B_i\phi_i)^r
\tag{29}
$$
及有限乘积差，构造普通十二标签 Tj，令
$$
P=\prod_{i\in C}L_i^{e_i},\quad Q=\prod_{i\in C}B_i^{e_i},
\qquad
P-QF_C=\sum_jT_jNUM_j.
\tag{30}
$$
这是保全 ei 的普通多项式 DAG，不使用约化纤维为空来代替厚度证明。

把(19)、(28)、(30)合并：
$$
\boxed{
U_{\rm gen}R_{\rm paid}C_{\rm ret}P
=
\sum_j
\left[
U_{\rm gen}R_{\rm paid}C_{\rm ret}T_j+\frac Qc O_j
\right]NUM_j.}
\tag{31}
$$
再逐项乘实际 DENj 得完整十二原 RAW 身份。每个基身份均已实际普通乘回；(29)–(31)以完整有限乘加幂 DAG 保存，不声称已经展开可能很大的最终十二系数多项式。

如果所有字段都成功，Cret=1，式(31)左侧是实际旧单位，整个命名 h0 原图 ordinary1，全部非约化厚度一并闭合。这里只闭该 h0 图，不宣称整个 u0、一般三邻、rankH4 全层或 ISP 完成。

如果有未付字段，(31)仍给准确必要 Cret，包含其全部原重数；不宣称存在真实物理点，也不忽略其零面。若时间/内存/实现错误在任一阶段中断，只记真实已返 prefix，未返字段及未返全局身份不算完成。

## 9. 不可变源码、输出与实际历史

新源码建议路径：
notes/2026-11-30-three-neighbor-u-common-head-zero-C52-entire-QQ-fields-twelve-original-first-8542.py

源码 blob：**273d1895d0f662881d223d6719f47be8a20be072**。  
字节数：**52,934 B**；行数：**1,577**。  
SHA256：**38a44790ecaf3d97e64d92e67beff1042073e21812a8df6cb23c12ff717188f1**。

源码 create/fetch 已逐字相符；这只是文本保存，不是数学执行。没有额外的接口探测、import、AST、pilot 或先看字段。注册前尚无任何新的 C52 因子、次数、常数域或空性结果。

所有 stdout 只给 profiles/hash/counts/timing/固定 index；源码内的系数、ordinary 乘子、常数域及 DAG 仅为当次内存对象，不另上传完整可再生 coefficient 文件。实际 source/input/run/job/UTC、wall/RSS/exit 和小结果摘要由 root 记录。

一次固定新目标由 root 登记后执行。可定位实现错误按根 README12/3795 保留真实失败、明记修复版本及次数；不据资源未返自动换算法、参数、顺序或预算续尾。所有已冻结旧目标及本次未返范围都必须如实标明，不能冒称在后台已完成。
