# R150：整 Xi 两条 second-Gram 共同零面的真实 N4 平方、八次纯权关系与完整常数必要核心

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手证明；数学程序、import、AST、pilot、新 FIRST 均为0。

## 1. 同一完整条件面及前置

仅在一般311、rank H5、真实3A+B+C的同一原图，
$$
J_X=I+(\mathcal D,\Xi),\qquad
\mathcal D=\kappa\delta_{\rm raw}^2,\qquad
J_M=J_X+(M_B,M_C)
$$
工作。这里
$$
M_B=US_*/(2Z)-h_*,\qquad M_C=WS_*/(2Z)-j_*
$$
完全沿4280的同一原profile，不改成两个无来源的独立方程。

直接前置为：

- 4266，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f：
  全even恢复、七pure、完整H4平方及所有profile费用；
- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9：
  实际Z阶段、十五Gram与物理尺度；
- 4262，0e8f4a10f27b28d2c22f8bcfbb205df8e3609dbd：
  原BN首行、N2和真实N4的全部一次odd费用；
- 4280，5a5b1e7ee147afe677fbabd9db1d5a428ec3a245：
  共同M面、两点首一4/3、kappa及germ的普通恢复；
- 配套4282，4712f838d048ae695d34b68bb1940d5ea80a49fe：
  first-jet判别式Delta(A)、次数300和绝对纯位置环境3600。

前四项的旧单位及范围按原文保留。
本篇不迁whole p0的F、半权或A=2/-6，也不付某一个M头。

新增结论是：用原高N4的平方和完整低源，
给出一个首项-9的八次纯权多项式R8，其平方普通属于J_M。
先取首一R8²，再恢复Z和有序U，构造QQ长度至多64的完整纯权必要环。
与4282已成的3600常数位置环境相乘后，
归一权/位置/kappa/odd/germ的完整必要核心长度至多230400。
自由物理尺度仍外保；本篇不宣称整个J_M为空。

## 2. 只用旧单位的even换基与两条M误差

保持实际Z，不提前代Zsharp。
记
$$
U=u/m,\quad W=v/m,\quad Z=\kappa p/m,\quad
\omega=V/m^2,\quad q=bU+cW=1-Z,
$$
$$
\sigma=U+W,\quad \pi=UW,\quad
S_2=bU^2+cW^2=2(1-\omega),\quad
S_3=bU^3+cW^3 .
\tag{1}
$$
原m、kappa、p、u/v、u-v、V和ell都在本范围已付。
a+b+c=1。

在even子代数中仅作旧单位线性换基
$$
\eta=\epsilon^2/\kappa,\qquad \eta^2=0,\qquad \tau\eta=1.
$$
所以tau在(eA,eta;eB;eC)上的值是(a,1;b;c)。
这不是加入epsilon/sqrt(kappa)或一个任意平方根。
原epsilon方向及J_lambda物理运输仍保原kappa。

记实际even归一行
$$
X_0=T_0/m=(Z\eta;U;W),\qquad
X_2=\kappa(T_2-q_{\rm raw}\epsilon)/m
=(Z+S\eta;h;j).
\tag{2}
$$
S=kappa²s_A/m、h=kappa h_G/m、j=kappa j_G/m，
ell在以下也是原ell_raw/m。
原operator除m，记为D；其真实even限制满足
$$
\begin{aligned}
De_A&=Ze_A+(aZ+S)\eta+(aU+h)e_B+(aW+j)e_C,\\
D\eta&=X_0,\\
De_B&=b(U+h\eta;0;\ell),\\
De_C&=c(W+j\eta;\ell;0).
\end{aligned}
\tag{3}
$$
实际epsilon对角仍为-2Z；所有odd交项另按原行保留。

定义
$$
e=S/(2Z),\qquad H_B=h-eU,\qquad H_C=j-eW .
$$
用4280的profile差，完整有
$$
H_B=-M_B+\varepsilon_h-\frac{U\varepsilon_S}{2Z},
\qquad
H_C=-M_C+\varepsilon_j-\frac{W\varepsilon_S}{2Z}.
\tag{4}
$$
因此HB/HC都是J_M的普通源，不先取其约化零集。

