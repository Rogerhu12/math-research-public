# R150：311等基边另一奇因子内等simple权整面的真实D恢复、三原二次与至多28的有限核心

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC；相关手推起于2026-11-30）。  
纯证明；零研究数学程序、导入、AST、pilot或执行。本文不是FIRST源码或登记。

## 1. 精确条件图与去重

在原rank H5、全单位 $3A+B+C$、等基边 $u=v$ 图内工作。
共同基边按原真实整体Gram尺度归一为 $u=v=1$，保同一个固定K、三个真实A-jet、两个实际simple点和全部原P/N/mean。
记
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1.
\tag{1}
$$
本文从[第4150条九个一次D原源](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-whole-face-nine-original-linear-D-sources-and-free-quadratic-recovery.md)接续，canonical
**aa6cb1d3a193bae20638d01aa68cb7180ba65663**。
该文的准确另一奇因子是
$$
\Psi=g\ell(c-b)-2e^2(B-C).
$$
本篇只在
$$
\boxed{\Psi=0,\qquad \eta=(c-b)/n=0}
\tag{2}
$$
上给新的普通结论。
因为n为旧单位，第二条件与 $c-b=0$ 是同一个普通理想条件。
B、C在这里始终是原d的两simple行值，并非实际支撑位置。

原 $m,g,h,e,n,z,\kappa,b,c$ 单位沿已刊等基边头与曲率来源使用。
[第4149条](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-cross-edge-zero-and-global-cross-edge-unit.md)已在整个等基边图付
$\ell,\Lambda,L$，其中 $L=\Lambda/(2z^2)$。
本篇的全部纯推不使用任何 $\delta=w-r$ 的逆，也不使用 $D=\kappa\delta^2$ 的逆。
写稿期间，第4153条独立FIRST已完整返回；第4154条据该实际普通证书给整个delta0排除。
本篇的推导不依赖那次闭合。
在实际原图附加4154时，delta成为单位，再由本文(17)付款 $D_*$ 及 $3y-5m+1$；
因此下文初始源环境保留的 $D_*=0$ 厚纤维，不是仍开放的物理分支。

去重记录：定向检索本题
“three-plus-one-plus-one equal Psi eta zero”、
“three-plus-one-plus-one equal weights symmetric”、
“eta-zero nine-linear-D”，并只读当前结果索引中全部311/equal/Psi/eta相关条目。
已有的是九行一般恢复、ell付款和delta0系列；
未见同一(2)整面上的以下真实P2一次恢复、完整N2低二次及三行有限核心。
本文不重报原九行表为新增排除。

## 2. 同一真实Gram上的两个参数

在(2)上令 $y=B=C$。
由第4150条的可逆坐标变化
$$
y=\frac m2+\frac{e^2L}{m},
\qquad
L=\frac{m(2y-m)}{2e^2}
\tag{3}
$$
得到
$$
n=\frac{2m^3}{g},\quad a=1-n,\quad b=c=\frac n2,
\quad z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},
$$
$$
F=\frac{m^2}{g}y-\frac{mh(m-2)}{2g},
\qquad
\ell=\frac{h^2(2y-m)}{m^3},
\qquad
k=b\ell=c\ell=\frac{h^2(2y-m)}g,
\qquad
\Lambda=\frac{nk}{2}.
\tag{4}
$$
这里小写k只是实际边量 $b\ell$，不是固定物理矩阵K。
(3)不选根、不反未知y头。
第4149条的L单位等价于本图 $2y-m$ 的付款；它只用于本篇末端的纯基支持局部化，不作为消元的新行。

置
$$
T=y-a-k,\qquad
H_t=nT,\qquad
d_t=2F-am-ny,\qquad
S_t=d_t-az-H_t.
\tag{5}
$$
完整原一次量为
$$
w=\delta/2,\quad r=-\delta/2,\quad \nu=q=0,\quad
p=z/\kappa,\quad h_{\rm G}=j=T/\kappa,\quad s=S_t/\kappa^2.
\tag{6}
$$
特别 $T_1$ 的曲率项没有消失。

