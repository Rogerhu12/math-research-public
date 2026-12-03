# R1832 原 tame Cartan 首退的射影单位指定系数与实际 Stark 排除准则

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。取非 CM 曲线 $E/\mathbf Q$，$p>37$，原 $\bar\rho_{E,p}$ 的像落在非裂 Cartan 正规化子且满足下一句的全局指数条件。允许 [R1750 (1750.19–23)](R1750-original-finite-Honda-Baer-variation-and-depth-one-Cartan-kernel.md) 自证局部结构中所列的全局指数 $\iota_g=1,3$；Furio–Lombardo 主问题的充分大素数取实际全像。记 $K$ 为正规化子商二次域，$M$ 为同一曲线的**第一层射影**除法域，$\Gamma=\operatorname{Gal}(M/K)$ 循环、阶 $(p+1)/\iota_g$。如 [R1724 §§1–2](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)，在同一最优整基中记最高 Cartan 正规化子层为 $n$、首个非零反 Cartan 类为 $c\in H^1(\mathbf Q,W)$；$W=\mathbf F_{p^2}$ 上 $\Gamma$ 的作用为 $\theta=\lambda^{1-p}$，反射作 $p$ 次幂。单看 $\Gamma$，其 $\mathbf F_p$ 不可约型记 $\chi$，扩标量后为 $\theta,\theta^{-1}$。$\theta$ 忠实，阶 $>2$。以下 $e_\chi\in\mathbf F_p[\Gamma]$ 是这两项之和的幂等元。

设 $t_q=v_p(-v_q(j(E)))$（$q\ne p,\ v_qj<0$），并假定每个 $t_q>n$。这包含全部整 $j$。局部 $\mathbf Q_p$ 的最高正规化子层记 $\nu$，有 $\nu\ge n$。$p$ 在 $K$ 惰性，$K_p=\mathbf Q_{p^2}$。设 $\iota=\iota_{\rm loc}$ 为原地方正规化子指数。置
$$
 N=p+1,\quad Q=p^2,\quad e_B=Q-1,\quad h=N/\iota .
$$
每个 $w\mid p$ 的 $M_w/K_p$ 全驯分歧、度 $h$，$w$ 的总数是 $\iota/\iota_g$。证明见 §1。在有限 tame 缺陷 $d=3,4,6$ 记
$$
 \delta=\begin{cases}
  \tfrac12,&d=4,\\
  v_p(j)/3-\lfloor v_p(j)/3\rfloor,&d=3,6
 \end{cases}
\quad\in\{\tfrac13,\tfrac12,\tfrac23\},\qquad
 k_B=e_B(1-\delta)-p+1,\quad k={k_B\over(p-1)\iota}.
 \tag{1}
$$

**结论。** 若 $\nu>n$，原第一层 $M$ 的普通类群有指定的 $W$ 满商；无需在更高射影域的类群上取带 $p$ 次数的范数。若 $\nu=n<\infty$，原首退在 $M$ 上只在 $p$ 上方的素位分歧，在每一处都有群 $W$、唯一上跳 $k$。这支 [R1750 (1750.23)](R1750-original-finite-Honda-Baer-variation-and-depth-one-Cartan-kernel.md) 的全未分歧且 $p$ 全分裂最大分点塔商指数是零。以下给它另外的一条真实必要条件。

在 $\nu=n<\infty$ 这支，取任一真单位 $u\in\mathcal O_M^\times$，选整数系数的 $e_\chi$ 提升 $\widehat e_\chi$，在乘法群中置 $V=(u^{\widehat e_\chi})^{p^2-1}$。选取 §2 的 Honda 标尺 $z^{e_B}=p$，并对所有 $w\mid p$ 共轭运输。以未分歧常数的 Teichmüller 代表为系数，在 $w$ 的共同驯扩域中逐次展开 $V$ 至 $z^{k_B+1}$。则对每个这样的 $u$ 及每个 $w$ 都有
$$
              \boxed{\ [z^{k_B}](V-1)=0.\ }                         \tag{2}
