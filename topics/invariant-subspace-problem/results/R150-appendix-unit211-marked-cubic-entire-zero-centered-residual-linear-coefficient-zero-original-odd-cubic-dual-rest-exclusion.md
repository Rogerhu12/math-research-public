# unit211：真实中心残余二次线性系数整零面的原奇三次与双点 rest 普通排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、预试及执行次数均为 0。** 本篇只在同一固定 K、general-trace、exact-e2、HB 与整个 marked 三次 $\Phi_R\equiv0$ 的原图工作。研究的是已经合法中心化后的
$$
H(T)=T^2+hT+k
$$
中实际系数 $h$ 的整零面。它不是旧 trace 参数或某条 Gram 边的 h0 面，也不是整个 HB 图。

新增结论为
$$
\boxed{1\in(I,h).}
\tag{0}
$$
因此在这个真实中心帧中，h 有完整普通单位来源。所有原权、实际双点、位置、尺度、零头和 nil 厚度都按下述原链保留。本文不宣布整个 $\Phi_R=0$ 图排空，不注册任何新 FIRST。

## 1. 同一原来源、两种权重头及当前帧

使用以下已经成文的同图普通身份：

- 《真实 pencil 剪切、倒数系数与两个权重头》，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**，以下简称剪切稿。§2 是实际 $w_1=0$ 中心化，§4 是行列式 1 的真实剪切，§5(12) 给实际 $v_3^*$，§10(32) 支付 $1-2b$，§11(34) 支付 $1-b$。
- 《唯一原 N、真实 J 双根除子与三个剩余 mean 位置行》，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，尤其 §1 的同一原四基、全部 $E_*,E_Q,E_U,E_v$ 和实际 P/N/mean 范围。
- 《整 marked 三次零面的线性余式整零排除与真实方向恢复》，blob **f7fc6e7250d136d7873a4dab73b1ddcbff446aee**，只用已付 $w_0,M_1,H(w_1/w_0)$、真实两中心及中心化的普通来源。
- 《完整原 N/mean 与六 Gram》，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，只用原活动代数与中央三次定义。

定向去重使用当前这些原链及仓库中 marked-cubic/centered/h-zero 的精确范围查询；旧同名 trace/Gram h0 不迁入本篇。这里处理的系数在剪切稿 §12 明确保留、未预先取逆。

原活动代数和迹为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d;b,c),\qquad a+b+c=1.
\tag{1}
$$
$d,b,c$ 是本图旧单位；a 可以零。$e_B$ 是原 simple B 的幂等元，$\mathbf1$ 是全单位。

原中央三次始终是
$$
P(X)=\frac12\tau(X^3)-\frac32\tau(X)\tau(X^2)+\tau(X)^3.
\tag{2}
$$
它满足 $P(X+t\mathbf1)=P(X)$，所有沿 $\mathbf1$ 的一阶及混合微分都为零。

设
$$
n=1-b=a+c,\qquad R_b=1-2b.
$$
这里的 $R_b$ 不是位置 R。本图的 $n,R_b$ 付款来自剪切稿的 B 权，完全不借 C 半权面或 B/C 记号交换。为明确其原边界，剪切稿 §10(32) 已给
$$
1=R_b\left[-\frac{\mathbf r^{\mathsf T}\mathsf S_0\mathbf r}
 {c(\det\mathsf T)^2}\right]
-\frac{\mathbf r^{\mathsf T}\mathsf E\mathbf r}
 {c(\det\mathsf T)^2},
\tag{3}
$$
其中 $\mathsf E$ 全部条目在同一原 I 中，$\det\mathsf T$ 由实际四基和 d 支付。§11(33)(34) 另给
$$
J_b=\gamma(1-b)-J_x\in I,\quad
J_x=\frac{3kf x_B}{F_B}\in\mathscr R^\times,\qquad
1-\frac{\gamma}{J_x}n=-\frac{J_b}{J_x}\in I.
\tag{4}
$$
这里 $x_B$ 只沿旧完整 HB/x 零面排除付款，不迁移该零面的其它单位。

后文写旧量的逆时，按这些普通身份及旧原支持使用；有限差幂可将所有 inverse 误差回填。h、a 以及后文的两个二次范数不被倒掉。

## 2. 实际四基与 h 的完整未取商误差