原代数和trace是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;b;c).
$$
五个真实行完整写成
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),\\
T_1&=(-2p\epsilon;\delta/2;-\delta/2),\\
T_2&=(p+s\epsilon^2;T/\kappa;T/\kappa),\\
T_B&=(1+\delta\epsilon/2+T\epsilon^2/\kappa;0;\ell),\\
T_C&=(1-\delta\epsilon/2+T\epsilon^2/\kappa;\ell;0).
\end{aligned}
\tag{7}
$$
完整Frobenius算子仍按
$$
\mathcal D(Y)=
aY_0T_0+\kappa(Y_0T_2+Y_1T_1+Y_2T_0)
+bY_BT_B+cY_CT_C
\tag{8}
$$
定义。
原 $d=\mathcal D1=(m,0,d_t/\kappa;y;y)$，
$F=\tau d/2$ 与(4)一致。
没有另选Gram、支撑或germ。

原P/N/mean的定义不变：
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$
$$
N(Y)=\frac12\tau[(d-F)Y^2]-\tau Y\,\tau(dY)
+F(\tau Y)^2+\frac14\tau(Y\mathcal D Y),
$$
$$
E_{\rm raw}
=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2\mathcal Dd-2d^2+4Fd.
\tag{9}
$$
$P_2$ 是原 $P(T_0+tT_1+t^2T_2)$ 的t二次系数，
$N_2=B_N(T_0,T_2)+N(T_1)$；
$E_2$ 是(9)的epsilon二次坐标。

## 3. 全部九个原值在本图的准确表

记
$$
D=\kappa\delta^2,\qquad
E=-2y^2+(4F-2e+2n)y+ah-4F+\frac{2k^2}{n}+2k(e-y).
\tag{10}
$$
此处E是原 $E_B$ 的D常项，不是整个向量(9)。
为保完整N交项，定义
$$
e_0=2y-a-2k+\frac{2k^2}{n},
\qquad
R=my+d_t+k(y-m),
$$
$$
S=m(2y-a-2k)+d_t+\frac{2yk^2}{n},
$$
$$
Q=z(2y-a-2k)+d_t-nT+2k(2y-a-2k).
\tag{11}
$$
它们分别为 $\tau T_B^2,\tau(dT_B),\tau(dT_B^2),
\tau(T_B\mathcal DT_B)$ 的D常项。

令
$$
2P=2y^3-6y^2+3(1+a)y-2a
+k(\ell^2-3-3y\ell+6y),
$$
$$
N=\frac{S-Fe_0}{2}-yR+Fy^2+\frac Q4.
\tag{12}
$$
再令
$$
A_{P2}=\frac32[-hnT+2Vd_t-6mz^2],
$$
$$
\begin{aligned}
A_{N2}={}&3(m-F-z/2)z^2-enyT+(V+z-F)nT\\
&+(-V-2mz-ny+2Fm)d_t+\Lambda T,
\end{aligned}
$$
$$
A_{E2}=2[3z^2+nT(m+1-y)+(2F-3m-z)d_t],
$$
$$
B_N=n(y-F-2z)-\Lambda.
\tag{13}
$$
小写 $B_N$ 在(13)只是一个显示标量，不是N的双线性polar。

把(7)代回(9)，或将4150的全部九行在eta0普通特化，得字面表
$$
\begin{aligned}
\kappa P_2&=A_{P2}-\frac{3en}{8}D,\\
P_B=P_C&=P+\frac{3(1-y)}8D,\\
\kappa N_2&=A_{N2}+\frac{B_N}{8}D,\\
N_B=N_C&=N+\frac{n-F-k}{8}D,\\
\kappa E_2&=A_{E2}+\frac n4D,\\
E_B=E_C&=E+\frac14D.
\end{aligned}
\tag{14}
$$
全部九个标签均保留，三个交换相等是同一真实trace及
$(B,C,\epsilon,\delta)\mapsto(C,B,-\epsilon,-\delta)$ 的精确结果。
这不是只比较首项。
尤其(13)保留 $B_N(T_0,T_2)$ 和 $N(T_1)$ 两项；
(11)保留 $\tau(T_B\mathcal DT_B)$。

## 4. 原P2自己给一次D恢复

