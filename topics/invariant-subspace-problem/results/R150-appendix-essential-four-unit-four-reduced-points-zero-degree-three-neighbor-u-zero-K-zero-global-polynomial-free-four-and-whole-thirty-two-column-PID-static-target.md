# R150：K 零面的整 Q[n] 首一四元模型与全三十二列 PID 普通目标方案

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明与静态输入方案；零数学执行、零导入、零 AST、零试目标。**

本文只处理已经固定的三邻、m≠0、活动 K4、u=0、真实分歧及整 κjet 图中的原 D 多项式 K=0 面。新的目标是整个 n 参数环的八来源必要商，不是再次求一个泛 Q(n) 的必要参数多项式。旧 3971、4049、4075 等未返尾均不在此输入中。

本文完成两件事：

1. 将已成的初始 free4 模型改成真正 Q[n] 上逐次首一的模型，并写出全部新增定义误差；
2. 固定全八来源、全三十二列、完整 PID 模及唯一支持目标的数学定义。先由完整商计算其实际 Q 长度 δ，再只检验字面 S^δ；不假定 S^4 足够，不按结果改变支持或目标。

本篇不提供源码，也不登记或执行 FIRST。下述资源及阶段仅为待根统一决定的静态方案。

## 1. 原范围、记号和已经完成的来源

记
$$
d=1-n,\qquad R=2n-1,\qquad c=3-2n.
$$
这里 c 是原 n 的多项式，不是某个 simple 点权。整个当前 u=0 图中 n,d,R,c 已由原普通证书支付；α、z、h=4nβ-c、真实 C 与 J 的单位也有此前的原来源。

直接依赖：

- 4063：[真实最高 P/N、D mean 与 Jp 的全图普通付款](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-highest-PN-D-mean-Jp-unit-and-P13-linear-scale-recovery.md)，blob **399de54313590a7c3339b06689ed4e71255c4541**，特别 §2(3)–(8)、§6(23)–(24)。下面 §6 明列 Jp 到参数 J 的完整误差，绝不与 Jop 或别图几何 J 混用。
- 4090：整 κ 的真实一次恢复、全部 mean 和未取商矩费用，blob **4ba94597ce64480e9c8c461f0c4a5bd43e7932bb**。
- 4093：八个实际值、完整 N/P、同 m 与真实 K 匹配，blob **48d15652419fe9a4f3888b97083805051ad6542e**。
- 4101：整个 K=0 的倒坐标二次和全部原误差，canonical blob **05887b8e7774acfcc8055f9f71482d43b83a3690**。
- 4104：由新 Eκ 与真 N0 得到的非零必要 n 多项式，blob **b27d70d42056753dea67bef1913a97e45572297a**。本文只引用其已证明的非零性与 ordinary 身份，不重新计算它。
- 4106：x、W 的全基初始 free4 与八来源正乘，blob **608e337bc1934d9f2d3f8f372cc796c07fa9fd5d**。
- 4109：三个真实 mean 的 6/7/7 权重接口，blob **97f187332044e6b6c9c7dc5da6641184edf6eead**。

整 h 单位的准确原来源为
**R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md**，
blob **95312e0968ed13bf8be8c6863082aa1ca93f37af**。它不是 β=0 的条件付款。

所有原尺度、实际三个邻点、原五列和原固定 K 继续保留。下述有限代数是一个必要模型，不是任意点都可实现的物理参数化。

## 2. 已成 x、W 模型

置
$$
U_d=d^2+3d-1,\qquad V_d=2d^2+2d-1,
$$
$$
B_K=2d^3-d^2+3d-1,\qquad
H_\infty=8n^4-16n^3+32n^2-30n+9.
$$
4101、4106 的实际坐标为 x=T^{-1}、W=x^2z。独立呈示保留
$$
\epsilon_x=Tx-1,\qquad \epsilon_W=W-x^2z.
$$
其初始两首一式为
$$
q_x=x^2+\frac{2B_K}{d}x+\frac{H_\infty}{d},
$$
$$
q_W=W^2-E_xW-F_x,
\tag{1}
$$
其中
$$
A_x=U_d+3d^2x,\qquad B_x=-V_d-2d^2x,
$$
$$
E_x=\frac{3(B_x^2+2dRA_xx-nRB_xx)}{8n^3R^2},
\qquad
F_x=\frac{dcA_x^2x}{16n^6R^2}.
\tag{2}
$$

