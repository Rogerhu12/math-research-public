# R150：311 曲率零图的真实 P0–P5 反演、唯一第二活动列与三参数全相容输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
日期：2026-12-01（UTC）。  
性质：完整纯手证明；数学程序、导入、AST、pilot 与 FIRST 均为零。

## 1. 同一原图和新增结论

只在原 essential-four、rank H5、全单位支撑 3A+B+C 的整个 p=0 图工作。
原 q、chi、m、V、L 及以下所用旧单位均只沿这个命名图使用。
原固定 K、长度三 germ、两个 simple 支撑、物理幅度、原全部 P16/N11、
五个活动 mean 及 essential 条件继续保留。

准确前置是：

- 原十五来源和完整 D/P/N/mean：
  1a017ad5a62b261bcbdd01492a5f1ed74cc11035，§2、§7；
- p0 六低源恢复、N2/P2、真实 A 两分量：
  3059c924480e37d53948674d68b7824ea7d46cdb；
- 整 p=q=0 ordinary 排除：
  e981562c043021a4a5d8ca59545817f8aedf7b03；
- 原固定 K：
  303ee02c675847995792a0c174d2312b88bd181c，§1；
- dP 的未商 Hessian 身份及完整 P/N normal form：
  f768df8699a7b2970941c095368968fdd27702d1，4202；
- 整 p0 的 chi ordinary 付款：
  03416df27746baeb03ce999e26dbb28aa8c796fc，4210；
- 五个真实 germ、完整 N3/N4 和实际位置图：
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd，4212。

本篇新增的是同一真实曲线的 P0,…,P5 对第二活动列 Y_C 的普通唯一恢复。
它包括 P5 中必须保留的 R_C 费用，不需要选根或逆一个高阶头。
接原 N3 的两个头图之后，每个实际 A 分量得到只用 (m,t,x) 的规范实际输入；
四条 Veronese 关系、真实 BC 边、全部七原低余式及剩余高 P/N 都明确保留。

这里“唯一”针对固定低参数和第一活动位置后的整五次多项式 Y_C，
不是任选一条形式级数或自由 Gram 行。
本篇不证明权底有限、物理方案零维或原 p0 图为空，
也不把原共同幅度和旧坐标规范计作已经消掉的物理自由度。

## 2. 完整低参数和原单位

沿前置使用原 u 单位作 u=1、v=t。所有低系数均为同一 m,t 的有费恢复像：
$$
\mathfrak A=t+1-3m,\quad L=2m-t-1,\quad
c=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},\quad
b=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},\quad a=1-b-c.
$$
置
$$
S_2=b+ct^2,\quad V=m^2-S_2/2,\quad
P_0=m^3-\frac32mS_2+\frac12(b+ct^3),
$$
$$
Q=2V+t^2-2mt,\quad q_*=-\frac{cQ}{2V},\quad \alpha=c+q_*,
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\quad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2,\quad F=J_0/J.
\tag{1}
$$
继续使用完整旧恢复
$$
Y_F=1-mF/V,\quad B_\bullet=\frac{Vt(1-2c)}{bL},\quad
C_\bullet=\frac{V(1-2b)}{ctL},\quad
\ell_\bullet=-2[V+(t-m)C_\bullet]/b,
$$
$$
\mathsf B=F+B_\bullet Y_F,\quad
\mathsf C=F+C_\bullet Y_F,\quad
\ell=\ell_\bullet Y_F,\quad
\beta=\frac{(2F-3m)\alpha+c(t-\mathsf C+m)}V,
$$
$$
H_B=\mathsf B-a-c\ell,\quad H_C=\mathsf C-at-b\ell,\quad
H_\Delta=H_C-tH_B,
$$
$$
M_2=2F-am-b\mathsf B-c\mathsf C,\qquad S_A=M_2-bH_B-cH_C,
$$
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,\quad
A_P=3VM_2+\frac32b(1-2m)H_B+\frac32ct(t-2m)H_C,\quad
D=-A_P/d_P.
\tag{2}
$$
字母 mathsf B、mathsf C 是行 trace 值，不是位置点。
D 仍是原 kappa delta^2 的恢复像，未取平方根。
本篇用到的旧单位为
$$
b,c,t,t-1,m,V,L,\mathfrak A,J,d_P,D,q_*,\chi,\kappa,\delta
$$
及原物理尺度、支撑差和固定 K 的逆；不反 F 或 F-m。

以下保留旧 P0 和 P2 的原费用，不能只把其规范零代表作为父源。
令
$$
H_P=2m\alpha-ct,\quad A_T=\alpha^2-c/2,\quad
P_{\rm tan}=\alpha^3-\frac32c\alpha+\frac c2,
$$
$$
\rho_2=-d_P/(3V),\qquad
\rho_3=-(3H_P\rho_2+P_{\rm tan})/(3V),
$$
$$
E_\Sigma=S_A-q_*H_\Delta-D\rho_2.
$$
未取原商时
$$
3VE_\Sigma=\kappa P_2-3P_0H_B-3D\beta^2P_0,
\tag{3}
$$
其中实际低恢复的 D、trace 和 Gram 差仍按4212 §8加回。
式(3)来自原
A_P=3V(S_A-q_*H_\Delta)+3P_0H_B
及 kappaP2=A_P+DdP+3D beta²P0。
因此 E_Sigma 有实际原乘子；它不是一条新自由方程。

