# R150：311两条非零不等基边的三minor普通覆盖、六低源恢复与九条真实一次D余式

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：纯手推新原输入；本文没有执行数学程序、导入、AST、预试或FIRST。本文不判断这个原图为空。

## 1. 原范围、已有来源和定向去重

始终取本题原全单位、rank $H_5$、支撑 $3A+B+C$ 的同一坐标环及固定 $K$。原Frobenius代数为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1.
\tag{1}
$$
初始 $\kappa,b,c$ 为单位，$a$ 可以为零。三个位置、真实三jet、两个不同simple列、所有更高原系数和essential条件仍属于原系统。

本文使用两项已刊来源：

- [原十五来源、完整D及首一六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
- [整个单基边零面的C40全域ordinary排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-one-base-edge-zero-C40-all-fields-original-multiplicities-ordinary-exclusion.md)，blob **cadcf741678f3892c24068e3ea01a919e959e3b8**。其真实 $B/C$ 交换已使一般311中的 $u,v$ 分别成为原普通单位。

以下另取条件开图
$$
\Delta=u-v\quad\text{可逆}.
\tag{2}
$$
这里 $\Delta$ 不是已经在一般原图支付的新单位；$\Delta=0$ 是另一等边图。本篇不借等边图的 $m,p,F,\ell$ 或odd头付款，也不借旧 $u=v=0$ 图的任何条件单位。

去重范围为上述两篇全文、当前open的unit311段（读取blob **e93919c417cac70a0c465978d256c1595bdba156**），以及限定本仓库的检索 “three-plus-one-plus-one unequal base edges”、 “three-plus-one-plus-one 不等”、 “unit311 general original odd”。已有原三odd线性行和旧首一六维环境不作为本文新结论。本文新增的是不等图的两个even恢复、三minor整理想证书、全部odd的普通一参数恢复、九个实际一次D余式及精确交理想。

下文所有普通理想等式先在(2)的局部化中成立。清一个有限 $\Delta$ 幂可回原未局部化环；本篇不把这个正乘当作整个等边面的排除。

## 2. 同一实际五行、D、trace及十五标签

真实五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),\\
T_B&=(u+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
对 $X=(X_0,X_1,X_2;Y_B;Y_C)$，
$$
\mathsf DX=aX_0T_0+
\kappa(X_0T_2+X_1T_1+X_2T_0)+bY_BT_B+cY_CT_C.
\tag{4}
$$
令
$$
\boldsymbol d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),
\quad F=\tau\boldsymbol d/2.
$$
于是
$$
\begin{gathered}
m=\kappa p+bu+cv,\quad \nu=\kappa q+bw+cr,\\
B=au+\kappa h+c\ell,\quad C=av+\kappa j+b\ell,\\
d_2=ap+\kappa s+bh+cj,\quad
2F=am+\kappa d_2+bB+cC.
\end{gathered}
\tag{5}
$$
这里 $B,C$ 是两simple处的mean值，不是位置本身。

原三次、二次及mean为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F1)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
\tag{6}
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((\boldsymbol d-F1)XY)
-\tau X\,\tau(\boldsymbol dY)-\tau Y\,\tau(\boldsymbol dX)\\
&+2F\tau X\,\tau Y+\frac12\tau(X\mathsf DY),
\end{aligned}
$$
$$
\boldsymbol e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\quad
\boldsymbol E=\boldsymbol e-2\mathsf D\boldsymbol d-2\boldsymbol d^2+4F\boldsymbol d.
\tag{7}
$$
十五标签固定为
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{8}
$$
其中
$$
N_1=B_N(T_0,T_1),\qquad
N_2=B_N(T_0,T_2)+N(T_1).
\tag{9}
$$
本文后面保留(9)的两项。

定义纯even量
$$
z=m-bu-cv,\quad S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3,
\quad V=m^2-S_2/2.
\tag{10}
$$
从(5)回原坐标仅用 $\kappa$：
$$
\begin{gathered}
p=z/\kappa,\quad q=(\nu-bw-cr)/\kappa,\\
h=(B-au-c\ell)/\kappa,\quad j=(C-av-b\ell)/\kappa,\\
d_2=(2F-am-bB-cC)/\kappa,\quad
s=(d_2-ap-bh-cj)/\kappa.
\end{gathered}
\tag{11}
$$
这是已刊完整坐标运输，所有D及trace随动均包含在(4)–(7)内。

