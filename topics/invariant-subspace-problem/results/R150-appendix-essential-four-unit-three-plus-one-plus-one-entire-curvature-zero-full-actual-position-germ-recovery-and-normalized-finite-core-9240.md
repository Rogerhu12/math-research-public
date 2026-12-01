# R150：整个曲率零311的全实际位置与germ恢复、完整九千二百四十维规范核心

> **2026-12-01 / 4281 更正：** §10 的迹坐标应为 `Z₂=κ·Q_A,2`。原4276漏写κ的等式撤回，以本修订正文为准；[完整更正及影响](./R150-appendix-entire-curvature-zero-9240-core-P-series-trace-coordinate-kappa-correction.md)列实际迹、父来源及五步反演。该误式未进入任何已执行数学程序。

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01。性质：纯手证明；数学程序、import、AST、pilot、FIRST均为零。

## 1. 原范围、准确计数与保留的全部源

只在同一原 essential-four、rank H5、单位支撑3A+B+C的整个曲率零图
$$
J_p=I+(p)
$$
工作。原15低源、全P16/N11、五mean、真实K、幅度和支撑定义始终保留。
本篇不使用任何未返回的4215七源尾或4233两A全20/S81尾；
没有重排这些输入，也没有执行新计算。

直接父文及immutable正文为：

- 4212，真实五germ、N3/N4及含全部nil的位置6再3环境：
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd。
- 4218，P0至P5的完整有限反演及唯一第二实际列：
  06575e17be0113f4c6110acb7c24ba60b2fb9829。
- 4225，完整N6/N7、第一实际列唯一恢复及全部25余源：
  2f1d33613d8310ab8d0e2b2ec33a6a767f69a763。
- 4247，五Gram/Phi/六框以及真实查询倍率：
  9413797175cdfbafde1db3a5acb1710a89ddfb60。
- 4257，真实BC关系、两有序权二次与完整ordinary运输：
  2ef6d48fbba33cdc1417dabdd179504e6e905bd1。
- 4267，整个p0的两参数七pure：
  428115a338a0b0eb39d0277273c24230d171082d。
- 4271，三个实际mean的一元必要式、content单位及纯基385：
  89d6f9d2843039bef675c99b21471d79f34e57ab。
- 4272，整个n=b+c零面排除及真实位置组合单位：
  3944b1d7d1faa8ebd9185d5c031dd24bb1c1d92a。

本篇把这些原来源接成一个完整有限环境：
$$
\boxed{385\cdot2\cdot2\cdot6=9240.}
\tag{1}
$$
385计纯参数(e,z)；第一个2计有序的两个实际权比；
第二个2计真实A=2、A=-6的CRT分量；
6计第一实际位置的完整首一环境。

这里不再另乘4212的第二点三次，也不再乘4271的theta二次。
理由分别是完整P0至P5唯一恢复整列Y_C，
以及真实N3恢复delta后同时恢复theta与kappa。
这两项都将在下文给出实际ordinary来源。

(1)仅指下文精确定义的规范坐标核心。
它不是未规范化全部物理尺度的绝对QQ长度，
不称该环自由，不称原p0已空，也不称剩余25行独立。

## 2. 先形成纯Artin基，之后才局部化

沿4271记
$$
r=1-z,\quad g=2-z,\quad k=3-4z,\quad h=4-3z,
\qquad f=z/2-er,
$$
$$
D_b=rg+e(2-3z+2z^2),\quad H=g+2eh,\quad L_b=r+e(3-2z).
\tag{2}
$$
D_b和L_b的下标用于避免与原算子、旧交差平方和原L混淆。
原支持z,r,g,k,e,D_b,H,L_b均已在整个p0普通付款；
h未支付，也不在本篇物理分母中。

完整纯恢复为
$$
U=\frac{zke}{D_b},\quad
\pi=\frac{zrH}{D_b},\quad S=U+2,
\quad a=\frac{ke}{H},\quad n=1-a,
$$
$$
K_\theta=-\frac{z^2HL_b}{2D_b},\qquad
bc\ell=-\frac{2eD_b}{H},\quad
\ell=-2e(S^2-4\pi).
\tag{3}
$$
Ktheta的物理含义是kappa theta²，保4267完整P2费用。

4271以三个真实mean定义
$$
\mathcal E=D_b E_A,\qquad
\mathcal G=\frac{rD_b^3}{ke}L_E,\qquad
\mathcal C=D_b^3C_E.
$$
固定11列伴随的辅助一次系数给
$$
0\ne\mathscr R(z),\quad \deg\mathscr R\le77,\qquad
\mathscr R=A_1\mathcal G+B_1\mathcal E+B_0\mathcal C.
\tag{4}
$$
这些A/B是已定义的实际伴随系数，未选未知根或未知头。

其两个常系数满足完整content身份
$$
\mathcal E(z,0)=\frac{rgz}{4}(z^2-2),\quad
\mathcal G(z,0)=-\frac{zr^3g^2}{2}(z^2-6z+6),
$$
$$
1=\frac{3z-14}{rgz}\mathcal E(z,0)
 +\frac{3z+4}{2zr^3g^2}\mathcal G(z,0).
