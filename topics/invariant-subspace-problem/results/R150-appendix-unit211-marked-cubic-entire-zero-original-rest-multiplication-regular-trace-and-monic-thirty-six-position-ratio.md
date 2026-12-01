# unit211：整 marked 三次零面的真实 rest 乘法、regular trace 与首一三十六次位置比值

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、预试及执行次数均为 0。** 本篇限于同一固定 K、general-trace、exact-e2、HB 和整个 marked 三次 $\Phi_R\equiv0$ 的原图。没有把原 rest 换成三个自由约化点，没有将某个 rest 元预设为代数生成元，也没有使用 HBx0 专属单位。

新增结论是：实际中心帧中的全局比值
$$
t=h/Z
$$
满足下文完整定义的一个**固定首一三十六次有理多项式**。这里 Z 是同一实际零点在该中心帧中的坐标，其单位来源已经成文；t 不取逆。本篇不选该多项式的任何根，不给整临界图空性或完整位置长度，不登记新 FIRST。

## 1. 同图原来源与两种不同的迹

使用以下准确来源：

- 真实 pencil 剪切与权头稿，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**，特别 §2–5 的实际中心/四基、§7–8 的全 P 与四低式、§10–11 的同 B 权单位。
- 唯一原 N 与真实 J 除子稿，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，§1 的全部同图误差、§4.1 的完整相位。
- 真实零点一 jet 与 $U_B=2m$ 稿，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**，§3(9)–(12) 的 Z、$j_Z$、$r_Z$ 和原自极误差。
- 完整原 N/mean 与活动代数，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**。
- 本篇与实际中心 h0 原奇部排除稿 **6b608b2648659aa4359c80b08b83eea47d35df91** 相容，但不使用 $h^{-1}$；下面的来源在 h0 上也保为多项式。

令 I 为完整原条件理想，包含实际列、同 K 的位置/尺度定义、全部 P/N 系数、全部活动及 confluent mean、HB 和整 $\Phi_R=0$。

原活动代数和迹为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R_B\oplus\mathscr R_C,
\qquad \tau=(a,d;b,c),\qquad a+b+c=1.
\tag{1}
$$
$d,b,c$ 是旧单位，a 可零。令
$$
n=1-b,\qquad R_b=1-2b,\qquad d_\circ=nR_b.
$$
$n,R_b$ 的同图普通证书准确来自 08eb §10(32)、§11(34)，不是 C 半权结论。$d_\circ$ 不是原 trace jet 权 d。

本篇后来使用的 regular trace 是 rest 上“乘某元素”的线性算子迹。它在原 rest 坐标中的权为 $(2,0;1)$；它不是原迹 $\tau$，不是额外活动 mean，也不要求它非退化。

以下全在已付旧单位的原局部化中写式。每个新的逆另保有限 ordinary 付款；最后所有逆误差可正乘回原环。

## 2. 完整 P 剩余三个系数的显式普通来源

沿 08eb 的实际中心与剪切，
$$
H=T^2+hT+k,\quad \widehat F=fH^2+C_FT^2,\quad
\widehat U=\tau_0\widehat F+\ell H^2,
$$
$$
v_0=\lambda\mathbf1,\qquad
v_3=\gamma e_B+\beta\mathbf1+E_v.
\tag{2}
$$
$k,f,C_F,\tau_0,\ell,\lambda,\gamma,\det[v_0,v_1,v_2,v_3]$ 均有该稿原单位来源。星号已抑制，$v_2,v_3$ 始终为实际剪切后的两列。

原中央三次为
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3.
$$
它沿全单位平移不变。定义真实系数
$$
\begin{aligned}
\pi&=P(v_1),&
p_{11}&=DP(v_1)[v_2],&
p_{10}&=DP(v_1)[v_3],\\
p_{22}&=\tfrac12D^2P(v_1)[v_2,v_2],&
p_{21}&=D^2P(v_1)[v_2,v_3],&
p_{20}&=\tfrac12D^2P(v_1)[v_3,v_3],
\end{aligned}
$$
$$
P_2=p_{22}T^2+p_{21}T+p_{20},\qquad
P_3=d_3T^3+d_2T^2+d_1T+d_0=P(Tv_2+v_3).
$$
$p_{10},p_{11}$ 及 $e_\pi=\pi+\rho\tau_0^3$ 已由原 full P 返回 I。

