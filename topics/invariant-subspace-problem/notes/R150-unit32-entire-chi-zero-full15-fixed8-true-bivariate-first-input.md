# R150 新 FIRST 输入：整个 chi 零面的十五原来源与真实二变量普通纯 x 覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

状态：本文件与配套源码均只做静态文本准备；数学程序执行 0 次。
不执行 import、AST、pilot、符号预检、预先因式分解或预算外输入生成。
根端全文读取并登记后，只进行一次新的固定目标调用。

## 1. 固定文件、字节和本次范围

配套源码：

**R150-unit32-entire-chi-zero-full15-fixed8-true-bivariate-first.py**

同 stem 输入：

**R150-unit32-entire-chi-zero-full15-fixed8-true-bivariate-first-input.md**

源码 Git blob：

**48394a1ae8f25d873349c4f74cbd46edab287a5c**

源码 **35343B / 1009 行**，SHA256：

**e2ecce8a6d8ec7da6f377b16cb651d7f6964fa03a5d4b6b2da2a0aa33ef94fa3**

该源码已 create_blob 后 fetch 回相同全文。
上述字节不含外层执行包装；包装不能改写源码或数学输入。

本次是原全单位 rankH5、长度分拆 3+2 的整个
\[
\chi=0
\]
面上的新目标。
它从完整原物理五行构造所有十五个 P/N/mean 来源，
在真实二变量 \(\mathbb Q[x,A]\) 中保实际分子、实际分母，
然后才转到 \(\mathbb Q(x)[A]\) 做固定八源带标签 Euclid。

唯一目标是
\[
S(x,A)^{\deg_A g},
\]
其中 g 是固定全部八源分子在 \(\mathbb Q(x)[A]\) 中的首一 gcd，
S 的字面定义见第 6 节。
不预先猜测这个目标可除，也不以某一泛域秩代替普通回乘。

本次不调用任何旧程序入口；
不重建旧 C51、C65、C58 的字段尾、冻结尾或旧消元目标。
4039 的整个 Gamma 零面已作为完整原普通证明发布，
本次只把它作为一个已付的原支持来源。

## 2. 已有原证明和已发布单位

必要纯恢复：

[整个 chi 零面的无 Gamma 逆两参数原恢复](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-two-parameter-original-recovery-without-gamma-inverse.md)

该纯稿 blob：

**d29dad3d866120dfbb033d60fbc3ea2cef4f9570**

**10661B / 439 行**，SHA256：

**d4c88ee7719890b9990501a35fb08c44fff9a24f8fc0e8e8a43c56da4b402f47**

完整原模型、原尺度和十五来源依：

[一般 p 可逆完整二阶 jet 与十来源](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)

最终 blob：

**55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**

全部单位必须按各自原范围使用：

1. 原 p、A、c 的普通单位，来自既刊一般 3+2 原图。
2. 整个 t 零面由 4016 普通排除，主提交
   **f536a43c491339ceac2a9937316ec3ff723776b0**。
   因此 t 是原单位，原 Delta 乘 t 来源使 Delta 属原理想。
3. 4020 整个 \(v=p,\Delta=0\) 排除，主提交
   **4b37f43d82e1de6630665d757e7fd70fa6f9461f**。
   结合上一条，v-p 在整个当前原图为单位。
4. [整个 J0 与 chi 同零面的真实 PB/EB 常数伴随排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-chi-zero-true-PB-EB-ten-constant-adjugate-exclusion.md)，
   blob **a554c15f70f1025d21072ab808dda7547ffdfb48**，
   给准确普通覆盖
   \[
   1\in(I_{\rm original},J_0,\chi).
   \]
   因而仅在本次整个 chi 零面支付 J0。
5. 4039 整个 Gamma 零面的原普通排除已正式发布，
   主提交 **821ece727463710d5e505d901b23e6546c34bd92**。
   它由完整 C58 全字段实际返回及原误差合成。
   对应数学调用为 run **46410834561** /
   job **141821000888** / attempt 1；
   完整实际 metadata blob
   **1c47e39b07f752d042dd44a33d023acd32a5e523**。
   本次不执行或复测它，只引用其已经成立的原 Gamma 单位。

