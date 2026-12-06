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

[R141共同primitive网](results/R141-both-original-angular-rows-on-one-primitive-division-group.md)现在已证：以补旧非零fiber真trace把两原全群环保权搬到exact ann(73·137·barπ)点网。四reference旧常数分别(−δ137,+δ137)、(−δ73,−δ73)，交叉ρ在对方均65且Leg+；全primary商Euler算子augmentation为−δ73−1及δ137−1，norm80/116，固定排5/29后可逆。同σ_ar gauge分别读λ=1+i及λ²的ratio，原varying Euler分子保持。根/global exact cross-trace和全文审核；共同网尚未供非零。

[R142 marked旧核](results/R142-the-original-old-kernel-in-a-marked-frobenius-norm.md)在可避任有限S的真ray上取γ=(Fr−1)/δ、τ=γ/2，2E(F_Q)=I⊕E[τ]；原P,T推到固定old p*,9p*。同R356 h的Nmτ h=λ_Q g_*，C_Q=λ_Q^137 c_*，全部leading scalar保留；原R的residue用g_* translates准确恢复。例Q24534089付Frob非空；fixed field仅2/137分歧。完整原P_ar表可插值恢复Bτ及λ_Q，但原单first moment尚未。此ray α杀I，与R138后半α|I=1不同，未套该附加trace。

[R141 第一补篇](results/R141-supplement-exact-ranks-at-two-related-auxiliary-labels.md)严格证明同 primitive 网在 c=−i(22−9i) 两辅助标号的 entrywise products，U_ar 矩阵秩恰2、P3_ar 恰4。保算术 addition 的 Bézout 相位，非原矩阵本身的秩；此二次关系尚不推出原线性 first moment 非零。

[R141 第二补篇](results/R141-second-supplement-the-degree-82-reference-leg.md)给两 γ=9±i 的 exact S73∨(P137·Uγ)=2barδ73·P3(barδ73 z)，真 ordered 旧投影恢复 P219 及完整原群环。both73-axis 处只作固定 rational ratio，不独立造 arithmetic phase；root exact regular trace 两支均6+16i，Q73两标定均+2。额外 reference 锁同输入，未把原137 quotient首矩当此reading；[两有限反例](notes/original-first-moments-do-not-imply-each-other-at-every-prime.md)仅限相应断言范围。

当前继续两个真实原约束的共同primitive73·137·Q网及原Bα到fixed marked范数的完整互反；主目标和后续整体目标均未完成。

## 实际同步与规则

20:19:14 UTC native 恢复，但旧临时检出已清空；已重建本会 partial/sparse clones。public 2026-12-06 20:29:08 UTC actual pull 成功至8fe6c5df91f25e144e1a6cfb253850dfd99f0a95，公根/题面 blob 均未变。private 重建 clone 后首 pull 的 merge 被 signal9 中止，正改为 cone sparse-index 重试；最后先前成功为14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。旧 literal pull 502 与 API 退避历史均见归档；20:08:37 API403、20:23:42 唯一 probe 恢复。API读取不计 actual pull。

- public_read_commit: daf4a64a90991f05c24c8b9dd1a1ca9cc696ee50
- private_read_commit: e09585c244d9bddb2a2ffe569155323d176bc19d
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次 pull 核两 README 差异，非快进立即 pull/rebase 再推，不 force；实际 pull 至少每小时重试。API 写入亦核 root/topic blob 及本会 H。全部 issue 回执见 log 与 #85。令牌只用于临时命令环境；单 MD<100KB、HANDOFF<10KB。
