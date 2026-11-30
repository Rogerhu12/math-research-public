# R150：一般Delta0图的整Gamma0原恢复、P2平方头付款与八个两参数来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

纯证明，零数学执行。本篇在原全单位rankH5、3+2图的准确
\[
\Delta=0,\qquad \Gamma=0
\]
上给完整两参数恢复。本文先独立保留该图中 \(6x-5=0\) 的纯原常数排除，再恢复原P2的真实V坐标。K和V零纤维在恢复代数中全部保留；本文未排空整个Gamma0，也没有运行新的FIRST。本文完成期间，全v=p图另由已登记来源实际闭合；以下纯证明不依赖或重放该计算。

## 1. 原范围和两个已经支付的覆盖头

沿用：

- [一般p可逆完整P2/N2与十个V来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，发表正文 **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [Delta0两原头的普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，正文 **12ddb641d54b4d47450bb3ddd991435f0f6f1534**，4001主提交 **08233ab66770d1515d7b0926bd5ed95e8db06b6e**。

一般p、A、c均已付，\(c=2x-1\)，\(f=2P_0\)。原P0恢复保
\[
p-xc^2+2(3x-2)A=f.
\tag{1}
\]
定义
\[
\Gamma=2p(3x-1)-A,\qquad
J_0=c(1-x)-A.
\tag{2}
\]
整t0已经由[全部C39字段、原重数和十五来源的普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)闭合，4016主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**。该文把旧真实Delta·t来源与t的普通单位拼合，已在一般原图付Delta=0；本篇仍显示Delta误差，便于直接核对来源。

前述两头完整普通证明只付
\[
(\Gamma,J_0)=(1)\quad\text{在准确Delta0原商中},
\tag{3}
\]
不付任何一个单头。

本篇取整个Gamma0。此时J0由(3)付款。原a、b、x、1−x、D、K、χ、t在开始时不被擅当单位。

## 2. 原P0与Gamma的完整恢复误差

置 \(g=3x-1\)。由(1)(2)直接得到准确普通恒等式
\[
\boxed{
9c^2\left(p-\frac x9\right)
=f+2(3x-2)\Gamma.}
\tag{4}
\]
其中 \(1+4(3x-2)(3x-1)=9c^2\)，所以未加任何新头。

记
\[
\delta p=\frac{f+2(3x-2)\Gamma}{9c^2}.
\]
则
\[
p-\frac x9=\delta p,\qquad
A-\frac{2xg}{9}=2g\delta p-\Gamma.
\tag{5}
\]
原定义本身给
\[
v=xc+p-2A,\qquad b=x-p-v.
\]
因此
\[
v-\frac{2x(3x-2)}9
=(1-4g)\delta p+2\Gamma,
\]
\[
b-\frac{2x(2-x)}3
=(4g-2)\delta p-2\Gamma.
\tag{6}
\]
所有差均已普通回到原f、Γ，不仅是点集相等。

在准确f=Γ0商中，
\[
\boxed{
p=\frac x9,\quad
A=\frac{2xg}{9},\quad
v=\frac{2x(3x-2)}9,\quad
b=\frac{2x(2-x)}3,\quad a=1-b.}
\tag{7}
\]
p旧unit付x；\(A=2pg\) 付g。没有由此支付1−x。

令
\[
R_2=24x^2-29x+9.
\]
同一准确商中
\[
J_0=-R_2/9.
\tag{8}
\]
故(3)付R2。未把(8)借到Γ非零图。

## 3. 真Delta保K自由、恢复D

保持原
\[
K=(1-x)D-F+A,
\]
\[
H_o=pxc+A(K-p/2),\qquad
L_o=c(2p-3x+2F)+2A(1+x-D),
\]
\[
\Delta=pAL_o-(2px-A)H_o.
\tag{9}
\]
直接按K、D分组，准确为
\[
\begin{aligned}
\Delta={}&-A\Gamma K+2pAJ_0D\\
&+pAc(2p-3x+2A)+2pA^2(1+x)\\
&-(2px-A)(pxc-Ap/2).
\end{aligned}
\tag{10}
\]
此式未取Γ0或f0，保完整原乘子。

将(5)–(6)恢复后，在准确f=Γ0商中令
\[
N_3=108x^3-192x^2+106x-17.
\]
(10)严格化为
\[
\boxed{
\frac{\Delta}{pA}
=-\frac{2R_2}{9}D+\frac{xN_3}{9g}.}
\tag{11}
\]
所以
\[
\boxed{
D_*(x)=\frac{xN_3}{2gR_2},\qquad
D-D_*=-\frac{9\Delta}{2pAR_2}.}
\tag{12}
\]
这里D的系数仅用已经付款的p、A、g、R2。K完全自由，没有在(10)中将 \(-A\Gamma K\) 漏掉后误作全图恢复。

取商前的全部误差由(10)的准确式和(5)–(6)的有限多项式差商返回原f、Γ、Δ。因此(12)保原厚度。

## 4. 原奇jet恢复和P2的唯一V头

原
\[
U=\ell-xw,\qquad S=r-vw,\qquad t=U/c,\qquad
q=pw+U-S
\]
保持真物理定义。未反t。原P1误差
\[
\epsilon=S-2At=\frac{fw-\frac23P_1}{c}
\tag{13}
\]
和完整原N1恒等式给
\[
w-\chi t=
\frac{N_1-\frac{UE_0}{2}-2wN_0-(K-p/2)\epsilon}{2pA},
\qquad
\chi=-\frac{H_o}{pA}.
\tag{14}
\]
Gamma0的准确恢复下
\[
\boxed{
\chi=\frac{8-15x}{2g}-\frac{9K}{x}.}
\tag{15}
\]
这里χ可以为零，不能沿用只在 \(v=p,\Delta=0\) 图上支付的χ。

于是
\[
w=\chi t,\quad
q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t.
\tag{16}
\]
实际E1仍由
\[
pAE_1-(2px-A)N_1=2\Delta t
\]
连同已刊低源误差返回；(12)在本图消去Δ，不需要tunit。

按原E0/N0恢复
\[
\begin{aligned}
F&=(1-x)D-K+A,\qquad h=D-a,\\
e&=2xF-xp-(b+v)D-A,\\
k&=-4A(F-p)-4(xp-A)D+2ce,\\
j&=e-av-k,\quad M=2F-ax-bD-e,\\
s&=M-ap-bh-j,\quad W=j-vh,\quad Z_G=s-2ph.
\end{aligned}
\tag{17}
\]
完整误差保持 \(e-e_*=-E_0/2\)、\(k-k_*=4N_0-cE_0\)。

已刊真P2在该准确低源恢复中为
\[
\boxed{
\frac{P_2}{3}
=A Z_G+(A-c/2)W+pAD-3xp^2+c(v-p)V,\quad V=t^2.}
\tag{18}
\]
特别
\[
v-p=\frac{x(6x-5)}9.
\tag{19}
\]
先证明整个6x−5零面空，才可从(18)恢复V。

## 5. 整个 \(6x-5=0\) 面的准确原值

取准确 \(6x-5=0\) 商。由于6是QQ单位，不是选择某个代数根，整个原厚度仍由线性面理想保留。式(7)(12)给
\[
x=\frac56,\quad c=\frac23,\quad
p=v=\frac5{54},\quad A=\frac5{18},
\]
\[
b=\frac{35}{54},\quad a=\frac{19}{54},\quad D=\frac5{54}.
\tag{20}
\]
D值来自整个Γ0的(12)，没有反1−x来恢复一般Γ0图。

该面v=p，故(18)的V项自动为零。直接代原P2偶部分，或在本准确面使用[整个v=p、Delta0的原恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-equal-v-p-entire-eight-linear-square-source-recovery.md)中的原恒等式（4017主提交 **1ac3828480cd132f54b022593f61920999c80608**），得到
\[
\frac{P_2}{3}
=p\left[K-\frac c4\left(2(1-x)D-Q\right)\right],
\quad Q=12x^3-10x^2+3.
\]
p已付，因此准确恢复
\[
K=-\frac{481}{972},\qquad
F=\frac{383}{486},\qquad
\chi=\frac{173}{45}.
\tag{21}
\]
取商前K的误差仍为P2/(3p)，不是额外方程。

同一原(17)给
\[
e=\frac{865}{972},\quad
k=\frac{2135}{4374},\quad
j=\frac{1615}{4374},\quad
M=\frac{971}{2916},
\]
\[
h=-\frac7{27},\quad
s=\frac{217}{2187},\quad
Z:=D^2-D+a/2=\frac{67}{729}.
\tag{22}
\]
t、V没有被设成零，原T1/q/r/w仍全保。

## 6. 两个完整原来源消V并返非零常数

本节的两条式子均直接来自原五行和完整mean，不用只在t0成立的公式。

原TB给
\[
\boxed{
P_B=P_{B,0}+\frac32(1-D)w^2,\qquad
P_{B,0}=(D-1)^3-\frac{3D-2}{2}b.}
\tag{23}
\]
原mean的B常数准确为
\[
\boxed{
\frac{E_B}{2}
=D(2F-x)-M-Z-\frac c2w^2-wU.}
\tag{24}
\]
例如完整B坐标展开为
\[
E_B=2D-a+w^2-2Dx-2M-2w\ell-2D^2+4FD,
\]
再用 \(\ell=xw+U\) 才得到(24)，没有漏掉 \(w\ell\)。

在准确低源商中 \(w=\chi t,\ U=ct\)。置
\[
E_{B,0}=D(2F-x)-M-Z.
\]
由(23)(24)得到不除V或χ的完整普通组合
\[
\boxed{
3(1-D)\chi\,\frac{E_B}{2}
+c(\chi+2)P_B
=3(1-D)\chi E_{B,0}
+c(\chi+2)P_{B,0}.}
\tag{25}
\]
两边所有V项精确抵消；取商前只另加(14)中的
\(w-\chi t\) 乘有限差幂，仍是原N1/P1/E0/N0的普通误差。

代(20)–(22)，
\[
P_{B,0}=-\frac{7441}{39366},\qquad
E_{B,0}=-\frac{4673}{13122},
\]
\[
3(1-D)\chi=\frac{8477}{810},\qquad
c(\chi+2)=\frac{526}{135}.
\]
因而(25)准确返回
\[
\boxed{
3(1-D)\chi\,\frac{E_B}{2}
+c(\chi+2)P_B
=-\frac{47440953}{10628820}\in\mathbb Q^\times.}
\tag{26}
\]
这是两个真实原源的非零有理常数，不依赖t或V。所有代入差已经由(4)–(6)、(12)–(14)、(18)以及 \(6x-5\) 的普通差商回填。

因此整个面普通空：
\[
\boxed{1\in I_{\rm original}+(\Delta,\Gamma,6x-5).}
\tag{27}
\]
这付 \(6x-5\) 在整个准确Δ0、Γ0原商中的单位。它没有被付到一般Γ非零图，也未用于修改任何此前已交付FIRST支持。

## 7. 真P2平方坐标恢复，保所有K和零纤维

现在(19)的 \(v-p\) 确已付，因为x、6x−5都已付。令
\[
\mathcal E(x,K)
=A Z_G+(A-c/2)W+pAD-3xp^2
\tag{28}
\]
完全使用同一(7)(12)(17)实际值，定义
\[
\boxed{
V_\Gamma(x,K)=-\frac{\mathcal E(x,K)}{c(v-p)}.}
\tag{29}
\]
原(18)精确给
\[
\boxed{
V-V_\Gamma=\frac{P_2}{3c(v-p)}}
\tag{30}
\]
在已恢复低源商中。取商前另保原P2的
\(2wP_1+\frac32f(h-w^2)\) 和(13)的S误差，全部分母仍只有已付p/A/c与本图v−p。

由于D只依x、各偶坐标(17)对K至多一次，\(\mathcal E\)对K至多一次。直接分组还给
\[
\boxed{[K]\mathcal E=2xc(1-x)-p.}
\tag{31}
\]
这个系数没有被反演，也不作为新的单位。故VΓ为K的仿射函数，允许其值为零。

令真正系数环为
\[
\mathscr R_\Gamma=
\mathbb Q\!\left[x,\frac1{x c g R_2(6x-5)}\right][K].
\]
完整恢复代数使用
\[
\mathscr B=
\mathscr R_\Gamma[t]/(t^2-V_\Gamma(x,K)).
\]
它在1,t基上自由，保 \(V_\Gamma=0\) 的整个幂零纤维；没有把系数环扩到整个QQ(x)后漏掉未知x纤维。K完全自由，χ、D−1、1−x均未反演。虽然4016在原完整理想中已付t单位，此恢复环仍不先删t0纤维。

## 8. 全十五真值与八个两参数原来源

在(29)的自由二次代数上继续使用原五行
\[
T_0=(p\epsilon^2;\,1+v\delta),\quad
T_1=(-2p\epsilon+q\epsilon^2;\,w+r\delta),
\]
\[
T_2=(p+q\epsilon+s\epsilon^2;\,h+j\delta),\quad
T_B=(1+w\epsilon+h\epsilon^2;\,0),
\]
\[
T_{B,1}=(v+r\epsilon+j\epsilon^2;\,k\delta)
\]
以及完整原D/P/N/mean定义。没有换成任意抽象矩阵，N2仍保 \(B_N(T_0,T_2)+N(T_1)\)。

七个准确恢复零项是
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1].
\]
剩余八个原值固定为
\[
\boxed{
[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].}
\tag{32}
\]
它们都是实际x、K有理函数，分母只来自
\[
\boxed{x,\quad c,\quad 3x-1,\quad R_2,\quad 6x-5}
\tag{33}
\]
和非零有理常数。每个来源从自由二次代数的两个基系数形成，不选择t平方根。

