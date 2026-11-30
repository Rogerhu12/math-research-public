# NEW FIRST 数学输入：一般原3+2首一三次、完整45列Hermite与唯一实际长度幂目标

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

建议源码文件名：`r150-unit32-general-monic-cubic-full45-hermite-length-first.py`。  
建议本输入文件名：`r150-unit32-general-monic-cubic-full45-hermite-length-first-input.md`。

## 0. 不可变源码、状态与目标

完整源码 blob：

**77706152017bf10bbf897d751df86dfc968a713b**

字节数 **68479 B**，共 **1794 行**，SHA256：

**7e86a1651c75422f5fd2529ee65e785c512e02e90317f0461432b10ef6a6c8c8**

已 create_blob 后 fetch 全文逐字相等。静态准备时只做文本拼接、文本范围比较、行数/字节/hash 与计数器名字检查；没有执行 Python、import、AST、pilot、factor 或任何数学预运行。根端全文静审、登记后才统一首次执行。

本次新目标是**一般原全单位 rankH5 的整个3+2图**的指定完整十五来源，不是 J0、chi0、Gamma0 或旧任何单面，不是重放已成功覆盖或冻结字段尾。

固定过程为：

1. 完整自由二次代数内先形成全十五原 P/N/mean 值；
2. 用已刊真正首一 chi 三次，在旧单位分母 H 上作 $Z=H\chi$；
3. 同一 i 只用一个实际 $d_i$，形成全十五组、每组 $1,Z,Z^2$ 的 **45列**；
4. 只在 $\mathbb Q(x)[A]$ 作固定列 Hermite，保45原列标签；
5. 取实际有限长度 $\delta$，只尝试一次 $(S\bar V)^\delta$；
6. 成功时完整回乘全部十五原 NUM、真实 DEN、RAW、free Quad 和首一三次的原 multiplier；
7. 清全部实际新 $\mathbb Q(x)$ 分母，必要纯x只剥原 $c=2x-1$。

单次预算 **120秒 / 1GiB 地址空间 / 外层135秒**，包含全部 import、定义、实际分母、45列、Hermite、目标、回乘和输出。目标幂、顺序及算法不作第二选择。

## 1. 原文依据与既成范围

使用同一原图的以下纯来源：

- 原3+2规范化及真五行、十五源：
  blob **c8549ba463f751b48af46820099720e0000ec91a**，
  《原3+2规范化、完整五行和十五源》；本输入准确引用该 immutable blob，不猜未核的 canonical 路径。
- 原首一 chi 四次与完整低源误差：
  blob **be70c46a9b8fd33c477f21b1b55c1f5f0ddfc5a1**。
- 真 N2/EB 二次与非恒零必要曲线：
  blob **990238875ff86df59baa641591a4a706c03cd6bd**。
- 新首一三次、三条真二次、全恢复差与 $H_{\rm mean}$：
  blob **622039513400e6f72bcdce7779da3676eecdbf98**，
  17900 B，SHA256
  **ef9d739c38a3d065cc3e27640fb01eb7c17ebd3bf1b5580e88b2e2e18738a7d7**。
- 整个 J0 已普通排除，现 J 在一般图可付：
  blob **770b590bc511d281eaff5c02c521a2a398baa876**，
  主提交 **d64af0586e062446eb609f640d419fce2a64dc52**，
  [整J0的C57全域原重数普通排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-C57-all-fields-original-multiplicities-ordinary-exclusion.md)。
- 原 t 单位与 Delta 的普通来源：
  4016，主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**，
  [整零奇jet的C39全域原重数排除](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)。

当前一般图已经有原普通单位
$$
c,\ A,\ p,\ \Gamma,\ J,\ L=v-p,\ t.
$$
本次不迁移 J0、chi0、Gamma0 面专属的 $x,1-x,B,R_2,3x-2$ 等条件。特别**不把 x 当一般单位**。

本次也不使用 $H_{\rm norm}$ 与 $H_{\rm mean}$ 的独立性；
该独立性仍没有证明。满秩理由只需要已证的非恒零 $H_{\rm mean}$ 及其真实普通来源。

## 2. 同一原五行、trace和完整十五标签

