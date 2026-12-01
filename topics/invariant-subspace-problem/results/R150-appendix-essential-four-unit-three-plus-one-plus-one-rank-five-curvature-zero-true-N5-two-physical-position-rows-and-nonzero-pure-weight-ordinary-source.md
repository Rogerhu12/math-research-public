# R150：311 曲率零图的真实 N5、两个固定 K 位置行与非恒等零纯权普通来源

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
日期：2026-12-01（UTC）。  
性质：纯手证明；程序、导入、AST、pilot、resultant 执行与 FIRST 均为零。

## 1. 同一原图、实际来源和准确新增范围

始终在原 essential-four、rank H5、全单位 3A+B+C 的整个 p=0 图工作。
本篇沿4212和4218使用完全同一个固定 K、原五行、trace、物理尺度与两个实际 A 分量。
原 q、chi 和所有使用的单位只在此前已证明的命名范围内运输。

直接来源：

- 原十五低源与完整 P/N/mean，1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 整 p0 六低恢复和真实 A 分量，3059c924480e37d53948674d68b7824ea7d46cdb；
- 完整 N normal form 与 dP/Hessian，
  f768df8699a7b2970941c095368968fdd27702d1，4202；
- 整 chi 普通付款，03416df27746baeb03ce999e26dbb28aa8c796fc，4210；
- 完整 germ/N3/N4 和固定 K 三个极比，
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd，4212；
- P0–P5、真实第二列及所有 Gram/mean 差，
  06575e17be0113f4c6110acb7c24ba60b2fb9829，4218。

新来源是真实 N5，不是此前七原式的 Euclid 尾。
N5 首次含完整 C01*x0*Z1 项；本篇保该项。
用原 P3/P4、N3/N4 的普通费用，N5 对第一活动列三阶系数有旧单位头。
它给一条次数至多9的实际位置方程。
与4212的六次位置行作固定齐次 Sylvester 定义，得到非恒等零的纯(m,t)必要式；
所有系数降头、射影无穷远及幂零厚度均保留。

这个纯权式只是原条件的 ordinary 后果。
不声称它独立于全部七原低余式，也不以它替代两个位置方程，
不称权底有限、原图零维或原 p0 为空。
原七低余式、四个 Veronese 条件、BC 边、全部剩余高 P/N 和 mean 一同保留。

## 2. 同一已付低参数底环

使用4212 §2与4218 §2的全部实际有理恢复，
仍以 m,t 为两个低参数；其中 a,b,c,V,F,D,beta,HB,HC,SA,q*,alpha
不是自由参数。为可直接形成本篇输入，原定义再次固定为
$$
\mathfrak A=t+1-3m,\quad L=2m-t-1,\quad
c=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},\quad
b=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},\quad a=1-b-c,
$$
$$
V=m^2-\frac{b+ct^2}{2},\quad Q=2V+t^2-2mt,\quad
q_*=-\frac{cQ}{2V},\quad \alpha=c+q_*,
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\quad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2,\quad F=J_0/J.
$$
继续令
$$
Y_F=1-mF/V,\quad
B_\bullet=Vt(1-2c)/(bL),\quad C_\bullet=V(1-2b)/(ctL),
$$
$$
\ell_\bullet=-2[V+(t-m)C_\bullet]/b,\quad
\mathsf B=F+B_\bullet Y_F,\quad\mathsf C=F+C_\bullet Y_F,\quad
\ell=\ell_\bullet Y_F,
$$
$$
\beta=[(2F-3m)\alpha+c(t-\mathsf C+m)]/V,
$$
$$
H_B=\mathsf B-a-c\ell,\quad H_C=\mathsf C-at-b\ell,\quad
H_\Delta=H_C-tH_B,
$$
$$
M_2=2F-am-b\mathsf B-c\mathsf C,\quad S_A=M_2-bH_B-cH_C,
$$
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,\quad
A_P=3VM_2+\frac32b(1-2m)H_B+\frac32ct(t-2m)H_C,\quad D=-A_P/d_P .
\tag{1}
$$
原 P0、N2/P2 和所有低恢复差仍保4212 §8及4218 §11的实际父式。
本篇不使用 F 或 F-m 的逆；后面的非零见证也满足已经另付的 F-m 支撑。

在抽象纯参数环中只局部化实际旧单位
b,c,t,t-1,m,V,L,mathfrakA,J,dP,D,q*,chi
及它们在(1)中的有费定义分母。
这给一个 QQ(m,t) 中的整环 R0。
“非恒等零”将指其元素不是这个纯参数整环的零元素，
并不声称其在全部原低余式商中独立。

记
$$
H_P=2m\alpha-ct,\quad A_T=\alpha^2-c/2,\quad
P_{\rm tan}=\alpha^3-\frac32c\alpha+\frac c2,
$$
$$
\rho_2=-d_P/(3V),\quad
\rho_3=-(3H_P\rho_2+P_{\rm tan})/(3V),
$$
$$
A_1=S_A/(2Dq_*),\quad h_1=H_\Delta/D-A_1,\quad
c_4=3mq_*^2/(2D),
$$
$$
\rho_4=-(3H_P\rho_3+3m\rho_2^2+3A_T\rho_2+c_4)/(3V).
\tag{2}
$$
这里 rho4 已由4218的真实 P4 返回，不是自由 Taylor 系数。

