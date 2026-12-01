# R150：311交差平方零且simple交边零面的真实E2/N2、纯h普通覆盖与一千二百六十维归一必要核心

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：全文纯手推，0数学程序、import、AST、pilot或FIRST。本文不判断整个条件面为空。

## 1. 原范围与本次新增输入

本篇接第4230项完整节点恢复稿，canonical blob
194b40f021977bfd8df309dfd851096988284d67，
其原范围为
$$
J_\ell=I+(\mathcal D,\ell),\qquad
\mathcal D=\kappa\delta_\times^2,\qquad
\delta_\times=r-\frac vu w.
\tag{1}
$$
原 $I$ 保留全单位311的固定 $K$、真实三jet、两个真实simple点、
全部十五低源、十六最高系数、十一二阶系数及全部原mean。
本篇始终保留 $\delta_\times^2=0$ 厚度，
不把它替换成 $\delta_\times=0$，更不把 $T_1$ 设零。

第4230项的两参数、初始相对自由四维模型仅用已付支持 $S_4$，
并保留实际 $M=bB+cC$、同一 $\mathsf D$ 与完整trace。
它已经给出一条非零纯基必要式 $\mathfrak C(h,Z)$。
本篇从尚未在该必要式中使用的真实 $E_2,N_2$ 推出新的纯 $(h,Z)$ 行，
其中 $E_2$ 与 $\mathfrak C$ 的固定九列伴随给非零
$$
R_\ell(h)\in J_\ell,\qquad R_\ell\in\mathbb Z[h]\setminus\{0\}.
\tag{2}
$$
给出保守次数界 $\deg_hR_\ell\le105$。

这首先只是完整普通必要覆盖。后文另给 $\mathcal G$ 两个系数的完整单位组合，
再用Artin局部块上的显式有限校正，得到纯 $(h,Z)$ 必要核心长度至多315，
继而得到 $U,\Theta$ 归一必要核心长度至多1260。
有限性使用这条额外content恒等式，绝非从两式数量或一个非零resultant推出。
所有 $Z$ 首项退化层保留；整多项式零层由该明确系数理想证书处理，
所有 $h$ 因子的原厚度均不作平方自由化。
本篇不调用或复述4214/4220的 $m=0$ 计算，
不触其degree62、degree2或任何原返回冻结尾。

## 2. 固定纯参数和同一实际trace

以下沿前稿(42)、(48)–(51)、(73)–(83)的精确定义。
为减轻记号，写
$$
n=n_h,\quad a=1-n,\quad f=f_h,\quad
M_*=M_h,\quad v_*=v_h,\quad
H=h+2,\quad l=h+1,\quad R=R_\beta,
$$
$$
s_1=1-Z,\qquad s_2=2-2v_*,\qquad s_3=4-6v_*,
\quad \sigma=\sigma_h,\quad\pi=\pi_h.
\tag{3}
$$
这里 $f=F/m$，不是 $F-m$；$M_*=M_h$ 是归一目标值，
并不替代实际 $M_{\rm act}/m$。
前稿的原 $m,\kappa$ 保持实际单位，未被裸设1。

在首一二次恢复层，取
$$
V_u=\sigma-U,\qquad \beta=Y,\qquad\gamma=H-Y,
$$
$$
b=\frac{s_1-nV_u}{U-V_u},\qquad
c=\frac{nU-s_1}{U-V_u},
$$
$$
M_{\rm act}^{\circ}=bU\beta+cV_u\gamma,\qquad
R_M=M_{\rm act}^{\circ}-M_*.
\tag{4}
$$
因此原实际 $M_{\rm act}=mM_{\rm act}^{\circ}$，
$B=mU\beta$、$C=mV_u\gamma$、$F=mf$、
$z=mZ$，并且
$$
d_{\rm act}=\frac{\kappa d_2}{m}
=2f-a-M_{\rm act}^{\circ}
=d_*-R_M,\qquad d_*=2f-a-M_*.
\tag{5}
$$
实际 $D$ 仍从这些值重建。
前稿的 $Y=Y_*$ 恢复可以最后代入；在推导时保
$$
q_U=U^2-\sigma U+\pi,\qquad q_Y=Y^2-HY+R.
\tag{6}
$$
它们的普通原来源在前稿(60)、(76)、(84)逐项给出。