## 3. 同一 K 的两个 A 分量和真实曲线

原曲率与 q 单位已经给 (A-2)(A+6)=0，差8的 CRT 保所有厚度。
A 无穷远面已经由3059的原导数身份返回。
分别平移 A 为0，同时运输原 K。记
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad k_i(T)=K(E_i,v(T)).
$$
固定常数为
$$
(q_0,s_0,r_0)=(-16,-42,3)\quad(A=2),\qquad
(144,-234,-5)\quad(A=-6),
$$
且 b3=K13=-5-s0/2。原三列完整为
$$
k_0=-q_0T^3+5T^4-r_0T^5,\qquad
k_1=q_0T^2+b_3T^3+5r_0T^4-T^5,
$$
$$
k_2=q_0T+s_0T^2-4r_0T^3+5T^4.
\tag{4}
$$
使用覆盖所有 simple 无穷远位置的倒数坐标
$$
x=1/(B-A),\quad y=1/(C-A),\qquad
v_{\rm hom}(x,1)=(x^5,x^4,x^3,x^2,x,1)^{\mathsf T}.
$$
x=0、y=0 分别就是原 simple 无穷远，均不删。
原 A-B、A-C 差单位使倒数图覆盖本命名面；不反 x 或 y。

置
$$
d(X)=-q_0X^2+5X-r_0,\quad
e(X)=q_0X^3+b_3X^2+5r_0X-1,\quad
f(X)=q_0X^4+s_0X^3-4r_0X^2+5X.
$$
真实 A-B/A-C 边和原幅度已经支付 d(x)、d(y)。
令
$$
Y(T)=K(v_{\rm hom}(x,1),v(T))/d(x),\quad
Y_C(T)=tK(v_{\rm hom}(y,1),v(T))/d(y),
$$
$$
u=[T]Y=e(x)/d(x),\quad v_2=[T^2]Y=f(x)/d(x),\quad
\Delta=Y_C-tY=\delta T+d_2T^2+\cdots .
\tag{5}
$$
从此 u 只代表一阶极比；原基边已经归一为1。

先保 delta 为原单位。合法的长度三坐标变化
epsilon_new=lambda epsilon_old
使实际 germ 参数 lambda=1，同时 kappa 乘 lambda²。
这没有选择平方根。其余五个实际恢复为
$$
\kappa=D/\delta^2,\qquad G=\frac{q_*\delta^3}{q_0D},\qquad
\beta_g=\beta\delta-u,
$$
$$
A_1=\frac{S_A}{2Dq_*},\qquad h_1=\frac{H_\Delta}{D}-A_1,\qquad
\alpha_g=-\frac{s_0}{2q_0}+A_1\delta,\qquad
\delta_g=\frac{H_B\delta^2}{D}-v_2-\alpha_gu.
\tag{6}
$$
这里 G=sigma gamma² 是原共同尺度定义，仍保它的原变量和费用。
实际三 jet 为
gamma E0、gamma(E1+beta_g E0)、gamma(E2+alpha_g E1+delta_g E0)。
未归一 lambda 时按4212原可逆坐标一并运输，不把这些列当自由新 germ。

定义
$$
e_{1g}=k_1+\beta_gk_0,\quad e_{2g}=k_2+\alpha_gk_1+\delta_gk_0,\quad
\mathfrak k=\kappa G,\quad Z_2=\mathfrak k e_{2g},
$$
$$
\widehat Q(T)=
(Gk_0+Ge_{1g}\epsilon+Ge_{2g}\epsilon^2;\ Y;\ Y_C).
\tag{7}
$$
它仍是完整实际曲线列。
Psc、Nsc 按4212的 (sigma gamma)^3、sigma³gamma² 原单位倍率连接原 P/N，
而非更换 K 或重新自由化 Gram。

## 4. 原 P4/P5 的完整校正项

设
$$
S_1=bY+cY_C,\quad S_2(T)=bY^2+cY_C^2,\quad S_3(T)=bY^3+cY_C^3,
$$
$$
M=\tau\widehat Q=aGk_0+Z_2+S_1,\qquad
p(M,Y,Y_C)=M^3-\frac32MS_2(T)+\frac12S_3(T).
$$
从原 trace 的二次、三次逐项展开得到字面式
$$
\begin{aligned}
P_{\rm sc}-p={}&-3Gk_0M(M-S_1)
-\frac32\kappa G^2M e_{1g}^2\\
&+\frac32G^2k_0^2[(a+1)M-S_1]
+\frac32\kappa G^3k_0e_{1g}^2-aG^3k_0^3 .
\end{aligned}
\tag{8}
$$
后面三项分别从 T6、T7、T9 开始。
前面两项都参与 T4 和 T5；尤其不能删除真实 q1² 项。

