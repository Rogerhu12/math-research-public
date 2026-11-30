# FIRST输入：原3+2曲率零面C43的全部QQ常数域、九个真实线性V来源与全部原重数

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

## 0. 零预执行、新目标和完整交付

本source/input的数学执行数为 **0**。没有import、pilot、采样、预因式分解、独立旧入口调用或数学预验证。只完成源码文本编写、只读通用例程复用和字节/hash/Gitblob保存。

完整源码：

- 建议文件名：R150-three-plus-two-pzero-C43-all-fields-nine-linear-full-fifteen-ordinary-first.py
- Git blob：**600f2e45e7653dd2b3f5a3765ab8cc91d3428b3b**
- 字节：**64463**
- 行数：**1789**
- SHA256：**1ceecec0c1ef4a0bb93d154930408d44f91b33c5150ace05ddd4ee6e0ca2f1dd**

本次唯一新目标是：

> 对已经实际返回的整个 \(C_{43}(c)\)，进行一次完整QQ分解，保全部不可约因子及原重数。在每个整个常数域 \(\mathbb Q[c]/(\phi)\) 上，先形成全部十五个原NUM/DEN、全部九个真实V一次行及全部36个普通二行组合，再按本输入固定的整多项式程序，寻求唯一目标 \(1\in K[D,V]\)。成功必须实际返回原十五源与模数的普通身份、原重数有限提升和全部闭因子拼合；未支付的因子保其全部原重数。

不选择D或V的一个根，不把泛域的1当作原图单位。不增支持幂，不试其它目标，不按结果更换来源顺序。

## 1. 已经成功的必要输入与新目标的区别

3984实际调用已经完整返回精确 \(p=K=0\) 图中的普通必要覆盖 \(C_{43}\)：

- run **46375719302** / job **141702640145** / attempt1；
- 实际 **0.565554655秒，exit0，RSS39664KiB，stderr0**；
- 全十五原来源、九线性V行、36对、全36扫描和最终actual NUM/DEN普通回乘全部完成；
- 没有factor或常数域输入；
- 原main **99558c88512a19da6c9ad2c55118384cc224a5fc**；
- 完整实际metadata blob **75ea67c6680dad74970e4861f2a4101d0bf199ad**。

旧源码blob **789bb7778fefea5ffa31f622bd7ca78b3d1bcbe3**，27689B，
SHA256 **2a459b911c16ddc8123551eb9c9168a3c2354a2c757420b1790aba9c133f6add**。
旧实际输入11017B，SHA256
**c9e7b48f6f77037d9b997f9130f6790175fcc535128aa86ee6cc63cdcf382f61**。

真实旧普通式为
\[
\sum_{i=0}^{14}O_i(c,D)\,[A_i(c,D)+B_i(c,D)V]
=K_{\rm old}(c)\,C_{43}(c).
\tag{1}
\]
这里每个 \(A_i+B_iV=d_iR_i\) 是原整行actualNUM，\(d_i\) 是实际原分母。

本次在同一新120秒内自含构造这些必要输入，重新形成其完全固定定义并核对已成profile。它是新目标的输入生成，不另启动旧入口、旧结论复测或提取系数的独立运行。

预置核对profile：

| 对象 | 次数 | 项数 | SHA256 |
|---|---:|---:|---|
| 旧实际纯c清分母 \(D_c\) | 52 | 47 | b908367934e61bda31e77b773e868f9ee3720f9b33a1ff3761555926e46e1b7e |
| \(K_{\rm old}\) | 9 | 4 | c54f8f8e27f8b7bd306032ff1f67a86fbe417b5c2ef66f9fcb1c6ae6f02a7bf3 |
| \(C_{43}\) | 43 | 44 | a8cba3f92982574dbe7229a7837a96521aedb64b97dd4d33fb0accfa4cd93b80 |

必须实际回返 \(D_c=K_{\rm old}C_{43}\) 以及式(1)，不得由hash代替数学身份。

## 2. 原几何作用域和唯一物理支持