在尚未取 $q_U$ 商时，(4)字面给
$$
b+c=n,\qquad bU+cV_u=s_1,
$$
$$
s_{2,\rm act}=bU^2+cV_u^2=s_2+nq_U,
$$
$$
s_{3,\rm act}=bU^3+cV_u^3=s_3+(n\sigma+s_1)q_U,
$$
$$
v_{\rm act}=1-s_{2,\rm act}/2=v_*-\frac n2q_U.
\tag{7}
$$
所以没有把真实 $V/m^2$ 的二次模关系费用漏掉。

定义实际节点矩
$$
X_{\rm act}=bU^2\beta+cV_u^2\gamma,\qquad
Y_{\rm act}=bU^3\beta+cV_u^3\gamma.
$$
用
$$
e_0=\bar E_0/(2m^2),\qquad n_0=\bar N_0/m^3,
\qquad \varepsilon_v=v_{\rm act}-v_*=-nq_U/2,
$$
$$
X_*=2f-v_*-Z,\qquad
Y_*=2X_*-2(f-Z)v_*,
$$
原常数行精确给
$$
\begin{aligned}
X_{\rm act}&=X_*-e_0-\varepsilon_v,\\
Y_{\rm act}&=Y_*-2e_0-2(1+f-Z)\varepsilon_v+2n_0 .
\end{aligned}
\tag{8}
$$
这里 $Y_*$ 只在本篇表示三次节点矩目标，区别于前稿恢复节点坐标所用的 $Y_*$；
正文每次代入节点恢复都另明确称“前稿(76)的节点值”。

## 3. 横跨odd与ell的原费用约定

本篇的横线表示第4224项的明确 even 化评价：
在原独立坐标
$$
(m,F,B,C,b,c,u,v,\kappa,\nu,w,r,\ell)
$$
中令 $\nu,w,r,\ell=0$，并逐次重新使用
$$
p=\frac{m-bu-cv}{\kappa},\quad
q=\frac{\nu-bw-cr}{\kappa},\quad
h_G=\frac{B-au-c\ell}{\kappa},\quad
j_G=\frac{C-av-b\ell}{\kappa},
$$
$$
d_2=\frac{2F-am-bB-cC}{\kappa},\qquad
s_A=\frac{d_2-ap-bh_G-cj_G}{\kappa}.
\tag{9}
$$
它只是实际表达式的有限代入算子，不是选择另一条物理曲线。
其 $T_1$ 仍为 $-2p\epsilon$。

原值与横线值的 $\ell$ 差商是
$$
\frac{\mathcal H(\ell)-\mathcal H(0)}{\ell}
$$
对(9)和完整 $P,N,E$ 的字面有限差商。
剩余odd二次项逐单项使用前稿(5)–(6)：
$$
x_ix_j=\frac{\mathcal D}{\kappa}x_{0i}x_{0j}
+\delta_\times x_{0i}e_j+\delta_\times x_{0j}e_i+e_ie_j,
$$
$$
(x_1,x_2,x_3)=(\kappa q,w,r),\quad
(e_1,e_2,e_3)=(R_\eta+zR_k,uR_k,vR_k).
\tag{10}
$$
因此 $\bar E_2,\bar N_2$ 各自到真实 $E_2,N_2$ 的实际费用全部在
$I+(\mathcal D,\ell)$ 中，且有原六低源标签。
特别 $\bar E_0=E_0$，
$\bar N_0=N_0-bcuv\ell/2$。对下节实际用到的 $E_2$，可直接写明
$$
\begin{aligned}
O_E={}&\frac\kappa2(bw^2+cr^2)-\kappa^2\nu q-\kappa\nu^2\\
&-bc\ell(u+v+2m-B-C),
\end{aligned}
$$
$$
\frac{\kappa\bar E_2}{2m^2}
=\frac{\kappa E_2}{2m^2}-\frac{O_E}{m^2}.
\tag{10a}
$$
这是从同一完整 $E$ 的 $\epsilon^2$ 坐标取出的字面差；
$O_E$ 的每个odd二次项仍逐项走(10)，不只说明其在约化点上消失。
第4230项所有 $n,F,\sigma,\pi,Y$ 的替换费仍用其(41)、(43)–(47)、(60)、(68)–(70)、(76)、(84)。
本篇下列模型层字面身份不被冒称为删去这些费用后的裸原环身份。

