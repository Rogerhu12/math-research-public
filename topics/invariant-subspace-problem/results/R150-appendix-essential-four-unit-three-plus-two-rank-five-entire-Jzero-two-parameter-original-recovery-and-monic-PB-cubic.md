# R150：整个 J0=0 边界的无 x 逆两参数原恢复与首一 PB 三次

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明，数学程序执行0次。本篇处理同一原全单位 rankH5、3+2 图的整个
\[
J_0=c(1-x)-A=0.
\]
用已付的两个原头覆盖，在本面支付Gamma；随后用真实Delta恢复K，而D全部保留。最终八个原来源都是x、D的实际有理函数，PB关于D为首一三次。本文没有运行FIRST，也没有排空整个J0面。

## 1. 原来源与准确付款范围

沿用：

- [一般p可逆完整P2/N2与十个V来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [Delta两个原头的普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，blob **12ddb641d54b4d47450bb3ddd991435f0f6f1534**，4001主提交 **08233ab66770d1515d7b0926bd5ed95e8db06b6e**；
- [整个t0的全部C39字段与原重数排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**；
- 4020整个 \(v=p,\Delta=0\) 的十五原来源普通排除，实际主提交 **4b37f43d82e1de6630665d757e7fd70fa6f9461f**。其唯一实际调用为run46400560268/job141785650229，普通证书SHA **78bbef5479938e145c20820b0b78ee20a331fad4bf834a9392b3716d067399ce**。

由4016，原t已付单位，真实Delta·t关系给
\(\Delta\in I_{\rm original}\)。
由4020的完整普通返回与这个Delta关系，原v−p已付单位。
本篇无需Gamma0后继FIRST的任何结果。

记
\[
c=2x-1,\quad
\Gamma=2p(3x-1)-A,\quad
f=2P_0.
\]
一般p、A、c是旧原单位。准确P0式为
\[
p-xc^2+2(3x-2)A=f.
\tag{1}
\]
原定义同时给
\[
v=xc+p-2A,\qquad b=x-p-v.
\tag{2}
\]

已刊完整普通覆盖是
\[
(\Gamma,J_0)=(1)
\quad\text{在准确Delta0原商中}.
\tag{3}
\]
因此只在本篇整个J0面上，Gamma才由(3)支付；不是先给一般Gamma单头付款。

## 2. 原P0/J0的全部有限差

置
\[
y=1-x,\quad g=3x-1,\quad
B=8x^2-11x+4,\quad
R_2=24x^2-29x+9.
\tag{4}
\]
J0的定义本身给
\[
A-cy=-J_0.
\]
由(1)–(2)，尚未取原商时就有
\[
\boxed{
p-cB=2(3x-2)J_0+f,}
\]
\[
\boxed{
v-2c^3=2gJ_0+f,}
\]
\[
\boxed{
b-\{x-cB-2c^3\}=-6cJ_0-2f.}
\tag{5}
\]
因此准确原商中
\[
\boxed{
A=cy,\quad p=cB,\quad v=2c^3,\quad
b=x-cB-2c^3,\quad a=1-b.}
\tag{6}
\]
也可写 \(b=-32x^3+54x^2-30x+6\)。

没有反x。相反，(6)以旧A/c支付y、以旧p/c支付B。
另外完整恒等式是
\[
\boxed{
\Gamma-c^2R_2=9c^2J_0+2gf.}
\tag{7}
\]
旧(3)在J0面支付Gamma，故(7)支付R2。
真实
\[
\boxed{v-p=c(3x-2)+2J_0}
\tag{8}
\]
又以已付v−p、c支付3x−2。

故本图目前全部所需的x支持仅为
\[
\boxed{c,\quad y,\quad B,\quad R_2,\quad 3x-2.}
\tag{9}
\]
x、g、D、D−1、χ和所有后续D头仍未反演。

## 3. 完整Delta恢复K，保原D系数误差

保
\[
K=(1-x)D-F+A,\qquad
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),\quad
\Delta=pAL_o-(2px-A)H_o.
\]
原完整分组是
\[
\boxed{\Delta=-A\Gamma K+2pAJ_0D+\mathcal D_0,}
\tag{10}
\]
\[
\mathcal D_0=pAc(2p-3x+2A)+2pA^2(1+x)
-(2px-A)(pxc-Ap/2).
\]
特别 \(2pAJ_0D\) 在取J0前必须保留。

在(6)准确恢复中，
\[
H_o=c\{yK+pg/2\},\qquad
L_o=c(2p-3xc-2K).
\tag{11}
\]
令
\[
H_4=-112x^4+278x^3-263x^2+110x-17.
\tag{12}
\]
直接把(11)代入真实Delta得到
\[
\boxed{
\Delta=-c^3yR_2
\left(K-\frac{BH_4}{2yR_2}\right).}
\tag{13}
\]
可用下列完整多项式等式核常数项：
\[
H_4
=2B(-7x^2+7x-2)-y(12x^2-9x+1).
\tag{14}
\]

因此
\[
\boxed{
K_*(x)=\frac{BH_4}{2yR_2},\qquad
K-K_*=-\frac{\Delta}{c^3yR_2}}
\tag{15}
\]
在准确f/J0商中成立。取商前，(10)与(5)–(7)的有限差把其余项普通返回f和J0。
没有由 \(J_0D=0\) 直接删D，也没有反D或取某一D值。

## 4. 真实奇jet比例不含D

原
\[
U=\ell-xw,\quad S=r-vw,\quad t=U/c,\qquad
\epsilon=S-2At=\frac{fw-\frac23P_1}{c}
\]
和完整N1给
\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA},
\qquad \chi=-H_o/(pA).
\tag{16}
\]
在(6)、(15)的准确恢复中，
\[
\chi=-K/p-g/(2y).
\]
令
\[
J_3=4x^3-5x+2.
\]
完整系数身份
\[
H_4+cgR_2=4cJ_3
\]
遂给
\[
\boxed{\chi=-\frac{2J_3}{yR_2}.}
\tag{17}
\]
χ对D为常数，并未付单位。

