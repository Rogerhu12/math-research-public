# R150：一般311零首均值nu单位图之四真PN三角三次降阶与完整八源的条件有限纤维

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

全篇为纯原恒等式。数学程序、import、AST、pilot、因式、resultant求值和FIRST调用均为0。以下保持全部实际来源与参数厚度；没有从新系数头非零的特化推断其为单位。

## 1. 原范围与同一个完整八源

仍令 $J_m=I+(m_{\rm raw})$，其中I为实际 essential-four、rank $H_5$、支撑 $3A+B+C$ 的完整普通理想。
全部高P/N、真实K、germ、位置、尺度与rank条件继续保留。

第4205条的真P5/N5及六列dual已经普通排除整个
$J_m+(\nu_{\rm raw}^2)$，所以 $\nu_{\rm raw}$ 在整个m0图已付。
这里不迁移旧X0内部的 $k_B,\ell,E$ 或 $R+1$。

本篇直接承接第4208条：
**c07d9c1fe76fe76c2eea728931ca16eb2ab5dd1a**，
actual main **aac13c4a4efc67f3f98481ea87e476e4e830dd6c**。
原完整十五源及P/N表达式见
**e75f291baea3e8b5fa317966a8672289845d81d4**；
整m0恢复及全九A/B原表见
**994263f4d08b47b2a48acc3e1e13472f66a1d5e1**。

本篇新增的是四个实际simple PN的完整三角降阶。
恢复后的全部八源现在都可用Y次数至多三的纯基式表示，
三条真实二次不变；没有丢掉任何一条原PN。
同一呈示还对真正未知的 $R+1=0$ 整纤维给一个保nil的有限核心，
但不排空该纤维或整个m0，也不把R+1付成一般单位。

## 2. 全部定义与原算子保持不变

沿4208记
$$
s=t-1,\quad h=t+1,\quad
R=t+t^{-1},\quad x=ct(t-1),\quad e=R+2,\quad d=R-2,
$$
$$
Y=h(2B-1),\quad f=Fh/t,\quad L=\ell h/t,\quad
D=\kappa\nu^2/t,\quad j=t(\omega-1)/h.
\tag{1}
$$
仅 $\kappa,t,s,h,x,d,e,\nu,D$ 已按此前原证付款。
$R+1,x+2,1-4x,5-2x,F,\ell$ 均不是这里的单位。

五低源恢复后的真实值为
$$
\begin{gathered}
a=1+x(R+1),\quad b=-xt^2/s,\quad c=x/(ts),\quad bc=-x^2/d,\\
B=(1+Y/h)/2,\quad C=t(1+tY/h)/2,\quad
z=xh,\quad V=xt/2,\\
F=tf/h,\quad \ell=tL/h,\quad
\omega=1+hj/t,\quad \rho=1+hj,\quad
q_0=1-b\omega-c\rho=a+xe j.
\end{gathered}
\tag{2}
$$
并有字面关系
$$
f=xL/d-Y/2+xe,\qquad
j=3+(Y+4f/x)/e.
\tag{3}
$$

原五行、$\mathsf D,d_{\rm vec}$ 与真实trace仍按4208(3)–(7)全随动。
特别
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M=bB+cC,\quad M_2=2F-M,\quad S_A=M_2-az-bH_B-cH_C,
$$
$$
H_\Sigma=H_B+H_C/t=-1-2x(R+1)+Y/2+xL,
$$
$$
H_\Delta=Y/2+xRL/d,\qquad H_C/t-H_B=(s/h)H_\Delta.
\tag{4}
$$
$S_A=\kappa^2s_A$ 是实际Gram参数的缩放，不是自由额外坐标。

