# R150：u0 分歧面全 E8 两行位置来源、次数完整分块及固定 h² 目标的唯一 FIRST 输入

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 0. 冻结身份、来源与执行状态

源码 stem：

`2026-11-30-three-neighbor-u-zero-ramification-E8-two-row-h-square-first-8542`

- source Git blob：`a489a55c36d0cb138cb80346a9b0e97c6d63ce30`；
- source UTF-8 字节：26,846；
- source 行数：781；
- source SHA256：`dd95619a6a9682a1c1228bf32780540c28d310a225e015217ea5abe62e6c4169`。

创建与取回文本已逐字匹配。**数学执行、数学库导入、AST/试跑均为0次。** 本输入随源码冻结，实际发布与唯一执行由 root 统一完成。

本次直接来源是已经发表的：

1. [完整物理六阶 jet 与 N 平移头单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)；
2. [二阶覆盖、真实分歧与完整 E8 位置](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
3. [四阶最高 jet 与两行原位置模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)，3982 最终发表 blob `c50469771a6b7aa1779fc2a477a2641d0de692a1`，main `4557a3b26d5e6c93597f3eaebe79134c66a3674e`。

这是新的固定 K、真实四阶最高 jet 与三个物理支撑点的联立来源。3971 的七源/98列目标只有56列已完整返回、其余尾冻结；本源码不导入、重建、调序或接续该目标。

## 1. 原图、预算及完整目标

范围保持三邻完整活动 K4、u=0、四个约化单位活动点和一个孤立零点，取准确零点分歧面

$$
I_{\rm ram}=(I_{\rm original},x_1).
$$

没有把该分歧条件施加到其它 R150 分拆。旧已付 n,d,R,z,m,γ,α 及 H*=b−dα，前稿在本条件面付 x2、自曲率、四阶极式头 H4；全部原支撑差、物理尺度仍保。

固定预算：

- Python 3.12 与 python-flint 0.9.0，由统一 runner 提供；
- 首个 time 导入后立即建立绝对120秒时钟；
- signal 在其余依赖导入前设定，flint 导入和全部定义/形成均计时；
- 地址空间1GiB，外层135秒；
- 不设阶段重置，不预试，不改变块次序、目标或预算。

完整固定目标只有以下一项：

> 先形成整 E8 上的完整两行及行列式；按行列式 ω²、ω、常数的次序，把整个 étale 常数代数穷尽拆为最高系数单位的块和行列式恒零块。每个非零块取实际首一 δ(ω)，次数0测1，次数1或2仅测字面旧单位 h(ω)² 属于 (δ)。恒零块及固定余式非零块完整保留。

不附加 η 模块、h 的其它幂、其它投影、其它未知范数或后见的新原条件。即使一个块未闭，其全部两行、全部 ω 根及重数、η=0 都保留。

## 2. 只用原固定 K 的普通矩阵形成

采用原矩阵

$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
$$

原 affine 零点为 ρ、非邻点 D 为 s，使用

$$
\bar v(t)=((1-t)^5,(1-t)^4(\rho-st),\ldots,(\rho-st)^5)^{\mathsf T}.
$$

令 V 为六个系数列组成的矩阵。源码在原多项式环 QQ[s,ρ,ω] 中，先形成 V 与逆分子的普通恒等式

$$
V V_N=V_N V=(\rho-s)^5 I,
$$

其中 V_N 的第 i 行是 (−s+t)^(5−i)(−ρ+t)^i 的系数。再形成

$$
\bar K=V^{\mathsf T}KV,\qquad
\bar K^{-1}=\frac{V_N K^{-1}V_N^{\mathsf T}}{(\rho-s)^{10}}.
$$

固定有理矩阵 K 的逆只除非零有理常数；后一个式子的实际分母只是已付支撑差的幂。源码逐坐标验证这些完整矩阵乘回，不在某个选定物理位置点检。

记

$$
\epsilon_D=\bar K_{15}-\omega\bar K_{05}
=-K(\bar\delta,u_D)/\gamma_D,\qquad
\bar\delta=\bar v_1-\omega\bar v_0 .
$$

在尚未取分歧商时，准确有

$$
F_\omega(t)=t\widetilde g_\omega(t)+\epsilon_Dt^5,
$$

$$
\widetilde g_\omega(t)=
\bar K_{11}
+(\bar K_{12}-\omega\bar K_{02})t
+(\bar K_{13}-\omega\bar K_{03})t^2
+h_\omega t^3,
$$

$$
h_\omega=\bar K_{14}-\omega\bar K_{04}.
$$

令 aj 是 tj \widetilde g 的六系数行。完整中间行是

$$
a_1=\bar K_{1,\bullet}-\omega\bar K_{0,\bullet}-\epsilon_D e_5^{\mathsf T}.
$$

源码不在未取商的原恒等式里删 εD，并实际返回该行与两末坐标的误差。a1 只在已保 D 误差商中冗余。

## 3. 两行、行列式及真实头单位

设

$$
v^{(4)}=\bar K^{-1}e_4,\quad v^{(5)}=\bar K^{-1}e_5,\quad
\mathcal M(\omega)=
\begin{pmatrix}
a_0v^{(4)}&a_0v^{(5)}\\
a_2v^{(4)}&a_2v^{(5)}
\end{pmatrix}
=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
$$

源码先在 QQ(s,ρ,ω) 形成全部四项及其实际分母。两原行是

$$
L_0=A+B\eta,\qquad L_2=C+D\eta.
$$

准确普通消 η 身份为

$$
\Delta=AD-BC=D L_0-B L_2.
$$

A,B,C,D 对 ω 至多一次，Δ 至多二次。不能据此预报其二次系数非零、某个常数域可闭，或整个分歧图空。

原三点支持给

$$
F_\omega(t)=h_\omega t(t-t_A)(t-t_B)(t-t_C)
\quad \pmod {I_{\rm ram}}.
$$

hω 是真实 D 支撑单重性、五点支撑差与已付中心比例的单位；不是未付多项式范数。tA,tB,tC 全有限、非零且两两差为单位，保全部三个根。η=H5/H4 可为零。ω 是 B(0)=1 后的真实系数，未遗漏 ω=∞ 的原图：该原坐标本来就是 affine 系数；η 的分母 H4 已付，η=0 明确保留。

## 4. 全 E8、ρ 恢复及支撑差的普通付款

固定全多项式

$$
E_8=5s^8+50s^7+153s^6-936s^5-2888s^4
+15936s^3-3392s^2-25472s+9600.
$$

源码用 E=E8/5 的首一版本。完整 E8 的 squarefree/原来源已经发表；此次不选 QQ 因子或嵌入。

写

$$
Q(s,T)=aT^3+bT^2+cT+d,
$$

$$
a=s+1,\quad b=-3s^2-3s-5,\quad
c=s^3-3s^2+22s,\quad d=s^3-5s^2,
$$

$$
\Delta_0=b^2-3ac,\quad \Lambda_0=9ad-bc,\quad
L=2\Delta_0,\quad N=\Lambda_0,\quad R_\rho=L\rho-N .
$$

旧普通恒等式是

$$
R_\rho=(3a\rho+b)Q_T(s,\rho)-9aQ(s,\rho).
$$

Δ0 已在整 E8 代数付为单位。源码完整 xgcd 返回

$$
u(s)L(s)+v(s)E(s)=1
$$

并得到唯一多项式代表 ρ0(s)。它保

$$
L\rho_0-N=E q_\rho,\qquad
L(\rho-\rho_0)=R_\rho-E q_\rho.
$$

没有把 ρ−ρ0 仅作为点集等式。

对 a0=0,2,−6，用

$$
E_8(s)=(s-a_0)Q_{a_0}(s)+E_8(a_0),
$$

$$
E_8(0)=9600,\quad E_8(2)=13888,\quad E_8(-6)=1673280
$$

支付 s、s−2、s+6。又

$$
Q(s,s)=-s^2(s-2)(s+6),
$$

$$
Q(s,s)-Q(s,\rho)
=(s-\rho)\bigl[a(s^2+s\rho+\rho^2)+b(s+\rho)+c\bigr].
$$

所以 s−ρ 在整 K8 中已有字面普通逆。该付款先于所有 Kbar 实际分母；没有仅凭某个 norm 非零外加局部化。

## 5. 每个 raw→K8 代表都显式保两个误差

这是本次源的关键返回边界。对每个原有理项 X=n/d 与其整 K8 多项式代表 f(s,ω)，源码不只比较 K8 中的零，而实际形成

$$
L^m(n-df)=R_\rho Q_R+E Q_E,
$$

即

$$
U(X-f)=R_\rho Q_R+E Q_E,\qquad U=L^m d.
\tag{A}
$$

m 是 n−df 的实际 ρ 次数。逐单项的普通差幂为

$$
L^m\rho^j-L^{m-j}N^j
=(L\rho-N)\sum_{r=0}^{j-1}L^{m-1-r}\rho^{j-1-r}N^r.
$$

先按此构成 QR，再把纯 s,ω 的剩余整除 E 得 QE，全部乘回验证。

程序对 A,B,C,D,h,Δ 以及字面 h_raw²、1 都形成(A)。U 的实际因子只来自 L 与 ρ−s，逐项付款。原 h_raw² 和其模 E8 代表没有被混同。

K8 中形成 Δ 的减法本身也保

$$
A_0D_0-B_0C_0-\Delta_0^{\rm rep}=E Q_\Delta
$$

的完整普通余商。下标 rep 不表示新增单位。

## 6. 固定完整次数分块与 CRT

设 Δrep=δ2(s)ω²+δ1(s)ω+δ0(s)，每个系数是次数小于8的 QQ[s] 多项式。

按固定顺序2、1、0处理，初始 qrem=E。每步取

$$
g=\gcd(q_{\rm rem},\delta_j),\qquad q_j=q_{\rm rem}/g.
$$

在 qj 块上 δj 为单位，所有更高系数整除 qj；在 g 块上该系数恒零，继续下一步。因为 E 为 squarefree，g 与 qj 互素。源码实际返回：

- gcd 的 QQ[s] Bézout；
- qrem=g qj 的普通乘回；
- g 与 qj 的互补 Bézout；
- 已消失较高系数的实际 qj 整除商；
- δj 在 QQ[s]/qj 中的普通逆及 qj 余商。

剩余块若三个系数都为零，标记恒零并完整保留。所有非平凡块的乘积准确等于 E；记录完整 CRT 的幂等元、互相正交与和为1的模 E 余商。未调用 irreducible factor，也未选择一个代数根。

每一块始终是完整 QQ[s]/qj，可能本身可约。首一 ω 除法在这个完整有限代数上合法，不假设它是域。

## 7. 唯一固定 h² 测试及全部未闭零面

每个实际次数 j≥0 的块，令 uj 是 δj 的普通逆，形成

$$
\delta(\omega)=u_j\Delta_{\rm rep}\pmod {q_j},
\qquad [\omega^j]\delta=1.
$$

程序完整保

$$
\delta-u_j\Delta_{\rm rep}=q_j B_j(s,\omega).
$$

固定目标：

- j=0：以目标1做一次首一除法；
- j=1或2：只以 HL²，即 h_raw² 的整 K8 代表之平方，做一次首一除法；
- Δ恒零：不尝试其它目标，整块保留。

若余式不零，保 qj、完整 δ、完整两行和 η=0。不是挑一个 ω 根，也没有丢 δ 的重根或任一 η 头零面。若余式为零，实际得到

$$
T_{\rm rep}=g_j(s,\omega)\Delta_{\rm rep}
                  +q_j B_j^{\rm term}(s,\omega).
\tag{B}
$$

其中 T 是1或字面 h_raw²。次数2是预先固定的真实厚度充分界：若次数至多2的 δ 的全部根只在单个一次头 h 的零面，它的全部幂零厚度整除 h²；但程序不以该点集判断代替实际普通除法。

## 8. 闭块末端必须回原两行及全部实际分母

令(A)对 T、Δ 的返回分别为

$$
U_T(T-T_{\rm rep})=R_\rho Q_{TR}+E Q_{TE},
$$

$$
U_\Delta(\Delta-\Delta_{\rm rep})
 =R_\rho Q_{\Delta R}+E Q_{\Delta E}.
$$

代(B)后：

$$
\begin{aligned}
U_TU_\Delta T
={}&U_TU_\Delta g_j\,\Delta
 +q_jU_TU_\Delta B_j^{\rm term}\\
&+R_\rho(U_\Delta Q_{TR}-U_Tg_jQ_{\Delta R})\\
&+E(U_\Delta Q_{TE}-U_Tg_jQ_{\Delta E}).
\end{aligned}
\tag{C}
$$

再代 Δ=D L0−B L2。先以 B,D 的实际分母正乘，得到普通 L0/L2 标签；随后再乘完整四项 A,B,C,D 的实际分母乘积

$$
D_{\rm rows}=d_A d_B d_C d_D.
$$

两原多项式行是

$$
F_0=D_{\rm rows}(A+B\eta),\quad
F_2=D_{\rm rows}(C+D\eta).
$$

每个成功块程序必须在原 QQ[s,ρ,ω] 中逐个返回 η 常数坐标及 η 一次坐标，得到

$$
T_j^{\rm lit}
=M_{j0}F_0+M_{j2}F_2+M_{jE}E+M_{jR}R_\rho+q_jM_{jq}.
\tag{D}
$$

Tjlit 是字面旧单位乘积乘1或 h_raw²，不是有限代数中任意一个代表。全部 M 为普通多项式。源码实际检查(D)的两个 η 坐标、所有分母乘回，才输出该块 closed。

## 9. 与真实原条件的普通组合，不能新增形式条件

(D)中的四个固定源全部有已发表的普通原来源，不能误称程序重新计算了旧十三个完整 P/N 值。这里的执行内容是新的四位置来源；下列逐项代入是它回到原 critical 理想的完整来源链。

对于 j=0,2，3982的准确式为

$$
H_4 L_j
=\sum_{i=A,B,C}a_ie_i t_i^{j-1}K(\bar\delta,u_i)
-\epsilon_D M_{j+4}
-\sum_{r=0}^3 H_r a_j\bar K^{-1}e_r .
\tag{E}
$$

其中

$$
M_k=\sum a_ie_i\gamma_i't_i^k,\qquad
K(\bar\delta,u_i)
=\frac{2\gamma m}{\gamma_w}(x_1+y_1+e_i\zeta_1),
$$

$$
\zeta_1=-F_{P,1}/(6z),\quad
2H_*y_1=F_{N,1}-2N_{01}x_1-2zU_{12}\zeta_1.
$$

因此(E)全部回到原 P/H 一次系数、原 x1 分歧源；不是对任意非原参数另加梯度。

H0..3 按同一最高式的完整有限配方

$$
\zeta+\frac dzx^2
=-\frac{F_P}{6z}-\frac{2nd}{3z}x^3
+\zeta^2\left(\frac12-dx+\frac{2nz}{3}\zeta\right)
+\frac4{3zR}\mathfrak r^3
$$

逐阶回到前四个真实最高系数及 x1，保持幂零误差。H4 的逆只在该条件商以

$$
H_4=\frac{2\gamma m\xi}{\gamma_w}
          \left(-\frac dzx_2^2\right),\qquad \xi=-zR/2
$$

付款。εD 是真实 D 行误差，绝不删掉。

Q(s,ρ)、QT(s,ρ) 的来源是同一个原 D 非邻值与同一中心 D 极化：

$$
Q(s,\rho)=-k(\rho,s)/(s-\rho)^2,
$$

$$
Q_T(s,\rho)=-\partial_\rho k(\rho,s)/(s-\rho)^2
                         -2k(\rho,s)/(s-\rho)^3.
$$

原帧中 ∂ρk 用 K(δbar,uD) 和 k 的实际线性式恢复，分母仅 ρ−s 和 γD。Rρ 由§4显示式回到这两个原值；E8 由前稿显示完整判别式组合回到它们，除 s² 已付。

把(E)代(D)后，先正乘 H4；所有余分母只来自已登记 n,d,R,z,m,γ,γw,H*、实际支撑差及 tA tB tC。对每个有限表达使用普通递归清分母：

- 变量/多项式为 (N,1)；
- 已付单位逆 u^-1 为 (1,u)；
- 和取 (N1D2+N2D1,D1D2)；
- 积取 (N1N2,D1D2)。

这给显示的有限乘加 DAG，最后正乘其实际 D，全部标签为原条件多项式；没有把某个仅在商中成立的等式直接当作未取商零。机器的精确验证范围是(D)和(A)–(C)；原(E)、低阶 jet、中心与判别式桥由已刊普通恒等式逐项组合，不冒称又执行了旧原模型。

## 10. 全局覆盖与原重数返回

各块 qj 两两互素、乘积 E，保持整 E8 全部位置；ω 的重复根始终由完整首一 δ 保留。

对每个 closed 块记(D)为

$$
T_j=q_jB_j+A_j,\qquad A_j\in(F_0,F_2,E,R_\rho).
$$

以固定块序作普通积展开：

$$
\prod_jT_j-\prod_j(q_jB_j)
=\sum_j A_j
  \left(\prod_{i<j}q_iB_i\right)
  \left(\prod_{i>j}T_i\right).
$$

令 Fc 为已闭块的 q 乘积，Fret=E/Fc。乘 Fret 后，第一乘积中的 Fc 与 Fret 合成 E，得到

$$
F_{\rm ret}\prod_jT_j
 \in(F_0,F_2,E,R_\rho).
\tag{F}
$$

源码保存这个完整、未展开的乘加 DAG，构造规则的叶子全是已逐坐标验证的(D)，以及实际 E=FcFret。只输出 DAG count/hash，不上传可再生巨大系数。

每个 Tj 都是原单位，因此(F)给准确 retained 常数覆盖。仅当没有 retained 块、Fret=1时，才宣称本命名分歧面普通理想1。若有任一未闭块，则结论只是(F)和所保完整两行；不会宣称该块为空、有限或一般三邻图已闭。

原 E8 为 squarefree 不表示整个原图 reduced；全部双切根、原 x1 闭面、δ 的所有重复因子、η 零面和其余原参数幂零均仍存在于上述普通等式中。

## 11. 输出、失败边界与后继

只输出：

- source/运行身份与固定预算；
- 完整原矩阵、两行、Δ、各实际分母及 ordinary bridge 的 degree/terms/SHA；
- 次数分块的 q profiles、互补与 CRT 次数；
- 每块固定目标余式/ordinary返回的 profiles；
- 最终 retained cover、普通乘积 DAG count/hash、完整已返范围。

不打印完整系数数组、矩阵 payload 或可再生证书，不将 stdout/大回执作为仓库产物。root 只保存代码、固定输入、实际小 metadata 与 run/hash；实际日志供完整只读审阅。

资源结束只报告真实返回的前缀；不得把未返块当作已经形成或排空。已知实现错误如确发生，按根 README12/3795如实登记错误及修复次数；不隐瞒失败、不给资源失败换序补时。当前没有任何数学执行或预报结果。