原规范化乘法代数是
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R[\delta]/(\delta^2),\qquad
\tau=(a,0,1;\ b,1),\quad a+b=1.
$$
全部真行保持
$$
\begin{aligned}
T_0&=(p\epsilon^2;\ 1+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2;\ w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\ h+j\delta),\\
T_B&=(1+w\epsilon+h\epsilon^2;\ 0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\ k\delta).
\end{aligned}
$$
对 $Z=(z_0+z_1\epsilon+z_2\epsilon^2;\ y_0+y_1\delta)$，
$$
\mathsf DZ=T_0(az_0+z_2)+T_2z_0+T_1z_1
+T_B(by_0+y_1)+T_{B,1}y_0.
$$
$$
d=\mathsf D1=(x+\ell\epsilon+M\epsilon^2;\ D+e\delta),
\quad F=\tfrac12\tau d.
$$
完整原定义：
$$
\begin{aligned}
P(Z)&=\tfrac12\tau Z^3-\tfrac32(\tau Z)(\tau Z^2)+(\tau Z)^3,\\
N(Z)&=\tfrac12\tau[(d-F)Z^2]-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),\\
E&=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd.
\end{aligned}
$$
十五来源固定顺序：
$$
\begin{gathered}
P_0,P_1,P_2,P_B,P_{B,1},\\
N_0,N_1,N_2,N_B,N_{B,1},\\
E_0,E_1,E_2,E_B,E_{B,1}.
\end{gathered}
$$
A块按 $T_0+zT_1+z^2T_2$ 取前3个 P/N 系数，
B块按 $T_B+zT_{B,1}$ 取前2个 P/N 系数。
因此始终有
$$
N_2=B_N(T_0,T_2)+N(T_1).
$$
不得遗漏 $N(T_1)$，也不得将原 T1 单值替代整个二阶jet。

程序先从这些真实五行形成全部15个 Quad 值；
随后才核全部15个 t 奇系数为零、七个准确低源零值。
七零索引固定
$$
[0,1,2,5,6,10,11],
$$
其余八索引
$$
[3,4,7,8,9,12,13,14]
$$
仍全部保留，但本次不是八源单变元gcd，而是完整45列模块。

## 3. 一般 x、A、chi 的真实恢复及旧支持

$$
c=2x-1,\quad y=1-x,\quad g=3x-1,\quad J=cy-A,
$$
$$
\begin{aligned}
p&=xc^2-2(3x-2)A,\\
v&=2x^2c-2gA,\quad b=2x^2(3-4x)+6cA,\quad a=1-b,\\
L&=v-p=xc-2A,\quad
\Gamma=2pg-A=c^2(2xg-9A).
\end{aligned}
$$
固定旧支持是字面
$$
\boxed{S=cAp\Gamma JL.}
$$
不附加未知基参数因子。

由实际 Ho、Delta 的一般付款，
$$
K=p/2-pxc/A-p\chi,\qquad
D=-\frac{\mathscr C+\Gamma\chi}{2J},
$$
$$
\mathscr C=c(p-3x+2A+2pxc/A)+2A(1+x),
\quad F=yD-K+A.
$$
$$
\begin{aligned}
h&=D-a,&e&=2xF-xp-(b+v)D-A,\\
k&=-4A(F-p)-4(xp-A)D+2ce,& j&=e-av-k,\\
M&=2F-ax-bD-e,&s&=M-ap-bh-j.
\end{aligned}
$$
$$
W=j-vh,\quad Z_G=s-2ph,\quad
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,
$$
$$
V(\chi)=-\mathcal E/(cL).
$$
所有偶坐标及 V 对 chi 至多仿射。保整个
$$
t^2=V(\chi)
$$
自由二次代数，取
$$
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad\ell=(x\chi+c)t.
$$
没有取 t 根，也没有在物理形成时反演 V、其范数或其斜率。

原 P/N 至多是三个实际行因子的组合，完整 E 至多两个；
每个偶乘积最多引入一个 V，实际恢复每个偶行系数分母整除 AJ。
因此可以固定实际统一系数分母界
$$
D_{\rm phys}=cA^4J^4L,\qquad \deg_\chi F_i\le4.
$$
源码对全部15个 Quad 的两系数逐一准确返回这个整除，不只声称有上界。
若任一真实分母不整除该界，停止于该实际失败，不换支持或上界后假称同一次成功。

## 4. 指定首一三次及 H 的实际旧分母

按622039原稿指定同一归一，不另选因子。
记 $D=d_0+d_1\chi,e=e_0+e_1\chi,T_1=2vd_1+e_1$。
$$
\alpha_3=3d_1/(2c),\quad \beta_3=3T_1/(2c),
$$
$$
G_0=P_B-\alpha_3\chi E_B,\quad
G_1=P_{B,1}-\beta_3\chi E_B.
$$
$$
T_c=c(3x+1)-3A,\quad B_c=3A+cT_c,
$$
$$
\lambda_0=\frac{pJ+B_c(xc+A)}{6A^2pJ},
\quad\lambda_1=-\frac{cB_c}{6A^2pJ},
\quad\nu_0=-J^3/\Gamma^2,\quad\nu_1=J^2/(p\Gamma),
$$
$$
u_0=\lambda_0\nu_0-(p-A)\lambda_1\nu_1,\quad
u_1=\lambda_1\nu_1,
$$
$$
d_B=3(1-d_0+2d_1)u_0+
[v(3-2d_0)-e_0-4Ad_1+2T_1]u_1.
$$
准确首一三次为
$$
\mathcal M_3=2cu_0G_0+\frac{2c}{3}u_1G_1+d_BE_B.
$$
全原三个 multiplier 是
$$
T_3=2cu_0,\quad T_4=2cu_1/3,\quad
T_{13}=d_B-\chi(2cu_0\alpha_3+2cu_1\beta_3/3),
$$
其余十二标签 multiplier 为0。实际核
$$
\mathcal M_3=\sum_{i=0}^{14}T_iF_i,\quad
\deg_\chi\mathcal M_3=3,\quad[\mathcal M_3]_{\chi^3}=1.
$$
不反 $\chi+2$、V1、PB/PB1的任何头。

