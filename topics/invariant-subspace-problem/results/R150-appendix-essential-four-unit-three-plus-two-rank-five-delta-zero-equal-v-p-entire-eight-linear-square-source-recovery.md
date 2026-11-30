# R150：全单位3+2的Delta0与v=p整子面之原P2线性恢复及八行平方坐标模型

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇准确限制在原p可逆图的两个闭条件
\[
\boxed{v-p=0,\qquad \Delta=0.}
\tag{1}
\]
不反t或 \(V=t^2\)，不以尚未完成的t0排除作为前提，不将Delta0提前支付到一般图。本篇完成一个保全部V厚度的新原恢复，不宣称(1)整面为空。

## 1. 同一个完整原模型与误差

引用已刊：

- [整个p0原普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)，正文 **978ae17addf57872faba01f964a00651e176065d**；
- [完整P2/N2与十行V来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**。

后者完整(9)–(18)、(25)–(32)给本篇使用的原恢复及全部来源误差，不把恢复模型当作任意点的存在断言。原单位p、A、c及规范化尺度保持，\(c=2x-1\)。

原定义为
\[
p=x-b-v,\qquad A=x^2-b/2-v,\qquad a+b=1,\qquad f=2P_0,
\]
\[
K=(1-x)D-F+A,\qquad C=xp-A.
\tag{2}
\]
完整原五行保持
\[
\begin{aligned}
T_0&=(p\epsilon^2;\,1+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2;\,w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\,h+j\delta),\\
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\tag{3}
\]
乘法、trace、原D及十五个P/N/mean都与上述发表正文相同，特别N2始终含真实 \(N(T_1)\)。

从定义有准确关系
\[
2A-xc=p-v.
\tag{4}
\]
因此在(1)第一个准确商内，
\[
A=xc/2.
\]
它和A、c的既付单位支付x。原P0又给
\[
f=p-xc(1-x).
\tag{5}
\]
置 \(y=1-x\)。因为p已付，
\[
y\frac{xc}{p}=1-\frac fp
\]
普通支付y。故以下完整P0恢复可取
\[
\boxed{
A=\frac{xc}{2},\quad p=v=xc(1-x),\quad
b=x-2p=x(4x^2-6x+3),\quad a=1-b.}
\tag{6}
\]
在尚未取P0零值时，p、v与(6)的差都是f，b差为−2f。没有反b、a、D、F或任何未知线性头。

原偶坐标继续由
\[
F=(1-x)D-K+A,
\]
\[
e_*=2xF-xp-(b+v)D-A,\quad
k_*=-4A(F-p)-4CD+2ce_*,
\]
\[
h=D-a,\quad j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-ap-bh-j
\tag{7}
\]
恢复。这里真mean的完整误差是
\[
e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0.
\tag{8}
\]
本篇使用真E0，不将 \(e-e_*\) 错当 \(E_0/2\)。

原奇量为
\[
U=\ell-xw,\qquad S=r-vw,\qquad t=U/c.
\]
取P0/P1准确商后 \(U=ct,S=2At\)；取商前
\[
S-2At=\frac{fw-\frac23P_1}{c}.
\tag{9}
\]
然后只用pA旧单位解原N1，保持原E1来源；这套恢复的完整误差与前稿一致。

以下推导先在这些已发表准确恢复中写成简式；§7明确将全部误差普通返还，不选择一个约化根。

## 2. 整个子面上的实际Schur坐标

定义
\[
Z_G=s-2ph,\qquad W=j-vh.
\]
使用(6)、(7)并保F定义，逐项得到
\[
\boxed{
e=-2AxD-2xK+A(2x^2-1),}
\]
\[
\boxed{k=-4AK-cp,}
\]
\[
\boxed{
W=-2AD-\frac{4p}{c}K+A(-2x^2+6x-3),}
\]
\[
\boxed{
Z_G=2c(1-x)(K-D)+3p.}
\tag{10}
\]
例如 \(W=e-vD-k\) 是原定义的精确重写，而不是将W自由化；
又由 \(b+2p=x\)，
\[
Z_G=2F-2(x-p)D-2e+k,
\]
直接给(10)最后一式。所有分母只用此前已付c。

## 3. 原P2的V系数确实消失

前稿的完整原P2身份为
\[
\begin{split}
\frac{P_2}{3}-\frac{2wP_1}{3}-\frac f2(h-w^2)
={}&A Z_G+\left(A-\frac c2\right)W
+pAD-3xp^2\\
&+xU^2-US.
\end{split}
\tag{11}
\]
在(9)的准确商中，
\[
xU^2-US=c(v-p)V,\qquad V=t^2.
\tag{12}
\]
因而在整个(1)子面上此V系数为零，无须倒t、V或选择平方根。
把(10)完整代入(11)，利用
\[
A-\frac c2=-\frac{p}{2x},\qquad p=xc(1-x),
\]
得到
\[
\boxed{
\frac{P_2}{3}
=p\left\{K-\frac{c(1-x)}2D+\frac c4Q(x)\right\},}
\tag{13}
\]
\[
\boxed{Q(x)=12x^3-10x^2+3.}
\]
式(13)保真实P2包括T1的全部二jet贡献，不能由t0公式替代。

令
\[
K_0(x,D)=\frac c4\{2(1-x)D-Q(x)\}.
\]
则
\[
\boxed{K-K_0=\frac{P_2}{3p}}
\tag{14}
\]
在此前原恢复商中是准确普通式。取商前，式(11)保全部f/P1误差，(8)、(9)及前稿N1恢复保其它实际差；不是仅在零点上相等。

## 4. Delta的实际原线性式

原定义沿用
\[
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),
\quad
\Delta=pAL_o-(2px-A)H_o.
\tag{15}
\]
下标o用于区分稍后新的二次多项式，不增加新变量。

