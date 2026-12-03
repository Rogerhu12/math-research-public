# R1829　原 CM 整单生成的四次排除、低域分类与指定 Abel 非零测试

**状态：已证明下述实际分支的排除与必要非零；完整第二层门及主目标仍开放。**

2026-12-04，Astra-serre-c6b3cebf-20261204。保持 R1262/69 的 $q=Q_{\mathcal H}$、$m=(p-1)/2$ 和真实 $G=\mathscr B/\gamma^2$。假 $v_p(\eta)>0$。令 $P_A=\widetilde B^{-1}(T_A)$，$w_*=v_{b^2P_A}$，故 $q w_*=v_{T_A}$；$w_*$ 未除 $\bar\ell(v_{T_A})$。本文负测试均在实际剩余 Lie 格，非单独指定的整 whole 提升。

R1262 的 $T_\infty=\widetilde B(B^n)$ 给真负输入 $J_\infty=qv_{T_\infty}$。R1502/1637 的 $d_2,d_3$ 用新标记 $B$，令 $J_j=qv_{d_j(1-B_{\rm old})}$；此处 $B_{\rm old}=s^3=1-B$ 是 R1609 §1 的反射。由 $q$ 自伴，确切有
\[
 G(w_*,J_\infty)=-6m^2,\qquad
 G(w_*,J_j)=\frac{6m^2}{P_0\chi}\ell_r(d_j)\quad(j=2,3\ ;\ \mathrm{P3}).       \tag{1}
\]
第一式是 R1262.(6)；后式用 R1609.(5)、R1612 的 $N_r=\chi N_w$ 及 R1637 §1 的实际标度 $G(T_A,T)/(6m^2)=\langle N_w,d\rangle=-S_{\rm old}(d)$。$d_2={}_2F_1(-n,k+1;3-2k;B)$、$d_3={}_2F_1(1-n,k+1;4-2k;B)$；R1612 §3 给 $\ell_r(d_2)=-185u_2^{\rm Pad}/8064\ne0$，R1637 §3 给 $14985\ell_r(d_3)=30914\ell_r(d_2)$。故 $J_2$ 亦有指定单位值，且 $14985J_3-30914J_2$ 恰被 $G(w_*,\cdot)$ 杀。这里无须将 $T_A$ 的自配对取为非零。

令 $e_\chi$ 为原完整 CM 的 Fitting 投影，$M=q^2$。R1269 §4 给负块 $e_\chi Y=\kappa[M]/M^h$ 的正则模，$\kappa w_*=\ker M$；此块和其补在 $G$ 下正交。任一 $J$ 若 $G(w_*,J)\ne0$，则 $e_\chi J$ 不在 $M e_\chi Y$（因为 $M w_*=0$），所以是该循环模的生成元。对 $J_\infty$ 也可从 R1269 §4 已得的**正**链顶再乘 $q$ 直接看出。现在取充分大 $p$ 的 $r_M=n,d_+=2$ 与原非零首根 $y_0$。R1768/1794 的 $U=\langle L_-,\mathfrak A_{-,y_0}\rangle$ 是实际 even-Hecke 稳定的负行平面。若 $e_\chi U=U$，则 $h\ge2$ 且 $U=\ker M^2$（完美型识别为行）。其湮灭空间在该块正是 $M^2e_\chi Y$。$e_\chi J,Me_\chi J$ 模此湮灭空间为基，所以对 $J=J_\infty$，以及 P3 下 $J=J_2$，有指定非零子式
\[
 L_-(J)\mathfrak A_{-,y_0}(MJ)-L_-(MJ)\mathfrak A_{-,y_0}(J)\ne0 .              \tag{2}
\]
若 $e_\chi U$ 仅一维，$G(w_*,J)$ 仍是式 (1) 的读数，不能由此宣称 (2)。

先处理 R1814 的非极大四次域恰落 CM 因子的支。$r_M=n=\operatorname{rk}_W\mathcal R$ 使 $\operatorname{Ann}_{\mathcal R}I=0$，所以活跃 $A=\mathcal R$，这里的 CM 处是完整负 CM 直因子。R1714 §5 的 $q$ 整单生成配合 R1269 的两 deck 和正核商，给该负因子 $B=W[M]$。R1814 又给 $B=W+\pi^2O_K$、$[K:F]=4$。因此 $\mathfrak m_B=\pi^2O_K$，$\mathfrak m_B^2=\pi^4O_K$，且 $pB\subset\pi^4O_K$，遂有
\[
 \dim_\kappa\mathfrak m_B/(\mathfrak m_B^2+pB)
   =\dim_\kappa\pi^2O_K/\pi^4O_K=2 .
\]
然而 $B/pB$ 是由剩余幂零的 $M$ 单生成的局部 $\kappa$ 代数，其切空间维数至多一，矛盾。故**这一非极大四次 CM 支不存在**。这一步不排 R1814 的非 CM 处、主处或极大二次边界。