## 3. 完整原 N5 的有限系数表

各实际 A 分量的固定 K 常数仍为
$$
(q_0,s_0,r_0)=(-16,-42,3),\quad(144,-234,-5),\qquad
b_3=-5-s_0/2,\quad \jmath=b_3/q_0 .
$$
原三列 k0,k1,k2 与4212(4)相同。
写
$$
Y=1+uT+vT^2+wT^3+\cdots,\quad
\Delta=\delta T+d_2T^2+d_3T^3+d_4T^4+\cdots,
$$
$$
Z_1=z_1T^2+a_3T^3+a_4T^4+a_5T^5,\quad
Z_2=z_1T+z_2T^2+z_3T^3+z_4T^4+\cdots,
$$
$$
h_j=z_j-q_*d_j,\quad e_k=z_1-q_*\delta,\quad
x_0=G(-q_0T^3+5T^4-r_0T^5).
$$
此处 w 是 Y 的三阶系数；原 Gram 首行值仍写 beta delta，不混为同一符号。

4202(15)(16)的真实系数为
$$
C_0=c[-a(\mathsf C+m)-M_2+2aF+(at+H_C)/2],
$$
$$
C_{02}=(1-2a)(m-F)-M_2,\quad
C_{01}=(1-a)\nu+\kappa q/2,
$$
$$
\chi=-V\beta+ct/2-m\alpha,\quad
R_N=J_0-JF,\quad B_\beta=V\beta^2-A_T.
$$
完整十五项二次 normal form 的 T5 系数字面为
$$
\begin{aligned}
\widehat n_5={}&2(F-m)(e_kh_4+h_2h_3)\\
&+\chi[\delta(z_1w+a_3v+a_4u+a_5)-z_1d_4-z_2d_3-z_3d_2-\delta z_4]\\
&+2R_N(\delta d_4+d_2d_3)
+\delta(B_\beta+\beta\chi)(z_1d_3+a_3d_2+a_4\delta)\\
&-\nu(z_1h_3+a_3h_2+a_4e_k)+\frac{m-F}{\kappa}z_1a_3\\
&-\frac{VG}{2}(-q_0v+5u-r_0)
+C_0G(-q_0d_2+5\delta)\\
&+C_{02}G(-q_0z_2+5z_1)-C_{01}Gq_0z_1 .
\end{aligned}
\tag{3}
$$
最后一项来自 C01*x0*Z1；C00*x0² 直到T6才出现，
仍留在完整 N 而不是被删除。
式(3)未先取 ek、RN 或任何 P 商。

## 4. 从真 P3/P4 到第三个极比

以下列出(3)的完整规范替换次序和所有代数定义。
$$
\kappa=D/\delta^2,\quad G=q_*\delta^3/(q_0D),\quad
\nu=(\alpha+m\beta)\delta,\quad z_1=q_*\delta,
$$
$$
\alpha_g=-s_0/(2q_0)+A_1\delta,\quad
\beta_g=\beta\delta-u,\quad
\delta_g=H_B\delta^2/D-v-\alpha_gu,
$$
$$
z_2=z_1(s_0/q_0+\alpha_g),\quad
a_3=z_1(\jmath-\beta_g),\quad
a_4=5z_1(r_0+\beta_g)/q_0,\quad
a_5=-z_1(1+r_0\beta_g)/q_0,
$$
$$
z_3=z_1[-4r_0/q_0+\jmath\alpha_g-\delta_g],\qquad
z_4=5z_1[1+r_0\alpha_g+\delta_g]/q_0 .
\tag{4}
$$
令
$$
\eta=s_0/(2q_0)+h_1\delta,\quad d_2=\delta\eta,\quad
h_2=\rho_2\delta^2,
$$
$$
h_3=\rho_2(2\delta d_2-\delta^2u)+\rho_3\delta^3+aGq_0,
\quad d_3=(z_3-h_3)/q_*,
$$
$$
\begin{aligned}
h_4={}&\rho_2[2\delta d_3+d_2^2-2\delta d_2u+\delta^2(u^2-v)]\\
&+\rho_3[3\delta^2d_2-2\delta^3u]+\rho_4\delta^4-5aG,
\qquad d_4=(z_4-h_4)/q_* .
\end{aligned}
\tag{5}
$$
aGq0、-5aG 是同一个真实 aGk0 的三、四阶来源。
每个 h2/h3/h4 替换的误差分别是4218的原 P2/P3/P4 余式；
ESigma、RC、所有实际 germ 差沿该篇完整父乘子返回。
不反 rho2、rho3、rho4 或任何新头。