星值完整恢复为
$$
\begin{gathered}
f_*=\frac{(1-4x)Y+2-2x(7R+15)}{18},\\
D_*=\frac{e\{x(32R+21)-2\}-\{10R+11+x(1-4R)\}Y}{18e},\\
W=(5-2x)Y+1-x(16R+33),\quad L_*=dW/(9x),\\
j_*=\frac{(x+2)Y+4-x(R+6)}{9xe}.
\end{gathered}
\tag{5}
$$
这些均对Y一次。
真实费用仍为
$$
\delta_f=f-f_*=\frac{2N_1}{9xt\nu},\quad
\varepsilon_D=D+f-f_{\flat}=\frac{2\kappa P_2}{3zt},
$$
$$
D-D_*=\varepsilon_D-\delta_f,\quad
L-L_*=(d/x)\delta_f,\quad j-j_*=(4/(xe))\delta_f.
\tag{6}
$$
因此本篇先写未取N1/P2商的当前公式，再施(5)；没有把星值免费加入。

## 3. 四个PN的实际A/B操作数

以下完整原表达式固定，不由degree头代替整源：
$$
P_B=A_{PB}+tD B_{PB},\quad P_C=A_{PC}+tD B_{PC},
$$
$$
N_B=A_{NB}+tD B_{NB},\quad N_C=A_{NC}+tD B_{NC}.
\tag{7}
$$
定义
$$
\begin{aligned}
T_{B2}&=a+2H_B+c\ell^2,&T_{B3}&=a+3H_B+c\ell^3,\\
L_{B1}&=M_2+cC\ell,&L_{B2}&=M_2+cC\ell^2,\\
K_B&=S_A+2az+2zH_B+2c\ell(at+H_C+tH_B),
\end{aligned}
$$
$$
\begin{aligned}
T_{C2}&=at^2+2tH_C+b\ell^2,&T_{C3}&=at^3+3t^2H_C+b\ell^3,\\
L_{C1}&=tM_2+bB\ell,&L_{C2}&=t^2M_2+bB\ell^2,\\
K_C&=t^2(S_A+2az)+2tzH_C+2b\ell(at+tH_B+H_C).
\end{aligned}
\tag{8}
$$
则
$$
\begin{aligned}
A_{PB}&=T_{B3}/2-3BT_{B2}/2+B^3,&
B_{PB}&=3(1-B)\omega^2/2,\\
A_{PC}&=T_{C3}/2-3CT_{C2}/2+C^3,&
B_{PC}&=3(t-C)\rho^2/2,\\
A_{NB}&=(L_{B2}-FT_{B2})/2-BL_{B1}+FB^2+K_B/4,\\
A_{NC}&=(L_{C2}-FT_{C2})/2-CL_{C1}+FC^2+K_C/4,
\end{aligned}
\tag{9}
$$
$$
\begin{aligned}
B_{NB}&=-(F+z)\omega^2/2+(1-B)\omega
+(q_0\omega+c\ell\omega\rho)/2,\\
B_{NC}&=-(F+z)\rho^2/2+(t-C)\rho
+(tq_0\rho+b\ell\omega\rho)/2.
\end{aligned}
\tag{10}
$$
两份simple交边 $\ell\omega\rho$ 及实际D贡献全部保留。
(7)–(10)来自完整原P/N而非自由Gram。

当前不变量定义为
$$
P_+=P_B+P_C/t^3,\quad P_-=(h/s)(P_C/t^3-P_B),
$$
$$
N_+=N_B+N_C/t^3,\quad N_-=(h/s)(N_C/t^3-N_B).
\tag{11}
$$
这里尚未施星值，(11)与4208星值后的命名由(6)准确连接。

## 4. 两条P的完整不变量形式

将(2)(4)(8)(9)逐项收为
$$
P_+=A_{P+}+DB_{P+},\qquad P_-=A_{P-}+DB_{P-},
$$
$$
\begin{aligned}
A_{P+}={}&-\frac{a(2+3Y)}4
-\frac{3Y}{4}\{H_\Sigma+(d/e)H_\Delta\}\\
&+\frac{2+3Y+3(1-2/e)Y^2+(1-3/e)Y^3}{8}
+\frac{3xL^2(1+Y)}{4e},\\
B_{P+}={}&\frac34\{R-Y+2(e-2Y)j+e(2-Y)j^2\},
\end{aligned}
\tag{12}
$$
$$
\begin{aligned}
A_{P-}={}&-\frac{3aY}{4}-\frac{3Y}{4}(H_\Sigma+H_\Delta)
+\frac{Y\{3+3Y+(1-1/e)Y^2\}}8\\
&-\frac{xL^3}{de}
+\frac{3xL^2}{4d}(1+RY/e),\\
B_{P-}={}&\frac34\{Y-e-2ej-eYj^2\}.
\end{aligned}
\tag{13}
$$