M3 系数分母的固定旧因子界可取
$$
H_{\rm bound}=A^5p^2\Gamma^2J^3L.
$$
来源是：PB/PB1 分母可取 $cA^3J^3L$，EB 分母可取 $A^2J^2L$；
u0/u1 的 J 因子及 (17) multiplier 的 c 因子明确相消。
程序对每个 M3 实际系数分母准确返回 Hbound 整除。

设实际规范系数分母最小公倍式为 H。
源码以 gcd 与准确除法形成它，并返回
$$
H_{\rm bound}=H Q_H^{\rm bound}.
$$
只这个 H 作变量尺度：
$$
Z=H\chi,\qquad \bar M(Z)=H^3\mathcal M_3(Z/H).
$$
$\bar M$ 在 $\mathbb Q[x,A,Z]$ 真正首一三次；全3个非首项的实际分母和反代
$\bar M(H\chi)=H^3\mathcal M_3(\chi)$
都必须返回。

## 5. 同一 i 的实际 di、Vbar 与 Mbar 普通来源

对全部 i=0,...,14，同一原式作
$$
\widehat F_i(Z)=F_i(Z/H).
$$
取其实际共同分母 $d_i$，规范取消由准确 gcd 完成：
$$
f_i(Z)=d_i\widehat F_i(Z)\in\mathbb Q[x,A,Z].
$$
每个 di 都必须准确整除固定字面
$$
D_{\rm phys}H^4.
$$
**同一 i 的三列不各自换分母**。这对后面的理想模闭性是必要的。

同时保原 $\chi$ 表达的真实 $\mathrm{NUM}_i/\mathrm{DEN}_i$。
反代时实际返回
$$
d_i=\mathrm{DEN}_i\,e_i
$$
的准确多项式除商，故所有原 NUM、DEN 和 RAW 都有普通回乘，不只在有理函数域中相等。

同一 V 作
$$
\bar V(Z)=d_V V(Z/H).
$$
其实际分母 dV 准确整除
$$
cAJLH.
$$
所以
$$
\bar V(H\chi)=d_V V(\chi)=d_Vt^2.
$$
此处仅由已刊原 t 单位和真实 P2 付 Vbar；不反它的系数或范数。

再由 M3 的完整 $T_i$：
$$
R_i(Z)=H^3T_i(Z/H)/d_i.
$$
它们的实际共同分母 $J_M$ 须准确整除
$$
J_{M,\rm bound}=A^3p^2\Gamma^2J\,d_3d_4d_{13}.
$$
源码形成 $B_i=J_MR_i\in\mathbb Q[x,A,Z]$，完整乘回
$$
\boxed{J_M\bar M=\sum_{i=0}^{14}B_if_i.}
$$
这也逐项回 $\widehat F_i$ 和原 RAW。
所有 H、di、dV、JM 都只是明确原 S 支持内的实际因子，没有未知 A 头付款。

## 6. 全45列及真正理想模

令 $K=\mathbb Q(x)$、
$$
B=K[A,Z]/(\bar M).
$$
B 对 $K[A]$ 自由秩3，固定基 $1,Z,Z^2$。

固定列顺序为源索引 i 外层0,...,14，幂 j 内层0,1,2：
$$
Z^j f_i=q_{ij}\bar M+r_{ij},\quad\deg_Zr_{ij}<3.
$$
全部45个实际 monic quotient/remainder 都先形成并核乘回；
完整保留七组零源。源码再把它们的3个基系数列成45列。

记 M 为这些列的 $K[A]$-模。它等于 B 中由全 $f_i$ 生成的理想：
每组保了0、1、2次幂，再乘 Z 后用同一个首一三次返回本组三列。
这不需要约化、非零 V、简单根或另外的矩阵头。

每列还带实际二元标签 $(i,j)$ 和 monic cofactor $q_{ij}$。
Hermite 的每个列运算都运输这45个标签，不能只求一个无来源的行空间基。