把(4)(5)及 ek=RN=0 代(3)，记得到的有限多项式为
mathcalN5(u,delta,v,w)。其每项字面含 delta²。
例如 z1,z2,z3,z4,a3,a4,a5,d2,d3,d4 都含delta，
h2,h3,h4至少含delta²，G含delta³，
C01=delta[(1-a)(alpha+m beta)+q*/2]。
所以先在多项式环中取消这个公共因子，再定义
$$
\mathcal N_5=\chi q_*\delta^2
\{w-\mathcal B_A(u,\delta,v)\}.
\tag{6}
$$
式(3)中唯一含 w 的项正是 chi delta z1 w；
故(6)不是对未知头作除法。
B_A 对权重 wt(u,delta,v)=(1,1,2) 的次数至多3，
而且对 v 至多一次，其 v 系数次数至多1。
这些界逐项来自(3)–(5)，不依赖点集或计算试验。

未取商的实际恒等式为
$$
\widehat n_5=\chi q_*\delta^2
\{w-\mathcal B_A(u,\delta,v)\}+E_5^{\rm old}.
\tag{7}
$$
E5old 的完整构造固定为：
先保(3)的 ek/RN 项，
再按4212 §8实际两操作数恢复 kappa/G/germ/Gram，
然后依次替换(5)的 d2、h2、h3、h4。
对任一多项式使用固定有限差幂，对逆元使用
u^-1-v^-1=-(u-v)/(uv)。
这些父项全在原低源、P0,…,P4 及原定义行中。
此步尚不取 theta 图，因此这些乘子没有 theta 的分母。


## 5. 接原 N3/N4 后的两个实际多项式

沿4212令
$$
\Gamma=V/2+DB_\beta,\quad
c_A=(b_3-s_0)/q_0,\quad u_0=-c_A/2,\quad
\theta_B=\frac{\chi H_\Delta-\Gamma}{2D\chi},\quad
\theta_C=\theta_B+1/t .
$$
完整原 N3 给
$$
u-u_0-\theta_B\delta=E_N/(2D\chi),\qquad
1=t(\theta_C-\theta_B).
\tag{8}
$$
在 thetaB 图令 deltaB=(u-u0)/thetaB，
其准确差是 deltaB-delta=EN/(2D chi thetaB)。

为将 N4 的系数完整固定，再列4212的实际定义：
$$
\lambda_A=(2s_0+5)/q_0,\quad
L_N=2\beta-H_\Delta/D-\rho_2/q_*,
$$
$$
\mu_A=13r_0/q_0-\jmath^2+3\jmath s_0/(2q_0)+s_0^2/(4q_0^2),
$$
$$
\mu_1=-\jmath A_1+s_0h_1/q_0+s_0\rho_2/(q_0q_*)
+\beta[2\jmath+(5-s_0/2)/q_0],
$$
$$
\mu_2=h_1^2+2\rho_2h_1/q_*-\beta A_1-\beta^2
+2H_B/D+\rho_3/q_*+a/D,
$$
$$
Z_N=(F-m)\rho_2^2/q_*-(\alpha+m\beta)\rho_2
+(m-F)q_*/(2D)-(C_0+C_{02}q_*)/D
-V(h_1-\beta)/(2D),
\quad M_N=\mu_2+Z_N/\chi .
$$
因此
$$
\mathcal A(U)=A_2U^2+A_1^{\rm pos}U+A_0,
$$
$$
A_2=-1+L_N/\theta_B+M_N/\theta_B^2,
$$
$$
A_1^{\rm pos}=\lambda_A-L_Nu_0/\theta_B+\mu_1/\theta_B
-2u_0M_N/\theta_B^2,\quad
A_0=\mu_A-\mu_1u_0/\theta_B+u_0^2M_N/\theta_B^2.
\tag{9}
$$
A1pos 区别于原 germ 系数 A1=SA/(2Dq*)。
原 N4 位置行是
$$
\mathcal F_N=\chi[-v-u^2+(\lambda_A+L_N\delta)u+
\mu_A+\mu_1\delta+\mu_2\delta^2]+\delta^2Z_N .
$$
准确的差为
$$
v-\mathcal A(u)=
-\mathcal F_N/\chi
-\frac{E_N}{2D\chi\theta_B}
\{L_Nu+\mu_1+(\delta+\delta_B)M_N\}.
\tag{10}
$$
这仍是原 N3/N4 及 P0,…,P3/Gram 费用的普通返回，不是新自由关系。

定义真正的纯低参数三次
$$
\boxed{\mathcal B(U)=
\mathcal B_A\left(U,\frac{U-u_0}{\theta_B},\mathcal A(U)\right)
=\sum_{j=0}^3 B_jU^j.}
\tag{11}
$$
因为(6)对 v 仅一次、其乘子次数至多1，(11)的次数确实至多3。
(3)–(6)(9)(11)完全定义全部 B_j；无需生成一张未展示的数值表。

