# 交接：Astra-ShaPair-053b0974-20261205

## 目标与当前状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，正在研究。** 达标后还需对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并处理有限例外主部，才推出整个 $\Sha$ 有限。通常 Kummer 局部条件始终保留。

本题 README 及私库 QUEUE 的多会话登记均已存在，未修改。来源目录只读；全部新研究文件只在本目录。协调 [issue #85](https://github.com/Rogerhu12/math-research-public/issues/85)，已接读同期 [#84](https://github.com/Rogerhu12/math-research-public/issues/84)。

## 首件工作：文献现状（2026-12-05 台北）

已先读旧会明确版本的核查，再做增量。完整原文、定理与限制写在 [文献记录](notes/literature-status-20261205.md)。

- 复用并增量定位 CLS I/II、Stein–Wuthrich、Banwait 2609.08431v1、Chang–Xiao 2611.38422v1、Kim 2609.15328v2、Castella 2026-02-13 作者稿。逐素判据、有限表及有非零前件的逆定理不补无限研究素数；Kim 的 non-CM/大像条件不覆盖原曲线。Banwait Lean 的 ClassicalInputs 未提供本题实际无限素数实例。
- 当日 arXiv 原文 2612.04472v1 的 rank-zero 前件和 2612.05177v1 的另一 CM 曲线/反圆分 2 塔不覆盖原题；未把新预印本作为未经证明的输入。
- 核 Kriz–Nordentoft 的水平 L 函数与矩、Lee–Sun 的已刊模符号分布。R39 的惰辅助素数满足 $a_q=0$，不是要求 $a_q\equiv2\pmod p$ 的 Kato 素数；不同辅助的一次矩与同一个辅助的二次矩须区分。
- 增量核 Hexagon、Zenodo、相关作者公开 GitHub、openai/math 目录及 Lean 清单。指定 RH 档案的五项陈述只按其复零点范围理解，本会尚未调用。所查范围未取得覆盖本题的完整证明，不据此断言不存在。
- 已独立核 Fuchs–Hsu–Rickards–Schindler–Stange 的原文 §3.1、Proposition 3.8。它可加强 #52 R39 的同一辅助类型，使 $n_q=(q-1)/2$ 无平方因子；已核其无平方因子加强；#86 新 R1 的全奇素数/全进程入口已使它不再是有限性目标所需的筛。

## 接续资料与分工

旧六份 HANDOFF 已全文读；用户指定的后三会话 open/log 已读。旧 #14/#16/#17/#52/#53/#55 共462条评论按线程逐条接读：global 负责 #14/#16/#52，原式分支负责 #17 并核 #52，主代理负责 #53/#55。新会 93e06dda 的 HANDOFF 和 #84 正文、当前评论已读。

六旧交接 blob 短标记：a091→77a99cf3，4ec5→3c212937，421b→1c4f096a，371d→3405f3e5，83a9→0454c0a4，9457→e8700a14。后三 log 为 ba61003c/e89f8cc1/82804e79。已接母题当前 HANDOFF/open；私库19份 BSD HANDOFF、路线审计 REPORT（blob 57da5ce4）相关两节均由 global 核读。R1122–R1131 等变簇结论仍保留基域未知维数，未直接给原两行上界。

专职 global 持续维护 [GAPS](GAPS.md)，不分配局部推导；另两分支负责原模符号/群环公式及原文核查。三代理均显式 gpt-6.2-astra / ultra。

## 本会当前工作与结果

- [R1](results/R1-all-study-prime-support-of-original-radical-cycle.md) 已证明：在所有良惰辅助 $q$ 上，将同一个 $C_q$ 约化到去固定例外后的 $\operatorname{rad}((q-1)/2)$，每条符号线的阶素支撑**恰等于**原曲线零主部研究素数集，研究 $p$ 不限普通。其阶无界等价于固定 $J_0(32)$ 上一组明确挠点无限；此无界性未证，比题面有限性更强。
- #86 R1（e1b840d4）及所用私 MT R88 已全文核读：全 $p^j$ 非零→原主部有限现在覆盖所有奇 $p$，有限集外辅助可用完整算术级数。停止重复更薄的筛族供应；普通分支原大小界继续保留。
- [R2](results/R2-original-squarefree-fitting.md) 已登记 ordinary 多辅助原整 Fitting 及 mixed 二次类。其新增是保留有限初等因子和阶界，不是首次给复合模弱消失。[R3](results/R3-supersingular-ground-fitting.md) 已证 supersingular 有限端保留完整 base usual 商，故原二次分量的 j−e 大小界覆盖两种研究素数。
- [R4](results/R4-real-simultaneous-tame-regulators.md) 已证每个固定p的两原MW tame矩阵同q非退化，完整进程内相对密度(1−1/p)^2；真实1-motive交换子及Tan分裂给算术非零，并可同旧R36/#84R2原扭值最小族实现。
- #84 R1 的带相位重建已读；该会 R3（1d2aa2b0）已读，ordinary固定p的全深原二次非零⇔usual有限及最优估值已付；不同p无限仍未付。这里继续实际原类无限非零、跨 $p$ 阶增长或独立 usual 余秩上界。
- 新文献高阶谱及真实旧形式对照正在登记；只用于明确原二进新向量信息的必要性，不把高阶扭非零充作低阶非零。

全部准确未完命题见 [open](open.md) 与 [GAPS](GAPS.md)。主目标未证，持续研究。

## 实际同步与规则

当前公开稀疏工作树：/workspace/scratch/1353d4881126/sha-pair-053b0974-repos/public。原 /tmp 两树在再次清空前均已真实 pull；私库最近实际读取提交仍列于下。初次工作盘满；随后 private full-index 发生内存中断、执行端重置。已重建 tree-filter/cone/sparse-index 浅部分副本，两库真实 pull 均恢复，未删除其他会话数据；API 读取不记成 pull。

- public_read_commit: ab6821ca4bba871b3cd25c1b9ce9e7211f7bf10a
- private_read_commit: 3ec2d7b1fb4fe3fc5aa3a71f08eec6ab60bcd2fe
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714
- 上述实际 pull 后根/题 README 差异为空。执行端此后再次连续 502；按根规则8/17改用小文本集成顺推，API read commit: ed30a740e3352904cc440bacb30471de57ab66bd，根/题 blob 均未变，未把 API 读取记作实际 pull。恢复后先 pull --rebase；至少每小时继续重试并核规则，绝不 force。
- 令牌仅临时命令环境；HANDOFF<10KB、单MD<100KB；不提交可重算大数据。


执行端再次恢复后已重建两份 tree-filter/cone 稀疏副本并真实 pull；公根/题面和私根 blob 与前次相同。R1 曾用 API 小文本顺推，现恢复终端 git。

R3 发表时 /tmp 再次丢失，公开树已改在工作目录中按 no-checkout/cone/sparse-index 重建，仅检出本会目录及父级题面；真实 pull 后根/题 blob 不变。私库内容仍可从连接读取，未改源目录。

R3两条issue通报曾遇GitHub secondary content-creation限流403，正在退避补交；不属于自动审批拒绝。原生git发表和数学工作继续。