$$
若 $\delta=1/2$ 或 $2/3$，更有 $V\equiv1\bmod\mathfrak P_w^{k+1}$。若 $\delta=1/3$，唯一可能的更低正槽为
$$
 s_B=e_B-k_B=(p-1)(N/3+1);
$$
式 (2) 不要求该槽的系数为零。单位可取 R1827 按实际 $K,M,\mathfrak f$ 给出的单一 Stark 单位；本结论对全部真单位成立。没有证明该指定系数在一切变化 $K$ 上非零。

## 1. 真实第一层与实际局部零截面的对齐

[R1743 §§2–7](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md) 给原 $E/\mathbf Q_p$ 的 tame 整 Honda 基及过滤参数 $\beta$。零截面 $\beta=0$ 给同一特殊纤维、同一驯下降的真局部 CM 提升 $E_0/\mathbf Q_p$。其 Tate 格有整非裂 Cartan $C'$。在 $d\in\{3,4,6\}$，$\beta\in p^\nu R_d$，有限 Honda 基的恒等在两个 $p^\nu$ 截断间给带下降的真实同构；$v(\pi_d\beta)=\nu+\delta$，$\pi_d^d=-p$，$v(p)=1$。具体地 $\beta=\alpha\pi_d^m$，$\alpha\in\mathbf Z_p$ 满足 $v_p\alpha=\nu$，且 $(m+1)/d=\delta$。这里由 (1743.8),(1743.12–14) 与 §6 的字面 $j$ 式得到，有 $p$ 标记的全局 CM 曲线不在假设中。

取实现上述截断同构的一次整基提升。$E_0$ 的地方惯性含剩余射影阶 $>2$ 的 Cartan 元，因其 tame 基本字符为 $\omega_2^{\pm1+b e_B/d}$（至多 Frobenius 共轭），$(b,d)=1$。它在模 $p^n$ 的像在全局 Cartan 内，且该元和 $1$ 生成两个模 $p^n$ 的 étale 秩二代数，两代数因而相同。按 R1724 §4 的 Hensel 共轭，可用 $1+p^nX$ 对齐二者整格，或直接用这两张代数的生成元矩阵同特征多项式、以及 $(v,gv)$ 两基比较。此基变换改变首差一个余边界，在 $G_M$ 上严格为零。因此实际第一层 $c|_{G_M}$ 的局部值可在 $E_0$ 的整轴里计算。因 $E_0$ 在轴上，$c$ 正是 $(\rho_E\rho_0^{-1}-1)/p^n$ 的反 Cartan 投影；在 $n=\nu$ 时使用原 $p^\nu$ 截断，$n<\nu$ 时可用相同标记至 $p^{n+1}$。这避免了把全局任意两个非 CM 表示强行对齐。

核对局部指数。$G_{\mathbf Q_p}$ 的剩余惯性在 $\mathbf F_{p^2}^\times$ 中，包含中心 $\mathbf F_p^\times$（可能的指数三与 $p-1$ 互素），且惯性商的算术 Frobenius 在正规化子外。任何外元的平方为中心元；$K_p$ 的 Frobenius 可取该平方，所以在射影像中恒等。故地方射影旋转子群恰为惯性，本地在 $M/K$ 全分歧，其阶 $h$，而 $M$ 各个 $w\mid p$ 的数目为 $[\Gamma:I]=\iota/\iota_g$。这也从 R1750 (1750.17–22) 得到。设 $J/M$ 是 $c|_{G_M}$ 核的固定域。$\operatorname{Gal}(M/\mathbf Q)$ 的阶素于 $p$，故非零 $c$ 限制非零；$W$ 不可约，所以 $\operatorname{Gal}(J/M)=W$。在潜在好 $q\ne p$，有限惯性阶素于 $p$，使限制到 $G_M$ 的首差为零；在 Tate 处 R1724 §5 的实际 $p$ 进 Tate 参数及 $t_q>n$ 也给零。若 $\nu>n$，上述截断同构使 $p$ 处分解群限制亦零。这直接在第一层给 $\mathrm{Cl}(M)/p\twoheadrightarrow W$，并给全部 $p$ 位在 $J/M$ 分裂。$\nu=\infty$ 的二次好扭支用 R1724 §§3–4 的局部整 Cartan。这证明第一项。

