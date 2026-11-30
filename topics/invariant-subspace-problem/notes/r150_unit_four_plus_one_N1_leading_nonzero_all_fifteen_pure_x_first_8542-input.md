# R150 FIRST：全单位4+1的N1线性头非零图，全十五原值与固定五次支持的纯x普通覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
交付状态：**本新数学目标调用0次**。仅静态写源、输入及文本散列，没有import、AST、pilot、样本或数学预执行。

## 0. 固定范围、源码、目标与预算

固定源码：
[r150_unit_four_plus_one_N1_leading_nonzero_all_fifteen_pure_x_first_8542.py](r150_unit_four_plus_one_N1_leading_nonzero_all_fifteen_pure_x_first_8542.py)。

源码blob **1e78ceff7b64bee5b18e2c98b4aec17b8ebdeb62**，23598B、742行，SHA256：
$$
\texttt{d19e79f4903acff479509aec8867842822b35f826d9b5942a4121c9e061e7656}.
$$
曾保存的317a908cb611b9d160e417bbef2aed39733a467a仅为未执行草稿；最终版只把一条继承docstring的QQ(x,w)改为真实QQ(x,z)，数学字节不变。两版都未数学执行。

原图为外均值essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全支撑为单位。只处理真N1线性头
$$
\mathcal H=A^2/x+(5-g)z
$$
为单位的图。与三邻K4的h或u0无关。

本次唯一事前目标是：
$$
\boxed{
S^5\in(n_0,\ldots,n_{14})\subset\mathbb Q(x)[z],
\qquad S=z\,\operatorname{num}(\mathcal H).}
\tag{1}
$$
\(n_i\)是全部十五真原值恢复后的**实际约分分子**。没有只取EB最高系数，没有修改目标为常数1，没有临时增加支持幂。目标成功仍须实际清全部QQ(x)求解分母，返回
$$
\boxed{\sum_{i=0}^{14}L_i n_i=D_X(x)S^5}
\tag{2}
$$
及全部actualDEN。未知x头的零面保留在必要\(D_X\)覆盖中，不从QQ(x)泛型计算删除。

资源固定 **120秒 / 1GiB / 外135秒**，含import、完整原定义、十五来源、投影、全部标签gcd、固定目标和最后ordinary回代。time import后立即记时，绝对deadline不重置。标准库与python-flint，无外部数学数据或旧执行入口。

独立的Hline0整个九维FIRST已真实成功（3956，run46359253723/job141650435801）；其正式结果blob **3ae38b6a33dc60ff2e9f5a1b1653bb81e9aa0ccc**，actualmetadata **2400b30e79ed29a7ac0dc005906813bc843391c0**。本源码不调用该入口、不重建九维目标。代码的HlineZeroIndependentlyRetained仅表示本程序不代替那份独立闭面证书；本程序自身仍只报告Hline非零图。即使已有全图Hline付款，未知纯x因子仍不能支付。

## 1. 同一个已完成的原恢复与可用单位

直接依赖：