## 4. 真E2的完整新纯行

第4224项从完整Casimir给出的原even行是
$$
\frac{\bar E_2}{2}
=3\kappa p^2+b(u+m-B)h_G+c(v+m-C)j_G+
(2F-3m-z)d_2.
\tag{11}
$$
将(9)代入，再除实际单位 $m^2/\kappa$，得到
$$
\begin{aligned}
\frac{\kappa\bar E_2}{2m^2}
={}&3Z^2+b(U+1-U\beta)U(\beta-a)\\
&+c(V_u+1-V_u\gamma)V_u(\gamma-a)
+(2f-3-Z)d_{\rm act}.
\end{aligned}
$$
两节点共享
$T^2-HT+R=q_Y$，且 $a=(1-h)R$，
所以精确收项为
$$
\boxed{
\frac{\kappa\bar E_2}{2m^2}
=3Z^2-(h+n)X_{\rm act}+hR\,s_{2,\rm act}
+M_{\rm act}^{\circ}-a s_1
+(2f-3-Z)d_{\rm act}-s_{2,\rm act}q_Y.}
\tag{12}
$$
定义纯 $(h,Z)$ 式
$$
\boxed{
\mathcal R_E=
3Z^2-(h+n)X_*+hR\,s_2+M_*-a s_1+
(2f-3-Z)d_* .}
\tag{13}
$$
由(5)、(7)、(8)，其全普通回返为
$$
\begin{aligned}
\mathcal R_E={}&
\frac{\kappa\bar E_2}{2m^2}
-(h+n)e_0-(4+Z-2f)R_M+s_2q_Y\\
&+q_U\left[nq_Y+\frac n2(h+n-2hR)\right].
\end{aligned}
\tag{14}
$$
特别最后一行是原 $U$ 二次厚度的完整费用，不能仅核首一商中值零。
(10)随后把横线原值回到真实原标签。

用
$$
d_*=(f-1)(h+1)+Z/2
\tag{15}
$$
可见(13)是 $Z$ 二次多项式加一个 $v_*$ 倍，其 $v_*$ 系数为
$$
h+n-2hR=-\frac{h(2h-1)(h+1)}{3h-1}.
\tag{16}
$$
(15)来自同一 $F/M$ 恢复，不假设 $2h-1$ 可逆。

## 5. 真N2及N(T1)全部保留

原 $N_2=B_N(T_0,T_2)+N(T_1)$。
第4224项已经保完整 $N(T_1)=2\kappa p^2(m-F-z)$，其全even行是
$$
\begin{aligned}
\bar N_2={}&3\kappa p^2(m-F-z/2)+(E_0/2-mz)d_2\\
&+b[u(B-F+z)+V-mB]h_G\\
&+c[v(C-F+z)+V-mC]j_G.
\end{aligned}
\tag{17}
$$
这里仍是 $\ell=0$ 的明确评价，不删 $T_1$。