## 2. 由有限 Honda 的精确根求真正上跳

下取 $\nu=n<\infty$。定 $w\mid p$。可取 $B=K_0(z)$，$K_0/K_p$ 有限未分歧且度数素于 $p$，$z^{e_B}=p$，使 $B$ 含 $M_w$、$E,E_0$ 的共同剩余点域和 $\pi_d$。这些点的剩余像群阶整除 $2e_B$；它们在最大未分歧域上都包含于 $z$ 的驯度 $e_B$ 扩张。要在有限未分歧域上实现，只需消去残余未分歧 $p'$ 部和 tame Kummer 单位的 $e_B$ 次根；$K_p$ 已含 $\mu_{e_B}$，主单位有唯一 $e_B$ 次根，剩余元的所需根只需度整除 $e_B$ 的未分歧扩张。$\pi_d/z^{e_B/d}$ 是 $-1$ 的 $d$ 次根，也可放在同一常数域。特别 $[B:M_w]$ 素于 $p$，$e(B/M_w)=(p-1)\iota$。下文 $v_B(z)=1$。

为说明此地可直接使用 [R1775 §§2–3](R1775-original-ramified-CM-first-exit-Honda-point-fields-and-incompatible-jumps.md) 的计算，核对其全部局部输入。共同好扩域的绝对分歧指数 $d<p-1$，整 Honda 标架 $Fe_1=e_2,\ Fe_2=-pe_1,\ V=-F$，两 Hodge 线 $R_de_1$ 与 $R_d(e_1+\beta\pi_d^{1-d}e_2)$，及模 $p^n$ 恒等同构均由 §1 获取。图格 $\{(v_0,v_\beta):v_0\equiv v_\beta\bmod p^n\}$ 取差除 $p^n$ 后，其模 $p$ 有两条 Hodge 生成元 $(e_1,(\beta/p^n)\pi_d^{1-d}e_2)$、$(0,e_1)$。在共同剩余点域上，其真实点表示是两个原表示矩阵差除 $p^n$ 的首位。有限 Honda 的点函子在每块以最后余向量坐标 $x,y$ 表示，条件为
$$
 x-x^Q/p\equiv 0,\qquad
 y-y^Q/p+(\beta/p^n)\pi_d^{1-d}(x^p-x^{p^3}/p)\equiv0\bmod\pi_d .
$$
这些是 R1775 (1775.4–6) 的同一个图格和 ghost 公式；这里没有使用该文 §1 的全局同余、全局根式或类群消失。

取 $x^Q=px$ 的全部根，对任意非零 $x$ 取 $y$ 为
$$
 y^Q-py=p(\beta/p^n)\pi_d^{1-d}x^p
$$
的所有**精确**根。右侧估值 $\delta+p/e_B\in(0,1)$，且被省掉的 ghost 高项 $v((\beta/p^n)\pi_d^{1-d}x^{p^3}/p)=\delta-2+p^3/e_B>1/d$。故精确根满足原同余。Newton 多边形给 $v(y)=(\delta+p/e_B)/Q$，且同一 $x$ 的两个不同根之差有估值 $1/e_B$，因为差根多项式的常项 $Q y^{Q-1}-p$ 估值一，其余非首非常项系数估值 $>1$。对 $x=0$ 两坐标均取 $Y^Q=pY$ 的根。遂共 $Q^2=p^4$ 组，两坐标任何不同在模 $\pi_d$ 时仍可区分，正好给全体有限平坦点，且精确根的稳定子等同于余向量点的稳定子。在 $G_B$，两对角块均固定，取 $\zeta\in\mu_{e_B}$，非零 $x$ 乘 $\zeta$ 后对应可取 $y$ 乘 $\zeta^p$；故首差为 $t\mapsto u t^p$ 的反 Cartan 型。具体地对同一 $\sigma$，两标尺经反 Cartan 作用相差 Frobenius 共轭；这是 R1775 §3 的 Witt 标量计算。任取一个非零 $x$ 上的评价把 $W$ 单射到核点空间。因此一组精确根给整个 $JB/B$。上式的 $y$ 的估值分母是 $Q$（$e_B\delta+p$ 与 $p$ 互素），故次数确为 $Q$、全歧；$J$ 为同一 $c|_{G_M}$ 的域，给定的局部识别至多改变一个余边界，已在 $G_B$ 消失。