以下在任意交换 QQ-底环的固定截断环 R[T]/(T6) 工作。
这只是六个有限系数的恒等，不是程序、收敛级数或所选根。
Y(0)=1，其逆是
$$
Y^{-1}=\sum_{j=0}^{5}(1-Y)^j \pmod {T^6}.
\tag{9}
$$
记
$$
R_C=d_2/\delta-s_0/(2q_0)-h_1\delta,\qquad
c_4=\frac{3m q_*^2}{2D},
$$
$$
c_5=\frac{3q_*^2}{2D}
\{2m(A_1+\beta-2h_1)+\alpha\}.
\tag{10}
$$
逐阶手收(8)给
$$
\boxed{
P_{\rm sc}-p=
c_4\frac{\Delta^4}{Y}+c_5\frac{\Delta^5}{Y^2}
-\frac{6m q_*^2\delta^4}{D}R_C\,T^5
\pmod {T^6}.}
\tag{11}
$$
为核实其完整五阶来源，令 eta=d2/delta。前两项的总 T4 系数为
3m q*²delta4/(2D)，总 T5 系数为
$$
\frac{q_*^2\delta^4}{D}
\left\{\frac{3ms_0}{q_0}-\frac32mu+
\delta[3m(A_1+\beta)+3\alpha/2]\right\}.
$$
(11)右侧的差正是
-6m q*²delta4(eta-s0/(2q0)-h1delta)/D。
这保留了尚未取 R_C 商的原项。

设
$$
z_2=[T^2]Z_2,\qquad e_2=z_2-q_*d_2-\rho_2\delta^2 .
$$
由(6)字面
$$
e_2=-q_*\delta R_C+\frac{\delta^2}{D}E_\Sigma.
$$
故(11)最后一项准确等于
$$
\frac{6m q_*\delta^3}{D}e_2T^5
-\frac{6m q_*\delta^5}{D^2}E_\Sigma T^5.
\tag{12}
$$
所有新 P5 费用因而回到原 P2 的(3)及原二阶系数；
不反 rho2、R_C 或新的最高头。

## 5. 六阶截断内的原 P 双向反演

记
$$
U=M-mY-\alpha\Delta,\qquad z=\Delta/Y,\qquad w=U/Y.
$$
原中央三次完整恒等式是
$$
\begin{aligned}
p={}&P_0Y^3+3VY^2U+d_PY\Delta^2+3H_PY\Delta U+3mYU^2\\
&+P_{\rm tan}\Delta^3+3A_T\Delta^2U+3\alpha\Delta U^2+U^3.
\end{aligned}
\tag{13}
$$
同一真实一阶恢复给 [T]Z2=q*delta，因此 w 属于(T²)。
以下不把(13)的 U³ 项从完整 P 删除；它在这个固定截断中才属于(T6)。

定义两个新的纯低参数
$$
\rho_4=-\frac{3H_P\rho_3+3m\rho_2^2+3A_T\rho_2+c_4}{3V},
$$
$$
\rho_5=-\frac{3H_P\rho_4+6m\rho_2\rho_3+3A_T\rho_3+
3\alpha\rho_2^2+c_5}{3V}.
\tag{14}
$$
它们没有新的单位分母。置
$$
\varrho(z)=\rho_2z^2+\rho_3z^3+\rho_4z^4+\rho_5z^5,
\qquad
\mathcal H(T)=\frac{Z_2+aGk_0}{Y},
$$
$$
\phi(z)=q_*z+\varrho(z),\qquad E_{\rm ser}=\phi(z)-\mathcal H.
\tag{15}
$$
由于 M=Z2+aGk0+bY+cYC 且 alpha=c+q*，
字面 w=H-q*z，所以 w-varrho(z)=-Eser。
这里 H 是本节的形式多项式，不是原二次 N 或新独立来源。

