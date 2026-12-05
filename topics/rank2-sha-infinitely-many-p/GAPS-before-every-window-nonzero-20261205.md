# 剩余缺口与全局路线判断

Astra-rank2-Sha-e3e96b8a-20261205；2026-12-05（Asia/Taipei）。**主目标未完成。**

[至 R1133 的完整 GAPS](GAPS-before-R1134-20261205.md)原样保存全部旧公式、外部来源与其他会话结果。本页给出当前准确命题和本轮排除的错误充分条件；[open](open.md)及其归档保留每条旧输入。

## 1. 唯一完成门

对每条曲线令 $r(E)=\operatorname{rank}E(\mathbf Q)$，
$s_p(E)=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$，地方条件始终取实际 Kummer 像。通常 Kummer 正合列给
$$
s_p(E)-r(E)=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
所求为一个先于 $X$ 固定的有限非空曲线集合 $\mathcal E$，每条秩至少二，满足
$$
\forall X\quad \exists p>X\quad
\min_{E\in\mathcal E}\{s_p(E)-r(E)\}=0.
$$
有限鸽巢原理再固定其中一条曲线。原 $E_{137},E_{219}$ 已各自证明秩恰二。有限主部允许有任意大的有限阶；只需排除可除余秩，不能把“主部为零”加成必要条件。

## 2. 仍足够的跨素数命题

- **原权一标量。** R1089、R1102–R1104 的原同一标量 $a_p$ 在特征零非零，等价于该原曲线整个通常主部有限。须对任意 $X$ 找 $p>X$ 满足这一非零性。任何固定 $p$ 的重述、任意深可测性或增广层更细分类均不解决该量词。
- **完整二阶模符号类。** 原 $C_q\in H_1(X_0(32),\mathbf Z/n)$、$n=(q-1)/2$ 不变。邻题 [c9c9d1e4 R1](../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md) 现允许全部好奇研究素数：对任意有限 $S\supset S_0$，整个正密度级数 $q\equiv-1\pmod{4\prod_{r\in S,\ r\text{ odd}}r}$ 都可用；其中有一个 **整个** $C_q\ne0$ 即给 $S$ 外成功素数，已不必限制到旧 norm 筛。若某 $p^j$ 分量有阶 $p^e>1$，ordinary R37 和 [053b0974 R3](../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R3-supersingular-ground-fitting.md) 的 supersingular ground Fitting 给原两曲线之一 $v_p|\Sha|\le j-e$。这里 all-odd 输入依赖已登记私库 Mazur–Tate R49/R38 的整性证明，不把单独已发表 Kataoka §8 当作全部 CM 全局输入。新的充分条件也可取 [c9c9d1e4 R2](../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205/results/R2-fractional-order-moment-for-the-original-cycle.md) 的原 $h_q=\operatorname{ord}(C_q)$：平均 $\log h_q$ 无界，或某固定 $0<\alpha<1$ 的平均 $h_q^\alpha$ 无界。上述非零和下界均仍未证明。[93e06dda R3/R4](../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-93e06dda-20261205/results/R4-simultaneous-original-witnesses-at-different-study-primes.md) 已能在一个 $q$ 同时实现任意预指定有限多个成功 ordinary $p$；它给 $\omega(h_q)$ 无界的等价表述，却不使成功素集变无限。无界阶或一阶平均无界本身不足。
- **另一固定曲线的高权门。** 对 $E_*:y^2=x^3+39x$，旧 GAPS 已精确核对 Coates–Liang–Sujatha 的条件：无穷普通 $p$ 满足原归一化 $v_p(c_p^+)\le3$ 就足够。已有线性于 $p$ 的估值上界及 $p<30000$ 的有限核验均未证明它。不得把有限核验范围当无限性。

原 CM 函数、复合单位、增长支撑、中央系数、E389 和其它高权门仍按归档继续。上述三项是不同充分输入，不宣称当前文献已证明其中任何一项。

## 2A. 真正取得的无限素数输入及它的边界

