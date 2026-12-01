# R150：311 整交差平方零层的 V 零面真实 N2／三 mean 普通排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明；数学程序、import、AST、pilot、程序试算和新 FIRST 均为0。

## 1. 原范围与目标

保留原 essential-four、rank H5、支撑 3A+B+C 的完整理想 I。
原固定 K、全部物理尺度、全部 P16、N11、五条 mean 和全部定义条件均在 I 内。
只在同一交差平方零层
$$
\delta=r_{\rm raw}-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad J=I+(\mathcal D)
\tag{1}
$$
工作。本文目标为
$$
\boxed{1\in I+(\mathcal D,V),\qquad
 V=m^2-\frac{bu^2+cv^2}{2}.}
\tag{2}
$$
因此最终只支付整个 J 上的 V；不把 J 本身称为空。

直接来源是：

- e75f291baea3e8b5fa317966a8672289845d81d4：原 D/P/N/mean；
- 1a017ad5a62b261bcbdd01492a5f1ed74cc11035：六低源完整 ordinary 回返；
- 221bc7ba591aa206e6add3cd81f4ec57f793e388，4224：整个 J 的 m、p 及 odd 一次费用；
- fc7dc8a0d781063430e1769645f368a0bfd91000，4243：整个 J 的 ell；
- 8bab52aa353788764ecad3a6fbb4451ecb689af5，4249：Xi、BN 两行和完整 N2 的 e_lambda。

同图原 kappa,b,c,u,v,u-v 的普通逆保留。
m、p、z=kappa p、ell 只沿上述整个 J 的原证书使用。
本篇没有取 Xi=0；Xi 只作为 N2 费用中的一个实际多项式系数。
前篇 V/Xi 共同理想的排除不作为本篇的付款前提。

所有计算先在普通理想
$$
\mathfrak V=I+(\mathcal D,V)
\tag{3}
$$
中进行。正文每个恢复误差给出有限原父式，最后返回未添自由逆的原环。
没有把 delta²=0 换成 delta=0。

## 2. 原五行、归一缩写与奇二次费用

原代数为
$$
\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
$$
原行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),&
T_1&=(-2p\epsilon+q_{\rm raw}\epsilon^2;w;r_{\rm raw}),\\
T_2&=(p+q_{\rm raw}\epsilon+s_A\epsilon^2;h_G;j_G),&
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r_{\rm raw}\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
$$
记
$$
z=\kappa p,\quad m=z+bu+cv,\quad
\nu=\kappa q_{\rm raw}+bw+cr_{\rm raw},\quad M=bB+cC,
$$
$$
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\quad
2F=am+\kappa d_2+M.
\tag{4}
$$
对实际 X=(X0+X1 epsilon+X2 epsilon²;XB;XC)，完整算子是
$$
DX=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+\kappa X_0T_2+bX_BT_B+cX_CT_C.
$$
写 dvec=D1，则 F=tau(dvec)/2，且
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((dvec-F)X^2)-\tau X\,\tau(dvec X)
+F(\tau X)^2+\tfrac14\tau(XDX),
$$
$$
E=e-2D(dvec)-2dvec^2+4F\,dvec,\qquad
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2.
$$
BN 为 N 的未除二极化。N2 含 N(T1)，P2 含完整 T1²。

4224 的已刊原乘子给
$$
\kappa q_{\rm raw}=q_o\delta+R_\eta+zR_k,\quad
w=w_o\delta+uR_k,\quad r_{\rm raw}=r_o\delta+vR_k,\quad
\nu=n_o\delta+R_\eta+mR_k,
\qquad R_\eta,R_k\in I.
$$
对 o_i=b_i delta+e_i、o_j=b_j delta+e_j，固定使用
$$
\boxed{o_io_j=b_ib_j\mathcal D/\kappa+
 b_i\delta e_j+b_j\delta e_i+e_ie_j.}
\tag{5}
$$
所以本篇所有 odd 二次余项均有明确 J 回返。
sigma_0 仅表示 q_raw=w=r_raw=0 的代数代入；
它始终保留 T1=-2p epsilon。

使用已付 m 逆作缩写：
$$
U=u/m,\quad W=v/m,\quad \Delta_*=U-W,\quad
\pi=UW,\quad \sigma=U+W,\quad Q=\sigma-2,
$$
$$
Z=z/m,\ f=F/m,\ l=\ell/m,\ 
\mathsf B=B/m,\ \mathsf C=C/m,\ \mathsf M=b\mathsf B+c\mathsf C,
$$
$$
\mathfrak v=V/m^2,\quad \mathfrak p=P_0/m^3,\quad
e_0=E_0/(2m^2),\quad n_0=N_0/m^3,\quad \xi=\Xi/m^2.
\tag{6}
$$
U,W,Delta_*,pi,Z,l 全由同图已付单位给出；a 可以为零。
这是实际物理坐标缩写，不重新选 K、germ 或尺度。

