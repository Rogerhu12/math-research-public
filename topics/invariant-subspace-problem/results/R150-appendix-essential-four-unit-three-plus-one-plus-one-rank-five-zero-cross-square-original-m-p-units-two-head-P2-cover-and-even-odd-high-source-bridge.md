# R150：311整交差平方零层的原m/p付款、P2两头恢复及完整高PN偶奇桥

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-12-01（UTC）。  
状态：全篇纯手推；没有数学程序、import、AST、pilot或FIRST。本篇不判断整个交差平方零面为空。

## 1. 原范围、依赖和新增结论

令 $I$ 为原全单位、rank $H_5$、支撑 $3A+B+C$ 的完整 ordinary 理想。
它保留固定 $K$、真实三jet、两个真实simple点、全部最高十六系数、二阶十一系数、完整mean及原位置条件。
使用同一原Frobenius代数
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
\tag{1}
$$
$a$ 允许为零。原 $\kappa,b,c,u,v,\Delta=u-v$ 的普通逆已付：
$u,v$ 来自第4136项整个单基边零面排除及真实 $B/C$ 交换；
$\Delta$ 来自第4175项整个等基边面排除。
本篇不归一 $u$、$v$ 或 $\kappa$。

固定依赖如下。

- [原十五来源、D与trace](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
- [一般不等基边三minor覆盖与六低源双向恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-distinct-nonzero-base-edges-three-minor-cover-six-low-source-recovery-and-nine-affine-original-rows.md)，blob **1a017ad5a62b261bcbdd01492a5f1ed74cc11035**，以下称“六低源稿”。
- [全单基边零面C40排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-one-base-edge-zero-C40-all-fields-original-multiplicities-ordinary-exclusion.md)，blob **cadcf741678f3892c24068e3ea01a919e959e3b8**。
- [整个等边面与全局基边差付款](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-equal-base-edge-Psi-all-fields-original-multiplicities-ordinary-exclusion-and-global-base-difference-unit.md)，第4175项。
- [整个原p=q=0排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-curvature-and-first-cross-zero-actual-fifth-P-and-first-jet-dual-N-ordinary-exclusion.md)，blob **e981562c043021a4a5d8ca59545817f8aedf7b03**，第4188项。
- 第4205项整个 $m_{\rm raw}=0,\nu_{\rm raw}^2=0$ 排除，canonical blob **d18597051163b6ccac46a8f1b12420d97c91a225**；其(47)–(49)已返回原坐标与全部平方厚度。

本篇的新范围是
$$
\delta_\times=r-\frac vu w,\qquad
\mathcal D=\kappa\delta_\times^2,\qquad J=I+(\mathcal D).
\tag{2}
$$
这里 $\mathcal D=0$ 保留 $\delta_\times^2=0$ 厚度，不把它换成 $\delta_\times=0$。
本篇证明 $m,p$ 在 $\mathscr R/J$ 中各为普通单位，
给出真实 $P_2$ 的两个头共同生成单位理想的完整证书、
相应 $F/\ell$ 两张普通恢复图，以及全部原最高/二阶式的一个带完整奇误差的偶奇桥。

定向去重使用六低源稿全文及本题原记录中
“unit311 delta zero unequal”、
“three-plus-one-plus-one delta_cross square zero”。
已刊九条一次 $\mathcal D$ 余式不作为本篇新结论。
本篇没有调用4214/4220的m0必要覆盖、全字段程序或任何成功/资源冻结尾。

## 2. 同一实际五行、D与原来源

保留原五行
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_G;j_G),\\
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
对 $X=(X_0+X_1\epsilon+X_2\epsilon^2;X_B;X_C)$，
$$
\mathsf DX=(aX_0+\kappa X_2)T_0+
 \kappa X_1T_1+\kappa X_0T_2+bX_BT_B+cX_CT_C.
\tag{4}
$$
因此
$$
\begin{gathered}
\boldsymbol d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\\
m=\kappa p+bu+cv,\quad \nu=\kappa q+bw+cr,\\
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\\
d_2=ap+\kappa s_A+bh_G+cj_G,\quad
2F=am+\kappa d_2+bB+cC.
\end{gathered}
\tag{5}
$$
$B,C$ 是两个simple处的mean值。它们不是位置变量。

