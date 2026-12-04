# R1895：原权 $2p$ 全部定义关系在真 whole 输入上的首个非零精度

2026-12-05，Astra-serre-c19f8e22-20261205。

固定 [R1849](R1849-original-shallow-cubic-CM-forced-supplement-and-complete-row.md)、[R1857](R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md) 的实际非极大浅三次局部 CM 因子和非零有理共同首根 $y_0$。$W$ 是原未歧赋值环，$K$ 是全歧三次域，$\mathcal O$ 为其整数环，$v_\pi(p)=3$。$M=q^2$，$B=W[M]/H=W+\pi^2\mathcal O$，$J=\pi^2\mathcal O$，$A=x/z$ 为原周期比，$d=v_\pi(M-A^2)<\infty$，有限性用 [R1877](R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md) (2–3)。低权整环为 $R_l=W[q]/(qH(q^2))$。以下在同一个原标度 $\mathfrak i$ 下用 $\Phi$ 坐标，经 $\mathfrak i$ 送至余切，不另定标。

[R1876](R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md) (1–2) 给本原 $\Lambda=qP_\chi=\Phi(B^2)$ 和
$$
 \mathcal M=\{\Phi(t,-At):t\in J\},\qquad
 E:\Lambda\longrightarrow\mathcal O,\qquad E(\Phi(P,Q))=AP+Q .
$$
这是 $W$ 线性且对 $B$ 线性的底层模映射。满性由 $B+BA=\mathcal O$，核恰 $\mathcal M$。若行由完整原首层 $f=\bar{\mathcal J}_{\widehat y}$ 给出，共同首根使 $f|_{\bar{\mathcal M}}=0$，所以它在 $\Lambda$ 上诱导 $f_0:\mathcal O/p\to W/p$。关于原标度，$f_0(r_2)=F_3\ne0$，$v_\pi(r_2)=2$，其中 $W_2=[\mathfrak i w_2]$ 对应 $r_2$，见 [R1878](R1878-true-unital-whole-deformation-quotient-and-third-trace-digit.md) §2。另假同一 $\delta\in\mathbf F_p$ 使原完整第二行在本因子通过时，[R1876](R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md) (5) 的两位行 $\ell_2$ 也在 $\mathcal O$ 上定义。它包括原两个完整 GH 整括号、临界、两同号上尾、正 $p$ 补，以及用 [R1809](R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md) (9a) 时先作内除 $p$ 的真实 $pN$ 槽和两臂在 $I$ 合计后作的外除 $p$。$W$-模 $\mathcal O$ 自由，故可取任一 $W$-线性行 $L:\mathcal O\to W$ 提升 $f_0$；有 $\ell_2$ 时更可取任一提升 $\ell_2$ 的 $L$。下述精确值对每个这样的行成立，仅首层 $f_0$ 即足够；并不把高位任选提升称为来自几何的高权行。

## 1　原定义理想的整个真实输入像

[R1865](R1865-original-high-weight-crystalline-ring-and-exact-two-weight-intersection.md) §4 用原固定行列式整扭，将原权 $2p$ 的全局高权环写为共同变形环 $\mathfrak R$ 的商，其核为 $J_h$；低权商映射记 $\rho_l:\mathfrak R\twoheadrightarrow R_l$，这里 $\rho_l$ 表示环映射。该文 (7–9) 有两项准确输入。一是完整 original good Hecke 配模 $p^2$ 与行列式比较，给每个 $F\in J_h$ 的 $\rho_l(F)\in p^2 R_l$。二是原局部 LT 高盘关系 $F_g$ 的低值为 $p^2u_g$，$u_g$ 是单位且为 even，见 [R1878](R1878-true-unital-whole-deformation-quotient-and-third-trace-digit.md) §3。前者给包括，后者和满射给整个理想 $\rho_l(J_h)=p^2R_l$。高权环上每个这样的 $F$ 严格为零。

在 $\Lambda$ 上 $R_l$ 的 even 部通过 $B$ 作用于 $\Phi(P,Q)$ 两个坐标，odd 部恰为 $qB$。这是在 $\Lambda=qP_\chi$ 上分解，将含 $q$ 的多项式按奇偶分开并用 $qH(M)=0$；没有在自由的 CM 增广上把 even 部换成 $B$。因此每个 even 作用保持真 $\mathcal M$，所有 even 单位在其上给自同构，而
$$
 q\Phi(t,-At)=\Phi(-At,Mt),\qquad E(q\Phi(t,-At))=(M-A^2)t .