## 3. 完整低矩、两 mean 与 n／ell 的恢复

定义
$$
b_*=\frac{2(2-W)}{U^2\Delta_*},\qquad
c_*=\frac{2(U-2)}{W^2\Delta_*},
$$
$$
\begin{aligned}
\varepsilon_b&:=b-b_*=
 \frac{2\{\mathfrak p+(W-3)\mathfrak v\}}{U^2\Delta_*},\\
\varepsilon_c&:=c-c_*=
-\frac{2\{\mathfrak p+(U-3)\mathfrak v\}}{W^2\Delta_*},\\
\varepsilon_n&=\varepsilon_b+\varepsilon_c,\qquad
\varepsilon_Z=-U\varepsilon_b-W\varepsilon_c.
\end{aligned}
\tag{7}
$$
这些来自原
bU²+cW²=2(1-mathfrakv)、bU³+cW³=4-6mathfrakv+2mathfrakp。
于是
$$
n:=b+c=\frac{2(\sigma^2-\pi-2\sigma)}{\pi^2}+\varepsilon_n,\qquad
Z=1-\frac{2Q}{\pi}+\varepsilon_Z,
$$
$$
e_{bc}:=bc+\frac{4Z}{\pi\Delta_*^2}
=c\varepsilon_b+b_*\varepsilon_c+
  \frac{4\varepsilon_Z}{\pi\Delta_*^2}.
\tag{8}
$$

原 E0/N0 的两个恢复值和误差是
$$
\mathsf B_0=U(f-Z/2)-cWl/\Delta_*,
\qquad
\mathsf C_0=W(f-Z/2)+bUl/\Delta_*,
$$
$$
\varepsilon_X=(2f-Z-1)\mathfrak v-e_0,\qquad
\varepsilon_Y=(4f-Z-2)\mathfrak v-(2f-Z)\mathfrak p-2e_0+2n_0,
$$
$$
\boxed{
\varepsilon_B:=\mathsf B-\mathsf B_0
=\frac{\varepsilon_Y-W\varepsilon_X}{bU\Delta_*},\qquad
\varepsilon_C:=\mathsf C-\mathsf C_0
=\frac{U\varepsilon_X-\varepsilon_Y}{cW\Delta_*}.}
\tag{9}
$$
特别
$$
\varepsilon_M^0:=\mathsf M-(f-Z/2)(1-Z)-bcl
=b\varepsilon_B+c\varepsilon_C.
$$
本节没有令 f=1-Z，也没有使用 Xi 零面。

令
$$
C_P=\kappa P_2/3+aP_0-N_0,\quad
\overline K_*=f+Z-\mathsf M+bcl,\quad
\varepsilon_A=\pi^2\varepsilon_n/2-2\mathfrak v.
$$
4224 的完整 P2 身份给
$$
\boxed{
R_n:=bc\,n\,l\,\pi^2+12Z^2
=4\mathfrak v\overline K_*+2bcl\varepsilon_A
+\frac{4\kappa Q_{\rm odd}-4C_P}{m^3},}
\tag{10}
$$
其中
$$
Q_{\rm odd}=
\frac{b(u-m)w^2+c(v-m)r_{\rm raw}^2}{2}
-\nu(buw+cvr_{\rm raw})+m\nu^2
$$
按(5)返回。所以
$$
1-n\left(-\frac{bcl\pi^2}{12Z^2}\right)=\frac{R_n}{12Z^2}.
\tag{11}
$$
这在整个 mathfrakV 上支付 n，不迁移到 J 的其它部分。

现在定义
$$
\mathcal K=\frac{6Z}{n\pi^2},\qquad
R=\mathcal K\pi,\qquad l_0=R\Delta_*^2/2.
$$
本篇 R 是新标量，绝不是 r_raw、环名或物理位置。
R 由 n、pi、Z 的实际逆支付。
完整 ell 误差是
$$
\boxed{
\varepsilon_l:=l-l_0
=-\frac{\Delta_*^2}{4nZ\pi}
 \{R_n-e_{bc}n\pi^2l\},\qquad
\varepsilon_{bc l}:=bcl+\frac{2ZR}{\pi}
=bc\varepsilon_l+e_{bc}l_0.}
\tag{12}
$$