\tag{5}
$$
这里只是系数理想单位，不把这些常系数另加为原零方程。

先取
$$
\mathcal A=\mathbb Q[z,(zrgk)^{-1}]/(\mathscr R),\qquad
\mathcal B_0=\mathcal A[e]/(\mathcal E,\mathcal G).
$$
4271的有限nil校正把每个局部Artin块中最高非nil系数对应的多项式
写成单位多项式乘首一次数不超过5的多项式。
d=0时该块商为零；其余块保全部e、z厚度。
因此
$$
\dim_{\mathbb Q}\mathcal B_0\le385.
\tag{6}
$$
在这个已经有限的环上，再加C、其余四pure和全部已付纯参数支持，
并使用4272的n单位，得到实际七pure基\(\mathcal B\)。
取商和这个Artin环的局部化都不增长度，故仍有(6)。

若R是非零常数，或实际支持使该环为零，则结论自然包括零环。
全过程不因式分解或平方自由化R。

## 3. 有序权比只添一个完整二次

添
$$
q_\xi=\xi^2-S\xi+\pi,\qquad \eta=S-\xi .
\tag{7}
$$
初始\(\mathcal B[\xi]/(q_\xi)\)是忠实自由秩2。
此后才在这个有限Artin环局部化原\(\xi,\eta,\xi-\eta\)及其它原支持。
实际有序权比为
$$
\xi=1/m,\qquad \eta=t/m,
$$
所以
$$
m=1/\xi,\quad t=\eta/\xi,\quad
b=\frac{1-n\eta}{\xi-\eta},\quad
c=\frac{n\xi-1}{\xi-\eta},
$$
$$
F=mf,\qquad V=m^2z/2.
\tag{8}
$$
这保B/C的实际顺序；交换B/C正对应交换xi、eta。
不是额外再取两套无关权数据。

qxi的未商误差正是4267原P0恢复费。
全部其它原低参数也沿同一个实际D/trace恢复。
特别本篇没有把原F_act冻结为F再变动Gram。

这个有序权基的QQ长度至多770。
其单位支持均在有限后处理；
任意新位置条件此时还没有被错误地用于减去一个权纤维。

## 4. 规范核心的坐标与未计的自由尺度

采用4212已证明合法的两步规范：

第一步以原已付基边归一u_raw=1、v_raw=t。
第二步以实际germ参数lambda_g的旧单位作
epsilon_new=lambda_g epsilon_old，
同时取kappa_new=lambda_g² kappa_old，令规范germ的lambda_g=1。
没有选平方根，也没有把原kappa作为独立任意常数设成1。

以下kappa都指这个规范的实际trace参数；
delta=r_raw-tw_raw也指同一规范首Gram差。
令
$$
s_m=m(t-1),\qquad
\theta=-\frac{\delta}{s_m},\qquad
\mathcal D=s_m^2K_\theta .
\tag{9}
$$
s_m、Ktheta与Dcal均有整个p0的原逆。

本篇规范核心包含以下实际量的像：

- 有序权a,b,c,m,t，实际低Gram/trace值F,V、B、C、ell；
- kappa、delta及规范theta；
- 真A、两个simple倒数位置x,y，完整两查询列Y_B,Y_C；
- 实际幅度乘积G=sigma gamma²，以及beta_g、alpha_g、delta_g；
- 由这些量定义的同一Dop、dvec、F_act、整曲线查询及全部原余源。

它不把sigma与gamma分别重新选定；
只保它们原来已定义的乘积G。
原u_raw、lambda_g、独立幅度分解及其它原帧单位若仍作为坐标保留，
应同时保原定义和已付倍率。
这些自由尺度不属于(1)声称的QQ绝对有限核心。

精确地说，下文给有限QQ代数的有限支持商，
其像包含上列全部规范坐标；
在原完整环中这些坐标生成的子代数是它的商。
未列的原自由尺度继续留在原环境，
不能把任意混合这些尺度的局部化自动纳入9240绝对长度。

## 5. theta二次与kappa在真实N3后同时恢复

4271暂把kappa保为自由单位，添theta²=Ktheta/kappa，
因此它的1540是相对\(\mathbb Q[\kappa^{\pm1}]\)的初始界。
在本篇已经加入真实高N3的环境中，不能把那个2再次盲目相乘。

在Ktheta和s_m均为单位时，字面代换
$$
\theta=-\delta/s_m,\qquad \kappa=\mathcal D/\delta^2
\tag{10}
$$
把\(\kappa\theta^2=K_\theta\)与一个Laurent变量delta的环境对应起来。
这里还没有删除任何theta符号分量；
所有可能值都暂时由delta保留。

