# unit211：整 marked 零面的真实相位线性恢复与三个去迹权重的双三次 mean 位置行

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 范围始终是同一 fixed-K、general-trace、exact-e2、HB 及整个 marked 三次恒零原图。本文不增加 R/S mean，不迁移 HBx0 单位，不重开任何冻结目标。

新增的实际输入有两部分。首先，未平方的原最高相位可与固定 K 的三点比例直接识别；一个由真实 A²C 支持付款的对称头，把 B、S 全球恢复到同一个完整常数二次代数中。其次，唯一原 N 的完整两参数极式有一个显式双三次商。利用真实 C 隔离中心及 A 的两条 Hermite 中心，三个尚余活动 mean 被普通双向地换为三个不含迹权重、物理尺度或待选择二次型的固定 K 配对。

这些新位置行仍须与全部原 P/N、真实 A²C、原零点 mean、实际尺度及原支持一起使用。没有宣称位置输入已空，也没有把实际商宣称为自由秩二。

## 1. 准确来源与记号

使用同一原图的以下完整来源：

- 真实 pencil 剪切与中心帧：blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**，特别 §2–6 的实际四基、全部剪切误差和原单位。
- 唯一原 N 与三剩余 mean：blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，特别 §5(14)–(18) 的九系数误差及 §9(27)–(30)。
- 实际 Z 自极与零点源：blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，§3(8)–(13) 的整个 $r_Z$、$e_C$ 及单位。
- 实际最高相位位置行：canonical **ab092f95c8893255af86da8611b29def073b54e0**，§2–6 的未平方 $E_n$、三点坐标及全部普通误差。
- 真实零行余因子与有限固定 K 位置：canonical **a645638a735b9752e35d6ba16b22b49b9d9ea0c9**，§2–5 的实际 H、$\zeta f_5+\mathcal R_V$、A/C 恢复及全部尺度，§8–9 的完整图。
- 真 A² 一 jet 与中心三头：配套纯稿 **c107fc2fa2abc4aca8332ba68b46f47fb0e96897**。本文只重列其真实三点式在 S 的值，用它付款对称头；不依赖其三开图结论。
- 一般 HB 原物理列：**a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(5)–(15)。
- 原四 mean 的完整极化：发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，§4(20)–(27)，包括 dual 一阶项及原零点 mean。

下文的 I 是完整原理想。原活动代数与迹仍为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d;b,c),\qquad a+b+c=1.
$$
$d,b,c,\rho,m$ 为本图旧单位；不反 a。全单位记为 $\mathbf1$，dual nil 元为 $n_A$，三个原幂等元为 $e_A,e_B,e_C$。

先在已成的真实中心帧写
$$
H(T)=T^2+hT+k,\quad S=-h-B,\quad \varepsilon_B=H(B)=H(S),\quad BS=k-\varepsilon_B,
$$
$$
j=h+2Z,\qquad
F^*=fH^2+C_FT^2+E_*,\quad
U=\tau_0F^*+\ell H^2+e_\ell TH+E_U.
\tag{1}
$$
$C_F$ 是四次余系数，不是活动点 C。$f,C_F,\tau_0,\ell,k,j,B,S,B-S$ 均有同一原单位来源；$Z^2-k$ 保原源，不选平方根。

实际四基为 $\mathbf V=[v_0,v_1,v_2^*,v_3^*]$，
$$
Q_{\rm can}=TF^*v_0+F^*v_1+THv_2^*+Hv_3^*,\qquad
Q=Q_{\rm can}+E_Q.
$$
$\det\mathbf V$ 已付。固定 K 始终随真实帧运输，不能把移动点与数值 $K_0$ 混用。

定义真正的旧相位比
$$
s=\frac{\ell}{\tau_0f},\qquad
\alpha=1+s=\frac{A_\infty}{\tau_0f},\qquad
A_\infty=\tau_0f+\ell.
$$
完整十二次头给
$$
\Phi=\alpha^2+\alpha+1
=\frac{Q_{\rm ph}}{\tau_0^2f^2}\in I,\qquad
Q_{\rm ph}=\ell^2+3\tau_0f\ell+3\tau_0^2f^2.
\tag{2}
$$
这里保整个常数二次，不选择一个相位根。

