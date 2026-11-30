# R1580　原正块全部奇好 Hecke 测试的唯一真线与固定权四 CM 变形

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明所列一维充要判别及有限良素窗口；原指定偏置是否违反仍待证明。**

设 $p=12g-1>37$ 为素数，$k=2g,\ N=k-1,\ u=p+3$。系数可作有限扩张容纳原框的 $r,\zeta,c$ 及下文两个剩余 CM 特征，最后下降回原底域。下述“一切充分大 $p$”只排除一个依赖固定权四新形式和固定坏集 $\{2,3,\infty\}$ 的有限集，未给该有限集的显式最大素数。

## 一、在原 $k$ 维块内的结论

令 $R=q^{1/6},\ b^3=B,\ s^3=X=1-B,\ b\sim r/R,\ s\sim-r/R$，且 $P$ 为原首一 Jacobi 多项式，$G=-2(2B-1)P+6BXP'$ 为实际第二类系数。记
$$
 \Phi_D=\eta^{2u}b^2D(B),\qquad h_1=-r^{-1}\mathrm{Ha}_{\rm mod}\,\eta^8s,
 \qquad  \deg D\le N .
$$
$\mathrm{Ha}_{\rm mod}$ 是 R1562 的真实权 $p-1$ Hasse 形式，尖展开一，因此 $[R]h_1=1$。令 $a_\ell$ 为固定归一权四级九新形式 $h(q)=\eta(3\tau)^8=g_3(q)$ 的 $\ell$ 次系数。定义线性空间 $W$，要求对所有 $\ell\nmid6p$ 的素数，在整个满六曲线上有
$$
 T_\ell\Phi_D=a_\ell\Phi_D\quad(\ell\equiv1\bmod6),\qquad
 T_\ell\Phi_D\in \langle h_1\rangle\quad(\ell\equiv5\bmod6).       \tag{1}
$$
则对一切充分大 $p$，
$$
      W=\langle D_*\rangle,\qquad
      D_*=\operatorname{rem}_{XP}\big(G(B)w(B)^p/B\big),\quad
      w'=-B^{2k}P^2/3,\quad w(0)=0 .                               \tag{2}
$$
特别对原 $D_M=\operatorname{rem}_{XP}(G M(1-B)/B^{2k+1})$，(1) 连同 $D_M\ne0$ 恰刻画 $D_M=\chi D_*,\ \chi\ne0$。原 $M(1)=1$、整除和 P2 仿射行仍按原式保留。式 (2) 强化 R1562 只付出的包含关系。R1565 二同源母空间也有同样的一维判别，见末节。

R1562.(5–7) 给 $D_*\in W$。$D_*$ 非零，因为若 $w$ 在全部内部 $N$ 个根均零，则各至少三重，加上在 $B=0$ 的 $2k+1$ 重零超过 $\deg w=4k-1$；$G$ 在全部标记是单位。R1554 的同一 Eisenstein 整数理想 theta 源给 $T_\ell h_1=a_\ell h_1$，其中惰性类 $a_\ell=0$。这里 $\eta^8s$ 由 R1562§3 的反射及 R1554.(1) 是同一 $g_3(R),g_3(-R)$ 的固定组合；对奇 $\ell$ 反射保其良本征值。权 $u$ 的好算子第二项 $\ell^{p+2}$ 模 $p$ 等于 $\ell^3$。这些是整尖展开和原 SS 延拓所得，不需要 Hecke 半单或普通分裂。

## 二、从实际作用到特征 $p$ 一阶 Galois 变形

