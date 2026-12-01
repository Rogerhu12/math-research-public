# R150：共同 RNC 头层的真实第二查询、完整 P4 位置范数及同块权的一次恢复

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯数学推导；没有执行、导入、AST、pilot 或重播数学程序。

## 1. 原范围、父链与本篇的新来源

仍在严格总和二、唯一二加二四邻、指定 i 的 Ui=2m 补面工作。
采用原理想
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 含全部实际 P/H、四 mean、K/Gamma/query/self 与幅度定义。
二十八余式中的 FbarZ 始终保留。

本篇调用的固定父链是：

- 4244 实际 rest pencil、原 P4/P5 和完整尺度桥：
  a02e6861c63883f962f72029da60f17d1b73de73，特别 §3、§11。
- 4279 实际 i 一次恢复、完整六矩和两个原位置来源：
  399731b5d7db3d8fcbaeb73ae96d57689e991d59。
- 4270/4274 全 j 单位、a1 普通为零、Da 单位、真实四 K 与余源：
  a56fa8f4bc463491185bfe721d441c932c3670dd、
  74ffa8f0790dc3e94021f552ab2a7d62a4de7994。
- 三块权三次与 a2/Li 付款的完整 775 行链：
  canonical 56ce4894c98636b47a41fae5108bdb80539223eb。
  该 canonical 的额外一句只区分 query 标量 cj 与六矩系数 cj。

这里“纯位置”允许保完整有序的三个 rest 根。
它指固定原帧、实际 i、三个实际 rest 点和已恢复的 rho/nu；
不把一个选定根冒充整个分裂代数，也不声称所有式子已经压成 QQ[w,nu]。

本篇新增的真实来源是原 P4 与实际第二查询的联立。
旧权二次只作为已知关系运输，不再重复计数为新的独立来源。

结论为：

1. 一个完整第二查询二次环境和全部单位见证。
2. 原 P4 在该环境中的一条实际线性余式以及普通位置范数。
   不把该余式拆成两个无来源零条件。
3. 在整个同块 CRT 分量 xi'=x_b 上，Ub 由纯位置量一次恢复；
   不反可能为零的 Sigma。
4. 给出该分量的明确额外纯位置式和三个实际支持分子的普通付款。
5. 把已有高 H/P6 化为更短的真实位置接口时，
   显式保 jactual-jK 和 Gamma_i k(xi)-2 的全部费用。

这些结论不宣原图为空。
冻结的 AH6/S48 输入不修改、不重播；
其初始化失败没有提供本篇所需的任何数学结论。

## 2. 同一实际帧与第二查询定义差

沿父链置
$$
r=2u-1,\qquad e=E_v=v^2-(u-1)^2-2,
$$
$$
U_i=2,\quad t=U_b=-2/r,\quad
U_c=2(u-v)/r,\quad U_d=2(u+v)/r.
\tag{2}
$$
原权为
$$
\alpha=a_i=\frac14+\frac3{8u},\quad
a_b=\frac14-\frac3{8u},\quad
a_c=\frac14+\frac3{8v},\quad
a_d=\frac14-\frac3{8v}.
$$
u,v,r、四权以及父链已付的 a2、j2、f4、Da、rho-nu 都有实际普通逆。
特别 r-2=8u a_b、r+1=2u 是旧单位。

所有 rest Uj、2-Uj、两两 U 差的普通见证
沿 775 行链的完整 Ev 恒等式使用。
不能把此范围迁到一般四权。

在同一当前帧内，令
$$
k(T)=K(e_5,v(T)),\qquad
\Theta_j=\frac{K(e_3,v(x_j))}{k(x_j)},\quad j=b,c,d,
$$
$$
\Theta_i=\frac{K(e_3,v(\xi))}{k(\xi)}.
\tag{3}
$$
k(xj) 和 k(xi) 由实际 Gamma_j k(xj)=Uj 的完整误差付款。
没有新增未知 norm 的逆。

