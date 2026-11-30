# R150：整个 J0 零面上的 x 零面由非零奇 jet 的真实 PB/EB 五阶伴随普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯手证明，数学程序执行 0 次。

在原全单位 rankH5、长度分拆 3+2 图中，本文证明
\[
\boxed{1\in(I_{\rm original},J_0,x).}
\tag{1}
\]
所以 x 只在整个 J0 零面上成为普通单位。
这里使用完整 J0 两参数恢复中的非零奇比例，
不迁用此前 chi=x=0 的排除，不假设 chi=0，
也不修改已固定的整 C54 FIRST。

## 1. 原来源与完整普通恢复差

沿用：

- [整个 J0 边界的无 x 逆两参数原恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-two-parameter-original-recovery-monic-PB-cubic.md)，blob **653560e9ec8a8ad5de58227378e047949e311f86**，既刊4034；
- [一般 p 可逆完整二阶 jet 与十来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终 blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [Delta 两个原头的普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，blob **12ddb641d54b4d47450bb3ddd991435f0f6f1534**；
- 4016 原 t 单位及其 Delta 来源，主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**；
- 4020 原 v-p 单位，主提交 **4b37f43d82e1de6630665d757e7fd70fa6f9461f**。

记
\[
c=2x-1,\quad y=1-x,\quad g=3x-1,\quad
J_0=cy-A,\quad f=2P_0,
\]
\[
B=8x^2-11x+4,\quad R_2=24x^2-29x+9.
\]
原 P0/J0 的准确差为
\[
A-cy=-J_0,
\]
\[
p-cB=2(3x-2)J_0+f,
\]
\[
v-2c^3=2gJ_0+f,
\]
\[
b-(x-cB-2c^3)=-6cJ_0-2f.
\tag{2}
\]

在整个 J0 商中，c、y、B、R2、3x-2
都有既刊原单位来源。
特别没有先反 x。
令
\[
H_4=-112x^4+278x^3-263x^2+110x-17.
\]
4034 的准确 K 恢复是
\[
K_*=\frac{BH_4}{2yR_2},
\quad
\Delta=-c^3yR_2(K-K_*)
\quad\bmod(f,J_0).
\tag{3}
\]
取商前的全 Delta 式还保
\[
\Delta=-A\Gamma K+2pAJ_0D+\mathcal D_0,
\]
所以(3)没有在一般环中凭 \(J_0D=0\) 删去 D。
这里 D 始终是保留的参数。

## 2. 整个 J0=x=0 面的实际坐标

由(2)(3)，在
\[
R/(I_{\rm original},J_0,x)
\]
中准确有
\[
\boxed{
c=-1,\quad y=1,\quad B=4,\quad R_2=9,\quad
A=-1,\quad p=-4,\quad v=-2,\quad b=6,\quad a=-5,}
\tag{4}
\]
\[
\boxed{K=-34/9.}
\tag{5}
\]
所有这些特殊化仅是普通商中的等式。
旧支持在 x=0 上分别为非零有理数，
没有删除任何未付的参数零纤维。

真实奇比例是
\[
\chi=-\frac{2J_3}{yR_2},
\qquad J_3=4x^3-5x+2.
\]
因此本面
\[
\boxed{\chi=-4/9,\quad
w=-4t/9,\quad U=-t.}
\tag{6}
\]
它与 chi=0 面不同。
完整奇坐标仍有
\[
q=(p\chi+c-2A)t=\frac{25}{9}t,
\]
\[
r=(v\chi+2A)t=-\frac{10}{9}t,
\qquad \ell=(x\chi+c)t=-t.
\tag{7}
\]
没有把 w、T1 或 T1 的平方删掉。

原偶恢复给
\[
\boxed{
F=D+\frac{25}{9},\quad h=D+5,\quad
e=1-4D,\quad M=\frac{41}{9}.}
\tag{8}
\]
例如
\[
e=2xF-xp-(b+v)D-A=1-4D,
\]
\[
M=2F-ax-bD-e=\frac{41}{9}.
\]
原 E0 符号仍为
\[
E_0/2=2xF-xp-(b+v)D-A-e,
\]
所以其误差保持 \(e-e_*=-E_0/2\)，没有符号替换。

## 3. 真实平方坐标及两条 B 来源的比例

从4034的完整原 P2 恢复
\[
V=\frac{Q_3D+(5x-4)K-P_5}{3x-2},
\qquad V=t^2,
\]
其中
\[
Q_3=8x^3-3x^2-9x+5,
\]
\[
P_5=-192x^5+472x^4-420x^3+
\frac{305}{2}x^2-\frac{29}{2}x-\frac32,
\]
代(4)(5)准确得到
\[
\boxed{V=-\frac52D-\frac{299}{36}.}
\tag{9}
\]
原误差是 P2 除已付 \(3c^2(3x-2)\)，
并保 P0/P1/epsilon 和全部偶恢复差。

因此
\[
w^2=\frac{16}{81}V
=-\frac{40}{81}D-\frac{1196}{729},
\]
\[
wU=\frac49V=-\frac{10}{9}D-\frac{299}{81}.
\tag{10}
\]

真实完整 B 来源是
\[
P_B=(D-1)^3-\frac{3D-2}{2}b
+\frac32(1-D)w^2,
\]
\[
E_B/2=D(2F-x)-M-
\left(D^2-D+\frac a2\right)-\frac c2w^2-wU.
\tag{11}
\]
这里的 w 项不能删去。

代(4)(8)(10)，得到
\[
P_B=D^3-\frac{61}{27}D^2-\frac{1040}{243}D+\frac{617}{243},
\]
所以
\[
\boxed{
F_3:=243P_B
=243D^3-549D^2-1040D+617.}
\tag{12}
\]
另一式先合并为
\[
E_B/2=D^2+\frac{601}{81}D+\frac{1189}{1458},
\]
故
\[
\boxed{
E_2:=729E_B=1458D^2+10818D+1189.}
\tag{13}
\]
这两个比例都取自完整原式(11)，不是另造的自由节点。
来源只用了原 PB、EB；其余原条件仍保留。

## 4. 固定 mod 5 短除与五阶普通伴随

对固定整数多项式(12)(13)，纸面模5得
\[
\overline F_3=3D^3+D^2+2,\qquad
\overline E_2=3D^2+3D+4.
\]
实际次数仍分别是3、2。
准确短除：
\[
\boxed{
\overline F_3-(D+1)\overline E_2=3(D+1),}
\]
\[
\boxed{
\overline E_2-3D(D+1)=4.}
\tag{14}
\]
故两式在 \(\mathbb F_5[D]\) 中互素。

固定矩阵 M5 的列为
\[
[E_2,DE_2,D^2E_2,F_3,DF_3],
\]
行按 \(1,D,\ldots,D^4\) 升幂排列：
\[
M_5=
\begin{pmatrix}
1189&0&0&617&0\\
10818&1189&0&-1040&617\\
1458&10818&1189&-549&-1040\\
0&1458&10818&243&-549\\
0&0&1458&0&243
\end{pmatrix}.
\tag{15}
\]
由(14)和次数保持，M5 在模5下可逆，
所以
\[
\delta_5=\det M_5\in\mathbb Z\setminus\{0\}.
\]

取
\[
v_5=\operatorname{adj}(M_5)e_0.
\]
其前三、后两坐标分别定义整数多项式
\[
U_E(D),\quad U_F(D),
\qquad \deg U_E\le2,\quad \deg U_F\le1.
\]
于是完整普通恒等式为
\[
\boxed{U_EE_2+U_FF_3=\delta_5.}
\tag{16}
\]
没有数学程序求行列式、没有选D根或单个共轭，
也没有只以点集无解代替 ordinary 成员关系。

## 5. 原回填、全厚度及结论范围

由(12)(13)(16)，在原 \((I_{\rm original},J_0,x)\) 商中有
\[
\boxed{729U_EE_B+243U_FP_B=\delta_5.}
\tag{17}
\]

取商前，(2)(3)的原 f/J0/Delta 差，
E0/N0 的完整恢复差，P1/N1 的奇恢复差，
以及原 P2 的 V 差，
把(17)逐层提升为
\[
\delta_5=\sum_i B_iF_i+B_JJ_0+B_xx.
\]
Fi 全为原来源，分母只用原 c、y、B、R2、3x-2 等已经支付的单位。
特殊化到 x=0 的差，在这些实际分母清掉后，
是 x 的普通多项式倍数。
逆元差和有限差幂足以给全部普通乘子，不需要 radical。

非零有理常数 delta5 可除，遂得(1)。
所有 nilpotent 厚度保留。
原 rho 自由二次扩张以及 \(t^2=V\) 的自由二次扩张
均保两基坐标，最终常数取1系数下降；
没有将(9)换成一条选定平方根。

准确结论是：
\[
\boxed{x\text{ 在整个原 }J_0=0\text{ 面上为普通单位。}}
\]
本文不排空整个 J0 面，不把 x 付款迁移到一般图，
也不使用 chi=x=0 的另一条件证明。
整 C54 新 FIRST 的固定支持、全部因子及源字节保持不变。
