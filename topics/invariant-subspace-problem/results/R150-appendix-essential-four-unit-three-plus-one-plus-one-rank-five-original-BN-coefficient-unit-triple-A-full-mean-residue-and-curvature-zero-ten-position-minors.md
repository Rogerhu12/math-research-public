# R150：一般 311 的原 BN 系数单位、三重 A 的完整 mean 留数与曲率零两平面的十个位置子式

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明；数学程序、导入、AST、pilot、因式及新 FIRST 次数均为0。

## 1. 原范围与两层结论

I 始终表示原 essential-four、rank H5、同一个 L 为单位、真实支撑
3A+B+C 的完整普通理想。原 P16、N11、五条 mean、全部实际位置、
物理幅度、germ、rank 条件和固定 K 全保留。

本篇先在一般 311 上证明完整未除二 polar BN 的系数生成单位理想，
并用真实 Hermite 右逆将这个单位回到 ambient 二次型的系数。
此步不取 p=0，不使用 chi、D、F-m 或任何活动边的新逆。

随后在已经付款的 p=0 图中，使用同一原桥及两张实际 A=2、A=-6 图，
把五条 mean、全 N 和实际中心接到固定的10×9矩阵，
并逐个给出全部十个九阶子式的普通原来源。
其纯位置坐标为 s=x+y、pi=xy；支撑包含
s²-4pi、d(x)d(y)及实际首 Gram 差所给的 W(s,pi)，不反 pi。

这里没有证明十个子式的共同零集有限或为空。
单独的模7满秩特化只证明限制后的系数多项式并非全部恒零；
该特化不是物理解，且不使用它那里为零的支撑逆。

准确前置：

- 原一般 311 完整有限代数、D/P/N/mean：
  e75f291baea3e8b5fa317966a8672289845d81d4；
  同一十五标签的完整表为1a017ad5a62b261bcbdd01492a5f1ed74cc11035，§2。
- 整个 p=q=0 原物理面的 ordinary 排除：
  e981562c043021a4a5d8ca59545817f8aedf7b03，4188，尤其(1)、(42)–(46)。
- p0 的两个真实 A 分量及全部实际 germ/尺度：
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd，4212，§2–4、§8。
- 原固定 K：
  303ee02c675847995792a0c174d2312b88bd181c，§1。
- 通用 conic 十元、trace-free 九元及完整10×9矩阵：
  f6e1c09663e80c1145437984568d85dfc3dacc38，4166，§2–3，
  20319字节、607换行。

4166 的物理单位来源是四邻孤立点的 Omega_w。
本篇仅使用其通用矩阵定义；该四邻付款、四条 Ui、活动边、
I3覆盖或特殊2+2权重均不迁入311。
本篇的新 BN/Hermite 付款是下面独立给出的完整原来源。
4215 的全七 QQ(t)[m] 未返尾以及其它冻结入口不因本篇改变。

## 2. 完整一般 311 极式与四个系数

原交换代数、trace 及局部基为
$$
\mathcal A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1,
$$
$$
e_0=e_A,\quad e_1=\epsilon,\quad e_2=\epsilon^2,\quad e_B,\quad e_C.
$$
kappa、b、c 为同图旧单位。原对称 Gram 与 D 为
$$
G_{\rm pr}=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s_A&h&j\\
u&w&h&0&\ell\\
v&r&j&\ell&0
\end{pmatrix},\qquad
D=G_{\rm pr}H_\tau,
$$
$$
H_\tau=
\begin{pmatrix}
a&0&\kappa&0&0\\
0&\kappa&0&0&0\\
\kappa&0&0&0&0\\
0&0&0&b&0\\
0&0&0&0&c
\end{pmatrix}.
\tag{1}
$$
令 d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C)、F=tau(d)/2，
z=kappa p。各 T_j 是 Gpr 的行，作为 A 的元素。
完整未除二 polar 固定为
$$
\begin{aligned}
B_N(X,Y)={}&
\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)\\
&+2F\tau X\tau Y+\tfrac12\tau(XDY).
\end{aligned}
\tag{2}
$$
定义 H_N 为这个 polar 的矩阵：
$$
B_N(X,Y)=X^{\mathsf T}H_NY,\qquad
N(X)=\tfrac12X^{\mathsf T}H_NX.
\tag{3}
$$
以下所有 trace、留数和系数单位均使用(3)的约定。

写 B_{ij}=BN(ei,ej)。直接展开(1)(2)，在未取任何原源商的环中有
$$
\boxed{
\begin{aligned}
B_{22}&=2\kappa^2(F-m),&
B_{11}&=\kappa(m-F-z),\\
B_{12}&=-\kappa^2\nu,&
B_{01}&=\kappa[(1-a)\nu+\kappa q/2].
\end{aligned}}
\tag{4}
$$
例如 D epsilon=kappa T1、D epsilon²=kappa T0，
所以 B11 中的最后项为-kappa²p；B01 的最后项为kappa²q/2。
没有固定 F 或 d 去改变原 Gram。

