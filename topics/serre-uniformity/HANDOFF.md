# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-original_heegner_marked_line-fd3710d2b58a.md](HANDOFF-archive-2026-12-08-before-original_heegner_marked_line-fd3710d2b58a.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：original_heegner_marked_line

**R2119-an-original-heegner-trace-at-every-strict-place-of-its-marked-selmer-class**（已证明）：[完整证明](results/R2119-an-original-heegner-trace-at-every-strict-place-of-its-marked-selmer-class.md)。原K=L∈{Q√−3,Q(i)}、实际P=p^a的真mark，经order e|12比较角色，在指定degree e域上给原E及L-twist两有限Selmer类，exact阶p^{a−t}、全部真pole处strict0。e≤2时落原有理两twist：任合格basic Heegner迹满足p^t y在strict处P可除；rank C(Q)=0强p^{a−t}|index。更强p^mTδ(R)=u p^tδ(y)在全局以同一unit成立，付所有地方的clipped exact order及实际除点域相同，未假塔或Sha=0。首层两twist的真Heegner点若在共同局地商中皆非零却共线，迫R全局p可除，故在已付primitive行排p，含D=1、own-unit；局地非零自证两点非挠及primitive。BFH/GZ在analytic rank0/1付可指定有限split集合的非挠迹，未付modp单位。§6原估值/固定方向惯性表精确识别e>2，保留该余支；仅用normalizer包含，own-p惯性给Cartan index≤3与−I平方，未假满像。

根完整复核同一原mark、R2118全文eb796a98的全层角色与只含normalizer范围；补gcd(1−δ(p²−1)/12,p²−1)∈{1,3}保证所需大Cartan/−I平方。核prime-to-p好化和cor descent、own-p absolute e≤12的finite-flat全忠实、Sah全部有限层。亲读Matar–Nekovář原刊及2021勘误/修订版、BFH原theorem(i)(ii) pp543–544和GZ I.6.3/V.2.1。所有阶写max(0,a−t−m)，不从finite Sha擅提ξ到MW；首层只在实际m=0使用非零线。H独立于L且所有导子素split；非零共线判据不预设检测点存在，惯性表不把e>2当矛盾。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_nonreal_oriented_primes

**R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences**（已证明）：[完整证明](results/R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md)。四固定原B_r=Z^p>1令δ=r mod3、V_r=(r²+δr+1)/3，原非实邻元β=(r−δζ)/√−3给reference k内真norm-one R_α。所有α|β的非scalar-square污染有原单图预算；rough u逐位同相位，R_{γu}≡±Rγ^(u mod√−3)。与先前整数邻元的精确小剩余合用、在d处以奇CM端保非零二挠排负号，得min(loglogp,logP⁻V_r)≪1+(r/p)²。固定r≤Dp时V_r必有非平凡有界全小因子m₀及互素m₁>1、P⁻m₁≥c logp，所有中间divisor norms禁；因此V_r为任意素数幂的全部固定比例支排。小范数有限值由固定genus4 fibre product完整证明，当前该强化常数可无效。原R1418高阶scalar质量不重计；双种因子都在的余支未排。 新§4逐方向锁定有界小理想γ与原残点α_s的radicals完全相同，rad(V_s)|r−s。任一Eisenstein split素理想λ由Rλ≠±1自身给Ann(Gbar)=πλ的真地方，无大小阈；fixed A°仅odd因素5/11/23/29全惰，排πG=0；同π相位排共轭方向。若r=6l−1且l为大素数，l≡1(3)必须l≡1(7)，l≡−1(3)必须l≡−1(19)，不加V_r其他支撑限制。这完整排其余同余类，保留两条指定类。

根全文核7fec的exact理想方向：每个prime λ的norm-one Rλ非±1由共轭互素及d处奇端二挠；真q不能K0-inert，四A°因数表用BigInt精确验证，无原p扫描。Ann必须πλ且单侧valuation；β≡α_s≡δ modπ把共轭方向符号翻转为矛盾。s=5/−7及V_s=7/19独立核算，未把允许同余类当无完幂。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_nonreal_effective_ideal

**R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences**（已证明）：[完整证明](results/R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md)。四固定原B_r=Z^p>1令δ=r mod3、V_r=(r²+δr+1)/3，原非实邻元β=(r−δζ)/√−3给reference k内真norm-one R_α。所有α|β的非scalar-square污染有原单图预算；rough u逐位同相位，R_{γu}≡±Rγ^(u mod√−3)。与先前整数邻元的精确小剩余合用、在d处以奇CM端保非零二挠排负号，得min(loglogp,logP⁻V_r)≪1+(r/p)²。固定r≤Dp时V_r必有非平凡有界全小因子m₀及互素m₁>1、P⁻m₁≥c logp，所有中间divisor norms禁；因此V_r为任意素数幂的全部固定比例支排。小范数有限值由固定genus4 fibre product完整证明，§5另付有效常数。原R1418高阶scalar质量不重计；双种因子都在的余支未排。 新§4逐方向锁定有界小理想γ与原残点α_s的radicals完全相同，rad(V_s)|r−s。任一Eisenstein split素理想λ由Rλ≠±1自身给Ann(Gbar)=πλ的真地方，无大小阈；fixed A°仅odd因素5/11/23/29全惰，排πG=0；同π相位排共轭方向。若r=6l−1且l为大素数，l≡1(3)必须l≡1(7)，l≡−1(3)必须l≡−1(19)，不加V_r其他支撑限制。这完整排其余同余类，保留两条指定类。 新§5给全共轭互素奇π-unit ξ的h(Rξ)=6Nξ·ĥ(G)+O_d(log(2+Nξ))：有限同向抵消受固定πG、arch由Euclidean Bezout及G离π-torsion的距离控制。全部大Normξ有exact Ann(Gbar)=πξ真地方，Möbius主质量6ĥ(G)Nξ∏(1−1/ℓ)且误差O_d(2^ω logNξ)。故变量ratio在logp>CW⁴下完整小理想Nγ≤W、其余prime≥c logp，且除一固定有效小范数表外γ=α_s，V_s|r−s。上述7/19条件失败遂给r≫p√loglogp。保留满足全部方向等式的双惰余支。

根全文核ca94：h_w=3Nξĥ+O(1)、height差的同号min精确式；固定坏位用mπ formal log，arch共轭实T及O(√N) Bezout给O(logN)。理想ann含π恰一次，所有旧rank深度3(h+v(u))，Mobius仅单prime ideal幂留下单位valuation差，总成本≤3logNξ；各权重统一除[L:Q]。大范数primitive真place的同π符号排conjugate，并用较大norm先整除较小norm迫整理想相等。Root亲读Verzobio2021摘要承认旧qualitative theorem，仅登记实际定向消费者和有效量。无原p扫描。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