未取商时令
$$
r_\theta=\delta+s_m\theta,\qquad r_K=\kappa\theta^2-K_\theta.
$$
则有完整有限恒等
$$
\boxed{\kappa\delta^2-\mathcal D
=\kappa r_\theta(\delta-s_m\theta)+s_m^2r_K.}
\tag{11}
$$
右边两项的实际原来源分别是theta坐标定义和完整P2恢复。
如沿4212另用旧D恢复像D_old，
再保D_old-Dcal的同一低源费用；
不把两个同名D无费等同。

4212定义只依赖低权参数的
$$
\chi=-V\beta+ct/2-m\alpha,\quad
B_\beta=V\beta^2-A_T,\quad
\Gamma=V/2+\mathcal D B_\beta,
$$
$$
c_A=(b_3-s_0)/q_0,\quad u_0=-c_A/2,
$$
$$
\Theta_B=\frac{\chi H_\Delta-\Gamma}{2\mathcal D\chi},
\qquad \Theta_C=\Theta_B+1/t.
\tag{12}
$$
chi、Dcal、t都是整个p0的已付单位，ThetaB或ThetaC单独尚未支付。
真实N3的完整行是
$$
\mathcal E_N
=\mathcal D\chi(c_A+2u)+\delta(\Gamma-\chi H_\Delta),
\quad
1=t(\Theta_C-\Theta_B).
\tag{13}
$$
u是实际第一查询的一阶系数，与原u_raw=1不同。

在ThetaB图，
$$
\delta_*=\frac{u-u_0}{\Theta_B},\qquad
\delta-\delta_*=-\frac{\mathcal E_N}{2\mathcal D\chi\Theta_B}.
\tag{14}
$$
每个逆都有上述原父证书。
真实N3到EN的倍率是q*delta²/Dcal，并保4212(12)(23)全部ek、ew、
RN、Gram、实际F与germ恢复费用。
所以(14)不是无原来源的线性约束。

一旦u恢复，(10)(14)使delta、kappa、theta都成为同一环中的元素。
两个theta符号没有被选掉：它们若与全部原源相容，
分别由实际u及完整位置多项式的根和nil保留。
因此不再另添theta二次。

在每个局部Artin权块，(13)确保ThetaB、ThetaC至少一个为单位。
选择可逆的那个只为展示同一个原环的坐标，
不增添一个二元选择扩张，也不使长度乘2。
另一图用4212真实B/C交换，
不是改变一个未知头的符号。

## 6. 两个真实A分量及固定K位置多项式

原曲率与q付款把真实A普通地归入
$$
(A-2)(A+6)=0.
$$
差8的CRT保持原全部厚度；A无穷远已由原同p0证书排除。
本篇只引用这个分类，不重报它。

各自平移A到0后，固定K给
$$
(q_0,s_0,r_0,b_3)=(-16,-42,3,16)
\quad\hbox{或}\quad(144,-234,-5,112),
$$
$$
k_0(T)=-q_0T^3+5T^4-r_0T^5,
$$
$$
k_1(T)=q_0T^2+b_3T^3+5r_0T^4-T^5,\quad
k_2(T)=q_0T+s_0T^2-4r_0T^3+5T^4 .
\tag{15}
$$
取simple倒数坐标x=1/(B-A)、y=1/(C-A)，
x=0或y=0保真实simple无穷远。
不能反x、y。

为避免与纯参数e、f混名，记
$$
d_A(X)=-q_0X^2+5X-r_0,\quad
e_A(X)=q_0X^3+b_3X^2+5r_0X-1,
$$
$$
f_A(X)=q_0X^4+s_0X^3-4r_0X^2+5X .
\tag{16}
$$
实际第一查询为
$$
Y_B(T)=K(v_{\rm hom}(x,1),v(T))/d_A(x),\quad
u=e_A(x)/d_A(x),\quad v_2=f_A(x)/d_A(x).
$$
真实A-B边与幅度只支付d_A(x)，不支付e_A(x)。

在ThetaB图，以4212(17)(18)定义的全部实际系数
\(\lambda_A,L_N,\mu_A,\mu_1,\mu_2,Z_N\)置
$$
M_N=\mu_2+Z_N/\chi,
$$
$$
a_2=-1+L_N/\Theta_B+M_N/\Theta_B^2,
$$
$$
a_1=\lambda_A-L_Nu_0/\Theta_B+\mu_1/\Theta_B
-2u_0M_N/\Theta_B^2,
$$
$$
a_0=\mu_A-\mu_1u_0/\Theta_B+u_0^2M_N/\Theta_B^2.
\tag{17}
$$
这些系数仅依赖同一有序权基与选定A；
特别mu2保完整a/Dcal，未漏P3的aGq0。

真实N4行在(14)后恢复v2=a2u²+a1u+a0。
故固定
$$
R_A(X)=f_A(X)d_A(X)-a_2e_A(X)^2
-a_1e_A(X)d_A(X)-a_0d_A(X)^2
\tag{18}
$$
次数至多6。
其完整原来源不是仅声称消元，而是
$$
\begin{aligned}
R_A(x)={}&-\frac{d_A(x)^2}{\chi}\mathcal F_N\\
&-\frac{d_A(x)^2\mathcal E_N}{2\mathcal D\chi\Theta_B}
\{L_Nu+\mu_1+(\delta+\delta_*)M_N\}.
\end{aligned}
\tag{19}
$$
FN的原父式为4212(19)，即真实N4减一条已列N3倍数，
连同原P0至P3、RN及同D/germ全部有限费用。
本篇不把FN或EN的系数另立成原零源。