## 2. 未平方的原相位就是实际三点比例

沿 ab092 的全部原记号，令
$$
q_n=kn_1,\quad W_n=n_5+k(h^2-k)n_1,\quad
T_n=fW_n-C_Fq_n,
$$
$$
e_C=\tau_0C_F+A_\infty j^2,\qquad
E_n=\tau_0T_n+e_Cq_n
=\tau_0fW_n+A_\infty j^2q_n.
\tag{3}
$$
$T_n,e_C,E_n$ 的完整原系数来源已经列在该稿 (5) 及 4ea(12)；未把它们当成新的自由定义零式。

记
$$
e=k_{BZ},\quad e_S=k_{SZ},\quad r_B=k_{RB},\quad r_S=k_{RS},\quad K_{BS}=k_{BS}.
$$
真实三点向量及其原余式满足
$$
\mathfrak v=e r_Bv(S)-e_Sr_Bv(B)-K_{BS}e\,v(R)
=\zeta n+\delta n,\qquad
\delta n=K^{-1}\operatorname{coef}\mathcal R_V.
$$
取
$$
\widetilde W=\mathfrak v_5+k(h^2-k)\mathfrak v_1,\quad
\widetilde q=k\mathfrak v_1,
$$
$$
\delta W=\widetilde W-\zeta W_n,\quad
\delta q=\widetilde q-\zeta q_n.
$$
再沿已刊两坐标误差定义
$$
D_B=r_BS^2(B-S),\qquad
E_W=\widetilde W+eK_{BS},\quad
E_q=\widetilde q-eD_B.
$$
$E_W,E_q$ 的完整 $\varepsilon_B^2$、$\delta_U$ 和 $k_{RZ}$ 倍数，正是 ab092(9)–(11)，没有只在两个 reduced 根上取比值。

现在不平方，直接代 (3)：
$$
\boxed{
K_{BS}-\alpha j^2D_B=E_\alpha,
\quad
E_\alpha=
\frac{E_W+\alpha j^2E_q-\zeta E_n/(\tau_0f)
-\delta W-\alpha j^2\delta q}{e}.
}
\tag{4}
$$
右边全部是原源；分母 e 为旧单位。

因此实际中心比值
$$
\xi_c=\frac{K_{BS}}{j^2D_B}
$$
与真实最高相位的精确差为
$$
\xi_c-\alpha=\frac{E_\alpha}{j^2D_B}\in I.
\tag{5}
$$
在任意原 R 帧，已刊
$\xi=4k(S_{\rm pos},B)/\mathcal R$
与 $\xi_c$ 的差为
$$
\xi-\xi_c
=\frac{4j^2D_B\,\delta K-K_{BS}\delta\mathcal R}
{j^2D_B\,\mathcal R},
\tag{6}
$$
其中 $\delta K,\delta\mathcal R$ 是 ab092(15) 的完整差。故 $\alpha$ 与该实际几何相位为同一个整个二次中的元素，未另外添加一个不相干的二次根。

## 3. 一个真正原单位的对称头

先只作首一多项式除法，定义
$$
k_R(T)=Q_R(T)H(T)+c_0+c_1T.
\tag{7}
$$
不倒 $c_0,c_1$。令
$$
\mathfrak d=c_0(h^2-2k)-c_1kh,\qquad
\mathfrak r=-c_0hk+2c_1k^2.
\tag{8}
$$
它们只含当前 R/Z 决定的 H 与真实 K，不含待选择的 B 根。

令 $s_Z=\gamma_Z/\omega_B$，由真实 $U=s_Zk_Z$ 及 (1) 定义
$$
E_Z^\circ=\frac{\tau_0C_F}{s_Z},\qquad
\delta_U=\tau_0E_*+e_\ell TH+E_U.
$$
$E_Z^\circ$ 是旧单位。准确有
$$
e=E_Z^\circ B^2+\epsilon_e,\quad
e_S=E_Z^\circ S^2+\epsilon_{eS},
$$
$$
\epsilon_e=\frac{A_\infty\varepsilon_B^2+\delta_U(B)}{s_Z},
\qquad
\epsilon_{eS}=\frac{A_\infty\varepsilon_B^2+\delta_U(S)}{s_Z}.
\tag{9}
$$
这里没有漏掉 $\varepsilon_B^2$。

