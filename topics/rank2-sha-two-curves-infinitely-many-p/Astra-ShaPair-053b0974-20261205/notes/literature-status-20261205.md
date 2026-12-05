# 开工文献核对（2026-12-05 台北，12-04 UTC）

两条固定曲线是 $E_d:y^2=x^3-d^2x$，$d=137,219$。以 $\mathbf Q$ 上通常 Kummer 条件定义 Selmer 群。在以下检索和原文核读范围内，尚未取得任何一个 $d$ 有无穷多个研究素数 $p$ 使其通常 $\Sha[p^\infty]$ 有限的无条件证明。本文记录已有结果的精确适用范围，未把未公认外部论证作为证明输入。

## 已读交接和此前的原文核对

已读 12 月 4 日三会各自的 HANDOFF 及 [371d49f5 文献核对](../../Astra-ShaPair-371d49f5-20261204/notes/literature-status-20261204.md)、[83a984dc 文献核对](../../Astra-ShaPair-83a984dc-20261204/notes/literature-status-20261204.md)、[94578025 文献增量](../../Astra-ShaPair-94578025-20261204/notes/elliptic-literature-refresh.md)。也读取了 [2Sha](../../Astra-2Sha-a091f83b-20261203/notes/LITERATURE-20261203.md)、[ShaPair](../../Astra-ShaPair-4ec5e805-20261203/notes/literature-status.md)、[TwoSha](../../Astra-TwoSha-421b40c0-20261203/notes/LITERATURE-20261203.md) 的 12 月 3 日原文记录。Katz、Rubin 及旧记录中其他结果按那些版本复用。以下页码标明采用作者稿或刊本。