## 7. 位置首项可能为零时仍保完整六维

4212已经由固定d_A/e_A两条有理短除给
$$
U_d d_A+V_e e_A=1.
$$
这里Ud、Ve只依赖固定A、固定K，没有参数头分母。
对次数不超过6的R定义固定QQ线性泛函
$$
\lambda(R)=[X^0]\operatorname{rem}_{d_A}(V_e^2R),
$$
$$
\mathscr L(R)=q_0^{-1}[X^4]\operatorname{quo}_{d_A}
\{R-\lambda(R)e_A^2\}.
$$
实际(18)逐字给
$$
\lambda(R_A)=-a_2,\qquad \mathscr L(R_A)=1.
\tag{20}
$$
所以RA七个完整系数生成单位理想，未知最高头和其nil都未丢。

固定七点评价RA(0),...,RA(6)经有理Vandermonde逆
生成相同系数理想。
在每个已经形成的局部Artin权/A块，至少一个RA(j)为单位。
只选择一个这样的j来写同一整块的坐标；
不对七个评价图重复计数。

令
$$
D_jR_A(X)=\frac{R_A(X)-R_A(j)}{X-j}.
$$
它是字面有限多项式。由(19)准确有
$$
1=(x-j)\frac{-D_jR_A(x)}{R_A(j)}
+\frac{R_A(x)}{R_A(j)}.
\tag{21}
$$
因此x-j的逆有原来源，才置Z=1/(x-j)。
完整多项式
$$
Q_{A,j}(Z)=\frac{Z^6R_A(j+1/Z)}{R_A(j)}
\tag{22}
$$
首一六次，在任何底环nil上成立。

初始六维自由扩张先保Z=0及所有重复根。
之后在已有限环上加原支持局部化：
Z=0对应倒数位置x的无穷远，即原B=A，依旧分离支持排除；
实际simple无穷远是x=0，仍完整保留。
d_A(x)、delta*等也只能在有限后沿其实际父见证局部化。

于是每个有序权/A局部块只增长至多6倍。
到此u=e_A(x)/d_A(x)、delta*、kappa*、theta*都有唯一恢复，
不需额外kappa或theta代数扩张。

## 8. 五个germ与实际幅度乘积全部在同一六维环内

用(17)恢复\(v_{2,*}=a_2u^2+a_1u+a_0\)。
4212(8)给
$$
\kappa_*=\mathcal D/\delta_*^2,\qquad
G_*=\frac{q_*\delta_*^3}{q_0\mathcal D},
$$
$$
\beta_{g,*}=\beta\delta_*-u,\qquad
\alpha_{g,*}=-\frac{s_0}{2q_0}+\frac{S_A\delta_*}{2\mathcal Dq_*},
$$
$$
\delta_{g,*}=\frac{H_B\delta_*^2}{\mathcal D}
-v_{2,*}-\alpha_{g,*}u.
\tag{23}
$$
尤其
$$
\kappa_*G_*=\frac{q_*\delta_*}{q_0}.
$$
所以kappaG、G及三个germ比值均已在首一6的同一有限支持商中。
不能再为G、kappaG或某个germ另添一个未注明的根。

准确未商费用仍为4212(20)：
$$
r_D=\kappa\delta^2-\mathcal D,\quad
r_q=\kappa q-q_*\delta,\quad r_w=w-\beta\delta,
$$
$$
r_B=\kappa h-H_B,\quad r_C=\kappa j-H_C,\quad
r_S=\kappa^2s-S_A.
\tag{24}
$$
例如本段(25)的星值先以实际delta评估(23)，
此时kappa*=Dcal/delta²、G*=q*delta³/(q0Dcal)；
最后才作delta到delta*的有限差，所以准确有
$
r_\kappa=r_D/\delta^2,\quad
r_G=\frac{r_q-q_0G r_\kappa}{q_0\kappa_*},
$$
$$
r_\alpha=
\frac{r_S-(\kappa^2G-\kappa_*^2G_*)
(s_0+2q_0\alpha_{g,*})}{2q_0\kappa^2G},
$$
$$
\kappa^2G-\kappa_*^2G_*
=r_\kappa(\kappa+\kappa_*)G+\kappa_*^2r_G.
\tag{25}
$$
再以(14)和N4实际误差替delta、v2，
逐项有限差返回(23)的完整费用。
所有分母都为原单位或其带原误差的恢复像，
不是在裸位置六次环上先假定它们可逆。