完整原模型/平方厚度见
[R150：曲率零面原平方厚度与九线性来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-curvature-zero-original-square-thickness-and-nine-linear-sources.md)。
已刊正文blob **798008ee9f6a7d0018eeefb576014c38163fab0c**；
3983 main **8785ffa0f4d8c659f9c9e13023de6dd0100311f6**。

C43必要覆盖及原平方提升纯稿blob
**2f35d27952711fb703801442d81af57caf6caf71**，
准确结论是
\[
C_{43}\in I_{3+2}+(p,K),\qquad
C_{43}^2\in I_{3+2}+(p).
\tag{2}
\]

一般图仅旧 \(u,A,c,\kappa,\eta\) 为单位；在 \(p=0\) 上，真实原式
\[
x(c^2-6A)=-4A,\qquad 2(3x-2)A=xc^2
\]
进一步付款 \(x\) 和 \(3x-2\)。故本次唯一纯c物理支持是
\[
\boxed{S_0=c(c+1)(3c-1).}
\tag{3}
\]
不得付款 \(c-1,D,U,V,a,b,v\) 或任一来源的单头。

此图来自原长度3与长度2的实际两块，不能移用4+1、三邻或其它分拆的单位。原归一化 \(\rho^2=\kappa\) 保留自由基 \(1,\rho\)，所有普通返回的下降取常数系数，不选规范化根。

## 3. 完整同源三参数恢复

记 \(g=3c-1\)，
\[
x=(c+1)/2,\quad A=\frac{c^2(c+1)}{2g},\quad
a=\frac{(c-1)^3}{2g},\quad b=1-a,\quad
v=\frac{c(c^2-1)}{2g},\quad p=0.
\]
在准确 \(K=0\) 商中：
\[
\begin{aligned}
h&=D-a,& F&=(1-x)D+A,& e&=c(A-xD),\\
k&=2(c^2-2A)(A-xD),&
j&=e-av-k,&M&=2F-ax-bD-e,\\
s&=M-bh-j.
\end{aligned}
\]
奇坐标完整为
\[
\begin{aligned}
\chi&=\frac{2(-4c^2+3c-1)D+3(c-1)^2(c+1)}{c^2(c+1)},\\
w&=\chi U,\qquad
q=-\frac{(c-1)^2}{g}U,\qquad
r=vw+\frac{2A}{c}U,\qquad
\ell=xw+U.
\end{aligned}
\tag{4}
\]

源码保全部U多项式。只有在完整原值形成后，才用其偶性写V=U²。整个首一扩张
\(\mathscr R[U]/(U^2-V)\)
自由基为 \(1,U\)，保V0、全部根与厚度，不取平方根分支。

## 4. 真实两块乘法、Gram算子和十五原源

实际有限代数为
\[
\bigl(\mathbb Q(c,D)[U][\epsilon]/(\epsilon^3)\bigr)
\times
\bigl(\mathbb Q(c,D)[U][\delta]/(\delta^2)\bigr).
\tag{5}
\]
跨块乘积为零。trace为
\[
\tau(Z_0+Z_1\epsilon+Z_2\epsilon^2;\,Y_0+Y_1\delta)
=aZ_0+Z_2+bY_0+Y_1.
\]
实际Gram五行是
\[
\begin{aligned}
T_0&=(0;\,1+v\delta),&
T_1&=(q\epsilon^2;\,w+r\delta),\\
T_2&=(q\epsilon+s\epsilon^2;\,h+j\delta),&
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\]
真实线性算子为
\[
\mathsf DZ=T_0(aZ_0+Z_2)+T_2Z_0+T_1Z_1
+T_B(bY_0+Y_1)+T_{B,1}Y_0.
\]
置 \(d=\mathsf D1\)，并真正形成
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd,
\]
\[
\begin{aligned}
P(Z)&=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,\\
N(Z)&=\tfrac12\tau[(d-F)Z^2]-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ).
\end{aligned}
\tag{6}
\]