以下字面中间恒等式核对所有ell及三次项：
$$
\begin{gathered}
c+b/t^3=0,\quad c(B-t(C/t))=-cs(1+Y)/2,\\
H_B+H_C=\frac h2\{H_\Sigma+(d/e)H_\Delta\},\quad
H_B-H_C=-\frac s2(H_\Sigma+H_\Delta),\\
B+C/t=1+Y/2,\quad B(C/t)=\{1+Y+Y^2/e\}/4.
\end{gathered}
\tag{14}
$$
因此P+的 $\ell^3$ 原项恰消，而P−保完整 $-xL^3/(de)$。
两个真实D项分别由
$$
\begin{aligned}
t(1-B)\omega^2+t^{-1}(1-C/t)\rho^2
&=\{R-Y+2(e-2Y)j+e(2-Y)j^2\}/2,\\
(h/s)\{t^{-1}(1-C/t)\rho^2-t(1-B)\omega^2\}
&=\{Y-e-2ej-eYj^2\}/2
\end{aligned}
\tag{15}
$$
给出，未对任何二次头作逆。

## 5. 两条N的完整D系数与真实常数部分

准确常数部分仍定义为全原(9)：
$$
A_{N+}=A_{NB}+A_{NC}/t^3,\qquad
A_{N-}=(h/s)(A_{NC}/t^3-A_{NB}).
\tag{16}
$$
这给所有实际操作数；未省N的trace或D项。
由真实交换加同Gram/t，(16)是纯基不变量；
4208(48)(49)的首一t余商完整返回其实际纯基系数。
在星值后，二者对Y至多三次。

(10)的完整D系数可显式收成
$$
\begin{aligned}
B_{N+}={}&-\frac12efj^2+
\{e(2+x)/2-Y-Rf\}j\\
&+R+x-Y/2-(R-1)f/2,
\end{aligned}
\tag{17}
$$
$$
\begin{aligned}
B_{N-}={}&\frac e2(2xe-f-Y)j^2
+\frac e2(2xe+x-2-Y)j\\
&+(R-1)f/2+e(x-1).
\end{aligned}
\tag{18}
$$
所以 $N_\pm=A_{N\pm}+DB_{N\pm}$ 准确成立。

这里的全交项可如下核：
$$
q_0=a+xe j,\qquad F+z=t(f+xe)/h,\qquad
\omega\rho=1+ej+ej^2.
$$
对于N+，
$$
\frac{t^2\omega^2+\rho^2/t}{h}=(R-1)+2Rj+ej^2,
$$
$$
t(1-B)\omega+(1-C/t)\rho/t=\{R-Y+(e-2Y)j\}/2,
$$
$$
t\omega+\rho/t=R+ej,\qquad ct+b/t^2=0.
\tag{19}
$$
最后一条只消N+的两份完整ell交项，未把任一项单独删去。

对于N−，
$$
\frac{t^2\omega^2-\rho^2/t}{s}=(R+1)+2ej+ej^2,
$$
$$
(h/s)\{(1-C/t)\rho/t-t(1-B)\omega\}=(Y-e-ej)/2,
$$
$$
(h/s)(\rho/t-t\omega)=-e(1+j).
\tag{20}
$$
余交边是 $-(xL/d)(1+ej+ej^2)$。
使用(3)后恰得(18)，包括其常数项；没有反F、L、j或D。

## 6. 四个可逆三角三次来源