下面用D_M表示把(3)的h/j改成eU/eW的实际even矩阵。
令
$$
g=a+e,\qquad T=bc\ell,\qquad
B_M=gU+c\ell,\quad C_M=gW+b\ell .
$$
直接沿(3)得到
$$
D_M1=(1+d_2\eta;B_M;C_M),\quad
d_2=g(1+Z)-a,\quad f=\tau(D_M1)/2=g+T,
$$
$$
X_{2,M}=(Z+2Ze\eta;eU;eW).
\tag{5}
$$
这里f是这个D_M的实际函数迹除以2，不是冻结原F再改Gram。

精确差为
$$
\Delta d=(0+(bH_B+cH_C)\eta;H_B;H_C),\qquad
\Delta f=bH_B+cH_C.
\tag{6}
$$
D-D_M在(eA,eta,eB,eC)基中的非零项为
$$
(\eta,B)=bH_B,\quad(\eta,C)=cH_C,\quad
(B,A)=H_B,\quad(C,A)=H_C.
$$
所以每次将原even源运到D_M，都有有限普通乘子。
本篇没有把(5)当作一个自由Gram模型。

对任何二次N，采用同一未除二polar BN，固定使用
$$
\begin{aligned}
N_{D+\Delta D}(X+\Delta X)-N_D(X)
={}&B_{N,D}(X,\Delta X)+N_D(\Delta X)\\
&+N_{\Delta D}(X+\Delta X).
\end{aligned}
\tag{7}
$$
D/F的随动包含在最后一项里。

## 3. 原低源的三个exact身份

以下p0/n0/e0表示D_M上的归一原P0/N0/E0；
它们均有上述原普通费用，仍属于J_M。
p0=P0/m³不依D，故本身未变。

原P2的偶源记为p2。
为明确其原尺度，令
$$
Q_{\rm odd}=
\frac b2(u-m)w^2+\frac c2(v-m)r_{\rm raw}^2
-\nu(buw+cvr_{\rm raw})+m\nu^2 .
$$
则完整
$$
p_2=\frac{\kappa P_2}{m^3}
-\frac{3\kappa Q_{\rm odd}}{m^3}
-DP(X_0)[H_Be_B+H_Ce_C].
\tag{8}
$$
原T1=-2p epsilon+q_raw epsilon²+weB+rraw eC的全部平方均已保留。
原三odd恢复使Qodd为J中的二次源；没有令odd一次为零。
(8)剩余的真实epsilon曲率贡献是-6Z²。

令
$$
G=\omega g-3Z,\qquad
\mathcal A_{\rm wt}=\pi+2\sigma-\sigma^2-2\omega.
$$
直接用X2,M=eX0+Z(eA+e eta)及Euler给
$$
\boxed{p_2-3e\,p_0=3ZG.}
\tag{9}
$$
原N0及E0全部展开则给
$$
\boxed{
T(\sigma-2)=5Z-\omega+2G-e_0/2,}
\tag{10}
$$
$$
\boxed{
T\mathcal A_{\rm wt}=-2Z\omega+2g\,p_0-2n_0.}
\tag{11}
$$

为核(11)来源，记X=bUB_M+cWC_M、Y=bU²B_M+cW²C_M。
同一D_M准确有
$$
X=gS_2+T\sigma,\quad
Y=gS_3+T(\sigma^2-2\pi),
$$
$$
2n_0=Y-2X+2(f-Z)\omega+T\pi,\qquad
2p_0=2-3S_2+S_3 .
$$
代入即是(11)，包含2g p0，未先删P0。
同样e0/2=-omega-Z-X+2f，给(10)。

## 4. N2和真实BN首行恢复f与a

定义旧单位
$$
r=\omega/Z,\qquad
g_0=3/r,\qquad
f_0=1-Z-r/4,\qquad T_0=f_0-g_0 .
\tag{12}
$$
这里r只是新的纯权比，不是原simple odd参数r_raw。