R1135 已无条件证明：固定 $E_A:y^2=x^3+Ax$、非挠 $P\in E_A(\mathbf Q)$、$d\ge2$ 和有限排除集，对每个大 $\ell\equiv1\bmod4$ 都有普通 $p$ 满足 $\operatorname{ord}(P\bmod p)\in\{\ell,2\ell\}$ 及 $d\nmid v_p(\log_E P)$；相应 $p\le X$ 的个数具有下界 $(1/(4\widehat h(P))+o(1))\log X/\log\log X$。这是原固定点的真正横向信息，但尚不是 Sha 有限的无限素集。

rank-two 的实际 strict usual Selmer 有精确序列
$$
0\to(\mathbf Q_p/\mathbf Z_p)\oplus\mathbf Z/p^{e_p}
\to\operatorname{Sel}_{\mathrm{str},p^\infty}
\to\Sha(E/\mathbf Q)[p^\infty]\to0,
$$
其中 $e_p$ 是原点局部对数格指数。因此点深度只控制左端有限部分，右端余秩仍未知。原 R127/R131 的实际证书另要求完整的 p-unit Fermat 加权和非零；它不是该深度的奇偶。新结果缩小了局部点的横向缺口，尚未缩小唯一完成门。原固定点已接到真正 MST 高度的精确 quartic defect；[新笔记](notes/2026-12-05-fixed-point-depth-and-the-global-height-numerators.md) 明确留下三个 p-unit 分子的 Fermat 量及原解析首项，不能省掉。

## 2B. 原 CLS 第四位的分母与校准

对 $E:y^2=x^3+17$，令 $B_J=\sum_{j=0}^J\beta_j[z^j](g\log U)$，其中 $g$ 是原 CLS 权五挠点迹的有理原函数。每个固定 $n\equiv1\pmod6$、$n\ge7$ 的非中央值 $L_{\mathfrak f}(\bar\psi^n,n)$ 由绝对收敛的 Euler 乘积非零。在 $q\equiv1\pmod6$、两端分别为 $6J/(n+1)+O_n(1)$ 和 $6J/n+O_n(1)$ 的完整首块区间，它给 $v_q(B_J)=-n$。对不交素数区间求和得到 $\log\operatorname{den}(B_J)/J\to\infty$，无须任何 Sha 假设。因此该原标量的线性分母预算已经排除。完整混合行列式的余子式之间是否有足够抵消仍然开放。[R1136](results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md)

[原四位矩阵笔记](notes/2026-12-05-original-four-digit-matrices-and-the-calibration-barrier.md) 完整证明高接触多项式及 $\sum_{v=0}^3p^vA_v=(\xi_p-t_p)C\bmod p^4$。原坏 Sha 可用 $\xi_p$ 校准，但无条件改用 $\xi_p-t_p$ 也给相同整除。对总次数至多 s 的非零校准行列式，顺序 CRT 的 s+1 个候选逐位保非零，迫使其固定系数满足 $d\|F\|_1\ge P^{3s}/(s+1)^s$。因此任何对所有小 CRT 校准都成立的粗高度/非零论证无法给所需矛盾；必须利用原校准独有的算术约束，或直接估计保留原 g 的完整行列式。这一限制没有改变完成标准的存在量词。

## 2C. 原第四位的对偶单位与一个局部格

在固定秩二曲线 $E:y^2=x^3+17$ 上，R1138 给 étale $p^4$ 阶挠点的完整原和，R1140 将其降至 étale $p$ 阶点，R1142 在相反形式方向给同一第四位。若 $T$ 生成 $E[\pi]$、$\omega_p$ 为真实标量作用的 Teich 特征，则
$$
\mathcal M(p-1)\equiv(p-1)^2\mathcal M(-1)\pmod{p^4},\qquad
\mathcal M(-1)=\frac{b}{M\tau(\omega_p^{-1})}
\sum_{a\ne0}\omega_p(a)^{-1}\log_p U(aT).
$$
Gauss 和估值为 $1/(p-1)$。此完整投影对每个充分大好分裂 $p$ 非零，所需估值上界仍待证。[R1142 全文](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)。这些结论增加同一门的精确实现；无穷 $p$ 的存在性尚未缩成已证明子命题。