## 4. 真 N2 恢复 F，保 Xi 与首 jet 平方

沿4249，令
$$
\lambda_1=-2z(m-F-z),\quad \Lambda=-V/2,\quad
L_2=(u-v)p+vh_G-uj_G.
$$
其完整原式为
$$
e_\lambda=N_2-B_0(T_2)-\chi_oq_{\rm raw}-R_{11}
=p(\Lambda-\lambda_1)-\Xi L_2/(u-v)\in J.
\tag{13}
$$
这里的实际线性泛函是
$$
\begin{aligned}
B_0(X)={}&\frac{2N_0(X_B-X_C)}{u-v}\\
&+E_0\left\{\frac{2a-1}{4}X_0+
\frac{(av-z)X_B-(au-z)X_C}{2(u-v)}
+\frac{\kappa X_2}{2}\right\}.
\end{aligned}
$$
chi_o=kappa[(buw+cvr_raw)/2-mnu]。
若 Zo=q_raw epsilon²+w eB+r_raw eC，则
R11=N(T1)+p lambda1=-2p BN(epsilon,Zo)+N(Zo)，为完整 odd 二次式。
它们全部按原定义和(5)返回，不能删掉 N(T1)。

由(9)，不需要选择任何新头，就有字面式
$$
\begin{aligned}
\epsilon_L
&:=\frac{\kappa L_2}{m^2\Delta_*}+2Z\\
&=-\frac{n\pi}{\Delta_*^2}\varepsilon_l
  +\frac{W\varepsilon_B-U\varepsilon_C}{\Delta_*}.
\end{aligned}
\tag{14}
$$
其关键消项为
(bU-cW)Delta_*-(bU²+cW²)=-n pi。
因此 L2/(u-v)=-2p+(m/kappa)epsilon_L，保完整费用。

置
$$
E_\lambda^V:=2Z(f+Z-1)-2\xi
=-\frac{\mathfrak v}{2}-\frac{e_\lambda}{pm^2}
                  -\frac{\xi}{Z}\epsilon_L .
$$
Xi 的实际定义结合(9)(12)又给
$$
\epsilon_\Xi:=\xi-Z(2f-Z-\mathcal KQ)
=Q\varepsilon_{bc l}/2-\varepsilon_M^0-a\mathfrak v.
$$
所以
$$
\boxed{
\epsilon_f^V:=f-(2Z-1+\mathcal KQ)
=-\frac{E_\lambda^V+2\epsilon_\Xi}{2Z}\in\mathfrak V.}
\tag{15}
$$
没有反 Xi；它仅出现在(14)(15)的乘子里。

令
$$
H=(3Z-2)/2,\qquad
\mathsf B^\sharp=HU+R,\quad \mathsf C^\sharp=HW+R.
$$
利用 UW=pi、U+W=Q+2，有完整恢复
$$
\boxed{
\begin{aligned}
\epsilon_B&:=\mathsf B-\mathsf B^\sharp
=\varepsilon_B+U\epsilon_f^V
 -\frac{2(U-2)\varepsilon_l}{W\Delta_*^2}
 -\frac{\varepsilon_cWl}{\Delta_*},\\
\epsilon_C&:=\mathsf C-\mathsf C^\sharp
=\varepsilon_C+W\epsilon_f^V
 -\frac{2(W-2)\varepsilon_l}{U\Delta_*^2}
 +\frac{\varepsilon_bUl}{\Delta_*}.
\end{aligned}}
\tag{16}
$$

## 5. 总 mean 的两因子，先于新分母付款

令 q=1-Z；它与 q_raw 完全不同，目前尚未反 q。
原 moment 递推给
$$
\boxed{
E_s:=\sigma-2-\pi q/2
=\mathfrak p+(\sigma-3)\mathfrak v.}
\tag{17}
$$
又 n pi=sigma q-2+2mathfrakv，而 R n pi=6Z 字面，故
$$
\boxed{
E_R:=R\pi q^2-4Z(R+3)
=-2RqE_s-4R\mathfrak v.}
\tag{18}
$$
置
$$
f_0=2Z-1+Rq/2,\quad
\epsilon_f=f-f_0=\epsilon_f^V+\mathcal KE_s,\quad
\sigma_0=2+\pi q/2.
$$
本节 sigma_0 作为下标值只表示上述 sigma 恢复值；
原“把 q_raw,w,r_raw 置零”的操作在以下写作 ev，以免同名。