记实际查询
$$
\widehat q_j(z)=\Gamma_jK(v(x_j),J_{\rm rev}v(z))
+\epsilon^q_j(z),\qquad
\epsilon^0_j=\Gamma_jk(x_j)-U_j.
$$
原低 P 返回
$$
D_j^{(2)}=[z^2]\widehat q_j-a_2-U_jb_2,\quad j=b,c,d,
$$
$$
D_i^{(2)}=[z^2]\widehat q_i-a_2-2b_2-j_2,\quad
\kappa_i=\Gamma_i k(\xi)-2.
\tag{4}
$$
于是下列是未取商的实际身份：
$$
U_j(\Theta_j-b_2)-a_2
=D_j^{(2)}-\epsilon^0_j\Theta_j-[z^2]\epsilon^q_j
=:\varepsilon_j,
$$
$$
2(\Theta_i-b_2)-a_2-j_2
=D_i^{(2)}-\kappa_i\Theta_i-[z^2]\epsilon^q_i
=:\varepsilon_i.
\tag{5}
$$
每一项已有原 query/Gamma/Ui 与低 P 的普通来源。
原 P2 的平方与极化费用仍在 D^(2) 中，不能再次计算一个独立 P2。

设
$$
x=\Theta_b-b_2,\quad
A=\Theta_c-\Theta_b,\quad B=\Theta_d-\Theta_b,
$$
$$
\Sigma=A+B,\quad \Pi=AB,\quad T=2\Sigma^2-9\Pi.
\tag{6}
$$
本篇 A、B 是两个实际第二查询差，不是原四权或查询多项式。
另设
$$
\delta=\Theta_i-\Theta_b.
$$
delta 是实际 i 的纯位置值；本篇没有把它当作任意新参数。

## 3. 完整旧权二次及所有新写法的原误差

先定义星值
$$
x_*=\frac{a_2}{U_b},\quad
A_*=a_2\left(\frac1{U_c}-\frac1{U_b}\right),\quad
B_*=a_2\left(\frac1{U_d}-\frac1{U_b}\right).
$$
从(5)，
$$
x-x_*=\varepsilon_b/U_b,\quad
A-A_*=\varepsilon_c/U_c-\varepsilon_b/U_b,\quad
B-B_*=\varepsilon_d/U_d-\varepsilon_b/U_b.
\tag{7}
$$
A、B、A-B 均为实际单位：
它们的星值分别是 a2 乘以已付 U 差，再除已付 U 乘积。
例如 A 的候选逆为 Ub Uc/[a2(Ub-Uc)]，
其逆误差由 A-A* 及旧 U 差的完整见证给出。

记
$$
E_\theta=6x^2+4\Sigma x+3\Pi.
\tag{8}
$$
星值上直接有
$$
E_{\theta,*}
=\frac{a_2^2}{U_b^2U_cU_d}
 \left[U_cU_d+U_b(U_c+U_d)+3U_b^2\right]
=-\frac{a_2^2 e}{U_cU_d}.
\tag{9}
$$
最后一步使用(2)的字面身份
sigma2(Ub,Uc,Ud)+3Ub²=-4e/r²。

令 dx=x-x*、dSigma=Sigma-Sigma*、dPi=Pi-Pi*。
完整差是
$$
E_\theta-E_{\theta,*}
=12x_*dx+6dx^2+4\Sigma_*dx+4x_*d\Sigma
+4d\Sigma\,dx+3d\Pi,
$$
$$
d\Pi=A_*(B-B_*)+B_*(A-A_*)+(A-A_*)(B-B_*).
\tag{10}
$$
因此(8)在整个原 J 中有明确普通来源。
这只是旧权二次的实际坐标表达。

置
$$
Q_\theta=3x^2+2\Sigma x+\Pi,\qquad
D_\theta=x(x+A)(x+B),
$$
$$
\varepsilon_Q=a_2Q_\theta-2D_\theta.
$$
星值满足
$$
\varepsilon_{Q,*}
=\frac{a_2^3(U_b+U_c+U_d-2)}{U_bU_cU_d}=0.
$$
若原 U 暂独立，保右边的实际 U 恢复差；
其它差逐项为 a2(Q-Q*)-2(D-D*)。
这说明 epsilonQ 也是原来源。