在 $\tau=6v$ 处令 $R=e^{2\pi i v}$，则满六偶权形式给普通 $\Gamma_0(36)$ 形式。确对 $\left(\begin{smallmatrix}A&B'\\C&D'\end{smallmatrix}\right)\in\Gamma_0(36)$，共轭矩阵 $\left(\begin{smallmatrix}A&6B'\\ C/6&D'\end{smallmatrix}\right)$ 模六为同号对角 $\pm I$，因为模六的单位只有 $\pm1$，中心对偶权平凡。尖性在覆盖下保留，任意好奇 $\ell$ 的两端标准系数公式不变。这里所有输入属于特征零整格的约化：将 $D$ 系数任意提升，以 R1552、R1562 的同一特征零 $b,s,\eta^4$ 取 $\eta^{2u}b^2D$。Fermat 仿射处无极，每尖 $\eta^{2u}$ 零阶 $3k+1$ 严大于 $2+3N$，原好尖的展式在 $p>37$ 整（单位 $c,r$ 与二及三次根的单位首项）。$h_1$ 取 $-r^{-1}E_{p-1}\eta^8s$ 的整提升，$E_{p-1}\equiv1$。系数扩张及对代数整数 $r$ 的局部单位归一均不改好素算子。

取级 $36$ 权 $u$ 平凡角色尖形式的 $p$ 整格，在其上取由所有 $T_\ell,\ell\nmid6p$ 生成的交换代数 $\mathbb T$（含一）。可用全部 $p$ 整尖展开格，该格约化的展开仍单射。特征零好算子同时半单，包括旧空间重复拷贝也只重同一特征值，故 $\mathbb T$ 嵌入全部特征零好本征系的整数环之积。它是有限自由 $p$ 整模，像闭。各系取 Deligne 的二维连续 Galois 表示，在算术 Frobenius 上迹为 $a_\ell$（此处指各系自己的系数），行列式为 $\ell^{u-1}$，均在 $2,3,p,\infty$ 外不分歧。全部迹之积对每个 Galois 元都在 $\mathbb T$，因为好 Frobenius 共轭类稠密且 $\mathbb T$ 闭。于是有连续二维伪迹
$$
  t:G_{\mathbf Q,\{2,3,p,\infty\}}\longrightarrow \mathbb T,\qquad
  t(\operatorname{Frob}_\ell)=T_\ell,
  \qquad \det=\chi_{\rm cyc}^{\,u-1}.
$$
允许先取足够大的有限 $p$ 进系数域以分裂特征零各系统；也可在所有系数域的乘积中作上述闭包再张量所需整数环。行列式在乘积中是同一标量。这里只取远离 $2,3,p$ 的原良算子。

对 $D\in W$ 非零，$h_1,\Phi_D$ 线性无关：前者首槽一，后者的 $R$ 指数均为 $2\bmod3$。其跨度在 $\mathbb T$ 下稳定，且在此基全体元素作
$\left(\begin{smallmatrix}\lambda(T)&d_D(T)\\0&\lambda(T)\end{smallmatrix}\right)$。
$\lambda(T_\ell)=a_\ell(h)$（模 $p$），对非零 $D$ 这给到 $L[\epsilon]/\epsilon^2$ 的系数同态 $T\mapsto\lambda(T)+\epsilon d_D(T)$，$L$ 为所选剩余域；取 $d_0=0$。定义还说明 $d_D$ 对 $D$ 线性，且 $d_D(T_\ell)=[R^\ell]\Phi_D$，因为 $[R]h_1=1,[R]\Phi_D=0$。复合上面伪迹，得到同一固定 $h$ 的剩余表示的伪变形。残余表示在排除有限多个 $p$ 后绝对不可约（也由 Weston 定理引言，或由 CM 的两个不同诱导特征）。Rouquier 定理 5.1 给 Hensel 双数上实际提升的迹，严格等价类由迹唯一确定：其 Azumaya 代数的特殊纤维是残余表示的分裂矩阵环，矩阵单位在双数的幂零理想上可提升。共轭的剩余中央化子由 Schur 只有标量，故固定剩余表示后可用严格共轭。连续性亦可在每个有限剩余域上看：伪迹是开正规子群商上的函数，因此对 $g$ 在该核内，$t(x(g-1))=0$ 对群代数全体 $x$ 成立；Rouquier 的迹核商于是通过同一有限商。所得切向类为
$$
     c_D\in H^1(G_{\mathbf Q,\{2,3,p,\infty\}},\operatorname{ad}^0\bar\rho_h).
                                                                    \tag{3}