所有恢复都通过以下同一组实际定义回填：
$$
\begin{aligned}
z&=m-bu-cv=\kappa p,\\
p&=z/\kappa,\qquad q=(\nu-bw-cr)/\kappa,\\
h_G&=(B-au-c\ell)/\kappa,\qquad
j_G=(C-av-b\ell)/\kappa,\\
d_2&=(2F-am-bB-cC)/\kappa,\\
s_A&=(d_2-ap-bh_G-cj_G)/\kappa.
\end{aligned}
\tag{6}
$$
特别恢复 $F$ 或 $\ell$ 时，$\mathsf D,\boldsymbol d,d_2,s_A,B,C$
均按这些实际操作数随动。

原形式为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F1)X^2)
 -\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2
 +\frac14\tau(X\mathsf DX),
\tag{7}
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((\boldsymbol d-F1)XY)
 -\tau X\,\tau(\boldsymbol dY)-\tau Y\,\tau(\boldsymbol dX)\\
&+2F\tau X\,\tau Y+\frac12\tau(X\mathsf DY),\\
\boldsymbol e={}&aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,\\
\boldsymbol E={}&\boldsymbol e-2\mathsf D\boldsymbol d
 -2\boldsymbol d^2+4F\boldsymbol d.
\end{aligned}
\tag{8}
$$
十五低标签始终是
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C),
$$
其中 $N_2=B_N(T_0,T_2)+N(T_1)$，不能删第二项。

置
$$
S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3,\quad V=m^2-S_2/2,
$$
$$
X_B=buB+cvC,\qquad Y_B=bu^2B+cv^2C.
$$
真实常数行是
$$
\begin{aligned}
P_0&=m^3-\frac32mS_2+\frac12S_3,\\
E_0/2&=-V-zm-X_B+2Fm,\\
N_0&=Y_B/2+(F-z)V-mX_B+bcuv\ell/2.
\end{aligned}
\tag{9}
$$
这些式子没有取任何odd商。

## 3. 全平方零厚层的m、p普通付款

以下固定使用六低源稿(27)、(31)、(32)、(34)、(35)定义的
$\mathsf T,\alpha,\beta,R_\eta,R_k$。
它们由实际三minor左逆、$P_0$费用及两个even差确定，
其分母只含该稿已经支付的原单位。
特别
$$
k=w/u,\quad \eta_\times=\nu-mk,\quad
R_\eta=\eta_\times-\alpha\delta_\times,\quad
R_k=k-\beta\delta_\times
\tag{10}
$$
是同一原理想 $I$ 中的完整来源组合。
这里没有反任何单minor。
六低源稿的实际身份为
$$
\binom{R_\eta}{R_k}
 =\mathsf Tq+\Gamma_0P_0\binom{\eta_\times}{k},
$$
其中 $q=(q_P,q_E,q_N)^t$，
$$
\begin{aligned}
q_P&=2P_1/3-2kP_0,\\
q_E&=E_1/2-kE_0/2+c\delta_\times(C-\bar C),\\
q_N&=N_1-2kN_0-\eta_\times E_0/2
       -c(v-m)\delta_\times(C-\bar C).
\end{aligned}
$$
$\bar C$ 是该稿(14)的固定原恢复值；
$C-\bar C$ 由该稿(15)以 $E_0,N_0$ 普通返回。

定义
$$
w_0=u\beta,\quad r_0=1+v\beta,\quad
n_0=\alpha+m\beta,\quad q_0=\alpha+z\beta-c.
$$
在尚未取商的实际环中有
$$
\begin{aligned}
w&=w_0\delta_\times+uR_k,\\
r&=r_0\delta_\times+vR_k,\\
\nu&=n_0\delta_\times+R_\eta+mR_k,\\
\kappa q&=q_0\delta_\times+R_\eta+zR_k.
\end{aligned}
\tag{11}
$$
令
$$
e_\nu=R_\eta+mR_k,\qquad e_q=(R_\eta+zR_k)/\kappa.
$$
则字面平方差为
$$
\begin{aligned}
\nu^2&=\frac{n_0^2}{\kappa}\mathcal D+
 e_\nu(2n_0\delta_\times+e_\nu),\\
