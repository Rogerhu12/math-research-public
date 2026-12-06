# 交接接口归档：截至 R123

**后续更正：** 本归档保留当时表述；其中R118的good Hecke方向及后续CM轴以[R118完整纠正](../results/R118-supplement-positive-coset-and-dual-cm-axes.md)为准。literal Φ不改，positive cycle为V_barΠ、Weil商VΠ，η后barρ⊕ρτ137。

# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](../results.md)，剩余准确命题见[open](../open.md)和[GAPS](../GAPS.md)。global 专职整体审查，original 做原生/逆矩，literature 做实际几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件和全部新增记录见[文献索引](literature-handoff-index-20261206.md)及其链接；[最初核查](literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题与私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用Th.B/Rem.1.3.1：已知两MW点不自动给其generalised Kato类非零；旧编号归档。finite MT arithmetic entry与BD/MT解析leading formula分开，后者的未知p-divisible BSD因子未作unit。

Pollack–Rubin/通常 control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella 及后续整BSD、p进高度、toric μ、derived class 与 polylog 文献，均按原文前件使用；没有一项已核来源给出这两个原 rank2 源的 principal 非消失。2026-12-06 增核上述三个指定预印本及 Burungale–Kezuka 2612.05177 的 arXiv history，版本均未改变。

指定 GRH 仅按实际 Lean 陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 终定理与同提交 CI axioms 已核（仅 propext、Classical.choice、Quot.sound）；分别无穷的结论没有共同 split 子列或原 Robert 接口。本轮另读其固定 Gram 矩阵的真实秩亏与非零 minor，不把原两标量合同冒充这种结构。

最新[Brumer/parity与原units审计](literature-increment-brumer-parity-and-original-units-20261206.md)及 dd64160f 原 ordinary Cartier 化简已归先；线性非零、有限层阈值和改了旧特征的 donor 均未计为水平供给。

## 已登记接口与归先

R1–R120完整交接见[归档](handoff-interfaces-through-R120-20261206.md)；全部证明、原source与更早归档见[结果目录](../results.md)。R107–109保两条原曲线、全部大split/inert研究p和usual Fitting；R110–111保原C表的四矩、sharp O(√Q)、共同增长minor及能量下界。wide坏核尚未给这些小minor额外整除，order平均下界仍欠。新会e10dfc8c/be14d45c、d8a61f37/6c07c6c9、a4e7c239/e625dc3f的H/R1已全文归先：移动图两Frob根、p²扭点卷积和2p−1 translate module未解决原水平非消失。72d3b519/e37858fe已接读R112 density/跨pCRT，不重做。

## 正在推进：同一原角矩的混合几何比较

完整接口和既往范围归档在[最新交接](handoff-interfaces-through-R117-20261206.md)，证明逐项在[结果目录](../results.md)。

- 固定原137的B_im^4=Z_Q^ξ（plus ray）仍只是286个Q的精确数证；[数证/脚本](the-original-137-angular-product-and-a-fixed-generalized-jacobian.md)保固定P、P′、Γ及所有规范，不以样本宣统一恒等。
- R112无条件给每个充分大研究p的正密plus辅助Q，真Z_Q非p次幂；若待证plus比较成立，同一137几乎所有Sha[p∞]=0，有限例外仍未付。
- R113给Z_Q的固定split quartic全角式；R114给原Π模商的真实marked Hecke主除子及互反值Z_Q；R115给左端原全角一阶矩的另一个惯ℓ-new component表示。两个实际scalar尚无global compatibility。
- R116证明任何有用Q的普通H¹(Q_Q,E[p])皆零，H¹(μp)≅H¹(J[p])，所以必须保混合中心。允许abelian误差的非零central response是更弱充分条件，仍未证。
- [R116全模数余子式](../results/R116-supplement-the-full-torus-value-as-an-oriented-frobenius-cofactor.md)对每个m|Q−1无除N地给det(F−1:V_m/μ_m→J[m])=Z_Q^((Q−1)/m)，m=Q−1恢复完整Z_Q。该fixed one-motive的标记余子式有真中心响应；任何特征p普通Frobenius特征多项式沿该中心皆不变，不能替代它。
- R117用fixed G在ℓ0与Q两处精确读原权和角；canonical eigenvertical的generic restriction为零。固定ℓ0不保所有研究p的component character，两个局部读数没有自动成同一Kummer类。