## 3. 两个even原源的无新头恢复

已刊原式为
$$
P_0=m^3-\frac32S_2m+\frac12S_3,
$$
$$
E_0=S_2-2zm-2buB-2cvC-2m^2+4Fm,
$$
$$
N_0=\frac12bu(u-2m)B+\frac12cv(v-2m)C+(F-z)V+\frac12bcuv\ell.
\tag{12}
$$
置
$$
X_*=(2F-z)m-V,\qquad
Y_*=2mX_*-2(F-z)V-bcuv\ell.
\tag{13}
$$
只用本图旧单位定义
$$
\boxed{
\bar B=\frac{Y_*-vX_*}{bu\Delta},
\qquad
\bar C=\frac{uX_*-Y_*}{cv\Delta}.}
\tag{14}
$$
实际误差 $\varepsilon_B=B-\bar B,\ \varepsilon_C=C-\bar C$ 满足
$$
\boxed{
bu\Delta\,\varepsilon_B=2N_0+(v/2-m)E_0,\quad
cv\Delta\,\varepsilon_C=-2N_0+(m-u/2)E_0.}
\tag{15}
$$
反向是
$$
E_0=-2bu\varepsilon_B-2cv\varepsilon_C,
$$
$$
N_0=\frac12bu(u-2m)\varepsilon_B+\frac12cv(v-2m)\varepsilon_C.
\tag{16}
$$
因此 $(E_0,N_0)=(\varepsilon_B,\varepsilon_C)$ 是普通理想等式。此步不使用 $P_0$，不反 $m,V,z,F$ 或 $\ell$。

## 4. 一个真实moment单位和三minor整覆盖

令
$$
H=2mz-V,\quad K_0=3V-2m^2,\quad
W=bcuv\Delta^2,\quad W_0=K_0H-V^2.
\tag{17}
$$
两simple矩的字面恒等式
$$
(bu+cv)S_3-S_2^2=bcuv(u-v)^2
$$
和(12)给
$$
\boxed{W=W_0+2(m-z)P_0.}
\tag{18}
$$
所以 $W$ 是本图的已付单位；$W_0$ 在 $P_0$ 原商中也有普通逆。后文直接只除 $W^3$，保留(18)的全部误差。

记
$$
A_0=2F+2z-3m,\qquad
\mathsf M=
\begin{pmatrix}
2V&0\\
A_0&H\\
2zm&2zV
\end{pmatrix}.
\tag{19}
$$
三个按行序的二阶minor为
$$
d_{12}=2VH,\quad d_{13}=4zV^2,\quad
d_{23}=2z(A_0V-mH).
\tag{20}
$$
由 $H=2mz-V$，有完整普通身份
$$
V^3=\frac{m d_{13}-Vd_{12}}2,\qquad
H^3=(zA_0-H/2)d_{12}-H d_{23}.
\tag{21}
$$
再定义
$$
\begin{aligned}
C_{12}={}&K_0^3(zA_0-H/2)
-\frac32K_0^2VH+\frac32K_0V^3+\frac12V^4,\\
C_{13}={}&-mV^3/2,\qquad C_{23}=-K_0^3H.
\end{aligned}
\tag{22}
$$
对 $(K_0H-V^2)^3$ 展开并用(21)，得到
$$
\boxed{W_0^3=C_{12}d_{12}+C_{13}d_{13}+C_{23}d_{23}.}
\tag{23}
$$
因此
$$
\boxed{
W^3=\sum C_{ij}d_{ij}
+2(m-z)(W^2+WW_0+W_0^2)P_0.}
\tag{24}
$$
这是三minor共同理想的完整ordinary付款，不是三个单头各自可逆；包括 $V=0,z=0,H=0$ 的全部允许厚度。

