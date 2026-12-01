# R150：整 Xi 面两条 second-Gram 共同零面的真实曲率系数单位与有序两点十二次环境

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手证明、静态有限定义；数学程序、import、AST、pilot、FIRST 均为0。

## 1. 完整原范围与新增结论

仍在原 general-trace、rank H5、真实3A+B+C的理想I上，
$$
\delta=r_{\rm raw}-(v/u)w,\qquad
\mathcal D=\kappa\delta^2,\qquad
J_X=I+(\mathcal D,\Xi).
\tag{1}
$$
全P16/N11、五mean、原固定K、全部幅度和germ定义均保留。
不将delta平方零换成delta零，不迁p0的特殊A或任何p0单位。

准确前置：

- 4224，221bc7ba591aa206e6add3cd81f4ec57f793e388：
  整Dcal0的m/p及完整odd恢复。
- 4249，8bab52aa353788764ecad3a6fbb4451ecb689af5：
  真四框、裸曲率k、实际G及全部dual尺度。
- 4259，079fd68f75fce0005bfe84f8b0aaee74b3b02d86：
  整Dcal0的V普通逆。
- 4266，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f：
  七pure及六profile的全部普通费用。
- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9：
  两条second-Gram、真实四次曲率、十五Gram及原尺度。
- 4277，4b938783c4c3949054694832abeaa869ab822f9d：
  双simple偏导覆盖、唯一primitive列及真实P6/N8剩余行。
- 原固定K，303ee02c675847995792a0c174d2312b88bd181c。

4278的mathsf r四次覆盖与本篇不同：
本篇在两个second-Gram权头同时为零的完整原面上，
用一条真实曲率四次的两个最低系数给普通单位证书，
再由原两点差支付第二点的三次短除。
同一个Artin底块上的有序两点及kappa_sharp必要环境长度至多12。
不另乘4278的四次因子，因为本篇的kappa直接由实际BC恢复。

去重范围：已读4249、4266、4269、4273全文存稿，
4269仅给真实四次曲率及其投影，未登记以下两最低系数的单位证书。
定向仓库检索未找到本篇显示的A²+8与固定816恒等式；
检索所返索引快照为7ce820f358a5abe88c3efcac42fd12e375ed921d，
不将此有限检索称为穷尽性不存在证明。

## 2. 原归一、两个权头和所有实际费用

沿4266/4269先保实际归一量
$$
U=u/m,\quad W=v/m,\quad \pi=UW,\quad
Z=\kappa p/m,\quad \omega=V/m^2,\qquad
\kappa_\sharp=\kappa\lambda^2,\quad
\delta_\sharp=\delta/(m\lambda).
$$
U、W、pi、Z、omega及kappa_sharp均有同一原图上的付款。
h*、j*、S*、l*是4266的恢复值；准确实际差是
$$
\begin{aligned}
h_{\rm act}&=\kappa h_G/m=h_*+\varepsilon_h,\\
j_{\rm act}&=\kappa j_G/m=j_*+\varepsilon_j,\\
S_{\rm act}&=\kappa^2s_A/m=S_*+\varepsilon_S,\\
l_{\rm act}&=\ell/m=l_*+\varepsilon_l .
\end{aligned}
\tag{2}
$$
四个epsilon仍是4266(18)(19)与全部odd费用的原标签，
不是新加的自由误差符号。

定义两个纯权头
$$
\boxed{
M_B=\frac{US_*}{2Z}-h_*,\qquad
M_C=\frac{WS_*}{2Z}-j_* .}
\tag{3}
$$
本篇的完整条件面是
$$
J_M=J_X+(M_B,M_C).
\tag{4}
$$
没有付M_B、M_C任一个单头的全图逆，
也没有声称它们的共同理想等于1。

原两个simple位置沿A的倒数图写为
$$
v_x=v_{\rm hom}(x,1),\quad v_y=v_{\rm hom}(y,1).
$$
x=0、y=0均保留，分别允许原simple点在无穷远。
A有限及
$$
k=A^2(A-2)(A+6)
$$
单位只由原p付款；不限制A为p0的两个值。
原u/v/ell及支撑差支付
$$
d_x=K_A(E_0,v_x),\quad d_y=K_A(E_0,v_y),\quad
k_{BC}=K_A(v_x,v_y),\quad x-y .
\tag{5}
$$

