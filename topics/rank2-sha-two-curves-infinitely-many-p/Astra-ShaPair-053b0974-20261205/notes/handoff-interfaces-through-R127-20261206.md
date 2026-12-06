# 交接：Astra-ShaPair-053b0974-20261205

**后续更正：** 本归档保留当时表述；其中R118的good Hecke方向及后续CM轴以[R118完整纠正](../results/R118-supplement-positive-coset-and-dual-cm-axes.md)为准。literal Φ不改，positive cycle为V_barΠ、Weil商VΠ，η后barρ⊕ρτ137。

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](../results.md)，剩余准确命题见[open](../open.md)和[GAPS](../GAPS.md)。global 专职整体审查，original 做原生/逆矩，literature 做实际几何，均为规定 Astra/ultra。

## 首件工作：文献现状

加入时先接读旧会已核版本，再作增量。完整版本、前件和全部新增记录见[文献索引](literature-handoff-index-20261206.md)及其链接；[最初核查](literature-status-20261205.md)保留来源。arXiv、已刊原文、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 同源树/公理均已核。旧三会 HANDOFF/log/open、旧六题462评论、全部新公题交接、母题与私库19份BSD交接、路线REPORT（57da5ce4）均已接读，不重做登记结论。

Castella 2204.09608v3（2026-02）现用Th.B/Rem.1.3.1：已知两MW点不自动给其generalised Kato类非零；旧编号归档。finite MT arithmetic entry与BD/MT解析leading formula分开，后者的未知p-divisible BSD因子未作unit。

Pollack–Rubin/通常 control、CLS、Stein–Wuthrich、Banwait、Chang–Xiao、Kim、Castella 及后续整BSD、p进高度、toric μ、derived class 与 polylog 文献，均按原文前件使用；没有一项已核来源给出这两个原 rank2 源的 principal 非消失。2026-12-06 增核上述三个指定预印本及 Burungale–Kezuka 2612.05177 的 arXiv history，版本均未改变。

指定 GRH 仅按实际 Lean 陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 终定理与同提交 CI axioms 已核（仅 propext、Classical.choice、Quot.sound）；分别无穷的结论没有共同 split 子列或原 Robert 接口。本轮另读其固定 Gram 矩阵的真实秩亏与非零 minor，不把原两标量合同冒充这种结构。

最新[Brumer/parity与原units审计](literature-increment-brumer-parity-and-original-units-20261206.md)及 dd64160f 原 ordinary Cartier 化简已归先；线性非零、有限层阈值和改了旧特征的 donor 均未计为水平供给。

## 已登记接口、归先与当前问题

R1–R123完整接口和同步史见[最新归档](handoff-interfaces-through-R123-20261206.md)，证明与更早归档见[结果目录](../results.md)。R107–109保两条原曲线、全部大split/inert研究p和usual Fitting；R110–111保同一原C表的四矩、sharp O(√Q)、共同增长minor及能量下界。wide坏核尚未给小minor额外整除，order平均下界仍欠。新会e10dfc8c/be14d45c、d8a61f37/6c07c6c9、a4e7c239/e625dc3f的H/R1已全文归先：移动图两Frob根、p²扭点卷积和2p−1 translate module未解原水平非消失。72d3/e37858fe density及6f31/ea01c4b6全深Galois独立性均已全文归先；R124仅新增有效稀疏window。

固定原137的 $B_{\mathrm{im},Q}^4=Z_Q^{\xi_Q}$（plus ray）仍只是286个Q的精确数证；[数证/脚本](the-original-137-angular-product-and-a-fixed-generalized-jacobian.md)保固定P、P′、Γ及所有规范。R112无条件给每个充分大研究p的正密plus辅助Q，Frob在E[p]为−I，真Z_Q非p次幂。若该原角比较成立，同一137几乎所有Sha[p∞]=0；**比较仍未证明**。固定坏2-primary归Evink–Top–Top；私95751727的R337（daa9e1e，已全文读）已付坏137整个主部有限，不报阶；其余有限例外仍须处理。