在ThetaC图，真实交换为
$$
t'=t^{-1},\quad m'=m/t,\quad V'=V/t^2,\quad F'=F/t,
\quad (b',c')=(c,b),
$$
$$
\delta'=-\delta/t^2,\quad
\mathcal D'=\mathcal D/t^4,\quad q_*'=-tq_*,\quad \chi'=-\chi .
\tag{26}
$$
因此(23)同时给kappa'=kappa、G'=G/t，
并有ThetaB'=-t²ThetaC。
P/N乘t^-3、mean乘t^-2；固定K和A不变。
这与第3节xi、eta真实交换一致。
采用另一图既不新增权根，也不复制同一位置分量。

## 9. 原N5、N6、N7恢复第一整列，不漏新交项

沿4222/4225完整原normal form，
真实N5在已恢复N3/N4后给第三系数
\(y_3=\mathcal B(u)\)，次数至多3。
N6、N7分别以同一个旧单位头给
$$
\widehat n_6=\chi q_*\delta^2(y_4-\mathcal C_A)+E_6^{\rm old},
$$
$$
\widehat n_7=\chi q_*\delta^2(y_5-\mathcal D_A)+E_7^{\rm old}.
\tag{27}
$$
这里CA、DA是4225(6)(7)全部实际卷积按固定顺序定义的多项式，
不是为本篇重新选择的消元式。

两条新增最高源中特别保留
$$
C_{01}G(-q_0a_3+5z_1)+C_{00}G^2q_0^2
$$
和
$$
C_{01}G(-q_0a_4+5a_3-r_0z_1)-10C_{00}G^2q_0;
$$
原RN、ek及完整同D的F费用也都在E6old/E7old中。
不能沿旧N5的阶数判断把这些项删除。

按(14)、N4、N5的顺序代入，定义
$$
\mathcal A(u)=a_2u^2+a_1u+a_0,\quad
\mathcal C(u)=\mathcal C_A(u,\delta_*,\mathcal A(u),\mathcal B(u)),
$$
$$
\mathcal D_5(u)=
\mathcal D_A(u,\delta_*,\mathcal A(u),\mathcal B(u),\mathcal C(u)).
$$
其次数至多2、4、5。完整第一列为
$$
Y_B^*(T)=1+uT+\mathcal A(u)T^2+\mathcal B(u)T^3
+\mathcal C(u)T^4+\mathcal D_5(u)T^5,
$$
$$
v_B^*=K^{-1}\operatorname{coef}Y_B^* .
\tag{28}
$$
K是固定非退化六维原核，不新增物理Gram逆。

对实际第一列\(v_B=v_{\rm hom}(x,1)/d_A(x)\)，准确有
$$
v_B-v_B^*=K^{-1}
(0,0,v_2-\mathcal A,y_3-\mathcal B,y_4-\mathcal C,y_5-\mathcal D_5)^{\mathsf T}.
\tag{29}
$$
右边每项有N3至N7、P0至P5和实际定义的父乘子。
这是一整列唯一恢复，不只是给第一点一个必要多项式。

## 10. P0至P5的五步有限反演使第二整列唯一

为把“第二列唯一”写成有限普通构造，沿4218定义
$$
\alpha=c+q_*,\quad
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,
$$
$$
H_P=2m\alpha-ct,\quad A_T=\alpha^2-c/2,\quad
P_{\rm tan}=\alpha^3-\tfrac32c\alpha+c/2,
$$
$$
\rho_2=-d_P/(3V),\qquad
\rho_3=-(3H_P\rho_2+P_{\rm tan})/(3V).
$$
再记
$$
A_1^g=\frac{S_A}{2\mathcal Dq_*},\qquad
h_1=\frac{H_\Delta}{\mathcal D}-A_1^g,
$$
$$
c_4=\frac{3mq_*^2}{2\mathcal D},\quad
c_5=\frac{3q_*^2}{2\mathcal D}
\{2m(A_1^g+\beta-2h_1)+\alpha\},
$$
$$
\rho_4=-\frac{3H_P\rho_3+3m\rho_2^2+3A_T\rho_2+c_4}{3V},
$$
$$
\rho_5=-\frac{3H_P\rho_4+6m\rho_2\rho_3
+3A_T\rho_3+3\alpha\rho_2^2+c_5}{3V}.
\tag{30}
$$
所有分母都是whole p0旧单位，不反rho2或其它新头。

从(23)(28)形成实际A的epsilon²查询及其迹坐标
$
Q_{A,2}=G(k_2+\alpha_gk_1+\delta_gk_0),\qquad
Z_2=\kappa Q_{A,2},
\qquad
\mathcal H=(Z_2+aGk_0)/Y_B^*\pmod{T^6}.
$
这里Z2是迹贡献，不能与QA,2互换。4218(7)的mathfrak k=κG及4225(18)(22)
已经区分这两量；原4276转写漏κ已由4281更正，完整来源与影响见文首链接。
YB*(0)=1，所以它的逆就是长度6的有限几何和。
置
$$
z^{(0)}=0,\quad
z^{(r+1)}=
\frac{\mathcal H-\sum_{j=2}^5\rho_j(z^{(r)})^j}{q_*}
\pmod {T^6},\qquad r=0,\ldots,4.
\tag{31}
$$
这是固定五次有限公式，不是执行或调用一个旧数学入口。
最后
$$
Y_C^*(T)=[\,tY_B^*+Y_B^*z^{(5)}\,]_{\le5},
\qquad v_C^*=K^{-1}\operatorname{coef}Y_C^* .
\tag{32}
$$
因右边所有操作数都已在有限六维环境中，
第二整列没有新代数坐标。