原恢复误差准确为
$$
E_\alpha=2n^2cRx\alpha-cA_x,\qquad
E_\beta=2ncRx\beta-cB_x.
\tag{3}
$$
这些量、q_x、q_W 的完整来源已由 4101、4106 返回原 K、q_z、ν1 及定义误差。本篇不把它们只当零点上的等式。

特别 H∞ 的整个零面没有付款，不可把它放入旧单位支持。

## 3. 全 Q[n] 的两个真正首一关系

定义
$$
X=dx,\qquad L=8n^3R^2d,\qquad Y=LW,
$$
并在未取定义商时保
$$
\epsilon_X=X-dx,\qquad \epsilon_Y=Y-LW.
$$
现在写
$$
A=U_d+3dX,\qquad B=-V_d-2dX.
\tag{4}
$$
这里 A、B 是明确的多项式；B 不是活动点名，也没有被倒掉。

定义
$$
Q_X=X^2+2B_KX+dH_\infty,
\tag{5}
$$
$$
\widetilde E=3dB^2+6dRAX-3nRBX,\qquad
\widetilde F=4cR^2d^2A^2X,
$$
$$
Q_Y=Y^2-\widetilde E\,Y-\widetilde F.
\tag{6}
$$
直接逐项乘回有
$$
Q_X=d^2q_x,\qquad
\widetilde E(dx)=LE_x,\qquad
\widetilde F(dx)=L^2F_x,\qquad
Q_Y=L^2q_W
\tag{7}
$$
在坐标定义商中成立。两式均首一，系数全部属于 Q[n]。

其未取商普通误差为
$$
Q_X-d^2q_x=\epsilon_X(X+dx+2B_K),
\tag{8}
$$
以及令
$$
\Delta_X f=\frac{f(X)-f(dx)}{X-dx}
$$
表示有限多项式差商，则
$$
\begin{aligned}
Q_Y-L^2q_W
={}&\epsilon_Y\bigl(Y+LW-\widetilde E(X)\bigr)\\
&-\epsilon_X\bigl[LW\,\Delta_X\widetilde E+
\Delta_X\widetilde F\bigr].
\end{aligned}
\tag{9}
$$
没有倒 εX、εY 或任一新头。

所以
$$
\mathcal B_{\mathbb Q[n]}
=\mathbb Q[n,X,Y]/(Q_X,Q_Y)
\tag{10}
$$
是 Q[n] 上真正的自由四元代数，基为
$$
1,\quad X,\quad Y,\quad XY.
\tag{11}
$$
先除 Y 的首一二次，再除 X 的首一二次即可得到该完整基。若先将 Etilde、Ftilde 对 QX 取余，必须同时保留其普通余商；这只是同一个理想的生成元替换。

(10) 不局部化于 H∞，也不局部化于 X、Y 或它们的范数。物理支持稍后用一个固定正幂目标处理。

## 4. 三个原坐标的共同正乘

置
$$
D_*=2n^2RX,\qquad
a_*=dA,\qquad b_*=ndB,\qquad z_*=\frac{ndY}{2}.
$$
在坐标定义商内准确为
$$
\alpha=\frac{a_*}{D_*},\qquad
\beta=\frac{b_*}{D_*},\qquad
z=\frac{z_*}{D_*^2}.
\tag{12}
$$
这只用于解释。实际输入以下式正乘形成，不在裸 (10) 中取 D* 逆。