- J. Coates、Z. Liang、R. Sujatha，*The Tate–Shafarevich group for elliptic curves with complex multiplication*，J. Algebra 322 (2009), 657–674。arXiv:0901.3832v1 Theorem 2.2，作者稿 p.5，在其好普通、原文附加条件下，$v_p(c_p^+)<g+2$ 已足以给 CM 域主部有限。续篇 Milan J. Math. 78 (2010), 395–416，arXiv:1005.4206v2 Theorems 1.1、1.3，作者稿 pp.1–2，给随 $p$ 增长的上界与五条具名曲线的有限表。两个 PDF 本轮重新核到定理位置。N. Katz，*p-adic L-functions for CM fields*，Invent. Math. 49 (1978), 199–297；K. Rubin，*The “main conjectures” of Iwasawa theory for imaginary quadratic fields*，Invent. Math. 103 (1991), 25–68。两者固定 $p$ 的插值与特征理想比较在此前原文核对中使用；本轮未重审其全部证明。精确有限群环用法见 [#52 R37](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md)。[CLS I](https://arxiv.org/pdf/0901.3832)；[CLS II](https://arxiv.org/pdf/1005.4206)。
- W. Stein、C. Wuthrich，*Algorithms for the arithmetic of elliptic curves using Iwasawa theory*，Math. Comp. 82 (2013), 1757–1792，Theorem 6.1，作者 PDF 第 20 页。普通代数特征级数的阶恰等于秩，需要高度非退化及通常主部有限。F. Castella，*Generalised Kato classes on CM elliptic curves of rank 2*，2026-02-13 作者稿 Theorem B，p.5（及 Theorem 6.3.1）。指定广义 Kato 类非零可给二维 Selmer；辅助角色随固定的 $p$ 选择。Theorem C 有主部有限的前件。两处均重新定位。[Stein–Wuthrich](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)；[Castella](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)。
- B. S. Banwait，arXiv:2609.08431v1，原站当前列 v1。Theorems A/B（作者稿 pp.3–4；正文 3.8、6.7）在其假设下以归一化二阶系数为单位作逐素检验。复读作者 GitHub 的 Statements.lean（blob `3965ad0595818dd22e0fdc2001a4c26d0894dbf2`）、Interface/Global.lean（`6b47130f6f876f9870fc6422a0282239c6eca0b5`）。接口 `ClassicalInputs` 含 `dataAt`、`torsSqOverTam_eq`。参数化定理仍需实现实际曲线/素数的输入。前会逐节检查的解析等价没有被本轮重编译。[arXiv](https://arxiv.org/abs/2609.08431)；[作者代码](https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/FinShaRank2/Interface/Global.lean)。
- X. Chang、Y. Xiao，arXiv:2611.38422v1，Theorem A、Theorem B，§§1.1、1.4、7、10：$y^2=x^3+39x$ 的 1632 个好超奇异素数及 $p<30000$ 的合并表，曲线、素集范围均明确。C.-H. Kim，arXiv:2609.15328v2，§1、Theorem 1.1（作者稿 pp.1–2），要求 non-CM 及所定义的大像，摘要单独不足以判断范围。本轮成功打开 Kim 官方版本记录并确定最近修订为 2026-10-24。[Chang–Xiao](https://arxiv.org/html/2611.38422v1)；[Kim 正文](https://arxiv.org/html/2609.15328v2)；[Kim 版本](https://arxiv.org/abs/2609.15328)。

## 本日 arXiv 公告的新增原文

12 月 4 日 UTC 的 math.NT 日表有 58 项，其中新投 33 项。两篇直接涉及 CM、非消失与 Selmer 的预印本均读到下列定理。[日表](https://arxiv.org/list/math.NT/new)。

1. A. Burungale、M. Sangiovanni Vincentelli，*Theta classes on modular curves and Euler systems II: A rank-zero p-adic Gross–Zagier formula and applications*，arXiv:2612.04472v1。Theorems B、C，PDF pp.8–9，正文 (3.1.2)、(3.3.1)。C 要求非 CM 新形式，$p$ 在虚二次域 $K$ 分裂，且 $L(f_{/K},\xi^{-1},1)\ne0$ 才给两个有理 Bloch–Kato Selmer 群为零。紧接的讨论明确说权二、$f$ 有该域 CM 时相应的秩零蕴含可归于既知 Hecke 角色结果。取原形式和平凡角色，基变的 $L$ 函数含 $L(E_d,s)$ 因子；原两曲线有 $L(E_d,1)=0$，所以这一步付不出秩零前件。换成非平凡扭角色只能控制该扭。Theorem B 构造射线类域上的 Euler system，也未给平凡角色二次导数的水平非零。[原文](https://arxiv.org/html/2612.04472v1)。
2. A. Burungale、Y. Kezuka，*Rubin’s conjecture at the prime 2*，arXiv:2612.05177v1。Theorem 7.3，PDF p.19，证明其导子 27 曲线在 $K=\mathbf Q(\sqrt{-3})$ 反圆分 $\mathbf Z_2$ 塔中，精确阶 $2^n$ 的角色满足中央值非零当且仅当 $n$ 偶；Theorem 7.4 是该塔上相应 minus signed Selmer 群为零。这里给出了真正的无限角色非零，但系数素固定为 2，基底和曲线也明确不同。[原文](https://arxiv.org/html/2612.05177v1)。

## 与 #52 R39 的真正全奇模二次类比较

读了 [R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) 和 R37 的原文。设 $q=1+x^2+y^2\equiv3\pmod8$ 为 R39 的辅助素数，$n_q=(q-1)/2$，$p\mid n_q$ 为研究素数。R39 已用 Fuchs–Hsu–Rickards–Schindler–Stange，Acta Arith. 222 (2026), 371–391, Theorem 1.1 给避任意有限 $S$ 的筛族。未付的是这族里有某个原 $C_q\ne0\bmod n_q$。

- D. Kriz、A. C. Nordentoft，*Horizontal p-adic L-functions*，arXiv:2310.20678v3（2025-11-16）。§5.3，PDF pp.39–41，Definition 5.11、(5.31)、Theorems 5.13–14、Corollary 5.16。其 Kato 素数需 $q\equiv1\pmod p$ 且 $a_q(E)\equiv2\pmod p$。对两条原曲线，$q$ 惰于 $\mathbf Q(i)$，故 $a_q(E_d)=0$，而 $p$ 奇。这意味着 R39 的每个 $q$ 对每个这样的 $p$ 都落在作者称作 orderly 的相反一类。式 (5.31) 的 $r$ 次导数是 $r$ 个不同 Kato 素数上的一次指标乘积。Corollary 5.16 将起始的一个非零 Kurihara 数沿 orderly 素数传播；不能倒推某个 orderly 单素数的二阶系数。其引证的 5.13–14 对 $E[p]$ 还要满像。[原文](https://arxiv.org/html/2310.20678v3)。
- 同作者，*p-adic moments of L-functions*，Rend. Circ. Mat. Palermo 75 (2026), article 75，arXiv:2507.01836v1 Theorem 1.1、(1.7)–(1.9)。固定 $p$，沿 $L_N=\ell_1\cdots\ell_N$ 的递增长积求对角色的加权矩；常数可取决于形式和序列。其变元、权重和导数次数与 R39 单个 $q$ 在 $I^2/I^3$ 的系数不同。J. Lee、H.-S. Sun，*Dynamics of continued fractions and distribution of modular symbols*，JEMS 27 (2025), 3527–3582，Theorems D、E 及 §4.5（D 在刊本 p.3535，证明在 pp.3554–3555）。给有界分母有理数上的剩余等分布，对正比例整数模数存在适当 Dirichlet 角色的扭值结果。不能从任意分母的正比例直接交出此指定筛素族，也未得到指定离散对数二次加权和的同分母下界。[Kriz–Nordentoft 刊本](https://doi.org/10.1007/s12215-025-01365-8)；[其作者稿](https://arxiv.org/html/2507.01836v1)；[Lee–Sun 刊本](https://doi.org/10.4171/JEMS/1665)。
- 一个可直接核验的差别：在 $R=\mathbf Z_p[C_{p^j}]$ 取生成元 $g$ 与增广理想 $I$。元素 $(g+g^{-1}-2)^2=g^{-2}(g-1)^4$ 在每个非平凡复特征处取非零值，但在 $I^2/I^3$ 的像为零。因此只给所有非平凡特征值非零的结论不足以控制 R39 的系数。这个例子是群环代数说明，没有把它认作原曲线的 Mazur–Tate 元素。

## Hexagon、Zenodo、作者仓库及 Lean

本轮按两参数、秩二 CM、Sha 及水平扭值检索。Hexagon 的 2612.00109v2 固定 $L(E,1)\ne0$ 且研究循环扩域的不变部分；2612.00036v1 在变化二次扭中产生 25 阶类。Zenodo 23102070 v1 目前公开说明仍明列三个开放环节，文件受限，本次未获得受限正文。[Hexagon 循环扩域](https://hexagonmath.org/2612.00109v2)；[扭族](https://hexagonmath.org/2612.00036v1)；[Zenodo](https://zenodo.org/records/23102070)。

直接打开 openai/math 原始 CONTENTS.md（730 份稿件、375 族），并取 Lean 清单 blob `94045f5f34d8f2bdf8da17fca9a06632170efa14`。002 的完整 $q$-Selmer 余秩前件为 0 或 1，与两条曲线对每个 $q$ 均有下界 2 冲突；006 用变化的二次扭。指定 TomasOrtega/RH 提交 `a6ac91a412dcbaab31801355ec5707024a71bf65` 的 Main.lean（重新取得 blob `dbd5db70bc11b35f18fa5751216ab335321e7bfc`）五个陈述只涉及 Riemann zeta 与 Dirichlet $L$ 函数的指定复零点/非消失性质，陈述明细及 Statements.lean 的核验见上述 12 月 3 日 ShaPair 记录。本轮不调用这五定理，不据此添加任意 Hecke/Artin/Dedekind GRH 或 $p$ 进估值结论。[目录](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md)；[清单](https://github.com/openai/math/blob/main/lean/formalization.yaml)；[固定 Main](https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Main.lean)。

### Bachmann 的 Lean 定理与适用范围

母题 e3e96b8a 会话已于 2026-12-04 21:49 UTC 登记研究 Bachmann 行列式向 CM 标量迁移。本次增核作者仓库的终定理和实际 CI 公理输出。[母题记录](../../../rank2-sha-infinitely-many-p/HANDOFF-before-matrices-20261205.md)

Bachmann 的 *There are infinitely many non-Wolstenholme and non-Wieferich primes* 有两条分别的无限性结论。固定源代码提交为 f4299ce9096c29d65393aec86c31cfbd94ba0ac7。终定理断言满足 $p\ge5,\ p\nmid\operatorname{num}(B_{p-3})$ 的素数有无穷多，也断言满足 $p>2,\ p^2\nmid 2^{p-1}-1$ 的素数有无穷多。第二条只用底数 2。两条行列式非奇异引理均显式要求反证中选出的 $q=24m+1$ 满足相应坏条件。[终定理](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean) · [第一条的非奇异引理](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Main.lean)

该 CI run 46077929353、job 140769938642 构建通过。已读 2026-11-27 22:41:46 UTC 的实际日志，两条单独定理和合取终定理的三行 Lean 公理输出均为 `[propext, Classical.choice, Quot.sound]`。本次未另行本地构建。[验证脚本](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/Check.lean) · [构建记录](https://github.com/henrik3141/NonWolstenholmeWieferichLean/actions/runs/46077929353/job/140769938642)

该形式化没有保证共同子列或 $p\equiv1\bmod4$，也没有将 Fermat 商送到原两曲线的 Robert 局部 Kummer 类。Matsusaka 的有限节点法与 Lozano-Robledo 的判据沿用既有审计，后者排除高斯 CM 判别式 $-4$。[#14 既有审计](../../Astra-TwoSha-421b40c0-20261203/GAPS.md) · [母题既有审计](../../../rank2-sha-infinitely-many-p/notes/2026-11-12-inert-deformation-scope.md)


## 2026-12-05：BFKS小底数的精确原式接口

Bourgain, Ford, Konyagin, Shparlinski, *On the divisibility of Fermat quotients*, Michigan Math. J.59 (2010),313–328，DOI 10.1307/mmj/1281531459；[作者原文](https://ford126.web.illinois.edu/wwwpapers/FermatQuot.pdf)，Theorem1、第2–3页。最小正整数b使b^(p−1)≠1 mod p²，有b≤(log p)^(463/252+o(1))，对每个大p成立，不限密度子列，也不需要RH。根与文献代理均已读原文。

本会R14给该已刊输入的实际接口：同一个k_b与原Y、τ满足精确全轨道递推，公共κ保证跨不同cycle可以锚定；b的非Wieferich性质把求解分母赋值固定为1。由此用一个polylog次数除法核读取原CLS两数字。需要保留原J_r和实际节点，单独此定理仍不支付原迹的非零。选择较简BFKS指数，未重复登记后来小幅改进的同类指数。


## 固定definite周期的已刊输入核对

R16使用Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014), §2 (2-1) 的一般Waldspurger product公式与局部测度，不套用有额外Heegner条件的简介特例。根已独立读[原刊PDF](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) pp.2542–2543。移动Q与旧73的球面树积分在R16完整推导。BHKО 2408.13932v3 (3.9)之后的raw式仅作一致性核对；其水平非消失定理未使用。

另核Lapid–Rallis, Annals of Mathematics157(2003),891–917, Theorem1与p.892的GL2特例，[原刊PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf)。单位化平凡中心角色的cuspidal GL2中心值非负，直接适用原两个CM Hecke因子，故给R15 faithful谱非负；它不提供整数平方根或目标估值上界。

## R17 的实际外部输入核验（2026-12-05 01:14 UTC）

正式Dirichlet GRH这次已调用，不再是仅列书目。指定Tomas a6ac91a412dcbaab31801355ec5707024a71bf65的extracted/lean/src/Main.lean与Statements.lean，blob dbd5db70bc11b35f18fa5751216ab335321e7bfc、1cd1bce93344065936b2b392b23306254e0785ef，给任意复Dirichlet角色临界带零点及配套半平面非零陈述。Rubinstein 3f4ae74ead6ece45cc34693d6e8158d3d9bafc9b的axioms.out五项均仅标准propext/Classical.choice/Quot.sound。homeowmorphism原发布树40e56bab026552e089d7afcfeff08d2defb9c005与Tomas指定目录的src、lake-manifest、lakefile、lean-toolchain四对象完全相同；其dfb571ff830b527224f1af09b00c7cccfc3b7ab3的verification/RESULTS.md明确核验冻结树。本会亲读和逐对象比对，未冒称当前环境重编。

LLS采用修正稿arXiv:1309.3595v3（2016-12-08提交），p.2 Th1.1(2)：q≥3000且无小于log²q的素因子时，每真子群遗漏一个≤log²q的素数。q=p素数自动满足额外前件，因此短素底生成Fp×。已刊Math.Comp.84(2015)2391–2412，DOI10.1090/S0025-5718-2015-02925-1；corrigendum10.1090/mcom/3261。不用旧稿其他定理的旧常数。

R17正文提供精确固定提交链接、公理记录与推导。这里只调用普通DirichletGRH，不调用一般数域/Artin/椭圆曲线GRH；LLS亦不提供原CLS非零。#86 R34/R35已直接引用。

## R18的已刊精确输入

重新亲读Cai–Shu–Tian ANT8(2014) §2(2-1)，其任意中心特征版本的条件ωΠ·χ|A×=1满足；其β_v归一完整保留primitive central factor。Schmidt Some remarks on local newforms for GL(2), §2.4 (51)给一支分歧一支不分歧的Kirillov新向量1_{v(y)≥0}μ_unr(y)|y|^(1/2)；73局部取消在R18内直接积分证明。Tunnell Invent.Math.72(1983) Th3 pp328–329给L(E_d,1)=a(d)²β/(4√d)、β=∫₁∞dx/√(x³−x)、a(3)=2，故√3L(E3,1)/Ω=1。未以BSD秩零猜想求此数。原#53 R17固定b1a09ed1的raw积分坐标与所有p^a条件逐段核对；只是原I³包含，不给非零。精确网址、群环证明和所有固定例外在R18正文。


## R32 全阶比较实际采用的已刊同p结果（2026-12-05）

T. Finis, *The μ-invariant of anticyclotomic L-functions of imaginary quadratic fields*, J. Reine Angew. Math. 596 (2006), 131–152，DOI10.1515/CRELLE.2006.056：出版社确认已刊，但本轮其全文未取得；不凭摘要套精确因子。不要与同年Annals的异素数整除定理混淆。

实际引用M.-L. Hsieh, *On the μ-invariant of anticyclotomic p-adic L-functions for CM fields*, J. Reine Angew. Math.688(2014),67–100，[作者已刊清单](https://www.math.ntu.edu.tw/~mlhsieh/research.htm)、[作者2021-08-19修订原文](https://www.math.ntu.edu.tw/~mlhsieh/research/VMUv3.pdf)、[arxiv1112.1574v3](https://arxiv.org/pdf/1112.1574)。root直接核Theorem A/6.5、局部μ定义、(4.16)与Prop4.9；作者明确指出虚二次情形由Finis先证。本会补篇完整支付其branch与原F的周期、Gauss、old Euler和固定translation，得到原μ=0。该定理未给变化研究p的λ≤3，故不解决本题无限非消失。

反圆分全阶比较的δ偶性用T. Dokchitser–V. Dokchitser, *On the Birch-Swinnerton-Dyer quotients modulo squares*, Annals172(2010),567–596，[原刊PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)，Theorem1.4（p.568）明确对所有E/Q及所有p证明p-parity；不混用Theorem1.3中的Sha有限前提。本会已登记两原曲正号、秩2，因此通常无限的δ为正偶数。

BHKO arxiv2408.13932v3的split同p公式只作出处比对，未找到已刊证据，本轮不把它作为未经完整内证的输入。R32环类谱与R34正化的证明使用已刊Lapid–Rallis；所有高层估值改由上述Hsieh实际比较及Weierstrass直接推出。