$$
$\Lambda$ 是真实 Hecke 理想，$E$ 后仅用上述 $W$-与 $B$-线性，不假设 $q$ 在 $\Lambda/\mathcal M$ 上定义。从而
$$
 \sum_{F\in J_h} E\bigl(\rho_l(F)\mathcal M\bigr)
       =p^2(M-A^2)J=p^2\pi^{d+2}\mathcal O .                         \tag{1}
$$
左端甚至一个固定的真关系就能取到。取 [R1871](R1871-true-Fourier-third-complete-whole-row.md) §1 的惰性好素 $\ell_0$，其实际 $\mathsf H_{\ell_0}=q s(M)$ 在本因子 $s(0)$ 为单位。在共同变形环取其 Frobenius 迹 $T_{\ell_0}$，R1865 §1 指定的共同固定行列式扭及 usual 图运输仅乘一个规定的 $W^\times$。$F=F_gT_{\ell_0}\in J_h$，有 $\rho_l(F)=p^2 q V(M)$，$V\in B^\times$。于是所有真正 $\Omega(t)=\Phi(t,-At)$ 的 $E(\rho_l(F)\Omega(t))$ 遍取 (1)；无需不透明地从幂级数关系取一个人工的 odd 参数。

## 2　对原行的准确精度

置 $n=\lfloor(d+2)/3\rfloor=\lceil d/3\rceil$。因 $3n\le d+2\le3n+2$，(1) 包含于 $p^{n+2}\mathcal O$ 且包含 $p^{n+2}r_2$。具体对上一节同一真关系，取
$$
 t=\frac{p^n r_2}{(M-A^2)V}\in K .
$$
其赋值是 $3n+2-d\ge2$，所以 $t\in J$，$\Omega(t)$ 确实是原饱和格中的整 whole。对该输入，$E(\rho_l(F)\Omega(t))=p^{n+2}r_2$（余切由同一 $\mathfrak i$ 转入）。$L(r_2)\equiv F_3\ne0\bmod p$，故
$$
 \boxed{\quad
 \sum_{F\in J_h} L\!\left(E(\rho_l(F)\mathcal M)\right)
        =p^{\,2+\lceil d/3\rceil}W .
 \quad}                                                            \tag{2}
$$
由于 $t$ 已显式给出，最小估值不依赖 $L$ 的任一较高位。对 $W/p^s$ 值的提升同理，由自由性整升后再约化。因此每个 $F\in J_h$ 对每个原整 whole 给零，直到并包括模 $p^{2+n}$；同一 $F=F_gT_{\ell_0}$ 在模 $p^{3+n}$ 的上列原输入给非零。$f_0$ 的值所依据的 $w_2$ 并未拿来作 whole 输入，它只作为实际返回在 $\Lambda/\mathcal M$ 中的最终类。

若 $\alpha=\bar A_0\ne0$，则 $d=0$，故该真 whole 在第三位给非零。这里仅要求原共同首根。R1876 §1 排除了此分支上 $q$ 在原 whole 的**模 $p$ 商**定义；§3 的 $d\ge4$ 是在完整第二行通过后，使该行再通过全奇偶 Hecke 商的额外条件。两项均没有排除 $d=0$ 的首根或先行 $U_+-AU_-\in p^2\mathcal O$ 本身。本条没有证明这样的算术首根存在；若另假完整第二行通过，(2) 仍适用于其所有 $L$ 提升。若 $d\ge1$，所有高定义关系的第三位在全部真 whole 上自动为零；对有三位容量的 $d\ge5$，最早的非零已在第五位或更后。

R1876 计算 $\Lambda/R_l\mathcal M$ 与单独 $q$ 的整像；R1878 在**商类** $W_2$ 读取 $F_g$ 的非零第三位；[R1880](R1880-physical-cleared-weight-three-digit-global-Hecke-realization.md) §4 核一次真返回后 $f(qu_gY)=0$。式 (1–2) 则在实际 $\Omega\in\mathcal M$ 上遍历原 $J_h$、保全部奇平移，并以一个原 Frobenius 迹的积和一个真 whole 达到精确精度。这解释在深支仅要求第三位高权定义关系在合法 whole 输入消失，无法推出 R1878 在 $W_2$ 上需要的等式。它没有产生 $N_{y_0}+\delta D$ 在给定首根的非零值。