令
$$
A_N=h+n+1.
$$
由
$$
\beta(\beta-a)=A_N\beta-R+q_Y,
$$
$$
(Z-f-\beta)(\beta-a)
=(Z-f-A_N)\beta+R-a(Z-f)-q_Y
$$
及 $\gamma$ 的同式，完整原行变成
$$
\begin{aligned}
\frac{\kappa\bar N_2}{m^3}={}&
3Z^2(1-f-Z/2)+(e_0-Z)d_{\rm act}\\
&+A_NY_{\rm act}+(Z-f-A_N)X_{\rm act}
-Rs_{3,\rm act}+[R-a(Z-f)]s_{2,\rm act}\\
&+v_{\rm act}(M_{\rm act}^{\circ}-a s_1)
+(s_{3,\rm act}-s_{2,\rm act})q_Y.
\end{aligned}
\tag{18}
$$
其纯目标定义为
$$
\begin{aligned}
\mathcal R_N={}&3Z^2(1-f-Z/2)-Zd_*+
A_NY_*+(Z-f-A_N)X_*\\
&-Rs_3+[R-a(Z-f)]s_2+
v_*(M_*-a s_1).
\end{aligned}
\tag{19}
$$
设
$$
B_v=-A_N+(2h+3)(Z-f)-2R+M_{\rm act}^{\circ}-a s_1.
$$
把(7)–(8)完整代入(18)，得到
$$
\begin{aligned}
\mathcal R_N={}&
\frac{\kappa\bar N_2}{m^3}-2A_N n_0
-(d_{\rm act}-A_N-Z+f)e_0-(Z+v_*)R_M\\
&-(s_3-s_2)q_Y\\
&+q_U\left[
\frac n2(B_v+2q_Y)-(n\sigma+s_1)(q_Y-R)
\right].
\end{aligned}
\tag{20}
$$
这条原 $N_2$ 来源完整保留，后面的九列构造没有用掉它。
特别 $B_v$ 中仍保实际 $M_{\rm act}^{\circ}$，
不能把它先换成纯 $M_*$ 而漏去 $q_UR_M$ 费用。

## 6. 固定两个整多项式与精确次数范围

沿前稿，完整固定多项式操作数为
$$
D_h=3h-1,\qquad N_h=2h^3,
$$
$$
M_N=2D_h(1+h)+2N_h-D_h(2h+1)Z,
$$
$$
\begin{aligned}
K_N&=2D_h(hZ-1)+2D_h(h-1)Z-(h-1)M_N,\\
V_N&=6D_h(h-1)Z^2,\\
S_{2N}&=2K_N-2V_N,\qquad S_{3N}=4K_N-6V_N,\\
J_N&=N_hS_{2N}-D_hK_N(1-Z)^2,\\
\Sigma_N&=N_hS_{3N}-D_h(1-Z)S_{2N},\\
\Pi_N&=D_h\bigl[(1-Z)S_{3N}K_N-S_{2N}^2\bigr].
\end{aligned}
\tag{20a}
$$
相应 $v_*=V_N/K_N$、$\sigma=\Sigma_N/J_N$、
$\pi=\Pi_N/(K_NJ_N)$。特别这些不是经新算法选出的分母。
全部只沿前稿已付的 $S_4$ 支持使用。
纯式取
$$
C(h,Z)=A_cK_c+B_cL_c,\quad
\mathfrak C=D_h^2(h-1)K_NJ_N C,
$$
固定
$$
\boxed{
\mathcal F(h,Z)=2\mathfrak C(h,Z),\qquad
\mathcal G(h,Z)=2D_h(h-1)^2K_N\,\mathcal R_E(h,Z).}
\tag{21}
$$
(14)和前稿(65)给其完整 ordinary 原来源。
其清分母只正乘已付 $S_4$ 因子；不反 $\mathcal F,\mathcal G$ 或它们的首项。

全部系数在 $\mathbb Z[h]$：
因 $n=N_h/D_h$、$R=(2h^2+2h-1)/D_h$、
$f=(hZ-1)/(h-1)$、
$M_*=M_N/(2D_h)$、
$v_*=6D_h(h-1)Z^2/K_N$，
(21)的因子2清除仅存的有理常数分母。
另保
$$
\mathcal N(h,Z)=2D_h(h-1)^2K_N\,\mathcal R_N(h,Z)
\in\mathbb Z[h,Z],
\qquad \deg_Z\mathcal N\le4,
\tag{22}
$$
及(20)全部原标签。它不被(21)取代。

