# R150：整交差平方零 Xi 面的双 simple 偏导覆盖、唯一 primitive 列与剩余完整 P/N 相容

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手证明、静态有限定义；数学程序、import、AST、pilot、FIRST 均为0。

## 1. 原范围、已有结果与新的实际消元

仍在原 general-trace、rank H5、真实3A+B+C的完整理想 I 上，
记
$$
\delta=r-(v/u)w,\qquad \mathcal D=\kappa\delta^2,\qquad
J_X=I+(\mathcal D,\Xi).
\tag{1}
$$
原五条mean、P16/N11、实际K、幅度、支撑差和所有germ定义均保留。

准确前置是：

- 4224，221bc7ba591aa206e6add3cd81f4ec57f793e388：
  整Dcal0的m、p及odd恢复。
- 4249，8bab52aa353788764ecad3a6fbb4451ecb689af5：
  实际四框、裸曲率k及BN/mean尺度。
- 4259，079fd68f75fce0005bfe84f8b0aaee74b3b02d86：
  整Dcal0的V单位。
- 4262，0e8f4a10f27b28d2c22f8bcfbb205df8e3609dbd：
  Xi0的L5、primitive双函数恢复；本文不重报该两函数反演。
- 4266，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f：
  六profile、七pure与最后Z消元。
- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9：
  完整十五Gram、原三纯权与有序位置的全部高P/N输入。
- 4273，939fd4ff61f0dafacddb94c1a757b55d501b3409：
  真实P4/N6、P5/N7的三条tail系数恢复；保全部一次delta。

此前4218的“唯一第二列”只在p0图；
本篇的两个实际偏导头及同一Xi0上的原付款另行给出。
不迁p0的A=2/-6、chi、J或F-m单位。

本篇新增：以两个simple偏导的普通单位理想覆盖整J_X；
每一图用P1,...,P5唯一恢复另一整primitive五次列，
连同它的实际幅度、四Veronese条件、全部Gram及剩余高P/N普通返回。
这里将第二个位置参数换成原实际kappa lambda平方；
不宣称纯参数数目因此减少，也不预称有限或为空。

## 2. 原完整三次与两个真实头

原函数代数及迹仍为
$$
\mathscr A=R[\epsilon]/\epsilon^3\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1,
$$
$$
T_0=(p\epsilon^2;u;v),\quad
m=\kappa p+bu+cv,\quad z=\kappa p,\quad
V=m^2-(bu^2+cv^2)/2 .
$$
中央三次为
$$
P(X)=\tau X^3/2-3\tau X\,\tau X^2/2+(\tau X)^3.
$$
令
$$
U_P=u^2-2mu+2V,\qquad W_P=v^2-2mv+2V,
$$
$$
h_B=DP(T_0)e_B=\frac{3b}{2}U_P,\qquad
h_C=DP(T_0)e_C=\frac{3c}{2}W_P .
\tag{2}
$$
这两个头与原odd参数无关，(2)在未取delta商时就成立。

完整P0给
$$
buU_P+cvW_P=2P_0-2zV,
$$
所以
$$
\boxed{u h_B+v h_C=3P_0-3zV.}
\tag{3}
$$
若旧见证为1-e_zV zV=epsilon_zV，则有字面普通式
$$
\boxed{
1=e_{zV}P_0-\frac{e_{zV}}3(u h_B+v h_C)
+\epsilon_{zV}.}
\tag{4}
$$
z、V及其父误差仅来自同一整Dcal0。
因此hB/hC的两个开图覆盖整个J_X；没有付任一单头的全图逆。

以下先在hC图保hC逆。
第二图完整交换B/C、b/c、u/v和对应物理列。
原交差同时变为
$$
\delta'=w-(u/v)r=-(u/v)\delta,\qquad
\mathcal D'=(u/v)^2\mathcal D.
\tag{5}
$$
比例是旧单位，所以整个平方厚度与全部一次delta费用均运输。
不得只保一个较方便的图。

## 3. 保持四条真列时，P1至P5唯一恢复第五条

先在原实际定义环工作，不提前施六profile或Z消元。
沿4269令
$$
U=(U_0,U_1,U_2,U_B,U_C),\quad U^{\mathsf T}K_AU=G G_{\rm pr},
$$
$$
U_0=\gamma E_0,\quad
U_1=\gamma\lambda(E_1+\beta_gE_0),\quad
U_2=\gamma\lambda^2(E_2+\alpha_gE_1+d_gE_0).
$$
原primitive查询
$$
\mathscr Q(T)=\frac{\gamma}{G}U^{\mathsf T}K_Av(T),
\qquad v(T)=(1,T,\ldots,T^5)^{\mathsf T},
$$
有五个真正至多五次的坐标。
其中四条固定为
$$
A_0(T),\ A_1(T),\ A_2(T),\ B(T),
$$
它们仅使用前三条A列、UB、同一个K及实际G/gamma。
不以四个自由五次多项式替换它们。