$$
其余标量方向确实消掉：二维行列式由迹及平方元素的迹恢复（$2$ 可逆），在本同态下是无 $\epsilon$ 部分的 $\bar\chi_{\rm cyc}^{p+2}=\bar\chi_{\rm cyc}^3$。在 $\rho_D=(1+\epsilon c_D)\bar\rho_h$ 中这迫 $\operatorname{tr}c_D=0$。从切向类到迹的导数为 $c\mapsto \operatorname{tr}(c(\cdot)\bar\rho_h(\cdot))$，是线性操作，且由上述唯一性单射；所以 (3) 本身随 $D$ 线性。此处对固定 $h$ 的模 $p$ 表示变形，权 $p+3$ 的特征零诸形式仅用来提供实际伪迹；没有把 Weston 应用于这一串变化的形式。

## 三、固定 CM 迹的一个切向维数

写 $K=\mathbf Q(\sqrt{-3})$，$\epsilon_K$ 为其二次特征。在能分裂诱导特征的有限系数扩张后，R1554 的原理想生成元三次特征的剩余为 $\psi$，$\bar\rho_h=\operatorname{Ind}_K^{\mathbf Q}\psi$。这可由该代数 Hecke 特征的 $p$ 进角色及类域论直接得到：分裂素的迹是两个生成元三次和，惰性素的迹零，行列式是三次圆分特征；好 Frobenius 稠密及半单性给同一剩余表示。绝对不可约保证 $\psi\ne\psi^c$。因 $h$ 是固定权四原始 CM 新形式（本原特征导子 $1-\zeta_3$，原级九），Weston 定理 1、§5.3 定理 5.4 对固定 $S=\{2,3,\infty\}$ 保证除去有限多个 $p$ 后无局部条件的普遍变形环为 $W(\mathbf F_p)[[t_1,t_2,t_3]]$。定理容许 $S$ 含额外固定素数，且对权 $>2$ 无非 CM 附加条件。因此
$$
 \dim H^1(G,\operatorname{ad}\bar\rho_h)=3,\qquad
 \operatorname{ad}\bar\rho_h={\bf1}\oplus\epsilon_K\oplus
                 V,\quad V=\operatorname{Ind}_K^{\mathbf Q}(\psi/\psi^c).