A块在 \(T_0+tT_1+t^2T_2\) 上取前三P/N系数；B块在 \(T_B+tT_{B,1}\) 上取前两系数。固定标签为
\[
[P_0,P_1,P_2,P_B,P_{B,1},
 N_0,N_1,N_2,N_B,N_{B,1},
 E_0,E_1,E_2,E_B,E_{B,1}].
\tag{7}
\]
\(N_2\) 必须含完整 \(N(T_1)\)。

先形成全部十五真实值，核 \(d,\tau d=2F\)，以及已恢复六个零标签
\[
[0,1,5,6,10,11].
\]
九个非平凡源的固定顺序为
\[
[2,3,4,7,8,9,12,13,14].
\tag{8}
\]
源码不以手写简式代替这些原值。所有实际分母只用式(3)反复gcd剥离付款。

## 5. 完整实际NUM/DEN与旧必要覆盖输入

对每个完整U原值，实际核次数至多2与U一次系数为零。常数及U²系数的实际分母取lcm并共同取消content，得到全部十五行
\[
d_i R_i=A_i(c,D)+B_i(c,D)V.
\tag{9}
\]
零原标签仍保DEN=1和NUM=0。每个式(9)须实际返回。

九行的全部36个普通二行按字典序形成：
\[
M_{ij}=B_iA_j-B_jA_i
=-B_j(d_iR_i)+B_i(d_jR_j).
\]
完整十五标签始终保留，线性V项实际普通抵消。旧成功前缀按原定全36顺序扫描，清实际QQ(c)分母，得到并核回式(1)。

本次从这里才进入真正新的全C43常数域目标。没有选旧首二对作为新的全部来源。

## 6. 只进行一次完整QQ分解

源码只调用一次 \(C_{43}.{\rm factor}(\text{monic=True})\)，返回
\[
C_{43}=\kappa_0\prod_{\nu=1}^{s}\phi_\nu^{m_\nu},
\qquad \kappa_0\in\mathbb Q^\times.
\tag{10}
\]
必须实际全积乘回，次数总和43；因子以次数、升幂系数字符串的固定字典序排序。保所有因子及原重数。

没有复根选择、实根筛选、某嵌入选择或指定部分因子的预知识。输入中的profile核对不是额外因子信息。

由旧实际剥除已得 \(\gcd(C_{43},S_0)=1\)，源码也以实际多项式核回。因此每个字段的全部原 \(d_i\) 非零；其域内逆仍只作为整域运算，后面必须返回准确模数cofactor，不能冒充新的物理单位。

## 7. 每个整个常数域先返全部原式

固定一个 \(\phi=\phi_\nu\)，置
\[
K_\phi=\mathbb Q[c]/(\phi).
\]
原不可约多项式给整个精确常数域，不选其一个根。每个常数域重新清空逆缓存，避免混用不同字段。

先对全部十五 \(A_i,B_i,d_i\) 形成准确系数余式，并实际返回全部45个模数身份，例如
\[
A_i=\widehat A_i+\phi A_i^{\rm err},
\]
其余两列同理；同时保每个原式(9)。所有实际den均必须为非零常数域元素。

随后在 \(K_\phi[D,V]\) 中处理全部
\[
R_i^\phi=\overline A_i(D)+\overline B_i(D)V.
\tag{11}
\]
全36个二行组合及其十五标签先全部形成，再按固定字典序扫描带标签gcd：
\[
g(D)=\sum_{i=0}^{14}\mu_i(D)R_i^\phi,\qquad
\sum_i\mu_i\overline B_i=0 .
\tag{12}
\]
即使某次gcd为1，仍全36扫描。字段中EB等某一原来源降次或为零都原样保留，不使用泛域的单头次数界。

## 8. 唯一整 \(K_\phi[D,V]\) 目标及固定有限算法

本次唯一字段目标是普通1，无支持幂搜索。

### 8.1 \(g=1\)

式(12)直接给全部十五来源的普通1乘子，仍须完成第9节真正模数回乘，才能称该字段闭合。

### 8.2 \(g=0\)

若有任意 \(\overline B_i\ne0\)，准确保该 \(\phi\) 的全部原重数，不更换目标。

