# R150：一般 311 的整个 p=q=0 物理面由真五阶 P 与首 jet 对偶 N 普通排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot、因式及消元执行均为 0。没有新 FIRST。

## 1. 原范围与准确结论

令 I 为原 essential-four、rank H=5、同一个 L 全单位、真实支撑 3A+B+C 的一般 311 完整普通理想。
保留原十六个 P 系数、十一个 N 系数、全部 mean、实际位置、幅度、germ、rank 条件和固定 K。
本文证明
$$
\boxed{1\in I+(p_{\rm raw},q_{\rm raw}).}
\tag{1}
$$
所以 q 只在整个 p=0 原商中得到普通逆。这不是整个 p=0 或整个 311 的排空结论。

直接来源均为同一实际图：

- 完整有限代数、十五个原低源及全 P/N/mean：e75f291baea3e8b5fa317966a8672289845d81d4。
- 原射影三 jet 的全局 (p,q,s) 单位理想：f7283f7f35985b62532ef9126d1a6f0af9806025，§4.1。
  只用该节不依赖单基边零的范围。
- 固定 K 与真实曲线核：303ee02c675847995792a0c174d2312b88bd181c。
- 整个 p=0 的 m,V,L 单位、q 与交差的普通等价、p=q=0 的整首 Gram 行：
  71cc4f1646cbe11362ee788d0e79c35b0b72230c，publication 4180。

旧 u,v,u-v 的付款及其父证书按 4180 §1 保留；没有迁用等边内部的条件单位。
本篇不使用未刊 a38204de812122bf7ade386455d927fdc6cd7592 的新两参数头或恢复。
该 915 行中间稿只作未刊历史，本文独立完成更强的(1)。

证明的两个实际端点图各有一条明确的普通 1。
它使用同一个位置二次式的两种原来源：
真 P 的五阶系数给单位倍乘，而真 N 的四、五阶系数及实际首 jet 对偶给零。
不反演 Taylor 第二系数，也不反 m-F 或其它新的参数头。

## 2. 原低源、完整 polar 与全部行费用

按 4180 仅以已付 u_raw 对原 Gram 作整体规范，置
$$
\sigma=u_{\rm raw}^{-1},\qquad u=1,\quad v=t,\qquad
J=I+(p,q)=I+(p_{\rm raw},q_{\rm raw}).
$$
原 tau 不变；Gram 乘 sigma，P/N 同乘 sigma^3，mean 乘 sigma^2。
后面的物理列不以平方根重新缩放。
$$
\mathcal A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1 .
$$
由 4180 (30)–(35)，w,r,nu 全部在 J 中，完整首 Gram 行为零。
施这些已具有普通原来源的恢复后，
$$
\begin{aligned}
T_0&=(0;1;t),&T_1&=0,\\
T_2&=(s\epsilon^2;h;j),&
T_B&=(1+h\epsilon^2;0;\ell),&
T_C&=(t+j\epsilon^2;\ell;0).
\end{aligned}
\tag{2}
$$
这没有把物理 A1 向量或其沿曲线的配对多项式置零。

完整 D、d、F、P、N 始终为
$$
DZ=aZ_0T_0+\kappa(Z_0T_2+Z_1T_1+Z_2T_0)+bZ_BT_B+cZ_CT_C,
\quad d=D1,\quad F=\tau d/2,
$$
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
 +F(\tau Z)^2+\frac14\tau(ZDZ),
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)\\
&+2F\tau X\tau Y+\frac12\tau(XDY).
\end{aligned}
\tag{3}
$$
BN 是未除二的 polar。特别 N2=BN(T0,T2)+N(T1) 在施(2)之前始终完整保留。
原 mean 元素是 e-2Dd-2d^2+4Fd，沿原矩阵随动。

记
$$
m=b+ct,\quad V=m^2-\frac{b+ct^2}{2},\quad
L=2m-t-1,\quad Q=2V+t^2-2mt,\quad Q_B=2V+1-2m.
$$
m,V,L,kappa,b,c,t,t-1 是 4180 同图旧单位；a 不要求可逆。
原 P0 精确给
$$
2P_0=mQ+b(t-1)L,\qquad bQ_B+ctQ=2P_0.
\tag{4}
$$
例如 e_Q=-m/[b(t-1)L] 满足
1-e_QQ=2P0/[b(t-1)L]，故 Q 也是普通单位。
由原 (p,q,s)=(1)，s 在 J 中可逆。