令 $L=K_{\mathfrak p}(T)$、$\mathcal U^{(2)}=1+\mathfrak m_L^2$，$e_\omega$ 为此特征的 $\mathbf Z_p$ 幂等元。驯扩张 $L/\mathbf Q_p$ 的次数为 $p-1$。将 $t(T)$ 投影给同估值 $1/(p-1)$ 的一致化元 $\lambda=e_\omega t(T)$，因为 $t([a]T)\equiv a t(T)\pmod{\mathfrak m_L^2}$。对数在 $\mathcal U^{(2)}$ 与 $\mathfrak m_L^2$ 间同构，故 $e_\omega\log\mathcal U^{(2)}=p\lambda\mathbf Z_p$。由 $\operatorname{ord}_O(U-1)=5$，$U(T)$ 属此群。原充分门于是精确等价于
$$
e_\omega U(T)\notin(e_\omega\mathcal U^{(2)})^{p^3}.
$$
须对每个有限排除集找一个新 $p$ 满足此式；现有非零仍容许对几乎所有 $p$ 落在右侧。R1141 的固定六阶无限阶相对单位，其全轨道范数为一，未控制上述分歧特征的局部格指数。[R1141](results/R1141-the-sixth-centre-is-a-nontorsion-relative-unit.md)。

[R1143](results/R1143-the-fixed-original-unit-generates-the-full-robert-eigenlattice.md) 用 CW 原 Robert 函数的直接微分恒等式，已证明 $e_\omega\overline C_0=\mathbf Z_p e_\omega U(T)$。因此原门也可写为整个局部/Robert 商的长度至多3；$V^1/V^2$ 的特征部分恰多一层，适用于异常 $p$。这允许换用任何实际 Robert 生成元来给同一上界，却没有把一个未知局部指数消去。[Weil 配对笔记](notes/2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) 已给其与 $T_p/p^2$ 模 $p^2$ 的完整显式单位比较。