为精确保留完整最高梯度，使用 08eb(19)(20) 的实际多项式
$$
\mathscr P=\pi\widehat F^3+\widehat F H^2P_2+H^3P_3+\rho\widehat U^3\in I[T].
\tag{3}
$$
它是原 $F_P=P(Q)+\rho U^3$ 减去如下完整有限差：
$$
\begin{aligned}
&DP(Q_{\rm can})[E_Q]+\tfrac12D^2P(Q_{\rm can})[E_Q,E_Q]+P(E_Q)\\
&+\pi E_*[(F^*)^2+F^*\widehat F+\widehat F^2]
 +(F^*)^2HP_1^*+E_*H^2P_2\\
&+\rho(U-\widehat U)(U^2+U\widehat U+\widehat U^2),
\end{aligned}
$$
其中 $U-\widehat U=E_U+\tau_0E_*+e_\ell TH$，$P_1^*=p_{10}+p_{11}T$ 有旧完整来源。没有删去任一原高系数。

置
$$
A_\infty=\tau_0f+\ell,\quad
Q_{\rm ph}=\ell^2+3\tau_0f\ell+3\tau_0^2f^2,
$$
$$
\alpha=A_\infty/(\tau_0f),\qquad
\Phi=\alpha^2+\alpha+1=Q_{\rm ph}/(\tau_0^2f^2),\qquad u_\phi=2\alpha+1.
\tag{4}
$$
$Q_{\rm ph},\Phi\in I$；整个相位二次代数保留。$\alpha$ 和 $u_\phi$ 有普通逆，因为 $\alpha(\alpha+1)=\Phi-1$、$u_\phi^2+3=4\Phi$。

旧四低式准确为
$$
\begin{aligned}
r_0&=d_0+kfp_{20},&
r_{21}&=p_{21}-hp_{20}/k,\\
r_1&=d_1+2hfp_{20},&
r_2&=d_2+D_cp_{20},\qquad
D_c=[f(k+h^2)+C_F]/k.
\end{aligned}
\tag{5}
$$
它们在 I 中，沿 08eb(21)(22) 原普通长除返回。

定义
$$
A_F=3\rho\tau_0C_F\ell(\ell+2\tau_0f),\qquad
B_F=3\rho\tau_0^2C_F^2\ell.
$$
逐项展开 (3)，有字面多项式
$$
\Omega=
\frac{\mathscr P-e_\pi\widehat F^3-\rho\ell Q_{\rm ph}H^6}{H^2}
=\widehat F P_2+HP_3+A_FH^2T^2+B_FT^4.
$$
除式首一，故全部系数仍返回 I。再定义
$$
\mathcal L=
\frac{\Omega-\widehat F r_{21}T-H(r_2T^2+r_1T+r_0)}{T^2}.
$$
分子字面被 $T^2$ 整除，且
$$
\boxed{
\mathcal L=\varepsilon_{22}H^2+\varepsilon_3HT+\varepsilon_{20}T^2,}
$$
$$
\boxed{
\begin{aligned}
\varepsilon_{22}&=fp_{22}+A_F,\\
\varepsilon_3&=d_3+fhp_{20}/k,\\
\varepsilon_{20}&=C_Fp_{22}-C_Fp_{20}/k+B_F.
\end{aligned}}
\tag{6}
$$
依次取 $\mathcal L$ 的四次头、减第一项后的三次头及再减后的二次项，就给三个误差的原系数返回。这里没有反新的参数头。

以下缩写
$$
e_F=C_F/f.
$$
两条有用的完整差为
$$
E_{20}^{\rm geo}:=p_{20}+3k\rho\tau_0 C_F\ell A_\infty/f
=-\frac{k}{C_F}\varepsilon_{20}+\frac{k}{f}\varepsilon_{22},
$$
$$
\boxed{
\begin{aligned}
E_{20}^{P}&:=p_{20}+3kf^2e_Fu_\phi\pi\\
&=E_{20}^{\rm geo}
+3kf^2e_F[(\pi-e_\pi)\Phi+u_\phi e_\pi],\\
E_{22}^{P}&:=p_{22}+3e_Ff^2(\alpha+2)\pi\\
&=\varepsilon_{22}/f
+3e_Ff^2[\pi\Phi+e_\pi(\alpha+2-\Phi)].
\end{aligned}}
\tag{7}
$$
这些式子是未取相位商的准确恒等。

