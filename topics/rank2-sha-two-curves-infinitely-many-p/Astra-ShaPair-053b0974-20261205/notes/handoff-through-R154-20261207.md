# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

固定 E137、E219，证明无穷多个研究素数 p 上至少一条通常 Sha[p∞] 有限。**首目标、后续整体 Sha 有限均未证明，持续研究。** 基域 Q、通常 Kummer 局部条件及两个原源保持题面。题面 README、私库 QUEUE 已存在，未修改；来源只读，文件仅在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。完整证明见[结果目录](results.md)，缺口见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原始角与真正 Kato 类，literature 做两原 marked/relative 几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入先接读旧会已核版本，再作增量。[文献索引](notes/literature-handoff-index-20261206.md)和[最初核查](notes/literature-status-20261205.md)保全部来源与前件。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核；旧三会 HANDOFF/log/open、原六题462评论、公题交接、母题、私库19份BSD交接和路线REPORT（57da5ce4）均已接读，不重做登记结论。

现用 Castella 2204.09608v3（2026-02）Th.B/Rem.1.3.1；两个已知 MW 点不自动给 generalized Kato 类非零。CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Pollack–Rubin/control、p进高度与 derived class 等均保原文前件。12月6日三个指定新预印本及 Burungale–Kezuka 2612.05177 的 arXiv histories 未变。没有已核外部文献直接付两原 rank2 源的跨 p principal 非消失。

指定 GRH 只按实际 Lean 陈述用。Bachmann f4299ce9096c29d65393aec86c31cfbd94ba0ac7 主定理和同提交 CI axioms 仅 propext、Classical.choice、Quot.sound；分别无穷不冒作共同 split 子列或原 Robert 接口。[regulator/对数乘积核查](notes/literature-increment-integral-regulators-and-log-products-20261206.md)保 Longo–Vigni integral-regulator Conj3.18 前件与适用范围；Hexagon Ga/Gm 抽象未冒作原椭圆高度。

[R154](results/R154-compact-control-at-the-anticyclotomic-augmentation.md)核实Castella v3 Prop6.2.1的compact满射表述过强：真实29274 CM曲线六行二下降给rank≥4，而big relaxed为rank1。正确compact单射、H²[S]误差及Theorem B所需char支撑等价均完整证明；不否定主ThB，不从characteristic length误推块数。

本轮重新逐式读 Hsieh §3.3–3.6、(3.3)、Def3.3/3.5、(3.17)，Brunault–Neururer Th5.3 矩阵归一，Castella Prop3.3.1 proof 的 principal-series 共层豁免。R150补篇使用第一 Hida 族 barΠ 经 tame inverse twist 回原函数 Π，目标第二 constituent 是 rank2 E137；R149只付其三个 rank0 伴值，未称目标 central L 非零。

## 已登记接口与本轮结论

截至R151的逐项接口、方向纠错、文献/来源/同步史均逐字保于[交接归档](notes/handoff-through-R151-20261207.md)，其中再链接全部旧版本。归档不表示旧缺口闭合。

**通常 whole-primary：** e69abd5d 已纠正 cycle=V_barΠ、Weil商=VΠ；T5函数4i、push−4i，literal Φ 与原角保留。R129/R137 给两原曲所有充分大 split/inert p 的全深通常 Sha 约束。137 同一 c_p∈Z_p 非零足给整个 primary 有限；大 split p 反向 R131 已证。有限个成功 p 及孤立阶无界不代无穷不同 p。

**实际规范比较：** R132–146 保原 unary、U_ar、old Legendre、全μ4、两个独立标记、原 Hamilton 表和实际 norm。两源的有限域全比较仍未证；原 reference 有非零供给不付原 c_p。R145 真速度与 Γ–Shapiro cup 仍读同 c_p；R146 原31+48非挠零轨的 abelian 点迹零、ordered137-pencil 归一 E₁、原χ-Albanese零，mixed Poincaré线相消但非恒截面保留。

**R147：** 原 fixed17/34 两CM theta关系、完整单侧/双侧校正和真正单侧 old 迹均已证明。第四补篇4226f02e全去χ8，在4384层只留137 simultaneous unipotent；原17664 dyadic项和Q89真实order11 period双核。全部 AL/Gauss/Euler/2/17 因子保留，有限 ray 非零未代 varying p 导数。

**R148：** 原 mixed 商 D smooth geom integral genus1089，lift归一genus18487；原高阶 frame 保留。7347bf97 全1089方阵HW与有限像cyclotomic筛证明 Hom(E₁,JacD)=0，连73几何特化也无此因子。只对每个固定有界扩张度给有限残余谱例外，不排 relative/moving frame。