由(5)有 tx-a2=epsilon_b。
直接收项得
$$
\boxed{
x[3\Pi(t+2)+4\Sigma x]
=E_\theta(3a_2-2x)+3\Pi\varepsilon_b-6\varepsilon_Q.}
\tag{11}
$$
x 的候选逆 t/a2 的误差为 epsilon_b/a2。
所以可以定义
$$
t_0(X)=-2-\frac{4\Sigma X}{3\Pi},
$$
$$
\varepsilon_t=t-t_0(x)
=\frac{E_\theta(3a_2-2x)+3\Pi\varepsilon_b-6\varepsilon_Q}
{3\Pi x}.
\tag{12}
$$
这里只反 x、Pi 和有理常数；没有反 Sigma。

## 4. T 的真实普通付款及全二次范围

设 R=r-2-e。
由实际星值直接得到
$$
\Sigma_*=\frac{a_2r(3r-3-2e)}{2R},\qquad
\Pi_*=\frac{a_2^2r^2(2r-e)}{4R}.
$$
这些分母来自同一真实 Uc Ud；
返回原理想时只使用下面的正乘式：
$$
\boxed{
4R^2T_*=a_2^2r^2[18+3(r+2)e-e^2].}
\tag{13}
$$
因此未取商时仍有
$$
\begin{aligned}
4(r-2)^2T-18a_2^2r^2
={}&e[8(r-2)T-4eT+3(r+2)a_2^2r^2-ea_2^2r^2]\\
&+4R^2(T-T_*).
\end{aligned}
\tag{14}
$$
完整 T 差为
$$
T-T_*=4\Sigma_*d\Sigma+2(d\Sigma)^2-9d\Pi.
$$
所以
$$
T^\#=\frac{2(r-2)^2}{9a_2^2r^2}
\tag{15}
$$
是实际普通逆候选；TT#-1 就是(14)除以18a2²r²。
它只用 a2、r、r-2 的旧逆，不倒 R 或未知 norm。

另外
$$
T=(2A-B)(A-2B)
$$
是字面恒等式。
故两个位置头 2A-B、A-2B 也分别有普通逆
(A-2B)T#、(2A-B)T#，逆误差同(15)。

二次
$$
q_\theta(X)=X^2+\frac{2\Sigma}{3}X+\frac{\Pi}{2}
\tag{16}
$$
是首一；qtheta(x)=Etheta/6。
其判别式为 2T/9，是已付单位。
这只说明完整二次的分离性；全部基环 nil 和两个根仍保留，
不授权把实际一条余式的两个系数分别置零。

还会使用字面差：
$$
t_0(x)^2-\frac{4T}{9\Pi}\,[t_0(x)+1]
=\frac{8\Sigma^2}{27\Pi^2}E_\theta.
\tag{17}
$$
因此 t²-4T(t+1)/(9Pi) 的原费用，
是(17)加 epsilon_t[t+t0(x)-4T/(9Pi)]。

## 5. 原 P4 的全部尺度和低项费用

记
$$
\ell=DP_U(e_b),\qquad
\beta=2D^2P_U(e_i,e_i).
$$
沿 4244 §3 的完整五次恢复，
原归一 P4 写成
$$
P_4=\ell f_4+\frac{\beta}{4}j_2^2+\varepsilon_4.
\tag{18}
$$
epsilon4 保低 P 的恢复差、原 Ui=2、Ev、权和、实际 query 及
原零列 k-hat 在 z0/z1 的全部差。
原 chi k-hat³ 在恢复模型中从 z6 开始；
不能据此把未恢复 raw k 的低项费用删掉。

为明确原矩费用，置
$$
m_1=\tau U-1,\quad m_2=\tau U^2-2,\quad
\epsilon_A=\alpha+a_b-\frac12,\quad s=1-2\alpha.
$$
直接微分原 P 得
$$
\ell=\frac32a_b t(t-2)+\varepsilon_\ell,
$$
$$
\varepsilon_\ell
=a_b\left[-\frac32m_2-3m_1t+6m_1+3m_1^2\right],
$$
$$
\beta=12\alpha a_b+\varepsilon_\beta,\qquad
\varepsilon_\beta
=6\alpha s(U_i-2-m_1)-12\alpha\epsilon_A.
\tag{19}
$$
若 ell/beta 暂作独立变量，它们与真实导数的定义差另加在右边。
所有 m1/m2/epsilonA 的原来源沿既刊完整半权、Ev 和原矩恢复保留。

令
$$
\varepsilon_\alpha=2\alpha(t-2)-(2t-1).
$$
在(2)的真实权表达下该式字面为零；
独立原权呈示则保其有限定义差。

