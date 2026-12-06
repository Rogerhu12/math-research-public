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

R107–130完整接口、全位前件与未决项已归档至[本轮R133交接](notes/handoff-interfaces-through-R133-20261206.md)，不重做。R112为每个大研究p供正密plus Q，Frob E[p]=−I且固定J_T真Z_Q非p次幂；固定P、P′、Γ的完整B_im⁴=Z_Q^ξ仍仅286例校准。R113–123付quartic、实际Hecke、marked height及整模型；R125/127付usual首Bockstein，R126双惯星保原母非零前件，R128跨q交替母映射仍可为零，R130实际CM点的λ-primitivity未供水平非零。

R129对**所有充分大split/inert p及全深度a**：通常Sha含阶p^a元⇒所有相应good Q原137×1两角均p^a次幂；whole无限⇒原角的整个p-primary为零。一次真实modp^a角非零界whole指数≤p^(a−1)。唯一相容c_p∈Z_p由原plus Q的j(B_im)=c_pη(v_Q)j(Z_Q)定，c_p≠0给whole指数≤p^v_p(c_p)，无需unit。actual quotient、usual局部、A/kerq norm cocycle、inert J=cσ与同Frob两place全部保留，见已归档完整证明。

[R131](results/R131-the-study-prime-theta-derivative-and-the-original-compatible-scalar.md)对充分大split p证明c_p≠0 iff通常Sha[p∞]有限；真实study-p regularization、Gauss p^j、通常finite-flat与primitive dual均保，详[至R137归档](notes/handoff-interfaces-through-R137-20261206.md)。惯性反向未声称；没有跨p非零。

[R132](results/R132-the-original-hamilton-table-as-a-signed-unary-theta-correlation.md)和[R133](results/R133-a-finite-field-resultant-and-the-absolute-original-hamilton-normalization.md)保原137×1逐角、opposite torsion、全旧type，严格定A137=−2；原H的有限域T_Q(x⁴)及字母gcd常数项精确恢复B⁴。[R134](results/R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md)、[完整3旧因子](results/R134-supplement-the-degree-three-reference-and-the-complete-old-factors.md)和[R135](results/R135-the-absolute-219-by-3-comparison-and-its-finite-field-resultant.md)保219×3原八值与四邻，实际P3=U³t，严格定A219=−1。两个固定常数均由全有限位/arch高度界与有限精确同余证明，非以有限数证代水平非零；完整校准、scope和归先见[至R135归档](notes/handoff-interfaces-through-R135-20261206.md)。

[R136原虚角正纤维与固定isogeny pencil](results/R136-the-original-imaginary-angular-factor-and-the-fixed-isogeny-pencil.md)把plus原B_im⁴精确化为G_+(0)^(8s)，其中J_Q(Y)∈{0,±1}、J(Y⁻¹)=−J(Y)，G_+=gcd(Y^n−1,J−1)。固定137同源B,C的结果式给旧Legendre两17轨period V∈Q(i,√(11−4i))×非挠；尚未与J_Q比较。两δ方向的完整marked Miller transport包括Hδ(D)⁻¹，校正后各为Z_Q^137，无新增独立高度。仍须证G_+(0)^8=Z_Q或直接原角水平非零。root/global全Gaussian证书重算一致。

[R135 Cartier补篇](results/R135-supplement-fixed-cartier-space-and-common-coefficient-height.md)以真norm-Q两参数把两原迹放入次数34/54固定RR空间；全部Q≤H角的共同denominator 2^O(H)、house exp(O(H))。原值为其O处坐标，其余坐标尚非same usual局部条件。

[R137原219整个主部](results/R137-the-entire-usual-primary-part-of-the-original-219-angular-product.md)现已补全：fixed fine3保真实g3，torus stabilizer b∈9Z3，old sheets12，fine原迹精确6H（非再用Φ*）。η后barρτ3/ρτ219，参考E3；R129全深single quotient、usual finite-flat、负χ73和inert同Frob论证逐项保持。通常Sha含阶p^a元⇒原两角modp^a全零；whole无限⇒全部p-primary角消失。所有例外固定，消去R107原ceil(a/2)损失。

[R136旧Legendre补篇](results/R136-supplement-the-original-trace-on-fixed-old-legendre-orbits.md)精确P137/Uδ=κΘχ(C/B)，κ²=−1/δ、κΘχ(R²)(0)=4。经真实separable E[π]及whole-function δ-invariant CRT lift，把原逐角写成固定两17轨上的Traceπ；对应范数族h=0导数保原H，但规范∞端恰1。旧η投影把每个非零Weyl translate压回−P/136，未生新独立usual行。全Gaussian断言root/global重算；该∞端不能改作R136 shifted V。

当前继续R132–137单一原theta trace及结果式到固定marked Miller值的实际互反，以及跨p原角阶供给。若仅有限成功p为S，R129/R137及两原表的even系数使Q≡9 mod16、Q≠1 mod每个S中odd素数的合适AP上两曲全部原B恒identity；必须在每个此类AP证明一次原B非identity。这里只是准确待证接口。只有完整证明列results，有限数证列notes。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28、16:59、17:19、18:10:28、18:46:51、19:21:50两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；17:10再403，17:18 probe仍拒，17:26:22恢复后先原子续交方向修订。18:11:31再遇403；18:26:02单probe恢复；19:08:38再403，完整待交稿保留，global唯一probe于19:23:48恢复。18:27 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: ca4a811054d926a7cafacff9fac525f21c195299
- private_read_commit: 22b7d72cb3836e61a50850a41983f1c2762853d9
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85 comment7461617885附完整方向纠正；7461947508登记R132及未决水平非零；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