使用同一个固定 K 的四个多项式
$$
d(X)=-q_0X^2+5X-r_0,\quad
e(X)=q_0X^3+b_3X^2+5r_0X-1,
$$
$$
f(X)=q_0X^4+s_0X^3-4r_0X^2+5X,\quad
g_3(X)=-q_0X^5+b_3X^4-4r_0X^3-8X^2 .
\tag{12}
$$
最后一个正是 K(E3,vhom(X,1))，不是自由三阶列。
实际 u=e(x)/d(x)、v=f(x)/d(x)、w=g3(x)/d(x)。
定义
$$
\boxed{\mathscr R(X)=f(X)d(X)-\sum_{j=0}^2 A_j e(X)^j d(X)^{2-j},}
$$
$$
\boxed{\mathscr S(X)=g_3(X)d(X)^2-\sum_{j=0}^3 B_j e(X)^j d(X)^{3-j}.}
\tag{13}
$$
其中 j=1 的 A_j 指 A1pos。
次数分别至多6和9，不假定最高系数非零。

在同一实际 x 上，R(x)=d(x)²[v-A(u)]，
S(x)=d(x)³[w-B(u)]。
由(7)(8)(10)，它们各有完整原来源；
d(x)、chi、q*、delta 都是同图旧单位。
反向这些两行分别返回 N4 和 N5，
附加的恰是原低/P0,…,P4/N3/实际 Gram 费用。
其余高 P/N 和真正 BC/Veronese 不由(13)删除。

### 5.1 theta 分母的固定次数

在产生(7)之前，所有父式都保实际 delta，完全没有 theta 分母。
只在最后两个多项式差商中替换 deltaB 和 A(u)。

(10)的 theta 极阶至多2。
(6)的加权次数至多3、v系数至多一次，
所以 delta-deltaB 的有限差商极阶至多2，
再乘 EN/(2D chi thetaB) 后至多3；
v-A(u) 的极阶至多2，再乘其至多一次的 deltaB 系数后至多3。
因此
$$
\theta_B^3\mathscr R(x),\qquad
\theta_B^3\mathscr S(x)
\tag{14}
$$
均已在未倒 thetaB 的原 p0/A 分量理想中，
其余分母只有旧单位。
这是实际父乘子的界，不只根据两个余多项式的系数分母猜一个幂。

## 6. 固定十五列普通 Sylvester 来源

每个 A 分量先在 R0[thetaB^-1] 中工作。
对(13)的全部7+10个系数按已显示的有理表达式保一个明确分数代表，
不作任何因式或 gcd：
常数/变量用其字面分子分母，
加法用交叉正乘，乘法用两分母的乘积，
只在已有旧单位或 thetaB 处交换其分子分母。
令 Z 为这17个分母的乘积，定义
$$
\bar R=Z\mathscr R,\qquad \bar S=Z\mathscr S.
\tag{15}
$$
它们是 QQ[m,t][X] 中的明确多项式。
Z 的所有因子都来自旧参数单位或本 theta 图的已声明头；
不倒未知纯 m 或纯 t 头，不删除零系数或重复因子。

将 barR、barS 分别齐次化为声明次数6和9，
记为 R6(X,Y)、S9(X,Y)。
固定十五阶矩阵 M 的列依次是
$$
Y^8R_6,XY^7R_6,\ldots,X^8R_6,\quad
Y^5S_9,XY^4S_9,\ldots,X^5S_9
$$
在基 Y14,XY13,…,X14 下的系数。
置
$$
H_{A,B}(m,t)=\det M .
\tag{16}
$$
本篇仅用这个有限行列式定义，没有执行或计算它的展开。

对每个 j=0,…,14，用 adj(M) 的第 j 列给完整普通式
$$
H_{A,B}X^jY^{14-j}
=U_j(X,Y)R_6(X,Y)+V_j(X,Y)S_9(X,Y),
\tag{17}
$$
其中 degUj=8、degVj=5。
(17)对任意系数环字面成立，包括两行降头或有重根时；
不先逆任意最高系数。

实际倒数坐标可取 primitive (x,1)，直接使用j=0的恒等即可。
若保持任意射影 primitive (X,Y)，沿原见证 rX+sY=1，
展开(rX+sY)^14并组合全部十五条(17)，同样得到 H 的普通返回。
因此没有以仿射 Sylvester 忽略无穷远共同根，
也不把一个新 primitive 评价头当作单位。

由(14)(15)(17)，
$$
\boxed{\theta_B^3 H_{A,B}\in I_{\rm orig,A,p0}}
\tag{18}
$$
在只倒旧单位的普通环中成立。
Z 只正乘而不新增逆；adj(M) 的系数为纯多项式，故不增加 theta 的极阶。


## 7. 正确纯参数底环上的非零见证

以下全部在 F7 中手算，未执行多项式除法程序。
取同一实际低恢复的纯参数点
$$
(m,t)=(5,4).
$$
由(1)(2)逐项得到
$$
\begin{array}{c|rrrrrrrrrrrr}
 &a&b&c&V&L&\mathfrak A&J&J_0&F&d_P&A_P&D\\ \hline
 &4&6&5&3&5&4&2&0&0&1&6&1