固定 $x=z$，写 $Y=y/z$，将精确方程除以 $pz$：
$$
                Y^Q-Y=C z^{-k_B},\qquad C\in\mathcal O_{K_0}^\times .
 \tag{3}
$$
这里右侧正是 $(\beta/p^n)\pi_d^{1-d}z^{p-1}$。$\beta/p^n$ 是 $\mathbf Z_p^\times$ 元乘 $\pi_d^m$，$(m+1)/d=\delta$，$\pi_d/z^{e_B/d}$ 是未分歧常数，故 $C$ 是字面的未分歧单位。$0<k_B<Q-1,\ p\nmid k_B$。任意不同两根 $Y$ 的差为单位，来自上述 $y$ 差的估值。取 $b_1,c_1\in\mathbf Z$ 使 $-b_1k_B+c_1Q=1$，则 $Y^{b_1}z^{c_1}$ 是扩域一致化元，且 $p\nmid b_1$。对任意非平凡自同构，$\sigma(Y)/Y-1$ 的扩域整数赋值是 $k_B$，取 $b_1$ 次幂不改。故唯一上跳、下跳均为 $k_B$。这是混合特征的精确最小多项式 (3)；没有给其根加任意 $\mathbf F_Q$ 常数以假设 Galois 平移。经 tame 基变换上编号对正跳乘 $e(B/M_w)$，于是 $J_w/M_w$ 唯一上跳为 (1) 的 $k$。它是整数，也可由阿贝尔 Hasse–Arf 或下节 Artin 滤层看出。

## 3. 唯一最高槽及全部 $p$ 位的同一个 Artin 映射

写 $I=\operatorname{Gal}(M_w/K_p)$，其阶 $h$。局部互反的单位滤层与阿贝尔上编号相容，故 $U_w^k/U_w^{k+1}\to W$ 满，其它更深项为零。这里 $U_w^j=1+\mathfrak P_w^j$。若 $\alpha:I\to\mathbf F_{p^2}^\times$ 是一致化元上的 tame 角色，该层为 $\mathbf F_{p^2}(\alpha^k)$ 的底层 $\mathbf F_p$ 模，所以
$$
        \theta|_I=\alpha^{k}\quad\text{或}\quad\alpha^{-k}.
 \tag{4}
$$
左右皆为不可约 $\mathbf F_p$ 平面，$I$ 的忠实角色阶 $h>2$。这不要求预判两个 CM 基本特征的取向。从各位数出发，所有 $w\mid p$ 第 $k$ 层为 $\operatorname{Ind}_{I}^{\Gamma}\mathbf F_{p^2}(\alpha^k)$。由 Frobenius 互反，$e_\chi$ 部恰一份 $W|_\Gamma$：限制到 $I$ 后其自同态环仍是 $\mathbf F_{p^2}$，与 $\operatorname{End}_\Gamma(W)$ 相同。因此各处相加的等变 Artin 映射在这一部是同构。绝不能仅由一个 $w$ 的满射对一组任意 $w$ 单位逐个消掉。

$k<h$ 且 $k<p$。$V$ 的 Teich 部已消，上述截断主单位模 $p$ 次幂无碍，因为 $(1+x)^p\equiv1\bmod\mathfrak P_w^{k+1}$。至 $k$ 的截断对数具有可逆分母，给等变加法坐标。在 $B$ 中相应坐标写作 $z^j$ 的 Teich 级数，各 $0<j\le k_B$ 槽只需剩余常数（$k_B<e_B$），可将不同 $w$ 的标尺用 $\Gamma$ 的陪集代表一起运输；代表相差 $I$，只将对应幂乘根单位。将 $\Gamma$ 型 $\chi$ 限制到 $I$ 并用 (4)，只有原 $M_w$ 深度 $k$ 以及可能的 $h-k<k$ 层出现。可直接在实际标尺上拆层：$B/K_0$ 的 tame 群按 $z\mapsto[\xi]z$ 作用，在 $M_w$ 上只看其阶 $h$ 商；常数系数固定。每个槽都由乘根单位作用而独立，符合型的指数恰为 $\pm k\bmod h$。当 $\delta=1/2,2/3$，$k<h/2$，故没有任何低槽；$\delta=1/3$ 时低槽升至 $B$ 的深度为 $s_B=e_B-k_B$。又 $2s_B>k_B$，所以在这个窗中乘法单位和截断对数的这两槽相同。更换 $e_\chi$ 的整数提升也不改此窗。

