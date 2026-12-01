# R150：唯一 2+2 总和二面的两真实高头图、三极式 regular trace 与全 P／H 的共同尺度普通回填

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot、FIRST 执行均为 0。

## 1. 原范围与本篇结论

全篇沿同一原 essential-four、rank H4、四个约化活动单位点和孤立零点的四邻图，
并且只在唯一 2+2 半权分拆及总和二的命名面工作：
$$
a+b=c+d_{\rm wt}=\frac12,\qquad \sum_iU_i-4m=0.
\tag{1}
$$
I 是完整原普通理想，保真实固定 K、五个物理列、全部实际幅度、
P16/H11、四 mean、零点、同 m 节点、rank、支撑和全部定义误差。
不能把(1)迁移到一般四权图。

直接来源：

- 原 P/N/mean 字典：87572107bdd84efa7ee8f70be8fd2535d4c61a30；
- 同图同块邻差的完整付款：0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b；
- 同步 marked∞ 帧及原尺度：ac8c7f4e2358234ba8a10e4244014efec557045e；
- 原 P 正乘六步伪除及全部 mixed 费用：
  efb247da3c531a103dc7495ded7b409ecec52a21；
- 原 H/四 mean 的无辅助 C 双向呈示：
  bc44975f2c010f5880f704c9b000a503aac19ba5；
- 4204 的完整双高头付款、中心 P 及所有未取商费用：
  a7a9ef78978f40da2557334b3ff152d8ea1f700e。

本篇从 4204 得到真正的两个开图 D(H4) 与 D(H3 E1)，不把后者当作 H4=0 分量。
在同一组四个真实活动点上，三个实际极式形成三个 Hankel 矩阵。
其 ordinary 可逆性由真实幅度和 Vandermonde 付出，未倒位置 norm。

新增约束是一个只含这三个矩阵的五个迹的多项式 Phi2。
随后将完整 P 改写为三个归一极式和一个实际尺度 theta。
这个尺度从 k³ 的四个系数普通恢复；同一 theta 又回到完整 H。
全部半权、矩、K、原 m 和幅度定义费用逐式保留。

本篇不称这些新增方程独立，不称位置有限，不称原图为空。
旧 JPhi 及其全部子面已闭，不在本篇重新作为研究输入。

## 2. 实际极式、旧单位与 4204 的原来源

在同步 marked∞ 帧中取
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\quad
u_i=\gamma_i v(x_i),\quad w=\gamma_we_5,\quad
g^\circ(T)=\prod_{i=A}^D(T-x_i).
$$
四个 xi 及其全部差按原支撑保留；未选择一个根来代表整四根。
K 随原帧运输，绝非自由 Gram。定义
$$
q_i^\circ(T)=K(u_i,v(T)),\qquad
R^\circ(T)=K(w,v(T))=\gamma_w k(T),\qquad
k(T)=K(e_5,v(T)).
\tag{2}
$$
曲线和一阶自极身份给 K55=K54=0，所以 deg k≤3；不倒 k3。

置
$$
A_w=ab,\quad B_w=cd_{\rm wt},\quad
\Delta=A_w-B_w,\quad h_w=b-a,\quad k_w=d_{\rm wt}-c,
$$
$$
\xi=q_A^\circ-q_B^\circ,\quad
\upsilon=q_C^\circ-q_D^\circ,\quad
d_{\rm blk}=a q_A^\circ+bq_B^\circ-cq_C^\circ-d_{\rm wt}q_D^\circ,
$$
$$
Q=A_w\xi^2-B_w\upsilon^2,\quad
H=h_w\xi+k_w\upsilon,\quad V=k_w\upsilon-h_w\xi,
$$
$$
t_0=\frac{8A_wk_w^2}{\Delta},\quad
c_0=\frac{8A_wB_w}{\Delta},\quad
E=3d_{\rm blk}-2k_w\upsilon+t_0H,\quad q=[T^{10}]Q.
\tag{3}
$$
这里 H 是平衡极式，原二次约束另记 mathcalH。
Aw、Bw、Delta、hw、kw、所有 gamma、活动差及两个同块 Ui 差是同图已付单位。
q、V5 由 4204 的原差见证支付。

保半权误差
$$
\epsilon_A=a+b-\frac12,\quad \epsilon_B=c+d_{\rm wt}-\frac12,
$$
$$
\omega_{\rm wt}=A_wk_w^2-B_wh_w^2-\frac{\Delta}{4}
=A_w\epsilon_B(1+\epsilon_B)-B_w\epsilon_A(1+\epsilon_A).
\tag{4}
$$
真实三次型为
$$
P_\tau(Z)=\frac12\tau Z^3-\frac32(\tau Z)\tau Z^2+(\tau Z)^3.
$$
4204 的完整未取商身份是
$$
\mathcal P=QE+c_0H^2V+(R^\circ)^3+E_{\rm all}.
\tag{5}
$$
其中
$$
E_{\rm all}=E_{\rm def}+E_{\rm half}
-\frac{8A_w}{\Delta}\omega_{\rm wt}H\xi^2.
\tag{6}
$$
这里准确取
$$
E_{\rm half}=P_\tau(q^\circ)
-\{3d_{\rm blk}Q+2A_wh_w\xi^3+2B_wk_w\upsilon^3\}.
$$
把四权用 hw、kw、epsilonA、epsilonB 表示后，这个多项式在两 epsilon 为零时恒零；
按先 epsilonA 后 epsilonB 的(73)有限差商，它是两条原半权误差的普通组合。
Aw、Bw、dblk 和 tau 都随当前权改变。
若 qraw=q°+Deltaq、Rraw=R°+DeltaR，则
$$
\begin{aligned}
E_{\rm def}={}&3P_{3,\tau}(q^\circ,q^\circ,\Delta q)
+3P_{3,\tau}(q^\circ,\Delta q,\Delta q)+P_\tau(\Delta q)\\
&+\Delta R\{(R^{\rm raw})^2+R^{\rm raw}R^\circ+(R^\circ)^2\}.
\end{aligned}
\tag{7}
$$
P3 是对称三线性极化，P3(Z,Z,Z)=P(Z)。
本篇所有 Eall 的引用均指(6)(7)，不只指取商后的中心式。