记
$$
\rho_A(X)=e_A(X)/d_A(X),\qquad
\mathcal J_A(X)=\frac{f_A(X)}{d_A(X)}
-\frac{h_A}{2k}
-\frac14\left(\rho_A(X)-\frac{j_A}{k}\right)^2 .
\tag{6}
$$
dA、eA、fA分别是真K与E0、E1、E2的配对多项式。
4269的完整原完成平方给
$$
\frac{h_G}{u}-\frac{s_A}{2p}
=\lambda^2\mathcal J_A(x)
+\frac14\left(\frac wu-\frac{q_{\rm raw}}p\right)^2,
$$
$$
\frac{j_G}{v}-\frac{s_A}{2p}
=\lambda^2\mathcal J_A(y)
+\frac14\left(\frac {r_{\rm raw}}v-\frac{q_{\rm raw}}p\right)^2 .
\tag{7}
$$

令mathsf r=kappa_sharp^-1，并按4269定义
$$
D_B=\beta_o-q_o/Z,\qquad
D_C=\beta_o+1/W-q_o/Z .
$$
为把一次odd费用明确保留，置
$$
e_B=\frac1\lambda\left(\frac wu-\frac{q_{\rm raw}}p\right)
-\delta_\sharp D_B,\qquad
e_C=\frac1\lambda\left(\frac {r_{\rm raw}}v-\frac{q_{\rm raw}}p\right)
-\delta_\sharp D_C .
\tag{8}
$$
它们由4269(26)(27)的原P1/N1恢复及profile有限差逐项返回J_X。
特别原R_k在w/u-q/p中相消，R_eta、profile差及其与delta的乘积仍保留。
(8)不把一个裸delta一次项当作J_X源。

将(2)(7)(8)合并，得到完整未约化身份
$$
\boxed{\begin{aligned}
\mathcal J_A(x)={}&-\frac{\mathsf r}{U}M_B
-\frac{\mathsf r}{U}\left(\frac{U\varepsilon_S}{2Z}-\varepsilon_h\right)
-\frac{\delta_\sharp^2}4D_B^2
-\frac{e_B}4(2\delta_\sharp D_B+e_B),\\
\mathcal J_A(y)={}&-\frac{\mathsf r}{W}M_C
-\frac{\mathsf r}{W}\left(\frac{W\varepsilon_S}{2Z}-\varepsilon_j\right)
-\frac{\delta_\sharp^2}4D_C^2
-\frac{e_C}4(2\delta_\sharp D_C+e_C).
\end{aligned}}
\tag{9}
$$
这里
delta_sharp²=mathcalD/(kappa m²lambda²)，只有旧单位分母。
若Gram独立呈示，先在实际K定义环使用(7)，
再用4269§3/§8的逐个Gram定义差及有限乘积差返回；
没有另加一个未绑定ordinaryError。

因此在完整J_M上，两个真实曲率值都是ordinary源。
反方向，(9)也精确返回M_B/M_C，因为U/W/mathsf r均为旧单位。

## 3. 真四次与两个最低系数

令E_j=[T^j]v(A+T)，所以K_A是同一个原K的同步平移。
原固定矩阵为
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad \det K=-25600 .
\tag{10}
$$
本篇不更换自由Gram，也不只在某个素数点上观察系数。

为缩短式子，写
$$
t=A+1,\quad
k=t^4-18t^2+32t-15,\quad
j=-2t^3+18t-16,\quad
h=66-12t^2 .
$$
它们分别是K_A02、K_A12、K_A22。
前三裸列的真实Gram及旧逆为
$$
B_A=\begin{pmatrix}0&0&k\\0&-2k&j\\k&j&h\end{pmatrix},
$$
$$
B_A^{-1}=
\begin{pmatrix}
-h/k^2-j^2/(2k^3)&j/(2k^2)&1/k\\
j/(2k^2)&-1/(2k)&0\\
1/k&0&0
\end{pmatrix}.
\tag{11}
$$
只用旧k逆定义其正交投影P_A，令n_i=(1-P_A)E_i、i=3,4,5。
因为vhom(X,1)的前部在E0/E1/E2内，
其正交补正是X²n3+Xn4+n5。
曲线自极给
$$
\boxed{
Q_A(X):=d_A(X)^2\mathcal J_A(X)
=-\frac k2K_A(X^2n_3+Xn_4+n_5,\
             X^2n_3+Xn_4+n_5).}
