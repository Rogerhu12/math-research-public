# R150：311 整交差平方零层上 V 与 Xi 共同零面的真实 mean 普通排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明。没有数学程序、import、AST、pilot、试算或新 FIRST。

## 1. 原范围与结论

令 I 为原 essential-four、rank H5、支撑 3A+B+C 的完整 ordinary 理想。
保留真实固定 K、全部物理尺度、原 P16、N11、五条 mean 和全部定义条件。
只在已刊的同一交差平方零层
$$
\delta=r_{\rm raw}-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad J=I+(\mathcal D)
\tag{1}
$$
工作。原 q、w、r、nu 不被逐个置零。

固定依赖为：

- e75f291baea3e8b5fa317966a8672289845d81d4：原 311 的 D、P、N、mean 与十五低源。
- 1a017ad5a62b261bcbdd01492a5f1ed74cc11035：六低源的完整三 minor 回返。
- 221bc7ba591aa206e6add3cd81f4ec57f793e388，4224：整个 J 的 m、p 普通付款，odd 一次误差及 P2 原恒等式。
- fc7dc8a0d781063430e1769645f368a0bfd91000，4243：整个 J 的 ell 普通逆。
- 8bab52aa353788764ecad3a6fbb4451ecb689af5，4249：同一实际 BN 两行、Xi、完整 e_lambda 与三重 mean 来源。

原 kappa、b、c、u、v、u-v 的逆沿同图保留；4224 支付 m、p，
所以 z=kappa p 也只在 J 上可逆。4243 支付 ell。
本文不从 p=0、m=0、ell=0、四邻或某个有限计算的内部迁入其它逆。

原两个量是
$$
V=m^2-\frac{bu^2+cv^2}{2},
$$
$$
\Xi=(m+z)(F-z/2)-m(bB+cC)-aV+\frac{bc(u+v)\ell}{2}.
\tag{2}
$$
本篇证明
$$
\boxed{1\in I+(\mathcal D,V,\Xi).}
\tag{3}
$$
因此在整个 J 上，V 与 Xi 生成单位理想。
这不支付 V、Xi 或其乘积中的任何单个量。

证明使用两个完整真实 mean 的组合：加权总 mean 与 EB+EC。
其终端是固定的三次／八次普通 Sylvester 常数，而非某个参数点的物理解。
全部步骤在普通商环中成立，保留 delta 的平方厚度、所有原零头与两 simple 点的顺序。
不选位置图，也不反任何新的物理位置头。

## 2. 原形式、odd 费用和 F 的精确父来源

原有限代数及 trace 为
$$
\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R,
\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
$$
其实际行仍是
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r_{\rm raw}),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_G;j_G),&
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r_{\rm raw}\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
\tag{4}
$$
这里
$$
z=\kappa p,\quad m=z+bu+cv,\quad
\nu=\kappa q+bw+cr_{\rm raw},\quad
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,
$$
$$
M=bB+cC,\qquad 2F=am+\kappa d_2+M.
$$
D、P、N、E 始终随同这些实际变量变化：
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)
       +F(\tau X)^2+\tfrac14\tau(XDX),
$$
$$
E=e-2Dd-2d^2+4Fd.
\tag{5}
$$

4224 的实际回返给
$$
\begin{aligned}
\kappa q&=q_o\delta+R_\eta+zR_k,&
w&=w_o\delta+uR_k,\\
r_{\rm raw}&=r_o\delta+vR_k,&
\nu&=n_o\delta+R_\eta+mR_k,
\end{aligned}
\tag{6}
$$
其中 R_eta、R_k 是已给出原低源乘子的 I 成员。
以下每个 odd 二次单项式都用同一个字面式返回：
若 o_i=b_i delta+e_i，e_i 属于 I，则
$$
o_io_j=\frac{b_ib_j}{\kappa}\mathcal D
+b_i\delta e_j+b_j\delta e_i+e_ie_j.
\tag{7}
$$
若出现更高 odd 次数，固定抽出前两个因子用(7)，余因子留在乘子中。
因此这里不使用约化，也不使用 delta=0。

记 sigma_0 为只把 q、w、r_raw 置零的有限代数代入。
它保留 T1=-2p epsilon，不把首 jet 物理向量删掉。
本篇使用的全部 sigma_0 与原源之差均在(7)中显式返回。