定义
$$
F_{\rm scale}=t(t-2)^2f_4-(1-2t)j_2^2.
$$
于是完整普通身份是
$$
\boxed{
F_{\rm scale}
=\frac{2(t-2)}{3a_b}P_4
-\varepsilon_\alpha j_2^2
-\frac{2(t-2)}{3a_b}
 \left(\varepsilon_\ell f_4+\frac{\varepsilon_\beta}{4}j_2^2
       +\varepsilon_4\right).}
\tag{20}
$$
这里只用真实 a_b 的旧逆。

六矩的系数在本篇专记 c_j^mom。
令
$$
\omega_b=c_b^{\rm mom}k(x_b).
$$
这是原六矩的位置量，不是三块稿中的 query 标量 cb。
父稿 a4frak=Dcd f4、lambda_b=Dcd 给
$$
\varepsilon_{\omega}
=\omega_b f_4-t
=k(x_b)(c_b^{\rm mom}f_4-\Gamma_b)+\epsilon_b^0.
\tag{21}
$$
括号中的全部实际 moment/Gamma 定义差沿 4244/4279 返回。
若使用纯位置恢复像 n_rho*、C4 和 rho*，另保原六矩与 rho-rho* 的差。
omega_b 本身为同图旧单位。

因此整个 J 上有原来源
$$
\boxed{
F_{\rm act}:=t^2(t-2)^2-\omega_b(1-2t)j_2^2
=\omega_b F_{\rm scale}-t(t-2)^2\varepsilon_\omega.}
\tag{22}
$$
这是实际 P4 的新位置压缩入口，不是从一个未付款头得到的泛域等式。

## 6. 全三 CRT 分量共同的一条实际二次余式

定义
$$
\tau_1=-\frac{4\Sigma}{3\Pi},\qquad
\jmath_0=2\delta-\frac{2\Sigma}{3},\qquad
\jmath_1=-\frac{4T}{9\Pi},
$$
$$
t_0(X)=-2+\tau_1X,\qquad
J_\theta(X)=\jmath_0+\jmath_1X.
\tag{23}
$$
由(5)、(12)、(8)逐项得
$$
\boxed{
j_2-J_\theta(x)
=\varepsilon_b-\varepsilon_i-x\varepsilon_t
+\frac{2\Sigma}{9\Pi}E_\theta
=:\varepsilon_J.}
\tag{24}
$$
本节没有取任何一个 CRT 块，也没有要求 delta 非零。

设
$$
F_\theta(X)
=t_0(X)^2[t_0(X)-2]^2
-\omega_b[1-2t_0(X)]J_\theta(X)^2.
\tag{25}
$$
其完整五个系数 Fk=[X^k]Ftheta 为
$$
F_0=64-5\omega_b\jmath_0^2,
$$
$$
F_1=-96\tau_1-\omega_b(10\jmath_0\jmath_1-2\tau_1\jmath_0^2),
$$
$$
F_2=52\tau_1^2-\omega_b(5\jmath_1^2-4\tau_1\jmath_0\jmath_1),
$$
$$
F_3=-12\tau_1^3+2\omega_b\tau_1\jmath_1^2,\qquad
F_4=\tau_1^4.
\tag{26}
$$
Sigma=0 时最高头全部可以下降；没有取它的逆。

完整有限差商为
$$
\begin{aligned}
F_{\rm act}-F_\theta(x)
={}&\varepsilon_t\,[D_4(t,t_0(x))+2\omega_bJ_\theta(x)^2]\\
&-\omega_b(1-2t)\varepsilon_J[j_2+J_\theta(x)],
\end{aligned}
$$
$$
D_4(T,V)=T^3+T^2V+TV^2+V^3-4(T^2+TV+V^2)+4(T+V).
\tag{27}
$$
(22)、(24)、(27)使 Ftheta(x) 成为整个 J 的实际来源。