把(13)除 Y³ 并加入 c4z4+c5z5，记所得无常数 P0 部分为
$$
\begin{aligned}
\mathscr F(w,z)={}&3Vw+d_Pz^2+3H_Pzw+3mw^2+P_{\rm tan}z^3\\
&+3A_Tz^2w+3\alpha zw^2+w^3+c_4z^4+c_5z^5.
\end{aligned}
$$
(1)(14)逐阶给 F(varrho(z),z)=0 mod T6。
不使用任何约化假设。精确有限差是
$$
\mathscr F(w,z)-\mathscr F(\varrho,z)
=(w-\varrho)\mathcal Q(T),
$$
$$
\mathcal Q=3V+3H_Pz+3m(w+\varrho)+3A_Tz^2
+3\alpha z(w+\varrho)+w^2+w\varrho+\varrho^2 .
\tag{16}
$$
令
$$
\mathcal B=Y^3\mathcal Q,\qquad
k_e=\frac{6m q_*\delta^3}{D},\qquad
k_\Sigma=\frac{6m q_*\delta^5}{D^2},
$$
$$
R_P=P_{\rm sc}-P_0Y^3+k_\Sigma E_\Sigma T^5 .
$$
由(11)(12)(15)(16)，且 [T²]Eser=-e2，有字面式
$$
\boxed{R_P=-\mathcal B E_{\rm ser}
-k_e[T^2]E_{\rm ser}\,T^5\pmod {T^6}.}
\tag{17}
$$
这最后一项就是不能在 P5 提前省掉的 R_C 费用。
它只把二阶余式送至五阶，不需要倒它的系数。

B(0)=3V 是原单位。其完整有限逆固定为
$$
\mathcal B^{-1}=\frac1{3V}
\sum_{j=0}^{5}\left(1-\frac{\mathcal B}{3V}\right)^j
\pmod {T^6}.
$$
令 Wp=B^-1 Rp。由于 T5 只保 B^-1 的常数，(17)反向准确为
$$
\boxed{
E_{\rm ser}=-W_P+\frac{k_e}{3V}[T^2]W_P\,T^5.}
\tag{18}
$$
因此在保原低恢复费用 P0、ESigma 和五个 germ 差的条件下，
Psc 的0至5阶六系数与 Eser 的六系数是普通双向的。
(17)(18)逐系数就是完整有限乘子，没有使用曲线点集、隐函数存在性定理
或一个没有父证书的“模原理想”标签。

## 6. 固定五步的唯一第二列

现在仍在 R[T]/(T6) 内，由(6)及第一列 Y 形成 H；
它不含第二列 Y_C。H(0)=0、[T]H=q*delta。
定义恰好五步：
$$
z^{(0)}=0,\qquad
z^{(r+1)}=\frac{\mathcal H-
\sum_{j=2}^5\rho_j(z^{(r)})^j}{q_*}\pmod {T^6},
\quad r=0,1,2,3,4.
\tag{19}
$$
这些是有限系数公式，本文未运行它们。
q* 是原单位，未新取任何纯参数头。

为给完整普通误差，而不只断言唯一性，定义
$$
D_r=\sum_{j=2}^5\rho_j
\sum_{k=0}^{j-1}z^{j-1-k}(z^{(r)})^k\in(T).
$$
逐步准确有
$$
z-z^{(r+1)}=q_*^{-1}E_{\rm ser}
-q_*^{-1}D_r(z-z^{(r)}).
\tag{20}
$$
若 A0=0、B0=1，并令
$$
A_{r+1}=q_*^{-1}(1-D_rA_r),\qquad
B_{r+1}=-q_*^{-1}D_rB_r,
$$
则 z-zr=Ar Eser+Br z。
B5 属于(T5)、z属于(T)，所以
$$
z-z^{(5)}=A_5E_{\rm ser}\pmod {T^6}.
\tag{21}
$$
同时每一步提升一个阶数，直接给 phi(z5)=H modT6。
反向差商也字面为
$$
E_{\rm ser}=
\left\{q_*+\sum_{j=2}^5\rho_j
\sum_{k=0}^{j-1}z^{j-1-k}(z^{(5)})^k\right\}(z-z^{(5)}).
\tag{22}
$$
括号的常数为 q*，其有限逆同(9)；任意含 nil 底环上都成立。

令
$$
\boxed{Y_C^*(T)=[\,tY+Yz^{(5)}\,]_{\le5}.}
\tag{23}
$$
由于两者本来都是五次多项式，(21)(22)在T6中的全部六系数
就是字面 Y_C-Y_C* 的全部系数。
特别
$$
Y_C^*(0)=t,\qquad [T]Y_C^*=tu+\delta
$$
是实际定义，不是附加未知条件。
(17)–(23)已经给出 P0,…,P5 和这一个完整第二列之间的双向普通乘子。

## 7. 接原 N3：两个完整头图上的三个参数

沿4212定义
$$
\chi=-V\beta+ct/2-m\alpha,\qquad
\Gamma=V/2+D(V\beta^2-A_T),
$$
$$
c_A=(b_3-s_0)/q_0,\quad u_0=-c_A/2,\quad
\theta_B=\frac{\chi H_\Delta-\Gamma}{2D\chi},\qquad
\theta_C=\theta_B+1/t.
$$
完整真实 N3 的新位置行是
$$
E_N=D\chi(c_A+2u)+\delta(\Gamma-\chi H_\Delta),
$$
$$
u-u_0-\theta_B\delta=\frac{E_N}{2D\chi},\qquad
1=t(\theta_C-\theta_B).
\tag{24}
$$
其实际原 N3 对应系数 q*delta²/D 和全部旧费用已在4212(12)(23)明确返回。