为得到 F 的父误差，沿4249定义
$$
\lambda_1=-2z(m-F-z),\qquad \Lambda=-V/2,\qquad
L_2=(u-v)p+vh_G-uj_G,
$$
$$
\chi_o=\kappa\{(buw+cvr_{\rm raw})/2-m\nu\}.
$$
对任意 X，令
$$
\begin{aligned}
B_0(X)={}&\frac{2N_0(X_B-X_C)}{u-v}\\
&+E_0\left\{\frac{2a-1}{4}X_0+
 \frac{(av-z)X_B-(au-z)X_C}{2(u-v)}
 +\frac{\kappa X_2}{2}\right\}.
\end{aligned}
$$
令 Z_o=q epsilon^2+w eB+r_raw eC，并置
$$
R_{11}=N(T_1)+p\lambda_1
      =-2pB_N(\epsilon,Z_o)+N(Z_o).
$$
R11 是完整 odd 二次式，按(7)返回 J。4249 的未取商身份是
$$
e_\lambda:=N_2-B_0(T_2)-\chi_oq-R_{11}
=p(\Lambda-\lambda_1)-\frac{\Xi L_2}{u-v}.
\tag{8}
$$
所以 e_lambda 属于 J，且
$$
\boxed{
F-m+z=-\frac{e_\lambda+pV/2+\Xi L_2/(u-v)}{2pz}.}
\tag{9}
$$
后文所用 f=1-Z 的每一次替换均带着(9)；不是一个独立假设。

## 3. 归一仅是实际坐标缩写

在共同普通理想
$$
\mathfrak K=I+(\mathcal D,V,\Xi)
\tag{10}
$$
中使用已付的 m 逆，定义
$$
U=u/m,\quad W=v/m,\quad \Delta_*=U-W,\quad
\pi=UW,\quad \sigma=U+W,\quad Q=\sigma-2,
$$
$$
Z=z/m,\quad f=F/m,\quad l=\ell/m,\quad
\mathsf B=B/m,\quad \mathsf C=C/m,\quad \mathsf M=b\mathsf B+c\mathsf C,
$$
$$
\mathfrak v=V/m^2,\quad \mathfrak x=\Xi/m^2,\quad
\mathfrak p=P_0/m^3,\quad e_0=E_0/(2m^2),\quad n_0=N_0/m^3.
\tag{11}
$$
这是原物理量的缩写，不改变 K、kappa、germ、尺度或任何 mean 的定义。
U、W、Delta_*、pi、Z、l 已由同一原单位付款。
以下新记号 rho 与原 r_raw 完全不同。

原三个低矩给字面身份
$$
bU^2+cW^2=2(1-\mathfrak v),\qquad
bU^3+cW^3=4-6\mathfrak v+2\mathfrak p.
$$
定义
$$
b_*=\frac{2(2-W)}{U^2\Delta_*},\qquad
c_*=\frac{2(U-2)}{W^2\Delta_*}.
$$
则两个完整恢复误差为
$$
\varepsilon_b=b-b_*=
 \frac{2\{\mathfrak p+(W-3)\mathfrak v\}}{U^2\Delta_*},
\qquad
\varepsilon_c=c-c_*=
-\frac{2\{\mathfrak p+(U-3)\mathfrak v\}}{W^2\Delta_*}.
\tag{12}
$$
令 n=b+c，并置
$$
\varepsilon_n=\varepsilon_b+\varepsilon_c,\qquad
\varepsilon_Z=-U\varepsilon_b-W\varepsilon_c.
$$
于是
$$
n=\frac{2(\sigma^2-\pi-2\sigma)}{\pi^2}+\varepsilon_n,\qquad
Z=1-\frac{2Q}{\pi}+\varepsilon_Z.
\tag{13}
$$
另置
$$
e_{bc}=bc+\frac{4Z}{\pi\Delta_*^2}
       =c\varepsilon_b+b_*\varepsilon_c
          +\frac{4\varepsilon_Z}{\pi\Delta_*^2}.
\tag{14}
$$
这里 epsilon_n、epsilon_Z、e_bc 全部已有显式 mathfrakK 乘子。

将(9)除以 m，定义
$$
\varepsilon_f=f-1+Z
=-\frac{e_\lambda+pV/2+\Xi L_2/(u-v)}{2pzm}.
\tag{15}
$$

## 4. 两个真实 mean 值的完整恢复

定义
$$
\mathsf B_0=U(f-Z/2)-\frac{cWl}{\Delta_*},\qquad
\mathsf C_0=W(f-Z/2)+\frac{bUl}{\Delta_*}.
$$
原 E0、N0 的准确归一式为
$$
e_0=-\mathfrak v-Z-(bU\mathsf B+cW\mathsf C)+2f,
$$
$$
n_0=\frac{bU^2\mathsf B+cW^2\mathsf C}{2}
 +(f-Z)\mathfrak v-(bU\mathsf B+cW\mathsf C)+\frac{bc\pi l}{2}.