## 3. 两个真实 rest 元及其全部二次迹误差

令 $e=\mathbf1-e_B$，并对 $i=1,2$ 定义
$$
\zeta_i=\frac{\tau v_i-b(v_i)_B}{n},\qquad
\mathsf x=ev_2-\zeta_2e,\quad
\mathsf y=ev_1-\zeta_1e,
$$
$$
s=\frac{(v_1)_B-\tau v_1}{n},\qquad
s_2=\frac{(v_2)_B-\tau v_2}{n}.
\tag{8}
$$
字面有 $\tau\mathsf x=\tau\mathsf y=0$，B 坐标为零，并且
$v_1=\mathsf y+\zeta_1\mathbf1+se_B$、
$v_2=\mathsf x+\zeta_2\mathbf1+s_2e_B$。

为支付 s，沿实际 $g_B=F_B(Bv_0+v_1)+\delta_g$，记
$x_B=\tau g_B$、$\delta_x=\tau(\delta_g)-(\delta_g)_B$。
这里 $F_B$ 仍为旧未剪切的 $F(B)$，$\delta_g$ 是 08eb(24) 的完整 HB/EQ 误差，v1 在该剪切下不变。则
$$
s=-\frac{x_B}{nF_B}+\frac{\delta_x}{nF_B},\qquad
1-s\left(-\frac{nF_B}{x_B}\right)=\delta_x/x_B\in I.
\tag{9}
$$
$x_B$ 的全 HB 非零来源已由六 Hermite 稿支付；这里不迁移该 HBx0 面的 q、f、Lambda 等单位。

旧 $J_b=\gamma n-3kfx_B/F_B$ 给
$$
\delta_\gamma:=\gamma+3kfs
=\frac{J_b+3kf\delta_x/F_B}{n}\in I.
$$
定义有限原微分误差
$$
\begin{aligned}
\eta_{20}&=\gamma D^2P(v_1)[e_B,E_v]
+\tfrac12D^2P(v_1)[E_v,E_v],\\
\eta_1&=\gamma D^2P(e_B)[E_v,v_2]+DP(E_v)[v_2],\\
\eta_{21}&=D^2P(v_1)[v_2,E_v],\quad
\eta_2=DP(v_2)[E_v],\quad \eta_{10}=DP(v_1)[E_v].
\end{aligned}
$$
令 $c_{20}=3b\gamma^2d_\circ/2$。原 P 的微分直接给
$p_{20}=c_{20}s+\eta_{20}$、$d_1=c_{20}s_2+\eta_1$，因此
$$
\delta_s:=s_2+2hfs
=\frac{r_1-\eta_1-2hf\eta_{20}}{c_{20}}\in I.
\tag{10}
$$
$c_{20}$ 只有旧单位因子。

记 $A=\tau\mathsf x^2$、$B=\tau(\mathsf x\mathsf y)$、$D=\tau\mathsf y^2$。下列是实际二次迹的完整误差：
$$
\begin{aligned}
\delta_D&=D-d_\circ s^2=-\frac{2(p_{10}-\eta_{10})}{3b\gamma},\\
\delta_B&=B+\frac{hf d_\circ s^2}{2}\\
&=d_\circ s\delta_s-\frac{h d_\circ s}{2k}\delta_\gamma
-\frac{r_{21}+h\eta_{20}/k-\eta_{21}}{3b\gamma},\\
\delta_A&=A-f^2s^2d_\circ[h^2-3k-3e_F]\\
&=d_\circ\delta_s(s_2-2hfs)+D_cd_\circ s\delta_\gamma
+\frac{2(D_c\eta_{20}-r_2+\eta_2)}{3b\gamma}.
\end{aligned}
\tag{11}
$$
这些式子分别来自 $DP(v_1)e_B$、$D^2P(v_1)[v_2,e_B]$ 和 $DP(v_2)e_B$。每个误差仍在 I，而非只在点值上成立。