设
$$
D_*=e_Sr_B+er_S.
$$
由 (7)、$B+S=-h$ 与 $BS=k-\varepsilon_B$，逐项得到
$$
\boxed{D_*=E_Z^\circ\mathfrak d+\delta_D,}
$$
$$
\begin{aligned}
\delta_D={}&E_Z^\circ\varepsilon_B
[2c_0+c_1h+S^2Q_R(B)+B^2Q_R(S)]\\
&+\epsilon_{eS}r_B+\epsilon_e r_S.
\end{aligned}
\tag{10}
$$
右侧误差只含已列原源；不反 $r_S$。

真实一般 HB 极式为
$$
\mathcal V_B=e r_Bk_S-e_Sr_Bk_B-K_{BS}e k_R
=\zeta f_5+\mathcal R_V,
$$
$$
f_5=(T-A)^2(T-B)(T-C)(T-Z).
$$
在真实 S 评价，因 $k(S,S)=0$，
$$
-K_{BS}D_*=\zeta f_5(S)+\mathcal R_V(S).
\tag{11}
$$
$\zeta f_5(S)$ 是旧单位：$\zeta$ 来自实际 Hermite/Lagrange 付款，$A-S,C-S,B-S,Z-S$ 均由同图旧活动/无基点与 $H(Z)$ 支付。故 (10)–(11) 给新头的完整 ordinary 证书
$$
\boxed{
1=-\frac{K_{BS}E_Z^\circ}{\zeta f_5(S)}\,\mathfrak d
-\frac{K_{BS}\delta_D+\mathcal R_V(S)}{\zeta f_5(S)}.
}
\tag{12}
$$
这是全球共同原图中的 $\mathfrak d$ 单位，不是任意选某个三头开图。原 $k_{RS}$ 零面仍完整保留。

## 4. 全部相位根上的全球 B、S 恢复

由 (7) 直接再算一条低式：
$$
\boxed{
D_B-(\mathfrak r-\mathfrak d S)=E_D,
}
$$
$$
\begin{aligned}
E_D=\varepsilon_B[&
c_0h-4c_1k+2c_1\varepsilon_B-(2c_0+c_1h)S\\
&+Q_R(B)S^2(B-S)].
\end{aligned}
\tag{13}
$$
这是首一 H 的完整余式，含 $\varepsilon_B^2$，不以根集代替。

为完全消掉 B 的对称核值，定义有限递推
$$
p_0(h,q)=2,\quad p_1(h,q)=-h,\quad
p_j(h,q)=-hp_{j-1}(h,q)-qp_{j-2}(h,q).
$$
若当前 K 的系数为 $K_{ij}$，取
$$
\mathcal K(h,q)=
\sum_{i=0}^5K_{ii}q^i+
\sum_{0\le i<j\le5}K_{ij}q^i p_{j-i}(h,q).
\tag{14}
$$
由于 K 对称，这就是 $k(B,S)$ 的整个对称多项式：
$$
K_{BS}=\mathcal K(h,k-\varepsilon_B),\qquad
K_*=\mathcal K(h,k),
$$
$$
\delta_K:=K_{BS}-K_*=
-\varepsilon_B\,\mathcal K_q^{[1]}(h;k-\varepsilon_B,k).
\tag{15}
$$
方括号是有限差幂，不是对实际参数新增微分条件。$K_*$ 也由旧 $K_{BS}$ 和 (15) 付款。