$$
置
$$
\varepsilon_X=(2f-Z-1)\mathfrak v-e_0,
$$
$$
\varepsilon_Y=(4f-Z-2)\mathfrak v-(2f-Z)\mathfrak p-2e_0+2n_0.
$$
直接作二阶矩的两向解得
$$
\boxed{
\varepsilon_B:=\mathsf B-\mathsf B_0
=\frac{\varepsilon_Y-W\varepsilon_X}{bU\Delta_*},\qquad
\varepsilon_C:=\mathsf C-\mathsf C_0
=\frac{U\varepsilon_X-\varepsilon_Y}{cW\Delta_*}.}
\tag{16}
$$
全部分母仍是旧单位；没有反 V、Xi、a 或 n。
特别
$$
\varepsilon_M^0:=\mathsf M-(f-Z/2)(1-Z)-bcl
=b\varepsilon_B+c\varepsilon_C.
\tag{17}
$$

## 5. n、Q、rho、d、h 的逐层普通付款

原4224的未取商 P2 行为
$$
C_P:=\kappa P_2/3+aP_0-N_0
=VK_*+\frac{bc\ell}{2}\mathcal A-3mz^2+\kappa Q_{\rm odd},
$$
$$
K_*=F+z-M+bc\ell,\qquad
\mathcal A=uv-2V+2m(2m-u-v)-(2m-u-v)^2.
$$
这里
$$
Q_{\rm odd}=\frac{b(u-m)w^2+c(v-m)r_{\rm raw}^2}{2}
-\nu(buw+cvr_{\rm raw})+m\nu^2
$$
按(7)完整返回 J，保原 T1 平方项。

置
$$
\varepsilon_A=\frac{\pi^2}{2}\varepsilon_n-2\mathfrak v,
\qquad \overline K_*=f+Z-\mathsf M+bcl.
$$
则 A/m²=-n pi²/2+epsilon_A。故
$$
\boxed{
R_n:=bc\,n\,l\,\pi^2+12Z^2
=4\mathfrak v\overline K_*+2bcl\varepsilon_A
 +\frac{4\kappa Q_{\rm odd}-4C_P}{m^3}.}
\tag{18}
$$
先定义
$$
e_n=-\frac{bcl\pi^2}{12Z^2},\qquad
1-ne_n=\frac{R_n}{12Z^2}.
\tag{19}
$$
这就是 n 在 mathfrakK 中的实际普通逆来源。
不把 n 迁到整个 J，也不先使用它才能证明(19)。

现在可定义
$$
\mathcal K=\frac{6Z}{n\pi^2},\qquad l_0=\frac{\mathcal K\pi\Delta_*^2}{2}.
$$
由(14)(18)得到准确的 l 误差
$$
\varepsilon_l^0:=l-l_0
=-\frac{\Delta_*^2}{4nZ\pi}
 \{R_n-e_{bc}n\pi^2l\}.
\tag{20}
$$
令
$$
\varepsilon_{bc l}=bc\varepsilon_l^0+e_{bc}l_0,
\qquad bcl=-2Z\mathcal K+\varepsilon_{bc l}.
$$
把(16)(17)代入 Xi 的原定义，有
$$
\boxed{
E_{\mathcal K}:=\mathcal KQ-(2-3Z)
=\frac{-\mathfrak x+2Z\varepsilon_f+
 Q\varepsilon_{bc l}/2-\varepsilon_M^0-a\mathfrak v}{Z}.}
\tag{21}
$$
结合(13)，设
$$
\varepsilon_Q=E_{\mathcal K}-3\varepsilon_Z,\qquad
e_Q=\frac6\pi-\mathcal K.
$$
则
$$
\boxed{1-Qe_Q=\varepsilon_Q.}
\tag{22}
$$
所以 Q 的逆也有原父来源，不以 Q 非零另选图。

定义实际新参数和两个缩写
$$
\rho=\pi/Q,\qquad d=6-\rho,\qquad h=\rho-9.
\tag{23}
$$
rho 的逆是 Q/pi。由(13)(21)(22)，
$$
Z=\frac{\rho-2}{\rho}+\varepsilon_Z,\qquad
d=\pi\mathcal K-\rho\varepsilon_Q.
$$
因此
$$
1-\frac{\rho-2}{\rho Z}=\frac{\varepsilon_Z}{Z},\qquad
1-\frac{d}{\pi\mathcal K}=
 \frac{\rho\varepsilon_Q}{\pi\mathcal K}.
