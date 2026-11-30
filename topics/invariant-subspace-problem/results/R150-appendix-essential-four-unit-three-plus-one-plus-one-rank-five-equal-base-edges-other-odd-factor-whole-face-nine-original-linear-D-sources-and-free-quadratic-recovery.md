# R150：311等基边另一odd因子整面的真实九个一次D来源与自由二次保厚恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
纯证明；零研究数学程序、导入、AST、pilot及执行。本文不是FIRST源码或登记。

## 1. 准确条件面

仍在原rank H5、全单位 $3A+B+C$、等基边 $u=v$ 图中工作，使用同一个固定K、原germ和全部P/N/mean。共同边已付，按真实整体Gram缩放取 $u=v=1$。

前稿《原odd乘积与交差零面的首一二次恢复》，canonical
**b4a4b6ada7cbd88e1079ebce84a772222f18e0bd**，从原六低源得到
$$
\Psi\delta=0,\qquad
\Psi=g\ell(c-b)-2e^2X,\quad \delta=w-r,\quad X=B-C,
$$
$$
g=3m-1,\quad h=2m-1,\quad e=m-1.
\tag{1}
$$
本篇只加入准确的另一整面
$$
\boxed{\Psi=0.}
\tag{2}
$$
没有将 $\delta$ 付成单位，也没有依据乘积(1)把两个厚面作约化分拆。

原 $m,g,h,e,p,n,\kappa,b,c$ 的付款均按已刊等边三头与曲率普通证使用。
$\delta,\ell,F,X,c-b$ 不预先反演。
$\delta=0$ 面上后来证明的 $\ell$ 单位不在本篇使用。

发表时序说明：第4149条已另以真实原源证明整个等基边图的 $\ell,\Lambda,L$ 为单位。本篇的初始源环境仍只使用前稿旧单位，以便保留九行在较大环上的完整恒等式；附加4149原证时应再局部化L，不能把本文保留的初始L0面称为仍开放的物理分支。

本篇新增的是：在(2)上，六个低源与条件面给完整六次坐标恢复；其余九个实际原值可同时写成
$$
A_i(m,L,\eta)+D\,B_i(m,L,\eta),\qquad D=\kappa\delta^2,
\tag{3}
$$
并有下列全系数表和全部原误差。初始自由二次保持 $\delta=0$ 与全部nil，未启动数学入口，也不称(2)排空。

原来源为 e75f291baea3e8b5fa317966a8672289845d81d4 的真实十五源与完整Frobenius矩阵；本篇不迁任何3+2或单边零图的单位。

## 2. 五个既有低恢复和新Psi恢复

前稿的原偶低源给
$$
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=\kappa p=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},
$$
$$
M=2mF+V(m-2),\qquad
\Lambda=bc\ell=\frac{2mh^2}{g}F+
\frac{m^2h^2(m^2-5m+2)}{g^2}.
\tag{4}
$$
F在这里仍未付款。原P1/E1与N1完整返回
$$
\delta_\nu=\nu-\frac{gW}{2m^2},\quad
\mathcal E=bcX\delta+hVW,\quad
(P_1,E_1,N_1)=(\delta_\nu,\mathcal E,\Psi\delta)
\tag{5}
$$
于前三个准确恢复商。全部未取商的 $\delta_n^2,\nu E_0/2,D_E$ 等误差仍按前稿逐式回填。

因为e是旧单位，(2)直接给新的坐标差
$$
X-X_*=-\frac{\Psi}{2e^2},\qquad
X_*=\frac{g\ell(c-b)}{2e^2}.
\tag{6}
$$
未反 $\delta,c-b$ 或 $\ell$。又
$$
W+\frac{\Lambda(c-b)}{2z^2}\delta
=\frac{\mathcal E}{hV}
-\frac{bc\delta}{hV}(X-X_*),
$$
$$
\nu-\frac{gW}{2m^2}=\delta_\nu.
\tag{7}
$$
因此在(2)内，N1的剩余乘积字面消失，而非通过除delta消失。

