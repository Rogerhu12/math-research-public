# unit211：一般单 B 余根的两条原一 jet、均值与固定 K 齐次位置配对

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇在同一个精确 e2 原图的整个 $H(B)=0$ 面工作，不加 $x_B=\tau(g_B)=0$。它把完整原最高梯度在两个真实余根的两条一 jet，与原 B mean 合成一条不含物理权重的新齐次位置呈示。所用 $\ell_2$ 单位已经发表，本篇不把该付款重新计作结论。

保留其余完整原 $P/N$、活动/confluent mean、真实尺度和全部几何条件后，原 B mean 可以普通双向地换为
$$
\boxed{
\bigl[\operatorname{coef}(a_Ra_A^2a_Ca_Z)\bigr]^{\mathsf T}
K^{-1}\operatorname{coef}(a_Ra_B^2a_S^2)=0.
}
\tag{1}
$$
这里 $S$ 是同一个整个二次 $H$ 在已标记真实根 $B$ 之外的根，不是任取一个复根。该关系不宣布位置有限或为空，也不将其它原条件自由化。

## 1. 准确旧来源与使用范围

本篇沿用同一固定核及实际四活动列：

- [精确二重 ruling 与接触分类](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，blob 4f4261aa4a1ffd99e6313e23381f521b56f47685，§2(13) 支付 $H(R)$，保留同一个真实 $R$。
- [同根三次与完整 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6，§6(13) 的 $F_0,H_0,\ell_2$ 都是旧单位，§6–7 保全部原系数。
- [第二原中心及 canonical quartic pencil](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85，§1 的四个真实列及 §7(31)–(34) 的完整普通换基。特别保留 quartic pencil 的实际无基点条件。
- [活动余根与 A–B、A–C 整碰撞排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，原审定 blob 8b0328b6863636c22d7c389dbd661994699b132d。准确使用该文 §2(9)、(12)、(15) 的无基点 Bézout、活动值和 $H'(B)$ 付款，以及 §3(17) 的原 $N$ 一次系数来源；本篇不借其碰撞排除扩大范围。
- [完整一般 N/mean 与十三相容式](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob a5be88d5ad766175a70d02ef6157b602a98308e7，§4 的真实 mean 及五列原恢复。

活动代数为
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R,
\qquad
\tau(v)=a v_0+d v_1+bv_B+cv_C,\quad a+b+c=1.
\tag{2}
$$
$d,b,c,\rho$ 为本原图的旧单位，不假设 $a$ 非零。全单位记为 $\mathbf1$，简单 B 幂等元记为 $e_B$。真实 B 行 $g=g_B$ 满足 $g_B=0$；其它 Gram 数不在本篇预付为单位。

使用同一原式
$$
P(v)=\tfrac12\tau(v^3)-\tfrac32\tau(v)\tau(v^2)+\tau(v)^3,
$$
$$
N(v)=\tfrac12\tau((\mathbf d-f)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2+\tfrac14\tau(vDv),
\qquad 2f=\tau(\mathbf d),\quad D\mathbf1=\mathbf d.
\tag{3}
$$
令 $x=\tau(g)$，并保
$$
J_B=DN(\mathbf1)[g]=\frac{\tau(\mathbf d g)-2fx}{2},
$$
$$
E_B=\tau(g^2)-2\tau(\mathbf d g)-2x^2+4fx.
\tag{4}
$$
$E_B$ 是原 B mean。全文没有使用任何外部 $R$ 或 $S$ mean。

全部环均允许幂零元素。所有下述分母来自这同一个已刊原单位局部化；条件单位只在明确的 $H(B)=0$ 图中使用，不迁移旧零均值图的 $p,q,f,\Lambda$。

## 2. 同一个真实 R 帧、固定 K 与一般 ruling

取真实 $R=[1:0]$ 的适配帧，同时运输原核、全部列及 germ。写
$$
v(X:Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
$$
原固定矩阵为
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
\tag{5}
$$
若参数变换为 $M$，令 $S_M=\operatorname{Sym}^5M$，则
$$
K=K_M=S_M^{\mathsf T}K_0S_M,\qquad
K^{-1}=S_M^{-1}K_0^{-1}S_M^{-\mathsf T}.
\tag{6}
$$
后面没有把移动后的点与未移动的数值 $K_0$ 混用。$K_0^{-1}$ 只有有理常数分母：对 $K_0u=y$，
$$
\begin{aligned}
u_2&=y_4/5+y_5,&u_3&=(y_0-y_1)/32,\\
u_1&=-(y_3+4u_2+8u_3)/32,&u_0&=-y_5-u_1,\\
u_4&=(y_2-54u_2+4u_3)/5,&u_5&=5u_4-y_0.
\end{aligned}
\tag{7}
$$

原单位点关系给实际四向量
$$
w_A=\frac{\kappa v(A)}{k_{RA}},\quad
w_{A,1}=\kappa\theta_A(v/k_R)'_A,\quad
w_B=\frac{\kappa v(B)}{k_{RB}},\quad
w_C=\frac{\kappa v(C)}{k_{RC}},
\tag{8}
$$
其中 $k_{PQ}=v(P)^{\mathsf T}Kv(Q)$。这些公式在一般 $H(B)=0$ 图已成立：value 列由 $K(w_i,v(R))=\kappa$ 恢复，dual 列由同一真实 germ 对该常数关系微分恢复。导数中的 $k_R$ value 项完整保留；没有使用 $x=0$。

设
$$
\omega_B=k_{RB}/\kappa,\qquad
Q_i(T)=K(w_i,v(T))/\omega_B,\qquad
U(T)=\gamma_Zk(Z,T)/\omega_B .
\tag{9}
$$
因此 $Q(B)=g$、$U(B)=U_B$，以及
$$
\upsilon(T)=U(T)/U_B=k(Z,T)/k_{BZ},\qquad
Q(R)=\frac{\kappa}{\omega_B}\mathbf1.
\tag{10}
$$
$\kappa,\theta_A,\omega_B,k_{RA},k_{RB},k_{RC},k_{BZ},U_B$ 都有原尺度或原活动值单位来源。$U(R)=0$ 的原来源保留，不能另加外部 mean。

将同一个实际二次 $H$ 除以其旧单位首项，写
$$
H(T)=T^2+h_1T+h_0,\qquad
S=-h_1-B,\qquad h=B-S=H'(B).
\tag{11}
$$
于是字面有
$$
H(S)=H(B),\qquad
H(T)=(T-B)(T-S)+H(B),\qquad H'(S)=-h.
\tag{12}
$$
旧活动导数身份给 $h$ 在 $H(B)=0$ 图内为单位。没有对一个未知判别式取逆；本活动根的原自极与无基点来源已经支付这条分离。

由旧同点可逆换基，选取四个实际常向量 $v_0,v_1,v_2,v_3$，其中 $v_0$ 是全单位 $\mathbf1$ 的旧单位倍，保
$$
Q_{\rm can}(T)=TF(T)v_0+F(T)v_1+TH(T)v_2+H(T)v_3,
$$
$$
U_{\rm can}(T)=\tau_0F(T)+H(T)L_2(T),
\qquad \deg F\le4,\quad \deg L_2\le2.
\tag{13}
$$
$F_4=[T^4]F,\tau_0,\ell_2=[T^2]L_2$ 为旧单位。精确运输时可以把这些取为定义；为显示完整回返，仍保
$$
E_Q=Q-Q_{\rm can},\qquad E_U=U-U_{\rm can}.
\tag{14}
$$
它们每个系数都是旧实际换基/值/germ 的普通恢复误差，不是新增自由列。下文每次出现它们都给出显示乘子。

固定旧 Bézout 身份 $I_FF+I_HH=1$。在 B、S 评价并用 (12)，它普通支付 $F(B),F(S)$。故
$$
r=\frac{F(S)}{F(B)}
\tag{15}
$$
是同一原面上的真实单位，不需增加 S mean。

## 3. 一般 B 的真实五次极式及完整 H 除法误差

保全部十六个原最高系数
$$
F_P(T)=P(Q(T))+\rho U(T)^3,\qquad P_B=P(g).
\tag{16}
$$
其任意点值或参数导数都是这些系数的普通组合。由 $\tau(\mathbf1)=1$，
$$
P(X+t\mathbf1)=P(X),\qquad DP(X)[\mathbf1]=0.
\tag{17}
$$
定义同一个真实五次
$$
\mathcal L(T)=DP(g)[Q(T)]-3P_B\upsilon(T).
\tag{18}
$$
令
$$
t_B=Bv_2+v_3,\quad
\delta g=E_Q(B),\quad\delta u=E_U(B).
$$
Euler 及 (13)–(14) 精确给
$$
3P_B=F(B)DP(g)[v_1]+H(B)DP(g)[t_B]+DP(g)[\delta g],
$$
$$
U_B=\tau_0F(B)+H(B)L_2(B)+\delta u.
\tag{19}
$$
因此普通标量
$$
D_0:=DP(g)[v_1]-\frac{3P_B\tau_0}{U_B}
$$
有完整误差
$$
\boxed{
D_0=\frac{
H(B)\{L_2(B)DP(g)[v_1]-\tau_0DP(g)[t_B]\}
+\delta u\,DP(g)[v_1]-\tau_0DP(g)[\delta g]}
{U_B}.
}
\tag{20}
$$
这里没有反任何 Gram 数或 $x$。

置
$$
\Psi(T)=TDP(g)[v_2]+DP(g)[v_3]
-\frac{3P_B}{U_B}L_2(T),
$$
$$
E(T)=F(T)D_0+DP(g)[E_Q(T)]-\frac{3P_B}{U_B}E_U(T).
\tag{21}
$$
逐项代入得到字面普通身份
$$
\boxed{\mathcal L=H\Psi+E,\qquad
[\!T^2\!]\Psi=\kappa_H:=-3P_B\ell_2/U_B.}
\tag{22}
$$
$E$ 的每个系数已经在 (20)–(21) 中返回 $H(B)$ 和原几何恢复误差。$\kappa_H$ 的头没有重新付款：$\ell_2$ 是上述旧单位，$P_B$ 由原 $F_P(B)$ 支付。更强地，全部所需逆可直接用旧单位写为
$$
\vartheta_H=\frac1{3\rho U_B^2\ell_2},\qquad
\boxed{\vartheta_H\kappa_H
=1-\frac{F_P(B)}{\rho U_B^3}.}
\tag{23}
$$
所以后面不必把 $\kappa_H$ 作为额外未知分母。

## 4. B、S 两条原一 jet 与二次插值

在 B 令 $\beta=\upsilon'(B)$。Euler 及 $Q(B)=g,\upsilon(B)=1$ 给
$$
\mathcal L(B)=0,\qquad
\boxed{\mathcal L'(B)=F_P'(B)-3\beta F_P(B).}
\tag{24}
$$
这在 $x\ne0$ 时完全一样。

写 $v_0=\lambda_0\mathbf1$，并置
$$
\sigma=\lambda_0F(S)(S-B),
$$
$$
\varepsilon_S=
E_Q(S)-rE_Q(B)+H(S)(Sv_2+v_3)-rH(B)(Bv_2+v_3),
$$
$$
\varepsilon_u=
\frac{E_U(S)-rE_U(B)+H(S)L_2(S)-rH(B)L_2(B)}{U_B}.
\tag{25}
$$
这些是 $H(B)$ 与原几何误差的显示组合；同一个实际 S 满足
$$
Q(S)=rg+\sigma\mathbf1+\varepsilon_S,\qquad
\upsilon(S)=r+\varepsilon_u.
\tag{26}
$$
由三次 Taylor 和平移不变性，定义
$$
E_{\rm grad,S}
=rD^2P(g)[\varepsilon_S,Q'(S)]
+\tfrac12D^3P[\varepsilon_S,\varepsilon_S,Q'(S)].
$$
则完整一 jet 身份为
$$
\boxed{
r^2\mathcal L'(S)=
F_P'(S)-3r^2\upsilon'(S)F_P(B)
-E_{\rm grad,S}
-3\rho U_B^3\varepsilon_u(2r+\varepsilon_u)\upsilon'(S).
}
\tag{27}
$$
所有误差项均普通回原；(27) 没有使用 $N(S)$ 或 $E(S)$。

由 (22) 在 B、S 微分，令
$$
\psi_B=\frac{\mathcal L'(B)-H(B)\Psi'(B)-E'(B)}h,
$$
$$
\psi_S=-\frac{\mathcal L'(S)-H(B)\Psi'(S)-E'(S)}h .
\tag{28}
$$
于是字面有 $\psi_B=\Psi(B),\psi_S=\Psi(S)$。在任何含幂零元素的基环上，至多二次的 $\Psi$ 都满足
$$
\boxed{
\Psi-\kappa_HH=
\frac{\psi_B(T-S)-\psi_S(T-B)}h-\kappa_HH(B).
}
\tag{29}
$$
这是有限次数的普通插值身份，只反已付 $h$，不依赖逐点根数。

因此置
$$
\mathcal E(T)=E(T)+H(T)
\left\{\frac{\psi_B(T-S)-\psi_S(T-B)}h-\kappa_HH(B)\right\}
$$
即得
$$
\boxed{\mathcal L=\kappa_HH^2+\mathcal E.}
\tag{30}
$$
(20)、(24)、(25)、(27)、(28) 逐条把 $\mathcal E$ 的全部六个系数返回原最高系数、$H(B)$ 及实际几何误差。此步骤甚至未使用原 B mean，也没有借零均值面的 $\Lambda$、$b^*$ 或 N 三 jet。

为避免少乘齐次因子，以下对任意仿射次数至多五的 $W$ 统一记
$\widehat W(X,Y)=Y^5W(X/Y)$；二次 $H$ 仍按二次齐次化。因此 (30) 的准确齐次式是
$$
\widehat{\mathcal L}=\kappa_H\,YH(X,Y)^2+\widehat{\mathcal E}.
\tag{30h}
$$
后面的 $\mathfrak B(\mathcal L)$、$\mathfrak B(\mathcal E)$ 均指这些五次齐次化；没有只在其中一侧补乘 $a_R$。

## 5. 原 B mean 的准确极式与完整 N 一次来源

因 $g_B=0$ 且 $\tau(e_B)=b$，直接微分 (3) 的三次给
$$
DP(g)[e_B]=-\frac{3b}{2}\tau(g^2)+3b x^2.
$$
结合 (4)，得到不加 $x=0$ 的字面身份
$$
\boxed{DP(g)[e_B]=-\frac{3b}{2}(E_B+4J_B).}
\tag{31}
$$

这里 $J_B$ 必须回到完整原 N，不能把它当成额外 mean。为保全部比例，令
$$
Q(R)=\kappa_Q\mathbf1,\quad
\kappa_Q=\kappa/\omega_B,\quad v_0=(\kappa_Q/F_4)\mathbf1.
$$
在 (13) 四向量坐标中，以 $n_{ij}$ 记原 $N$ 的二次系数，故 $n_{00}=0$。在 R 的真实局部参数 $Y$ 中设
$$
J_R^N=[Y]\{N(Q(1,Y))+\rho mU(1,Y)^2\}.
$$
原恢复误差的完整一次系数为
$$
E_R^N=[Y]\left\{
DN(Q_{\rm can})[E_Q]+N(E_Q)
+\rho m(2U_{\rm can}E_U+E_U^2)\right\}_{(1,Y)}.
\tag{32}
$$
由于 $U_{\rm can}(1,Y)$ 有因子 $Y$，准确有
$$
\boxed{
J_B=
\frac{F(B)}{\kappa_QF_4}(J_R^N-E_R^N)
+\frac{F_4}{\kappa_Q}H(B)(Bn_{02}+n_{03})
+DN(\mathbf1)[\delta g].
}
\tag{33}
$$
这正是旧活动余根稿 §3(17) 在当前真实尺度下的完整误差版。所有分母是原单位；右边第一项是完整原 N 的指定系数，其余均回原几何误差和 $H(B)$。

## 6. 固定 K 的 B 隔离泛函与纯位置式

在当前 R 帧全部 A、B、C、Z 都有限。定义齐次五次
$$
\eta_B(X,Y)=
\frac{(X-AY)^2(X-CY)(X-ZY)Y}
{(B-A)^2(B-C)(B-Z)}.
\tag{34}
$$
其分母只含原互异支持差。它满足
$$
\eta_B(v(A))=\eta_B(v'(A))=\eta_B(v(C))
=\eta_B(v(Z))=0,\qquad \eta_B(v(B))=1.
\tag{35}
$$
在 (8) 的真实 germ 中，value 加项和导数项都被 (35) 杀掉，没有遗漏 $(k_R^{-1})'_A$。

对任一五次 $W$，定义普通线性读数
$$
\mathfrak B(W)=
\operatorname{coef}(\eta_B)^{\mathsf T}K^{-1}\operatorname{coef}(W).
\tag{36}
$$
系数全部按 $(Y^5,XY^4,\ldots,X^5)$ 排列。由 (8)–(10) 和 (35)，直接逐列得到
$$
\boxed{
\mathfrak B(\mathcal L)
=\frac{\kappa}{\omega_Bk_{RB}}DP(g)[e_B].
}
\tag{37}
$$
尤其 $\mathcal L$ 中的 U 项被真正的 $v(Z)$ 零值杀掉；这里没有把 U 当作自由第五列。

令
$$
M_B=\mathfrak B(YH(X,Y)^2),\qquad
C_B=\frac{3b\kappa}{2\omega_Bk_{RB}},\qquad
R_B=\mathfrak B(\mathcal E).
\tag{38}
$$
$C_B$ 是旧单位，$R_B$ 的每个项已经由 (30) 普通返回。式 (30)、(31)、(37) 合成
$$
\boxed{\kappa_HM_B=-C_B(E_B+4J_B)-R_B.}
\tag{39}
$$
这就是实际原 B mean 的权重消去；没有除 $x$。

现在用 (23) 写出两个方向，完全不省略误差：
$$
\boxed{
M_B+\vartheta_HC_BE_B
=\frac{F_P(B)}{\rho U_B^3}M_B
-4\vartheta_HC_BJ_B-\vartheta_HR_B,
}
\tag{40}
$$
$$
\boxed{
E_B=-\frac{\kappa_H}{C_B}M_B-4J_B-\frac{R_B}{C_B}.
}
\tag{41}
$$
设 $\mathcal J$ 保 $H(B)$、原几何恢复误差、全部原 $P/N$ 系数和其余原条件，但在本次比较中不加入 $E_B$。在上述同一旧单位局部化内，(30)、(33)、(40)、(41) 精确证明
$$
\boxed{(\mathcal J,E_B)=(\mathcal J,M_B).}
\tag{42}
$$
不是仅有根集等价，也不是只将 radical 换成更小理想。

## 7. 完全齐次的原位置形式与全部图

将每个实际点 $T$ 的原消失线性式记为 $a_T$。在当前帧 $a_R=Y$、$H=a_Ba_S$。乘掉 (34) 的旧单位分母，(38) 的 $M_B$ 正是
$$
\boxed{
\mathcal K_B=
\operatorname{coef}(a_Ra_A^2a_Ca_Z)^{\mathsf T}
K^{-1}\operatorname{coef}(a_Ra_B^2a_S^2).
}
\tag{43}
$$
因此 (42) 同样可把 $M_B$ 换为 $\mathcal K_B$。这是一条多齐次的固定 K 配对；按 $(A,B,C,Z,R,S)$ 的位置次数为 $(2,2,1,1,2,2)$。它不含物理权重、Gram 自由参数或待选的复根。

改变各 $a_T$ 的 primitive 代表只乘相应旧单位。改变真实参数帧时，两组五次系数与 $K^{-1}$ 按 (6) 同时运输，配对不变；不能只换点不换 K。

R 的两个标准图可直接取
$$
R=[r:1]:\quad M=\begin{pmatrix}r&-1\\1&0\end{pmatrix},
\qquad
R=[1:r]:\quad M=\begin{pmatrix}1&0\\r&1\end{pmatrix}.
\tag{44}
$$
两者行列式均为1。原 A、B、C、Z 与 R 的差以及 $H(R)$ 都已支付，故适配帧内这些支持及两余根全部有限，仍覆盖它们在原坐标为无穷远的情形。所有值列、germ、物理尺度与原 $P/N$ 系数同步运输。

若在执行普通回返时先写入一个已付条件单位 $u$ 的字面 inverse，取旧身份 $uv=1-j$、$j$ 为原来源；对清分母后的任意整数幂 N 使用
$$
1=(uv)^N+j\sum_{i=0}^{N-1}(uv)^i
\tag{45}
$$
即可回到未添加该 inverse 的原环。此有限回升保全部幂零厚度。本篇没有把跨层理想拆成 reduced 支集，也没有把整个 e1 或无活动余根图改写为本活动分支。

## 8. 新输入的准确边界

新内容是 (20)–(30) 的一般 HB 两一 jet 普通除法，以及 (39)–(43) 把完整原 B mean 换成一条纯固定 K 位置关系的双向身份。$\ell_2$ 的旧付款、原 ruling 分类与旧 R/Z 极曲线均未重做。

这条关系在整个 $H(B)=0$ 面成立，因而可以用于已经排除 $x_B=0$ 后的 $x_B$ 单位余图。证明本身不借该排除。交换实际 B/C 标签、权重和列，得到对应的 C mean 配对；交换不会改变固定 K，也不迁移某个零均值图的其它单位。

其余全部原最高、二次梯度、A 的 confluent mean、C mean、零点 mean、真实 $g=a_A^2a_Ba_C$、无基点条件及原物理尺度继续保留。本篇尚未证明这些位置关系有限或排空；没有新 FIRST、程序试算、任何旧冻结尾的重排或续算。