置
$$
K_0=K_*/j^2,\qquad
E_{\rm ph}=(E_\alpha-\delta_K)/j^2.
$$
则 $K_0-\alpha D_B=E_{\rm ph}$。由 (12)，可定义
$$
\boxed{
S_*=\frac{\mathfrak r+K_0(\alpha+1)}{\mathfrak d},
\qquad B_*=-h-S_*.
}
\tag{16}
$$
其全部普通误差只有一行：
$$
\boxed{
\mathfrak d(S-S_*)=E_D-D_B\Phi-(\alpha+1)E_{\rm ph},
\qquad B-B_*=-(S-S_*).
}
\tag{17}
$$
因此同一整个常数代数 $\mathbb Q[\alpha]/(\alpha^2+\alpha+1)$ 已足以全球恢复两个有序余根。并未选其中一个共轭；实际还须施加
$$
H(S_*)=\varepsilon_B+(S_*-S)(S_*+S+h)\in I.
\tag{18}
$$
不能把 (16) 当作裸 R/Z 曲线上任意点都有原提升的断言。

## 5. 唯一原 N 的完整双三次核

这一节先作一个对任意交换 QQ 底环成立的普通恒等，不使用原点集。

取
$$
H_0(T)=(T-B)(T-S),\quad
F_0(T)=fH_0(T)^2+C_FT^2,\quad
U_0(T)=\tau_0F_0(T)+\ell H_0(T)^2,
$$
$$
q_0(T)=(TF_0,F_0,TH_0,H_0)^{\mathsf T}.
$$
令
$$
u_N=\ell^2/f,\qquad v_N=\ell(\ell+2\tau_0f)/f,
$$
$$
\mathcal N(X)=
-\tau_0^2X_1^2-v_N(X_0-BX_1)(X_2-SX_3)+u_NC_FX_2^2,
$$
并令 $\mathcal B=D^2\mathcal N$ 为完整 cross polar；不是极化的一半。

对两个形式参数 T,t，置
$$
\mathsf A=(T-B)(t-B),\quad
\mathsf B=(T-S)(t-S),
$$
$$
\mathsf E=T^2t^2-S(2B+S)Tt+BS^2(T+t).
$$
准确恒等为
$$
\boxed{
\mathcal B(q_0(T),q_0(t))+2U_0(T)U_0(t)
=(T-t)^2D_N(T,t),
}
$$
$$
\boxed{
D_N=-(\ell^2+2\tau_0\ell f)\mathsf A\mathsf B^2
-\frac{\ell^2C_F}{f}S^2\mathsf A
+2\tau_0\ell C_F\mathsf E.
}
\tag{19}
$$
每个参数的次数至多三。没有用除 $T-t$ 的局部化，也不把 T=t 的平方厚度删掉。

可直接核 (19) 的两个部分。$\ell^2/f$ 部分除 $(T-t)^2$ 后为
$-\mathsf A[f\mathsf B^2+C_FS^2]\ell^2/f$。
而 $2\tau_0\ell$ 部分使用
$$
\begin{aligned}
&F_0(T)H_0(t)^2+F_0(t)H_0(T)^2\\
&\quad-(T-B)F_0(T)(t-S)H_0(t)
-(t-B)F_0(t)(T-S)H_0(T)\\
&=(T-t)^2[-f\mathsf A\mathsf B^2+C_F\mathsf E].
\end{aligned}
$$
两式相加正是 (19)。特别不多提一个 $(T-S)(t-S)$。

## 6. 除去全部迹尺度，并保完整相位和零行误差

定义
$$
\delta_c=\frac{C_F}{f}+\alpha j^2
=\frac{e_C}{\tau_0f}\in I.
$$
以 (2) 的整个相位作普通短除，不挑根，得到
$$
\boxed{
\frac{D_N}{\tau_0^2f^2}
=\mathscr D_\alpha+\Phi D_\Phi+\delta_cD_c,
}
\tag{20}
$$
其中三个双三次都显式为
$$
\boxed{
\mathscr D_\alpha=
(\alpha+2)\mathsf A\mathsf B^2
+3(\alpha+1)j^2S^2\mathsf A
+2(2\alpha+1)j^2\mathsf E,
}
\tag{21}
$$
$$
D_\Phi=-\mathsf A\mathsf B^2
+(\alpha-3)j^2S^2\mathsf A-2j^2\mathsf E,\qquad
D_c=-s^2S^2\mathsf A+2s\mathsf E.
$$
例如 $s^2=\Phi-3\alpha$、$\alpha s=\Phi-2\alpha-1$，直接给 (20)。$\mathscr D_\alpha$ 对相位仅一次；其系数只含真实 B、S、Z 和位置常数，不含 a,d,b,c、$\rho,m,f,\tau_0$ 或自由 Gram 数。