\tag{24}
$$
分别支付 rho-2 与 d；mathcalK 的逆只用已付 n、pi、Z。

再由 n pi²=2Q(Q+2-rho)+pi²epsilon_n 及 mathcalK n pi²=6Z，
得到字面误差
$$
\boxed{
E_h:=dQ+(\rho-2)h
=3\rho\varepsilon_Z
-\rho\varepsilon_Q(Q+2-\rho)
-\frac{\rho\mathcal K\pi^2}{2}\varepsilon_n.}
\tag{25}
$$
最后
$$
e_h=-\frac{\rho-2}{dQ},\qquad
\boxed{1-he_h=\frac{E_h}{dQ}.}
\tag{26}
$$
至此每个新逆均由前面的单位和原误差得到，没有相互循环。
特别，rho、rho-2、d、h 的付款都仅在 mathfrakK 上使用。

## 6. 同一参数的实际恢复与全部误差

定义只含 rho 的下列有理式：
$$
Q_\rho=-\frac{(\rho-2)h}{d},\qquad
L=\rho^2-9\rho+6,\qquad
\sigma_\rho=Q_\rho+2=-L/d,\qquad \pi_\rho=\rho Q_\rho,
$$
$$
Z_\rho=\frac{\rho-2}{\rho},\quad
n_\rho=-\frac6{\rho^2h},\quad f_\rho=\frac2\rho,\quad
\mathcal K_\rho=\frac{d}{\rho Q_\rho},
$$
$$
\Delta_\rho^2=\sigma_\rho^2-4\pi_\rho,\qquad
l_\rho=d\Delta_\rho^2/2,\qquad
\mathsf M_\rho=-\frac{d(\rho-3)}{\rho^2h},
$$
$$
L_\rho^{bc}=\frac{2d^2}{\rho^2h},\qquad
T_\rho=-\frac{3d^2(\rho-5)}{2\rho^2h}.
\tag{27}
$$
Delta_rho² 是一个明确多项式值的记号，不是在选择平方根。
同理，没有选择 U、W 的任何一个代数根。

以下给出全部后用的有限差商，避免仅把模理想的恢复值当字面式：
$$
\begin{aligned}
\epsilon_Q&:=Q-Q_\rho=E_h/d,&
\epsilon_\sigma&:=\sigma-\sigma_\rho=\epsilon_Q,&
\epsilon_\pi&:=\pi-\pi_\rho=\rho\epsilon_Q,\\
\epsilon_\Delta&:=\Delta_*^2-\Delta_\rho^2
=\epsilon_Q(Q+Q_\rho+4-4\rho),\\
\epsilon_n&:=n-n_\rho
=\varepsilon_n+
 \frac{2(\rho-2)\epsilon_Q}{\rho^2QQ_\rho},\\
\epsilon_{\mathcal K}&:=\mathcal K-\mathcal K_\rho
=\frac{\varepsilon_Q}{Q}
-\frac{d\epsilon_Q}{\rho QQ_\rho},\\
\epsilon_f&:=f-f_\rho=\varepsilon_f-\varepsilon_Z.
\end{aligned}
\tag{28}
$$
注意 epsilon_Q 与前节 varepsilon_Q 不同：
前者是恢复值之差，后者是(22)的实际单位费用。

再令
$$
\varepsilon_l^d=l-\frac{d\Delta_*^2}{2}
=\varepsilon_l^0+\frac{\rho\varepsilon_Q\Delta_*^2}{2},
\qquad
\epsilon_l=l-l_\rho=\varepsilon_l^d+\frac d2\epsilon_\Delta.
\tag{29}
$$
实际 B、C 的仿射恢复值是
$$
\mathsf B^\sharp=\frac{d(2\rho-U)}{2\rho},\qquad
\mathsf C^\sharp=\frac{d(2\rho-W)}{2\rho}.
$$
这里仍用实际 U、W；没有加入自由 Gram 或改变真实两点。
直接利用 pi=rho Q 与(12)(16)，有
$$
\boxed{
\begin{aligned}
\epsilon_B&:=\mathsf B-\mathsf B^\sharp\\
&=\varepsilon_B+U(\varepsilon_f-\tfrac32\varepsilon_Z)
-\frac{2(U-2)\varepsilon_l^d}{W\Delta_*^2}
-\frac{\varepsilon_cWl}{\Delta_*},\\
\epsilon_C&:=\mathsf C-\mathsf C^\sharp\\
&=\varepsilon_C+W(\varepsilon_f-\tfrac32\varepsilon_Z)
-\frac{2(W-2)\varepsilon_l^d}{U\Delta_*^2}
+\frac{\varepsilon_bUl}{\Delta_*}.
\end{aligned}}
\tag{30}
$$
其不含误差的部分来自字面等式
$$
\frac{dU}{2\rho}-\frac{d(U-2)}W
=d-\frac{dU}{2\rho},
$$
以及交换 U、W 的对应式；只使用 UW/rho=U+W-2。

