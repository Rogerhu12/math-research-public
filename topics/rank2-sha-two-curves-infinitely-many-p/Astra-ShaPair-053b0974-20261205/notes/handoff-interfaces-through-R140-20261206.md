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

截至R137及R136旧Legendre补篇的完整接口见[上一交接归档](notes/handoff-interfaces-through-R137b-20261206.md)。R112对每个大研究p供正密度plus Q使真marked Miller Z_Q非p次幂；R128–131给原角同层唯一c_p∈Z_p，c_p≠0即可界whole指数，split情形亦有反向。c_p的跨p非零未证。方向已纠正，usual局部条件保持。

R129和R137现均覆盖两原曲、全大split/inert p及所有深度a：通常Sha含阶p^a元⇒每个相应Q的两个原角modp^a零；whole无限⇒其整个p-primary角消失。R137真实fine3保g3、b∈9Z3、12旧sheet及fine trace6H，解除了旧ceil(a/2)损失；例外独立Q/a/ℓ。

R132–135逐角识别原137×1、219×3真实theta相关，完整旧type和绝对常数分别−2、−1；有限域Taylor与字母gcd精确恢复B⁴。R135固定Cartier RR维界34/54及共同高度不自动增加usual行；Q929原H=0、高坐标142≠0的反例已存notes。R136 plus B_im⁴=G_+(0)^(8s)，固定137同源pencil、shifted旧Legendre period非挠；规范marked transport均Z_Q^137。原P137/Uδ=κΘχ(C/B)、κ²=−1/δ，真正全旧轨Traceπ保原H，但规范norm∞端1；oldη投影仍rank1。

[R138原迹与同一Fr−1除法函数](results/R138-the-original-angular-trace-and-the-frobenius-minus-one-division-function.md)用Qu+Ev=1、α=barπ−1、E=N−(a_Q−1)²，在真奇核以Bπ及Bk/Bα插值U_ar，得到原H的特征零mixed trace，保任意good study p读数。共终π≡5 mod8、2 mod137上，真实α-trace及其Wα=Σα/Σ^N给全部F_Q点核；Wα modbarπ=yL_N(x²)，固定Z_Q取其两个原marked导数比。偶α核留在E1，不经[2]冒充双射；研究p|N时不逐项断言1/α整。两种读取已放到同一函数，但原角乘积到Miller或AP非identity尚未证明。

[R139原219旧73两轨](results/R139-the-original-219-section-on-the-two-old-isogeny-orbits.md)精确P219/P3δ=κΘχ(R)、κ²=−4/δ；真even度3 multiplicity保原四邻，全部55系数根核，signed平方矩0、立方矩−3。单一旧L、实际代数residue给Sω=κΣr_A dlog L(Z−A)，真实reference权与old3均保。分离端逐角Trace及规范norm∞端1；R=r·[1+i]^*r使旧非挠单位在终值相消。root/global全exact脚本及全文核；未把加法迹或旧单位当原水平非零。

私957/R355（c5ea8e32，canonical48e4b35a）已全文归先：原v在J_T的真half和canonical C_Q∈(F_Q×)^4、C_Q⁸=Z_Q；全角Π_Q^+/C_Q∈μ8仍未证，五例只校准。

[R140全原角的相对Weil符号](results/R140-a-relative-weil-symbol-for-the-full-original-angular-row.md)在特征零用真正P_d′,ar作速度、group-log整数lift作权，显式slopes f_J及balanced O项给dual-number principal divisor。固定旧L互反与实际κr_A线性和恢复全部Xi、完整群环H及任意modm原角首矩；2/4、两个Euler分子、usual研究处整性都保。未把代数residue当整数幂，也未由modQ加法推mod(Q−1)乘法。root/global全文独核。

[R138二同源补篇](results/R138-supplement-the-shared-unary-polynomial-on-the-two-isogeny-coset.md)在全部good plus Q精确Bα(X)=∏_{v^n=−1,χ(v+4)=−1}((1−X)²−vX)，有N/8因子；原Z_Q=∏ c⁸(x_+/x_−)²(v−v_+)/(v−v_−)。同一原U_ar分母，偶核sign严格相消。此集合是固定φ:E1→y²=x³+4x非平凡有理coset的μ4商，原marks在平凡coset；不需R138较强ray。根/global全文核，根5个独立Miller比较一致。它与原J_Q正纤维的完整乘积比较仍未证。

当前继续R132–140单一原theta trace及结果式到固定marked Miller值的实际互反，以及跨p原角阶供给。若仅有限成功p为S，R129/R137及两原表的even系数使Q≡9 mod16、Q≠1 mod每个S中odd素数的合适AP上两曲全部原B恒identity；必须在每个此类AP证明一次原B非identity。这里只是准确待证接口。只有完整证明列results，有限数证列notes。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28、16:59、17:19、18:10:28、18:46:51、19:21:50两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；17:10再403，17:18 probe仍拒，17:26:22恢复后先原子续交方向修订。18:11:31再遇403；18:26:02单probe恢复；19:08:38再403，完整待交稿保留，global唯一probe于19:23:48恢复。18:27 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: 34bf340d23849c9682ea4dafd0869041ecaad983
- private_read_commit: 22b7d72cb3836e61a50850a41983f1c2762853d9
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85 comment7461617885附完整方向纠正；7461947508登记R132及未决水平非零；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