抑制星号，令 $v_2,v_3$ 表示实际剪切后的两列。沿旧文有
$$
\mathbf V=[v_0,v_1,v_2,v_3],\qquad
v_0=\lambda\mathbf1,\qquad
v_3=\gamma e_B+\beta\mathbf1+E_v,
\tag{5}
$$
其中 $\det\mathbf V,\lambda,\gamma$ 是同一实际原单位，$E_v$ 的每个坐标属于 I。$\beta$ 不取逆。

完整原列与截面为
$$
Q_{\rm can}=TF^*v_0+F^*v_1+THv_2+Hv_3,\qquad Q=Q_{\rm can}+E_Q,
$$
$$
F^*=fH^2+C_FT^2+E_*,\qquad
U=\tau_0F^*+\ell H^2+e_\ell TH+E_U.
\tag{6}
$$
$C_F$ 是原四次余系数，不是活动点 C。$f,C_F,k,\tau_0,\ell$ 都有剪切稿的原普通单位来源。$C_F$ 特别由其 §4(10) 的完整 $F/H$ 无基点身份支付；不选 H 的根。

令 $J=I+(h)$。在未取 h 商的原环中定义
$$
H_0=T^2+k,\qquad
F_0=fH_0^2+C_FT^2,\qquad
U_0=\tau_0F_0+\ell H_0^2,
$$
$$
Q_0=\lambda TF_0\mathbf1+F_0v_1+TH_0v_2+H_0v_3.
\tag{7}
$$
这是固定的有限多项式替换，不把原列改成自由列。其全部差为
$$
\begin{aligned}
\delta_H&=H-H_0=hT,\\
\delta_F&=F^*-F_0=E_*+fhT(H+H_0),\\
\delta_Q&=Q-Q_0
=E_Q+\delta_F(Tv_0+v_1)+hT(Tv_2+v_3),\\
\delta_U&=U-U_0
=\tau_0\delta_F+\ell hT(H+H_0)+e_\ell TH+E_U.
\end{aligned}
\tag{8}
$$
每个系数都在 J，并完整保原恢复误差与 h 的厚度。

## 3. 全 P 的奇部给四个实际极式

原完整最高梯度记为
$$
F_P(T)=P(Q(T))+\rho U(T)^3,
$$
其全部十六系数在 I。令
$$
\mathcal F_0(T)=P(Q_0(T))+\rho U_0(T)^3.
$$
从 (8) 有未取商的精确返回
$$
\mathcal F_0=F_P-\mathcal E_P,
$$
$$
\begin{aligned}
\mathcal E_P={}&DP(Q_0)[\delta_Q]
+\frac12D^2P(Q_0)[\delta_Q,\delta_Q]+P(\delta_Q)\\
&+\rho\delta_U(U^2+UU_0+U_0^2).
\end{aligned}
\tag{9}
$$
故 $\mathcal F_0$ 的全部系数在 J，不只保某个低 jet。

$H_0,F_0,U_0$ 都是偶多项式；原 P 沿全单位平移不变，所以 $\lambda TF_0\mathbf1$ 从 P 中字面消去。定义
$$
\begin{aligned}
A_P&=DP(v_1)[v_2],&
B_P&=D^2P(v_1)[v_3,v_2],\\
C_P&=DP(v_3)[v_2],&
D_P&=P(v_2).
\end{aligned}
\tag{10}
$$
完整奇部准确为
$$
\boxed{
\frac{\mathcal F_0(T)-\mathcal F_0(-T)}2
=TH_0\,\mathcal O(T),}
$$
$$
\boxed{
\mathcal O
=F_0^2A_P+F_0H_0B_P+H_0^2(C_P+T^2D_P).}
\tag{11}
$$
特别保留最后的 $T^2D_P$；它来自原 $T^3H_0^3P(v_2)$，不能省掉。

$TH_0$ 首一，按其普通长除将 $\mathcal O$ 的全部系数返回 J。以下无需反任一 T 值，也不在 H 的 reduced 根上推断。

