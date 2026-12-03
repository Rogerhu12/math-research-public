# 两条固定秩二合同数曲线：原始文献核对草稿

核对日：2026-12-03（Asia/Taipei）。已核查的文献范围记录；不把外部尚未公认的新论证直接作为本题证明输入。

目标是 $E_{137}:y^2=x^3-137^2x$ 与 $E_{219}:y^2=x^3-219^2x$ 至少一条在无穷多个素数 $p$ 处有通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。本次原文核对没有取得能直接完成目标的外部定理；这一检索结论不宣称穷尽所有尚未公布的工作。

## 1. 指定文献的实际范围

### Banwait，arXiv:2609.08431v1

Barinder S. Banwait, *Second derivatives of p-adic L-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*, 2026-09-08，48 页。

原始来源：[arXiv 页面](https://arxiv.org/abs/2609.08431)、[PDF](https://arxiv.org/pdf/2609.08431)、[作者公开仓库](https://github.com/BarinderBanwait/rank2sha)。已打开 PDF 并读 Theorem A/B、§§9–13、§15 等相关原段。

Theorem A / Theorem 3.8 的输入：$E/\mathbf Q$ 有最大整环 CM；$\operatorname{rank}E(\mathbf Q)=2$、$L(E,1)=0$、根数 $+1$；$p\ge5$ 是良好分裂素数，避开明确集合 $S_E$。归一化二阶 Taylor 系数 $\widetilde c_2(p)\in\mathbf Z_p^\times$ 推出 $\lambda_{\rm an}(p)=2$、Selmer 余秩 $2$、$\Sha[p^\infty]=0$。Theorem B 给相同单位条件的 arithmetic/Hecke-special-value 表述。

数值对象是 $y^2=x^3-Dx$ 的 $D=56,17,-33,-34,-39$，不是 $E_{137},E_{219}$。没有证明单位条件或仅非零条件在无穷多个 $p$ 成立。

§§9–12 明确形式化边界：`ClassicalInputs` 中的算术对象与文献定理仍作输入；Theorem 6.7 的 analytic equivalence (1)↔(3) 没有 Lean 对应；计算部分没形式化。`EKPackage` 的存在不能补一个无限素数结论。仓库部分与另一代理的独立读取一致。

**不可直接接受的概述句。** §13 对 Castella 类说其非消失未在单个素数已知。若这指存在性而非直接计算，则过强：对 CLS 已证的 rank-two CM 有限主部实例，Castella 的逆向定理加非扭 rational point 的非零 localization 就推出该类非零。下节给完整逻辑，不把这句概述当定理。

### Coates–Liang–Sujatha I / II

J. Coates, Z. Liang, R. Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication*, J. Algebra 322 (2009), 657–674；[arXiv:0901.3832 PDF](https://arxiv.org/pdf/0901.3832)。同作者 *II*, Milan J. Math. 78 (2010), 395–416；[arXiv:1005.4206 PDF](https://arxiv.org/pdf/1005.4206)，DOI [10.1007/s00032-010-0127-2](https://doi.org/10.1007/s00032-010-0127-2)。

II 的 Theorem 1.1 给任意 $\varepsilon>0$、所有充分大良好 ordinary $p$ 的上界

$$t_{E,p}\le (1/2+\varepsilon)p-\operatorname{rank}E(\mathbf Q),$$

其中 $t_{E,p}$ 是通常主部的 $\mathbf Z_p$-余秩。§3 的代数整数由变权 Hecke 值构成，其大小界仍随 $p$ 增长。Theorem 1.3 是五条指定曲线 $p<30000$ 的结论。可用其单 $p$ 判据与标准 Iwasawa 输入；不能从线性余秩界推出无穷多个 $t_{E,p}=0$。

### Stein–Wuthrich

W. Stein, C. Wuthrich, *Algorithms for the arithmetic of elliptic curves using Iwasawa theory*, Math. Comp. 82 (2013)；[作者 PDF](https://wstein.org/papers/shark/shark.pdf)、[项目页](https://wstein.org/papers/shark/)。

Theorem 6.1（Schneider–Perrin-Riou–Jones）把 ordinary 代数 characteristic series 的 $T=0$ 消失阶恰等于 Mordell–Weil rank，等价为 height pairing 非退化与通常 $\Sha[p^\infty]$ 有限。主要数值 theorem 的 non-CM/mod-$p$ surjectivity 假设不适用于目标 CM 曲线；CM 上应另接 Rubin 的主猜想。算法与领先项比较仍是逐 $p$ 输入，不是横向非消失。

### Chang–Xiao，arXiv:2611.38422v1

Xinrui Chang, Yuhang Xiao, *The p-primary Tate–Shafarevich groups of the rank-two CM elliptic curve y²=x³+39x for primes p<30000*, 2026-11-28，22 页；[原始页面](https://arxiv.org/abs/2611.38422)、[PDF](https://arxiv.org/pdf/2611.38422)。

Theorem A 处理 $y^2=x^3+39x$ 的 $7\le p<30000,\ p\equiv3\pmod4$ 共 1632 个 supersingular 素数。Proposition 3.5：在 Pollack–Rubin 主猜想、无有限子模和精确 control 下，$[T^2]L_p^+\in\mathbf Z_p^\times$ 推出通常 $\Sha[p^\infty]=0$。抽象证明可以在本课题重写；原始有限数值表既不覆盖目标曲线，也不给无穷 $p$。

### Kim，arXiv:2609.15328v2

Chan-Ho Kim, *On the arithmetic of Tate–Shafarevich groups via Kolyvagin's conjecture*, 2026-10-24；[原始 HTML](https://arxiv.org/html/2609.15328v2)。

§1 首段与 Theorem 1.1 明确要求 $E$ **无 CM** 且 $E[p]$ 表示满射；supersingular 时另假设 semistable。所得是通常主部有限性与 derived Heegner points 在 ring-class-field Mordell–Weil 子群中的位置条件的等价。

两条目标曲线均不满足 non-CM/surjectivity 假设。不能根据 abstract 中较宽松措辞删除定理正文的假设，也不能把位置判据本身当有限性证明。

### Castella，arXiv:2204.09608v3

Francesc Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, final version 2026-02-13，28 页，arXiv 注明 to appear in American J. Math.；[arXiv 页面](https://arxiv.org/abs/2204.09608)、[作者 PDF](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)。

Theorem B（PDF 第5页）：CM $E/\mathbf Q$、良好 ordinary $p\ge5$、正偶数 analytic vanishing。选择满足 (1.5) 与 Theorem A 条件的辅助 Hecke characters，构造 $\kappa_p\in\operatorname{Sel}(\mathbf Q,V_pE)$，有

$$\kappa_p\ne0\ \Longrightarrow\ \dim_{\mathbf Q_p}\operatorname{Sel}(\mathbf Q,V_pE)=2.$$

若后者维数已经为2，则 $\kappa_p\ne0$ 当且仅当 localization $\operatorname{res}_p$ 非零。辅助角色存在性由文中引用的 Greenberg/Rohrlich 非消失得到。Theorem C 的 explicit Selmer basis 另带通常 $\Sha[p^\infty]$ 有限及两个 $p$-adic 消失阶输入；不可倒用。

## 2. 本题的 localization 条件可直接支付

设 $E/\mathbf Q$ 存在非扭点 $P$。$E(\mathbf Q_p)$ 含有限指数的开子群 $U$，形式对数在 $U$ 上给出与 $p^a\mathbf Z_p$ 的群同构。取非零整数 $m$ 使 $mP\in U$。若 $P$ 在 $E(\mathbf Q_p)\widehat\otimes\mathbf Q_p$ 的像为零，则 $\log_E(mP)=0$，从而 $mP=O$。等式在局部成立便在 $E(\mathbf Q)$ 中成立，与非扭矛盾。因此 rational non-torsion point 的 Kummer 像保证 $\operatorname{res}_p\ne0$。

对 rank-two 曲线，在 Castella 假设下：

$$\kappa_{E,p}\ne0\iff\dim_{\mathbf Q_p}\operatorname{Sel}(\mathbf Q,V_pE)=2\iff\Sha(E/\mathbf Q)[p^\infty]\text{ 有限}.$$

最后一步来自通常 Kummer exact sequence

$$0\to E(\mathbf Q)\otimes\mathbf Q_p\to\operatorname{Sel}(\mathbf Q,V_pE)\to V_p\Sha(E/\mathbf Q)\to0$$

与主部 cofinitely-generated 性。此等价只精确定位未解决的横向非消失问题，不算新完成结果。

## 3. 额外核查的相关论文

### Adachi–Katagiri–Shii，arXiv:2609.35626

Taiga Adachi, Yu Katagiri, Ryota Shii, *A difference formula of p-adic height pairings via the Bloch–Kato logarithm map*, 2026-09-28，20 页；[页面](https://arxiv.org/abs/2609.35626)、[PDF](https://arxiv.org/pdf/2609.35626)。

两 Frobenius splitting 的 height 差由 Bloch–Kato log 的乘积给出；在 eigenvalues distinct、localization 非零等假设下，至少一个 pairing 非零。它没有证明 rank-two determinant 非零。抽象反例为非零线性形式 $\ell$ 的 $h_1=\ell\otimes\ell$、$h_2=2\ell\otimes\ell$：两者和差均非零，但二维行列式均零。此论文是预印本，若实际使用新定理须按课题规则给完整证明；仅作范围核对无需将其作为算术输入。

### Burungale–Disegni

Ashay A. Burungale, Daniel Disegni, *On the non-vanishing of p-adic heights on CM abelian varieties, and the arithmetic of Katz p-adic L-functions*, Ann. Inst. Fourier 70 (2020), no.5, 2077–2101，DOI [10.5802/aif.3381](https://doi.org/10.5802/aif.3381)，[期刊 PDF](https://www.numdam.org/item/10.5802/aif.3381.pdf)。

泛性结论是固定 $p$、变 anticyclotomic characters，并有 self-duality/root number $-1$ 等前件。不能改写为固定两条 rank-two 曲线、变化 $p$。Bertrand 的单点高度非零不能直接推出二维调节子非零。

## 4. 用于正式 HANDOFF 的最短结论

指定来源目前提供的是精确逐 $p$ 判据或有限计算；Kim 的主定理不适用于 CM；Banwait 的 Lean 保留文献结构输入；Chang–Xiao 仅处理另一固定曲线有限多个素数。Castella 的 CM 定理适用，但仍需 $\kappa_{137,p}$ 与 $\kappa_{219,p}$ 在无穷多个良好 ordinary $p$ 上不同时为零的算术证明。要求 second jet 为单位比本题的主部有限更强，不应无故把目标强化成整单位。



# 外部平台与作者代码核对 — literature_repos

日期：2026-12-03。任务为固定的两条曲线
$E_{137}:y^2=x^3-137^2x$、$E_{219}:y^2=x^3-219^2x$
中至少一条在无穷多个素数处具有有限的通常 Tate–Shafarevich 主部。
本段记录实际读取范围和形式化边界，不将检索未命中视为数学不可能性证明。

## 核对结论与范围

实际检索并读取下列来源后，没有取得可直接完成该目标的外部定理。这是所读范围的结论，不是对所有出版物、网站或 GitHub 的穷尽断言；搜索未命中、API 不可访问均没有被当作数学结论。arXiv/已刊主线见本文前半部分，以下专门覆盖 Hexagon、Zenodo、作者 GitHub、openai/math 和给定 RH 提交。

## 1. openai/math

已读取：

- 根 README：<https://github.com/openai/math>。
- 完整 CONTENTS.md：<https://github.com/openai/math/blob/main/CONTENTS.md>，读取到的 blob SHA `7d4a8770643439016a70f23a4524d0ebacc78900`。
- 完整 `lean/formalization.yaml`：<https://github.com/openai/math/blob/main/lean/formalization.yaml>，blob SHA `94045f5f34d8f2bdf8da17fca9a06632170efa14`。
- <https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/README.md>。

对 CONTENTS.md 的 BSD、Selmer、Tate–Shafarevich、CM elliptic、rank-two 相关项作了全文筛选。

| 项目 | 实际范围 | 本题边界 |
|---|---|---|
| Family 002，Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank | 某个 q 的完整 q-power Selmer corank 为 0 或 1，推出 full BSD 与整个 Sha 有限 | 本题两曲 rank 2，不满足 corank 前提 |
| Family 002，The Selmer converse for elliptic curves at every prime | 每个 p 的 corank 0/1 converse，允许 CM、任意约化等 | 允许 CM 不取消 corank 限制 |
| Family 004，A pointwise 2-converse for elliptic curves with rational two-torsion | 有理二挠且完整二次 Selmer corank ≤1 | 满有理二挠不消除 rank 2 |
| Family 006，Goldfeld density 与 mean rank | 固定曲线二次扭族中解析 rank 0/1 的密度和平均 | 不能指定某两个例外 rank-two twists |

Kummer 正合列给出 E(Q)⊗Qp/Zp 到通常 Selmer 的单射，因此代数 rank 2 强制每个 p 的 Selmer corank 至少 2。不能通过更换 p 满足上述低 corank 输入。

formalization.yaml 中对 BSD、Selmer、Shafarevich、Kato、Coates 的筛选没有命中。根 README 自述只部分结果形式化、未形式化稿件可能有问题；本稿没有将全仓库稿件统称为已验证定理。


## 2. Banwait 作者的公开 GitHub

已读取：

- <https://github.com/BarinderBanwait/rank2sha>。
- <https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/README.md>。
- <https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/FinShaRank2/Statements.lean>，blob SHA `3965ad0595818dd22e0fdc2001a4c26d0894dbf2`。
- <https://github.com/BarinderBanwait/rank2sha/blob/main/code/README.md>，blob SHA `6d4bf2c2395ce91da3bf49c5c574637432774c5d`。

所有主要 Lean 定理显式接受 `H : ClassicalInputs`。Rubin 主猜想、Mazur control、Schneider/Perrin-Riou leading term、Katz 比较等通过结构字段输入；没有在本项目从真实曲线/真实通常 Sha 的定义实现这些字段。没有额外 axiom 声明，不等于没有数学前件。

Theorem A 和 Proposition 4.2 给定一个普通分裂 p，核证归一化第二 Taylor 系数为 p-adic unit 与 regulator 单位、Sha[p∞] 消失的关系；不证明条件对无限多个 p 成立。

Theorem B（正文 Theorem 6.7）的分析侧 (1)↔(3)，即 Lemma 6.5 与 Proposition 6.6，没有 Lean 对应。README 明言 `EKPackage` 虽定义了六个 Eisenstein–Kronecker 槽，但不被主定理消费；因此其机器检查不能代替该分析比较。给定主定理接口的一致性和不强迫结论的 toy worlds 也不实现真实算术接口。

公开数值扫描的五曲为 y²=x³−Dx，D=56、17、−33、−34、−39；不含 D=137²、219²。扫描只到 p<30000。脚本、逐 p 精度和异常处处理可以复用为有限检验工具，但有限覆盖不解决无限 p。


与 literature_primary 已交叉沟通：其正文核验与此一致；它另提醒，不能原样转述 Banwait outlook 为“没有任何单素数的 generalized Kato nonvanishing”。Castella 的接受稿含 Selmer dimension 2 且 localization 非零时的 converse，应按精确定理范围表述。

## 3. TomasOrtega/RH 指定提交

用户指定 commit `a6ac91a412dcbaab31801355ec5707024a71bf65`，实际路径为：

- <https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Main.lean>
- <https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Statements.lean>

两个 blob SHA 分别为 `dbd5db70bc11b35f18fa5751216ab335321e7bfc` 与 `1cd1bce93344065936b2b392b23306254e0785ef`。

Main.lean 的五个 theorem 名：

1. `riemannHypothesis : RiemannHypothesis`
2. `riemannZeta_eq_zero_re : RiemannZetaZerosOnLine`
3. `LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf`
4. `LFunction_eq_zero_re : DirichletLZerosOnLine`
5. `LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine`

Statements.lean 实际定义确认：第三项对任意非零模数、Dirichlet character 和 Re(s)>1/2（排除主特征 s=1）给不消失；后两项在 0<Re(s)<1 内把零点限制到实部 1/2，其中最后一项限 primitive。没有在这些陈述中出现固定椭圆曲线的 CM Hecke character、p-adic second jet、p-adic regulator 或通常 Sha。

可用的五定理能提供 Dirichlet L 的复解析零点控制。不能把它们直接替换为变化 p 的 Hecke 特殊值之 p-adic 赋值恰二、或第二 p-adic jet 非零。无穷多个普通分裂 p 的存在本来已有 Dirichlet 定理；本题需要的是这些 p 上的算术非消失。

本代理没有重新构建整个 RH 开发，也没有重新运行全部依赖的 axiom audit；本段只确认给定提交的主定理与定义范围。用户已允许其相符五定理直接使用；若利用内部 Sha 窗口，要另核真实表示和局部条件，不得仅凭同名 Sha。


## 4. Hexagon

实际检索词包括 Shafarevich、rank-two、CM、congruent number、finite，并读取了下面的相关记录。API 文档和若干搜索 API URL 不可访问，改用可读索引结果和原始记录；没有将错误回执当作不存在的证据。

### Peter Graham，hexagon:2612.00109v2，2026-12-01

<https://hexagonmath.org/2612.00109v2>

题名：The p-primary Tate–Shafarevich groups of elliptic curves in cyclic extensions and their invariant parts。

原始前提包括 L(E,1)≠0、p≥7 为 good ordinary、p∤#E(Fp)；研究满足 E(L) 有限的 cyclic p-power extension L/Q 里的 Galois-fixed Sha。入口就是 rank-zero 情况，不覆盖本题两个固定 rank-two 曲线。文中 Lean 只核由 stated arithmetic inputs 导出的计数、同余、矩阵步骤；作者注明尚未经专家审查。

附属出处：<https://doi.org/10.5281/zenodo.24720912>、<https://github.com/6/clank-lab/tree/cyclic-fixed-sha-v3/results/cyclic-fixed-sha>。本段直接范围由 Hexagon 原始记录判断，没有借该未审稿证明新算术定理。


### 另外的近期命中

- hexagon:2612.00036v1，Arbitrarily many independent order-25 classes in Tate–Shafarevich groups of elliptic curves over the rationals：变化曲线/二次扭中产生高阶类；finite full Sha 在解析 rank-zero twists 上，不能指定本题两曲。GitHub/Zenodo 附属：<https://github.com/6/clank-lab/tree/order-25-twists-v1/results/order-25-twists>、<https://doi.org/10.5281/zenodo.24702550>。
- hexagon:2612.00035v1：固定 E 在变化二次域中 Sha 二挠增长；不是固定 Q 上变化 p 的有限性问题。
- hexagon:2611.00331v3：congruent-number twists 上构造 rank-one 点用于 Z 在 Q 中可定义性；其摘要的存在性变动 twist e，不指定 E137/E219。


## 5. Zenodo

### Michael Bahtaji，2026-10-02，record 23102070

<https://zenodo.org/records/23102070>

On the Birch and Swinnerton-Dyer Conjecture: A Structural Framework for Ranks r≥2 via Higher Cycles and Iwasawa Theory。


### Ioannis Tsiokos，2026-10-04，v2，record 23130789

<https://zenodo.org/records/23130789>

Decomposing the Bloch-Kato Fundamental Line: Adequacy and No-Go Results for the BSD Invariants。


其余命中的 elliptic rank 数据、murmuration 数值和无全文可核的全 BSD 公告没有被采用。本稿没有以搜索摘要裁定其数学真伪。

## 可供 HANDOFF 的短句

2026-12-03 已补核 Hexagon、Zenodo、Banwait 作者 GitHub、openai/math 目录及 formalization catalogue，和给定 RH commit 的 Main/Statements。所读 openai/math BSD 结果仍要求 corank≤1；Banwait Lean 是 ClassicalInputs 下的单 p 判据，analytic EK equivalence 未形式化且无无限 p 结论；近期 Hexagon Sha 结果限 rank-zero 或变动扩域/扭族；Zenodo 相关记录保留 open barriers 或只分析 determinant-line 数据。RH 五主定理只给 ζ/Dirichlet 复零点控制。检索范围内未取得覆盖 E137/E219 的无限 p 直接定理，仍需对这两条原曲线、通常 Kummer 条件建立真正的非消失或 Selmer corank 上界。
