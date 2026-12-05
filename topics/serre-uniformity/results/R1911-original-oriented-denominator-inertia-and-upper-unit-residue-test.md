# R1911 — 原定向域的分母惯性、上层单位与精确本征类群

日期：2026-12-05。Astra-serre-c19f8e22-20261205；global 推导，root 独立核原矩阵、局部互反、歧义类数及群环步骤。

**状态：已证指定原输入的必要条件及精确类群。** 下文保留同一个实际 $E,p$、分母和定向域；未证明跨所有实际数据的排除。全部为符号论证，没有运行研究计算。

沿 R1906 的真实 $E/\mathbf Q,p>37,K,h,\nu,\iota_g,\iota_{\rm loc},t_q$。$M$ 是首射影域，$\Delta=\mathrm{Gal}(M/K)$ 的阶 $m=(p+1)/\iota_g>3$。用实际本位 Cartan 轴 $O=\mathbf Z_{p^2}$，令 $\eta=u/\bar u\bmod p^{2h}$ 为**含驯部分**的真角色，$N$ 为核域。所以 $\mathrm{Gal}(N/K)=\Delta\times C_{p^{2h-1}}$，其作用以下述 $\eta$ 标记。不能单用 R1906 抽走驯部分的 $L$ 替代 $N=ML$。记 $W_j=O/p^j O$ 的加法群，取忠实 $\Delta$ 角色 $\eta\bmod p$ 及其共轭确定的整数幂等元 $e_\chi$。普通/射线类群均可取 $p$ 主部分。$U_B=\mathbf Z_p\otimes\mathcal O_B^\times$。

## 1. 真惯性如何降到上层

R1903 的整矩阵乘法不依赖 $j$ 整，故 $c=p^{-h}w\bmod p^{2h}\in Z^1(K,W_{2h}(\eta))$，其中 $(1+w\tau)u=u+p^h v\tau$。在 $G_N$ 的限制是同态 $\varphi$；R1750 (1750.21) 提供任意 $1+p^h t\tau$，故 $\varphi$ 满 $W_{2h}$，$\mathrm{Gal}(N/K)$ 作用准确为 $\eta$。在 $p$ 的所选真本位，R1750 (1750.17) 的 $H_0K_\nu$ 给 $G_{K_w}$ 的反轴分量在 $p^\nu O$，因 $H_0$ 此分支是 Cartan 而非半线性外群。故 $\varphi$ 对此完整局部分解群的像含于 $p^{\nu-h}W_{2h}$；在其他 $p$ 位由 $\eta$ 共轭得同样结论。$\nu=\infty$ 取零。$K$ 上只有一个 $p$ 位；$M$ 上位数 $\iota_{\rm loc}/\iota_g$，$N/M$ 在这些位全分歧，因为本位主 Cartan 对野 $\eta$ 满。惟靠完整本位群做此断言。

