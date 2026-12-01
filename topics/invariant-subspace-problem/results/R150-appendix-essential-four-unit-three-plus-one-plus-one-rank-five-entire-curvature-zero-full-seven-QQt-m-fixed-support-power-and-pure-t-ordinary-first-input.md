# R150：整个 p 零图的七个真实余源、QQ(t)[m] 唯一支持目标与纯 t 普通返回输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
日期：2026-12-01（UTC）。  
性质：完整纯证明与新 FIRST 固定输入。源码仍为静态文本；数学程序、导入、AST、pilot、特化与执行次数均为 0。本文没有预告目标成员、纯 t 非常数次数或原图为空。

## 1. 准确原图、去重及本次固定任务

令 I 为本题 essential-four、rank H5、全单位支撑 3A+B+C 的完整普通理想。
保持同一原固定 K、实际三个局部 jet、两个不同 simple 支撑、全部高 P/N、mean、
rank 和 essential 条件。本篇只取整个 p=0；不改变一般311的其余面。

以下都已在同一个原图发表，本篇不重播其计算：

- 一般真实十五源、六低源与九个一次 D 余式：1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 整 p0 的 m、V、L 与交差付款：71cc4f1646cbe11362ee788d0e79c35b0b72230c；
- p0/q 开的完整六低源及 N2/P2：3059c924480e37d53948674d68b7824ea7d46cdb；
- J0 整面排除及 J 单位：72db9039868562c9d611782b88a94ae55d0eb225；
- 整 pq0 原高源排除：e981562c043021a4a5d8ca59545817f8aedf7b03；
- 整 p0 的 mathfrakA 单位：7f66aef1813126262cab9063ba2ffb3c34f1d398；
- 整 p0 的 F−m 单位：ca675f0a5ee0d5ceba4fd472fff0cc52cc7e6075；
- 真 dP Hessian 恒等与全部一般 p0 来源：
  f768df8699a7b2970941c095368968fdd27702d1；
- 整 p0 的 chi_raw 普通单位：
  03416df27746baeb03ce999e26dbb28aa8c796fc。

pq0 的排除使 q 在整个 p0 商中有普通逆，因而此前准确 q 开图的
J、交差及所有有限逆费用可以下降到整个 p0。本篇没有将这些单位移出 p0。

本次去重准确范围为上述本线来源、当时最新
open ab89e48f0df818dddf098815dfd5c7e84474d515、
HANDOFF 37424ef1e78842a244a43dee93b3634bedb56ec6、
两 README 7995ed481ede27c17bd5bc67b80604612403a328 /
5fbd905291dd044c88d35bd9c07ac0e586ff795a，
以及仓库内九个定向检索，包括 QQ(t)[m]、pzero qopen generic seven、
curvature-zero rational-function 等。没有在这个已查范围内找到
整个 p0 的同一七源 QQ(t)[m] 输入或冻结尾；这不是“全库不存在”的无证声明。

特别，旧源码73fd30f5dd07945fdf0a19e12b7a55ad0aacca00及输入
1fffc20af52321e50c39cb48918c245433ea635f的准确图是 u=0、v=1，
在 QQ(m)[d] 中工作。其 p、w 条件单位及模型都不迁入本篇。
本次仅静态复用其通用精确算术定义，不导入或调用旧入口。
J0、mathfrakA0、F=m/半权和 chi0 的已完成计算也都是各自子面，
并非这次整个 p0 两参数七源。

预先固定的任务是：

1. 在整个 Q(t,m) 中从同一五行、trace、D 形成全部十五个真实原值；
2. 全部形成后，返回八个已恢复原值为零；
3. 固定七行顺序 PB、PC、NB、NC、kappaE2、EB、EC；
4. 在 QQ(t)[m] 扫全部七项，保十五个原标签；
5. gcd 为零时准确退出“本输入未解决”，不定义负次数目标；
6. gcd 非零时只尝试 S_old 的 deg_m(gcd) 次幂；次数零时就是1；
7. 成员时正清实际 QQ(t) 乘子的全部分母，回到 QQ[t,m]，
   再回全部十五真实原值，得到一个非零纯 t 必要多项式；
8. 非成员保完整原多项式、标签、七条整除商及真实余式，
   不改算法、顺序、支持或幂再试。

预算固定为内部绝对120秒、RLIMIT_AS=1GiB、外层135秒。
输入读取、导入、定义、全部形成、每次整除、清分母和原返回都在同一个时钟内。
启动器必须将已核 JSON 字节实际传入 stdin；不能再省略 input=字节。
本文没有新试算或预运行。