记
$$
\mathscr W_\alpha(T,t)=(T-t)^2\mathscr D_\alpha(T,t).
\tag{22}
$$
作为每个变量至多五次的二元多项式，它可直接进入真实 K 配对。在 t=A/C 上，双三次的 T 三次头是
$$
(\alpha+2)(t-B)(t-S)^2.
$$
$(\alpha+2)(\alpha-1)=\Phi-3$，故该头只用已付相位与同图 A/C 支撑差为单位；没有任择新最高头。

现在把 (19)–(22) 回到完整原二次。由 (1)，令
$$
\delta_F=E_*+f\varepsilon_B(H+H_0),\qquad
\epsilon_Q=\mathbf V^{-1}E_Q,
$$
$$
\delta q(T)=(T\delta_F,\delta_F,T\varepsilon_B,\varepsilon_B)^{\mathsf T}
+\epsilon_Q(T),
$$
$$
\delta u(T)=\tau_0\delta_F+\ell\varepsilon_B(H+H_0)
+e_\ell TH+E_U.
\tag{23}
$$
则
$$
\mathbf V^{-1}Q=q_0+\delta q,\qquad U=U_0+\delta u
$$
字面成立。

沿 631 的九系数原误差，保
$$
N(v)=\rho m\,\mathcal N(\mathbf V^{-1}v)
+\mathcal E_{\rm geo}(\mathbf V^{-1}v),\qquad
\mathcal B_{\mathcal E}=D^2\mathcal E_{\rm geo}.
$$
完整两参数误差为
$$
\begin{aligned}
\Delta_W(T,t)={}&
\mathcal B(\delta q(T),q_0(t))
+\mathcal B(q_0(T),\delta q(t))
+\mathcal B(\delta q(T),\delta q(t))\\
&+\frac{\mathcal B_{\mathcal E}
(q_0(T)+\delta q(T),q_0(t)+\delta q(t))}{\rho m}\\
&+2[\delta u(T)U_0(t)+U_0(T)\delta u(t)+\delta u(T)\delta u(t)].
\end{aligned}
$$
再置
$$
\mathcal E_W=
\Delta_W+\tau_0^2f^2(T-t)^2(\Phi D_\Phi+\delta_cD_c).
$$
得到本篇的完整原桥
$$
\boxed{
\frac{D^2N(Q(T),Q(t))}{\rho m}+2U(T)U(t)
=\tau_0^2f^2\mathscr W_\alpha(T,t)+\mathcal E_W(T,t).
}
\tag{24}
$$
$\mathcal E_W$ 每个系数是明确的原组合，允许对形式 t 取导数。未把 N 仅沿曲线取值相同冒充二次型相同；这里使用的是 631 的整个九系数恒等。

若将相位换为 (6) 的纯几何 $\xi$，只再加
$$
-\tau_0^2f^2(\xi-\alpha)\,
\partial_\alpha\mathscr W_\alpha
$$
到右侧误差，因为 (21) 对相位一次。这完整保留未平方 En 的来源。

## 7. 三个真实隔离中心及 dual value 修正

下列多项式均以次数五齐次化后取系数。固定对称配对
$$
\langle p,W\rangle_K=
\operatorname{coef}(p^h)^{\mathsf T}
K^{-1}\operatorname{coef}(W^h),\qquad
p^h=Y^5p(X/Y).
\tag{25}
$$
K 及其逆始终是当前真实帧中的同一个矩阵。