令
$$
\mathcal R_\alpha=D_*\alpha-dA,\qquad
\mathcal R_\beta=D_*\beta-ndB,\qquad
\mathcal R_z=D_*^2z-\frac{ndY}{2}.
$$
从 (3) 逐项得到
$$
\mathcal R_\alpha=
\frac d cE_\alpha+\epsilon_X(2n^2R\alpha-3d^2),
\tag{13}
$$
$$
\mathcal R_\beta=
\frac{nd}{c}E_\beta+\epsilon_X(2n^2R\beta+2nd^2),
\tag{14}
$$
$$
\mathcal R_z=
4n^4R^2\epsilon_X(X+dx)z
-4n^4R^2d^2\epsilon_W-\frac{nd}{2}\epsilon_Y.
\tag{15}
$$
唯一显示的 c 分母是已付原单位，可先整体正乘 c。

对权重 wt(α,β,z)=(1,1,2)，设
$$
f=\sum f_{ijk}(n)\alpha^i\beta^jz^k,\qquad i+j+2k\le w,
$$
且其系数分母只含原 n、R 的幂。令 μf 为这些实际系数分母的首一最小公倍式；必须保存每个分母和 μf/den 的精确乘回。

定义真正的多项式
$$
\mathcal T_w(f)=
\mu_f\sum f_{ijk}(n)
a_*^ib_*^jz_*^kD_*^{\,w-i-j-2k}.
\tag{16}
$$
其系数在 Q[n]。μf 仅由这一个完整 f 的系数确定，不是根据后续秩或余量选择。

令 Dj(s,t)=Σell=0^(j-1) s^(j-1-ell)t^ell，D0=0。逐单项有
$$
\begin{aligned}
&(D_*\alpha)^i(D_*\beta)^j(D_*^2z)^k-a_*^ib_*^jz_*^k\\
={}&\mathcal R_\alpha D_i(D_*\alpha,a_*)
(D_*\beta)^j(D_*^2z)^k\\
&+\mathcal R_\beta a_*^iD_j(D_*\beta,b_*)
(D_*^2z)^k\\
&+\mathcal R_z a_*^ib_*^jD_k(D_*^2z,z_*).
\end{aligned}
\tag{17}
$$
乘 μf fijk D*^(w-i-j-2k) 后求和，就是
μf D*^w f−Tw(f) 的完整普通来源。所有指数非负。

## 5. 固定八个真实来源

采用已经完成的 4109 三 mean 接口与 4093 的五个同 m 值，固定顺序为
$$
f_0=F_L,\quad f_1=F_Q,\quad f_2=F_T,
$$
$$
f_3=\mathsf N_0,\quad
f_4=\mathsf N_v-\mathsf N_e,
$$
$$
f_5=\mathsf P_0-2z^2\mathsf N_v,\quad
f_6=\mathsf P_v-2z(1-2nz)\mathsf N_v,\quad
f_7=\mathsf P_e-2z\mathsf N_v.
\tag{18}
$$
全部原定义沿上述两个准确 blob；没有只抽几个系数另造代理条件。

固定足够的权重为
$$
(w_0,\ldots,w_7)=(6,7,7,16,15,20,19,18).
\tag{19}
$$
令
$$
F_i=\mathcal T_{w_i}(f_i).
\tag{20}
$$
先完整形成全部八个 f_i、它们的实际系数分母、全部 μ_i 付款及 (17)，再进行四基约化。

这里 A_q=4nβ−2n−1，A_2 是原 M2 的 b² 系数，不是节点名。4109 的完整普通桥包括
$$
E_\kappa/n^2=2nL_\eta F_L-A_qF_Q,
\qquad
L_\eta F_T=h\mathscr E_2+\frac{A_2}{2}F_Q.
\tag{21}
$$
其余三 mean 变换和 κ 一次误差完整保留。h、Lη 的反向只用真实旧单位付款；没有倒 ell、ell2 等新线性系数。

五节点值的原同 m 来源仍保
$$
\mathsf T_m=\mathsf N_v+4m^3L_\eta^3z
\tag{22}
$$
以及 4093 的六节点反向表。m 是同一个实际物理尺度，并非另选的立方根。