若全部 \(\overline B_i=0\)，按固定原十五顺序对全部 \(\overline A_i\) 做gcd；仅其为1时返普通1。否则该字段完整保留。

### 8.3 \(g\) 非恒数

令 \(n=\deg_Dg\ge1\)。按固定全十五顺序作第二条带标签gcd：
\[
a_g g+\sum_i a_i\overline A_i=g_A.
\tag{13}
\]
即使提前成为1，仍扫描全部十五列，不逆某一未付的物理列头。

若 \(g_A\ne1\)，保该字段全部原重数。若 \(g_A=1\)，唯一预置后继是
\[
H=\sum_i a_i\overline B_i,\qquad
H^n=Q g+R,\qquad \deg_D R<\deg_Dg .
\tag{14}
\]
指数固定为 \(\deg_Dg\)，不增加指数、不搜索支持或其它目标。若 \(R\ne0\)，保该字段。

若 \(R=0\)，由(12)(13)真正得到
\[
\sum_i(a_i+a_g\mu_i)R_i^\phi=1+HV .
\]
令
\[
G(V)=\sum_{j=0}^{n-1}(-HV)^j .
\]
则以下是完整普通恒等式，不需要V逆或任何D根：
\[
\begin{aligned}
1
&=(1+HV)G(V)+(-1)^n H^n V^n\\
&=\sum_i
\left[(a_i+a_g\mu_i)G(V)+(-1)^n QV^n\mu_i\right]R_i^\phi .
\end{aligned}
\tag{15}
\]
源码实际回乘全部V系数，确认常数为1、全部高V系数为0。

这个有限几何和保整个可能非约化的 \(K_\phi[D]/(g)\)，不把g变成平方自由部分。所有V0与全部D纤维仍在准确环中。

## 9. 必须实际返回原十五源和模数的普通身份

字段内1仅是中间返回。将式(15)或8.1/8.2的每个字段系数提升为c次数小于degφ的准确有理多项式代表，形成
\[
L_i(c,D,V)\in\mathbb Q[c,D,V].
\]
然后实际构造和精确相除
\[
B_\phi=
\frac{1-\sum_iL_i(A_i+B_iV)}{\phi(c)}.
\]
必须真正返回
\[
\boxed{\sum_{i=0}^{14}L_i(A_i+B_iV)+B_\phi\phi=1.}
\tag{16}
\]
任何字段运算的分母误差都包含在这个实际模数cofactor中，不以域内gcd成功替代它。

原actualDEN继续逐条返回，故真实原十五标签乘子为 \(L_i d_i\)：
\[
\boxed{\sum_{i=0}^{14}(L_i d_i)R_i+B_\phi\phi=1.}
\tag{17}
\]
全部十五原标签、零乘子和实际DEN都保留。本次没有额外未知c清分母单位。

只有式(16)(17)实际返回之后，才进入原重数提升并标该单因子已付。

## 10. 每个原重数、全部闭因子和原必要C43的完整拼合

若原重数为m，置 \(Z=B_\phi\phi\)。用固定有限和
\[
G_m=\sum_{j=0}^{m-1}Z^j
\]
和(16)得
\[
\boxed{\sum_i(L_iG_m)(A_i+B_iV)+B_\phi^m\phi^m=1.}
\tag{18}
\]
不删重数，不取根，不把仅模φ身份称整 \(\phi^m\) 闭合。

为避免重复展开巨大乘子，(18)以及全部后继使用完整有限普通算术DAG。每个叶是内存中已准确形成的有理多项式，记录其profile；DAG保所有加、乘、幂、十五标签、模数cofactor与来源证明规则，非随机验证或仅数值checksum。

累计身份设为
\[
\sum_i A_i^{\rm acc}(A_i+B_iV)+B^{\rm acc}F_{\rm closed}=1.
\]
新厚度身份的普通乘子为 \(L_i^{\rm thick}\)、cofactor \(B^{\rm thick}\)、模数 \(\phi^m\)。固定拼合为
\[
\begin{aligned}
A_i^{\rm next}&=A_i^{\rm acc}
+B^{\rm acc}F_{\rm closed}L_i^{\rm thick},\\
B^{\rm next}&=B^{\rm acc}B^{\rm thick},\\
F_{\rm next}&=F_{\rm closed}\phi^m .
\end{aligned}
\tag{19}
\]
每个成功字段都要先返回base，再返回m厚度，最后返回这个全累计身份；资源尾中未完成者不标闭。