## 7. 满秩和实际长度的依据

已有非恒零的真实普通来源
$$
H_{\rm mean}=S^{14}\det\mathsf T\in\mathbb Q[x,A].
$$
它的三二次/adj 首行证明保完整十五原标签。
清有限个已付 S/H/di 分母后，有非零 $q(A)\in K[A]$ 属于 M。
故 M 在 $K(A)^3$ 中满秩3，$B/M$ 是有限维 K-代数。

本次不把旧模7点作为新执行门，不进行一次新的特化检查；
实际满秩和长度由本次固定45列 Hermite 返回。

列 Hermite 的算法固定如下：

1. 行0、1、2依次处理；
2. 在当前行的剩余列中，取第一个非零坐标作 pivot；
3. 必要时与该行位置交换，之后按当前列序全部扫描到44；
4. 对每个非零当前坐标作一次完整多项式 xgcd 二列变换；
5. 零坐标也记录已扫描；不提前放弃剩余原列；
6. 行末仅以 $\mathbb Q(x)$ 中的首项系数规范为首一。

二列变换必须返回
$$
sa+tb=g,\quad a=ga',\quad b=gb',
$$
$$
\det\begin{pmatrix}s&-b'\\t&a'\end{pmatrix}=1.
$$
只反 K 中非零系数，不反 A 多项式。
全部129个后续列扫描保持固定，原45列不会因一个局部gcd已为1被省略。

最后得到完整三角基 $H_0,H_1,H_2$，三首一对角 $g_0,g_1,g_2$。
另外42列准确为零。三基列分别用全部原45列标签实际乘回。
定义
$$
\boxed{\delta=\deg_Ag_0+\deg_Ag_1+\deg_Ag_2
=\dim_K(B/M).}
$$
这个数是整个有限模的原厚度长度，不是平方自由因子次数或几何点数。

## 8. 唯一长度幂目标的数学合法性

固定一个目标：
$$
\boxed{T=(S\bar V)^\delta.}
$$
$\delta=0$ 时取1。没有先尝试1，没有改幂，也不反 Norm V。

令 $C=B/M$，它是长度 $\delta$ 的交换 Artin K-代数。
对 $s=S\bar V$，
$$
C[s^{-1}]=0
\quad\Longleftrightarrow\quad
s\text{幂零}
\quad\Longleftrightarrow\quad
s^\delta=0.
$$
非零长度时可用 s 的乘法矩阵或链
$1,s,\ldots,s^{k-1}$
说明其幂零指数不超过 $\delta$；
零长度时整个环为零，目标1当然在原理想中。

所以这个固定目标在 generic K 图准确对应于全部十五来源及真实 S、V 单位上的局部化为空。它不是一个为试算成功率任意选的高次幂。

虽然 chi 在当前一般原图也已有独立付款，本次固定 S 不含 chi，目标也不加 chi。成功证书只用更小支持仍有效；反向的非成员只属于这个确切 S、V 局部化的必要商，不能记成新 chi 零面结论，也不能实现为原物理点。

源只做这一次成员检验。若目标未成员，只能说这一固定必要模型的该目标未返回；不宣称原固定几何图存在，也不换幂、算法、列序或支持。

## 9. 目标的完整 ordinary 幂余商 DAG

目标不被其三维余向量替代。源码采用固定二进幂，每次实际返回
$$
R_aR_b=q\bar M+R_{\rm new}.
$$
若前两个完整表达满足
$$
E_a-R_a=\bar M Q_a,\quad E_b-R_b=\bar M Q_b,
$$
就保留完整多项式节点
$$
E_{\rm new}=E_aE_b,\qquad
Q_{\rm new}=Q_aE_b+R_aQ_b+q.
$$
因此准确
$$
E_{\rm new}-R_{\rm new}=\bar M Q_{\rm new}.
$$
所有叶都是实返的 $\mathbb Q[x,A,Z]$ 多项式。运行内 EXPRESSION_VALUES 以节点 id 保存其完整 CP 值，不只保存 profile；内部节点引用真实叶，直到最后输出结束均保留。COLUMN_VALUES 同样保原列 CP、全部 AP 系数、QQ(x) scale/inverse 与实际向量。公开输出仍只给 profile/hash；
内部只有加法、乘法和非负整数幂，没有未知头逆。

到固定指数 $\delta$，保
$$
T=R_T+\bar M Q_T
$$
的全部有限 DAG。可能很大的 $Q_T$ 不需要展开，却不能省略。
元数据明确区分已展开的实际 base 和后继完整普通幂 DAG。

## 10. 唯一成员解与实际展开的15原 base

对 $R_T$ 的三基系数，按三角基顺序只做三个多项式准确除法。
任何一条余式非零立即结束这个唯一目标，保持当时完整来源和真实失败边界。