从(4)(5)直接有
$$
\frac{d_t}{m}-T=\frac{he}{g}[3y-2(m+1)],
\qquad
\frac{2V}{n}=\frac hm,\qquad
\frac{6mz^2}{n}=\frac{3h^2e^2}{g}.
\tag{15}
$$
于是
$$
A_{P2}=\frac{3en}{2}\frac{h^2}{g}(3y-5m+1).
$$
定义
$$
c_0=\frac{h^2}{g},\qquad
s_0=3y-5m+1,\qquad
D_*=4c_0s_0,\qquad Z=D-D_*.
\tag{16}
$$
原一次恢复是
$$
\boxed{\kappa P_2=-\frac{3en}{8}Z,\qquad
Z=-\frac{8\kappa}{3en}P_2.}
\tag{17}
$$
头 $3en/8$ 是既有单位；这里没有除delta或D。
所以原P2全部厚度等价于 $D=D_*$。
$D_*$ 可以为零，本证明继续保这一整纤维。

## 5. 两条真实二次与完整其余五源

定义
$$
Q_P=E+c_0s_0,
$$
$$
Q_E=\frac{A_{E2}}n-E
=\frac{6z^2}{n}+2T(m+1-y)
+\frac{2(2F-3m-z)d_t}{n}-E.
\tag{18}
$$
从(14)(17)得到准确原标签
$$
\boxed{
Q_P=E_B+\frac{2\kappa}{3en}P_2,\qquad
Q_E=\frac{\kappa}{n}E_2-E_B.}
\tag{19}
$$
两式都是y二次多项式，全部系数属于
$\mathbb Q[m,(mgh e)^{-1}]$。
未把必要方程的系数再当作独立原方程。

N2与两个simple节点的未用条件完整定义为
$$
Q_N=2A_{N2}+B_Nc_0s_0,\qquad
R_P=2P+3(1-y)c_0s_0,\qquad
R_N=2N+(n-F-k)c_0s_0.
\tag{20}
$$
$Q_N$ 对y至多二次，$R_P,R_N$ 至多三次。
本篇不宣称它们与(18)代数独立，也不丢弃其中任何一个。

九个原值的全部差现在是
$$
\begin{aligned}
\kappa P_2&=-3enZ/8,\\
P_B=P_C&=R_P/2+3(1-y)Z/8,\\
\kappa N_2&=Q_N/2+B_NZ/8,\\
N_B=N_C&=R_N/2+(n-F-k)Z/8,\\
\kappa E_2&=n(Q_E+Q_P)+nZ/4,\\
E_B=E_C&=Q_P+Z/4.
\end{aligned}
\tag{21}
$$
因此在同一既有单位环中有双向普通理想等式
$$
\boxed{
(\kappa P_2,P_B,P_C,\kappa N_2,N_B,N_C,\kappa E_2,E_B,E_C)
=(Z,Q_P,Q_E,Q_N,R_P,R_N).}
\tag{22}
$$
(17)(19)(21)逐项给出双向乘子。
没有只保一个泛型根、只保零点集或先约化。

## 6. QE的全图已付二次头

在(4)写
$$
F=f_1y+f_0,\quad f_1=m^2/g,
\qquad k=k_1y+k_0,\quad k_1=2h^2/g,
$$
$$
d_t=d_1y+d_0,\quad d_1=-2m^2e/g,\qquad
T=t_1y+t_0,\quad t_1=1-k_1.
$$
由(10)(18)
$$
[y^2]Q_E=-2t_1+\frac{4f_1d_1}{n}-[y^2]E
=\frac{4h}{g}\left(3m-2-\frac{h^3}{m^3}\right).
$$
完整普通恒等式
$$
m^3(3m-2)-h^3=ge^3
$$
给
$$
\boxed{[y^2]Q_E=\frac{4he^3}{m^3}.}
\tag{23}
$$
故
$$
q_E=\frac{m^3}{4he^3}Q_E
\tag{24}
$$
是整个(2)上的真首一二次。
付款只使用m/h/e旧单位，没有对任一未知头分图。

## 7. 四列伴随的非零必要纯m多项式