q^2&=\frac{q_0^2}{\kappa^3}\mathcal D+
 e_q(2q_0\delta_\times/\kappa+e_q).
\end{aligned}
\tag{12}
$$
这一步保留全部 $\delta_\times$ 厚度。

取第4188项已经返回原环的固定证书
$$
1=A_p+pU_p+qV_p,\qquad A_p\in I.
\tag{13}
$$
其原 $q$ 与规范 $q$ 的已付单位倍数及 $p$ 三角费用、
真实germ、有限/无穷远覆盖和全部原高源，
已在该稿§10–11返回；本篇用的是这一最终原身份。
由
$$
1=(A_p+pU_p)(1+qV_p)+q^2V_p^2
$$
和(12)，得到
$$
\begin{aligned}
1={}&p\,U_p(1+qV_p)
 +A_p(1+qV_p)\\
&+V_p^2e_q(2q_0\delta_\times/\kappa+e_q)
 +\frac{q_0^2V_p^2}{\kappa^3}\mathcal D.
\end{aligned}
\tag{14}
$$
所以 $p$ 在整个 $\mathscr R/J$ 中有明确普通逆。

同样，第4205项(47)–(49)给固定原证书
$$
1=A_m+mU_m+\nu^2V_m,\qquad A_m\in I.
\tag{15}
$$
把(12)直接代入：
$$
1=mU_m+A_m+
 V_me_\nu(2n_0\delta_\times+e_\nu)
 +\frac{n_0^2V_m}{\kappa}\mathcal D.
\tag{16}
$$
故整个 $\mathscr R/J$ 中 $m$ 也为普通单位。
于是 $z=\kappa p$ 仅在本 $J$ 范围支付。

(14)、(16)没有把任何m0内部的 $V,F,\ell,k_B,E$ 或位置头迁移过来。
它们也不表示一般原311上的 $m,p$ 已分别付款。

## 4. 完整P2的奇二次项与平方层费用

直接从(3)、(7)提取二阶系数，保留 $T_1^2$：
$$
\boxed{
\begin{aligned}
P_2={}&3Vd_2+\frac32bu(u-2m)h_G
 +\frac32cv(v-2m)j_G-9m\kappa p^2+3Q_{\rm odd},\\
Q_{\rm odd}={}&\frac12b(u-m)w^2+\frac12c(v-m)r^2
 -\nu(buw+cvr)+m\nu^2.
\end{aligned}}
\tag{17}
$$
例如
$$
\begin{gathered}
\tau T_1=\nu,\qquad \tau(T_0T_1)=buw+cvr,\\
\tau T_1^2=4\kappa p^2+bw^2+cr^2,\\
\tau(T_0T_2)=\kappa p^2+buh_G+cvj_G,\\
\tau(T_0T_1^2)=buw^2+cvr^2.
\end{gathered}
$$
这些项分别给(17)的 $-9m\kappa p^2$ 与全部 $Q_{\rm odd}$。
因此没有用“三重支撑”删掉第二阶的真实首jet平方。

令
$$
w_*=w_0\delta_\times,\qquad r_*=r_0\delta_\times,\qquad
\nu_*=n_0\delta_\times,\qquad X_1=buw+cvr,
$$
$$
Q_0=\frac12b(u-m)w_0^2+\frac12c(v-m)r_0^2
 -n_0(buw_0+cvr_0)+mn_0^2.
$$
再定义实际多项式
$$
\Theta=m(\nu+\nu_*)-X_1,
$$
$$
\Omega=\frac12bu(u-m)(w+w_*)+
 \frac12cv(v-m)(r+r_*)-\nu_*S_2.
$$
用(11)逐次差幂，得到未取商的字面身份
$$
\boxed{
\kappa Q_{\rm odd}
 =\mathcal DQ_0+\kappa\Theta R_\eta+
 \kappa(m\Theta+\Omega)R_k.}