令
$$
\eta=\frac{c-b}{n},\qquad L=\frac{\Lambda}{2z^2}.
\tag{8}
$$
旧n、z使(8)可逆；旧b/c给 $1-\eta$、$1+\eta$ 为单位。
这里L只是(8)的标量，不是原物理线性映射。L、eta及其任意未知线性头均不反演。

## 3. 同一原Gram的完整参数式

定义
$$
\begin{gathered}
n=\frac{2m^3}{g},\quad a=1-n,\quad
b=\frac{n(1-\eta)}2,\quad c=\frac{n(1+\eta)}2,\\
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},\quad
F=\frac{m}{2g}\{2e^2L-(m^2-5m+2)\},\\
x_0=\frac m2+\frac{e^2L}{m},\quad M=nx_0,\quad
\Lambda=2z^2L,\quad
\ell=\frac{2h^2e^2L}{m^4(1-\eta^2)},\\
X=\frac{2h^2\eta L}{m(1-\eta^2)},\quad
B=x_0+\frac{h^2\eta L}{m(1-\eta)},\quad
C=x_0-\frac{h^2\eta L}{m(1+\eta)} .
\end{gathered}
\tag{9}
$$
B、C是d的simple行值，不是实际支撑位置。

置
$$
\theta=\eta(1-2L),\quad
w_0=(1+\theta)/2,\quad r_0=(\theta-1)/2,
$$
$$
\nu_0=-mL\eta,\quad q_0=-zL\eta,\quad
\Omega=bw_0+cr_0=-nL\eta.
\tag{10}
$$
实际一次量是
$$
w=w_0\delta,\quad r=r_0\delta,\quad
\nu=\nu_0\delta,\quad q=q_0\delta/\kappa.
\tag{11}
$$
故 $w-r=\delta$ 是字面定义，$q=-pL\eta\delta$，并没有反q或delta。

为写完整原行，令
$$
H_B=B-a-c\ell,\quad H_C=C-a-b\ell,\quad
H_t=bH_B+cH_C=M-an-2\Lambda,
$$
$$
d_t=2F-am-M,\qquad S_t=d_t-az-H_t .
\tag{12}
$$
然后
$$
p=z/\kappa,\quad h_{\rm G}=H_B/\kappa,\quad
j=H_C/\kappa,\quad s=S_t/\kappa^2,\quad d_2=d_t/\kappa .
\tag{13}
$$