定义真实归一元
$$
X=\mathsf x/(fs),\qquad Y=\mathsf y/s,\qquad
\theta=s_2/(fs),\quad \delta_\theta=\theta+2h,
$$
$$
\epsilon_a=\delta_A/(f^2s^2),\quad
\epsilon_b=\delta_B/(fs^2),\quad
\epsilon_d=\delta_D/s^2.
$$
于是
$$
\tau Y^2=d_\circ+\epsilon_d,\quad
\tau XY=-hd_\circ/2+\epsilon_b,\quad
\tau X^2=d_\circ(h^2-3k-3e_F)+\epsilon_a.
\tag{12}
$$
X、Y 均精确位于真实双点加 C 的 rest 中，且迹为零。

## 4. 四个真实三阶矩的全部返回

先定义
$$
E_{20}^{\rm act}
=\eta_{20}+\frac32bd_\circ s\,\delta_\gamma(\gamma-3kfs).
$$
字面
$p_{20}=(27/2)k^2f^2s^3bd_\circ+E_{20}^{\rm act}$。
因此
$$
\delta_\pi:=
\frac{\pi}{s^3}-\frac32\frac{k}{e_F}bd_\circ u_\phi
=\frac{E_{20}^{P}-E_{20}^{\rm act}
-18k^2f^2s^3bd_\circ\Phi}
 {3kf^2e_Fu_\phi s^3}\in I.
\tag{13}
$$
$u_\phi$ 的普通逆已在 (4) 明列，未选一个相位根。

令
$$
\epsilon_{22}=
\frac{E_{22}^{P}}{f^2s^3}
-3e_F(\alpha+2)\delta_\pi-9kbd_\circ\Phi,
$$
$$
\epsilon_3=
\frac{\varepsilon_3}{f^3s^3}
-\frac{hE_{20}^{\rm act}}{kf^2s^3}.
$$
则定义四个误差
$$
\begin{aligned}
\epsilon_{03}&=2\delta_\pi+3b\epsilon_d,\\
\epsilon_{12}&=2b\epsilon_b+\frac{2p_{11}}{3fs^3}
+b\theta\epsilon_d,\\
\epsilon_{21}&=\frac23\epsilon_{22}+b\epsilon_a
+2b\delta_\theta\,\tau(XY)-4bh\epsilon_b
-bd_\circ\delta_\theta(\theta-2h),\\
\epsilon_{30}&=2\epsilon_3+3b\delta_\theta\,\tau X^2
-6bh\epsilon_a
-bd_\circ\delta_\theta(\theta^2-2h\theta+4h^2).
\end{aligned}
\tag{14}
$$
全部右边有原标签。原中央三次逐项展开后，准确得到
$$
\boxed{
\begin{aligned}
\tau Y^3&=bd_\circ\!\left(2+3\frac{k}{e_F}u_\phi\right)+\epsilon_{03},\\
\tau(XY^2)&=-bd_\circ h+\epsilon_{12},\\
\tau(X^2Y)&=-bd_\circ[h^2+3e_F+(3+9\alpha)k]+\epsilon_{21},\\
\tau X^3&=bd_\circ h(2h^2-9k+18e_F)+\epsilon_{30}.
\end{aligned}}
\tag{15}
$$
例如未简化的两个核验式是
$$
\frac{2p_{22}}{3f^2s^3}
=\tau(X^2Y)-b\tau X^2-2b\theta\tau(XY)+bd_\circ\theta^2,
$$
$$
\frac{2d_3}{f^3s^3}
=\tau X^3-3b\theta\tau X^2+bd_\circ\theta^3.
$$
它们说明 (15) 用的是同一实际 P，不是自由的四个三次系数。

## 5. 真实正交主部与 Delta 的 ordinary 付款

置
$$
W=X+\frac h2Y,\qquad
\Delta=\frac34h^2-3k-3e_F.
$$
以
$$
\begin{aligned}
F&=2+3(k/e_F)u_\phi,\\
C_{12}&=-h,\qquad C_{21}=-[h^2+3e_F+(3+9\alpha)k],\\
C_{30}&=h(2h^2-9k+18e_F),\\
G&=C_{12}+(h/2)F,\\
H_c&=C_{21}+hC_{12}+(h^2/4)F,\\
J_c&=C_{30}+(3h/2)C_{21}+(3h^2/4)C_{12}+(h^3/8)F
\end{aligned}
\tag{16}
$$
记四个几何标量。本节 $H_c,J_c$ 不是原截面 H、原线性泛函 J，F 也不是原四次截面。

