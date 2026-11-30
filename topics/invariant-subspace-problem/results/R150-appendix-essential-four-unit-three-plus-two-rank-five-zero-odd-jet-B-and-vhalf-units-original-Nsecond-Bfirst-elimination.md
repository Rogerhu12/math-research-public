# R150：全单位3+2零奇jet面的两个原头付款与N2/B第一jet普通合成

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇在准确t0图中由原P差支付 \(K+p/2\)，完整排除 \(1-2v=0\)，随后以同一原N2/B第一jet给可逆头下的普通合成。不把这些单位迁移到一般t，不宣称整个t0为空。

本稿沿用修订后的真mean约定
\(E_0=2\{2xF-xp-(b+v)D-A-e\}\)。
未发表初稿 **3557dd38a06eb982b25bb48c949d0997ad9c0bde** 从前稿继承的E0误差反号，现已同时修正(4)、(13)、其未恢复mean式及(21)；各模原E0的付款结论不变。旧blob保历史，零数学执行。

## 1. 同一原源与范围

采用以下完整来源：

- [全P2/N2与十行模型](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [t0双参数与真实子式](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-two-parameter-original-recovery-and-full-rank-cover.md)，**9563ee01e55ee977bab4765a1f10f302c5be20b5**；
- [D0、Dhalf、W0整面排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-B-critical-faces-and-W-zero-ordinary-exclusion.md)，**0e45ac3e8208426b07d354c570e0c9767fd02c03**；
- [原N极化与整个v0排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-v-zero-ordinary-exclusion-and-Npolar-recovery.md)，**f512b0eace550639cceb3c4e5374ec26df17bf8f**。

继续准确记
\[
c=2x-1,\quad a+b=1,\quad p=x-b-v,\quad A=x^2-b/2-v,
\]
\[
Z=D^2-D+a/2,\quad h=D-a,\quad
W=j-vh,\quad Z_G=s-2ph,
\]
\[
K=(1-x)D-F+A,\quad B=K+p/2,\quad L=A-Z,
\]
\[
R_B=(1-D)x-F+Z+p/2,\quad
\delta=D-x,\quad \zeta=1-2v.
\tag{1}
\]
这里B是显示的标量头，不是原B支撑点或理想。

在同一t0原商中，p、A、c及
\[
T=x+D-1,\quad 3D-2,\quad D,\quad 2D-1,\quad Z,\quad W,\quad v
\tag{2}
\]
均由上述已完成普通返回付款。x、\(1-2v\)、\(D-x\)、B此刻不预设为单位。

前稿给出完整原组合
\[
R_B=\frac{N_{B,1}-2vN_B-\frac{E_B}{2}(W+k)}W
\tag{3}
\]
以及
\[
\begin{split}
\mathcal E_N:=L-2vB={}&
-4N_0+4N_B-2(p+h)R_B\\
&+(p+h+v-\tfrac12)(E_0-E_B).
\end{split}
\tag{4}
\]
所以二者是同一原来源理想中的实际普通元素。定义本身精确给
\[
B=\delta+L+R_B,\qquad
\epsilon:=\delta-\zeta B=-\mathcal E_N-R_B.
\tag{5}
\]
本篇所有后继替换都保这两个实际误差。

## 2. 原P差直接支付B

准确t0原值为
\[
2P_0=2x^3-3x(b+2v)+b+3v,\qquad
2P_B=2(D-1)^3-(3D-2)b .
\]
令
\[
Q=6x^2-2x-2+3b.
\]
直接展开得到未取任何原方程零商前的普通身份
\[
\boxed{
2(P_0-P_B)=p+(3c-1)L+\delta Q+2\delta^2-2\delta^3.}
\tag{6}
\]

为显示完整付款，定义
\[
H_B=2v(3c-1)+\zeta Q+2\zeta^2B-2\zeta^3B^2,
\]
\[
R_\delta=Q+2(\delta+\zeta B)
-2(\delta^2+\delta\zeta B+\zeta^2B^2).
\tag{7}
\]
将 \(L=2vB+\mathcal E_N\)、
\(\delta=\zeta B+\epsilon\) 代入(6)，各差幂准确给
\[
\boxed{
2(P_0-P_B)=p+BH_B+(3c-1)\mathcal E_N+\epsilon R_\delta.}
\tag{8}
\]
因p已付，
\[
\boxed{
B\left(-\frac{H_B}{p}\right)
=1-\frac{2(P_0-P_B)}p+
\frac{(3c-1)\mathcal E_N+\epsilon R_\delta}{p}.}
\tag{9}
\]
式(3)、(4)、(5)把右侧误差全部返原P/N/mean。因此B在整个t0原商中有显示的普通逆；无须先假定某个泛域或选取B的根。

也可直接读出准确B0面的简短矛盾：由(4)、(5)得L0、D=x，故 \(v=c/2\)；此时(6)变成 \(2(P_0-P_B)=p\)，与p单位相斥。但本篇采用(9)，已经保整个原商及全部厚度。

## 3. 完整排除 \(\zeta=1-2v=0\)

在准确普通商 \(\mathcal I_t+(\zeta)\) 中，
\[
v=1/2,\qquad \delta=-\mathcal E_N-R_B=0,
\]
所以 \(D=x\)。这一步来自(5)，没有反演\(\zeta\)或使用未付的新头。

此时原P差直接给
\[
\boxed{
b=6x^2-9x+\frac72.}
\tag{10}
\]
具体地，\(b\) 与右侧的差等于 \(2P_B-2P_0\)，再加由D−x、v−1/2产生的普通差商。因此(10)保持同一原来源。

由真实坐标定义和(3)，其余值为
\[
p=-6x^2+10x-4,\qquad
A=-2x^2+\frac92x-\frac94,
\]
\[
Z=-2x^2+\frac72x-\frac54,\qquad
F=-6x^2+\frac{19}{2}x-\frac{13}{4}.
\tag{11}
\]
最后F是 \(R_B=0\) 的原恢复，不是另设自由变量。

定义
\[
Q_2=16x^2-25x+10,\qquad
Q_3=-24x^3+52x^2-39x+10.
\]
原PB与真实mean差准确化为
\[
\boxed{4P_B=-cQ_2,}
\tag{12}
\]
\[
\boxed{\frac{E_B+E_0}{2}=Q_3.}
\tag{13}
\]
这里(13)可从未恢复的精确式
\[
\frac{E_B+E_0}{2}
=T(2F-x)+v(x-D)-A-Z
\]
直接代入(10)–(11)；并不删除原D项。仅用此前c单位即可由(12)付Q2。

令 \(J=43x-30\)，有普通身份
\[
\boxed{32Q_3+(48x-29)Q_2=-J,}
\]
\[
\boxed{1849Q_2-(16J-115)J=640.}
\tag{14}
\]
故(12)、(13)和(14)普通返非零常数，完整结论为
\[
\boxed{1\in\mathcal I_t+(1-2v).}
\tag{15}
\]
整个\(\zeta0\)面的幂零厚度保留，未依赖某个x根或约化商。

结合(9)、(5)，在原t0商中
\[
\delta=\zeta B.
\]
因此新完成的条件单位为
\[
\boxed{
B=K+p/2,\qquad 1-2v,\qquad D-x.}
\tag{16}
\]
它们只在t0付款。特别不由(16)付款x或一般图的单个Schur头。

## 4. 原B第一jet的另一个可逆系数

定义真实标量
\[
\mathcal Q_B=
2Z(1-x+D)+(2D-1)(2F-3D).
\tag{17}
\]
前稿的完整B第一jet为
\[
P_{B,1}-3vP_B=3\{(Z-D+1/2)W+Zk\},
\]
\[
\frac{E_{B,1}-vE_B}{2}
=(1-x+2F-2D)W+(2F-3D)k-vZ.
\]
消k只乘Z，不先取零商，得到
\[
\boxed{
\begin{split}
J_B:=\mathcal Q_BW-2vZ^2={}&
Z(E_{B,1}-vE_B)\\
&-\frac23(2F-3D)(P_{B,1}-3vP_B).
\end{split}}
\tag{18}
\]
因此在整个t0原商中
\[
\mathcal Q_BW=2vZ^2.
\]
右侧v、Z已由真实原闭面付款，W亦已付，所以
\[
\boxed{\mathcal Q_B^{-1}=\frac{W}{2vZ^2}}
\quad\pmod{\mathcal I_t}.
\tag{19}
\]
这是真实原乘子关系，不把一个系数非零当成自动单位。

## 5. N2和B第一jet的完整普通合成

原N2保 \(T_1=-2p\epsilon\) 的贡献，前稿准确给
\[
N_2=BW-C_N+\mathcal R_N,
\tag{20}
\]
其中
\[
C_N=\frac{pZ}{2}-2p^2(x-F-p),
\]
\[
\begin{split}
\mathcal R_N={}&
2hN_0-2pN_B+p(p+h)R_B\\
&+p\left(\frac{p+h+v}{2}-\frac14\right)E_B
+\frac{Z_G+W}{2}E_0.
\end{split}
\tag{21}
\]
由(9)，若需要恢复W，其完整误差为
\[
\boxed{
W-\frac{C_N}{B}=\frac{N_2-\mathcal R_N}{B}.}
\tag{22}
\]
W仍须等于同一个实际 \(j-vh\)，不能把(22)当作自由指定W后删去其它来源。

将(20)与(18)合成，得到另一个无新分母的实际普通源
\[
\boxed{
2vZ^2B-\mathcal Q_B C_N
=\mathcal Q_B(N_2-\mathcal R_N)-B J_B.}
\tag{23}
\]
其两向性也是准确的：在其它原低源及B第一jet保留时，
\(J_B,\mathcal R_N\) 已是原理想元素；\(\mathcal Q_B\) 已由(19)付款，所以用(23)替换N2与保留N2生成相同的普通局部理想。这里不从平方、范数、泛域或某个单根推断两向性。

因此既有七个剩余真源仍可完整保留为
\[
P_2,\ P_{B,1},\ N_2,\ N_B,\ E_2,\ E_B,\ E_{B,1},
\]
也可仅将N2换成(23)左侧，并用显示的普通乘子往返。所有actual分母仍来自此前支付的原尺度和本篇显示单位，未删除任何未知x纤维。

## 6. 完成范围

本篇支付t0原图中的B、\(1-2v\)、\(D-x\)、\(\mathcal Q_B\)，并给出(8)、(18)、(23)三个完整原普通身份。所有准确面恢复均通过有限差幂回填，原自由扩张 \(\rho^2=\kappa\) 在取得普通1后按基 \(1,\rho\) 的常数系数下降，和完整3+2模型相同。

尚未给这七源的整个普通1，也未关闭一般3+2。全文没有运行数学程序、重放旧首算或增加数值验证门。