Henrik Bachmann, *There are infinitely many non-Wolstenholme and non-Wieferich primes*（2026），§2–4，用整数、半整数调和端点差读取 $q_p(2)$，构造固定有理矩阵的坏素数秩降、独立 Vandermonde 检验与严格分母预算。新的 [固定域/区间同源迹笔记](notes/2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md) 已消去变动的特征域：逆角色核将完整短对数写成 $B_p\in K$，固定 $dD_NB_p$ 全局整，显式小单位校准保原四位；整个 $(m,2m)$ 由同一有理函数 $G_m$ 的真实无权 $E[\pi]$ 迹给出。R1144 的缓增高接触仍使每个复嵌入对数大小 $o(m\log m)$。当前尚未证明这个实际固定族的坏素数矩阵降秩、非零和正净预算。旧任意校准障碍不能自动套在此新核上；但单个 $p$ 的小代理同样不足。Bachmann 的来源没有直接给新原 $\Sha$ 素数。[作者全文](https://henrikbachmann.com/uploads/7/7/6/3/77634444/nonwolstenholmeprimes.pdf)。

## 3. 平面路线：必须有独立约束，cap 不是矛盾

R1131 在同一真实 $C_p^2$ 平面同时构造全部循环方向；R1132 证明整个 full trace Sha 有限并被 $p$ 杀。R1133 证明统一严格轮廓的整个原 WC 限制核被 $p$ 杀，因此旧 Div 的 $p$ 阶范数为零，关闭原路线。R1134 已真正构造严格长度 $(2,1,\ldots,1)$，各循环 trace 的 whole Sha 仍为零。它补上一个局部构造，但没有限制原可除余秩。

精确地，令 $D=\operatorname{Div}\Sha(E/I)[p^\infty]$，
$H=\ker(\operatorname{res}_{U/I}|D)$。由完整 trace 的有限性，
$$
\operatorname{Div}\Sha(E/U)[p^\infty]=\operatorname{res}_{U/I}D,
\qquad
\operatorname{cor}_{U/I}\bigl(\operatorname{Div}\Sha(E/U)[p]\bigr)=pH.
$$
第二式直接由 $\operatorname{cor}\operatorname{res}=p^2$ 和 $D$ 的可除性得出。因此实际可除 $p^2$-cap 给一个非零旧范数，但它仍与 $\operatorname{corank}D>0$ 相容。R1085 的范数消失需要同一限制核先被 $p$ 杀；R1133 需要其统一严格轮廓。两者都不能套用到 R1134 的例外输入上。

R1134 的 $uJ$ 与 $uJ^2$ 模型具有相同全部循环点格、共同 cyclic cap 线、相同循环范数及半线性反射，却分别有 $H^1=W/p^2$ 和 $H^1=k^3$。它们不是声称来自椭圆曲线的实现；它们排除仅由这些数据强迫满格的推断。即使另行证明实际满格及原 Div 成员资格，还需要同一 $U/I$ 的独立范数消失、另一忠实分量的余秩界，或其他能迫使 $D=0$ 的算术输入。

**当前不再以更多固定平面的 profile、cap 或有限障碍等价式作为主进度。** 继续此支必须说明哪条新命题独立约束原 $c=\operatorname{corank}D$，并证明其与现有正范数不能同时成立。

## 4. 文献范围与全局检查

- Gross–Zagier–Kolyvagin 的无条件一般有限性输入是解析秩至多一，不能用代数秩至多一替代。
- BT/BKO 已用于实际辅助忠实角色的解析秩一及完整有限群；原平凡角色的可除部分不因这些角色有限而消失。
- Castella–Sano 的算术首项比较在所引版本假定通常 Sha 有限，部分条款另有满像假设；不能把其前提作为本题结论。
- 完整 tame 首项比较若仍需 BSD 或广义 Perrin–Riou，不得用仅算术高度非退化跳过该前提。旧 GAPS 保存已核对定理编号与原文。
- 同一类的真实点像长轨、$\mu=0$、固定个数节点独立、任意深原读数和任意给定 $p$ 的 Chebotarev 矩阵自由，均未给跨素数的指定整体非零。

**本轮缺口是否变短：** R1132–R1134 解决并排除若干原来明确登记的局部问题，收缩了可行路线；完成标准中的跨素数存在命题仍没有新证明。邻题扩大了合法辅助素数族，但仍欠完整类的非零。专职全局代理继续检验该命题、邻题与最新主文献，防止对同一固定对象无限分情形而误报主目标进展。

## 原第一次积分的可用精确分母

[R1145](results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md) 已证明 $F=(M\int g\varpi)/(y/x^2)=\sum f_jz^j$ 的完整系数向量至 $L$ 的最小共同分母满足 $\log d_L=(36/35)L+o(L)$。这与 R1136 的 beta 加权标量不同；该明确常数可以用于实际有理近似与矩阵，但不自动控制 Abel 坐标下的整系数或完整余子式。当前须构造保原源的坏素数降秩，并同时支付所有非中央通道、CRT 校准和非零性；不能把同一角色的无条件消失重复计作坏 Sha 增益。

## 已完成的同窗输入，尚欠实际跨素数收益

[固定支撑与 de Rham 高度](notes/2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md) 已给同窗整 Riemann–Roch 核、真实四列 $p,\pi,\pi^2,\pi^3$ 及低系数的线性高度；“四列”不是任意所需矩阵已降秩。[无 CRT 参数式](notes/2026-12-05-crt-free-connected-angular-four-digits.md) 进一步移去整个校准 CRT，用同一个 $A([a]Z)$ 截断、$hB=-1/(1-z)$ 和参数特征投影精确保完整四位。每窗至多六个原共振，$v_pC_\ell=\ell$；较高共振的全部第四位校正已合并为已知调和数系数，没有额外独立坏 Sha 约束。当前应直接研究此真实固定族的矩阵与高度，不再把 CRT 成本当这个新输入仍有的障碍。

[两中心 beta 窗口](notes/2026-12-05-a-two-centre-rational-beta-window.md) 则把原真值写为 $2p c(P_m)\bmod p^4$，同一个有理 beta 矩适用于所有 split $p$。其正负号可人工强制，三位 CRT 的成本又恰等于整除收益，因此该构造自身尚无净正预算。两种输入的成本不能混用。

## 正权原导数与实际互反支撑

[R1146](results/R1146-the-original-branch-constant-vector-has-denominator-growth-71-over-35.md) 已算清原 $-P_m/(1-z)$ 常数向量的共同分母常数 $71/35$；这是真实线性常数，不能与别的展开或个别标量高度混用。[两中心笔记追加](notes/2026-12-05-a-two-centre-rational-beta-window.md) 又证明真正 $A/w$ 在所有第一普通层有非消去极点，系数共同分母超线性，固定第一芽的线性预算不成立。

[正权四块](notes/2026-12-05-positive-mellin-weights-and-four-tame-blocks.md) 给无需未知单位校准的 $v_\pi\kappa_p<4\iff v_\pi(12B_1+B_2)<5$。[两个全导数](notes/2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md) 进一步在同一原导子支撑给 $v_\pi\kappa_p<4\iff v_\pi(9C_2+4C_3)<5$，其中 $C_k=\operatorname{Tr}_\pi D^k(\widehat W^kg)$。只余 $\pi^3Z_3,\pi^4Z_4$ 两列；高极阶小于 $p$、全部误差和 rank-two 消元均已证明。现缺这些实际移动块的跨素数非零及共同高度，不能只凭每个 $p$ 的两列形式报完成。

[互反原模式](notes/2026-12-05-reciprocal-original-hecke-modes.md) 已在密度一 split 素数证明 $\gg\log p$ 个有序非中央 $d$ 满足 $F_{6d}F_{-6d}\ne0\bmod\pi$，完整同射线 Gram 及增长层高度已付。这提供真实非中央主元；原中央第四位仍可能高整除，必须另证保原中央的 Schur 余式及其净算术收益。

[真实整 Schur](notes/2026-12-05-an-integral-central-preserving-hecke-schur-complement.md) 已在密度一素数整消指定 $\gg\log p$ 个真实非中央主元，并保原中央四位；增广行列式同时证明残量范数仍为单位，尚须控制剩余全模式。[窗口 Abel 六节点](notes/2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md) 则在同窗一个 $H_m(s)ds=(A/w)\varpi$ 中以六个 $O(p)$ 下标完整恢复原判据，无跨素数 CRT。其形式坐标本身分母线性；后续已证明实际 shifted Hankel 非零，$H_m$ 的全局分母与坏 Sha 收益仍待；不可沿用原离散 $g$ 的 Hankel 估计到有对数分支的 $A/w$。

[两 Hermite 中心](notes/2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md) 已把两个全导数的完整剩余位写成固定 $O$ 核、固定无穷远超几何核、旧原导子 Frobenius 商和四个正权块；$\Psi_\pi$ 第一 lift 及单 $\pi$ Hermite 修正也已明确。原剩余式仍是带权旧单位商的整体，统一 $\delta_p(17)$ 在首位为零时消失，故没有转成单个基的非 Wieferich 门。

## 当前入口：四个原椭圆样本，不再携带中间积分核

[四原样本](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 以 $b_n=[w^{6n}]g$、$h=(p-1)/6$ 给 $I_3,I_4$ 的四项显式式，精确有 $v\kappa_p<4\iff v(I_3-5\pi I_4/3)<2$。直接 Mellin 差分、Wilson 和 rank-two 分情形已根核；这里只含原固定 meromorphic 源及固定 $K$ 中高度 $O(\log p)$ 的 scalar，没有旧指数系数、Hermite 除子、旧坐标 Frobenius 商或 Euler 积分。须在这些真实样本上证明同一个跨素数矩阵的降秩、非零和净预算；按 $p$ 取四项本身不完成。

[单二扭点中心](notes/2026-12-05-one-centre-for-the-complete-original-fourth-digit.md)、[严格 $p$-typical 坐标](notes/2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md)、[原点唯一系数核](notes/2026-12-05-the-original-fourth-digit-as-one-origin-coefficient-kernel.md) 的全部局部误差与 finite part 均已证明。它们给四样本门的实际几何实现；旧 ray/Frobenius 商已消，不再作为此输入的缺口。首层抵消必须用正向 distinguished quotient；无限负 Laurent 尾在临界圆换序会误丢原数据。

[旧规范首位分母](notes/2026-12-05-canonical-three-angular-coefficients-have-superlinear-denominators.md) 只排除旧 $W$ 代表的统一线性高度，不自动下界新门。[共同窗芽](notes/2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md) 的真实 shifted Hankel 现已由单一实对数分支证明非零，但归一绝对值下界 $e^{-O(r^2)}$ 排除给它套离散 $-3r^2\log r$。原 [Robert 局部轨道](notes/2026-12-05-a-growing-first-layer-rank-of-the-original-robert-orbit.md) 有 $\gg\sqrt p$ 维真实模 $p$ 方向，未控制指定中央角色。以上已付结果不能重复计作坏 Sha 的额外约束。

## 整个通常群的更强条件与纯四倍子序列

[四样本笔记的独立追加](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 已由 CLS Th2.5、Prop2.6、(31)–(33),(37) 与原精确秩/parity 证明：真 $\Sha[p^\infty]$ 无限迫实际 Mellin 分支至少四阶零，同时有 $v_p(b_{lh})\ge5-l$，$1\le l\le4$。故无穷 split $p=6h+1$ 有 $v_p(b_{4h})<1$ 足够。仅 $v_p\kappa_p\ge4$ 不给此同时条件，不能混淆。根已直接核原 CLS 文本和 R1140 的实际分支比较。

[纯四倍 Hankel](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 已证 $B_4=\sum b_{4n}Z^n$ 有无穷真正简单极；每个固定 shift 的主 Hankel 有任意大非零阶，无须先证明有界缺口。实际离散谱给 $\log|\det|\le-12s^2\log s+O(s^2)$。仍须在这些同一非零 minors 上建立坏素数整除净收益，不能只凭每个 $p$ 的单系数条件赋予整张矩阵秩降。

[合并四源分母](notes/2026-12-05-factorial-denominators-of-the-combined-four-mode-source.md) 对固定 $\gamma_n=3[w^{6n}]z$、$P=6n+1$、$d_n=\sum C_l(P)P^{l-1}\gamma_n^{4-l}b_{ln}$ 证明共同分母下界 $(12-o(1))J\log J$。真实普通进位使第四项唯一存活；这排除该代表的 weight-one 预算，未下界指定行列式的余子式抵消。全 Sha 假设并未参与此分母下界。真 rank-four 的同 $j=0$ 源亦满足上述普遍 Mellin 条件，最终矛盾必须使用实际 E17 源或新的固定有限族约束。

## 五类固定行的双侧整差分

[新共同矩阵](notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) 以固定 $f_j(n)=(24n)_{\underline{4-j}}b_{4n}$、$j=0,\ldots,4$（负指标零）为五类行。在 $p\equiv1\bmod24$，相差 $H=(p-1)/24$ 的五行经固定于列的显式 scalar 组合，整个 $-e+4\le24r<p$ 窗口同属 $p^4$；真全 Sha 坏只在原中央另给 $p^5$。完整正负两侧 proof 已根核，未使用调和数依下标的伪 row operation。下一步必须把这一中央额外位接到同一非零 minor；对角位置零本身不降秩。

[raw 原导数矩阵](notes/2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md) 的 arch 上界和 split/inert 已证整除均明确，$6s^2\log s$ 的领先量恰相配。实际规范化 Gram 分解成各 tame 残余类的 conditional blocks；原中央只约束块的总和，且第一层在密度一素数满秩。须继续次级预算或真正保中央端点的行列消去，不能把总矩抵消当各块奇异。

[有限 Hermite 边界](notes/2026-12-05-the-finite-hermite-boundary-in-the-two-honda-modes.md) 已独立恢复同一四样本门，正向 quotient 的全部头尾修正已付。四样本原文也新增固定有理 $d_n$ 的精确阈值 $v_pd_h<4\iff v_p\kappa_p<4$，其实际共同分母的 quartic 成本仍按已证 $12$ 下界支付。

## 固定二曲线与共同加边矩阵的新输入

[线性列窗口](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 已完整证明原五导数行的 $5m$ 行在前 $10dm+1$ 列满秩；$E\times\mathbf P^1$ 的真实接触估计给特征零非零，不自动适合每个 $p$ 的短窗口。[共同 prefix](notes/2026-12-05-integral-full-minors-for-a-common-five-row-window.md) 给同一固定行列集的全行方形子式在整个素数窗口同时整，并读四个负粗中心的条件收益。[固定校准及最小加边](notes/2026-12-05-a-fixed-one-sided-calibration-and-the-minimal-central-border.md) 用 $w^4D^4t^{24}$ 和 $(2s-1)$ 阶实际边框，完整模 $p$ 行列式只读原中央值。当前须统一其按 $p$ 的对齐、不同列权与高度；原允许全列矩阵有固定三角单位子式，故不能要求所有最大子式额外整除。

[真正固定二曲线](notes/2026-12-05-a-rank-two-quadratic-pair-with-complementary-primitive-poles.md) 为 $y^2=x^3+1680$ 与 $y^2=x^3+210000$，均秩二，实际CM导子同为 $(315)$。原数据、留数下降、无imprimitive残留和同一未分歧整环的 Mellin 同步均根核；所有split $K$ 的两whole群同时坏，都迫两个共轭半极包四阶零，不损失到需5分裂的素数子集。两嵌入的估值最小保持原双行，5惰时各半包单独等距。相对于同导子全包，节点半密度精确节省 $12\log2\,s(s-1)+O(s^{3/2})$，尚未给正的全部预算。

同文的实际有理双行 $d_{a,k}(n)$ 在真同坏时有 $v_p d_{a,k}(h)\ge11-a-k$，无条件基线 $7-a-k$；共同周期的四阶首项共线产生额外一位。加/减包最近极分别在Norm1、Norm13，每个大 $n$ 的 $d_{1,3}(n),d_{2,3}(n)$ 至少一个非零，有全谱两侧界。继续把这两原行与指定共同minor接合，不能将移动 $n=h$ 的非零本身当已证明无穷成功。


## 新固定窗与秩零薄源的准确剩余成本

[同一非零边框](notes/2026-12-05-one-common-nonzero-border-for-a-window-of-actual-bad-primes.md) 已把所有 tagged 真坏素数的一位放进同一个非零有理 determinant；因此“没有共同非零数”不再是此构造的缺口。但标签成本 $10(s-1)\log n_0+O(s)$ 明确存在，尚无净预算。

[秩零分母](notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) 的 exact Euler 比保原 $\kappa$ 阈值及所有 $lh$ 的四位，principal 分母在非异常普通素数确为单位；其薄节点额外节省 $6s^2\log\log s$。缺口是**其它 tame 分支 rank0 导数分子造成的真实 denominator**。逐项商、additive有理函数比、multiplicative测度逆不能混淆；必须在上述同一非零 Hankel 或实际两源块矩阵上付整格与高度。粗略逐项清分母可能远超现有 arch 收益，尚未建立可用上界。


## 任意固定行组及projective接口的剩余问题

[固定五次tag的任意r](notes/2026-12-05-arbitrary-fixed-packets-with-a-fifth-power-tag.md) 已给所有普通窗的同一非零minor、普适2r和whole坏4r；[明确顶端minor](notes/2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md) 的非零与单factorial列成本也已证明。剩余是实际factorial/低band边界与arch预算，而非再找抽象nonzero completion。任意completion可能自动含更多普适整除，r增长的常数不能省略。

[两原块projective矩阵](notes/2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md) 不再逐项除rank0导数分子。其明确谱minor、连续非零平移和薄Vandermonde均成立；但列标的CM分母、双alternant同一归一及真中央条件的矩阵位置仍须付。[大量单位分支](notes/2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md) 和精确两处Gauss估值是新的实际整格输入，不自动控制未访问分支、大分子素数或全Lambda零数。


[同窗双有理原门](notes/2026-12-05-two-fixed-rational-coefficients-for-the-entire-original-test.md) 已排除“仍需按p选择、非异常rank0分母、Fermat quotient非零、泛functional或特征零非零”这些局部缺口。实际 $K_0\ne0$、$K_0+pK_1$ 精确保全部原四位。剩余是原源及两个较低band的真实高度：现有上界 $O(M\log M)$，条件整除只给 $O(M)$；单靠calibrator自身的 $p^{-2}$ 极不能再次净计两位收益。


[密度一实际unit角色](notes/2026-12-05-unit-tame-branches-on-a-density-one-set-of-split-primes.md) 和 [第二rank0扭](notes/2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md) 是已付的新输入：前者给真实3/4单位角及两source半数共同单位，后者给原central阈值不变的有理 $B_n$、19/31 mod60薄谱和 $-9s^2\log\log s$。它们尚未支付moving字典的所有finite places、双factorial或原坏条件的同一matrix额外rank drop。B的正平方根虽每项二次，虚Artin系数为半整数，不自动降为一份椭圆导数阶；逐项改变方域的共轭也须算。

双固定有理门的精确共同分母现为 $\log\mathscr D_n\le3n\log n+O(n)$，由ordinary/inert两高度及完整辅助位移相加证明。它消除了粗factorial常数，但留下对数差，不能把calibrator的普适极再次计为坏素数的收益。