新增的 chi 零面与 x 零面纯排除不属于本次输入，
也不添加 x 到本次支持或纯 x 剥除表。
同样，3x-2、1-x、3x-1、D-1、任何 A 首项以及未知纯 x 因子均不自动付款。

## 3. 固定原参数和两条准确差

先在原坐标中记
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b,\quad f=2P_0,
\]
\[
J_0=c(1-x)-A,\quad
K=(1-x)D-F+A,\quad
\Gamma=2p(3x-1)-A,
\]
\[
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),
\]
\[
\Delta=pAL_o-(2px-A)H_o,\qquad \chi=-H_o/(pA).
\]

P0 的完整恢复为
\[
\begin{aligned}
p_*&=xc^2-2(3x-2)A,\\
v_*&=2x^2c-2(3x-1)A,\\
b_*&=2x^2(3-4x)+6cA,\qquad a_*=1-b_*.
\end{aligned}
\]
取商前准确有
\[
p-p_*=f,\quad v-v_*=f,\quad b-b_*=-2f,\quad a-a_*=2f.
\]
此外
\[
L:=v-p=xc-2A
\]
没有 f 误差。

先保持真原 p，定义
\[
K_\chi=p/2-pxc/A,
\]
\[
D_\chi=-\frac{Ac(p-3x)+2pxc^2+6A^2x}{2AJ_0}.
\]
则准确普通差为
\[
K-K_\chi=-p\chi,
\]
\[
2pAJ_0(D-D_\chi)=\Delta-pA\Gamma\chi.
\]
这两式先于 P0 代入成立。
它们不反 Gamma，不假设任一新的 x 首项非零。

源码随后取 p=p*、v=v*、b=b*、a=a*，
并把 K、D 设置为上述 Kchi、Dchi。
所有这些量均为真实 x、A 两变量有理函数，
A 是第二个自由参数，绝非一个已选择的代数根。

## 4. 完整偶恢复、奇恢复与 P2 平方关系

源码使用固定恢复：
\[
F=(1-x)D-K+A,\qquad h=D-a,
\]
\[
e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\qquad
M=2F-ax-bD-e,\qquad
s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\]

原 E0 符号固定为
\[
E_0/2=2xF-xp-(b+v)D-A-e.
\]
若以同一原其它坐标定义 e0、k0，
则真差是
\[
e-e_0=-E_0/2,\qquad k-k_0=4N_0-cE_0.
\]
不采用已经更正的相反 E0 号。

令
\[
U=\ell-xw,\quad S_1=r-vw,\quad t=U/c,\quad
\epsilon=S_1-2At.
\]
完整原差：
\[
\epsilon=\frac{fw-\frac23P_1}{c},
\]
\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA}.
\]
因此本次低源商中
\[
w=0,\quad q=(c-2A)t,\quad r=2At,\quad \ell=ct.
\]
这没有删去 T1，也没有删去 T1 的平方。

设
\[
\mathcal E=AZ_G+(A-c/2)W+pAD-3xp^2,\quad C_V=c(v-p).
\]
原 P2 的完整式为
\[
P_2/3=\mathcal E+C_Vt^2-ct\epsilon
+\frac23wP_1+\frac12f(h-w^2).
\]
所以定义
\[
V_\chi=-\mathcal E/C_V.
\]
C_V 仅由旧 c、v-p 单位支付。
取商前的 P0、P1、N1、E0、N0、Delta、chi 恢复误差全部保留，
由上述有限差商回到原理想。
模型中 t 平方关系不来自选择某一个平方根。

## 5. 真二变量分式与物理分母账

物理层使用真正
\[
{\rm BRat}:\quad \mathbb Q(x,A)
\]
的约分分子、分母，
底层是 lex 次序的 fmpq_mpoly，变量严格为 x、A。

物理分母唯一允许的支持：
\[
\boxed{S_{\rm phys}=cA\,p_*\,J_0\,L.}
\]

每一个恢复量、每个原行的两个 Quad 系数、
全部十五原值的两个 Quad 系数和十五个实际分母，
都以实际二变量多项式核对：
反复取它与 Sphys 的 gcd 并作 exact 除法，
最后留下非零有理常数；
全部 gcd 因子乘回原分母。