常项准确为
$$
A_0(0)=A_1(0)=0,\quad A_2(0)=p,\quad B(0)=u.
$$
对一个待恢复多项式Y，置
$$
X(T,Y)=A_0(T)e_0+A_1(T)e_1+A_2(T)e_2+B(T)e_B+Ye_C.
\tag{6}
$$
实际第五条Cact(T)的常项是v，且
$$
P(X(0,v))=P_0,\qquad
\left.\frac{\partial P(X(T,Y))}{\partial Y}\right|_{T=0,Y=v}=h_C.
$$

以固定五步系数递推定义
$$
c_0=v,\qquad
c_j=-h_C^{-1}[T^j]\,
P\!\left(X\!\left(T,\sum_{i=0}^{j-1}c_iT^i\right)\right),
\quad 1\le j\le5,
$$
$$
\boxed{\mathscr C_*(T)=\sum_{j=0}^5c_jT^j.}
\tag{7}
$$
(7)是静态有限定义，没有运行递推。
第j步只补一个hC c_j T^j；
其它含c_j的项至少多一个T或多一个c_jT^j。
因此字面
$$
P(X(T,\mathscr C_*))=P_0+O(T^6).
\tag{8}
$$

令E_C=Cact-C*。
取完整有限差商
$$
M_C(T)=
DP(X(T,\mathscr C_*))e_C
+\frac{E_C}2D^2P(X(T,\mathscr C_*))[e_C,e_C]
+E_C^2P(e_C).
$$
完整三次差给
$$
P(X(T,C^{\rm act}))-P(X(T,\mathscr C_*))=M_C E_C .
\tag{9}
$$
有EC(0)=0、MC(0)=hC；在R[T]/T6中
$$
M_C^{-1}=h_C^{-1}\sum_{j=0}^5(1-M_C/h_C)^j .
$$
故前五行的精确两向返回是
$$
\boxed{
E_C=M_C^{-1}\sum_{j=1}^5P_j^{\rm prim}T^j\pmod{T^6},\qquad
\sum_{j=1}^5P_j^{\rm prim}T^j=M_CE_C\pmod{T^6}.}
\tag{10}
$$
P0仍单独保留。
这里Pprim是直参数原P，非乘了非恒定germ后的假五次多项式。

### 3.1 固定的头分母界

将其它旧单位视作底环单位，每个cj可写成
$$
c_j=N_j/h_C^{\,2j-1}\quad(1\le j\le5).
\tag{11}
$$
这是递推的手工归纳，不是运行后观测：
线性旧cj项的外系数至少有一个T；
二次项分母总幂至多2j-2，最后再除hC；
三次项的总幂更低。
j=1只用一个hC逆，所以归纳开始成立。

统一hC^9清C*的六个系数足够。
这不是把hC^9当成任何未知支持的饱和指数；
它只是已经明示的五步表达式的分母界。

## 4. 从真K恢复唯一simple点和实际幅度

定义
$$
z_*:=K_A^{-1}\operatorname{coef}_{0..5}\mathscr C_*(T),\qquad
s_*=(z_*)_5,\qquad y_*=(z_*)_4/s_* .
\tag{12}
$$
此处s*是列幅度，独立于4266的权profile S*。

实际原列给
$$
z_{\rm act}:=K_A^{-1}\operatorname{coef}C^{\rm act}
=\frac{\gamma\Gamma_C}{G}v_{\rm hom}(y,1),\qquad
s_{\rm act}=\frac{\gamma\Gamma_C}{G}.
$$
最后坐标sact是原单位。令Delta z=zact-z*，则
$$
\Delta z=K_A^{-1}\operatorname{coef}E_C.
$$
若1-e_s sact=epsilon_s，恢复像的付款是
$$
\boxed{1-e_s s_*=\epsilon_s+e_s(\Delta z)_5.}
\tag{13}
$$
所以s*不是在删除P1至P5的裸底环里免费倒置；
它的普通逆携(10)(13)的实际父源。

