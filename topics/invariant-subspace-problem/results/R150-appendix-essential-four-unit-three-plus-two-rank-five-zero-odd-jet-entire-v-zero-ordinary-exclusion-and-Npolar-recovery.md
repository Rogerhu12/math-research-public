# R150：全单位3+2零奇jet面上的原N极化关系与整个v0普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇只在已定义的准确t0原图中付款v；它不将v或本篇临时头迁移到一般t图，也不宣称整个t0图已空。

本文的E0始终指完整原mean的A常数项；其符号为
\(E_0=2(e^*-e)\)，其中 \(e^*=2xF-xp-(b+v)D-A\)。
未发表初稿 **72418dbb2e72de34ba17b35b4ed95a341198b83f** 将此处误写成恢复差的相反号；本稿同时修正极化表、(9)、(22)–(23)和(29)的全部E0误差。模E0的整v0结论和其多项式尾不变，旧blob保留历史，未作数学程序执行。

## 1. 原范围与已付单位

沿用以下原稿：

- [完整二阶P/N与十行来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [t0双参数恢复与真实子式覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-two-parameter-original-recovery-and-full-rank-cover.md)，修订正文 **9563ee01e55ee977bab4765a1f10f302c5be20b5**；
- [t0的D0、Dhalf、W0三个完整闭面](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-B-critical-faces-and-W-zero-ordinary-exclusion.md)，正文 **0e45ac3e8208426b07d354c570e0c9767fd02c03**。

准确t0给 \(q=r=w=\ell=0\)。原活动代数仍为
\(\mathbb Q[\epsilon]/(\epsilon^3)\oplus\mathbb Q[\delta]/(\delta^2)\)，
trace为 \((a,0,1;b,1)\)、\(a+b=1\)。全部原行是
\[
T_0=(p\epsilon^2;\,1+v\delta),\qquad
T_1=(-2p\epsilon;\,0),
\]
\[
T_2=(p+s\epsilon^2;\,h+j\delta),\quad
T_B=(1+h\epsilon^2;\,0),\quad
T_{B,1}=(v+j\epsilon^2;\,k\delta).
\tag{1}
\]
继续记
\[
x=p+b+v,\quad c=2x-1,\quad A=x^2-b/2-v,
\]
\[
h=D-a,\quad
d=(x,0,M;\,D,e),\quad
M=ap+s+bh+j,\quad e=av+j+k,
\]
\[
2F=ax+M+bD+e,\quad
Z=D^2-D+a/2,\quad W=j-vh,\quad Z_G=s-2ph.
\tag{2}
\]
p、A、c是一般原图已付单位。此前t0原返回另付
\[
T=x+D-1,\quad 3D-2,\quad D,\quad 2D-1,\quad Z,\quad W.
\tag{3}
\]
本篇不会预设x、v、\(3x-1\)或\(1-2v\)为单位。

令
\[
K=(1-x)D-F+A,\qquad B=K+p/2,
\]
\[
R_B=(1-D)x-F+Z+p/2,\qquad L=A-Z.
\tag{4}
\]
原B第一jet已经给出完整普通身份
\[
N_{B,1}-2vN_B=R_BW+\frac{E_B}{2}(W+k).
\tag{5}
\]
故在整个t0原商中，W的已付逆使 \(R_B=0\)；这条使用的实际误差仍是(5)，不新增自由F。

## 2. 真正原二次polar的有限表

定义
\[
B_N(X,Y)=N(X+Y)-N(X)-N(Y).
\]
全部下式来自同一个原连续二次式，保原mean值：
\[
B_N(1,T_0)=-E_0/4-A/2,\qquad
B_N(1,T_B)=-E_B/4-Z/2,
\]
\[
B_N(T_0,\epsilon^2)=E_0/2,\qquad
B_N(T_0,\delta)=B+E_0/2,
\]
\[
B_N(T_B,\epsilon^2)=R_B+E_B/2,\qquad
B_N(T_B,\delta)=E_B/2.
\tag{6}
\]

例如 \(\tau1=1,\tau d=2F\) 与原D的trace对称直接给
\[
B_N(1,X)=\frac12\tau(dX)-F\tau X.
\]
于是
\[
\tau(dT_0)=xp+(b+v)D+e,\qquad
\tau(dT_B)=xD+M
\]
连同实际
\[
E_0/2=2xF-xp-(b+v)D-A-e,\quad
E_B/2=D(2F-x)-M-Z
\]
便给(6)前两式。其余四式直接使用
\[
\mathsf D\epsilon^2=T_0,\qquad \mathsf D\delta=T_B,
\]
而不把原D项省略。

准确代数身份为
\[
1=T_0+T_B-(p+h)\epsilon^2-v\delta.
\tag{7}
\]
先将(7)与 \(T_B\) 极化，得到
\[
\begin{split}
B_N(T_0,T_B)=&
-\frac Z2-2N_B+(p+h)R_B\\
&+\left(\frac{p+h+v}{2}-\frac14\right)E_B .
\end{split}
\tag{8}
\]
再将(7)与 \(T_0\) 极化，并用(6)、(8)，得到完整普通关系
\[
\boxed{
L-2vB=
-4N_0+4N_B-2(p+h)R_B
+(p+h+v-\tfrac12)(E_0-E_B).}
\tag{9}
\]
式(9)在未取P/N/mean零商前就成立。配(5)和W的原逆，右边是实际原来源的普通线性组合。

因此同一t0原商有
\[
\boxed{A-Z=2v(K+p/2).}
\tag{10}
\]
又由定义 \(B=D-x+L+R_B\)，在 \(R_B=0\) 后可写
\[
(1-2v)(A-Z)=2v(D-x).
\tag{11}
\]
这里没有反演 \(v\) 或 \(1-2v\)。

## 3. 整个v0面的原付款与两个坐标

现在在准确普通商 \(\mathcal I_t+(v)\) 中工作。
式(9)先普通给 \(L=0\)，即 \(A=Z\)。

令
\[
g=3x-1.
\]
此面原P0是
\[
2P_0=2x^3-bg.
\tag{12}
\]
完整普通身份
\[
\boxed{
2=54P_0-g(2g^2+6g+6-27b)}
\tag{13}
\]
支付g。故在原P0商中
\[
b=\frac{2x^3}{g},\qquad
p=-\frac{xc(x-1)}g,\qquad
A=\frac{x^2c}{g}.
\tag{14}
\]
p、c已付，因此x、x−1也仅在当前v0面付款。

置
\[
y=D-1,\qquad T=x+y,\qquad \xi=x-y,\qquad \sigma=2T+1.
\tag{15}
\]
这里T就是此前(3)的原单位。由v0时L的原定义，
\[
\boxed{2L=\xi(2T+1)-T-1.}
\tag{16}
\]
所以
\[
\boxed{1=\sigma(2\xi-1)-4L.}
\tag{17}
\]
这在整个v0原商中支付 \(\sigma\)，并给同源线性恢复
\[
\xi=\frac{T+1}{\sigma},\qquad
\xi-\frac{T+1}{\sigma}=\frac{2L}{\sigma}.
\tag{18}
\]
没有选根、倒未知判别式或把点集关系当作整环身份。

## 4. 原P0/PB合成的真四次

在v0面，PB的原式为
\[
2P_B=2y^3-b(3y+1).
\]
因此不除任何新头的普通身份为
\[
\boxed{
(3y+1)P_0-gP_B
=T\{3xy(x-y)+x^2-xy+y^2\}.}
\tag{19}
\]
记括号为C。T已付，故C属于同一普通原理想。

代 \(x=(T+\xi)/2,y=(T-\xi)/2\)，有
\[
4C=(3\xi+1)T^2+3\xi^2(1-\xi).
\tag{20}
\]
利用(18)的同源恢复，
\[
4\sigma^3 C=TQ_4 \pmod{L},
\]
其中
\[
\boxed{Q_4=20T^4+36T^3+24T^2+10T+3.}
\tag{21}
\]
式(20)每个\xi单项的替换误差均是 \(2L/\sigma\) 乘有限差幂和。因T、\(\sigma\)都已按(3)、(17)付款，(21)是完整普通来源，不只是在某个坐标点的必要零式。

## 5. 原mean给独立三次

在准确v0面，先保持未取E0/EB/RB零值的普通式
\[
\frac{E_B+E_0}{2}=T(2F-x)-(A+Z).
\tag{22}
\]
由 \(p=2A-xc\)、\(Z=A-L\) 及(4)，
\[
2F-x=-2xT+4A-2L-2R_B.
\]
将其代入(22)，并保(12)的P0误差。令
\[
E=gT^2-xc(2T-1),
\]
得到精确普通身份
\[
\boxed{
\begin{split}
2xE={}&2(2T-1)P_0-\frac g2(E_B+E_0)\\
&-g(2T-1)L-2gTR_B .
\end{split}}
\tag{23}
\]
由于x已在此v0面付款，E属于同一普通原理想。

在 \(x=(T+\xi)/2\) 下，
\[
2E=
T^3+(1-\xi)T^2+(-2\xi^2+4\xi-1)T+\xi^2-\xi.
\tag{24}
\]
用(18)及其全部差幂误差，
\[
2\sigma^2 E=T^2Q_3\pmod L,
\]
其中
\[
\boxed{Q_3=4T^3+6T^2+4T+3.}
\tag{25}
\]
仍只反T、\(\sigma\)及此前的真实单位，未引入新原来源或选择某个T根。

## 6. 普通常数终端与整面厚度

令
\[
Q_2=10T^2+22T+3,\qquad Q_1=7T+3.
\]
以下三个身份均在 \(\mathbb Q[T]\) 中精确成立：
\[
\boxed{2Q_4-(10T+3)Q_3=-Q_2,}
\]
\[
\boxed{25Q_3+(7-10T)Q_2=32Q_1,}
\]
\[
\boxed{49Q_2-(10Q_1+94)Q_1=-225.}
\tag{26}
\]
所以(19)、(23)、(9)、(5)及(26)普通返回一个非零有理常数，结论为
\[
\boxed{1\in\mathcal I_t+(v).}
\tag{27}
\]
这是准确v0整个普通商的排除，不是对若干代数根的检查。将所有恢复差依(18)、(23)及有限差幂回填，得到原环中的 \(1=I+vQ\)。因此v在整个t0原图中可逆，保原幂零厚度。

## 7. 保真T1的N2低式

同一极化表还给一个可直接用于后继七源的完整二阶身份。
实际第三行精确为
\[
T_2=pT_B+hT_0+Z_G\epsilon^2+W\delta.
\tag{28}
\]
原二jet是
\[
N_2=B_N(T_0,T_2)+N(T_1),
\quad
N(T_1)=2p^2(x-F-p).
\]
故由(6)、(8)，
\[
\boxed{
\begin{split}
N_2={}&-\frac{pZ}{2}+BW+2p^2(x-F-p)
       +2hN_0-2pN_B+p(p+h)R_B\\
&+p\left(\frac{p+h+v}{2}-\frac14\right)E_B
+\frac{Z_G+W}{2}E_0 .
\end{split}}
\tag{29}
\]
特别在真实低源零商中，
\[
N_2=-pZ/2+(K+p/2)W+2p^2(x-F-p).
\tag{30}
\]
最后一项来自 \(T_1=-2p\epsilon\) 的真实平方，不能因为t0而删除。式(29)给全部原误差，既不将W或ZG自由化，也不以该必要低式替代其余P2、PB1、mean。

## 8. 范围与原尺度下降

本篇只新增t0上的v单位及(9)、(29)两个完整原普通来源。
x、x−1、g、\(\sigma\)的付款仅在证明v0空面的中间商使用，不成为一般t0单位。原七个剩余方程仍全部保留；一般t、Delta边界及整个3+2没有因此被宣称为空。

原 \(\rho^2=\kappa\) 的自由二次规范化、已付 \(u,\kappa,\eta\) 和每个jet尺度保持不变。在取得普通1后，按基 \(1,\rho\) 取常数系数下降，和已刊完整模型相同。全文未运行任何数学程序或旧首算。