令 J2=j-th。直接从完整(3)得到
$$
P_2-3hP_0=3\kappa Vs+\frac{3cQ}{2}J_2,
$$
$$
N_2-2hN_0-\frac{\kappa s}{2}E_0=J_2B_N(T_0,e_C).
\tag{5}
$$
第一式的两个导数是 DP(T0)[epsilon^2]=3kappa V 与 DP(T0)[eC]=3cQ/2。
第二式只在完整 T1 恢复后才消去 N(T1)。
$$
e_{J_2}=-\frac{cQ}{2\kappa Vs},\qquad
1-e_{J_2}J_2=\frac{P_2-3hP_0}{3\kappa Vs}.
\tag{6}
$$
故 J2 可逆，ECN=BN(T0,eC) 有(5)(6)的原返回；
BN(T0,eB)=2N0-tECN 亦有原返回。

另外完整展开给
$$
B_N(T_0,1)=-V/2-E_0/4,\qquad
B_N(T_0,\epsilon^2)=\kappa E_0/2,\qquad B_N(T_0,\epsilon)=0.
$$
因此对任意 Z=(Z0+Z1 epsilon+Z2 epsilon^2;ZB;ZC)，
$$
\begin{aligned}
B_N(T_0,Z)+VZ_0/2
={}&-E_0Z_0/4+(2N_0-tE_C^N)(Z_B-Z_0)\\
&+E_C^N(Z_C-Z_0)+\kappa E_0Z_2/2 .
\end{aligned}
\tag{7}
$$
(7)的每项都已有原标签。未施 T1 恢复时，按 4180 的 w,r,nu 费用和§10差商加回。

还需要另一条全基原 polar，未经 nu/T1 商字面成立：
$$
\boxed{
B_N(\epsilon,Z)-\kappa(m-F)Z_1
=\kappa\nu(Z_0-\tau Z)+\frac{\kappa}{2}\tau(T_1Z).}
\tag{8}
$$
这里用了 D epsilon=kappa T1；没有反 m-F。

## 3. 两个实际端点图及全部无穷远支撑

原 K 为
$$
K_0=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{9}
$$
有限 A 的裸曲率和首交项是
f(z)=z^2(z-2)(z+6)、qb(z)=-2z(z^2+3z-6)。
f728 §2 的实际三角单位变换把它们送到 p,q，且
$$
192z=(16-14z-3z^2)q_b-2(3z+11)f .
\tag{10}
$$
在 A 的另一标准图，omega=1/z，真实裸式是
$$
f_\infty=\omega^2+4\omega^3-12\omega^4,\qquad
q_{b,\infty}=-\omega-6\omega^2+24\omega^3,
$$
$$
2\omega=(108\omega-33)f_\infty+
 (54\omega^2-21\omega-2)q_{b,\infty}.
\tag{11}
$$
所以这两个原射影图分别普通恢复 A=0、A=∞，不是根集分类。
所有 A-restoration 误差都由(10)(11)和原三角公式返回。

在各自端点帧写 v(T)=(1,T,...,T^5)^t、E0,...,E5。
A=∞ 的矩阵就是 (9) 反转六行、六列所得的 K∞；没有假定任意 Möbius 保数值 K 不变。
令 ki(T)=K(Ei,v(T))，其真实常数表是
$$
\begin{array}{c|rrrrrr}
 & S&r_0&d_0&s_0&u_0&v_0\\ \hline
 A=0&5&1&-32&54&-4&5\\
 A=\infty&-1&-5&5&-8&-4&-32
\end{array}
$$
$$
k_0=ST^4-T^5,\quad k_1=r_0k_0+d_0T^3,\quad
k_2=s_0T^2+u_0T^3+v_0T^4,\quad
k_4+Sk_5=v_0T^2 .
\tag{12}
$$
下标 s0 是有理常数，不是原 Gram s。