这项检查不是把 A 看作域元素后只查纯 x 分母。
例如 p*、J0、L 都是实际二变量因子，
其任意 A 首项不因此成为单位。

BRat 中规范化只除非零有理数系数；
后续泛域 \(\mathbb Q(x)[A]\) 的首一除法另行处理，
不能倒流改成物理单位。

所有实际分母均先返回完整 profile：
两个变量次数、总次数、项数、完整规范稀疏内容 SHA256。
不输出完整高阶系数列表。

## 6. 固定字面支持 S 与两项新增支持的准确来源

设源码约分后
\[
V_\chi=N_V/D_V,
\]
其中 NV、DV 是真实二变量多项式，DV 已由第 5 节支付。
固定
\[
\boxed{S=S_{\rm phys}\,\Gamma_*\,N_V,}
\]
\[
\Gamma_*=2p_*(3x-1)-A
=c^2\bigl(2x(3x-1)-9A\bigr).
\]

Gamma* 的付款仅使用已经发布的 4039：
原 Gamma 与模型 Gamma* 之差是 P0 来源的有限多项式倍数。
它不作为模型形成期间的分母。

NV 的付款仅使用原 t 单位和真实 P2：
在整个已恢复低源商中
\[
N_V=D_Vt^2.
\]
取商前保留第 4 节 P2 误差及全部恢复差。
DV、t 均有原单位来源，故 NV 在该原商为单位。
源码形成 Vchi、Quad 或十五原来源时不反 NV。

没有对 Gamma*、NV 做因式分解，也不从它们的泛域首项支付其它因子。
源码仅将其完整实际多项式乘入字面 S。
未知零纤维全部保留到普通恒等式中。

## 7. 整个自由二次代数和原五行

先在整个
\[
\mathbb Q[x,A,S_{\rm phys}^{-1}][t]/(t^2-V_\chi)
\]
中形成物理来源。
Quad 始终保存唯一 1、t 两系数，不取根、不取迹平均、
不倒任何 Quad 范数，也不将 V=0 纤维删去。

原活动代数是
\[
\mathbb Q[\varepsilon]/(\varepsilon^3)
\times\mathbb Q[\delta]/(\delta^2).
\]
五坐标按
\[
(z_0,z_1,z_2;y_0,y_1)
\]
排列，乘法完整保所有 nilpotent 项。
真实迹：
\[
\tau Z=az_0+z_2+by_0+y_1.
\]

固定原五行：
\[
T_0=(0,0,p;1,v),
\]
\[
T_1=(0,-2p,(c-2A)t;0,2At),
\]
\[
T_2=(p,(c-2A)t,s;h,j),
\]
\[
T_B=(1,0,h;0,0),\qquad
T_{B1}=(v,2At,j;0,k).
\]

原 D 作用：
\[
\mathcal DZ=
T_0(az_0+z_2)+T_2z_0+T_1z_1+
T_B(by_0+y_1)+T_{B1}y_0.
\]
源码实际形成 \(d_0=\mathcal D1\) 并返回
\[
d_0=(x,\ell,M;D,e),\qquad \tau d_0=2F.
\]

## 8. 完整 P/N/mean 与十五标签先成

全原函数：
\[
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
\]
\[
N(Z)=\frac12\tau((d_0-F)Z^2)-(\tau Z)\tau(d_0Z)
+F(\tau Z)^2+\frac14\tau(Z\mathcal DZ),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B1}
-2\mathcal Dd_0-2d_0^2+4Fd_0.
\]

P/N 分别沿完整原曲线
\[
T_0+\xi T_1+\xi^2T_2,\qquad T_B+\xi T_{B1}
\]
取所需系数。xi 只是原 jet 参数，不是 A 或 t。
N2 仍包括真实 \(B_N(T_0,T_2)+N(T_1)\)。

固定十五索引：

| 索引 | 来源 |
|---:|---|
| 0 | P0 |
| 1 | P1 |
| 2 | P2 |
| 3 | PB |
| 4 | PB1 |
| 5 | N0 |
| 6 | N1 |
| 7 | N2 |
| 8 | NB |
| 9 | NB1 |
| 10 | E0 |
| 11 | E1 |
| 12 | E2 |
| 13 | EB |
| 14 | EB1 |