置
$$
t_{ij}=C_{ij}/W^3,\quad s_0=W_0^3/W^3,\quad
\Gamma_0=\frac{2(m-z)(W^2+WW_0+W_0^2)}{W^3}.
\tag{25}
$$
于是 $1-s_0=\Gamma_0P_0$。令 $S_{ij}$ 选取第 $i,j$ 两行，
$$
\mathsf T=\sum_{i<j}t_{ij}\operatorname{adj}(\mathsf M_{ij})S_{ij},
\qquad
n^t=(d_{23},-d_{13},d_{12}),\quad
\rho=(t_{23},-t_{13},t_{12})^t.
\tag{26}
$$
全部矩阵元素均为本图纯even有理式，只除 $W^3$。二阶伴随/Laplace给
$$
\boxed{
\mathsf T\mathsf M=s_0I_2,\quad
\mathsf M\mathsf T=s_0I_3-\rho n^t,\quad n^t\mathsf M=0.}
\tag{27}
$$
例如 $\mathsf T$ 的两行明确为
$$
\begin{pmatrix}
t_{12}H+2zVt_{13}&2zVt_{23}&-Ht_{23}\\
-A_0t_{12}-2zmt_{13}&2Vt_{12}-2zmt_{23}&2Vt_{13}+A_0t_{23}
\end{pmatrix}.
\tag{28}
$$

## 5. 三个真实odd原式及六低源的双向返回

为避免把等边的旧符号/单位搬入，本文新交差明确为
$$
k=w/u,\qquad \delta_\times=r-vk,\qquad \eta_\times=\nu-mk.
\tag{29}
$$
这只是可逆线性换元，$r=\delta_\times+vk,\ w=uk,\ \nu=\eta_\times+mk$，不反 $\delta_\times$。

原三odd行是
$$
\frac23P_1=2V\nu+bu(u-2m)w+cv(v-2m)r,
$$
$$
\frac12E_1=A_0\nu+b(u-B+m)w+c(v-C+m)r,
$$
$$
\begin{aligned}
N_1-\nu E_0/2={}&2zm\nu
+bw\{(u-m)B-(F+z/2)u+V\}\\
&+cr\{(v-m)C-(F+z/2)v+V\}
+\frac12bc\ell(vw+ur).
\end{aligned}
\tag{30}
$$
定义纯even列
$$
d=
\begin{pmatrix}
cv(v-2m)\\
c(v-\bar C+m)\\
c\{(v-m)\bar C-(F+z/2)v+V\}+bc\ell u/2
\end{pmatrix}.
\tag{31}
$$
下列三项全部是实际原来源的普通组合：
$$
\begin{aligned}
q_P&=\frac23P_1-2kP_0,\\
q_E&=\frac12E_1-\frac{kE_0}{2}+c\delta_\times\varepsilon_C,\\
q_N&=N_1-2kN_0-\frac{\eta_\times E_0}{2}
-c(v-m)\delta_\times\varepsilon_C.
\end{aligned}
\tag{32}
$$
把(29)代入(30)，保(15)的全部费用，恰有
$$
\boxed{q=\mathsf M
\begin{pmatrix}\eta_\times\\k\end{pmatrix}
+d\delta_\times.}
\tag{33}
$$
特别 $q_N$ 中是 $\eta_\times E_0/2$；原 $\nu E_0/2$ 与radial项相抵后不能漏这一项。

设
$$
\begin{pmatrix}\alpha\\\beta\end{pmatrix}=-\mathsf Td,
\qquad
\Psi=n^td=d_{23}d_1-d_{13}d_2+d_{12}d_3,
$$
$$
R_\eta=\eta_\times-\alpha\delta_\times,\qquad
R_k=k-\beta\delta_\times.
\tag{34}
$$
这里 $d_1,d_2,d_3$ 只指(31)的三个元素，与mean的 $d_2$ 坐标区别；$\alpha,\beta$ 是已定义的纯even系数，不是新独立变量。

式(27)直接给双向ordinary身份
$$
\boxed{
\begin{pmatrix}R_\eta\\R_k\end{pmatrix}
=\mathsf Tq+\Gamma_0P_0
\begin{pmatrix}\eta_\times\\k\end{pmatrix},\qquad
\delta_\times\Psi=n^tq,}
\tag{35}
$$
$$
\boxed{
q=\mathsf M
\begin{pmatrix}R_\eta\\R_k\end{pmatrix}
+\{\Gamma_0P_0d+\rho\Psi\}\delta_\times.}
\tag{36}
$$
结合(15)–(16)、(32)，得到完整六低源理想等式
$$
\boxed{
(P_0,E_0,N_0,P_1,E_1,N_1)
=(P_0,\varepsilon_B,\varepsilon_C,R_\eta,R_k,\delta_\times\Psi).}
\tag{37}
$$
所有未付单头及 $\delta_\times=0$ 都保在此等式内。三minor只共同付款；没有从三个线性方程的数量推出三个odd坐标全零。

## 6. 同一真实五行的恢复模型与κ权