若本帧中 B=∞，则 k0(B)=-1、k1(B)=-r0。
原 u 与 w=0 给 beta=-r0。不同支撑使 C 可在该闭面用有限 y，
原 v 和 A-C 差使 y、k0(y) 可逆，而 r=0 给 d0 y^3=0。
这是旧单位矛盾。C=∞ 同样普通排除。
每一步均是齐次评价，闭面费用用该齐次坐标的有限差商返回；
所以两个 simple 点在 J 上都可进入本帧的有限图。没有漏掉原坐标中的无穷远 B/C。

记它们为 x,y，原 germ 为
$$
A_0=\gamma E_0,\quad
A_1=\gamma\lambda(E_1+\beta E_0),\quad
A_2=\gamma\lambda^2(E_2+\alpha E_1+\delta E_0).
\tag{13}
$$
gamma、lambda、sigma 都是原单位；alpha,beta,delta 是 germ 系数，不是支撑点。
令 pi=xy。由真实 w,r 两行，
$$
\delta_\Sigma:=S-x-y
=\frac{xy(S-x)(S-y)}{\lambda d_0(y-x)}(w-r/t),
$$
$$
\beta_*=-r_0-d_0/\pi,\qquad
\beta-\beta_*=\frac w\lambda+
 \frac{d_0\delta_\Sigma}{(S-x)\pi}.
\tag{14}
$$
x,y,x-y、S-x、S-y 的逆分别来自支撑差及 u,v 的原评价，不是新参数假设。

以下用 epsilon_new=lambda epsilon_old。
于是 A1,A2 分别除 lambda、lambda^2，kappa 变为 kappa_old lambda^2；
tau 的一阶权仍为零，原所有表达式按同一代数同构运输。
这给 lambda=1 的(13)，没有选择根。§10逐项说明还原。

在已付款的 deltaSigma、beta-beta* 恢复环中，
$$
y=S-x,\qquad
e_1(T)=k_1+\beta_*k_0
=\frac{d_0}{\pi}T^3(T-x)(T-y).
\tag{15}
$$
实际首 jet 配对多项式不为零，首个非零系数是旧单位 d0。
全文保留它在 P 与 N 中的平方贡献。

## 4. 同一固定 K 的真实曲线 P，未删首 jet 平方

在§3恢复环中定义
$$
Y(T)=\frac{k(x,T)}{k_0(x)},\qquad
Y_C(T)=\frac{t\,k(y,T)}{k_0(y)},\qquad
\Delta(T)=Y_C-tY .
\tag{16}
$$
这是实际 simple 配对，因
sigma gamma gamma_B k0(x)=1、
sigma gamma gamma_C k0(y)=t。
令
$$
G=\sigma\gamma^2,\quad \mathsf k=\kappa G,\quad
S_j=bY^j+cY_C^j\ (j=1,2,3),
$$
$$
M=S_1+\mathsf k k_2+\mathsf k\alpha k_1+
       (\mathsf k\delta+aG)k_0 .
\tag{17}
$$
G、mathsf k 是原单位，不先支付 alpha、delta。
实际 gamma 倍曲线列完整为
$$
\widehat Q(T)=
\bigl(Gk_0+Ge_1\epsilon+
 G(k_2+\alpha k_1+\delta k_0)\epsilon^2;\ Y;\ Y_C\bigr),
\quad M=\tau\widehat Q .
$$
记 F3(M)=M^3-3MS2/2+S3/2。逐项乘法给
$$
\tau\widehat Q^2
=S_2+2Gk_0(M-S_1)-aG^2k_0^2+\mathsf kGe_1^2,
$$
$$
\tau\widehat Q^3
=S_3+3G^2k_0^2(M-S_1)-2aG^3k_0^3+3\mathsf kG^2k_0e_1^2.
$$
因此完整原 P 是
$$
\begin{aligned}
\mathcal P_{\rm sc}={}&F_3(M)-3Gk_0M(M-S_1)
-\frac32\mathsf kGM e_1^2\\
&+\frac32G^2k_0^2\{(a+1)M-S_1\}
+\frac32\mathsf kG^2k_0e_1^2-aG^3k_0^3 .
\end{aligned}
\tag{18}
$$
它是完整原 P 的 sigma^3 gamma^3 单位倍数。
由于 k0 从四次开始、e1 从三次开始、M-S1 从二次开始，
$$
\mathcal P_{\rm sc}\equiv F_3(M)\pmod{T^6}.
\tag{19}
$$
(19)只用于前六个真实系数，绝不从完整 P 删除高阶的 e1^2。
记 p_j=[T^j]Psc，它们都具有原十六系数的线性来源。

