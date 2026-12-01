# R1669　原严格类群的前两阶行列式与同一分母素数的强制延伸

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿用 R1667 的全负 $B_p(G_d)=Z^p>1$、$\beta_F=0,\ s=3$ 或 $4$，以及 $E=A_*$、$V=E[p]$、$\phi_*:F_*[p]\to V$ 和原 Robert 满导子的有理投影 $K_I$。$\eta=\phi_{*,*}\delta_{p,F_*}R$，$S$ 是同一 $Z$ 的分裂乘法位集，$B\subseteq S$ 是 $\eta$ 的非零惯性集，$r_i=t_i(\eta)=3m_i a_i$（$i\in B$）。$p$ 位 $\eta_p\ne0$ 张成有限线。本篇给阶 $c,c+1$ 的指定端点同一标量的平方公式，并用原 $\eta$ 在已给分母素数中检测实际非零的下一阶导数。若原 $S$ 不能生成严格群的对偶，则给出精确的辅助位数和只动 $S$ 内指标的有限检验。

## 1. 定向及两种行列式

沿 R1667 的 $\mathscr D(I),\mathscr R(I)$，在 $p$ 分别严格、完全放宽，在 $I$ 取真横向线，其余各位取 $E$ 的有限条件。令 $c=\dim\mathscr D(\varnothing)$、$t=\dim\operatorname{loc}_p\operatorname{Sel}_p(E)\in\{0,1\}$，取有理严格基 $y_1,\ldots,y_c$ 和一个补元 $z$，使 $\mathscr R(\varnothing)=\langle y_1,\ldots,y_c,z\rangle$，$z_p\ne0$。R1667 §3 说明其本位像是一条各向同性线。允许素数均沿该篇，含全部 $S$。在每一允许位取已固定的有理未歧坐标 $b_i$、横向坐标 $t_i$，$c_0=2/\nu$ 是真有限–奇异递推常数，$\tau$ 是当地有理 Weil–Tate 型对单位未歧坐标和单位横向坐标的值（选择同一不变映射与 $\zeta$）。该单位 $\tau$ 非零且与 $i$ 无关（R1656 §§5–6、R1663 §1）。令 $U^\circ$ 为本位另一各向同性线上使 $\langle z_p,U^\circ\rangle_p=-c_0\tau$ 的唯一元。这里不要求 $z$ 为 Mordell 点。

记 $f_{ai}=b_i(y_a)$，$g_i=b_i(z)$。对于有序集 $C=(i_1,\ldots,i_c)$、$J=(j_1,\ldots,j_{c+1})$ 定义
$$
 D_C=\det(f_{a i_h}),\qquad
 E_J=\det\begin{pmatrix} f_{a j_h}\\ g_{j_h}\end{pmatrix},\qquad
 D_\varnothing=1\quad(c=0).
$$
重复列给零。$D_C$ 为原严格未歧类群的实际 Frobenius 行。具体地，$D=\mathbf Q(V)$ 中 $i$ 的上位未歧二次，$\operatorname{res}y_a(\operatorname{Fr}_w)=2 f_{ai}X_w$，用 R1638 §2、R1667 §1 的严格类群识别即可读；低于 $c$ 的导数均零。存在一个 $\kappa\in\mathbf F_p^\times$，满足所有允许 $C,J$ 的**同一**等式
$$
              K_{C,p}=\kappa D_C^2 z_p,\qquad
              K_{J,p}=\kappa E_J^2 U^\circ .                            \tag{1669.1}
$$
$\kappa$ 由原 Euler 系统、$\iota$、严格基及补元固定，可从任一 $D_C\ne0$ 的单个端点读取。更换严格基 $y'=Ly$ 和补元 $z'=\lambda z+\sum s_ay_a$ 后，$D'_C=\det(L)D_C,\ E'_J=\lambda\det(L)E_J,\ U^{\circ\prime}=U^\circ/\lambda$，故 $\kappa'=\kappa/(\lambda\det(L)^2)$。不在不同集合间另选标量。

## 2. 首阶全域类及所有基的同一标量

记 $(Y_1,\ldots,Y_{c+1})=(y_1,\ldots,y_c,z)$，$M_C$ 为以 $f_{1i},\ldots,f_{ci},g_i$ 成列的 $(c+1)\times c$ 矩阵。令
$$
 Z_C=\sum_{a=1}^{c+1}(-1)^{a+c+1}\det((M_C)_{\widehat a})Y_a .
