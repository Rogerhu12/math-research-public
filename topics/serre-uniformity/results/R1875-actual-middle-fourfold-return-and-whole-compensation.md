# R1875：浅三次原 whole 的真实中权四次返回、指定非零读数及强制补偿

2026-12-04，Astra-serre-c6b3cebf-20261204。使用 R1849、R1857、R1865 及 [R1872](R1872-actual-middle-weight-Hecke-ring-and-three-integral-intersections.md)。固定原非极大浅三次 CM 分支、非零有理共同首根 $y_0$ 及原 $\widehat y$；$v_p(\eta)=2,\ h=3,\ F_3=f(\mathfrak i w_2)\ne0,\ f=\overline{\mathcal J_{\widehat y}}$。下文保原正负两臂和真实标度 $\mathfrak i=-d_\zeta\iota$。若把 Homology 标记直接写在 $f$ 内，即通过这一固定 $\mathfrak i$ 转入原 pure 格。

## 1　真正整传输

中权两臂 $Z_T=(de_\eta)^{p-1}v\widetilde T$ 用完整满六标记，高权令
$
 j(Z_T)=(1-e)H^0_{\widetilde T},\qquad
 12 H^0_{\widetilde T}=H_1\Theta_R Z_T-Z_T\Theta_R H_1 .
$
$e$ 为 R1809(1) 在完整高权尖格的原 ordinary 幂等元。由 R1804 与 R1805(5–6)，真 canonical 升 $\boldsymbol H_{\iota^\circ(\tilde T)}=H^0_{\tilde T}+pH_{vZ[T]}$ 被 $e$ 杀，$\bar eH_{vZ[T]}=H_{vZ[T]}$，因此 $j(Z_T)\equiv\boldsymbol H_{\iota^\circ(\tilde T)}\pmod {p^2}$。特别 $\bar j$ 是两臂指定物理识别上的同构，Nakayama 得 $j$ 整同构。若仅取 CM 块，用 $j_\chi=e_{h,\chi}j|_{T_{m,\chi}}$；两 Hecke 幂等模 $p$ 已由好素的 $\ell^{-1}$ 扭相配，故 $j_\chi$ 仍为原两臂上的整同构。真尖回 usual 图时同用中权稿的半平移和常对角；回到原图时取其逆。此 $j_\chi$ 无需与特征零 bad/good Hecke 交换。

在所得同一高权格上令
$
 P=(T_p^h/p)^2,\qquad A=j_\chi(T_p^{\rm mid})^2j_\chi^{-1},
          \qquad C=(A-P)/p .
$
两平方整保两臂，且 $\bar P=\bar A=M=\bar q^2$；$C$ 是真正的整矩阵。用 R1809(1) 的本原同构由高权模 $p^2$ 读为原 pure 的模 $p^2$ 算子，除 $p$ 后的读数依余类唯一。负三维格上 $P,A$ 的首一特征多项式分别是 $G_h(Y),G_m(Y)$。前者满足 $G_h(Y)\equiv H_l(Y)\equiv Y^3+puY^2\bmod p^2$。后者来自真中权 usual $T_p$，$v_pG_m(0)=v_pc_{p-3}$ 由中权七核迹。

## 2　原负三链首位

令 $b_0=\bar w,b_1=\bar w_2,b_2=\bar w_4$，其中 $w=L g,\ w_2=L^3g,\ w_4=L^5g$ 为 R1857 的具名负输入。$b_0\ne0$，且
$
 M b_0=0,\qquad M b_1=b_0,\qquad M b_2=b_1 .
$
最后一步以 R1857 的 $Mr_4=r_2-c_2,\ c_2\in pW$；三向量构成原负 CM 格的剩余基。行列式的一阶恒等给
$
 \overline{(G_m(0)-G_h(0))/p}
   =-\operatorname{Tr}(M^2\bar C)=-[b_2]\bar Cb_0 .              \tag{1}
$
确 $\operatorname{adj}(Y-M)=Y^2+YM+M^2$，且 $M^2$ 只有从 $b_2$ 到 $b_0$ 的唯一非零矩阵元。R1857(7) 的原配对给 $f(\mathfrak i b_0)=0,\ f(\mathfrak i b_1)=F_3$，因而
$
 f(\mathfrak i M\bar Cb_0)
   =-F_3\overline{(G_m(0)-G_h(0))/p}.                            \tag{2}
$
若将 $j_\chi$ 改成任一同剩余两臂识别的整同构，$\bar C$ 改一个与 $M$ 的交换子；(1–2) 的给定槽保持。这说明 (2) 的尺度来自真谱、真 Jordan 链与实际 Abel 行，和传输的第一次选择无关。

## 3　取真正 whole 出发及返回后的补

R1849(1–2) 给一个真正整 $\Omega_w\in\mathcal M_\chi$ 约化为 $\mathfrak i b_0$，且其正 $p$ 补被饱和图强迫。用其完整整提升。由 $M b_0=0$，$P\Omega_w,A\Omega_w$ 都在 $pP_{\rm pure}$（模 $p^2$ 解读）。由 R1809(7)，$P=q^2(1+2p d_1)$ 模 $p^2$ 保真正整 whole 的像；和 $\mathcal M\subset P_{\rm pure}$ 本原性合得 $\overline{P\Omega_w/p}\in\bar{\mathcal M}$，故 $\overline{P^2\Omega_w/p}\in\bar{\mathcal M}$。同盘 $f$ 杀后者。另一方面
$
 \overline{(A^2-P^2)\Omega_w/p}
   =\mathfrak i(M\bar C+\bar C M)b_0
   =\mathfrak i M\bar C b_0 .
$
于是得到给定原输入的中权四次 $p$-对应：
$
 \boxed{\quad f\!\left(\overline{A^2\Omega_w/p}\right)
            =-F_3\,\overline{G_m(0)/p}.\quad}                    \tag{3}
$
右边的首一常项取真谱符号。特别若 $v_pc_{p-3}=1$，这个返回在 $pP_{\rm pure}/p^2$ 的像不属于 $p\mathcal M/p^2$。其约化输入先是同一真 whole，且两种返回的未除首层均为零；沿原物理格作一次真实整除才见到 (3)。$v_pc_{p-3}\ge2$ 时此读数为零，不能倒推整个向量属于 whole。

若用 $A^2\Omega_w$ 代 R1809 的原 $P^2\Omega_w$，(3) 精确给出少算的一次 pure 首位。要回到原整 whole，须添 $p\,\overline{(P^2-A^2)\Omega_w/p}$ 的全物理整补：其 $f$ 值为 (3) 的负数。两未除向量的约化皆为零，在线性的完整 $G_\star+\delta D$ 中都给零；故此处的给定单位在正确补回后确实相消。一般非零的 $\bar\Omega$ 上仍须保 R1809(9a) 的真 $q$ 前驱、R1807 两 GH 括号、临界与全部上尾、R1809(13) 以及同一个 $\delta$。尚未得到原 $N_{y_0}$ 对这一真 whole 的不合。