因此两个原坐标字面恢复为
$$
\boxed{
p=-\frac{B_{22}+2\kappa B_{11}}{2\kappa^3},\qquad
q=\frac{2B_{01}}{\kappa^2}+
  \frac{2(1-a)B_{12}}{\kappa^3}.}
\tag{5}
$$
这两式不需要某一个 B_ij 为单位。

## 3. 从4188原普通1到完整 BN 系数单位

把4188(42)及其(43)–(46)的固定有限回填写成
$$
1=A_I+pU_p+qU_q,\qquad A_I\in I.
\tag{6}
$$
这里 A_I、Up、Uq 指该已刊证书实际定义的普通乘子：
从两物理端点、原尺度和有限差商收集 p_raw/q_raw 系数，
随后按同图已付规范变换运输到(1)。
它们不是新增未知变量或只根据点集空性断言存在的乘子。

代入(5)即得
$$
\boxed{
1=A_I-\frac{U_p}{2\kappa^3}B_{22}
-\frac{U_p}{\kappa^2}B_{11}
+\frac{2U_q}{\kappa^2}B_{01}
+\frac{2(1-a)U_q}{\kappa^3}B_{12}.}
\tag{7}
$$
于是完整 BN 系数在一般311的原商中生成单位理想。
只用原 kappa 逆；未将 p0 内部的 q、chi 或其它条件单位迁到一般图。

若当前使用的是带定义误差的独立 HN，逐项在(7)保留
B_ij-(HN)_ij；它们由完整(2)的系数定义给出。
逆元的普通父费用统一在§10列明。

## 4. 实际五列及全部 Hermite 右逆

先在一张合法的原 A 坐标图把 A 移到0。
B、C 与 A 的原齐次差为单位，因此它们有全图倒数坐标 x、y，
包括 B∞ 对应 x=0、C∞ 对应 y=0。原 B-C 差给 x-y 为单位。
写 v(T)=(1,T,...,T^5)^t，vhom(x,1)=(x^5,x^4,...,1)^t。

一般实际五列有形状
$$
\begin{aligned}
U_0&=\gamma E_0,&
U_1&=\gamma\lambda(E_1+\beta_gE_0),\\
U_2&=\gamma\lambda^2(E_2+\alpha_gE_1+\delta_gE_0),&
U_B&=\Gamma_Bv_{\rm hom}(x,1),\quad
U_C=\Gamma_Cv_{\rm hom}(y,1).
\end{aligned}
\tag{8}
$$
gamma、lambda、GammaB、GammaC 均为原物理尺度单位；
它们及 K 同步运输，不是另选的自由 Gram。
置 Q(X)=U^tKX。

令
$$
b_2(T)=(1-xT)(1-yT),\quad s_1=x+y,\quad s_2=x^2+xy+y^2.
$$
以下五个次数至多五的多项式均有显式旧分母：
$$
\begin{aligned}
L_0={b_2\over\gamma}
 \{1+(s_1-\beta_g)T+
 (s_2-\beta_gs_1+\alpha_g\beta_g-\delta_g)T^2\},\\
L_1={Tb_2\over\gamma\lambda}\{1+(s_1-\alpha_g)T\},\qquad
L_2={T^2b_2\over\gamma\lambda^2},\\
L_B={T^4(1-yT)\over\Gamma_B(x-y)},\qquad
L_C={T^4(1-xT)\over\Gamma_C(y-x)}.
\end{aligned}
\tag{9}
$$
令 Z_j=K^-1 coef(L_j)，则字面
$$
\boxed{Q(Z_0)=e_0,\quad Q(Z_1)=e_1,\quad Q(Z_2)=e_2,\quad
Q(Z_B)=e_B,\quad Q(Z_C)=e_C.}
\tag{10}
$$
前三个式只需检查 T0/T1/T2 三个系数；后三个 A 条件因 T4 因子自动为零。
simple 评价使用齐次五次：
例如 [T4(1-yT)]hom(1,x)=x-y，
故(10)在 x=0 或 y=0 时仍然成立。
没有反 x、y、任何未知系数头或某条活动 Gram 边。

设
$$
C_{\rm amb}=KUH_NU^{\mathsf T}K.
\tag{11}
$$
于是 v^t Camb v=2N(Q(v))，且
$$
\boxed{Z_r^{\mathsf T}C_{\rm amb}Z_s=B_{rs}.}
\tag{12}
$$
令 Lambda(C) 为(7)中四个 B 配对分别换成 Zr^t C Zs 后的线性泛函。
由(7)(12)，一般311上已有
$$
\boxed{1=A_I+\Lambda(C_{\rm amb}).}
\tag{13}
$$
这就是本篇 ambient C 系数的原普通单位来源。
若不用 simple 的两个右逆，前三个 L0/L1/L2 已足够证明(13)；
因此(13)本身只用 gamma、lambda 的旧逆，不需要 x-y 的逆。
全部五列列在(9)，用于明确完整实际曲线范围。