$$
于是 $Z_{C,p}=D_Cz_p$，$b_j(Z_C)=E_{(C,j)}$。$c=0$ 时 $Z_\varnothing=z$。现证准确全域式
$$
                              K_C=\kappa D_C Z_C .                        \tag{1669.2}
$$
先看 $D_C=0$：存在非零严格线性组合在 $C$ 全零，故仍属 $\mathscr D(C)$，R1667.1 给 $K_C=0$。若 $D_C\ne0$，每个 $x\in\mathscr D(C)$ 与 $y_a$ 配对，只有 $C$ 可能有贡献，故 $f_C(t_i(x))_{i\in C}=0$。由此其惯性全零，纯横向使 $C$ 当地值全零；$x$ 于是来自原严格群且在 $C$ 核内，故 $x=0$。R1667.1 给 $K_C\ne0$。若 $c\ge1$，所有较低阶导数均为零，递推说明 $K_C$ 没有惯性，故在原 $\mathscr R(\varnothing)$ 中，且在 $C$ 全零。$M_C$ 满列秩，这个核是 $\mathbf F_p Z_C$，所以 $K_C=k_C Z_C$，$k_C\ne0$。若 $c=0$，取 $K_\varnothing=k_\varnothing z$；以下基连通步在此为空。

取任一 $E_J\ne0$ 的 $J=(j_1,\ldots,j_{c+1})$。若删去第 $h$ 项所得 $C_h$ 有 $D_{C_h}=0$，置 $k_{C_h}=0$。原递推给
$$
 t_{j_h}(K_J)=c_0 k_{C_h}E_{(C_h,j_h)}
      =c_0(-1)^{c+1-h} k_{C_h} E_J .
$$
对 $K_J$ 和每个 $y_a$ 作全局配对，$p$ 位严格，其余 $J$ 外自正交，得到 $f_J(t_j(K_J))=0$。$f_J$ 秩 $c$，其核由交替的最大子式给出。因此 $k_{C_h}/D_{C_h}$ 对这个 $J$ 中每个非零分母相同。重新排列 $C$ 时 $Z_C$、$D_C$ 和 $k_C$ 同时取相应的置换号，比值不变。

说明此比值只取一个全局值。任两组 $c$ 个 $f$ 独立列可由每步只换一列、每步仍独立的列组连接（对两基的差作通常线性基交换，逐步增加共同列数）。若某相邻两组 $H\cup i,H\cup j$ 的 $E_{(H,i,j)}\ne0$，已得比值相同。若该 $E=0$，两组提升到 $(f;g)$ 列空间后给出同一 $c$ 维超平面；可补一新允许位 $q$，使 $f_q$ 在 $f_H$ 张成之外、$(f;g)_q$ 在该超平面之外。确实 $y_1,\ldots,y_c,z$ 在 $D$ 的限制独立：限制单射，$\Delta=\operatorname{Gal}(D/\mathbf Q)$ 的阶素于 $p$，$V$ 是绝对不可约的 $\Delta$ 模且 $\operatorname{End}_\Delta V=\mathbf F_p$。故联合平移像是整个 $V^{c+1}$（任一真子模被非零 $\Delta$-映射 $V^{c+1}\to V$ 杀，违背独立）。在固定复共轭的正特征线中选向量避开上述两真子空间，用 R1667 §2 的 $g\gamma$ 真算术 Frobenius 及平方给出 $q$，可避指定有限集。$q$ 处所有坐标的共同非零尺度不影响这两个条件。于是经 $H\cup q$ 的两步均有 $E\ne0$。这就连接了全部基，并证明 (1669.2) 及 (1669.1) 首式。
## 3. 下一阶与原分母的定向关系

上节证明对任一 $J$ 都给
$$
 t_{j_h}(K_J)=c_0\kappa(-1)^{c+1-h}D_{C_h}E_J .
$$
当 $E_J\ne0$，与 $z$ 配对，沿矩阵最后一行展开，得
$$
 \langle z_p,K_{J,p}\rangle_p
 =-\tau\sum_hg_{j_h}t_{j_h}(K_J)=-c_0\tau\kappa E_J^2 .