\tag{12}
$$
Q_A真正至多四次。
这里的QA是本篇曲率分子，不与旧双极核的同名字母混用。
其完全显式的原K定义也可写为
$$
\begin{aligned}
d_A(X)&=kX^3-jX^2+5X-t,\\
e_A(X)&=-2kX^4+jX^3+(6t^2-38)X^2+5tX-1,\\
f_A(X)&=kX^5+jX^4+hX^3-4tX^2+5X,
\end{aligned}
$$
$$
Q_A=f_Ad_A-\left(\frac h{2k}+\frac{j^2}{4k^2}\right)d_A^2
+\frac j{2k}e_Ad_A-\frac{e_A^2}{4}.
\tag{12a}
$$
(12)给出(12a)中八至五次系数消去的同一K来源；
没有将四次性作为某个特殊A值的数值现象。

从(10)的同步平移直接得到
$$
K_A((E_0,E_1,E_2),E_5)=(-t,-1,0)^{\mathsf T},
$$
$$
K_A((E_0,E_1,E_2),E_4)=(5,5t,5)^{\mathsf T},
\qquad K_A(E_4,E_5)=K_A(E_5,E_5)=0 .
\tag{13}
$$
这些等式对整个A成立。
令
$$
C_K=2kh+j^2,
$$
$$
F_K=t^2C_K-2kjt+k^2,\qquad
G_K=tC_K-kj(1+t^2)-k^2t .
\tag{14}
$$
用(11)(13)完整相乘得
$$
K_A(n_5,n_5)=\frac{F_K}{2k^3},\qquad
K_A(n_4,n_5)=-\frac{5G_K}{2k^3}.
$$
所以两个确切系数为
$$
\boxed{
[X^0]Q_A=-\frac{F_K}{4k^2},\qquad
[X^1]Q_A=\frac{5G_K}{2k^2}.}
\tag{15}
$$
本篇会支付的是这两个系数的共同理想，
不是任一个系数的单独逆。

## 4. 两最低系数的完整普通单位证书

下面F_K/G_K只是(14)的两个辅助系数分子，
与实际mean F或物理幅度G无关。
为避免任何新单头逆，置
$$
v_0=1-t^2,\qquad
R_K=jt(1-t^2)-k(1+t^2),\qquad
B_K=h v_0^2+2kt^2 .
$$
直接逐项乘法给
$$
\boxed{
tG_K-F_K=kR_K,\qquad
R_K=A^3\{(A+2)^3-16\},}
\tag{16}
$$
$$
\boxed{
B_K=-10R_K+24A^2(A^2+8).}
\tag{17}
$$
其中
$$
\begin{aligned}
R_K&=t^6-3t^4-16t^3+51t^2-48t+15,\\
B_K&=-10t^6+54t^4+64t^3-174t^2+66 .
\end{aligned}
$$
这两条展开也固定了(16)(17)的全部系数，
没有使用求根或计算机因式分解。

再用
$$
F_K=(jt-k)^2+2kht^2,\qquad
R_K=v_0(jt-k)-2kt^2
$$
得到
$$
\boxed{
v_0^2F_K-R_K(R_K+4kt^2)=2kt^2B_K.}
\tag{18}
$$
结合(17)，令
$$
H_K=A^2+8,\qquad
S_K=v_0^2F_K+R_K(16kt^2-R_K),
$$
则
$$
S_K=48kt^2A^2H_K .
\tag{19}
$$

此时仍不反t。
设
$$
L_K=t(2kh+j^2)-2kj,\qquad e_t=-L_K/k^2 .
$$
由F_K=k²+tL_K，有
$$
1-e_t t=F_K/k^2,\qquad
1-e_t^2t^2=F_K(2k^2-F_K)/k^4 .
\tag{20}
$$
因而完整字面返回为
$$
\boxed{
H_K=\frac{e_t^2S_K}{48kA^2}
+\frac{F_K(2k^2-F_K)}{k^4}H_K.}
\tag{21}
$$
分母只有旧k、A和非零有理常数。
A逆由原k=A²(A-2)(A+6)的单位给出，
例如A^-1=A(A-2)(A+6)/k；不增加一个新头。

为了把(21)写成严格两生成元的系数证书，定义
$$
\begin{aligned}
A_F&=\frac{e_t^2v_0^2}{48kA^2}
 +\frac{(2k^2-F_K)H_K}{k^4},\\