成功后实际取45列标签，形成
$$
R_T=\sum_i A_i f_i+Q_H\bar M.
$$
该式在 $\mathbb Q(x)[A,Z]$ **实际展开并完整乘回**，
其中
$$
A_i=\sum_{j=0}^2\alpha_{ij}Z^j,\quad
Q_H=-\sum_{i,j}\alpha_{ij}q_{ij}.
$$
再用真正 JM 来源：
$$
J_MR_T=\sum_i(J_MA_i+Q_HB_i)f_i.
$$
源码对这整个式子再次实际展开返回，不只比较三维余式。

所有新 multiplier 的分母此时只能是 $\mathbb Q(x)$ 的实际分母；
程序逐个检验没有 A 分母残留，再以真实 lcm $D_x(x)$ 清算：
$$
\boxed{D_xJ_MR_T=\sum_i L_if_i,\quad
L_i\in\mathbb Q[x,A,Z].}
$$
全部十五 Li、零标签、真实 di 和原 NUM/DEN 均保。

随后反代 $Z=H\chi$，用 $d_i/\mathrm{DEN}_i$ 的准确商，实际返回
$$
\sum_i L_i(H\chi)\frac{d_i}{\mathrm{DEN}_i}\,\mathrm{NUM}_i
=
\sum_i L_i(H\chi)d_i\,\mathrm{RAW}_i
=
D_xJ_MR_T(H\chi).
$$
同一式必须在完整原 free Quad 中返回奇系数0和偶恒等式。
Mbar 的真实原 multiplier 也独立回原
$$
\sum_i B_i(H\chi)d_i\,\mathrm{RAW}_i=J_MH^3\mathcal M_3.
$$

## 11. 完整目标原返回与必要纯x

由已经实返的 base、真实 Mbar 来源以及目标 DAG：
$$
\begin{aligned}
D_xJ_MT
&=D_xJ_MR_T+D_xJ_M\bar M Q_T\\
&=\sum_i\bigl(L_i+D_xQ_TB_i\bigr)f_i.
\end{aligned}
$$
这给全部十五个最终 ordinary multiplier 的有限 DAG，不冒称高次 Qt 已展开。

反代后完整字面原目标为
$$
\boxed{D_xJ_M(Sd_Vt^2)^\delta.}
$$
除 Dx 外所有因子都有上述真实原单位来源，所以 Dx 是必要纯x。

固定纯x剥除**只用 c=2x-1**：
$$
D_x=K_{\rm paid}\,C_x.
$$
逐次 gcd/准确除法回返 Kpaid 和 Cx 的乘积；
x 或其它未知纯x因子全保，不能因 generic Hermite 的首项曾反过而把它付成单位。
不分解 Cx，不进入新常数域，不选根。

只有 Cx 为非零常数，且全部 actual base、DAG、NUM/DEN/RAW/Quad 已返，
才能记该十五源一般原图 ordinary 排除。
若 Cx 非常数，只记完整必要纯x覆盖。
这些十五来源是完整原条件的必要部分；不把一个未排除参数点当成实际原K实现或普通不变子空间问题的解。

## 12. 全部低源误差、逐叶有限差商与原Gram下降

### 12.1 这一步的返回性质

程序实际展开核对的是本输入第2–5节的**恢复模型**十五个 NUM/DEN/RAW/Quad、
M3 的真实来源、Hermite、ordinary base 和完整幂 DAG。
它没有另运行一次未规范原 Gram 的所有高次误差展开。

回未规范原环不是一个数值旗标，而是下列**逐个指定、有限长度的普通运输规则**。
它们适用于这次实际形成的每个多项式叶及每个加、乘 DAG 节点。
完整低源身份来自
**622039513400e6f72bcdce7779da3676eecdbf98 的 (26)–(30)**，
以及
**be70c46a9b8fd33c477f21b1b55c1f5f0ddfc5a1 的 (8)–(17)、(39)–(40)**。
以下重列全部必要原误差，不以“模原理想相等”一句替代乘子。

### 12.2 原坐标与 Delta 的准确普通来源

