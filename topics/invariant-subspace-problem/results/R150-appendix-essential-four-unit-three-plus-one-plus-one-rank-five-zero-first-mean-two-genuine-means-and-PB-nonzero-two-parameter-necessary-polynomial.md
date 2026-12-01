# R150：一般311零首均值面三真even源的普通范数、九列伴随与必要两参数曲线

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇是纯原恒等式证明。数学程序、import、AST、pilot、因式、resultant求值及FIRST执行均为0。下面的固定行列式是一个完整多项式定义；模7部分是纸面非恒零证明，不是对原物理图取一个根或作数学预运行。

## 1. 原范围与新增结论

令 $I$ 为 essential-four、rank $H_5$、真实支撑 $3A+B+C$ 的完整普通理想，置
$$
J_m=I+(m_{\rm raw}).
\tag{1}
$$
所有真实位置、固定 $K$、germ、尺度、全最高/二阶/mean与rank条件仍保留。

本篇接完整零首均值恢复稿
**994263f4d08b47b2a48acc3e1e13472f66a1d5e1**。
该稿从真正的 $B_{P2}=3z/2$ 得 $P_2$ 一次恢复 $F$，以及完整首一 $\nu$ 三次；没有使用已撤回未刊稿2a8249的错误F三次链。
原十五源来自 **e75f291baea3e8b5fa317966a8672289845d81d4**，两非零不等基边的完整原表是 **1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。
共同 $(m_{\rm raw},p_{\rm raw})$ 普通排除取 **8a9c6343c202399aaa9ced157dbe74827ca84d4a**。

本篇使用全部八个保留even源的同一环境，只把其中
$$
E_C-t^2E_B,\qquad P_B
\tag{2}
$$
作新的普通组合。新增结论是一个字面固定的
$$
0\ne\mathcal R(t,c)\in\mathbb Q[t,c],\qquad
\mathcal R(t,c)\in J_m
\tag{3}
$$
于已付规范图中的完整原返回。这里 $t=v/u$。
(3)是必要纯两参数条件，不声称其零面为空、零维、约化或已完成字段排除。
未用的 $P_C,N_2,N_B,N_C,E_2$ 仍完整保留。
没有新FIRST，也没有变更任何已登记输入或冻结尾。

## 2. 同一实际Gram、旧单位与真实原形式