## 2. 同一原代数、尺度与全部十五来源

先仅用一般图已付 u 将整个 Gram 同倍缩放到 u=1，令 v=t。
P/N 各乘 u^−3，五个 mean 各乘 u^−2。
保持实际 trace
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
\tag{1}
$$
原 kappa、b、c 和 t、t−1 有既有普通逆；初始不假设 a 非零。

p=0 时真实五行为
$$
\begin{aligned}
T_0&=(0;1;t),\\
T_1&=(q\epsilon^2;w;r),\\
T_2&=(q\epsilon+s\epsilon^2;h;j),\\
T_B&=(1+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(t+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{2}
$$
对 X=(X0,X1,X2;XB;XC)，实际算子是
$$
DX=aX_0T_0+\kappa(X_0T_2+X_1T_1+X_2T_0)+bX_BT_B+cX_CT_C.
\tag{3}
$$
定义 d=D1、F=tau(d)/2。全部原形式为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((d-F1)X^2)-\tau X\,\tau(dX)
 +F(\tau X)^2+\frac14\tau(XDX),
\tag{4}
$$
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad E=e-2Dd-2d^2+4Fd.
\tag{5}
$$
N 的未除二极化记 BN。外部 Taylor 字母 Z 与 nilpotent epsilon 不同；
从 P(T0+ZT1+Z²T2) 和 N(T0+ZT1+Z²T2) 取0、1、2次。
特别
$$
P_2=DP(T_0)T_2+\frac12D^2P(T_0)[T_1,T_1],
\quad N_2=BN(T_0,T_2)+N(T_1).
\tag{6}
$$
程序实际有限卷积形成这些项，不把一个简化必要式冒作全原输入。
它从(3)重新形成 d、F，再用于(4)(5)，不冻结 D 或另给自由 F。

十五原标签固定为
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{7}
$$

## 3. 整 p0 的两参数恢复与真实 κ

下列所有量都是 m、t 的明确有理函数。
字母 mathfrakA 是权参数头，区别于三重点位置 A：
$$
\mathfrak A=t+1-3m,\qquad L=2m-t-1,
$$
$$
c_*=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},
\qquad b_*=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},
\qquad a_*=1-b_*-c_* .
\tag{8}
$$
在以下模型公式中 b,c,a 取这些像，不另选根。
置
$$
S_2=b+ct^2,\quad V=m^2-S_2/2,\quad
Q=2V+t^2-2mt,\quad q_*=-cQ/(2V),\quad \alpha=c+q_*,
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\quad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2,\quad F_*=\frac{J_0}{J}.
\tag{9}
$$
记 F=F*，并定义
$$
Y=1-\frac{mF}{V},\quad
B_\bullet=\frac{Vt(1-2c)}{bL},\quad
C_\bullet=\frac{V(1-2b)}{ctL},
\quad \ell_\bullet=-\frac{2[V+(t-m)C_\bullet]}b,
$$
$$
B=F+B_\bullet Y,\quad C=F+C_\bullet Y,\quad
\ell=\ell_\bullet Y,\quad
\beta=\frac{(2F-3m)\alpha+c(t-C+m)}V.
\tag{10}
$$
Y、Bbullet、Cbullet、ellbullet、beta 都不设为单位。
接着
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M_2=2F-am-bB-cC,\quad S_A=M_2-bH_B-cH_C,
$$
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,
\quad
A_P=3VM_2+\frac32b(1-2m)H_B+\frac32ct(t-2m)H_C,
$$
$$
\mathcal D_*=-A_P/d_P,\qquad
\chi_*=-V\beta+\frac{ct}{2}-m\alpha.
\tag{11}
$$
dP 的逆来自§5的原 Hessian 身份，并非未知最高头。
实际 Dstar 与完整 P2 相连，不取 Dstar 的平方根。

原交差为 delta=r−tw，已在整个 p0 付款。
使用同一可逆代数换元 xi=delta epsilon_old：
trace_new(xi²)=kappa_old delta²。
因此恢复模型中的真实 top 权是
$$
\widehat\kappa=\mathcal D_*,\quad
w_0=\beta,\ r_0=1+t\beta,\ n_0=\alpha+m\beta,
$$
$$
\widehat q=q_*/\widehat\kappa,\quad
\widehat h=H_B/\widehat\kappa,\quad
\widehat j=H_C/\widehat\kappa,\quad
\widehat s=S_A/\widehat\kappa^2 .
\tag{12}
$$
kappa 不是裸设为1。实际五行准确为
$$
\begin{aligned}
\widehat T_0&=(0;1;t),\\
\widehat T_1&=(\widehat q\xi^2;w_0;r_0),\\
\widehat T_2&=(\widehat q\xi+\widehat s\xi^2;\widehat h;\widehat j),\\
\widehat T_B&=(1+w_0\xi+\widehat h\xi^2;0;\ell),\\
\widehat T_C&=(t+r_0\xi+\widehat j\xi^2;\ell;0).
\end{aligned}
\tag{13}
$$
从完整(3)得到
$$
\widehat d=(m+n_0\xi+M_2\xi^2/\widehat\kappa;B;C),
\qquad \widehat F=F_* .
\tag{14}
$$
程序分别返回这五个坐标和实际 F 的字面相等，再使用它们形成全部原值。