四条固定Veronese余行取
$$
\boxed{
H_j=s_*^{\,4-j}(z_*)_j-(z_*)_4^{\,5-j},
\qquad j=0,1,2,3.}
\tag{14}
$$
它们保y=0，也保任何中间系数的零头。
定义向量E_ver的前四坐标为H_j/s*^(4-j)，后两坐标为0，则字面
$$
\boxed{z_*=s_*v_{\rm hom}(y_*,1)+E_{\rm ver}.}
\tag{15}
$$
不用选择五次方根或其它代数嵌入。
(13)(15)给全部六坐标的普通两向返回。

由两个第4坐标，完整原位置差准确为
$$
\boxed{s_*(y-y_*)=(\Delta z)_4-y(\Delta z)_5.}
\tag{16}
$$
此式与(10)(13)一起保全部一次误差，不先取约化位置。

新实际C列定义为
$$
U_C^*=(G/\gamma)z_*,\qquad
\Gamma_C^*=(G/\gamma)s_* .
\tag{17}
$$
在保(14)后，它就是GammaC* vhom(y*,1)；
全幅度仍是原物理量的恢复像，没有重新归一它。

## 5. 高P/N的完整差与全部物理Gram

在保持同一实际D/trace时，令
$$
Q_*=(A_0,A_1,A_2;B,\mathscr C_*),\qquad Q^{\rm act}=Q_*+E_Ce_C .
$$
完整差为
$$
\begin{aligned}
P(Q^{\rm act})-P(Q_*)={}&E_CDP(Q_*)e_C\\
&+\frac{E_C^2}{2}D^2P(Q_*)[e_C,e_C]+E_C^3P(e_C),\\
N_D(Q^{\rm act})-N_D(Q_*)={}&E_CB_{N,D}(Q_*,e_C)+E_C^2N_D(e_C).
\end{aligned}
\tag{18}
$$
所有一次、二次、三次交项都保留。
Q*仍真正至多五次，故P(Q*)至多15次、N_D(Q*)至多10次。

由(8)(10)(18)，在保P0、原定义与hC图费用时，
原P16精确等价于
$$
P_0,\quad \operatorname{coef}_{1..5}E_C,\quad
[T^j]P(Q_*),\quad 6\le j\le15 .
\tag{19}
$$
本篇不删掉最后十个高P系数。
全N11保为N_D(Q*)的0至10系数，并以(18)接回原列。

把U_C替换为(17)会改变实际Gram和D；
不能把这一步误当成D不变的替列。
令DeltaU仅在C列非零，写
$$
\begin{aligned}
\Delta G_{\rm pr}
={}&G^{-1}\{(\Delta U)^{\mathsf T}K_AU
+U^{\mathsf T}K_A\Delta U+(\Delta U)^{\mathsf T}K_A\Delta U\},\\
\Delta D&=\Delta G_{\rm pr}H_\tau,\qquad
\Delta d=\Delta D\,1,\qquad \Delta F=\tau(\Delta d)/2 .
\end{aligned}
\tag{20}
$$
这里DeltaU=Unew-Uold，符号始终按这个定义；
其C列是 -(G/gamma)K_A^-1 coef E_C，不能与(18)中act-minus-star的正号混淆。
若G或trace也随最后profile变化，则再加其有限乘积差和逆差。

完整N变化为
$$
\begin{aligned}
N_{D+\Delta D}(Q+\Delta Q)-N_D(Q)
={}&B_{N,D}(Q,\Delta Q)+N_D(\Delta Q)\\
&+N_{\Delta D}(Q+\Delta Q).
\end{aligned}
\tag{21}
$$
DeltaD与DeltaQ的交项全在最后一项中。
mean按e-2Dd-2d²+4Fd完整变动，特别保
DeltaD Delta d、Delta d²与DeltaF Delta d。

完整十五个对称Gram目标全部保留。
在独立呈示环中，记
$$
R_G=U^{*{\mathsf T}}K_AU^*/G-G_{\rm tar}.
\tag{22}
$$
它的十五个上三角条目一起列作实际定义来源。
不能以四个Veronese式或某几个必要配对替代全部(22)。

若先保非曲线列U_C*，其自项也在(22)中；
施(15)后K的自极给该项的完整Hj倍数。
因此不会在未取(14)商时先把新C列自项免费写成零。

在其它旧单位均固定的底环上，
C*系数的hC极阶至多9。
由其显式次数，以下正清界足够：
四Hj不超过45，全部Gram不超过18；
重算D后的P/N/mean分别不超过27、36、36。
这些界仅用于所列多项式表达的正清；
旧逆像和(10)的完整普通回返仍按其实际有限式保留，
不把45称作未证明的全支持饱和指数。