此前完整十V模型已经证明这八源在代入VΓ前均为V仿射。P/N对Gram总次数至多3，mean至多2；各偶坐标及每个奇坐标的t系数都对K至多一次，VΓ亦至多一次。因此清除仅x的实际分母后，P/N来源的K次数至多4，三个mean来源的K次数至多3。

这个次数界仅控制完整来源，不先作泛域gcd或删除某个K零纤维。本文未为八源运行任何程序，未称它们的理想已返1。

## 9. 完成范围和原下降

新增完整结论为：

1. 准确Δ0、Γ0的同x/K两参数原恢复，所有f/Γ/Δ误差可普通回填；
2. 整个 \(6x-5=0\) 面由两个原PB/EB来源返非零常数；
3. 原P2的V头 \(c(v-p)\) 付款及同一自由二次恢复；
4. 全八个两参数原来源和K次数界，仍保所有未知K及V0/t0厚度。

由第1节所引4016的整t0普通排除和真实Delta·t来源，Delta已经属于一般原理想，因此本篇准确Delta0、Gamma0恢复直接覆盖一般原图的整个Gamma0面。本篇没有用Γ非零图的任何额外头，也没有把恢复代数中保留的V0纤维当成新的原解。

原u/κ/η尺度及 \(\rho^2=\kappa\) 规范化继续按已刊自由基常数系数下降。本篇没有排除整个Γ0、一般3+2或普通ISP，也没有改动已交的C39或v=p单x静态源码。