这只是原图必要的有理恢复模型，不声称每个 m、t 都能由真实固定 K 实现。
两个实际位置 A=2、−6、simple 无穷远位置和原高 jet 没有被新自由变量替代，
它们仍是保留的原条件。本次没有选择其中一个位置图。

## 4. 固定七原式的全部显式内容

为便于与完整有限代数逐项比对，写
$$
W_2=bw_0^2+cr_0^2,\quad
Z_2=mS_A+bBH_B+cCH_C,\quad q_0=q_*.
\tag{15}
$$
B 侧定义
$$
\begin{aligned}
T_{B2}&=a+2H_B+c\ell^2,&
T_{B3}&=a+3H_B+c\ell^3,\\
L_{B1}&=am+mH_B+M_2+cC\ell,&
L_{B2}&=am+2mH_B+M_2+cC\ell^2,\\
K_B&=S_A+2c\ell(at+H_C+tH_B).
\end{aligned}
$$
于是完整三个 B 原值为
$$
\begin{aligned}
\widehat P_B={}&T_{B3}/2-3BT_{B2}/2+B^3
 +\frac32\mathcal D_*(1-B)w_0^2,\\
\widehat E_B={}&T_{B2}-2L_{B1}-2B^2+4FB
 +\mathcal D_*(w_0^2-2n_0w_0),\\
\widehat N_B={}&(L_{B2}-FT_{B2})/2-BL_{B1}+FB^2+K_B/4\\
&+\mathcal D_*\left[
 (m-F)w_0^2/2+(1-B)n_0w_0+(q_0w_0+c\ell w_0r_0)/2\right].
\end{aligned}
\tag{16}
$$
C 侧的全部定义是
$$
\begin{aligned}
T_{C2}&=at^2+2tH_C+b\ell^2,&
T_{C3}&=at^3+3t^2H_C+b\ell^3,\\
L_{C1}&=amt+mH_C+tM_2+bB\ell,&
L_{C2}&=amt^2+2mtH_C+t^2M_2+bB\ell^2,\\
K_C&=t^2S_A+2b\ell(at+tH_B+H_C).
\end{aligned}
$$
对应
$$
\begin{aligned}
\widehat P_C={}&T_{C3}/2-3CT_{C2}/2+C^3
 +\frac32\mathcal D_*(t-C)r_0^2,\\
\widehat E_C={}&T_{C2}-2L_{C1}-2C^2+4FC
 +\mathcal D_*(r_0^2-2n_0r_0),\\
\widehat N_C={}&(L_{C2}-FT_{C2})/2-CL_{C1}+FC^2+K_C/4\\
&+\mathcal D_*\left[
 (m-F)r_0^2/2+(t-C)n_0r_0+(tq_0r_0+b\ell r_0w_0)/2\right].
\end{aligned}
\tag{17}
$$
第七个完整来源是
$$
\boxed{
\widehat\kappa\widehat E_2=
2bH_B+2ctH_C-2Z_2-4mM_2+4FM_2
+\mathcal D_*(W_2-2n_0q_0-2n_0^2).}
\tag{18}
$$
(16)–(18)保全部 trace、交边、odd 平方和 mean 的二次项。
源码从(3)–(6)(13)重新形成，而不是只把这七个短式当作未证输入。

固定七行及十五标签索引为
$$
[\widehat P_B,\widehat P_C,\widehat N_B,\widehat N_C,
 \widehat\kappa\widehat E_2,\widehat E_B,\widehat E_C],
\qquad [3,4,8,9,12,13,14].
\tag{19}
$$
另外八项 [0,1,2,5,6,7,10,11] 全部先实际形成，再完整返回零。
index12 的原标签仍为 E2；程序另保实际行倍率 kappahat，
在最后十五原回乘时明确乘回，不能丢掉它。


## 5. 字面支持 S_old 的逐因子原付款