下列三条加权恢复同时保留交项：
$$
\begin{aligned}
\epsilon_M&:=\mathsf M-\mathsf M_\rho
=b\epsilon_B+c\epsilon_C+d\epsilon_n
+\frac{d}{2\rho}\varepsilon_Z,\\
\epsilon_T&:=b\mathsf B^2+c\mathsf C^2-T_\rho\\
&=b(\mathsf B+\mathsf B^\sharp)\epsilon_B
 +c(\mathsf C+\mathsf C^\sharp)\epsilon_C
 +d^2\left(\epsilon_n+\frac{\varepsilon_Z}{\rho}
                 -\frac{\mathfrak v}{2\rho^2}\right),\\
\epsilon_L&:=bcl-L_\rho^{bc}
=\varepsilon_{bc l}-2Z\epsilon_{\mathcal K}
                         -2\mathcal K_\rho\varepsilon_Z.
\end{aligned}
\tag{31}
$$
例如第二行使用原矩
bU²+cW²=2(1-mathfrakv)，不是先令它等于2而漏掉费用。
每个(28)–(31)的右端已经由前面全部原标签线性返回 mathfrakK。

为了写出未加权的 EB+EC，另定义
$$
S_B=\mathsf B+\mathsf C,\quad
T_B=\mathsf B^2+\mathsf C^2,\quad
T_U=U\mathsf B+W\mathsf C,\quad
A_\rho=\sigma_\rho^2-2\pi_\rho,
$$
$$
S_{B,\rho}=2d-\frac{d\sigma_\rho}{2\rho},\quad
T_{B,\rho}=2d^2-\frac{d^2\sigma_\rho}{\rho}
                    +\frac{d^2A_\rho}{4\rho^2},\quad
T_{U,\rho}=d\sigma_\rho-\frac{dA_\rho}{2\rho}.
$$
令
$$
\epsilon_{A}=(\sigma+\sigma_\rho)\epsilon_\sigma-2\epsilon_\pi.
$$
则
$$
\begin{aligned}
\epsilon_{S_B}&=S_B-S_{B,\rho}
=\epsilon_B+\epsilon_C-\frac{d}{2\rho}\epsilon_\sigma,\\
\epsilon_{T_B}&=T_B-T_{B,\rho}
=(\mathsf B+\mathsf B^\sharp)\epsilon_B
 +(\mathsf C+\mathsf C^\sharp)\epsilon_C
 -\frac{d^2}{\rho}\epsilon_\sigma
 +\frac{d^2}{4\rho^2}\epsilon_A,\\
\epsilon_{T_U}&=T_U-T_{U,\rho}
=U\epsilon_B+W\epsilon_C+d\epsilon_\sigma
                          -\frac d{2\rho}\epsilon_A.
\end{aligned}
\tag{32}
$$

## 7. 加权总 mean 的真实三次来源

原完整 trace 逐项给
$$
\begin{aligned}
\operatorname{tr}D^2={}&6z^2-2a(bu^2+cv^2)+4(buB+cvC)\\
&+2\kappa(bw^2+cr_{\rm raw}^2)
 +2bc\{\ell^2-2\ell(u+v)\},\\
\tau(d^2)={}&4Fm-am^2-2mM+bB^2+cC^2+\kappa\nu^2.
\end{aligned}
\tag{33}
$$
原 weighted mean 是
$$
\tau E=\operatorname{tr}D^2-4\tau(d^2)+8F^2
       =aE_0+\kappa E_2+bE_B+cE_C.
$$
因此
$$
\tau E-\sigma_0(\tau E)
=2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2).
\tag{34}
$$
右端按(7)返回，不能把它称为逐个 odd 变量为零。
(33)的 6z² 尤其保了原首 jet -2p epsilon 的作用。