4262原完整N2给
$$
\lambda_1=-2z(m-F-z),\qquad
e_\lambda=p(-V/2-\lambda_1)-\frac{\Xi L_2}{u-v}.
$$
所有R11/chi_o q、原self-germ等费用仍沿该原e_lambda定义保留。
因为(6)改变实际归一F的量是Delta f，
故有准确普通恢复
$$
\boxed{
\varepsilon_f:=f-f_0
=-\frac{e_\lambda}{2Zpm^2}
-\frac{\Xi L_2}{2Z(u-v)pm^2}
-\Delta f,\qquad
\varepsilon_g:=g-g_0=G/\omega .}
\tag{13}
$$
于是T-T0=epsilon_f-epsilon_g。
T=bc ell是原单位，所以T0的单位见证按
1-eT T0=(1-eT T)+eT(T-T0)普通返回。
本篇没有反f0、e或任何新线性头。

归一Xi在D_M上的值记xi；其与原Xi/m²的精确差是
$$
\xi=\Xi/m^2-Z\Delta f.
$$
原BN首行在eA上的完整身份是
$$
B_N(X_0,e_A)=-\omega/2-\xi+(2a-1)e_0/4.
\tag{14}
$$
也可直接用
xi=(1+Z)(f-Z/2)-(bB_M+cC_M)-a omega+T sigma/2核此式。

将(5)(10)代入实际BN，得到不取商的恒等式
$$
\boxed{
2\omega a-Z(4+2f+2g-Z)+\omega
=2G-2\xi-e_0/2.}
\tag{15}
$$
因此定义
$$
a_0=\frac{3(4+4r-2rZ-r^2)}{4r^2}
$$
时，完整费用是
$$
\boxed{
\varepsilon_a:=a-a_0
=\frac{Z(\varepsilon_f+\varepsilon_g)+G-\xi-e_0/4}{\omega}.}
\tag{16}
$$
只使用旧omega；没有先倒a或n=b+c。

## 5. 从原P0得到首一Z二次的全部费用

令
$$
Q_0=\frac{Z(5-r)}{T_0},\qquad
\sigma_0=2+Q_0,\qquad
\pi_0=\sigma_0^2-2\sigma_0+2rZ-\frac{2rZ^2}{T_0}.
\tag{17}
$$
由(10)(11)，两个actual-minus-recovered误差明确是
$$
\boxed{
\varepsilon_\sigma
=\sigma-\sigma_0
=\frac{2G-e_0/2-(T-T_0)Q_0}{T},}
\tag{18}
$$
$$
\boxed{
\begin{aligned}
\varepsilon_\pi
=\pi-\pi_0={}&
(\sigma-\sigma_0)(\sigma+\sigma_0-2)
+\frac{2Z\omega(T-T_0)}{TT_0}\\
&+\frac{2g p_0-2n_0}{T}.
\end{aligned}}
\tag{19}
$$
所有分母均已逐层由原单位付款。

原P0矩身份字面为
$$
2p_0=\pi(Z-1)+2(\sigma-2)+2(3-\sigma)\omega.
$$
故令
$$
p_{\rm red}=\pi_0(Z-1)+2(\sigma_0-2)+2(3-\sigma_0)\omega,
$$
则
$$
p_{\rm red}=2p_0-(Z-1)\varepsilon_\pi
-2(1-\omega)\varepsilon_\sigma .
\tag{20}
$$

现在定义整数多项式
$$
\boxed{
\begin{aligned}
P(r,Z)={}&32r^2Z^2+4r(r^2-12r+66)Z\\
&-3r^4+20r^3-28r^2+24r-96 .
\end{aligned}}
\tag{21}
$$
有限代入(12)(17)给准确
$$
\boxed{P(r,Z)=\frac{8rT_0^2}{Z^2}\,p_{\rm red}.}
\tag{22}
$$
可不展开分母而逐项检查：
令b=Z-1、c=(r²+12)/(4r)，则T0=-b-c；
先将p_red乘T0²/Z²，所得括号是
$$
(5-r)^2(Z-1)+2(5-r)(1-r)T_0
+2rT_0^2-2r(Z-1)T_0.
$$
再乘8r恰给(21)。
因此P是完整J_M的ordinary源。
其Z²头32r²是旧单位，未从一个特化点猜首一性。

## 6. 真实N4只给N(Y)平方，完整保一次delta