\tag{18}
$$
推导中用
$X_1-(buw_*+cvr_*)=S_2R_k$。
(18)直接保 $\delta_\times^2$，没有先把 $\delta_\times$ 置零。

## 5. 真实P2的一次F/ell原行

为避免与mean值 $B,C$ 混淆，以下两头用花体字母。
定义纯even量
$$
\pi=uv,\qquad \sigma=u+v,\qquad L=2m-\sigma,
$$
$$
\mathcal H=\pi-2V+2mL,\qquad
\mathcal A=\mathcal H-L^2,\qquad
\mathcal B=V\mathcal H.
\tag{19}
$$
$L,\mathcal H,\mathcal A,\mathcal B,V$ 均未单独付款。
令
$$
M=bB+cC,\qquad K_*=F+z-M+bc\ell,
\qquad C_P=\kappa P_2/3+aP_0-N_0.
$$
从(17)代入实际(6)，再用(9)，逐项得
$$
\boxed{
C_P=VK_*+\frac12bc\ell\,\mathcal A
 -3mz^2+\kappa Q_{\rm odd}.}
\tag{20}
$$
其中 $B,C$ 的全部系数来自原 $N_0$；
$a$ 项用 $S_3-2mS_2=2P_0-2mV$ 抵消。
余下的ell系数使用字面
$$
2V+u^2+uv+v^2-2m(u+v)=L^2-\mathcal H=-\mathcal A.
$$
这给出(20)的精确比例，不把 $F$ 或 $\ell$ 先取商。

原 $E_0,N_0$ 还给
$$
M_*=\frac{2(V-mL)F+mzL+(L-2z)V}{\pi}+bc\ell,
$$
$$
\boxed{\pi(M-M_*)=LE_0/2-2N_0.}
\tag{21}
$$
证明只用 $\pi M=\sigma X_B-Y_B$ 及(9)。
故设
$$
C_{\rm lin}=V\{z(\pi-mL+2V)-LV\}-3\pi mz^2,
$$
$$
\mathscr L=\pi C_P+V(LE_0/2-2N_0)-\pi\kappa Q_{\rm odd},
$$
就有完整未取商的线性行
$$
\boxed{
\mathscr L=\mathcal B F+\frac{bc\pi}{2}\mathcal A\ell+C_{\rm lin}.}
\tag{22}
$$
根据(18)，$\mathscr L\in J$，并且其所有乘子已由原低标签及 $\mathcal D$ 明确给出。

## 6. 两个实际头的完整ordinary覆盖

先用原三个moment得到纯多项式恒等式
$$
\boxed{
\pi z=2P_0+(m+L)\mathcal A-LJ_L,\qquad
J_L=\pi+(m-L)L.}
\tag{23}
$$
一种直接核法是
$\pi z=\pi m-\sigma S_2+S_3$，
再代(9)、$S_2=2(m^2-V)$ 和(19)。

在本面已经付款的 $\pi z$ 上定义
$$
\lambda=-\frac{J_L}{\pi z},\qquad
\varepsilon=\frac{2P_0+(m+L)\mathcal A}{\pi z}.
$$
于是 $1=\lambda L+\varepsilon$ 是字面身份。
因此
$$
\begin{aligned}
V
&=\lambda^2(\mathcal B-V\mathcal A)+V\varepsilon(1+\lambda L)\\
&=\lambda^2\mathcal B+v_A\mathcal A+v_PP_0,
\end{aligned}
\tag{24}
$$
其中
$$
v_A=V\left[-\lambda^2+
 \frac{(m+L)(1+\lambda L)}{\pi z}\right],
\qquad
v_P=\frac{2V(1+\lambda L)}{\pi z}.
$$
(24)只用 $\mathcal B-V\mathcal A=VL^2$；
没有反 $V,L,\mathcal H$。