定义
$$
\mathcal W=7Z^2-6Z+4\mathsf M-2(b\mathsf B^2+c\mathsf C^2)
                     +bcl(l-2\sigma).
$$
把原 E0 和 f-1+Z 的全部误差保留，得到字面式
$$
\boxed{
\mathcal W=
\frac{\tau E-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2)}{2m^2}
-4\varepsilon_f(f-Z)-2(a-1)\mathfrak v+2e_0.}
\tag{35}
$$
所以 mathcalW 是已经写全父乘子的 mathfrakK 成员。

定义纯参数值
$$
\mathcal W_\rho=
7Z_\rho^2-6Z_\rho+4\mathsf M_\rho-2T_\rho
                  +L_\rho^{bc}(l_\rho-2\sigma_\rho).
$$
完整替换误差正是
$$
\boxed{
\epsilon_{\mathcal W}:=\mathcal W-\mathcal W_\rho
=\{7(Z+Z_\rho)-6\}\varepsilon_Z+4\epsilon_M-2\epsilon_T
 +(l-2\sigma)\epsilon_L
 +L_\rho^{bc}(\epsilon_l-2\epsilon_\sigma).}
\tag{36}
$$

记
$$
\Delta_N=L^2+4\rho(\rho-2)hd=d^2\Delta_\rho^2.
$$
将(27)代入，只需下面这个有限多项式乘法：
$$
\begin{aligned}
&h(\rho^2-16\rho+28)
+d\{\Delta_N+\rho^2-7\rho-54\}\\
&\qquad=h(\rho-2)(3\rho^3-35\rho^2+104\rho-20).
\end{aligned}
\tag{37}
$$
两边展开同为
3rho5-68rho4+543rho3-1794rho2+2092rho-360。
于是
$$
K_3(\rho)=3\rho^3-35\rho^2+104\rho-20,\qquad
\mathcal W_\rho=\frac{Z_\rho}{\rho}K_3(\rho).
$$
(24)已普通支付 Z_rho，所以三次原返回为
$$
\boxed{K_3(\rho)=\frac{\rho}{Z_\rho}
                    \{\mathcal W-\epsilon_{\mathcal W}\}\in\mathfrak K.}
\tag{38}
$$
这不是对一个自由参数点测得的三次；(35)(36)保了其完整原 mean 来源。

## 8. EB+EC 的真实八次来源及所有差商

原 simple mean 的完整 odd 费用为
$$
E_B-\sigma_0E_B=\kappa w(w-2\nu),\qquad
E_C-\sigma_0E_C=\kappa r_{\rm raw}(r_{\rm raw}-2\nu).
\tag{39}
$$
从原 e、Dd、d²、4Fd 四项直接收得
$$
\begin{aligned}
\frac{\sigma_0E_B}{m^2}
={}&-2\mathsf B^2+\{2(U-1)+4f\}\mathsf B
 +2U\mathsf M-4Uf+aU(2-U)\\
&+cl\{l-2U+2-2\mathsf C\}.
\end{aligned}
\tag{40}
$$
EC 是(40)的真实 U/W、b/c、B/C 交换，保持同一个 l、F、D。

定义
$$
\begin{aligned}
\mathcal E_\Sigma={}&-2T_B+2T_U+(4f-2)S_B+2\sigma\mathsf M-4\sigma f\\
&+(1-n)(2\sigma-\sigma^2+2\pi)\\
&+l\{nl-2n(\sigma-1)+2f-2\mathsf M\}.
\end{aligned}
\tag{41}
$$
由 cU+bW=n sigma-(1-Z)，精确得到
$$
\boxed{
\mathcal E_\Sigma=
\frac{E_B+E_C-\kappa w(w-2\nu)
-\kappa r_{\rm raw}(r_{\rm raw}-2\nu)}{m^2}
+2l\varepsilon_f.}
\tag{42}
$$
最后一项不可省略：原括号先出现 2(1-Z)，改写成 2f 时必须补它。

令 mathcalE_Sigma,rho 为把(41)每个带后缀的对象换成(27)(32)纯值的结果。
为不隐藏任何乘积交项，置
$$
Q_\rho^{\Sigma}=2\sigma_\rho-\sigma_\rho^2+2\pi_\rho,\qquad
B_\rho^{\Sigma}=n_\rho(l_\rho-2\sigma_\rho+2)+2f_\rho-2\mathsf M_\rho .
$$
有限差商完整为
$$
\begin{aligned}
\epsilon_\Sigma
:=\mathcal E_\Sigma-\mathcal E_{\Sigma,\rho}
={}&-2\epsilon_{T_B}+2\epsilon_{T_U}
 +(4f-2)\epsilon_{S_B}+4S_{B,\rho}\epsilon_f\\