从真实 K 的(12)直接有
$$
Y(0)=1,\quad Y_C(0)=t,\quad
[T]Y=r_g=r_0+d_0/\pi,\quad [T]Y_C=tr_g .
$$
所以 Delta 和 M-mY 都在 (T^2) 中。
令 d_j=[T^j]Delta。明确的两个系数是
$$
d_2=\frac{t(y-x)(v_0\pi-s_0)}{\pi^2},\qquad
d_3=-\frac{t(y-x)(u_0\pi+d_0S)}{\pi^3}.
\tag{20}
$$
真实 T2 的 C-tB 坐标给 J2=d2；未施首行恢复时，
其差准确为 alpha(r-tw)，再加原定义差。
所以 d2 及 v0 pi-s0 的逆由(6)(20)付款，没有新增位置假设。

## 5. 有限 T^6 三次差商：不选根、不反第二 Taylor 系数

本节所有运算只在六阶截断环 R[T]/(T^6) 内作有限多项式恒等式。
定义
$$
p(r,u)=r^3-\frac32r(b+cu^2)+\frac12(b+cu^3),\qquad
p(m,t)=P_0,\quad p_r(m,t)=3V.
$$
令
$$
\rho_1=\frac{ct(2m-t)}{2V},\qquad
\rho_2=-\frac{2m\rho_1^2-2ct\rho_1+c(t-m)}{2V},\qquad
\mathsf A=\rho_1-c=-\frac{cQ}{2V}.
\tag{21}
$$
mathsf A 是由(4)付款的旧单位。rho2 完全不要求可逆。

因为 Y(0)=1，其在 R[T]/T6 的逆准确为
$$
Y^{-1}=\sum_{j=0}^{5}(1-Y)^j .
$$
置
$$
u=Y_C/Y,\quad r=M/Y,\quad \eta=u-t=\Delta/Y,\quad
\bar r=m+\rho_1\eta+\rho_2\eta^2 .
$$
eta、r-m、bar r-m 都在 (T2) 内。
p(bar r,t+eta) 的一次、二次 eta 系数分别为
$$
3V\rho_1+\frac{3ct(t-2m)}2=0,\qquad
3V\rho_2+3m\rho_1^2-3ct\rho_1+\frac{3c(t-m)}2=0.
$$
故其余差有 eta^3 因子，在 T6 截断中准确消失；不使用任何无限根展开。

三次差商是完整的
$$
p(r,u)-p(\bar r,u)=(r-\bar r)\mathfrak C,\qquad
\mathfrak C=r^2+r\bar r+\bar r^2-\frac32(b+cu^2).
$$
写 Hc=mathfrakC-3V，则 Hc 属于 (T2)，所以
$$
\mathfrak C^{-1}
=\frac1{3V}\left(1-\frac{H_c}{3V}+\frac{H_c^2}{(3V)^2}\right)
\quad\text{于 }R[T]/(T^6).
\tag{22}
$$
这只用已付 3V 与三个有限项。

定义六阶多项式代表
$$
\mathcal E(T)=M-S_1-\mathsf A\Delta-\rho_2\Delta^2/Y
\quad\bmod T^6 .
$$
由(19)(22)得到精确的有限普通返回
$$
\boxed{
\mathcal E
=Y^{-2}\mathfrak C^{-1}
 \{\mathcal P_{\rm sc}-P_0Y^3\}\quad\bmod T^6.}
\tag{23}
$$
因而 E 的每个系数都是 p0,...,p5 与 P0 的显示有限多项式组合。
这里没有把 p0,...,p5 替成值集或选取一个隐式根。

### 5.1 原 P3 给 alpha 的完整恢复差