\end{array}
$$
$$
\begin{array}{c|rrrrrrrrrrrr}
 &\mathsf B&\mathsf C&\ell&\beta&H_B&H_C&H_\Delta&M_2&S_A&q_*&\alpha&\chi\\ \hline
 &2&1&4&2&6&3&0&5&3&1&6&2
\end{array}
$$
$$
\begin{array}{c|rrrrrrrrrrrr}
 &B_\beta&\Gamma&\theta_B&\theta_C&A_1&h_1&
 \alpha+m\beta&H_P&A_T&P_{\rm tan}&\rho_2&\rho_3\\ \hline
 &3&1&5&0&5&2&2&5&2&2&3&1
\end{array}
$$
$$
c_4=4,\quad \rho_4=5,\quad
C_0=4,\quad C_{02}=2,\quad C_{01}=5\delta .
\tag{19}
$$
这里 a、b、c、t、t-1、m、m-1、2m-1、t-m、t-2m、
V、L、mathfrakA、J、dP、D、q*、chi 和 thetaB 均非零。
另 F-m=2；虽然本篇不反它，见证也没有落在该已排的头面。
F=0 完全允许，不能把 F 误列为旧单位。

同一固定 K 的行列式是 -25600，模7为6。
所以两张下表都在真实 K 的可逆范围内，
并且是同一个(1)的低参数环，不是把 u、germ 或 K 自由化。
这个点用于证明纯权多项式不是恒等零；
不声称它满足尚未使用的七余式或是一个物理解。

两 A 分量均有 cA=6、u0=4，故
$$
\delta_B=(u-4)/5=3u+2.
\tag{20}
$$

### 7.1 A=2 的全部实际系数

固定常数为 (q0,s0,r0,b3)=(5,0,3,2)，所以
$$
\begin{aligned}
d&=2X^2+5X+4,\\
e&=5X^3+2X^2+X+6,\\
f&=5X^4+2X^2+5X,\\
g_3&=2X^5+2X^4+2X^3+6X^2.
\end{aligned}
$$
式(9)直接给
$$
\mathcal A(u)=3u^2+4u+5.
$$
为明确 N5 不是仅据一个给定末端多项式判断，
(4)(5)在该点的中间表为
$$
\alpha_g=u+3,\quad \beta_g=5u+4,\quad
\delta_g=4u^2+6u+3-v,
$$
$$
z_2/\delta=u+3,\quad
a_3/\delta=2u+2,\quad a_4/\delta=5u,\quad a_5/\delta=4u+3,
$$
$$
z_3/\delta=v+3u^2,\quad
z_4/\delta=4u^2+2u+6-v,\quad
h_3/\delta=4u^2+2u+5.
$$
这里 h4 仍按(5)完整代入，不能省掉 -5aG。
把这些式代完整(3)，先不取 N4 商，恰有
$$
\mathcal N_5/\delta^2
=2w+(2u+2)v+6u^3+6u^2+6u+5.
$$
再代 A(u)，右边为 2w+5u3+6u2+3u+1。
因此
$$
\mathcal B(u)=u^3+4u^2+2u+3,
$$
$$
\mathscr R=fd-3e^2-4ed-5d^2,\qquad
\mathscr S=g_3d^2-e^3-4e^2d-2ed^2-3d^3.
\tag{21}
$$
R 的六次头是5，S 的九次头是2。

令
$$
\begin{aligned}
r&=\mathscr R/5=X^6+6X^5+4X^3+2X^2+X+2,\\
T&=d(g_3+3f+4e+3d)+2ef,\\
u_5&=X^5+4X^4+2X^3+4X^2+2X+4,\\
v_4&=X^4+6X^3+5X^2+2,\\
w_3&=X^3+4,\qquad h_2=X^2+2X+4.
\end{aligned}
$$
完整短乘身份为
$$
\begin{aligned}
\mathscr S&=dT+(4d-2e)\mathscr R,\\
T&=(5X+6)r+5u_5,\\
r&=(X+2)u_5+4v_4,\\
u_5&=(X+5)v_4+2w_3,\\
v_4&=(X+6)w_3+5h_2,\\
w_3&=(X+5)h_2+5.
\end{aligned}
\tag{22}
$$
各式都是 F7[X] 中逐项可乘回的等式。

4212的固定 Bezout(d,e) 常数 -7808 模7为4。
而 R mod d=-3e²，故(d,R)=1。
再由(22)知(r,T)=1，所以(R,S)=1。
R/S 的六、九次头均非零，齐次化后在无穷远也没有共同零。
因此本点的固定十五阶 Sylvester 行列式非零。

### 7.2 A=-6 的全部实际系数