## 6. 不含未知第二点的完整参数输入

本节明确用实际尺度换掉第二位置，而不是把该尺度任意设为1。
沿4269先保实际归一Z，最后才施Zsharp。
基础量为
$$
U^2-\sigma U+\pi=0,\qquad W=\sigma-U,\qquad
D_{\rm wt}=(U-W)^2,
$$
$$
q=1-Z,\quad S_2=2(1-\omega),\quad
n=\frac{\sigma q-S_2}{\pi},\quad a=1-n,\quad
E=nS_2-q^2,
$$
$$
c=\frac{(n\sigma-2q)U+2S_2-\sigma q}{D_{\rm wt}},\qquad b=n-c.
\tag{23}
$$
保整个首一U二次，不选某个根。
这里Dwt与Dcal及算子D不同。

六profile仍逐项定义为
$$
f_*=1-Z-\frac{\omega}{4Z},\qquad
X_*=2f_*-Z-\omega,\qquad Q=\sigma-2,
$$
$$
H_f=\frac{QX_*+2(f_*-Z)\omega}{\pi},\qquad
K_f=f_*+Z-H_f,\qquad
\mathcal A_{\rm wt}=\pi+2\sigma-\sigma^2-2\omega,
$$
$$
R_Q=2\{H_f+a\omega-(1+Z)(f_*-Z/2)\},\quad
R_A=6Z^2-2\omega K_f,
$$
$$
T_*=\frac{R_A+(Q+2\omega)R_Q}{\pi Z},\qquad
\mathcal C_*=\mathcal A_{\rm wt}R_Q-Q R_A,
$$
$$
S_3=\sigma S_2-\pi q,\quad
Y_*=2X_*-2(f_*-Z)\omega-\pi T_*,
$$
$$
H=\frac{qY_*-S_2X_*}{\pi E},\qquad
R=\frac{S_3X_*-S_2Y_*}{\pi E},
$$
$$
B_*=HU+R,\quad \mathsf C=HW+R,\quad
l_*=\frac{D_{\rm wt}T_*}{E},\quad M_*=Hq+Rn,
$$
$$
h_*=B_*-aU-cl_*,\quad j_*=\mathsf C-aW-bl_*,
$$
$$
d_*=2f_*-a-M_*,\qquad
S_*=2(f_*-M_*-aZ+T_*).
\tag{24}
$$
这里mathsfC是标量mean profile；
前文mathscrC*(T)是整条查询多项式，二者符号与绑定分别保留。

另完整保留
$$
\mathfrak p=\frac{\pi}{2}(Z-1)+(\sigma-2)+(3-\sigma)\omega,
\qquad \mathcal C_*=\mathcal A_{\rm wt}R_Q-Q R_A .
\tag{24a}
$$
mathfrakp是原P0/m³，mathcalC*是原Xi/P2的compatibility；
它们与七pure是分别列出的来源，不能误将七pure理解为已经包含两者。
保4266原七pure的全部系数和H4平方来源。
所有六profile的误差及父标签仍沿4266(14)–(19)，
这里没有重新解出一套只在点集成立的参数。

原odd恢复系数写为
$$
\alpha_o=-\frac{cW(W-2)}{2\omega},
$$
$$
C_N=c\{\omega+(W-1)\mathsf C-W(f_*+Z/2)+bUl_*/2\},
\qquad
\beta_o=-\frac{2Z\alpha_o+C_N}{2Z\omega},
$$
$$
q_o=\alpha_o+Z\beta_o-c,\quad
w_o=U\beta_o,\quad r_o=1+W\beta_o,\quad n_o=\alpha_o+\beta_o,
$$
$$
\Psi_o=(2f_*-3+2Z)\alpha_o+(2Z-\omega)\beta_o+c(W+1-\mathsf C).
\tag{25}
$$
其完整P1/N1/E1费用是4269(26)(27)。
本篇保独立delta_sharp，并列
$$
\kappa_\sharp\delta_\sharp^2,\qquad \Psi_o\delta_\sharp .
\tag{26}
$$
不能只保第一个平方行而删去第二个一次行。

新的底参数取
$$
(\sigma,\pi,\omega;\ A,x,\kappa_\sharp),
\tag{27}
$$
连同上述U二次、delta平方厚度及全部支持。
kappa_sharp是原kappa lambda²，保持旧单位，
不是新增自由trace后忽略原尺度。
Z在(23)–(26)先为实际Z，形成最终输入时才用(43)(44)的普通运输。