记 e2=[T2]E、e3=[T3]E。由于 Delta² 从四次开始，
$$
e_2=\mathsf k s_0-\mathsf A d_2,\qquad
e_3=\mathsf k(u_0+\alpha d_0)-\mathsf A d_3.
$$
置
$$
\alpha_*=\frac{s_0d_3/d_2-u_0}{d_0}
=-\frac{u_0v_0\pi^2+s_0d_0S}{d_0\pi(v_0\pi-s_0)} .
$$
其完整差就是
$$
\boxed{
\epsilon_\alpha:=\alpha-\alpha_*
=\frac{e_3-(d_3/d_2)e_2}{\mathsf k d_0}.}
\tag{24}
$$
未施 deltaSigma 的实际系数费用，先按(14)代入(20)并以§10差商回填。
所有分母已在(6)(20)或原幅度中付款。
两端的具体值为
$$
\begin{array}{c|c}
A=0&-5(\pi^2+432)/(8\pi(5\pi-54))\\
A=\infty&(16\pi^2+5)/(5\pi(4\pi-1)).
\end{array}
\tag{25}
$$

### 5.2 原 P5 的单位倍乘式

令 Pi5(F)=[T4]F+S[T5]F。由真实 K 的(12)，
$$
\Pi_5(k_0)=\Pi_5(k_1)=0,\quad
\Pi_5(k_2)=v_0,\quad
\Pi_5(\Delta)=-\frac{tv_0(y-x)}{\pi^2}.
$$
又
$$
\Pi_5(\Delta^2/Y)=d_2^2H_{\rm pos},\qquad
H_{\rm pos}=1-Sr_g+2S\,d_3/d_2 .
$$
定义
$$
\mathcal U=\frac{\mathsf A\,t\,v_0^2(y-x)}{s_0\pi}.
$$
U 的每个因子都已付款：mathsf A,c,Q,V,t、真实支撑差、pi 和非零有理常数。
不涉及 rho2。
将(23)取 Pi5，并用 e2，得到完整字面式
$$
\boxed{
\rho_2d_2^2H_{\rm pos}
=\mathcal U+\frac{v_0}{s_0}e_2-\Pi_5(\mathcal E).}
\tag{26}
$$
两个实际端点分别为
$$
H_{\rm pos}=
\begin{cases}
-\dfrac{4(5\pi^2-264\pi+1760)}{\pi(5\pi-54)},&A=0,\\[6pt]
\dfrac{64\pi^2-100\pi+15}{4\pi(1-4\pi)},&A=\infty.
\end{cases}
\tag{27}
$$
(26)给 Hpos 的普通单位见证；下一节将用真 N 把同一量返回原理想。

## 6. 真 N 的四、五阶与完整低 polar 行

令 Q(X) 为规范 Gram 对应的真实五坐标列：
$$
Q_i(X)=\sigma K(A_i,X),\qquad
X^{\mathsf T}C_NY=B_N(Q(X),Q(Y)).
\tag{28}
$$
CN 是原 N 的实际对称矩阵，不是自由的辅助矩阵。
Q(Ai)=Ti；N(Q(v(T))) 的十一系数全是原二阶条件的单位倍数。
设 nj=[Tj]N(Q(v(T)))。

由(7)定义 epsilon0 的六个坐标，准确得到
$$
C_NA_0=-\frac{\sigma V}{2}KA_0+\varepsilon_0,\qquad
C_NA_1=\varepsilon_1,
\quad \varepsilon_1=\operatorname{coef}_X B_N(Q(X),T_1).
\tag{29}
$$
epsilon0 的每项是(7)右侧代 Z=Q(X)的系数；
epsilon1 的每项按 T1 的五坐标直接返回 4180 (30)–(35)。
二者均已连到原源，不是新方程的假定。

在 lambda=1 的真实帧中，定义四个显示误差
$$
\begin{aligned}
E_{20}&=(\varepsilon_0)_2/\gamma,\\
E_{21}&=((\varepsilon_1)_2-\beta(\varepsilon_0)_2)/\gamma,\\
E_{22}&=2n_4-2(\varepsilon_0)_4/\gamma
 -2(\varepsilon_1)_3/\gamma+2\beta(\varepsilon_0)_3/\gamma,\\
E_{23}&=n_5-(\varepsilon_0)_5/\gamma
 -(\varepsilon_1)_4/\gamma+\beta(\varepsilon_0)_4/\gamma.