由显示定义直接得
$$
\deg_Z\mathcal F\le6,\quad \deg_Z\mathcal G\le3,
\qquad
\deg_h\mathcal F\le17,\quad\deg_h\mathcal G\le9.
\tag{23}
$$
具体次数账是：
$K_N,S_{2N},S_{3N}$ 的 $h$ 次数至多4，
$J_N,\Sigma_N$ 至多7，$\Pi_N$ 至多9。
在前稿的 $C$ 中，
$A_c$ 的 $h$ 分子至多3，
$K_c$ 的共同分子至多12，
$B_c$ 的共同分子至多9，
$L_c$ 的共同分子至多3；
按(21)清分母后分别给至多16及17。
(13)各项乘 $D_h(h-1)^2K_N$ 后至多9。
这只是由完整公式得出的上界，没有程序展开、profile或因式分解。

## 7. h=3的模7完整显示表与九列非零见证

以下只对(21)的两个整多项式系数取模7，再令 $h=3$。
不是将原物理解特化为有限域点，也不是把有未知分母的表达式直接代入。
为了手核清分子，用
$$
k=1-Z,\quad
J=Z^3+2Z^2+2,\quad
\Sigma=Z^3+5Z^2+5Z+4,\quad
P=2Z^4+Z^3+3Z
$$
简写定义环境的有理式。
此时
$$
D_h=1,\quad n=5,\quad a=3,\quad f=5Z+3,\quad M_*=2,
\quad k_h=k,\quad v_*=\frac{3Z^2}{k},
$$
$$
H=5,\quad l=4,\quad R=2,\quad d_*=3Z+1,
$$
$$
s_2=\frac{Z^2+5Z+2}{k},\qquad
s_3=\frac{3Z^2+3Z+4}{k},
$$
$$
j_h=\frac Jk,\qquad \sigma=\frac{\Sigma}{J},
\qquad \pi=\frac{P}{kJ},\qquad
K_N=4k,\quad J_N=4J.
\tag{24}
$$
所有中间分子由前稿(48)逐项可得；$k,J$ 在这里不被当成已付有限域常数。

前稿四个纯系数分别为
$$
A_c=2,\quad B_c=6Z+3-4\sigma,\quad
K_c=\sigma k+4\pi,\quad L_c=6+5Z.
$$
故
$$
kJ C=5Z^6+4Z^5+5Z^4+Z^3+Z+4.
$$
同时由(13)逐项收得
$$
\mathcal R_E=2Z^2+5Z+1+3v_*,
\qquad
k\mathcal R_E=5Z^3+6Z^2+4Z+1.
\tag{25}
$$
结合(21)实际清分母的常数，
$$
\boxed{
\begin{aligned}
\overline{\mathcal F}
&=5Z^6+4Z^5+5Z^4+Z^3+Z+4,\\
\overline{\mathcal G}
&=6Z^3+3Z^2+2Z+4 .
\end{aligned}}
\tag{26}
$$
次数6和3均保持。

令
$$
f_7=3\overline{\mathcal F}
=Z^6+5Z^5+Z^4+3Z^3+3Z+5,
$$
$$
g_7=6\overline{\mathcal G}=Z^3+4Z^2+5Z+3,
\qquad s_7=Z^2+3Z+6.
$$
完整短除为
$$
f_7=(Z^3+Z^2+6Z+6)g_7+6s_7,
$$
$$
g_7=(Z+1)s_7+(3Z+4),\qquad s_7(1)=3\ne0.
\tag{27}
$$
所以(26)两个显示多项式互素。
geometry独立纯手核的范围仅为(27)的有限短除，
不把该局核扩大成整参数原来源或任何长度结论。