4204 已给下列普通来源：
$$
H_5,\ E_4,\ E_5\in I,\qquad
1=A_I+\rho_3H_3+\rho_4H_4,\quad A_I\in I,
$$
$$
J_{13}:=qE_3+c_0V_5H_4^2\in I,\qquad
qE_1+c_0V_5H_3^2\in I+(H_4).
\tag{8}
$$
最后一项有原 P11、完整平方差、同一正乘伪除以及(6)(7)的有限乘子。
固定其中的 H4 乘子 Lambda11，写成
$$
T_{11}:=qE_1+c_0V_5H_3^2-H_4\Lambda_{11}\in I.
\tag{9}
$$
这里只选已经给定的有限普通表达，不引入新方程或未知逆。

## 3. 两个真正开图与实际归一

令 J=I+(H4,H3 E1)。由(9)，
$$
c_0V_5H_3^3=H_3T_{11}-qH_3E_1+H_4H_3\Lambda_{11}\in J.
$$
c0 V5 的旧 ordinary 见证返 H3³。
把(8)写成 1=A+rho3 H3，其中 A 属于 J，
则有限立方身份
$$
1=A\{1+\rho_3H_3+(\rho_3H_3)^2\}+\rho_3^3H_3^3
\tag{10}
$$
给
$$
\boxed{1\in I+(H_4,H_3E_1).}
\tag{11}
$$
所以以下两张开图普通覆盖整个原图，包括全部 nil：
$$
\mathcal U_4=D(H_4),\qquad \mathcal U_{31}=D(H_3E_1).
$$
第二图不设 H4=0，也不删除 E2、E3 或它们的任何厚度。

在两图分别取实际量
$$
(\lambda_p,\epsilon_p)=
\begin{cases}
(H_4,E_3),&\mathcal U_4,\\
(H_3,E_1),&\mathcal U_{31}.
\end{cases}
\qquad x=\frac{V_5}{\lambda_p},\quad
y=\frac{\epsilon_p}{\lambda_p}.
\tag{12}
$$
lambda_p 不是任意公共尺度归一，而是指定实际极式的实际系数。
在第一图 E3 的付款来自 J13：
若 1−c0 V5 eCV=epsilonCV 属于 I，则
$$
1-E_3\left(-\frac{q e_{CV}}{H_4^2}\right)
=\epsilon_{CV}+\frac{e_{CV}}{H_4^2}J_{13}.
\tag{13}
$$
第二图由 H3 E1 的逆同时支付 H3 与 E1。
所以 x、y 都是当前真实图上的 ordinary 单位。

定义完整实际归一极式及低度代表
$$
h^\circ=H/\lambda_p,\quad e^\circ=E/\epsilon_p,\quad
v^\circ=V/V_5,
$$
$$
h=h^\circ-\frac{H_5}{\lambda_p}T^5,\qquad
e=e^\circ-\frac{E_4T^4+E_5T^5}{\epsilon_p},\qquad v=v^\circ.
\tag{14}
$$
于是 deg h≤4、deg e≤3，v 是首一五次。
第一图 h4=e3=1；第二图 h3=e1=1，h4、e2、e3 全保。
这些截断的误差属于原 I，且(8)已经说明来源。

后面也允许 h/e/v/g 作为独立呈示变量。
此时 Delta h=h−h°、Delta e=e−e°、Delta v=v−v°、Delta g=g−g°
均作为当前同点定义误差保留；不把它们默认为零。

## 4. 三极式在同四点上的实际原子

取六个系数向量
$$
\mu=K^{-1}\operatorname{coef}_{0..5}h,\quad
\nu=K^{-1}\operatorname{coef}_{0..5}v,\quad
\rho=K^{-1}\operatorname{coef}_{0..5}e.
\tag{15}
$$
对应完整实际极式用上标 circle。置
$$
c_A=\frac{h_w\gamma_A}{\lambda_p},\quad
c_B=-\frac{h_w\gamma_B}{\lambda_p},\quad
c_C=\frac{k_w\gamma_C}{\lambda_p},\quad
c_D=-\frac{k_w\gamma_D}{\lambda_p},
$$
$$
\varepsilon_A^{\rm pair}=\varepsilon_B^{\rm pair}=-1,\qquad
\varepsilon_C^{\rm pair}=\varepsilon_D^{\rm pair}=1,
$$
$$
\begin{aligned}
Y_A&=t_0+3a/h_w,&Y_B&=t_0-3b/h_w,\\
Y_C&=t_0-2-3c/k_w,&Y_D&=t_0-2+3d_{\rm wt}/k_w .
\end{aligned}
\tag{16}
$$
这里四个 ci 全是实际旧单位；它们不是原 trace 权 ai。
从(2)(3)逐项得到 j=0,...,5 的字面身份
$$
\mu_j^\circ=\sum_i c_i x_i^j,\qquad
\nu_j^\circ=\sum_i c_i\frac{\varepsilon_i^{\rm pair}}x x_i^j,\qquad
\rho_j^\circ=\sum_i c_i\frac{Y_i}y x_i^j.
\tag{17}
$$
例如 E 的 A 系数是 gammaA(3a+t0 hw)，除 h 的 A 系数再乘 lambda_p/epsilon_p，
正是 YA/y；其它三项同样给(16)，没有先取半权商。

若 g=T4+g3T3+g2T2+g1T+g0，统一以
$$
\mu_6=-\sum_{j=0}^3g_j\mu_{j+2},
\quad\nu_6=-\sum_{j=0}^3g_j\nu_{j+2},
\quad\rho_6=-\sum_{j=0}^3g_j\rho_{j+2}
\tag{18}
$$
补第七矩。
对实际原子这是 g°(xi)=0 的恒等式。
对独立 g，全部误差准确为
$$
\delta\mu_j=(K^{-1}\operatorname{coef}\Delta h)_j\quad(0\le j\le5),
$$
$$
\delta\mu_6=-\sum_{j=0}^3g_j\delta\mu_{j+2}
-\sum_{j=0}^3\Delta g_j\,\mu_{j+2}^\circ.
\tag{19}
$$
nu/rho 换 Delta v/Delta e 同式。
第一项使用当前 gj，故所有 Delta g·delta mu 的交项仍保留。