定义不含 q 逆的实际预恢复值
$$
l_{\rm pre}=R(\sigma_0^2-4\pi)/2,\quad
M_{\rm pre}=Hq+Rn,\quad T_{\rm pre}=2H^2+2HRq+R^2n,\quad
L_{\rm pre}=-2ZR/\pi .
$$
其完整误差为
$$
\begin{aligned}
e_l&=l-l_{\rm pre}
=\varepsilon_l+\frac R2(\sigma+\sigma_0)E_s,\\
e_M&=\mathsf M-M_{\rm pre}=b\epsilon_B+c\epsilon_C,\\
e_T&=b\mathsf B^2+c\mathsf C^2-T_{\rm pre}\\
&=b(\mathsf B+\mathsf B^\sharp)\epsilon_B
 +c(\mathsf C+\mathsf C^\sharp)\epsilon_C-2H^2\mathfrak v .
\end{aligned}
\tag{19}
$$

原全 trace，保首 jet -2p epsilon，给
$$
\begin{aligned}
\operatorname{tr}D^2={}&6z^2-2a(bu^2+cv^2)+4(buB+cvC)\\
&+2\kappa(bw^2+cr_{\rm raw}^2)
+2bc\{\ell^2-2\ell(u+v)\},\\
\tau(d^2)={}&4Fm-am^2-2mM+bB^2+cC^2+\kappa\nu^2,\\
\tau E={}&aE_0+\kappa E_2+bE_B+cE_C
=\operatorname{tr}D^2-4\tau(d^2)+8F^2 .
\end{aligned}
$$
因此
$$
\begin{aligned}
\mathcal W:={}&3Z^2-2Z-4f+4f^2+4\mathsf M
 -2(b\mathsf B^2+c\mathsf C^2)+bcl(l-2\sigma)\\
={}&\frac{\tau E-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2)}{2m^2}
 -2(a-1)\mathfrak v+2e_0 .
\end{aligned}
\tag{20}
$$
它有原 mean 和(5)的完整 mathfrakV 乘子。

令 W_pre 用(20)首行和 f0、Mpre、Tpre、Lpre、lpre、sigma0 形成。
字面差为
$$
\epsilon_{\mathcal W}
=\{4(f+f_0)-4\}\epsilon_f+4e_M-2e_T
 +(l-2\sigma)\varepsilon_{bc l}
 +L_{\rm pre}(e_l-2E_s).
\tag{21}
$$
只用 n=6Z/(Rpi)、q=1-Z 展开，得到
$$
\boxed{
\mathcal W_{\rm pre}
=Z(R-1)\{(Z+2)R+4q\}
-\left\{\frac{ZR}{4}+\frac{2-R}{\pi}\right\}E_R .}
\tag{22}
$$
这里没有反 q。
例如 l_pre 项中 R pi q²=4Z(R+3)+ER 的两次使用，
分别保费用 -ZR ER/4 与 -(2-R)ER/pi，正是(22)最后一项。

定义
$$
\mathcal L=(Z+2)R+4q,\qquad
\boxed{\mathfrak w:=(R-1)\mathcal L
=\frac{\mathcal W-\epsilon_{\mathcal W}
 +(ZR/4+(2-R)/\pi)E_R}{Z}\in\mathfrak V.}
\tag{23}
$$
该两因子原源的成立先于 q 的付款，避免局部化循环。

## 6. q 与 R+3 的全 V 零面普通付款

利用 q=1-Z，下面是字面多项式身份：
$$
\boxed{
36=\mathfrak w+\frac34(R-4)E_R
-q(R-4)\left(2R+10+\frac{3R\pi q}{4}\right).}
\tag{24}
$$
它在 q=0 时对应
3R(R-1)-3(R-4)(R+3)=36，但(24)保全部 q 项。
定义
$$
e_q=-\frac{(R-4)(2R+10+3R\pi q/4)}{36},
$$
则
$$
1-qe_q=\{\mathfrak w+3(R-4)E_R/4\}/36\in\mathfrak V.
\tag{25}
$$
这先在整个 mathfrakV 上支付 q，不以某个 weighted 因子非零为前提。
由(18)接着得到
$$
\boxed{
1-(R+3)\frac{4Z}{R\pi q^2}
=\frac{E_R}{R\pi q^2}.}
\tag{26}
$$
所以 R+3 也是整个 mathfrakV 的实际单位。