&+2\sigma\epsilon_M
 +(2\mathsf M_\rho-4f_\rho)\epsilon_\sigma-4\sigma\epsilon_f\\
&+a\{(2-\sigma-\sigma_\rho)\epsilon_\sigma+2\epsilon_\pi\}
 -\epsilon_n Q_\rho^\Sigma\\
&+l\{n(\epsilon_l-2\epsilon_\sigma)
 +\epsilon_n(l_\rho-2\sigma_\rho+2)
 +2\epsilon_f-2\epsilon_M\}
 +B_\rho^\Sigma\epsilon_l .
\end{aligned}
\tag{43}
$$
右侧所有 epsilon 都在(28)–(32)完整定义。
特别(43)保 actual n、l、sigma，不用先取商的值吞掉交叉误差。

用整数多项式
$$
\begin{aligned}
A_8&=\rho^2h+36h+12,\\
B_8&=-11\rho^3+175\rho^2-708\rho+264
\end{aligned}
$$
定义以下八次多项式；A8、B8 只是本节整数多项式：
$$
\boxed{
\begin{aligned}
H_8(\rho)={}&-A_8\{L^2+2\rho(\rho-2)hd\}-2dLB_8\\
&+8\rho h d^3(\rho^2-7\rho+4)-3\Delta_N^2\\
&+\Delta_N\{-12L+d(2\rho h-48)\}.
\end{aligned}}
\tag{44}
$$
将(27)直接代入(41)，逐项公分母正乘给字面式
$$
H_8=2\rho^2hd^2\,\mathcal E_{\Sigma,\rho}.
$$
其五部分分别来自(41)的 A8 倍、sigma 倍、常数项、l² 项和 l 一次项。
因此完整原返回是
$$
\boxed{
\begin{aligned}
H_8={}&2\rho^2hd^2\Bigl\{
 \frac{E_B+E_C-\kappa w(w-2\nu)
-\kappa r_{\rm raw}(r_{\rm raw}-2\nu)}{m^2}\\
&\hspace{40mm}+2l\varepsilon_f-\epsilon_\Sigma
\Bigr\}\in\mathfrak K.
\end{aligned}}
\tag{45}
$$
分母只含(11)、(19)、(22)、(24)、(26)已按次序支付的实际单位。
没有反 H8、K3 的某个参数头，也没有取消它们的共同零因子。

## 9. 固定模5短除与十一列普通伴随

(44)是整数多项式定义。Delta_N 的四次头为 -3；
其余各项次数至多7，所以
$$
\deg H_8=8,\qquad [\rho^8]H_8=-27.
$$
在 rho=0 时，d=6、h=-9、L=6、Delta_N=36，
五项分别为 11232、-19008、0、-3888、-12960。因此
$$
H_8(0)=-24624.
\tag{46}
$$

在 F5 中令
$$
f_3=\overline{K_3}/3=\rho^3+3\rho=\rho(\rho^2-2).
$$
下面只作显示多项式的手工短除，不运行任何程序。
首先 H8(0)=1 mod5。
在 rho²=2 的二次商中，有
$$
d=1-\rho,\quad h=\rho+1,\quad L=\rho+3,\quad
\Delta_N=3-\rho,\quad A_8=3\rho,\quad B_8=4,
$$
$$
L^2+2\rho(\rho-2)hd=2.
$$
(44)的五项余式依次为
$$
4\rho,\qquad 2+\rho,\qquad 3+2\rho,\qquad
2+3\rho,\qquad \rho.
$$
合计为 rho+2。
因为 rho 与 rho²-2 互素，次数小于3的唯一余式是
$$
\overline{H_8}\bmod f_3=R_2:=3\rho^2+\rho+1.
\tag{47}
$$
最后一条短除是
$$
\boxed{f_3=(2\rho+1)R_2+4\quad\text{in }\mathbf F_5[\rho].}
\tag{48}
$$
因此 K3 与 H8 在 F5 中互素；两个原头3和-27在模5下均不降次。

固定使用全部十一列
$$
K_3,\rho K_3,\ldots,\rho^7K_3,\quad
H_8,\rho H_8,\rho^2H_8
$$
在有序系数基 1,rho,...,rho10 中组成整数方阵 S11。
(47)(48)证明 det(S11) mod5 非零，故
$$
d_{11}:=\det S_{11}\in\mathbf Z\setminus\{0\}.
$$
这只是一个有限矩阵的定义和纯代数非零证明，没有构建或执行该矩阵。