另外，对三组矩都保两条原 span 关系
$$
\mu_4+\sum_{j=0}^3g_j\mu_j,\qquad
\mu_5+\sum_{j=0}^3g_j\mu_{j+1},
\tag{20}
$$
以及 nu/rho 的对应四条。
其原费用也是(19)的同一有限差。
因此本篇没有只凭前三个 Hankel 矩阵来声称任意三极式已经来自四个实际点。

## 5. Hankel 单位与实际同时相似变换

令
$$
H_0=(\mu_{r+s})_{0\le r,s\le3},\quad
H_v=(\nu_{r+s})_{0\le r,s\le3},\quad
H_e=(\rho_{r+s})_{0\le r,s\le3}.
$$
记 Vdm 的第 i 行是 (1,xi,xi²,xi³)。
(17)(18)给
$$
H_0^\circ=V_{\rm dm}^{\mathsf T}\operatorname{diag}(c_i)V_{\rm dm},
$$
$$
H_v^\circ=V_{\rm dm}^{\mathsf T}
 \operatorname{diag}(c_i\varepsilon_i^{\rm pair}/x)V_{\rm dm},
\quad
H_e^\circ=V_{\rm dm}^{\mathsf T}
 \operatorname{diag}(c_iY_i/y)V_{\rm dm}.
\tag{21}
$$
特别
$$
D_0^\circ:=\det H_0^\circ=
\left(\prod_i c_i\right)\prod_{i<j}(x_j-x_i)^2
\tag{22}
$$
只含已列出的真实旧单位和当前图的 lambda_p。
它不是一个未付的参数 norm。

设 E0=H0−H0°，Ev=Hv−Hv°，Ee=He−He°。
矩阵行列式的逐列有限替换给
$$
D_0-D_0^\circ
=\sum_{\ell=0}^3
\det(H_{0,0},\ldots,H_{0,\ell-1},E_{0,\ell},
 H^\circ_{0,\ell+1},\ldots,H^\circ_{0,3}).
\tag{23}
$$
所以 1−D0/D0° 的全部原来源由(19)给出。
这支付 D0 在实际原图上的逆，未对裸参数环宣称 D0 自动可逆。

令
$$
M_v=H_0^{-1}H_v,\quad M_e=H_0^{-1}H_e,\qquad
X=xM_v,\quad Y=yM_e.
\tag{24}
$$
实际对应是
$$
M_v^\circ=V_{\rm dm}^{-1}\operatorname{diag}(\varepsilon_i^{\rm pair}/x)V_{\rm dm},
\qquad
M_e^\circ=V_{\rm dm}^{-1}\operatorname{diag}(Y_i/y)V_{\rm dm}.
\tag{25}
$$
完整逆差不是只验某个商后的零：
$$
\delta M_v=H_0^{-1}(E_v-E_0M_v^\circ),\qquad
\delta M_e=H_0^{-1}(E_e-E_0M_e^\circ).
\tag{26}
$$
每个 H0 逆均写成 adj(H0)/D0，并沿(22)(23)普通清回。
因而 X²−1、tr X、[X,Y] 和后续迹的所有误差都有同一原标签。

具体地，若一个派生单位 f 满足 f=f°+epsilon、f° 只由旧单位组成，
任何清分母后出现 f^N Z 的返回均由
$$
Z=(f^\circ)^{-N}(f^NZ)+
 \left\{1-(f/f^\circ)^N\right\}Z
\tag{27}
$$
消除；第二项是 epsilon 的有限几何和乘子。
后面 D0、各迹头的逆只按此规则使用。
这不把规范零代表冒充实际单位，也不删任何 nil 纤维。

## 6. 未取半权商的 regular trace 恒等式

本节 tr 是四维自由坐标空间的普通矩阵迹，不是原加权 tau，
也不是额外添加一个 mean。
由(25)的同一实际相似变换，X° 的四值是 (−1,−1,1,1)，Y° 的四值是(16)。

写 sA=a+b、sB=c+dwt。则
$$
Y_A=t_0-\frac32+\frac{3s_A}{2h_w},\quad
Y_B=t_0-\frac32-\frac{3s_A}{2h_w},
$$
$$
Y_C=t_0-\frac12-\frac{3s_B}{2k_w},\quad
Y_D=t_0-\frac12+\frac{3s_B}{2k_w}.
$$
因此完全未取半权商时已有
$$
\operatorname{tr}X^\circ=0,\quad (X^\circ)^2=1,\quad
\operatorname{tr}(X^\circ Y^\circ)=2,
$$
$$
s_1:=\operatorname{tr}Y^\circ=4t_0-4,
$$
$$
s_{21}:=\operatorname{tr}(X^\circ(Y^\circ)^2)
=s_1+\frac92\left(\frac{s_B^2}{k_w^2}-\frac{s_A^2}{h_w^2}\right),
$$
$$
s_2:=\operatorname{tr}((Y^\circ)^2)
=4t_0^2-8t_0+5+
 \frac92\left(\frac{s_A^2}{h_w^2}+\frac{s_B^2}{k_w^2}\right).
\tag{28}
$$
最后一式的左端表示 tr((Y°)²)，不是 (tr Y°)²。

令 pA=4sA²/hw²、pB=4sB²/kw²。
由于 sA²−hw²=4Aw、sB²−kw²=4Bw，字面有
$$
p_A=4+\frac{16A_w}{h_w^2},\qquad
p_B=4+\frac{16B_w}{k_w^2}.
$$
直接收项给
$$
\begin{aligned}
2s_1^2-s_1s_{21}-4s_2+40
&=\frac92\{8+t_0(p_A-p_B)-2p_A\}\\
&=72\left\{\frac{A_w(t_0-2)}{h_w^2}
              -\frac{B_wt_0}{k_w^2}\right\}\\
&=\boxed{\frac{576A_w}{\Delta h_w^2}\omega_{\rm wt}}.
\end{aligned}
\tag{29}
$$
这里完整保留(4)的半权费用。
所以取半权商后右端零是一个已有原源的结果，未新增自由 trace 假设。

## 7. 五个矩阵迹的纯多项式相容及全部误差

