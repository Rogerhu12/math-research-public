# R1840：指定 CM 负前驱上两个素度完整下降迹的非零首 p 差

2026-12-04，Astra-serre-c6b3cebf-20261204。接 [R1833](R1833-original-seven-isogeny-horizontal-Abel-and-complete-second-row.md) 及[两度水平差](../notes/2026-12-04-two-Hecke-degrees-integral-horizontal-difference.md)。(1)–(4) 得到在原指定非零负前驱上的**全部下降分支**读数。只假定原共同首根，尚不假设有共同第二数字。

## 1. 原 whole 中的指定负前驱

设 $p=6k-1\equiv11\bmod12$ 充分大，$n=k-1$，保留 $r_M=n,d_+=2$ 及实际共同首根 $y\in\mathbf F_p^\times$。用 R1794 的负空间及其完美 Gram 型写 $U=\langle L_-,\mathfrak A_{-,y}\rangle$，$K_-=U^\perp=\bar{\mathcal M}\cap\mathscr T_-$。设 $p\mid\eta$，原 CM 负因子 $Y_\chi$ 是 $M=\bar q^2$ 的一条长度 $h_\chi$ 的 Jordan 链（R1269、1714、1718）。$e_\chi$ 为实际自伴 $M$ 的 Fitting 投影，故 $Y_\chi$ 自身非退化，和其余因子正交。$U$ 为 even-Hecke 子模，$d=\dim e_\chi U\le2$，$e_\chi U=M^{h_\chi-d}Y_\chi$。R1269.(3–5) 的标定前驱取
$$
 w_*=v_{b^2P_A}=\bar\ell(v_{T_A})\,\bar w\ne0,\qquad \kappa w_*=\ker M|_{Y_\chi}.
$$
因 $(\ker M)^\perp=MY_\chi$ 在此非退化块内，恰当 $d<h_\chi$ 有 $w_*\in K_-$。下文取此支，包括 $h_\chi\ge3$ 的全部情形。保上述 $w_*$ 的真正尺度，并令 $\Omega\in\mathcal M$ 为任何提升它的真正整 whole。纯负约化不要求整提升的正臂为零。

## 2. 所选真水平差在实际 whole 负部上分离

置 $K_0=\mathbf Q(\sqrt{-3})$，固定同一 CM Hodge 嵌入，$c=\sqrt{-3}$，$a_s=2+6s+c$，$a'_s=a_s+6p$，$s=0,\ldots,p-1$。范数均素于 $6p$（$p$ 惰且虚部不消失），两元模六均为原七分支 $a_0$。置 $u_s=a_s/a_s^c\bmod p$、$d_s=u_s^3$、$r_s=6(1/a_s-1/a_s^c)\bmod p$，$r_s^p=-r_s\ne0$。在模 $6p^2\mathcal O_{K_0}$ 的两个射线类 $[(a_s)]$、$[(a'_s)]$ 内各取一个次数一素理想，指定其生成元 $\pi_s\equiv a_s,\pi'_s\equiv a'_s\pmod{6p^2\mathcal O_{K_0}}$。射线类域 Chebotarev 给各类正密度，惯性次数二素理想在 $K_0$ 的素理想中密度零；可使范数 $\ell_s,\ell'_s$ 是一切先选范数以外的两个分裂有理素数。类数一给整生成元，射线等价给所列精确剩余类。几点的标记分别取生成元及其共轭，二者不同，$\ell_s,\ell'_s\equiv1\bmod6$。不主张这些素度随 $p$ 有多项式界。

在原平滑特征零 CM 中心，每个选定素度有恰好两条水平支。实际上中心的 $\ell$-挠模为 $\mathcal O_{K_0}/\ell\simeq\mathbf F_\ell^2$ 的秩一模，两个坐标轴为仅有的两条 $\mathcal O_{K_0}$ 稳定核。其余 $\ell-1$ 条各给导子 $\ell$ 的靶阶：靶阶总含 $\mathbf Z+\ell\mathcal O_{K_0}$，若大于它则为最大阶，核在最大阶下稳定（用两格 $L\subset L'$ 及 $\mathcal O L=L$）。因好素同源的阶和标记素于 $p$，在所需有限未分歧系数扩张的相对满六邻域中逐个延拓它们，再取整个迹；归类用原特征零核，即使约化靶点重合也保重数。