在前五恢复差商中定义
$$
w_0=u\beta,\quad r_0=1+v\beta,\quad n_0=\alpha+m\beta,
\quad q_0=n_0-bw_0-cr_0=\alpha+z\beta-c.
\tag{38}
$$
这些是系数定义，绝非对 $\delta_\times$ 的除法。真实odd值为
$$
w=w_0\delta_\times,\quad r=r_0\delta_\times,\quad
\nu=n_0\delta_\times,\quad q=q_0\delta_\times/\kappa.
\tag{39}
$$
再设
$$
\begin{gathered}
H_B=\bar B-au-c\ell,\qquad H_C=\bar C-av-b\ell,\\
M_2=2F-am-b\bar B-c\bar C,\qquad
S_A=M_2-az-bH_B-cH_C,\\
\mathcal D=\kappa\delta_\times^2.
\end{gathered}
\tag{40}
$$
实际五行成为
$$
\begin{aligned}
\widehat T_0&=(z\epsilon^2/\kappa;u;v),\\
\widehat T_1&=(-2z\epsilon/\kappa+q_0\delta_\times\epsilon^2/\kappa;
 w_0\delta_\times;r_0\delta_\times),\\
\widehat T_2&=(z/\kappa+q_0\delta_\times\epsilon/\kappa+
 S_A\epsilon^2/\kappa^2;H_B/\kappa;H_C/\kappa),\\
\widehat T_B&=(u+w_0\delta_\times\epsilon+H_B\epsilon^2/\kappa;0;\ell),\\
\widehat T_C&=(v+r_0\delta_\times\epsilon+H_C\epsilon^2/\kappa;\ell;0).
\end{aligned}
\tag{41}
$$
用(4)原样形成 $\widehat{\mathsf D}$，逐项有
$$
\widehat{\boldsymbol d}=(m+n_0\delta_\times\epsilon+
M_2\epsilon^2/\kappa;\bar B;\bar C),\qquad
\widehat F=F.
\tag{42}
$$
故这里保留的是同一个Frobenius权 $\kappa$；未把它裸设为1，未选 $\delta_\times$ 平方根，也未自由选择另一条物理曲线。

## 7. 九个原余源的全部一次D系数

剩余九源按
$$
[P_2,P_B,P_C,N_2,N_B,N_C,E_2,E_B,E_C]
\tag{43}
$$
保留。下列式均由(6)–(7)对(41)的实际有限乘法得到，不把一般自由Gram条件代替原来源。

先定义
$$
\begin{gathered}
X_1=bu w_0+cv r_0,\quad W_2=bw_0^2+cr_0^2,\\
J_1=b\bar B w_0+c\bar C r_0,\quad
J_2=b\bar B w_0^2+c\bar C r_0^2,\\
Z_0=mz+bu\bar B+cv\bar C,\\
Z_2=m(az+S_A)+zM_2+b\bar B H_B+c\bar C H_C,\\
K_{02}=S_2(az+S_A)+z^3+2z(buH_B+cvH_C)
+bc\ell(vH_B+uH_C).
\end{gathered}
\tag{44}
$$
每一源准确写成
$$
\boxed{\kappa^{e_i}\widehat O_i=A_i+\mathcal D B_i,}
\quad
e_i=1\text{ 对 }P_2,N_2,E_2,\quad e_i=0\text{ 对另六项}.
\tag{45}
$$

### 7.1 二阶三次原式

$$
\begin{aligned}
A_{P2}={}&3VM_2+\frac32bu(u-2m)H_B
+\frac32cv(v-2m)H_C-9mz^2,\\
B_{P2}={}&\frac32\{b(u-m)w_0^2+c(v-m)r_0^2\}
-3n_0X_1+3mn_0^2.
\end{aligned}
\tag{46}
$$
其中 $-9mz^2$ 同时包含 $T_0T_2$ 与 $T_1^2$ 的真实曲率贡献。

### 7.2 两simple三次、mean与二次原值