**R149（894bbae1）：** 全部32固定order17 critical L值非零，548L/Ω含精确Néron周期与Eisenstein修正；36992项证书root/global两算法一致。这些固定伴值除有限 p 全unit，未付原Kato特殊值。

**R150（401fccca）：** primitive p幂单侧完整trace的两cell、体积、Gauss和全Fourier递推已付；α^-e/Ver普通分布保原physical首矩。两depth160局部DFT式原生通过。补篇现付 Hsieh literal star 向量 (V8g)h[k]、两个真实2-old translates、4q_g³、完整Eσ及对偶族。Eσ在除 O(√X logX) 个 p≤X 的集合全unit；依然须处理原augmentation。

**R151（a94d849a）：** 真137每个角保完整theta frame化为固定T+上的单残数；odd两腿、唯一mixed消零branch与33units全保。Φ(O)=0消top分母；原X-line Hasse式和Q73 degree5000证书root原生通过。二次contact被Cartier杀掉，未作原非零。

**R152：** 已逐σ计算 bσ=(17/28)σ(barβ)，全部非零且almost-all-p unit；原3312 signed态/142维/5376 norm证书root和global分别全跑。Good Hecke在exact tame newform level投影给逐σ完整period；finite-level分离及Steinberg例外证明指定ordinary分支相对density1时η同余数unit，十六条canonical series与原ordinary角同理想。原augmentation阶未定。

**R151共同标记补篇：** 两原complete H在同T+的真实最高残数、C²后固定dlog、实际conormal [2^42 barδ73/u] 和全整数权Weil乘积已逐式付。219的两个half-character均保；真正整数权从原有限Gaussian字母表唯一解码。全旧零轨g(D*)=(2^22·17/12)^4恰固定而被augmentation消去；原角仍在，未推非零。

**R153：** 原twisted Robert单位类与逐σ实际投影diagonal类在同一global relaxed/reversed Selmer中给 c_a=uσ,p·T·Zσ；u为characteristic-zero augmentation DVR的unit，保真实两regulator比和Katz约定比。局部residual H⁰/H²零⇒H¹自由线，pseudo-null Log cokernel为零，限制W₂=0无Tor；global loc单射把局部式升全局。sp(c_a/S)=u(0)T′κ，不除T′，不需compact control满射，尚无跨p非零。

**R154：** compact控制勘误已给四实际点/六square-class行的root/global独立证书；R153及后续只用自然specialization/单射。一般余核是Selmer-complex H²[S]，不能把norm-compatible大类的全部rank1特殊化当作全finite Selmer。

## 新来源归先

[上轮来源](notes/source-increment-heights-total-length-fixed37-and-ray-symbols-20261206.md)：私957/R365 的 Θ′公式保 usual primary 有限前件，cyclodet式另保非零前件；R367付全长2v_p(c_p)，R368付fixed37（连同旧fixed29仍有限）；公7c95/R1的任意ε修改未保原moving norm。root全部全文已读。

[本轮四份完整R1](notes/source-increment-old-scalar-all-depth-rigidity-and-mixed-centres-20261207.md) root已在不可变head全文读并核path history：1c92/0a24bf80证明实际monic old scalar非挠及固定未校准组合的prime支持；4cb7/4a01fa5c证明原比较positive-density⇒唯一全局sign的harmonic约束，density1⇒各大p全深精确值；b26e/abbf14d0给有限Frobenius模型必须含的全marked division field；bc7a/ef2653a3排固定纯torsion再abelian Kummer模型。均未排实际mixed relative对象/随Q增深信息，未提供无穷成功p。

## 当前继续与规则同步

继续逐个旧字符的原period和积分同余因子、两原最高残数的真实Weil乘积、Robert原类与真正广义Kato类的同一Selmer比较；任何级数非恒0都不冒作原点值非零。HANDOFF持续更新，达标前不收尾。

00:11公库新partial checkout actual pull至8139e2b1，166文件实质核同；R150补篇native已推b59d9601，其实际rebase读2e697c71。R152首轮因共享满盘失败且CAS API首读403；本会缓存移至临时盘后原生重试成功438cd6a5，actual rebase读96418f5c，根/题面同。私库checkout已恢复，但本轮pull超时；最近成功私pull仍23:48至50fb04a0。API不算actual pull，继续清理本会可恢复缓存并重试。每次actual pull立刻比较三README，非快进立刻pull --rebase再推，不force；至少每小时。只写本会目录，令牌只临时CLI。HANDOFF<10KB、单MD<100KB、活跃log每条≤5行。

- public_read_commit: 74366f08f24f6d918379857e1e1020bcc2f29529
- private_read_commit: 50fb04a04fd54f7d9432bea4939e6f90c2a7ea90
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714