## 5. 五条原 mean 的合流恒等式

以下先采用合法 epsilon 坐标使lambda=1，并按原 common scale 规范为
$$
U=(GE_0,\ G(E_1+\beta_gE_0),\
G(E_2+\alpha_gE_1+\delta_gE_0),\ v_B,\ v_C),
\qquad U^{\mathsf T}KU=G\,G_{\rm pr}.
\tag{14}
$$
G 是原 sigma gamma²；其原定义和逆费用保留。
这只是同一物理对象的已付可逆坐标变化，没有取平方根。

完整 mean 是
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,\qquad
E=e-2Dd-2d^2+4Fd.
\tag{15}
$$
在一般 p、q、w、r 上，直接由(1)(2)(15)得到
$$
\boxed{
\begin{aligned}
B_N(e_2,T_0)&=\kappa E_0/2,\\
B_N(e_1,T_0)+B_N(e_2,T_1)&=\kappa E_1/2,\\
B_N(e_0,T_0)+B_N(e_1,T_1)+B_N(e_2,T_2)
&=(aE_0+\kappa E_2)/2,\\
B_N(e_B,T_B)&=bE_B/2,\qquad
B_N(e_C,T_C)=cE_C/2 .
\end{aligned}}
\tag{16}
$$
这里包含一般 p²、q nu 和全部 odd 项。
例如前一式用
tau(d T0)=kappa m p+bu B+cv C，
tau(epsilon² D T0)=kappa(bu²+cv²)，
正好返回完整 E0，而不是 p0 的删项代表。

由(11)(14)及循环 trace，
$$
\boxed{\operatorname{tr}(K^{-1}C_{\rm amb})
={G\over2}(aE_0+\kappa E_2+bE_B+cE_C).}
\tag{17}
$$
(16)(17)不需要 p=0；下一节的合流式也不需要。

## 6. 实际三重中心与五条 mean 的全余式

在同一中心帧中令
$$
f(T)=T^3(1-xT)(1-yT)=T^3-sT^4+\pi T^5,\qquad
n_f=K^{-1}\operatorname{coef}f .
\tag{18}
$$
每个实际 A jet 和两个 simple 列都被 coef(f) 杀掉。
这包含 A2 的两个低 germ 项，也包含 x=0/y=0 的齐次评价。
所以
$$
\boxed{U^{\mathsf T}\operatorname{coef}f=0,\qquad
C_{\rm amb}n_f=0}
\tag{19}
$$
在完整实际定义环中已经字面成立，不是由 N 或 mean 商推得。

对任意对称 C，沿4166(6)定义
$$
\begin{aligned}
A_C&=K^{-1}C,\qquad
d_l(T)=\sum_{r>l}f_rT^{r-l-1},\\
\mathcal R_f(C;T)
&=\sum_{l,j=0}^5(A_C)_{lj}d_l(T)T^j
-f(T)\sum_{j>l}(A_C)_{lj}T^{j-l-1}.
\end{aligned}
\tag{20}
$$
全部求和有限，次数至多四，不需要 f5 可逆。
最高项仍是字面式
$$
[T^4]\mathcal R_f(C)=f_5\operatorname{tr}(K^{-1}C)-(Cn_f)_5.
\tag{21}
$$

对真实 Camb，本篇的合流替代式为
$$
\boxed{
\begin{aligned}
\mathcal R_f(C_{\rm amb})={G\over2}\bigg[
&(aE_0+\kappa E_2){f\over T}
+\kappa\{E_1+(\alpha_g-\beta_g)E_0\}{f\over T^2}
+\kappa E_0{f\over T^3}\\
&-bxE_B{f\over1-xT}
-cyE_C{f\over1-yT}\bigg].
\end{aligned}}
\tag{22}
$$
这里五个商全部是实际多项式：
前三项由 T3 整除，后两项由 f 的显示线性因子整除。
它们不是参数环中的未知有理函数逆。

给出不依赖约化或简单化 triple 点的推导。
(20)作用于一项 uw^tK 时，等于 u 对
$$
{f(T)K(w,v(Z))-f(Z)K(w,v(T))\over T-Z}
\tag{23}
$$
的系数泛函。对于 u=E0,E1,E2，f 的 T3 因子依次给
$$
f{K(w,E_0)\over T},\quad
f\left\{{K(w,E_0)\over T^2}+{K(w,E_1)\over T}\right\},
$$
$$
f\left\{{K(w,E_0)\over T^3}+{K(w,E_1)\over T^2}
+{K(w,E_2)\over T}\right\}.
$$
代入(14)的实际三个 germ，并用
$$
Q(E_0)=T_0,\quad Q(E_1)=T_1-\beta_gT_0,\quad
Q(E_2)=T_2-\alpha_gT_1+(\alpha_g\beta_g-\delta_g)T_0
$$
后，f/T 系数是(16)的三项和；
f/T² 系数保留 alpha_g-beta_g，f/T³ 系数是第一条(16)。