在B侧定义
$$
\begin{gathered}
T_{B2}=au^2+2uH_B+c\ell^2,\qquad
T_{B3}=au^3+3u^2H_B+c\ell^3,\\
L_{B1}=amu+mH_B+uM_2+c\bar C\ell,\\
L_{B2}=amu^2+2muH_B+M_2u^2+c\bar C\ell^2,\\
K_B=u^2(S_A+2az)+2uzH_B
+2c\ell(auv+uH_C+vH_B).
\end{gathered}
\tag{47}
$$
于是
$$
\begin{aligned}
A_{PB}&=T_{B3}/2-3\bar B T_{B2}/2+\bar B^3,
&
B_{PB}&=3(u-\bar B)w_0^2/2,\\
A_{EB}&=T_{B2}-2L_{B1}-2\bar B^2+4F\bar B,
&
B_{EB}&=w_0^2-2n_0w_0,
\end{aligned}
\tag{48}
$$
$$
\begin{aligned}
A_{NB}&=(L_{B2}-FT_{B2})/2-\bar B L_{B1}
+F\bar B^2+K_B/4,\\
B_{NB}&=(m-F-z)w_0^2/2
+(u-\bar B)n_0w_0+(u q_0w_0+c\ell w_0r_0)/2.
\end{aligned}
\tag{49}
$$
完整C侧由下列明确同时交换得到：
$$
(b,u,\bar B,H_B,w_0)\longleftrightarrow
(c,v,\bar C,H_C,r_0),
\tag{50}
$$
而 $a,m,z,F,M_2,S_A,n_0,q_0,\ell$ 保持。这给 $A_{PC},B_{PC},A_{EC},B_{EC},A_{NC},B_{NC}$；此处只是(41)两simple乘法的字面重标，不移动条件单位。

特别真实D交项满足
$$
\tau(\widehat T_B\widehat{\mathsf D}\widehat T_B)
=K_B+2\mathcal D(u w_0q_0-z w_0^2+c\ell w_0r_0),
\tag{51}
$$
故(49)保了所有simple交边费用。

### 7.3 完整N2的两项分别保留

定义
$$
\begin{aligned}
A_{02}={}&(m-F)z^2
+b(\bar B-F)uH_B+c(\bar C-F)vH_C\\
&-mZ_2-M_2Z_0+2FmM_2+K_{02}/2.
\end{aligned}
\tag{52}
$$
直接从完整polar得
$$
\kappa B_N(\widehat T_0,\widehat T_2)
=A_{02}+\mathcal D(-mn_0q_0+q_0X_1/2).
\tag{53}
$$
另外
$$
\begin{aligned}
\kappa N(\widehat T_1)
={}&2(m-F-z)z^2\\
&+\mathcal D\big[
J_2/2-(F/2+z)W_2
-n_0(mq_0-2zn_0+J_1)+Fn_0^2\\
&\hspace{34mm}+q_0X_1/2+bc\ell w_0r_0/2\big].
\end{aligned}
\tag{54}
$$
所以(45)中的完整系数为
$$
\boxed{
\begin{aligned}
A_{N2}&=A_{02}+2(m-F-z)z^2,\\
B_{N2}&=J_2/2-(F/2+z)W_2-2mn_0q_0
+(F+2z)n_0^2-n_0J_1\\
&\hspace{13mm}+q_0X_1+bc\ell w_0r_0/2.
\end{aligned}}
\tag{55}
$$
这里两处 $q_0X_1/2$ 分别来自(53)、(54)，均保留。

### 7.4 完整E2与加权mean核对

$$
\boxed{
\begin{aligned}
A_{E2}&=6z^2+2buH_B+2cvH_C-2Z_2-4mM_2+4FM_2,\\
B_{E2}&=W_2-2n_0q_0-2n_0^2.
\end{aligned}}
\tag{56}
$$
原加权mean恒等式仍准确给
$$
8\widehat q_F=\kappa\widehat E_2+b\widehat E_B+c\widehat E_C
\tag{57}
$$
（已恢复 $\widehat E_0=0$），其 $\mathcal D$ 系数为
$$
B_{E2}+bB_{EB}+cB_{EC}=2W_2-4n_0^2.
\tag{58}
$$
这也正是原 $\kappa(bw^2+cr^2)/4-\kappa\nu^2/2$ 的加权trace费用。没有只取D矩阵的一部分。

式(45)中的各 $A_i,B_i$ 都只依赖
$$
b,c,u,v,m,F,\ell
$$
及本图已付 $b,c,u,v,\Delta,W$ 的逆。$p,m,V,F,\ell$ 和任一 $B_i$ 都未付款。旧e75的首一F二次使用的基环包含独立 $B,C$；这里已按(14)消去它们，所以不把那个不同基环上的自由六维结论直接迁入本模型。

