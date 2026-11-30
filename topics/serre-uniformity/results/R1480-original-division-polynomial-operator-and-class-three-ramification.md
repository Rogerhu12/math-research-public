# R1480　原除法多项式商的整算子恒等及三步除点扩张的所有正上跳

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。全文纸证。沿 R1479 的四条原同指标完幂分支，保其 $\Phi=\Psi_p/\Psi_p(2),\ [p]Q=P,\ L=E(Q),\ A=X(P),\ e=p^2-1$。本篇三步扩张取实际修正奇类 $h'=H(Q)+H(P)$ 的两个实分量和 $s=[\Phi(Q)]$ 开根，正是 $T'_3$。$\partial X=2Y,\partial Y=3X^2,\ B=\partial^p/p\bmod p,\ C=\partial^{p-1}X\in\mathbf F_p^\times,\ W=\partial^{p-2}X,\ V=W(\bar P)$。有限域上的算子均使用原曲线 $E_0:Y^2=X^3+1$ 和原不变微分。

**已证明。** 在整条特殊纤维的函数域有
$$
 B^{p-1}\partial^{p-3}X=K_p,\qquad K_p=(\Phi-1)/p\bmod p.            \tag{TB.1}
$$
若 $\tau_P\ne0$，取 $F=\mathbf Q_{p^2}$ 表示选定原基域的完备化，上帽表示同处完备化。$\widehat T'_3/\widehat L$ 的两个正上跳是 R1472 的原 $s_0$ 和本篇的 $b_3$；具体数值为
$$
\begin{array}{c|c|c}
 &s_0& b_3\\ \hline
 V=0 &p+1&2p^3+1\\
 V\ne0,\ V^2\ne A &p^3+1&2p^3+1\\
 V^2=A &p^3+1&p^3+p+1 .
\end{array}                                                          \tag{TB.2}
$$
相对于 $F$ 的全部正上跳是
$$
 1/e,\qquad [1+(s_0-1)/p^2]/e,\qquad [1+(b_3-1)/p^2]/e.
$$
$\tau_P=0$ 时整三步域在 $p$ 全裂，见 R1479。此处不以表中分支的不同行为排除固定四点的完幂。

## 1　由所有素于 p 的乘法迹定出整个函数

写 $Z=B^{p-1}\partial^{p-3}X$。它是特征零整函数 $\partial^{p^2-3}X/p^{p-1}$ 的约化，因实际整算子 $\partial^p/p$ 可逐次作用，见 [R1441](R1441-original-high-norm-virtual-units-and-integral-deformation-operator.md) §4。两函数 $Z,K_p$ 都只在 $O$ 有极，阶至多 $p^2-1$：$Z$ 在特征零每作一次不变导数最多增一极阶；对 $K_p$ 用 $\Psi_p$ 的次数及其所有非恒定系数被 $p$ 除尽（[R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md)）。整除常数 $p$ 后的极界也可在原点整局参的 Laurent 展开逐项读。R1441 的 $BW=X^p,\ B(g^p)=-(\partial g)^p$ 给
$$
 \partial Z=B^{p-1}W=-W^p=\partial K_p.
$$
最后等式来自原 $\Phi$ 的完整导数，见 R1361 (DP.3)。故 $Z-K_p=g^p$，$g$ 在完美常数域上定义，只在 $O$ 可有至多 $p-1$ 阶极。两函数均受 $\mu_6$ 固定：$Z$ 的同质权为 $-(p^2-1)$，$\Psi_p$ 是 $X^3$ 的多项式。所以 $g$ 也不变。

取任意 $2\le l\le p-1$。在特征零原曲线，对 $[l]U=R$ 求和有 $\sum X(U)=l^2X(R)+\mathrm{const}$：两侧惟一潜极 $O$ 的二阶系数相同，皆为偶函数。按 $R$ 的不变时间连续求 $p^2-3$ 次导数，在逆像每一支的对应时间尺度为 $1/l$，故
$$
 \sum_{[l]U=R} Z(U)=l^{p^2-1}Z(R)=Z(R)
$$
在特殊纤维。这里先在特征零除 $p^{p-1}$，再约化整函数；度 $l^2$ 的有限 étale 迹与好模型基变相容。