同一原K_A给
$$
k=K_A(E_0,E_2),\quad j_A=K_A(E_1,E_2),\quad
h_A=K_A(E_2,E_2),
$$
$$
d_x=K_A(E_0,v_{\rm hom}(x,1)),\quad
\rho_x=K_A(E_1,v_{\rm hom}(x,1))/d_x.
$$
只在旧k、dx单位上定义
$$
s_{\rm ph}=\kappa_\sharp k/Z,\qquad
a_B=s_{\rm ph}U/d_x,
$$
$$
\beta_g=\beta_o\delta_\sharp-\rho_x,\qquad
\alpha_g=\frac12\left(\beta_g+\frac{j_A}{k}-\frac{q_o\delta_\sharp}{Z}\right),
$$
$$
d_g=\frac{S_*}{2Z\kappa_\sharp}
-\frac{h_A}{2k}-\alpha_g\frac{j_A}{k}+\alpha_g^2.
\tag{28}
$$
这不是用未来的y来恢复kappa_sharp。

固定前四条实际列
$$
V_0=E_0,\quad V_1=E_1+\beta_gE_0,\quad
V_2=E_2+\alpha_gE_1+d_gE_0,\quad
V_B=a_Bv_{\rm hom}(x,1).
\tag{29}
$$
它们的查询坐标是V_i^t K_Av(T)/sph。
在trace(a,0,kappa_sharp;b;c)下，使用(7)恢复\mathscr C_*(T)，常项为W。
然后定义
$$
V_C^*=s_{\rm ph}K_A^{-1}\operatorname{coef}\mathscr C_*(T).
\tag{30}
$$
这条定义不需要预知y或另一个幅度。
其唯一位置/幅度由(12)–(17)恢复。

目标Gram仍完整为
$$
G_{\rm tar}=
\begin{pmatrix}
0&0&p_\sharp&U&W\\
0&-2p_\sharp&q_\sharp&w_\sharp&r_\sharp\\
p_\sharp&q_\sharp&s_\sharp&h_\sharp&j_\sharp\\
U&w_\sharp&h_\sharp&0&l_*\\
W&r_\sharp&j_\sharp&l_*&0
\end{pmatrix},
$$
$$
\begin{gathered}
p_\sharp=Z/\kappa_\sharp,\quad
q_\sharp=q_o\delta_\sharp/\kappa_\sharp,\quad
s_\sharp=S_*/\kappa_\sharp^2,\\
w_\sharp=U\beta_o\delta_\sharp,\quad
r_\sharp=(1+W\beta_o)\delta_\sharp,\quad
h_\sharp=h_*/\kappa_\sharp,\quad j_\sharp=j_*/\kappa_\sharp .
\end{gathered}
\tag{31}
$$
(22)的实际新矩阵是V*^t K_A V*/sph，与(31)比较全部十五项。
不要只检查先前已经构造为零的若干条目。

## 7. 原支持、BC幅度和全部无穷远点的普通返回

在本节的规范模型中，记
$$
z_*=K_A^{-1}\operatorname{coef}\mathscr C_*,\quad
s_*=(z_*)_5,\quad y_*=(z_*)_4/s_*,
\quad a_C=s_{\rm ph}s_* .
$$
s*的原付款沿(13)并同时带4269的尺度/profile有限差。
不因为删去了原变量y就把s*当作没有父来源的单位。

由mathscrC*(0)=W及(15)，有字面
$$
W=s_*d_A(y_*)+K_A(E_0,E_{\rm ver}).
$$
所以同一旧W逆给
$$
\boxed{
1-\frac{s_*}{W}d_A(y_*)
=\frac{K_A(E_0,E_{\rm ver})}{W}.}
\tag{32}
$$
第二simple零邻值的旧支持由真实列恢复支付，
不是因某个新多项式“通常非零”而倒置。

令RGBC为(22)中的B,C项，
$$
R_{G,BC}=K_A(V_B,V_C^*)/s_{\rm ph}-l_* .
$$
记kBC*=K_A(vhom(x,1),vhom(y*,1))。
由(15)(29)(30)，
$$
\boxed{
\frac{a_Ba_C}{s_{\rm ph}}k_{BC}^*
=l_*+R_{G,BC}-a_BK_A(v_{\rm hom}(x,1),E_{\rm ver}).}
\tag{33}
$$
aB、aC、sph和l*都有原单位费用，
故kBC*得到(33)所显示的普通逆；
这与原ell付款的范围完全相同。