本节未加星号表示取恢复商以前的原规范化坐标；星号表示本输入第3节的完整模型。
固定
$$
x=p+b+v,\quad A=x^2-b/2-v,\quad c=2x-1,\quad y=1-x,\quad g=3x-1,
$$
$$
U=\ell-xw,\quad S_o=r-vw,\quad t=U/c,\quad
K=yD-F+A,\quad H_o=pxc+A(K-p/2),\quad\chi=-H_o/(pA).
$$
因而 $K=p/2-pxc/A-p\chi$ 在取商前就是定义恒等式。
另
$$
L_o=c(2p-3x+2F)+2A(1+x-D),\qquad
\Delta=pAL_o-(2px-A)H_o.
$$
完整原 P0 与两奇来源是
$$
f=2P_0,\qquad
p-p^*=v-v^*=f,\quad b-b^*=-2f,\quad a-a^*=2f,
$$
$$
\varepsilon=S_o-2At=\frac{fw-\frac23P_1}{c},
$$
$$
\zeta=w-\chi t
=\frac{N_1-UE_0/2-2wN_0-(K-p/2)\varepsilon}{2pA}.
$$
原 E1 的全部误差为
$$
E_1=wE_0+\frac{2\Delta t}{pA}
+2(1+x-D)\varepsilon+2(2px-A)\zeta.
$$
因此原 t 单位给**指定普通 Delta 乘子**
$$
\Delta=\frac{pA}{2t}
\{E_1-wE_0-2(1+x-D)\varepsilon-2(2px-A)\zeta\}.
$$
$t^{-1}$ 是4016已刊原单位，绝非本次新增首项逆。
把 $\varepsilon,\zeta$ 的上两式代回，右边是原十五标签的明确有限组合。

### 12.3 全部低偶坐标和 P2 的精确差

记 $\delta Z=Z-Z^*$。真正 E0/N0 来源先给
$$
\bar e=2xF-xp-(b+v)D-A,\qquad
\bar k=-4A(F-p)-4(xp-A)D+2c\bar e,
$$
$$
e-\bar e=-E_0/2,\qquad k-\bar k=4N_0-cE_0.
$$
完整星号恢复不是只取这两个横线值；它同时包含 P0 和 Delta。
各层准确差为
$$
\begin{aligned}
\delta p&=\delta v=f,\quad\delta b=-2f,\quad\delta a=2f,\\
\delta K&=(1/2-xc/A-\chi)f,\\
\delta D&=\frac{\Delta}{2pAJ}
-\frac{f}{2J}\{c(1+2xc/A)+2g\chi\},\\
\delta F&=y\delta D-\delta K,\qquad
\delta h=\delta D-2f,\\
\delta e&=-E_0/2+2x\delta F-xf-(b+v)\delta D+D^*f,\\
\delta k&=4N_0-4A(\delta F-f)-4(xp-A)\delta D
-4xD^*f+2c\delta e,\\
\delta j&=\delta e-\delta k-f(a+2v^*),\\
\delta M&=2\delta F-2xf-b\delta D+2D^*f-\delta e,\\
\delta s&=\delta M-f(a+2p^*)-b\delta h+2h^*f-\delta j,\\
\delta W&=\delta j-v\delta h-h^*f,\qquad
\delta Z_G=\delta s-2p\delta h-2h^*f.
\end{aligned}
$$
这里 $\delta D$ 分母 p 是原 p；其余 star 值均按同一个第3节恢复定义。
没有反一个未知 chi 或 A 头。

奇坐标的完整差也逐个给出：
$$
\begin{aligned}
w-w^*&=\zeta,\\
q-q^*&=f\chi t+p\zeta-\varepsilon,\\
r-r^*&=f\chi t+v\zeta+\varepsilon,\\
\ell-\ell^*&=x\zeta.
\end{aligned}
$$
它们只用真定义
$q=pw+U-S_o,\ r=vw+S_o,\ \ell=xw+U,\ U=ct$。
特别没有丢去 $f\zeta$：上式中的 p、v 保留原值。

P2 的完整偶差为
$$
\delta\mathcal E
=A\delta Z_G+(A-c/2)\delta W
+Ap\,\delta D+AD^*f-3xf(p+p^*).
$$
真二阶 P 源准确返回
$$
cL(t^2-V^*)=
P_2/3+ct\varepsilon-2wP_1/3
-f(h-w^2)/2-\delta\mathcal E.
$$
记该右边除已付 cL 为 $\Omega_V$；
则 $t^2-V^*=\Omega_V$ 是指定的原标签组合。
以上全部原误差沿固定先后顺序代回，只用有限加、乘和已付单位的逆。

### 12.4 逐多项式叶、逐 DAG 节点的完整 ordinary 返回算子

令每个基础原坐标差已写成
$$
X_i-X_i^*=\sum_{\nu=0}^{14}r_{i\nu}\,\mathcal F_\nu,
$$
其中 $\mathcal F_\nu$ 是**未取恢复商的**原十五标签。
上两小节明确给出全部 $r_{i\nu}$ 的有限递归式；
$f,\varepsilon,\zeta,\Delta$ 都按其明确原乘子代回。
不是新增方程。