写
$$
q_1=\frac{2\Sigma}{3},\qquad q_0=\frac{\Pi}{2}.
$$
按同一个首一 qtheta 做完整短除
$$
F_\theta(X)=q_\theta(X)Q_\theta^{\rm div}(X)+\eta_0+\eta_1X.
\tag{28}
$$
为固定全部系数而不依赖任何计算，下列两式直接定义余式：
$$
\eta_0=
F_0-q_0F_2+q_0q_1F_3+(q_0^2-q_0q_1^2)F_4,
$$
$$
\eta_1=
F_1-q_1F_2+(q_1^2-q_0)F_3+(2q_0q_1-q_1^3)F_4.
\tag{29}
$$
Qdiv 的次数至多2，由(28)的首一除法固定。
这里的 q0/q1 只是本节二次系数，不是其它图的旧同名头。

所以真实的一条行是
$$
\eta_0+\eta_1x
=F_\theta(x)-\frac{E_\theta}{6}Q_\theta^{\rm div}(x)
\in\mathfrak J.
\tag{30}
$$
不能把它改成 eta0=eta1=0。
若以后用完整二次代数作为新输入，应保该行及其 x 倍的两列，
并保(30)全部余商。

定义明确纯位置式
$$
\boxed{
\mathcal N_{P4}
=\eta_0^2-q_1\eta_0\eta_1+q_0\eta_1^2.}
\tag{31}
$$
其普通原来源是字面身份
$$
\mathcal N_{P4}
=(\eta_0+\eta_1x)\,[\eta_0-\eta_1(q_1+x)]
+\eta_1^2q_\theta(x).
\tag{32}
$$
正号 q0 eta1² 与最后加号都不能改动。
没有使用 eta1、判别式的新逆或任何根选择。

(31)是(3)、(6)、(21)、(23)、(26)、(29)固定定义的有限有理式。
全部分母是实际 k、Gamma/moment、a2、U 差和 Pi 的已有单位。
可以仅正乘这些明确分母得到普通多项式来源；
不能把未知 resultant 或 norm 分母当成新单位。

它在最小系数环中不是字面零多项式。
例如 Sigma=0 时
$$
\mathcal N_{P4}
=(64-20\omega_b\delta^2+40\omega_b\Pi)^2
+3200\Pi\omega_b^2\delta^2.
$$
此处只是完整公式的符号说明；
不声称在固定 K、AH 四子式、其它原位置来源商中仍非零或独立。
本篇没有用任何数值点代替全物理证明。

## 7. 同块 CRT 的真实 theta 匹配

