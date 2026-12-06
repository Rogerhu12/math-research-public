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

截至R140及R138首补篇的完整接口见[本轮交接归档](notes/handoff-interfaces-through-R140-20261206.md)；更早证明和归先沿其链接保留，归档不表示未闭问题已解决。

**whole-primary入口：** R129与R137对两原曲、所有充分大split/inert p及每层a保通常Kummer：通常Sha含阶p^a元⇒每个相应Q两个原角modp^a零；whole无限⇒原角整个p-primary消失。137有唯一相容c_p∈Z_p，同层原角=c_p·η(v_Q)·固定Miller角，c_p≠0即给whole指数界；split反向R131亦证。R137真实fine3保g3、b∈9Z3、12旧sheet及trace6H，已解除旧half-depth。例外固定，与Q/a/ℓ无关。

R112对每个大研究p已供正密plus Q使真Z_Q非p次幂，但原c_p非零未供。若仅有限成功素集S，Q≡9 mod16且Q≠1 modS中各奇素数的合适AP上两曲四个原角都identity；对每个S证明一次原角非identity即够。仅孤立角阶无界不够。

**原source与现有共同函数：** R132–135保两完整旧type、真实137×1/219×3 unary相关，绝对常数−2/−1及有限域结果式。R136在plus给B_im⁴=G_+(0)^(8s)。R135高Cartier坐标不自动是usual额外行，Q929原H0而高坐标142的反例已存。

R136旧Legendre投影及R139分别严格P137/Uδ=κΘR、κ²=−1/δ，P219/P3δ=κΘR、κ²=−4/δ；后者完整degree3 multiplicity与四邻保留。单一旧单位L的实际residue微分Sω=κΣr_A dlog L(Z−A)恢复原source。两原规范norm∞端都1，固定非挠旧period不可替换该终值。

[R138](results/R138-the-original-angular-trace-and-the-frobenius-minus-one-division-function.md)以Bπ及Bk/Bα真U_ar特征零插值，α=barπ−1；原mixed trace及原marked导数比同用Wα。偶α核留E1，p|N不逐项断言1/α整。[首补篇](results/R138-supplement-the-shared-unary-polynomial-on-the-two-isogeny-coset.md)在全部plus Q给Bα(X)=∏((1−X)²−vX)，v^n=−1、χ(v+4)=−1、N/8因子，原Z_Q是其fixed Möbius全积。集合为固定degree2-isogeny的非平凡coset，原marks在平凡coset。

[R138第二补篇](results/R138-second-supplement-the-canonical-root-on-the-shared-unary-polynomial.md)对私R355同一个canonical C_Q直接给C_Q=∏_{v∈V_Q}u²g(x₁,v)g(x₂,v)/g(x₃,v)，g=(x²−1)²−vx²。四个DW的deck character相消，x(A)=0处g=1严格保；不任取第八根。与原正纤维Π_Q^+的全族比较仍未证。

[R140](results/R140-a-relative-weil-symbol-for-the-full-original-angular-row.md)在特征零用原reference theta为dual-number速度，显式slopes和balanced O项，经真旧L Weil互反恢复全原H群环与modm首角；residue是线性权，2/4、两Euler分子及usual研究处整性都保。没有由modQ加法冒推出mod(Q−1)乘法。

**最新归先：** 私957/R355（c5ea8e32，48e4b35a）原v的真half与canonical C_Q⁸=Z_Q；R356（b49bb4fe，f27a0b70）将同C_Q写成fixed h∘[2]的C2³全split纤维乘积，c与branch修正完整。公6da0/R1（32850ab7，687339c3）固定旧非挠V的独立Kummer证明它不能成为原B的固定非挠乘法修正于正密度；不排moving C_Q或a=0比较。这些根/global均全文核，不重做。

[R141共同primitive网](results/R141-both-original-angular-rows-on-one-primitive-division-group.md)现在已证：以补旧非零fiber真trace把两原全群环保权搬到exact ann(73·137·barπ)点网。四reference旧常数分别(−δ137,+δ137)、(−δ73,−δ73)，交叉ρ在对方均65且Leg+；全primary商Euler算子augmentation为−δ73−1及δ137−1，norm80/116，固定排5/29后可逆。同σ_ar gauge分别读λ=1+i及λ²的ratio，原varying Euler分子保持。根/global exact cross-trace和全文审核；共同网尚未供非零。

[R142 marked旧核](results/R142-the-original-old-kernel-in-a-marked-frobenius-norm.md)在可避任有限S的真ray上取γ=(Fr−1)/δ、τ=γ/2，2E(F_Q)=I⊕E[τ]；原P,T推到固定old p*,9p*。同R356 h的Nmτ h=λ_Q g_*，C_Q=λ_Q^137 c_*，全部leading scalar保留；原R的residue用g_* translates准确恢复。例Q24534089付Frob非空；fixed field仅2/137分歧。完整原P_ar表可插值恢复Bτ及λ_Q，但原单first moment尚未。此ray α杀I，与R138后半α|I=1不同，未套该附加trace。

当前继续两个真实原约束的共同primitive73·137·Q网及原Bα到fixed marked范数的完整互反；主目标和后续整体目标均未完成。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28、16:59、17:19、18:10:28、18:46:51、19:21:50两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；17:10再403，17:18 probe仍拒，17:26:22恢复后先原子续交方向修订。18:11:31再遇403；18:26:02单probe恢复；19:08:38再403，完整待交稿保留，global唯一probe于19:23:48恢复。19:44 API重读私根同blob；19:54:17两库literal pull仍启动前502。private_read_commit为只读更新，非actual pull。

- public_read_commit: f771d0d244136cedbc913a241755b81b75c9284a
- private_read_commit: e09585c244d9bddb2a2ffe569155323d176bc19d
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85 comment7461617885附完整方向纠正；7461947508登记R132及未决水平非零；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