$$
$J$ 中全纯横向、其它非 $p$ 处均自正交，故 $K_{J,p}$ 各向同性。上式非零排除了 $z_p$ 线，$K_{J,p}$ 因而等于 $\kappa E_J^2 U^\circ$。若 $E_J=0$ 且 $f_J$ 秩不足 $c$，严格类仍有非零者在 $J$ 全零，故 $K_J=0$。若 $E_J=0$ 且 $f_J$ 满秩，取 $C\subset J$ 使 $D_C\ne0$，记 $j=J\setminus C$ 的唯一元素；此时 $\mathscr D(C)=0$、$K_C\ne0$ 且 $b_j(K_C)=0$。以 $C$ 为 R1667 §3 的非零起点，$j\notin C$ 不换当地坐标，单素 Pfaffian 恰为 $b_j(K_C)=0$，故 $K_J=0$。这一步也适用于 $c=0$，不能仅由与 $z_p$ 的单一配对为零断言局部类为零。由此 (1669.1) 包含所有零支。两阶之间的系数 $c_0$ 已在 $U^\circ$ 的配对中支付一次；不另乘 $c_0^c$。

现在回到原 $B$。由 $y_a,z$ 分别与 $\eta$ 的全域配对，
$$
                \sum_{i\in B}r_i f_{ai}=0,\qquad
     G:=\sum_{i\in B} r_i g_i=-\langle z_p,\eta_p\rangle_p/\tau .
$$
这里 $p,B$ 外均有限自正交；在 $B$ 的 $\eta$ 取真横向坐标 $r_i$。$t=1$ 时 $z_p$ 在 $\eta_p$ 的有限线上，故 $G=0$。$t=0$ 时两线不同，且两局部类皆非零，所以 $G\ne0$，更有 $\eta_p=(G/c_0)U^\circ$。将 $\sum r_i(f_{ai},g_i)=(0,\ldots,0,G)$ 作为最后一列，直接得
$$
          \boxed{\quad \sum_{i\in B\setminus C}r_i E_{(C,i)}
                     =G D_C. \quad}                                      \tag{1669.3}
$$
对任意给定 $c$ 阶 $C$，若 $t=0$ 且 $K_{C,p}\ne0$，则至少一个**原** $i\in B\setminus C$ 满足 $K_{C\cup i,p}\ne0$。若这些 $C$ 全从原 $S$ 取得，下一阶也完全支撑于同一原 $S$。若使用外部起点，新增的 $i$ 依然是原 $Z$ 的实际因子；它不同于用 Chebotarev 在所有素数中选一个延伸。特别在 $c=0,t=0$ 时取空 $C$，这里的 $z$ 可任取基，不要求原未除的单位本位为单位。$t=1$ 时 (1669.3) 是实际的定向零和，保留逐项全零。

当 $c=1,t=0,s=4$，$\dim\operatorname{Sel}_p(E/\mathbf Q)=1$。原 $y_1$ 即是其严格生成元，每个实际 $i\in S$ 的 $D_{\{i\}}=b_i(y_1)$ 可由同一未歧类群读出；例如 R1647 §5 的 $w_*=-1,\ v(h_{p-1})=1,\ \mathfrak B_4=0$ 正给此分支。若另外已知 $E(\mathbf Q)$ 有非挠点，有理 Kummer 正合列才给 $\operatorname{rank}E(\mathbf Q)=1$、$\Sha(E/\mathbf Q)[p^\infty]=0$；此时可选 $y_1=\delta_p W$，其中 $W$ 是自由群生成元，$W\in pE(\mathbf Q_p)$。在这项额外条件下，每个原 $i\in S$ 都有 $D_{\{i\}}\ne0\iff W\notin pE(\mathbf Q_i)\iff[(i+1)/p]\bar W\ne O$。确实惰性 CM 好约化给 $\#E(\mathbf F_i)=i+1$，$V$ 的 Frobenius 正特征线维一使有理 $p$-Sylow 循环，形式核在 $i\ne p$ 可唯一除 $p$。这保留所有 $v_p(i+1)$。故每个检出 $W$ 的原 $i$ 都另有真实 $j\in B\setminus\{i\}$ 使原二导数在 $p$ 非零；$W$ 若在给定 $S$ 各处都能除 $p$，本句不推某一原 $i$ 检出它。若 $E(\mathbf Q)$ 秩为零，则该一维严格 Selmer 基来自 $\Sha(E/\mathbf Q)[p]$，仍以其 Frobenius 读数使用 (1669.3)。R1649 所引 Burungale–Skinner Cor.A.2 另要求有限层的本位局部化非零，此处 $t=0$。

## 4. 原 $S$ 不生成时的最小固定辅助集

