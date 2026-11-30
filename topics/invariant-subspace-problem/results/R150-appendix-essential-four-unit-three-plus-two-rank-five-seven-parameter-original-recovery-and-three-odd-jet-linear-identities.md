# R150：全单位3+2一般图的无新头七参数恢复与三条原奇jet线性式

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 本篇承接整个3+2基点配对零面已普通排除的原图。保留同一物理Gram、两个块的原top权和全部幂零厚度，给十五个指定真原来源的七参数恢复，以及其中三个奇jet来源的完整线性普通身份。没有给新三行矩阵的行列式、方差头、曲率头或任何单个坐标付款，也没有排空整个3+2。

## 1. 原范围与唯一已付的基点配对

使用已刊
[原3+2模型与基点配对零面完整排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)，
原正文blob **d51149dbee013d4d03ed02ff8f54c88de46865aa**，
3972实际主提交 **f513342b42a74da88332712f20b2e59df1a79504**。

原支撑为两个不同点的准确长度3+2，同一L在两块为单位。原有限代数及trace为
$$
\mathcal A=\mathscr R[\epsilon_{\rm old}]/(\epsilon_{\rm old}^3)
\times\mathscr R[\delta_{\rm old}]/(\delta_{\rm old}^2),
$$
$$
\tau=(a,0,\kappa;\ b,\eta),\qquad
a+b=1,\quad \kappa,\eta\in\mathscr R^\times.
\tag{1}
$$
原真实Gram依次按 \(A_0,A_1,A_2,B_0,B_1\) 排列：
$$
G_{\rm old}=
\begin{pmatrix}
0&0&p_{\rm old}&u&v_{\rm old}\\
0&-2p_{\rm old}&q_{\rm old}&w_{\rm old}&r_{\rm old}\\
p_{\rm old}&q_{\rm old}&s_{\rm old}&h_{\rm old}&j_{\rm old}\\
u&w_{\rm old}&h_{\rm old}&0&0\\
v_{\rm old}&r_{\rm old}&j_{\rm old}&0&k_{\rm old}
\end{pmatrix}.
\tag{2}
$$
已刊普通身份是
$$
1=I_u+uV_u,\qquad I_u\in I_{3+2}.
\tag{3}
$$
所以u在同一个原商中为单位。a、b及(2)其它各头仍不预设为单位。

## 2. 完整自由二次扩张中的规范化与原环下降

作有限自由扩张
$$
\mathscr R'=\mathscr R[u^{-1}][\rho]/(\rho^2-\kappa).
\tag{4}
$$
它以 \(1,\rho\) 为原环模基，且 \(\rho^{-1}=\rho/\kappa\)。这里不选择一个复平方根，也不取该扩张的某个分量。

令
$$
\epsilon_{\rm old}=\rho\epsilon,\qquad
\delta_{\rm old}=\eta\delta.
$$
则新trace恰为
$$
\tau=(a,0,1;\ b,1).
\tag{5}
$$
以真实jet列的对角变换
\(J=\operatorname{diag}(1,\rho,\rho^2,1,\eta)\)
并整体除原单位u，定义
$$
G=u^{-1}J^{\mathsf T}G_{\rm old}J
=
\begin{pmatrix}
0&0&p&1&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
1&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{6}
$$
具体
$$
\begin{gathered}
p=\kappa p_{\rm old}/u,\quad
v=\eta v_{\rm old}/u,\quad
w=\rho w_{\rm old}/u,\quad
q=\rho^3q_{\rm old}/u,\quad
r=\rho\eta r_{\rm old}/u,\\
s=\rho^4s_{\rm old}/u,\quad
h=\kappa h_{\rm old}/u,\quad
j=\kappa\eta j_{\rm old}/u,\quad
k=\eta^2k_{\rm old}/u.
\end{gathered}
\tag{7}
$$
这些都是同一物理Gram的可逆运输；没有自由化其位置关系。

原P和N在Gram上均为三次齐次，原mean为二次齐次。因此A块第i个系数的P/N缩放为
\(\rho^i/u^3\)，mean缩放为 \(\rho^i/u^2\)；
B块第i个系数相应为 \(\eta^i/u^3,\eta^i/u^2\)。
所有这些尺度都是已付单位。若规范化图中得到普通恒等式，逐项代回(7)、以(3)代原u逆，再以 \(\rho^{-1}=\rho/\kappa\) 化成
\(R_0+\rho R_1\)，保留基 \(1,\rho\) 的两个系数即得原环中的普通恒等式；若原目标是1，取第一基系数即返回普通1证书。这个下降保留完整二次扩张和原幂零厚度。

## 3. 规范化后的完整原乘法与十五个真来源