把(18)、(24)代入(20)，得到完整普通常数身份
$$
\boxed{
\begin{aligned}
1={}&\frac{K_*\lambda^2}{3mz^2}\mathcal B+
 \frac{K_*v_A+bc\ell/2}{3mz^2}\mathcal A\\
&+\frac{K_*v_P-a}{3mz^2}P_0
 -\frac{\kappa}{9mz^2}P_2+\frac{1}{3mz^2}N_0\\
&+\frac{Q_0}{3mz^2}\mathcal D
 +\frac{\kappa}{3mz^2}
   \{\Theta R_\eta+(m\Theta+\Omega)R_k\}.
\end{aligned}}
\tag{25}
$$
所有分母只含旧单位及(14)、(16)刚在 $J$ 中支付的 $m,z$。
第9节把这些实际逆的费用返回未局部化原环。
因此
$$
\boxed{1\in I+(\mathcal D,\mathcal A,\mathcal B).}
\tag{26}
$$
这是一条全平方厚度上的两头覆盖。
$\mathcal A$ 或 $\mathcal B$ 的单个零面均未在本篇排除。

证书(25)含 $K_*=F+z-M+bc\ell$，
所以它是原物理理想中的两头覆盖，
并不声称纯基环中的 $(P_0,\mathcal A,\mathcal B)$ 本身为单位理想。
尤其不能由此把一个带 $F,\ell$ 的原源误差从交理想中删除。

在 $\mathcal A$ 开图，(22)提供实际ell恢复
$$
\ell_{\mathcal A}
=-\frac{2(\mathcal B F+C_{\rm lin})}{bc\pi\mathcal A},
\qquad
\boxed{\ell-\ell_{\mathcal A}
=\frac{2\mathscr L}{bc\pi\mathcal A}.}
\tag{27}
$$
这里 $F$ 是当前未恢复的实际值。
在 $\mathcal B$ 开图，同一原行提供
$$
F_{\mathcal B}
=-\frac{bc\pi\mathcal A\ell/2+C_{\rm lin}}{\mathcal B},
\qquad
\boxed{F-F_{\mathcal B}=\mathscr L/\mathcal B.}
\tag{28}
$$
这里 $\ell$ 是当前未恢复的实际值。
两图均保 $B,C$ 的原even误差、其余八条低余源以及全部高PN/mean/位置条件。
(26)保证两图覆盖本原面，不把它们解释为任意选择新物理曲线或两个独立全局单位。

## 7. 原偶块及确切mean偏差

本节用 $\sigma_0$ 表示对实际多项式只作 $q=w=r=0$ 的代入。
其余原参数及(5)定义的 $m,F,B,C,d_2$ 不变。
这是一个带有限差商的代数操作，不宣称代入后的自由矩阵另有物理实现。

令
$$
\mathscr A_{\rm ev}=
 \operatorname{span}(e_A,\epsilon^2,e_B,e_C),
 \qquad e_A=(1;0;0).
$$
这里 $\epsilon^2$ 也嵌入A因子，$\tau(e_A)=a$。
这个子代数的单位是 $e_A+e_B+e_C$；
本文 $\mathsf D1$ 中的 $1$ 始终指该全局单位。
这是原代数内的真实子代数。
(29)严格按上述有序基书写：
$$
G_{\rm ev}=
\begin{pmatrix}
0&p&u&v\\
p&s_A&h_G&j_G\\
u&h_G&0&\ell\\
v&j_G&\ell&0
\end{pmatrix},
\qquad
W_{\tau,\rm ev}=
\begin{pmatrix}
a&\kappa&0&0\\
\kappa&0&0&0\\
0&0&b&0\\
0&0&0&c
\end{pmatrix}.
\tag{29}
$$
$\mathsf D_{\rm ev}=G_{\rm ev}W_{\tau,\rm ev}$ 是 $\sigma_0\mathsf D$
在这个子代数上的实际限制。
其余奇线满足
$$
\sigma_0\mathsf D(\epsilon)=-2z\epsilon,\qquad
\sigma_0T_1=-2p\epsilon.
\tag{30}
$$
(14)支付 $p$ 后，(30)仍保留，不能把它删成零行或零物理向量。