置
$$
Y=e_A+e\eta,\qquad X_{2,M}=eX_0+ZY.
$$
对同一真实D_M，直接有
$$
\begin{aligned}
\tau Y&=g,& \tau Y^2&=2g-a,\\
\tau(dY)&=g(2+Z)-a,&
\tau(dY^2)&=g(3+Z)-2a,\\
\tau(YD_MY)&=Z(4g-2a).
\end{aligned}
$$
这里d=D_M1，f=tau d/2。
代入完整N的四项，得到
$$
\boxed{
\begin{aligned}
N_M(Y)={}&f(g^2-g+a/2)-2g^2+3g/2+a(g-1)\\
&+Z(3g/2-g^2-a/2).
\end{aligned}}
\tag{23}
$$

原BN首行在eta上的值是e0/2。
因此(14)准确给
$$
B_N(X_0,Y)=-\omega/2-\xi+(2g-1)e_0/4.
$$
令
$$
H_{4,M}=N_M(X_{2,M})+\omega S/4,
$$
就有完整未取商身份
$$
\boxed{
H_{4,M}=e^2n_0+Z^2N_M(Y)
+eZ\{-\xi+(2g-1)e_0/4\}.}
\tag{24}
$$
omega S/4与-eZ omega/2字面消去。

前置4266的H4star不是J_X的一次源。
其准确旧结论是
$$
H_4^*=I_4+\Xi A_4+\delta_{\rm raw}B_4,\qquad
(H_4^*)^2\in J_X,
\tag{25}
$$
并且有原kappa乘入的完整平方恒等式。
本篇始终只使用这个平方结论。

为把(24)接回该同一实际H4star，定义
Eprof=H4act-H4star，沿4266(39)的原profile费用；
Eprof属于J_X。
由(7)，实际X2act=X2M+(0;HB;HC)给
$$
\begin{aligned}
H_{4,\rm act}-H_{4,M}
={}&B_{N,D_M}(X_{2,M},\Delta X_2)+N_{D_M}(\Delta X_2)\\
&+N_{\Delta D}(X_{2,M}+\Delta X_2),
\end{aligned}
\tag{26}
$$
其中DeltaX2=(0;HB;HC)，DeltaD按(6)，所有乘积包括二次交项。
故epsilon4M=H4M-H4star由Eprof减(26)的右端完整定义，
是J_M普通源；没有删除N4的F1(T3)一次odd费用。

把(23)固定按f、g、a次序替换为f0、g0、a0。
令N0Y为替换后的多项式值，则准确
$$
N_M(Y)-N_{0Y}=\mathcal E_Y,
$$
$$
\begin{aligned}
\mathcal E_Y={}&
\varepsilon_f(g^2-g+a/2)\\
&+\varepsilon_g\{f_0(g+g_0-1)-2(g+g_0)+3/2+a\\
&\hspace{38mm}+Z(3/2-g-g_0)\}\\
&+\varepsilon_a(f_0/2+g_0-1-Z/2).
\end{aligned}
\tag{27}
$$
因此令
$$
R_Y=\varepsilon_{4M}-e^2n_0
-eZ\{-\xi+(2g-1)e_0/4\}-Z^2\mathcal E_Y\in J_M,
$$
则
$$
\boxed{Z^2N_{0Y}=H_4^*+R_Y.}
\tag{28}
$$

有限展开f0/g0/a0给
$$
\boxed{
\begin{aligned}
K(r,Z)={}&16r^2Z^2+2r(5r^2+28r-136)Z\\
&+r^4+8r^3-52r^2-16r+96\\
={}&\frac{32r^3}{3}N_{0Y}.
\end{aligned}}
\tag{29}
$$
为便于逐项核，上式只需把
a0=3(4+4r-2rZ-r²)/(4r²)代入
$$
8r^2N_{0Y}
=6\{r^2-r-12+Z(10r-24)\}
+a_0r\{-r^2-4r+24-8rZ\}.
$$

由(28)，其完整平方返回是
$$
\boxed{
K^2=\left(\frac{32r^3}{3Z^2}\right)^2
\{(H_4^*)^2+2H_4^*R_Y+R_Y^2\}\in J_M.}
\tag{30}
$$
这保全部P/N和once-delta来源。
本篇没有断言K属于J_M，更没有将delta平方厚度约化。

