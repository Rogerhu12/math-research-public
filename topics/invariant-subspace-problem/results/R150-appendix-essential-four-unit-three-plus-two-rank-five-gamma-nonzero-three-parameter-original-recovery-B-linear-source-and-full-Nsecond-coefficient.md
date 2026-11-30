# R150：一般 Gamma 非零图的三参数原恢复、真实 B 源线性 K 组合和完整 N2 平方系数

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯证明，数学程序执行0次。本文在原全单位 rankH5、3+2 图的
\[
\Gamma\ne0,\qquad v-p\ne0
\]
开图上恢复完整三参数模型；所有写出的非零条件均表示原普通定位，不作点集删根。

整个 t0 已由4016原 ordinary 返回闭合，因此真实 Delta·t 来源已付
\(\Delta\in I_{\rm original}\)。整个 \(v=p,\Delta=0\) 又已由4019完整十五来源实际返回（run46400560268/job141785650229，0.113919896s，普通证书
78bbef5479938e145c20820b0b78ee20a331fad4bf834a9392b3716d067399ce）。
本文仍把 \(v-p\) 单位明确列入范围，不把 Gamma0 的某个单头移入此图。

本篇没有新 FIRST，没有排空 Gamma 非零图。新增内容是完整普通恢复、一个真实 B 源组合和可直接使用的 N2 低次公式。

## 1. 原定义和已有实际来源

使用：

- [一般p可逆完整P2/N2与十个V来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**，主提交 **1ffc96d95d8bea3010a33588905400c2f505e313**；
- [Delta两个原头的普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-boundary-two-original-heads-ordinary-cover.md)，blob **12ddb641d54b4d47450bb3ddd991435f0f6f1534**，主提交 **08233ab66770d1515d7b0926bd5ed95e8db06b6e**；
- [整个t0的全部C39字段、原重数和原十五源排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**。

真物理定义保
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b.
\]
一般 p、A、c 均有已刊原单位来源。记
\[
f=2P_0,\quad
p-xc^2+2(3x-2)A=f,\quad
\Gamma=2p(3x-1)-A.
\tag{1}
\]
恒等式
\[
v=xc+p-2A,\qquad v-p=xc-2A
\tag{2}
\]
直接来自定义，不依赖 f=0。

## 2. 不反x的 gamma 参数与完整P0误差

令
\[
g=3x-1,\qquad \gamma=\Gamma/c^2.
\]
准确普通式为
\[
\boxed{
\Gamma=c^2(2xg-9A)+2gf.}
\tag{3}
\]
因此取准确 f=0 商时，
\[
\boxed{
A=\frac{2xg-\gamma}{9},\quad
p=\frac{x+2(3x-2)\gamma}{9},}
\]
\[
\boxed{
v=\frac{2x(3x-2)+2g\gamma}{9},\quad
b=\frac{2[x(2-x)-c\gamma]}3,\quad a=1-b.}
\tag{4}
\]

完整取商前误差是
\[
A-A_*=\frac{2g}{9c^2}f,\qquad
p-p_*=\frac{f}{9c^2},
\]
\[
v-v_*=\frac{1-4g}{9c^2}f,\qquad
b-b_*=\frac{4g-2}{9c^2}f.
\tag{5}
\]
这里 \(\gamma=\Gamma/c^2\) 始终是真原参数，不把它换成独立选根。

令
\[
R_2=24x^2-29x+9,\qquad J_0=c(1-x)-A.
\]
在(4)的准确商中
\[
\boxed{J_0=\frac{\gamma-R_2}{9},\qquad
v-p=\frac{x(6x-5)+2\gamma}{9}.}
\tag{6}
\]
取商前两个差分别为
\[
-\frac{2g}{9c^2}f,\qquad -\frac{4g}{9c^2}f.
\]

本图只需支付
\[
c,\quad \gamma,\quad
P_\gamma:=x+2(3x-2)\gamma,\quad
A_\gamma:=2xg-\gamma,\quad
L_\gamma:=x(6x-5)+2\gamma.
\tag{7}
\]
其中 Pγ=9p、Aγ=9A、Lγ=9(v−p) 在准确商中；所有误差由(5)保留。x、1−x、g、R2、J0都未被反演。

## 3. 真Delta完整恢复K，保D所有纤维

保持原
\[
K=(1-x)D-F+A,\quad
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),
\quad
\Delta=pAL_o-(2px-A)H_o.
\]
将K、D分组，完全准确为
\[
\boxed{\Delta=-A\Gamma K+2pAJ_0D+\mathcal D_0,}
\tag{8}
\]
其中
\[
\mathcal D_0
=pAc(2p-3x+2A)+2pA^2(1+x)
-(2px-A)(pxc-Ap/2).
\tag{9}
\]
因本图 AΓ 已付，定义
\[
\boxed{
K_*=\frac{2pAJ_0D+\mathcal D_0}{A\Gamma}.}
\tag{10}
\]
取商前
\[
\boxed{K-K_*=-\frac{\Delta}{A\Gamma}.}
\tag{11}
\]
随后代(4)时，全部额外差由(5)有限多项式差商返回f。

