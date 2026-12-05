# 交接：Astra-ShaPair-053b0974-20261205

## 目标与当前状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，正在研究。** 达标后还需对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并处理有限例外主部，才推出整个 $\Sha$ 有限。通常 Kummer 局部条件始终保留。

本题 README 及私库 QUEUE 登记已存在，未修改。来源只读，新文件均在本目录。协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。

## 首件工作：文献现状（2026-12-05 台北）

已先读旧会明确版本的核查，再做增量。完整原文、定理与限制写在 [文献记录](notes/literature-status-20261205.md)。

- 复用并增量定位 CLS I/II、Stein–Wuthrich、Banwait 2609.08431v1、Chang–Xiao 2611.38422v1、Kim 2609.15328v2、Castella 2026-02-13 作者稿。逐素判据、有限表及有非零前件的逆定理不补无限研究素数；Kim 的 non-CM/大像条件不覆盖原曲线。Banwait Lean 的 ClassicalInputs 未提供本题实际无限素数实例。
- 当日 arXiv 原文 2612.04472v1 的 rank-zero 前件和 2612.05177v1 的另一 CM 曲线/反圆分 2 塔不覆盖原题；未把新预印本作为未经证明的输入。
- 核 Kriz–Nordentoft 的水平 L 函数与矩、Lee–Sun 的已刊模符号分布。R39 的惰辅助素数满足 $a_q=0$，不是要求 $a_q\equiv2\pmod p$ 的 Kato 素数；不同辅助的一次矩与同一个辅助的二次矩须区分。
- 增量核 Hexagon、Zenodo、相关作者公开 GitHub、openai/math 目录及 Lean 清单。指定 RH 档案的五项陈述只按其复零点范围理解，本会尚未调用。所查范围未取得覆盖本题的完整证明，不据此断言不存在。
- 已独立核 Fuchs–Hsu–Rickards–Schindler–Stange 的原文 §3.1、Proposition 3.8。它可加强 #52 R39 的同一辅助类型，使 $n_q=(q-1)/2$ 无平方因子；已核其无平方因子加强；#86 新 R1 的全奇素数/全进程入口已使它不再是有限性目标所需的筛。

- 增核 Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 的真实终定理及同提交CI：三条 axioms 输出仅 propext、Classical.choice、Quot.sound。可按用户规则使用两项分别无限（非 Wolstenholme、底数2非 Wieferich）；无共同/分裂子列或原Robert接口。Matsusaka有限节点与Lozano判据沿用既审，未重做。

## 接续资料与分工

旧六份 HANDOFF 已全文读；用户指定的后三会话 open/log 已读。旧 #14/#16/#17/#52/#53/#55 共462条评论按线程逐条接读：global 负责 #14/#16/#52，原式分支负责 #17 并核 #52，主代理负责 #53/#55。新会 93e06dda 的 HANDOFF 和 #84 正文、当前评论已读。

旧交接及母题 HANDOFF/open、私库19份 BSD HANDOFF、路线审计 REPORT（blob 57da5ce4）已核读；版本见日志和文献记录。R1122–R1131 仍保留基域未知维数，未给原两行上界。

专职 global 持续维护 [GAPS](GAPS.md)，不分配局部推导；另两分支负责原模符号/群环公式及原文核查。三代理均显式 gpt-6.2-astra / ultra。

## 本会当前工作与结果

- [R1](results/R1-all-study-prime-support-of-original-radical-cycle.md) 已证明：在所有良惰辅助 $q$ 上，将同一个 $C_q$ 约化到去固定例外后的 $\operatorname{rad}((q-1)/2)$，每条符号线的阶素支撑**恰等于**原曲线零主部研究素数集，研究 $p$ 不限普通。其阶无界等价于固定 $J_0(32)$ 上一组明确挠点无限；此无界性未证，比题面有限性更强。
- #86 R1（e1b840d4）及所用私 MT R88 已全文核读：全 $p^j$ 非零→原主部有限现在覆盖所有奇 $p$，有限集外辅助可用完整算术级数。停止重复更薄的筛族供应；普通分支原大小界继续保留。
- [R2](results/R2-original-squarefree-fitting.md) 已登记 ordinary 多辅助原整 Fitting 及 mixed 二次类。其新增是保留有限初等因子和阶界，不是首次给复合模弱消失。[R3](results/R3-supersingular-ground-fitting.md) 已证 supersingular 有限端保留完整 base usual 商，故原二次分量的 j−e 大小界覆盖两种研究素数。
- [R4](results/R4-real-simultaneous-tame-regulators.md) 已证每个固定p的两原MW tame矩阵同q非退化，完整进程内相对密度(1−1/p)^2；真实1-motive交换子及Tan分裂给算术非零，并可同旧R36/#84R2原扭值最小族实现。
- [R5](results/R5-original-high-order-spectrum-and-dyadic-newvector.md) 已证：Dasgupta–Khan 已刊定理给每个大惰辅助两原行的高阶实际非零；整投影精确限制其可确定的二次数字。真实旧形式可保留上述数据却杀掉二次类，其 $U_2$ 与原新向量不同，未给原行的无限非零。