A_R&=\frac{e_t^2(16kt^2-R_K)}{48kA^2},\\
L_H&=A^2+20A+88 .
\end{aligned}
$$
于是H_K=A_F F_K+A_R R_K。
另一方面，有限多项式恒等式为
$$
\boxed{
L_HH_K-(A+14)\{(A+2)^3-16\}=816.}
\tag{22}
$$
令
$$
u_F=\frac{L_HA_F}{816}
-\frac{L_HA_R-(A+14)/A^3}{816k},\qquad
u_G=\frac{t\{L_HA_R-(A+14)/A^3\}}{816k}.
$$
由(16)(21)(22)，得到不含任何未知逆的完整普通式
$$
\boxed{u_FF_K+u_GG_K=1.}
\tag{23}
$$
将(15)代入，就是
$$
\boxed{
(-4k^2u_F)[X^0]Q_A+
\left(\frac{2k^2}{5}u_G\right)[X^1]Q_A=1.}
\tag{24}
$$
本节全部表达在Q[A,k^-1]中逐字定义。
式(20)仅用来制造普通乘子，不把t提升成整个原图的已付单头。
(24)也不支付QA的常数项或一次项中的任何一个单头。

如果原k逆仍以见证而非字面局部化表示，
把每次有限正幂逆按
$$
1-(k e_k)^N=(1-k e_k)\sum_{i=0}^{N-1}(k e_k)^i
\tag{25}
$$
及原A像的同式返回即可。
(16)–(24)是有限公式，所需正幂逐项由这些公式固定；
没有未知饱和指数或无限局部化推理。

## 5. 同一五头覆盖、两点先四次再三次

由(9)(12)，在完整J_M中保
$$
Q_A(x),\qquad Q_A(y)
\tag{26}
$$
作为真实ordinary源。
x/y的原dx/dy单位只用于从J_A返回QA及其反向，
不能把裸QA的任意一个系数当成单位。