对 simple 列，不反 x。把(23)按 Z 齐次化到四次后评价(1,x)，
再乘来自五次 primitive 列的 x，
得到 -x f/(1-xT) 乘原 BN(eB,G TB)；C 同理。
这个恒等可直接乘回1-xT逐系数核验。
因1-xT常项为1，有限多项式的逐系数取消在任意底环成立。
因此 x=0、y=0 及全部 nil 都已经包含在(22)内。

### 6.1 五条 mean 的普通反向恢复

置
$$
A_E=aE_0+\kappa E_2,\qquad
B_E=E_1+(\alpha_g-\beta_g)E_0,\qquad
r_j=[T^j]\mathcal R_f(C_{\rm amb}),\quad
r_{\rm tr}=\operatorname{tr}(K^{-1}C_{\rm amb}).
$$
由(17)(22)完整收项得
$$
\begin{aligned}
2r_0/G&=\kappa E_0,\\
2r_1/G&=\kappa(B_E-sE_0),\\
2r_2/G&=A_E-\kappa sB_E+\kappa\pi E_0,\\
2r_3/G&=-sA_E+\kappa\pi B_E-bxE_B-cyE_C,\\
2r_{\rm tr}/G&=A_E+bE_B+cE_C,\qquad
r_4=\pi r_{\rm tr}.
\end{aligned}
\tag{24}
$$
前三行按固定次序恢复 E0、E1、E2，只除旧 G、kappa、2。
随后令
$$
M_0=2r_{\rm tr}/G-A_E,\qquad
M_1=-2r_3/G-sA_E+\kappa\pi B_E .
$$
则
$$
\boxed{
E_B={M_1-yM_0\over b(x-y)},\qquad
E_C={xM_0-M_1\over c(x-y)}.}
\tag{25}
$$
原 b、c、B-C 支撑差支付全部分母。
所以五条 mean 与 trace 加 Rf 的0、1、2、3次系数普通等价；
Rf的四次头由(21)准确返回，没有漏掉 triple 的某一个 mean。

## 7. 两个实际 A 图及固定九元空间

从此只取原 p=0。4212的准确物理身份给
(A-2)(A+6)=0，差8的原 CRT 保全部厚度。
A∞ 的原零面也已在其准确分类中回到这两个分量。
不将这个定位迁到一般311。

在 A=2、A=-6 平移后的帧中，K 的完整固定矩阵是
$$
K_A=
\begin{pmatrix}
0&0&0&-q_0&5&-r_0\\
0&0&q_0&b_3&5r_0&-1\\
0&q_0&s_0&-4r_0&5&0\\
-q_0&b_3&-4r_0&-8&0&0\\
5&5r_0&5&0&0&0\\
-r_0&-1&0&0&0&0
\end{pmatrix},
\tag{26}
$$
$$
(q_0,s_0,r_0,b_3)=
(-16,-42,3,16)\quad\hbox{或}\quad(144,-234,-5,112).
$$
它们是同一个原 K 的 Sym5 平移，
det K_A=-25600；没有参数头的逆。

用辅助字母 A0,...,A9 写通用 conic 矩阵，避免与活动权同名：
$$
\mathcal C(\mathbf A)=
\begin{pmatrix}
0&0&A_0&A_1&A_2&A_3\\
0&-2A_0&-A_1&A_4-2A_2&A_5-2A_3&A_6\\
A_0&-A_1&2A_2-2A_4&A_3-A_5&A_7-2A_6&A_8\\
A_1&A_4-2A_2&A_3-A_5&2A_6-2A_7&-A_8&A_9\\
A_2&A_5-2A_3&A_7-2A_6&-A_8&-2A_9&0\\
A_3&A_6&A_8&A_9&0&0
\end{pmatrix}.
\tag{27}
$$
它是 v(T)^t C v(T)=0 的完整十元自由空间。
记 C^nu 为(27)的十个系数矩阵，nu=0,...,9，
ell_A(C)=tr(K_A^-1 C)。

C^0 的双变量多项式是(T-t)²，故在平移下不变。
由原4166(4)的精确值，
$$
\ell_A(C^0)=-1/64,\qquad
D_A^\nu=C^\nu+64\ell_A(C^\nu)C^0,\quad1\le\nu\le9.
\tag{28}
$$
九个 D_A^nu 是完整 conic 且 trace-free 的自由基。
只含固定有理数，不选择某个未知 minor 或物理头。