全部十五个原 Quad 值先实际形成并报告 profile，
之后逐个返回奇 t 系数零及真分子分母。
七个恢复零源固定为索引
\[
[0,1,2,5,6,10,11].
\]
所有十五标签继续保留；零源的乘子不得从最终列表省略。

八个剩余源固定顺序：
\[
\boxed{[3,4,7,8,9,12,13,14]
=[P_B,P_{B1},N_2,N_B,N_{B1},E_2,E_B,E_{B1}].}
\]
不得在执行中换序、先挑两源或根据结果追加其它源。

记真正约分后的
\[
{\rm RAW}_i=n_i(x,A)/d_i(x,A).
\]
源码逐项返回
\[
d_i\,{\rm RAW}_i=n_i
\]
以及完整 Quad 等式。

## 9. 全部实际值返回后才进入 QQ(x)[A]

把全部十五 ni、di 和 S 精确转成
\[
\mathbb Q(x)[A].
\]
转换按 A 次数分组 x 多项式，并实际转回检查。
物理层保存的二变量 ni、di 不被替换成泛域规范化余式。

固定八源逐一做带十五标签的 gcd：
\[
g_j=\sum_{i=0}^{14}a_{j,i}(x,A)n_i.
\]
每一步完整普通组合在 \(\mathbb Q(x)[A]\) 返回。
若已经得到 gcd=1，剩余固定来源仍依次扫描并实际除回；
不能提前停止而声称扫描完成。

泛域 Euclid 可以除非零纯 x 多项式作为系数域运算，
但这些纯 x 因子不是已付原单位。
最终必须第 11 节实际清算，保住每个未知 x 零纤维。

若全部八源为零，按固定规则报告未决；
不以此宣称存在原配置或原图排空。

## 10. 唯一目标及未返回时边界

最终非零首一 gcd 记 g。
在全部八源形成和扫描结束后，固定
\[
e=\deg_A g,\qquad T=S^e.
\]
只作一次完整普通除法
\[
T=qg+r.
\]

若 r 非零，报告全部实际来源、八步标签、g、e 和真实余式 profile，
保持原图未决。
不增加幂、不换支持、不挑字段、不改源顺序、不改目标。

若 r=0，则
\[
\sum_{i=0}^{14}(q\,a_i)n_i=S^e
\]
在 \(\mathbb Q(x)[A]\) 中实际返回。
g 为常数时 e=0，目标就是 1。

本次不 factor g，不 factor 最后纯 x 因子，
也不启动任何常数域或其它目标。

## 11. 实际纯 x 清算与完整 RAW/Quad 回乘

对上述十五个最终 \(\mathbb Q(x)[A]\) 乘子的所有实际 x 分母，
取精确 LCM D(x)，保持它为实际非零多项式。
逐项乘回得到
\[
L_i(x,A)\in\mathbb Q[x,A].
\]

必须实际返回：
\[
\boxed{\sum_{i=0}^{14}L_i(x,A)n_i(x,A)
=D(x)S(x,A)^e.}
\]
然后逐项乘上原物理实际分母：
\[
\boxed{
\sum_{i=0}^{14}L_i(x,A)d_i(x,A){\rm RAW}_i
=D(x)S(x,A)^e.}
\]
最后在完整自由 Quad 中再次返回同一恒等式。
不能只返回泛域 gcd、清分母次数、数值余式或普通点集。

纯 x 支付剥除仅允许
\[
c=2x-1.
\]
通过逐次 gcd/exact 除法得到
\[
D(x)=K_c(x)\,C(x),
\]
其中 Kc 是非零有理常数乘 c 的幂，
并实际核回整个乘积。
其它未知 x 因子及它们的原重数完整保留。

由旧单位和第 6 节 S 付款，普通结论仅为
\[
C(x)\in(I_{\rm original},\chi)
\]
中的必要覆盖；若 C 非零常数，才排空整个 chi 零面。

特别，泛域引入的 x、3x-2 或任意 A 首项的 x 因子
都只能留在真实 D/C 中，不能隐含倒掉。
本次没有添加已另行纯证的 x 零面单位。

## 12. 模型到原图的普通误差和厚度