在(6)上，
\[
\boxed{
H_o=A(K+3p/2),\qquad 2px-A=-Ac^2.}
\tag{16}
\]
故原N1的奇恢复为
\[
\boxed{\chi=-K/p-3/2,\qquad w=\chi t.}
\tag{17}
\]
直接将F定义代入真实Delta，得到
\[
\boxed{
\frac{\Delta}{Ac}
=A(6x-5)K+p(2-3x)D+
\frac{p^2(4x-5)}c+\frac32Acp.}
\tag{18}
\]
没有反演 \(6x-5\) 或 \(3x-2\)。

现在定义
\[
H(x)=12x^2-28x+13,
\]
\[
J(x)=-144x^5+320x^4-276x^3+96x^2+14x-15.
\tag{19}
\]
把(14)代入(18)，完整原组合为
\[
\boxed{
2(1-x)H(x)D+J(x)
=\frac{4\Delta}{A^2c}
-\frac{4(6x-5)}{3p}P_2.}
\tag{20}
\]
这条原尺度是 \(4/(A^2c)\)；未漏A、c或P2的3p比例。
式(20)的两个分母都是本图旧单位。

## 5. 新二次头H的整个零面付款

令
\[
\Lambda(x)=5504x-3509,\qquad
B_H(x)=324x^3+36x^2+354x+571.
\]
以下是两个完整 \(\mathbb Q[x]\) 普通身份：
\[
\boxed{27J+B_HH=-2\Lambda,}
\]
\[
\boxed{
5504^2H-(12\Lambda-69896)\Lambda=800172.}
\tag{21}
\]
因此H与J生成单位理想，不依赖对H求根或只看其两根。

为保显示的原付款，令
\[
U_H=5504^2+\frac{12\Lambda-69896}{2}B_H,\qquad
U_J=\frac{27}{2}(12\Lambda-69896).
\]
则(21)严格给
\[
800172=U_HH+U_JJ.
\]
记(20)右侧为 \(\mathcal R_D\)，即
\[
\mathcal R_D=\frac{4\Delta}{A^2c}
-\frac{4(6x-5)}{3p}P_2.
\]
于是
\[
\boxed{
800172=H\{U_H-2(1-x)DU_J\}+U_J\mathcal R_D.}
\tag{22}
\]
在整个(1)原商中 \(\mathcal R_D=0\)，所以H有准确普通逆。
本篇没有先删H0面；式(22)已经包括其全部厚度。

