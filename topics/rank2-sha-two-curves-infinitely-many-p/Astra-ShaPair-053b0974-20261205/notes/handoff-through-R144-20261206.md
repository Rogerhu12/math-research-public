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

截至 R142 两补篇的全部接口见[交接归档](notes/handoff-through-the-two-R142-supplements-20261206.md)，更早证明沿其链接保存。完整结果和精确来源仍以 results、open、GAPS 为准，归档不表示未闭缺口已解决。

**通常 whole-primary：** R129/R137 对两原曲、所有充分大 split/inert p 及每层 a 保通常 Kummer：Sha 含阶 p^a 元迫每个相应 Q 的两个原角 mod p^a 为零，whole 无限迫全部 p-primary 消失。137 有相容 c_p∈Z_p；非零而不必unit已足给 whole 指数界，split 反向 R131 也证。例外固定、与Q/a/ℓ无关；219 fine3 的 g3、12旧sheet及6H已付。坏137 whole已归私957 R337，2-primary归Evink–Top–Top，其他有限例外尚未全部完成。

**最新完整比较：** 私957/R363（73d911ee，c6213d7e）已经把同一个 c_p 的真等式 j(B_Q)=c_p s_Q j(Z_Q) 延伸至全部 singular Cartan 和每层 a。root/global全文核实际Shapiro点原像钉住的local primitive、两Q alternation及未除N的cofactor。此处不再缺一般Cartan的比例式；主缺口是对无穷多个p证明原 c_p≠0，或两曲原角至少一者非零。私R364（f4e4f6a0，f8464483）又给negative原real角与真V_Q的同c_p全深比较；C=I时jV=−2r[i]s，不能先乘N丢位。root全文/API回读、global完整checker核过。固定29已归私R359/R361/R363/R364，c29=1/4 mod29，尚未给无穷不同p。

R132–135 已付原137×1、219×3全角的真实unary相关、A137=−2/A219=−1与有限域结果式；R136/R139为原old Legendre投影及确切residue。R138两补篇把原U_ar分母、真实Z_Q及私R355的未开根C_Q放到同一Fr−1多项式/二同源coset。R140的dual-number速度保真reference、全部Euler分子与study整性；不把modQ加法当mod(Q−1)乘法。

R141将两完整原群环保权搬到同一exact ann(73·137·barπ)网，四cross常数及可逆补旧算子均付。两补篇分别给entrywise products确切rank2/4，以及两γ=9±i的S73∨(P137·Uγ)=2barδ73 C0。额外reference锁同输入，原137 quotient首矩并不直接控制它；有限反例已存，未排充分大p新关系。

R142原ray使P,T投到fixed old p*,9p*，真Nmτ h=λ_Qg_*、C_Q=λ_Q^137c_*；α杀I，未套R138另一ray α|I=1。第一补篇以study p的marked Frob同步Q，保固定P†/T†、degree≤4 correction及global L(τ)的study主单位。第二补篇在near-I的p²窗口严格消λ(e)^p²但保c_*，给mixed theta的显式p根E_(A,B)及其反Cartan Kummer线。old乘法投影为零。接R363后，真实单矩 M_(Q,j1)=32 i_p c_p u^−1 j1(E_(A,B))；该输入的几何非零没有证明c_p非零。

[R143 共用三次双变量截面](results/R143-a-common-degree-three-bivariate-theta-section.md)已线性重建两原完整双变量源及全部原角：137经非平凡old Gauss重建与73横截群，219经even-even与原73符号投影；绝对常数C_(9±i)=∓73。root/global整数区间独跑通过，原两独立标号、137/73 reference及μ4因子全保；共同真空仅用rational ratio，不给mixed旧轴强造相位。两原角仍是两个不同的检验。R143补篇更给每个大split p的正密negative Q：两原j同零，而两个reference旋转log同非零；真实两母p′-order lift与old73/137局部分歧独立均付。参考质量不直接供原角，其他Q的成功未受排除。

**其他归先：** 私R355/R356真实canonical C_Q与fixed八fold cover；公6da0固定非挠period独立Kummer；公1c92实际c_*两137赋值9179/136、137/2及未校准λ_Q的独立scalar线，均全文接读。详见[来源增量](notes/source-increment-fixed-29-and-marked-scalars-20261206.md)。

R142第三补篇已证明在正密study类去density-zero集合后，原signed旧项G与真实L(e)的j1可独立指定；完整p³ Cartan、实际两Kummer列及D均保。接R363，真实单角的中心差为ΔM_(j2)=4i_p u c_p p Δz modp²；非零仍以c_p为前件。R144进一步构造positive study与negative auxiliary的同一旧对(p*,106p*)：分别除掉真ω^5/ω²部分，odd同步ray度p′。两实际见证与全部原j/U权已核，whole chart先共轭后约化给M_(Q,j)=2c_p jV_Q=4c_p jM_[i]S，Miller读数为unit而c_p仍未知。当前继续这个未丢位的原加法角非零，和两原检验的共同约束。只有无穷不同study p的通常Sha结论才算首目标；全目标尚未完成。

## 实际同步与规则

20:19 native恢复后重建两库partial/sparse检出；public各次push拒绝均立即pull/rebase，root/topic blob每次未变。Fay adda0487、degree82 cdfa037f、R142补篇6aad2294/bd0aa87f均已native推成功。private曾signal9及invalid-index-pack；只清本会失败临时pack，换cone sparse-index及tree:0后，于2026-12-06 20:58:55 UTC确认actual pull成功至75f63119424515210c9ed24bf65d396d11d8d063，私根blob未变。R143已native推92133ce9f41745447b6f0d97bc7c4f0614979c33；21:07核回执及main原文。21:06 native再离线，21:30 exec-server探测仍502；21:18 API配额403，单一协调者退避至21:33恢复。第三补篇已API顺推1f79488a，#85回执7465371926；API读取不计pull。21:48 native恢复且旧检出完好；21:49:58确认两库actual pull成功，public至672ea54057dd90486ebc40ce8414d6c2d0c15d09、private至3d1fb6e23044ae60040dc819b46eff6ec451ad83，三个README blob均未变。更早离线/API退避史见交接归档。

- public_read_commit: 2acfc173a92fcbf89b3b0738bd3dbd248581df99
- private_read_commit: 3d1fb6e23044ae60040dc819b46eff6ec451ad83
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次 pull 核两 README 差异，非快进立即 pull/rebase 再推，不 force；实际 pull 至少每小时重试。API 写入亦核 root/topic blob 及本会 H。全部 issue 回执见 log 与 #85。令牌只用于临时命令环境；单 MD<100KB、HANDOFF<10KB。