## 6. 固定支持，不反未知范数

下面给一个事前固定、仅含真实旧单位的支持。所有表示先保实际多项式及 (17) 的差，不能只取四基规范代表后宣布它为旧单位。

### 6.1 参数 J 的准确同图原证书

4063 的图是同一三邻、活动完整 K4、u=0、真实零点分歧图，尚未添加本篇 K=0；因此可在这里限制。该篇的
$
M=M^\triangle+\delta(pe_D^{\mathsf T}+e_Dp^{\mathsf T}),\quad
p_D=0,\quad p_i=v_iK(\bar v(t_i),\bar v_5)/\kappa_i
$
全部由真实固定 K 和原幅度给出。这里的 p_i 是真实最高行，不是前面新引入的自由参数。设
$
\mu_p=\tau p,\quad J_p=2\mu_p^2-\tau p^2,\quad
\sigma_{3,p}=\prod_{i=A,B,C}p_i,\quad
\Lambda_\triangle=\tau(D_\triangle\mathbf1),
$
$
C_p=\sum_i p_i-2\mu_p,\quad
V_p=\Lambda_\triangle-R\delta\mu_p,\quad
W_p=n\sigma_{3,p}\Lambda_\triangle.
$
各 p_i 由实际 K4 边、旧尺度支付。g_D 的付款来自真实
$\gamma=\lambda_{\rm sc}^2\gamma_w^2\delta g_D$，并保该定义误差；$\Lambda_\triangle$ 的付款是4063(8)的 Nw/原矩正乘身份。因此 Wp、gD 都是同图旧单位。

4063(23)–(24)准确为
$
1=\frac{C_pV_p}{W_p}J_p+\mathcal T_p,
$
$
\begin{aligned}
\mathcal T_p={}&
\frac{4F_M}{\lambda_{\rm sc}^3W_p}\widehat F_{P,15}
-\frac{2\mu_p}{\lambda_{\rm sc}^3W_p}\widehat F_{H,10}
-\frac{\mu_pC_p}{\delta W_p}E_D\\
&+\frac{2\mu_p(1+2\epsilon_m)\epsilon_0^2
-4F_M\epsilon_0^3}{\lambda_{\rm sc}^3W_p}.
\end{aligned}
\tag{J1}
$
这里 $\widehat F_{P,15},\widehat F_{H,10}$ 是完整物理最高 P/H 的真实系数，$E_D$ 是原 D mean；$\epsilon_0$、$\epsilon_m$ 是真实非邻及均值定义误差。平方、立方及混合项全部保留，不把机器的命名商身份冒作未取商身份。

为明确运输，令 $T_i=\alpha+\beta v_i+v_i^2-v_i$、
$\varepsilon_i=p_i-g_DT_i$，
$\mu_a=\tau_\triangle T$、
$J_a=2\mu_a^2-\tau_\triangle T^2$。原尺度和插值定义给全部 $\varepsilon_i$；4090§9(39)–(41)给
$
\begin{gathered}
m_1=\tfrac12-dt,\quad m_2=\tfrac12+r_2-dt^2,\quad
m_3=\tfrac12+r_3-dt^3,\\
r_2=E_w/(4m^2),\qquad r_3=(2C_w+3mE_w)/(8m^3),\\
m_{j+3}=(1+u)m_{j+2}-\sigma m_{j+1}+zm_j,\\
\sigma-2nz=u+2(1+u)r_2-2r_3+
2dt[\sigma-(1+u)t+t^2].
\end{gathered}
$
因此
$
\mu_a=n\alpha+(\beta-1)m_1+m_2,
$
$
J_a=2\mu_a^2-
\{m_4+2(\beta-1)m_3+[(\beta-1)^2+2\alpha]m_2
+2\alpha(\beta-1)m_1+n\alpha^2\}
$
与 $J=R(n\alpha^2+\alpha\beta+z/2)$ 的差是上述原源的有限多项式差。没有反新参数。