由主幺元的全局互反关系，$u$ 在所有 $w\mid p$ 的局部 Artin 值之和为零，因为其它有限处无分歧、真单位在其上的值为零，而 $M$ 无实位。同样适用于 $V$。若无低槽，局部组完全在第 $k$ 层，且其总向量属于 $e_\chi$；上段同构直接给各 $w$ 的第 $k$ 槽全零，得 (2)。若有低槽，下节给该纯低项逐个已在局部范数中。

## 4. 混合特征纯低项的范数

一般设 $B=K_0(z)$ 如上，$J_B/B$ 的次数 $Q=p^2$，由 (3) 给出。对 $0<s<k_B$ 满足 $p\nmid s$ 且 $s\nmid k_B$，每个未分歧系数的纯单位 $1+A z^s$ 模 $z^{k_B+1}$ 是一个实际范数。为证，取 $1\le b<Q$ 使 $bk_B\equiv-s\bmod Q$，$r=(s+bk_B)/Q$；$p\nmid b$。对任意 $D\in\mathcal O_{K_0}$ 展开 $\mathrm N(1+D z^rY^b)$。为控制含二项、混合特征 $p$ 项等一切误差，先把多项式写为 $X^Q-aX-t$，对 $a,t$ 赋权 $Q-1,Q$，给根赋权一。全部根的 $b$ 次幂的第 $j$ 阶基本对称式是整系数多项式，由齐次性其每项 $a^d t^\ell$ 满足
$$
 (Q-1)d+Q\ell=bj.
$$
代 $a=1,\ t=Cz^{-k_B}$，再乘 $z^{rj}$，所得 $z$ 次数为 $(j s+(Q-1)d k_B)/Q$。当 $0<j<Q$，$d=0$ 不可行。$d\ge2$ 给严格大于 $k_B$；若 $d=1$，此数为 $k_B+(js-k_B)/Q$，当 $js<k_B<Q$ 时不是整数，$js=k_B$ 又已排除。故所有中间项的赋值都大于 $k_B$，整数系数只可能增大赋值。末项为 $D^Q C^b z^s$，因 $Q$ 奇而 $\mathrm N(Y)=Cz^{-k_B}$。因此
$$
 \mathrm N(1+D z^rY^b)\equiv 1+D^Q C^b z^s\bmod z^{k_B+1}.
$$
未分歧剩余域上 $Q$ 次幂是自同构。选择 $D$ 即可指定 $D^Q C^b\bmod p$；两未分歧系数相差 $p$，深度 $e_B$ 大于整个窗。导子的界又给 $1+z^{k_B+1}\mathcal O_B\subset \mathrm N(J_B^\times)$。这是 (3) 的实际范数引理。

在 $\delta=1/3$，$s=s_B=(p-1)(N/3+1)$ 有 $p\nmid s$ 且 $1<k_B/s<2$，所以 $s\nmid k_B$。逐处提取纯低单位 $1+[A]z^{s_B}$（零系数取一）。它属于 $M_w$：$B/M_w$ 是 Galois，作用在 $z$ 上乘 Teich 根，作用在未分歧系数上为 Frobenius；$V$ 固定时由系数的唯一性，各个 Teich 单项逐项固定。上式证明其在 $J_B/B$ 的 Artin 为零，且 $[B:M_w]$ 素于 $p$，局部互反的范数相容给其在 $J_w/M_w$ 的 Artin 也为零。所有 $w$ 的纯低槽作为向量仍在 $e_\chi$ 内，因为把某一给定深度投出在上述共轭运输的标尺中是 $\Gamma$ 等变、截断加法线性的算子。删去该纯低单位以后，单位向量在最高层且总 Artin 值仍为零，§3 的单个 $\chi$ 同构遂强迫所有最高槽系数全零。由此补完 (2)。