完整普通误差如下。
对实际\(z=\Delta/Y\)，令
$$
E_{\rm ser}=q_*z+\sum_{j=2}^5\rho_jz^j-\mathcal H,
$$
$$
D_r=\sum_{j=2}^5\rho_j\sum_{i=0}^{j-1}z^{j-1-i}(z^{(r)})^i\in(T).
$$
则
$$
z-z^{(r+1)}=q_*^{-1}E_{\rm ser}
-q_*^{-1}D_r(z-z^{(r)}).
\tag{33}
$$
递推实际乘子
\(A_0=0,B_0=1\)，
\(A_{r+1}=q_*^{-1}(1-D_rA_r)\)，
\(B_{r+1}=-q_*^{-1}D_rB_r\)，
给z-z5=A5Eser，因为B5z属于(T6)。
反向是同一个有限差商
$$
E_{\rm ser}=
\left(q_*+\sum_{j=2}^5\rho_j
\sum_{i=0}^{j-1}z^{j-1-i}(z^{(5)})^i\right)(z-z^{(5)}).
\tag{34}
$$
括号常项q*旧unit，逆仍是有限几何和。

4218(11)(12)把Eser六个系数普通双向返回原P0至P5；
其中真实P5费
$$
-\frac{6mq_*^2\delta^4}{\mathcal D}R_C T^5
=\frac{6mq_*\delta^3}{\mathcal D}e_2T^5
-\frac{6mq_*\delta^5}{\mathcal D^2}E_\Sigma T^5
\tag{35}
$$
完整保留，
\(E_\Sigma=S_A-q_*H_\Delta-\mathcal D\rho_2\)。
用YB*替实际Y的新增费用正是(29)。

所以固定权参数及第一实际位置后，
所有可能的第二位置都已经通过同一原P方程
被(32)唯一决定；没有选三次的某一根。
4212原第二点的首一三次仍是必要后果，
本篇不再把它作为独立扩张乘3。

## 11. lambdaC在有限后付款；全部RNC与两自项保留

对i=B,C记
$$
\lambda_i=(v_i^*)_5,\quad x_B^*=(v_B^*)_4/\lambda_B,\quad
x_C^*=(v_C^*)_4/\lambda_C .
$$
实际最后坐标是
$$
(v_B)_5=1/d_A(x),\qquad (v_C)_5=t/d_A(y).
$$
(29)(33)给两列全部差，
所以lambdaB、lambdaC均由实际旧单位的有限误差运输付款。
例如
$$
1-d_A(x)\lambda_B=-d_A(x)(\lambda_B-(v_B)_5),
$$
$$
1-\frac{d_A(y)}t\lambda_C
=-\frac{d_A(y)}t(\lambda_C-(v_C)_5).
\tag{36}
$$
原逆见证若带误差，右边再加原见证误差；
不能在未有限的裸参数环中先把lambdaC默认为可逆。

现在只在已经有限的(22)环境局部化lambdaB/C等恢复像，
长度不增长。
定义原八个Veronese行
$$
H_{i,j}=(v_i^*)_j\lambda_i^{4-j}-(v_i^*)_4^{5-j},
\quad i=B,C,\quad j=0,1,2,3,
$$
$$
E_i^{\rm col}=\sum_{j=0}^3\frac{H_{i,j}}{\lambda_i^{4-j}}E_j .
$$
于是字面
$$
v_i^*=\lambda_i v_{\rm hom}(x_i^*,1)+E_i^{\rm col}.
\tag{37}
$$
其余两坐标完全相同；这保全部nil而非仅点集。

原x−y单位通过两列差支付xB*−xC*；
xB*、xC*本身均不取逆，0仍表示simple无穷远。
常项实际身份为
$$
1=\lambda_Bd_A(x_B^*)-q_0H_{B,3}/\lambda_B,\qquad
t=\lambda_Cd_A(x_C^*)-q_0H_{C,3}/\lambda_C .
\tag{38}
$$

令
$$
Q_i=K(v_i^*,v_i^*),\qquad R_\ell^*=G\ell-K(v_B^*,v_C^*).
$$
由于原曲线自极，而非凭自由Gram设零，准确有
$$
Q_i=2\lambda_iK(v_{\rm hom}(x_i^*,1),E_i^{\rm col})
+K(E_i^{\rm col},E_i^{\rm col}).
\tag{39}
$$
两个self项和真实BC仍同点保留。
不能在八H尚未加入时把Qi删掉。