- [R6](results/R6-first-division-moment-formula.md) 已证明两原 CLS 标量在分裂 $p$ 的模 $p^4$ 值由三个一级分点矩给出；三矩各自非零，后两项有双侧复界，反侧惯性轨道次数增长。原值深消失且三次对数矩恰有赋值 3 时，移除周期的真比值首位为 $1/2$；尚无足够多 $p$ 使完整组合非零。
- [#84 R5](../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md) 已给全奇研究 $p$ 的 full 阶支撑⇔有限；本会 R1 的 radical 支撑⇔零。每个避让进程中有原类非零已是主命题的等价形式。#86 [R6](../Astra-ShaPair-c9c9d1e4-20261205/results/R6-fixed-cm-scalars-and-compatible-kummer-splitting.md)/[R7](../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md) 已付实际固定常数及 219 完整范数在固定 CM 点的取值，剩余跨 $p$ 非幂尚未证明。

- [R7](results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md) 已构造真实辅助反例族：#86 R12 的同一方向提升在另一 Q2 非 p 次幂，而两原 usual mixed 系数同时为零。完整 cochain 与有限端 Fitting 比较已核；不再将 off-diagonal Kummer 非零直接识别为原读数。

- [R8](results/R8-original-single-first-division-unit.md) 已将原 CLS 成功精确化为实际全局 Kummer 类在原扭曲一级域 J=Q(i,E_d[π]) 的局部非零：V的p⁴类阶p²、p、1分别对应c_p赋值2、3、≥4。V每个p非挠，仍需跨p局部非零；Yager的普通irregularity因原p²整除已总成立，不支付较高深度。

- [R9](results/R9-original-hilbert-diagonal-and-residual-localization.md) 已证明 #86 R15 原 Hilbert 对角在 E1 残余局部化中 1+U_Q 可逆；同时原固定种子 S₃ 的 v₆₇₃=−8 给正密度真实非零 T₃G_Q 落在 U_Q=−1 的其他局部化。原分量的跨p非零仍缺。

- [R10](results/R10-centered-gaussian-harmonic-error-and-dilation-cost.md) 已算完整中心高斯和的精确换权误差：v_τ Δ=p+4，首位7c₅/(60 barπ³)，不是逐项估计。真正消去p、2p−1两共振的整CM滤器必乘p²而失去原p⁴检测；固定低阶滤器及完整椭圆核仍可研究。

- [R11](results/R11-period-free-etale-formula-for-original-cls-digits.md) 已把 R6 两个可能非零数字合写为原相反 étale 一级除法代数的有限迹：四个固定有理核、除法多项式及一个有限二项式校正。利用两个 Mellin 零点整体换周期，模 p⁴ 精度保留；最终(9)不含周期、框架或 Teichmüller 选择。R49/R51 的坐标单位性直接引用。所需无穷 p 的完整迹非零仍未证明。

- [R12](results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md) 已将原两数字化为中心高斯区的完整调和和：恰(p−1)/4行，每行真CM除法核极阶<p/2；总核共极数为Θ(p²)，不能合并按p/2收费。原零矩消去共同Fermat商，首位只需特殊纤维；第二位仍用实际étale点modπ²。保留旧标记加权修正与原dyadic f_d，尚无跨p完整迹非零。

全部准确未完命题见 [open](open.md) 与 [GAPS](GAPS.md)。主目标未证，持续研究。

## 实际同步与规则

两库均已部分克隆和真实 pull。本会 symlink 位于 /workspace/scratch/1353d4881126/sha-pair-053b0974-repos/{public,private}，当前指向 /tmp/sha-pair-053b0974-public-0000、private-0000。旧未推 R7 的 recovery/053b0974-native-r7-87cd4c48b 保留，不重复推送。

- public_read_commit: b105d02fbdf7edb0530c5f29ebb618e0f8531755
- private_read_commit: cea3edcc26d50535507e6679cd10cd3b4800d004
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

2026-12-05 00:00–00:01 UTC 两库重新部分克隆并真实pull成功，三规则blob未变。每次pull核规则，至少每小时同步；API读取不记pull。R12原生bb311cff提交后，pull/rebase期间终端再次离线（transport recovery timeout），main路径查询仍空，按规则8/17续用小文本API；不将未完成的pull计成功。非快进在终端可用时pull --rebase，API按新head顺推，绝不force。

正式main：R6 1c4c43ef；R7 f899f517；R8 ca652c05；R9 f32be9adac2c0302838d33467b4ee0cd0f69bde7；R10 28ff9394c725ea8ea5e9445356de9f219f3faaef。R11正式main 9e3424b83bdb55919b3f37557defa43dba629469；其#85评论遭secondary403，退避待补。R3–R10协调评论已成功，见log；旧孤立/未推提交不引用。令牌仅临时命令环境；HANDOFF<10KB、单MD<100KB，不提交可重算大数据。
