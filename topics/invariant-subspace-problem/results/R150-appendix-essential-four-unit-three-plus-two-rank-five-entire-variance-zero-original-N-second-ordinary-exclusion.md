# R150：全单位3+2整个方差零面的原N二jet普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 本篇在同一准确3+2、rank H=5、同一L两块为单位的原图中证明
$$
\boxed{1\in(I_{3+2},A),\qquad A=x^2-b/2-v.}
\tag{1}
$$
因此A在一般原3+2商中为普通单位。证明全程保留原P2、N2的真实二阶jet项；不选择任何根，末端用两条真实六次必要式的固定十二阶伴随矩阵和纸面mod5短除返回有理普通常数。

## 1. 原模型、两头覆盖和真实子式单位

沿用：

- [原3+2模型和基点配对零面](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)，blob **d51149dbee013d4d03ed02ff8f54c88de46865aa**；
- [七参数原恢复和三条奇jet线性式](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)，blob **1b39e715cf43c8362f58e21fa7edca657a7eebb4**；
- [方差与中央半值共同零面](R150-appendix-essential-four-unit-three-plus-two-rank-five-variance-central-half-joint-face-ordinary-exclusion.md)，blob **145ce0a925a43d4373f03d9e6b2e9b9ab75f7ba0**。

原u单位、完整自由扩张 \(\rho^2=\kappa\) 及原η的运输后，
$$
\tau=(a,0,1;\ b,1),\quad a+b=1,\qquad
G=\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{2}
$$
五行T0,T1,T2,TB,TB1、真实算子 \(\mathsf D\)、d、F、P、N、E及十五个真来源全部沿前稿。特别
$$
N_2=B_N(T_0,T_2)+N(T_1),\qquad
P_2=[t^2]P(T_0+tT_1+t^2T_2).
\tag{3}
$$
不能将它们换成单独对T2评价。

记 \(J=I_{3+2}+(A)\)，令
$$
c=2x-1.
$$
上一共同零面已给 \((A,c)=(1)\) 的普通身份，所以c在准确J商中为单位。这里只需这个条件付款，不依赖整个中央半值面的后续排除。

还使用上一稿由真实六个 \(A_0,A_1,A_2,B_0,B_1,B_2\) jet支付的
$$
\boxed{I_4(G)=(1).}
\tag{4}
$$
其来源是六列confluent Vandermonde、原 \(\det K=-25600\) 及
\(\det G_6=g\det G-z^{\mathsf T}\operatorname{adj}(G)z\)；
不是把五阶Gram行列式假设为单位。所有射影位置和原参数三角运输已在该来源保留。

## 2. 先完整关闭A=x=0面，准确付款x

在 \(J+(x)\) 的精确商中，P0/E0/N0的多项式恢复给
$$
a=1,\quad b=p=v=e=k=j=0,\qquad
M=s=2F.
\tag{5}
$$
第一条原奇jet式给 \(P_1=3r/2\)，所以r=0、\(\ell=q\)。

此时G经减去w、h倍A0的真实合同变换，成为
$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\oplus
\begin{pmatrix}0&q&0\\q&2F&0\\0&0&0\end{pmatrix}.
$$
故(4)准确给 \((q^2)=(1)\)，因而q为这个条件商中的普通单位。

原两条mean直接是
$$
\boxed{E_1=4Fq,\qquad E_2=-4q^2+8F^2.}
\tag{6}
$$
例如本面 \(e_{{\rm quad},2}=0\)，
\((\mathsf Dd)_2=q^2\)，
\((d^2)_2=q^2\)，
\(d_2=2F\)，保留了原 \(4Fd_2=8F^2\)。
由第一式和q单位付F，第二式返回非零单位。因此
$$
1\in J+(x).
\tag{7}
$$
这给x在整个J商中的实际普通逆代表；不是仅宣称所有复点x非零。

## 3. 原三个奇jet付全部奇坐标零

A0时P0的原多项式恢复为
$$
\boxed{
p=xc^2,\qquad v=2x^2c,\qquad
b=2x^2(3-4x),\qquad a=1-b.}
\tag{8}
$$
c及x已由(4)前的两头覆盖、(7)普通付款，所以p、v也为J商中的普通单位。