定义
$$
\mathsf A=\operatorname{tr}(M_v^2),\quad
\mathsf B=\operatorname{tr}(M_vM_e),\quad
\mathsf C=\operatorname{tr}M_e,
$$
$$
\mathsf D=\operatorname{tr}(M_vM_e^2),\quad
\mathsf E=\operatorname{tr}(M_e^2).
\tag{30}
$$
同一实际矩阵给
$$
\mathsf A^\circ=\frac4{x^2},\quad
\mathsf B^\circ=\frac2{xy},\quad
\mathsf C^\circ=\frac{s_1}y,\quad
\mathsf D^\circ=\frac{s_{21}}{xy^2},\quad
\mathsf E^\circ=\frac{s_2}{y^2}.
\tag{31}
$$
因此 mathsfA、mathsfB 的 ordinary 逆分别由 x²/4、xy/2 及下面的原误差支付。
只在当前实际图使用它们；不把它们当裸三极式参数环的先验单位。

记 Av=delta Mv、Ae=delta Me。所有五个迹差都是有限原组合：
$$
\begin{aligned}
\delta\mathsf A&=\operatorname{tr}(M_v^\circ A_v+A_vM_v^\circ+A_v^2),\\
\delta\mathsf B&=\operatorname{tr}(A_vM_e+M_v^\circ A_e),\\
\delta\mathsf C&=\operatorname{tr}A_e,\\
\delta\mathsf D&=\operatorname{tr}\{A_vM_e^2+
 M_v^\circ(M_e^\circ A_e+A_eM_e^\circ+A_e^2)\},\\
\delta\mathsf E&=\operatorname{tr}(M_e^\circ A_e+A_eM_e^\circ+A_e^2).
\end{aligned}
\tag{32}
$$
(26)的矩阵乘法次序及全部二次/三次误差没有省略。

置
$$
\boxed{\Phi_2=
\mathsf A\mathsf B(\mathsf C^2-2\mathsf E)
-\mathsf A\mathsf C\mathsf D+20\mathsf B^3.}
\tag{33}
$$
由(29)(31)，实际值精确满足
$$
\Phi_2^\circ
=\frac{(\mathsf B^\circ)^3}{2}
 (2s_1^2-s_1s_{21}-4s_2+40)
=\frac{288A_w(\mathsf B^\circ)^3}{\Delta h_w^2}\omega_{\rm wt}.
\tag{34}
$$
而模型代表与实际值的完整差可以直接写为
$$
\begin{aligned}
\Phi_2-\Phi_2^\circ={}&
\delta\mathsf A\{\mathsf B(\mathsf C^2-2\mathsf E)-\mathsf C\mathsf D\}\\
&+\delta\mathsf B\{\mathsf A^\circ(\mathsf C^2-2\mathsf E)
 +20(\mathsf B^2+\mathsf B\mathsf B^\circ+(\mathsf B^\circ)^2)\}\\
&+\delta\mathsf C\{
 \mathsf A^\circ\mathsf B^\circ(\mathsf C+\mathsf C^\circ)
 -\mathsf A^\circ\mathsf D\}\\
&-\mathsf A^\circ\mathsf C^\circ\,\delta\mathsf D
 -2\mathsf A^\circ\mathsf B^\circ\,\delta\mathsf E .
\end{aligned}
\tag{35}
$$
这是一条字面有限差商式。结合(4)(19)(26)(32)，它给出 Phi2 的完整原乘子。

同样
$$
\mathsf A-\mathsf B^2y^2\in I,\qquad
\mathsf Bxy-2\in I.
\tag{36}
$$
前式具体为 deltaA−y² deltaB(B+B°)，后式为 xy deltaB。
所以可以把尚未消去的真实相对尺度 y 置于完整首一二次
$$
y^2-\mathsf A/\mathsf B^2=0
\tag{37}
$$
中，保两个共轭及全部底环厚度；实际模型还保(36)的差。
(37)只给一个辅助首一环境，不能据此把整个物理商称为自由二元代数。
x 则由 x=2/(mathsfB y) 加原差恢复。
本篇没有选择 y 的一根，也没有把 mathsfA/mathsfB 的逆迁出原图。

## 8. 完整 P 在三极式中的普通改写

定义已付实际常量
$$
\alpha_Q=\frac{\Delta}{16h_w^2k_w^2},\qquad
\beta_Q=-\frac{A_wk_w^2+B_wh_w^2}{2h_w^2k_w^2}.
\tag{38}
$$
反解 xi=(H−V)/(2hw)、upsilon=(H+V)/(2kw)，不涉及新头。
未取半权商时，逐项得到
$$
Q=\alpha_Q\left(1+\frac{4\omega_{\rm wt}}{\Delta}\right)(H^2+V^2)
+\beta_QHV,
$$
$$
\frac{\beta_Q}{\alpha_Q}=-\frac{s_1}{2}+\frac{8\omega_{\rm wt}}{\Delta},
\qquad
\frac{c_0}{\alpha_Q}=\frac{s_1^2-16}{8}
-\frac{16t_0}{\Delta}\omega_{\rm wt}.
\tag{39}
$$
例如最后一行只用
A_w kw²−Delta/4=B_w hw²+omega_wt；
全部参数都仍是当前实际权。

令
$$
\begin{aligned}
\mathcal P_{\rm geom}:={}&
\frac4{\mathsf A}\,e v^2-\frac{\mathsf C}{\mathsf B}\,e h v+e h^2\\
&+\left(\frac{\mathsf C^2}{4\mathsf B}
              -\frac{4\mathsf B}{\mathsf A}\right)h^2v,
\end{aligned}
\tag{40}
$$
$$
\boxed{\theta=
\frac{\gamma_w^3}{\alpha_Q\lambda_p^2\epsilon_p}
=\frac{\gamma_w^3}{\alpha_Q\lambda_p^3 y}.}
\tag{41}
$$
theta 是真实幅度的指定比值，已经由实际旧单位及当前开图付款；
它不是一个允许任意设为 1 的公共尺度。

将(39)和(31)代入(5)，先对完整实际 polars 得到
$$
\begin{aligned}
\frac{\mathcal P}{\alpha_Q\lambda_p^2\epsilon_p}
={}&\mathcal P_{\rm geom}^\circ+\theta k^3
+\frac{E_{\rm all}}{\alpha_Q\lambda_p^2\epsilon_p}\\
&+\frac{\omega_{\rm wt}}{\Delta}
 \left\{4e^\circ(h^\circ+xv^\circ)^2
 -16t_0\frac xy(h^\circ)^2v^\circ\right\}.
\end{aligned}
\tag{42}
$$
mathcalPgeom° 使用 h°/v°/e° 和五个实际迹。
这同时保了中心式(6)的 omega 费用与(39)的换系数费用；
两种费用来自不同步骤，不能相互省掉。

