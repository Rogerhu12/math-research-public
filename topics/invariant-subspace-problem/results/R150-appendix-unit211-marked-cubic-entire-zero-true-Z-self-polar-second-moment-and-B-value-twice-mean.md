# unit211：整 marked 三次零面的真实零点固定位置、第二矩与 B 值二倍 mean

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB 与整 $\Phi_R\equiv0$ 原图。实际 pencil 平移及剪切已经完成；下面不选择 $H$ 或相位的某一个复根，不迁移旧 HBx0 图的其它单位。

新增输入是原零点的实际自极、完整最高梯度在该零点的一阶项，以及原零点第二矩。它们普通地给出
$$
\boxed{Z^2-k\in\mathcal I,\qquad U_B-2m\in\mathcal I.}
$$
第一式在当前实际平移帧中理解；第二式使用原物理零列的同一尺度。后者将已成的 B 节点完整 P/N 梯度比例准确特化为 $3DN(g_B)=DP(g_B)$，全部误差仍回原理想。本文尚不宣布整 $\Phi_R=0$、一般 HB 或整个 unit211 排空。

## 1. 同一原来源与范围

使用：

- [真实 pencil 剪切、倒数系数与权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，完整 blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；其实际平移、剪切、$E_*,e_\ell,E_Q,E_U,E_v$ 均保全部原标签。
- [整 marked 三次零面的唯一原 N、J 除子与三 mean 位置行](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，完整 blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；其 §4.1(11)–(12) 的相位单位及 §9 的真实 mean 范围。
- [整 marked 三次零面的 H 方向与完整 B 梯度比例](R150-appendix-unit211-marked-cubic-entire-zero-original-H-direction-unit-and-complete-B-gradient-proportion.md)，修正 canonical **a8f6cc1dea82ffba0b0458ee02c446c10edb2236**；准确使用其 (21)–(29)，不使用漏 JB 项的旧稿。
- [一般 HB 两一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob **a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(8)–(10) 给同一实际列与尺度。
- [完整原 N/mean、六 Gram 逆与十三相容式](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**；§1(3)–(4)、§4(25)–(27) 给原零点第二矩与真实五列左逆。

$\mathcal I$ 包含全部原 P/N 系数、活动及 confluent mean、原零点 mean、同 K 的位置/尺度定义、HB 与整 $\Phi_R=0$。底环可不整、非约化、非平坦。当前实际平移帧中
$$
H(T)=T^2+hT+k,\qquad
F^*(T)=fH(T)^2+CT^2+E_*(T),
$$
$$
L^*(T)=\ell H(T)+e_\ell T,\qquad
\mathbf V=[v_0,v_1,v_2^*,v_3^*],\qquad v_0=\lambda\mathbf1,
$$
$$
Q_{\rm can}=TF^*v_0+F^*v_1+THv_2^*+Hv_3^*,\qquad Q=Q_{\rm can}+E_Q,
$$
$$
U=\tau_0F^*+HL^*+E_U,\qquad
v_3^*=\gamma e_B+\beta_s\mathbf1+E_v.
\tag{1}
$$
这里 $f,C,k,\ell,\tau_0,\lambda,\gamma,\det\mathbf V$ 都有前述完整普通付款；$E_*,e_\ell,E_Q,E_U,E_v$ 的每个系数均有原来源。$f$ 是四次首项，原总 mean 标量另写 $f_{\rm tr}$。$\beta_s$ 不取逆。

令
$$
A_\infty=\tau_0f+\ell,\qquad
D_\infty=\ell+2\tau_0f,\qquad
Q_{\rm ph}=\ell^2+3\tau_0f\ell+3\tau_0^2f^2.
$$
旧完整十二次头给 $Q_{\rm ph}\in\mathcal I$，且
$$
A_\infty D_\infty=Q_{\rm ph}-\tau_0^2f^2.
\tag{2}
$$
所以 $A_\infty$ 已由原式支付；例如
$-D_\infty/(\tau_0^2f^2)$ 是其带误差普通逆。本文没有重新登记该付款或 p20/d0 的直接推论。

活动代数仍为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d;b,c),\quad a+b+c=1.
\tag{3}
$$
$d,b,c,\rho$ 及原 $m,U_B$ 都是本图旧单位。全单位为 $\mathbf1$，$e_B$ 为实际简单 B 幂等元。

## 2. 真实零列与 Q(Z)：不省略物理比例

在 R 适配帧，所有实际列、germ 与固定 K 同时运输。设实际零列
$$
w_Z=\gamma_Zv(Z),\qquad
\omega_B=k_{RB}/\kappa,
$$
并保前篇的定义
$$
Q_i(T)=\frac{K(w_i,v(T))}{\omega_B},\qquad
U(T)=\frac{K(w_Z,v(T))}{\omega_B},\qquad
w_B=\frac{v(B)}{\omega_B}.
\tag{4}
$$
$\gamma_Z,\omega_B$ 为同一实际尺度的旧单位。这里的 $\gamma_Z$ 只指已经存在的实际零列系数；没有选择新的立方根。

记真实零列在活动代数中的配对行为
$$
u_Z=(K(w_A,w_Z),K(w_{A1},w_Z),K(w_B,w_Z),K(w_C,w_Z)).
$$
由 (4)，若
$$
X=Q(Z),\qquad \sigma_Z=\gamma_Z\omega_B,\qquad \mu_Z=\tau(X),
$$
则有三个字面尺度身份
$$
\boxed{u_Z=\sigma_ZX,\qquad U_B=\sigma_ZX_B,\qquad m=\sigma_Z\mu_Z.}
\tag{5}
$$
第二式使用 $U_B=U(B)$，第三式是原 $m=\tau(u_Z)$ 定义。不得把 $m$ 与 $\tau Q(Z)$ 无比例混同。

原零点第二矩，在这个同一物理尺度下记作
$$
E_Z^{\rm phys}=\tau(u_Z^2)-2m^2.
$$
于是
$$
\boxed{
E_Z^{\rm phys}=\sigma_Z^2E_Z^Q,\qquad
E_Z^Q:=\tau(X^2)-2\mu_Z^2.
}
\tag{6}
$$
旧完整 N/mean 稿 §4(25)–(27) 用真实五列左逆把这个零点第二矩返回原六 mean 梯度。若采用该稿不带零列尺度的规范，先按其 §1(3)–(4) 将零行、m 和第二矩分别乘同一个旧单位、该单位和其平方，即得到 (5)–(6)。这只做实际尺度运输，不新增一个 mean。

特别 $X_B=U_B/\sigma_Z$ 是旧单位。后面不会把另一个零点邻值或 Gram 数预先反演。

## 3. 固定 K 自极与零点所在的实际位置

原固定核对角线上恒为零。因为 K 对称且底环含 $\mathbb Q$，
$$
k(T,T)=0,\qquad
\left.\partial_T k(Z,T)\right|_{T=Z}=0.
$$
由 (4)，得到真实自极
$$
U(Z)=0,\qquad U'(Z)=0.
\tag{7}
$$
这是实际 K 的身份，不是把 Z 当成新增活动点评价 mean。若在更大的呈示环中保独立系数及列定义，则以下记
$$
u_0=U(Z),\qquad u_1=U'(Z),
$$
二者由同一原定义误差返回；在真实定义环中它们字面为零。下面保留这两个量，以显式覆盖尚未消掉定义误差的普通返回。

由 (1) 定义
$$
\widehat U=A_\infty H^2+\tau_0CT^2,\qquad
\delta_U=\tau_0E_*+e_\ell TH+E_U,
$$
$$
U=\widehat U+\delta_U,\qquad
R_0=u_0-\delta_U(Z),\quad R_1=u_1-\delta_U'(Z).
\tag{8}
$$
因此 $R_0=\widehat U(Z)$、$R_1=\widehat U'(Z)$ 都在原理想。

### 3.1 当前平移坐标 Z 与 H(Z) 的普通付款

不能先假设当前 Z 非零。定义真正多项式
$$
V_U(T)=\frac{\widehat U(T)-A_\infty k^2}{T}.
$$
分子常数项字面为零，故这不是在 T 上局部化。评价 Z 得
$$
\boxed{
1=Z\left[-\frac{V_U(Z)}{A_\infty k^2}\right]
+\frac{R_0}{A_\infty k^2}.
}
\tag{9}
$$
所以当前平移坐标 Z 在完整原商中为单位，包括全部 nil 厚度。

再用
$A_\infty H(Z)^2+\tau_0CZ^2=R_0$，有
$$
\boxed{
1=H(Z)\left[-\frac{A_\infty H(Z)}{\tau_0CZ^2}\right]
+\frac{R_0}{\tau_0CZ^2}.
}
\tag{10}
$$
因而 $H(Z)$ 也有普通逆。这里只用 (9) 及旧 $A_\infty,k,\tau_0,C$。

### 3.2 原固定点方程及其全部误差

直接微分 $\widehat U$ 给字面恒等
$$
T\widehat U'-2\widehat U
=2A_\infty H(T)(T^2-k).
$$
因此
$$
\boxed{
r_Z:=Z^2-k=\frac{ZR_1-2R_0}{2A_\infty H(Z)}\in\mathcal I.
}
\tag{11}
$$
这保 $Z^2-k$ 的整个原理想，不取平方根，也不把 $k=Z^2$ 当成只在支集上的选择。

令 $j_Z=h+2Z$，则 $H(Z)=Zj_Z-r_Z$。所以
$$
\boxed{
e_C:=\tau_0C+A_\infty j_Z^2
=\frac{R_0+2A_\infty Zj_Zr_Z-A_\infty r_Z^2}{Z^2}.
}
\tag{12}
$$
$e_C$ 是原源；由旧 $\tau_0C,A_\infty$，它同时支付 $j_Z$。其普通逆可取
$-A_\infty j_Z/(\tau_0C)$，逆误差为 $e_C/(\tau_0C)$。

这些式子也给实际因式的完整误差。令 $H_0=T^2+hT+Z^2$，则
$$
\begin{aligned}
\widehat U
={}&A_\infty(T-Z)^2[T^2+2(h+Z)T+Z^2]\\
&+e_CT^2-2A_\infty r_ZH_0+A_\infty r_Z^2.
\end{aligned}
\tag{13}
$$
第二因子在 Z 的值为 $2Zj_Z$，已付单位。(13) 只是 (11)–(12) 的同源因式表达，不另登记一个独立结论。

## 4. 零点处的真实一阶方向及全部恢复误差

以下使用 (1) 的同一实际四基。记 $H_Z=H(Z)$、$F_Z=F^*(Z)$。从首一 H 得
$$
H'(Z)-H_Z/Z=r_Z/Z.
$$
又由 $F^*=fH^2+CT^2+E_*$，准确有
$$
\boxed{
\delta_F:=F^{*\,\prime}(Z)-2F_Z/Z
=\frac{2fH_Z}{Z}r_Z+E_*'(Z)-\frac{2}{Z}E_*(Z).
}
\tag{14}
$$
$\delta_F\in\mathcal I$，未把 $F^*$ 与其无误差主项无来源地混同。

逐项微分真实 $Q_{\rm can}$ 得
$$
\begin{aligned}
Q'(Z)-2Q(Z)/Z
={}&F_Zv_0-\frac{H_Z}{Z}v_3^*\\
&+\delta_F(Zv_0+v_1)+\frac{r_Z}{Z}(Zv_2^*+v_3^*)\\
&+E_Q'(Z)-\frac2Z E_Q(Z).
\end{aligned}
\tag{15}
$$
现在用 $v_0=\lambda\mathbf1$ 及 (1) 中真实 $v_3^*$ 的完整误差，定义
$$
\alpha_Z=\lambda F_Z-\beta_sH_Z/Z,\qquad
\Theta_Z=\gamma H_Z/Z,
$$
$$
\begin{aligned}
\varepsilon_Z={}&
\delta_F(Zv_0+v_1)+\frac{r_Z}{Z}(Zv_2^*+v_3^*)\\
&+E_Q'(Z)-\frac2Z E_Q(Z)-\frac{H_Z}{Z}E_v.
\end{aligned}
$$
于是有完整真实方向身份
$$
\boxed{
Q'(Z)-2X/Z=\alpha_Z\mathbf1-\Theta_Z e_B+\varepsilon_Z.
}
\tag{16}
$$
$\Theta_Z$ 由旧 $\gamma$ 和 (9)–(10) 为单位；$\alpha_Z$ 不反演。$\varepsilon_Z$ 的全部四个实际坐标经 (11)、(14) 和已列原误差返回 $\mathcal I$。没有将曲率或导向量设成自由变量，也没有用一个任意参数点代替 Z。

## 5. 完整最高一 jet 与原零点第二矩

完整原最高多项式仍为
$$
F_P(T)=P(Q(T))+\rho U(T)^3,
$$
$$
P(v)=\frac12\tau(v^3)-\frac32\tau(v)\tau(v^2)+\tau(v)^3.
\tag{17}
$$
全部十六系数保留，故 $F_P(Z)$、$F_P'(Z)$ 是它们的普通组合。

因 $\tau1=1$，有 $DP(X)[\mathbf1]=0$、$DP(X)[X]=3P(X)$。保持 (8) 中两个原定义误差，Euler 和 (17) 准确给
$$
DP(X)[Q'(Z)-2X/Z]
=F_P'(Z)-\frac6Z F_P(Z)
-3\rho u_0^2\left(u_1-\frac{2u_0}{Z}\right).
$$
结合 (16)，定义
$$
\boxed{
\mathcal T_Z=
DP(X)[\varepsilon_Z]-F_P'(Z)+\frac6Z F_P(Z)
+3\rho u_0^2\left(u_1-\frac{2u_0}{Z}\right).
}
\tag{18}
$$
则有字面恒等
$$
\boxed{\Theta_Z\,DP(X)[e_B]=\mathcal T_Z.}
\tag{19}
$$
$\mathcal T_Z$ 每项都在原理想。尤其即使在尚未落实实际列定义的大环中，(18) 仍保 U/U′ 的全部三次误差；在真实 K 定义环中末项字面为零。

对任意活动元 X，而不是只对 B 节点行，直接微分 (17) 给
$$
\boxed{
\frac{2}{3b}DP(X)[e_B]
=X_B^2-2\mu_ZX_B-\tau(X^2)+2\mu_Z^2
=X_B(X_B-2\mu_Z)-E_Z^Q.
}
\tag{20}
$$
这里的 $E_Z^Q$ 是原零点第二矩 (6)，不是活动 mean $E_B$，也不是新增 $E(Q(Z))$。

由 (5)、(6)、(19)–(20)，得到本篇主要普通身份
$$
\boxed{
U_B-2m
=\frac{E_Z^{\rm phys}}{U_B}
+\frac{2\sigma_Z^2}{3b\,U_B\,\Theta_Z}\,\mathcal T_Z.
}
\tag{21}
$$
右端第一项经原五列左逆回原六 mean；第二项经 (18)、(16)、(14)、(11)、(8) 逐项回完整最高梯度和真实几何定义。所有分母只有原 $b,U_B,\sigma_Z$ 与已经由原式支付的 $Z,H_Z,A_\infty,k,\tau_0,C,\gamma$。式 (21) 不需要再反 $\mu_Z$。

因此
$$
\boxed{U_B-2m\in\mathcal I}
\tag{22}
$$
在整个当前原图成立，保留原迹 $a=0$、其它零头和所有 nil 厚度。没有借用四约化点图中关于邻值的单位结论。

## 6. 已成 B 完整梯度比例的准确特化

令 $g=g_B$、$x=\tau(g)$，原 Gram 算子仍为 D，$D\mathbf1=\mathbf d$、$2f_{\rm tr}=\tau(\mathbf d)$。旧完整梯度稿已把实际四维线性泛函
$$
\mathcal L_B=3U_BDN(g)-2mDP(g)
$$
的全部坐标返回原理想。置 $\delta_m=U_B-2m$，则准确
$$
\boxed{
3DN(g)-DP(g)
=\mathcal L_B/U_B-(\delta_m/U_B)DP(g).
}
\tag{23}
$$
(21) 给新增的第二项；第一项的来源仍是旧完整比例，不把旧结论重复登记为新输入。

为保完整向量误差，记
$$
\lambda_m=2m/U_B,\qquad
\mathscr R_\lambda=
Dg+2(\mathbf d-f_{\rm tr})g-2x\mathbf d
-\lambda_m g^2+2\lambda_m xg.
$$
旧稿 (28) 给
$$
\frac2{3U_B}\mathcal L_B(v)
=\tau\bigl([\mathscr R_\lambda+\lambda_mE_B\mathbf1
+(4\lambda_m-4)J_B\mathbf1]v\bigr).
$$
以原 Frobenius 逆仅用旧 $d,b,c$，令 $\mathcal W_B$ 为右侧方括号的实际四坐标向量；其全部坐标均有原标签。因为 $1-\lambda_m=\delta_m/U_B$，字面
$$
\boxed{
\begin{aligned}
&Dg+2(\mathbf d-f_{\rm tr})g-2x\mathbf d-g^2+2xg\\
&\qquad=\mathcal W_B-\lambda_mE_B\mathbf1
-(4\lambda_m-4)J_B\mathbf1
-\frac{\delta_m}{U_B}(g^2-2xg).
\end{aligned}}
\tag{24}
$$
右端完全回原。因此在原商中
$$
\boxed{
Dg_B=g_B^2+(2f_{\rm tr}-2x_B)g_B
+2x_B\mathbf d-2\mathbf d\,g_B.
}
\tag{25}
$$
乘法始终是实际 dual-number 加两个 simple 因子的乘法；D 是原固定 K 产生的算子。没有将 (25) 中的向量或二次项改成自由 Gram 数据。

## 7. 无穷远、原定义误差与条件逆的回升

当前 R 帧中 Z 有限，因为原 R/Z 支撑差为单位。新的 (9) 进一步支付的是已经完成实际平移后的 Z 坐标；这不假设原固定数值坐标的 Z 非零。原位置处于无穷远时，先按既有两个 R 图同时运输 $K_M=S_M^{\mathsf T}KS_M$、全部五次列、原尺度及 A 的 germ/value 项，再作行列式为 1 的真实平移。各证明中的 T 微分只作用于截面变量，不对基参数取导数。

(7) 来自该同步运输后的同一 K；(4)–(6) 保相同零列尺度；(14)–(16) 保实际四基和全部恢复误差。因此这里没有只在一个数值 R/Z 图上得结论，或把某个 Möbius 后的固定矩阵端点排除搬到全部位置。

在显示式中若写入了一个条件单位 u 的字面逆，使用其已列普通身份 $ui=1-e$、$e\in\mathcal I$，对所需有限正整数 N 有
$$
1=(ui)^N+e\sum_{j=0}^{N-1}(ui)^j.
\tag{26}
$$
这把清分母后的每个式子回到原环。本篇新单位 Z、H(Z)、$h+2Z$ 分别由 (9)、(10)、(12) 明确付款；其它单位均有 §1 原来源。整个 (11)、(21)、(24) 都保非约化厚度，不以支集分解代替普通理想返回。

## 8. 本篇新增结论与尚余范围

新增的是实际零点自极到 (11) 的固定位置方程、原零点第二矩和最高一 jet 到 (21) 的完整普通返回，以及由此对旧完整梯度比例作 (23)–(25) 的实际特化。$U$ 的因式 (13) 与旧 p20/d0 付款不另记为独立结论。

仍须同时保留真实 A²、全部固定 K 位置条件、完整原 P/N、三个剩余活动/confluent mean 和原尺度；本篇未把这些原条件换成自由向量模型。非整零 marked 三次、e1 与跨层 nil 都保持各自原范围。数学程序执行次数继续为 0；没有新 FIRST 或旧冻结尾的重排、换算法及续算。