在这些付款后，定义完整两参数恢复
$$
\pi_*=\frac{4Z(R+3)}{Rq^2},\qquad
\sigma_*=\frac{2(R+3Z)}{Rq},\qquad
n_*=\frac{3q^2}{2(R+3)},
$$
$$
l_*=\frac R2(\sigma_*^2-4\pi_*),\qquad
f_*=2Z-1+Rq/2,\qquad
M_*=Hq+Rn_*.
\tag{27}
$$
精确误差按原顺序为
$$
\begin{aligned}
\eta_\pi&=\pi-\pi_*=E_R/(Rq^2),\\
\eta_\sigma&=\sigma-\sigma_*=E_s+q\eta_\pi/2,\\
\eta_n&=n-n_*=-n\eta_\pi/\pi_*,\\
\eta_l&=l-l_*=
 \varepsilon_l+\frac R2\{(\sigma+\sigma_*)\eta_\sigma-4\eta_\pi\},\\
\eta_f&=f-f_*=\epsilon_f,\\
\eta_M&=\mathsf M-M_*=b\epsilon_B+c\epsilon_C+R\eta_n.
\end{aligned}
\tag{28}
$$
这些是同一实际物理量的恢复，不先固定 D 或 F。
pi_* 只反由(26)及 Z、R、q 已支付的乘积。

## 7. 两条真实 simple mean 的共同一次余式

记
$$
\mathsf E_B^0=
\frac{E_B-\kappa w(w-2\nu)}{m^2},\qquad
\mathsf E_C^0=
\frac{E_C-\kappa r_{\rm raw}(r_{\rm raw}-2\nu)}{m^2}.
$$
原完整 D 给
$$
\begin{aligned}
\mathsf E_B^0={}&-2\mathsf B^2+\{2(U-1)+4f\}\mathsf B
+2U\mathsf M-4Uf+aU(2-U)\\
&+cl(l-2U+2-2\mathsf C),
\end{aligned}
\tag{29}
$$
EC 是真实 U/W、b/c、B/C 交换，所有其它变量随同。

令
$$
\begin{aligned}
p_2&=-2H^2+2H-a,\\
p_1&=-4HR+2R+(4f-2)H+2\mathsf M-4f+2a,\\
p_0&=-2R^2+(4f-2)R,\\
A_1&=n\sigma-2q,\qquad A_0=2-6Z/R,\\
t_1&=2H-2,\qquad t_0=l+2-2R-2H\sigma .
\end{aligned}
\tag{30}
$$
这里 p0,p1,p2 只是本节 mean 多项式的三个系数，不是原 P 系数。

原恒等式 c Delta_*=nU-q 与 n pi=6Z/R 给
$$
\boxed{
cl=\frac R2(A_1U+A_0)+c\varepsilon_l-R\mathfrak v,}
$$
$$
\boxed{
bl=\frac R2(A_1W+A_0)+b\varepsilon_l-R\mathfrak v.}
\tag{31}
$$
其中 -R mathfrakv 来自
q sigma-2n pi=2-6Z/R-2mathfrakv，不能删掉。

定义两个仍含实际 f,M,n,l,sigma,pi 的完整系数
$$
\begin{aligned}
\Phi_{\rm act}
&=p_1+p_2\sigma+
 \frac R2\{A_1(t_0+t_1\sigma)+A_0t_1\},\\
\Psi_{\rm act}
&=p_0-p_2\pi+
 \frac R2\{A_0t_0-A_1t_1\pi\}.
\end{aligned}
\tag{32}
$$
利用 U²=sigma U-pi、W²=sigma W-pi（这是实际 U、W 的字面关系），
得到
$$
\boxed{
\mathsf E_B^0=U\Phi_{\rm act}+\Psi_{\rm act}+\rho_B,\qquad
\mathsf E_C^0=W\Phi_{\rm act}+\Psi_{\rm act}+\rho_C,}
\tag{33}
$$
其中全部误差明确为
$$
\begin{aligned}
\rho_B={}&\{-2(\mathsf B+\mathsf B^\sharp)+2(U-1)+4f\}\epsilon_B
 -2cl\epsilon_C+(c\varepsilon_l-R\mathfrak v)(t_0+t_1U),\\
\rho_C={}&\{-2(\mathsf C+\mathsf C^\sharp)+2(W-1)+4f\}\epsilon_C
 -2bl\epsilon_B+(b\varepsilon_l-R\mathfrak v)(t_0+t_1W).
\end{aligned}
\tag{34}
$$
因此其普通正向来源为
$$
\boxed{
\Phi_{\rm act}
=\frac{\mathsf E_B^0-\mathsf E_C^0-\rho_B+\rho_C}{\Delta_*},\qquad
\Psi_{\rm act}
=\frac{U(\mathsf E_C^0-\rho_C)-W(\mathsf E_B^0-\rho_B)}{\Delta_*}.}
\tag{35}
$$
(33)同时给反向。
没有反 a、某个 EB 头、V 或 Xi。

