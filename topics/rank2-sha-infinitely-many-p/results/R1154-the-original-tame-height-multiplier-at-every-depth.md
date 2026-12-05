# R1154 — 原完整二次项在所有普通素数幂上的固定几何驯高度公式

**已证明，中间结果。** 对每条原曲线 $E=E_{137},E_{219}$ 和每个充分大的普通 $p$，存在唯一 $\Lambda_{p,E}\in\mathbf Z_p$，在任意深度及任意个良好惰性 tame 辅助素数上，将同一固定有理点对的 Mazur–Tate 高度行列式乘为原完整二次项。若通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限，则
$$ v_p(\Lambda_{p,E})=v_p\bigl(\#\Sha(E/\mathbf Q)[p^\infty]\bigr); $$
若该群无限，则 $\Lambda_{p,E}=0$。这里还未证明这些局部比例常数出自一个非零有理常数，亦未证明无穷多个非零。

## 1. 取值、群环与断言

这里 $E_d:y^2=x^3-d^2x$，$d=137,219$；这两条原曲线在 $\mathbf Q$ 上均为秩二。分别取 $E(\mathbf Q)$ 自由商的一组固定独立有理点 $P_1,P_2$。先乘旧坏处分支群指数的公倍数，使二点在各处均属恒等分支。排除 $2,3$、坏约化素数、所得格的饱和指数的素因子、旧分支群阶以及下引整周期比较的有限例外。下文的「充分大的普通 $p$」指上述固定有限集外的充分大 $p\equiv1\bmod4$。非异常性亦自动成立：有理二挠点使 $a_p$ 为偶数，Hasse 界使 $a_p\equiv1\bmod p$ 在充分大 $p$ 不可能。以下 $d$ 重新表示系数深度 $p^j$。令 $j\ge1$、$d=p^j$、$A_j=\mathbf Z/d$。$Q$ 是非空有限素数集，每个 $q\in Q$ 都良好、$q\equiv3\bmod4$、$q\equiv1\bmod d$。取各唯一的 $d$ 次实子域 $F_q\subset\mathbf Q(\mu_q)$、$F=\prod_{q\in Q} F_q$（域合成）、$G=\prod_{q\in Q}C_d$、$R=A_j[G]$，$I=\ker\epsilon$。各生成元 $g_q$ 对偶于选定的循环指标，$T_q=g_q-1$；$H_{q,j}$ 表示该指标评价两固定点时的几何 $2\times2$ 高度矩阵。$H_{q,j}$ 是[固定双扩张点 R4，§1](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R4-real-simultaneous-tame-regulators.md)全 tame 矩阵向 $A_j$ 的投影。具体地，对固定点对的 Poincaré 双扩张取有理提升，依 R4 §1 乘有理数消去所有有限处的不分歧 Néron 赋值。四个所得整化提升固定，与 $p,j,q$ 无关。在 $q$ 处乘第二个点以 $q+1$ 后局部约化为零，且 $q+1$ 与 $(q-1)/2$ 互素，故可除回。该定义保留同一局部 reciprocity 符号，反向变号对行列式无影响。

$\Theta_{E,Q}$ 为共同平方自由导子 $m=\prod_{q\in Q}q$ 的原 Néron 周期 Mazur–Tate 元素在 $R$ 的投影。在 $R/I^3$ 中，其零、一次项都为零，记二次项为 $\Theta_{E,Q}^{(2)}$。断言是
$$
 (-2)^{1-|Q|}\Theta_{E,Q}^{(2)}
 =\Lambda_{p,E}\det\!\left(\sum_{q\in Q}T_q H_{q,j}\right)
                       \quad\text{in } I^2/I^3.                    \tag{1}
$$
这里是**同一** $j$ 的任意多轴。因 $p>3$，$(1+T_q)^d-1$ 的一次、二次系数在 $A_j$ 消失，故所用平方和混合二次单项式在 $A_j$ 上自由。下面不预设辅助域原通常主群有限。

## 2. 实际通常 Selmer 群的一个有限群环方阵

取 Bertolini–Darmon 在 *Derived p-adic heights*, Amer. J. Math. 117 (1995)，§1.2 明确用于一般有限阿贝尔 $p$ 扩张的 admissible 辅助集 $\Sigma$。在本构造中 $\Sigma$ 仅用于给实际 Selmer 群作呈示，不是 $Q$。$\Sigma$ 中素数在 $F$ 和 $E[d]$ 除点域分裂，且定位在 $\operatorname{Sel}_{d}(E/\mathbf Q)$ 上单射。核对原文 Def. 1.5、Prop. 1.6、Lemma 1.7、Prop. 1.8 及 §2.2 的第一配对。[作者原文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/13.Derived-p-adic/paper.pdf)。

先核对 Bertolini–Darmon §1.1 的局部与剩余条件。在 $K=\mathbf Q(i)$ 的两个 $p$ 上方，普通 split-CM 的两条 $d$ 挠点坐标在第一惯性群上分别为满 cyclotomic 和平凡，在共轭惯性群交换。这里 $K_v=\mathbf Q_p$，étale 商不分歧，行列式是 cyclotomic，故像含满分裂 Cartan 及标量 $-1$。各辅助素数 $q$ 在 $E[d]$ 除点域未分歧，而 $F$ 被它们的惯性因子生成，故 $F\cap\mathbf Q(E[d])=\mathbf Q$，$E(F)[p]=0$。标量 $(-1,1)$ 是 $\operatorname{Gal}(F(E[d])/\mathbf Q)$ 的中心元；它在 $H^1$ 上既作恒等又通过系数作 $-1$，故该群对 $E[d]$ 的 $H^1$ 消失。任一非零底域 Selmer 类因而在 $G_{F(E[d])}$ 上是非零同态；取其非零处的 Frobenius 共轭类，Chebotarev 给一个在两域完全分裂的良好素数检测它。底域 Selmer 群有限，有限个这样的素数即可使定位单射。

在分歧 $q$ 处，$\#E(\mathbf F_q)=q+1$ 与 $p$ 互素，形式核 pro-$q$，故底层点群 $p$ 可除。旧坏处也有一个有限指数的 pro-剩余特征的开子群，在充分大 $p$ 的底层无 $p$ 挠点及 $p$ 商。两种情形在各中间局部域仍无 $p$ 挠点：若一个 Galois $p$ 扩张产生非零 $E[p]$，其固定子空间必非零；点群的开 pro-剩余特征子群于是仍给 $p$ 可除性。范数包含扩张次数乘底层群，因而满射。在良好未分歧处，有限域点范数满射：对 Frobenius $\mathrm{Fr}$、剩余扩次数 $f$ 及基域点 $P$，在代数闭包取 $Q$ 使 $(1+\mathrm{Fr}+\cdots+\mathrm{Fr}^{f-1})Q=P$，这个非零同源满射且 $(\mathrm{Fr}^f-1)Q=0$。形式核在剩余特征异于 $p$ 时容许除以 $p$，在 $p$ 处不分歧扩张上各形式群商的范数为有限域迹，逐层提升及完备性给满射。实处全分裂。以上也适用于中间域之间。由此原文的通常 Selmer 群下降、Cassels 对偶及第一高度构造均使用实际点条件。

令 $m_0=2|\Sigma|$，设
$$
 X=\bigoplus_{v\in\Sigma} E(F_v)/d,\qquad
 Y=\operatorname{Sel}_{d}^{\Sigma}(E/F),\qquad
 Z=\bigoplus_{v\in\Sigma} H^1(F_v,E)[d].
$$
$Y$ 在 $\Sigma$ 处放宽，在外面是通常 Kummer 条件。上述原文 Prop. 1.6 给 $R$-正合列
$$
 0\longrightarrow \operatorname{Sel}_{d}(E/F)\longrightarrow Y
 \xrightarrow{\phi} Z\longrightarrow\operatorname{Sel}_{d}(E/F)^\vee
 \longrightarrow0.                                                 \tag{2}
$$
$X,Z,Y$ 都是秩 $m_0$ 的自由 $R$ 模，$\Sigma$ 上的局部 Tate 配对把 $Z$ 辨为 $X$ 的对偶，带标准反对合。为说明多轴处的自由性，$X,Z$ 的自由性直接来自完全分裂及本地 Tate 对偶。(2) 给 $|Y|=|Z|$；$Y[p]^G$ 经限制是 $\operatorname{Sel}_{p}^{\Sigma}(E/\mathbf Q)$：无全局 $p$ 挠点保证系数之间的注入，通常点条件对该注入拉回，局部范数给原文 Lemma 1.4 的下降（多轴时可沿循环次序下降）。$\Sigma$ 对 $p$ 也 admissible，故 (2) 在底域、系数 $p$ 给此空间维数 $m_0$。有限局部环 $R$ 自内射：$R$ 经群单位元的系数配对同构于 $\operatorname{Hom}_{\mathbf Z}(R,\tfrac1d\mathbf Z/\mathbf Z)$，亦即 $\operatorname{Hom}_{\mathbf Z}(R,\mathbf Q/\mathbf Z)$，后者为内射 $R$ 模。其 socle 为 $k\,p^{j-1}\sum_{g\in G}g$，$k=\mathbf F_p$；$Y$ 的 socle 是 $Y[p]^G$。将其嵌进 $R^{m_0}$ 的 socle，并由内射性延拓到 $Y$，延拓的核若非零必含非零 socle，与嵌入矛盾。两边同阶，得到 $Y$ 自由。这也给出 Prop. 1.8 在本乘积的直接检查。

对 $R$ 自由的 $X,Y$，范数从 coinvariants 到 invariants 是同构；用局部和全局限制下降识别 invariants，故两者的增广特化经 corestriction 分别等于底域的 $X_0,Y_0$。局部群环值配对记作 $[x,y]_R=\sum_{g\in G}[x,gy]_F g$（$y$ 先局部化）；由 restriction/corestriction 伴随性
$$
                   \epsilon[x,y]_R=[\mathrm{cor}\,x,\mathrm{cor}\,y]_{\mathbf Q}.
                                                                    \tag{3}
$$
选择 $X,Y$ 基后，$D=([x_i,y_j]_R)$ 给 (2) 的方阵至多差转置及群反对合 $*$。转置不改行列式，$*$ 在 $I/I^2$ 为负号，在 $I^2/I^3$ 为正号。由于 $E(F)[p]=0$，$\operatorname{Sel}_d(E/F)$ 自然是 $\operatorname{Sel}_{p^\infty}(E/F)[d]$，所以 $D$ 呈示真正的辅助域通常主群对偶模 $d$ 的 Fitting 理想，按上述对合约定理解。

## 3. 底域有限因子与几何二次项

先假设底域通常 $\Sha[p^\infty]$ 有限，记 $A=v_p(\#\Sha[p^\infty])$，$j>A$。$X_0,Y_0$ 同为 $A_j$ 自由格，嵌在 $\Sigma$ 的同一残余局部上同调中，交集是 $\operatorname{Sel}_d(E/\mathbf Q)$。两固定点的 Kummer 像生成交集内的自由秩二子模；在 $X_0,Y_0$ 中皆可补为自由基。确实一个自由 $A_j^2$ 子模的两基在环境自由模中模 $p$ 仍独立，否则将非平凡的模 $p$ 关系乘以 $p^{j-1}$ 即违背原注入。按前两基分别为两固定点选底域两套基，再经 corestriction 取 $X,Y$ 的提升基（Nakayama）。写 $D_0=\epsilon D$。由 (3) 及底域两个各向同性子群，前两行、前两列都严格为零。剩余方块记为 $K_0$。

底域 (2) 表明其核阶是 $d^2p^A$：通常 Kummer 列的点子群阶为 $d^2$，商群是 $\Sha[d]$，因 $j>A$ 其阶为 $p^A$。于是 $\#\ker K_0=p^A$。在 $A_j$ 上作 Smith 分解：若某个 Smith 元为零，其核已至少 $p^j>p^A$。各非零 Smith 元的赋值之和遂恰好为 $A$，得
$$                             \det K_0=p^A u,\quad u\in A_j^\times.     \tag{4}
$$

由 Bertolini–Darmon §2.2 的实际第一配对公式，$[x_i,y_k]_R\bmod I^2$ 对 $i,k\le2$ 等于两原有理点的群值 Mazur–Tate 高度。可逐轴核对，无需假设多轴域在一个 $\mathbf Z_p$ 塔内：将 $R$ 投到第 $q$ 轴，群环配对恰为将 $x_i,y_k$ 各 corestrict 到 $F_q$ 后的群环配对，这是 (3) 对商域的同一局部伴随计算。两提升仍 corestrict 到给定原点，故 Thm. 2.8 的有限循环层比较给 $T_q(H_{q,j})_{ik}$。各轴读数合在一起唯一决定 $I/I^2=\bigoplus_q A_j T_q$ 中的元素。此处两点与高度规范固定，并非只比较根基或估值。

将行列式按前两行、列展开。四个左上元在 $I$，而右上、左下也因其零增广而在 $I$。使用至少一个交叉块的置换项至少含三个 $I$ 因子：若有 $h\ge1$ 个右上元，就也有 $h$ 个左下元，两行中另有 $2-h$ 个左上元。故模 $I^3$ 有
$$
         \det D=\det K_0\cdot \det\left(\sum_{q\in Q}T_qH_{q,j}\right). \tag{5}
$$
这里单轴或多轴均保留全深 $p^j$。

## 4. 原解析包含、跨导子校准与深度极限

[平方自由导子 R2](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R2-original-squarefree-fitting.md) 的 finite integral theorem 在向底域商投影以前将普通解析生成元 $J_m$ 放入辅助域 imprimitive 对偶的 Fitting 理想。惰性辅助处 $a_q=0$，且 $\#E(\mathbf F_{q^2})=(q+1)^2$ 与 $p$ 互素，在 $p$ 次幂扩张后其全部局部上同调仍零。固定坏处同样无局部上同调。在 $p$ 上方扩张未分歧，CM 非异常 formal/étale 条件给通常群；相应常数、Euler 单位及二次下降详见[原最优系数 R3，§1](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md)。这些逐处检查适用于任意平方自由 $m$。因而模 $d$ 后 $J_m\in(\det D)$，暂在忠实平坦的完备最大未分歧整数扩环 $W$ 上计算。具体比较使用[原周期与单轴插值 R37，§§2–3](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md)：在 $L=KF$、$S=\{\mathfrak p,\ v\mid m,\text{旧坏处}\}$、$\Sigma_K=S\cup\{\bar{\mathfrak p}\}$ 上，非异常的 prime-to-$p$ 剩余特征在 $\bar{\mathfrak p}$ 处消去 shifted factor；除以原文的固定周期单位 $c_{p,E}$ 与群环单位 $(1-\alpha^{-1}[p])(1-\alpha^{-1}[p]^{-1})$ 得 $J_m$。上方不分歧 $p$ 次幂剩余扩张中 $\alpha^{p^b}\not\equiv1\bmod p$，约化点群无 $p$ 部分。在 $\mathfrak p$，共轭 CM 作用在形式群上可逆，故经局部 Tate 对偶，$\mathfrak p$-primary 通常 Kummer 条件为全；在 $\bar{\mathfrak p}$ 则为零。这恰为该 imprimitive 群所用的 $p$-局部条件。远离 $p$，放松的各处有 $E(L_w)[p]=0$，其 Tate 对偶及 Euler 特征给 $H^1(L_w,E[p])=0$，再 dévissage 给可除系数所需消失。在其他 $v\nmid p$ 的可除系数通常 Kummer 像为零。次数二的限制和迹保通常条件，共轭交换两 CM 分量，故 imprimitive 的 $\mathfrak p$-主群正是 $F$ 上通常 $p$-主群的这一个 CM 描述。这证明所用包含发生在辅助域，先于底域商。

R2 的积分插值写 $J_m=G_m^{-1}\Theta_{E,Q}$ 加上各含至少一个 $N_q=\sum_{h\in C_d}h$ 的项；余因子均积分，因为 $d\mid q-1$。$G_m$ 为单位。在 $R/I^3$ 中 $N_q$ 的各系数分别为 $d,\binom d2,\binom d3$，均被 $d$ 整除，故消失。由 (4)、(5) 即得对某个 $u_{Q,j}\in A_j$
$$
       \Theta_{E,Q}^{(2)}
       =p^A u_{Q,j}\det\left(\sum_{q\in Q}T_qH_{q,j}\right).      \tag{6}
$$
忠实平坦性使主理想包含降回 $R/I^3$，而二次齐次量乘任一环元只取其增广。源论文所用有限 Fitting 定理为 [Kataoka，Tokyo J. Math. 45 (2022)，Thm. 1.4](https://arxiv.org/pdf/2008.02967)。

为保证 (6) 的倍数是全导子共用的单位，取 R3 定理的实际最优单轴 $r$。必要时先取深度 $j'>\max(j,A_{137},A_{219})$，再投到 $d$ 次商；原二次权和的投影保留模 $p^j$ 系数，故在 $j>A$ 时 $v_p(b_E(r))=A$。由 (6)，$\det H_{r,j}$ 是单位，且 $u_{\{r\},j}$ 是单位。记 $\Lambda_j=b_E(r)/\det H_{r,j}\in A_j$。对含 $r$ 的任意 $Q$，将 (6) 投到 $r$，完整的 Hecke 范数在二次部每删一轴乘 $a_q(E)-2=-2$。除以单位 $\det H_{r,j}$，可知该式的**含 $p^A$ 的整个倍数**是 $(-2)^{|Q|-1}\Lambda_j$。对不含 $r$ 的 $Q$，先在 $Q\cup\{r\}$ 上应用再投到 $Q$。这证明 $\Lambda_j$ 独立于校准轴并给 (1) 的固定深度式。

若 $j_2>j_1>A$，选 $j_2$ 的最优校准轴，并选相容生成元。在该轴把原模符号和几何高度同时向 $j_1$ 投影，其几何行列式仍为单位，故 $\Lambda_{j_2}\equiv\Lambda_{j_1}\bmod p^{j_1}$。若 $1\le j\le A$，R2 的底域 Fitting 包含 $\Theta\in I^2\prod_a(I,p^a)$（$a$ 遍历有限初等因子，和为 $A$）说明其二次部为零，取 $\Lambda_j=0$。所有深度遂给同一 $\Lambda_{p,E}\in\mathbf Z_p$，其赋值恰为 $A$。

若通常主群无限，通常 Selmer 余秩 $s>2$，相同底域 Fitting 或原全模弱消失给所有二次部为零，置 $\Lambda_{p,E}=0$ 即得 (1)。唯一性也在此情形成立：每个 $j$ 可在 $q\equiv1\bmod p^j$ 及 $q\equiv3\bmod4$ 的相容阿贝尔条件内，用真实 tame regulator R4 的几何 Frobenius 密度取 $\det H_{q,1}$ 为单位，故 $\det H_{q,j}$ 为单位。若某个 $\mathbf Z_p$ 标量使所有这些全深行列式都消失，它必为零。

## 5. 完整普通部分的整除与留下的问题

对良好惰性 $q$ 置 $n_q=(q-1)/2$，在 $(\mathbf Z/q)^\times/\{\pm1\}$ 选择循环指标。记 $b_E(q)$ 为原 Néron 周期单轴 $\Theta_{E,q}$ 在该指标的原二次读数（即用 $\binom{\mathrm{ind}_q(a)}2$ 加权）；$R_E(q)$ 为同指标在 §1 固定点对的全模驯高度上所得行列式。因 $n_q$ 奇，更换对每个指标值的整提升不改二次读数模 $n_q$。固定周期分母可先统一清去。对任一容许 $p^j\Vert n_q=(q-1)/2$，单轴 (1) 给 $b_E(q)=\Lambda_{p,E}R_E(q)\bmod p^j$。对任意两个良好惰性素数 $q,r$、固定例外集 $S_E$ 外，有
$$
 \prod_{\substack{p\mid\gcd(n_q,n_r)\\p\equiv1\ (4),\,p\notin S_E}}
        p^{\min(v_p(n_q),v_p(n_r))}
       \quad\Bigm|\quad b_E(q)R_E(r)-b_E(r)R_E(q).                 \tag{7}
$$
按固定周期需要时先清同一固定分母。回到共同导子绝对模符号时，按[原全模读数 R1，(5.1)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md)消去原固定倍数及 $\eta_i(q)$，即满足同一比较。此处保留了所有普通素数幂，不只保留根基。特别地，每个普通 $p$ 的原模符号相对于来自同一对固定有理点的几何量，只有一个局部比例；其零和赋值都由通常群辨明。各 $p$ 的几何点相同不迫使 $\Lambda_{p,E}$ 相同；尚需一个跨研究素数的算术论证，才能从这些真正全深等式得到主命题。