记 num(f)、den(f) 为源码真正 QQ[t,m] 上 gcd 约分后的分子、分母，
仅以一个非零有理常数规范分母的首单项式系数。
这不是在 QQ(t)[m] 中将分母首一化，因此不会在本步引入未知纯 t 逆。

固定
$$
S_{\rm base}=
t(t-1)m(m-1)(2m-1)(t-m)(t-2m)\mathfrak A L,
$$
$$
\boxed{
S_{\rm old}=S_{\rm base}\,
\operatorname{num}(J)\,
\operatorname{num}(\mathcal D_*)\,
\operatorname{num}(\chi_*)\,
\operatorname{num}(F_*-m).}
\tag{20}
$$
这是事前指定的字面乘积；不在运行后因某个 gcd 改添支持。
没有因式分解、平方自由化或选复根。

| 因子 | 准确原父来源 |
|---|---|
| t、t−1 | 一般311的 u、v、u−v 普通单位，经同 u 规范 |
| m、L | 71cc 整 p0 的原付款 |
| mathfrakA | 4191整面 ordinary 排除，7f66aef… |
| m−1、2m−1 | 完整 2P0=m(m−1)(2m−1)+ct(t−1)mathfrakA；c及其它已列因子已付 |
| t−m、t−2m | m(t−m)(t−2m)=(t−1)mathfrakA b+2P0，旧 b、m 与前列因子 |
| num(J) | 4185 的实际 J 单位；J 的实际分母由 S_base 支付 |
| num(Dstar) | 原 D=kappa delta² 单位与完整 P2 恢复差；其实际分母由 S_base num(J) 支付 |
| num(chi*) | 4210 整 p0 的 chi_raw 单位，保恢复差；其实际分母由此前支持支付 |
| num(F*−m) | 4195 整 p0 的 F−m 单位，保真实 N2 的 F 差；其实际分母由此前支持支付 |

这里第三个两因子身份可直接核：
b=m−ct，代完整 P0 的 c 系数后恰给表中式子，未取根理想。
一个乘积 XY 的普通逆 e 直接给 X 的逆 Ye、Y 的逆 Xe；
所需误差仍为1−XYe。这就分别支付每个线性因子，不靠逐点非零。

V 和 q* 虽不另放进(20)，也有同一来源：
$$
V=\frac{m(2m-1)(t-2m)}{2\mathfrak A},\qquad
q_*=\frac{bc(t-1)L}{2mV}
\quad\text{在 P0 恢复商中}.
$$
未取 P0 商时准确是
$$
q_*=\frac{bc(t-1)L}{2mV}-\frac{cP_0}{mV}.
\tag{21}
$$
dP 的完整原 Hessian 身份为
$$
4V^2d_P+3bcVL
=P_0\left[4md_P-3(2m\alpha-ct)^2+3bc\right],
$$
$$
e_{d_P}=-\frac{4V}{3bcL},\qquad
1-e_{d_P}d_P
=\frac{P_0[4md_P-3(2m\alpha-ct)^2+3bc]}{3bcVL}.
\tag{22}
$$
所以不是将计算中的一个新最高头倒掉。

为避免分母付款循环，源码严格按 J、Dstar、chi、F−m 的次序：
先以此前支持完整支付该量的分母，再将其分子添入支持。
该分子的原逆由实际量的旧逆及已付分母相乘获得。
分母整除链完全ordinary：给非零 d 和当前支持 S，重复
$$
g_j=\gcd(d_j,S),\quad d_j=g_jd_{j+1},\quad S=g_jh_j,
\tag{23}
$$
直到 d_j 是非零有理常数。
每个商与两个乘积字面返回，保存全部 g_j、h_j、d_j。
若某步有非常数 d_j 而 gcd 为常数，当前输入就在此准确失败；
不偷偷扩支持。每个 g_j 的原逆是 h_j e_S，最后有限乘积给 d 的原逆。
不需要 S 或 d 约化，全部重数保留。

全部模型分母、十五原值分母、七个实际行分母都经(23)返回。
不是仅核它们的零点集或总次数。

对仅在原商中支付的任一单位 U，记实际见证
1−Ue_U=E_U。若 U* 是当前恢复像，则
$$
1-U_*e_U=E_U+(U-U_*)e_U.
\tag{24}
$$
(24)保每个低恢复费用。S_old 的逆由这些实际见证逐因子乘成，
绝不是一个未绑定父证书的新 inverse 符号。

## 6. 八个恢复方向的完整普通原费用