同一 $[l]$ 对 $E_0[p]$ 是双射。按 $\Phi$ 的实际除子，$\operatorname{Norm}_{[l]}\Phi=c_l\Phi$，$c_l$ 是自变量以外的常数。在好模型一般点的未分歧函数环局部化，$\Phi=1+p\widetilde K$，右边与左边的范数均为 $1\bmod p$，所以 $c_l=1\bmod p$。模 $p^2$ 取范数的线性项给 $\sum K_p(U)=K_p(R)+\mathrm{const}$；对该有限 étale 迹取 $p$ 次根，得 $\sum g(U)=g(R)+\mathrm{const}$（可先在代数闭常数域内比较）。若 $g$ 有正极阶 $M$，在 $R=O$ 只有 $U=O$ 出极，局参首比为 $1/l$，故对所有上述 $l$ 有 $l^M=1\bmod p$。于是 $p-1\mid M$。因 $\mu_6$ 不变还有 $6\mid M$，与 $1\le M\le p-1,\ p\equiv5\bmod6$ 不容。故两函数仅差常数。

在 $T=(0,1)$ 对 $[2]$ 取 $Z$ 的迹。其四原像为 $-T$ 和 $T_6=(2,3)$ 的三个 $\mu_3$ 旋转。$Z$ 偶且 $\mu_3$ 不变，所以 $3 Z(T_6)=0$；$K_p(T_6)=0$ 来自原规范。于是 (TB.1) 的常数准确为零。[双临界槽札记](../notes/2026-11-30-original-harmonic-double-translation-and-two-critical-normalizations.md) §§1–2 已给固定 $P,T_6$ 处 $Z$ 都零。(TB.1) 给任意自变量的整函数身份，其右边亦可代入 [R1363](R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) (PL.1)。在本篇的指定 $\bar P$，$K_p(\bar P)=0$：$\Phi(P)$ 是原实际 $p$ 次幂、又属于 $1+p\mathbf Z_{p^2}$，其根的剩余必为一，故 $\Phi(P)\equiv1\bmod p^2$。

## 2　真正两条奇权作为除点盘上的整函数

设 $\tau_P\ne0$，取原切向一的整形式参数 $t$ 读 $Q+P$，使 $Q=-P+(Q+P)$。R1472 §3 给 $\widehat L$ 的整数值群归一
$$
 v_{\widehat L}(p)=p^2e,\quad v_{\widehat L}(\varpi)=p^2,\quad v_{\widehat L}(t)=e ,
$$
其中 $\varpi$ 是 R1469 原 $p$ 挠参数的标记值。取 $\widehat L/F$ 的一个温和补群；它可选得固定 $Q$：其在 $[p]^{-1}P$ 的仿射作用有不动点，因为群阶 $e$ 在 $\mathbf F_p$ 可逆，取仿射平均即可。改 $Q$ 标记不改扩张。于是 $h'=H(Q)-H(-P)$ 的两个分量组成不可约的温和平面。以下只在已证有限窗内使用该平面。

在 $U=-P$ 的整盘以 $U+t$ 表示形式位移。对 (OR.4) 中的两个实 Kummer 代表先取 $H(U+t)/H(U)$；等式按各个实单位相除，函数 $H(-P)=-H(P)$ 在 Kummer 群中成立。相应双标记乘积的共同 $-X(V_v)$ 逐项消掉，故此比在 $t=0$ 恒一。把双标记位移变量作为形式变量再取两重 Teich 加权，原单因子仍是 $1-X(U+t+V_z)u(V_v)^2$，每个系数在原 $\mathcal O_F[[t]]$ 的仿射盘整，见 R1469 §3。这样其整权窗可先在系数环 $\mathcal O_F[[t]]$ 成立再代实际 $t$。准确地，模 $p$ 至标记总次数 $e-1$，非恒定项仍仅有总次数 $d_e=e-p,\ d_l=e-1$，归属于内外张量的两个不同剩余映射。因 $2d_e>e$，在整窗内以比值减一只须相减，不产生乘积。按 (OR.4) 的单位分别是 $+2e,-2e$，相应系数为
$$
 H_e(U+t)-H_e(U),\quad H_l(U+t)-H_l(U),\qquad
 H_e=B^{p-2}\partial^{p-3}X,\quad H_l=B^{p-1}\partial^{p-4}X .       \tag{TB.3}
$$
此处 $H_e,H_l$ 在原好曲线的**特殊纤维**上取形式平移。确实可对上述整单因子的第一标记变量作对数导数并除 $e-2,e-2p$，两者都是单位，然后逐 $\mathcal O_F[[t]]$ 系数重复 (OR.4) 的阶乘整除；不会在挠点代入未截断的无穷对数。所有被 $p$ 整除的整系数，及标记总次数至少 $e$ 的项，还都含一因子 $t$，故其在 $\widehat L$ 的深度至少
$$
 p^2e+e=p^4-1 .