真实四个奇坐标仍是
\[
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad\ell=(x\chi+c)t.
\tag{18}
\]
t未被取一个数值，q、r、w及T1²全部保留。

## 5. 原偶坐标与P2的完整仿射V恢复

保持实际公式
\[
F=yD-K+A,\quad h=D-a,
\]
\[
e=2xF-xp-(b+v)D-A,\quad
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\quad M=2F-ax-bD-e,\quad
s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\tag{19}
\]
完整E0/N0误差保
\(e-e_*=-E_0/2\)、\(k-k_*=4N_0-cE_0\)。

原P2在低源恢复中为
\[
\frac{P_2}{3}
=\mathcal E+c(v-p)V,\qquad
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,\quad V=t^2.
\tag{20}
\]
本图 \(c(v-p)=c^2(3x-2)\) 已在(9)付款。

为把所有剩余D纤维显示出来，令
\[
Q_3=8x^3-3x^2-9x+5,
\]
\[
P_5=
-192x^5+472x^4-420x^3
+\frac{305}{2}x^2-\frac{29}{2}x-\frac32.
\tag{21}
\]
(19)逐系数给
\[
\boxed{
\frac{\mathcal E}{c^2}
=-Q_3D-(5x-4)K+P_5.}
\tag{22}
\]
一个不依赖已展开P5的等价定义是
\[
\begin{aligned}
P_5={}&y^2(5-6x)
+\frac{4x-3}{2}(cy-xB)\\
&+yB(5x-2)-3xB^2.
\end{aligned}
\tag{23}
\]
展开(23)正是(21)。

所以同一真实P2恢复
\[
\boxed{
V_*(x,D)=
\frac{Q_3D+(5x-4)K_*(x)-P_5}{3x-2},}
\]
\[
\boxed{
V-V_*=\frac{P_2}{3c^2(3x-2)}.}
\tag{24}
\]
取商前另保原P2的
\(2wP_1+\frac32f(h-w^2)\)、epsilon和(19)偶恢复误差。

