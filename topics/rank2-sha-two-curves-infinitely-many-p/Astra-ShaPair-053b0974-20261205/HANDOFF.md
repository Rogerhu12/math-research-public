# 交接：Astra-ShaPair-053b0974-20261205

## 目标、状态与协调

对固定 $E_{137},E_{219}$，证明无穷多个 $p$ 上至少一条通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，持续研究。** 达标后还须同一曲线几乎所有 $\Sha[p]=0$，并处理有限例外主部。通常 Kummer 局部条件保留。本题 README、私库 QUEUE 已存在，未修改；来源只读，文件均在本会目录。

协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。全部证明见[结果目录](results.md)，剩余准确命题见[open](open.md)和[GAPS](GAPS.md)。global 专职整体审查，original 做原生/逆矩，literature 做实际几何，均为规定 Astra/ultra。

## 首件工作：文献现状（2026-12-05 台北）

先接读旧会已核版本，再做增量；完整版本、定理和限制在[文献记录](notes/literature-status-20261205.md)，另有[原根与Weil增量](notes/literature-increment-primitive-roots-and-weil-20261205.md)。

- 已核 Pollack–Rubin刊版§§6–8/原usual control、CLS I/II、Stein–Wuthrich、Banwait2609.08431v1、Chang–Xiao2611.38422v1、Kim2609.15328v2、Castella、2612.04472v1、2612.05177v1及已刊CM整BSD、p进高度、sigma、toric μ定理；逐项scope、版本与原文在上述文献记录。它们没有提供本两原rank2曲线所缺的principal非消失。
- arXiv、已刊原文、Hexagon、Zenodo、作者GitHub、openai/math、指定RH Lean同源树及公理已核；原GRH仅按其实际陈述使用。Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7三条终定理/同提交CI的axioms仅propext、Classical.choice、Quot.sound；两个分别无穷结论不带共同split子列或原Robert接口。

旧三会日志/open、全部新公题HANDOFF、旧6题462评论与#84/#86已读；母题、私库19份BSD交接、路线REPORT（57da5ce4）已核。旧MW反对称高度与Robert平移保留，未提供usual余商或净预算闭合。

已核Agboola2026与Burungale–Disegni2020的非零前件/变参scope，见[高度增量](notes/literature-increment-heights-and-reciprocity-20261205.md)。BCGS2026不界最小支持，Buium–Poonen2009只检实际CL关系，见[全导子与CL增量](notes/literature-increment-kolyvagin-and-canonical-lifts-20261205.md)。R188 arbitrary-pair先例已归先。Castella–Sano2611.34704v1的finite-Sha、非CM残余像及辅助torsion前件已核，见[等变Heegner增量](notes/literature-increment-equivariant-heegner-scope-20261205.md)；未给本题供给。

已核[多支容量/分行量词](notes/eight-marker-adelic-multibranch-scope.md)：BCL、CL–Noûs、Herblot、CDT均未给逐p挑一支的免费全位判据。已刊Fuchs等2026 Prop3.8/原S_sq逐项核，应用见R99全odd补充；Wei Zhang(11.1)、Voight28.5.3原文用于R100。新会8c3a7e1d R1及b3775ba7 R1已全文归先，近似/exact Laurent优化不重做。六新会交接已接读。另核2604.20662v1的Conj4.8/Lem4.10及2508.08472v2前件，见[polylog增量](notes/literature-increment-polylogarithms-and-wieferich-20261206.md)。2611.09192v1、已刊definite toric-period与global splitting增核见[增量](notes/literature-increment-derived-classes-and-definite-toric-periods-20261205.md)。

## 当前已证接口

完整证明、归先和适用范围见[结果目录](results.md)及[前段目录](notes/results-through-r70-20261205.md)；旧结论不重做。以下保留当前计算所用接口。

- R32/旧4ec5 R9保完整usual Selmer的anti-Katz/Jordan接口，不删未知Sha余商。R43原signed平方和完整measure/annuli已付；R86–94对全部大split p有usual primary有限 iff 原M′非零，并保精确Γ/Sha长度、old相位与首项整性。p233仅首模p零而v_pM′=1，成功标准不能缩成modp。
- R57–98的负311 donor、fixed old各桥、physical非代数/非D-finite、全位wild/nongenerator/marker费用及原trace-zero双边账均保存在结果目录；全χ μ=0、principal λ界和有限markers均未给principal非消失。


- R99：原complete W_j有固定Gaussian alphabet，完整Hecke树与ρ=−219/137反射；原product阶≥r iff全部tame和w_j∈I^r，双bad给third primitive全整。真rational slope周期零、residue/log标签states无界均已付。relative tensor反轴恒j+O_p(1)，正轴r>h为0、r≤h为j+O_p(1)；centered第三primitive一个Q(i) identity读数保完整阈值。新oriented square精确w²=C₀²√(k₁₃₇k₂₁₉)/(4qη₁)[ρH₁₃₇/H₂₁₉]A₁₃₇♯A₂₁₉，doublebad给二/三次矩l^⌈a/3⌉、l^⌈a/6⌉；第一矩l^⌈a/2⌉无条件。Fuchs族的整个odd商I⁴和同q determinant读数已付，尚缺其无限本位非零。

