# unit211：整个单 B 余根零均值图的原五次极式、六个 Hermite 条件与普通单位排除

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯手证明；数学程序执行 0 次。** 本文继续同一固定原 $K$、真实活动除子 $2A+B+C$、光滑 $(1,4)$、原单位点在曲线上、准确 $e=2$ 的图，并施加
$$
H(B)=0,\qquad x=\tau(g_B)=0.
$$
这里的 $H$、$g_B$、原迹及全部物理尺度都与既刊来源相同。

本文证明这个**整个 HBx0 图的原临界理想为单位理想**。新的证明取真实最高三次在 $g_B$ 处的线性极式，得到一个五次截面。原最高梯度及已付真实 B 切向使它满足 $R+B^3+S^2$ 的六个 Hermite 条件。一个显示的普通 Hermite 逆把它的全部系数返入原理想；固定 $K$ 下的实际 $Z$ 评价再返回 $P_B$，后者是同图已付原单位。

整条链使用原完整 $P$ 系数、已刊原 $P/N$ 的 B 一 jet、真实 B mean 与 residual 来源。S 处使用完整最高梯度的一 jet，R 处使用真实单位方向和原 $k(R,Z)$。本文只闭合上述 HBx0 图，其他 HB/HC 或整个 e2 的后续覆盖须分别按其原范围处理。

## 1. 准确来源与普通底环

使用下列已经完成的同图原来源。