在 thetaB 图取
$$
\delta_*=(u-u_0)/\theta_B .
$$
这里准确的差方向为
$$
\boxed{\delta_*-\delta=\frac{E_N}{2D\chi\theta_B}.}
\tag{25}
$$
将(6)(10)(14)(19)(23)中的 delta 统一替为 delta*，
便使 Y_C* 只依赖同一 (m,t,x)。
所有逆元差以两个真实操作数
u^-1-v^-1=-(u-v)/(uv) 回原；
不把尚未付款的恢复像直接当作单位。

例如原 delta 见证 1-e_delta delta=eps_delta 给
$$
1-e_\delta\delta_*=
\epsilon_\delta-\frac{e_\delta E_N}{2D\chi\theta_B}.
\tag{26}
$$
所以 delta* 的支撑是原单位的有费像，不能在删除 N3 的裸参数环中免费使用。
以后带星的 G、kappa、各 germ 均按同一方式付款。

thetaC 图先作真实 B/C 交换并除以旧基边 t：
$$
t'=t^{-1},\quad m'=m/t,\quad (b',c')=(c,b),\quad
V'=V/t^2,\quad F'=F/t,
$$
$$
\delta'=-\delta/t^2,\quad D'=D/t^4,\quad
q_*'=-tq_*,\quad\chi'=-\chi,
$$
$$
\beta'=-t-t^2\beta,\quad \alpha'=b-tq_*,
\quad\Gamma'=\Gamma/t^2-2D\chi/t^3,\quad
\theta_B'=-t^2\theta_C.
\tag{27}
$$
原 P/N 乘 t^-3，mean 乘 t^-2；同一 K 和 A 帧不变。
于是以原 C 为第一点应用完全相同的(19)–(26)。
没有预付两个 theta 中任意一个全球单头，也没有挑选一条物理支撑根。

## 8. 四个真正 Veronese 条件和全 simple 无穷远

在任一上述图，定义
$$
v_C^*=K^{-1}\operatorname{coef}_{0..5}Y_C^*,\qquad
\lambda_C=(v_C^*)_5,\qquad y_*=(v_C^*)_4/\lambda_C .
\tag{28}
$$
先解释 lambdaC 的原付款顺序。
原实际第二列满足
vC=t vhom(y,1)/d(y)，故其第五坐标 t/d(y) 是原单位。
由(17)–(25)，
$$
v_C-v_C^*=K^{-1}\operatorname{coef}(Y_C-Y_C^*)
$$
已有原 P/N3 和低恢复乘子。
因此若 1-e5(vC)5=eps5 是其真实旧见证，则
$$
1-e_5\lambda_C=\epsilon_5+e_5\{(v_C)_5-\lambda_C\}.
\tag{29}
$$
只有用此父式之后才使用(28)的逆，不预设某个 K 逆列单头可逆。

保留四个完整多项式条件
$$
\boxed{
H_j=(v_C^*)_j\,\lambda_C^{\,4-j}
-((v_C^*)_4)^{\,5-j},\qquad j=0,1,2,3.}
\tag{30}
$$
它们不只是原点集的充分必要条件。字面向量误差为
$$
v_C^*-\lambda_Cv_{\rm hom}(y_*,1)
=\sum_{j=0}^3\frac{H_j}{\lambda_C^{\,4-j}}E_j .
\tag{31}
$$
第4、第5坐标自动一致；因此全部六坐标的 ordinary 反向完整。

这里 y*=0 仍表示原 C 无穷远。
A 对应倒数坐标的无穷远，已经由原 A-C 分离支撑排除。
没有反 x、y* 或 vC4*，所以这两类 simple 无穷远没有丢失。

由 YC*(0)=t、K00=K01=K02=0、K03=-q0，(31)还给
$$
t=\lambda_C d(y_*)-\frac{q_0H_3}{\lambda_C},\qquad
1-\frac{\lambda_C}{t}d(y_*)=-\frac{q_0H_3}{\lambda_Ct}.
\tag{32}
$$
这就是 d(y*) 的实际普通逆费用。
由(31)(32)逐项得到
$$
v_C^*-\frac{t}{d(y_*)}v_{\rm hom}(y_*,1)
=\sum_{j=0}^3\frac{H_j}{\lambda_C^{\,4-j}}E_j
+\frac{q_0H_3}{\lambda_C d(y_*)}v_{\rm hom}(y_*,1).
\tag{33}
$$
若不想在呈示中另写 d(y*) 逆，可以一直保留(31)(32)的原逆变量及费用。

原 x-y 的单位也按同一顺序运输。
准确有
$$
y-y_*=\frac{(v_C)_4-(v_C^*)_4-y_*\{(v_C)_5-\lambda_C\}}{(v_C)_5}.
\tag{34}
$$
所以其恢复像 x-y* 使用旧支撑差见证和(34)，
不由“猜测两个点不同”或一个约化层判断付款。