取共同实际清分母
$$
H=m^3g,\qquad P^\flat=HQ_P,\qquad Q^\flat=HQ_E.
\tag{25}
$$
(4)(5)(10)(18)逐项表明两式都在 $\mathbb Q[m,y]$ 中。
写
$$
P^\flat=p_0+p_1y+p_2y^2,\qquad
Q^\flat=q_0+q_1y+q_2y^2.
$$
按y次数0、1、2，各系数的m次数有上界
$$
\deg_m p_j,\deg_m q_j\le7-j\qquad(0\le j\le2).
\tag{26}
$$
例如唯一含n逆的项 $k^2/n$ 和
$(2F-3m-z)d_t/n$ 乘H后均为多项式；
常项至多7次，y一次项至多6次，y二次项至多5次。
这给准确分母账，而不是仅借泛域有理表示。

固定四列为
$$
P^\flat,\quad yP^\flat,\quad Q^\flat,\quad yQ^\flat
$$
的0至3次系数，矩阵是
$$
\mathcal S=
\begin{pmatrix}
p_0&0&q_0&0\\
p_1&p_0&q_1&q_0\\
p_2&p_1&q_2&q_1\\
0&p_2&0&q_2
\end{pmatrix},
\qquad
R_\eta(m)=\det\mathcal S.
\tag{27}
$$
逐列乘回 $\mathcal S\operatorname{adj}(\mathcal S)e_0
=R_\eta e_0$，
得到一次y乘子的完整普通身份
$$
R_\eta=(A_0+A_1y)P^\flat+(B_0+B_1y)Q^\flat,
\qquad A_i,B_i\in\mathbb Q[m].
\tag{28}
$$
再接(19)，它是三个原标签 $P_2,E_2,E_B$ 的普通组合。
没有倒 $\det\mathcal S$。

行i与位移j列中的次数至多 $7+j-i$；
四列位移分别0、1、0、1，四行指标总和6。
每个行列式项的m次数至多
$$
4\cdot7+(0+1+0+1)-(0+1+2+3)=24.
$$
因此
$$
\deg R_\eta\le24.
\tag{29}
$$

为证明(27)不是恒零，只在定义环境取m=2。
所有用于(25)的分母此时非零；
这不是断言该值是原物理解。
直接手代为
$$
E=\frac3{10}(7y^2-2y-19),\quad
Q_P=\frac3{10}(7y^2+16y-73),\quad
Q_E=\frac3{10}(5y^2-58y+100),\quad H=40.
\tag{30}
$$
令
$$
f=7y^2+16y-73,\qquad q=5y^2-58y+100,\qquad
L_1=162y-355.
$$
完整常数返回是
$$
7q-5f=-3L_1,
\qquad
162^2f-(7L_1+7562)L_1=-113477.
\tag{31}
$$
所以f、q在 $\mathbb Q[y]$ 中互素，且两者二次头均非零。
固定四列Sylvester矩阵在m=2非退化，故
$$
\boxed{R_\eta\in\mathbb Q[m]\setminus\{0\},\quad
\deg R_\eta\le24,\quad R_\eta\in I_{\rm original}+(\Psi,\eta)}
\tag{32}
$$
于已付旧单位原环中。
这里的理想归属包含第10节全部恢复误差。
本篇没有计算、因式分解或声明Reta的准确次数，也没有把(30)用作整图判定。

## 8. 完整N2的新低二次与三行普通伴随

本节使用(13)中尚未用于(27)的真实N2。
两条全部系数的普通恒等是
$$
-V-2mz-ny+2Fm=eV,
\qquad
V+z-F-ey+\frac k2=\frac z2.
\tag{32a}
$$
故(13)的完整常项成为
$$
A_{N2}=3(m-F-z/2)z^2+\frac{nz}{2}T+eVd_t.
$$
代(4)(5)并保常项与y项，精确得到
$$
A_{N2}=\frac{m^3h^2e}{2g^3}
\left(12m^3-22m^2+17m-5-4me\,y\right),
$$
$$
B_N=\frac{m^3e}{g^2}
\left(7mh-2(5m-2)y\right).
\tag{32b}
$$
这里没有删掉完整 $N(T_1)$ 或 $B_N(T_0,T_2)$ 中的一项；
(32a)只是对已经完整列出的(13)作恒等收项。
特别 $A_{N2}$ 在此图实际对y只有一次。