仅以已付原 $u$ 整体除同一Gram，取 $u=1,v=t$，原 $\tau$ 不变。
原代数及五个实际行仍为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1,
$$
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;t),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;H_B/\kappa;H_C/\kappa),\\
T_B&=(1+w\epsilon+(H_B/\kappa)\epsilon^2;0;\ell),&
T_C&=(t+r\epsilon+(H_C/\kappa)\epsilon^2;\ell;0).
\end{aligned}
\tag{4}
$$
这里 $s_A$ 是原二阶Gram参数，不是以下短记 $s=t-1$。
完整算子始终是
$$
\mathsf D X=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+\kappa X_0T_2
+bX_BT_B+cX_CT_C,
\qquad d=\mathsf D1,\quad F=\tau d/2.
\tag{5}
$$
真实形式为
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((d-F)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2\mathsf Dd-2d^2+4Fd.
\tag{6}
$$
没有把恢复后的 $F,d,\mathsf D$ 独立自由化。

在 $J_m$ 中，已付 $p,\kappa,c,t,t-1,t+1$。
记
$$
s=t-1,\quad h=t+1,\quad y=B=\tau T_B,\quad
\alpha=ct\,s,\quad K=t^2+t+1.
\tag{7}
$$
$\alpha$ 只是本篇短记，不是新的物理位置或germ尺度。
完整前五步恢复给
$$
b=-ct^3,\quad a=1+c(t^3-1),\quad
z=\kappa p=ct\,s h,\quad V=\frac{ct^2s}{2},
\quad C=t^2y-\frac{ts}{2}.
\tag{8}
$$
因此以下唯一纯基支持
$$
S=ct(t-1)(t+1)=ctsh
\tag{9}
$$
全部来自已付原单位；不含 $F,\nu,y,D^\sharp$ 或未知头。

## 3. 两个一次F值与全首一nu三次

记原一次恢复中的 $F^\flat,F^\sharp$ 为 $F_0,F_1$。
把该稿的原表达式收成显式纯基式，得到
$$
\boxed{
F_0=
\frac{tK+\alpha(2t^3+2t^2+t+2)
-2t(K+\alpha t)y}{2h^2},}
\tag{10}
$$
$$
\boxed{
F_1=
\frac{2th(1-4\alpha)y-ts-2\alpha(5t^2+13t+7)}
{18h}.}
\tag{11}
$$
这是对已审 $F^\flat=-A_{P2}(F=0)/(3zh/2)$、
$F^\sharp=-2\Pi_0/(9z)$ 的恒等改写。
例如先取 $x=2ty-s$，则原 $P_2$ 常数恰给
$$
F_0=\frac{\alpha(2t^3+t^2+2t+2)+K-(K+\alpha t)x}{2h^2},
$$
再代 $x=2ty-s$ 即(10)；同样把原 $\Pi_0$ 收项即(11)。
这里只除旧 $h$ 与非零有理常数。

定义
$$
G=h(F_0-F_1),\qquad X=D_\nu=\kappa\nu^2.
\tag{12}
$$
$G$ 对 $y$ 至多一次，且不把 $G$ 付为单位。
真两原来源完整给
$$
\varepsilon_F:=F-F_0+\frac{\kappa\nu^2}{h}
=\frac{2\kappa P_2}{3zh},
$$
$$
q_3:=\nu^3-\frac G\kappa\nu
=\frac{2\nu P_2}{3z}-\frac{2hN_1}{9\kappa z}.
\tag{13}
$$
反向也是原普通身份：
$$
P_2=\frac{3zh}{2\kappa}\varepsilon_F,\qquad
N_1=\frac{9z}{2}\nu\varepsilon_F-\frac{9\kappa z}{2h}q_3.
\tag{14}
$$

所以完整首一三次环境是
$$
\mathcal E=
\mathcal B_0[\kappa^{\pm1},\nu]/(\nu^3-G\nu/\kappa),
\qquad
\mathcal B_0=\mathbb Q[t,c,y,S^{-1}].
\tag{15}
$$
它对基自由三，保 $\nu=0$、$G=0$ 与所有nil厚度。
其even坐标满足
$$
Q_X:=X^2-GX=\kappa^2\nu q_3.
\tag{16}
$$
(16)是普通来源，未约掉 $\nu$ 或 $X$；
$X=0$ 的拉回是 $\nu^2=0$，不能改成普通商 $\nu=0$。

以下先把 $X$ 当独立多项式变量，置
$$
F(X)=F_0-\frac Xh,\qquad
\ell(X)=\frac{s}{ct^2}\left(F(X)-z+ty-\frac t2\right),
$$
$$
\omega(X)=\frac{2F(X)+3z/2+2Vy}{V},
\qquad \rho(X)=t\omega(X)-s.
\tag{17}
$$
真正返回时取 $X=\kappa\nu^2,w=\omega\nu,r=\rho\nu$，
并保(13)的实际 $\varepsilon_F$ 费用。

## 4. 三个实际even值，而不是替代的自由条件

仍按(5)恢复
$$
M=by+cC,\quad M_2=2F-M,\quad
H_B=y-a-c\ell,\quad H_C=C-at-b\ell.
\tag{18}
$$
这里及以下 $F,\ell,\omega,\rho$ 取(17)；所有 $\mathsf D,d$ 同时变化。
完整内部坐标实际为
$$
p=\frac z\kappa,\qquad
q=\frac{\nu-bw-cr}{\kappa},\qquad
s_A=\frac{M_2-az-bH_B-cH_C}{\kappa^2},
\qquad
d=(\nu\epsilon+(M_2/\kappa)\epsilon^2;y;C).
\tag{18a}
$$
故 $\tau d=2F$ 仍是同一原定义，不是另加自由标量。
定义实际有限迹
$$
\begin{aligned}
T_{B2}&=a+2H_B+c\ell^2,&
T_{B3}&=a+3H_B+c\ell^3,&
L_{B1}&=M_2+cC\ell,\\
T_{C2}&=at^2+2tH_C+b\ell^2,&
L_{C1}&=tM_2+by\ell .
\end{aligned}
\tag{19}
$$
完整(6)逐项给
$$
\begin{aligned}
\mathcal E_B(X)
&=T_{B2}-2L_{B1}-2y^2+4Fy+X\omega(\omega-2),\\
\mathcal E_C(X)
&=T_{C2}-2L_{C1}-2C^2+4FC+X\rho(\rho-2),\\
\mathcal P_B(X)
&=\frac{T_{B3}}2-\frac32yT_{B2}+y^3
+\frac32(1-y)X\omega^2.
\end{aligned}
\tag{20}
$$
这是原 $E_B,E_C,P_B$ 的恢复像，不是只取必要的某个头。
特别 $P_B$ 的 $X$ 项保真实完整 $T_1$ 曲率恢复；没有删 $\nu=0$ 或另一根。

由 $\rho=t\omega-s$ 字面有
$$
\rho(\rho-2)-t^2\omega(\omega-2)=t^2-1.
\tag{21}
$$
因此
$$
\mathcal E(X):=\mathcal E_C(X)-t^2\mathcal E_B(X)
=e_0+e_1X+e_2X^2,\qquad
\mathcal P(X):=\mathcal P_B(X)=p_0+p_1X+p_2X^2+p_3X^3.
\tag{22}
$$
全部 $e_i,p_i\in\mathcal B_0$，没有对任何最高头作逆。
从(17)–(20)还能直接看出
$$
\deg_{y,X}\mathcal E\le2,\qquad
\deg_{y,X}\mathcal P\le4,\qquad
\deg_y p_0\le3 .
\tag{23}
$$

## 5. 完整模二次余商与两条纯基原组合

定义实际有限系数
$$
a_E=e_0,\quad b_E=e_1+Ge_2,\quad Q_E=e_2,
$$
$$
a_P=p_0,\quad b_P=p_1+Gp_2+G^2p_3,\quad
Q_P=p_2+p_3(X+G).
\tag{24}
$$
于是有字面恒等式
$$
\mathcal E=a_E+b_EX+Q_EQ_X,\qquad
\mathcal P=a_P+b_PX+Q_PQ_X.
\tag{25}
$$
这包括全部余商，不只验证二次商中的零。
(24)没有以 $(\mathcal E(G)-\mathcal E(0))/G$ 或相似分式定义系数；
即使 $G=0$ 也原封有效。

由(23)及 $\deg_yG\le1$，
$$
\deg_y a_E\le2,\quad \deg_y b_E\le1,\quad
\deg_y a_P\le3,\quad \deg_y b_P\le3.
\tag{26}
$$
取两条纯基多项式
$$
\mathcal N=a_E(a_E+Gb_E),\qquad
\mathcal C=a_Eb_P-a_Pb_E.
\tag{27}
$$
它们的完整普通来源是
$$
\boxed{\begin{aligned}
\mathcal N
={}&(a_E+Gb_E-b_EX)\mathcal E\\
&+\{b_E^2-(a_E+Gb_E-b_EX)Q_E\}\,Q_X,
\end{aligned}}
\tag{28}
$$
$$
\boxed{
\mathcal C=b_P\mathcal E-b_E\mathcal P
+(b_EQ_P-b_PQ_E)Q_X.}
\tag{29}
$$
因此两者直接属于原 $E_B,E_C,P_B,P_2,N_1$ 与六步恢复费用的普通理想。
$\mathcal N$ 虽可称该二次代数上的范数，却从来不作逆。

同时
$$
\deg_y\mathcal N\le4,\qquad \deg_y\mathcal C\le5.
\tag{30}
$$
没有把这两条与其它八行的理想宣称相等；它们是有实际原乘子的必要条件。
八个even源整体仍为
$$
P_B,\ P_C,\ \kappa N_2,\ N_B,\ N_C,\ \kappa E_2,\ E_B,\ E_C.
\tag{31}
$$

## 6. 只用旧S的明确正清分母

对下表每个对象 $H$，所列整数 $d$ 表示
$S^dH\in\mathbb Q[t,c,y,X]$，系数中仅剩有理常数。
这是一张从实际表达式逐层得到的保守账，不倒未知分母：

| 对象 | 可用的 $S$ 幂 |
|---|---:|
| $F_0,F(X),G$ | 2 |
| $F_1$ | 1 |
| $\ell(X),\omega(X),\rho(X)$ | 4 |
| $e_i$ | 8 |
| $p_i$ | 12 |
| $a_E,b_E$ | 8，10 |
| $a_P,b_P$ | 12，16 |
| $\mathcal N,\mathcal C$ | 20，24 |

例如 $S^2/h^2=c^2t^2s^2$，$S/h=cts$，
$$
\frac{S^2}{ct^2}=cs^2h^2,\qquad
\frac{S^2}{V}=2csh^2
\tag{32}
$$
都是多项式。
(17)先给 $\ell,\omega$ 的幂4；
(19)(20)的 $\ell^2,\omega^2,\ell^3$ 给幂8与12。
(24)乘至多 $G^2$，所以 $b_E,b_P$ 分别用10、16。
最后(27)用
$8+\max(8,2+10)=20$ 与
$\max(8+16,12+10)=24$。
每个实际除法的除数只为 $2,3,c,t,s,h,V$ 的已列乘积。

固定
$$
F_4=S^{20}\mathcal N,\qquad
G_5=S^{24}\mathcal C
\quad\in\mathbb Q[t,c,y].
\tag{33}
$$
它们的下标是完整次数上界，不表示每个纤维都保头。
未知 $t,c$ 因子零面从未删去。
这些正乘只增加旧单位，不改变(28)(29)的普通来源。

## 7. 固定九列的完整伴随原返回

在基 $1,y,\ldots,y^8$ 中取固定九列
$$
\mathsf S_9=
\operatorname{coef}_{0:8}
(F_4,yF_4,y^2F_4,y^3F_4,y^4F_4,\
G_5,yG_5,y^2G_5,y^3G_5).
\tag{34}
$$
定义
$$
\boxed{\mathcal R(t,c)=\det\mathsf S_9\in\mathbb Q[t,c].}
\tag{35}
$$
令第一坐标列为 $e_0$。
把 $\operatorname{adj}(\mathsf S_9)e_0$ 的前五/后四项
分别组成 $A(y),B(y)$，则字面
$$
\boxed{\mathcal R=A(y)F_4+B(y)G_5.}
\tag{36}
$$
(36)是伴随多项式身份，不用 $\det\mathsf S_9$ 的逆，也不要求任何纤维中头保持。
结合(28)(29)(33)，它已有完整正乘回原源的有限表示。

即使某个 $t,c$ 纤维使 $F_4$ 或 $G_5$ 降次，(34)仍是同一固定矩阵，
(36)仍成立；没有从固定次数上界偷付其最高系数。
下面只证明定义(35)不是零多项式。

## 8. 模7的原表非恒零见证

仅为证明(35)非恒零，取定义环境的 $t=2,c=1$ 并模7。
旧支持 $S=6\ne0$，所有有理常数分母只有2、3，故合法。
这不是原理想的一点，也不假定物理位置已经实现。

由(8)(10)(11)直接得到
$$
b=6,\quad a=1,\quad z=6,\quad V=2,\quad C=4y-1,
$$
$$
F_0=3y,\qquad F_1=2,\qquad G=2y+1.
\tag{37}
$$
在 $X=0$ 和字面 $X=G$ 两个代入下，完整(20)给：

| 实际行 | $X=0,\ F=F_0$ | $X=G,\ F=F_1$ |
|---|---|---|
| $\ell$ | $3y$ | $4y+4$ |
| $\mathcal E_B$ | $2y^2+3y+4$ | $y^3+2y^2+2y+1$ |
| $\mathcal E_C$ | $6y^2+6y$ | $4y^3+5y^2+4y+5$ |
| $\mathcal P_B$ | $y^3+6y^2+2y+6$ | $2y^4+5y^2+4y$ |

这张表按原 $T_{B2},T_{B3},L_{B1},T_{C2},L_{C1}$ 纸面展开得到。
(24)的完整余系数恰为
$$
\begin{aligned}
a_E&=5y^2+y+5,& b_E&=3y+3,\\
a_P&=y^3+6y^2+2y+6,& b_P&=y^3+6y^2+1.
\end{aligned}
\tag{38}
$$
特别有字面关系
$$
e_*:=a_E+Gb_E=4y^2+3y+1,\qquad
p_*:=a_P+Gb_P=2y^4+5y^2+4y.
\tag{39}
$$
这里的两个代入只用来展示有限多项式系数，未在一般环中除 $G$。

因为 $S^{20}=S^{24}=1$ 于该模7代入，(33)成为
$$
F_4=6y^4+5y^3+2y+5,
\qquad
G_5=5y^5+4y^3+4y^2+5y+1.
\tag{40}
$$
两头4、5均保持。以下完整短除证明它们互素。

先有 $F_4=a_Ee_*$。
由 $a_E=0$ 的首一二次余式 $y^2=4y+6$，得
$$
a_P\bmod a_E=6y+3,\quad
a_E(3)=4,\quad a_E(-1)=2.
\tag{41}
$$
所以 $a_E$ 分别与 $a_P$、$b_E=3(y+1)$ 互素。
由于 $G_5=a_Eb_P-a_Pb_E$，得到
$\gcd(a_E,G_5)=1$。

另一方面
$$
a_E-3e_*=6y+2,\qquad e_*(2)=2.
\tag{42}
$$
所以 $\gcd(e_*,a_E)=1$。
用 $e_*=0$ 的余式 $y^2=y+5$ 得
$$
p_*\bmod e_*=3y+1,\qquad e_*(2)=2,
\tag{43}
$$
所以 $\gcd(e_*,p_*)=1$。
由字面
$$
G\,G_5=a_Ep_*-a_Pe_*
\tag{44}
$$
可知任何 $e_*$ 与 $G_5$ 的共同因子必须整除 $a_Ep_*$，从而为常数。
此推理甚至不需要把 $G$ 在该余商中倒置。
故
$$
\gcd(F_4,G_5)=1\qquad\text{于 }\mathbb F_7[y].
\tag{45}
$$

由于(40)保4、5次，若九列有线性关系
$A F_4+B G_5=0,\deg A<5,\deg B<4$，
(45)迫 $G_5\mid A$，再由次数迫 $A=B=0$。
所以该实际九列矩阵在模7可逆。
因此
$$
\boxed{\mathcal R(t,c)\not\equiv0.}
\tag{46}
$$
这只证明完整必要多项式非零，不把这个纸面见证当作原图排除。

## 9. 回到全部实际原标签、nu厚度与原尺度

(36)先将 $\mathcal R$ 返回(33)；
(28)(29)再将其返回 $\mathcal E,\mathcal P,Q_X$。
原 $Q_X$ 的全部费用由(16)(13)字面给出：
$$
Q_X\big|_{X=\kappa\nu^2}
=\kappa^2\nu\left(\frac{2\nu P_2}{3z}
-\frac{2hN_1}{9\kappa z}\right).
\tag{47}
$$
这里未约掉 $\nu$，没有把 $G=0$ 时的 $\nu^3=0$ 改成 $\nu=0$。

对 $\mathcal E,\mathcal P$，先以(13)的实际
$\varepsilon_F=2\kappa P_2/(3zh)$ 将 $F(X)$
回到该步未恢复的当前 $F$。
再依既定六步，把 $b,C,\ell,r,w$ 全部返回原值。
各步实际差来自：
$$
\begin{gathered}
b+ct^3=2P_0,\qquad
C-\left(t^2y-\frac{ts}{2}\right)
=\frac{(1-2y)(b+ct^3)-E_0}{2ct},\\
\ell-\ell_*=-\frac{2N_0}{c^2t^4}
\quad\text{于已完成前两步的当前来源},\\
\varepsilon_P=r-tw+s\nu=\frac{2P_1}{3ct^2},\\
w-\omega\nu=-\frac{E_1}{2V}+\frac{c(t-C)}V\varepsilon_P.
\end{gathered}
\tag{48}
$$
(48)不是把后几步的当前 $N_0,P_1,E_1$ 与未恢复原值混为一谈。
每一步的当前源都由此前的有限标签矩阵回原十五源。

具体对任一实际多项式/有理表达式 $H$，按该步两个实际操作数定义
$$
H-H_*=(x-x_*)Q_{H,x},
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j,
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{49}
$$
所有逆只为(9)、$\kappa$ 与已经付款的原规范单位；
$\tau,\mathsf D,d,F$ 按(4)–(6)全随动。
若当前源向量为 $R^{(j)}=T_jR^{(0)}$，当前坐标差为
$d_jR^{(0)}$，则下一步准确
$$
R^{(j+1)}=(T_j-Q_jd_j)R^{(0)}.
\tag{50}
$$
这把(36)(28)(29)(47)的全部实际系数有限回到原十五标签与 $m_{\rm raw}$，
不是仅给规则名字而不指定其实际表达式。

旧单位如只以见证 $1-Ue_U=E_U$ 给出，保
$$
1-U_*e_U=E_U+(U-U_*)e_U,
$$
$$
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V)
\tag{51}
$$
及有限幂差。
所以本篇不依赖重新假设恢复像的支持是单位。

最后原 $P,N$ 的整体规范权为3，mean为2，$\kappa$ 不因 $G/u$ 改变。
所有 $u$ 幂和本面 $p$ 逆都有前述原普通来源。
若要不用 $t=v/u$ 的有理记号，令
$d_t=\deg_t\mathcal R$，正乘得到
$$
u^{d_t}\mathcal R(v/u,c)\in I+(m_{\rm raw}).
\tag{52}
$$
没有选 $\kappa$、$\nu$ 或 $u$ 的根，没有改变原物理 $K$。

新增结果正是(3)/(46)/(52)及完整普通乘子链。
它把真正八even环境中的三个实际行送到一个非零纯两参数必要条件；
其未知参数零纤维、全部 $\nu$ 与 $X$ 厚度、其它五even行和全部原高系数继续保留。