令 $P_{\rm ev},N_{\rm ev}$ 按(7)用
$\mathscr A_{\rm ev},\mathsf D_{\rm ev},\boldsymbol d_0=\sigma_0\boldsymbol d$
形成；$F=\tau\boldsymbol d_0/2$ 与原值相同。
若 $\boldsymbol E_{\rm ev}$ 用该偶块的完整Casimir式形成，
则
$$
\boxed{
\sigma_0\boldsymbol E
 =\boldsymbol E_{\rm ev}+4\kappa p^2\epsilon^2,\qquad
\tau(\sigma_0\boldsymbol E)-\tau\boldsymbol E_{\rm ev}=4z^2.}
\tag{31}
$$
偏差恰来自原 $\kappa T_1^2$。
因此偶块带着指定的非零mean偏差；其物理约束仍是原五行约束。

为明确低源中保留的首jet费用，从(7)–(8)逐项得
$$
N(\sigma_0T_1)=2\kappa p^2(m-F-z),
\tag{32}
$$
$$
\boxed{
\begin{aligned}
\sigma_0N_2={}&3\kappa p^2(m-F-z/2)
 +(E_0/2-mz)d_2\\
&+b\{u(B-F+z)+V-mB+cv\ell/2\}h_G\\
&+c\{v(C-F+z)+V-mC+bu\ell/2\}j_G,
\end{aligned}}
\tag{33}
$$
$$
\boxed{
\sigma_0E_2/2=3\kappa p^2+
 b(u+m-B)h_G+c(v+m-C)j_G+
 (2F-3m-z)d_2.}
\tag{34}
$$
其中 $B_N(T_0,T_2)$ 的常数项是
$\kappa p^2(m-F+z/2)$，
与(32)相加得到(33)，没有漏 $N(T_1)$。

同一九余源
$$
[P_2,P_B,P_C,N_2,N_B,N_C,E_2,E_B,E_C]
$$
全部保持为原输入。
以下说明如何把本节的 $\sigma_0$ 表达式准确接到整个平方层。

以 $\zeta=(\kappa q,w,r)$ 为三个变量，
固定其余实际参数，并按(3)–(8)形成每个实际余源 $R_i$。
这些余源在 $\zeta\mapsto-\zeta$ 下为偶式，
且 $\zeta$ 总次数至多2：
mean本身是二次；$P_B,P_C$ 的三次odd项因 $\epsilon^3=0$ 消失；
$N$ 中的实际D及查询项按(4)相乘，所有存活odd项也是二次。
这一点亦与六低源稿§7的完整九个一次 $\mathcal D$ 表相同。

因此令 $c_{i,jk}=[\zeta_j\zeta_k]R_i$，就有字面
$$
R_i=\sigma_0R_i+\sum_{j\le k}c_{i,jk}\zeta_j\zeta_k.
$$
这里系数提取只是固定有限多项式的定义。
设
$$
\zeta^0=(q_0,w_0,r_0),\qquad
E=(R_\eta+zR_k,\ uR_k,\ vR_k),
$$
则 $\zeta=\delta_\times\zeta^0+E$，并且
$$
\boxed{
R_i-\sigma_0R_i-\frac{\mathcal D}{\kappa}
 \sum_{j\le k}c_{i,jk}\zeta_j^0\zeta_k^0
 =
 \sum_{j\le k}c_{i,jk}
 \{E_j\zeta_k+\delta_\times\zeta_j^0E_k\}.}
\tag{35}
$$
所以每个 $\sigma_0R_i$ 都有返回 $J$ 的真实ordinary费用。
若再用六低源稿的 $\bar B,\bar C$，
把 $B-\bar B,C-\bar C$ 的实际两条费用依次回填，
就准确接回该稿全部九个 $A_i$，
并保其 $P_2,N_2,E_2$ 的 $\kappa$ 权。
这里没有增加或遗漏来源标签。

## 8. 完整最高/二阶式的偶奇桥与全部nil

令 $\mathcal Q(S,T)$ 为同一个实际固定K得到的二元五次查询，
保全部真实活动列、germ、幅度和位置。
按原Frobenius坐标分解
$$
\mathcal Q=Y+\omega\epsilon,\qquad
Y=(y_0+y_2\epsilon^2;y_B;y_C),\qquad
\mu=\tau Y,\qquad A_Q=y_0-\mu.
\tag{36}
$$
五个坐标均为同一查询的实际二元五次式。
没有自由指定 $Y$ 或另选曲线。