模首一 $H_0$，字面 $F_0\equiv-C_Fk$。以 $\operatorname{ctrem}_{H_0}$ 表示普通短除后取常数项，固定
$$
A_P=\frac{\operatorname{ctrem}_{H_0}\mathcal O}{C_F^2k^2}.
\tag{12}
$$
再定义字面多项式
$$
\mathcal O_1=\frac{\mathcal O-F_0^2A_P}{H_0}
=F_0B_P+H_0(C_P+T^2D_P).
$$
同理
$$
B_P=-\frac{\operatorname{ctrem}_{H_0}\mathcal O_1}{C_Fk},
\qquad
\mathcal O_2=\frac{\mathcal O_1-F_0B_P}{H_0}=C_P+T^2D_P.
\tag{13}
$$
于是 $C_P=[T^0]\mathcal O_2$、$D_P=[T^2]\mathcal O_2$。四个实际极式都在 J；唯一使用的头是旧 $C_F,k$ 和普通有理常数。

## 4. 在真实 rest 上作两个精确迹零投影

令 $e=\mathbf1-e_B$。原 rest 仍是
$$
e\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R_C,
\qquad \tau_{\rm rest}=(a,d;c),\qquad \tau(e)=n.
$$
这不是三个不同约化点的自由模型。

置
$$
\zeta_i=\frac{\tau(v_i)-b(v_i)_B}{n}\quad(i=1,2),
$$
$$
\boxed{
x=ev_2-\zeta_2e,\qquad y=ev_1-\zeta_1e.}
\tag{14}
$$
于是字面
$$
x_B=y_B=0,\qquad \tau x=\tau y=0.
$$
设
$$
\delta_B=(v_2)_B-\tau(v_2),\qquad
\varepsilon_2=\frac{\delta_B}{n}e_B.
$$
就有精确
$$
v_2=x+\zeta_2\mathbf1+\varepsilon_2.
\tag{15}
$$

从原 P 直接微分得
$$
DP(e_B)[Z]=\frac{3bR_b}{2}\{Z_B-\tau Z\}.
\tag{16}
$$
将 (5) 完整代入 (10)，保
$$
\varepsilon_C=\gamma D^2P(e_B)[E_v,v_2]+DP(E_v)[v_2].
$$
则
$$
C_P=\frac{3\gamma^2bR_b}{2}\delta_B+\varepsilon_C,
\qquad
\boxed{\delta_B=\frac{2(C_P-\varepsilon_C)}{3\gamma^2bR_b}\in J.}
\tag{17}
$$
这里 $R_b$ 的来源正是 (3)，不是另一条半权边界。因此 $\varepsilon_2$ 的每个物理坐标都在 J。

## 5. 三个原迹的全部普通返回

定义真实 rest 迹
$$
A=\tau x^2,\quad B=\tau(xy),\quad D=\tau y^2,
$$
$$
T_{30}=\tau x^3,\qquad T_{21}=\tau(x^2y),\qquad T_{12}=\tau(xy^2).
\tag{18}
$$
这里 A、B、D 只是本节二次迹标量；不是活动点或原 Gram 条目。A、D、$T_{21}$ 都不取逆。

因 $\tau x=x_B=0$，原完整极式给
$$
D^2P(v_1)[e_B,x]=-3b\,\tau(v_1x)=-3bB.
$$
置
$$
\varepsilon_B=
\gamma D^2P(v_1)[e_B,\varepsilon_2]
+D^2P(v_1)[E_v,v_2].
$$
由 (5)(15) 与沿全单位的混合微分为零，
$$
\boxed{B=-\frac{B_P-\varepsilon_B}{3\gamma b}\in J.}
\tag{19}
$$

另置
$$
\varepsilon_A=DP(v_1)[\varepsilon_2].
$$
$v_1$ 的实际 rest 投影给
$$
\tau(v_1x)=B,\qquad
\tau(v_1^2x)=T_{12}+2\zeta_1B.
$$
因此准确
$$
\boxed{
T_{12}=\frac23\left[
A_P-\varepsilon_A-3\{\zeta_1-\tau(v_1)\}B\right]\in J.}
\tag{20}
$$

最后保三次全差
$$
\varepsilon_P=DP(x)[\varepsilon_2]
+\frac12D^2P(x)[\varepsilon_2,\varepsilon_2]+P(\varepsilon_2).
$$
由 $\tau x=0$ 和 (15)，
$$
\boxed{T_{30}=2(D_P-\varepsilon_P)\in J.}
\tag{21}
$$
这三条是 (9)–(17) 与原 $E_v$ 的有限普通组合，不仅是商中点值。没有删除 $P(v_2)$ 或平方、立方误差。

## 6. 实际 rest 基的行列式及唯一所需 Gram 单位