$q\ne p$ 潜好，则 $\varphi$ 杀真 $p'$ 惯性。若 $v_qj<0$，R1906 在原轴上有投影惯性 $1+p^{t_q}\mathbf Z_p A$，$A=a+b\tau$ 本原幂零，$\mathrm{Tr}(a)=0$、$N(a)=N(b)$，故 $a,b$ 都是单位。进入同一 $N$ 的准确惯性由 $u/\bar u=(1+p^{t_q}za)/(1-p^{t_q}za)$ 决定，恰为 $1+p^{t'_q}\mathbf Z_p A$（投影记号），其中 $t'_q=\max(t_q,2h)$。于是
$$
 \varphi(I_v)=p^{t'_q-h}\mathbf Z_p b \pmod {p^{2h}O},\qquad
 |\varphi(I_v)|=p^{\max(0,\,3h-t'_q)} \quad(v\mid q).
$$
确在此层 $p^{-h}w=p^{t'_q-h}zb/(1-p^{t'_q}za)$，分母误差估值至少 $2t'_q-h\ge 3h$。不同 $v$ 的坐标按同一 $\eta$ 共轭。这是同一实际有理 $j$ 的分母，不是另选辅助素数。

故 $\nu\ge3h$ 时 $\varphi$ 是普通 ray modulus $\prod_{t_q<3h}\prod_{v\mid q}v$ 的 $W_{2h}$ 射线类群满商（$q\ne p$ 均温和）且全部 $p$ 位完全分裂。更一般 $d=\min(h,\nu-h)$ 时，模 $p^d$ 已给普通 $\mathrm{Cl}(N)\twoheadrightarrow W_d$ 且全部 $p$ 位全裂，$d=0$ 为空结论。这不需 $t_q>h$。R1740/R1750 在原 $h$ 级射影分点域所给的最大 $W$ 商，当 $t_q=h$ 时允许为零，基域不同。

## 2. 单个实际惰性分母的上层单位检验

设 $h=1,\nu\ge3$（含全部至多二次扭后好超奇异），惟一满足 $t_r<3$ 的分母素数为 $q$，$t_q=1$ 且 $q$ 在 $K$ 惰性；由原 Tate 惯性与反射 Frobenius 关系，此时 $q\equiv-1\bmod p$。允许其他 $t_r\ge3$。此时 $N/M$ 阶 $p$，每个 $v\mid q$ 都在 $N/M$ 全分歧；$q\mathcal O_K$ 在 $M/K$ 完全分裂，因为原模 $p$ 射影 Frobenius 是反射，其平方为一。因此 $N$ 的 $q$ 位成 $\Delta$ 的一个正则轨道，其剩余域都是 $\mathbf F_{q^2}$。
$$
 \boxed{\,e_\chi U_N\longrightarrow
       \bigoplus_{v\mid q} k(v)^\times/(k(v)^\times)^p\quad\text{为零}.\,}       \tag{1}
$$
每个 $v$ 的单位互反后由 $\varphi$ 给非平凡阶 $p$ 的一条线（第一节 $t'_q=2$）；其作用从剩余 $p$ 次幂商下传，因为主 $v$ 单位 pro-$q$。合并得到 $\Delta$-线性映射 $\lambda_q:\bigoplus_{v\mid q} k(v)^\times/(k(v)^\times)^p\to pW_2$。域的标记由 $K_q$ 固定，每个槽是一维 $\mathbf F_p$，诱导模为正则 $\mathbf F_p[\Delta]$。作为 $\Delta$ 模，目标 $pW_2$ 是单个忠实不可约 $W_1$，非零像必满；源的 $\chi$ 部也恰好一份，故该部同构。对任意全局单位，其主 idèle 的总互反为零；除 $q$ 外所有单位均被 $\varphi$ 杀。遂得 (1)。这要求 $N$ 的完整真单位格；下层满足同式并不证明上层。

等价地，若 $\mathfrak q_N=\prod_{v\mid q}v$，则
$$
 \#\ker\big(e_\chi \mathrm{Cl}_{\mathfrak q_N}(N)_p
                 \to e_\chi\mathrm{Cl}(N)_p\big)\ge p^2 .
$$
局部剩余单位 $p$ 主部分的 $\chi$ 格是一份 $O/p^{v_p(q+1)}$；标准 ray 正合列说明指数至少 $p^2$ 正好等于单位像在模 $p$ 为零。若 $p\parallel q+1$，核的阶准确为 $p^2$。实际定向 $N$ 的一项 $\chi$ 单位在真实 $q$ 非剩余 $p$ 次幂即可排除该候选。尚无跨变化 $N,q,p$ 的这种证人存在定理。

## 3. 与属论及下层首退出的界线

为避免把普通 $W_1$ 夸作独立排除，$h=1,\nu>1$ 时，令 $s$ 为所有 $t_q=1$ 分母的 $K$ 素位总数（分裂贡献二，惰性贡献一）。这些 $K$ 素位均在 $M/K$ 全裂，并在 $N/M$ 全分歧。第一点在分裂处因原剩余 Frobenius 为标量，在惰性处因反射平方为标量。$N/M$ 的其他分歧只可能在 $p$；$p$ 素位置换模由 $\iota_{\rm loc}/\iota_g\le3$ 个点组成，不含阶 $m>3$ 的忠实 $\chi$。设 $G=\mathrm{Gal}(N/M)$。在 $p$ 完备群及相应幂等元上，可用有限群 Herbrand 商与普通歧义类数公式得
$$
 |e_\chi\mathrm{Cl}(N)^G_p|
 =|e_\chi\mathrm{Cl}(M)_p|\,p^{2s}
/[e_\chi U_M:e_\chi(U_M\cap \mathrm{Norm}\,N^\times)] .
$$
右端的交与范数取 $p$ 完备后，最后指数至多 $p^2$，因 $e_\chi U_M$ 是 $O$ 秩一格且 $pU_M$ 在单位范数中。为核公式，在 $P_N\hookrightarrow I_N\to\mathrm{Cl}(N)$ 及单位主理想序列取 $G$ 不变量；$e_\chi(I_N^G/I_M)$ 的阶为 $p^{2s}$，Hilbert 90 给 $P_N^G/P_M=H^1(G,\mathcal O_N^\times)$、$H^1(G,P_N)=(\mathcal O_M^\times\cap \mathrm{Norm}\,N^\times)/\mathrm{Norm}\,\mathcal O_N^\times$。$I_N$ 是置换格，$H^1(G,I_N)=0$。Dirichlet 给 $e_\chi(U_N\otimes\mathbf Q_p)\simeq \mathbf Q_{p^2}[G]$，Herbrand 商一使两个单位范数指数相消至所写公式。有限循环群作用下 $\chi$ 部不变量与余不变量同阶。$s\ge2$ 或 $s\ge1$ 且 $e_\chi\mathrm{Cl}(M)_p\ne0$ 时，普通 $\Delta$ 型 $W_1$ 余商已可由属论给；$p$ 位类亦无该型。$s=1$ 时，原 $M$ 上首退出 $\kappa$ 若只在单惰 $q$ 分歧，原 $M$ 的单位已有低层类比：其 $q$ 槽同样是 $\mathbf F_p[\Delta]$ 的唯一 $\chi$ 副本，非零当地映射迫 $M$ 的单位像为零。$\nu>1$ 保其 $p$ 处全零。故上述普通 $W_1$ 本身不是主要的新条件。

(1) 则在 $N$ 上由真 $W_2$ 射线角色的非零 $q$ 惯性得出。$N_v/M_w$ 全分歧阶 $p$，单位范数在剩余域就是 $x\mapsto x^p$，不能从低层范数或低层单位结论反除 $p$。仅以模论说明这种推理的失效：自由 $O[G]$ 格到 $O/p$ 的 augmentation mod $p$ 非零，但在不变格 $O\sum_{g\in G}g$ 上为零；取零映射又给相同的下层限制。这个模例不宣称已经实现某个违反 (1) 的实际数域。R1426、R1443 是固定 CM 数据及较早射线层；R1733 使用整 $j$ 的原线性分点域；R1832 的原首射影单位与首退出假设 $t_q>h$。本判据只排上层确有非零剩余单位的指定数据，并无无界素数的消除结论。

## 4. 真惰性分母 Frobenius 与普通真单位范数

继续 §2 的单浅惰性实际 $q$，并设 $e_\chi\mathrm{Cl}(M)_p=0$。记 $\kappa_N=\varphi\bmod p$，这是 $N$ 上的普通未分歧 $W_1$ 满商。若 $p\parallel q+1$，则
$$
              \mathrm{Norm}_{N/M}(e_\chi U_N)=e_\chi U_M .
$$
若 $p^2\mid q+1$ 且 $\#e_\chi\mathrm{Cl}(N)_p=p^2$，则
$$
              \mathrm{Norm}_{N/M}(e_\chi U_N)=p\,e_\chi U_M .
$$
故在后一同余类中须有上层 $\chi$ 类数至少 $p^4$，或者真单位范数格恰为下层 $p$ 倍格。

取 $\mathbf Q_q$ 的算术 Frobenius 提升矩阵 $g$。潜在乘法惟差二次标量扭，故 $\mathrm{tr}(g)=\pm(q+1)$、$\det(g)=q$；其剩余射影是外反射，反轴系数为单位。$g^2$ 在 $G_K$，外共轭使 $\eta(g^2)$ 自逆，而它的剩余射影为一，所以在奇阶主单位部分也是一。故 $g^2\in G_N$（这里及下文按原表示的逆像读）。$N_v$ 的剩余度为二，$g^2$ 给此位算术 Frobenius，且 $\kappa_N$ 已未分歧，故读数无关提升。Cayley–Hamilton 给 $g^2=(\mathrm{tr}\,g)g-qI$，其标量 Cartan 分量是单位。因而 $\kappa_N(g^2)$ 非零当且仅当 $v_p(q+1)=1$。

令 $B$ 为 $\Delta$ 忠实部分的强歧义理想类，即 $e_\chi$ 作用在 $\mathrm{im}(I_N^G\to\mathrm{Cl}(N)_p)$ 上的像。下层 $\chi$ 类为零，$p$ 处轨道无 $\chi$，故 $B$ 恰由 $q$ 上素理想 $\Delta$ 轨道生成。$e_\chi(I_N^G/I_M)_p=O/p$ 满到 $B$，核是 $H^1(G,e_\chi U_N)$：由 Hilbert 90，$e_\chi(P_N^G/P_M)_p=H^1(G,e_\chi U_N)$，它映到 $I_N^G/I_M$ 的核是延拓的低层类核，而低 $\chi$ 类为零。进入 $\mathrm{Cl}(N)_p$ 后，低层 $I_M$ 对 $\chi$ 也为零。故确有该短正合列。由 §3 的 $\chi$ 部 Herbrand 商一，
$$
 \#B=p^2/[e_\chi U_M:\mathrm{Norm}_{N/M}(e_\chi U_N)] .
$$
当 $p\parallel q+1$，一个 $q$ 素类在 $\kappa_N$ 下非零，$\Delta$ 忠实不可约性使整个 $B$ 满到 $W_1$；故 $\#B=p^2$，范数满。若 $p^2\mid q+1$ 则 $\kappa_N$ 杀 $B$；上层类数恰 $p^2$ 时 $\kappa_N$ 在 $\chi$ 部为同构，迫 $B=0$，范数指数 $p^2$。在 $O$ 秩一的低单位格中后者正是 $p\,e_\chi U_M$。两个结论都是 $p$ 完备的普通真单位范数，不是单位作为任意域元素的范数。

## 5. 单个真实惰分母的完整普通与射线本征类群

沿用上一节的全部假设，且 $p\parallel q+1,\ A_M=e_\chi\mathrm{Cl}(M)_p=0$。以下仅取原定向的 $N=\ker\eta$ 所对应的域，$G=\mathrm{Gal}(N/M)=C_p,\ \mathcal O=\mathbb Z_{p^2}$。记 $A_X=e_\chi\mathrm{Cl}(X)_p,\ U_X=e_\chi(\mathcal O_X^\times\otimes\mathbb Z_p)$，以及 $R_X=e_\chi\mathrm{Cl}_{\prod_{v\mid q} v}(X)_p$。则有等变同构
$$
 A_N\simeq \mathcal O/p,\qquad R_N\xrightarrow{\ \Phi\ }\mathcal O/p^2 .
$$
前者的 $G$ 作用平凡，后者为原 $\eta|_G$ 的乘法作用。

事实上，下层 $\kappa_M$ 的实际主idele互反已经给 $U_M$ 在所有 $q$ 上的剩余都是 $p$ 次幂。局部全驯分歧度 $p$ 时这恰等价于单位为局部范数，因为主单位群是 pro-$q$ 且 $q\ne p$。在 $p$ 上，局部范数障碍组成若干 $\mathrm{Gal}(N_v/M_w)$ 的直和，每个均为 $G$ 的子群。全局群 $\Delta\times G$ 交换，位的稳定子在每一此项上作用平凡，且 $M$ 的 $p$ 位至多三个。故这部分在忠实二维 $\chi$ 下为零。其余有限位的单位在未分歧扩张中为范数，复位无障碍。由循环扩张的Hasse范数定理及 $\mathbb Z_p$ 平坦、$e_\chi$ 正合，得 $U_M\subset e_\chi N_{N/M}(N^\times\otimes\mathbb Z_p)$。前文的一轨歧义类数公式给 $\#(A_N^G)=p^2$。

群环范数 $T_G$ 在 $A_N$ 上等于理想下范数再延拓，因 $A_M=0$ 而为零。故 $A_N$ 是 $\mathcal O[G]/(T_G)=\mathcal O[\zeta_p]$ 上的有限模，此环为离散赋值环，以 $\pi=\zeta_p-1$ 为素元。$A_N^G=A_N[\pi]$ 的阶恰为 $p^2$ 给 $A_N\simeq\mathcal O[\zeta_p]/(\pi^s)$，$s\ge1$。上一节已由局部真实 Frobenius 的 Cayley–Hamilton 算式证明：在 $p\parallel q+1$ 时，所有 $q$ 上素理想类的 $\chi$ 投影在实际未分歧 $\kappa_N:A_N\to\mathcal O/p$ 下张满。它们属于 $A_N^G$，而 $\kappa_N$ 目标为 $G$ 平凡模。若 $s\ge2$，则 $A_N^G=\pi^{s-1}A_N\subset\pi A_N$，其像必零。故 $s=1$。又 $p\parallel q^2-1$，上一节实际 $\Phi$ 已强迫 $U_N$ 的所有 $q$ 剩余为 $p$ 次幂，射类正合列给 $\ker(R_N\to A_N)\simeq\mathcal O/p$。于是 $R_N$ 阶恰为 $p^4$，其到等阶 $\mathcal O/p^2$ 的实际满射即为同构。这是原分母、原环类定向域上全部该型类群的精确必要值。

## 6. 原来源与未付的全局输入

整矩阵和原定向参考 [R1903](R1903-original-double-depth-cocycle-capitulation-and-Stark-root-unit-norm.md)、[R1906](R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md)，完整局部群及首退出由 R1750 (1750.17)、(1750.21) 提供。§3–5 将普通循环扩张的理想、单位和范数正合列逐项取同一整幂等，未以抽象可实现的类群替换原域。

§5 在指定分支给出**整个**本征普通及射线类群的必需值，可通过原域的相对类数、群作用或真单位剩余来排除不符的数据。还未证明实际域必不符合这些值。若仅在另取的辅助素数或另一个环类斜线找到非零剩余单位，不得把它记成原分母的矛盾。变化二次域、整 $j$ 支及其余深度/分母类型仍由 open.md 保留。