为明确(40)低度代表的全部差，置
$$
p_1=4/\mathsf A,\quad p_2=-\mathsf C/\mathsf B,\quad
p_3=\mathsf C^2/(4\mathsf B)-4\mathsf B/\mathsf A.
$$
相对实际值有字面式
$$
\begin{aligned}
\delta p_1&=-4\,\delta\mathsf A/(\mathsf A\mathsf A^\circ),\\
\delta p_2&=-\delta\mathsf C/\mathsf B
 +\mathsf C^\circ\delta\mathsf B/(\mathsf B\mathsf B^\circ),\\
\delta p_3&=
 \frac{\delta\mathsf C(\mathsf C+\mathsf C^\circ)}{4\mathsf B}
 -\frac{(\mathsf C^\circ)^2\delta\mathsf B}{4\mathsf B\mathsf B^\circ}
 -\frac{4\delta\mathsf B}{\mathsf A}
 +\frac{4\mathsf B^\circ\delta\mathsf A}{\mathsf A\mathsf A^\circ}.
\end{aligned}
\tag{43}
$$
再令
$$
\begin{aligned}
D_1&=\Delta e\,v^2+e^\circ\Delta v(v+v^\circ),\\
D_2&=\Delta e\,hv+e^\circ\Delta h\,v+e^\circ h^\circ\Delta v,\\
D_3&=\Delta e\,h^2+e^\circ\Delta h(h+h^\circ),\\
D_4&=\Delta h(h+h^\circ)v+(h^\circ)^2\Delta v .
\end{aligned}
$$
那么
$$
\begin{aligned}
\Delta\mathcal P_{\rm geom}:=
\mathcal P_{\rm geom}-\mathcal P_{\rm geom}^\circ
={}&\delta p_1\,ev^2+p_1^\circ D_1
+\delta p_2\,ehv+p_2^\circ D_2\\
&+D_3+\delta p_3\,h^2v+p_3^\circ D_4.
\end{aligned}
\tag{44}
$$
此处各项含当前变量，所有交叉误差完整保留。

合(42)(44)，定义
$$
\begin{aligned}
\mathcal E_P={}&
\frac{E_{\rm all}}{\alpha_Q\lambda_p^2\epsilon_p}
+\frac{\omega_{\rm wt}}{\Delta}
 \{4e^\circ(h^\circ+xv^\circ)^2-16t_0(x/y)(h^\circ)^2v^\circ\}\\
&-\Delta\mathcal P_{\rm geom}.
\end{aligned}
$$
则完全未取商的正反身份是
$$
\boxed{
\mathcal P_{\rm geom}+\theta k^3
=\frac{\mathcal P}{\alpha_Q\lambda_p^2\epsilon_p}-\mathcal E_P.}
\tag{45}
$$
所有逆按(27)清回，所有原 Eall、半权、矩和截断费用均已显示。

(40)的次数至多十三；原 P14、P15 已以 E4/E5 的有限来源保留，
并非悄悄删除两个原系数。
第十三次系数给额外的明确低式
$$
\boxed{
16\mathsf B\,e_3+
(\mathsf A\mathsf C^2-16\mathsf B^2)h_4^2\in I.}
\tag{46}
$$
它是 4 mathsfA mathsfB 乘(45)第13系数，加上述原费用。
在 U4 上化为 mathsfA mathsfC²+16mathsfB−16mathsfB²；
在 U31 上必须保 h4²、e3，不能除 h4 或替换成 U4 的式子。

## 9. k³ 的四系数内容见证与真实 theta 恢复

写 k(T)=k0+k1T+k2T²+k3T³。
K 对称且 K55=K54=0，所以若 bj=(K^{-1})5j，则
$$
\sum_{j=0}^3b_jk_j=1.
\tag{47}
$$
这个内容见证直接来自同一实际 K 的逆，没有倒 k3 或任一个 ki。

只取 k³ 的四个系数
$$
\begin{aligned}
c_0^{[3]}&=k_0^3,\\
c_3^{[3]}&=k_1^3+3k_0^2k_3+6k_0k_1k_2,\\
c_6^{[3]}&=k_2^3+3k_3^2k_0+6k_3k_2k_1,\\
c_9^{[3]}&=k_3^3.
\end{aligned}
\tag{48}
$$
以下给有限固定乘子，不要求运行任何 content 矩阵。

先定义
$$
S_0=1+b_0k_0+(b_0k_0)^2,\qquad B_1=b_1S_0,\qquad
S_1=1+B_1k_1+(B_1k_1)^2,
$$
$$
B_2=b_2S_0S_1-6B_1^3k_0k_1,\qquad
S_2=1+B_2k_2+(B_2k_2)^2,
$$
$$
B_3=(b_3S_0S_1-3B_1^3k_0^2)S_2
     -B_2^3(3k_3k_0+6k_2k_1),\qquad
S_3=1+B_3k_3+(B_3k_3)^2.
\tag{49}
$$
置
$$
W_0=b_0^3S_1S_2S_3,\quad
W_3=B_1^3S_2S_3,\quad
W_6=B_2^3S_3,\quad W_9=B_3^3.
$$
则字面
$$
\boxed{W_0c_0^{[3]}+W_3c_3^{[3]}+W_6c_6^{[3]}+W_9c_9^{[3]}=1.}
\tag{50}
$$
验证是四次同一有限恒等式：若 1=A+xB，则
1=A(1+xB+x²B²)+x³B³。
先消 k0，接着用(48)消 k1、k2，最后消 k3，逐次即得到(49)(50)。
所有 ki 为零的头面与 nil 元均保留。

对任意次数至多十三的多项式 F，固定线性泛函
$$
\mathscr W(F)=\sum_{j\in\{0,3,6,9\}}W_j[T^j]F,\qquad
\mathscr W(k^3)=1.
\tag{51}
$$
它的系数只依实际 K 及其已有逆；与待作用的 F 无关。