记 \(U=\ell-xw,\ S=r-vw\)。原P1/N1/E1三式在A0商给
$$
\frac23P_1=-cS,\qquad
N_1=2pxU+BS,\qquad
\frac{E_1}{2}=(2p-3x+2F)U+(1+x-D)S+2pxw.
\tag{9}
$$
逐式以已付c、p、x回填，得到
$$
\boxed{S=U=w=q=r=\ell=0\pmod J.}
\tag{10}
$$
这不是从某个未付三行行列式反演。

## 4. 真P2与E0/N0付款剩余条件头

令
$$
Z=3-4x=1-2c,\qquad
g=F-\frac p2-xD,\qquad h=D-a.
\tag{11}
$$
A0及(10)下，原E0/N0恢复精确为
$$
e=2xg+vD,\qquad k=4xcg,
$$
$$
j=2xZg+vh,\qquad
M=2(1-x)g+p-ax+(x+p)D.
\tag{12}
$$
另一方面，真实P2完整展开为
$$
\frac{P_2}{3}=xp(h-3p)-\frac c2j.
\tag{13}
$$
因为c已付，(13)给
$$
j=v(h-3p).
\tag{14}
$$
比较(12)、(14)得到一个未经选根的原普通关系
$$
\boxed{2xZg+3vp=0\pmod J.}
\tag{15}
$$
x、v、p都是本面真单位，故(15)同时付款Z和g，并给
$$
\boxed{g=-\frac{3x^2c^3}{Z},\qquad b=2x^2Z.}
\tag{16}
$$
例如Z的逆代表为 \(-2xg/(3vp)\)，g的逆代表为
\(-2xZ/(3vp)\)。这些逆仅用于A0条件商，未移到一般图。

## 5. 原N2的完整trace表与线性D恢复

本节保留原N2中的 \(N(T_1)\)。在(10)后
$$
T_0=(p\epsilon^2,1+v\delta),\quad
T_1=(-2p\epsilon,0),\quad
T_2=(p+s\epsilon^2,h+j\delta).
$$
设
$$
T_*=p^2+(b+v)h+j.
$$
完整原乘法给
$$
\begin{aligned}
\tau[(d-F)T_0T_2]
&=p^2(x-F)+(D-F)\{(b+v)h+j\}+eh,\\
\tau(dT_2)
&=(p+x)M+(D-x)(bh+j)+eh,\\
\tau(dT_0)&=px+(b+v)D+e,\\
\tau(T_0\mathsf DT_2)
&=2x^2M+(p-2x^2)(bh+j)+pT_*+hpv+hk,\\
N(T_1)&=2p^2(x-F-p).
\end{aligned}
\tag{17}
$$
最后一式中的矩阵项为
\(\tau(T_1\mathsf DT_1)/4=-2p^3\)，没有省略。

把(17)代入真实polar
$$
B_N(T_0,T_2)=\tau[(d-F)T_0T_2]
-x\tau(dT_2)-M\tau(dT_0)+2FxM
+\frac12\tau(T_0\mathsf DT_2)
$$
并加 \(N(T_1)\)，先得到
$$
\begin{aligned}
N_2=p\{&
-xM+3p(x-F)-\tfrac32p^2\\
&-3v((1-x)D-F+p)+x^2h\}.
\end{aligned}
\tag{18}
$$
此步只用了(8)、(12)、(14)。再代
\(F=g+p/2+xD\)、(12)的M以及
\(p=xc^2,\ v=2x^2c\)，准确合为
$$
\boxed{
N_2=px\{(8x-5)g+2pD+p[2-3c(3x-1)]\}.}
\tag{19}
$$
因此用(16)和 \(2x-3=c-2\)，
$$
\boxed{
R_D:=2ZD+2Z+3c^2(c-2)
=\frac{Z}{p^2x}N_2\pmod J.}
\tag{20}
$$
所有分母都是前面真实付清的条件单位。

记
$$
y=D-1,\qquad
Y=-3c^3+6c^2+8c-4.
$$
(20)等价于完整线性误差
$$
\boxed{2Zy-Y=R_D.}
\tag{21}
$$
这给整个D纤维的线性恢复，没有选某个代数根。

## 6. 两个原B最高源给同一个真实二次式

在(10)后w=r=0，B块的两个真实最高来源为
$$
P_B=y^3-\frac32by-\frac b2,
$$
$$
\frac{P_{B,1}}3=(y^2-b/2)(e-v)+(y+1/2)(k-bv).
\tag{22}
$$
由(12)，
\(e-v=2xg+vy,\ k=4xcg\)。
所以未经取B节点商就有
$$
\boxed{
\frac{P_{B,1}}3-vP_B=2xg\,\mathcal Q,\qquad
\mathcal Q=y^2+2cy+c-\frac b2.}
\tag{23}
$$
x、g的条件单位已付。因此 \(\mathcal Q\in J\) 是实际普通来源，不是独立假设的二次方程。