准确未取商差为
$
\boxed{
\begin{aligned}
\Delta_J:=J_p-g_D^2J={}&
4g_D\mu_a\tau\varepsilon+2(\tau\varepsilon)^2
-2g_D\tau(T\varepsilon)-\tau(\varepsilon^2)\\
&+g_D^2(J_a-J).
\end{aligned}}
\tag{J2}
$
将 (J2) 代 (J1)即得
$
\boxed{
1=g_D^2\frac{C_pV_p}{W_p}J+
\mathcal T_p+\frac{C_pV_p}{W_p}\Delta_J.}
\tag{J3}
$
这是本篇支持中 J 的全原付款。Jop=$\beta b+\omega$ 从未由此付款；裸初始四元代数也没有因 (J3) 自动添加 J 的逆。

### 6.2 同三真实邻值的差与 D 边乘积

令
$$
p(v)=v^3-v^2+2nzv-z,\qquad T(v)=\alpha+\beta v+v^2-v.
$$
记
$$
D_{\rm sep}=-4+(4n^2+36n-27)z-32n^3z^2.
$$
普通展开给 $\operatorname{disc}(p)=zD_{\rm sep}$。设同三个实际邻值的
$
p_{\rm act}(v)=\prod_i(v-v_i),\qquad
\Delta_v=\prod_{i<j}(v_i-v_j),\qquad
\epsilon_{\rm sep}=\operatorname{disc}(p_{\rm act})-zD_{\rm sep}.
$
实际各差由三邻原矩/Lagrange 证书支付。$\epsilon_{\rm sep}$ 沿判别式对三个系数的固定有限差商，由上面的 u、$\sigma-2nz$ 和实际 z 定义误差返回。因此字面
$
\boxed{
1-\frac{z}{\Delta_v^2}D_{\rm sep}
=\frac{\epsilon_{\rm sep}}{\Delta_v^2}.}
\tag{S1}
$
这是同三个真实邻值的普通来源，保原分拆厚度；没有选择根或在裸参数环倒一个判别式范数。

定义实际三个 D 边的对称乘积
$$
\begin{aligned}
P_T={}&\alpha^3+(\beta-4nz)\alpha^2\\
&+z[4n^2z+2n\beta^2-(2n+3)\beta+1]\alpha\\
&+z\beta(\beta-1)^2+z^2(2n\beta-R).
\end{aligned}
\tag{23}
$$
由原 p 的三个基本对称式直接展开得
PT=∏i T(vi)。这是三个真实已付 K4 边的乘积，不是一个未知范数被当作单位。该多项式权重至多5。

### 6.3 三角行核行列式的正乘和真实边付款

令 Ktri 为4093(15)的完整三阶对称核矩阵，写
$
a=-d/(2n),\qquad j=\beta b+\omega,\qquad
\omega=z/2+\alpha(Rn\alpha+R\beta-d^2/n),
$
$
u_0=\frac{4(j-b)}R,\quad
u_1=2a+\frac{2(2n+1)b-8nj}R,\quad
u_2=-4a-\frac{8nb}R+\frac{16n^2j}R.
$
则准确
$
K_{\rm tri}=
\begin{pmatrix}
u_0&u_1&2a\\
u_1&u_2&2j/z\\
2a&2j/z&4(2nj-b)/(zR)
\end{pmatrix},
$
$
\boxed{
\begin{aligned}
F_\triangle(b):=z^2\det K_{\rm tri}
={}&\frac{4z(2nj-b)}R(u_0u_2-u_1^2)-4u_0j^2\\
&+8au_1jz-4a^2u_2z^2.
\end{aligned}}
\tag{S2}
$
所以 z²det Ktri 是系数只含旧 n、R 分母的真实多项式。给 b 权1，j 权≤2，三个 u 权≤2；(S2)首项权≤8，其余三项权≤6。这直接给权≤8，且对 b 次数≤3，未利用一次计算猜测消项。