\end{aligned}
\tag{30}
$$
则全 N 的四、五次系数分别是 C04+C13+C22/2 和 C05+C14+C23，故
$$
\boxed{
C_{20}=E_{20},\quad C_{21}=E_{21},\quad
C_{22}=\sigma VS+E_{22},\quad
C_{23}=-\frac{\sigma V}{2}(1+\beta S)+E_{23}.}
\tag{31}
$$
这里 Cij 指 CN 的实际坐标。
未规范 lambda 时，(30)内每个 epsilon1/gamma 应为 epsilon1/(gamma lambda)；
这与§3同一线性参数运输完全一致。

## 7. 真实首 jet 的对偶列及 P3 的两个零坐标

置
$$
f_\epsilon(T)=\frac{T(T^2-ST+\pi)}{\pi}
       \left(1+\left(\frac S\pi-\alpha\right)T\right),
\qquad H_\epsilon=K^{-1}\operatorname{coef}f_\epsilon,
\qquad h_\epsilon=\frac{H_\epsilon}{\sigma\gamma}.
\tag{32}
$$
这不是从首 Gram 行零推出物理 A1 零；它构造实际的对偶方向。

f0=0、f1=1、f2=-alpha，故由(13)
Q(h_epsilon) 的 A 块正是 epsilon。
其余两个误差在未施 deltaSigma 商时也明确为
$$
\begin{aligned}
(\mathcal E_h)_B&=-\frac{\gamma_B}{\gamma}
 \frac{x^2\delta_\Sigma}{\pi}
 \left(1+\left(\frac S\pi-\alpha\right)x\right),\\
(\mathcal E_h)_C&=-\frac{\gamma_C}{\gamma}
 \frac{y^2\delta_\Sigma}{\pi}
 \left(1+\left(\frac S\pi-\alpha\right)y\right),\\
(\mathcal E_h)_{A,0,1,2}&=0 .
\end{aligned}
\tag{33}
$$
所以 Q(h_epsilon)=epsilon+Eh，全部费用由(14)返回。
原未规范参数下，epsilon_old 的实际对偶列为
H_epsilon/(sigma gamma lambda)；epsilon_new 的对偶列才是(32)。
这保了真实 sigma/gamma/lambda，而非将一个抽象基向量当成物理列。

由(8)，且真实 K02=K12=0，
$$
\begin{aligned}
\mathcal B_2:=\sigma\gamma\bigl\{
 &\kappa\nu\bigl(Q(E_2)_0-\tau Q(E_2)\bigr)
 +\tfrac{\kappa}{2}\tau(T_1Q(E_2))\\
 &+B_N(Q(E_2),\mathcal E_h)\bigr\}
=(C_NH_\epsilon)_2 .
\end{aligned}
\tag{34}
$$
本来可能出现的 kappa(m-F)Q(E2)_1 项字面为零，
因为 Q(E2)_1=sigma gamma(K12+beta K02)=0。
没有除 m-F；没有删去 N 中真实 epsilon 平方系数。

令 f_epsilon^* 为(32)中 alpha 替成 alpha*的多项式，
H*=K^{-1}coef f_epsilon^*，并置
$$
H_\alpha=K^{-1}\operatorname{coef}
 \left(-T^2+\frac S\pi T^3-\frac1\pi T^4\right).
$$
完整差是
$$
H_\epsilon=H_*+\epsilon_\alpha H_\alpha .
\tag{35}
$$
epsilonalpha 有(24)的原 P3 来源，不能先无费把它置零。

### 7.1 原 K 逆的完整常数表

对(9)及任意系数列 (f0,...,f5)，手乘得到
$$
\begin{aligned}
h_0&=f_0/128-f_1/128+f_3/32+f_4/40-7f_5/8,\\
h_1&=-f_0/128+f_1/128-f_3/32-f_4/40-f_5/8,\\
h_2&=f_4/5+f_5,\qquad h_3=(f_0-f_1)/32,\\
h_4&=f_0/40-f_1/40+f_2/5-54f_4/25-54f_5/5,\\
h_5&=-7f_0/8-f_1/8+f_2-54f_4/5-54f_5 .
\end{aligned}
\tag{36}
$$
无穷远用该逆同时反转行、列。
由(32)，f 的完整系数是
$$
\left(0,1,-\alpha,\
 \frac1\pi-\frac{S^2}{\pi^2}+\frac{S\alpha}{\pi},\
 \frac S{\pi^2}-\frac\alpha\pi,\ 0\right).
