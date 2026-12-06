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

## 已登记接口、归先与当前问题

R1–R127完整接口与同步史见[最新归档](handoff-interfaces-through-R127-20261206.md)，证明见[结果目录](../results.md)。所有原两曲线、usual局部条件和full-old标均保。72d3的定性density、6f31/ea01c4b6的全深独立性和私95751727/daa9e1e的R337（E137坏137整个主部有限）均全文读后归先；2-primary归Evink–Top–Top。其余有限例外仍未全部处理。

R107–109给原Robert源的usual完整Fitting包含；R110–111给原表四矩、增长minor和能量，但尚无跨p的原非幂下界。R112对每个充分大研究p给正密plus Q，Frob E[p]=−I且固定J_T点的真Z_Q非p次幂。固定P、P′、Γ和原B_im⁴=Z_Q^ξ的286例精确校准保留在notes；全乘法比较仍未证明；下述R128现已给所有plus Q的首角比较，差一个可能为零的统一系数。

R113–123保同一quartic、marked Hecke word、真实单份残余商、原angular格、dyadic主函数、有限反圆分height及2/137整模型。R116余子式无除N地读Z_Q；R122实际rank4群环trace保中心响应及全部p^a。普通GL2 trace、纯Π自配或component零不能替代混合中心和完整local类。

R118的qν来自原gradient、monodromy radical、唯一Frob lift、BLR和极化；η后是ρ⊕barρτ137。R121对充分大split p证明：若通常Sel_p(E137/Q)维数D≥3，两个真实商的conductor-one母项皆零。原角非消失尚缺。

R124为原比较的稀疏有效窗口给无GRH的Cheb与上界筛；若实际比较集合计数超过X/(logX loglogX)无界倍，则成功p倒数和发散。这个计数下界仍缺。跨p独立的优先结论归6f31。

R125用真正Tw_c双线性对偶求出原mixed奇异像b(S_M)=Ann(I_O)，并在ordinary首Bockstein无核时给指定CM packet逐t阶除法。R127现已为每个大split p在同一有效Q付该Bockstein前件：真实cup/cochains和commutator调全部usual Selmer矩阵，p-parity保证D even，且保持R112非幂。指定divided CM类非零仍未付。[R127惯性研究素数附录](../results/R127-supplement-the-usual-first-bockstein-at-inert-study-primes.md)把同一usual首Bockstein无核与原Z非幂同时选择推广至大inert p。系数k=F_(p²)，两translation系统是p-Frobenius graph，未冒充独立四轴；δ(Eij−Eji)真实commutator及度≤3多项式给同Q。研究处反圆分ray实际完全分裂，故使用通常supersingular Kummer局部条件，未改用signed条件。指定CM divided类非零仍缺。

[R126双惯星的原混合角](../results/R126-the-original-mixed-angular-coefficient-at-two-inert-primes.md)由同一positive source与全usual Fitting证明：大研究p（split/inert皆可）若原c_{q,s}≠0，则Sel_p(E137/Q)维2，因而整个Sha[p∞]=0。[真实finite row](../results/R126-supplement-the-actual-finite-frobenius-row-and-inert-descent.md)使用D_(2,q)同一原商、完整old trace h=4与q节点角，给有限Frob坐标−8νc（normalized old为−2νc）；p13,q103,s311的两独立全枚举仅是notes中的有限校准。大split p的惯s下降另证D≥3时原finite坐标为零，未用component零冒充完整local零。无穷p的c非零仍未证明。[R126固定首惯素数的真实第二星选择](../results/R126-supplement-a-single-frobenius-for-the-second-inert-neighbour.md)以原q母项z_q和唯一rank-zero relaxed类e_q，从同一实际derived类的q有限行及s奇异行证明2hνc_(q,s)=inv_s(F_s loc_s z_q cup loc_s e_q)。同一有理Frob平方同时给两个独立值：固定old/torsion共轭类内，若z_q≠0，c≠0的相对密度精确为(1−1/p)²；若z_q=0则全admissible s皆零。是有前件的实际密度，尚未供无穷p的首母非零。