记4093实际 κ 头与分子为
$
L_\eta=4ndRC,\qquad
W_\eta=R\{2d^2z(c-4n\beta)+ncR[z(1-4\beta)-2d\alpha^2]\}.
$
它们的权分别≤2、≤3。若 $F_\triangle(b)=\sum_{j=0}^3F_jb^j$，(24)的无逆定义是
$
\boxed{
I_{\rm tri}=\sum_{j=0}^3 F_jL_\eta^{3-j}W_\eta^j
=L_\eta^3z^2\det K_{\rm tri}(W_\eta/L_\eta).}
\tag{24}
$
原 $L_\eta b-W_\eta$ 与 (24) 的差按4093(7)的三次有限差返回。每个 $F_j$ 权≤8−j，故 (24)权≤14；没有反 b、j、z 或未知行列式。

现在以实际三根评价矩阵 V 的行 $(1,v_i,v_i^2-v_i)$ 计算。其行列式平方字面为 $\Delta_v^2$。设
$\Gamma_{ij}=L_{ij}/\gamma_{\rm Gr}$ 为同一实际物理三角 Gram 除以4093§6的已付共同尺度；其三个对角字面为0，各非对角仍为旧 K4 单位。保留
$E_K=VK_{\rm tri}V^{\mathsf T}-\Gamma$ 的全部矩、λ/Jop、κ及真实 K 匹配误差，则
$
\Delta_v^2\det K_{\rm tri}
=\frac{2L_{AB}L_{AC}L_{BC}}{\gamma_{\rm Gr}^3}
+\epsilon_{\det},
\tag{25}
$
其中 $\epsilon_{\det}$ 是对三行依次作
$\det A-\det B=\sum_i\det(B_1,\ldots,B_{i-1},A_i-B_i,A_{i+1},\ldots,A_3)$
的字面有限差。E_K 的普通回填由4090(39)–(48)、4093(7)、(30)–(31)给出，未删除第三条实际边。

乘 $L_\eta^3z^2$ 并加 (24) 的 κ 差后，Itri 与
$2L_\eta^3z^2L_{AB}L_{AC}L_{BC}/(\gamma_{\rm Gr}^3\Delta_v^2)$
之差完整在原理想中。后者是已逐项支付的真实单位乘积；Lη的参数像再用其真实 C_a 差回填。这就是 Itri 的普通付款，绝不是把一个未知参数范数认作单位。

最后 Nv 的单位来自 (22)：
$$
1=-\frac{\mathsf N_v}{4m^3L_\eta^3z}
+\frac{\mathsf T_m}{4m^3L_\eta^3z}.
\tag{26}
$$
其权重至多15，分母全是已付实际单位。

固定字面支持为
$$
\begin{aligned}
S={}&ndRc\,XY\,
\mathcal T_1(\alpha)\mathcal T_1(h)
\mathcal T_2(C)\mathcal T_2(J)\\
&\cdot\mathcal T_4(D_{\rm sep})
\mathcal T_5(P_T)
\mathcal T_{14}(I_{\rm tri})
\mathcal T_{15}(\mathsf N_v).
\end{aligned}
\tag{27}
$$
这里 C=cα−4nz、J=R(nα²+αβ+z/2)。全部 μ 因子按 (16) 保存实际旧分母付款。

X 由 x 的原逆返回，Y=8n³R²d x²z 由原单位返回。α、h、C、J 的来源准确沿当前全图已刊结果。β、B、H∞、Jop、内部 b、新 mean 头均不列入支持。

(27) 中出现的两个对称乘积只作正乘目标，并附 (23)、(25) 的真实原单位来源；初始代数没有执行这些元素或其乘法范数的逆。

## 7. 全三十二列与真正的 PID 模