- [原4+1配对与完整mean/P/N](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob **7fe86788180ad10ff36db5a6dafe1a14afdb38f5**；
- [整个q0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob **de6433c3a5e2dbc1493b7f6732651cb6115018dc**；
- [整个p0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob **d54a2463d86f0d5f70fb55c408776b718b6c73cd**；
- [同七原式完整三参数恢复](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表copy blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**；
- [真N1线性来源与完整EB首一三次](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob **a827258be15b32503976392cc31c7ace6494970d**；
- [整个N1头零面ordinary排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-N1-leading-zero-original-ordinary-exclusion.md)，blob **3ae38b6a33dc60ff2e9f5a1b1653bb81e9aa0ccc**，仅作为已成独立闭面，不作为本程序额外求解来源。

七个已用原式为P0、P1、N0、E0、P2、E1、P3。其完整三角误差和实际单位分母已经给出，不作点集恢复。

令
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH,
$$
$$
K_0=\frac{x(7x^2+1)}{3x-1},\qquad
K_2=\frac{4g^2-5g-5}{A},\qquad K=K_0-K_2z.
\tag{3}
$$
旧单位为\(\kappa,u,p,q,x,3x-1,2x-1,x-1\)，从而A、z为单位。a、w、\(7x-4\)、任意后来的纯x首项均不新增付款。

同原N1为
$$
\boxed{N_1=\mathcal H w-zK.}
\tag{4}
$$
因此本图恢复
$$
w_*(x,z)=zK/\mathcal H,\qquad
\boxed{w-w_*=\frac{N_1}{\mathcal H}.}
\tag{5}
$$
只在声明的Hline单位图使用(5)。不从Hline0中的特殊J3、z*或7x−4付款向本图外推。

实际物理分母支持是
$$
\boxed{x(x-1)(2x-1)(3x-1)\,z\,\operatorname{num}(\mathcal H).}
\tag{6}
$$
每个实际分母须与(6)逐次gcd、实际整除及乘回；最后只剩非零常数才接受。特别QQ(x)求解分母不调用此付款函数冒充物理单位，另作第7节清算。

## 2. 原尺度与完整五行，保所有物理乘法

令
$$
z=\kappa^2p^3/u^3,\qquad w=\kappa p u_1/u^2,\qquad
\lambda=\kappa p/u.
$$
同一原单位变换是\(\epsilon=\lambda e\)、\(\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u\)，故
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B.
$$
不选p或λ的根。

在QQ(x,z)中先用(5)，然后完整定义
$$
R_c=2H^2-\frac1{2A},\quad
D=\frac x2-\frac H2w+z\frac H A(2g-\tfrac32),
$$
$$
\Phi=Q+xD+w-zR_c,\quad L=xw-2Hz,
$$
$$
C=a+(H-1)Q+2Hw-\frac{4H}{A}(g-1)z,
$$
$$
U=\frac{1-C}{x}
-\frac{2b(1+x-D)w+(4\Phi-4x-2b)L}{4xz},
$$
$$
M=xU+C,\quad T=M-a-bU,\quad
V=2[Q(b+D)+w-zR_c],\quad J=2\Phi-ax-bD,\quad
\mathcal R=Qw/z-2H,
\tag{7}
$$
$$
\begin{aligned}
\mathcal K={}&
\frac3z\{A(J-Q)+b(\tfrac12-x)(D-a-Q)
 +(2xL-bw)(M-1)\\
&\qquad+b[(1-x)w-L](U-1)-xQ^2-QL\}\\
&+\frac{L^3-\tfrac32bLw^2+\tfrac12bw^3}{z^2}
-3x\mathcal R+6M-10,\qquad
\mathcal S=-\mathcal K/(6x).
\end{aligned}
\tag{8}
$$
M−1、J−Q及常数−10都保真实P3恢复的原值。

完整局部代数始终为e4=0的整个四重块乘一个单点，行是
$$
\begin{aligned}
T_0&=(ze^2+zQe^3,1),\\
T_1&=(-2ze-zQe^2+z^2\mathcal R e^3,w),\\
T_2&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,zU),\\
T_3&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,z(D-a)),\\
T_B&=(1+we+zUe^2+z(D-a)e^3,0).
\end{aligned}
\tag{9}
$$
原算子由同五行给出：
$$
\mathsf DZ=a z_0T_0+
z^{-1}(z_0T_3+z_1T_2+z_2T_1+z_3T_0)+b z_BT_B.
$$
令d=𝒟1，完整
$$
e_0=aT_0^2+2z^{-1}T_0T_3+2z^{-1}T_1T_2+bT_B^2,\qquad
E=e_0-2\mathsf Dd-2d^2+4\Phi d.
\tag{10}
$$
必须真实付\(d=(x,L,zM,zJ;D)\)、\(\tau d=2\Phi\)。

## 3. 十五真原值先形成，不用余头替原来源

使用原有限乘法
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-\Phi)Z^2]
-(\tau Z)\tau(dZ)+\Phi(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{11}
$$
Γ的0至3次实际列为T0、T1、T2、T3，源码先完整卷积得到Γ²、Γ³及所有Pj/Nj。Nj不是N(Tj)。

固定顺序：
$$
\boxed{
P_0,P_1,N_0,E_0,P_2,E_1,P_3,N_1,
E_B,E_2,E_3,N_2,N_3,P(T_B),N(T_B).}
\tag{12}
$$
全部十五值先形成，逐个保存实际约分
$$
R_i=n_i/d_i,\qquad n_i,d_i\in\mathbb Q[x,z].
$$
全部actualDEN通过(6)；随后才核前七值以及真N1在同恢复中恰零。零值仍保相应原标签。

同尺度运输为\(P_j^\sharp=\lambda^jP_j/u^3\)、\(N_j^\sharp=\lambda^jN_j/u^3\)、\(E_j^\sharp=\lambda^jE_j/u^2\)，B点相应除u³或u²。因此所有真原来源都只乘已有单位，不另改物理点或trace。

## 4. 真EB的五次源与完整N1误差

令t=2x−1、c_x=3x−1。由完整EB，首一三次
$$
B_3=\frac ztE_B=w^3+B_2w^2+B_1w+B_0
\tag{13}
$$
的系数为
$$
B_2=-A-\frac{9x+1}{2At}z,
$$
$$
B_1=\frac{4x^2+5x-3}{xt}z+
\frac{3-2x-4x^2}{A^2t^2}z^2,
$$
$$
B_0=b_{00}z+b_{01}z^2+b_{02}z^3,
$$
$$
b_{00}=-\frac{3x^3-3x^2+2}{2c_x},\qquad
b_{01}=\frac{6x^3-17x^2+7x-1}{Axt^2},
$$
$$
b_{02}=\frac{H^2(4g-3)^2}{2A^2}
+\frac{H(4g-15)}{A^2t}.
\tag{14}
$$
这些式子只涉及旧pure-x单位分母。特别B0有z因子。

定义完整多项式源
$$
\boxed{
F_z=z^2K^3+zB_2K^2\mathcal H+
B_1K\mathcal H^2+(B_0/z)\mathcal H^3.}
\tag{15}
$$
因为K、Hline均至多一次z，B2、B1、B0/z的z次数至多1、2、2，所以
$$
F_z\in\mathbb Q[x,(x(x-1)(2x-1)(3x-1))^{-1}][z],
\qquad \deg_zF_z\le5.
$$
此处未把z最高系数付款；即使某个x使次数下降，仍保整Fz。

在完整三参数原模型中有普通精确身份
$$
\begin{aligned}
F_z={}&\frac{\mathcal H^3}{t}E_B\\
&-\frac{N_1}{z}\big[
\mathcal H^2w^2+\mathcal H wzK+z^2K^2
+B_2(\mathcal H^2w+\mathcal H zK)+B_1\mathcal H^2\big].
\end{aligned}
\tag{16}
$$
这是由\(a^3-b^3\)和\(a^2-b^2\)分解取a=Hline·w、b=zK得到；不需倒Hline，只用旧z、t单位。实际程序在(5)恢复后直接由**真RAW[8]**构造
$$
F_z=\mathcal H^3R_8/t,
$$
核实际约分分母纯x、分子z次数≤5且非零，以及实际n8的z次数≤5。程序没有以(14)手写系数替代真EB，亦没有以Fz加入另一个未经标签运输的来源。

## 5. 固定五次支持为何保全z厚度

全部来源在QQ(x)[z]的完整gcd记为G。由于n8非零且次数≤5，若完整物理理想在本Hline单位图为空，G只能由z和numHline的因子组成，且每个因子的重数≤5。于是(1)是一个事前足够的固定支持目标。

程序不依赖这句来宣称成功，而是实际检查
$$
S^5=Q_GG+R_G.
$$
只有真实余量RG=0才能继续。若RG非零，报告本固定目标尚未解决，保所有未知x/z纤维，不换幂、不增源、不选择G的一个因子，不宣称原解存在。

Hline的分子用程序实际约分得到，不事后换成一个更有利的支持。非零有理常数归一化不影响同一个字面目标的身份；源始终保其实际S。

## 6. 全十五顺序的QQ(x)[z]带标签生成

每个n_i原先是QQ[x,z]，送入QQ(x)[z]只为完整普通投影。所有系数初始分母为1。

按(12)索引0至14扫描：

1. 真零源保零标签；
2. 第一非零源作首一gcd，并保存其实际QQ(x)缩放；
3. 后续源作唯一完整Euclid，所有除法商/余都实际乘回；
4. 每一步保十五标签\(g_i(z)\)，核
   \[
   G=\sum_{i=0}^{14}g_i n_i;
   \]
5. 若gcd已为1，仍扫描全部后续原源并完成除法，不丢来源计数。

索引、算法和目标不随返回改变；没有factor、QQ常数域、模素数或参数根选择。新的QQ(x)分母只记录为求解费用，从未作为原单位接受。

所有十五源扫描完成后实际除(1)。若成功，令\(s_i=Q_Gg_i\)，完整核
$$
\boxed{S^5=\sum_{i=0}^{14}s_i n_i\quad\text{在QQ(x)[z]中}.}
\tag{17}
$$
这还不是整个原图关闭；未知x分母仍待清算。

## 7. 所有实际分母与纯x覆盖的普通返回

取(17)全部十五乘子、全部z系数的**实际QQ[x]分母**之lcm为DX。程序每一步lcm都实际整除并乘回，不预设DX由旧单位组成。

逐系数构造
$$
L_i=D_Xs_i\in\mathbb Q[x,z],
$$
并作一次完整展开普通检验
$$
\boxed{\sum_{i=0}^{14}L_in_i=D_XS^5.}
\tag{18}
$$
然后逐个返回实际原关系\(d_iR_i=n_i\)，保完整raw multiplier\(L_id_i\)。故(18)等价于
$$
\boxed{\sum_{i=0}^{14}(L_id_i)R_i=D_XS^5.}
\tag{19}
$$
所有十五actualNUM、actualDEN和零乘子都按(12)输出profile。并非仅gcd为1或目标向量解出就宣布原返回。

只有(18)–(19)全部成功以后，才从DX中逐次剥掉已付纯x支持
$$
x(x-1)(2x-1)(3x-1).
$$
每次都保实际商、gcd及乘回，最终
$$
D_X=D_{\rm paid}(x)\,C(x).
\tag{20}
$$
程序保所有重数；不factorC，不反C，不删C的任何零点。尤其**7x−4不在可剥列表**，Hline0分支的J3也不在本图被重新使用。

最终字面ordinary目标为
$$
\boxed{
D_{\rm paid}(x)\,C(x)\,[z\,\operatorname{num}(\mathcal H)]^5.}
\tag{21}
$$
若C非常数，输出同原图真正必要纯x覆盖C=0；所有未知x分母的零纤维均在这个普通覆盖内。若C为非零常数，才报告Hline非零图ordinary unit。代码不自动合并独立Hline0定理来声称整个4+1已闭。

## 8. 七源与N1恢复前的完整ordinary运输

(18)在恢复模型中成立，回原图时必须使用原七源的有限三角误差，而不是把恢复值当成自由Gram。每个原式与其恢复值之差，按固定变量顺序用有限多项式差商返回七源。

新加入的w恢复只有精确(5)。对任一多项式B，
$$
B(w)-B(w_*)=(w-w_*)\,
\frac{B(w)-B(w_*)}{w-w_*};
$$
对实际分母用\(a^{-1}-b^{-1}=(b-a)/(ab)\)。因此所有恢复后身份的误差都在七源与真N1的普通理想中，分母只来自(6)。

再按原κ/u/p的准确单位幂清回同一尺度，(19)形成原十五标签及恢复七源的有限加乘身份。S和Dpaid在本图已付，故(21)确付必要C；未知C本身不付款。这也解释为什么QQ(x)中的求解分母不能只说“泛型合法”就忽略。

如果运行在完整ordinary返回之前中止，只有实际已回阶段可登记；不靠上述存在性运输补称未返回的乘子。若是确定实现错误，由root据真实调用历史另作准确处理；本输入没有为此擅加永久停止用户任务的规则。

## 9. 输出、阶段与执行边界

源码仅输出有界profile和计数：

- 全十五真原来源、实际分子/分母与同一Hline、Fz；
- 固定S5及全部原z多项式；
- 固定0至14带标签gcd的实际阶段；
- 固定目标精确商或未解余量；
- 所有十五ordinary乘子、actualDEN、DX及Dpaid/C；
- 最终普通证书散列和准确范围。

不输出完整巨大系数，不保存新的数学中间文件，不启动旁路或旧入口。

交付时数学执行0次。本新目标与已成功九维头零面不同；与三邻K4的C22/C27/C51/C65等旧目标也不同。复用的有理数、有限代数乘法、普通长除仅为自含通用代码；没有运行任何旧程序。由root完整登记后统一执行一次，按真实返回继续。
