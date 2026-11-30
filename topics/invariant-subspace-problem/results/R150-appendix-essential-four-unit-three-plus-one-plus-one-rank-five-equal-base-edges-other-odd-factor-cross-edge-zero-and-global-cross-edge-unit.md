# R150：311等基边另一odd因子的整零交边面排除及全等边simple交边单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
纯证明；零研究数学程序、导入、AST、pilot或执行。不准备或触发新的FIRST。

## 1. 准确原范围及新增结论

只在原essential-four、rank H5、全单位支撑 $3A+B+C$、等基边 $u=v$ 图工作。所有物理位置、同一固定K、三jet、simple点、trace、P/N/mean及其它原条件都保留，记普通原理想为 $I$。

使用的原来源为：

1. [真实十五来源与完整Frobenius环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. 等基边三个已付首均值头及p单位的原证书，canonical **eb4e75ca1e3534f0e2bcb69251ea8e48dc7844b9**、**0506c742ae3a09bf9d760d58cac5105d1dc5b322**、**b40daba330a53149802f2c7a0dde9a6e3a569fdd**。
3. [原odd乘积与交差零面的首一二次恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-original-odd-product-and-zero-cross-difference-monic-quadratic-recovery.md)，canonical **b4a4b6ada7cbd88e1079ebce84a772222f18e0bd**，以下简称odd稿。
4. 《交差零面的完整N2付款与真实两simple点首一四次接口》，blob **a2e77c0c5c913f1c94618a3ac8d30952e49a640b**，这里只用其§4完整普通身份(13)，即 $1\in(I,u-v,\delta,\ell)$。

本文先用三个真正剩余原来源 $P_B,E_B,N_B$，排除准确整面
$$
u=v,\qquad \Psi=0,\qquad \ell=0.
\tag{1}
$$
再与第4项原证书及原乘积 $\Psi\delta\in(I,u-v)$ 作有限普通拼合，得到
$$
\boxed{1\in(I,u-v,\ell).}
\tag{2}
$$
因此simple交边 $\ell$ 在整个等基边原图中为单位。

这不要求整个 $\delta=0$ 面已经排空，不要求 $\Psi$ 或 $\delta$ 中任一个先为单位，也没有按reduced点集分拆乘积。它不排空等基边图，更不把(2)移到一般311的非等边部分。

去重范围：定向查询了本题等基边odd/Psi/ell来源，并对照上列原证书。此前已付的只是 $\delta=0$ 条件下的ell；新内容是(1)的完整三源普通常数返回及由两因子证书得到的全等边(2)。不重报旧曲率分类或旧odd三行。

## 2. 原坐标、旧单位和完整低恢复

共同边v已由旧原证书支付。以同一实际Gram整体除以v，取 $u=v=1$；trace不变。定义
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1,\qquad
n=b+c,\qquad a=1-n,
$$
$$
z=\kappa p=m-n,\qquad V=m^2-n/2,
$$
$$
W=bw+cr,\qquad \delta=w-r,\qquad \nu=\kappa q+W,
$$
$$
B=a+\kappa h_{\rm G}+c\ell,\quad
C=a+\kappa j+b\ell,\quad
M=bB+cC,\quad \Lambda=bc\ell.
\tag{3}
$$
B、C是d的simple行值，与物理支撑位置严格区分。准确当前图已付
$$
m,\ g,\ h,\ e,\ n,\ p,\ \kappa,\ b,\ c,\ v .
\tag{4}
$$
本篇不预先反 $\ell,\delta,W,F,B-C$ 或任何新多项式。

原代数、trace及五行是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),
$$
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),&
T_B&=(1+w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{5}
$$
完整D仍为
$$
D(Y)=aY_0T_0+\kappa(Y_0T_2+Y_1T_1+Y_2T_0)
+bY_BT_B+cY_CT_C .
\tag{6}
$$
令 $d=D1$、$F=\tau d/2$。全部原来源为
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$
$$
N(Y)=\frac12\tau[(d-F)Y^2]-\tau Y\,\tau(dY)
+F(\tau Y)^2+\frac14\tau(YDY),
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2Dd-2d^2+4Fd.
\tag{7}
$$
特别N的完整D交项没有省略。

odd稿给原三偶低源的三角恢复
$$
n_*=\frac{2m^3}{g},\quad z_*=-\frac{mhe}{g},\quad
V_*=\frac{m^2h}{g},
$$
$$
M_*=2mF+V_*(m-2),\qquad
\Lambda_*=\frac{2mh^2}{g}F+
\frac{m^2h^2(m^2-5m+2)}{g^2}.
\tag{8}
$$
未取商的准确差是
$$
\delta_n:=n-n_*=-\frac{2P_0}{g},
$$
$$
\delta_M:=M-M_*=\frac{1+2m}{2}\delta_n-\frac{E_0}{2},
$$
$$
\delta_\Lambda:=\Lambda-\Lambda_*
=2N_0+h\delta_M-\delta_n(2V_*-F+z_*-\delta_n).
\tag{9}
$$
最后的 $\delta_n^2$ 保留。

再令
$$
\alpha=\frac{g}{2m^2},\quad
\delta_\nu=\nu-\alpha W,\quad
X=B-C,\quad \mathcal E=bcX\delta+hV_*W .
$$
完整P1/E1原费用按odd稿(12)(13)给出
$$
\frac23P_1=2V_*\delta_\nu-\delta_n\nu,\qquad
\mathcal E=nA_F\delta_\nu+D_EW-\frac n2E_1,
\tag{10}
$$
其中
$$
A_F=2F+2z-3m,\quad A_F^*=2F+2z_*-3m,
$$
$$
D_E=\delta_n[\alpha(A_F^*-2n_*-2\delta_n)+m+1]-\delta_M.
$$
在前三恢复商内，原N1与(10)进一步给
$$
\Psi\delta\in I,\qquad
\Psi=g\ell(c-b)-2e^2X,
\tag{11}
$$
并有odd稿显示的反向普通乘子。第7节将全部(8)–(11)误差返回未恢复原环。

## 3. Psi与ell同时为零时的实际模型

现在只取(1)的准确商。由e是旧单位，
$$
X=0.
$$
由(10)、旧 $hV_*$，得 $W=0$、$\nu=0$、$q=0$，而
$$
w=\frac c n\delta,\qquad r=-\frac b n\delta .
\tag{12}
$$
delta仍任意；绝不由W零推w、r分别零。

$\Lambda=bc\ell=0$ 与(8)按已付系数 $2mh^2/g$ 给
$$
\begin{gathered}
n=\frac{2m^3}{g},\quad a=1-n,\quad z=-\frac{mhe}{g},\\
F=F_*:=-\frac{m(m^2-5m+2)}{2g},\quad
M=\frac{nm}{2},\quad B=C=\frac m2 .
\end{gathered}
\tag{13}
$$
不需F单位。为书写原D交项，置
$$
d_t=\kappa d_2=2F-m+\frac{nm}{2},
\qquad
H_t=\kappa(bh_{\rm G}+cj)=n(m/2-1+n).
\tag{14}
$$
于是
$$
p=z/\kappa,\quad
h_{\rm G}=j=(m/2-a)/\kappa,\quad
\kappa^2s=d_t-az-H_t.
$$
(5)(6)及所有trace按这些实际值同时恢复。

令
$$
D_\delta=\kappa\delta^2,\qquad w_0=c/n.
\tag{15}
$$
这只是实际量的缩记，$D_\delta$ 可以零、可以幂零。本篇不把它作为一个可逆量，也不选择delta平方根。

## 4. 三个真实B来源的全部常项与D项

完整原迹直接给
$$
\tau T_B=m/2,\qquad
\tau T_B^2=m-a+w_0^2D_\delta,
$$
$$
\tau T_B^3=3m/2-2a+3w_0^2D_\delta,
$$
$$
\tau(dT_B)=m^2/2+d_t,
$$
$$
\tau(dT_B^2)=m(m-a)+d_t+m w_0^2D_\delta,
$$
$$
\tau(T_BDT_B)=z(m-a)+d_t-H_t-2z w_0^2D_\delta .
\tag{16}
$$
最后一行来自完整(6)，不是从只含对角项的N替代式得到。

代(16)回(7)，恰有
$$
\boxed{
P_B=P_*+\frac{3(2-m)}4w_0^2D_\delta,\qquad
E_B=E_*+w_0^2D_\delta,}
$$
$$
\boxed{
N_B=N_*+\frac{n-F}{2}w_0^2D_\delta .}
\tag{17}
$$
其中全部常项为
$$
P_*=\frac{(m-2)^3}{8}+\frac{n(4-3m)}4,
$$
$$
E_*=2(m-2)F-\frac32m^2+3m-1-en,
$$
$$
\begin{aligned}
4N_*={}&-m(m-2)(m-3)+n(-m^2+3m+2)-2n^2\\
&+F(m^2-6m+8-2n).
\end{aligned}
\tag{18}
$$
例如N的D系数是
$$
\frac{m-F}{2}w_0^2-\frac z2w_0^2
=\frac{n-F}{2}w_0^2,
$$
所以(16)的D交项与N的其它项都必需保留。

## 5. 两个不除D的原普通多项式

定义整系数多项式
$$
C_5(m)=9m^5-27m^4+33m^3-24m^2+3m+2,
$$
$$
R_4(m)=15m^4-51m^3+54m^2-11m-3.
\tag{19}
$$
(17)的D项在下列两个组合中逐字抵消：
$$
\boxed{C_5=3g(2-m)E_B-4gP_B,}
$$
$$
\boxed{
R_4=\frac{g^2}{m^3}\{4N_B-2(n-F)E_B\}.}
\tag{20}
$$
这里只用旧m逆，未倒任一新头。

为使(20)完全可核，(13)(18)还给
$$
2gE_*=-6m^4+9m^3-3m^2-4m+2,
$$
$$
8gP_*=-9m^4-3m^3+42m^2-36m+8,
$$
$$
2g^2[4N_*-2(n-F)E_*]
=30m^7-102m^6+108m^5-22m^4-6m^3
=2m^3R_4.
\tag{21}
$$
所以(20)是完整的原三源普通身份，不是只取必要方程的无标签消元。

## 6. 固定九列Sylvester普通常数返回

在模11中，(19)的次数5与4都保持。令
$$
f=C_5/9=m^5+8m^4+m^2+4m+10,\qquad
r=R_4/4=m^4+m^3+8m^2+2 .
$$
以下为全部短除链，均在 $\mathbb F_{11}[m]$：
$$
f-(m+7)r=7s,\qquad s=m^3+5m+1,
$$
$$
r-(m+1)s=3t,\qquad t=m^2+9m+4,
$$
$$
s-(m+2)t=5m+4,\qquad t(8)=8\ne0.
\tag{22}
$$
因 $5\cdot8+4=0$，最后余值证明 $\gcd(f,r)=1$。
这只是固定整系数证书的非零判定，不选择任何实际m根。

令 $\mathsf S$ 是按升幂系数 $1,m,\ldots,m^8$ 排列、列依次为
$$
C_5,\ mC_5,\ m^2C_5,\ m^3C_5,\
R_4,\ mR_4,\ m^2R_4,\ m^3R_4,\ m^4R_4
\tag{23}
$$
的固定 $9\times9$ 整数矩阵。
由(22)，$\det\mathsf S$ 模11非零，故
$$
s_0:=\det\mathsf S\in\mathbb Z\setminus\{0\}.
$$
将 $\operatorname{adj}(\mathsf S)e_0$ 的前四与后五个坐标分别组成
$U(m)$、$V_4(m)$，即有完整字面普通身份
$$
s_0=U C_5+V_4R_4,\qquad
\deg U\le3,\quad\deg V_4\le4.
\tag{24}
$$
s0是非零有理常数，除它无需任何原参数单位。
代(20)即得
$$
\boxed{
1=\frac{U}{s_0}[3g(2-m)E_B-4gP_B]
+\frac{V_4g^2}{s_0m^3}[4N_B-2(n-F)E_B]}
\tag{25}
$$
于第3节的准确恢复商。

所有m纤维、原根重数、delta零面和全部nil均包含在(25)中。未运行Euclid程序、求det数值、因式分解、选根或作数学试算。

## 7. 回到未恢复原环的完整有限差

这里说明(25)如何给 $1\in(I,u-v,\Psi,\ell)$，而非仅在未经付款的一个模型中得到常数。

原低差已经在(9)(10)显示。另由(8)，有准确未取商身份
$$
F-F_*=\frac{g}{2mh^2}(bc\ell-\delta_\Lambda).
\tag{26}
$$
由Psi的字面定义，
$$
X=\frac{g\ell(c-b)-\Psi}{2e^2}.
\tag{27}
$$
接着
$$
W=\frac{\mathcal E-bcX\delta}{hV_*},\qquad
\nu=\delta_\nu+\alpha W,\qquad q=(\nu-W)/\kappa.
\tag{28}
$$
又因 $M_*(F_*)=n_*m/2$，
$$
M-\frac{nm}{2}
=\delta_M+2m(F-F_*)-\frac m2\delta_n,
$$
$$
B-\frac m2=\frac{M-nm/2+cX}{n},\qquad
C-\frac m2=\frac{M-nm/2-bX}{n}.
\tag{29}
$$
(12)的w/r误差先是W/n；n、c的后续星值差再由(9)按同一顺序返回。其它 $p,h_{\rm G},j,d_2,s,a,c$、trace、D、d和五行都按(3)(5)(6)同时替换，绝不固定旧D而只改某些标量。

对(16)–(25)每个有限表达式，沿(9)、(26)–(29)的固定次序应用
$$
X^k-Y^k=(X-Y)\sum_{j=0}^{k-1}X^{k-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
d^{-1}-d_*^{-1}=-(d-d_*)/(dd_*)
\tag{30}
$$
即可逐项给原P/N/mean、Psi与ell的普通乘子。
此处(16)–(25)的分母只用非零有理常数及已付的m、g、h、e、n、kappa；没有新simple权星值逆、ell逆或D逆。

如某个旧单位星值只在前面恢复商中出现，先正乘实际有限分母，再用原逆和前面差的有限幂式返回：由 $d_*d^{-1}=1-\epsilon d^{-1}$，任意有限幂的误差都含已付原差epsilon。这是普通有限lifting，未使用无限级数或约化假设。

整体v规范也严格下降：五个Gram行同除v，P/N乘v的负三次、mean乘v的负二次；共同v的原逆和 $u-v$ 差保留。规范ell是 $\ell_{\rm raw}/v$，故(25)最终给
$$
\boxed{1\in(I,u-v,\Psi,\ell_{\rm raw}).}
\tag{31}
$$
Psi中只有原v、m、g、h、e的已付分母。可在同一旧局部环中使用，也可把这些有限分母全正乘后用旧逆下降。

## 8. 两odd因子证书拼回整个等边交边单位

现令 $I_{\rm eq}=I+(u-v)$，在原已付旧单位的局部环中工作。记规范ell仍为ell。

第4项引用的完整N2证书给
$$
1\in(I_{\rm eq},\delta,\ell);
\tag{32}
$$
它由原完整N2与weighted mean付款，不依赖本篇(31)，无循环。
由(31)，还有
$$
1\in(I_{\rm eq},\Psi,\ell).
\tag{33}
$$
取 $r_0,s_1$ 使
$$
A_0:=1-\delta r_0\in J,\qquad
B_0:=1-\Psi s_1\in J,\qquad J=I_{\rm eq}+(\ell).
$$
原odd身份(11)在完整未恢复环中按其原差返还，给
$\delta\Psi\in I_{\rm eq}$。于是字面有限身份
$$
\boxed{
1=A_0+\delta r_0B_0+\delta\Psi\,r_0s_1\in J.}
\tag{34}
$$
这一步没有取根理想、没有删去交厚度，也没有从两个reduced点集推出覆盖。

因此整个等边原图中
$$
\boxed{\ell,\quad \Lambda=bc\ell,\quad L=\Lambda/(2z^2)
\quad\text{都为普通单位。}}
\tag{35}
$$
其中z由已付kappa与p组成，b/c也是原单位；(35)的每个逆均由(34)和旧逆有限构成。

后继可在整个等边图使用这一个新simple交边单位。仍不能倒Psi或delta，也不能把(35)移到 $u\ne v$ 的一般311部分。全部其它原来源和真实固定K条件仍需接入；本篇没有宣称任一odd整面或整个等边图已经排空。