取固定对角截面
$$
S_{2j}=E_{jj},\qquad
S_{2j+1}=(E_{j,j+1}+E_{j+1,j})/2 ,
\tag{29}
$$
其中偶下标0到10、奇下标1到9。
任意对称 C 的 h_k=[T^k]v^tCv 给
$$
C^\sharp=C-\sum_{k=0}^{10}h_kS_k,\quad
e_{\rm tr}=\ell_A(C^\sharp),\quad
C^\flat=C^\sharp+64e_{\rm tr}C^0.
$$
于是存在按矩阵条目直接提取的九列 b_nu，使字面
$$
\boxed{
C=\sum_{\nu=1}^9b_\nu D_A^\nu+\Xi,\qquad
\Xi=\sum_{k=0}^{10}h_kS_k-64e_{\rm tr}C^0.}
\tag{30}
$$
例如(27)的十列提取顺序为
C02,C03,C04,C05,C13+2C04,C14+2C05,C15,C24+2C15,C25,C35；
trace 修正仅改变第0列，其余九列即 b_nu。

对真实 Camb，h_k 是全部原2N曲线系数；
e_tr 由(17)和 sum h_k ell_A(S_k) 原返回。
因此 Xi 的每项有全 N、五 mean 和实际定义差的普通父标签。

## 8. 全部十个九阶子式的普通原乘子

对每个固定 A，定义完整矩阵
$$
\boxed{
\mathcal M_A(s,\pi)=
\left[
\begin{array}{c}
D_A^\nu K_A^{-1}(0,0,0,1,-s,\pi)^{\mathsf T}\\
[T^0]\mathcal R_f(D_A^\nu)\\
[T^1]\mathcal R_f(D_A^\nu)\\
[T^2]\mathcal R_f(D_A^\nu)\\
[T^3]\mathcal R_f(D_A^\nu)
\end{array}\right]_{\nu=1,\ldots,9}.}
\tag{31}
$$
所有十行、九列固定按显示次序。全部条目在 QQ[s,pi] 中，
次数至多一次；没有删掉任何一行或一个退化头。

由(19)(22)(30)，
$$
\mathcal M_A\,\mathbf b=\mathbf r,\qquad
\mathbf r=
\begin{pmatrix}
-\Xi n_f\\
[T^0](\mathcal R_f(C_{\rm amb})-\mathcal R_f(\Xi))\\
[T^1](\mathcal R_f(C_{\rm amb})-\mathcal R_f(\Xi))\\
[T^2](\mathcal R_f(C_{\rm amb})-\mathcal R_f(\Xi))\\
[T^3](\mathcal R_f(C_{\rm amb})-\mathcal R_f(\Xi))
\end{pmatrix}.
\tag{32}
$$
前六行若使用独立 raw C，准确再加 DeltaC n_f；
后四行准确加 Rf(DeltaC)，全部见§10。

由本篇新(13)，置
$$
u_\nu=\Lambda(D_A^\nu),\qquad e_0=A_I+\Lambda(\Xi).
$$
则
$$
1=\mathbf u^{\mathsf T}\mathbf b+e_0.
\tag{33}
$$
这里 u_nu 可依赖原权、germ 及4188的实际父乘子；
它们不是纯位置单位，也没有把九列中的某一列倒掉。

对 i=1,...,10，令 Ji 为删除第i行后的九行，保持原行次序，
$$
\Delta_i^A(s,\pi)=\det(\mathcal M_A)_{J_i}.
$$
逐个乘其伴随，得到十条完整 ordinary 身份
$$
\boxed{
\Delta_i^A=
\mathbf u^{\mathsf T}\operatorname{adj}((\mathcal M_A)_{J_i})
\,\mathbf r_{J_i}+\Delta_i^A e_0,\qquad1\le i\le10.}
\tag{34}
$$
因此在相应 A 分量上，全部十个子式都属于 I+(p,A-Astar)，而非仅其 radical。
(34)不要求任意一个子式非零，更不根据行数推断余维。
这里的系数单位由一般311的(7)(9)支付，绝不是4166的四邻 Omega_w。

## 9. 完整位置支持及有序双覆盖

沿4212的真实归一，令
$$
d(X)=-q_0X^2+5X-r_0,\qquad
e(X)=q_0X^3+b_3X^2+5r_0X-1.
$$
原两个 simple 列是
$$
v_B={v_{\rm hom}(x,1)\over d(x)},\qquad
v_C={t\,v_{\rm hom}(y,1)\over d(y)}.
\tag{35}
$$
所以 d(x)、d(y) 是原幅度及 A-B/A-C 边已经付款的单位。
原 t、t-1、x-y 及 delta=r-tw 也按同 p0 来源保留。

置
$$
\Delta_{\rm pos}=s^2-4\pi,\quad
A_d=5-q_0s,\quad B_d=q_0\pi-r_0,
$$
$$
\boxed{D_d=B_d^2+sA_dB_d+\pi A_d^2=d(x)d(y).}
\tag{36}
$$
这是模 X²-sX+pi 的字面线性余式 d(X)=Ad X+Bd 后的乘积；
未反 pi 或 x/y。