原代数和trace仍为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\quad \tau=(a,0,\kappa;b;c).
$$
五行完整保留
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),&
T_B&=(1+w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{14}
$$
完整D由
$$
D(Y)=aY_0T_0+\kappa(Y_0T_2+Y_1T_1+Y_2T_0)
+bY_BT_B+cY_CT_C
\tag{15}
$$
定义，真实 $d=(m,\nu,d_2;B;C)$、$F=\tau d/2$ 随同(9)–(14)恢复。
这不是任择一个新Gram或曲线。

## 4. 为何全部九源对D至多一次

完整原P、N和mean分别为
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$
$$
N(Y)=\frac12\tau[(d-F)Y^2]-\tau Y\,\tau(dY)
+F(\tau Y)^2+\frac14\tau(YDY),
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2Dd-2d^2+4Fd .
\tag{16}
$$
$P_2$ 是 $P(T_0+tT_1+t^2T_2)$ 的t2系数；
$N_2=B_N(T_0,T_2)+N(T_1)$。$E_2$ 是原E的epsilon2坐标。

(14)每个Gram条目对delta至多一次。P/N对条目至多三次、E至多二次。
同时变换 $\delta\mapsto-\delta,\epsilon\mapsto-\epsilon$ 时，
$T_0,T_2,T_B,T_C$ 为偶，$T_1$ 为奇；trace及D完整相容。
所列九源全为偶，因此delta次数至多二，而非另作截断。

再用纯形式分次
$$
\deg\kappa=2,\quad \deg\epsilon=1,\quad \deg\delta=-1
$$
且m、L、eta及(9)中所有量次数0。
trace保持次数；(14)的 $T_0,T_B,T_C$ 次数0，
$T_1$ 次数−1、$T_2$ 次数−2，D次数0。
因此
$$
\kappa P_2,\ P_B,\ P_C,\ \kappa N_2,\ N_B,\ N_C,\
\kappa E_2,\ E_B,\ E_C
\tag{17}
$$
均次数0。偶delta的两个次数只能是常项与 $\kappa\delta^2$。
这证明(3)且系数不含kappa，不需要选kappa的平方根或规范为1。

## 5. 全部九个实际常项

以下均为(9)的真实量，定义
$$
T=bB^2+cC^2,\qquad J_t=T-aM-\Lambda(B+C).
$$
三个A侧常项为
$$
A_{P2}=\frac32[-hH_t+2Vd_t-6mz^2],
$$
$$
\begin{aligned}
A_{N2}={}&3(m-F-z/2)z^2-eJ_t+(V+z-F)H_t\\
&+(-V-2mz-M+2Fm)d_t
+\frac{\Lambda}{2}(B+C-2a-n\ell),
\end{aligned}
$$
$$
A_{E2}=2[3z^2+(m+1)H_t-J_t+(2F-3m-z)d_t].
\tag{18}
$$
这些包含原 $T_1=-2p\epsilon$ 在delta0时仍存在的全部曲率贡献。

为写B侧常项，置
$$
e_B^0=2B-a-2c\ell+c\ell^2,
$$
$$
R_B=mB+d_t+c\ell(C-m),\qquad
S_B=m(2B-a-2c\ell)+d_t+cC\ell^2,
$$
$$
Q_B^0=z(2B-a-2c\ell)+d_t-H_t
+2c\ell(B+C-a-n\ell).
\tag{19}
$$
这些依次是真实
$\tau T_B^2,\tau(dT_B),\tau(dT_B^2),\tau(T_BDT_B)$
的delta0值。没有将D交项丢掉。

于是
$$
2A_{PB}=2B^3-6B^2+3(1+a)B-2a
+c\ell(\ell^2-3-3B\ell+6B),
$$
$$
A_{NB}=\frac{S_B-F e_B^0}{2}-BR_B+FB^2+\frac{Q_B^0}{4},
$$
$$
A_{EB}=-2B^2+(4F-2e)B+ah+2M-4F
+c\ell(\ell+2e-2C).
\tag{20}
$$
C侧 $A_{PC},A_{NC},A_{EC}$ 由真正交换
$(b,B,w_0)\leftrightarrow(c,C,r_0)$ 得出，a、n、m、kappa与local三jet不变。
没有迁任何单边条件公式。

## 6. 全部九个实际D系数

另记
$$
W_2=bw_0^2+cr_0^2,\quad
J_1=bBw_0+cCr_0,\quad J_2=bBw_0^2+cCr_0^2.
$$
三个A侧D系数是
$$
B_{P2}=-\frac32eW_2-3\nu_0\Omega+3m\nu_0^2,
$$
$$
\begin{aligned}
B_{N2}={}&\frac{J_2}{2}-(F/2+z)W_2
-2m\nu_0q_0-\nu_0J_1\\
&+(2z+F)\nu_0^2+q_0\Omega+\frac{\Lambda w_0r_0}{2},
\end{aligned}
$$
$$
B_{E2}=W_2-2\nu_0(q_0+\nu_0).
\tag{21}
$$
特别完整polar $B_N(T_0,T_2)$ 的delta2贡献是
$q_0(\Omega/2-m\nu_0)$；余下的 $N(T_1)$ 贡献不能省略。

B侧系数为
$$
B_{PB}=\frac32(1-B)w_0^2,
$$
$$
B_{NB}=
\frac12[(n-F)w_0^2+w_0q_0+c\ell w_0r_0]
+(1-B)\nu_0w_0,
$$
$$
B_{EB}=w_0(w_0-2\nu_0).
\tag{22}
$$
C侧是
$$
B_{PC}=\frac32(1-C)r_0^2,
$$
$$
B_{NC}=
\frac12[(n-F)r_0^2+r_0q_0+b\ell w_0r_0]
+(1-C)\nu_0r_0,
$$
$$
B_{EC}=r_0(r_0-2\nu_0).
\tag{23}
$$

因此按(17)准确顺序，完整原值字面是
$$
\boxed{
(\kappa P_2,P_B,P_C,\kappa N_2,N_B,N_C,\kappa E_2,E_B,E_C)
=(A_i+D B_i)_{i=1}^9 .}
\tag{24}
$$
这不是只比较最高头或若干特化值；(18)–(23)给全部常项与全部D项。

## 7. 自由二次、普通源理想及未付头

系数基环可取
$$
\mathcal B=
\mathbb Q[m,L,\eta,(mgh e(1-\eta^2))^{-1}],
\qquad
\mathcal C=\mathcal B[\kappa,\kappa^{-1},D].
$$
D尚未付款。保完整
$$
\mathcal E=\mathcal C[\delta]/(\delta^2-D/\kappa).
\tag{25}
$$
它在 $(1,\delta)$ 上自由秩二，包含delta0/D0的全部厚度。
在此源环境中，九来源理想
$$
J=(A_i+DB_i:1\le i\le9)\subset\mathcal C
$$
满足
$$
\boxed{J\mathcal E\cap\mathcal C=J.}
\tag{26}
$$
证明只将任意乘子唯一写为 $u+v\delta$，取常数系数；反向显然。
这只是所列九源的交理想，不把尚待加入的实际K/高原来源删掉或称其交理想不再增加。

全十五来源中 $P_0,E_0,N_0,P_1,E_1,N_1$ 已由显示恢复及Psi0准确消掉，其余九源正是(24)。任意后继若对这些一次D行作普通组合，必须保全部九行及真实分母；不倒某个 $B_i$、不挑一条泛型最高头。

原真实固定K、实际不同支撑、germ、高P/N系数及其它原条件仍需附加。
(25)只说明初始源环境自由二次，不说明其支持局部化或物理后继商仍自由，也不声称存在原物理解。

## 8. 未恢复原环的完整费用

准确顺序是原偶低三恢复、原P1/E1恢复、(6)Psi恢复；其后(8)仅是旧单位下的可逆坐标变化。每一步a、c、p、q、s、trace、D、d、F和五行都同时随动。

(6)(7)已显示新Psi费用，前稿的全部 $\delta_n,\delta_M,\delta_\Lambda,\delta_\nu,\mathcal E$ 差完整保留。
对(18)–(24)任一有限表达式，依固定顺序使用
$$
X^j-Y^j=(X-Y)\sum_{r=0}^{j-1}X^{j-1-r}Y^r,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\quad
d^{-1}-d_*^{-1}=-(d-d_*)/(dd_*)
\tag{27}
$$
返回原普通标签；所有星值逆由旧单位的原逆证书与前面恢复差支付。
真实整体v规范再按P/N的v三次、mean的v二次及 $u-v$ 差有限下降。

本篇没有使用delta0后来可能得到的任何空性或条件单位。
若将来另有整个delta0普通排除，须先准确引用该证书，才可在整个等边原商使用delta逆并由(1)推Psi本身属于原理想；这不是本篇的先验步骤。

因此当前结论严格限于Psi0完整条件面的九源恢复；初始源环境先保L0、eta0、D0、所有首头及全部nil，加入4149原证后L按该证付款。
它提供九个同源一次D式和完整原返回；没有执行数学，没有准备新的计算目标，也没有排空等边图或一般311。