## 7. 不反新线性头的八次必要式

令
$$
\begin{aligned}
A_r&=2r^2+20r-101,\\
H_r&=5r^2+28r-136,\\
B_r&=-5r^4+4r^3+76r^2+56r-288,\\
C_r&=r^4+8r^3-52r^2-16r+96 .
\end{aligned}
$$
Ar只是纯权多项式，与实际位置A无关；本篇不反Ar。
从(21)(29)逐Z系数有
$$
L=P-2K=-8rA_rZ+B_r .
\tag{31}
$$
定义
$$
\boxed{R_8(r)=B_r^2+A_rH_rB_r+4A_r^2C_r.}
\tag{32}
$$
直接有限乘法给完整恒等式
$$
\boxed{
R_8=4A_r^2K+(A_rH_r+2B_r-L)L.}
\tag{33}
$$
例如可先用K=16r²Z²+2rHr Z+Cr和L=-8rAr Z+Br；
(33)的Z²与Z项各自字面抵消，不用Ar逆。

为使ordinary平方无误，明确置
$$
u=A_rH_r+2B_r-L,\qquad v=4A_r^2-2u .
$$
于是由L=P-2K
$$
R_8=uP+vK,\qquad
\boxed{R_8^2=u^2P^2+2uvPK+v^2K^2\in J_M.}
\tag{34}
$$
中间的PK不可删去；它因P为原源而普通返回。
没有把L或K的一次值当作已付来源。

R8的八次头完全手算为
$$
[r^8]R_8=25-50+16=-9,
\tag{35}
$$
故R8确为非零八次，R8²首项81。
这个非零性不依赖某个权特化或程序结果。
本篇没有展开R8全部系数、计算gcd或运行Sylvester。

## 8. 先有限再支持的64纯权常数核心

先建立
$$
\mathcal B_r=\mathbb Q[r]/(R_8(r)^2/81).
\tag{36}
$$
除数81是非零有理常数。
这个最初环境自由长度16，完整保R8所有重数及其平方厚度。

之后才按旧r单位局部化；这是QQ-Artin环的直和因子。
再添首一二次
$$
P(r,Z)/(32r^2)=0 .
\tag{37}
$$
其初始长度至多32。
随后按旧Z、omega=rZ及T0支持局部化。
T0的普通逆像已在(13)付款，不倒q=1-Z或f0。

在该环中定义(16)(17)的a0、sigma0、pi0。
再添原有序首一二次
$$
U^2-\sigma_0U+\pi_0=0,\qquad W_0=\sigma_0-U .
\tag{38}
$$
其初始长度至多64，保全部根，不选复嵌入。

令n0=1-a0、q=1-Z，恢复
$$
b_0=\frac{q-n_0W_0}{U-W_0},\qquad
c_0=\frac{n_0U-q}{U-W_0},\qquad
\ell_0=\frac{T_0}{b_0c_0},
$$
$$
e_0^{\rm rec}=g_0-a_0,\quad S_0=2Ze_0^{\rm rec},\quad
h_0=e_0^{\rm rec}U,\quad j_0=e_0^{\rm rec}W_0,
$$
$$
B_0=g_0U+c_0\ell_0,\qquad C_0=g_0W_0+b_0\ell_0 .
\tag{39}
$$
本节的n0/B0/C0等仅是恢复像，不与前节原n0源混用。

实际U方程的完整差为
$$
U^2-\sigma_0U+\pi_0
=\varepsilon_\sigma U-\varepsilon_\pi .
$$
实际W-W0=epsilon_sigma。
因此U-W0的逆来自原U-W及该误差；
b0/c0/ell0的逆依次来自原b/c/ell及(16)(18)(19)的有限商差。
例如若Factual-Frec=epsilonF且1-eF Factual=etaF，则
$$
1-e_FF_{\rm rec}=\eta_F+e_F\varepsilon_F .
\tag{40}
$$
每个幂逆继续用有限几何和回到原父标签。