- [R118实际单份残余商](../results/R118-a-normalized-single-residual-quotient-at-the-auxiliary-division-prime.md)从原图gradient、monodromy radical、唯一Frob lift及BLR取得真实ℓ-new Jacobian中的一份VΠ与极化商，原角奇异行的标量完全归一；η后为ρ⊕barρτ137。component零不等于完整local零，同一纯Π copy的Weil自配恒零，mixed中心仍欠。

- [R119原角格的整群嵌入](../results/R119-the-original-angular-lattice-in-the-fixed-generalized-jacobian.md)在同一J_T给全部augmentation词的真实扭点除子与torus值，connected约化正是原B_im⁴；CM primitive divisors在另一全split素数读完整整数权，给格注入和线性Q的height下界。该变动点尚未等于固定[N_Q]v，交换两素数也不保R116非幂接口。

- [R120同一Π的dyadic读数与相对函数](../results/R120-the-dyadic-reading-and-the-original-elliptic-quotient-function.md)在真实classical模曲线固定有限2-adic厚层读原Hamilton全权；toric-zero的有限2幂平均给由真实elliptic maps决定的主函数U，原加权相对除子在同一J_T的约化为B_im^(4h)。U保持Π与原T，仍未识别独立P及Γ决定的固定Miller点。

- [R121导子一母项消灭](../results/R121-vanishing-of-the-conductor-one-class-in-the-original-residual-quotients.md)对所有充分大split研究p，若usual Sel_p(E137/Q)维数D≥3，则R118两个真实残余商中的原η母项皆零。split辅助s的两horizontal、2A/2B finite–sing符号、p处flat与unramified下降和同一Frob四坐标Cheb均保；仍未给R112有效Q的mixed中心响应。

- [R122真四维群环trace](../results/R122-a-four-dimensional-group-ring-trace-with-the-exact-original-central-response.md)用固定quartic的Kummer覆盖，构造自由秩4的Z_p[μ_(p^a)]表示；原cofactor=[κ_C]+Tr V0−Tr V_(p^a) mod I²，保完整p^a。其残余relative homology含指定P±2T的真Kummer列，沿R112中心响应4z。原142态角Fourier与该trace的比较仍未证，普通GL2或全split残余升阶不能替代。

- [R116有限反圆分height](../results/R116-supplement-the-finite-anticyclotomic-height-of-the-marked-miller-value.md)逐处付原Γ的113/16433相交修正和2、137处，按固定Artin/J取向给〈c₀NP,2T〉=Z_Q^(2c₀)；−I族上jZ=4h_Q(P,iP′)。原角比较精确为带ξ的CM Pfaffian有限互反；已核文献的解析leading式仍不替代它，未知p-divisible系数不可当unit。

- [R123在137的实际整约化](../results/R123-the-actual-marked-quartic-at-both-places-above-137.md)给原quartic全部mod137²分歧点、三点cluster、主conic与m条elliptic tails，原A_m表示整分为两自由rank2；尾trace−22和主角矩−1/(ab)已精确复算。对p∤136，其全decomposition group上一阶trace及cofactor皆平凡；局部型相容不证明原Hamilton比较。

- [R123实际dyadic模型](../results/R123-supplement-the-dyadic-monodromy-and-trace-of-the-actual-marked-cover.md)由原E上的tame m-cover给m条等长6e路径和m个E分量；端点差的component阶恰m，relative monodromy真实保一阶I符号。全D₂上的trace却精确为Tr E+1+χ_cyc−(χ_cyc−1)Norm/m，其首项为零；原M在固定good域良约化，不能以nonzero inertia matrix冒充中心trace。

原C表与完整wild预算作为备线保留。普通Hecke唯一线、固定或变模数非零minor、prime-to-p扩域的新角色均不自动给原bad条件。只将完整证明列results，数证留notes；主目标未完成。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31两库实际pull重试启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；未丢失已审草稿。15:30 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: 22a4bb5d10ad2989c24710624d7c65dc693a9ffd
- private_read_commit: 42a8e7d5c73c24dfc06f575a5c5a574946f8b84d
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85最新comment7459470714附R117、R116余子式及R118–120提交号；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