令 adj(S11)e0 的前八项组成 A7(rho)，后三项组成 B2(rho)。
按照上述列顺序，字面有
$$
\boxed{A_7K_3+B_2H_8=d_{11}.}
\tag{49}
$$
只除非零有理常数 d11，得到
$$
1=\frac{A_7}{d_{11}}K_3+\frac{B_2}{d_{11}}H_8.
\tag{50}
$$
将(38)(45)代入，再依次用(28)–(43)、(12)–(26)及(7)返还，
即是(3)的有限 ordinary 证书。
这里没有选择某个复根、没有把特化点当物理解，也没有通过约化商消去幂零。

## 10. 从所有局部缩写返回原环的有限规则

为明确(50)的常数证书不是一个只有局部化意义的断言，
这里列出本稿所有反演的父来源与消除顺序。

| 被使用的逆 | 实际父来源 |
|---|---|
| kappa,b,c,u,v,u-v | 同一原311已刊普通单位 |
| m,p,z=kappa p | 4224 整个 J 的原普通证书 |
| ell | 4243 全17标签返回后的整个 J 普通证书 |
| U,W,Delta_*,pi,Z,l | (11) 的旧单位乘积与 m 的幂 |
| n | (18)(19)，分母只含旧 Z |
| mathcalK | 6Z/(n pi²)，由前行实际单位 |
| Q | (21)(22)，没有先使用 Q 逆 |
| rho | pi/Q，逆 Q/pi |
| rho-2 | (24) 第一式 |
| d=6-rho | (24) 第二式，先用 pi mathcalK |
| h=rho-9 | (25)(26)，先用 dQ |
| Q_rho、Z_rho | 已付 rho、rho-2、d、h 的明确乘积 |
| d11 | (46)–(49)证明非零的 QQ 常数 |

a、V、Xi、某个单独 original mean、某个位置子式均不在此表中。

具体 ordinary 消逆规则如下。
若已给出
$$
1-we=\epsilon_w,\qquad \epsilon_w\in\mathfrak K,
$$
则每个正整数 k 都有
$$
1-(we)^k=\epsilon_w\sum_{j=0}^{k-1}(we)^j.
\tag{51}
$$
把后续有限表达式中的形式 w^-1 代成实际见证 e，
(51)给出每个分母幂的完整父误差。
加法和乘法的差使用
$$
XY-X_*Y_*=X(Y-Y_*)+Y_*(X-X_*),
$$
反演差使用
$$
X^{-1}-Y^{-1}=-X^{-1}(X-Y)Y^{-1}.
\tag{52}
$$
按上表逆序替换新见证，再替换旧单位的既刊实际见证，
(50)便返回不带新自由逆的原 ordinary 环。

所有矩阵伴随系数、有限几何和和差幂在正文已给定固定顺序。
因此该规则定义了一份有限、可逐节点展开的原源乘子；
不是只说“差属于某理想”而不指定其父项。

为了标明最终源标签，可写成
$$
\boxed{
1=\sum_i A_i I_i+A_{\mathcal D}\mathcal D+A_VV+A_\Xi\Xi,}
\tag{53}
$$
其中 I_i 是原已刊物理源及其定义误差。
各 A_i 由(49)前后两块、(38)(45)、本稿逐条 epsilon 公式和(51)(52)唯一固定地组成。
odd 产品一律先按(7)返回 I 与 mathcalD。
本篇没有使用“delta 在点上为零”，因此(53)保留完整平方厚度。

## 11. 范围及后继

本篇给出的是整个 J 上
$$
(V,\Xi)=\mathscr R/J.
$$
它覆盖 V=Xi=0 的共同面，未支付两者乘积或任一单个头。
在明确的 V 零面可以用(53)读出 Xi 的普通逆；
在明确的 Xi 零面可以读出 V 的普通逆。
这些条件逆不迁回整个 J。

没有选择 A 的仿射值、B/C 的位置根、Gram 的自由系数或曲线的某个降头图；
所以原有限点、simple 无穷远与全部实际尺度仍沿原来源保留。
证明只调用完整低 P/N 和真实 mean，相应所有高 P/N、真实 K、原三 jet 和其它未用条件仍是原物理系统的一部分。

所有 displayed matrices 都只是有限定义。
数学程序、import、AST、pilot、旧 FIRST 重播与新 FIRST 次数均为0。