Q3、5x−4等实际系数未被反演。即使Q3为零，(24)仍完整保留该x纤维，不转成只在D头非零处的模型。

## 6. 整个自由二次模型与八个真来源

真正的系数环取
\[
R_J=\mathbb Q\left[x,\frac1{cyBR_2(3x-2)}\right][D],
\qquad
\mathcal B_J=R_J[t]/(t^2-V_*).
\tag{25}
\]
基1,t自由，保V*=0的全部幂零厚度。虽然原完整理想中t已付单位，这里先不删此纤维；后继若需要支持，只能凭原普通t单位付款。

原五行
\[
T_0=(p\epsilon^2;1+v\delta),\quad
T_1=(-2p\epsilon+q\epsilon^2;w+r\delta),
\]
\[
T_2=(p+q\epsilon+s\epsilon^2;h+j\delta),\quad
T_B=(1+w\epsilon+h\epsilon^2;0),
\]
\[
T_{B,1}=(v+r\epsilon+j\epsilon^2;k\delta)
\]
及原迹 \((a,0,1;b,1)\)、Frobenius算子、P/N/mean全部保留。N2仍是
\[
B_N(T_0,T_2)+N(T_1).
\]

七个真实恢复零源为
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1].
\]
剩余八源的固定原次序为
\[
\boxed{[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].}
\tag{26}
\]
它们均为真实x、D有理函数，其实际分母只由(9)支付。没有用任意抽象Gram替代原K的位置关系。

## 7. 首一PB三次及其余来源的次数

完整PB是
\[
P_B=(D-1)^3-\frac{3D-2}{2}b
+\frac32(1-D)w^2.
\tag{27}
\]
由(17)，χ只依x；由(24)，V*对D至多一次。因此
\[
\boxed{
P_B=(D-1)^3-\frac{3D-2}{2}b
+\frac32(1-D)\chi(x)^2V_*(x,D)}
\tag{28}
\]
对D为**首一三次**。其三次头就是1，不需要再支付未知首项。

各偶Gram坐标至多一次D，各奇坐标的t系数只依x。P/N在Gram上至多三次，mean至多二次；每对t只产生一个仿射D的V*。故全部P/N的D次数至多3，全部mean至多2。

对于N2，更明确地使用完整原式可得
\[
N_2=N_{2,0}+V\widehat R_N+\frac{c}{pA}V\Delta,
\]
\[
N_{2,0}
=(K+p)W+p[(x^2-A)h-xM]+3p^2(x-F)-3p^3/2,
\]
\[
\widehat R_N
=A(K+2A-3p/2)\chi+c^2(x-F)+2Acx-4A^2.
\tag{29}
\]
这是从原完整平方系数，用
\(Ap\chi=-H_o\) 和 \(L_o+(2px-A)\chi=\Delta/(pA)\)
得到的准确普通关系。这里K和χ均不含D，所以N2,0与Rhat都至多一次D；V*也至多一次D，故
\[
\boxed{\deg_D N_2\le2.}
\tag{30}
\]
末Delta误差由真实Delta·t来源乘 \(ct/(pA)\) 返回。

这些次数界来自原完整公式，并未事前截断来源或仅保最高系数。

## 8. 普通回填与范围

从原环到模型的差只使用：

1. (5)的完整P0/J0恢复；
2. (10)保D项的真实Delta与(15)；
3. (16)的P1/N1和E0/N0误差；
4. (20)–(24)的P2实际平方恢复。

逐变量有限差幂把任何恢复后的原来源乘子回到这些原标签；所有分母都在(9)有真实单位来源。原u/κ/η及 \(\rho^2=\kappa\) 仍按已刊自由二次模型保两个基系数并取常数系数下降，不选分量、不删nil。

本文完成的是整个J0面的两参数普通恢复、首一PB三次及全八来源的低次界。它保持x=0、χ=0、D=0、D−1=0和全部尚未支付的头零纤维。整个J0面、一般3+2及普通ISP尚未由本篇排空；本文没有启动新的数学程序。