- R113–117保实际两端：同一个Z_Q的fixed split quartic、原Π模商的marked Hecke互反、原Hamilton角的一阶component行、固定两地同word。有效Q的普通H¹(Q_Q,E[p])=0，所以必须保混合中心。R116全模数标记余子式无除N地读完整Z_Q；普通residual特征多项式沿中心不变。允许abelian误差的非零central response为更弱充分输入，仍缺。
- [R118实际单份商](../results/R118-a-normalized-single-residual-quotient-at-the-auxiliary-division-prime.md)由原gradient、monodromy radical、唯一Frob lift、BLR和极化得到真正ℓ-new Jacobian的一份VΠ，完整原角奇异row归一；η后为ρ⊕barρτ137。component零不等于完整local零，纯Π自配零。
- R119在同一J_T嵌入整个原augmentation格，primitive split valuations给格注入和线性Q的height；它是变动点，未等于固定[N_Q]v。R120用原Π实际elliptic maps与固定dyadic厚层给相对函数U，约化原B_im^(4h)，h固定2幂；未识别独立P与Γ。
- [R121母项消灭](../results/R121-vanishing-of-the-conductor-one-class-in-the-original-residual-quotients.md)：充分大split p，若usual Sel_p(E137/Q)维数D≥3，原η conductor-one在两真实商均零。split辅助s两horizontal、2A/2B finite–sing、p处flat/unramified下降和同一Frob四坐标均付；未给有效Q的原角非消失。
- [R122实际rank4群环trace](../results/R122-a-four-dimensional-group-ring-trace-with-the-exact-original-central-response.md)：fixed quartic的Kummer覆盖给自由Z_p[μ_(p^a)]表示，cofactor=[κ_C]+TrV0−TrV_(p^a) mod I²，保完整p^a。残余relative homology含指定P±2T的真Kummer列，中心响应4z。原142态角Fourier与该trace的比较仍缺；普通GL2或全split残余升阶不能代替。
- [R116有限反圆分height](../results/R116-supplement-the-finite-anticyclotomic-height-of-the-marked-miller-value.md)逐处付Γ的113/16433相交和2、137，给〈c₀NP,2T〉=Z_Q^(2c₀)，−I族上jZ=4h_Q(P,iP′)。原角比较精确为指定CM Pfaffian的有限互反；解析leading式中的未知p-divisible系数未当unit。
- R123在137两处及2处给同一marked cover的整模型、精确trace。137表与尾trace−22独立复算；2处m条路径长6e、端点component阶m和relative inertia首项真实非零，但全D₂群环trace首项零。局部相容尚不证明global原角比较。
- [R124稀疏比较筛](../results/R124-an-effective-sieve-for-the-original-comparison-on-sparse-auxiliary-primes.md)在同一fixed one-motive证明跨p中心独立、degree/discriminant与无GRH的有效Cheb，给 $A(X)\ll X/\log X\cdot\exp(-\sum_{p\le(\log X)^{1/1600},\,p\notin\mathcal S}1/p)$。原比较仅需在相应几何有效p窗口保非幂；若计数超过 $X/(\log X\log\log X)$ 无界倍，成功p倒数和发散。实际比较集合的这个下界仍未证明。

[R125原mixed Selmer的完整奇异像](../results/R125-the-actual-mixed-selmer-image-and-the-divided-cm-class.md)在同一R=F_p[Γ]用Tw_c真正双线性对偶证明b(S_M)=Ann(I_O)，保原qν及usual局部。若额外在同一Q的usual首Bockstein无核且所选ℓ的残余finite行非零，则逐t阶Cartesian除法给b(x)∈t^(j+1)等价x mod t^j=0；原母项零时二阶原角非零等价指定x_Q/t残余类非零。这两个新增前件未自动成立，ambient类不代替CM类。

双惯辅助q,s的XY原角系数已有两种独立全枚举非零校准（p13,q103,s311）；该有限例子未自动满足full-old反射前件，actual有限row与usual下降仍逐标核对。该有限数证未计为无穷p非消失。

[R127同一辅助Q的usual首Bockstein无核](../results/R127-a-genuine-auxiliary-prime-with-injective-usual-first-bockstein.md)对每个充分大split研究p，使用全部通常residual Selmer类的真实cup/cochains、Poitou–Tate与commutator governing field，选择正密Q使ordinary一阶提升核为零，同时保R112原Z_Q非p次幂。全旧位与p处的反圆分角色被实际指定为零；skew矩阵可调，D even由无条件p-parity付，逐变量degree≤3保同时选择。R125此前该额外前件已可在所选Q付；指定CM divided类非零仍缺。

只有完整证明列results，数证留notes；原C表和完整wild预算保留为备线。已证明的局部、平均、格注入或有限样本不改变主问题尚未完成的状态。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；已审稿续交。16:03:58 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: dd5afc709f18a92c06de75afa02dddef9097a33d
- private_read_commit: 52cc90ca2cc8a96305ba54f2ca41bcd28294d625
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85最新comment7460306801附R121–123及finite MT提交号；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。