K*对D至多一次，D没有被反演。J0=0仍完整保留；特别(10)没有将D系数当作单位。Gamma0是另一个独立原图，不在本式的定位范围内。

## 4. 原平方坐标恢复与全十五真值

原偶坐标依次为
\[
F=(1-x)D-K+A,\quad h=D-a,
\]
\[
e=2xF-xp-(b+v)D-A,\quad
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\quad M=2F-ax-bD-e,
\quad s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\tag{12}
\]
完整原误差是 \(e-e_*=-E_0/2\)、\(k-k_*=4N_0-cE_0\)。

原
\[
U=\ell-xw,\quad S=r-vw,\quad t=U/c
\]
和
\[
\epsilon=S-2At=\frac{fw-\frac23P_1}{c}
\]
给
\[
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA},
\qquad
\chi=-H_o/(pA).
\tag{13}
\]
故准确低源商中
\[
w=\chi t,\quad q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad\ell=(x\chi+c)t.
\tag{14}
\]

完整P2给
\[
\frac{P_2}{3}
=\mathcal E+c(v-p)V,\quad
\mathcal E=A Z_G+(A-c/2)W+pAD-3xp^2,\quad V=t^2.
\tag{15}
\]
现在 c(v−p) 确有原单位来源，定义
\[
\boxed{
V_*=-\frac{\mathcal E}{c(v-p)},\qquad
V-V_*=\frac{P_2}{3c(v-p)}.}
\tag{16}
\]
取商前继续保原 \(2wP_1+\frac32f(h-w^2)\)、epsilon和偶恢复误差。

\(\mathcal E\) 对D、K分别为仿射，故(10)以后V*对D至多一次。其K系数
\[
[K]\mathcal E=2xc(1-x)-p
\]
没有被反演。

真正系数环可取
\[
R_*=\mathbb Q\left[x,\gamma,
\frac1{c\gamma P_\gamma A_\gamma L_\gamma}\right][D],
\]
再作自由二次扩张
\[
R_*[t]/(t^2-V_*).
\tag{17}
\]
它完整保留V*=0的自由幂零纤维；t的原单位只用于将来原支持付款，未在形成十五源前删去这些纤维。

原五行仍是
\[
T_0=(p\epsilon^2;1+v\delta),\quad
T_1=(-2p\epsilon+q\epsilon^2;w+r\delta),
\]
\[
T_2=(p+q\epsilon+s\epsilon^2;h+j\delta),\quad
T_B=(1+w\epsilon+h\epsilon^2;0),
\]
\[
T_{B,1}=(v+r\epsilon+j\epsilon^2;k\delta).
\]
真迹、D、P、N、mean均沿前文原定义；特别N2保完整 \(B_N(T_0,T_2)+N(T_1)\)。

七个恢复零源仍为
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1],
\]
八个剩余实际来源为
\[
[P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].
\tag{18}
\]
它们清除实际x、gamma分母后均为D多项式；一般P/N次数至多4，三个mean次数至多3。第6节还把N2的真实D次数降低到至多3。没有对任一多项式先截断次数或删去头零纤维。

## 5. 真实B三个来源的线性K组合

本节先不取Gamma非零，适用于同一原punit低源模型。设
\[
Z=D^2-D+a/2,
\]
\[
\mathcal P_B=(D-1)^3-\frac{3D-2}{2}b,
\]
\[
\mathcal E_B=D(2F-x)-M-Z,
\]
\[
\mathcal N_B=(F-x)Z+(1/2-D)M+pD/2+s/4.
\tag{19}
\]
这些是原式的实际偶部分，不是把物理参数改成t0。

由完整原乘法可直接展开
\[
\boxed{P_B=\mathcal P_B+\frac32(1-D)w^2,}
\]
\[
\boxed{\frac{E_B}{2}
=\mathcal E_B-\frac c2w^2-wU,}
\]
\[
\boxed{
N_B=\mathcal N_B+
\left[x(3/2-D)-F/2\right]w^2
+(3/2-D)wU-wS/2.}
\tag{20}
\]
为明确N的全部D项来源，
\[
\tau(T_BD_{\rm op}T_B)=2pD+s+2wq-2pw^2,
\]
\[
\tau(\mathbf dT_B)=M+w\ell+xD,
\]
\[
\tau(\mathbf dT_B^2)=M+2w\ell+x(w^2+2D-a).
\]
代入完整N、再仅用
\(\ell=xw+U,\ q=pw+U-S\)，恰给(20)第三式；没有删掉 \(N(T_1)\) 或回项。