由 \(x=(c+1)/2\)、(8)，
$$
b=\frac{(c+1)^2Z}{2}.
\tag{24}
$$
于是原PB与 \(\mathcal Q\) 还满足
$$
P_B-(y-2c)\mathcal Q
=\frac{H}{2}y+\frac K4,
\tag{25}
$$
其中
$$
H=2c^3+11c^2-2c-1,
$$
$$
K=4c^4+8c^3+11c^2-2c-1.
$$

## 7. 两条六次纯c必要式的完整普通回乘

定义真正整数多项式
$$
Q_6=Y^2+4cZY+4cZ^2-(c+1)^2Z^3,
$$
$$
R_6=HY+KZ.
\tag{26}
$$
由(21)、(23)、(25)，未删误差的普通恒等式是
$$
\boxed{
Q_6=4Z^2\mathcal Q
-R_D(Y+2Zy+4cZ),}
$$
$$
\boxed{
R_6=4Z\{P_B-(y-2c)\mathcal Q\}-H R_D.}
\tag{27}
$$
所以两者都属于J，来源严格是原P2/N2及两B最高节点、先前真实mean/奇jet恢复；没有把自由系数参数当成独立原方程。

两个整数多项式均恰为六次，其最高系数分别9和−6。下节证明它们在QQ[c]中互素，故(27)会给完整普通常数。

## 8. 固定十二阶伴随矩阵及纸面mod5短除

取十二阶整数矩阵S，列按次序为
$$
Q_6,cQ_6,\ldots,c^5Q_6,\quad
R_6,cR_6,\ldots,c^5R_6,
$$
行按c次数0至11。其行列式非零，以下是全部所需的手工短除。

模5，
$$
\bar Q=4c^6+c^5+2c^4+c^3+3c^2+3c,
$$
$$
\bar R=4c^6+c^5+c^4+2c^3+4c^2+3.
$$
令
$$
T=\bar R-\bar Q=4c^4+c^3+c^2+2c+3.
$$
逐项普通身份为
$$
\boxed{\bar Q-(c^2+4)T=c^2+3,}
$$
$$
\boxed{T-(4c^2+c+4)(c^2+3)=4c+1,}
$$
$$
\boxed{(c^2+3)-(4c+4)(4c+1)=4.}
\tag{28}
$$
两原六次最高项模5均为4，次数不降，且(28)普通返回非零常数。故S模5可逆，\(\det S\) 为非零整数。

以 \(\operatorname{adj}(S)\) 的常数行目标列除 \(\det S\)，得到明确有理多项式U、V（各次数至多5），满足
$$
\boxed{U(c)Q_6(c)+V(c)R_6(c)=1.}
\tag{29}
$$
这是一个固定有限普通证书的定义；不需要运行Sylvester矩阵或计算未知根。由(27)，右端属于J，证明(1)。

## 9. 完整误差、厚度和原环下降

(5)、(8)、(10)、(12)等精确商中的公式，均由原十五来源的有限多项式恢复得到；它们的未取商误差由前稿三角坐标及有限差商回填。(7)付款x来自完整x0面普通1；c来自已有共同零面；p、v来自单项式(8)；Z、g的真实逆由(15)给出。没有留下新的未知零面或以点集非零代替普通单位。

所有P2/N2按(3)保留原二阶jet及矩阵项。两纯c多项式的回乘(27)保留全部 \(R_D\) 误差，末(29)仅除一个已证明非零的有理常数。因而这条链给准确 \(1\in I_{3+2}+(A)\)，包含全部厚度。

最后按前稿完整自由基 \(1,\rho\) 取常数系数，并用原κ/η/u的实际单位代表回填，下降至同一原坐标环。A本身无奇ρ，
$$
A=x^2-\frac b2-\frac{\eta v_{\rm old}}u.
$$
所以一般3+2可付A为普通单位。本文证明过程中条件支付的x、p、v、Z、g、b不因此自动成为一般图的单位；它们只在假设A0的排除链内使用。

与中央半值整面排除合用，可在同一个一般六参数原图中同时使用A和c的实际逆。其余真实节点和物理Gram约束仍须继续；整个3+2与普通ISP尚未由本篇完成。