## 9. 真实 BC 边和整个 Gram 的误差

置
$$
v_B=\frac{v_{\rm hom}(x,1)}{d(x)},\qquad
\boxed{R_\ell^*=G\ell-K(v_B,v_C^*).}
\tag{35}
$$
这保同一原 ell 和同一 K 的实际 BC 配对。
没有把 ell 设为单位，也没有用纯低参数 Gram 的一个解代替物理实现。

在原尺度图中保 sigma gamma²=G，实际五列写为
$$
\gamma E_0,\quad \gamma(E_1+\beta_gE_0),\quad
\gamma(E_2+\alpha_gE_1+\delta_gE_0),\quad
v_B/(\sigma\gamma),\quad v_C^*/(\sigma\gamma).
\tag{36}
$$
以 sigma K 配对，它们的前四活动自项、所有 A 低配对与原恢复逐项一致。
B 的自项由固定曲线自极字面为零。
C 的自项完整保为 K(vC*,vC*)/G，不能在未用(30)时提前删去。

具体地，令
$$
\epsilon_C=v_C^*-\lambda_Cv_{\rm hom}(y_*,1)
=\sum_{j=0}^3 H_jE_j/\lambda_C^{4-j}.
$$
固定自极直接给
$$
K(v_C^*,v_C^*)=
2\lambda_C K(v_{\rm hom}(y_*,1),\epsilon_C)+K(\epsilon_C,\epsilon_C).
\tag{37}
$$
因此其每项有显示 H_j 父标签，包含全部二次交项。

原低模型的五行是
$$
T_0=(0;1;t),\quad
T_1=(q\epsilon^2;w;r),\quad
T_2=(q\epsilon+s\epsilon^2;h;j),
$$
$$
T_B=(1+w\epsilon+h\epsilon^2;0;\ell),\qquad
T_C=(t+r\epsilon+j\epsilon^2;\ell;0),
\tag{38}
$$
其中
$$
q=q_*\delta/\kappa,\quad w=\beta\delta,\quad
r=(1+t\beta)\delta,\quad
h=H_B/\kappa,\quad j=H_C/\kappa,\quad s=S_A/\kappa^2.
$$
从(23)的 phi(z5)=H，二阶系数 e2=0，故(12)给
$$
R_C^*=\frac{\delta E_\Sigma}{Dq_*}.
$$
实际 A2-C 配对与(38)的差准确为
$$
j_{\rm geom}-j=\delta R_C^*
=\frac{E_\Sigma}{\kappa q_*}.
\tag{39}
$$
原 P2 费用因此依然显式存在；并非假设真实 C 行自动实现。

用对称 Gram 位置顺序 A0,A1,A2,B,C，
令 Eij 为矩阵单元。真实(36)的 Gram 与(38)的完整差就是
$$
\boxed{
\Delta\mathcal G=
\frac{E_\Sigma}{\kappa q_*}(E_{2C}+E_{C2})
-\frac{R_\ell^*}{G}(E_{BC}+E_{CB})
+\frac{K(v_C^*,v_C^*)}{G}E_{CC}.}
\tag{40}
$$
在还未取原低恢复、N3 或 P0…5 商时，
再加4212 §8的 r_kappa、r_G、r_alpha、r_beta、r_delta、
原 Y_C-Y_C* 和实际定义差，按§11的固定差商返回。
(40)描述的是这些已列费用之后剩下的完整差，不是只核某个子块。
没有遗漏 C 自项或一个未付的活动边。

## 10. 三参数输入中保留的全部原行

