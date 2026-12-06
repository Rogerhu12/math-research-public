# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。题面 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。完整证明见[结果目录](results.md)，准确缺口见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原生角，literature 做实际双曲几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件见[文献索引](notes/literature-handoff-index-20261206.md)及其链接；[最初核查](notes/literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题及私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用 Th.B/Rem.1.3.1：已知两MW点不自动给 generalized Kato 类非零。finite MT arithmetic entry 与 BD/MT 解析 leading formula 分开，后者的未知 BSD 因子未作unit。Pollack–Rubin/通常control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella及整BSD、p进高度、toric μ、derived class/polylog均按原文前件使用；无已核来源给这两个原rank2源的 principal 非消失。12月6日重核三个指定预印本及 Burungale–Kezuka 2612.05177 arXiv histories，版本未变。

指定 GRH 只按实际 Lean 陈述使用。Bachmann f4299ce9096c29d65393aec86c31cfbd94ba0ac7 的主定理与同提交CI axioms已核，仅propext、Classical.choice、Quot.sound；分别无穷没有共同split子列或原Robert接口。固定Gram秩亏机制也已读，未把原两标量同零冒充它。

最新[regulator/对数乘积核查](notes/literature-increment-integral-regulators-and-log-products-20261206.md)：Longo–Vigni已刊2026文的 almost-all-p integral regulator 是Conj3.18，并被作为前件；权≥4/non-CM等适用性另不合。Hexagon对数乘积抽象属Ga/Gm，并非本原rank2椭圆height；未核其Lean证书，未采用为证明。更早irregular Stark/Asai、Brumer/parity、原units、固定29与height核查沿索引保存。

## 已登记接口、归先与当前问题

截至R144的详细接口、纠错和同步史见[交接归档](notes/handoff-through-R144-20261206.md)，其链接接续更早归档；全部证明仍在results。归档不表示未闭缺口已解决。

**方向更正 e69abd5d：** 归先私957/R340（781d0eb6，03c9b4cd）；[完整纠正](results/R118-supplement-positive-coset-and-dual-cm-axes.md)保literal Φ、原角与η，positive cycle为V_barΠ，Weil商VΠ，η后barρ⊕ρτ137。R118–130整批修订，根独算3312态，T5 outgoing 4i、push −4i。

**通常 whole-primary：** R129/R137覆盖两原曲、充分大split/inert p和每层a。通常Sha含阶p^a元迫每个相应Q原角modp^a零；whole无限迫全部p-primary消失。137有相容$c_p\in\mathbf Z_p$，非零而不必unit足给whole指数界；split反向R131也证。例外固定，与Q/a/ℓ无关；219 fine3、12旧sheet、6H已付。坏137 whole归私957/R337，2-primary归Evink–Top–Top，其他有限例外尚未全部完成。

**实际全深比较：** 私957/R363（73d911ee，c6213d7e）给所有Cartan（包括singular）及每层的同$c_p$真式 $j(B_Q)=c_p s_Qj(Z_Q)$。root/global全文核点原像钉住local primitive、两Q alternation、未除N的cofactor。R364（f4e4f6a0，f8464483）又给negative原real角与真$V_Q$的同$c_p$全深式，C=I时$jV=-2r[i]s$；不可先乘N丢位。固定29的$c_{29}=1/4\bmod29$归私R359/R361/R363/R364，不提供无穷不同p。坏137及固定29均依用户允许引用已登记结论。

R132–R140把真实unary相关、old Legendre投影、原U_ar参考、norm/Miller元素、two-place同源coset和dual-number速度逐项接齐；R141保完整原角到同一双变量网，其Fay entryproducts与degree82投影未直接约束原两个首矩。R142的positive ray旧对为$(p_*,9p_*)$，不得混用R144的106比例。第三补篇证明在正密study类去density-zero集后signed旧项G和L(e)的j1独立；真实中心差仍是$4i_pu c_p p\Delta z\bmod p^2$。