4208的真实mean仍是
$$
E_+=A_++D(2ej^2-R),
$$
$$
A_+=-1-2f-x(3R+4+Y)+2xL
+\{4fY-RY^2/2-xL^2-xLY\}/e.
\tag{21}
$$
取四个实际源组合
$$
\boxed{
G_P=8P_+-3(2-Y)E_+,\qquad
H_P=8P_-+3YE_+,}
\tag{22}
$$
$$
\boxed{
G_N=N_++(f/4)E_+,\qquad
H_N=N_--(2xe-f-Y)E_+/4.}
\tag{23}
$$
它们的真实D系数分别为
$$
\begin{aligned}
B_{GP}&=3\{4R-eY+4(e-2Y)j\},\\
B_{HP}&=-3(dY+2e+4ej),\\
B_{GN}&=\{e(2+x)/2-Y-Rf\}j
+R+x-Y/2-(3R-2)f/4,\\
B_{HN}&=\tfrac e2(2xe+x-2-Y)j
+df/4+e(xe/2-1)-RY/4.
\end{aligned}
\tag{24}
$$
每个Dj²项均已按完整源精确消去。
未星值时各常数部分就是(12)(13)(16)(21)的同一组合；
没有重定义原N或替代actualF。

因(5)全为Y一次，(12)(13)(16)(21)的常数部分至多Y三次，
而(24)至多Y二次，故
$$
\boxed{\deg_YG_P^*,\deg_YH_P^*,\deg_YG_N^*,\deg_YH_N^*\le3.}
\tag{25}
$$
后者乘 $D_*$ 仍至多三次。特别 $B_{HP}^*$ 只至多一次。

反向明确为
$$
\begin{gathered}
P_+=(G_P+3(2-Y)E_+)/8,\quad
P_-=(H_P-3YE_+)/8,\\
N_+=G_N-fE_+/4,\quad
N_-=H_N+(2xe-f-Y)E_+/4,
\end{gathered}
\tag{26}
$$
再按(11)的反向返回四个原PN。
所以完整八源可保持为
$$
\boxed{
Q_1^*,Q_2^*,Q_N^*,E_+^*,G_P^*,H_P^*,G_N^*,H_N^*.}
\tag{27}
$$
前三为真实二次，后五至多三次。没有删原NB/NC，没有新头逆，
也没有由次数上界自动宣称存在首一二次或首一三次。

## 7. 未付R+1整纤维的实际有限核心

本节只在添加 $R+1=0$ 的准确普通商中工作，不把它从一般图删去。
此时
$$
R=-1,\quad e=1,\quad d=-3,\quad a=1,\quad b=-c,\quad
t^2+t+1=0,
$$
$$
\begin{gathered}
f_*=\{(1-4x)Y+2-16x\}/18,\quad
D_*=-\{(1+5x)Y+2+11x\}/18,\\
W=(5-2x)Y+1-17x,\quad L_*=-W/(3x),\\
j_*=\{(x+2)Y+4-5x\}/(9x).
\end{gathered}
\tag{28}
$$
$\nu,D$的付款仍来自4205及4208原P2/N1差，
不因进入本节重新删除未知纤维。

从4208实际(39)(40)逐项代入，得到
$$
27xQ_1^*=A(x)Y^2+B(x)Y+C(x),
$$
$$
\boxed{
A=50-37x-4x^2,\quad
B=20-339x+49x^2,\quad
C=2-62x+503x^2,}
\tag{29}
$$
$$
\begin{aligned}
54Q_2^*={}&(-46+119x-64x^2)Y^2\\
&+(8+369x-503x^2)Y+(38+130x+227x^2).
\end{aligned}
\tag{30}
$$
这两式是实际原mean组合，不是另选的纯头条件。

(29)的全部系数有准确普通恒等式
$$
49A+4B=2530-3169x,\qquad
503A+4C=25158-18859x,
$$
$$
\boxed{167479A-18859B+3169C=8003108.}
\tag{31}
$$
因此每一个允许残域中的(29)都不是零多项式。
这里A/B/C只是同一原多项式的系数，**不是三条额外原方程**；
(31)只用于证明没有完整垂直Y线，不把A或任一个单头付款。