1. [正确 Lambda 单位及真实 B 切向恢复](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，blob **a364c1bc9af2161cd1ed40bdda5d0f8878e63260**，4022，§10，特别是 (42)–(45)。只使用这个正确修订。
2. [真实二 jet、负半权及 marked 二次分离](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，blob **1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0**，4030，§1–2 及 §6。其 $H(R)$ 单位来自 [原接触分类及精确二重图](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob **4f4261aa4a1ffd99e6313e23381f521b56f47685**，§2(8)(13)。
3. [真实 B 一 jet、固定 K 位置式及 marked S 极式](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，blob **378c4f3b783767d417447091d25bb8c29ba2afe1**，4035。本文准确使用其 §1(1)–(4) 的原列与共同尺度、§2(6)–(9) 的可逆一 jet 矩阵，以及 §5(23)–(24) 的真实 ruling 和两项完整 S 误差。
4. [原 R/Z 双三次、完整有序图及四位置运输](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，blob **394ab47f22ba38224dde9e81e7227b3410bb6d2e**，4041，§1 及其完整有序图和实际 $K$ 运输。
5. [完整原 N/mean 六 Gram 逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，3970，用于原活动 mean、$J_B$ 及真实四列的同图来源。

在原几何定义环中，仅局部化上述论文已经按原理想支付的单位。记原完整临界理想为 $I_{\rm phys}$，并把 $H(B)$、$x$ 加入当前面理想 $\mathcal I$。原迹定义 $\tau(1)=1$、真实 Gram/列定义、实际尺度及 germ 定义始终保留。

为使新式清楚，允许先在已刊原恢复等式的商中写恒等式；这些等式均已有普通原标签，属于 $\mathcal I$。本文对新的 P 值、导数、B 切向、S ruling 和 R 值全部显示误差。任一显示恒等式在该商中得到的理想成员，按旧标签代回即是未取商原环中的普通成员。这里没有取根基、约化底环或假设底环为域。

当前实际 Frobenius 代数为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad
\tau(X)=aX_0+X_1+bX_B+cX_C,\quad a+b+c=1.
\tag{1}
$$
原 $p=d=1$ 规范下
$$
g=g_B=(1,s,0,l),\qquad z=l-1,\qquad
a=c(z^2-1),\quad s=-czl
\tag{2}
$$
模已刊普通恢复源成立。$1=(1,0,1,1)$ 是全单位，$e_B=(0,0,1,0)$ 是简单 B 幂等元，$n_A=(0,1,0,0)$，并记
$$
e=1-e_B=(1,0,0,1).
$$
$e_B$ 不表示二阶矩；本文另记 $e_2=\tau(g^2)$。

将原平均向量记为 $\mathbf d$，$f=\tau(\mathbf d)/2$。实际线性泛函与 B mean 是
$$
J_B=\frac12\tau(\mathbf d g)-fx,\qquad
E_B=e_2-2x^2-4J_B .
\tag{3}
$$
同一 $H(B)=0$ 的原 residual 来源及真实活动 mean 已给 $J_B,E_B\in\mathcal I$；当前 $x$ 本来就是面源。因此 $e_2\in\mathcal I$。本证明保留 (3) 的完整差，而不把 $e_2=0$ 当成新自由假设。

## 2. 所有无穷远角色与同一个固定 K

取真实 R 适配帧，把 $R$ 写为 $[1:0]$，**同步运输原 $K$、全部列、尺度和 germ**。这一步是改变实际坐标，不是只移动点而保持原数值矩阵。

原齐次列及矩阵为
$$
v(X:Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T},
$$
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
\tag{4}
$$
若参数变换矩阵为 $M$，令 $S_M=\operatorname{Sym}^5M$ 按上述列次序作用，则
$$
K_M=S_M^{\mathsf T}K_0S_M,\qquad
K_M^{-1}=S_M^{-1}K_0^{-1}S_M^{-\mathsf T}.
\tag{5}
$$
所有后面的 $k(P,T)=v(P)^{\mathsf T}K_Mv(T)$ 都使用这同一 $K_M$。原完整 P/N 系数分别按 $\operatorname{Sym}^{15}M$、$\operatorname{Sym}^{10}M$ 及共同尺度的原单位运输，故系数理想普通双向不变。对新参数 T 求导时，M、所有支撑数据和共同尺度均固定。

这里固定矩阵逆是普通有理常数操作。具体地，对任意列 $y=(y_0,\ldots,y_5)^{\mathsf T}$，$K_0u=y$ 的唯一解由
$$
\begin{aligned}
u_2&=y_4/5+y_5,&
u_3&=(y_0-y_1)/32,\\
u_1&=-(y_3+4u_2+8u_3)/32,&
u_0&=-y_5-u_1,\\
u_4&=(y_2-54u_2+4u_3)/5,&
u_5&=5u_4-y_0
\end{aligned}
\tag{6}
$$
给出。因此 (5) 没有新的位置分母或参数头。

R 的两个标准开图可以明确取
$$
R=[r:1]:\quad M=\begin{pmatrix}r&-1\\1&0\end{pmatrix},
\qquad
R=[1:r]:\quad M=\begin{pmatrix}1&0\\r&1\end{pmatrix}.
\tag{7}
$$
两矩阵行列式均为 1。原 A、B、C、Z 与 R 的差是已付单位；4030 的真实 marked 根 S 也与 R 分离。因此这些点在相应 R 帧内都有限，纵使某一个在原固定坐标中位于无穷远。各列的代表改变及 germ 链式因子均按同一真实单位运输。

以下写 $v(T)=(1,T,\ldots,T^5)^{\mathsf T}$、$v(R)=e_5$，以及 $k_{PQ}=k(P,Q)$。原实际四活动向量为
$$
w_A=\frac{\kappa v(A)}{k_{RA}},\quad
w_{A,1}=\kappa\theta_A(v/k_R)'_A,\quad
w_B=\frac{\kappa v(B)}{k_{RB}},\quad
w_C=\frac{\kappa v(C)}{k_{RC}}.
\tag{8}
$$
$\kappa,\theta_A,k_{RA},k_{RB},k_{RC}$ 均有旧原单位来源。导数中的 $k_R$ value 项完整保留。设
$$
\omega_B=k_{RB}/\kappa,\quad
Q_i(T)=K_M(w_i,v(T))/\omega_B,\quad
U(T)=\gamma_Z k(Z,T)/\omega_B.
\tag{9}
$$
于是 $Q(B)=g$、$U(B)=U_B$，且
$$
\upsilon(T):=\frac{U(T)}{U_B}=\frac{k(Z,T)}{k_{BZ}},\qquad
\upsilon(B)=1.
\tag{10}
$$
原 $U_B$ 单位及实际零列尺度支付 $k_{BZ}$。原 $U(R)=0$ 的普通来源准确返回 $k_{RZ}$。

从 (8) 逐项评价 R，得到字面恒等式
$$
Q(R)=\frac{\kappa}{\omega_B}\,1,\qquad
\upsilon(R)=\frac{k_{RZ}}{k_{BZ}}.
\tag{11}
$$
双活动 germ 坐标在第一式为零，因为 $(k_R/k_R)'_A=0$。第一式没有使用 R 处 mean。

## 3. 新的真实五次极式

完整原最高源在共同尺度 (9) 下为
$$
F_P(T)=P(Q(T))+\rho U(T)^3,\qquad
P(X)=\frac12\tau(X^3)-\frac32\tau X\,\tau(X^2)+(\tau X)^3 .
\tag{12}
$$
这是原最高系数梯度的单位倍。$\rho$ 保原定义；本文不反演它。全部 16 个 $F_P$ 系数仍在原理想中。它们在任何真实点的值与参数导数都是普通系数组合。例如
$$
F_P^{(j)}(T_0)=
\sum_{i=j}^{15}i(i-1)\cdots(i-j+1)[T^i]F_P\,T_0^{\,i-j}.
\tag{13}
$$
因此 S 处的一 jet 是现有完整原系数的评价，并非新增 S mean。

由 $\tau(1)=1$，
$$
P(X+t1)=P(X),\quad DP(X)[1]=0,\quad
D^2P(X)[1,Y]=D^3P[1,Y,Z]=0.
\tag{14}
$$
记 $P_B=P(g)$，定义实际五次截面
$$
\boxed{\mathcal L(T)=DP(g)[Q(T)]-3P_B\upsilon(T).}
\tag{15}
$$
$Q$、$U$ 都是原五次列，故 $\deg\mathcal L\le5$。$DP(g)$ 对正在求导的参数 T 固定。它不是新的自由线性泛函。

齐次 Euler 和 (10) 给
$$
\boxed{\mathcal L(B)=0}
\tag{16}
$$
字面成立。由 (11)、(14)，其五次首系数为
$$
\boxed{a_5:=[T^5]\mathcal L
=-\frac{3P_B}{k_{BZ}}\,k_{RZ}\in\mathcal I.}
\tag{17}
$$
这是 R 处 Hermite 值的完整原误差。

## 4. 原 B 一 jet 与二 jet 的全部新误差

设
$$
\beta=U'(B)/U_B,\qquad
Z_1=Q'(B)-\beta g .
\tag{18}
$$
beta 对曲线参数取常数。原固定核自极及其一阶自极使 $(Z_1)_B=0$。按实际四坐标，唯一写成
$$
Z_1=\alpha e+u g+\delta n_A,\qquad
u=\frac{(Z_1)_C-(Z_1)_A}{z},\quad
\delta=(Z_1)_1-su,\quad
\alpha=\frac{l(Z_1)_A-(Z_1)_C}{z}.
\tag{19}
$$
把 $\zeta=u g+\delta n_A$，则 $Q'(B)=\beta g+\alpha e+\zeta$。

为准确说明 $\zeta$ 的原来源，令
$$
\widehat F_{P,1}=(\partial-3\beta)F_P|_B,\qquad
\widehat F_{N,1}=(\partial-2\beta)F_N|_B.
$$
这里 $F_N=N(Q)+\rho mU^2$ 是同一真实完整第二梯度。4035 §2 的原可逆矩阵为
$$
\binom{\widehat F_{P,1}}{\widehat F_{N,1}}
=
\begin{pmatrix}
3P_B&3/2\\
2N_B&N_B/P_B+\Lambda/(2lz)
\end{pmatrix}
\binom u\delta,
\tag{20}
$$
模已经逐项给出普通标签的 $x,e_2,J_B$ 及原恢复差成立。它的显示逆是
$$
\boxed{
\delta=\frac{2lz}{3P_B\Lambda}
(3P_B\widehat F_{N,1}-2N_B\widehat F_{P,1}),\qquad
u=\frac{\widehat F_{P,1}-(3/2)\delta}{3P_B}.
}
\tag{21}
$$
所有分母为 4022 的实际原单位。故 $\zeta$ 的每个坐标都属于原理想；这使用完整原一 jet，没有把 $Z_1$ 改成自由切向。

接下来直接给新二 jet 的未取商差。由 (12)，
$$
\boxed{
\mathcal L'(B)=F_P'(B)-3\beta F_P(B)=\widehat F_{P,1}.
}
\tag{22}
$$
定义
$$
\mathcal A_{B2}
=D^2P(g)[Q'(B),Q'(B)]-6\beta^2P_B.
$$
完整链式法则准确给
$$
\boxed{
\mathcal L''(B)=F_P''(B)
-\{3\upsilon''(B)+6\beta^2\}F_P(B)-\mathcal A_{B2}.
}
\tag{23}
$$
(19) 与三次齐次性进一步给
$$
\begin{aligned}
\mathcal A_{B2}={}&
4\beta\alpha\,DP(g)[e]
+\alpha^2D^2P(g)[e,e]\\
&+2D^2P(g)[\beta g+\alpha e,\zeta]
+D^2P(g)[\zeta,\zeta].
\end{aligned}
\tag{24}
$$
原 B 坐标 $g_B=0$ 和幂等元 $e_B^2=e_B$ 使
$$
\boxed{
DP(g)[e]=\frac{3b}{2}(e_2-2x^2)
=\frac{3b}{2}(E_B+4J_B),\qquad
D^2P(g)[e,e]=3b(2b-1)x.
}
\tag{25}
$$
可直接由 (12) 微分得到：用平移不变性把方向 $e$ 换为 $-e_B$，再用 $\tau(e_B)=b$、$ge_B=0$。所以 (24) 的全部项都有 $E_B,J_B,x$ 或 $\zeta$ 的普通来源。这里无需反演 $2b-1$ 或其他新权重头。

如改写成既刊固定 beta 的 covariant 二 jet，置
$$
\widehat F_{P,2}=(\partial-3\beta)^2F_P|_B,\qquad
u_2=(\partial-\beta)^2U|_B .
$$
那么同一个未取商身份为
$$
\boxed{
\mathcal L''(B)=
\widehat F_{P,2}+6\beta\widehat F_{P,1}
-\frac{3u_2}{U_B}F_P(B)-\mathcal A_{B2}.
}
\tag{26}
$$
因为 $u_2/U_B=\upsilon''(B)-\beta^2$，(26) 与 (23) 完全相同。特别地，$\beta$、一 jet 以及 $\zeta$ 误差没有在 covariant 写法中丢失。

于是
$$
\boxed{
\mathcal L(B),\quad \mathcal L'(B),\quad \mathcal L''(B)
\ \in\mathcal I .
}
\tag{27}
$$

## 5. marked S 的两个 Hermite 条件来自完整最高梯度

准确 e2 及 4030 的实际最高系数单位允许将 $H$ 首一化。写
$$
H(T)=T^2+h_1T+h_0,\quad S=-h_1-B,\quad h=B-S .
$$
于是
$$
H(S)=H(B),\qquad h=H'(B)
\tag{28}
$$
都是普通定义身份。4030 §2 的原自极式给
$$
F(B)+H'(B)\,\varepsilon_B(B\mathbf e_2+\mathbf e_3)=0
\tag{29}
$$
模其显示的原 $H(B)$、value 误差成立；原 $\operatorname{Res}(F,H)$ 在 B 评价支付 $F(B)$，所以 (29) 显示支付 $h$。没有在非约化底环上凭“简单根”口头选 S。

同一实际 ruling 基有
$$
Q(T)=TF(T)1+F(T)\mathbf e_1
+TH(T)\mathbf e_2+H(T)\mathbf e_3,
$$
$$
U(T)=\tau_0F(T)+H(T)L_2(T).
\tag{30}
$$
$F$ 四次、$H$ 二次。这个基与原四活动列之间的普通可逆变换在上述来源已经完成。置
$$
r=\frac{F(S)}{F(B)},\qquad \sigma=(S-B)F(S).
\tag{31}
$$
由原 $\operatorname{Res}(F,H)$ 的 Bézout 恒等式在 S 评价及 (28)，$F(S)$ 和 $r$ 均为原单位。$r$ 是同一个真实比值，不是某个新选根的比例。

定义完整两项误差
$$
\epsilon_S=Q(S)-rg-\sigma1,\qquad
\epsilon_u=\upsilon(S)-r.
$$
从 (30) 字面得到
$$
\boxed{
\begin{aligned}
\epsilon_S={}&H(S)(S\mathbf e_2+\mathbf e_3)
-rH(B)(B\mathbf e_2+\mathbf e_3),\\
U_B\epsilon_u={}&H(S)L_2(S)-rH(B)L_2(B).
\end{aligned}}
\tag{32}
$$
故它们全部属于原 $\mathcal I$，且保留 $H(B)$ 的完整厚度。

由 (14) 和 Euler，
$$
\boxed{
\mathcal L(S)=DP(g)[\epsilon_S]-3P_B\epsilon_u .
}
\tag{33}
$$
对于一阶值，记实际 $Q'_S=Q'(S)$，以及
$$
\mathcal E_{{\rm grad},S}
=rD^2P(g)[\epsilon_S,Q'_S]
+\frac12D^3P[\epsilon_S,\epsilon_S,Q'_S].
\tag{34}
$$
因为 P 沿全单位平移不变、其导数是二次多项式，
$$
DP(rg+\sigma1+\epsilon_S)[Q'_S]
=r^2DP(g)[Q'_S]+\mathcal E_{{\rm grad},S}.
$$
代入完整 $F_P'(S)$，得到未取商恒等式
$$
\boxed{
\begin{aligned}
r^2\mathcal L'(S)={}&F_P'(S)
-3r^2\upsilon'(S)F_P(B)-\mathcal E_{{\rm grad},S}\\
&-3\rho U_B^3\epsilon_u(2r+\epsilon_u)\upsilon'(S).
\end{aligned}}
\tag{35}
$$
这里的最后一项保留了 $U(S)-rU_B$ 的全部平方差；(34) 保留真实 ruling 向量的全部二阶 Taylor 误差。每一项均来自完整原最高系数、B 值或 (32)，只除已付 $r$、$U_B$。

因此
$$
\boxed{\mathcal L(S),\quad\mathcal L'(S)\in\mathcal I.}
\tag{36}
$$
这一步没有使用 S 的 mean、原平均向量在 S 的自由评价，或任何新曲率变量。4035 曾用 S 的完整 P/N 一 jet 组合恢复一个 N 极式；(35) 是此处把 S 的最高一 jet 单独接到同一个五次极式的新作用。

## 6. 显示的六条件 Hermite 普通逆

令
$$
X=T-B,\qquad Y=T-S=X+h,\qquad h=B-S\in\mathscr R^\times.
$$
对任意次数至多 5 的多项式 $L(T)$，记
$$
a_5=[T^5]L,\quad a_0=L(B),\quad a_1=L'(B),\quad
a_2=L''(B)/2,\quad s_0=L(S),\quad s_1=L'(S).
$$
定义六个固定普通插值多项式
$$
\begin{aligned}
H_R&=X^3Y^2,\\
H_{B,0}&=Y^2(h^{-2}-2h^{-3}X+3h^{-4}X^2),\\
H_{B,1}&=Y^2(h^{-2}X-2h^{-3}X^2),\\
H_{B,2}&=Y^2h^{-2}X^2,\\
H_{S,0}&=X^3(-h^{-3}-3h^{-4}Y),\\
H_{S,1}&=-X^3h^{-3}Y .
\end{aligned}
\tag{37}
$$
则在任意交换 $\mathbb Q$-底环上，字面有
$$
\boxed{
L=a_5H_R+a_0H_{B,0}+a_1H_{B,1}
+a_2H_{B,2}+s_0H_{S,0}+s_1H_{S,1}.
}
\tag{38}
$$
证明：$H_R$ 首一五次，其余次数至多四。B 处前三个 Taylor 系数来自
$$
(h+X)^{-2}\equiv h^{-2}-2h^{-3}X+3h^{-4}X^2\pmod{X^3};
$$
S 处前两个系数来自
$$
(Y-h)^{-3}\equiv-h^{-3}-3h^{-4}Y\pmod{Y^2}.
$$
因此两边差同时在 $(X^3)$ 和 $(Y^2)$ 中。$h$ 为单位使两理想互素；它们的交为 $(X^3Y^2)$。差的次数至多四，首一长除便使差字面为零。这里的取消只用首一多项式，在有零因子或幂零元的底环上同样有效。

将 (17)、(22)–(27)、(33)–(36) 代入 (38)，得到
$$
\boxed{[T^i]\mathcal L\in\mathcal I\quad(0\le i\le5).}
\tag{39}
$$
$R+B^3+S^2$ 的总长度正好为六。R 项是实际五次首系数 (17)，并没有把 $L$ 的五次头默认为零后少记一个原源。

更具体地，若 $\mathfrak T$ 是任意底环线性泛函于六维五次系数空间，(38) 给
$$
\mathfrak T(\mathcal L)=
a_5\mathfrak T(H_R)+a_0\mathfrak T(H_{B,0})
+a_1\mathfrak T(H_{B,1})+a_2\mathfrak T(H_{B,2})
+s_0\mathfrak T(H_{S,0})+s_1\mathfrak T(H_{S,1}).
\tag{40}
$$
这已经是固定、显式的普通回乘公式；没有计算理想基或仅凭几何点个数推零。

## 7. 实际 Z 泛函返回原单位

在同一 R 帧定义齐次五次泛函
$$
\ell_Z(X,Y)=
\frac{(X-AY)^2(X-BY)(X-CY)Y}
{(Z-A)^2(Z-B)(Z-C)}.
\tag{41}
$$
把其升幂系数视为作用于六列 $v(X:Y)$ 的行。分母仅为原不同活动点和零点之间已付的位置差。准确有
$$
\ell_Z(v(Z))=1,\quad
\ell_Z(v(A))=\ell_Z(v'(A))=\ell_Z(v(B))=\ell_Z(v(C))=0.
\tag{42}
$$
所以从 (8)，包括完整 $-k'_R(A)$ value 项在内，
$$
\ell_Z(w_A)=\ell_Z(w_{A,1})=\ell_Z(w_B)=\ell_Z(w_C)=0.
\tag{43}
$$
该泛函由原真实 $A^2BCZ$ 构造；不需要假设一个自由 Gram 的列秩。

对任意五次截面 $L$，令 $\operatorname{coef}L$ 按 $(1,T,\ldots,T^5)$ 次序组成列，并取
$$
\mathfrak T(L)=\ell_Z K_M^{-1}\operatorname{coef}L.
\tag{44}
$$
(5)–(7)、(41) 已列明其全部分母。由 (9)，$\operatorname{coef}Q_i=K_Mw_i/\omega_B$；由 (10)，
$$
\operatorname{coef}\upsilon=K_Mv(Z)/k_{BZ}.
$$
故 (15)、(42)–(43) 直接给
$$
\boxed{\mathfrak T(\mathcal L)=-\,\frac{3P_B}{k_{BZ}}.}
\tag{45}
$$
这个等式保留真实 K、实际活动尺度、双活动 germ 和真实零列。其四个活动项逐项为零，剩下的非零项不是自由线性条件或支集秩推断。

由 (39) 或更具体的 (40)，左边属于 $\mathcal I$。因此原 $P_B$ 属于 $\mathcal I$。为将最终单位写成完整普通式，保留
$$
\epsilon_a=a-c(z^2-1),\qquad \epsilon_s=s+czl .
$$
原真实二重点乘法给
$$
\tau(g^3)=a+3s+cl^3=clz^2+\epsilon_a+3\epsilon_s.
$$
于是未取商恒等式
$$
\boxed{
2P_B-clz^2=\epsilon_a+3\epsilon_s-3xe_2+2x^3.
}
\tag{46}
$$
右边是已刊原恢复与当前 x 面的普通组合。旧 $c,l,z$ 均是同图原单位。合 (45)、(46)，得到最终显示的常数返回
$$
\boxed{
1=
-\frac{2k_{BZ}}{3clz^2}\,\mathfrak T(\mathcal L)
-\frac{\epsilon_a+3\epsilon_s-3xe_2+2x^3}{clz^2}.
}
\tag{47}
$$
再把 (40)、(17)、(22)–(26)、(32)–(35)、(21) 依次代入，便给出 (47) 到原完整 P 系数、原 B P/N 一 jet、真实 B mean/residual、$H(B)$、$x$ 以及全部原定义/恢复源的有限普通回乘。

原单位 $P_B$ 在这里也有 (46) 的自足来源。没有用未知参数头、范数或新无零断言来制造最后的逆。

## 8. 全图、无穷远与厚度回升

在每个 R 适配图中，(47) 是含幂零底环上的普通单位恒等式。其分母仅为：

- 原公共规范与实际列/germ 单位，包括 $\omega_B,\kappa,\theta_A$；
- 同图旧 $c,l,z,P_B,\Lambda,U_B,k_{RA},k_{RB},k_{RC},k_{BZ}$；
- 原无基点 Bézout 支付的 $F(B),F(S)$ 及 $r=F(S)/F(B)$；
- 原真实 B 自极一 jet 支付的 $h=B-S$；
- 原活动及零点差 $(Z-A),(Z-B),(Z-C)$；
- 固定有理常数和 R 标准图坐标。

这些都是已经有原普通来源的单位，或用于覆盖原射影参数的标准坐标。后发 $b=b_*$、N 三 jet 位置式以及特定权重边界不是本证的前提。

两个 R 标准图覆盖全部 primitive R。若在一个共同仿射代表环中需要显式合成，设 $uR_0+vR_1=1$。清两图公式的标准图分母后，分别得到 $R_0^N,R_1^M\in\mathcal I$；展开
$$
1=(uR_0+vR_1)^{N+M-1}
\tag{48}
$$
的每个单项式都含 $R_0^N$ 或 $R_1^M$。这给普通全图返回，不通过约化点集或跨层分解。实际旧单位的付款源按其既刊恒等式同样乘回。明确地，若清分母后得 $u^N\in\mathcal I$，旧付款给 $1-uv\in\mathcal I$，则
$$
1=(uv)^N+(1-uv)\sum_{j=0}^{N-1}(uv)^j\in\mathcal I.
\tag{48a}
$$
有限个旧单位依次使用此差幂身份即可；并不需要局部化映射单射。

原坐标中 A、B、C、Z 或 S 位于无穷远时，(7) 及相应实际列尺度把它们完整送入同一个有限 R 帧；(5) 同时运输 K。原 R 位于无穷远的情形本就在第二图。对整 H，S 由 (28) 唯一、普通恢复，没有选择一个复根；H 的所有底环厚度都沿 (32)、(35)、(38) 保留。

因此在本文准确原范围内，
$$
\boxed{I_{\rm phys}+(H(B),\,\tau(g_B))=(1).}
\tag{49}
$$
整个单 B 余根零均值图为空，且结论是原普通理想结论。本文不把外部 R 或 S 的 mean 加入原系统，也不把这一图的付款迁移到尚未建立同图来源的其他分支。

## 9. 核验与执行记录

本文所有推导均为纯手证明。固定 K 的普通逆 (6)、B 二 jet 的完整误差 (23)–(26)、S 梯度的完整 Taylor/平方差 (34)–(35)、Hermite 逆 (37)–(40) 及最后原列返回 (45)–(47) 均为显示的有限恒等式。

stable_kernel_return 独立纯手核了本文 (35) 的显示中央三次 Taylor/平方差符号，以及 (37)–(38) 在任意含幂零底环上的 Hermite 通式；其核验范围不扩大为原位置、旧单位或本文全篇来源审核。根代理另行负责完整正文及原来源核对与实际发布。

没有调用数学程序，没有新 FIRST，没有继续任何旧冻结计算尾，也没有把可重现的系数载荷写入本文。