原自极及其一阶式给一个固定二变量多项式Q_A：
$$
K_A(v_{\rm hom}(X,1),v_{\rm hom}(Y,1))
=(X-Y)^2Q_A(X,Y).
\tag{34}
$$
这里Q_A按此等式定义，符号不与旧其它Q规范混用。
因此在(33)的单位商上，
$$(x-y_*)\frac{(x-y_*)Q_A(x,y_*)}{k_{BC}^*}=1.$$
未取商时直接乘上kBC*的显示逆见证即可回原费用。
没有额外假设Q_A为单位；只按所写乘积给x-y*的普通逆。

x=0、y*=0或Pi=xy*=0均未删除。
它们分别是允许的simple无穷远点。
本图只有A因原p单位而取有限中心，且旧k已付；
不是把p0的两个特殊A图迁入本篇。

## 8. 完整剩余原输入与两向性

在hC图，下列全部对象同时保留：

1. 原Pmoment、Cpure、全七pure、U首一二次、H4平方和所有已付支持；
   原Xi定义也保其完整父费用，可冗余地列实际重算的Xi行；
2. (26)的整delta平方及Psi_o delta一次行；
3. (14)四个Veronese式和(22)全部十五Gram差；
4. P0及P(mathscrQ*)的第6至15系数；
5. N_actual(mathscrQ*)的第0至10系数；
6. 从同一actualGram与trace重算的全部五mean；
7. 原物理定义、真实尺度及本图hC/s*的普通逆父费用。

其中
$$
\mathscr Q_*=(V^*)^{\mathsf T}K_Av(T)/s_{\rm ph},
\qquad
D^*=(V^{*{\mathsf T}}K_AV^*/s_{\rm ph})H_{\tau,\sharp}.
\tag{35}
$$
第五条必须使用这个D*，并重算向量 d_act*=D*1 与标量 F_act*=tau(d_act*)/2。
它们不与(24)的标量 d_* 或 f_* 混名。
不能固定标量profileF后改变新列而吞掉(20)(21)。
标量profile与D*的差由完整十五Gram和旧六profile返回。

这里并不以H4平方替代原N4。
原N4始终包含在第五条的完整N11中。
原P1至P5则由(7)(8)字面成立，
其全部原误差是(10)，并已贯穿所有新列和逆像。

### 8.1 从原对象到新输入

从一个原对象保同一A/x、kappa lambda²和四条真列。
在hC图作(7)，(10)逐项给Cact-C*的普通父标签。
(13)支付幅度，(14)由实际RNC和六坐标差的有限幂差返回。
(20)(21)给全部Gram/P/N/mean的费用。
(32)(33)再支付恢复点的所有原位置支持。

这条方向对任意含nil的底环成立；
没有先取点、去约化或选择根。

### 8.2 从新输入返回同一原物理图

用(15)恢复唯一有序C点和幅度，并用(22)恢复目标五Gram。
首一U二次保两根；另保原m、gamma、kappa为旧单位，添加完整
$$
\lambda^2-\kappa_\sharp/\kappa=0.
\tag{36}
$$
这是旧单位比值上的忠实自由秩二扩张，两个lambda共轭均保留。

令
$$
G=s_{\rm ph}\gamma^2/m,\quad
\Gamma_B=\gamma a_B,\quad \Gamma_C=\gamma a_C,\quad
J_\lambda=\operatorname{diag}(1,\lambda,\lambda^2,1,1).
$$
原Gram和算子准确为
$$
G_{\rm pr}=mJ_\lambda G_{\rm pr}^\sharp J_\lambda,\qquad
D=mJ_\lambda D^\sharp J_\lambda^{-1}.
\tag{37}
$$
原odd交差满足delta_raw=m lambda delta_sharp，因此
Dcal_raw=m² kappa_sharp delta_sharp²。
平方厚度和一次Psi_o delta都按旧单位运输。

原高系数缩放仍是4269的完整式：
Psharp、Nsharp都是m^-3倍的原primitive多项式，
N的m^-3包含D/m，不是仅缩两个查询操作数。
mean是m^-2 Jlambda^-1倍的原向量。
再用原germ的有限三角变换返回全部原标签，
对角仅旧lambda的正幂，不选高阶germ头。

全部节点P/N也是原primitive系数的评价组合；
若按原支撑点写评价，幅度的三次/二次原倍率全部保留。
因此它们不需要独立的数值核验或选根。
新输入的全部P16/N11/mean给同一个原理想，非只有必要点集关系。

### 8.3 双图拼合及条件逆的准确范围

