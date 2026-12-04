# R1894：浅三次三位容量分支的原完整总行与代数谱根三坐标

2026-12-05，Astra-serre-c19f8e22-20261205。

沿用 [R1849](R1849-original-shallow-cubic-CM-forced-supplement-and-complete-row.md) 及 [R1857](R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md) 的全部浅三次 CM 前提和原非零有理共同首根 $y_0$。本条只研究这一真实局部因子，假设 [R1876](R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md) 所定义的 $d\ge5$，即完整低权作用商中 $p^2\ne0$。不假设局部或全局的第二行已经通过。记 $\widehat y=[y_0]$，各因子共同的下一数字为 $\delta\in\mathbf F_p$。

## 1　原始数据与精确比较臂

$W$ 为原未歧离散赋值环，$k=W/p$，$K/\operatorname{Frac}(W)$ 为指定全歧三次域，$\mathcal O$ 为其整数环，$v_\pi(p)=3$。原真偶序和返回为
$$
 B=W[M]/(M^3+puM^2+p^2vM+p^2c)=W+\pi^2\mathcal O,\qquad
 M=q^2,\quad v_\pi(M)=2,\quad c\in W^\times .
$$
这里 $u,v,c$ 指同一首一三次多项式的系数。$A=x/z$ 是原点两周期之比，$B+BA=\mathcal O$，$d=v_\pi(M-A^2)$。R1876 §§1–2 及 [R1877](R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md) §3 给此处 $d$ 有限。整基和周期坐标为
$$
 \omega=M^2/p,\qquad A=A_0+A_1\omega+A_2M,\quad A_1\in W^\times .
$$
下文此 $A_1$ 指周期坐标，区别母函数在 CM 点的同名值。

两原 Fourier 转置 $\Gamma_\pm=\Gamma_\pm(\widehat y)\in B/p^2B$ 及 $G_\pm,D_\pm$ 均取 [R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md) §§2–3 的有标记转置，再到上述实际局部因子。随取其规定精度的整举，置
$$
 C_\pm(\delta)=\widetilde K_\diamond^{-1}
              (\widetilde G_\pm+[\delta]\widetilde D_\pm),\qquad
 U_\pm=\Gamma_\pm-p C_\pm(\delta).
$$
R1849 及 R1876 §3 给 $v_\pi(\Gamma_-)=2$，故 $v_\pi(U_-)=2$，因 $pC_-\in\pi^3\mathcal O$。[R1807](R1807-original-all-height-derivatives-and-the-complete-Gross-Hopkins-rows-from-simple-Cartier-inputs.md) 的两整 GH 括号、临界 $i=k$ 与两个同号上尾均进入 $G_\pm$。正 $p$ 补仍由同一饱和图给出。若用 [R1809](R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md) (9a) 读取，则真前驱满足 $qY=\Omega$，先在非普通整格对 $pN$ 槽作内除 $p$，保对臂、$N$ 和原 $\zeta_6^{j_0N}$，再于原 $I$ 中合两臂作外除 $p$。[R1881](R1881-true-cleared-weight-bad-p-vanishing-and-four-digit-spectral-length.md) (5–6) 给同一返回的全差项。下文均用这些完整数据。

R1849 (1) 给实际整输入 $\Omega=\mathfrak i\Phi(t,-At)$，$t\in\pi^2\mathcal O$。R1787 (5–7) 及 R1876 (5) 在原 $I_\chi=i\mathcal O$ 中，因 $z/i$ 为单位，给对每个指定 $\delta$ 的等价
$$
 (N_{y_0}+\delta D)|_{\bar{\mathcal M}_\chi}=0
 \quad\Longleftrightarrow\quad U_+-A U_-\in p^2\mathcal O.               \tag{1}
$$
同一首层给 $\Gamma_+-A\Gamma_-\in p\mathcal O$。

$d\ge5$ 迫 $v_\pi(A)=1$。$M/A^2\in1+\pi^{d-2}\mathcal O$，且 $2$ 为单位，因此有唯一 $h\in1+\pi\mathcal O$ 满足 $h^2=M/A^2$。取 $\mu=Ah$。因 $v_\pi(\mu+A)=1$，得
$$
 \mu^2=M,\qquad v_\pi(A-\mu)=d-1,\qquad
 v_\pi((A-\mu)U_-)=d+1\ge6.                                          \tag{2}
$$
所以 (1) 当且仅当 $U_+-\mu U_-\in p^2\mathcal O$。这是原整 whole 的完整两位判定，并未用一个新曲线或一条任取的本征输入替换原格。另一平方根距 $A$ 的赋值恰一。

## 2　真实谱根的符号与三坐标

$\mu$ 为统一元且 $K=\operatorname{Frac}(W)(\mu)$，因 $M=\mu^2$ 已生成三次域。其极小多项式是 Eisenstein 三次
$$
       m(X)=X^3+p t_2X^2+p t_1X+p t_0,\qquad t_0\in W^\times .