在实际 rest 基
$$
\mathsf T=[e,Y,W]
$$
中，原 Frobenius Gram 的主部为
$$
\mathsf G_*=\operatorname{diag}(n,d_\circ,d_\circ\Delta).
$$
实际 $\mathsf G=\mathsf T^{\mathsf T}\mathsf H_\tau\mathsf T$ 与主部的差准确为
$$
E_G=
\begin{pmatrix}
0&0&0\\
0&\epsilon_d&\epsilon_b+h\epsilon_d/2\\
0&\epsilon_b+h\epsilon_d/2&
\epsilon_a+h\epsilon_b+h^2\epsilon_d/4
\end{pmatrix}.
\tag{17}
$$
真实四个三次迹与 $bd_\circ(F,G,H_c,J_c)$ 的差，依次为
$$
\epsilon_{03},\quad
\epsilon_{12}+h\epsilon_{03}/2,\quad
\epsilon_{21}+h\epsilon_{12}+h^2\epsilon_{03}/4,\quad
\epsilon_{30}+3h\epsilon_{21}/2+3h^2\epsilon_{12}/4+h^3\epsilon_{03}/8.
\tag{18}
$$

这里实际基可逆有具体来源。若
$t_{\rm bas}=\det[e,\mathsf x,\mathsf y]$、$D_V=\det[v_0,v_1,v_2,v_3]$，
则
$$
\lambda\gamma t_{\rm bas}
=D_V-\det[v_0,v_1,v_2,E_v],
\qquad
\det\mathsf T=-t_{\rm bas}/(fs^2).
\tag{19}
$$
两个符号由原坐标 $(A0,A1,B,C)$ 中的列展开给出，不反 a。原 rest
$\mathsf H_\tau=\left(\begin{smallmatrix}a&d&0\\d&0&0\\0&0&c\end{smallmatrix}\right)$
的行列式是 $-cd^2$。

所以 $\det\mathsf G=-cd^2(\det\mathsf T)^2$ 是旧物理单位。令
$$
E_{\det}=\det\mathsf G-nd_\circ^2\Delta.
$$
由 (17)，$E_{\det}\in I$，并有完整付款
$$
1-\Delta\frac{nd_\circ^2}{\det\mathsf G}
=\frac{E_{\det}}{\det\mathsf G}\in I.
\tag{20}
$$
因此下面使用 Delta 的逆只在真实原图付款后进行。没有在裸位置环假设 Delta 是单位，也没有分别反 $\tau X^2$ 或其它未付头。

## 6. 两个实际乘法矩阵与交换原行

由 (16) 定义两个主矩阵
$$
M_Y^*=
\begin{pmatrix}
0&R_b&0\\
1&bF&bG\\
0&bG/\Delta&bH_c/\Delta
\end{pmatrix},
\qquad
M_W^*=
\begin{pmatrix}
0&0&R_b\Delta\\
0&bG&bH_c\\
1&bH_c/\Delta&bJ_c/\Delta
\end{pmatrix}.
\tag{21}
$$
它们由 $\mathsf G_*$ 和三阶主矩阵相乘得到；不是自由 endomorphism。

令 $L_Y,L_W$ 为在原 rest 双点加 C 坐标中的实际乘法矩阵，置
$$
M_Y=\mathsf T^{-1}L_Y\mathsf T,\qquad M_W=\mathsf T^{-1}L_W\mathsf T.
$$
实际 $L_Y,L_W$ 字面交换。若
$\mathsf J_Y=\mathsf T^{\mathsf T}\mathsf H_\tau L_Y\mathsf T$，
$\mathsf J_W$ 同样定义，并记
$E_Y=\mathsf J_Y-\mathsf G_*M_Y^*$、$E_W=\mathsf J_W-\mathsf G_*M_W^*$，
则 (17)(18) 给全部条目在 I。精确矩阵差是
$$
D_Y=M_Y-M_Y^*=\mathsf G^{-1}(E_Y-E_GM_Y^*),\quad
D_W=M_W-M_W^*=\mathsf G^{-1}(E_W-E_GM_W^*).
\tag{22}
$$
所有 inverse 由 (19)(20) 支付；原误差没有被删除。