定义
$$
\theta_{\rm rec}=-\mathscr W(\mathcal P_{\rm geom}),\qquad
P_{\rm rem}=\mathcal P_{\rm geom}+\theta_{\rm rec}k^3.
\tag{52}
$$
所以 W(Prem)=0 字面成立，而且
$$
\theta-\theta_{\rm rec}=\mathscr W(\mathcal P_{\rm geom}+\theta k^3),
$$
$$
P_{\rm rem}=(1-k^3\mathscr W)(\mathcal P_{\rm geom}+\theta k^3),
$$
$$
\mathcal P_{\rm geom}+\theta k^3
=P_{\rm rem}+(\theta-\theta_{\rm rec})k^3.
\tag{53}
$$
因此，保(45)全部费用后，全 P 的这些系数与
Prem 全系数及实际 theta−theta_rec 双向普通等价。
这里的 1−k³ W 是多项式系数模上的线性投影。

theta 的实际旧逆是 alphaQ lambda_p² epsilon_p/gammaw³。
所以
$$
1-\theta_{\rm rec}\theta^{-1}
=(\theta-\theta_{\rm rec})\theta^{-1}
\tag{54}
$$
给 theta_rec 在完整原 P 下的 ordinary 付款。
这不支付删去 P 的裸参数环中的 theta_rec，也不选其一个因子。

## 10. 实际权和四活动幅度的反向恢复

这一节说明(30)确实可以接回真实权；不把矩阵的泛域谱当成原四根。
所有评价都在同一组原标记 xi 上。

令 ei=(1,xi,xi²,xi³) 行向量，e0=(1,0,0,0)列。
定义
$$
\eta_i=e_iM_e e_0,\qquad
\widehat c=V_{\rm dm}^{-\mathsf T}(\mu_0,\mu_1,\mu_2,\mu_3)^{\mathsf T}.
\tag{55}
$$
实际值由(25)给 eta_i°=Yi/y、chat_i°=ci。
全部误差分别为
ei deltaMe e0 与 Vdm^{-T}(delta mu0,...,delta mu3)。
若 xi/Vdm 也作独立呈示，使用同一原差和有限逆差，再附在这两式上。

置
$$
\begin{aligned}
L_A&=y(\eta_A-\mathsf C/4)+1/2,&
L_B&=y(\eta_B-\mathsf C/4)+1/2,\\
L_C&=y(\eta_C-\mathsf C/4)-1/2,&
L_D&=y(\eta_D-\mathsf C/4)-1/2.
\end{aligned}
\tag{56}
$$
它们的实际未取商值是
$$
L_A^\circ=\frac{3}{4h_w}+\frac{3\epsilon_A}{2h_w},\quad
L_B^\circ=-L_A^\circ,\quad
L_C^\circ=-\frac{3}{4k_w}-\frac{3\epsilon_B}{2k_w},\quad
L_D^\circ=-L_C^\circ.
\tag{57}
$$
因此 LA+LB、LC+LD 有完整原来源。
尤其有显示的 ordinary 见证
$$
\begin{aligned}
1-\frac{4h_w}{3}L_A
 &=-2\epsilon_A-\frac{4h_wy}{3}
     (\delta\eta_A-\delta\mathsf C/4),\\
1+\frac{4k_w}{3}L_C
 &=-2\epsilon_B+\frac{4k_wy}{3}
     (\delta\eta_C-\delta\mathsf C/4).
\end{aligned}
\tag{58}
$$
只因此支付 LA、LC；没有从自由矩阵的某个特征值猜它们非零。

定义恢复权差及实际四权
$$
h_{\rm rec}=\frac3{4L_A},\quad k_{\rm rec}=-\frac3{4L_C},
$$
$$
a_{\rm rec}=\frac14-\frac{h_{\rm rec}}2,\quad
b_{\rm rec}=\frac14+\frac{h_{\rm rec}}2,\quad
c_{\rm rec}=\frac14-\frac{k_{\rm rec}}2,\quad
d_{\rm rec}=\frac14+\frac{k_{\rm rec}}2.
\tag{59}
$$
所有差都已经有原标签。例如
$$
h_{\rm rec}-h_w
=\frac{-6\epsilon_A-4h_wy(\delta\eta_A-\delta\mathsf C/4)}{4L_A},
$$
$$
a_{\rm rec}-a=-\frac{h_{\rm rec}-h_w}{2}-\frac{\epsilon_A}{2},
\qquad
b_{\rm rec}-b=\frac{h_{\rm rec}-h_w}{2}-\frac{\epsilon_A}{2}.
\tag{60}
$$
k 和另一块同样由(58)得到。
因而恢复后的四权、Aw/Bw/Delta/hw/kw 的旧付款全可按(27)返回；
不能在去掉(58)(60)的裸参数环境中借这些单位。

当前四原子的相对幅度恢复为
$$
\Gamma_A=\widehat c_A/h_{\rm rec},\quad
\Gamma_B=-\widehat c_B/h_{\rm rec},\quad
\Gamma_C=\widehat c_C/k_{\rm rec},\quad
\Gamma_D=-\widehat c_D/k_{\rm rec}.
\tag{61}
$$
其实际值是 gamma_i/lambda_p。例如
$$
\Gamma_A-\gamma_A/\lambda_p
=\frac{\widehat c_A-c_A}{h_{\rm rec}}
+\frac{c_A(h_w-h_{\rm rec})}{h_{\rm rec}h_w}.
\tag{62}
$$
其它三行同式带已显示符号。所有实际 Gamma_i 的单位费用因此完整保留。

为作反向呈示，还必须保同四根的实际矩阵关系
$$
xV_{\rm dm}M_v=\operatorname{diag}(-1,-1,1,1)V_{\rm dm},
\qquad
V_{\rm dm}M_e=\operatorname{diag}(\eta_i)V_{\rm dm},
\tag{63}
$$
以及(20)、LA+LB、LC+LD 的全部原差。
这些式子的来源是(25)(26)和(55)；它们不是新的外部条件。
本篇不把只保 Phi2 的任意三矩阵商与原物理图混同。

在(63)及两块线性关系中，令 t_rec=1+y mathsfC/4。
(56)(59)把四个 y eta_i 全部恢复成(16)，只是用恢复权和 t_rec。
再由(29)(33)的同一迹收项，在精确恢复商内有
$$
\Phi_2=\frac{9\mathsf B^3}{4}
\left\{h_{\rm rec}^{-2}-k_{\rm rec}^{-2}\right\}
\left(t_{\rm rec}
-\frac{8a_{\rm rec}b_{\rm rec}k_{\rm rec}^2}
 {a_{\rm rec}b_{\rm rec}-c_{\rm rec}d_{\rm rec}}\right).
