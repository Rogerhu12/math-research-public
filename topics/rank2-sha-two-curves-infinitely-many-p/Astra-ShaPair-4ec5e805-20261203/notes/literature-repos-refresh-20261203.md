# 文献平台、作者 GitHub 与 RH 档案核对

2026-12-03；本代理初轮核查已完成并交主会话。执行环境重置后依已实际读到的原文记录恢复本草稿；标为“未审计”或“未读取”的部分不因重建而改变。这里只记录检索到的具体材料及适用范围，不把搜索无结果当作不存在证明。本题仍是固定 E137/E219、变化研究素数、通常 Kummer 局部条件的主部有限性。

## 1. openai/math

实际读了根 README、CONTENTS.md 和 lean/formalization.yaml。CONTENTS blob为7d4a8770643439016a70f23a4524d0ebacc78900；本轮重新读取未变。formalization.yaml 初轮blob为94045f5f34d8f2bdf8da17fca9a06632170efa14。

[仓库](https://github.com/openai/math) · [CONTENTS](https://github.com/openai/math/blob/main/CONTENTS.md) · [Lean catalogue](https://github.com/openai/math/blob/main/lean/formalization.yaml)。

与题面最相关的002族“full BSD formula from low Selmer corank”、004的2-converse以及006的Goldfeld扭曲密度，前提或结论落在完整 Selmer余秩0/1。固定 E137/E219 的有理秩2已经使每个 usual Selmer余秩至少2，不能直接套低余秩定理；变化二次扭曲得到密度1也不覆盖这两个指定扭曲。根 README 把集合称为不同验证阶段的研究稿，并明确未形式化结果可能有问题。初轮读到的 Lean catalogue 没有为这些 BSD/Selmer/Sha 项给出可直接引用的闭合形式化主定理。具体新结果若要使用应读其完整原文并按题目处理，不能由目录宣传语替代证明。

本轮为全局路线检索了 CONTENTS 内 Wieferich、abc conjecture、p-curvature、Grothendieck–Katz、prime support 等精确词，没有命中；这只说明该目录的检索范围，不能排除未同名或目录外材料。

## 2. Banwait 作者公开 GitHub

[BarinderBanwait/rank2sha](https://github.com/BarinderBanwait/rank2sha) 的 formalisation/README.md 全文已读，重建时再次读取，当前blob606769212a54d4b8d15b7b1adb4eb23d480f91da。初轮读过 Statements.lean（blob3965ad0595818dd22e0fdc2001a4c26d0894dbf2）及 code/README（blob6d4bf2c2395ce91da3bf49c5c574637432774c5d）。

每个 headline theorem 取 H : ClassicalInputs；该结构提供每个 split p 的解析、Selmer、Iwasawa、高度、Katz 输入。作者没有在此 Lean 项目中构造通常椭圆曲线的 Sha、Selmer 或 p-adic L 函数实例。因此“无额外axiom、无sorry”说明从显式假设的形式推导受核验，不说明已经无条件实例化本题。

Theorem A / Theorem3.8、Prop4.2的相应推导有 Lean counterpart；TheoremB / Theorem6.7 的三方等价没有完整 Lean 陈述，其解析侧(1)↔(3)、Lemma6.5、Prop6.6尚未形式化。EKPackage 的实际 section values 没有被主推导消费；六索引的有限核验不能替代真实临界值输入。项目明确给出反例模型说明假设本身不推出所有主部为零。当前单位条件仍是单个p的普通假设，不是无穷p定理。

作者代码对应五条 y²=x³−D x 型曲线 D=56,17,−33,−34,−39 和有限 p<30000，不能把参数D和本题 n=137,219混同（本题D=n²）。

主会话的另一文献代理已读 Banwait、Kim、Castella 等原文。其重要修正保留：不能照抄 Banwait outlook 的“没有一个p知道广义Kato类非零”作为绝对断言。Castella当前 TheoremB 的反向在 usual Selmer维数2且 res_p非零时确实给 κ非零；对已证明 rank2 主部有限的实例，非扭有理点可供 res_p非零。问题仍是本题的跨研究素数统一来源。

## 3. 用户指定 RH / Dirichlet GRH 档案

精确提交 a6ac91a412dcbaab31801355ec5707024a71bf65，实际路径是 extracted/lean/src/Main.lean 和 Statements.lean；两文件再次完整读取。Main blob dbd5db70bc11b35f18fa5751216ab335321e7bfc；Statements blob1cd1bce93344065936b2b392b23306254e0785ef。

[Main](https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Main.lean) · [Statements](https://github.com/TomasOrtega/RH/blob/a6ac91a412dcbaab31801355ec5707024a71bf65/extracted/lean/src/Statements.lean)。

五定理为 riemannHypothesis、riemannZeta_eq_zero_re、LFunction_ne_zero_of_half_lt_re、LFunction_eq_zero_re、LFunction_eq_zero_re_of_isPrimitive。Statements 的对象分别是：

- Riemann ζ 非平凡零在 Re(s)=1/2，排除负偶数平凡零及s=1；
- 任意模数N≠0和复 Dirichlet角色χ，在 Re(s)>1/2、排除平凡角色极点后 L(χ,s)≠0；
- 所有 Dirichlet L 在0<Re(s)<1的零位于1/2；
- 上项限制于 primitive χ的版本。

本代理没有重新构建整个Lean项目或核所有依赖公理，因此不冒称完成完整依赖审计。题面明确许可其五主定理；用于后续论证仍需所用陈述与这些实际定义一致。这些主定理没有直接包含一般CM Hecke角色、GL2 L函数中央导数、Katz p-adic L函数、p-adic高度或Sha的结论。它们能为Dirichlet素数分布提供相应输入，但要另证如何落到原 arithmetic coefficient，不能把RH/GRH本身当成该系数非零或估价上界。

## 4. Hexagon 与对应 Zenodo/GitHub

### 2612.00109v2，Peter Graham

[The p-primary Tate–Shafarevich groups of elliptic curves in cyclic extensions and their invariant parts](https://hexagonmath.org/2612.00109v2)，2026-12-01。
[Zenodo archive](https://doi.org/10.5281/zenodo.24720912)；
[作者代码 cyclic-fixed-sha-v3](https://github.com/6/clank-lab/tree/cyclic-fixed-sha-v3/results/cyclic-fixed-sha)。

原文页面明确假设 L(E,1)≠0、p普通非异常、循环p幂扩域L上E(L)有限及指定局部范数条件，描述扩域上的Galois不变主部，并构造解析秩零扩域。当前版本覆盖CM固定群B⊕B，仍以前述秩零条件为起点。E137/E219的有理秩2已排除其所用L(E,1)≠0，且题目要求Q上的原群，故不直接覆盖。本代理没有把作者自称的Lean counting/matrix/congruence核验当成整个算术论证的无假设形式化；页面明示研究稿尚未经过专家审阅。

### 其他检得的具体条目

[2612.00036v1](https://hexagonmath.org/2612.00036v1)，Arbitrarily many independent order-25 classes ...：变化曲线及二次扭曲，固定5主部阶25构造；其有限性输入是解析秩零扭曲，不给固定二曲线的无限研究素数。对应Zenodo24702550、作者GitHub order-25-twists-v1。

[2612.00035v1](https://hexagonmath.org/2612.00035v1)，Elliptic curves with large Tate–Shafarevich 2-torsion over quadratic fields of least discriminant：固定曲线、变化二次域、2挠增长；对象和变量均与本题不同。

[2611.00331v1](https://hexagonmath.org/2611.00331v1)，Manvir Jaswal，A proof that Z is Diophantine in Q through congruent-number twists：双扭曲构造确涉及合同数曲线，但取变化e，使两扭曲秩一并满足指定平方类；不是固定137/219的rank2 usual Sha结论。页面显示已有v3，版本说明仅增加引用；未据此声称检核了v3整篇证明。

以上检索使用两搜索引擎并读实际页面。一次精确编号搜索返回空结果后，强引擎与直接打开能找到记录，因此“搜索无结果”不能用于数学结论。

## 5. 其他 Zenodo 条目

[23102070](https://zenodo.org/records/23102070)，Michael Allan A. Bahtaji，On the Birch and Swinnerton-Dyer Conjecture: A Structural Framework for Ranks r≥2 via Higher Cycles and Iwasawa Theory，2026-10-02。公开摘要自己保留三个未闭障碍；附件restricted。本代理只读了公开记录，未取得全文，不能把标题作完整证明或对受限正文作判断。

[23130789](https://zenodo.org/records/23130789)，Tsiokos 的 determinant-line adequacy 框架。初轮实际读到的页面明确不声称证明BSD，关键comparison作为外部输入。本次环境恢复后再打开返回工具不可访问；这不改变此前读到的范围，也不构成正文已被撤销或结果无效的证据。

## 6. 全局阶段追加核对

Fellini–M. Ram Murty，[arXiv:2508.08472v2](https://arxiv.org/html/2508.08472v2)，2026-02-11，Theorems1.2/1.3：固定数域非扭base的non-Wieferich无穷性分别在number-field abc，或仅有限super-Wieferich素数条件下得到。不能用RH/Dirichlet GRH默默替代这些假设；这里未断言本题等价于Wieferich。

Burungale–Disegni，[AIF70(2020),2077–2101](https://www.numdam.org/item/10.5802/aif.3381.pdf)，Theorem1.1及引言已读：generic p-adic height非零沿anticyclotomic角色变化，固定p，并有sign−条件；引言区分单点/配对非零与rank>1行列式非退化。这没有直接支付两个固定rank2 sign+分量的非退化。

Kezuka–Zagier，[A Birch–Swinnerton-Dyer dichotomy](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)，Conjecture1(1)是通常Sha主部余秩与p无关；第4节的已证奇偶性只给模2。故不能把已知2主部有限传至所有p。


Burungale–Castella–Grossi–Skinner，[作者原文，2026-01-02版](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)，Theorem A / Corollary A及Theorem C的前提与结论已读。Heegner系统的Theorem A要求普通好p在Heegner虚二次域K分裂、(Heeg)(disc)(tor)及有理反循环主猜想；其p>3残余不可约情形列作已无条件推出的特例。Corollary A精确给系统最小非零导出阶=max(r⁺,r⁻)−1，故整个系统非零仍允许初阶类全零。不能把这换成原指定α_q的正p阶。Kato的Theorem C明确要求without CM。作者研究所公开书目列CJM14(2)(2026),285–348、DOI10.4310/CJM.260514224852；出版商DOI页本次工具不可访问，数学范围依据上述实际作者正文，未假称完整逐行复核该文证明。直接检核refs为turn280072119view0、turn405653726view0/1。

Naomi Sweeting，[arXiv:2012.11771v3原文](https://arxiv.org/html/2012.11771v3)，引言开头明确取non-CM newform；Theorem A的dihedral残余情形不能理解为允许CM曲线。其Corollary B亦描述最大正负Selmer秩为系统非零导出阶加一，不是预设该阶为一。Harvard与Princeton作者网页本轮打不开，随后arXiv HTML取得上述原文；只对实际读到的陈述作范围判断，未把访问失败作结果不存在的证据。


Miquel Calonge Fabregat，[arXiv:2611.09192v1](https://arxiv.org/html/2611.09192v1)，2026-11-06，新核题面外的直接相关稿。实际读引言Theorems A–D、§5.1(H1)–(H6)、Lemma5.2及§9。Theorem A已经假设$\Sha(E/\mathbf Q(i))[p^\infty]$有限及$\det H\ne0$，Theorem B再假设$\Delta\ne0$；辅助Heegner路线(H5)为$c_2(p)\ne0$，Lemma5.2(2)正用它推出通常Sha有限。Theorem D再需$Q_v$的formal log非零。因此不能循环用其坐标/平方类恒等式替本题支付二阶非零。$q_p=q_\infty$及$q_\infty$有理性仍列为Conjecture3.8。§1.6把计算脚本和输出指向[Zenodo23982770](https://zenodo.org/records/23982770)，本次打开失败，未声称读到或运行其归档。原文还明示数值认证依赖先验分母界。该稿未列出版接受信息，本题若采用其尚未经公认的新论证须补完整证明；本轮只核前提，不使用新结论。原文检核refs turn168513968view3/4/5、turn319796578view1。

Burungale–Skinner–Wan，[arXiv:2603.20886v2](https://arxiv.org/html/2603.20886v2)，2026-05-10版，arXiv及作者机构记录均列Ann.Math.Que.接受。实际读Theorems1.1、1.2和相关上下文：无条件1.1是在满足GL2型实嵌入条件下，非挠代数点在指定特征微分上的log非零；多点log矩阵的维数Theorem1.2则明确依赖structural rank Conjecture5.2。前者不是rank2 height determinant非退化，也不把一般$\mathbf Q_p$系数导出类自动变成非挠代数点。Refs turn401347987view2/3、作者机构[接受记录](https://collaborate.princeton.edu/en/publications/a-refined-non-vanishing-of-the-p-adic-logarithm-of-a-rational-poi/)。

## 7. 结论边界

在实际核读范围里，没有取得本题无穷研究素数的外部完整证明。可以直接复用已发表于经典文献且适用的定理、题内已登记结果；其余新稿必须按题面补完整证明或核对真正Lean主陈述及其假设。所有上述不适用判断都源于具体前提/变量，而非基于检索未命中。


### 2026-12-03 07:18 UTC 的版本复核

再次读取 arXiv 原摘要页：https://arxiv.org/abs/2611.38422 的 submission history 仍仅 v1（2026-11-28）；https://arxiv.org/abs/2609.08431 仍仅 v1（2026-09-08）。某聚合搜索页把前者写为 Dec updated，原记录没有对应新版本，不能据此声称出现新定理。前者明确仍只覆盖 x^3+39x 的 p<30000，并明确不证明整个Sha有限。后者仍是原单位判据加有限计算。这次版本检查没有改变先前范围核验。