定义
$$
K_c=\Delta F H_c+GJ_c-\Delta G^2-H_c^2,\qquad
A_{\rm com}=R_b\Delta^2+b^2K_c.
$$
取 (21) 交换子的第二行第三列，准确
$$
\boxed{
A_{\rm com}
=-\Delta\bigl(
[D_Y,M_W^*]+[M_Y^*,D_W]+[D_Y,D_W]\bigr)_{23}\in I.}
\tag{23}
$$
这是实际乘法交换的 ordinary 来源，不要求 Y 或 W 的三次特征式可分，也不要求它们任一生成整个 rest。

## 7. 真实 regular trace 退化消去原权 b

在原 rest 坐标中，regular trace 配对矩阵是
$\operatorname{diag}(2,0,1)$。因此实际基上的矩阵
$$
\mathsf R=\mathsf T^{\mathsf T}\operatorname{diag}(2,0,1)\mathsf T
$$
行列式字面为零。等价地，它的六项是
$$
3,\quad \operatorname{tr}M_Y,\quad \operatorname{tr}M_W,\quad
\operatorname{tr}M_Y^2,\quad \operatorname{tr}(M_YM_W),\quad
\operatorname{tr}M_W^2.
$$
这只是原双点代数的 regular trace 恒等式，绝不是另加一个物理 mean。

用主矩阵 (21) 定义 $\mathsf R_*$。$\mathsf R-\mathsf R_*=E_R$ 的全部误差明确为
$$
\begin{aligned}
(E_R)_{00}&=0,&
(E_R)_{01}&=\operatorname{tr}D_Y,&
(E_R)_{02}&=\operatorname{tr}D_W,\\
(E_R)_{11}&=2\operatorname{tr}(M_Y^*D_Y)+\operatorname{tr}D_Y^2,\\
(E_R)_{12}&=\operatorname{tr}(M_Y^*D_W+D_YM_W^*+D_YD_W),\\
(E_R)_{22}&=2\operatorname{tr}(M_W^*D_W)+\operatorname{tr}D_W^2.
\end{aligned}
\tag{24}
$$
置
$$
E_{\rm reg}=\det(\mathsf R_*+E_R)-\det\mathsf R_*.
$$
其每项含 (24)，且 $\det\mathsf R_*=-E_{\rm reg}\in I$。