最终全部因子按真实状态形成
\[
C_{43}=\kappa_0F_{\rm closed}F_{\rm open}
\]
并实际全积乘回。将累计式与旧(1)普通合成：
\[
\boxed{
\sum_i
\left[
K_{\rm old}\kappa_0F_{\rm open}A_i^{\rm acc}
+B^{\rm acc}O_i
\right](A_i+B_iV)
=K_{\rm old}\kappa_0F_{\rm open}.}
\tag{20}
\]
末端逐标签再乘真实 \(d_i\)，返回原十五源。

最终目标原封保留字面
\(K_{\rm old}\kappa_0F_{\rm open}\)；
不将已付 \(K_{\rm old}\) 膨胀成某个S0大幂，不增加其它清分母因子。

## 11. 原K平方厚度和准确结论边界

若所有字段均完成普通base/原重数/全积，\(F_{\rm open}=1\)，式(20)的目标是已付单位，故先得精确 \(p=K=0\) 普通1。

令 \(\mathcal J=I_{3+2}+(p)\)。此前完整恢复误差把它写为
\[
1=J_0+KT,\qquad J_0\in\mathcal J.
\]
只能再用已刊 \(K^2\in\mathcal J\) 的原身份：
\[
1=J_0(1+KT)+K^2T^2 .
\tag{21}
\]
这才给整个p0普通排除。程序即使全成，也不称一般3+2或普通ISP已完成。

若有未闭字段，保其全部原重数形成 \(F_{\rm open}\)，则只付精确K0的必要 \(F_{\rm open}\)。由
\(F_{\rm open}=J_1+KB\)
与K²，至多付整个p0上的必要 \(F_{\rm open}^2\)，不称其空。

原P0/E0/N0/P1/E1三角恢复、原κ/η/u尺度、自由二次扩张下降和各普通误差均引用已刊完整身份，不添加任何未付除头。

## 12. 固定资源和输出

新唯一调用预算：

- 内120秒；
- 地址空间1GiB；
- 外135秒；
- 首个计时调用后立即固定绝对DEADLINE，再导入flint；
- 旧成功必要输入构造、全部原源、一次完整QQfactor、所有整域、所有actualDEN/modulus返回、原重数及全积均包含在此同一预算；
- 没有预生成数学输入的额外运行。

输出只含有界metadata、profiles、来源数量、完整有限DAG节点/规则，不输出全部多项式系数。固定关键记录包括：

1. 同一新预算中的旧C43实际输入与三个准确profile；
2. 完整QQ分解、全积和全部原重数；
3. 每域全部十五原NUM两列/actualDEN及45个普通模数返回；
4. 每域全部36二行、固定36扫描与十五标签；
5. 必要时固定十五A列gcd与指数deg g的H有限几何测试；
6. 真正字段普通1；
7. 全QQ[c,D,V]普通模数cofactor和原actualDEN返回；
8. 原m厚度与完整累计DAG；
9. 所有闭/未闭因子的完整乘回和式(20)的原十五标签；
10. FINAL准确区分全精确K0闭或剩余必要覆盖。

实现、断言、资源、时间异常必须保真实最后checkpoint、退出信息和输出hash；未返回的base、厚度或累计链不冒称完成。不会自动重启调用。若后继需修复或提出新目标，准确保历史次数与范围。

## 13. 当前静态交付状态

本source/input数学0执行。源码已完整静态编写，通用精确字段与有限DAG例程只作文本复用；旧数学入口没有调用。根端完整读后统一登记唯一FIRST。本代理不自行运行。

这次新增输入是整个C43的全部原常数域/原重数以及九线性V完整相容性，独立于先前仅必要纯c投影。它不是旧资源尾的算法替换，也不是将旧成功结果重新作为待验证目标。