hB图由(5)完整运输，而不是假定hC全局非零。
(4)使二图覆盖整个J_X。
任何后继若在两图分别得到正清的普通式，
设需要hB的幂r和hC的幂s，则把
1-eP P0-epsilon写成hB/hC的显示组合后取r+s-1次，
每个单项式都含hB^r或hC^s。
再用1-(1-E)^N=E sum_{j=0}^{N-1}(1-E)^j
将其余原误差接回。
这是固定有限普通拼合，保所有nil。

若r或s为0，已有不含该图头的普通式，直接返回即可；
上述r+s-1拼合只在r、s均为正时使用。
这里r/s只来自后继实际有限表达的已列正清界；
不把未知计算的支持指数预先设成某个方便常数。
本篇不对两个图运行任何消元或数学测试。

## 9. P6/N8提供的一条未被前五P消费的实际行

本节用4273的原记号，先在实际原尺度上给完整高来源，
随后可整体施(35)–(37)及(44)的有限运输。
设
$$
T_{10}=-2p e_1,\quad Z_o=T_1-T_{10},\quad d_2=\tau T_2,
\quad \upsilon_5=6\kappa mp .
$$
所有Tj仍由4273的固定germ
$$
g(t)=1+\beta_g\lambda t+d_g\lambda^2t^2,\qquad
\psi(t)=\lambda t+(\alpha_g-\beta_g)\lambda^2t^2
$$
取系数，不把该germ查询误称为五次。
N8是原N0至N8的有限三角组合，仍属于原N11。

完整P6是
$$
\begin{aligned}
P_6={}&DP(T_0)T_6+D^2P(T_0)[T_1,T_5]
+D^2P(T_0)[T_2,T_4]+\tfrac12D^2P(T_0)[T_3,T_3]\\
&+\tfrac12D^3P[T_1,T_1,T_4]+D^3P[T_1,T_2,T_3]+P(T_2).
\end{aligned}
\tag{38}
$$
尤其P(T2)和D³P[T1,T2,T3]两项完整保留。

令
$$
\begin{aligned}
O_6={}&D^2P(T_0)[Z_o,T_5]+D^3P[T_{10},Z_o,T_4]
+\tfrac12D^3P[Z_o,Z_o,T_4]\\
&+D^3P[Z_o,T_2,T_3]+6\kappa pq\{\tau T_3-(T_3)_0\},\\
J_5(X)={}&D^2P(T_0)[T_2,X]+6\kappa p^2(X_0-\tau X)-\upsilon_5X_2,\\
J_6={}&J_5(T_4)+\tfrac12D^2P(T_0)[T_3,T_3]
+6\kappa p(d_2-p)(T_3)_1+P(T_2)
-\frac{\upsilon_5}{2G}K_A(U_3,U_3).
\end{aligned}
\tag{39}
$$
O6每项有实际odd因子，按4224返回一次delta并保全部混合项。
最后一个真实Gram项不是自由curvature。

令
$$
k_8=(T_8)_0+(T_7)_1+(T_6)_2+
\{K_A(U_3,U_5)+K_A(U_4,U_4)/2\}/G,
$$
$$
\mathcal N_8=N_8-\lambda_1k_8-a_n\ell_n(T_8)-F_0(T_8)-F_1(T_7),
$$
$$
R_8=2\kappa\mathcal N_8-P_6+\upsilon_5k_6-E_5(T_6)+O_6 .
$$
F0/F1、a_n、E5、lambda1及k6全按4273的完整原费用；
不能把F0/F1直接当J_X成员。
完整N卷积和(38)给字面
$$
\boxed{
R_8=\Theta_5\ell_\Theta(T_6)
+\frac{\kappa}{G}\{2U_3^{\mathsf T}E_{\rm amb}U_5+
U_4^{\mathsf T}E_{\rm amb}U_4\}-J_6.}
\tag{40}
$$

写Uj=gamma lambda^j Vj。
同一真实三conic矩阵的有限相乘给
$$
2V_3^{\mathsf T}\mathcal T V_5+V_4^{\mathsf T}\mathcal T V_4
=2(A_8\theta_1+B_8\theta_2),
$$
$$
A_8=-6\alpha_g^2+8\alpha_g\beta_g-2\beta_g^2-d_g,\qquad
B_8=-5\alpha_g+4\beta_g .
$$
theta3在这个卷积中字面相消，不能将它冒报为第三个新头。