在 R1814 非极大三次域恰落 CM 因子的支，保留 $r_M=n$，$A_j=B=W+\pi^2 O_K$ 就是完整负 CM 因子，且 $h=3$。R1714 §5 的 $q$ 单生成及两 deck 给 $B=W[M]$，因此 $v_K(M)=2$。若其阶至少三则 $W[M]$ 在 $O_K/\pi^3$ 只能取常数，矛盾；它也不可能为单位，因为 $M$ 在 CM 因子上剩余幂零。$v_K(\Gamma_-(\widehat y)|_K)=2$ 同理由 R1814。$pB$ 中元素的 $K$ 阶至少三，$M^2B$ 中至少四；故 $\gamma_-(y_0)$ 在 $B/pB=\kappa[M]/M^3$ 中恰为 $M$ 乘单位。R1787.(4–5) 后的逐 pure 臂字典把实际负 Abel 行对应到 $\upsilon_{\mathcal R}\gamma_-(y_0)$ 乘共同非零标度。它在该处的循环模已达二维，而 $U$ 全局也仅二维并 Hecke 稳定。因此 $e_\chi U=U$，$M\mathfrak A_{-,y_0}$ 是 $\kappa w_*$ 的非零元，式 (1) 现在分别给
\[
       \mathfrak A_{-,y_0}(MJ_\infty)\ne0,\qquad
       \mathfrak A_{-,y_0}(MJ_2)\ne0\quad(\mathrm{P3}).             \tag{3}
\]
这两项可按 $q^3T_\infty$、$q^3d_2(1-B_{\rm old})$ 的原算子直接测试。此支还迫 $v_p(\eta)=2$：在 CM 因子 $M$ 的乘法行列式为 $N_{K/F}(M)$，其 $p$ 赋值是 $v_K(M)=2$；其他负因子上的 $M$ 都是单位，故 R1269.(2) 的完整余核长度也为二。该去掉自配对单位的分支因此可使用 R1689 的二层原惰 Hecke 变形。再看 R1814 的极大投影 $t\ge3$ 分支，仍要求低域落在完整 CM 处。其实际负因子为
\[
 B=O_K\times_\kappa W=W[M],\qquad [K:F]=t,\qquad h=t+1.
\]
写 $M=(a_M,b_M)$。投影 $W[a_M]=O_K$ 且 $M$ 剩余幂零，迫 $v_K(a_M)=1$；另一投影 $b_M\in pW$，并因 $M$ 泛可逆而非零。以 $1,M,\ldots,M^t$ 为整基，写 $\Gamma_-=\sum_{j=0}^t c_jM^j$。$K$ 端的 $v_K(\Gamma_-)=t-1$ 与 $a_M^j$ 在 $0\le j<t$ 的互异赋值模 $t$，逐系数迫
\[
 c_0,\ldots,c_{t-2}\in pW,\qquad c_{t-1}\in W^\times.
\]
其中 $a_M^t$ 的阶至少 $t$，不能消掉前面较低阶。故在 $B/pB=\kappa[M]/M^{t+1}$ 内，真实 $\gamma_-(y_0)$ 是 $M^{t-1}$ 乘单位，仍生成二维尾。实际 Abel 行只再乘单位，故也有 $e_\chi U=U$，且 $M\mathfrak A_{-,y_0}$ 是 $\kappa w_*$ 的非零元。因此 (2)、(3) 同时适用于这整个极大投影 $t\ge3$ 的 CM 分支。R1269.(2) 此时准确给
\[
             v_p(\eta)=1+v_p(b_M)\ge2 ,
\]
未把它强行设为二。$t=2$ 的粘合不由 R1814.(4) 覆盖，故仍须保留。

root 回读 R1262.(5–6)、R1269.(1–5)、R1609.(5–6)、R1612.§3、R1637.§§1、3、R1714.§5，核原反射、未归一前驱及准确 $6m^2$ 配对；四次切空间排除与极大支系数比较另作纸面推导。

实际原全角第二位仍为 R1809.(9a),(13) 的同一 $N_{y_0}$ 和同一 $\delta\in\mathbf F_p$，其中整除 $p$ 与正补皆保留。(2) 读的是固定点周期和 Abel 首行；$M L_-,M^2L_-$ 的另一个指定子式仍开放。