固定九列
$$
\mathcal F,\ Z\mathcal F,\ Z^2\mathcal F,\
\mathcal G,\ Z\mathcal G,\ Z^2\mathcal G,\
Z^3\mathcal G,\ Z^4\mathcal G,\ Z^5\mathcal G
\tag{28}
$$
在系数升幂 $1,Z,\ldots,Z^8$ 的矩阵记为 $\mathsf S_9(h)$。
(26)–(27)及次数保持证明
$$
R_\ell(h)=\det\mathsf S_9(h)\in\mathbb Z[h]\setminus\{0\}.
\tag{29}
$$
无需求其任何系数、因子、根或数值。
(23)同时给
$$
\deg_h R_\ell\le3\cdot17+6\cdot9=105.
\tag{30}
$$

## 8. 完整ordinary返回：先只得到纯h的Artin基

字面伴随式
$$
\mathsf S_9(h)\operatorname{adj}(\mathsf S_9(h))e_0
=R_\ell(h)e_0
$$
按(28)的同一列顺序给
$$
R_\ell(h)=A(h,Z)\mathcal F(h,Z)+B(h,Z)\mathcal G(h,Z),
\quad \deg_ZA\le2,\quad\deg_ZB\le5.
\tag{31}
$$
这些是具体九列伴随的多项式操作数，不要求某个参数首项或行列式可逆。
把(21)、(14)及前稿(65)的实际来源代入，
再接(6)–(10)及前稿全部坐标有限差，
得到原完整
$$
\boxed{R_\ell(h)\in I+(\mathcal D,\ell).}
\tag{32}
$$
因此(29)不是只在点集上的resultant消零，也不是根的存在性论证。
所有 $h$ 因子及其原重数都在同一完整多项式中保留。

到本节为止，仅把纯 $h$ 的像放入
$\mathbb Q[h]/(R_\ell)$ 及其已付纯 $h$ 支持的局部化；
这个纯参数代数的长度至多105。
此时尚不能仅凭(31)把整个 $(h,Z)$ 核心宣称有限。
以下独立给出所缺的全部系数content证书与保nil的有限过程。

后续输入还必须同时保前稿的
$Q_0,G_M,G_E$、完整十五原值、实际匹配行、
本篇(20)、(22)的 $N_2$ 行、
以及未用的原高PN/mean/固定 $K$ 相容。
不能用(31)把这些原行从模型中删除。
本篇没有登记或执行任何计算，亦未延长、重排或续跑任何旧预算。


## 9. 完整三次系数content证书：不倒任一单头

只为本节记
$$
r_h=h-1,\quad D_h=3h-1,\quad H_0=2h-1,\quad
\lambda_h=-\frac{hH_0(h+1)}{D_h}.
$$
由全部显示定义字面得到
$$
k_h=\frac{(2h^2+3h-3)Z+2h\lambda_h}{2r_h},
\qquad
K_N=D_h(2h^2+3h-3)Z-2h^2H_0(h+1).
\tag{33}
$$
在(13)中分离已经明确的 $v_*$ 项，写
$$
\mathcal R_E=\mathcal E_{\rm pol}(h,Z)+\lambda_h v_*,
\qquad \deg_Z\mathcal E_{\rm pol}\le2.
$$
其常数与二次系数分别是
$$
[Z^0]\mathcal E_{\rm pol}=-\frac{4h^2\lambda_h}{r_h^2},\qquad
[Z^2]\mathcal E_{\rm pol}=\frac{2h^3+11h^2-10h+5}{2r_h^2}.
\tag{34}
$$
例如常数分子的完整合并是
$$
\begin{aligned}
&(4h^2+h-1)(h-1)^2
+2h(2h^2+3h-1)(h-1)+D_h^2(h+1)\\
&\hspace{25mm}=4h^2(2h-1)(h+1),
\end{aligned}
$$
再乘 $h/[D_h(h-1)^2]$ 即(34)首式。
二次系数则来自
$$
6(h-1)^2+(h+1)(2h^2+3h-1)
=2h^3+11h^2-10h+5.
$$
这两个系数均取自同一(13)，其全部原来源由(14)保留。