所有低源恢复都是第 3、4 节所示实际原差，
所以任何本次模型恒等式回填后仍有普通形式
\[
D S^e=\sum_i R_i\,F_i+
B_f f+B_\chi\chi+B_\Delta\Delta+
B_1P_1+B_NE_0+B_0N_0+B_{N1}N_1+B_2P_2,
\]
其中 Fi 是对应实际十五原来源，
各系数只有已经列明的真实物理单位分母。
上述符号不把不同来源误合成一个未经付款的新头。

逐层差商只用有限恒等式
\[
ab-a'b'=(a-a')b+a'(b-b'),
\]
\[
a^{-1}-(a')^{-1}=-(a-a')/(aa')
\]
和有限差幂公式，故保留全部 nilpotent 厚度。
不由 radical、单根或泛型稠密推出 ordinary 成员关系。

原 u/kappa/eta 规范化仍引用完整既刊 3+2 模型，
保原单位尺度。
原自由 rho 二次扩张与本次自由 t 二次扩张均保两个基系数；
普通常数可取 1 基系数下降，不从一条选定平方根外推。

本次模型仍是实际原图的必要来源模型，
不将任意 x、A 的代数解声明为原 Gram/曲线存在配置。
其它原物理条件始终保留在原问题中。

## 13. 静态文本复用的准确范围

以下只复用算术或完整原定义文本，不调用任何旧入口。

| 原 blob 与原行 | 新源码行 | 精确修改 |
|---|---:|---|
| 90eae73f81c42e6d44aae60e6c737d973e5f2cbb，102–167 | 99–164 | Rat→BRat、poly→bpoly、exact→bexact、ONE→BONE、ZERO→BZERO，其它类正文逐字一致 |
| 1ec2effdff563ae4b38207f34b6932251bf58d53，455–582 | 348–475 | 完整 Loc、五原行、D/P/N/E、十五源定义逐字一致 |
| 同一 1ec2effd…，84–150 | 556–622 | QQ(x) Rat 类逐字一致 |
| 同一 1ec2effd…，155–229 | 628–702 | KP→AP 和两处 K/A 描述文字；其余算术逐字一致 |

以上四段已在静态文本层逐字比较并确认。
该比较不 import、不 AST、不执行旧或新源。
旧 C65 只贡献第一段通用二变量分式类，
它的物理参数、因子、字段、旧目标、运行入口均未复用。
1ec2effd 的旧 Gamma 零面恢复和旧泛域 K 目标没有在本次调用。

其余全部是真 chi 零面两参数定义、支持账、
QQ(x)[A] 转换、固定八扫描和本次 ordinary 终端。

## 14. 一次新调用的资源与输出

固定内预算 **120 秒**，地址空间 **1 GiB**，外包装 **135 秒**。
从首次读取 time 后立即记 START 和 DEADLINE，
马上设余量闹钟，再设资源上限。
全部导入、定义、物理输入生成、约分、八扫描、普通回乘、
profile/hash 与结果输出均在同一预算内。

不在预算外生成本次分子、gcd、系数、支持幂或消元输入。
不通过旧调用把成功输入另跑一遍作为本次预处理。

输出只含 bounded profiles、来源/步数/普通返回计数和完整规范内容哈希；
不打印完整高阶系数 payload。
十五来源、十五实际 DEN、八扫描、固定目标和三个最终返回层
均有独立 checkpoint，可据真实返回定位边界。

失败时只登记真实已返回的阶段。
超时、内存或断言中止之后不声称尚未返回的普通恒等式。
如以后出现明确实现错误，保留真实历史并由根端明确修复及调用次数；
本输入不另增永久冻结或自设审批规则。

成功 exit0 有三种必须区分的数学状态：

1. 八源全零或固定目标余式非零：本次未决；
2. 完整 ordinary 终端成立但 C 非常数：新的整个 chi 面必要纯 x 覆盖；
3. 完整 ordinary 终端成立且 C 为非零常数：整个 chi 面 ordinary 排除。

本次任何状态都不自动关闭一般 3+2 或普通 ISP。
在根端实际输出返回之前，没有本次 gcd、目标可除性、
纯 x 因子、排空或执行成功结论。