令
$$
J=-6(5m-2)y^2+(88m^2-47m+4)y
-58m^3+27m^2+10m-5,
\qquad
\alpha_N=\frac{m^3h^2e}{g^3}.
\tag{32c}
$$
从(20)(32b)逐项展开
$$
Q_N=\alpha_N J.
$$
其原源和未恢复D差直接是
$$
\boxed{
\alpha_N J
=2\kappa N_2-\frac{B_N}{4}Z
=2\kappa N_2+\frac{2B_N\kappa}{3en}P_2.}
\tag{32d}
$$
所以J只使用完整原N2和P2；逆 $\alpha_N$ 仅由旧m/g/h/e付款。
没有倒J的未知二次头 $5m-2$，也不把它变成单位。

写 $J=j_0+j_1y+j_2y^2$，
固定三列系数矩阵
$$
\mathcal T(m)=
\begin{pmatrix}
p_0&q_0&j_0\\
p_1&q_1&j_1\\
p_2&q_2&j_2
\end{pmatrix},
\qquad
C_\eta(m)=\det\mathcal T(m).
\tag{32e}
$$
由 $\mathcal T\operatorname{adj}(\mathcal T)e_0=C_\eta e_0$，
再左乘 $(1,y,y^2)$，得到完整普通返回
$$
\boxed{
C_\eta=c_1(m)P^\flat+c_2(m)Q^\flat+c_3(m)J,
\qquad
(c_1,c_2,c_3)^{\mathsf T}
=\operatorname{adj}(\mathcal T)e_0.}
\tag{32f}
$$
这三乘子只在 $\mathbb Q[m]$ 内；
接(19)(32d)就回同一四个实际标签
$P_2,N_2,E_2,E_B$，未倒任一子式。

前两列第i行的m次数至多 $7-i$，第三列至多 $3-i$。
因此每个三阶行列式项的m次数至多
$$
7+7+3-(0+1+2)=14.
$$
在同一只作非恒零见证的m=2定义环境，
$$
J=-48y^2+262y-341,
\qquad P^\flat=12f,\quad Q^\flat=12q
$$
而f、q仍是(31)的两个完整二次。
三个完整系数行的直接整数恒等给
$$
243J+737f+1301q=-6564,
$$
$$
\det
\begin{pmatrix}
-73&16&7\\
100&-58&5\\
-341&262&-48
\end{pmatrix}=-13128.
\tag{32g}
$$
矩阵(32e)在此是上矩阵转置后前两列各乘12，
所以 $C_\eta(2)=12^2(-13128)\ne0$。
这仍不是在一个原物理解上取值。

于是新增的、未计算或因式分解的准确必要式为
$$
\boxed{
C_\eta\in\mathbb Q[m]\setminus\{0\},
\quad \deg C_\eta\le14,
\quad C_\eta\in I_{\rm original}+(\Psi,\eta).}
\tag{32h}
$$
(32f)和(32d)给全部普通原乘子。
旧四列Reta链(27)–(32)仍是另一个正确的中间原桥；
本篇最终长度界改用真正加入原N2的(32h)，并非重算旧目标或将一个定义系数当新方程。

## 9. 全幂零有限核心与准确28/56范围

先取纯m基
$$
A_0=\mathbb Q[m,(mgh e)^{-1}]/(C_\eta).
$$
因(32h)，它是有限Artin的Q代数，允许为零环，且
$$
\dim_{\mathbb Q}A_0\le\deg C_\eta\le14.
$$
再取
$$
A_1=A_0[y]/(q_E).
\tag{33}
$$
(24)首一，所以 $A_1$ 在A0上初始自由秩二，基为1、y；
没有对Ceta或Reta平方自由化，也没有选其中一个根。
因而
$$
\dim_{\mathbb Q}A_1\le28.
\tag{34}
$$
附加其余 $Q_P,J,R_P,R_N$ 以及已得Reta普通关系都是取商。
凡是已经显示为这个纯Artin基元素的实际支持，例如
$2y-m$、ell或L，可以先在该有限Artin基中局部化；
这种局部化是其若干Artin直因子的商，长度不会增加。
记这样所得的必要纯基为A。
(34)仍成立。

