# R150：整J0边界的chi零面由真实PB/EB和十阶常数伴随普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯手证明，数学程序执行0次。本篇在原全单位 rankH5、3+2 的整个
\[
J_0=c(1-x)-A=0
\]
图上证明
\[
\boxed{1\in(I_{\rm original},J_0,\chi).}
\tag{1}
\]
因此chi只在该J0图中成为原单位。Gamma0、一般Gamma非零图以及整个3+2没有被此结论排空；本篇不更改任何已经交付的FIRST源码或支持。

## 1. 已付模型与原分母

使用[整个J0两参数原恢复及首一PB三次](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-two-parameter-original-recovery-and-monic-PB-cubic.md)，不可变blob
**653560e9ec8a8ad5de58227378e047949e311f86**，8837B。

该文由完整P0/J0/Delta及原低jet误差恢复
\[
y=1-x,\quad c=2x-1,\quad
B=8x^2-11x+4,\quad R_2=24x^2-29x+9,
\]
\[
A=cy,\quad p=cB,\quad v=2c^3,\quad b=x-p-v,\quad a=1-b,
\]
\[
K=\frac{BH_4}{2yR_2},\qquad
\chi=-\frac{2(4x^3-5x+2)}{yR_2},
\tag{2}
\]
其中
\[
H_4=-112x^4+278x^3-263x^2+110x-17.
\]
本图实际已付的支持仅为
\[
c,\ y,\ B,\ R_2,\ 3x-2.
\tag{3}
\]
原p、A、u、κ、η也均有既刊普通单位来源。尤其没有先反chi或x。

原t已由4016整个t0排除支付，但本证明不把t或V设成0。完整奇jet仍满足
\[
w=\chi t,\quad U=ct,\quad S=2At,\quad
q=(p\chi+c-2A)t,\quad r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t,
\]
连同前稿P1/N1/E0/N0的完整误差。

## 2. chi0只给首一二次，不选根

准确多项式分解为
\[
4x^3-5x+2=(2x-1)(2x^2+x-2).
\]
令
\[
q_2=2x^2+x-2.
\]
则在已恢复J0商中
\[
\boxed{q_2=-\frac{yR_2}{2c}\chi.}
\tag{4}
\]
系数都是(3)的已付原单位。取商前的差只来自前稿已显示的f、J0、Delta和奇偶恢复误差，按有限差幂普通回填。

因此待排的整个chi0面进入完整首一商
\[
\mathbb Q[x]/(q_2/2),\qquad x^2=1-x/2.
\tag{5}
\]
它以1,x为自由基；没有挑选两个共轭值中的一个。

在该准确商中，由原(2)给
\[
\boxed{
p=54x-42,\quad A=4x-3,\quad
v=44x-34,\quad b=76-97x,\quad a=97x-75.}
\tag{6}
\]

## 3. K、F与真实mean坐标的普通恢复

原
\[
H_o=pxc+A(K-p/2),\quad
L_o=c(2p-3x+2F)+2A(1+x-D)
\]
保
\[
\chi=-H_o/(pA),\qquad
\Delta=pAL_o-(2px-A)H_o.
\]
在J0商中已有准确
\[
L_o=c(2p-3xc-2K).
\]
故在chi0面上，原Delta给
\[
K=p-\frac32xc.
\tag{7}
\]
完整误差是
\[
K-\left(p-\frac32xc\right)
=-\frac{\Delta}{2cpA}
+\frac{2px-A}{2c}\chi
\]
加已刊f/J0恢复误差；没有新的头。

将(5)(6)代入，得到
\[
\boxed{
K=57x-45,\qquad
F=(1-x)D-53x+42.}
\tag{8}
\]
由真E0/N0偶恢复而非任意矩阵，
\[
e=2xF-xp-(b+v)D-A,\qquad
M=2F-ax-bD-e.
\]
完整二次商内准确化为
\[
\boxed{
e=(56x-44)D+202x-157,}
\]
\[
\boxed{
M=(39x-30)D+144-\frac{369}{2}x.}
\tag{9}
\]
另记
\[
Z=D^2-D+a/2.
\]
这些式子仅有非零有理数分母；前稿的E0真实符号和全部误差均保留。

## 4. 两条真正原来源，保其它奇jet

chi0只令 \(w=0\)。U、S、q、r、ell、t及完整T1均没有被设成0。

完整原公式是
\[
P_B=(D-1)^3-\frac{3D-2}{2}b+\frac32(1-D)w^2,
\]
\[
\frac{E_B}{2}=D(2F-x)-M-Z-\frac c2w^2-wU.
\tag{10}
\]
所以在准确chi0恢复中，两条真实源恰为
\[
\boxed{
P(D)=D^3-3D^2+\frac{291x-222}{2}D+75-97x,}
\]
\[
\boxed{
E(D)=(1-2x)D^2+(115-146x)D+136x-\frac{213}{2}.}
\tag{11}
\]
P是原PB，E是原EB/2；V及t在这两个原式中精确不出现，不是把模型改成t0。