## 8. 自由二次、准确交理想及全部零厚度

令
$$
\mathscr B=\mathbb Q[b^{\pm1},c^{\pm1},u^{\pm1},v^{\pm1},
(u-v)^{-1},m,F,\ell]/(P_0),
$$
$$
\mathscr C=\mathscr B[\kappa^{\pm1},\mathcal D],
\qquad
\mathscr E=\mathscr C[\delta_\times]/
(\delta_\times^2-\mathcal D/\kappa).
\tag{59}
$$
这是 $\mathscr C$ 上以 $1,\delta_\times$ 为基的忠实自由二次代数，不要求 $\mathcal D$ 或 $\delta_\times$ 为单位，也不要求任何环约化。

设 $J_{\rm ev}$ 由(43)全部九个 $A_i+\mathcal D B_i$ 生成。恢复后的十五源完整保为
$$
\boxed{J_{15}=J_{\rm ev}\mathscr E+(\delta_\times\Psi).}
\tag{60}
$$
由唯一 $1,\delta_\times$ 坐标，准确有
$$
\boxed{J_{15}\cap\mathscr C=(J_{\rm ev},\mathcal D\Psi).}
\tag{61}
$$
证明完全ordinary：任一原组合的常数坐标是九个even的组合加 $(\mathcal D/\kappa)\Psi$ 的组合；反向由
$$
\mathcal D\Psi=\kappa\delta_\times(\delta_\times\Psi)
\tag{62}
$$
及 $\kappa$ 的原逆给出。没有反 $\Psi$、$\delta_\times$ 或 $\mathcal D$。

(61)是基环交理想，不意味着可在整个自由扩张里删去(60)的odd生成元。$\mathcal D=0$ 的拉回是 $\delta_\times^2=0$，仍保 $\delta_\times$ 的二阶厚度；不能把它等同 $\delta_\times=0$ 的普通商。对更高原系数、真实固定K及位置等条件，继续将它们完整运输进(59)再加入；本文不声称九个低余式已经等于全部原理想。

## 9. 未取恢复商的全部有限费用

(15)–(16)、(32)、(35)–(36)已经给六低源的全部双向标签。为了把第7节或任意后继多项式证书回到原15源，按
$$
B\longmapsto\bar B,\quad C\longmapsto\bar C,\quad
\eta_\times\longmapsto\alpha\delta_\times,\quad
k\longmapsto\beta\delta_\times
\tag{63}
$$
作有限逐次替换。$\delta_\times,m,F,b,c,u,v,\ell,\kappa$ 在此顺序中固定。定义
$$
R^{(j-1)}-R^{(j)}
=(X_j-X_j^*)\,\partial^{\rm fin}_{X_j}R^{(j-1)}
\tag{64}
$$
时，有限差商用
$$
X^d-Y^d=(X-Y)\sum_{r=0}^{d-1}X^{d-1-r}Y^r,\qquad
AB-A_*B_*=(A-A_*)B+A_*(B-B_*)
\tag{65}
$$
逐节点定义。所有新增分母只含未替换的本图旧单位，故它们在(63)前后相同。若调用任一已刊原逆证书，也保
$$
U^{-1}-U_*^{-1}=-(U-U_*)/(UU_*)
\tag{66}
$$
及其实际两个操作数，不把逆的同态像当成无来源新符号。

对(4)–(7)同时作(63)，所以 $\mathsf D,\boldsymbol d,F$ 的实际依赖和两simple交项都随动。由(11)，$p,q,h,j,s,d_2$ 也依同一顺序返回。每个(45)的未恢复原值因此满足
$$
\kappa^{e_i}O_i-(A_i+\mathcal D B_i)
=\sum_{X\in\{B,C,\eta_\times,k\}}
(X-X^*)\,\partial_X^{\rm fin}(\kappa^{e_i}O_i),
\tag{67}
$$
其中右端是逐步差商而非把四变量同时独立微分。将(15)、(35)代入(67)，每项都回原六低源；$P_0$ 费用由(24)完整保留。

全部理想等式和二次交理想不依赖残域点、平方自由化、选根或删nil。本文仍保原 $\kappa$ 自由尺度与真实固定K位置相容；未宣一般311、整个不等图或普通ISP完成。这个新输入与旧uv0、单边C40、等边Ψ以及冻结3+2 Hermite尾均为不同原范围，本文没有触发任何数学调用。