$$
有限域扩张不改变上述维数。$V$ 是两个非对角矩阵元；复共轭互换两条非对角线，故负空间一维。$\epsilon_K$ 的负空间亦一维。全局 Euler 特征公式对上述 $G$ 及每个有限 $p$-模 $W'$ 为
$h^1=h^0+h^2+\dim(W')^{c=-1}$。三个直和项的 $h^1$ 各至少一（标量项 $h^0=1$），总和为三，故
$$\dim H^1(G,V)=1 .$$
没有加上普通、晶体或 $p$ 处分歧限制。

分裂素处 $d_D(T_\ell)=0$。好分裂 Frobenius 在对应的 $G_K$ 子群上按共轭稠密，故所有 $t\in G_K$ 的迹导数均零。将 (3) 的对角无迹分量写作 $\left(\begin{smallmatrix}v&0\\0&-v\end{smallmatrix}\right)$。$v|_{G_K}$ 是加法同态；非对角分量乘对角 $\bar\rho_h(t)$ 对迹贡献零，所以
$v(t)(\psi(t)-\psi^c(t))=0$。取一个两特征不同的 $t_0$；若 $t$ 上两特征相同，则 $tt_0$ 上不同，故亦 $v(t)=v(tt_0)-v(t_0)=0$。从 $G$ 到 $G_K$ 在 $H^1(\epsilon_K)$ 的限制单射，因为指数二素于 $p$。于是 $c_D$ 整个落在上述一维 $H^1(G,V)$ 中。

## 四、原 $D$ 块的切向单射与母空间校准

若 $c_D=0$，所有惰性好 $T_\ell\Phi_D=0$。对任一奇 $j$ 满足 $p\nmid j$ 且 $j\equiv2\bmod3$，存在某个 $\ell\equiv5\bmod6$ 在 $j$ 中指数为奇。用 $a_{\ell h}=-\ell^{p+2}a_{h/\ell}$ 反复去两次该素数，得到 $[R^j]\Phi_D=0$。所以 $\mathcal E=\Phi_D(R)-\Phi_D(-R)$ 的展式只有 $p$ 倍指数。满六的 $\tau\mapsto\tau+3$ 是保全标记集合的二级换位，交换 $b,s$ 的两个二级三轮特征。若 $\mathcal E$ 在 SS 除子全零，则 $\Phi_D$ 与其平移的限制相等，两个不同三次角色的向量相等只可能全零。$b^2D$ 在 $N$ 个内部根及 $B=1$ 全零则 $D=0$。否则存在 SS 标记使 $\mathcal E$ 非零。在该点权零函数
$\mathcal E^{p-1}/\mathrm{Ha}_{\rm mod}^{p+3}$ 恰有 $p+3$ 阶极。另一方面同一函数的好尖展式只有 $p$ 倍指数，故全局微分为零，完美常数域上为 $p$ 次幂，与此极阶矛盾。这对每一个非零 $D$ 套用 R1562§3 的几何，未将 $T_2$ 强行插入坏级 $36$。结合 (3) 单射、第三节及已知真实 $D_*$，得 (2)。

另令 $Y=2B-1$。母块形式为 $\eta^{2u}Y F(Y^2),\ \deg F\le g-1$，真源为 $D_0=YD_{0,o}(Y^2)=\operatorname{rem}_{BXP}(G Y_0^p)$，$Y_0'=P^2,\ Y_0(1/2)=0$。它非零，因为若 $Y_0$ 在全部内部根零，$3N>2N+1=\deg Y_0$。R1565.(1) 的 $g_{2p-1}(R^2)$ 与 R1562.(4) 的同源第二类式逐 SS 乘起来，给母真源的相同本征值 $a_\ell(h)$。详式为 $\sum\mu^{2p}Y_0(B_C)=\ell a_\ell(g_{2p-1})Y_0(B)$，取 $p$ 次并乘 $\mu^{p+1}G_C=\ell G$，且 $\ell a_\ell(g_{2p-1})=a_\ell(h)$。分裂时整形式除 eta 后在 $B$ 上是次数至多 $k$ 的多项式；SS 标记有 $N+2=k+1$ 个，故等式全局成立。惰性时二级三轮角色仍平凡、三级三轮反向，唯一剩余角色是 $bs$ 乘 $B$ 多项式；尖界给次数至多 $N$，SS 消失给常数倍 $bsP$。这是全域 $\mathrm{Ha}_{\rm mod}\eta^8$ 线。两处均用 R1562§3 的九个 Kummer 角色、每有限支点外因子零阶小于三及各尖零阶 $3k+1$，不删 $B=0,1$。

母未知 $F$ 也只用这些 split 等式和 inert 直线条件。此时 $\tau=3v$ 后在级九而非三十六，因
$$
 \eta^{2u}Y F(Y^2)
 =\frac2c\eta^{16}E_6\sum_{j=0}^{g-1}F_j(4/c^2)^j
                                      \Delta^{g-1-j}E_6^{2j}.
$$
其中所有右端函数在 $3v$ 取值；$\eta(3v)^{16}=h(v)^2$ 为级九平凡角色，其他因子皆为老三级形式。原 $R^2=e^{2\pi iv}$ 正是该普通尖参数。全指数是 $2\bmod3$，非零时首指数为 $n_0=3(g-\deg F)-1<p$，由最高 $j$ 的 $\Delta^{g-1-j}$ 唯一最小阶直接读出。补线在此是 $\mathrm{Ha}\,h$。用第二、三节在该级作同一切向变形。对级九，Deligne 全积在 Frobenius $2$ 处的迹恰是 $T_2$；奇好素 Frobenius 逼近 $\operatorname{Frob}_2$ 证明 $T_2$ 也在上述闭好代数内，因 $2\nmid9p$。若切向为零，则包括 $T_2$ 在内所有 $\ell\nmid3p$ 都按 $a_\ell(h)$ 作标量。取 $\ell\mid n_0$，$3,p\nmid n_0$，普通 Hecke 系数式在 $n_0/\ell$ 由较小系数全零给 $a_{n_0}=0$，矛盾。因此母块该测试空间也恰为 $D_{0,o}$ 一维。将 R1565.(4) 的三次下降和此母测试合用，须另保 $K_D$ 的三支相同、次数界及比例非零；所有良素测试的唯一性未证明原仿射 $r_0$ 给出的向量通过或违反其中一行。

## 五、同一整格上的有限良素窗口

(1) 两类良素只需检验 $\ell\le12(p+2)$；可选固定系数 $\Phi_D$ 的方程为
$
 (T_\ell-a_\ell)\Phi_D=0\quad(\text{分裂}),\qquad
 T_\ell\Phi_D-[R^\ell]\Phi_D\,h_1=0\quad(\text{惰性}).
                                                                    \tag{4}
$
二式是整个模形式的等式。母形式以 $v$ 的通常尖参数取相应系数及首项为一的补线，适用同一界。此上界是充分窗口，不主张其中任何一个固定 $\ell$ 对所有 $p$ 都给失配。

令 $\mathcal S$ 为上述级 $36$ 权 $u$ 的特征零全 $p$ 整尖展开格对剩余域 $L$ 的约化。此格按 $q$ 展开饱和：若所有系数被系数 DVR 的一致化元整除，除后仍是该权、该级的整数展开尖形式。故 $\mathcal S$ 的展开单射；所有 $T_j$ 保格并诱导交换作用。以下代数都定义为 $\operatorname{End}_L(\mathcal S)$ 中的**像**。对全 Hecke 代数 $\mathcal A$，双线性型 $(T,f)\mapsto a_1(Tf)$ 在两个变量都非退化。右变量若被全 $T$ 杀，取 $T=T_j$ 给 $a_j(f)=0$ 于所有 $j$。左变量若被全 $f$ 杀，任意 $a_j(Tf)=a_1(TT_jf)=0$，于是 $Tf=0$，即 $T=0$ 于该像代数。有限维故为完美配对。对远离 $6p$ 的像子代数 $\mathcal A^g$，一个 $L$ 线性泛函总可线性延拓到 $\mathcal A$，再由某个 $f\in\mathcal S$ 表示。此处没有假定整的非满 Hecke 子代数模 $p$ 后仍嵌入特别纤维，也不需其在全代数中饱和。第二节的特征零 $\mathbb T$ 只须满射到其实际模 $p$ 作用像。

若 $\ell^2\mid36$，通常的 $U_\ell$ 将平凡角色的级 $36$ 降至 $36/\ell$。为核降级，令 $A_j=\left(\begin{smallmatrix}1&j\\0&\ell\end{smallmatrix}\right)$，对 $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma_0(36/\ell)$ 有 $\ell\mid c$。按 $(a+jc)j'\equiv b+jd\bmod\ell$ 选 $j'$；这是 $j\bmod\ell$ 的置换，$A_j\gamma A_{j'}^{-1}\in\Gamma_0(36)$ 的下左为 $\ell c$。对全部 $j$ 求和得所说的降级，尖性由有限和保留。以系数取子列的通常 $U_\ell$ 和 $V_\ell f(q)=f(q^\ell)$，两者保 $p$ 整（$\ell=2,3$）。故 $(1-V_2U_2)(1-V_3U_3)$ 的两个因子在同一级 $36$ 的整格内作删倍数运算。于是每个给定 $f$ 对应同级 $f^{(6)}=\sum_{(j,6)=1}a_j(f)q^j$。

再施一次 $\theta_q=q\,d/dq$。在模 $p$ 上 $\theta_q f^{(6)}$ 是同级权 $u+p+1=2p+4$ 的尖形式，系数为 $(j,6)=1$ 时的 $j\,a_j(f)$。例如用其整提升 $E_{p-1}(\theta_q-u E_2/12)\tilde f^{(6)}+(u/12)E_{p+1}\tilde f^{(6)}$，其中 Serre 导数保模性，$E_{p-1}\equiv1,\ E_{p+1}\equiv E_2\bmod p$（标准 Eisenstein/Kummer 同余）。于是对只取 $(j,6p)=1$ 的下标，若前 $12(p+2)$ 项皆零，则 $\theta_q f^{(6)}$ 的所有首槽至该界皆零。级 $36$ 的指数为 $36(1+1/2)(1+1/3)=72$，Sturm 的界为 $\lfloor72(2p+4)/12\rfloor=12(p+2)$，故此形式恒零，所有好下标的 $a_j(f)$ 皆零。

好 $T_j$ 的全体线性张成 $\mathcal A^g$，由素幂递推及互素乘法。上述泛函论证说明仅 $(j,6p)=1,\ j\le12(p+2)$ 的 $T_j$ 已线性张满，从而此界内的好**素数**算子已作代数生成元。若只在这些生成元上验 (4)，全代数已在 $\langle h_1,\Phi_D\rangle$ 上以相同对角和一个上三角槽作用。对未验的分裂素，该槽必为 $[R^\ell]\Phi_D=0$，因 $\Phi_D$ 全指数是 $2\bmod3$；惰性素处对角是 $a_\ell=0$。这才恢复所有 (1)，没有将“生成上三角”单独当作“所有分裂皆纯标量”。母级九嵌级三十六时不改通常尖参数，奇好系数递推相同，母的 $2\bmod3$ 支撑同样消去未验分裂槽。故全 $D$ 块及母块的一维结论均有同一有限、无节点 Frobenius 的窗口。

**文献。** [Weston, *Unobstructed modular deformation problems*, Theorem 1, §§2.1、5.3](https://arxiv.org/pdf/math/0212091)。[Rouquier, *Caractérisation des caractères et pseudo-caractères*, Théorème 5.1](https://www.math.ucla.edu/~rouquier/papers/carcar.pdf)。[Deligne, *Formes modulaires et représentations ℓ-adiques*, exposé 355](https://www.numdam.org/item/SB_1968-1969__11__139_0.pdf)。[Tate 的全局 Euler 特征公式，Milne, *Arithmetic Duality Theorems*, I.5.1](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf)。[Sturm, *On the congruence of modular forms*, Theorem 1](https://doi.org/10.1007/BFb0072985)。原 CM conductor、标准本征值及 Tate/full-six 归一见 R1554、R1562，实际二同源母源见 R1565。

root 独核：亲读 Weston Theorem 1 与 §5.3 Theorem 5.4 的固定 $S$、权 $>2$ 全量词，Rouquier Theorem 5.1 的残余绝不可约 Azumaya 结论，以及 Milne I.5.1 的全部 $S$-整数条件；未加普通或非 CM 限制。逐项核对原 R1562 的二角色、SS 限制单射及非 $p$ 倍极阶证明，固定行列式消标量、split 迹消 $\epsilon_K$、母级九的 $T_2$ 连续恢复均保持原等级。有限窗口使用特别纤维中真实 Hecke 像的双向非退化配对、同级二/三去倍数及一次 $\theta$；未假定整好子代数约化仍饱和。此结果只把完整良算子条件收紧为原真线，不宣称两参数偏置已被排除。全文纸证，未运行数学程序。


## 后续：全部素数与更短原窗口

R1607 在同一全正块以真实逐邻居的超奇降权、全节点双向延拓及 Bernstein 奇部证明：对每个 $p\equiv11\bmod12,\ p>37$，第一节的真线结论成立，且只需奇良素 $\ell\le p-4$。因此本篇固定权变形证明留下的有限坏素不再限制这条结论。已证明完整三边母下降的子空间另有 $\ell\le3g-2$ 的级九窗口；该前提不能省。见 [R1607](R1607-original-all-prime-Hecke-short-window-and-unweighted-mother-primitive.md)。原指定偏置与 P2 的失配仍未证明。