$$
后文的两个实际首深度都严格小于这一界。对于每一非零实标量，最先出现的非零张量层不会在该标量中消失：该首层映射为温和等变的非零映射，源为不可约的二元平面。也可在两个剩余嵌入 $a\otimes b\mapsto ab,ab^p$ 逐项验证。以下所读的首深度全素于 $p$，在临界以下不能再以 $p$ 次幂增深。

## 3　除点位移的一阶、p 阶与 p+1 阶

设 $F_2=\partial^{p-3}X=(W^2-X^p)/(2C)$，后一式用 [R1357](R1357-original-fixed-complementary-weights-at-four-Mordell-points.md) §2 (FW.3)。R1441 的算子可交换，于是
$$
 \partial H_e=B^{p-2}W=F_2^p,\qquad
 B H_e=\partial H_l=K_p,\qquad
 \partial^2 H_l=-W^p.                                                \tag{TB.4}
$$
首式的号来自 $BW=X^p$ 和 $p-3$ 偶。若 $V^2\ne A$，因 $X(\bar P)=A\in\mathbf F_p$，$\partial H_e(-\bar P)\ne0$。在 (TB.3) 早层的一阶项给真深度
$$
 n=p^2(e-p)+e=p^4-p^3-1 .
$$
晚层、所有高项更深。因此相对 $\widehat L$，非零奇线的 Kummer 跳为 $c_L-n=2p^3+1$，其中 $c_L=p\,v_{\widehat L}(p)/(p-1)=p^3(p+1)$。

若 $V^2=A$，则 $V\ne0$，且 $F_2$ 在 $U=-\bar P$ 有简单零：$\partial F_2=W$，$W(-\bar P)=-V$。由 $\partial H_e=F_2^p$，$H_e(U+t)-H_e(U)$ 的一次至 $p-1$ 次系数为零。其 $p$ 次系数也为零，需要另付。取好模型上 $H_e$ 的局部整提升。所选 Teich 参数与不变时间至 $p$ 次相同（原形式对数首个非线性次数不低于 $p^2$，R1437 §2）；或直接在原切向一参数内比较，此处所有低阶非恒定项已消失。故该系数为 $\partial^p\widetilde H_e/p!\bmod p=-B H_e(U)=-K_p(U)=0$，用 $(p-1)!\equiv-1$ 及原完幂。再由微分 $(F_2(U+t))^p\omega$、切向一的 $\omega=(1+O(t))dt$，$p+1$ 次系数准确为 $W(U)^p\ne0$。晚层的 $t$ 次系数是 $K_p(U)=0$，无任何深度 $p^2(e-1)+e$ 的项可提前出现。早 $t^{p+1}$ 项的深度为
$$
 n=p^2(e-p)+(p+1)e=p^4-p-1 ,
$$
晚 $t^2$ 项不早于 $p^2(e-1)+2e=p^4-2$，仍严格更深。故得到 $b_3=c_L-n=p^3+p+1$。此分支中被 $p$ 整除的潜在深度 $p^2(e-p)+pe$ 的系数在真正原点上为零，未将这种深度的单位直接当作已化简 Kummer 代表。

## 4　上编号运输

R1479 给 $\widehat T'_3/\widehat L$ 的 Kummer 模维三；其中 $s$ 的跳 $s_0$ 见 [R1472](R1472-original-divided-point-Heisenberg-and-exact-ramification-breaks.md) (HB.1)。上述各支均有 $b_3>s_0$。每个非零奇分量与 $s$ 的任意组合因此保持其较大的跳 $b_3$，只有 $\mathbf F_p s$ 的非零元素具有跳 $s_0$。两者是该初等交换扩张的全部正上跳，按群阶先为 $p^3$，过 $s_0$ 后为 $p^2$，过 $b_3$ 后为一。

$\widehat L/\widehat E$ 是全分歧平移平面且只有跳一。其 Herbrand 函数在 $x>1$ 为 $\varphi(x)=1+(x-1)/p^2$。局部上编号的塔传递把子扩张的两个上跳 $s_0,b_3$ 在 $\widehat T'_3/\widehat E$ 中分别放到 $\varphi(s_0),\varphi(b_3)$，并加原商的跳一；此后三正跳经全温和次数 $e$ 再除以 $e$ 即 (TB.2) 后的列表。处处未歧的 $\tau_P=0$ 分支沿用 R1479，不赋给它本表的正跳。旧札记的绝对 $e$ 层消失、(TB.1) 全函数和本篇三步的真实断点由各自的来源支付；尚无四个指定 $P$ 上 $V$ 或 $V^2-A$ 的一般非零结论。
