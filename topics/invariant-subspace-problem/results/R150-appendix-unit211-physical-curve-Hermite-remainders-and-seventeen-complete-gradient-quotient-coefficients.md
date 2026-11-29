# unit211 真实物理曲线上的完整最高、二阶梯度：Hermite 余式与十七个商系数

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇回到固定物理六维曲线及原核 $K$。它保留四个真实支撑点、同一个 $L$ 的值和一阶 jet，证明已有十二原条件准确支付两个物理梯度多项式的 Hermite 余式。完整最高梯度和第二梯度还可由两个首一除法商的十一、六个系数表示；这些系数都有原梯度的普通线性来源。

这与已冻结的抽象 Gram 同 $\lambda$ 二十列模不同：本篇没有继续该模的列消元，也没有把某个任取的 off-node Gram 行当成真实曲线值。它给出完整物理条件在真实支撑参数环中的精确理想等式，不声称十七个系数在该环中代数独立，不预报任何新原图排除。

## 1. 固定物理输入与范围

采用[完整六模立方 Schur 原式](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md)，blob b3eb63a9d6498fbe388090f9f6e9f2d46fd11afb。其原曲线与核为
$$
v(z)=(1,z,z^2,z^3,z^4,z^5)^{\mathsf T},\qquad
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
$K$ 始终是这个原核，或由下文固定曲线换图产生的同一双线性型；不允许自由更换一个对称矩阵。

[原长度五归约](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)，blob 6af85e76cc0e46b0f30dc0cfd26fb3bcc0e681fc，给同一个完整 Frobenius 数据 $(\nu,L)$：
$$
y^{\mathsf T}r=\nu(L^2X_r),\quad
H(r,r)=\tfrac14\nu(LX_r^2),\quad
V(r,r,r)=\tfrac18\nu(X_r^3),\quad \nu(L^3)=1.
\tag{2}
$$
本篇只处理已经进入 unit211 的 rank$H=4$ 原层：支撑为
$$
2A+B+C+Z,
$$
四个几何点互异；$L$ 在双点 A 及 B、C 上是单位，在孤立约化点 Z 为零。原 $\nu_Z\ne0$，完整一阶 jet 不删除。W/b0/f0 是该层的附加原子图；以下恒等式在未加这些附加式之前即成立，§7 的简化再用 $f=0$。

在一张支撑全有限的物理 chart 中记曲线为 $u(z)$。令
$$
\mathfrak d=\prod_{\substack{i<j\\i,j\in\{A,B,C,Z\}}}(i-j).
$$
下文使用已刊原 U-value atlas 的 $U_0\ne0$、基点恢复 (13) 及当前偶奇坐标图；未覆盖的退化图保持既有分类，不由本稿另行删除。

本篇在真实支撑参数环中局部化 $\mathfrak d$、活动 $L$ 值及 jet 规范单位。该环可以非约化；不假定它是域。这里的物理支撑差**不是**此前十八个 Fp1009 权单位。若将来用于 1009 剩余问题，必须另保支撑碰撞和这些分母的实际来源，不能从本篇省去它们。

## 2. 同一个物理活动基与零点列

在活动代数
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R
$$
中令 $\tau(X)=\nu(L^3X)$，选唯一的一阶坐标规范使
$$
\tau(X)=aX_0+X_1+bX_B+cX_C,\qquad a+b+c=1.
$$
写 $\epsilon=r_A(z-A)$，其中 $r_A$ 为非零的原 jet 规范因子。活动六维向量是实际的
$$
w_0=\frac{u(A)}{L_A},\qquad
w_1=\frac1{r_A}\left.\frac{d}{dz}\frac{u(z)}{L(z)}\right|_{A},\qquad
w_B=\frac{u(B)}{L_B},\qquad
w_C=\frac{u(C)}{L_C}.
\tag{3}
$$
这里只需要 $L_A,L_A'$、$L_B,L_C$，没有任意延拓 $L$ 的高阶 jet。于是
$$
u'(A)=L_A'w_0+r_AL_Aw_1.
\tag{4}
$$
活动 Gram 是 $G_{ij}=w_i^{\mathsf T}Kw_j$，四行记为 $g_0,g_1,g_B,g_C$。

