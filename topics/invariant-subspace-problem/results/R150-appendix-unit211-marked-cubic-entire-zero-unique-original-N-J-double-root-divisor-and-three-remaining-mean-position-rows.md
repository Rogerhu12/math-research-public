# unit211：整 marked 三次零面的唯一原 N、真实 J 双根除子与三个剩余 mean 位置行

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。前稿的实际 pencil 剪切已成，本篇不重复登记 p20、d0 或两个权重头的付款。

新增内容是把全部 N 的一个尚未分开的交叉项，由真实 B 一 jet 和完整梯度比例唯一恢复。由此，$N/(\rho m)$ 是一个明确的实际几何二次型，不再含待选择的二次自由标量。它给原线性泛函 $J=DN(\mathbf1)$ 沿真实曲线的完整除子 $R^2BS^2$，并把剩余活动 mean 接成三个明确原位置行。原零点第二矩仍须保留，完整图尚未宣布为空或有限。

## 1. 同一原来源及范围

使用：

- [真实 pencil 剪切、倒数系数及权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；
- [整 marked 三次零面的 H 方向单位与完整 B 梯度比例](R150-appendix-unit211-marked-cubic-entire-zero-original-H-direction-unit-and-complete-B-gradient-proportion.md)，修正 canonical **a8f6cc1dea82ffba0b0458ee02c446c10edb2236**；
- [完整 N、六 Gram 逆与四 mean 极化](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，特别是 §4(22)–(27)；
- [整个 H(A) 原零面排除](R150-appendix-unit211-entire-single-A-residual-original-jet-quadratic-core-and-full-node-trace-unit-exclusion.md)，blob **0d2b7a18a8df149fcda46248199bfeadc5c898d6**，§1 的 $I_{\rm phys}+(H(A))=(1)$；
- [B、C 同为活动余根的原排除](R150-appendix-unit211-exact-double-ruling-B-C-residual-original-exclusion-and-cyclic-active-intersection-module.md)，blob **3e6458d55ce1116f9086c3909d5c8ed3f5a179a2**，§1 的 $(I,H(B),H(C))=(1)$。

$\mathcal I$ 始终包含完整原 P/N、所有活动及 confluent mean、真实 K/列/尺度定义、HB 与整 $\Phi_R=0$。活动代数与迹为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d;b,c),\qquad a+b+c=1.
$$
$d,b,c,\rho,m$ 是本图旧单位；$\mathbf1$ 是全单位，$n_A=(\epsilon,0,0)$、$e_A,e_B,e_C$ 是原 Hermite 元。这里的 $n_A$ 不是固定 K 中心向量 n。

沿前稿的实际平移和剪切，保
$$
H=T^2+hT+k,\quad S=-h-B,\quad H_B=H(B)=k-BS,
$$
$$
\mathbf V=[v_0,v_1,v_2^*,v_3^*],\qquad v_0=\lambda\mathbf1,
$$
$$
Q_{\rm can}=TF^*v_0+F^*v_1+THv_2^*+Hv_3^*,
$$
$$
F^*=fH^2+CT^2+E_*,\qquad
L^*=\ell H+e_\ell T,\qquad
U=\tau_0F^*+HL^*+E_U,\qquad Q=Q_{\rm can}+E_Q.
\tag{1}
$$
本篇简写 $f=f_4,\ell=\ell_2$；原总 mean 标量若需要仍写 $f_{\rm tr}$，不与此 f 混同。$f,C,k,\ell,\tau_0,\lambda,\det\mathbf V$ 均有前稿普通单位来源。B、S 在当前真实平移帧中也已付单位；它们是旧 $B-z,S-z$，不靠任意选根。

隔离 B 的真实中心已给
$$
v_3^*=\gamma e_B+\beta_s\mathbf1+E_v,\qquad \gamma\text{ 为旧单位}.
\tag{2}
$$
所有 $E_*,e_\ell,E_Q,E_U,E_v$ 均保前稿显示的 ordinary 原标签。

## 2. 把完整 N 的系数误差全部命名

令 $\mathsf B_N=D^2N$ 为完整 cross polar。真实二次在基 (1) 中有
$$
N(Q_{\rm can})=(\beta_N+\alpha_NT)(F^*)^2
+F^*H A_N^*(T)+H^2B_N^*(T).
$$
保
$$
e_\beta=\beta_N+\rho m\tau_0^2,\qquad
e_\chi=\chi f+\rho m\ell^2,\qquad
a^\sharp=\chi-2\rho m\tau_0\ell.
\tag{3}
$$
$\alpha_N=\mathsf B_N(v_0,v_1)$、$e_\beta,e_\chi$ 都是已成原源，未删去原交叉项。

把前稿式 (14)–(15) 的完整误差写成
$$
A_N^*-a^\sharp H=a_2T^2+a_1T+a_0,
$$
$$
B_N^*+\chi CT^2=b_2T^2+b_1T+b_0.
\tag{4}
$$
这些 a、b 小写带下标只表示原多项式误差，不是新 trace 权。具体地，
$$
a_2T^2+a_1T+a_0=-E_H^*-2\rho m\tau_0 e_\ell T,
$$
$$
\begin{aligned}
b_2T^2+b_1T+b_0={}&E_F^*-e_\chi H^2-\chi E_*\\
&-2\rho m\ell e_\ell TH-\rho m e_\ell^2T^2.
\end{aligned}
\tag{5}
$$
高于二次的项在此完整恒等中相消；每个实际低系数按原右端取系数。

在真实四基中，记尚未分别恢复的两项为
$$
\xi_N=\mathsf B_N(v_1,v_2^*),\qquad
\eta_N=\mathsf B_N(v_0,v_3^*).
$$
原 A 多项式只先给
$$
\xi_N+\eta_N=a^\sharp h+a_1.
\tag{6}
$$
下一节用真实 B jet 将这两项分开，不把其中一个任意设为零。

## 3. 真实 B jet 唯一恢复两个交叉项

令 $F_B$ 仍为剪切前同一旧单位 $F(B)$；保
$$
g=Q(B)=F_B(Bv_0+v_1)+\delta_g,\qquad
\delta_g=H_B(Bv_2+v_3)+E_Q(B).
\tag{7}
$$
$v_2,v_3$ 是剪切前两列，随时可用原剪切逆代回；这是实际等式。

前篇完整梯度比例稿式 (18)–(19) 已给
$DN(g)[v_2]\in\mathcal I$。所以
$$
D_2^*:=DN(g)[v_2^*]
=DN(g)[v_2]-\alpha_s\lambda J_B\in\mathcal I.
$$
这里 $\alpha_s$ 是未付单位、仍完整保留的实际剪切参数，$J_B=DN(\mathbf1)[g]$ 是原源。由于 N 二次，(7) 准确给
$$
D_2^*=F_B\{B(a^\sharp+a_2)+\xi_N\}
+\mathsf B_N(\delta_g,v_2^*).
$$
定义
$$
\epsilon_\xi=
\frac{D_2^*-\mathsf B_N(\delta_g,v_2^*)}{F_B}-Ba_2,\qquad
\epsilon_\eta=a_1-\epsilon_\xi.
$$
便有完整普通恢复
$$
\boxed{
\xi_N=-a^\sharp B+\epsilon_\xi,\qquad
\eta_N=-a^\sharp S+\epsilon_\eta.
}
\tag{8}
$$
只除旧 $F_B$；所有未取商误差都在 (5)、(7) 及真正原一 jet 中。

## 4. 全实际二次的唯一因式形，保九个误差坐标

对任意实际向量 v，令
$$
X=\mathbf V^{-1}v=(X_0,X_1,X_2,X_3)^{\mathsf T}.
$$
这是原四基的真实逆，仅用其旧行列式，不新增自由变量。定义
$$
N_0(X)=
\beta_NX_1^2+a^\sharp(X_0-BX_1)(X_2-SX_3)-\chi CX_2^2.
$$
由 (4)、(8) 与 $k=BS+H_B$，得到整个原二次恒等式
$$
\boxed{N(v)=N_0(X)+\mathcal E_N(X),}
\tag{9}
$$
其中
$$
\begin{aligned}
\mathcal E_N={}&
\alpha_NX_0X_1+a_2X_0X_2+\epsilon_\eta X_0X_3
+\epsilon_\xi X_1X_2\\
&+(a_0+a^\sharp H_B)X_1X_3
+b_2X_2^2+b_1X_2X_3+b_0X_3^2.
\end{aligned}
\tag{10}
$$
$X_0^2$ 系数字面为零，因为原 $N(\mathbf1)=0$；$X_1^2$ 的原值 $\beta_N$ 已保在主式中。(9) 是全部二次型的恢复，不只是沿曲线评价。

### 4.1 所用非零标量均有原付款

$\beta_N$ 的单位由 $e_\beta$ 和旧 $\rho m\tau_0^2$ 支付。$a^\sharp$ 也不是未知头。

置
$$
A_\infty=\tau_0f+\ell,\qquad
Q_{\rm ph}=\ell^2+3\tau_0f\ell+3\tau_0^2f^2.
$$
完整 P 的实际十二次头是
$$
\Pi_{12}=\pi f^3+\rho A_\infty^3,\qquad
e_\pi=\pi+\rho\tau_0^3,
$$
所以准确
$$
Q_{\rm ph}=\frac{\Pi_{12}-f^3e_\pi}{\rho\ell}\in\mathcal I.
$$
若 $D_\infty=\ell+2\tau_0f$，则
$$
A_\infty D_\infty=Q_{\rm ph}-\tau_0^2f^2.
\tag{11}
$$
它普通支付这两个因子，未选相位的某个根。例如
$i_D=-A_\infty/(\tau_0^2f^2)$ 满足
$1-i_DD_\infty=Q_{\rm ph}/(\tau_0^2f^2)$。

同时
$$
f a^\sharp=e_\chi-\rho m\ell D_\infty.
$$
因此
$$
i_\sharp=-\frac{f i_D}{\rho m\ell},\qquad
1-i_\sharp a^\sharp
=\frac{Q_{\rm ph}}{\tau_0^2f^2}
+\frac{i_De_\chi}{\rho m\ell}
\tag{12}
$$
给其完整 ordinary 逆。$\chi C$ 已由原 N 与前稿 C 付款。

### 4.2 一个实际 Hessian 后果

作真实坐标
$$
Y_0=X_0-BX_1,\quad Y_1=X_1,\quad
Y_2=X_2-SX_3,\quad Y_3=X_2.
$$
这个变换行列式为 S，已付。主二次为
$\beta_NY_1^2+a^\sharp Y_0Y_2-\chi CY_3^2$。
其完整 Hessian 在 X 坐标的行列式恰
$$
4S^2(a^\sharp)^2\beta_N\chi C.
\tag{13}
$$
实际 N 的 Hessian 与它的行列式差是 (10) 系数的有限多项式组合；转回物理坐标再除旧 $(\det\mathbf V)^2$。故同一真实 N 的 Hessian 在本图为单位。此处没有把 Hessian 另设为自由变量，也不由非退化性断言临界图为空。

## 5. 除去旧尺度后的唯一实际几何二次

定义
$$
u_N=\ell^2/f,\qquad
v_N=\ell(\ell+2\tau_0f)/f,
$$
$$
\boxed{
\mathcal N(X)=
-\tau_0^2X_1^2-v_N(X_0-BX_1)(X_2-SX_3)+u_NCX_2^2.
}
\tag{14}
$$
它只用同一已定 ruling/位置/尺度；没有自由二次参数。其完整 cross polar 是
$$
\begin{aligned}
\mathcal B(X,Y)={}&-2\tau_0^2X_1Y_1\\
&-v_N\{(X_0-BX_1)(Y_2-SY_3)
+(Y_0-BY_1)(X_2-SX_3)\}\\
&+2u_NCX_2Y_2.
\end{aligned}
\tag{15}
$$

置
$$
\mathcal E_{\rm geo}(X)=
\mathcal E_N(X)+e_\beta X_1^2
+\frac{e_\chi}{f}\{(X_0-BX_1)(X_2-SX_3)-CX_2^2\}.
$$
准确普通恒等是
$$
\boxed{N(v)=\rho m\,\mathcal N(\mathbf V^{-1}v)
+\mathcal E_{\rm geo}(\mathbf V^{-1}v).}
\tag{16}
$$
共有九个实际二次系数误差，全部真回原 P/N、B jet 与已有位置来源。这一步消去先前二次图中的剩余标量选择，不是将某个自由 Gram 行设成 (14)。

### 5.1 反向回全十一 N 系数的具体式

写
$$
q^*(T)=(TF^*,F^*,TH,H)^{\mathsf T},\quad
\varepsilon_Q=\mathbf V^{-1}E_Q,\quad
U_*=\tau_0F^*+\ell H^2,\quad
\delta_U=e_\ell TH+E_U.
$$
直接代 (14)，并保 $H=(T-B)(T-S)+H_B$，得到
$$
\mathcal N(q^*)+U_*^2
=-u_NE_*H^2+v_NH_BF^*H.
$$
于是
$$
\boxed{
\begin{aligned}
\mathcal R_N:={}&\mathcal N(\mathbf V^{-1}Q)+U^2\\
={}&-u_NE_*H^2+v_NH_BF^*H
+\mathcal B(q^*,\varepsilon_Q)+\mathcal N(\varepsilon_Q)\\
&+\delta_U(2U_*+\delta_U).
\end{aligned}}
\tag{17}
$$
完整原第二梯度因此字面为
$$
\boxed{
F_N(T)=N(Q(T))+\rho mU(T)^2
=\mathcal E_{\rm geo}(\mathbf V^{-1}Q(T))+\rho m\mathcal R_N(T).
}
\tag{18}
$$
(17) 的每一项都是已经列出的真实几何/换基原误差。故在保留全部这些条件后，(16) 的九系数反向恢复全部原 N；没有遗漏某个二次乘法余式，也没有把沿曲线取点的相等冒充二次型相等。

## 6. 原 J 截面的精确三次恢复

令
$$
J(v)=DN(\mathbf1)[v]
=\frac{\tau(\mathbf d\,v)-2f_{\rm tr}\tau v}{2}.
$$
对 (9) 在 $\mathbf1=v_0/\lambda$ 极化，直接得到
$$
J(v)=\frac{a^\sharp}{\lambda}(X_2-SX_3)
+\frac{\alpha_NX_1+a_2X_2+\epsilon_\eta X_3}{\lambda}.
\tag{19}
$$
这是原 trace 的线性泛函，不是新增 mean。

令
$$
E_J(T)=\frac{\alpha_NF^*+a_2TH+\epsilon_\eta H}{\lambda}
+J(E_Q(T)).
$$
沿真实 Q 有
$$
J(Q(T))=\frac{a^\sharp}{\lambda}H(T)(T-S)+E_J(T).
$$
再置
$$
\widetilde E_J(T)=E_J(T)+\frac{a^\sharp}{\lambda}H_B(T-S),
$$
得完整 ordinary 位置式
$$
\boxed{
J(Q(T))=\frac{a^\sharp}{\lambda}(T-B)(T-S)^2
+\widetilde E_J(T).
}
\tag{20}
$$
每个误差系数真回 (5)、(8)、EQ 与 HB；没有在 S 加上 mean，也没有先假定该三次首项非零。首项由 (12) 和旧 $\lambda$ 支付。

齐次式 (20) 是
$$
J(Q(X,Y))=\frac{a^\sharp}{\lambda}\,Y^2a_Ba_S^2
+\widetilde E_J^{\,h}(X,Y).
\tag{21}
$$
所有 primitive 代表按实际帧固定。R 的两个 Y 因子来自真实次数，不是删除无穷远项。

## 7. 同图 HA/HC 旧单位给两个真实 J 值单位

这里精确使用 §1 所列两个已刊原理想身份：

- whole HA 排除在同一 e2 图支付 $H(A)$；
- $(I,H(B),H(C))=(1)$ 在本 HB 图支付 $H(C)$。

它们均非旧 W 图或 HBx0 专属单位。由
$$
H(T)=(T-B)(T-S)+H_B
$$
及原互异活动点，$A-S,C-S$ 也被普通支付。例如若
$1-i_AH(A)=\epsilon_A$，则
$$
1-(A-B)i_A(A-S)=\epsilon_A+i_AH_B.
\tag{22}
$$
C 同理。

物理尺度仍由同一 K 给出；准确来源是[一般 HB 两一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob a0acaaaa3fda4492a64e5d282d83830ed9047f46，§1(8)–(10)：
$$
r_A=\frac{k_{RA}}{k_{RB}},\qquad r_C=\frac{k_{RC}}{k_{RB}},\qquad
Q(A)=r_Ag_A,\quad Q(C)=r_Cg_C.
\tag{23}
$$
$r_A,r_C$ 为实际旧单位；没有把 Q(A) 与 gA 无比例混同。评价 (20)，得到
$$
\boxed{
\begin{aligned}
J(g_A)&=\frac{a^\sharp}{\lambda r_A}
(A-B)(A-S)^2+\widetilde E_J(A)/r_A,\\
J(g_C)&=\frac{a^\sharp}{\lambda r_C}
(C-B)(C-S)^2+\widetilde E_J(C)/r_C.
\end{aligned}}
\tag{24}
$$
主项全部由上述旧单位和 (12) 组成，故 $J(g_A),J(g_C)$ 在整个当前原图都是实际单位。逆误差正是 (24) 的最后一项乘主项的负逆，再接 (12)、(22) 的旧逆误差。

这只支付两个原线性泛函值；不支付 $J(g_1)$，也不支付任何 A/C mean 之外的泛函。

## 8. 双点实际 first germ 的完整导数关系

在当前 R 帧，原双点列是
$$
w_A=\kappa\,v(A)/k_{RA},\qquad
w_{A1}=\kappa\theta_A\,(v/k_R)'(A),
$$
其中 $\theta_A$ 是原 germ 比例的旧单位。置
$$
\kappa_A=k_R'(A)/k_{RA}.
$$
同一物理 Q 列准确给
$$
g_1=\frac{\theta_A}{r_A}
[Q'(A)-\kappa_AQ(A)].
\tag{25}
$$
这里的 value 加项不能删；没有将真实 first germ 换成自由简单点。

令
$$
\psi(T)=(T-B)(T-S)^2,\qquad
t_A=\frac1{A-B}+\frac2{A-S}-\kappa_A.
$$
(20)、(25) 直接给新线性关系的全部误差：
$$
\boxed{
\begin{aligned}
J(g_1)-\theta_A t_AJ(g_A)
=\frac{\theta_A}{r_A}\bigg[
\widetilde E_J'(A)
-\left(\frac1{A-B}+\frac2{A-S}\right)
\widetilde E_J(A)\bigg].
\end{aligned}}
\tag{26}
$$
只有 (22) 和原支撑差的逆，没有反演 $t_A$。此式服务后续真实双点 mean，不声称 first-germ 值非零。

## 9. 三个尚余活动 mean：全部是实际位置函数

对原活动元定义真实坐标
$$
\widehat v=\mathbf V^{-1}v.
$$
$n_A,e_A,e_C,g_A,g_1,g_C$ 始终是同一个原 Hermite/Gram 对象；$\mathbf V^{-1}$ 仅用旧行列式。定义三个具体标量
$$
\boxed{
\begin{aligned}
\mathcal M_{A0}&=\mathcal B(\widehat n_A,\widehat g_A),\\
\mathcal M_{A1}&=\mathcal B(\widehat e_A,\widehat g_A)
+\mathcal B(\widehat n_A,\widehat g_1),\\
\mathcal M_C&=\mathcal B(\widehat e_C,\widehat g_C).
\end{aligned}}
\tag{27}
$$
(15) 已将这些行的全部系数显示，不能把带帽列作为新的自由参数。它们直接由 K、真实支撑和 germ、(1) 的实际基及原尺度计算定义。

令 $\mathcal B_{\mathcal E}=D^2\mathcal E_{\rm geo}$。已刊全部 mean 极式在未取商环给
$$
\boxed{
\begin{aligned}
\rho m\mathcal M_{A0}
&=\frac d2E_0-\mathcal B_{\mathcal E}(\widehat n_A,\widehat g_A),\\
\rho m\mathcal M_{A1}
&=\frac{aE_0+dE_1}{2}
-\mathcal B_{\mathcal E}(\widehat e_A,\widehat g_A)
-\mathcal B_{\mathcal E}(\widehat n_A,\widehat g_1),\\
\rho m\mathcal M_C
&=\frac c2E_C-\mathcal B_{\mathcal E}(\widehat e_C,\widehat g_C).
\end{aligned}}
\tag{28}
$$
这三条的每个乘子都有原来源。反向由同式及旧 $\rho m,d,c$ 恢复 E0、E1、EC，包括双点的 aE0 混合项。

为明确它们是实际位置行，例如记
$\widehat e_C=(\eta_0,\eta_1,\eta_2,\eta_3)$，
$F_C^*=F^*(C)$、$H_C=H(C)$。则 (15)、(23) 精确给
$$
\begin{aligned}
r_C\mathcal M_C={}&-2\tau_0^2\eta_1F_C^*\\
&-v_N\{(\eta_0-B\eta_1)(C-S)H_C
+(C-B)F_C^*(\eta_2-S\eta_3)\}\\
&+2u_NC_{\rm coef}\,\eta_2\,C\,H_C
+\mathcal B(\widehat e_C,\varepsilon_Q(C)).
\end{aligned}
\tag{29}
$$
这里 $C_{\rm coef}$ 明确指 (1) 四次余系数 C，另一个 C 是实际活动参数；未将两者混同。A 两行同样按 (15)、(23)、(25) 直接写出，(27) 已固定其完整表达式及原标签。

### 9.1 B mean 的原回返，不另加自由约束

原
$$
e_B=\gamma^{-1}(v_3^*-\beta_s\mathbf1-E_v),\qquad
g_B=F_B(Bv_0+v_1)+\delta_g.
$$
由 (14) 的实际极式，
$$
\mathcal B(\widehat{v_3^*-\beta_s\mathbf1},
\,\widehat{Bv_0+v_1})=0
$$
字面成立。故
$$
\begin{aligned}
\mathcal B(\widehat e_B,\widehat g_B)
=\gamma^{-1}\bigl[
&\mathcal B(\widehat{v_3^*-\beta_s\mathbf1},\widehat{\delta_g})\\
&-\mathcal B(\widehat E_v,\widehat g_B)\bigr].
\end{aligned}
\tag{30}
$$
右端全部为原误差。再由
$$
\frac b2E_B
=\rho m\mathcal B(\widehat e_B,\widehat g_B)
+\mathcal B_{\mathcal E}(\widehat e_B,\widehat g_B)
$$
完整恢复原 B mean。这不是在后继模型中无来源地删除 EB。

原零点 $E_Z$ 仍须保留；它与真实五列 confluent 左逆一起恢复全部六个原 mean 梯度。没有把 E_Z 换成 $E(Q(R))$ 或 $E(Q(S))$。

## 10. 同一完整位置输入与其精确限制

在前稿全部 P/位置/尺度/剪切图条件保留后，本篇可以用：

1. (16) 的九个实际二次系数差；
2. (27) 的三个真实活动 mean 行；
3. 原零点 $E_Z$；

替代原 N 与 mean 部分，所有方向由 (17)–(18)、(28)、(30) 和已刊原五列左逆返回。这个呈示不包含待挑选的二次标量；实际 K、整 A²、原 P 全部系数、相位整个二次代数和旧开放条件仍必须同时施加。

(13) 与 (24) 是这个完整图的新普通单位后果，不给全部位置有限性或整图空性。单独三行 (27) 也绝不等同于完整临界图。

R/A/B/C/Z 原先在无穷远时，先按实际 $K_M=S_M^{\mathsf T}KS_M$、Sym5 和 (25) 的 germ/value 运输。所有活动点因 R 与它们分离，在当前 R 适配帧可有限表示；两类 R 图由原 primitive 覆盖保全。真实平移和 pencil 剪切只变坐标，不把某个固定数值 K 的端点排除外推全图。

未倒 $\alpha_s,\beta_s,t_A$ 或任何尚余位置首项。未增加 R、S mean。非整零 marked 三次、e1 与跨层 nil 仍保持各自原范围。数学程序执行次数继续为 0。