对任意实际多项式叶
$P=\sum_\alpha a_\alpha\prod_iX_i^{\alpha_i}$，
定义有限差商
$$
\mathcal D_iP=
\sum_\alpha a_\alpha
\left(\prod_{j<i}X_j^{\alpha_j}\right)
\left(\sum_{r=0}^{\alpha_i-1}
 X_i^{\alpha_i-1-r}(X_i^*)^r\right)
\left(\prod_{j>i}(X_j^*)^{\alpha_j}\right),
$$
空和为0。字面恒等式为
$$
P(X)-P(X^*)=\sum_i\mathcal D_iP\,(X_i-X_i^*).
$$
因此该叶的全部十五 ordinary 乘子是
$\sum_i\mathcal D_iP\,r_{i\nu}$。
它不需要任何新头逆，也不要求坐标环约化。

DAG 内部不展开高次多项式，而运输这些标签：
$$
\begin{aligned}
\delta(U+V)&=\delta U+\delta V,\\
\delta(UV)&=U\,\delta V+V^*\,\delta U,\\
\delta(U^m)&=(U-U^*)\sum_{j=0}^{m-1}U^{m-1-j}(U^*)^j .
\end{aligned}
$$
原有理函数如暂保分母，只能是本输入已付原单位，并用
$$
\delta(U^{-1})=-\frac{\delta U}{UU^*}.
$$
也可以先以实际所有分母清成多项式，再只用前面三个无除法规则；
这是程序 final ordinary DAG 的做法。
星号单位有真实来源：若 $U^*-U\in I$ 且
$1=UV+\sum a_\nu\mathcal F_\nu$ 已付，
则
$$
1=U^*V+\sum a_\nu\mathcal F_\nu-(U^*-U)V
$$
给同一原图的明确单位证书，不能把一般未知差因子当单位。

当前自由二次关系的返回也按有限公式保厚度：
$$
t^{2m}-(V^*)^m
=(t^2-V^*)\sum_{j=0}^{m-1}t^{2(m-1-j)}(V^*)^j,
$$
奇幂再乘 t。代入上节 $\Omega_V$ 即回原 P2 等标签；
不是选择 $V^*$ 的一个平方根。

原源 $\mathcal F_\nu$ 与程序恢复值 $F_\nu^*$ 的差
用同一五行/trace/Dop 的**完整多项式**按上述算子返回。
所以若这次实际取得
$$
\mathcal T^*=\sum_\nu Q_\nu^*F_\nu^*
$$
（$Q_\nu^*$ 可为完整有限多项式 DAG），
那么对各 $Q_\nu$、$F_\nu$、$\mathcal T$ 应用上面的叶和乘法规则，
就得到未取商原环的完整普通恒等式
$$
\mathcal T=\sum_\nu \widetilde Q_\nu\mathcal F_\nu .
$$
每个 $\widetilde Q_\nu$ 是已指定的有限表达，不是只给一个存在断言。
所用实际多项式叶来自运行内的 **EXPRESSION_VALUES** 和
**COLUMN_VALUES**；其完整 CP/AP 值被保留至进程结束，
输出只给绑定这些值的 profile/hash。没有以 hash 自身代替多项式叶。

尤其对 $J_M\bar M=\sum B_if_i$、实际展开 base、每个
$T=R_T+\bar M Q_T$ 的幂节点和最终15源目标，使用同一规则逐个回原。
程序元数据准确区分：
**恢复模型的实际展开返回**与**本节证明的未规范原 Gram 普通运输**。
本次没有声称程序另外展开过所有未规范高次乘子。

### 12.5 清原单位与原 rho 扩张下降

最终普通目标除 $D_x$ 外的因子仅为已付
$J_M,S,d_V,t$ 的幂。用原单位证书可以消去全部这些因子：
若 $1=UV+e,\ e\in I$，则对任意 $m\ge1$，
$$
1=(UV)^m+e\sum_{j=0}^{m-1}(UV)^j.
$$
因此 $U^mT\in I$ 直接给
$$
T=V^m(U^mT)+eT\sum_{j=0}^{m-1}(UV)^j\in I.
$$
所有幂都有限，原 nilpotent 厚度完整保留。
同理可消去实际清分母及已付 c 因子；
不能消去任何未付的纯 x 因子。