为使输入可以原样形成而不借一个未显示的自由 Gram 公式，
以下给出完整代数定义。
对 X=(X0,X1,X2;XB;XC)，
$$
\tau X=aX_0+\kappa X_2+bX_B+cX_C,
$$
$$
\mathsf DX=aX_0T_0+
\kappa(X_0T_2+X_1T_1+X_2T_0)+bX_BT_B+cX_CT_C .
$$
乘法是原 R[epsilon]/epsilon³ 与两个 simple 因子的直积乘法。
置
$$
\boldsymbol d=\mathsf D1,\quad F_{\rm act}=\tau\boldsymbol d/2,
$$
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F_{\rm act}1)X^2)
-\tau X\,\tau(\boldsymbol dX)+F_{\rm act}(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
\boldsymbol e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\quad
\boldsymbol E=\boldsymbol e-2\mathsf D\boldsymbol d
-2\boldsymbol d^2+4F_{\rm act}\boldsymbol d .
\tag{41}
$$
F_act 与(1)(2)的 F 差必须保留旧恢复父式；
不能在改变 Gram 时把它固定。

在任一 A 分量和 theta 图，把(23)(28)形成的真实列写为
$$
\widehat Q_*(T)=
(Gk_0+G e_{1g}\epsilon+G e_{2g}\epsilon^2;\ Y;\ Y_C^*).
\tag{42}
$$
该图的全部规范参数是同一 m,t,x。
它必须同时满足以下完整来源：

1. 七个原低余式
   $P(T_B),P(T_C),N(T_B),N(T_C),\kappa E_2,E_B,E_C$；
2. 四个(30)及真实 BC 行(35)；
3. 全部 $[T^j]P(\widehat Q_*)$，$j=6,\ldots,15$；
4. 全部 $[T^j]N(\widehat Q_*)$，$j=4,\ldots,10$；
5. 全部原尺度定义、旧单位见证、支撑分离及原 essential/rank 条件的同一恢复像。

这七个低行仍逐个保留，不以它们某一个加权和替代。
其中 kappaE2、EB、EC 正是三条尚余活动 mean；
原 E0/E1 沿六低源有完整普通恢复，未遗失一个 mean。
kappa 的旧单位使 kappaE2 与原 E2 普通等价，而非把 kappa 任置为1。

第4组的 N4 可用4212(18)(19)(35)的实际低次 R(x) 行替换，
其全部 P0…P3 和 Gram 费用已经有本篇返回；
不因此删除 N5,…,N10。
R(x) 的旧相对位置界不是本篇新结论，也不代替上面各行。

为明确为什么剩余的低 P/N 均能反向返回，
记真实曲线前三个系数为 W0,W1,W2。
T2 在(38)中指规范行；按(39)保其实际 C 分量差
r2C=E_Sigma/(kappa q*)。同一实际 germ 准确给
$$
W_0=T_0,\quad W_1=T_1-\beta_gT_0,\quad
W_2=T_2-\alpha_gT_1+(\alpha_g\beta_g-\delta_g)T_0+r_{2C}e_C,
\qquad r_{2C}=\frac{E_\Sigma}{\kappa q_*}.
\tag{43}
$$
若原 P1/P2、N1/N2 是沿 T0+zT1+z²T2 的完整系数，
则由齐次极化字面有
$$
p_0=P_0,\qquad p_1=P_1-3\beta_gP_0,
$$
$$
p_2=P_2-(\alpha_g+2\beta_g)P_1
+3(\alpha_g\beta_g-\delta_g+\beta_g^2)P_0
+r_{2C}DP(T_0)[e_C],
$$
$$
n_0=N_0,\qquad n_1=N_1-2\beta_gN_0,
$$
$$
n_2=N_2-(\alpha_g+\beta_g)N_1+
(2\alpha_g\beta_g-2\delta_g+\beta_g^2)N_0
+r_{2C}B_N(T_0,e_C).
\tag{44}
$$
N2 包含 N(T1)，P2 包含完整二阶极式，均没有删除。
两条 r2C 项均按(3)(39)接回原 P2 的完整费用，不以规范 T2 冒充实际曲线二阶列。
真实 N3 由(24)(25)及4212的完整费用返回；
P3/P4/P5 由(17)–(23)返回。
因此第1–5组确实保全部原 P16/N11 和五个活动 mean，
不是只保几个节点值或把剩余曲线高阶静默丢弃。

若原 P/N 仍使用齐次二元多项式，(42)的全部相应系数就是同一
Sym15/Sym10 坐标运输。最高次项仍保，包含曲线参数无穷远；
simple 支撑无穷远则已经由 x=0 或 y*=0 包含。

## 11. 所有实际原费用的逐项父构造

本节固定 ordinary 回返顺序，避免把上述字面规范式冒作原单位证书。

先用3059/4202的原六低源，随后原 N2、P2、P0 的
F、D、b/c 恢复；保其七个未解余行。
再按4212 §8的实际两操作数差依次恢复
kappa、G、beta_g、alpha_g、delta_g 及 C 行和 BC 边。
随后使用(24)(25)恢复 delta，最后才作(17)–(23)的第二列恢复。
每一步父标签始终是此前实际原源，不是一个新定义为零的符号。

对多项式 R(x1,…,xn)，固定顺序的有限差明确为
$$
R(x)-R(x^*)=\sum_i(x_i-x_i^*)\mathfrak D_iR,
$$
$$
\mathfrak D_iR=
\sum_{\mu}r_\mu
\left(\prod_{j<i}x_j^{*\mu_j}\right)
\left(\sum_{h=0}^{\mu_i-1}x_i^{\mu_i-1-h}x_i^{*h}\right)
\left(\prod_{j>i}x_j^{\mu_j}\right).
\tag{45}
$$
乘积的两个操作数、幂和逆均据此或字面
u^-1-v^-1=-(u-v)/(uv) 返回。
若旧见证为 1-eu u=epsu，则
$$
1-e_uu_*=\epsilon_u+e_u(u-u_*).
\tag{46}
$$
这同时适用于 delta*、lambdaC、d(y*)、恢复后的支撑差及所有原物理尺度。
本篇没有在裸三参数环中先倒一个未知恢复头再回头宣称它可逆。

(30)的前向父式也完全有限：
原 vC 满足同一 Veronese 多项式，
将 Hj(vC*)-Hj(vC) 用(45)展开，
其中 vC*-vC 已由(17)–(25)逐系数给出。
其反向正是(31)–(33)，保全部 nil。

为把(40)带回完整 N，令实际列差 EQ=Qraw-Q*、Gram差 EG=Graw-G*。
在固定 trace 下准确有
$$
\begin{aligned}
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G_*}(Q_*)
={}&N_{E_G}(Q_*)+
B_{G_{\rm raw}}(Q_*,E_Q)+N_{G_{\rm raw}}(E_Q).
\end{aligned}
\tag{47}
$$
这里 BN 是未除二极化，BN(X,X)=2N(X)。
N 对整个 Gram 线性，包括 D、bold d 和 F 的相应变化；
没有在 EG 中固定它们。
trace 权的变化再按(45)接原 a,b,c,kappa 费用。