先在尚未取任何odd商的环中，令
$\mathsf D_0=\sigma_0\mathsf D$。
由实际(4)直接有
$$
\begin{aligned}
(\mathsf D-\mathsf D_0)(Y+\omega\epsilon)
={}&\kappa q(y_0\epsilon+\omega\epsilon^2)\\
&+w(by_B\epsilon+\kappa\omega e_B)
 +r(cy_C\epsilon+\kappa\omega e_C),\\
\boldsymbol d-\boldsymbol d_0={}&\nu\epsilon,\qquad
F-F_0=0.
\end{aligned}
\tag{37}
$$
因此(7)逐项给完整身份
$$
\boxed{
P(\mathcal Q)=P_{\rm ev}(Y)+\frac{3\kappa}{2}A_Q\omega^2,}
\tag{38}
$$
$$
\boxed{
\begin{aligned}
N(\mathcal Q)
={}&N_{\rm ev}(Y)+\frac{\kappa}{2}(m-F-z)\omega^2\\
&+\kappa\omega
 \left\{\nu A_Q+
 \frac{\kappa q\,y_0+bw\,y_B+cr\,y_C}{2}\right\}.
\end{aligned}}
\tag{39}
$$
为核对最后的D交项，(37)使
$$
\frac14\tau\{\mathcal Q(\mathsf D-\mathsf D_0)\mathcal Q\}
=\frac{\kappa\omega}{2}
 (\kappa q\,y_0+bw\,y_B+cr\,y_C).
$$
另外 $\boldsymbol d-\boldsymbol d_0$ 的两项合为
$\kappa\nu\omega(y_0-\mu)$。
这两项全保在(39)。

置
$$
\Lambda_0=m-F-z,
\qquad
\mathcal H_Q=\Lambda_0P_{\rm ev}(Y)-3A_QN_{\rm ev}(Y).
$$
$\Lambda_0$ 未付款；以下恒等式不反它。
由(11)定义
$$
\begin{aligned}
C_\delta&=n_0A_Q+
 (q_0y_0+bw_0y_B+cr_0y_C)/2,\\
C_\eta&=A_Q+y_0/2,\\
C_k&=mA_Q+(zy_0+bu\,y_B+cv\,y_C)/2,
\end{aligned}
$$
$$
\mathcal O_Q=3\kappa\omega A_QC_\delta,\qquad
\mathcal E_\eta=3\kappa\omega A_QC_\eta,\qquad
\mathcal E_k=3\kappa\omega A_QC_k.
$$
于是(38)、(39)的奇平方准确抵消，得到
$$
\boxed{
\mathcal H_Q-\delta_\times\mathcal O_Q
 =\Lambda_0P(\mathcal Q)-3A_QN(\mathcal Q)
   +R_\eta\mathcal E_\eta+R_k\mathcal E_k.}
\tag{40}
$$
这是一条完整原源身份，已在未取 $\mathcal D$ 商前成立。
它保原 $P$ 的十六个系数、原 $N$ 的十一个系数及六低源的实际费用。

所有项都是二元十五次式。
对 $i=0,\ldots,15$ 定义
$$
h_i=[S^{15-i}T^i]\mathcal H_Q,\qquad
o_i=[S^{15-i}T^i]\mathcal O_Q,\qquad
\rho_i=h_i-\delta_\times o_i.
$$
(40)把每个 $\rho_i$ 逐项返回原 $I$。
特别 $-3A_QN(\mathcal Q)$ 使用的是实际五次式与完整十一系数的有限卷积，
没有删掉末系数或仅取节点值。

对任意 $i,j$，进一步有
$$
\boxed{
\kappa h_ih_j-\mathcal D\,o_io_j
 =\kappa\{\rho_i h_j+\delta_\times o_i\rho_j\}\in I.}
\tag{41}
$$
故在整个 $J$ 中，十六个 $h_i$ 生成的理想平方为零。
这里保留的是(40)、(41)的全部厚度，
并不把 $h_i^2\in J$ 换成 $h_i\in J$。
原 $\delta_\times\Psi$ 来源、其余低式、完整mean和实际位置条件继续保留。

