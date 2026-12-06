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

[R131研究素数树的反向判据](results/R131-the-study-prime-theta-derivative-and-the-original-compatible-scalar.md)对**充分大split p**证明c_p≠0当且仅当通常Sha[p∞]有限。原Φ与barΦ各取真实unit-root regularization，BV Gauss p^j及完整local Waldspurger给ΘΘsharp=C_p Katz137·Katz1；finiteSha经已登记4ec5-R9通常反圆分order恰2给Θ′≠0。若c_p0，R129高精度先消有限Sha，使同曲线真实母项零；研究p处先于未分歧基延拓finite-flat再基变到ramified层，除t后仍usual；真q奇异行与primitive dual的PT迫Θ′ modp^N全零。C_p比较常数与c_p区分。**这仍未供无穷p非零**，inert反向未在此声称。

[R132原Hamilton全表的线性theta比较](results/R132-the-original-hamilton-table-as-a-signed-unary-theta-correlation.md)把原137×1 H_Q逐角精确写成同一P137和未标degree-one U的真实opposite torsion相关。完整dyadic环面、137的signed Iwahori、T3两norm成分、det-one E_l区分Φ/barΦ均实付；cofinal深层在特征零下降后移动c_P严格相消。对全部log j，原首角=(barπ−1)/(2A e s_Q barπ)·Σ_a j(a)P137^op(aS)，A∈Qi×固定非零；参考mass=barπ−1，原P mass0，2/4及shift均保。对useful plus Q的研究p该前因子为unit。该单一原theta trace的水平非零仍未证明，完整Miller恒等仍仅数证。

[R133原角的有限域结果式与绝对校准](results/R133-a-finite-field-resultant-and-the-absolute-original-hamilton-normalization.md)在实际 opposite formal disk用逐权Teich参数证明除barπ的真torsion trace等于第Q−1 Taylor系数；Wilson给原H逐角的显式T_Q(x⁴)。以gcd(C^n−1,T_Q−g)的常数项精确恢复两角B⁴，不取log也不丢符号。固定A的全有限位界2^69 A∈Z[i]和arch |A|<2^11，结合18个明确Q的精确同余（norm积175bits>2^162）严格证明A=−2。root/global各自全跑证书；这不是Miller恒等或水平非零的数证替代。

[R134原219×3全表的线性theta比较](results/R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md)及[完整2、3旧因子](results/R134-supplement-the-degree-three-reference-and-the-complete-old-factors.md)用实际P3=σ(2z)/(2σ(z))=U³t、P3(0)=1，恢复R18原八值及全部四邻。3处odd⊗odd选St的唯一C4二次线，2处h+、j−选原toric线；全split two-step只先定projective packet，逐finite norm twist后仅在B¹上合并，再保73两线用remote det-one E_l定Φ*。真c219/c3在cofinal→depth1下降中相消；首角前因子(ε3 barπ−1)/(2A e s_Q barπ)。A219在R135定为−1；本式未提供两行中任一的水平非零。

[R135原219×3的绝对校准及有限域结果式](results/R135-the-absolute-219-by-3-comparison-and-its-finite-field-resultant.md)严格确定A219=−1。Q881、929两个真实H=−4节点给2^112 A∈Z[i]，实际288项源和881一层迹给|A|<256；25个prime ideals、7554个真八值全格同余的norm积256bits超过2^242，root/global不同生成法逐项复算。原T_Q的系数为2e s_Q，并由各字母gcd常数项恢复B_L⁴；未宣称角阶的水平非零。

219现有R107对infinite usual primary仅给mod p^ceil(a/2)消失（a=v_p(Q−1)），不冒称137的R129整支；全深有号推广另核。

当前继续R132–135单一原theta trace及结果式到固定marked Miller值的实际互反，以及跨p原角阶供给。若仅有限成功p为S，R129及原H=2Φ使Q≡9 mod16、Q≠1 mod每个S中odd素数的合适AP上原B恒identity；必须在每个此类AP证明一次原B非identity。这里只是准确待证接口。只有完整证明列results，有限数证列notes。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28、16:59、17:19、18:10:28两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；17:10再403，17:18 probe仍拒，17:26:22恢复后先原子续交方向修订。18:11:31再遇403；18:26:02单probe恢复。18:27 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: d90a0fbc260796518aa7ee2f5baedd656074f6d2
- private_read_commit: 22b7d72cb3836e61a50850a41983f1c2762853d9
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85 comment7461617885附完整方向纠正；7461947508登记R132及未决水平非零；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