以下所有字母均指(5)–(6)。五行元素是
$$
\begin{aligned}
T_0&=(p\epsilon^2,\ 1+v\delta),&
T_1&=(-2p\epsilon+q\epsilon^2,\ w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2,\ h+j\delta),&
T_B&=(1+w\epsilon+h\epsilon^2,\ 0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2,\ k\delta).
\end{aligned}
\tag{8}
$$
对 \(Z=(Z_0+Z_1\epsilon+Z_2\epsilon^2;\ Y_0+Y_1\delta)\)，真实算子是
$$
\mathsf DZ=aZ_0T_0+Z_0T_2+Z_1T_1+Z_2T_0
+bY_0T_B+Y_0T_{B,1}+Y_1T_B.
\tag{9}
$$
记
$$
d=\mathsf D1=(x,\ell,M;\ D,e),\qquad F=\tfrac12\tau d.
$$
其坐标为
$$
\begin{gathered}
x=p+b+v,\quad \ell=q+bw+r,\quad M=ap+s+bh+j,\\
D=a+h,\quad e=av+j+k,\quad
2F=ax+M+bD+e.
\end{gathered}
\tag{10}
$$
这里D是B块常数坐标；算子始终记作 \(\mathsf D\)。

完整二次元素、mean及原P/N为
$$
e_{\rm quad}=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1},
$$
$$
E=e_{\rm quad}-2\mathsf Dd-2d^2+4Fd,
\tag{11}
$$
$$
P(Z)=\tfrac12\tau Z^3-\tfrac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\tfrac12\tau[(d-F)Z^2]
-(\tau Z)\tau(dZ)+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ).
\tag{12}
$$
令 \(B_N(Z,W)=N(Z+W)-N(Z)-N(W)\)。准确十五个来源依次取
$$
\begin{gathered}
P_0=P(T_0),\quad
P_1=[t]P(T_0+tT_1+t^2T_2),\quad
P_2=[t^2]P(T_0+tT_1+t^2T_2),\\
P_B=P(T_B),\qquad P_{B,1}=[t]P(T_B+tT_{B,1}),\\
N_0=N(T_0),\quad N_1=B_N(T_0,T_1),\quad
N_2=B_N(T_0,T_2)+N(T_1),\\
N_B=N(T_B),\qquad N_{B,1}=B_N(T_B,T_{B,1}),\\
E_0,E_1,E_2,E_B,E_{B,1}.
\end{gathered}
\tag{13}
$$
最后五项是(11)在两个原块的五个系数。P2和N2保留真实二阶jet项，P1、N1也没有换成对T1单独评价。

(13)均是完整原条件的必要来源。本篇对这十五式作等价坐标恢复；其它原最高/低梯度条件及真实K的位置关系继续保留，不由这十五式自动推出。

## 4. P0的无头多项式恢复

定义
$$
A=x^2-\frac b2-v,\qquad
C=\frac{b+2v}{2}-x(b+v),\qquad f=2P_0.
\tag{14}
$$
A只是坐标，不预设为单位。由(8)、(12)，
$$
f=2x^3-3bx+b+3v(1-2x).
\tag{15}
$$
设
$$
\begin{aligned}
p_*&=x(2x-1)^2-2(3x-2)A,\\
v_*&=2x^2(2x-1)-2(3x-1)A,\\
b_*&=2x^2(3-4x)+6(2x-1)A.
\end{aligned}
\tag{16}
$$
则在尚未取任何原商时就有
$$
\boxed{p-p_*=f,\qquad v-v_*=f,\qquad b-b_*=-2f.}
\tag{17}
$$
例如把 \(v=x^2-b/2-A\) 代入(15)即得
\(f=-4x^3+3x^2-b/2+(6x-3)A\)，从而得到b式，其余由
\(p=x-b-v\) 恢复。

(17)不除x、A、2x−1、3x−1或3−4x。它是全图多项式坐标替换，所有这些零面及其厚度都保留。

## 5. E0、N0的完整线性恢复

原(9)–(12)直接给
$$
\boxed{E_0=2\{2xF-xp-(b+v)D-e-A\},}
$$
$$
\boxed{N_0=A(F-p)+CD+(1/2-x)e+k/4.}
\tag{18}
$$
为明确其真实矩阵项，可逐项写
$$
\tau T_0=x,\quad \tau T_0^2=b+2v,\quad
\tau(dT_0)=px+(b+v)D+e,
$$
$$
\tau(T_0\mathsf DT_0)=2p(b+2v)+k.
\tag{19}
$$
定义
$$
e_*=2xF-xp-(b+v)D-A,
$$
$$
k_*=-4A(F-p)-4CD+(4x-2)e_*.
\tag{20}
$$
完整普通误差恰是
$$
\boxed{e-e_*=-E_0/2,\qquad
k-k_*=4N_0-(2x-1)E_0.}
\tag{21}
$$
这里没有反演F、D、p或A。

再由(10)取
$$
a=1-b,\quad h=D-a,\quad
j=e-av-k,\quad M=2F-ax-bD-e,\quad
s=M-ap-bh-j.
\tag{22}
$$
所有Gram条目均被实际来源恢复，不是另给自由二次型。

## 6. 真七参数及完整普通误差