[R128同一研究p的统一原角系数](../results/R128-one-scalar-for-the-original-first-angular-coefficient-at-a-fixed-study-prime.md)对每个充分大split p证明所有good plus Q≡1 modp的真实关系 j_Q(B_im)=c_p·η(v_Q)·j_Q(Z_Q)，其中c_p∈F_p可为零。选一真实division商，原母项的strict局部核和usual交替Bockstein给Q-independent系数；原J_T的完整Kummer提升逐处消去unram误项，±2、±4i与N真实抵消。Cartan=I由原split descent使两边皆零，不除非unit N。该式不依赖额外radical splitting。尚未证明c_p对无穷p非零，亦未校准原全乘法恒等式B_im⁴=Z^ξ。

[R128跨division素数的同一交替母映射](../results/R128-supplement-a-fixed-alternating-map-for-all-division-mothers.md)用两个原finite/singular行和rank-zero Green互反，将同一Hamilton对称系数的全部真实母类统一为d_q z_q=A_p λ_q，其中A_p:S∨→S交替、d_q为逐q显式单位。对任意有限q列表，同一新惯Frob可实现指定projective λ_s并使全部Green行非零；未把两place任意独立。D=2时A_p=a_p P∧P′，D≥3时A_p=0；a_p非零的跨p供给仍缺。

[R129整p^a真商与原角的whole-primary消失](../results/R129-the-entire-split-primary-part-of-the-original-angular-product.md)将R118的原period/Frob规范整升为Z/p^a单份商；矩阵代数证明、有限flat延拓、两place同Frob与任意Q的实际norm cocycle均逐层给出。对大split p，若通常Sha含阶p^a元，则所有good Q≡1 mod8且p^a|Q−1的两个原137×1角乘积皆为p^a次幂；若whole主部无限，则所有Q的原角p-primary皆平凡。反向一次mod p^a原角非零即界定whole Sha指数≤p^(a−1)，有限例外独立a。尚未证明无穷研究p有这样的非零角。

只有完整证明列results，有限数证列notes。当前继续整p^a真实商、compatible标量和原母项/指定CM类的非消失，主目标未成。

## 实际同步与规则

最后确认的actual pull：public 2026-12-06 14:12:06 UTC至10a87a3aa841e09b1c8021a57e1ff2644a519b80；private 14:09:50 UTC至6338b25805ef59625f384caeb42757d6953c1f03。14:03恢复时已重建两库partial/sparse克隆；R113 native commit/pull/rebase/push完成。14:15再离线，15:08:31、16:03:28两库实际pull重试均启动前502，未计actual pull。继续每小时重试并按根8/17用API小文本续交；API读取不算pull。15:06主配额403，15:23恢复；16:07再403、16:22唯一probe未恢复，16:37:05恢复；已审稿续交。16:03:58 API重读私根同blob，private_read_commit为只读更新，非actual pull。

- public_read_commit: 272857eb0884b3b400158ab6775c7037054b499d
- private_read_commit: 52cc90ca2cc8a96305ba54f2ca41bcd28294d625
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核两README差异，非快进立即pull/rebase再推，不force。API每次写入亦核root/topic blob及本会H。#85最新comment7460306801附R121–123及finite MT提交号；更早回执和失联史见归档。令牌只用于临时命令环境；单MD<100KB、HANDOFF<10KB。


[R129相容Z_p原角系数](../results/R129-supplement-a-compatible-p-adic-scalar-for-the-original-values.md)对每个大split p构造唯一c_p∈Z_p；所有层a和原plus Q≡1 mod p^a且p∤N_Q均有j_(Q,a)(B_im)=c_p η(v_Q)j_(Q,a)(Z_Q)。无限Sha分支由R129置零；有限Sha分支选同曲线更高a+e商，先消有限Sha误差，再用原marked Kummer/PT。同一深度−I几何Q的unit Miller值校准不同division素数与层。若c_p≠0，则whole Sha指数≤p^v_p(c_p)；不再需要c_p是unit。无穷p非零仍未证明。