对 P 则完整使用
$$
P(X+E)-P(X)=DP(X)[E]+\frac12D^2P(X)[E,E]+P(E).
\tag{48}
$$
这保最高三次交项；(8)只是在所声明的 T6 截断范围内省去阶数更高项。
第10节的 P6,…,P15 仍用(41)完整计算。

mean 的全部差同样可直接写出。
记 deltaTi 为五行差，deltaD为(41)的实际算子差，
delta bold d=deltaD1、deltaF=tau(delta bold d)/2。
固定 trace 时
$$
\begin{aligned}
\delta\boldsymbol e={}&
a(2T_0\delta T_0+\delta T_0^2)\\
&+2\kappa(T_0\delta T_2+T_2\delta T_0+\delta T_0\delta T_2)\\
&+\kappa(2T_1\delta T_1+\delta T_1^2)
+b(2T_B\delta T_B+\delta T_B^2)
+c(2T_C\delta T_C+\delta T_C^2),
\end{aligned}
$$
$$
\begin{aligned}
E_{\rm raw}-E_*={}&\delta\boldsymbol e
-2(\mathsf D\delta\boldsymbol d+\delta\mathsf D\,\boldsymbol d
+\delta\mathsf D\,\delta\boldsymbol d)\\
&-4\boldsymbol d\,\delta\boldsymbol d-2(\delta\boldsymbol d)^2
+4F\delta\boldsymbol d+4\delta F\,\boldsymbol d
+4\delta F\,\delta\boldsymbol d .
\end{aligned}
\tag{49}
$$
所有乘法都在原长度三代数中进行，A 的双重交项完整保留。
再变 trace 用(45)。deltaTi 已由(40)及前面实际列/Gram差给出，
所以(49)实际返回三个剩余 mean 的全部父乘子。

需要从一个旧单位的正乘源回原时，保其真实见证：
若 1-eu u=epsu，则 X=eu(uX)+epsu X；
多次正乘用 1-(eu u)^r=epsu sum_{j=0}^{r-1}(eu u)^j。
这适用于 kappaE2、P/N 原尺度及所有坐标清分母。
没有把规范零余式代替原逆元的父证书。

## 12. 全覆盖和后续范围

两个真实 A 分量使用原差8的 CRT。
例如 e+=(A+6)/8，e-=1-e+，其幂等误差均有
(A-2)(A+6) 的字面倍数；多项式差商和旧单位逆差可将两支各式回原。
没有只选 A=2 或 A=-6 的一支。

每一 A 分量上的 thetaB/thetaC 两图使用(24)的普通单位组合。
如后续需清两个图的有限分母幂，
展开 [t(thetaC-thetaB)]^(r+s-1)，
每项必含 thetaB^r 或 thetaC^s，即给完整普通拼合。
本文只给两图的双向呈示，不预先选择某个单头全球可逆。

在两图重叠处，恢复列均是同一个原实际第二列的像；
(21)(22)的有限差保证唯一性，交换(27)保持原所有尺度及 K。
因此三个参数的行呈示不遗漏不同分量、无穷远支撑或幂零厚度。

实际幅度仍保 G=sigma gamma² 及原 lambda/u 规范的逆运输。
第10节的全部行、旧支持及 essential 条件才是完整输入；
不能只取四个 Hj、只取 R(x) 或只取七个纯权值而称其物理方案已完成。
本篇没有新的 FIRST，也没有重新执行任何已登记 gcd、成员目标或冻结尾。

## 13. 形成与核验范围

本稿所有数学为纯手推。
stable 独立核了(11)(12)的显示 P5 截断、c4/c5 与 RC 费用，
仅该显示范围；未据此扩大为本篇全文或4212全部原来源已复审。
geometry 此前独立核的是(19)–(23)的通用有限反演逻辑，
以及旧单位第五坐标后的四个 Veronese 双向逻辑；
实际 P/位置来源与其全部费用由本篇完整列出。
以随后实际全文审读记录为准，局部核不是新增执行或发布门。