作既有零点尺度的有限单位扩张，取
$$
\gamma_Z^3=\nu_Z/2.
$$
它与原 U-value atlas 的同一个立方尺度一致，不再独立令 $U_0=1$。定义完整物理多项式
$$
g(z)=\bigl(w_0^{\mathsf T}Ku(z),w_1^{\mathsf T}Ku(z),
w_B^{\mathsf T}Ku(z),w_C^{\mathsf T}Ku(z)\bigr),
$$
$$
U(z)=\gamma_Zu(Z)^{\mathsf T}Ku(z),\qquad
\mathbf U=\gamma_Z\bigl(w_0^{\mathsf T}Ku(Z),w_1^{\mathsf T}Ku(Z),
w_B^{\mathsf T}Ku(Z),w_C^{\mathsf T}Ku(Z)\bigr).
\tag{5}
$$
各项次数至多五。$g(z)$ 由原 $K,u,L$ 唯一定义，绝不把四个分量另设为自由五次多项式。

沿[原 U-value atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，保留
$$
\mathbf U=U_0\mathbf V,\quad
\mathbf V=(1,w,h_B,h_C),\quad
m_Z=\tau(\mathbf U)=U_0\lambda,\quad U_0\ne0.
\tag{6}
$$
$m_Z$ 表示零点 mean，不能与目前权参数 $m=u-\ell$ 混同。

由 (3)–(5) 有完整同点身份
$$
\begin{array}{c|c|c}
z&g(z)&U(z)\\ \hline
A&L_Ag_0&L_AU_0\\
B&L_Bg_B&L_BU_0h_B\\
C&L_Cg_C&L_CU_0h_C\\
Z&\mathbf U/\gamma_Z&0
\end{array}
\tag{7}
$$
以及
$$
g'(A)=L_A'g_0+r_AL_Ag_1,\qquad
U'(A)=L_A'U_0+r_AL_AU_0w.
\tag{8}
$$
最后一格使用原 $u(Z)^{\mathsf T}Ku(Z)=0$。以上身份对非约化系数环同样有效。

## 3. 两个完整梯度多项式的 Frobenius 表达

对活动向量 $v$ 定义
$$
P(v)=\tfrac12\tau\bigl((v-\tau(v)\mathbf1)^3\bigr).
$$
令 $d=D_G\mathbf1$、$f=\tau(d)/2$，并使用真正完整的
$$
N(v)=\tfrac12\tau((d-f\mathbf1)v^2)-\tau(v)\tau(dv)
+f\tau(v)^2+\tfrac14\tau(vD_Gv).
\tag{9}
$$
所以本篇 $4N$ 正是当前代码的完整 N4，不删两个 $F_2$ 项；$2P$ 是完整中心三次。

原三阶张量及二阶梯度张量为
$$
T_3=y^{\otimes3}-2\operatorname{Sym}_{\Sigma}(y\otimes H)+4V,\quad
T_2=yy^{\mathsf T}-2H,\quad p=Ky,
$$
$$
\mathcal N=T_{3,p}-fT_2+4HKH.
$$
由原完整偏导恒等式，
$$
\mathscr P(z):=T_3(Ku(z),Ku(z),Ku(z)),\qquad \deg\mathscr P\le15,
$$
$$
\mathscr N(z):=u(z)^{\mathsf T}K\mathcal NKu(z),\qquad \deg\mathscr N\le10.
\tag{10}
$$
在原 chart $u=v$ 中，
$$
4\mathscr P(z)=\sum_{j=0}^{15}z^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N(z)=\sum_{j=0}^{10}z^j\partial_{H_j}\mathcal Q_3.
\tag{11}
$$
第二式的完整来源是[四 jet 完整低梯度](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)，blob af2323bdeeb5d0c72526fbe537777bd4df23d191；其中跨块项完整保留。

本篇需要的实际表达为
$$
\boxed{\mathscr P(z)=P(g(z))+U(z)^3,\qquad
\mathscr N(z)=N(g(z))+m_ZU(z)^2.}
\tag{12}
$$

证明第一式：对任意原 covector r，记 $v_r$ 为活动 $u/L$ 与 r 的配对。由 (2)，
$$
yr=\tau(v_r),\quad H(r,r)=\tfrac14\tau(v_r^2),\quad
V(r,r,r)=\tfrac18\tau(v_r^3)+\tfrac18\nu_Z(u(Z)r)^3.
$$
代回 $T_3$ 并用 $\gamma_Z^3=\nu_Z/2$ 即得。

证明第二式：$v_p=d$、$\tau(d)=2f$，故 $T_{3,p}(r,r)$ 的活动部分为
$$
\tfrac12\tau(dv_r^2)-f\tau(v_r^2)
-\tau(v_r)\tau(dv_r)+2f\tau(v_r)^2.
$$
减去 $fT_2(r,r)$，再加
$4HKH(r,r)=\tau(v_rD_Gv_r)/4$，恰得 (9)。
零点部分为
$$
\tfrac12\nu_Z(u(Z)p)(u(Z)r)^2
=m_Z(\gamma_Zu(Z)r)^2,
$$
因为 $m_Z=\gamma_Zu(Z)Ky$。取 $r=Ku(z)$ 得 (12)。整个推导是普通张量展开，没有使用临界性。

## 4. 十二原条件准确支付的五项 jet 余式

在已采用的原基点图中
$$
P_0=P(g_0)=-U_0^3,\qquad N_0=N(g_0)=\lambda P_0.
\tag{13}
$$
它们是原 A 节点最高/第二梯度条件的既有恢复，不是一个新的自由缩放。

当前十二原误差使用全 N4 和全中心三次尺度，故
$$
\begin{aligned}
P_{\rm err}&=2P_1-6wP_0,\\
N_{1,\rm raw}&=4N_1-8\lambda wP_0,\\
F_{PB}&=2P(g_B)-2P_0h_B^3,\quad
F_{PC}=2P(g_C)-2P_0h_C^3,\\
F_{NB}&=4N(g_B)-4\lambda P_0h_B^2,\quad
F_{NC}=4N(g_C)-4\lambda P_0h_C^2.
\end{aligned}
\tag{14}
$$
$P_1,N_1$ 是 $P(g_0+\epsilon g_1),N(g_0+\epsilon g_1)$ 的一次系数，绝非 $g_1$ 独立基值。按已刊偶奇约定，
$$
F_{PB}=F_{Pe}+\rho F_{Po},\quad F_{PC}=F_{Pe}-\rho F_{Po},
$$
$$
F_{NB}=F_{Ne}+\rho F_{No},\quad F_{NC}=F_{Ne}-\rho F_{No}.
$$
在整个二次代数中保 $\rho^2=\delta$，不选单根。

由 $\tau(\mathbf V)=\lambda$ 及原二三矩定义，
$$
\tau(\mathbf V^2)=2\lambda^2+E_2,\qquad
\tau(\mathbf V^3)=4\lambda^3+3E_2+E_3^c.
$$
于是完整恒等式为
$$
2P(\mathbf V)=E_3^c+3(1-\lambda)E_2,\qquad
4N(\mathbf V)=N_{V,\rm raw}.
\tag{15}
$$
第二式不需假定 $E_2=0$，因为 $N_{V,\rm raw}$ 的定义保留完整 N4。

将 (7)–(15) 代入 (12) 得
$$
\boxed{
\begin{array}{c|c|c}
\text{原 jet}&\mathscr P&\mathscr N\\ \hline
A\text{ 值}&0&0\\
A\text{ 一阶}&r_AL_A^3P_{\rm err}/2&
r_AL_A^2N_{1,\rm raw}/4\\
B\text{ 值}&L_B^3F_{PB}/2&L_B^2F_{NB}/4\\
C\text{ 值}&L_C^3F_{PC}/2&L_C^2F_{NC}/4\\
Z\text{ 值}&
\dfrac{U_0^3}{2\gamma_Z^3}(E_3^c+3(1-\lambda)E_2)&
\dfrac{U_0^2}{4\gamma_Z^2}N_{V,\rm raw}
\end{array}}
\tag{16}
$$
A 导数中的 $3L_A^2L_A'(P_0+U_0^3)$ 与
$2L_AL_A'(N_0+\lambda U_0^3)$ 因 (13) 恰为零，不能在未付 (13) 的任意 Gram 上提前删掉。

表 (16) 是同一物理点的完整标签运输；本篇未使用旧错误 E1。三条真 mean 虽属于 $I_{12}$，却不需要参与这个余式返回。

## 5. 显示 Hermite 基与普通余式标签

令
$$
g_5(z)=(z-A)^2(z-B)(z-C)(z-Z),\quad
l_A(z)=(z-B)(z-C)(z-Z).
$$
定义
$$
h_{A,1}(z)=\frac{(z-A)l_A(z)}{l_A(A)},\qquad
h_{A,0}(z)=
\left(1-(z-A)\frac{l_A'(A)}{l_A(A)}\right)
\frac{l_A(z)}{l_A(A)},
$$
$$
h_i(z)=
\frac{(z-A)^2\prod_{\substack{j\in\{B,C,Z\}\\j\ne i}}(z-j)}
{(i-A)^2\prod_{\substack{j\in\{B,C,Z\}\\j\ne i}}(i-j)}
\quad(i=B,C,Z).
\tag{17}
$$
这些多项式次数至多四，具有指定的五个值/一阶 Kronecker jet。对任意 $F\in\mathcal R[z]$，首一除法余式准确为
$$
\operatorname{rem}_{g_5}F
=F(A)h_{A,0}+F'(A)h_{A,1}+
F(B)h_B+F(C)h_C+F(Z)h_Z.
\tag{18}
$$

将 (16) 代入 (18) 即给两个余式的显式 $I_{12}$ 标签。例如
$$
\begin{aligned}
R_{\mathscr P}={}&
\tfrac12r_AL_A^3h_{A,1}P_{\rm err}
+\tfrac12L_B^3h_B(F_{Pe}+\rho F_{Po})\\
&+\tfrac12L_C^3h_C(F_{Pe}-\rho F_{Po})
+\frac{U_0^3h_Z}{2\gamma_Z^3}
\bigl(E_3^c+3(1-\lambda)E_2\bigr),
\end{aligned}
\tag{19}
$$
$$
\begin{aligned}
R_{\mathscr N}={}&
\tfrac14r_AL_A^2h_{A,1}N_{1,\rm raw}
+\tfrac14L_B^2h_B(F_{Ne}+\rho F_{No})\\
&+\tfrac14L_C^2h_C(F_{Ne}-\rho F_{No})
+\frac{U_0^2h_Z}{4\gamma_Z^2}N_{V,\rm raw}.
\end{aligned}
\tag{20}
$$
乘 $\mathfrak d^2$ 清除 (17) 的全部支撑差分母，再乘实际 $\gamma_Z,L$ 等定义分母的正幂，得到普通多项式身份。这里不需要反任何新商首项、CNP/C7 头、均值头或未知 norm。

## 6. 两个首一商及精确原理想等式

写
$$
\mathscr P=g_5Q_P+R_{\mathscr P},\quad \deg Q_P\le10,\qquad
\mathscr N=g_5Q_N+R_{\mathscr N},\quad \deg Q_N\le5.
\tag{21}
$$
首一 $g_5$ 保证除法只用加减乘，哪怕某个商首项为零也完全成立。

令 $[F]$ 表示 F 的全部 z 系数所生成的理想。由 (19)–(21)，在真实支撑参数环有准确等式
$$
\boxed{
I_{12}+[\mathscr P]+[\mathscr N]
=
I_{12}+[Q_P]+[Q_N].}
\tag{22}
$$
从右到左用 (21) 和余式标签。从左到右，首一长除给每个商系数为原 F 系数的普通线性组合，完全不反演 $g_5$ 的值。因而 (22) 也保全部幂零厚度；它不是仅在复点上的等价。

具体写
$$
g_5=z^5+d_4z^4+\cdots+d_0,\qquad
F=\sum_{j=0}^N f_jz^j,\qquad
Q_F=\sum_{j=0}^{N-5}q_jz^j.
$$
令超出范围的 $q_j=0$，则从最高次向下有
$$
\boxed{q_j=f_{j+5}-\sum_{r=1}^{5}d_{5-r}q_{j+r}.}
\tag{23}
$$
所以所有 $q_j$ 属于 $\mathbb Z[d_0,\ldots,d_4]$ 线性张成的原系数模。结合 (11)，$4[Q_P]$ 有全部十六条原 $\partial_{V_j}\mathcal Q_3$ 标签，$-6[Q_N]$ 有全部十一条原 $\partial_{H_j}\mathcal Q_3$ 标签。清原物理定义分母后，它们就是原梯度的普通来源。

在线性系数模块层面，$F\mapsto(Q_F,R_F)$ 是首一三角同构。原最高十六系数分成十一商系数和五余式系数；原二阶十一系数分成六商系数和五余式系数。因此节点/jet 检查本身不会消除这十七个商坐标。**这并不证明在额外物理约束和 $I_{12}$ 下十七个商仍代数独立，也不证明每个都非冗余。** 精确结论是 (22)：若要把该原子系统扩成完整最高与第二梯度，这十七个明确来源足够，并且无需恢复任何已冻结模运算。

## 7. 原 chart 中两条最短的商首系数

若原有限 chart 已避免四支撑点的无穷远，则由 (1)
$$
r_5=Ke_5=(-1,-1,0,0,0,0)^{\mathsf T},\quad
r_4=Ke_4=(5,5,5,0,0,0)^{\mathsf T}.
$$
故首商系数不涉及支撑差：
$$
[\,z^{10}\,]Q_P=T_3(r_5,r_5,r_5),\qquad
[\,z^5\,]Q_N=r_5^{\mathsf T}\mathcal Nr_5.
\tag{24}
$$

记
$$
Y_\Sigma=y_0+y_1,\quad H_\Sigma=H_0+2H_1+H_2,\quad
V_\Sigma=V_0+3V_1+3V_2+V_3,\quad r=e_0+e_1.
$$
第一条是完整原式
$$
\boxed{[z^{10}]Q_P=-Y_\Sigma^3+6Y_\Sigma H_\Sigma-4V_\Sigma
=\tfrac14\partial_{V_{15}}\mathcal Q_3.}
\tag{25}
$$
第二条由 $\mathcal N$ 展开为
$$
\boxed{
[z^5]Q_N=
f(Y_\Sigma^2-2H_\Sigma)-4Y_\Sigma\,H(p,r)+4V(p,r,r)+4(Hr)^{\mathsf T}K(Hr)
=-\tfrac16\partial_{H_{10}}\mathcal Q_3.}
\tag{26}
$$
在当前 f0 原子图中，仅第一项 $f(Y_\Sigma^2-2H_\Sigma)$ 消失；其余全部保留。

下一商系数也有直接普通式。令 $s_D=2A_{\rm node}+B_{\rm node}+C_{\rm node}+Z_{\rm node}$，则
$$
[z^9]Q_P=3T_3(r_5,r_5,r_4)+s_D T_3(r_5,r_5,r_5),
$$
$$
[z^4]Q_N=2r_5^{\mathsf T}\mathcal Nr_4+s_D r_5^{\mathsf T}\mathcal Nr_5.
\tag{27}
$$
这些仍是 (23) 的同一次普通定义；没有新增计算，也未宣称 (25) 或 (26) 能单独排除原图。

## 8. 无穷远、换图与后续可执行对象的边界

任意预先固定的五个候选极点中，至少有一个不属于四个实际支撑点。可选五个 chart 极点
$$
\infty,\ 0,\ 1,\ -1,\ 2.
$$
极点不落在实际支撑的那张 chart 使四点全有限。对有限极点 c，可用
$$
u_c(z)=z^5v(c+1/z).
$$
这是原有六维多项式向量的固定可逆线性变换，核始终仍取原 K。对应的十六/十一阶二元系数变换可逆；故完整梯度系数理想不变。所有物理无穷远都在这五张有限覆盖中，不因首一除法遗漏。

本篇未支付任何支撑差的 1009 赋值单位，亦未把抽象 Gram 解认作原物理可实现点。未来真正不同的新输入应从 (3)–(5) 的原曲线构造 (21) 的商系数，连同原活动 Gram 的实现等式及原尺度一起保留；不能只向冻结的二十列模追加一个任取行，然后称它来自物理曲线。

原完整 $\mathcal Q_3$ 高于三阶 ordinary 矩的系数本来全部为零，故“再加入更高普通矩”不产生新条件。本篇找到的是此前节点/一阶 germ 原值之外的**同一完整最高和第二梯度的物理系数**。尚无新源执行、必要式非零性、支持有限性或排空结论；普通 ISP 仍未完成。