## 12. 同一D、F、mean与全部25原余源

保
$$
r_{2C}=E_\Sigma/(\kappa q_*).
$$
以规范五活动行顺序A0,A1,A2,B,C，完整Gram差为
$$
G_{\rm geom}-G_*=
r_{2C}(E_{2C}+E_{C2})
-\frac{R_\ell^*}{G}(E_{BC}+E_{CB})
+\frac{Q_B}{G}E_{BB}+\frac{Q_C}{G}E_{CC}.
\tag{40}
$$
这是4225的实际式；C二jet费和两个self都保。
所有Dop、dvec、F_act随这个完整差运输，
不把F_act=F从未商原环中提前删去。

实际规范五行及算子仍是
$$
\begin{aligned}
T_0&=(0;1;t),\\
T_1&=(q\epsilon^2;\beta\delta;(1+t\beta)\delta),\\
T_2&=(q\epsilon+s\epsilon^2;H_B/\kappa;H_C/\kappa),\\
T_B&=(1+\beta\delta\epsilon+(H_B/\kappa)\epsilon^2;0;\ell),\\
T_C&=(t+(1+t\beta)\delta\epsilon+(H_C/\kappa)\epsilon^2;\ell;0).
\end{aligned}
$$
这里kappaq=q*delta、kappa²s=SA均保(24)原差。
对X=(X0,X1,X2;XB;XC)，
$$
\tau X=aX_0+\kappa X_2+bX_B+cX_C,
$$
$$
D_{\rm op}X=aX_0T_0+\kappa(X_0T_2+X_1T_1+X_2T_0)
+bX_BT_B+cX_CT_C,
$$
$$
\boldsymbol d=D_{\rm op}1,\qquad F_{\rm act}=\tau\boldsymbol d/2.
\tag{41}
$$
原P/N/mean逐字用
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((\boldsymbol d-F_{\rm act})X^2)
-\tau X\,\tau(\boldsymbol dX)+F_{\rm act}(\tau X)^2
+\tfrac14\tau(XD_{\rm op}X),
$$
$$
\boldsymbol E=
aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2D_{\rm op}\boldsymbol d-2\boldsymbol d^2+4F_{\rm act}\boldsymbol d.
\tag{42}
$$

在同一有限环境中继续保4225的全部25行：

1. 七原低余式PB、PC、NB、NC、kappaE2、EB、EC；
2. 两列八个HB,j/HC,j；
3. 真实BC一行Rell*；
4. 完整P6至P13八行；
5. 完整N8一行。

全部原trace、Gram、幅度、germ和essential定义同时保留。
4222非恒等零纯权ordinary后果可继续作冗余原源，
不用它另取一个未知头。

正向这些行由原高P/N及(19)(27)(33)返回。
反向先用(37)(40)返回真实K/Gram，
再用(33)(34)返回P0至P5，用(27)按顺序返回N0至N7。
两个真实节点的齐次评价及xB*−xC*旧unit，
按4225(28)(30)返回N9/N10与P14/P15。
因此25行保的是完整原P16/N11/五mean的同点相容；
不是只用数量或有限性替代原方程。

节点倍率也仍为真实幅度：
$$
Q_*^{\rm hom}(1,x_B^*)=(G/\lambda_B)T_B+\eta_B,\quad
Q_*^{\rm hom}(1,x_C^*)=(G/\lambda_C)T_C+\eta_C,
$$
$$
\eta_B=(Q_Be_B-R_\ell^*e_C-Q_*(E_B^{\rm col}))/\lambda_B,
$$
$$
\eta_C=(Gr_{2C}\epsilon^2-R_\ell^*e_B+Q_Ce_C
-Q_*(E_C^{\rm col}))/\lambda_C .
\tag{43}
$$
尤其C式的Gr2C epsilon²不可省。
P、N节点倍率分别是同一G/lambda的三次、二次，
不能混成未归一v查询的倍率。

## 13. 9240计数的严格Artin顺序

把第2节纯基分成有限个局部Artin块。
在各块先加(7)的完整二次，再作原纯支持局部化；
所得总长不超过770。
再按真实A两个CRT块，总长不超过1540。

每个非零局部块：
先由(13)选一个单位Theta图；
再由(20)选一个单位RA(j)图；
随后只添(22)的一个首一六次。
此时初始自由秩6，故全部块合计长度不超过9240。

接着才作Z、d_A(x)、delta*、lambdaB/C等原有父见证的局部化。
有限Artin环的局部化是若干局部块的直积，因此长度不增加。
再加全部25行、其它原定义及支持，只取商或继续这样的局部化。

(23)(28)(32)说明其余每个规范坐标都已是这个环中的元素。
因此没有再乘kappa、theta、germ、第二列或第二位置的次数。
这也是4212旧18界在此变为6的严格理由：
旧18尚未使用后来完整P0至P5唯一YC及N6/N7的整列来源。