设a8=lambda² a6，theta1*/theta2*为4273的实际恢复，
定义真正剩余行
$$
\boxed{
\mathscr R_8=\Theta_5\ell_\Theta(T_6)
+a_8(A_8\theta_1^*+B_8\theta_2^*)-J_6.}
\tag{41}
$$
其完整原返回是
$$
\begin{aligned}
\mathscr R_8={}&R_8-\frac{a_8}{2}
 \{2V_3^{\mathsf T}E_{\rm err}V_5+V_4^{\mathsf T}E_{\rm err}V_4\}\\
&-a_8\{A_8(\theta_1-\theta_1^*)+
B_8(\theta_2-\theta_2^*)\}.
\end{aligned}
\tag{42}
$$
反向由R8的定义直接返回P6，系数是-1，
无新增逆，也不丢一次delta。
在(35)的新输入中，P1至P5已按实际递推消去，
所以(41)仍是一条尚未消费的实际高P/N相容。
它可与其余P7至P15、全N及五mean合用；
本篇不因这一条行的次数或形状宣称它们互素或排空。

## 10. 全profile与最后Z替换的原费用

前九节所有原恒等先保同一个实际Z。
在形成最终(27)三纯权输入时，沿4269§10.1取
$$
Z^\sharp=1-\frac{2(\sigma-2)+2(3-\sigma)\omega}{\pi},
\qquad Z-Z^\sharp=\frac{2P_0}{\pi m^3}.
\tag{43}
$$
七pure、全部profile、kappa_sharp的实际定义差、hC、
C*的五步递推、MC逆、s*与全Gram都按固定顺序运输。
尤其hC图本身的恢复像先用
1-e_h hCnew=(1-e_h hCold)+e_h(hCold-hCnew)
支付，不把Z替换前后的头混名。

对任意两个操作数和已付逆，固定使用
$$
\Delta(FH)=F\Delta H+H\Delta F+\Delta F\Delta H,\qquad
\Delta(F^{-1})=-\Delta F/[F(F+\Delta F)].
\tag{44}
$$
当trace也改变时，
$$
\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau,
$$
$$
\Delta d=\Delta D\,1,\qquad
\Delta F=\{\tau\Delta d+(\Delta\tau)d+(\Delta\tau)\Delta d\}/2.
$$
P用完整三次差，N用(21)后再对trace取有限乘积差。
这给(7)–(42)每个新定义的原乘子，不引入一个未绑定的ordinaryError符号。

尤其四条已知列及trace随profile改变时，不把(10)误用成只动C列。
以old/new标相同C常项W的两套实际输入，令
$$
E_{\rm known}(T)=
P_{\rm new}(X_{\rm new}(T,\mathscr C_{\rm old}))
-P_{\rm old}(X_{\rm old}(T,\mathscr C_{\rm old})).
$$
它按完整三次差及trace乘积差返回四条已知列的全部父误差。
两套递推分别给P_old=P0old+O(T6)、P_new=P0new+O(T6)，因此
$$
\boxed{
M_{\rm new}(\mathscr C_{\rm new}-\mathscr C_{\rm old})
=P_{0,\rm new}-P_{0,\rm old}-E_{\rm known}\pmod{T^6}.}
\tag{44a}
$$
Mnew是同一C方向的完整三次差商，常项为已经付款的hCnew；
其六项几何逆给C递推本身的实际profile运输。
所以(13)(16)(20)的列差还包括(44a)，
没有因四条已知列的原费用而漏一个新的C分量。

对任何最终显示残差R，所有一次odd费用按(26)及原4224恢复，
始终写为R=R_I+delta_sharp R_odd。
这里R_I是原I、Dcal、Xi标签的显示线性组合，
不表示把后两个原父源从记号中删除。
若需要平方返回，使用
$$
RS=R_IS_I+\delta_\sharp(R_{\rm odd}S_I+S_{\rm odd}R_I)
+\frac{\kappa_\sharp\delta_\sharp^2}{\kappa_\sharp}
 R_{\rm odd}S_{\rm odd}.
\tag{45}
$$
不能只保裸平方理想而丢掉完整输入的一次行。

本篇最终是两个覆盖图上的同一actualsingle-column双向输入；
全部原P/N/mean、四Veronese、十五Gram、尺度和位置支持同时保留。
第七项的原定义按(15)(17)(37)全部回填，不重新保一个独立未知y或GammaC。
未知第二点和其幅度确由真实前五P列恢复，
但原kappa lambda²仍是完整实际参数并接受所有剩余方程约束。
没有新FIRST，也没有续跑任何冻结目标；不声称原Xi0面有限或为空。


局部交叉核范围：geometry仅独立手核(40)之后显示的Tnet有限卷积；
没有将该局部乘法核扩称本篇原头覆盖、单列反演或完整物理费用审读。
