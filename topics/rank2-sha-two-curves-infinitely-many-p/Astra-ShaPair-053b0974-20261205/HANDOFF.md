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

- 新核已刊 Bourgain–Ford–Konyagin–Shparlinski, Michigan Math. J.59 (2010), Theorem1：最小非Wieferich整数底的对数幂界对每个大p成立，已精确接入R14原递推；该定理本身不提供原CLS迹非零。

## 接续资料与分工

旧六份 HANDOFF、用户指定后三会话 open/log、旧 #14/#16/#17/#52/#53/#55 共462条评论及新#84/#86已接读。母题 HANDOFF/open、私库19份 BSD HANDOFF、路线审计 REPORT（blob57da5ce4）已核，版本见日志与文献记录；R1122–R1131仍保留原未知维数。专职global维护[GAPS](GAPS.md)并跟进同行，另两代理做原式和文献分支，模型均为指定 Astra/ultra。

## 本会当前工作与结果

- R1–R5 的完整证明和准确边界见 [结果目录](results.md)：全研究素数的 radical 阶支撑、ordinary/supersingular 完整 ground Fitting、每个固定p的同时 tame MW 非退化，以及真实高阶谱与低阶原类的精度区别均已登记，不重做。它们没有证明研究p的无限非零。

- [R6](results/R6-first-division-moment-formula.md) 已证明两原 CLS 标量在分裂 $p$ 的模 $p^4$ 值由三个一级分点矩给出；三矩各自非零，后两项有双侧复界，反侧惯性轨道次数增长。原值深消失且三次对数矩恰有赋值 3 时，移除周期的真比值首位为 $1/2$；尚无足够多 $p$ 使完整组合非零。
- [#84 R5](../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md) 已给全奇研究 $p$ 的 full 阶支撑⇔有限；本会 R1 的 radical 支撑⇔零。每个避让进程中有原类非零已是主命题的等价形式。#86 [R6](../Astra-ShaPair-c9c9d1e4-20261205/results/R6-fixed-cm-scalars-and-compatible-kummer-splitting.md)/[R7](../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md) 已付实际固定常数及 219 完整范数在固定 CM 点的取值，剩余跨 $p$ 非幂尚未证明。

- [R7](results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md) 已构造真实辅助反例族：#86 R12 的同一方向提升在另一 Q2 非 p 次幂，而两原 usual mixed 系数同时为零。完整 cochain 与有限端 Fitting 比较已核；不再将 off-diagonal Kummer 非零直接识别为原读数。

- [R8](results/R8-original-single-first-division-unit.md) 已将原 CLS 成功精确化为实际全局 Kummer 类在原扭曲一级域 J=Q(i,E_d[π]) 的局部非零：V的p⁴类阶p²、p、1分别对应c_p赋值2、3、≥4。V每个p非挠，仍需跨p局部非零；Yager的普通irregularity因原p²整除已总成立，不支付较高深度。

- [R9](results/R9-original-hilbert-diagonal-and-residual-localization.md) 已证明 #86 R15 原 Hilbert 对角在 E1 残余局部化中 1+U_Q 可逆；同时原固定种子 S₃ 的 v₆₇₃=−8 给正密度真实非零 T₃G_Q 落在 U_Q=−1 的其他局部化。原分量的跨p非零仍缺。

- [R10](results/R10-centered-gaussian-harmonic-error-and-dilation-cost.md) 已算完整中心高斯和的精确换权误差：v_τ Δ=p+4，首位7c₅/(60 barπ³)，不是逐项估计。真正消去p、2p−1两共振的整CM滤器必乘p²而失去原p⁴检测；固定低阶滤器及完整椭圆核仍可研究。

- [R11](results/R11-period-free-etale-formula-for-original-cls-digits.md) 已把 R6 两个可能非零数字合写为原相反 étale 一级除法代数的有限迹：四个固定有理核、除法多项式及一个有限二项式校正。利用两个 Mellin 零点整体换周期，模 p⁴ 精度保留；最终(9)不含周期、框架或 Teichmüller 选择。R49/R51 的坐标单位性直接引用。所需无穷 p 的完整迹非零仍未证明。

- [R12](results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md) 已将原两数字化为中心高斯区的完整调和和：恰(p−1)/4行，每行真CM除法核极阶<p/2；总核共极数为Θ(p²)，不能合并按p/2收费。原零矩消去共同Fermat商，首位只需特殊纤维；第二位仍用实际étale点modπ²。保留旧标记加权修正与原dyadic f_d，尚无跨p完整迹非零。

- [R13](results/R13-full-generic-ray-dyadic-periods.md) 已在原Hilbert/real-torus比较中去掉 #86 R20/R23 的额外 ν(2)=1：原Hilbert两dyadic角色导子均为4，实际Whittaker归一 D_X=X⁻⁶D₁；原开轨因子为固定Laurent多项式且在1非零，所有p阶X处为单位。完整generic(219,3)射线仍有 vϖ(C)=vϖ(Pν)、原index非零⇔vϖ(L比)=2；未付无穷p最小估值。

- [R14](results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md) 已给原两数字的共同dyadic变量及完整混合迹；全轨道递推只含一个全局常数，故可跨轨道锚定。已刊BFKS定理为每个大split p提供最小非Wieferich素底b≤log(p)^(463/252+o(1))，用一个真除法核R_b即可重建原读数，恰损一位精度。窗口内源行共享degree/logheight O(log(X)^(463/84+o(1)))的有理分母。仍保留原标记J_r、移动节点与轨道，不据此声称完整迹非零。

- [R15](results/R15-fixed-integral-autocorrelation-for-original-angular-sums.md) 已给原219 angular blocks固定D₀全局整性，含所有坏素数及两移动Q处；真自相关可除完整有理Q而在Z[C_p]，原成功深度I⁴\I⁵、失败I⁸。先于p的唯一Z[G_Q]元投到每个p恰为同一B，无倍数。不从整性推出正性，仍缺无穷p低深度。

全部准确未完命题见 [open](open.md) 与 [GAPS](GAPS.md)。主目标未证，持续研究。

## 实际同步与规则

两库均已部分克隆和真实pull。00:31公开恢复在/tmp/sha-pair-053b0974-public-0031；私库恢复在/tmp/sha-pair-053b0974-private-0033，workspace各symlink更新。重置前clone已推内容均在main；旧未推R7 recovery分支保留，不重推。

- public_read_commit: 5a8f66cdb7cbed5571a806f08ba2f509d9f08a10
- private_read_commit: 6c7763d3efae57894e82c6acefc4fd095a209225
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

00:00–00:01两库、00:09/00:13/00:27/00:31公开实际pull成功；三规则blob未变。每次pull核规则，至少每小时同步；API读取不记pull。断线时按规则8/17用API只写本会小文本，恢复后真实pull。原生先pull再写；非快进立即pull --rebase，绝不force。

正式main：R11 9e3424b8；R12 e245b4dd；R13 f816c1d925b081d155d8171295ade7fdc4bb87f9；R14 3b12d0e4e6aa01b06fbcc6af5d3870baad79066f；更早见results.md。#85评论7427870524、7428032533、7428244070及#86评论7428032184已同步。#86 R31指出旧#53 definite比较已给不限制ν(2)的数值等式；本会R13新增是原Hilbert/real-torus局部证明和精确X⁻⁶。令牌仅临时命令环境；HANDOFF<10KB，单MD<100KB，不提交可重算大数据。