对 i=0,…,7，按固定基顺序 (11) 形成全部
$$
F_i,\quad XF_i,\quad YF_i,\quad XYF_i.
\tag{28}
$$
每列都先记录完整普通首一除法
$$
b_jF_i=\sum_{\ell=0}^3M_{\ell,ij}(n)b_\ell
+A_{ij}Q_X+B_{ij}Q_Y.
\tag{29}
$$
所有矩阵项 Mℓ,ij属于 Q[n]，没有 Q(n) 主元分母。

记全4×32矩阵为 M。由于 (10) 真为全基自由四元，M 的 Q[n] 像恰好是八 F_i 在 B 中生成的理想；不是只保八个向量的线性包。

固定使用全部32列的扩展列 Hermite。必须保
$$
MV=H,\qquad HT=M
\tag{30}
$$
的两向完整变换，或者等价的全32列可逆多项式变换及全部零列标签。不能在刚达到泛秩4时忽略后面的列；后面的列仍可能改变参数重数和长度。

这里只允许 Q[n] 的 Euclid 商余式与非零有理常数归一。某个非恒多项式对角不被当作单位反演；完整商余式必须留下余数。

## 8. 为什么完整商确实应为有限 Q 代数

这是纯数学论证，不是本次算法提前计算 rank 或 old R_K。

4104 已经给出非零 R_K(n) 的完整 ordinary 身份，使用整个旧四元模型内的 Eκ 与真 N0。它不是只在物理点上的非零陈述。

在 Q(n) 上，H∞ 是非零有理函数。由 QX 的非零常数项 dH∞，X 在整个初始四元代数中可逆；L 也为非零纯参数单位。因此新 X,Y 模型与旧 T,z 的完整四元模型同构，全部两关系和余商一起运输。

由 (21)，Eκ 在新前两 mean 理想中；真 N0 正乘值仍是第3号源。μi 和 D* 在该系数域中均为单位。因此旧非零 R_K 身份纯推出本次全 M 的泛秩为4。

此论证只用于证明完整 PID 商是有限长度对象；不重新生成 R_K，不把它当成本次返回值，不删除 H∞=0。

故全列 Hermite 若准确完成，H 有四个非零对角。令
$$
\delta=\sum_{i=0}^3\deg H_{ii}=\deg\det H.
\tag{31}
$$
则
$$
\dim_{\mathbb Q}\bigl(\mathbb Q[n]^4/\operatorname{im}M\bigr)=\delta.
\tag{32}
$$
所有不可约因子和原重数都包含在 (31) 中；无需因式分解、选常数域或平方自由化。商同时继承 (10) 的乘法，因此是真有限 Q 代数。

若算法没有完整返回 (30)，不能报告已经得到 δ。若实际结果违反纯证明所需的满秩，则须原样报告具体不一致，不能临时倒参数或改变输入。

## 9. 唯一目标为什么是 S^δ

令
$$
\mathcal Q=\mathcal B_{\mathbb Q[n]}/(F_0,\ldots,F_7).
$$
完整长度是 δ。

若 δ=0，则 Q 为零代数，唯一目标定义为字面 S^0=1，须从完整 Hermite 变换真正返回1；不能拿规范0=1代替原普通证书。

若 δ>0，则
$$
\mathcal Q[S^{-1}]=0
\quad\Longleftrightarrow\quad
S^\delta=0\text{ 在 }\mathcal Q.
\tag{33}
$$
证明：左边表示 S 幂零；乘 S 的线性算子在 δ 维 Q 空间中的幂零指数至多 δ。反向立即成立。这不假设半单、约化、无重根或逐纤维自由。

本次唯一目标事前定义为“由完整 (30) 得 δ 后的 S^δ”。δ 不是通过试不同幂选择，也不再附其它目标。

若余量非零，只能说这八个必要值在指定支持下没有被本次目标排空；不能据此宣称存在完整原 K、共同 m 或全 P/H 的物理解。

## 10. 目标在完整 Hermite 商中形成，保普通标签

不在无限 n 多项式中先展开 S^δ。先完成 (29)、(30)，再在具有实际 Q 基的商中二进制乘方。