$$
将(25)代入(36)，得到
$$
\begin{array}{c|cccc}
 & (H_*)_2&(H_*)_3&(H_*)_4&(H_*)_5\\ \hline
 A=0&\dfrac{\pi+40}{8\pi(5\pi-54)}&-1/32&0&0\\[6pt]
 A=\infty&\dfrac{4\pi+5}{40\pi(4\pi-1)}&1/5&0&0 .
\end{array}
\tag{37}
$$
因此第4、5坐标的消失具有原 P3 的精确费用(35)，并非新增核假设。
其余第0、1坐标仍按(36)完整保留，下一式没有把它们删掉。

## 8. 原 N 强迫的同一位置因子及完整终端 1

记 epsilonbeta=beta-beta*，有(14)的原返回。
将(30)(34)(35)组合，定义
$$
\begin{aligned}
\mathcal N={}&\mathcal B_2-\epsilon_\alpha(C_NH_\alpha)_2
-E_{20}(H_*)_0-E_{21}(H_*)_1\\
&-E_{22}(H_*)_2-E_{23}(H_*)_3
+\frac{\sigma VS}{2}\epsilon_\beta(H_*)_3 .
\end{aligned}
\tag{38}
$$
所有右项有显示原标签，所有矩阵都是实际 CN、K。
由(31)(37)直接得到字面式
$$
\boxed{\mathcal N=\sigma V\,N_{\rm pos},\qquad
N_{\rm pos}=S(H_*)_2-\frac{1+\beta_*S}{2}(H_*)_3.}
\tag{39}
$$
两端的手算结果为
$$
N_{\rm pos}=
\begin{cases}
-\dfrac{5\pi^2-264\pi+1760}{16\pi(5\pi-54)},&A=0,\\[6pt]
\dfrac{64\pi^2-100\pi+15}{40\pi(4\pi-1)},&A=\infty.
\end{cases}
$$
与原 P5 的(27)逐项相比，
$$
\boxed{H_{\rm pos}=c_HN_{\rm pos},\qquad
c_H=64\ (A=0),\quad c_H=-10\ (A=\infty).}
\tag{40}
$$

把(39)(40)代入(26)，获得每端的完整有限普通式
$$
\boxed{
\mathcal U=
\frac{c_H\rho_2d_2^2}{\sigma V}\mathcal N
-\frac{v_0}{s_0}e_2+\Pi_5(\mathcal E).}
\tag{41}
$$
右侧全属于原 J；左侧是§5.2已付款的单位。
若 1-e_U U=epsilonU 是其实际父见证，则
$$
\boxed{
1=e_U\left\{
\frac{c_H\rho_2d_2^2}{\sigma V}\mathcal N
-\frac{v_0}{s_0}e_2+\Pi_5(\mathcal E)\right\}+\epsilon_U.}
\tag{42}
$$
(42)没有反 rho2、m-F、任何位置二次式或未知最高头。
它不是从点集空性推理想为1，而是显示的原普通理想身份。

## 9. 真尺度与实际高源范围

本证明使用的高源是原全 P 的0至5次系数及原全 N 的4、5次系数。
低源包括原 P0/P2、N0/N2、mean E0/E1 和 4180 的准确付款与行恢复。
未使用的原系数和其它物理条件始终保留，未由必要模型替代。

尤其：

- 物理 A1 列在非退化六维 K 中非零；其完整曲线配对(15)具有三次非零头。
- P 中的该首 jet 平方完整列于(18)，只是从六次开始，因此不影响有限 T6 身份。
- N 中该平方的系数为 kappa(m-F)/2。它由(8)完整保留；
  (34)消失的是特定物理坐标 Q(E2)_1，不是该系数或该平方整体。
- A∞ 使用 K∞、相同原齐次 P/N 的系数反转，以及实际 divided jets。
  原有限或无穷远 B/C 的所有角色已由§3覆盖。