令
$$
U=\ell-xw,\qquad S=r-vw.
\tag{23}
$$
于是
$$
\ell=xw+U,\qquad r=vw+S,\qquad q=pw+U-S.
\tag{24}
$$
取七个参数
$$
\boxed{(x,A,D,F,U,S,w).}
\tag{25}
$$
在准确商 \((P_0,E_0,N_0)\) 中，先用(16)给p、v、b，再用(20)给e、k，然后(22)、(24)给剩余条目，即得完整(6)、(8)–(13)。

此恢复甚至在取商前就是三角多项式坐标变化。原十个坐标
\((b,p,v,q,w,r,s,h,j,k)\)
先可逆地换成
\((b,x,v,D,w,\ell,F,r,e,k)\)，再换为
$$
(x,A,D,F,U,S,w,\ f,E_0,N_0).
\tag{26}
$$
反向公式正是(16)–(24)，其中加入(17)、(21)的实际误差；唯一常数分母是非零有理数。因而每个原多项式来源R与其七参数恢复值 \(\widehat R\) 都有完整普通表达
$$
R-\widehat R=fQ_f+E_0Q_E+N_0Q_N.
\tag{27}
$$
乘子可由逐变量有限差商给出：
\(X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j\)。
这同时给(13)全部十五个真标签的回填，保留原二次扩张及原物理关系的拉回。

消去三个已列来源后，剩余十二式是
$$
P_1,P_2,P_B,P_{B,1},\
N_1,N_2,N_B,N_{B,1},\
E_1,E_2,E_B,E_{B,1}.
\tag{28}
$$
本节的等价仅针对这批指定来源及其同一物理坐标环。没有将任意七个复数参数宣称为原K上的真实位置。

## 7. 三条奇jet来源的完整线性身份

再记
$$
B=x^2-\frac x2-\frac v2+(1-x)D-F.
\tag{29}
$$
在原十坐标环中、尚未令P0/E0/N0为零时，完整恒等式是
$$
\boxed{\frac23P_1=2AU+(1-2x)S+fw,}
\tag{30}
$$
$$
\boxed{N_1-\frac12UE_0-2wN_0
=2pxU+BS+2pAw,}
\tag{31}
$$
$$
\boxed{\frac{E_1-wE_0}{2}
=(2p-3x+2F)U+(1+x-D)S+(2px-A)w.}
\tag{32}
$$
每式保持原来源的实际尺度。

### 7.1 原P1

令 \(T=(b+v)w+r=\tau(T_0T_1)\)。直接取(12)的线性系数得
$$
\frac23P_1=2A\ell+2Cw+(1-2x)r.
$$
代(23)后w系数为
\(2Ax+2C+(1-2x)v=f\)，给(30)。

### 7.2 原N1及原矩阵项

原polar中所需各项为
$$
\begin{aligned}
\tau[(d-F)T_0T_1]&=(D-F)T+ew,\\
\tau(dT_1)&=qx-2p\ell+D(bw+r)+ew,\\
\tau(T_0\mathsf DT_1)&=-pT+q(b+2v)+kw.
\end{aligned}
\tag{33}
$$
故
$$
\begin{aligned}
N_1={}&(D-F)T+ew
-x\{qx-2p\ell+D(bw+r)+ew\}\\
&-\ell\{px+(b+v)D+e\}
+2Fx\ell+\tfrac12\{-pT+q(b+2v)+kw\}.
\end{aligned}
\tag{34}
$$
以 \(q=\ell-bw-r\) 合并后，\(\ell\) 系数是
\(2px+E_0/2\)，r系数是B。再用(23)，w系数准确等于
\(2pA+2N_0\)。这给(31)，没有省略 \(\tau(T_0\mathsf DT_1)/2\)。

### 7.3 原E1

由完整mean，
$$
(e_{\rm quad})_1=2T,\qquad
(\mathsf Dd)_1=qx-2p\ell+D(bw+r)+ew,
$$
$$
E_1=2T-2(\mathsf Dd)_1-4x\ell+4F\ell.
\tag{35}
$$
代(23)–(24)，得到(32)，w的剩余误差正是 \(wE_0/2\)。

因此在准确三来源商中，三条真关系是
$$
\boxed{
\begin{pmatrix}
2A&1-2x&0\\
2px&B&2pA\\
2p-3x+2F&1+x-D&2px-A
\end{pmatrix}
\begin{pmatrix}U\\S\\w\end{pmatrix}=0.}
\tag{36}
$$
它们来自原P、原N和原mean各一式。没有将该矩阵的行列式反演，也没有由三式强称 \(U=S=w=0\)。

## 8. 当前完成范围

(16)–(27)给整个已付u单位的3+2图上的七参数原恢复；(30)–(36)给三个原奇jet的线性普通关系。原 \(\kappa,\eta,u\) 通过(3)–(7)精确运输，任何后继普通1证书都能在完整自由二次扩张上取第一基系数下降；一般身份保留两个基系数。

接下去仍须使用(28)中的其余实际来源及固定物理Gram关系。a、b、p、A、x及(36)各头均未全局付款；所有相应零面都在本模型中。一般3+2与普通不变子空间问题尚未由本篇完成。