本节回未取恢复商的 p=0、u=1 原环。
m=b+ct，c、F、B、C、ell、q、w、delta 和 kappa 保实际值。
mathfrakA、L 仍只依 m、t。首先有
$$
\Delta_c=c-c_*=\frac{2P_0}{t(t-1)\mathfrak A},\quad
b-b_*=-t\Delta_c,\quad a-a_*=(t-1)\Delta_c,
$$
$$
V-V_*=-\frac{t(t-1)}2\Delta_c.
\tag{25}
$$
反向 P0=t(t−1)mathfrakA Delta_c/2。
这完整支付从三权到 m、t 的第一步，不能仅宣称“解 P0”。

下面五差使用3059的同一完整式。定义当前
$$
g=(t-m)C-Ft+V+\frac b2\ell,\qquad
\eta=\kappa q+c\delta,\qquad \delta=r-tw.
$$
有
$$
c\delta g=N_1-2wN_0-\frac{\eta E_0}{2}.
\tag{26}
$$
以当前 c、F 构成(9)(10)的 B*、C*、ell*、q*、beta，则
$$
ctL(C-C_*)=2N_0-2ctg+\frac{1-2m}{2}E_0,
$$
$$
b(B-B_*)=-E_0/2-ct(C-C_*),
\qquad b(\ell-\ell_*)=2g-2(t-m)(C-C_*),
\tag{27}
$$
$$
\varepsilon_q=\kappa q-q_*\delta
=\frac{P_1}{3V}-\frac{P_0w}{V},
$$
$$
\varepsilon_w=w-\beta\delta
=\frac{(2F-3m)\varepsilon_q-c\delta(C-C_*)-E_1/2+wE_0/2}{V}.
\tag{28}
$$
所以六低源与 Delta_c、上述五恢复差在已付环中普通等价。
其反向逐项保为
$$
\begin{aligned}
E_0&=-2b(B-B_*)-2ct(C-C_*),\\
g&=(t-m)(C-C_*)+b(\ell-\ell_*)/2,\\
2N_0&=ctL(C-C_*)+2ctg-(1-2m)E_0/2,\\
N_1&=c\delta g+2wN_0+\eta E_0/2,\\
P_1&=3V\varepsilon_q+3P_0w,\\
E_1&=2(2F-3m)\varepsilon_q-2c\delta(C-C_*)
      -2V\varepsilon_w+wE_0 .
\end{aligned}
\tag{29}
$$
所有差中的函数参数随当前步变化，不能提前套最终模型。

先沿(25)–(29)恢复 c 和五差，暂保 F 与
D=kappa delta² 为独立实际坐标。
每一源的当前像记上标 flat，未作这几步的费用记 E_low。
完整 N2 的两项相加给
$$
\kappa N_2^{\rm flat}=D(J_0-JF).
$$
因此
$$
F-F_*=-\frac{\kappa N_2^{\rm flat}}{DJ}.
\tag{30}
$$
这里 N2flat 是已沿指定差商回原八方向的实际源，
不是以原 N2 无费用替换一个终值。
F 改变时 B*、C*、ell*、beta、HB、HC、M2、SA 全部一起重新形成。

恢复 F 后，完整 P2 给
$$
\kappa P_2^{\rm flat}-3D\beta^2P_0^{\rm flat}=A_P+Dd_P,
$$
$$
D-\mathcal D_*=
\frac{\kappa P_2^{\rm flat}-3D\beta^2P_0^{\rm flat}}{d_P}.
\tag{31}
$$
(30)(31)均仅除已有原单位 D、J、dP。
若在最初原坐标中书写，则把每个 flat 源的 E_low 同时减回；
这些费用由下面的有限操作规则唯一指定，不能漏掉。

全部原行的恢复方向顺序固定为：

1. c→c*，b、a、V 等随 m=b+ct 定义变化；
2. C→C*(F)，B→B*(F)，ell→ell*(F)；
3. kappa q→q*delta，w→beta(F)delta，保持 delta，故 r=tw+delta 随动；
4. 使用(30)作 F→F*，重新形成第2、3步的全部函数；
5. 使用(31)作 D→Dstar，重新形成 kappa、q、h、j、s 及完整 D,d,F。

每个实际有限表达式 H 都取逐步差 H^(j−1)−H^(j)，并使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{r=0}^{n-1}A^{n-1-r}A_*^r,
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{32}
$$
两个 inverse 操作数 U、U* 都按(24)绑定到实际父见证。
(2)–(6)(8)–(12)给全部有限电路，(25)–(31)给每个坐标差的原标签，
所以(32)给指定的完整有限乘子，不是一个“误差属于理想”的空白标签。