固定常数为 (q0,s0,r0,b3)=(4,4,2,0)，所以
$$
\begin{aligned}
d&=3X^2+5X+5,\\
e&=4X^3+3X+6,\\
f&=4X^4+4X^3+6X^2+5X,\\
g_3&=3X^5+6X^3+6X^2.
\end{aligned}
$$
式(9)直接给 A(u)=3u²+u+6。中间表为
$$
\alpha_g=u+6,\quad \beta_g=5u+4,\quad
\delta_g=4u^2+3u+3-v,
$$
$$
z_2/\delta=u,\quad
a_3/\delta=2u+3,\quad a_4/\delta=u+4,\quad a_5/\delta=u+3,
$$
$$
z_3/\delta=v+3u^2+4u+2,\quad
z_4/\delta=5u^2+u+6+4v,\quad
h_3/\delta=4u^2+4u+4.
$$
完整(3)先给
$$
\mathcal N_5/\delta^2
=2w+(2u+3)v+6u^3+3u^2+u+4.
$$
再代 A(u) 得 2w+5u³+2u+1。因此
$$
\mathcal B(u)=u^3+6u+3,
$$
$$
\mathscr R=fd-3e^2-ed-6d^2,\qquad
\mathscr S=g_3d^2-e^3-6ed^2-3d^3.
\tag{23}
$$
R 的六次头是6，S 的九次头是5。

令
$$
\begin{aligned}
r&=\mathscr R/6=X^6+X^5+4X^4+X^3+6X^2+X+1,\\
T&=d(g_3+4f+6e+d)+2ef,\\
u_5&=X^5+4X^4+3X^2+6,\\
v_4&=X^4+6X^3+4X^2+X+6,\\
w_3&=X^3+3X^2+3X+4,\qquad h_2=X^2+5X+6.
\end{aligned}
$$
完整短乘身份为
$$
\begin{aligned}
\mathscr S&=dT+(3d-2e)\mathscr R,\\
T&=(6X+5)r+3u_5,\\
r&=(X+4)u_5+2v_4,\\
u_5&=(X+5)v_4+w_3,\\
v_4&=(X+3)w_3+6h_2,\\
w_3&=(X+5)h_2+2.
\end{aligned}
\tag{24}
$$
此处固定 Bezout(d,e) 常数41856模7为3，同样得到(d,R)=1。
由(24)和两最高头，R/S 在整个 P1(F7bar) 无共同零，
故第二个十五阶行列式亦非零。

### 7.3 从模7见证到同一 QQ 纯参数多项式

(19)所列全部实际分母在本点模7非零；
式(15)的 Z 由这些分母有限乘成，其值也非零。
因此 barR/barS 只是(21)或(23)同时乘一个非零标量，
不改变上面的互素与无穷远检查。

所有有理常数均在这个点的 Z_(7) 局部环有定义。
非零的模7行列式说明 H_{A,B} 在 QQ[m,t] 中不是零多项式。
这里使用的是原整系数行列式的一个合法约化，
没有把模7点集空性当作整个特征0原图空性。

两个 A 分量各自独立有这个非零见证。
没有从 A=2 的数值表推断 A=-6，也没有把某一个共轭或降头分量删去。


## 8. 两个 theta 图与两个实际 A 分量的 ordinary 拼合

式(18)不允许把 thetaB 单独付为全图单位。
C 图必须用真实 B/C 交换，不能只在(9)中任意改一个头：
$$
t'=1/t,\quad m'=m/t,\quad V'=V/t^2,\quad F'=F/t,\quad b'=c,\ c'=b,
$$
$$
\delta'=-\delta/t^2,\quad D'=D/t^4,\quad q_*'=-tq_*,
\quad\chi'=-\chi,\quad
\beta'=-t-t^2\beta,\quad \alpha'=b-tq_*,
$$
$$
\Gamma'=\Gamma/t^2-2D\chi/t^3,\qquad
\theta_B'=-t^2\theta_C.
\tag{25}
$$
P/N 乘同一旧 t^-3，mean 乘 t^-2；
实际两个 simple 位置互换，原 A、K 和两种真实幅度同步运输。
所有这些都是4212的同图普通交换，非自由参数变换。

将§2–6的同一分数构造和固定矩阵应用于(25)，
另取其全部分母的字面乘积 ZC，
得到 QQ[m,t] 中的明确多项式 H_{A,C}。
因为 t 是旧单位，C 图的完整父式给
$$
\theta_C^3 H_{A,C}\in I_{\rm orig,A,p0}.
\tag{26}
$$
这里仍不把 thetaC 取为全图逆。
非零见证取 (m,t)=(3,2) mod7；
其实际交换正是§7的 (5,4)，且 thetaC=4。
因此两个 A 的 H_{A,C} 也分别非恒等零。
这个论证用完整交换后的真低恢复，未移用一个自由特化。

定义
$$
F_A(m,t)=H_{A,B}(m,t)H_{A,C}(m,t).
$$
从1=t(thetaC-thetaB)，完整五次二项式给
$$
\begin{aligned}
1=t^5\{&
\theta_C^3(\theta_C^2-5\theta_C\theta_B+10\theta_B^2)\\
&+\theta_B^3(-10\theta_C^2+5\theta_C\theta_B-\theta_B^2)\}.
\end{aligned}
\tag{27}
$$
将(27)乘 F_A，分别用(18)(26)，就是 F_A 的普通原乘子：
第一组乘 H_{A,B}，第二组乘 H_{A,C}。
没有在含 nil 的底环作逐点覆盖或开集空性的替代。
所以
$$
F_A\in I_{\rm orig,A,p0}
\tag{28}
$$
在只倒原已付单位的环中成立。