### 7.1 固定有限差商约定

为明确后文大有理式的每项误差，固定以下代数操作。
对于多项式 F(x1,...,xk)，按 x1,...,xk 的顺序逐个替换成星值：
$$
F(\mathbf x)-F(\mathbf x_*)
=\sum_{i=1}^k(x_i-x_{i,*})\,\partial_i^\Delta F(\mathbf x,\mathbf x_*).
\tag{36}
$$
若一个单项式含 xi^j，则该项的差商固定为
sum_{r=0}^{j-1} xi^(j-1-r) xi,*^r，乘其余已指定的因子。
这定义的是有限多项式，不是反 xi-xi,*。

(32)把 a 写为1-n后，是变量
$$
(f,\mathsf M,n,l,\sigma,\pi)
\tag{37}
$$
的明确多项式，系数只含 QQ[Z,R,R^-1]。
按(37)顺序使用(28)和(36)，定义
$$
\begin{aligned}
\mathcal E_\Phi&=\Phi_{\rm act}-\Phi(Z,R),\\
\mathcal E_\Psi&=\Psi_{\rm act}-\Psi(Z,R),
\end{aligned}
$$
其中 Phi(Z,R)、Psi(Z,R) 是(32)代入全部(27)的准确值。
因而
$$
\boxed{
\Phi(Z,R)=\Phi_{\rm act}-\mathcal E_\Phi,\qquad
\Psi(Z,R)=\Psi_{\rm act}-\mathcal E_\Psi\in\mathfrak V.}
\tag{38}
$$
所有差商的父误差恰是(28)六行；没有额外 source 标签或未经支付的新恢复逆。

对于有理式 N/D 的单变量替换，固定规则是
$$
\frac{N(x)}{D(x)}-\frac{N(x_*)}{D(x_*)}
=(x-x_*)\frac{\partial^\Delta_x[N(x)D(x_*)-N(x_*)D(x)]}
{D(x)D(x_*)}.
\tag{39}
$$
分子按(36)作有限差幂；式中没有保留 x-x_* 的倒数。
后文用到的 D、D* 都逐项属于已列支持单位。

## 8. 第一 weighted 因子 R-1 的整面普通排除

先在普通理想 mathfrakV+(R-1) 中工作，仍保全部厚度。
(27)在 R=1 的准确值为
$$
\pi_1=16Z/q^2,\quad \sigma_1=2+8Z/q,\quad
n_1=3q^2/8,\quad l_1=-2(9Z-1)/q,
$$
$$
f_1=(3Z-1)/2,\qquad H=(3Z-2)/2,\qquad
\mathsf B_1=HU+1,\quad\mathsf C_1=HW+1.
\tag{40}
$$
不用反 9Z-1。
将(40)代入完整(30)(32)，分别得到
$$
\boxed{
\Phi(Z,1)=\frac{4Z}{q}(3Z^2-2Z-2),\qquad
\Psi(Z,1)=-\frac{8Z}{q^2}(6Z^2-5Z-2).}
\tag{41}
$$
例如第一式的未收项为
$$
\Phi(Z,1)=-45Z^2+29Z+
 \frac{Z(-33Z^2+66Z-37)}q;
$$
第二式公分母 q² 后为 -48Z³+40Z²+16Z。
这些式保留同一真实 EB/EC 的来源，不用给定两新自由多项式替代它们。

令
$$
A=3Z^2-2Z-2,\qquad B=6Z^2-5Z-2.
$$
有短普通恒等式
$$
B-2A=2-Z,\qquad
\boxed{6=A+(B-2A)(3Z+4).}
\tag{42}
$$
Z、q 已付，(38)(39)又明确返回 Phi(Z,1)、Psi(Z,1)：
它们与 Phi(Z,R)、Psi(Z,R) 的差分别是 R-1 乘固定有理差商。
因此(41)(42)得到
$$
\boxed{1=A_{\mathfrak V}+e_1(R-1),\qquad A_{\mathfrak V}\in\mathfrak V.}
\tag{43}
$$
该结果只有普通理想意义，不删除任何 R-1 的幂零费用。
本节可以支付 R-1 在 mathfrakV 上的逆；最后接合时直接使用(43)即可。

## 9. 第二 weighted 因子的实际一参数恢复