若当前十五源为 R^(j)=T_j R^(0)，该步坐标差为 d_j R^(0)，
从当前完整表达式得到的差商列为 Q_j，则准确
$$
R^{(j+1)}=(T_j-Q_jd_j)R^{(0)}.
\tag{33}
$$
程序实际返回的是最终两变量模型中的十五原值及乘子。
(25)–(33)是从该真实模型到未规范物理环的完整纯证明回填；
不冒称程序已展开所有未规范位置变量中的高维乘子。

## 7. 分母、七序 gcd 和唯一目标

每个最终真实原值及加权行都先在 QQ[t,m] 中取实际互素分子分母。
对十五项记
$$
O_i^{\rm model}=\frac{n_i^0}{d_i^0},
\quad f_i O_i^{\rm model}=\frac{n_i}{d_i},
\quad
f_i=1\ (i\ne12),\quad f_{12}=\mathcal D_* .
\tag{34}
$$
两套 NUM/DEN 和每项的相等均实际返回；所有分母保(23)。
八个零项仍保对应标签、分母1和零分子。

之后才将同一 n_i、d_i 与 S_old 原样转为 QQ(t)[m]。
每项转换的反向 QQ[t,m] 相等也返回。
系数域中的 t 分母不能误作已付物理单位。

初始化 g=0 和十五维标签 L=0，按(19)扫描：

- 零输入仍记录当前位置和十五标签相等；
- 首个非零输入仅在 QQ(t) 中首一化，更新其原标签；
- 一般一步用完整扩展 Euclid，得到 g_new=A g_old+B n_i，
  更新 L_new=A L_old+B e_i；
- 已经得到 g=1 时仍扫描后续全部原行，作其除以1的完整整除返回；
- 每步直接核 sum L_i n_i=g。

最终再按固定七序各作一次 n_i/g 长除，
返回七个实际商和七个零余式。所有原系数始终是完整有理函数，
不作 t 特化、模素数样本、选根或因子场。

若 g=0，必须全七分子都为0，状态是“本固定输入未解决”，不作目标调用。
否则 e=deg_m(g)，只定义一次
$$
\boxed{T_{\rm only}=S_{\rm old}^{e}.}
\tag{35}
$$
e=0 时是字面1，不是“试1不成后改目标”。
对整个 g 的每个不可约因子保原重数；若全部受 S_old 支持，
每个重数不超过 e，故(35)是充分幂。
若有未付因子，本次唯一长除返回非零余式，完整保该信息。
此论证不预先保证本次目标一定成员。

非成员输出保全部七原 NUM/DEN、全十五 gcd 标签、七个整除商、
真实目标商余和完整 RAM 证书的规范哈希，不作后续替代目标搜索。
不把非成员解释为有物理解，也不把资源退出解释为非成员。

QQ(t) 的未知首项逆仅是域内算术操作。
它们的最终费用下一节全部正乘；没有从泛域可逆删掉特殊 t 纤维。


## 8. 正清全部 QQ(t) 分母和十五原标签返回

仅在(35)成员的返回中，令实际扩展 Euclid 乘子为 L_i，
目标商为 Q_g，故 M_i=Q_gL_i 满足
$$
S_{\rm old}^{e}=\sum_{i=0}^{14}M_i n_i,\qquad M_i\in\mathbb Q(t)[m].
$$
取所有最终 M_i 的每一个系数的实际纯 t 分母的 lcm：
$$
C_{\rm clear}(t)\in\mathbb Q[t]\setminus\{0\}.
$$
没有将它设为单位。正乘后
$$
A_i=C_{\rm clear}M_i\in\mathbb Q[t,m],\qquad
\boxed{C_{\rm clear}(t)S_{\rm old}^{e}=\sum_i A_i n_i.}
\tag{36}
$$
源码先在 QQ(t)[m] 核系数分母都为1，
再转换回 QQ[t,m]，用真实二变量乘法核(36)。

由(34)，(36)先准确回到七个加权原行：
$$
C_{\rm clear}S_{\rm old}^{e}
=\sum_i A_i d_i f_i O_i^{\rm model}.
\tag{37}
$$
index12 的 f12=Dstar 不得丢掉。
为使全部十五个未加权原值的乘子也在 QQ[t,m] 中，
固定只正乘原旧分母
$$
D_{\rm old}=\operatorname{den}(\mathcal D_*),
\qquad
B_i=D_{\rm old}A_i d_i f_i\in\mathbb Q[t,m].
$$
其 ordinary 性由实际整除逐项返回，D_old 的原单位证书来自(23)。
最终完整机器身份是
$$
\boxed{
D_{\rm old}\,C_{\rm clear}(t)\,S_{\rm old}^{e}
=\sum_{i=0}^{14}B_i\,O_i^{\rm model}.}
\tag{38}
$$
每个 O_i 的原 NUM/DEN、加权行 NUM/DEN、f_i、
A_i、B_i 都在同一 RAM 证书中保留；八个零标签也保留。
源码独立逐项核 B_i O_i，再核十五项之和。
并非只由 gcd 次数或一个目标余数宣称(38)。