实际kappa从未被设成1。
在完成上述纯基支持后，保完整
$$
A[\kappa,\kappa^{-1},\delta]/
\left(\delta^2-\frac{D_*}{\kappa}\right).
\tag{35}
$$
这是在 $A[\kappa,\kappa^{-1}]$ 上初始自由秩二，基1、delta。
因而作为 $\mathbb Q[\kappa,\kappa^{-1}]$ 模，
它至多56个生成元。
作为初始源环境，(35)包含Dstar0/delta0的全部二次厚度；
若Dstar有幂零，也没有被提前删去。
实际附加第4154条时，delta单位与(17)给Dstar单位，
可先在纯Artin基局部化Dstar，再保(35)，其中
$\delta^{-1}=\kappa\delta/D_*$。
这样仍不增加上述28/56界；初始Dstar0不称开放物理分支。

本界严格是归一后的参数/trace/Gram必要核心。
继续取商不会增加所述生成界。
任意另依赖kappa、delta或物理位置的局部化，
以及实际固定K、支撑位置、germ和其它原高系数的增添变量，
不被无条件纳入(34)(35)的Q长度或模块生成界。
没有把相对有限核心称作整个物理位置空间长度；
也没有由(32)–(35)宣称本条件面排空。

## 10. 未取商原源与同尺度的全部有限返回

第一层沿4150完整费用顺序：
原偶三低源、原P1/E1、Psi恢复及真实坐标(3)。
所有a/b/c、trace、五行、完整算子D和d/F一起随动，
包含前稿列明的 $\delta_n^2$ 与所有odd差。

第二层把eta0普通回填到4150的同一模型。
保 $y=x_0$，直接有
$$
b-n/2=-n\eta/2,\qquad c-n/2=n\eta/2,
$$
$$
B-y=\frac{h^2\eta L}{m(1-\eta)},\qquad
C-y=-\frac{h^2\eta L}{m(1+\eta)},
$$
$$
\ell-\ell_0=\frac{\ell_0\eta^2}{1-\eta^2},
\qquad
\ell_0=\frac{2h^2e^2L}{m^4},
$$
$$
w-\delta/2=r+\delta/2=\frac{\eta(1-2L)\delta}{2},
\quad
\nu=-mL\eta\delta,\quad q=-zL\eta\delta/\kappa.
\tag{36}
$$
此处 $1\pm\eta$ 的逆正是前稿b/c/n旧单位付款。
a/n/z/F/M/L不随eta变化；其余行和交迹按(36)正向代入，
不是只在一个数值点求值。
所以(14)与未特化九值的全部差明确属于原eta理想。

第三层仅用(17)消去D。
所有九值对D一次，(21)已经逐项写出完整差，不需无限展开。
(28)(32f)的乘子由两个固定有限伴随给出；
将(19)(21)(32d)及前两层差代回，得到实际原标签乘子。
(32a)–(32d)本身是同一恢复环境内的字面恒等式，
其未恢复差仍以同一有限规则逐项返回，不增加任何外部来源。

对任一有限多项式或已付有理表达式，逐层使用
$$
X^j-X_*^j=(X-X_*)\sum_{r=0}^{j-1}X^{j-1-r}X_*^r,
$$
$$
UV-U_*V_*=(U-U_*)V+U_*(V-V_*),
\qquad
s^{-1}-s_*^{-1}=-\frac{s-s_*}{ss_*}.
\tag{37}
$$
星值逆只取上述已付旧支持，并由其原逆证与前面误差作有限回填。
这同时处理(28)(32f)的所有系数与N的完整D交项。

最后，原等基边整体v规范按P/N的三次、mean的二次单位尺度乘回，
并保 $u-v$ 的实际定义差。
没有选择kappa平方根、没有移动真实两个simple点，
也没有从其它支撑分拆迁入单位。
(32)(32h)都是整个(2)原厚条件面上的普通必要式；
(22)(34)(35)保留下游仍需处理的全部实际原约束。

## 11. 本篇完成范围

新增结果是原P2的完整一次D恢复，
九原值与一个恢复差及五余源的双向普通等价，
两个真实二次及其已付首一头、完整N2的新低二次，
以及固定四列与三列伴随的全部普通原返回。
最终非零必要Ceta次数至多14，纯基长至多28；
保实际kappa和delta二次时初始至多56生成元。
所有原nil、未知必要多项式因子、两个二次根及原物理来源完整保留；
Dstar0在初始定义环境保留，实际附4154后按已成原证排除。

没有新数学调用，没有重跑任何旧FIRST、失败尾或资源尾。
本篇没有给eta0、Psi0、等基边或一般311的空性结论。