在 mathfrakV+(mathcalL) 中，mathcalL=(Z+2)R+4(1-Z)。
定义
$$
d=R-4,\qquad g=R+3.
$$
这是本节的新缩写，与上一份共同面稿的同名字母无关。
因为
$$
\mathcal L=3R-dq=dZ+2(R+2),
$$
有两个准确普通逆来源
$$
\boxed{
1-d\frac{q}{3R}=\frac{\mathcal L}{3R},\qquad
1-(R+2)\frac{-2}{dZ}=\frac{\mathcal L}{dZ}.}
\tag{44}
$$
g 已由(26)支付；不反其它参数头。

令
$$
q_R=3R/d,\qquad Z_R=-2(R+2)/d .
$$
则
$$
q-q_R=-\mathcal L/d,\qquad Z-Z_R=\mathcal L/d.
\tag{45}
$$
(27)的全一参数实际值为
$$
\begin{gathered}
f_R=(3R+2)/2,\qquad H_R=-2(2R+1)/d,\\
\sigma_R=\frac{2(R^2-10R-12)}{3R^2},\qquad
\pi_R=-\frac{8(R+2)gd}{9R^3},\qquad
n_R=\frac{27R^2}{2gd^2}.
\end{gathered}
\tag{46}
$$
置
$$
J_4=3R^4-4R^3-12R^2+16R+48,
\qquad l_R=2J_4/(3R^3).
\tag{47}
$$
这里 J4 是明确整数多项式；不反它。
(47)就是 R(sigma_R²-4pi_R)/2，保其零头与全部原定义差。

从(38)到(46)的费用由(39)以 Z 的有限差商给出，父项仅(45)。
所有分母由 R、d、g、R+2 与旧单位组成；q_R=3R/d 已是这些单位的乘积。
所以这是一条全部实际支持的普通恢复，而不是选取某个代数根。

## 10. 第二因子的两条完整 mean 多项式

为显示(32)在(46)的实际收项，定义整数多项式
$$
\begin{aligned}
U_2&=R^2-10R-12,&V_2&=R^2+2R+12,\\
T_3&=-3R^3+8R^2+40R+48,&
A_3&=2R^3-5R^2+6R+36,\\
P_3^\flat&=-82R^3-211R^2+8R-48,&
P_4^\flat&=-12R^4+17R^3+35R^2-64R-48.
\end{aligned}
\tag{48}
$$
这些带上标 flat 的多项式不是原 P3/P4 源。

(30)的各块在(46)的值为
$$
\begin{gathered}
p_2=P_3^\flat/(2gd^2),\qquad
p_1=P_4^\flat/(gd^2),\qquad p_0=2R(2R+1),\\
A_1=-3A_3/(gd^2),\qquad A_0=2V_2/(Rd),\\
t_1=-2(5R-2)/d,\qquad
t_0+t_1\sigma_R=2T_3/(3R^3).
\end{gathered}
\tag{49}
$$
因此斜率的公分母分子是
$$
\begin{aligned}
3R^2gd^2\,\Phi(Z_R,R)
={}&3R^2P_4^\flat+P_3^\flat U_2
 -3A_3T_3-6R^2gV_2(5R-2)\\
={}&-48R^6-262R^5+168R^4+2538R^3
 +1828R^2-4800R-4608.
\end{aligned}
$$
定义
$$
Q_4=24R^4+11R^3-283R^2+80R+384.
$$
上式准确等于 -2(R+2)gQ4，故
$$
\boxed{\Phi(Z_R,R)=-\frac{2(R+2)}{3R^2d^2}Q_4(R).}
\tag{50}
$$

常数项定义为以下五项完整结构：
$$
\boxed{
\begin{aligned}
N_7(R)={}&18R^4d^2(2R+1)+4(R+2)dP_3^\flat+6dV_2T_3\\
&+12RV_2(5R-2)U_2+24RA_3(5R-2)(R+2).
\end{aligned}}
\tag{51}
$$
从(32)的 p0-p2 pi+(R/2)(A0t0-A1t1pi) 逐项代入(46)(49)，得到
$$
\boxed{\Psi(Z_R,R)=\frac{N_7(R)}{9R^3d^2}.}
\tag{52}
$$
N7 不是为短除另选的自由式，而是同一个真实 EC/EB 的常数余项。
(51)的首项给 degree7、最高系数36，其余四项次数至多6。

由(38)(39)(45)，Phi(Z_R,R)、Psi(Z_R,R)
均有完整 mathfrakV+(mathcalL) 原来源。
R+2 在(44)已付款，因此(50)与(52)普通返回
$$
Q_4,\ N_7\in\mathfrak V+(\mathcal L).
\tag{53}
$$

## 11. 固定模5全短除与十一列伴随