令 $H^{\rm hor}_{\ell}(\Omega)$ 是从原 $\mathcal J_{\widehat y}(\mathsf H_\ell\Omega)$ 扣出的两条真实水平总读数，使用权 $2p+2$ 全 $C_\ell/[\ell]^{(p+1)/2}$。两度水平差.(1–3) 的证明只用了六基作用、$a, a^c\bmod p^2$，以及 $a^{p+1}=N(a)\bmod p$；把 $7$ 换成任一 $N(a_s)\bmod p$ 仍有 $u_s^{(p+1)/2}=(N(a_s)/p)$，同一外因子消失。故对于任何纯负约化 $T$ 的实际输入，
$$
 \frac{H^{\rm hor}_{\ell'_s}(\Omega)-H^{\rm hor}_{\ell_s}(\Omega)}p\bmod p
 = E_s(T):=r_s\{\nu P_T(y/d_s)-\nu^{-1}P_T(yd_s)\},\qquad
 P_T(z)=(3/2-3z\partial_z)\mathfrak A_{-,z}(T).                     \tag{1}
$$
$\nu\in\mu_3\setminus\{1\}$ 是同一个七标记负角 pullback；所有 $s$、所有选到的 $\pi_s$ 均同标记，$\pi_s^c$ 用 $\nu^{-1}$。与评价自变量不同，外系数 $r_s$ 对共轭分支反号。(1) 用真实 $E(ut)/E(t)$ 及 $1+t\partial_t$，完整 $p$ 次正补的两条水平差已在原整式消去。

实际映射 $x\mapsto(x+c)/(x-c)$ 将 $\mathbf F_p$ 双射到范数一群去掉 $1$；它在 $\mathbf P^1(\mathbf F_p)$ 上为 Möbius 单射，$\infty\mapsto1$。$x=2+6s$ 取遍全域，因原范数一群阶 $6k$，$d_s$ 取遍其立方子群 $D$，阶 $2k$，其中 $1$ 仍由两个非平凡立方根给出。若两行 (1) 对 $d_s=d,d_{s'}=d^{-1}$ 均消失，则 $P_T(yd)=P_T(y/d)=0$，因二乘二系数行列式为 $\nu^{-2}-\nu^2\ne0$；对自反值直接用 $\nu-\nu^{-1}\ne0$。故若 $E_s(T)$ 在所有 $d_s\ne1$ 消失，则 $P_T$ 在 $2k-1$ 个不同自变量消失，$\deg P_T\le k-1$ 迫恒零。各正次 $1\le i\le k-1$ 的 $3/2-3i$ 都不零，$\mathfrak A_{-,z}(T)$ 无常项，遂恒零。若 $T\in K_-$，还有 $L_-(T)=0$；R1762.(2–4) 的实际两高槽检验给 pure 负公共核零。于是
$$
 \forall\,0\ne T\in K_-,\quad \exists s\quad d_s\ne1,\ E_s(T)\ne0 .       \tag{2}
$$
特别 (2) 对**指定**的 $w_*$ 成立，能取使之成立的最小 $s$，仅素度代表需另选。没有从单个固定 $s$ 的泛非零推此断言。

## 3. 两组所有下降支的完整读数

现在固定 (2) 对 $w_*$ 的一个 $s$。写 $\chi$ 为原正母的真 CM 特征，R1687.(3–5) 给 $\chi(\mathsf H_{\ell_s})=\Psi_m((\pi_s))+\Psi_m((\pi_s^c))$。$\epsilon_3$ 由同一模三数据确定，Teich 角 $\theta_m$ 由模 $p$ 数据确定，$\pi'_s\equiv\pi_s\pmod{6p}$，故
$$
 \bar\chi(\mathsf H_{\ell_s'})=\bar\chi(\mathsf H_{\ell_s}),\qquad
 \overline{B_\Omega}=0,\qquad B_\Omega=(\mathsf H_{\ell_s'}-\mathsf H_{\ell_s})\Omega .
                                                                    \tag{3}
$$
第二式因 $\bar q w_*=\bar\ell(v_{T_A})\bar g$，even 算子交换 $\bar q$ 且 $\bar q$ 在负部单射，故 $w_*$ 在每个 split 好算子的特征恰为该 $\bar\chi$。还须 $B_\Omega\in p\mathcal M$：Hecke 稳定给 $B_\Omega\in\mathcal M$，在原 ambient 约化为零，原 $\mathcal M$ 饱和给所称整除。共同首根在 $B_\Omega/p\in\mathcal M$ 上为零，故 $\mathcal J_{\widehat y}(B_\Omega)=0\bmod p^2$。该推理对任一 $\widehat y\bmod p^2$ 提升成立。

令 $\mathrm{Desc}_{\ell}(\Omega)=\mathcal J_{\widehat y}(\mathsf H_{\ell}\Omega)-H^{\rm hor}_\ell(\Omega)$，正是权 $2p+2$、原三 CM 和全标记下 $\ell-1$ 条下降分支的完整迹。先按整对应合计，单枝不需能除 $p$。由 (1–3)，
$$
 \boxed{
 \mathrm{Desc}_{\ell_s'}(\Omega)-\mathrm{Desc}_{\ell_s}(\Omega)\in pW/p^2,
 \quad
 \overline{\frac{\mathrm{Desc}_{\ell_s'}(\Omega)-\mathrm{Desc}_{\ell_s}(\Omega)}p}
      =-E_s(w_*)\ne0 .}                                                \tag{4}
$$
(4) 保留 $w_*$ 原标度、所有 $\ell_s'-1$ 和 $\ell_s-1$ 条下降支以及 $\Omega$ 的整正 $p$ 补；其左侧对 whole 提升不变。这一次除了所选水平对以外的**全部**分支都有给定非零总读数。

对于原 $N_y$，在 $B_\Omega$ 上 R1809.(13) 两个全 GH 括号、临界 $i=k$、正则校正、同号上下文中的两份上尾在 $\bar B_\Omega=0$ 上取值为零，且 $\delta D(\bar B_\Omega)=0$ 对同一个（任取的）$\delta\in\mathbf F_p$；首 $p$ 位由 (3) 及 $B_\Omega/p$ 的全首根为零。在 R1809.(9a) 的整 $qY'=B_\Omega$ 写法，可先给 $B_\Omega/p$ 取整对臂原像，再取 $Y'$ 为其 $p$ 倍；靶位 $\rho_N^\pm N\zeta_6^{j_0N}$ 和对臂 $a_{pN}/p$ 依原式合取再除 $p$。所以这里完整 $N_y(\bar B_\Omega)=0$。非零的是 (4) 的完整下降迹差，尚未决定 $N_y(w_*)$。全文纸证。