同一实际一阶列给
$$
\delta=t\left\{\frac{e(y)}{d(y)}-\frac{e(x)}{d(x)}\right\}
={t(y-x)\over D_d}\,W_A(s,\pi),
\tag{37}
$$
其中完整对称差商为
$$
\boxed{
\begin{aligned}
W_A={}&-q_0^2\pi^2+5q_0s\pi-q_0r_0s^2
+(5b_3+6q_0r_0)\pi\\
&-(b_3r_0+q_0)s+5(1-r_0^2).
\end{aligned}}
\tag{38}
$$
特别两表是
$$
\begin{aligned}
W_+&=-256\pi^2-80s\pi+48s^2-208\pi-32s-40,\\
W_-&=-20736\pi^2+720s\pi+720s^2-3760\pi+416s-120.
\end{aligned}
$$
(38)只用六个反对称单项式差商；
其 pi 系数包括三次项额外给出的 q0 r0，不能写成5q0r0。

因此原位置支持准确给
$$
\boxed{\Delta_{\rm pos},\quad D_d,\quad W_A\quad\hbox{均为旧单位}.}
\tag{39}
$$
例如 W_A 的原逆是 t(y-x)/(delta Dd)，连同(37)的所有定义费用。
这里没有支付 d 的某个系数、某个九阶子式、pi、x、y、ell 或一条新的 BC 边。

相应的纯位置必要输入可以完整写成
$$
\boxed{
R_A^{\rm pos}
=\mathbb Q[s,\pi,(\Delta_{\rm pos}D_dW_A)^{-1}]
/(\Delta_1^A,\ldots,\Delta_{10}^A).}
\tag{40}
$$
有序恢复始终保
$$
x^2-sx+\pi=0,\qquad y=s-x.
\tag{41}
$$
(41)是首一自由秩2环境；Delta_pos已付后为相应全二次 étale 覆盖。
它不选一个复根，不删除交换 B/C 的另一分支。
pi=0 精确允许其中一个 simple 点位于原无穷远，未删除该面。

(40)只是实际位置的必要环。
原权、同一点幅度、三 jet、全部七低余源、高 P/N、五 mean、
旧支持见证及原定义仍同时保留，不被十个子式取代。
没有从(40)的两个变量或十条方程推断有限、约化或空。

另一个明确的边界点是
$$
(s,\pi)=(5/q_0,r_0/q_0),\qquad
\operatorname{coef}f=-K_AE_0/q_0 .
\tag{42}
$$
该点 Ad=Bd=0，因而 Dd=0，已被真实支持排除。
这解释一个允许出现的纯系数退化边界；
没有声称所有退化点只有这一个。

## 10. 原 raw 变量、全部二次交项及 ordinary 回升

前面各式首先在同一个真实几何定义环中成立。
本节明确回到原独立物理变量的方法，不把几何等式当免费删项。

设 Mraw=Kraw Uraw，Mcirc=KA Ucirc，
DeltaM=Mraw-Mcirc。若 independent Camb 也作为变量保留，
先另保其原定义误差
$$
E_C^{\rm def}=C_{\rm raw}-M_{\rm raw}H_{N,\rm raw}M_{\rm raw}^{\mathsf T}.
$$
有固定的三项完整差
$$
\begin{aligned}
\Delta C={}&C_{\rm raw}-C^\circ\\
={}&E_C^{\rm def}
+\Delta M H_{N,\rm raw}M_{\rm raw}^{\mathsf T}
+M^\circ\Delta H_N M_{\rm raw}^{\mathsf T}
+M^\circ H_N^\circ\Delta M^{\mathsf T},\\
\Delta M={}&(K_{\rm raw}-K_A)U_{\rm raw}
+K_A(U_{\rm raw}-U^\circ).
\end{aligned}
\tag{43}
$$
所有矩阵乘积的两个操作数都保留。
在固定 trace 下，N 对 Gpr 线性，故
DeltaHN=HN(DeltaGpr)，包括由 G 同时改变的 d、D、F。
若还有独立的 HN 定义，按(2)逐项加其定义差。

令 DeltaQ=Qraw-Qcirc。原曲线 N 的完整差为
$$
\boxed{
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G^\circ}(Q^\circ)
=N_{\Delta G}(Q^\circ)
+B_{G_{\rm raw}}(Q^\circ,\Delta Q)
+N_{G_{\rm raw}}(\Delta Q).}
\tag{44}
$$
因此(30)的所有 h_k 对原完整 N11 有明确父系数；
没有忽略 DeltaQ² 或 DeltaG DeltaQ 的交项。