若需与明确算术对象比较，可在实际射影域 $M$ 取 R1827 的一个 primitive Stark 范数单位 $u$；也可用任何真全局单位。对 $\nu>n$，R1827 的**全局**幂判据亦可用于全部这些地方缺陷。只对忠实复角色的同一有理包取 Rubin III.3.1 及 OV Theorem 3.5，这些角色均在 $p$ 分歧，因为 $h>2$；不需所有非平凡角色都分歧。若 Stark 导子只含 $(p)$ 而 $M$ 有多个 $p$ 位，OV §2(ii) 给出 Stark 元在所有 $p$ 位的赋值相同；除根范数的赋值仍相同，$(\gamma-1)$ 杀掉全部赋值，故仍得真单位。对 $\nu=n$，(2) 要求坏本位的一个实际系数消失，尚无随 $K,\mathfrak f,p$ 一致的相反非零定理。若出现 $t_q=n$，主幺元关系还含 $q$ 处真实分歧贡献；本文的消失不覆盖该分支。

## 5. 同一个明确 Stark 单位给出的真曲线排除准则

取 [R1827](R1827-original-projective-Stark-unit-and-exact-class-group-power-criterion.md) 在此处实际 $K,M,\mathfrak f$ 上的 primitive Stark 范数单位 $U$，并以同一整数幂等元提升置
$$
 V_U=(U^{\widehat e_\chi})^{Q-1}.
$$
该构造在 §4 末说明的多 $p$ 位情形仍是一个真全局单位。若在某个 $w\mid p$ 的 Honda 标尺中
$$
 [z^{k_B}](V_U-1)\ne0,                                      \tag{5}
$$
则原曲线不能满足所有 $t_q>n$。

证明要分开最高局部深度。若 $\nu=n$，§§2–4 对全部真单位给 (2)，直接与 (5) 冲突。若 $\nu>n$，§1 给第一层普通类群的指定 $W$ 商；R1827 的同一角色包幂判据使 $U^{\widehat e_\chi}$ 为全局 $p$ 次幂。此处只对这个指定 Stark 单位使用幂判据，绝不把 (2) 外推为 $\nu>n$ 时全部单位都消失。在 $M_w$，$p$ 次幂的主单位部分模 $\mathfrak P_w^{k+1}$ 为一：$k<h=v_{M_w}(p)$ 且 $k<p$，所以对 $a\in\mathfrak P_w$，
$$
 (1+a)^p-1\in\mathfrak P_w^{\min(p,h+1)}
 \subseteq\mathfrak P_w^{k+1}.
$$
先取 $Q-1$ 次幂除去剩余单位部分即得 (5) 不可能。由此也包含 $\nu=\infty$ 的局部整 Cartan 支。

因每个 Tate 素位本来有 $t_q\ge n$，在存在 (5) 的真曲线上必有一个 Tate 素位，且
$$
 n=\min_{q\ne p,\ v_qj<0}t_q.
$$
特别，(5) 对该实际数据成立时排除整 $j$ 分支。该准则并未证明 (5) 对所有变化的 $K,M,\mathfrak f,p$ 成立，也未给绝对异常素数界；这个一致非零问题仍是全局输入。

**证明范围核对。** 本文在真实截断 Honda 点函子中使用的估值条件已在 §2 逐项核对，混合特征根只通过精确多项式和实际点表示识别，没有假设特征零根可按有限域加法平移。§3 使用全部 $p$ 位诱导模中的单份 $\chi$，不把单处满射误当全局各处独立。§4 的纯低项来自实际范数并沿素于 $p$ 的扩域下降，不使用截断窗以外的解析 $p$ 进对数。Stark 幂判据只用于同一实际射影域的忠实角色包。