- 未将四权、rankH4、HB、等边或其它旧图的单位引入本 proof。

## 10. 原恢复差、旧逆和所有 nil 的有限回填

为明确(42)不是只在规范代表上成立，以下固定所有原来源的回填次序。

第一层是 4180 的普通恢复：
p,q -> 0，随后 delta=r-tw、w、r、nu -> 0。
delta 用 4180(30)，w 用(32)，r、nu 用其字面定义。
原 D、d、F、e、所有 N/P/mean 同时按(3)随动，不固定其中一项。
(5)在此之前补回完整 N(T1) 和 P 二阶的 T1^2；
其费用正是这些已还原的 T1 坐标的有限多项式。

第二层是实际几何：
用(10)(11)恢复端点坐标，用原支撑齐次单位排除本帧 B∞、C∞闭面，
用(14)恢复 y=S-x 和 beta=beta*。
例如未取 deltaSigma 商时，simple dual 的全部误差已经直接列于(33)。
gammaB/gammaC 随原 u=1、v=t 的定义同时运输；
从不保持旧幅度去任意改变 x 或 y。

第三层是唯一新的 germ 恢复 alpha -> alpha*，其完整差为(24)。
(35)(38)显式保留该差；T6 中的所有有限逆操作数也随它们实际定义变化。
不使用未刊两参数恢复中 a、ell 或其它头的逆。

对任一表达式，每步以以下固定电路定义其原差商：
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j,
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{43}
$$
逆式的两个操作数都在当前旧单位范围；
若只有原见证 1-UeU=epsilonU，则其像使用
$$
1-U_*e_U=\epsilon_U+(U-U_*)e_U.
\tag{44}
$$
加法和系数提取逐项线性。
若当前源向量 Rj=Tj Rraw、当前恢复差 x-x*=dj Rraw，
则下一源向量的完整乘子是
$$
R_{j+1}=(T_j-Q_jd_j)R_{\rm raw}.
\tag{45}
$$
(43)使 Qj 成为明定的有限多项式电路，而非“属于某理想”的新符号。
Rraw 只含本原图 P16/N11/mean、实际定义、已刊父付款及 p_raw/q_raw。

单位乘积和幂的费用按
$$
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V),\qquad
1-(Ue_U)^n=(1-Ue_U)\sum_{j=0}^{n-1}(Ue_U)^j
\tag{46}
$$
有限返回。故(4)(6)(20)(21)的所有新分母，
以及 U、sigma V、gamma、lambda 的原逆，均实际连到 Rraw。
将(43)–(46)施于(23)(24)(30)(34)(38)(42)，即得未取规范商的同一个 ordinary 1。

参数换元 epsilon_new=lambda epsilon_old 是有限可逆同构：
A1_new=A1_old/lambda，A2_new=A2_old/lambda^2，
kappa_new=lambda^2 kappa_old。
C_N、F 和物理 N 不变；首 jet 对偶按(32)(33)的 lambda 因子还原。
原 q 与归一 q 是已付单位倍数加 p 的已显示三角项，故仍返回同一 (I,p_raw,q_raw)。

最后，A 的两个标准原射影图和 simple 端点的有限图以普通有限覆盖拼回。
具体说，清去每张实际证书的有限坐标分母得对应坐标的正幂；
对 primitive 二元代表及 1=ra+sb，把 (ra+sb)^(N+M-1) 展开，
每项含 a^N 或 b^M，分别代入两证书。
(10)(11)直接消的是坐标本身，T6 只作有限商代数；
全程没有作 radical、约化、选择根或删除相交层的 nil。

因此两端的(42)回到完整原图，证明(1)。

## 11. 静态核验范围与历史

本文全部代数为纯手推，没有数学执行。
stable_kernel_return 独立核了§5显示的两阶 Taylor 系数、T6 有限逆和普通来源范围；
r150_open_geometry 独立核了§7显示的两张 K 逆表代入及§8两个位置分子。
这两项意见仅记上述局部范围，不冒称其已经全文审过本新稿。

未刊 a382 的中间恢复没有作为本证明的前提。
既有 unit211 FIRST 的资源失败冻结尾保持原状态、原字节和原范围，
与本篇一般 311 新纯证明无关，也未重开任何旧计算。