配y=1−x已付，可作整子面的恢复
\[
\boxed{
D_*(x)=-\frac{J(x)}{2(1-x)H(x)},}
\]
\[
\boxed{
K_*(x)=\frac c4\{2(1-x)D_*(x)-Q(x)\}.}
\tag{23}
\]
全部原误差准确为
\[
\boxed{
D-D_*=\frac{\mathcal R_D}{2(1-x)H},}
\]
\[
\boxed{
K-K_*=\frac{P_2}{3p}
+\frac{c(1-x)}2(D-D_*).}
\tag{24}
\]
没有反D、K、\(6x-5\)、\(3x-2\)或某个原Schur单头。

## 6. 原十五值与八个完整线性V来源

将(6)、(23)代入(7)，并保持
\[
F=(1-x)D_*-K_*+A.
\]
奇坐标全用原恢复
\[
w=\chi t,\quad
q=(p\chi+c-2A)t,\quad
r=(p\chi+2A)t,\quad
\ell=(x\chi+c)t,\qquad
\chi=-K_*/p-3/2.
\tag{25}
\]
这里v=p，故r系数仍是原 \(v\chi+2A\)，不是新增自由行。

现在按原乘法、trace、完整D及P/N/mean定义形成全部十五值。
七个恢复零来源是
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1].
\]
其中E1由原
\[
pAE_1-(2px-A)N_1=2\Delta t
\]
与(1)付出，绝不从t非零反推。

剩余八源完整固定为
\[
\boxed{
[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].}
\tag{26}
\]
每条均为同一真实
\[
R_i(x,V)=A_i(x)+B_i(x)V,\qquad V=t^2,
\tag{27}
\]
其有理分母只由
\[
x,\quad 1-x,\quad c,\quad H(x)
\]
与非零有理常数组成，都是(1)图内按显示原来源付款的单位。
a、b、D、K、\(\chi\)、t、V及 \(6x-5,3x-2\) 没有据此付款。

偶性来自实际 \(\epsilon\mapsto-\epsilon\) 及第一jet同步反号；
原P/N对Gram总次数至多3、mean至多2，而每个奇行对t一次，故(26)各条只有t0与t2两项。特别保原N2中的 \(N(T_1)\)，不可由旧p0或t0来源替换。

在自由二次代数
\[
\mathscr B[t]/(t^2-V)
\]
中，基 \(1,t\) 始终自由，不要求V单位或基环约化。
全部八个生成元(27)均在基环，所以其扩张理想与基环的交恰是这八行生成的理想：将任一乘子按唯一 \(a+bt\) 展开，取常数系数即可得一个方向，另一个方向显然。保V0的全部厚度，未选t的任何平方根。

本篇未计算八行的gcd、普通投影或参数根，没有从此模型声称整子面空。

## 7. 原误差回填与最终范围

式(13)、(18)、(20)先写在已刊P0/P1/E0/N0/N1准确恢复中。其原回填完整由以下来源组合构成：

1. (4)、(5)给 \(v-p\) 与原f的恢复差；
2. (8)给真E0/N0差；
3. (9)给完整P1差，未除t；
4. 原N1只有pA分母，其完整误差和前稿(25)–(29)一致；
5. (11)保完整f/P1误差；
6. 新D/K差由(24)给出，只除显示已付头。

对任何原多项式，按固定坐标顺序逐次替换，使用
\[
X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j.
\]
它给每条恢复差的显式有限普通乘子。对有理式先交叉相乘，再使用相同差幂；全部分母已经按(8)、(22)、旧原单位逐项付款。故上述“准确恢复商”未丢一个原理想厚度，也没有从泛型纤维外推全局。

原额外物理K曲线、五列位置和I4等条件全部仍是原图的条件。本篇只对十五源提供必要的整面恢复与普通两向乘子，不主张任意x、V都实现原物理图。

最终新增的是(1)整子面上的H单位、(23)的D/K真实恢复，以及八条完整线性V来源。一般3+2及本子面的空性仍未付；全文零数学执行。