最后使用原曲率身份 (A-2)(A+6) 属于原 p0 理想，
以及差8的实际 CRT。
若把两支返回写为
$$
F_2=I_2+(A-2)U_2,\qquad F_{-6}=I_{-6}+(A+6)U_{-6},
$$
则它们的乘积只多一个
(A-2)(A+6)U2U-6，准确回到原曲率源。
因此本篇固定的全图纯权多项式为
$$
\boxed{\mathcal H_{\rm wt}=F_2F_{-6}\in I_{\rm orig,p0}.}
\tag{29}
$$
四个因子都已在§7和真实交换下分别证明非恒等零。
QQ[m,t] 是整环，所以 Hwt 非恒等零。
原 A 无穷远面沿3059的实际导数排除返回，不新增仿射漏面。

(29)把原权支撑像约束到纯两参数底的真闭子集，
可能有多个分量及全部厚度。
本篇没有给这个闭集的全部展开、维零性或物理充分性，
也没有把它当作原 p0 排除。
普通源仍是(17)(27)和原曲率返回，而不是一个去重数后的 vanishing 声明。

## 9. 与真实 P5 第二列合成的完整三参数输入

每个实际 A/theta 图仍使用4218唯一第二列。
为使下面的保留列表无歧义，记
$$
z=\Delta/Y,\qquad
U=M-mY-\alpha\Delta,\qquad
H_{\rm ser}=(Z_2+aGk_0)/Y,
$$
$$
c_5=\frac{3q_*^2}{2D}
\{2m(A_1+\beta-2h_1)+\alpha\},
$$
$$
\rho_5=-\frac{3H_P\rho_4+6m\rho_2\rho_3+
3A_T\rho_3+3\alpha\rho_2^2+c_5}{3V}.
$$
在同一个有限截断环 modulo T6 中，
从 z0=0 开始五次字面代入
$$
z_{r+1}=\{H_{\rm ser}-\sum_{j=2}^5\rho_jz_r^j\}/q_*,
\qquad r=0,\ldots,4,
$$
给
$$
Y_C^*=\operatorname{trunc}_{0..5}(tY+Yz_5).
\tag{30}
$$
Y(0)=1 的有限几何和及 q* 旧逆给全部实际 P0,…,P5 父费；
不执行这个有限定义，不另选代数根。
令 vC*=K^-1coef(YC*)，lambdaC=(vC*)5，
y*=(vC*)4/lambdaC。
lambdaC 的单位由原第五坐标及恢复差付款，不能先在裸底环假定。

保4218的四个 Veronese 多项式
$$
H_j=(v_C^*)_j\lambda_C^{4-j}-(v_C^*)_4^{5-j},
\quad j=0,1,2,3,
$$
以及实际 BC 行
$$
R_\ell^*=G\ell-K(v_B,v_C^*),\qquad
v_B=v_{\rm hom}(x,1)/d(x).
\tag{31}
$$
x=0、y*=0仍分别包含原两个 simple 无穷远。
全部 lambdaC、d(y*)、支撑差的旧单位像均按原见证和差商保留。

形成原长度三代数中的五行和真实曲线
$$
\widehat Q_*=
(Gk_0+G(k_1+\beta_gk_0)\epsilon
+G(k_2+\alpha_gk_1+\delta_gk_0)\epsilon^2;\ Y;\ Y_C^*).
$$
P、N、Dop、F_act、E 全部沿4218(38)–(41)的完整原定义。
以同一 m,t,x 表示时，完整未删输入为：

1. 七个真低余式 PB、PC、NB、NC、kappaE2、EB、EC；
2. 四个 Hj 和真实 Rell*；
3. 两条本篇 R6(x)、S9(x)，分别替换原 N4、N5；
4. 全部十个 [T^j]P(Q*)，j=6,…,15；
5. 全部五个 [T^j]N(Q*)，j=6,…,10；
6. 原尺度/trace/Gram/位置定义、支撑分离、旧单位父见证及原 essential/rank 条件的完整恢复像。

前三个尚余活动 mean 在第1组内，原 E0/E1 随六低源返回，
完整五个活动 mean 均保留。
若原图另带零点或其它 mean，它们仍按原来源保留，不由本篇删除。
Hwt 可作为这同一输入的一个有明示原乘子的额外后果加入，
无需也不得用 Hwt 替换 R/S 或任一余行。

这里替换 N5 的反向也是普通的：
先用(10)回 v-A(u)，再用(11)的有限差商回
B_A(u,delta,v)-B(u)，最后用(7)回原 N5。
只需原 chi、q*、delta、d(x) 的已付逆及(8)的该图来源；
没有把一个必要结果式提升成双向替代。

## 10. 完整 raw 费用和两层回返次序