写固定整多项式
$$
\mathcal G(h,Z)=g_3(h)Z^3+g_2(h)Z^2+g_1(h)Z+g_0(h).
$$
由(21)、(33)–(34)，因 $K_Nv_*=V_N$ 的 $Z$ 次数为2，
完整两个系数恰为
$$
\boxed{
\begin{aligned}
g_0(h)&=-16h^5(h+1)^2(2h-1)^2,\\
g_3(h)&=(3h-1)^2(2h^2+3h-3)
(2h^3+11h^2-10h+5).
\end{aligned}}
\tag{35}
$$
不要求另外两个系数为零或可逆。

令
$$
c_0=-\frac34,\qquad
q_3(h)=\frac{g_3(h)-c_0}{2h-1}\in\mathbb Q[h],\qquad
u_0(h)=-16h^5(h+1)^2.
\tag{36}
$$
多项式差商存在的证据是字面
$g_3(1/2)=-3/4$；这只核一个明确显示多项式的有理值，
没有调用或假设原物理解。
$u_0$ 只由此前已付的 $h,h+1$ 及非零有理常数组成。

完整ordinary系数恒等式为
$$
\boxed{
1=\frac{g_3}{c_0}\left(1-\frac{H_0q_3}{c_0}\right)
+\frac{q_3^2}{c_0^2u_0}\,g_0 .}
\tag{37}
$$
证明仅用 $g_3=c_0+H_0q_3$、$g_0=u_0H_0^2$；
两个平方项精确抵消。
这里没有反 $H_0$，没有反 $g_3$ 或 $g_0$。
其作用是证明 $\mathcal G$ 的全部系数在旧支持环中生成单位理想。

特别，$g_0,g_3$ **只是同一原多项式 $\mathcal G$ 的系数，
不是新增原方程**；本文没有从 $\mathcal G(h,Z)\in J_\ell$
推断 $g_i(h)\in J_\ell$。
(37)也不是把任一单头付成全图单位。
当三次头为零时，二次、一次、常数及其厚度仍在完整 $\mathcal G$ 中，
只依据(37)知道所有系数不能同时落在同一最大理想。

## 10. 有限过程、315/1260界与准确支持顺序

取已付的纯 $h$ 因子
$$
s_h=h(h-1)(h+1)(3h-1)(2h^2+2h-1),
$$
先定义
$$
A_0=\mathbb Q[h,s_h^{-1}]/(R_\ell(h)).
\tag{38}
$$
这是长度至多105的Artin代数。
如果 $R_\ell$ 是非零常数，该代数就是零环，以下结论仍成立。
如果不为常数，始终使用完整 $R_\ell$，不删除重因子。

把 $A_0$ 写成其有限个Artin局部块 $A_\nu$ 的乘积。
这一步只是有限Artin代数的结构证明，不是一次新的程序因式分解。
令 $\mathfrak n_\nu$ 为块的最大理想，取有限
$\mathfrak n_\nu^{N_\nu}=0$。
由(37)，$\overline{\mathcal G}\in(A_\nu/\mathfrak n_\nu)[Z]$
不是零多项式。
设其最高非零次数为 $d_\nu\le3$。
那么 $g_{d_\nu}$ 在该局部块内为单位，更高系数都属于 $\mathfrak n_\nu$。
这没有在原整个图上反一个未知首项；
不同完整局部块可以有不同的 $d_\nu$，降头块全部保留。