在 F5 中，Q4 的首一化是
$$
f_4=R^4+4R^3+3R^2+1.
$$
其幂短除只用
$$
\begin{aligned}
R^4&=R^3+2R^2+4,\\
R^5&=3R^3+2R^2+4R+4,\\
R^6&=4R+2,\qquad R^7=4R^2+2R.
\end{aligned}
\tag{54}
$$
(51)五个结构项模 f4 的余式分别为
$$
\begin{array}{c|l}
1&4R^3+4R^2\\
2&2R^3+4R^2+R+2\\
3&3R^3+2R^2+R+4\\
4&2R^2+2\\
5&2R^3+3 .
\end{array}
$$
所以
$$
N_7\bmod f_4=G_3:=R^3+2R^2+2R+1.
$$
余下两条完整普通短除是
$$
\boxed{
f_4=(R+2)G_3+2(R^2+2),\qquad
G_3=(R+2)(R^2+2)+2.}
\tag{55}
$$
故 Q4 与 N7 模5互素，两个原最高系数24与36都没有降次。

固定全部十一列
$$
Q_4,RQ_4,\ldots,R^6Q_4,\quad
N_7,RN_7,R^2N_7,R^3N_7
$$
在 1,R,...,R10 系数基中组成整数方阵 S11。
由(54)(55)，
$$
d_{11}:=\det S_{11}\in\mathbf Z\setminus\{0\}.
$$
按这些固定列的顺序取 adj(S11)e0，
前七项组成 A6，后四项组成 B3，便得到字面式
$$
A_6Q_4+B_3N_7=d_{11}.
\tag{56}
$$
矩阵只作有限定义，没有构建、执行或试跑。
只除非零 QQ 常数 d11，配(38)(39)(44)(45)(50)(52)，给出
$$
\boxed{1=B_{\mathfrak V}+e_{\mathcal L}\mathcal L,\qquad
 B_{\mathfrak V}\in\mathfrak V.}
\tag{57}
$$
该完整返回保 mathcalL 的一次误差，不从它的约化点集推出成员。

## 12. 两因子的字面接合与原 V 普通逆

第8节和第11节分别给
$$
1=A_{\mathfrak V}+e_1(R-1),\qquad
1=B_{\mathfrak V}+e_{\mathcal L}\mathcal L.
$$
第5节已给 mathfrakw=(R-1)mathcalL 的实际原来源。
所以无需假设两因子互素或逐点选择分支，就有
$$
\boxed{
1=A_{\mathfrak V}+(1-A_{\mathfrak V})B_{\mathfrak V}
       +e_1e_{\mathcal L}\mathfrak w\in\mathfrak V.}
\tag{58}
$$
这是整个 ordinary 商的乘法恒等式，保留全部幂零厚度。

所有反演的顺序如下：

1. 原 kappa,b,c,u,v,u-v 及4224的 m,p,z；
2. 4243的 ell，和(6)中仅由这些量组成的 U,W,Delta_*,pi,Z,l；
3. (10)(11)的 n，进而 mathcalK 和 R；
4. 先无 q 逆地证明(18)(20)–(23)，再由(24)(25)付款 q；
5. (26)付款 R+3，才形成(27)两参数恢复；
6. 第二因子内才使用(44)的 d=R-4、R+2；
7. (56)仅除非零 QQ 常数。

没有反 Xi、a、V、R-1、mathcalL 或任何旧冻结输入的未知头来证明(58)。

若某个普通单位只有实际见证
1-we=epsilon_w，则每次反演用其原见证替换，并用
$$
1-(we)^k=\epsilon_w\sum_{j=0}^{k-1}(we)^j
\tag{59}
$$
回返分母正幂的全部费用。
依照上述顺序逆序消去新见证，再回代已刊旧单位的实际父证书。
正文的(5)、(7)–(23)、(28)、(34)–(39)给出所有有限差节点；
(56)和(58)给出固定终端乘子。

因而最终在原环确有
$$
\boxed{
1=\sum_i A_i I_i+A_{\mathcal D}\mathcal D+e_VV.}
\tag{60}
$$
这里 I_i 是原物理源与定义误差，eV 是上述有限 ordinary DAG 给定的实际系数。
由(60)，V 只在整个 J 上得到普通逆。
没有称整个 J、一般311或其它 degree 图为空。

本证明没有改变实际 B/C 两点、选择复嵌入或倒位置单头；
所有 simple 无穷远、物理尺度、固定 K、原高 P/N 和其它 mean 保留。
正文 fixed Sylvester/adj 只作定义与手工非零证明，
不涉及任何旧 FIRST 重播或新数学执行。