$$
可由共轭根的赋值得此结论。$\{1,\mu,\mu^2\}$ 是 $\mathcal O$ 的 $W$ 基，因为在域基中各项赋值依次为 $0,1,2\bmod3$，整性等价于三个 $W$ 系数分别整。$H(X^2)=-m(X)m(-X)$ 由两边的根与首一性，遂有精确等式
$$
       -t_0^2=c,\qquad 2t_1-p t_2^2=u,\qquad t_1^2-2t_0t_2=v .
$$
以横线记像于 $k$。从 $\omega=\mu^4/p$ 及 (2) 得
$$
 \bar t_0=-1/\bar A_1,\qquad
 \bar t_1=\bar u/2,\qquad
 \bar t_2=(\bar t_1^2-\bar v)/(2\bar t_0).
$$
确 $\omega\equiv-t_0\mu\bmod\pi^2$，且 $A_0\in pW,\ A\equiv\mu\bmod\pi^2$。可用原输入显式读符号。R1857 §6 对 $v_\pi(z)=2,3,4$ 分别取 $(x',z')=(x,z),(M/p)(x,z),(x/M,z/M)$，将 $y'=x',z'$ 写成 $y'_0+y'_1M+y'_2M^2$。置
$$
 Z=\bar z'_1,\qquad C_0=\overline{x'_0/p},\qquad C_1=\overline{z'_0/p},
 \qquad \Delta=C_0-\bar A_0 C_1 .
$$
$Z,\Delta$ 为单位，且 R1857 §6 给 $\Delta=-\bar c\bar A_1 Z$，故 $\bar t_0=\bar cZ/\Delta$。原半线性下降 R1876 §2 保 $\bar A_1,\bar u,\bar v,\bar c$ 在素域。没有将一般的 Fourier 或 GH 标记系数各自降到素域。

写唯一的 $B$ 标准代表
$$
 \Gamma_\pm=g_{\pm0}+g_{\pm1}M+g_{\pm2}M^2,\qquad
 C_\pm=c_{\pm0}+c_{\pm1}M+c_{\pm2}M^2 .
$$
在首层 $A\Gamma_-\in p\mathcal O$，故 $\Gamma_+\in p\mathcal O$。$1,M,M^2$ 的赋值模三互异，于是 $g_{+0},g_{+1},g_{-0}\in pW$，且 $\bar g_{-1}\ne0$。由 (1–2)，指定 $\delta$ 的局部完整通过当且仅当
$$
 \begin{aligned}
 \overline{g_{+0}/p}+\bar t_0\bar g_{-1}
     &=\bar c_{+0},\\
 -\bar t_0\bar g_{+2}-\overline{g_{-0}/p}+\bar t_1\bar g_{-1}
     &=-\bar c_{-0},\\
 \overline{g_{+1}/p}-\bar t_1\bar g_{+2}+\bar t_2\bar g_{-1}
                       +\bar t_0\bar g_{-2}
     &=\bar c_{+1}.                                                  \tag{3}
 \end{aligned}
$$
证法是在 $\mathcal O/p=\ k[\bar\mu]/(\bar\mu^3)$ 中读
$(\Gamma_+-\mu\Gamma_-)/p=C_+-\mu C_-$。三次方除 $p$ 给
$-(t_0+t_1\mu+t_2\mu^2)$，四次、五次方除 $p$ 的约化分别是
$-\bar t_0\bar\mu-\bar t_1\bar\mu^2$、$-\bar t_0\bar\mu^2$。$B$ 到 $\mathcal O/p$ 的像为 $k+k\bar\mu^2$。代入即得 (3) 的常、一次、二次坐标。$g$ 模 $p^2B$ 和 $c$ 模 $pB$ 的精度足够，且 (3) 的除法已由上述整除逐一支付。角向符号在固定 $\delta$ 下可由第一式唯一检验，因为改用 $-\mu$ 使 $\bar t_0$ 变号、$\bar g_{-1}$ 为单位。不同因子仍须同一个 $\delta\in\mathbf F_p$。

R1807 给全 $G_\star$ 的物理表达，R1857 与 [R1871](R1871-true-Fourier-third-complete-whole-row.md) 列三个实际整输入，其目标尚含下一位周期坐标。R1876 给原周期商的容量以及 (1)。本条在 $d\ge5$ 上证明，决定完整 (1) 的周期信息恰可压到上述首位选根，之后 (3) 的三个量全部取自原有标记的两臂及 $H$。在 $d=5$，替换误差的赋值已恰六，足够两位；此结果不声称替换对三位也有效。原权 $2p$ 的第三位迹差仍为 [R1878](R1878-true-unital-whole-deformation-quotient-and-third-trace-digit.md) 的 $p^2u_g$；(3) 未把该量当作任一第二行的不合。尚无证明三个傅里叶与 GH 读数必在指定 $y_0,\delta$ 上有差异。