- R99全塔：Fuchs族整个U_J有64W_J∈I⁴；任h≤3 compatible full generators的zero-augmentation primitive乘64全整，同一Haar方向全塔house≪B√|U_J|log^h(2|U_J|)Jlog²(J+2)。fixed rational rotation真span维数≥φ(q^(J−1−a))，不能借有限Brandt值构造有限维log反演。两原self表逐点为C/e_d V_d，故同一前件也各有64X_d∈I⁴；base、phase、完整parent核定。新同时零池在正密度J上有≫q^(J/2)/loglog(q^J)个两原对角strict zero sites；原Gaussian四平方返回已付。Sardari已证6+ε进一步给每c₀ modq^k中的实际共同零盒，只要q^k∏ℓ_i^H_i≤q^(J/(12+η))；同一raw二阶primitive为整数等差/加法分离片段，仍不等于wild纤维零或principal非零。

- R99真composite：任有限good Gaussian单轴素幂α的同一完整X_α仍有固定alphabet；G_βG_α规范给绝对反射。first删除保两horizontal平移，higher保真实root fibre。cofinite双bad给非cyclic全群64I⁴；明确cyclic商后一个Q(i) identity/正有理读数精确跟踪各study分母，真实√modulus house尚未突破。

- R99对角新接口：同一actual X¹³⁷,¹³⁷+3X²¹⁹,²¹⁹=Y为固定integer alphabet。对q=1(mod4),−1(mod3)，绝对pure相位ε_d^J、a₁₃₇²,a₁₃₇a₂₁₉,a₂₁₉²∈Q_q与−3 nonsquare给原Y的T²系数非零 iff 至少一原M′非零。真composite wild-only cyclic quotient的两个centered差逆在identity给z∈Q，各q_i分母exact J_i−1−min_d v(Ca_d²)，双bad则为0；无其它分母素数。两行真实不同Euler用common companion return保mod q_i同单位。house仍含全部tame纤维与√|G|，未证明任有限例外外出现增长。

- R100：原signed W的disc3 Brandt、exact good谱、B×延拓和唯一Gaussian CM lift已付；完整even angular角色（含tame/inflated）的old genus精确为λ₀=τ_D⁻¹χ₁₃₇N，Hecke两因子就是原137/219。共享study的多split辅助与两不同惯性首星均有真实oriented square模norm ideals；任一bad迫双惰星first×first mixed的ℓ^ceil(a/2)，真实unit供给仍缺。

- R100全fixed-S translates：保原λ₀与完整ordinary父层后，全部任长非交换words的实际整measure恰生成原(M137♯M219) ideal；无T-pole。raised parent非零可全在新s-unit角色，inert首星norm/log再投影也可全杀；此路不能凭换向量降低原阶。

- R101：固定H=U((1+100i)z)−U((1−100i)z)在每个大split p的principal首导exact ℓ(β/barβ)(1−barπ⁻¹)≠0；包含degree13原公共divisor且固定全纯Bezout已付。四权真实厚化在双bad下逼D≥4k−1−v(M′H)。全cone保ρ=p·barπ⁻²后，strict saving iff 所有tame θ的M_H属于ε=+原M_d的bounded angular ideal；满足即B=1、D_k≤C_p的完整base表示。全annuli精确分离和异深四权给ideal失败时D_k≥(2/s)k²−O_p(k)，故o(k²)上界已足够。无同号源大k无解；原principal共根仍未排除。两原V_k各自的全Spec支持已收至Y=0；char0最大Smith指数4k+O_p(1)，整闭点成本仍欠。

- R102：两原supersingular first-layer的Hp≥0、B²Hp∈Z（B固定）及Hp≡−(a137²+a219²) modp已证；p≡3(4)时p∤Hp即至少一原Sha[p∞]=0。尚缺无限p的非零余数。

## 当前路线与未付处

R64原single/double支持及R86–94给固定p的usual有限双向判据；需无穷moving p排除两原principal M′同时消失。共同AP上的1244U_q全角张量、完整负母principal及trace-zero X都是原接口，尚无独立水平非零下界。

当前优先固定theta差donor的精确一阶非零如何经完整isogeny系数表示传入原两P_d，以及原Y有理分母/原mixed矩供给。前者已等价于全θ原同号Mellin ideal，尚缺该前件；当前主攻subquadratic系数预算。新真实old差test可保全部原零盒、Hecke law、finite alphabet却无条件2I⁴，不能忽略原old投影。原Hankel/Padé仍保wild、nongenerator、marker-split及arch费用，raw零池或nonprincipal非零不移作principal。

#85/#84/#86同步及提交号见[协调记录](notes/coordination-backlog-20261205-1902.md)。较早路线和已排除的桥均保存在结果/open/GAPS，不重做。

## 实际同步与规则

01:38:56 UTC public实际pull至8ecd2cc49f1，root/topic未变，f57bc26f完整入native；private最近成功actual pull仍00:45:09 UTC、16182ab35185；01:38起重试两次ENOSPC，正改稀疏index再pull。#85内容限流未解除，待评正文/提交号已保存。

- public_read_commit: d367bf2c3481c901692875254ce1be2e7f373153
- private_read_commit: 16182ab3518598b9f0031b13f83dbcc8c6daf35f
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核差异且至少每小时同步；非快进立即pull --rebase再推，绝不force。令牌仅临时命令环境；单MD<100KB、HANDOFF<10KB。旧open移[历史记录](notes/open-through-r46-20261205.md)，当前open保精确剩余命题。