\tag{64}
$$
其中
hrec^{-2}−krec^{-2}
=4(arec brec−crec drec)/(hrec² krec²)，其单位沿(60)的真实 Delta 付款。
未取恢复商时，(64)的差由(32)(56)(60)(63)的有限差商全数返回。
因此 t_rec 恢复成真实 t0 时不支付新头。

(59)–(64)给真正的权与四相对幅度回填接口。
它们不删除实际 Gamma、权单位、同根 span 或固定 K 条件；
裸首一二次(37)本身并非完整物理模型。

## 11. 同一个实际 theta 回到全部 H 与三次尺度

令实际相对幅度和零列比例为
$$
\Gamma_i^\circ=\gamma_i/\lambda_p,\qquad
\zeta=\gamma_w/\lambda_p,
$$
$$
\bar q_i=\Gamma_i^\circ K(v(x_i),v(T)),\quad
\bar G_{ij}=\Gamma_i^\circ\Gamma_j^\circ K(v(x_i),v(x_j)),\quad
\bar U_i=\Gamma_i^\circ K(v(x_i),e_5),\quad
\bar m=\tau\bar U.
\tag{65}
$$
这些对象全部使用同一实际 K；六条边没有改成自由变量。
字面
$$
q^\circ=\lambda_p\bar q,\quad
G^\circ=\lambda_p^2\bar G,\quad
R^\circ=\lambda_p\zeta k,\quad
U^\circ=\lambda_p^2\zeta\bar U,\quad
m^\circ=\lambda_p^2\zeta\bar m.
\tag{66}
$$
所以(41)(53)给完整实际三次
$$
\boxed{\zeta^3-\alpha_Q y\,\theta_{\rm rec}
=\alpha_Q y(\theta-\theta_{\rm rec}).}
\tag{67}
$$
可以在一个首一三次环境保全部 zeta；不选择某一立方根。
alphaQ、y、theta_rec 的单位只在已付原图和全 P 来源下使用。
这个辅助首一环境也不表示原物理商自由三元。

沿原字典，写
$$
D_G=G\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
\mathbf d_G=D_G1,\quad F_G=\tau\mathbf d_G/2,
$$
$$
N_G(Z)=\frac12\tau((\mathbf d_G-F_G)Z^2)
-\tau Z\,\tau(\mathbf d_G Z)+F_G(\tau Z)^2
+\frac14\tau(ZD_GZ),
$$
$$
B_G(X,Y)=N_G(X+Y)-N_G(X)-N_G(Y).
\tag{68}
$$
B 是未除二极化；N 对 G 一次、对 Z 二次。
全 H 为
$$
\mathcal H=N_{G^{\rm raw}}(q^{\rm raw})+m(R^{\rm raw})^2.
$$
令
$$
\Delta G=G^{\rm raw}-G^\circ,\quad
\Delta q=q^{\rm raw}-q^\circ,\quad
\Delta R=R^{\rm raw}-R^\circ,
$$
$$
\Delta m=m-m^\circ
=(m-\tau U^{\rm raw})+\tau(U^{\rm raw}-U^\circ).
\tag{69}
$$
取
$$
\mathcal H_{\rm pol}
=N_{\bar G}(\bar q)+\alpha_Qy\,\theta_{\rm rec}\bar m\,k^2.
\tag{70}
$$
由(66)及 N 的双齐次性，完整未取商身份是
$$
\boxed{
\mathcal H=\lambda_p^4\mathcal H_{\rm pol}
+\lambda_p^4\alpha_Qy\,\bar m(\theta-\theta_{\rm rec})k^2
+\Delta m\,(R^\circ)^2+E_{H,\rm def},}
\tag{71}
$$
其中
$$
\begin{aligned}
E_{H,\rm def}={}&B_{G^\circ}(q^\circ,\Delta q)+N_{G^\circ}(\Delta q)
+N_{\Delta G}(q^\circ+\Delta q)\\
&+m\{2R^\circ\Delta R+(\Delta R)^2\}.
\end{aligned}
\tag{72}
$$
这里 Delta m(R°)² 只出现一次。
没有在原 m 定义尚未取商时把它删掉，也没有与 C 的修正记法重复计入。

(71)的第二项沿(45)(53)回到实际 P；
第三项沿(69)回原 m/U 定义；第四项由完整 G/q/R 定义给出。
lambda_p 是当前真开图的实际单位，所以全部十一条 H 系数正反返回。
真实 gammaw³ 沿(41)(67)完整保留，而不是替换为任意常数。

若把(65)的原权和 Gamma° 全部换成(59)(61)的恢复值，
以(60)(62)的原差作有限替换即可得到只含恢复参数的同一个 Hpol。
该替换同时作用 tau、DG、dG、FG、bar m 和六条实际 K 边；
不能冻结 trace 或 D 来改变权或幅度。

为把这种回填明确为有限普通操作，对任意多项式 F(z1,...,zr)，固定次序定义
$$
\mathcal D_jF=
\frac{
 F(z_1,\ldots,z_j,z_{j+1}^\circ,\ldots,z_r^\circ)
-F(z_1,\ldots,z_{j-1},z_j^\circ,z_{j+1}^\circ,\ldots,z_r^\circ)}
 {z_j-z_j^\circ}.
\tag{73}
$$
分子字面可整除，故这是有限多项式，不倒误差。
于是
$$
F(\mathbf z)-F(\mathbf z^\circ)
=\sum_j(z_j-z_j^\circ)\mathcal D_jF.
$$
本次替换列表明确是四权、四 Gamma、alphaQ、bar m 及其已有逆坐标。
每个逆差先用
f^{-1}−(f°)^{-1}=−(f−f°)/(ff°)，然后按(27)清正幂。
(68)的有限多项式程度给这个过程固定终止，不需要任何数学程序。

## 12. 四 mean 的实际尺度与完整随动差