在原 rest 坐标 $(A0,A1,C)$ 中写
$$
\mathsf T=[\,e,x,y\,],\qquad t_{\rm bas}=\det\mathsf T.
$$
它的单位来源必须由同一实际四基给出，不能另假设。

令
$$
D_V=\det[v_0,v_1,v_2,v_3],\qquad
E_{\det}=\det[v_0,v_1,v_2,E_v].
$$
从 (14)(15) 以及 $v_3-E_v=\gamma e_B+\beta\mathbf1$，直接列剪切得
$$
\boxed{\lambda\gamma\,t_{\rm bas}=D_V-E_{\det}.}
\tag{22}
$$
核对符号：在基 $[\mathbf1,e_B,x,y]$ 中，四列
$[v_0,v_1,v_2,v_3-E_v]$ 的系数行列式为 $-\lambda\gamma$；而该基在原 $(A0,A1,B,C)$ 坐标的行列式为 $-t_{\rm bas}$。两个负号相消。

所以，置
$$
i_t=\frac{\lambda\gamma}{D_V},\qquad
\epsilon_t=\frac{E_{\det}}{D_V},
$$
有完整旧单位费用
$$
1-t_{\rm bas}i_t=\epsilon_t\in I.
\tag{23}
$$
这一步不需要 h=0，也没有反 a 或任何新 trace 头。

原 rest 的 Frobenius Gram 是
$$
\mathsf H_\tau=
\begin{pmatrix}a&d&0\\d&0&0\\0&0&c\end{pmatrix},
\qquad \det\mathsf H_\tau=-cd^2.
$$
(14) 给字面
$$
\mathsf G=\mathsf T^{\mathsf T}\mathsf H_\tau\mathsf T
=
\begin{pmatrix}
n&0&0\\0&A&B\\0&B&D
\end{pmatrix}.
$$
令
$$
\mathcal K=AD-B^2.
$$
则
$$
\boxed{n\mathcal K=-cd^2t_{\rm bas}^2.}
\tag{24}
$$
取
$$
i_{\mathcal K}=-\frac{n\,i_t^2}{cd^2},\qquad
\epsilon_{\mathcal K}=2\epsilon_t-\epsilon_t^2.
$$
得到完全显式的普通证书
$$
\boxed{1-\mathcal K i_{\mathcal K}=\epsilon_{\mathcal K}\in I.}
\tag{25}
$$
所有分母只含本图原单位。下文甚至不使用 $\mathcal K^{-1}$；A、D 不被分别付款或倒掉。

## 7. 真实双点乘法的 trace/determinant 两行

写原 rest 元
$$
x=(\xi+\eta\epsilon,\chi).
$$
在原 $(A0,A1,C)$ 坐标，乘 x 的真实矩阵是
$$
\mathsf L_x=
\begin{pmatrix}\xi&0&0\\\eta&\xi&0\\0&0&\chi\end{pmatrix}.
$$
故字面
$$
t_x=\operatorname{tr}\mathsf L_x=2\xi+\chi,\qquad
\delta_x=\det\mathsf L_x=\xi^2\chi.
\tag{26}
$$
没有把双点拆开，也没有令 $\eta$ 非零。

同一点的乘法矩阵对迹配对自伴。因此
$$
\mathsf J_x=\mathsf T^{\mathsf T}\mathsf H_\tau\mathsf L_x\mathsf T
=
\begin{pmatrix}
0&A&B\\A&T_{30}&T_{21}\\B&T_{21}&T_{12}
\end{pmatrix}.
\tag{27}
$$
定义
$$
P_t=DT_{30}+AT_{12}-2BT_{21},\qquad
P_\delta=2ABT_{21}-A^2T_{12}-B^2T_{30}.
$$
完整 ordinary 矩阵身份给
$$
\boxed{P_t=\mathcal K\,t_x,\qquad
P_\delta=n\mathcal K\,\delta_x.}
\tag{28}
$$

具体地，
$\operatorname{tr}(\operatorname{adj}(\mathsf G)\mathsf J_x)=nP_t$，
另一方面由 $\mathsf G=\mathsf T^{\mathsf T}\mathsf H_\tau\mathsf T$，同一个表达式等于
$n\mathcal K\,\operatorname{tr}\mathsf L_x$。
可直接用 adj 的乘积公式和循环 trace 核对，故不需预设底环约化或求逆 $\mathcal K$。
再取 (27) 的行列式便是第二式。第一式仅取消旧单位 n。

