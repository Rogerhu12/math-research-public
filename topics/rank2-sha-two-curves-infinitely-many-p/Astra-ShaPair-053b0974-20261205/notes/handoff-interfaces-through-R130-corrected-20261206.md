# 已校正接口归档：通过 R130

本归档保留 Hecke 方向全文修订提交 e69abd5dd1ffc930adc7e496f8f5cc12d854ce1e 时的交接。当前状态见 [HANDOFF](../HANDOFF.md)。

# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](../results.md)，剩余准确命题见[open](../open.md)和[GAPS](../GAPS.md)。global 专职整体审查，original 做原生/逆矩，literature 做实际几何，均为规定 Astra/ultra。

**Hecke方向已校正（2026-12-06）：** 归先私957/R340（研究781d0eb6，blob03c9b4cd）的纠错，见[R118更正及完整依赖图](../results/R118-supplement-positive-coset-and-dual-cm-axes.md)。保持literal Φ与原角：positive cycle为V_barΠ，Weil商为VΠ，η后为barρ⊕ρτ137。R118–130的相关实际norm、两place奇异行、CM轴与全层商已一起修正；根独立精确复算全部3312态的T5给outgoing 4i、push −4i。没有由更正产生非消失结论。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件和全部新增记录见[文献索引](literature-handoff-index-20261206.md)及其链接；[最初核查](literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题与私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用Th.B/Rem.1.3.1：已知两MW点不自动给其generalised Kato类非零；旧编号归档。finite MT arithmetic entry与BD/MT解析leading formula分开，后者的未知p-divisible BSD因子未作unit。

Pollack–Rubin/通常 control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella 及后续整BSD、p进高度、toric μ、derived class 与 polylog 文献，均按原文前件使用；没有一项已核来源给出这两个原 rank2 源的 principal 非消失。2026-12-06 增核上述三个指定预印本及 Burungale–Kezuka 2612.05177 的 arXiv history，版本均未改变。

指定 GRH 仅按实际 Lean 陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 终定理与同提交 CI axioms 已核（仅 propext、Classical.choice、Quot.sound）；分别无穷的结论没有共同 split 子列或原 Robert 接口。本轮另读其固定 Gram 矩阵的真实秩亏与非零 minor，不把原两标量合同冒充这种结构。

最新[Brumer/parity与原units审计](literature-increment-brumer-parity-and-original-units-20261206.md)及 dd64160f 原 ordinary Cartier 化简已归先；线性非零、有限层阈值和改了旧特征的 donor 均未计为水平供给。

## 已登记接口、归先与当前问题

R1–R129完整接口与同步史见[最新归档](handoff-interfaces-through-R129-20261206.md)，全部证明见[结果目录](../results.md)。所有原两曲线、usual局部条件和full-old标保留。72d3定性density、6f31/ea01c4b6全深独立性、私95751727/daa9e1e的R337（E137坏137整个主部有限）均全文归先；2-primary归Evink–Top–Top。有限例外尚未全部处理。

R107–109给原Robert源的usual完整Fitting；R110–111给四矩、增长minor和能量，未给跨p非幂下界。R112对每个大研究p给正密plus Q，Frob E[p]=−I且固定J_T点的真Z_Q非p次幂。固定P、P′、Γ与全乘法式B_im⁴=Z_Q^ξ的286例精确校准仍仅notes；全乘法恒等式未证明。

R113–123保原quartic、marked Hecke word、实际单份商、原angular格、dyadic相对函数、有限反圆分height及2/137整模型。R116余子式保完整Z_Q，R122真rank4群环trace保中心与全p^a；普通GL2或component零不替代混合中心或完整local类。

R118的原qν来自真实gradient、monodromy radical、唯一Frob lift、BLR与极化，η后为barρ⊕ρτ137。R121对大split p证明D≥3时两商conductor-one母项皆零。R124仅新增有效稀疏比较窗口的无GRH上界筛；实际计数下界仍缺。跨p独立归先6f31。

R125在真实Tw_c双线性对偶中求b(S_M)=Ann(I_O)，并在usual首Bockstein无核时对指定CM packet逐t除法。R127已对大split与inert研究p，在同一有效Q付Bockstein无核和Z非幂：inert使用实际p-Frobenius graph，研究处ray完全分裂，保通常supersingular Kummer。指定divided CM类非零仍缺。

R126原双惯星系数c_(q,s)由同一positive source与全usual Fitting满足：大研究p下c≠0⇒Sel_p(E137/Q)维2⇒whole Sha[p∞]=0。真实D_(2,q) finite row在完整old h=4时为−8νc；13/103/311两全枚举只作有限校准。固定q时，实际互反给2hνc=inv_s(F_s loc_s z_q cup loc_s e_q)；原母z_q非零才在指定同Frob共轭类内给相对密度(1−1/p)²，z_q零则全s零。无穷p首母非零未证。

R128已对每个大split p证明**全部good plus Q≡1 modp**的原首角比较j_Q(B_im)=c_p η(v_Q)j_Q(Z_Q)，c_p可零，无额外radical splitting；Cartan=I两边都由真实下降为零。跨division真母另统一为d_q z_q=A_p λ_q，A_p交替；D=2是a_p P∧P′，D≥3为零。既未校准c_p为特定常数，也未证无穷p非零。

R129将原商整升至Z/p^a，有限例外独立a。若通常Sha含阶p^a元，则所有good Q≡1 mod8且p^a|Q−1的两个原137×1角都是p^a次幂；whole无限则所有Q原角p-primary消失。一次mod p^a真实角非零即使whole主部有限且指数≤p^(a−1)。保完整norm cocycle与A/ker q的invariant lift，不要求任意Q的Hecke norm系数在原商上为零。

[R129相容Z_p原角系数](../results/R129-supplement-a-compatible-p-adic-scalar-for-the-original-values.md)对每个大split p构造唯一c_p∈Z_p；所有层a和原plus Q≡1 mod p^a且p∤N_Q均有j_(Q,a)(B_im)=c_p η(v_Q)j_(Q,a)(Z_Q)。无限Sha分支由R129置零；有限Sha分支选同曲线更高a+e商，先消有限Sha误差，再用原marked Kummer/PT。同一深度−I几何Q的unit Miller值校准不同division素数与层。若c_p≠0，则whole Sha指数≤p^v_p(c_p)；不再需要c_p是unit。无穷p非零仍未证明。

[R130实际第一division cover上的饱和CM点](../results/R130-a-saturated-cm-point-on-the-first-division-cover.md)取原D_(2,q)的真C_p étale cover、完整old/Hecke/deck分量，在全Tate格中饱和相交并以Weil对偶取真实整商，不除未知congruence degree或different。Cartan–Leray去Eisenstein误项和原graph唯一性识别两残余sign；inactive Gross–Zagier投影真实为零，active点的λ-primitivity等价原z_q非零，亦等价R126某c_(q,s)非零。实际MW坐标由整Hom和残余H⁰=0保证。单次复导数非零只给非挠，未自动给λ-unit，跨pprimitive供给仍缺。

[R129惯性研究p的整层推广](../results/R129-supplement-whole-primary-and-compatible-scalar-at-inert-study-primes.md)将whole-primary消失、精确指数界与唯一Z_p标量覆盖到全部充分大研究p。真实O=Z_(p²)两idempotents保J=cσ，三条rational primitive方向的strict核提供dual；同Frob的两place项是AZ Y^p+B(Z′)^pY，不能冒充四个独立坐标，固定Y=1用非零次数≤p多项式实现矛盾。研究p处ray完全分裂，仍用usual supersingular Kummer。深度−I真Z的unit值把O/p^a标量强制降回Z/p^a。现在原137×1角在Q变化时若出现无穷个大素数的非平凡主部，即完成原题；这样的原角阶供给仍未证明。

只有完整证明列results，有限数证列notes。当前继续真实CM donor的整primitivity和原角阶的跨p供给；主目标未成。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28、16:59、17:19两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；17:10再403，完整修订稿留存，global单点退避probe，已审稿恢复后续交。16:03:58 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: 0123b893e6493e99f79443ae1ecd29b4418e2524
- private_read_commit: 6b7816f3c96e51d6bc7f595fa0cf99d7937004ec
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85 comment7461263249确认R340方向错误及修订；此前7461031219附R124–128及精确未决系数；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