令 DeltaT、DeltaD、Deltad、DeltaF 为同一原行的差，Htau固定。
原 mean 的完整有限差为
$$
\begin{aligned}
\Delta E={}&
\sum_{i,j}(H_\tau)_{ij}
(T_i^\circ\Delta T_j+\Delta T_iT_j^\circ+\Delta T_i\Delta T_j)\\
&-2D^\circ\Delta d-2\Delta D\,d^\circ-2\Delta D\,\Delta d\\
&-4d^\circ\Delta d-2(\Delta d)^2\\
&+4F^\circ\Delta d+4\Delta F\,d^\circ+4\Delta F\,\Delta d.
\end{aligned}
\tag{45}
$$
DeltaD=DeltaG Htau、Deltad=DeltaD 1、
DeltaF=tau(Deltad)/2。
(45)逐个给原五个 E 的费用，不固定 F 或 d 改变 Gram。

以(22)括号定义线性多项式算子 B_f(E)，则 raw 的准确 trace/Rf 费用为
$$
\begin{aligned}
E_T&=\operatorname{tr}(K_A^{-1}\Delta C)
-\frac G2(a\Delta E_0+\kappa\Delta E_2+b\Delta E_B+c\Delta E_C),\\
E_R&=\mathcal R_f(\Delta C)-\frac G2 B_f(\Delta E).
\end{aligned}
\tag{46}
$$
所以(17)(22)的 raw 版本分别准确加 ET、ER。
中心行准确是 Craw nf=DeltaC nf。
若位置及 K 本身另作为 independent variables，
其差按(43)和(48)继续接回原定义，不默认为零。

Hermite 配对的原费用也可逐项写出。
令 epsilon_j=Qraw(Zj)-ej，则
$$
\begin{aligned}
Z_r^{\mathsf T}C_{\rm raw}Z_s-B_{rs,\rm raw}
={}&B_{N,\rm raw}(e_r,\epsilon_s)
+B_{N,\rm raw}(\epsilon_r,e_s)\\
&+B_{N,\rm raw}(\epsilon_r,\epsilon_s)
+Z_r^{\mathsf T}E_C^{\rm def}Z_s .
\end{aligned}
\tag{47}
$$
对(7)的四项施同一线性组合，记总费用为 Eprim。
则 raw 版本的(13)为
1=AI+Lambda(Craw)-Eprim；
(33)相应准确使用
e0=AI-Eprim+Lambda(Xi)。
于是(34)的每一个 minor 仍逐项返回原 N/mean/定义，
而非只返回一个有标签名但未绑定父式的新误差。

所有其它恢复差采用固定有限电路
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j,
\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{48}
$$
逆式保两个实际操作数；若旧证书为1-UeU=epsilonU，则其像是
$$
1-U_*e_U=\epsilon_U+(U-U_*)e_U.
\tag{49}
$$
乘积和正幂的单位费用用有限几何和返回。
这尤其用于(7)的 kappa 逆、(9)的物理幅度/支撑逆、
(25)的 Vandermonde 逆及(37)(39)的真实位置支持。

原规范尺度仍是4212的 literal G=sigma gamma²；
Nsc 为原 N 的 sigma³ gamma² 倍。
epsilon_new=lambda epsilon_old 同时改变
A1/A2及kappa，并保持原第一阶 trace 为零。
这些均为旧单位的可逆运输，不选平方根，不任意重定幅度。
A 平移及原两个射影图只用有限二项式/Sym5矩阵；
(18)(20)(26)及全部真实列同步随动。

p0 的(A-2)(A+6)原普通身份及差8的CRT保两个完整厚分量。
在各分量把 A 替成2或-6时，每一矩阵条目和 minor 的差用(48)回父源。
原射影图上的单位分母先正清，再用 primitive 坐标的固定有限幂覆盖回原。
未取 radical，未从点值非零倒一个新头，未删 simple∞ 或重数。

## 11. 两张限制平面均有未局部化的非零系数见证

这一节只证明(31)的十个最大子式并非全部恒零。
取形式点 s=pi=0，即 f=T³。
此时 Delta_pos=0，故它不是物理解，也不属于(40)的支撑开部。
以下从未使用 Delta_pos^-1 或其它物理局部化；
只在固定有理矩阵的未局部化系数环中模7手算。

所有固定分母只有2、5的幂，故可以准确模7。
为简短，在本节把(27)十个辅助系数改写为
(a,b,c,d,e,f,g,h,i,j)；它们不表示任何活动权。

### 11.1 A=2