(38)后才施加pi0、U-W0、b0/c0、ell0等全部支持。
因为这时整个环境已经QQ-Artin，这些局部化只取直和因子。
再保全部原trace定义、Pmoment、Cpure、七pure和所有其它原条件，
只是取商。
于是得到一个真正的常数纯权必要环
$$
\boxed{\dim_{\mathbb Q}B_{\rm wt}\le64.}
\tag{41}
$$
没有把有限纤维误称成正维底的全局有限模；
这里是先由(36)实际做成QQ上的Artin环境。

## 9. 全mean和未用PN继续随同一恢复

没有用(41)删除任何七pure或节点条件。
例如同D_M的weighted mean记
E_sum=tr(D_M²)-4tau((D_M1)²)+8f²。
原epsilon方向的-2Z本征值仍必须计入矩阵trace。
直接有
$$
\operatorname{tr}D_M^2
=6Z^2+2(2g-a)S_2+2T\ell,
$$
$$
\tau((D_M1)^2)
=a+2d_2+g^2S_2+2gT\sigma+T(1-a)\ell .
$$
沿(9)(10)正代回，得到完整
$$
\boxed{
\begin{aligned}
T(2a-1)\ell+4T^2+3Z^2-36Z^2/\omega+2a\omega
={}&E_{\rm sum}/2-2g e_0\\
&+(4g+12Z/\omega)G .
\end{aligned}}
\tag{42}
$$
所以这条真实原mean可继续直接施在(39)的同一恢复环上。

若Dactual/m=D_M+DeltaD，dactual/m=dM+Deltad，
完整weighted mean差固定为
$$
\begin{aligned}
\Delta E_{\rm sum}={}&
2\operatorname{tr}(D_M\Delta D)+\operatorname{tr}(\Delta D^2)
-8\tau(d_M\Delta d)-4\tau((\Delta d)^2)\\
&+16f\Delta f+8(\Delta f)^2 .
\end{aligned}
\tag{43}
$$
DeltaD的HB/HC部分按(6)返回；
odd部分在even/epsilon分块的线性trace及函数trace均为零，
其剩余二次和与HB/HC的交叉均按原delta²及原M费用返回。
这明确保实际D/F随动，而不是对冻结的F作矩阵变化。

两simple的全PB/PC/NB/NC/EB/EC、
完整P16/N11、全部五mean及所有germ定义继续保留。
把(39)代入这些原式时，P用完整三次有限差，N用(7)，
mean用(43)及逐坐标对应差；原once-delta条件仍为独立来源。
不以本篇两个多项式P/K²替代整套原物理条件。

## 10. 与3600绝对位置环境的实际联合

4282的B_pos只依同一实际K和A/x/y及其纯位置支持，
完整QQ长度至多3600。
先形成
$$
B_{\rm wt}\otimes_{\mathbb Q}B_{\rm pos}.
\tag{44}
$$
这是QQ上的Artin环，长度至多64乘3600。
这一步之后，才施加任何同时依权与位置的mixed支持及余原方程；
因此这次全局有限性没有正维局部化漏洞。

由4280全部ordinary恢复，
kappa_sharp、delta_sharp、两个simple幅度比以及五个归一germ系数，
均是(44)中原单位下的元素。
它们不另添一个四次kappa、delta二次或第二simple根。
所以归一的完整必要核心满足
$$
\boxed{\dim_{\mathbb Q}B_{\rm joint}\le230400.}
\tag{45}
$$
该环保R8²、Delta(A)和所有根的nil；
原delta的一次费用并未在这个计数中被抹掉。

原m/gamma/kappa及完整
lambda²=kappa_sharp/kappa的忠实二次物理层依旧外保。
本篇不把实际全物理环宣称为QQ长度230400，
也不擅自归一这些真实尺度。
原J_lambda、G及全部PN倍率完全按4269/4280运输。

最后Zsharp及其它profile像若需要再次消元，
仍按4269的固定次序支付每个新评价逆，
再用完整有限差返回本稿实际Z的每条身份。
本篇新增R8在第一次形成时已只有r=omega/Z，
不是换germ后把真实曲线错误称为五次。

所有构造均为显示的有限普通恒等式。
没有数学执行、导入、AST、pilot、参数特化求解、FIRST重播或新计算入口。