沿 775 行链，方向二次另一根为 xi'。
同块分量准确是
$$
\mathfrak J_b=\mathfrak J+(\xi'-x_b).
\tag{33}
$$
它与原 h_b=(2-Ub)c-Ub 的整厚面普通等价。
三 rest 点的完整 CRT 及两个异块分量均仍保留。

为说明 delta 的原来源，保父稿的实际列误差
$$
\Gamma'v(\xi')-\Gamma_i v(\xi)-\Lambda b^\circ=-\Lambda R,
$$
$$
Kb^\circ=e_1+\nu e_0+\epsilon_K,\qquad
\Gamma'k(\xi')=2+\kappa_i-\Lambda\epsilon_5+\Lambda(\epsilon_K)_5,
\qquad \epsilon_5=K(e_5,R).
$$
于是
$$
\begin{aligned}
2[\Theta(\xi')-\Theta_i]
={}&-\kappa_i[\Theta(\xi')-\Theta_i]
+\Lambda[\epsilon_5-(\epsilon_K)_5]\Theta(\xi')\\
&-\Lambda K(e_3,R)+\Lambda(\epsilon_K)_3.
\end{aligned}
\tag{34}
$$
所有 R 项沿父四步递推、Q(xi)、K 定义返回。

另一方面
$$
\Theta(\xi')-\Theta_b
=(\xi'-x_b)\,
\frac{k(x_b)\Delta_3(\xi',x_b)-K(e_3,v(x_b))\Delta_k(\xi',x_b)}
{k(\xi')k(x_b)},
\tag{35}
$$
其中 Delta3、Deltak 是对应两个多项式的有限差商。
k(xi') 的逆由实际 Gamma' 与(34)同一幅度费用返回。
因此 delta=Thetai-Thetab 有完整 Jb 来源；
没有仅凭两个几何点的相等删除 nil。

从(5)直接得到
$$
j_2-x(2-t)=2\delta+\varepsilon_b-\varepsilon_i
=:\varepsilon_{Jb}.
\tag{36}
$$
由(22)，
$$
\boxed{
F_b:=t^2-\omega_b(1-2t)x^2
=\frac{F_{\rm act}
+\omega_b(1-2t)
 [2x(2-t)\varepsilon_{Jb}+\varepsilon_{Jb}^2]}
{(t-2)^2}.}
\tag{37}
$$
t-2 是该原图旧单位，平方误差完整保留。
所以 Fb 是整个 Jb 的实际普通来源。

## 8. 同块 Ub 的纯位置一次恢复

设
$$
\mathcal K_b=9\Pi^2\omega_b,\qquad
H_b=8T-\mathcal K_b(1-2t).
$$
Kcal_b 是原 Pi、omega_b 的实际单位乘积。
由 t0 的显示式直接展开得
$$
9\Pi^2t_0(x)^2-8Tx^2=12\Pi E_\theta.
$$
所以完整身份为
$$
\boxed{
x^2H_b
=9\Pi^2F_b-12\Pi E_\theta
-9\Pi^2\varepsilon_t[t+t_0(x)].}
\tag{38}
$$
用 x 的已付逆即普通返回 Hb。
没有反 Sigma，也没有忽略 Sigma=0 的整个分量。

定义纯位置值
$$
\boxed{
t_*=\frac{\mathcal K_b-8T}{2\mathcal K_b}.}
\tag{39}
$$
则
$$
t-t_*=\frac{H_b}{2\mathcal K_b}\in\mathfrak J_b.
\tag{40}
$$
这不是从一个范数的根中选择 Ub，
而是由原 P4 和实际两次查询直接给出的唯一普通恢复。

将(39)代入(17)，得到明确额外纯位置来源
$$
\boxed{
\mathcal B_b=
9\Pi(\mathcal K_b-8T)^2
-8T\mathcal K_b(3\mathcal K_b-8T)
\in\mathfrak J_b.}
\tag{41}
$$
它也可写成
$$
\mathcal B_b=
(225\Pi-48\Sigma^2)\mathcal K_b^2
+16T(8\Sigma^2-45\Pi)\mathcal K_b
+576\Pi T^2.
\tag{42}
$$
全普通来源固定为
$$
\mathcal B_b
=36\Pi\mathcal K_b^2
\left[t_*^2-\frac{4T}{9\Pi}(t_*+1)\right],
$$
再用(17)、(12)、(40)的有限差商：
$$
\begin{aligned}
t_*^2-\frac{4T}{9\Pi}(t_*+1)
={}&\frac{8\Sigma^2}{27\Pi^2}E_\theta
+\varepsilon_t\left[t+t_0(x)-\frac{4T}{9\Pi}\right]\\
&-(t-t_*)\left[t+t_*-\frac{4T}{9\Pi}\right].
\end{aligned}
\tag{43}
$$
所以(41)的每个普通乘子由已给原行正乘构造，不借几何零集论证。

在最小系数环中(42)不是恒零式；
常数项 576 Pi T² 是已付乘积。
这不证明它在其它固定 K/AH 原关系商中独立，
也不据此预报某次算法将返1。

三个纯位置支持分子也在本整块普通付款：
$$
W_-=\mathcal K_b-8T,\quad
W_+=3\mathcal K_b+8T,\quad
W_b=3\mathcal K_b-8T.
\tag{44}
$$
因为
$$
W_-=2\mathcal K_bt_*,\quad
W_+=-2\mathcal K_b(t_*-2),\quad
W_b=2\mathcal K_b(t_*+1),
$$
它们的候选逆分别为
$$
\frac{t^\#}{2\mathcal K_b},\quad
-\frac{(t-2)^\#}{2\mathcal K_b},\quad
\frac{(t+1)^\#}{2\mathcal K_b}.
$$
例如第一个逆误差为
$$
1-W_-W_-^\#
=(1-tt^\#)+t^\#(t-t_*).
$$
其它两个误差同样逐项正乘(40)。

t+1 的旧付款并非新假设：
$$
t+1=-2a_b(t-2)
$$
在真实权表达中字面成立；
独立半权和 alpha 呈示保确切差
$$
t+1+2a_b(t-2)=-\varepsilon_\alpha+2\epsilon_A(t-2).
$$
因此本节没有反新的参数头。

相应原同块权恢复为
$$
r_*=-2/t_*,\quad
u_*=(t_*-2)/(2t_*),
$$
$$
\alpha_*=(2t_*-1)/[2(t_*-2)],\qquad
(a_b)_*=-(t_*+1)/[2(t_*-2)].
\tag{45}
$$
所有分母都由(44)和原支持付款。
v 及另一半权仍保完整二次与全部原相容；
不能由(45)选取 v 的一个根。

在整个 J 上，父 CRT 幂等 pi_b 只给
$$
\pi_b(t-t_*)\in\mathfrak J,\qquad
\pi_b\mathcal B_b\in\mathfrak J.
\tag{46}
$$
它不授权把(40)或(41)迁到两个异块分量。
三个 CRT 的全原费用、零头与 nil 始终保留。

## 9. 短 P6 行的真实 j 与位置尺度费用

本节接已有 P6，不把同一 P6 再算一个独立来源。
沿三块稿定义
$$
c=a_2/j_2,\quad
\delta_4=a_4-cj_4,\quad
D_a=\delta_5-\rho\delta_4.
$$
令
$$
\Delta_4^\flat
=\delta_4+\frac{2c}{U_b}f_4 e_b^{\rm CRT},
$$
其中 e_b^CRT 是三块稿的完整普通幂等。
该稿的第四查询和高两查询给
$$
e_4^\flat=\Delta_4^\flat-c\Lambda\in\mathfrak J,
$$
$$
e_D=D_a+(\rho-\nu)c\Lambda\in\mathfrak J.
\tag{47}
$$
这里第四行的普通费用可以从 775 行链(20)直接列出。
令 d_j=x_j-xi'，并使用该篇实际多项式
$$
(2/U_j)\widehat q_j-\widehat q_i-\Lambda z^4(1+\nu z)
=\mathcal E_j+d_j\mathcal T_j.
$$
设 epsdec4_j=[z4]((2/Uj)epsilondec_j-epsilondec_i)，
G*=grest(xi')，并取父 CRT 的 pi_j。
则
$$
\begin{aligned}
e_4^\flat={}&
\sum_j\pi_j\left[c[z^4]\mathcal E_j-\frac{h_j}{U_j}a_4
-c\,\mathrm{epsdec4}_j\right]\\
&-cG^*\sum_j\frac{[z^4]\mathcal T_j}{g_{\rm rest}'(x_j)}
+\frac{2c}{U_b}f_4(e_b^{\rm CRT}-\pi_b).
\end{aligned}
\tag{47a}
$$
这里 pi_j h_j、G*、e_bCRT-pi_b 的原来源都已由父完整 CRT 返回；
全部 grest'(xj) 只用三个真实点差。
(47a)没有省略同块 b 的补偿项。

第二行明确由原高查询
Da+(rho-nu)Delta4flat
减去 (rho-nu)e4flat 得到，
保全部 f5-rho f4、query 与原幅度误差。

沿 4270 的真实低 H/P 来源，记
$$
e_L=L_i+cj\in\mathfrak J,\qquad
e_H=jD_a-\frac23\chi k_3^2(\rho-\nu)\in\mathfrak J.
$$
这里 j 是实际 CN(1,U)，不是四 K 恢复像 jK。
直接组合得
$$
\boxed{
(\rho-\nu)(3\Lambda L_i-2\chi k_3^2)
=3e_H+3\Lambda(\rho-\nu)e_L-3j e_D.}
\tag{48}
$$
rho-nu 已有同图普通逆，所以显示短行有完整原来源。

实际 Lambda 与纯位置像分别为
$$
\Lambda=\frac{\Gamma_i(\xi'-\xi)}{u_{\xi'}},\qquad
\Lambda_*=\frac{2(\xi'-\xi)}{k(\xi)u_{\xi'}}.
$$
它们的差是
$$
\boxed{
\Lambda-\Lambda_*
=\frac{\xi'-\xi}{k(\xi)u_{\xi'}}[\Gamma_i k(\xi)-2]
=:\varepsilon_\Lambda.}
\tag{49}
$$
两个 u、xi'-xi、k(xi) 的付款都来自同一 4279/三块链。
若原 K/b/Gamma 暂独立，再附其已给定义差；
不将两个同名 query 的尺度字面混同。

于是
$$
3\Lambda_*L_i-2\chi k_3^2
=(3\Lambda L_i-2\chi k_3^2)-3\varepsilon_\Lambda L_i
\in\mathfrak J.
$$
对原 P6 写完整恢复
$$
P_6=C_6+\chi k_3^3+\varepsilon_6.
$$
便有
$$
\boxed{
2C_6+3\Lambda_*L_i k_3
=2P_6-2\varepsilon_6
+k_3(3\Lambda_*L_i-2\chi k_3^2).}
\tag{50}
$$
epsilon6 保完整原 P 的尺度、R/q、独立权和前五项恢复差。

为同 4274 的旧位置行准确对照，令
$$
\epsilon_j=j-j_K
$$
为同四实际 K/actualGram 恢复的完整差。
则字面
$$
\begin{aligned}
&[2(\rho-\nu)C_6+3D_a k_3j_K]
-(\rho-\nu)[2C_6+3\Lambda_*L_i k_3]\\
&\quad=
3k_3[-D_a\epsilon_j-(\rho-\nu)\Lambda e_L+j e_D
+(\rho-\nu)\varepsilon_\Lambda L_i].
\end{aligned}
\tag{51}
$$
这条式子显式保 jactual-jK，
不把真实 j 与其位置恢复像当成未取商字面同一个表达式。
新的短写法不改变其余四 K、高 H、四 mean 或 FbarZ。

## 10. 全 raw 返回、两 primitive 图与准确输入范围

本篇的每个有理身份只反已经逐项付款的实际量。
使用旧单位见证时，若
$$
hh^\#=1-\epsilon,\qquad h^N F=\sum_\ell A_\ell E_\ell,
$$
则普通降回式为
$$
\boxed{
F=(h^\#)^N\sum_\ell A_\ell E_\ell
+F\epsilon\sum_{r=0}^{N-1}(hh^\#)^r.}
\tag{52}
$$
因此候选逆的定义误差不会在终端失踪。

每个多项式替换按固定变量顺序用完整有限差商；
二次项用
$$
B(V+\delta V,V+\delta V)-B(V,V)
=2B(V,\delta V)+B(\delta V,\delta V),
$$
三次项用
$$
P(V+\delta V)-P(V)
=DP_V(\delta V)+\frac12D^2P_V(\delta V,\delta V)+P(\delta V).
$$
G 的变化同时作用于 D、d、F、原 H 和四 mean；
原 self Gjj 不能仅因规范模型对角为零而删除。
实际 Gamma、共同尺度、原 m/eta/tau 定义差
沿 4244 §11、4270 §6、4274 §11 同时返回。

完整 raw query 桥仍为
$$
s_{\rm act}^{-1}Q_{\rm raw}S J_{\rm rev}
=\operatorname{diag}(\Gamma)V^tKJ_{\rm rev}+\mathcal E_q.
\tag{53}
$$
右边 K/Gamma 已在当前帧，不再重复乘一次 Sym5。
原 P/raw 的共同三次幅度、H/raw 的四次幅度及原四 mean
都沿已刊有限差返回，不能只保 quotient 中的规范代表。

本篇分别在两个实际 primitive 帧
$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\qquad
M_\infty(\sigma)=\begin{pmatrix}1&0\\\sigma&1\end{pmatrix}
$$
中使用同一组实际查询定义。
每帧都重新用该帧真实 K 和 Jrev 定义(3)，
旧(46b/c)及4244(56a)的全部变化费用同步保留。
没有只验有限 w，也没有将不同帧的 Theta/omega 数值直接同一。

下一完整输入必须仍含：

- 原首一 qtheta 环境及一条完整 eta0+eta1 x（如用矩阵则连 x 倍）。
- 全部原 P/H、四 mean、四 K、actual RNC/self/幅度定义和 FbarZ。
- 三块完整 CRT；同块(40)/(41)只在其实际幂等上使用。
- 全部位置/权/尺度支持的真实普通见证，不把未知 norm 付成单位。
- 两 primitive 图及所有基环 nil。

本篇没有计算任何矩阵、gcd、norm 数值或新的 FIRST。
(31)和(41)是完整原 P4 的新增普通位置后果；
它们不是从 AH6 初始化失败所得，也不用于重播该冻结输入。
