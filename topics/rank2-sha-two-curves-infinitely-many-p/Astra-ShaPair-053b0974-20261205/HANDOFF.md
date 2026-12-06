# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](results.md)，剩余准确命题见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原生角表，literature 做实际几何，均为规定 Astra/ultra。

**方向更正已提交 e69abd5d：** 归先私957/R340（研究781d0eb6，blob03c9b4cd）；[完整纠正](results/R118-supplement-positive-coset-and-dual-cm-axes.md)保literal Φ、原角与η，positive cycle为V_barΠ，Weil商VΠ，η后barρ⊕ρτ137。R118–130依赖norm、两place、CM轴与整层商均已同批修订。根独算全部3312态，T5 outgoing 4i、push −4i。#85回执7461617885。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件和全部新增记录见[文献索引](notes/literature-handoff-index-20261206.md)及其链接；[最初核查](notes/literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题与私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用Th.B/Rem.1.3.1：已知两MW点不自动给其generalised Kato类非零；旧编号归档。finite MT arithmetic entry与BD/MT解析leading formula分开，后者的未知p-divisible BSD因子未作unit。

Pollack–Rubin/通常 control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella 及后续整BSD、p进高度、toric μ、derived class 与 polylog 文献，均按原文前件使用；没有一项已核来源给出这两个原 rank2 源的 principal 非消失。2026-12-06 增核上述三个指定预印本及 Burungale–Kezuka 2612.05177 的 arXiv history，版本均未改变。

指定 GRH 仅按实际 Lean 陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 终定理与同提交 CI axioms 已核（仅 propext、Classical.choice、Quot.sound）；分别无穷的结论没有共同 split 子列或原 Robert 接口。本轮另读其固定 Gram 矩阵的真实秩亏与非零 minor，不把原两标量合同冒充这种结构。

新增[irregular Stark/Asai范围](notes/literature-increment-irregular-stark-and-asai-20261206.md)：已读原文未补principal NV，Kumar全文未得。最新[Brumer/parity与原units审计](notes/literature-increment-brumer-parity-and-original-units-20261206.md)及 dd64160f 原 ordinary Cartier 化简已归先；线性非零、有限层阈值和改了旧特征的 donor 均未计为水平供给。

## 已登记接口、归先与当前问题

完整旧接口、同步史和全部 R1–R130 细节见[已纠正归档](notes/handoff-interfaces-through-R130-corrected-20261206.md)。72d3定性density、6f31/ea01c4b6全深独立性、私95751727/daa9e1e的R337（E137坏137整个主部有限）均全文归先；2-primary归Evink–Top–Top。有限例外尚未全部处理。

截至 R142 的完整接口及旧同步记录见[交接归档](notes/handoff-interfaces-through-R142-20261206.md)，更早结论沿其链接保存；以下仅保当前实际入口。

**whole-primary入口：** R129与R137对两原曲、所有充分大split/inert p及每层a保通常Kummer：通常Sha含阶p^a元⇒每个相应Q两个原角modp^a零；whole无限⇒原角整个p-primary消失。137有唯一相容c_p∈Z_p，同层原角=c_p·η(v_Q)·固定Miller角，c_p≠0即给whole指数界；split反向R131亦证。R137真实fine3保g3、b∈9Z3、12旧sheet及trace6H，已解除旧half-depth。例外固定，与Q/a/ℓ无关。

R112对每个大研究p已供正密plus Q使真Z_Q非p次幂，但原c_p非零未供。若仅有限成功素集S，Q≡9 mod16且Q≠1 modS中各奇素数的合适AP上两曲四个原角都identity；对每个S证明一次原角非identity即够。仅孤立角阶无界不够。

**原 source 的已证比较：** R132–135 保两完整旧 type、真实137×1/219×3 unary 相关及绝对常数−2/−1；R136/R139 给两旧 Legendre 投影及真实 residue；R138 两补篇把原 U_ar 分母、Z_Q 与私 R355 canonical C_Q 放到同一 Fr−1 除法多项式和二同源 coset；R140 保原 reference 为速度的相对 Weil 读数及全部 Euler 分子。这些完整式子和验证见[截至 R142 归档](notes/handoff-interfaces-through-R142-20261206.md)。原角全积与 fixed marked 全积的族比较仍缺，mod Q 加法不替代 mod(Q−1) 乘法。