仍保4208的固定系数行列式
$$
H_0(x)=\mathcal H(-1,x).
\tag{32}
$$
它有全部三原二次及伴随乘子的普通来源。
(29)(30)给前两系数行x次至多2；
4208(31)(36)(41)在(28)下给第三行x次至多3。
具体 $H_\Sigma^*,H_\Delta^*$ 对x至多一次，
$A_N^*$ 至多三次，$x^2A_+^*$ 至多三次，
$D_*B_{\rm low}^*$ 亦至多三次；其中 $x^{-1}$ 已由原前乘消掉。
故
$$
\deg_xH_0\le7.
\tag{33}
$$
4208的纸面模7见证恰有 $R=6=-1$、$x=2$，实际det为5；
其常数分母只含2、3。因此
$$
H_0\ne0.
\tag{34}
$$
没有重算旧行列式或另开数学试验。
未取 $R+1$ 商的费用是
$\mathcal H(R,x)-H_0(x)=(R+1)Q_H(R,x)$ 的有限幂差。

设
$$
\mathscr A=\mathbb Q[x,x^{-1}]/(H_0).
\tag{35}
$$
它是长度至多7的完整Artin代数；若 $H_0$ 为非零常数，环就是零，
以下结论仍成立。不做因式或平方自由化。

在每个完整Artin局部块上，由(31)可取(29)模极大nil理想后
最高非零系数的次数r，$0\le r\le2$。该系数是单位，
其上更高次系数全在nil理想，但不直接删掉它们。
若nil理想幂为0，先在最高nil层用r次项作次数下降，
然后按nil层倒序下降；每次高次费用进入已处理的下一nil层。
最终商由 $1,Y,\ldots,Y^{r-1}$ 生成。r=0时整个商为0。

故完整普通商
$$
\mathscr A[Y]/(27xQ_1^*)
$$
作为QQ向量空间长度至多14。
添加(30)、第三二次、(27)其余真实PN、旧4182两纯基条件及任何原必要方程，
只能取商，仍保所有nil。
所有实际纯基支持（包括真实 $D_{\rm num}$）先在该完整Artin代数上局部化，
仍是其直因子商，故
$$
\boxed{\text{本条件面的纯 }(x,Y)\text{ 规范核心长度}\le14.}
\tag{36}
$$

随后才添 $\kappa^{\pm1}$ 和两个首一二次
$$
t^2+t+1,\qquad \nu^2-tD_*/\kappa,
$$
全根/全厚度恢复由四基给
$$
\boxed{\text{相对 }\mathbb Q[\kappa,\kappa^{-1}]
\text{ 的规范模块可由至多56项生成}.}
\tag{37}
$$
(36)(37)不计额外实际位置/germ自由度，
也不对任意新增依赖κ或物理位置的局部化无条件外推此界。
本节没有证明这个有限条件面为空；全部八源继续保留。

## 8. 全部普通误差、nil及原尺度

(22)(23)是未取星值商中的原线性组合。
星值费用沿(6)逐运算正乘：
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{r=0}^{n-1}A^{n-1-r}A_*^r,\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{38}
$$
每个U均为本文实际操作数，逆只来自已付旧支持或整nu证。
五个更早的坐标差按4208(9)(64)(65)返回原十五标签，
$\tau,\mathsf D,d_{\rm vec},F$ 全随动。

(11)及(26)的每个原逆系数只含2、8和已付t,s,h；
(16)落纯基时保4208(49)的 $q_t=t^2-Rt+1$ 实际余商。
因此没有用仅“商中为零”的检查代替原ordinary费用。
本节(29)–(34)又保 $R+1$ 的普通差商，不把该整面约化为点集。

最后按同一Gram的 $u$ 整体尺度回返：
P/N乘 $u^3$、mean乘 $u^2$，$\kappa$不变，
$t=v/u,\nu=\nu_{\rm raw}/u$。
旧逆费用仍用
$$
1-U_*e_U=(1-Ue_U)+(U-U_*)e_U
$$
与有限几何和保全。
两次二次扩张保全部根和nil；第4205排除的nu零面不再重复研究，
其它未知头没有被顺带删去。

本篇的完整新增结论是(27)的全八源三次呈示，
以及该同一呈示内 $R+1=0$ 整纤维的(36)(37)有限核心。
旧必要曲线及所有真实高源继续附加；整个m0和一般311仍开。