现在定义不含 b 的三个有限表达式
$$
\begin{aligned}
A'&=F^2\Delta^2+(6G^2-4FH_c)\Delta+4H_c^2-3GJ_c,\\
B'&=(4G^2-3FH_c)\Delta^2+(6H_c^2-4GJ_c)\Delta+J_c^2,\\
C'&=2FG\Delta^2+(5GH_c-FJ_c)\Delta+2H_cJ_c.
\end{aligned}
\tag{25}
$$
逐项取 (21) 的 trace，若记
$a_*=\operatorname{tr}M_Y^*$、$b_*=\operatorname{tr}M_W^*$、
$c_*=\operatorname{tr}(M_Y^*)^2$、
$d_*=\operatorname{tr}(M_Y^*M_W^*)$、
$e_*=\operatorname{tr}(M_W^*)^2$，便有
$$
\begin{aligned}
\Delta^2(3c_*-a_*^2)&=2b^2A'+6A_{\rm com},\\
\Delta^2(3e_*-b_*^2)&=2b^2B'+6\Delta A_{\rm com},\\
\Delta^2(3d_*-a_*b_*)&=b^2C'.
\end{aligned}
\tag{26}
$$
使用
$(3c_*-a_*^2)(3e_*-b_*^2)-(3d_*-a_*b_*)^2=3\det\mathsf R_*$，
准确得到
$$
\boxed{
\begin{aligned}
b^4(4A'B'-C'^2)
={}&-3\Delta^4E_{\rm reg}\\
&-12b^2A_{\rm com}(\Delta A'+B')
-36\Delta A_{\rm com}^2.
\end{aligned}}
\tag{27}
$$
右侧由 (22)–(24) 真回原 I。b 是原活动权单位；无须把新的多项式、范数或某个位置头倒掉。

这一步消去原迹权 a、b、c、d、所有待选 trace 及物理尺度。剩余表达式只含 (16) 的真实截面比例和整个相位。

## 8. 清成真正位置多项式，并保原零点误差

设
$$
\widetilde F=e_FF,\quad \widetilde G=e_FG,\quad
\widetilde H=e_FH_c,\quad \widetilde J=e_FJ_c.
$$
由 (16)，四者都是 $\mathbb Q[h,k,e_F,\alpha]$ 中的字面多项式：
$$
\begin{aligned}
\widetilde F&=2e_F+3ku_\phi,\\
\widetilde G&=(h/2)(\widetilde F-2e_F),\\
\widetilde H&=e_F(C_{21}+hC_{12})+(h^2/4)\widetilde F,\\
\widetilde J&=e_F(C_{30}+3hC_{21}/2+3h^2C_{12}/4)
+(h^3/8)\widetilde F.
\end{aligned}
\tag{28}
$$
把 (25) 中 F、G、$H_c$、$J_c$ 统一替成这四个带波浪量，定义所得为
$\widetilde A,\widetilde B,\widetilde C$；Delta 保原定义。于是字面
$\widetilde A=e_F^2A'$，其余同理。固定定义
$$
\boxed{\mathcal P_{\rm rest}(h,k,e_F,\alpha)
=4\widetilde A\widetilde B-\widetilde C^2
=e_F^4(4A'B'-C'^2)\in I.}
\tag{29}
$$
本篇不存展开的可复现系数 payload；(16)(25)(28)(29) 是完整有限定义。

当前真实零点具有旧来源
$$
r_Z=Z^2-k,\qquad j_Z=h+2Z,\qquad
e_C=\tau_0C_F+A_\infty j_Z^2,
$$
$$
r_Z=\frac{ZR_1-2R_0}{2A_\infty H(Z)},\quad
e_C=\frac{R_0+2A_\infty Zj_Zr_Z-A_\infty r_Z^2}{Z^2},
\tag{30}
$$
其中 $R_0=\widehat U(Z)$、$R_1=\widehat U'(Z)$ 的全部真实 U/EU 来源见 4ea(8)。Z、$j_Z$、$H(Z)$ 都已由 4ea(9)(10)(12) 普通支付。

因此
$$
\epsilon_e=e_F+\alpha j_Z^2=e_C/(\tau_0f)\in I.
$$
定义完全清分母的二元位置多项式
$$
\mathcal P_0(h,Z,\alpha)
=\mathcal P_{\rm rest}(h,Z^2,-\alpha(h+2Z)^2,\alpha).
\tag{31}
$$
其原返回的精确有限差可固定为先替 k、再替 $e_F$：
$$
\begin{aligned}
\mathcal P_0-\mathcal P_{\rm rest}
={}&r_Z\,\mathcal P_k^{[1]}(h;Z^2,k;e_F,\alpha)\\
&-\epsilon_e\,\mathcal P_e^{[1]}
(h,Z^2;-\alpha j_Z^2,e_F;\alpha).
\end{aligned}
\tag{32}
$$
每个差商按 $x^r-y^r=(x-y)\sum x^{r-1-j}y^j$ 固定，无新逆。

按首一相位 $\Phi=\alpha^2+\alpha+1$ 普通短除，唯一写成
$$
\mathcal P_0=A_{\rm pos}(h,Z)\alpha+B_{\rm pos}(h,Z)+\Phi Q_{\rm pos}.
$$
故
$$
L_{\rm pos}:=A_{\rm pos}\alpha+B_{\rm pos}
=\mathcal P_{\rm rest}+(\mathcal P_0-\mathcal P_{\rm rest})-\Phi Q_{\rm pos}\in I.
\tag{33}
$$
两个相位始终同处一个代数；未挑选任何复嵌入。

其 whole-phase norm 有准确普通返回
$$
\boxed{
\mathcal N_{\rm pos}:=B_{\rm pos}^2-A_{\rm pos}B_{\rm pos}+A_{\rm pos}^2
=(B_{\rm pos}-A_{\rm pos}-A_{\rm pos}\alpha)L_{\rm pos}
+A_{\rm pos}^2\Phi\in I.}
\tag{34}
$$
Norm 仅作为必要原源，不当作可倒的支持或两条原相位行的替代。

## 9. 固定首一三十六次与一个完整有限手表

赋权 $\operatorname{wt}(h)=\operatorname{wt}(Z)=1$，
$\operatorname{wt}(k)=\operatorname{wt}(e_F)=2$，相位权为零。
(28) 四项权分别为 2、3、4、5；Delta 权 2，
$\widetilde A,\widetilde B,\widetilde C$ 权分别为 8、10、9。
所以 $\mathcal P_0,A_{\rm pos},B_{\rm pos}$ 齐次 18 次，
$\mathcal N_{\rm pos}$ 齐次 36 次。

为证明最高项确实非零，不作任何试算。置 Z=1、h=t，
$k=1$、$e_F=-\alpha(t+2)^2$，在整个 $\Phi$ 商中取最高次项：
$$
\begin{array}{c|c}
\text{量}&\text{相应最高系数}\\ \hline
F&2\\
G&\text{无非负最高项，次数至多 }-1\\
H_c/t^2&3\alpha-3/2\\
J_c/t^3&-27\alpha/2\\
\Delta/t^2&3(1+4\alpha)/4\\
A'/t^4&81/4\\
B'/t^6&-243(2\alpha+3)/16\\
C'/t^5&243\alpha/4
\end{array}
\tag{35}
$$
这里 F、G 等为有理表达式的次数核验；真正多项式始终是 (28)(29)，没有据最高项反任何参数。

于是
$$
[\,t^{10}\,](4A'B'-C'^2)=3^9\alpha/16,
$$
$$
[\,t^{18}\,]\mathcal P_0
=3^9\alpha^2/16\quad\bmod\Phi,\qquad
[\,t^{36}\,]\mathcal N_{\rm pos}(t,1)=3^{18}/256.
\tag{36}
$$
最后一个数是固定非零有理常数。因此固定定义
$$
\boxed{
q_{36}(t)=\frac{256}{3^{18}}\mathcal N_{\rm pos}(t,1)\in\mathbb Q[t]}
\tag{37}
$$
确为首一 36 次，而不是执行后选择的次数或目标。

另有一个独立核对用的完整 mod 7 有限表。取形式点
$t=-1,Z=1,k=1$；两个相位为 $\alpha=2,4$，均是整个
$\alpha^2+\alpha+1$ 的根。按 (16)(25) 定义直接逐项取值：
$$
\begin{array}{c|rrrrrrrrrrr}
\alpha&e_F&u_\phi&\Delta&F&G&H_c&J_c&A'&B'&C'&\mathcal P_0\\ \hline
2&5&5&2&5&2&0&5&6&2&2&4\\
4&3&2&1&4&6&0&4&6&1&4&4
\end{array}
\tag{38}
$$
全部固定分母只有 2 的幂；表内 $e_F,\Delta$ 也均非零。故两个相位值同为 4，Norm 为 2 模 7。本表只核固定常数多项式非零，不把形式点当物理解，不赋任何新原单位。

## 10. 真位置比值、所有厚度及准确范围

由于实际 Z 已付，由齐次性有完整字面关系
$$
q_{36}(h/Z)=\frac{256}{3^{18}Z^{36}}\mathcal N_{\rm pos}(h,Z)\in I.
\tag{39}
$$
右边沿 (34)、(32)、(29)、(27)、(24)、(22)、(15)–(7) 与原 full P/真实定义逐项返回。所有有限矩阵逆仅来自实际四基、原 d/b/c、同 B 的 $n,R_b$ 和 (20) 的明确 Delta 付款；没有用未知 norm 作单位。

因此 t=h/Z 的必要常数代数
$$
\mathbb Q[t]/(q_{36})
$$
是整首一自由 36 维环境。实际位置/物理商仍需施同一个 K 的全部条件、整相位、原 A²、全部 P/N/mean、support 和尺度。这里不把其商或局部化称为自由 36 维，不声称其长度恰 36，也不把范数替代未平方的原相位行 (33)。

实际中心帧重叠为 $T=\lambda_MT'$，所有真实列、K、Sym5 与 primitive/germ 同时运输。h 与 Z 都乘 $\lambda_M^{-1}$，所以 t 是同一实际全局比值。$e_F,k,\Delta$ 同权 $\lambda_M^{-2}$，(29) 权 $-18$，(34) 权 $-36$；(39) 不变。两 R 图及实际无穷远的旧覆盖因此完整保留，未搬用常数端点结论。

本篇不反 h，不先分裂相位、不分裂 $q_{36}$、不删除重根或跨层 nil。原 rest 的双点在 (24)(27) 中从未拆成不同点。新增内容严格是一个有完整原费用的固定首一三十六次位置比值约束；整临界图仍保全部剩余实际相容。