下面给出不用循环Nakayama的显式有限校正。
除以块内的 $g_{d_\nu}$，把多项式写为
$$
\widetilde G=U_1P_1+E_1,\qquad
U_1=1,\quad P_1\ \text{首一且次数 }d_\nu,\quad
E_1\in\mathfrak n_\nu A_\nu[Z],
\tag{39}
$$
其中 $P_1$ 就取 $\widetilde G$ 的低于等于 $d_\nu$ 部分。
归纳设
$$
\widetilde G=U_kP_k+E_k,\quad
U_k\equiv1\pmod{\mathfrak n_\nu},\quad
P_k\ \text{首一 }d_\nu\text{ 次},\quad
E_k\in\mathfrak n_\nu^k A_\nu[Z].
$$
只对首一 $P_k$ 作有限多项式除法：
$$
E_k=Q_kP_k+R_k,\qquad \deg R_k<d_\nu.
$$
每一步只加减同一理想中的系数，所以
$Q_k,R_k\in\mathfrak n_\nu^k A_\nu[Z]$。
定义
$$
\boxed{
U_{k+1}=U_k+Q_k,\qquad
P_{k+1}=P_k+R_k,\qquad
E_{k+1}=(1-U_{k+1})R_k.}
\tag{40}
$$
则字面仍有
$\widetilde G=U_{k+1}P_{k+1}+E_{k+1}$，
而 $E_{k+1}\in\mathfrak n_\nu^{k+1}A_\nu[Z]$。
有限 $N_\nu$ 步后误差为零。
并且 $U_k\equiv1\bmod\mathfrak n_\nu$，所以
$$
U_k^{-1}=\sum_{j=0}^{N_\nu-1}(1-U_k)^j
\tag{41}
$$
是实际有限多项式逆。
于是
$$
A_\nu[Z]/(\mathcal G)
=A_\nu[Z]/(P_{\rm final})
$$
由 $1,Z,\ldots,Z^{d_\nu-1}$ 自由生成；
$d_\nu=0$ 时 $P_{\rm final}=1$，该块为零。
这里每个有限除法与校正都在完整原厚度块中，
没有先约化再把点数冒充长度。

故
$$
\dim_{\mathbb Q} A_0[Z]/(\mathcal G)
=\sum_\nu d_\nu\dim_{\mathbb Q}A_\nu
\le3\cdot105=315.
\tag{42}
$$
**到有限性已证明以后**，才对前稿 $S_4(h,Z)$ 的其余纯参数因子局部化，
并加入 $\mathcal F,\mathcal N,Q_0,G_M,G_E$ 等必要关系。
Artin代数的这样的商与局部化不会增加长度；
局部化处理整个不支持块，同时保留剩余块的全部nil。

再按前稿构造
$$
\mathcal B[U,\Theta]/(U^2-\sigma U+\pi,\Theta^2),
\tag{43}
$$
其中 $\mathcal B$ 是上述纯 $(h,Z)$ 支持局部化后的必要基。
两式都首一，因此(43)初始相对自由四维，
基为 $1,U,\Theta,U\Theta$，其 $\mathbb Q$ 长度至多
$$
\boxed{4\cdot315=1260.}
\tag{44}
$$
前稿所有节点匹配、真实十五原行、原二次模关系返回、
以及此有限归一参数代数中实际已付的支持，仍继续取商或作Artin局部化，
不增加这个归一必要核心的上界。
$\Theta^2=0$ 保留整个 $\delta_\times^2=0$，没有令 $\Theta=0$。

这一步之后才附加 $m^{\pm1},\kappa^{\pm1}$ 及实际
$\delta_\times=m\Theta$、$p=mZ/\kappa$、完整trace与Gram运输。
本文不把自由的 $m,\kappa$ 尺度计入1260；
任意后来涉及这些尺度或真实物理germ的额外局部化，
不能无条件继承一个绝对位置长度或新的全局有限模结论。
真实固定 $K$ 的位置、全部高 $P/N$、未消费的mean条件仍需继续加入。

这证明的是有明确原来源和全厚度的有限必要归一核心，
没有排除该核心的每个完整块，也没有证明整个 $J_\ell$ 图为空。
本篇所有工作仍为纯手推和文本保存，没有执行(39)–(41)、求九列行列式、
因式分解 $R_\ell$、构造任何字段或运行任何新旧研究源码。