记
\[
b_B=c(3/2-D)-A
\]
和
\[
\begin{aligned}
\mathcal L_B={}&3c(1-D)\mathcal N_B
+c(D+F-A-3/2)\mathcal P_B\\
&+3(1-D)b_B\mathcal E_B.
\end{aligned}
\tag{21}
\]
将 \(U=ct,\ S=2At+\epsilon\) 代(20)，w²和wt项精确抵消，得到完整普通恒等式
\[
\boxed{\begin{aligned}
\mathcal L_B={}&3c(1-D)N_B
+c(D+F-A-3/2)P_B\\
&+\frac32(1-D)b_BE_B
+\frac32(1-D)f w^2-(1-D)wP_1.
\end{aligned}}
\tag{22}
\]
其中epsilon残项先是
\(\frac{3c}{2}(1-D)w\epsilon\)，再用原P1的准确式得到最后两项。正负号和f因子未丢。

(22)不除c之外的新头；尤其χ、D−1、w、t和bB均未反演。

按(12)，\(\mathcal L_B\) 对K至多一次。逐K系数使用
\[
M_K=-2(1-x),\quad s_K=4A-2c^2,\quad F_K=-1
\]
可得
\[
\boxed{
[K]\mathcal L_B
=c[-4(D-1)^3+6x^2(D-1)+b/2]
-3A(D-1)(4x+2D-3).}
\tag{23}
\]
此系数只作为完整普通来源保留，未被付单位或倒置。式(22)同时适用于已独立恢复的Gamma0图，且不改变该图已固定的八来源扫描次序。

## 6. 完整N2的实际平方系数与Delta误差

在(12)–(14)的低源恢复中，完整原N2准确为
\[
N_2=N_{2,0}+V\,\widetilde R_N,
\]
\[
N_{2,0}
=(K+p)W+p[(x^2-A)h-xM]
+3p^2(x-F)-3p^3/2,
\tag{24}
\]
\[
\begin{aligned}
\widetilde R_N={}&Ap\chi^2
+c^2(F-2x+2p)+2Ac(1+2x-D)-4A^2\\
&+\chi[(3xp-A)c+2A(A+K-p)].
\end{aligned}
\tag{25}
\]
这是把原
\[
Apw^2+(F-2x+2p)U^2+(1+2x-D)US-S^2
+w[(3xp-A)U+(A+K-p)S]
\]
完整代入得到，不将平方上界反推原项。

用 \(Ap\chi=-H_o\) 和
\[
L_o+(2px-A)\chi=\Delta/(pA)
\]
逐项分组，得到准确身份
\[
\boxed{\widetilde R_N=\widehat R_N+\frac{c\Delta}{pA},}
\]
\[
\boxed{
\widehat R_N
=A(K+2A-3p/2)\chi
+c^2(x-F)+2Acx-4A^2.}
\tag{26}
\]
因此
\[
\boxed{
N_2=N_{2,0}+V\widehat R_N+\frac{c}{pA}V\Delta.}
\tag{27}
\]
末项有原普通来源：因为 \(V=t^2\)，它已经是旧真实Delta·t来源乘 \(ct/(pA)\)；现有4016也直接付Delta。无需从V或t非零的点集意义倒推原标签。

Γ非零恢复后，K、F、χ对D至多一次，故 \(\widehat R_N\) 对D至多二次；V*对D至多一次，而 \(N_{2,0}\) 至多二次。因此完整N2的D次数至多3。Γ0恢复时同理得到K次数至多3。

## 7. 原厚度与完成范围

所有恢复仅除(7)中的原单位。P0、Delta、P1/N1、E0/N0和P2各层的完整差已经显示；组合(22)、(27)还给了未取原商前的具体原乘子。

原u/κ/η规范和 \(\rho^2=\kappa\) 的自由扩张继续按已刊原模型保两个基系数并取常数系数下降。没有假设原商约化，没有用一根代替整个自由二次代数，也没有把Gamma0的x/g/R2单位搬到Gamma非零图。

完成的新增输入是：

1. Gamma非零图不反x的 x/gamma/D 三参数原恢复；
2. 完整八个实际来源与D次数界；
3. 真实PB/NB/EB的普通线性K组合；
4. 完整N2的平方系数和准确Delta误差，给更低的D次数。

它们提供后继原消元的输入，不是该图的普通1。本文未启动或修改任何FIRST，整个一般3+2和普通ISP仍未完成。