由(26)的实际 K 逐行反解，模7有
$$
K_+^{-1}=
\begin{pmatrix}
4&2&4&6&4&1\\
2&1&2&3&2&3\\
4&2&4&6&0&4\\
6&3&6&1&5&2\\
4&2&0&5&3&6\\
1&3&4&2&6&2
\end{pmatrix},
\quad n_f=(6,3,6,1,5,2)^{\mathsf T}.
\tag{50}
$$
实际 trace 与前三个余式分别是
$$
\begin{aligned}
\ell_+(C)&=6a+b+4c+6d+5e+6f+g+5h+5i+5j,\\
R_0&=4a+6b+4d,\\
R_1&=5a+6b+4c+3d+6e+4g,\\
R_2&=6a+2b+6c+3d+2e+3f+3g+4i.
\end{aligned}
\tag{51}
$$
这些直接来自(20)：
Rf_T3 的前三项为 A20、A10+A21、A00+A11+A22。

令 Cn_f 的六行、trace 和这三个 R 同为零。
按 R0、(Cn)0、R1、(Cn)1、R2、(Cn)5、trace 的次序，
所有除数都是非零常数，依次得到
$$
\begin{aligned}
a&=2b-d,&c&=3b+5d,&e&=4d+4g,\\
f&=2b+2d+3g,&i&=b+2d+2g,&j&=b+3d+6g,\\
h&=6b+g .
\end{aligned}
$$
余下(Cn)2、(Cn)3/3、(Cn)4恰为
$$
5b+2d+4g=0,\qquad b+g=0,\qquad5d+4g=0.
\tag{52}
$$
后两式给 g=6b、d=5b，第一式给4b=0。
所以十个系数全零。
这是对整个线性系统的固定行运算，不是数值近似或一次程序消元。

### 11.2 A=-6

同样由(26)，
$$
K_-^{-1}=
\begin{pmatrix}
4&6&5&0&1&2\\
6&2&4&0&5&2\\
5&4&1&0&6&1\\
0&0&0&6&4&5\\
1&5&6&4&6&0\\
2&2&1&5&0&4
\end{pmatrix},
\quad n_f=(0,0,0,6,4,5)^{\mathsf T}.
\tag{53}
$$
六条 Cnf=0 依次给
$$
j=i=0,\quad h=g,\quad f=d+4g,\quad
e=2c+3d,\quad b=4c+5d.
$$
代入原 trace 及 R0/R1/R2 后，余四式准确为
$$
\begin{aligned}
\ell_-(C)&=6a+3c+4d+4g,\\
R_0&=a+6c+d,\\
R_1&=3a+c+5d+4g,\\
R_2&=6a+2c+2g.
\end{aligned}
\tag{54}
$$
R0给a=c-d；随后 R1/2 与 R2 相减给 c=0。
因此 a=-d、g=3d，trace给3d=0。
十个系数仍全部为零。

两张图中，Cn六行加 R0/R1/R2 在 trace-free 九元空间上满秩。
因此(31)删除最后一行 R3 的那个固定九阶子式在此点模7非零，
从而对应 QQ[s,pi] 多项式非零。
这只用来确认两张限制平面上的新多项式输入不是全零。
物理输入(31)(34)(40)仍保全部十个子式，不删成这个有利的九行子集。

这一特化不证明十个子式互素、不证明没有公共曲线，
也不证明支撑局部化后为空。
特别不能将通用4166的 degree45/CM结论自动当成这两平面交的有限性。

## 12. 新输入的准确范围与后继边界

本篇已经完整确定的新纯位置输入是：

- 两个实际常数矩阵 K+、K-，连同(27)(28)的全部九基；
- 两个完整10×9矩阵(31)，不选择某个位置单头；
- 每端全部十个九阶子式及(34)逐个普通原乘子；
- 支持 Delta_pos、Dd、WA 的实际父来源(36)–(39)；
- 有序 x,y 的完整首一二次(41)，包括一个 simple 位于无穷远；
- 一般311的原 BN 系数单位(7)及真实 Hermite 全列(9)；
- 全 P/N/mean、真实幅度和所有未使用物理条件仍保。

在每个 A=Astar 分量，(34)返回 I+(p,A-Astar)。
两个分量以原(A-2)(A+6)及差8的CRT拼回整个p0；
没有把某一端的常数矩阵强行用于另一端。

(40)可以作为以后独立的新纯位置输入，但本文不执行任何有限计算。
当前只有固定多项式的完整普通来源和两端非恒零见证，
尚无原位置有限性或排空结论。
本篇不继续4215/4220等未返目标，也不重播任何既有成功或失败的数学入口。

## 13. 本次静态核验的准确范围

全文为纯手推，0数学执行、0导入、0AST、0pilot。
root 独立核了(4)(5)和一般p的三条合流 mean，
并从4166(6)核了三个 rank-one jet 余式及 G/2 因子；
stable_kernel_return 独立核了(16)的三条一般311完整 dual mean，
保p²、q nu及T1=-2p epsilon+q epsilon²；
r150_open_geometry 独立核了(38)的六个对称差商项。

上述意见只按各自显示范围记录，不冒称对本新全文已经完成独立复审。
本篇定点回读4166§2–3和4188原普通1的首末回填，
不把四邻旧来源的适用范围或其未读附节自动扩大到311。