整个过程先有限再局部化；
从不在一个可能正维的裸底环上用任意局部化声称有限自由。
也不通过“纤维集合有限”推断ordinary环有限。
所有关系均为原多项式、有限逆、首一扩张或Artin块的实际操作。

## 14. 新n单位对应的两个实际高P/N输入头

4272已经在whole p0支付n=b+c。
它还由完整BC/Qpair费用支付npos，未支付其中任何单个加项。
设4257同一固定K的位置多项式W,Wf、D_d、Q_A、Phi满足
$$
\det K\,\Phi=s_0W^2-2q_0WW_f-2q_0^2D_dQ_A,
$$
$$
a_{\rm pos}=-\frac{2q_0^2D_dQ_A}{\det K\,\Phi},
\qquad n_{\rm pos}=1-a_{\rm pos}.
$$
则字面
$$
\boxed{\det K\,\Phi\,n_{\rm pos}=W(s_0W-2q_0W_f).}
\tag{44}
$$
W、detK、Phi以及npos均为同p0已付单位，
因此整个组合Zpos=s0W−2q0Wf是单位。
这里不把s0W或Wf单项付款。

同一4257原低/位置身份给
$$
\boxed{S_A-2q_*H_\Delta
=-\frac{4VL\,Y_FF\,n}{m^2},\qquad Y_F=1-mF/V.}
\tag{45}
$$
右侧各项的whole p0逆均已有原证书。
因此SA−2q*HDelta、以及
$$
h_1=-\frac{S_A-2q_*H_\Delta}{2\mathcal Dq_*}
$$
都是同图单位。
它们用于后续真正高P/N相容时，不增加(1)的扩张次数。

未取商时(44)(45)继续保4257的Bcal/Qpair/Rell和所有实际低费。
若Zpos*=恢复像，则逆只用
\(1-eZpos^*=(1-eZpos)+e(Zpos-Zpos^*)\)运输。
不以位置紧式替代其原父费用，也不迁这些头到Dcal0或一般p非零图。

## 15. 普通回返的统一有限规则与尺度

每次把实际坐标v换成恢复值v*，对实际多项式逐变量用
$$
F(v)-F(v^*)=\sum_i(v_i-v_i^*)\mathfrak D_iF.
\tag{46}
$$
D_i是逐单项式有限几何和；
逆元使用完整两操作数
$$
u^{-1}-u_*^{-1}=-u^{-1}(u-u_*)u_*^{-1}.
$$
若原逆只有见证\(1-e_uu=\epsilon_u\)，则
$$
1-e_uu_*=\epsilon_u+e_u(u-u_*).
\tag{47}
$$
每个epsilon都携带既成原源乘子，
不能只写一个同名“已付”标签。

对真实N的完整回返可字面用
$$
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G_*}(Q_*)
=N_{G_{\rm raw}-G_*}(Q_*)
+B_{G_{\rm raw}}(Q_*,Q_{\rm raw}-Q_*)
+N_{G_{\rm raw}}(Q_{\rm raw}-Q_*).
\tag{48}
$$
同一trace下N对整个Gram线性，故Dop/dvec/F_act同步包含在内。
trace差另用(46)。
P保完整三次Taylor，
$$
P(X+E)-P(X)=DP(X)E+\tfrac12D^2P(X)[E,E]+P(E),
$$
mean保(42)全部二次交项，包括kappaT1²。
因此任何nil厚度都没有通过先设某个jet为零而丢失。

(9)至(23)的κ是规范trace参数。
返回原lambda_g、原u_raw与物理gamma/omega时，
使用4212和4247/4254已列的同一代数同构与齐次倍率；
原查询是实际曲线列的同一回拉，
不把未归一\(U^{\mathsf T}Kv\)直接冒作原P/N查询。
G始终是原sigma gamma²，不自由另选sigma或gamma。
本篇没有以κ=1或sqrtκ作快捷规范。

完整原坐标若还包含这些未计自由尺度，
应留在原定义环境中，不把它们也称为9240维。
(1)描述的是所有上列规范参数、整查询、位置及germ比值的实际像，
同时保原全部方程，不是删除尺度后宣称原图排空。

## 16. 与既刊结果的差别及未完成边界

4212的固定RA/content1及六次位置图在本篇只引用，
不冒称重新发现。
4218/4225的两列唯一恢复、完整25行及所有节点费用也原样沿用。
新增内容是把这些真实高源与4271完整纯Artin基连接，
明确吸收theta/kappa、整第二列与原germ的次数，
从而得到完整规范核心9240，而非旧相对位置36。

后续仍须在这个同点有限环境加入并使用全部剩余高P/N、
八列曲线、真实BC及原essential条件。
其中P6至P13、N8和真实列相容均未因本篇计数而自动为零。
若将来准备新的有限数学输入，必须保这些真实原源和全部厚度；
不能把旧4215七pure或4233二十位置子式换坐标后重新执行。

本篇没有注册数学FIRST，没有重算结果式，
没有输出未知系数或因式分解。
结论是完整ordinary恢复及有限规范环境，
不是整个p0或整311的最终排除。