设 U=D_old S_old^e，e_U 为按§5实际原见证形成的逆，
epsilon_U=1−Ue_U。经过§6恢复的全部有限费用后，
(38)给下列精确 ordinary 形式：
$$
\boxed{
C_{\rm clear}(t)
=e_U\sum_i B_iO_i
+C_{\rm clear}(t)\,\varepsilon_U
+\text{§6指定的原低源有限差商项}.}
\tag{39}
$$
epsilon_U 的父标签及所有坐标差均已指定。
因此若本次成员返回成功，所得非零纯 t 多项式确属于同一原
I+(p) 的已付单位环；再用每个旧逆的见证回到普通原环。

没有剥除 C_clear 的任何因子，包括 t 或 t−1。
所有由 QQ(t) 中间首项或系数除法留下的未知零纤维及其重数
均完整保在 C_clear 中。若它是非零常数，(39)才给整个 p0 的普通1；
若为非常数，只给新的必要纯 t 约束，不宣称权参数有限或有物理解。

## 9. 原 p、u、delta 及全部 nil 的下降

在取 p=0 之前，沿3059§8的实际三角坐标，
保持 q,t,w,r,B,C,ell,F，置 p*=0，准确有
$$
m-m_*=\kappa p,\quad h-h_*=j-j_*=0,\quad
s-s_*=-2ap/\kappa,\quad d_2-d_{2*}=-ap.
\tag{40}
$$
同一 d、D 与真实 F 均随动；每个原 P/N/mean 的差都按(32)返回 p。
不能仅删去行中的 p 而冻结其它定义。

令 phi(epsilon_old)=xi/delta，trace_new=trace_old composed with phi^−1。
在恢复 D 以前，准确
$$
T_{0,\rm new}=\phi T_{0,\rm old},\quad
T_{1,\rm new}=\delta^{-1}\phi T_{1,\rm old},\quad
T_{2,\rm new}=\delta^{-2}\phi T_{2,\rm old},
$$
$$
T_{B,\rm new}=\phi T_{B,\rm old},\quad
T_{C,\rm new}=\phi T_{C,\rm old},\quad
D_{\rm new}=\phi D_{\rm old}\phi^{-1},
\quad \kappa_{\rm new}=\kappa_{\rm old}\delta^2 .
\tag{41}
$$
所以按(7)顺序，十五原值的旧/新因子是
$$
(1,\delta,\delta^2,1,1,1,\delta,\delta^2,1,1,1,\delta,\delta^2,1,1).
\tag{42}
$$
尤其
$$
\kappa_{\rm old}E_{2,\rm old}
=\kappa_{\rm new}E_{2,\rm new}
$$
在这次局部坐标变换中准确不变；(38)仍把 index12 返回未加权 E2，
因此两个倍率方向都明确。
后续 D→Dstar 的费用由(31)(32)另保，没有把该定义当作实际裸等式。

原 u 规范继续给十个 P/N 的 u³、五个 mean 的 u²因子。
t=v/u，因此若 C_clear(t)=sum c_j t^j、d=deg C_clear，
其真正原多项式可写
$$
\widetilde C(u,v)=u^d C_{\rm clear}(v/u)
=\sum_j c_j v^j u^{d-j}.
\tag{43}
$$
原 u 已普通付款；(39)(40)–(42)及全部有限逆差返回(43)。
没有新增位置/Gram量的平方根，也不要求某个未付位置分母或选择一个复根。

所有有限乘积、幂和 inverse 回返保持原未约化理想。
从未用“每个复点成立”替代普通成员，也没有从若干方程的数量推余维。

## 10. 固定源码、JSON 和实际返回协议

固定部署文件名（沿已修driver的stdin协议）：

- notes/r150-unit311-entire-pzero-full-seven-QQt-m-pure-t-first-8542.py；
- notes/r150-unit311-entire-pzero-full-seven-QQt-m-pure-t-first-8542-input.md（内容是已核固定JSON字节）；
- 本证明存 results/R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-curvature-zero-full-seven-QQt-m-fixed-support-power-and-pure-t-ordinary-first-input.md。