取固定j=0,1,2,3,4和H_j=Q_A(j)。
五点Lagrange多项式
$$
L_j(X)=\prod_{\substack{0\le i\le4\\i\ne j}}\frac{X-i}{j-i}
$$
只有固定有理数分母。
因为QA次数至多4，
QA(X)=sum H_j L_j(X)。
由(24)得完整头理想
$$
\boxed{
1=\sum_{j=0}^4
\left\{-4k^2u_F L_j(0)+\frac{2k^2u_G}{5}L_j'(0)\right\}H_j.}
\tag{27}
$$
这里同一个头H_j将同时用于两个实际点；
不为两个点各选不同头再乘计数。

在H=Q_A(j)单位图，令
$$
\Delta_jQ_A(X)=\frac{Q_A(X)-Q_A(j)}{X-j}.
$$
这是固定差商多项式，具有完整未取商式
$$
(x-j)\frac{-\Delta_jQ_A(x)}H=1-\frac{Q_A(x)}H,
\qquad
(y-j)\frac{-\Delta_jQ_A(y)}H=1-\frac{Q_A(y)}H.
\tag{28}
$$
因此同一原(26)支付x-j、y-j的实际逆，
而不是额外删去一个未处理的位置支撑。

置
$$
X=\frac1{x-j},\qquad Y=\frac1{y-j},\qquad
F_j(T)=\frac{T^4Q_A(j+T^{-1})}{H}.
\tag{29}
$$
F_j的四次首系数字面为1，即使QA降次亦然。
先建立自由四次环境R[X]/F_j(X)，
此处R是包含同一A、原纯权及有序U的底环，并已反本图H。

原x-y是旧单位，且字面
$$
Y-X=(x-y)XY.
\tag{30}
$$
保X/Y原逆后，Y-X也有显示的旧支持逆。
令
$$
D_j(X,Y)=\frac{F_j(Y)-F_j(X)}{Y-X}.
$$
若F_j(T)=T4+a3 T3+a2 T2+a1 T+a0，则
$$
\boxed{
D_j(X,Y)=Y^3+(X+a_3)Y^2
+(X^2+a_3X+a_2)Y
+(X^3+a_3X^2+a_2X+a_1).}
\tag{31}
$$
所以再添D_j=0是首一三次。
这里没有反F_j判别式或任何新首项。

普通双向身份是
$$
\boxed{
F_j(Y)=F_j(X)+(Y-X)D_j(X,Y),}
\tag{32}
$$
$$
F_j(X)=X^4Q_A(x)/H,\qquad F_j(Y)=Y^4Q_A(y)/H .
\tag{33}
$$
从两原值到D_j只用(30)的实际支撑逆；
反方向按(32)(33)直接给两原值。
两重根附近的nil仍完整保留，
只是按原x-y单位保原来的有序不同点条件。

必须先取
$$
\boxed{R[X,Y]/(F_j(X),D_j(X,Y)),}
\tag{34}
$$
这是自由秩12；
之后才作X、Y、Y-X、dx、dy、kBC和其它原支持的局部化，
并加入剩余全部原P/N/mean方程。
当QA为常数或低次时，(29)仍先给首一四次，
相应不可能的支撑会在后面的原局部化中成为零因子块；
本文不提前删掉任何降头分量。

## 6. kappa、odd和真实五列均由同一两点恢复

原BC配对及两条零邻值给准确
$$
\boxed{
\kappa_\sharp^{\rm act}
=\frac{Z l_{\rm act}d_xd_y}{\pi k k_{BC}}.}
\tag{35}
$$
定义恢复值
$$
c_l=\frac{Z d_xd_y}{\pi k k_{BC}},\qquad
\kappa_* =c_l l_*,\qquad
s_{\rm ph,*}=\kappa_*k/Z
=\frac{l_*d_xd_y}{\pi k_{BC}}.
$$
则在保实际Z的阶段
$$
\boxed{\kappa_\sharp^{\rm act}-\kappa_*=c_l\varepsilon_l.}
\tag{36}
$$
Z、l*、dx、dy、pi、k、kBC都是原单位或已付恢复像，
所以kappa*的逆有同一实际父证书。
若1-e_kappa kappa_actual=epsilon_kappa，则
$$
1-e_\kappa\kappa_*=\epsilon_\kappa+e_\kappa c_l\varepsilon_l.
$$
其逆差也完整为
$$
(\kappa_\sharp^{\rm act})^{-1}-\kappa_*^{-1}
=-\frac{c_l\varepsilon_l}{\kappa_\sharp^{\rm act}\kappa_*}.
\tag{37}
$$
因此本篇不在(34)之后再添加一个新的四次kappa代数。

完整first-Gram给
$$
\delta_{\sharp,*}=W\{\rho_A(y)-\rho_A(x)\}.
\tag{38}
$$
它与原delta_sharp之差就是两条实际first-Gram和归一的定义差，
没有令这个一次量为零。
原delta平方及一次Psi_o delta在后续余方程中继续保留。
所以本篇也不为delta额外乘一个自由二次因子。

沿4269用同一点的恢复值定义
$$
a_B=s_{\rm ph,*}U/d_x,\quad
a_C=s_{\rm ph,*}W/d_y,
$$
$$
\beta_g=\beta_o\delta_{\sharp,*}-\rho_A(x),\quad
\alpha_g=\frac12\left(\beta_g+\frac jk-\frac{q_o\delta_{\sharp,*}}Z\right),
$$
$$
d_g=\frac{S_*}{2Z\kappa_*}-\frac h{2k}
-\alpha_g\frac jk+\alpha_g^2 .
\tag{39}
$$
真实五列仍是
$$
V=\left[
E_0,\ E_1+\beta_gE_0,\ E_2+\alpha_gE_1+d_gE_0,\
a_Bv_x,\ a_Cv_y
\right],\quad
G_{\rm pr}^*=\frac{V^{\mathsf T}K_AV}{s_{\rm ph,*}}.
\tag{40}
$$
它们不是自由Gram或自由germ。

直接逐项配对，除(2,B)/(2,C)两项外，
其余全部十五Gram与同一目标值字面相合。
两个完整余项是
$$
\boxed{\begin{aligned}
e_h&=U\mathcal J_A(x)+\kappa_*^{-1}M_B
 +\frac U4\delta_{\sharp,*}^2D_B^2,\\
e_j&=W\mathcal J_A(y)+\kappa_*^{-1}M_C
 +\frac W4\delta_{\sharp,*}^2D_C^2 .
\end{aligned}}
\tag{41}
$$
因此在J_M及(26)上，它们的费用只按显示的原平方源返回；
没有遗漏once-delta交项，因为一次first-Gram已在(38)(39)中准确满足。
原向恢复像的差另外保(2)(8)(36)的全部父源。

原D、d、F必须随同一Gram变动。
特别对(41)的两对条目，
$$
\Delta D=\Delta G H_{\tau,\sharp},\quad
\Delta\mathbf d=\Delta D\,1,\quad
\Delta F=\tau_\sharp(\Delta\mathbf d)/2,
$$
$$
\Delta B=\kappa_* e_h,\quad
\Delta C=\kappa_* e_j,\quad
\Delta F=\kappa_*(be_h+ce_j),\quad
\kappa_*\Delta d_2=\Delta B\,b+\Delta C\,c .
\tag{42}
$$
其余profile费用则按同一完整有限差逐项合并。
不能构造(40)后仍把实际F或D2冻结为先前星值。

原physical尺度仍由4269完整运输。
保原m、gamma、kappa为外部旧单位及全部
$$
\lambda^2-\kappa_*/\kappa=0,\qquad
G=s_{\rm ph,*}\gamma^2/m,\quad
\Gamma_B=\gamma a_B,\quad\Gamma_C=\gamma a_C .
\tag{43}
$$
lambda两个共轭完整保留；这是物理尺度的旧自由二次，
不计作(34)两点/kappa核心内部新次数。
原G、PN及mean按同一J_lambda和m的完整倍率返回。

## 7. 全高P/N及nil的普通回填

本篇没有消掉任何尚未满足的原高条件。
在(34)(38)–(43)的实际列上，必须继续保：

1. Pmoment、Cpure、七pure及原六profile定义；
2. 原delta平方和Psi_o delta一次；
3. 同一primitive列的全P16/N11及全部五mean；
4. 全十五Gram、全部原幅度和支撑定义。

P6/N8的4277剩余行也只是这组完整高源的一项，
不能以它替代其它系数。
若使用4277的单列恢复，则须完整回其五步父费用；
本篇的十二次构造本身不需要倒hB或hC任何一个偏导头。

保持实际trace时，完整变化式为
$$
\begin{aligned}
P(X+\Delta X)-P(X)
&=DP(X)\Delta X+\tfrac12D^2P(X)[\Delta X,\Delta X]+P(\Delta X),\\
N_{D+\Delta D}(X+\Delta X)-N_D(X)
&=B_{N,D}(X,\Delta X)+N_D(\Delta X)+N_{\Delta D}(X+\Delta X).
\end{aligned}
\tag{44}
$$
mean同时保DeltaD Delta d、Delta d²和DeltaF Delta d；
若trace改变，再逐项展开实际trace乘积。
因此(41)(42)不只是取点后相等的必要检查。

仍先保实际Z。
最后施Zsharp=1-[2(sigma-2)+2(3-sigma)omega]/pi时，
DeltaZ的精确父源是2P0/(pi m³)。
例如U不变的一步变化中，
$$
\Delta M_B=
\frac U2\left\{\frac{\Delta S}{Z}
-\frac{(S+\Delta S)\Delta Z}{Z(Z+\Delta Z)}\right\}
-\Delta h .
\tag{45}
$$
M_C同型。
先支付每个逆的恢复像，再使用
Delta(F^-1)=-DeltaF/[F(F+DeltaF)]及完整乘积差。
(36)也随DeltaZ增加对应项，不再说只含epsilon_l。
QA及其头(27)只依原A，故不会因这一profile阶段另生权分母。

平方源始终按
delta_sharp²=mathcalD/(m²kappa_sharp)回原；
所有一次delta保在(8)(38)和原odd行中。
没有先取delta=0后只用点集论证提升，
没有借约化性或Nakayama抹掉一个尚未付款的厚层。

## 8. 十二次界的准确条件范围

若包含原A、三纯权及有序U的底环R是Artin环，
先分解为其Artin局部分量。
由(27)，每个分量至少一个H_j是单位；
它只依该底块中的A，故同一个头适用于这一分量上所有有序两点。

先取(34)的自由秩12代数，再加全原余源及所有实际支持。
Artin商的长度不增；
支持局部化只保直和因子，也不增长度。
因此准确得到
$$
\boxed{
\operatorname{len}
(\text{有序两点、实际kappa与所恢复odd的必要核心})
\le12\,\operatorname{len}(R).}
\tag{46}
$$
不乘5个评价图，不额外乘4278的四次kappa，
也不额外乘一个delta二次。
原有序U若尚未纳入底环，则其原首一二次仍按原范围另保；
本篇不由此证明无序纯权环有限。

在正维底环上，只能说有上述完整首一4再首一3的环境，
随后保实际支持局部化；并有每个Artin/几何纤维的界。
不能把这些后置局部化自动称为整个底环上的有限模。

结论仅为完整J_M面上的真实有序两点有限环境与ordinary回返。
M_B/M_C的开图仍是其它待处理的真实相容，
本篇不支付它们任何一个全局单头，也不关闭整个Xi面。
没有新FIRST、矩阵运行或旧冻结尾续跑。