原活动 mean 为
$$
E_i(G)=\sum_j a_jG_{ij}^2
-2(D_G\mathbf d_G)_i-2(\mathbf d_G)_i^2+4F_G(\mathbf d_G)_i.
\tag{74}
$$
对同一真实权和 G°=lambda_p² barG，字面
$$
E_i(G^\circ)=\lambda_p^4E_i(\bar G).
\tag{75}
$$
令 deltaD=DeltaG diag(ai)、delta d=deltaD1、deltaF=tau(delta d)/2。
用 barD、bar d、barF 表示 barG 的量，则完整误差是
$$
\begin{aligned}
E_i(G^{\rm raw})-\lambda_p^4E_i(\bar G)
={}&2\lambda_p^2\sum_j a_j\bar G_{ij}\Delta G_{ij}
+\sum_j a_j(\Delta G_{ij})^2\\
&-2\lambda_p^2(\bar D\,\delta\mathbf d)_i
 -2\lambda_p^2(\delta D\,\bar{\mathbf d})_i
 -2(\delta D\,\delta\mathbf d)_i\\
&-4\lambda_p^2\bar{\mathbf d}_i\delta\mathbf d_i
 -2(\delta\mathbf d_i)^2\\
&+4\lambda_p^2\bar F\,\delta\mathbf d_i
 +4\lambda_p^2\delta F\,\bar{\mathbf d}_i
 +4\delta F\,\delta\mathbf d_i .
\end{aligned}
\tag{76}
$$
这保所有二次和交项；实际 D、trace 权、F 全部随动。
再换恢复权和 Gamma 时用(73)，不把(76)误当只改 G 的全部费用。

因此四条原活动 mean 与恢复相对模型的四条 mean，
在原定义与(60)(62)费用下双向普通等价。
没有从 regular trace(28)增加第五个 mean，也没有由(33)删除任何原 mean。

原零点条件、同 m 的全部节点、其它支撑与 rank 继续保留。
若同时把这些原多项式写到相对模型，沿(66)(69)(73)作同一有限替换；
本篇不以原 P/H 的替代式宣称那些条件已经自动成立。

## 13. 普通来源汇合与换图范围

把前面所有呈示作为原环的带定义变量扩张。
原来的半权、总和二、m/U 定义、实际 K/帧、q/G/R 定义保持在底层。
例如 H5 的完整原回返仍是
$$
\begin{aligned}
2\gamma_wH_5={}&
\left(\sum_iU_i-4m\right)-\sum_i(U_i-U_i^\circ)+4\Delta m\\
&+2\epsilon_A(U_A^\circ+U_B^\circ)
 +2\epsilon_B(U_C^\circ+U_D^\circ).
\end{aligned}
\tag{77}
$$
(69)(77)中的 Delta m 指同一个 raw m 差。

若 lambda_p、epsilon_p、x、y、zeta 也独立呈示，
分别保 lambda_p−H4 或 lambda_p−H3、
epsilon_p−E3 或 epsilon_p−E1、
lambda_p x−V5、lambda_p y−epsilon_p、
lambda_p zeta−gammaw。
(14)(17)(41)(66)中的每次代换都按(73)和原单位正幂返回这些定义源。
独立 K、xi、gamma 或 g 的定义误差同样列入(19)(23)(73)，始终同点。

完整有限来源链是：
$$
\begin{gathered}
\text{原半权、总和二、实际定义和 P16}\\
\Longrightarrow H_5,E_4,E_5,\ (8)(9),\ \text{两开图覆盖};\\
\text{真实四列、K、归一与截断差}
\Longrightarrow(17)\text{--}(26)\Longrightarrow
(32)\text{--}(36),\ (58)(60)(62);\\
\text{原 P16及上述差}
\Longleftrightarrow
\operatorname{coef}P_{\rm rem},\
\theta-\theta_{\rm rec},\
E_4,E_5
\quad\text{（保 H5 的原来源）};\\
\text{原 H11、四 mean}
\Longleftrightarrow
\operatorname{coef}\mathcal H_{\rm pol},\
E_A(\bar G),E_B(\bar G),E_C(\bar G),E_D(\bar G)
\quad\text{（保(71)(76)及恢复差）}.
\end{gathered}
\tag{78}
$$
Phi2、三矩阵关系(63)、六条 span 及两块 LA/LC 配对都按已列原费保留。
从这些必要式中抽出一部分，不能把所得裸商称为整个原图。

在(78)中 P 的原两最高系数没有消失：
它们先通过 4204 的固定六步伪除回到 E4/E5，
反向则由(14)(42)(44)复原全部十六个原系数。
H 始终是全十一个系数；四 mean 也逐条保。
此处没有只用节点值代替全系数。

本篇每个新用逆的来源归纳如下：

- lambda_p/epsilon_p：原两开图和(13)；
- V5、q：4204 的旧 Ui 差、H5 和半权有限见证；
- D0：真实四个 ci 与 Vandermonde 的(22)(23)；
- mathsfA/mathsfB：实际 x、y 及(31)(32)；
- LA/LC、恢复权与 Gamma：实际 hw/kw/gamma 及(58)(60)(62)；
- theta_rec：真实 gammaw³ 与全 P 的(53)(54)。

其余都是开头已列的同图旧单位。
没有未知位置 norm、k3、h4 在第二图的逆，也没有只在某个根上成立的付款。

所有对象在原六个 R 图先同时运输，再送同一真实 w 到∞。
marked∞ 帧重叠上的仿射坐标和实际标量均是旧单位；
(2)(15)(21)(65)按同一 Sym5 和真实列改变，P/H 按原齐次次数改变。
两套新公式各自通过(45)(71)(76)回到同一原 P/H/mean，
故不用额外假定某个归一图在全位置上有效。
(11)的 ordinary 覆盖和全部定义费用确保所有零头及 nil 仍保留。

## 14. 准确结论与未完成范围

在严格(1)的原图，两个真开图给：

1. 同四活动点的三极式矩模型和全部旧单位／定义误差；
2. 新的无显式权系数 trace 约束 Phi2 与第13系数(46)；
3. 全 P 的三极式表达、四系数 primitive 泛函及实际 theta 普通恢复；
4. 同一 theta 的完整 H、四 mean、权和四相对幅度双向回填；
5. 完整首一二次 y 和首一三次 zeta 的辅助环境，同时保实际公共 lambda_p。

这些是原全系统的新精确接口，未证明方程独立或参数零维。
没有把四活动点、权或物理幅度的有限性当成已完成结论。
原尚未用的全节点、零点、rank 和位置相容继续开放。
任何后继输入都须保本篇两开图、实际单位和全部原费用；
本篇没有新 FIRST，也没有恢复任何既冻结的计算尾。