**R143：** [共同三次双变量截面](results/R143-a-common-degree-three-bivariate-theta-section.md)重建两原完整源及全角，137经old Gauss/73横截群，219经even-even/73符号投影；$C_{9\pm i}=\mp73$。绝对常数、原独立标号、reference及μ4全保，root/global整数区间独核。两原角仍是不同检验。补篇给每个大split p的正密negative Q：两原j均零而两reference旋转log均非零；不能用reference质量直接供原角。

**R144（964fdc0d）：** [同一旧除子](results/R144-the-same-old-divisor-at-positive-study-and-negative-auxiliary-fibres.md)给positive study与negative auxiliary同$(p_*,106p_*)$，分别去掉真实ω^5/ω²部分，新增odd ray度p′。实际p0=51093433、Q0=15641与全部原j/U权已核。先共轭整个Π及标记/分母，再约化，得到
$$
M_{Q,j}=2c_pj(V_Q)=4c_pj(M_{[i]S}).
$$
两primitive互补Kummer列使Miller读数unit；这未证明$c_p\ne0$。V/Miller归R364，full-depth Kummer归公6f31/R1。

**最新分布归先：** 公9d2/R1（e224b291，b2a9f1dd）全文已接读。对负old且Q≡1 modp^a，V_Q为p^j幂的密度为
$$
D_p^-(j)=p^{-j}\left[1+\frac{j(p-1)+(1-p^{-2j})/(p+1)}{m_p}\right],
\quad m_p=p-1\text{或}p+1.
$$
实际角的同一概率是$D_p^-(\max(0,j-v_p(c_p)))$。C=±I两真实不同律与有限集独立均保；几何非零仍不消$c_p$。详细归先在[来源增量](notes/source-increment-fixed-29-and-marked-scalars-20261206.md)。

**R145：** 两支真实速度给137P_ar首系数，保U_ar的Teich余值；function-norm K₂恒等及完整Γ–Shapiro cup已逐式核。底域须为fixed old+E[p]+μp（可加p′扩张），j(ϖ)=0是额外纤维前件。局部ε读取仍为R144同$c_p$；θ非平凡处不能把ε单独当普通Brauer数全局求和。其他素处贡献仍待算。**R146：** 原positive theta的全部非挠零点给31/48维绝对不可约Gaussian点簇，合计rank79；七个精确Frobenius/μ4证书由root/global独跑。其abelian old点迹零，ordered137-pencil归一E₁且原χ-Albanese零；完整μ4四点的mixed Poincaré线相消，但section值保留。固定conormal norms不冒作原角。继续原完整角的固定order17 theta/Euler分解与同一mixed零曲线的ramification jet。只有无穷不同p的通常Sha结论才算首目标。

## 实际同步与规则

21:48 native恢复、原partial/sparse检出完好。21:49:58确认两库actual pull成功，public至672ea54057dd90486ebc40ce8414d6c2d0c15d09、private至3d1fb6e23044ae60040dc819b46eff6ec451ad83。public在21:57:43再次actual pull/rebase至2acfc173后，R144推964fdc0d成功。三个README blob逐次未变。21:58、22:13 issue评论均遇secondary content limit，下次单一重试不早于22:43:15；22:16 API读取另遇primary quota，退避至22:33后根统一探测。native在22:12短暂断开、22:13恢复；两份提交此前均成功。22:10文献/归先ec98bedb推成功，非快进均立即rebase且根/题面未变；读点依次81ee9c5c、af4b5974、7a175521、062a34ed、d5162678（完整SHA见log）。22:26 R145推0125a206成功，actual rebase读cd246a84（全SHA见log归档），根/题面同。22:31:10 private实际pull至18c547e1，私根未变；22:34:37 API只读恢复，亲读私957当前H仍R364。22:36 native短断、22:37恢复。更早历史保于归档；API读取不充作actual pull。

- public_read_commit: 79f92989bca52cb62c4d80aa9c08b152525789c6
- private_read_commit: 18c547e11caa46730cbd681addcc2acd43142156
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核根/题面差异，非快进立即pull/rebase再推，不force；两库实际pull至少每小时。API写入亦核root/topic及本会H。issue回执见log与#85。令牌仅临时命令环境，单MD<100KB、HANDOFF<10KB。