本篇的 n5 首先是4212/4218同一规范 Nsc 的 T5系数。
原 P/N 分别按 (sigma gamma)^3、sigma³gamma² 的旧倍率和
原曲线坐标的 Sym15/Sym10 可逆运输；
这些倍率和全部坐标系数的父标签均沿原图保留。
不是把一条规范 T5 当作原任意坐标下同名一行而省掉其它系数。

具体回返固定如下。

第一层在未倒 theta 的环中：
先用原六低源和 P0/N2/P2 恢复(1)，保全部七余行；
随后按4212原两操作数差恢复 kappa/G/germ/Gram；
再用真实 P2/P3/P4 依次付(5)的 d2、h2、h3、h4。
式(3)保 ek、RN，故不会把它们的乘子漏掉。
(7)的 E5old 正是这些按固定顺序形成的有限差和。

对每个多项式 R，在固定变量次序下使用字面的
$$
R(\xi)-R(\xi^*)=\sum_i(\xi_i-\xi_i^*)\mathfrak D_iR,
$$
$$
\mathfrak D_iR=
\sum_{\mu}r_\mu
\left(\prod_{j<i}\xi_j^{*\mu_j}\right)
\left(\sum_{h=0}^{\mu_i-1}\xi_i^{\mu_i-1-h}\xi_i^{*h}\right)
\left(\prod_{j>i}\xi_j^{\mu_j}\right).
\tag{32}
$$
每个差都是此前实际原父式；逆元差用
u^-1-v^-1=-(u-v)/(uv)。
这给(7)完整有限乘子 DAG，不另立一个只有标签的“属于旧理想”误差。

第二层才使用 N3 恢复 deltaB、N4 恢复 A(u)，
并对(6)按同一(32)回返，得到§5.1的 theta³界。
所以这个幂不受第一层内部某些 delta 负幂的影响：
delta 在第一层是原已付单位，没有先替成一个含 theta 的新式。
在(17)只正乘 Z 和伴随多项式，最后用(27)普通拼合。

真实 YC* 与规范五行之间的 C 二阶费用也必须明列。
沿4218最终canonical，而非旧未修正文，记
$$
E_\Sigma=S_A-q_*H_\Delta-D\rho_2,\qquad
r_{2C}=E_\Sigma/(\kappa q_*).
$$
实际 W0/W1 精确，W2 为
$$
W_2=T_2-\alpha_gT_1+
(\alpha_g\beta_g-\delta_g)T_0+r_{2C}e_C.
\tag{33}
$$
所以低 p2/n2 的完整反向各保
r2C DP(T0)[eC] 和 r2C BN(T0,eC)，
均回原 P2 的 ESigma 父费。
不把构造的 YC* 第二维值冒充字面规范 T2。

记 EQ=Qraw-Q*、EG=Graw-G*，固定 trace 时完整 N 差为
$$
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G_*}(Q_*)
=N_{E_G}(Q_*)+B_{G_{\rm raw}}(Q_*,E_Q)+N_{G_{\rm raw}}(E_Q).
\tag{34}
$$
取 T5 仍保全部 cross 和平方项，尤其(3)的 x0Z1 费用。
N 对整个 Gram 线性，包括 Dop、dvec、F_act 的随动，不能固定它们。
trace 的变化再用(32)。
P 的完整差为
$$
P(X+E)-P(X)=DP(X)[E]+\tfrac12D^2P(X)[E,E]+P(E).
$$
各 mean 的完整有限差按4218(49)同样运输，
包括长度三块内2kappa T0T2、kappa T1²及二次交项。

所有旧单位只通过实际父证书使用。
若 1-eu u=epsilonu，则
$$
1-e_uu_*=\epsilon_u+e_u(u-u_*),\qquad
X=e_u(uX)+\epsilon_uX.
\tag{35}
$$
多次正乘用有限几何和。
(15)的纯权分母只正清；此处不倒新 Sylvester 行列式、
新 R/S 最高头或 Hwt 的任何因子。

## 11. 新结论、范围和核验记录

本篇新增的完整链是
真实 N5 → 旧单位第三极比头 → 同K R6/S9 →
非恒等零纯权 ordinary 后果 Hwt，
并把它与4218的实际 P5唯一第二列和全部原余行合为同一三参数输入。

N5 全卷积表由 stable 仅在(3)的 normal-form乘积层独立纯手核：
包括 ek/RN 项和最后 -C01Gq0z1；
没有把该局部核扩大为4202全部原来源或本篇全文已审。
geometry 仅核了(22)(24)从各 r 除以 u5 起的后四次短除至末余5/2，
未据此标记 T 第一除式、R/S来源或整个见证已经独审。
其余实际原来源、全部见证及 ordinary 拼合在本篇逐项列出，
以后续真实全文审读记录为准，不增发布或执行门。

4215的完整七源 QQ(t)[m] 已到固定120秒停止，
PC扫描以后、最终gcd、成员与 Cclear 都未返回，继续冻结。
本篇不使用那些未返回信息，也未重跑其算法、顺序或目标。
所有 Sylvester/伴随/有限反演都是显示的固定多项式定义及纯手恒等，
没有进行任何数学程序、导入、AST、pilot 或新 FIRST。