取商前，PB−P、EB/2−E的每项差均属于已列原恢复理想加chi。这里的q2化简也有普通商和余式，未使用仅逐点成立的代数值。

## 5. 整二次域上的mod5手工短除

q2的判别式为17，模5为2，非平方；其首一化在F5上不可约。因此
\[
\mathbb F_{25}=\mathbb F_5[x]/(q_2)
\]
是域，完整关系为
\[
x^2=1+2x.
\tag{12}
\]
原(11)的所有有理分母只有2，故可合法模5，得到
\[
\overline E=(1-2x)D^2+4xD+(1+x),
\]
\[
\overline P=D^3+2D^2+(4+3x)D+3x.
\tag{13}
\]

记 \(u=1-2x=1+3x\)。直接由(12)得
\[
u^{-1}=4+4x.
\]
在整个二次域上，模E的D平方和立方为
\[
D^2=(4+2x)D+(2+4x),
\]
\[
D^3=(2+3x)D+(1+x).
\tag{14}
\]
因此
\[
\boxed{\overline P\bmod\overline E=4D+2x
=4(D-2x).}
\tag{15}
\]
再直接代入同一域中的形式元素2x，
\[
\boxed{\overline E(2x)=2\ne0.}
\tag{16}
\]
(16)不是选择某个原x根，而是F25内的恒等式。

可更明确地记录整个有限域Bezout：
\[
\overline P=(D+1+2x)u^{-1}\overline E+(4D+2x),
\]
\[
\overline E=u(D+1)(D-2x)+2.
\]
所以
\[
\boxed{
2=[1+4(D+1)(D+1+2x)]\overline E
-4u(D+1)\overline P.}
\tag{17}
\]
其E乘子D度不超过2、P乘子不超过1，正好落在下一节固定矩阵的列范围内。

全部(12)–(17)为纯手有限乘法；未执行任何程序。

## 6. 固定10阶QQ矩阵及真实ordinary常数

在 \(\mathbb Q[x]/(q_2/2)\) 上，固定十列
\[
E,\ xE,\ DE,\ xDE,\ D^2E,\ xD^2E,\
P,\ xP,\ DP,\ xDP.
\tag{18}
\]
逐列仅用首一式 \(x^2+x/2-1\) 化简，按固定十行
\[
1,x,D,xD,D^2,xD^2,D^3,xD^3,D^4,xD^4
\tag{19}
\]
取系数，形成完全确定的有理常数矩阵 \(\mathsf M\)。

这不是待求参数矩阵。原(11)已给其每个系数的完整定义，分母为2的幂，因此mod5合法。

若模5十列有F5线性关系，整理成F25上的
\[
A(D)\overline E+B(D)\overline P=0,
\qquad \deg_D A<3,\quad \deg_D B<2.
\]
由(15)–(17)两式互素，E整除B，故B=0，再A=0。因此十列独立，
\[
\boxed{\delta=\det\mathsf M\in\mathbb Q^\times.}
\tag{20}
\]
这里同时保留两个共轭根，没有把某个复嵌入的非零值当作整域单位。

令
\[
\lambda=\operatorname{adj}(\mathsf M)(1,0,\ldots,0)^T.
\]
按(18)分组，定义
\[
\mathcal A=(\lambda_0+\lambda_1x)
+(\lambda_2+\lambda_3x)D
+(\lambda_4+\lambda_5x)D^2,
\]
\[
\mathcal B=(\lambda_6+\lambda_7x)
+(\lambda_8+\lambda_9x)D.
\]
矩阵恒等式保证
\[
\mathcal A E+\mathcal B P-\delta
\]
被q2普通整除。定义其完整商
\[
\mathcal C=\frac{\mathcal A E+\mathcal B P-\delta}{q_2}
\in\mathbb Q[x,D].
\]
于是得到确定普通身份
\[
\boxed{
\mathcal A E+\mathcal B P-\mathcal Cq_2=\delta.}
\tag{21}
\]
伴随和商只作有限代数定义；本篇未执行矩阵或生成系数payload。δ非零已由手工mod5证明，除δ只是除一个非零有理常数。

## 7. 回到原PB/EB、chi及完整厚度

由(4)、(7)–(11)，E、P、q2分别是原EB/2、原PB、chi的已付单位倍，另加完整P0/J0/Delta/P1/N1/E0/N0恢复误差。

把这些准确差逐项代回(21)，先只清(3)的实际原分母，再除非零有理数δ，便得
\[
1\in(I_{\rm original},J_0,\chi).
\]
因此存在完整普通表示
\[
1=I_\chi+\chi V_\chi,\qquad
I_\chi\in(I_{\rm original},J_0),
\]
从而chi在整个J0原商中为单位。

没有用radical取根、选一个共轭或删去原nil。q2是由chi的准确原标签得到；矩阵(18)以整个首一二次商为自由模，最后(21)已经在普通多项式环中回填，所以原厚度全部保留。

此结论只支付J0图的chi。它为该图的后继原来源提供一个单位，不改变Gamma0已固定输入，也不宣称整个J0或一般3+2已空。普通ISP仍未完成。