置
$$
L_A(T)=(T-B)(T-C)(T-Z),\quad
\Delta_A=L_A(A),\quad
\kappa_A=\frac{k_R'(A)}{k_{RA}},
$$
$$
\sigma_A=\frac{L_A'(A)}{\Delta_A}
=\frac1{A-B}+\frac1{A-C}+\frac1{A-Z}.
$$
定义
$$
p_n(T)=(T-A)L_A(T),
$$
$$
p_A(T)=[1+(\kappa_A-\sigma_A)(T-A)]L_A(T),
$$
$$
p_C(T)=(T-A)^2(T-B)(T-Z),\quad
\Delta_C=p_C(C).
\tag{26}
$$
只反旧活动差与 $k_{RA}$。不反 $\kappa_A-\sigma_A$。

设 $\nu_i=K^{-1}\operatorname{coef}(p_i^h)$。同一真实物理列
$$
w_A=\kappa v(A)/k_{RA},\quad
w_{A1}=\kappa\theta_A(v/k_R)'_A,\quad
w_C=\kappa v(C)/k_{RC}
$$
以及 $Q_i(T)=K(w_i,v(T))/\omega_B$，逐列给
$$
\boxed{
\nu_n(Q)=\zeta_n n_A,\quad
\nu_A(Q)=\zeta_A e_A,\quad
\nu_C(Q)=\zeta_C e_C,\qquad
\nu_n(U)=\nu_A(U)=\nu_C(U)=0,
}
\tag{27}
$$
其中
$$
\zeta_A=\frac{\kappa\Delta_A}{\omega_Bk_{RA}},
\quad \zeta_n=\theta_A\zeta_A,
\quad \zeta_C=\frac{\kappa\Delta_C}{\omega_Bk_{RC}}.
$$
全部为旧单位。这里 $\nu_i(Q)$ 指对 Q 的各坐标多项式作用该系数泛函。

特别 $p_A'(A)=\kappa_Ap_A(A)$，恰好杀掉真实 A germ 的 value 修正；若只用普通 Lagrange 值中心，(27) 第二式会漏 nil 分量。$\nu_n$ 在 A 的值为零、导数为 $\Delta_A$，所以第一式也保完整 germ 尺度。

在更大原呈示中若四列独立，则把 (27) 两边之差定义为逐列 $K^{-1}$ 作用的原列恢复误差，并在下一节相同极化值中线性保留；在本篇采用的真实定义环中 (27) 字面成立。

## 8. 三个完全去迹权重的实际 mean 位置行

定义三个纯位置配对
$$
\boxed{
\begin{aligned}
\mathcal M_0^K&=\langle p_n,\mathscr W_\alpha(T,A)\rangle_K,\\
\mathcal M_C^K&=\langle p_C,\mathscr W_\alpha(T,C)\rangle_K,\\
\mathcal M_1^K&=
\langle p_A,\mathscr W_\alpha(T,A)\rangle_K\\
&\quad+\left\langle p_n,
(\partial_t-\kappa_A)\mathscr W_\alpha(T,t)|_{t=A}
\right\rangle_K.
\end{aligned}}
\tag{28}
$$
形式导数只作用于第二个截面变量 t，不对 A、K 或中心参数求导。三个式子的每个系数已由 (21)、(25)、(26) 明确固定，均对整个相位 $\alpha$ 至多一次。

令
$$
r_A=k_{RA}/k_{RB},\qquad r_C=k_{RC}/k_{RB}.
$$
原真实列给
$$
Q(A)=r_Ag_A,\quad Q(C)=r_Cg_C,\quad
g_1=\frac{\theta_A}{r_A}[Q'(A)-\kappa_AQ(A)].
\tag{29}
$$
对 (24) 施 (27) 后，使用 a5be §4(22) 的原 mean，准确得到
$$
\boxed{
\begin{aligned}
\tau_0^2f^2\mathcal M_0^K
&=\frac{\zeta_n r_A d}{2\rho m}E_0-\mathcal R_0,\\
\tau_0^2f^2\mathcal M_C^K
&=\frac{\zeta_C r_C c}{2\rho m}E_C-\mathcal R_C,\\
\tau_0^2f^2\mathcal M_1^K
&=\frac{\zeta_A r_A}{2\rho m}(aE_0+dE_1)-\mathcal R_1,
\end{aligned}}
\tag{30}
$$
全部误差明确为
$$
\begin{aligned}
\mathcal R_0&=\nu_n(\mathcal E_W(T,A)),\\
\mathcal R_C&=\nu_C(\mathcal E_W(T,C)),\\
\mathcal R_1&=\nu_A(\mathcal E_W(T,A))
+\nu_n((\partial_t-\kappa_A)\mathcal E_W(T,t)|_{t=A}).
\end{aligned}
\tag{31}
$$
如保独立物理列定义，在 (31) 再加入 (27) 定义差对 (24) 左侧的同一线性作用，乘子均字面给定；没有额外求解或新逆。

第三式中 $\zeta_n=\theta_A\zeta_A$ 与 (29) 正好抵消 germ 尺度。它保留的是原
$D^2N(e_A,g_A)+D^2N(n_A,g_1)$，所以右端必须有 $aE_0+dE_1$，不能遗漏 aE0。

由于 (30) 的前因子只含旧单位，反向逐式恢复 E0、EC，最后恢复 E1。因此，若 $\mathcal J$ 保留所有已列原 P/N、位置/列误差及 (23)–(24) 的恢复来源，则
$$
\boxed{
(\mathcal J,E_0,E_1,E_C)
=(\mathcal J,\mathcal M_0^K,\mathcal M_1^K,\mathcal M_C^K).
}
\tag{32}
$$
这是普通理想等式，不只是点集等价。若某个保留来源本身由旧 mean 付款，继续保其显示原乘子；不把该来源在删去 mean 后无条件冒充裸底环恒等。

B mean 按 631(30) 原样返回，原 $E_Z$ 仍另保。由 a5be(25)–(27) 的真实五列左逆，这样与全部六 mean 梯度双向相同。全文没有任何 R/S 活动 mean。

## 9. 实际有限位置输入怎样降低，全部头怎样保留

已有的 ordered R/Z 图、原零行余因子及 Hpos 仍按 a645 全部定义。先由其原旧单位 $A_{\rm coef},L=p+2Z$ 恢复中心 $t_0$，同时运输 K。这里 $A_{\rm coef}$ 始终指零行余因子二次系数，不是活动点 A。

在这个实际中心，用 (7)、(8)、(14) 定义
$\mathfrak d,\mathfrak r,K_*$，只须添加 (12) 已付款的 $\mathfrak d^{-1}$。保持完整常数环境
$$
\mathbb Q[\alpha]/(\alpha^2+\alpha+1).
$$
然后用 (16) 恢复 S*、B*，保 (18) 的整个 H 行。没有额外的自由 B 二次，也没有把常数相位的一个复根挑出来。

以 B*、S* 构造原真实三点极式 $\mathcal V_B$，仍作两个首一除法
$$
\mathcal V_B=(T-B_*)Q_4,\qquad Q_4=(T-Z)C_3+e_0.
$$
完整 $k_{RZ},e_0$、未首一三次判别式、$\zeta$ 与 $\Delta$ 原付款全部保留。活动 A*、C* 仍用 a645(28) 的实际双根恢复及 (29) 的原差；不把只满足一个三次判别式的任意位置当成原活动配置。

在这些实际恢复后，(28) 就是三个只含 ordered R/Z、整个常数相位及固定 K 的必要位置行。它们还须与以下条件共同保留：

1. 全部真实 A²C、中心三行、原相位未平方式及其已有 finite-position 条件；
2. 全部原 P 和九个 N 系数恢复，不把 (28) 代替它们；
3. 原零点 mean 与物理尺度、全部原支持单位和实际定义；
4. 三个新 mean 行的反向费用 (23)、(24)、(30)、(31)。

明确的全费用定义如下。按既有恢复顺序列
$$
t,\ K,\ h,\ k,\ B,\ S,\ A,\ C,\ Z
$$
到其位置代表的差；t/K/h/k 的差使用 a645、ba57 的同一有限平移，B/S 用 (17)，A/C 用 a645(29)。对每一有限多项式 $F(x_1,\ldots,x_r)$，固定依次替换的望远镜
$$
F(x^*)-F(x)=
\sum_{i=1}^r(x_i^*-x_i)
F^{[i]}(x_1^*,\ldots,x_{i-1}^*;x_i^*,x_i;x_{i+1},\ldots,x_r).
\tag{33}
$$
$F^{[i]}$ 定义为每个单项式的有限差幂。旧单位 inverse 的差固定用
$u_*^{-1}-u^{-1}=-(u_*-u)/(u_*u)$，矩阵逆差用
$K_{\rm new}^{-1}-K^{-1}=-K_{\rm new}^{-1}(K_{\rm new}-K)K^{-1}$。
这些定义把 (28) 的位置代入误差逐项返回上述原源，保所有实际零头；没有反 norm 或只在某个特化上成立的因子。

相对整个相位环境，这里是一个更小的实际位置输入。它不是新的 FIRST，没有计算其商秩、gcd、消元式或根，也不声称它已空。

## 10. 全部无穷远与同 K 的普通换图

两个原 R 图始终按 a645/a0ac 的 primitive 覆盖保留。它们的 R 适配仿射变量间有
$T_{\rm raw}=\lambda T'_{\rm raw}+\beta$，$\lambda$ 为旧单位。两边减去各自同一个实际中心后，准确为
$$
T=\lambda T',\qquad
K'=\theta S_\lambda^{\mathsf T}KS_\lambda.
$$
所有有限点、h、j 按 $\lambda^{-1}$ 变，k 按 $\lambda^{-2}$ 变。实际相位可由 (5)–(6) 识别成同一个 $\xi$，故按普通原误差全图不变。

对 (7)–(8)、(14) 逐项有
$$
c_0'=\theta\lambda^5c_0,\quad
c_1'=\theta\lambda^6c_1,\quad
\mathfrak d'=\theta\lambda^3\mathfrak d,\quad
\mathfrak r'=\theta\lambda^2\mathfrak r,\quad
K_0'=\theta\lambda^2K_0.
$$
因此 (16) 真给 $S_*'=S_*/\lambda$，其单位来源与原误差同时运输。没有只选一个 R/Z 图。

由 (21) 的每项总权，
$$
\mathscr D_\alpha'(T',t')=\lambda^{-6}
\mathscr D_\alpha(\lambda T',\lambda t'),\quad
\mathscr W_\alpha'=\lambda^{-8}\mathscr W_\alpha\circ(\lambda,\lambda).
$$
真实隔离多项式则有
$$
p_n'=\lambda^{-4}p_n\circ\lambda,\quad
p_C'=\lambda^{-4}p_C\circ\lambda,\quad
p_A'=\lambda^{-3}p_A\circ\lambda,\quad
\kappa_A'=\lambda\kappa_A.
$$
最后由 $K^{-1}$ 的同时运输得到
$$
\boxed{
(\mathcal M_0^K)'=\theta^{-1}\lambda^{-12}\mathcal M_0^K,\quad
(\mathcal M_C^K)'=\theta^{-1}\lambda^{-12}\mathcal M_C^K,\quad
(\mathcal M_1^K)'=\theta^{-1}\lambda^{-11}\mathcal M_1^K.
}
\tag{34}
$$
全部只乘旧单位；若尚未取原误差商，按 (6)、(33) 保相同有限差项。原 A/C/Z 处于数值无穷远时，先进入同一真实 R 适配帧，再按上述变换，所有 value/germ/primitive 尺度均保留。

## 11. 本篇边界

本篇新增的是：(4) 的未平方实际相位识别，(12)–(17) 的整个相位上的全球余根恢复，以及 (19)–(32) 的三个明确双三次固定 K mean 配对及普通反向。

所有推导在允许幂零的原环中进行。没有只按支集拆根，没有给 R/S 添加 mean，没有预付 $k_{RS},c_0,c_1$ 或任一未登记头；相位与 H 的全部根、原 A² 以及跨层边界仍按其原范围保留。完整临界图仍未在本篇宣布关闭。数学程序执行次数继续为 0。