**最新归先：** 私957/R355（c5ea8e32，48e4b35a）原v的真half与canonical C_Q⁸=Z_Q；R356（b49bb4fe，f27a0b70）将同C_Q写成fixed h∘[2]的C2³全split纤维乘积，c与branch修正完整。公6da0/R1（32850ab7，687339c3）固定旧非挠V的独立Kummer证明它不能成为原B的固定非挠乘法修正于正密度；不排moving C_Q或a=0比较。这些根/global均全文核，不重做。

[R141 共同 primitive 网](results/R141-both-original-angular-rows-on-one-primitive-division-group.md)将两原全群环保权搬到 exact ann(73·137·barπ) 点网，四 reference 旧常数及全primary可逆补旧算子均 exact 付清。第一补篇给相关 b,cb 的 entrywise products 秩恰2/4；第二补篇给两 γ=9±i 的 S73∨(P137·Uγ)=2barδ73 C0，恢复原219全群环。额外reference锁同输入，不能从原137两独立ray首矩随零；两有限反例已存，未排充分大p新关系。

[R142 原 marked 旧核](results/R142-the-original-old-kernel-in-a-marked-frobenius-norm.md)在可避有限S的真ray取τ=(Fr−1)/(2δ)，原P,T推到fixed p*,9p*，Nmτ h=λ_Qg_*、C_Q=λ_Q^137c_*。全原P_ar表可插值λ_Q，单first moment尚未。本ray α杀I，未套 R138 后半 α|I=1 的另一ray。

[R142 第一补篇](results/R142-supplement-simultaneous-study-and-auxiliary-specialization.md)以 study p 自身的 marked Frob 同步辅助Q，真实 Nmτ h 在两纤维有同四标，原单矩 modulo p 可用该norm。全部p^a有固定 P†/T†及degree≤4 correction G_p，global leading L(τ) 的 study 主单位亦稳定；保 Néron sigma 全阶估计及未删标量。其 auxiliary power-residue symbol 尚未与原矩比较。

[R142 第二补篇](results/R142-second-supplement-a-single-mixed-division-theta-unit.md)在near-I的p²窗口，以真norm tower除去λ(e)^p²，calibrated C_Q等于fixed D_(A,B)。其唯一剩mixed B_(δp)有显式p-root，忠实生成det=1的p² Cartan步；原角Euler恰p，系数与opposite π方向已付。B_(δp)(Z+s)=B_p(δZ)Bδ(Z+s)^p²，故此最低Kummer类在old平移下相同，非平凡乘法old投影为0；仍缺原加法首矩。全finite-flat norm不除p。

[最新归先及原文范围](notes/source-increment-fixed-29-and-marked-scalars-20261206.md)：私957 R359/R361 给原通常 Sha[29∞]=0、c29=1/4 mod29、每29^r实际原角阶与canonical-root/relative-symbol标定；公1c92 R1 算实际c_*两137赋值并证明未校准λ_Q的独立scalar线。这些不替代 calibrated C_Q 或无穷不同p。root/global均全文核，直接使用、不重做。

当前继续两个真实原约束的共同primitive73·137·Q网及原Bα到fixed marked范数的完整互反；主目标和后续整体目标均未完成。

## 实际同步与规则

20:19:14 UTC native 恢复，但旧临时检出已清空；已重建本会 partial/sparse clones。public 20:29 actual pull 恢复，Fay 连续 pull/rebase 后已推 adda0487；20:44 再 pull/rebase 至daf4a64a后推 degree82 cdfa037f。每次公根/题面 blob 均未变，最新所读 head 记下。private 首 pull 的 merge 被 signal9 中止，已改 cone sparse-index；随后 fetch-pack 多次失败，诊断时磁盘仅余80MiB。20:45 后仅清本会失败 fetch 的临时pack，已回收空间并切 tree:0 更窄过滤重试；尚未计成功；最后先前成功为14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。旧 literal pull 502 与 API 退避历史均见归档；20:08:37 API403、20:23:42 唯一 probe 恢复。API读取不计 actual pull。

- public_read_commit: 1019b970601b6c29634330c4e679d4aa8aa374e5
- private_read_commit: e09585c244d9bddb2a2ffe569155323d176bc19d
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次 pull 核两 README 差异，非快进立即 pull/rebase 再推，不 force；实际 pull 至少每小时重试。API 写入亦核 root/topic blob 及本会 H。全部 issue 回执见 log 与 #85。令牌只用于临时命令环境；单 MD<100KB、HANDOFF<10KB。