源码和 JSON 的不可变身份在本篇末附固定登记字段。
本证明先不声称它们已执行或已登记。

源码只静态复用73fd30…的83–185、455–680行通用定义，
将系数参数与多项式参数说明改为 t、m：
BRat 用真正 QQ[t,m] gcd 保完整 NUM/DEN；
Rat 是 QQ(t)，AP 是 QQ(t)[m]，
AP 自身的除法只容许次数0标量，m 多项式长除在专用函数中进行。
没有复用旧 u0 输入、旧数学循环、旧支持、旧目标或返回。
依赖为预装 python-flint==0.9.0，不在准备阶段安装或导入。

本次新增真实模型和所有原源在§2–4完整列出。
程序以完全同一对象核：

1. b+c t=m、P0 两参数身份、a/V/q*像与 dP 的原单位身份；
2. 实际 D1 的五坐标、实际 trace F；
3. 全部十五原值形成后，八个恢复零标签；
4. 完整 N2 的 BN(T0,T2) 和 N(T1) 两项及实际 chi 极化；
5. 两套十五 NUM/DEN、固定七行倍率、所有旧分母整除链；
6. 全部七次 gcd 扫描、七条最终整除与同一个目标商余；
7. 若成员，所有实际 QQ(t) 乘子分母的一次正清；
8. QQ[t,m] 的(36)、index12旧倍率/分母和全部十五原回乘(38)。

某一原行恰为0或某个后续 cofactor 为0，都不跳过原行的形成及整除。
没有只形成碰巧有用的前两项后停下。

每一完整 RAM 对象以规范 ASCII JSON-line 序列散列；
原模型值、单位父证据、所有整除链、NUM/DEN、gcd标签、七商、
目标商余及最终乘子均是实际对象，hash不替代它们。
标准输出只给阶段、次数、项数、资源和哈希；
必要纯 t 多项式仅在固定小文本上限内附系数，超出只附准确profile/hash。
该输出选择不改变任何数学步骤或目标。
按根README15不把可重算证书载荷写仓库、Release或分块文件。

终端状态严格区分：

- 七源全零：未解决，未尝试目标；
- 固定目标非成员：保准确余式，未解决；
- 全普通返回且 C_clear 非常数：新的必要纯 t 多项式；
- 全普通返回且 C_clear 为非零常数：经上述原费用下降后整 p0 普通排除；
- 超时、内存或其它中断：只记已经实际返回的阶段，未返的尾没有结论。

失败或资源中断不触发本源码中的替代算法、重排、增幂或重启。
可识别实现/启动故障按当前根README2/12保原失败历史修补；
不借修补改变这个固定数学输入、算法、目标或总预算。
成功返回永不重播。全部旧成功与冻结数学入口仍不调用。

完整源和固定输入登记、真实pull/read两README之后，
只有 root 首次调用本新数学入口。
独立静读可用于提高质量，不作为根README12已取消的额外批准门。

## 11. 准确后继范围

本输入尚未执行，因此当前没有 C_clear 的次数、系数或 gcd 成员结论。
本篇已经给出完整七源、支持付款、分母和全原返回方法，
但不据此宣称 p0、一般311、R150或普通Hilbert不变子空间问题完成。

已刊4212的真实 N3/N4 两位置行，以及本线正在写的 P0…5 唯一第二列反演，
可在未来实际返回的整个纯 t 必要支撑上继续接合。
这不选择 C_clear 的某个根、不免费约去重数，也不把三变量必要模型当作全部原物理条件。


## 12. 本次不可变登记字段

- 源码 blob：**0faa0f4de5f65b2827b43a7d2236d550c8d26cca**。
  37801 ASCII 字节、1036 个换行；末尾换行保留；SHA256 **ce9f7cb7e910bec90038cf1e8e72af47a51d375ce416b8dc4c691575960f5b5b**。
- 精确 JSON blob：**01ec99be645375e6652a8f345d496b39b3c00a22**。
  938字节、37个换行；SHA256 **1c92e58305628df2536a47d1ad75111247fe124ba6abaee7e07f5f93d6e3d874**；全部字段由 source EXPECTED 固定，不接受替代参数。
- 调用标识：
  **ISP-8542-20261201-unit311-entire-pzero-full-seven-QQt-m-pure-t-first**。
- 本输入尚未登记启动、导入、解析 AST 或数学执行。
  create/fetch 只处理上列静态文本及元数据，不调用其中任何定义。

此前4210 chi 单位和4212真实 N3/N4 结果均是已刊父来源。
它们的成功源、4171未返回终端及其它旧计算入口不在本次调用链中。