最后返回未规范的真实原 Gram。
原 trace 为 $(a,0,\kappa;\ b,\eta)$，$\kappa,\eta,u$ 已付单位。
只用真正自由扩张
$$
\mathscr R[u^{-1},\rho]/(\rho^2-\kappa),
\qquad\text{完整模基 }1,\rho,\qquad\rho^{-1}=\rho/\kappa.
$$
这是规范化用的 rho，和当前 $1,t$ 二次基不同。
真实变换是
$$
G=u^{-1}\operatorname{diag}(1,\rho,\rho^2,1,\eta)^{\mathsf T}
G_{\rm old}
\operatorname{diag}(1,\rho,\rho^2,1,\eta),
$$
$$
\begin{gathered}
p=\kappa p_{\rm old}/u,\quad v=\eta v_{\rm old}/u,\quad
w=\rho w_{\rm old}/u,\quad q=\rho^3q_{\rm old}/u,\quad
r=\rho\eta r_{\rm old}/u,\\
s=\rho^4s_{\rm old}/u,\quad h=\kappa h_{\rm old}/u,\quad
j=\kappa\eta j_{\rm old}/u,\quad k=\eta^2k_{\rm old}/u .
\end{gathered}
$$
各 A 块第 i 阶 P/N 和 mean 缩放分别为
$\rho^i/u^3,\rho^i/u^2$，B 块相应
$\eta^i/u^3,\eta^i/u^2$。
全部尺度都是已付原单位。

对取得的普通 identity，先按以上字面变换及单位证书代回，
用 $\rho^2=\kappa$ 化为 $Q_0+\rho Q_1$，保两个系数。
若目标为1，
$$
1=\sum_\nu(a_\nu+\rho b_\nu)\mathcal F_{\nu,\rm old}
$$
的常数系数就给
$$
1=\sum_\nu a_\nu\mathcal F_{\nu,\rm old}.
$$
若目标是必要 $C_x$，注意
$x=\kappa p_{\rm old}/u+b+\eta v_{\rm old}/u$ 不含 rho，
同样取常数系数返回；再按原 u 证书清分母。
不选择 rho 的一个平方根，也不传到某个约化分量。

所有原 Gram 位置条件、I4覆盖及其它尚未使用的原条件保持；
十五来源仅为完整原条件的必要子系统。这个下降没有把该必要系统的剩余点
自动实现为原物理图。

## 13. 精确静态复用范围

只读取成功源码
**755084002d7cde8baa12e652c74f4507baec361c** 的文本，
不调用、导入或执行它的旧 chi0/C54 入口。

- 旧 **110–176** 的 BRat 类，原字节复用；
- 旧 **639–714** 的 AP 类，用于新 CP 时只改 AP→CP、Rat→BRat及两条描述/错误字符串；
- 旧 **359–486** 的 Loc 与完整原五行/P/N/mean来源块，原字节复用；其系数类型由本次新 Quad 提供，原一般图值不是旧chi0值；
- 旧 **567–634** 的 Rat 类，原字节复用；
- 旧 **639–714** 的 AP 类在 Hermite 系数环中原字节复用；
- 旧相邻的纯转换函数、准确多项式除法、xgcd只静态复用；
- 新一般模型、首一3、全部H/di/dV/JM、45列、完整Hermite标签、唯一长度目标、所有原回乘和DAG均为本次新文本。

没有复制旧数学入口、旧目标循环、旧factor/field尾，
没有旧 timer-disarm 或预算外输入生成。
本次只有一个 START、DEADLINE 和持续有效的120秒闹钟。

首次执行前的静态修订历史也完整保留：

- 未执行草稿源 abfcb5cc8fb900ff12d457e468186a1f06341749：65874 B / 1747行；
- 本次最终源 77706152017bf10bbf897d751df86dfc968a713b：68479 B / 1794行；
- 数学参数、目标、Hermite顺序、δ规则、唯一成员检验、资源完全相同；
- 修订只增加完整运行内多项式/列系数保留表及 id 完整性断言，
  并把“恢复模型实际返回”与“原 Gram 形式差商运输”分清；
- 输入旧草稿 db6d074897347e6e0cd3fe20ca7d45d1184acdbf 保历史，
  本次统一 dollar 数学排版、完整第12节及准确源指纹；
- 所有上述版本数学执行均为0。不是一次失败后的改算法或加预算。

## 14. 固定返回边界与资源

成功需要按顺序完整返回：

- 全15真实 Quad 值和原15 NUM/DEN；
- 全15奇系数0和七低源0，完整保 $N(T_1)$；
- 首一3真实三个标签及H准确除法；
- 全15 di、dV、JM及它们的字面旧因子上界；
- 全45实际monic列与cofactor；
- 全固定Hermite操作、三基列的原45标签和实际长度；
- 唯一目标的完整普通幂余商DAG；
- 唯一三角成员检验；
- 实际展开15源base、全部新QQ(x)分母、原NUM/DEN/RAW/Quad；
- 完整普通目标DAG与纯x只c剥除。

若rank未返、资源中止、固定目标未成员、某真实分母/恒等式失败，
只保实际已完成阶段；不能声称后续目标或任何空性。
不换幂、列序、支持或算法，不另开一次预试或预算外复测。

输出只度数、项数、hash、计数、实际源标签和完整DAG元数据，
不打印巨型系数表。原 ordinary ISP 仍保持开放，除非另有完整原最终结论。