每个普通余式保
$$
A=r_A+\sum_i a_iF_i+a_XQ_X+a_YQ_Y.
$$
乘法使用字面式
$$
AB-r_Ar_B=(A-r_A)B+r_A(B-r_B),
\tag{34}
$$
再对 rArB 作完整首一除法及 Hermite 余式。右边的 B 必须是原表达式，不能误换成 rB 丢交项。

全部乘法、平方、Hermite 商、32标签和两模型余商均保有限 DAG。唯一目标若余量为0，准确得到
$$
\boxed{
S^\delta=\sum_{i=0}^7C_iF_i+C_XQ_X+C_YQ_Y
}
\quad\text{在 }\mathbb Q[n,X,Y].
\tag{35}
$$
这是一条全参数多项式身份，不另留下未处理的 pure-n 分母。

若某个支持的规范余量恰为0，仍保 (27) 的原字面多项式及其完整余商；不能把规范0本身当作真实旧单位。δ=0 情形则必须直接保原1返回。

## 11. 从 (35) 返回同一个原物理理想

逐层次序固定如下：

1. (29)、(30)、(34) 先回到实际 F_i、QX、QY。
2. (16)、(17) 将全部 Fi 回到 μi D*^wi fi，保 Rα/Rβ/Rz。
3. (13)–(15) 及 (8)、(9) 回到旧 x/W 误差。
4. 4101、4106 将这些回到原 K、qz、ν1、实际倒坐标定义。
5. 4109 的完整三 mean 变换、4093 的 κ 差幂和六节点反向，回到真实原 mean、P/N 及同一个 m。
6. 4090、4093 的非邻、u、三个矩、σ、λ/Jop、真实 K 与幅度定义费用全保。

特别仍使用
$$
N_w^0=\frac{H_w}{4m^2}
-t_{\rm nn}DN_G((v,0))[e_D]
-\frac{dR}{2}(\mu_a-F)t_{\rm nn}^2,
$$
$$
P_D=\mathcal C_D-8m^3t_{\rm nn}^3,\qquad
N_D=\mathcal H_D-4m^3t_{\rm nn}^2.
\tag{36}
$$
tnn 是真实非邻定义误差，不是 tK。三矩原费用
r2=Ew/(4m²)、r3=(2Cw+3mEw)/(8m³)
及 u、真实特征式的有限递推不因本次换元消失。

支持付款必须同样保未取商误差。逐因子写
Sj−uj=Σbjl E_l，其中 uj 是实际原单位表达式，E_l 是上述原来源或定义误差。相乘给
$$
S-U_{\rm old}=\sum_\ell B_\ell E_\ell,\qquad
U_{\rm old}=\prod_j u_j.
\tag{37}
$$
先用真实 Uold 逆，再用有限几何和，才把 (35) 转成原 ordinary1。若不展开旧逆，等价地正乘全部实际旧分母，返回一个字面的已付原单位。

因此一个成功返回可以关闭整个命名 K=0 面。它不自动关闭一般 u=0、其它支撑分拆或普通 ISP。

## 12. 待注册时固定的实际边界

如根最终采用这个方案，建议统一120秒、1GiB、外135秒，时钟覆盖最初导入与全部定义。当前没有源码或执行。

事前固定阶段为：

- 形成完整原八值、全部实际 μ 分母与 (17)，以及固定支持的真实来源；
- 形成两个全 Q[n] 首一关系、全部32列及全部 ordinary 余商；
- 完成一次全列 Hermite和两向变换；
- 只有此时记录实际 δ，并形成唯一 S^δ；
- 若目标返回，完成 (35) 的所有实际标签与原定义回填；否则精确报告该唯一余量。

不预试小块，不按发现的 rank 或因子改支持，不追加字段，不改目标幂，不续任何旧资源尾。某阶段未返回，就不将后继长度、目标或原空性计为完成。

本篇给出的是完整数学方案及其普通运输证明；它没有新的数值、程序成功、Hermite 对角、δ 或排空结论。
