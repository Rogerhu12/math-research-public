# R150：全单位3+2曲率可逆图的整个零奇jet面——两个普通单位、双参数原恢复与完整子式覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇承接整个曲率零面已普通排除的同一3+2图，在完整 \(t=0\) 条件面上把十五个指定原来源恢复为两个参数及七个剩余真值。这里给两个可回填的普通单位和真实子式覆盖；没有排空这个条件面，没有把未知单头或x付款，也没有对新模型进行FIRST或预试。

## 1. 同一原图及准确t0的含义

依赖：

- [整个曲率零面全C43普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，正文blob **978ae17addf57872faba01f964a00651e176065d**；
- [曲率可逆图完整二阶jet与十行平方坐标来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，原稿blob **df38fa4e968232f2288f7c228f9ae4804643abf2**；
- [七参数原恢复与三条奇jet线性身份](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，发表copy **c8549ba463f751b48af46820099720e0000ec91a**。

同一规范化的trace、原Gram为
\[
\tau=(a,0,1;\ b,1),\qquad a+b=1,
\]
\[
G=
\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{1}
\]
\(p,A,c\) 及原 \(u,\kappa,\eta\) 均已在此原商中付款，其中
\[
x=p+b+v,\qquad A=x^2-b/2-v,\qquad c=2x-1.
\tag{2}
\]
\(x,a,b,v,D,F\) 等仍不预设非零。

前稿保原P0/E0/N0/P1/N1误差后，令
\[
U=\ell-xw,\quad S=r-vw,\quad U=ct,\quad S=2At,
\]
并由真实N1恢复 \(w=\chi t\)，分母只含 \(2pA\)。所以准确 \(t=0\) 面严格给
\[
\boxed{q=r=w=\ell=0.}
\tag{3}
\]
反向在同一源商中，(3)给 \(U=0\)，而c单位给t0。因此本篇处理整个这一条件面；它不同于仅把某一个奇条目删掉。

所有下面的等式先在准确 \((P_0,E_0,N_0,P_1,N_1,E_1,t)\) 原商及其明确恢复中书写。§7给取商前的普通回填。

## 2. t0的完整原有限代数与来源

有限代数为 \(\epsilon^3=\delta^2=0\) 的两块直积。在(3)上五行是
\[
\begin{aligned}
T_0&=(p\epsilon^2;\ 1+v\delta),&
T_1&=(-2p\epsilon;\ 0),\\
T_2&=(p+s\epsilon^2;\ h+j\delta),&
T_B&=(1+h\epsilon^2;\ 0),\\
T_{B,1}&=(v+j\epsilon^2;\ k\delta).
\end{aligned}
\tag{4}
\]
特别 \(T_1\ne0\)，因为p为单位；其平方项不能从原P2、N2或mean删除。

令 \(d=\mathsf D1=(x,0,M;\ D,e)\)， \(F=\tau d/2\)。原算子仍为
\[
\mathsf DZ=T_0(aZ_0+Z_2)+T_2Z_0+T_1Z_1
+T_B(bY_0+Y_1)+T_{B,1}Y_0.
\tag{5}
\]
原P/N/mean完全保持
\[
P(Z)=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,
\]
\[
N(Z)=\tfrac12\tau[(d-F)Z^2]-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd.
\tag{6}
\]
指定十五来源依序为
\[
P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},
E_0,E_1,E_2,E_B,E_{B,1},
\tag{7}
\]
其中 \(N_2=B_N(T_0,T_2)+N(T_1)\)。

直接由E0、N0的已刊普通恢复，
\[
\begin{gathered}
C=xp-A,\qquad
e=2xF-xp-(b+v)D-A,\\
k=-4A(F-p)-4CD+2ce,\qquad
a=1-b,\quad h=D-a,\\
j=e-av-k,\quad M=2F-ax-bD-e,\quad
s=M-ap-bh-j .
\end{gathered}
\tag{8}
\]
此时仍可把 \(x,b,v,D,F\) 作为多项式变量，并令
\(p=x-b-v,A=x^2-b/2-v\)。这样下面的单位证书在使用P0之前就保明确的普通误差。

## 3. 原PB支付3D−2，保其全部厚度

因 \(T_B=(1+h\epsilon^2;0)\)，原trace为
\[
\tau T_B=D,\qquad \tau T_B^2=2D-a,\qquad
\tau T_B^3=3D-2a.
\]
故
\[
2P_B=2D^3-6D^2+3(a+1)D-2a
=2(D-1)^3-(3D-2)b .
\tag{9}
\]
令 \(g_D=3D-2\)。直接多项式除法给完整身份
\[
\boxed{
2=g_D\{27a+2g_D^2-6g_D-21\}-54P_B.}
\tag{10}
\]
所以 \(g_D\) 在整个t0原商中普通可逆，无须选点或丢掉幂零厚度。由(9)，准确恢复为
\[
\widehat b=\frac{2(D-1)^3}{g_D},\qquad
\boxed{b-\widehat b=-\frac{2P_B}{g_D}.}
\tag{11}
\]
该付款只用于当前t0图，不直接外推到一般t图。

## 4. 用原P0/PB/NB普通支付T=x+D−1

定义
\[
T=x+D-1,\qquad
Z=D^2-D+a/2.
\tag{12}
\]
原P0是
\[
2P_0=2x^3-b(3x-1)-3cv.
\]
与(9)相加，不取任何新商便有
\[
\boxed{
2(P_0+P_B)=T H_T-3cv,\qquad
H_T=2T^2-6xT+6x^2-3b.}
\tag{13}
\]

### 4.1 原NB的完整来源

由(4)–(6)，
\[
\begin{aligned}
\tau[(d-F)T_B^2]&=(x-F)(2D-a)+M,\\
\tau(dT_B)&=xD+M,\\
\tau(T_B\mathsf DT_B)&=2pD+s.
\end{aligned}
\]
所以真实原式准确为
\[
\boxed{
N_B=(F-x)Z+(1/2-D)M+pD/2+s/4.}
\tag{14}
\]
最后两项保 \(\tau(T_B\mathsf DT_B)/4\)，没有删去原矩阵项。

把(8)代入(14)，以下是完整多项式恒等式：
\[
\boxed{4N_B=2A+v B_v+T B_T,}
\tag{15}
\]
其中
\[
B_v=4F-8x^2+6x-2-4p,
\]
\[
B_T=4(T-1)F+2x+4v(3x-1)-4(x+v)T .
\tag{16}
\]
可按F及T逐项核对：F系数是
\(4\{v+T(T-1)\}\)；T0的常数是
\(2A+v(-8x^2+6x-2-4p)\)；余下T一次及二次项分别为
\(2x+4v(3x-1)\)、\(-4(x+v)\)。
这些来自完整(8)、(14)，不需要P0或某个根。

### 4.2 完整普通单位组合

将(13)乘 \(B_v\)，与3c倍的(15)合并，得到
\[
\boxed{
6cA=
12cN_B+2(P_0+P_B)B_v
-T\{H_TB_v+3cB_T\}.}
\tag{17}
\]
因为原c、A已经付款，(17)普通地支付T在整个t0原商中为单位。它同时给准确T逆，不以“T0点集无解”作替代。

尤其T0时(13)先付v0，(15)随后给 \(N_B=A/2\)，与A单位矛盾；(17)是这一短链保全部厚度的单条普通原身份。

## 5. 整个t0的双参数恢复及所有分母

在整个已付t0图，选 \(x,D\) 为两个参数。依次定义
\[
\begin{gathered}
c=2x-1,\quad g_D=3D-2,\quad T=x+D-1,\\
b=\frac{2(D-1)^3}{g_D},\quad a=1-b,\\
v=\frac{2x^3-b(3x-1)}{3c},\quad
p=x-b-v,\quad A=x^2-b/2-v.
\end{gathered}
\tag{18}
\]
这里 \(g_D,T\) 由(10)、(17)付款；c、p、A是本图已有原单位。没有反演x、x−1、D、a、b、v或v−p。

原mean的B块常数直接为
\[
E_B/2=D(2F-x)-M-Z.
\]
使用(8)，精确改写为
\[
\boxed{
E_B/2=
2TF-D^2-(x+v-1)D-A-xp+ac/2.}
\tag{19}
\]
因此定义
\[
\widehat F=
\frac{D^2+(x+v-1)D+A+xp-ac/2}{2T},
\qquad
\boxed{F-\widehat F=\frac{E_B}{4T}.}
\tag{20}
\]
再用(8)恢复e、k、h、j、M、s，连同(3)填回真实Gram(1)及(4)–(7)。

公式自身只除非零有理数和 \(c\,g_D\,T\)。原p、A的单位保在同一物理局部化，不通过强行删去某个(x,D)根来实现。

精确恢复后，十五源中
\[
P_0,P_1,P_B,N_0,N_1,E_0,E_1,E_B
\]
为已恢复来源，尚须完整保留的七个真值是
\[
\boxed{
P_2,\ P_{B,1},\ N_2,\ N_B,\ N_{B,1},\ E_2,\ E_{B,1}.}
\tag{21}
\]
这些均由同一完整有限乘法(4)–(6)定义，是x、D的准确有理函数；不预言其理想必返1，也没有对其执行消元。

## 6. 实际I4覆盖在t0上的准确形式

原真实六列和非退化固定K已付款 \(I_4(G)=(1)\)。在(3)上，将A1列移到最后，G是
\[
G_{\rm ev}\oplus(-2p),\qquad
G_{\rm ev}=
\begin{pmatrix}
0&p&1&v\\
p&s&h&j\\
1&h&0&0\\
v&j&0&k
\end{pmatrix}.
\tag{22}
\]
因为p单位，完整子式理想给
\[
I_4(G)=I_3(G_{\rm ev}).
\]
这里四阶全偶子式属于I3的Laplace组合，含唯一奇行和列者恰为−2p倍的相应三阶子式，只有一边包含奇行或列者为零。

置
\[
Z_G=s-2ph,\qquad W=j-vh.
\]
在偶块中保A0、B0为首两列，再将A2列减 \(hA_0+pB_0\)，将B1列减 \(vB_0\)，同作行变换。这些都是行列式1的多项式初等变换，准确得到
\[
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\oplus
\begin{pmatrix}Z_G&W\\W&k\end{pmatrix}.
\tag{23}
\]
所以
\[
\boxed{I_4(G)=(Z_G,W,k)=(1)}
\tag{24}
\]
在本t0原图中为完整普通覆盖。没有将其中任何单个头付款。

完整P2在同一图上可写
\[
\boxed{
P_2/3=A Z_G+(A-c/2)W+pAD-3xp^2.}
\tag{25}
\]
这只是原二阶jet式的改写。特别含原p²项，不能用纯偶子代数忽略 \(T_1=-2p\epsilon\) 的贡献。

后继可使用(21)、(24)、(25)，但不得把任意双参数值直接解释成固定K上的真实位置。

## 7. 取商前的普通误差与原环范围

(8)的E0/N0误差已完整写于前稿；P0对应的恢复误差可逐步保持为
\[
v-\widehat v
=-\frac{2P_0}{3c}
-\frac{3x-1}{3c}(b-\widehat b),
\tag{26}
\]
其中 \(\widehat v\) 使用(11)的 \(\widehat b\)。(11)、(20)分别保PB、EB的真尺度。

先用P1/N1和c、pA恢复所有奇条目为同t倍数，进入t0后(3)的每个误差都属于原来源加(t)。其余每个原多项式与双参数恢复值之差，按有限差幂
\[
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\]
回填，只除已经支付的 \(c,g_D,T,p,A\) 及旧原尺度。因而(10)、(17)及模型全部误差都是同一原理想的普通组合，而非仅在约化点集上成立。

一般规范化仍保完整自由扩张 \(\rho^2=\kappa\) 的基 \(1,\rho\)，各真实P/N/mean的尺度沿前稿。若后继在t0得到普通1，必须按这些误差和原尺度逐项返回，再取自由基常数系数下降。本篇没有把这样的后继证书当成已完成。

## 8. 当前范围

本篇新增整个t0条件图上的两个实际普通单位 \(3D-2\)、\(x+D-1\)，将指定十五原来源完整恢复为两个参数和七个剩余真值，并保 \(I_4(G)=(Z_G,W,k)\) 的整覆盖。

它不排空整个t0或一般3+2，不反演其余坐标，不执行任何新程序。一般Δ支撑和t0上的七源仍须按原来源继续。