若把 $\mathcal D$ 当作另引坐标，
则在(12)、(18)、(35)、(41)加回实际
$q_{\mathcal D}=\delta_\times^2-\mathcal D/\kappa$ 费用：
例如(41)右侧另加 $\kappa q_{\mathcal D}o_io_j$；
$\nu^2$ 的右侧另加 $n_0^2q_{\mathcal D}$，
$q^2$ 的右侧另加 $q_0^2q_{\mathcal D}/\kappa^2$，
(18)右侧另加 $\kappa Q_0q_{\mathcal D}$。
两种坐标写法均保同一个非约化商。

## 9. 原inverse、恢复和germ的有限返回

本篇(14)、(16)先给原单位见证
$$
e_p=U_p(1+qV_p),\qquad e_m=U_m,\qquad
1-pe_p\in J,\quad1-me_m\in J.
$$
$e_z=e_p/\kappa$ 因而满足 $1-ze_z\in J$。
(23)–(28)所写的 $m^{-1},z^{-1}$ 是这些已付原单位的辅助局部化写法。

要回到未额外局部化的原环，
对实际出现的有限分母乘积 $D_{\rm act}$ 使用这些固定父见证及原旧单位见证。
幂与乘积的普通费用固定为
$$
1-(Ue_U)^n=(1-Ue_U)\sum_{j=0}^{n-1}(Ue_U)^j,
$$
$$
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V).
\tag{42}
$$
从而构成 $e_DD_{\rm act}=1+\varepsilon_D$、
$\varepsilon_D\in J$ 的实际有限表达。
正乘(25)后再代入这个父见证，即得未局部化的(26)；
没有把“在局部化中为1”当作无需费用的原结论。

(27)、(28)各自仅在对应的 $\mathcal A$ 或 $\mathcal B$ 开图使用新逆。
两个图中，所有真实源及(3)–(6)的全部实际定义
通过下列固定差商逐次回填：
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
最后一式保两个真实操作数。
若父见证是 $1-Ue_U=\varepsilon_U$，其同态像使用
$$
1-U_*e_U=\varepsilon_U+(U-U_*)e_U.
\tag{44}
$$
所以 $\ell/F$ 恢复时不固定旧 $D,d,F$ 或trace的一部分。
其余九行及全部物理高系数都沿同一个代入操作，
并保 $B-\bar B,C-\bar C,R_\eta,R_k$ 的原标签。

本文始终使用原 $u,v,\kappa$，没有裸设任何一者为1，
也没有选 $\delta_\times$ 的平方根。
各物理germ或有限/无穷远图的运输已属于所引用的原证书；
本篇(3)–(44)是任一同一合法原帧内的普遍恒等式，
其查询(36)及K从未改变。
因此它们可按原primitive坐标覆盖的有限幂差拼回，
不加入新的位置分母或自由物理向量。

## 10. 结论及审读范围

本篇新增的整厚层结果是：

1. 由两个既有完整原普通证书和真实六低误差，
   $m,p$ 在 $I+(\mathcal D)$ 上付款，式(14)、(16)给全部有限乘子。
2. 原 $P_2$ 的真实一次 $F/\ell$ 行(22)具有两个共同已付头
   $(\mathcal A,\mathcal B)$，式(25)给完整ordinary1；
   两张恢复图分别为(27)、(28)。
3. 同一真实偶块保非零 $T_1$、mean偏差(31)及完整 $N_2/E_2$。
   全最高/二阶源通过(40)返回十六条带奇误差的原行，
   并通过(41)保其全平方层，而非取约化。

这不证明整个 $\mathcal D=0$ 面、m0、311或ISP为空，
也不从两头覆盖推出纯基有限性。
全部原simple源、其余mean、高PN与固定K位置相容仍是后继条件。

literature_deddens 已独立纯手核(17)所列原式代入后到(20)的显示收项；
该意见只到此局部比例与符号，不扩大为本篇全文审读。
本篇的全部新推导没有数学执行，亦没有修改、续跑或重开任何已登记计算。