令 $r_S=\operatorname{rank}f_S$。在本节 $Y_0$ 专指 $\mathscr D(\varnothing)$ 中在 $S$ 全部局部值为零的子空间，$u=\dim Y_0=c-r_S$。只选一次 $u$ 个 $S$ 外允许位组成 $Q$，使 $Y_0\to\mathbf F_p^Q$ 的未歧值为同构：每一步对当前非零核中的一类用 R1667 §3 的真实惰性平方检测选素，使核维降一。$u=0$ 取空集。此后不随被检验的子集改变 $Q$。

对任一 $C\subseteq S$，$Y_0\subseteq\mathscr D(C)$，故 $\mathscr D(C)$ 在 $Q$ 的未歧值满射。比较 $\mathscr D(C\cup Q)$：将其中任一类与 $Y_0$ 逐项全局配对，只有 $Q$ 各位可以贡献，且 $Y_0$ 在 $Q$ 的未歧值向量跑遍全空间。因此该类在 $Q$ 每一位的横向系数为零；其局部值原在横向线，现整个为零。反向只需旧类在 $Q$ 全零即可。得到
$$
 \mathscr D(C\cup Q)=\ker(\mathscr D(C)\longrightarrow\mathbf F_p^Q),
 \qquad d(C\cup Q)=d(C)-u .                                              \tag{1669.4}
$$
在任意少于 $u$ 个外部素数 $Q'$，$Y_0$ 在该处全零的子空间仍非零，故对**所有** $C\subseteq S$ 都有 $K_{C\cup Q'}=0$。

对已经选定的 $Q$，整个 Frey 维数是一个有限最大值
$$
 \boxed{\ \dim\operatorname{Sel}_p(F_*/\mathbf Q)
    =1+u+|S|-\max\{\,|C|: C\subseteq S,\ K_{C\cup Q,p}\ne0\,\} .\ }     \tag{1669.5}
$$
以下证明最大值非空并恰取所写数值。先从 $\mathscr D(S\cup Q)$ 开始；其中若一个类在 $S$ 的所有横向坐标都为零，则它在 $S$ 全零，据 (1669.4) 在 $Q$ 亦全零，故它来自 $Y_0$ 且在 $Q$ 的同构下为零。于是当前严格群若非零，必有一元素在某个原 $i\in S$ 取非零横向值。删 $i$ 后的新严格类和该元素作全域互反，唯一可能的 $i$ 位贡献使新类在 $i$ 的未歧值必须为零。因此新严格群等于旧严格群横向值 $t_i$ 的核，维数恰降一，且其所有成员在新删除位的**全部**局部值均为零。继续按此法删位：新的严格群逐步包含于初始严格群，所有迄今已删位的局部值始终为零，故只要它尚非零，仍有未删原位可作下一步。只在这条特选链上使用此不变量。任意删除一步至多把旧维数减一，因为两群含旧群 $t_i=0$ 的公共子空间；故最少恰删 $d(S\cup Q)=d(S)-u$ 个原位才到严格群为零。R1667.1 给 (1669.5)，也表明 $u$ 确为使至少一个原子集的导数非零所需的最少外部素数。即使 $c>|S|$ 或所有原严格类在 $S$ 全盲，这一预算仍成立。

此外 $\eta$ 在 $Q$ 原本未歧，从它减去唯一 $y_0\in Y_0$ 使 $Q$ 处全零，得 $\eta'=\eta-y_0$。其 $p$ 及原 $S$ 各值仍逐项为 $\eta_p,\eta_i$。R1667 的本位正交补式给 $\mathscr R(S\cup Q)$ 的本位像维一；$\eta'$ 属其中，且在 $p$ 为非零有限类，故此像就是原有限线。对其任一类与全部 $Y_0$ 作互反，因 $Y_0$ 在 $p$ 严格、在 $S$ 全零，$Q$ 的横向坐标全被迫零；所以整个 $\mathscr R(S\cup Q)$ 在 $Q$ 全零，确属原 Frey 普通 Selmer。反过来每个原 Frey 类在 $Q$ 未歧，减去唯一 $Y_0$ 元即可在 $Q$ 全零，故
$$
 \operatorname{Sel}_p(F_*/\mathbf Q)
                 =Y_0\oplus\mathscr R(S\cup Q).
$$
若 $K_{S\cup Q,p}\ne0$，第二项是 $\mathbf F_p\eta'$。此时所得一维以外仍有 $u$ 个给定的严格类；不由它们直接决定变量曲线上的秩或 Tate–Shafarevich 群。本篇没有把辅助集的存在当作未经计算的原 $K_{S,p}$ 非零。