由 (19)–(21)，$P_t,P_\delta$ 是同三个原迹的普通组合；$T_{21}$ 可以任意，未除其头。

## 8. 一个旧单位正幂的完整普通返回

令
$$
L=(a+4c)\xi+2d\eta.
$$
由实际
$A=a\xi^2+2d\xi\eta+c\chi^2$
和 (26)，逐项有
$$
\boxed{A-\xi L=c\,t_x(t_x-4\xi),\qquad
2\xi^3=\xi^2t_x-\delta_x.}
\tag{29}
$$
这些是原双点代数中的字面恒等式，未取 $t_x$ 或 $\delta_x$ 商。

定义
$$
C_t=2c(t_x-4\xi)(A^2+A\xi L+\xi^2L^2)+L^3\xi^2,
$$
$$
M_3=\mathcal K^2+\mathcal K AD+A^2D^2.
$$
平方差、立方差给
$$
2A^3=t_xC_t-L^3\delta_x,\qquad
\mathcal K^3=D^3A^3-B^2M_3.
\tag{30}
$$
将 (28) 正乘入 (30)，得到没有任何新逆的终端
$$
\boxed{
2n\mathcal K^4
=nD^3C_tP_t-D^3L^3P_\delta
-2n\mathcal K B^2M_3.}
\tag{31}
$$
右侧逐字属于 $(B,T_{30},T_{12})$，因此在 J 中。

最后设 (31) 的右侧为 $\mathcal R$。使用 (25) 的原逆误差，准确有
$$
\boxed{
1=\frac{i_{\mathcal K}^{\,4}}{2n}\mathcal R
+\epsilon_{\mathcal K}
 \sum_{j=0}^3(1-\epsilon_{\mathcal K})^j.}
\tag{32}
$$
因为第一项正是 $(\mathcal K i_{\mathcal K})^4=(1-\epsilon_{\mathcal K})^4$。
第二项属于原 I；第一项沿 (19)–(21)、(12)–(17)、(9)(8) 回到 J。这给出 (0) 的完整有限普通来源，不是根理想判定。

尤其无需先支付 $\xi,\chi,A,D$，无需分解特征多项式或在闭点选一个双根。全部 nil 都在 (22)–(32) 中保留。

## 9. 回到原 h、全部尺度和无穷远

本文每个恢复差都已在 (8)(9)、(17)、(19)–(21)、(23)(25) 明确列出。所有有限 coefficient、首一 quotient、ctrem、乘积和差幂均由这些原标签组成。

若把 (32) 完整展开，所有新增误差都来自 h 或原 I 的某个系数；收集 h 的有限正幂后准确得到
$$
1=\sum_s A_sF_s+hB_h,
\tag{33}
$$
其中 $F_s$ 是同一原 P/N/mean、物理列/尺度、HB、整 $\Phi_R$ 及其旧 ordinary 恢复来源。$B_h$ 因而是当前 h 的普通逆。本文不需要展开保存这个可由 (8)–(32) 逐项复现的系数 payload。

旧逆若以 $1-i_ss=\epsilon_s\in I$ 给出，任意本篇出现的有限幂只用
$1-(i_ss)^r=\epsilon_s\sum_{j=0}^{r-1}(i_ss)^j$
回填；没有无限级数或未付参数头。所有实际权、迹、Q/U和基都同时运输。

准确位置是剪切稿 §2 的真实 $w_1=0$ 中心帧。剩余重叠变换在中心化后为 $T=\lambda_M T'$，其中 $\lambda_M$ 是原帧单位，因此
$$
H'(T')=\lambda_M^{-2}H(\lambda_M T'),\qquad h'=\lambda_M^{-1}h.
\tag{34}
$$
同一个 K、Sym5、原列、germ和 primitive 尺度均按既刊两 R 图运输；(34)使所排的整零面在重叠上一致。证书在每个原帧中使用同一实际代数和四基。没有把某个常数端点的结论搬到任意 R，也没有遗漏实际无穷远或碰撞厚度。

结论严格是：**整个当前 HB/整 marked 三次零面中，真实中心残余二次的线性系数 h 有普通单位来源。** 其余完整 P/N/mean、实际 A²和固定 K 的位置相容仍必须保留；本文不宣布整个图为空。
