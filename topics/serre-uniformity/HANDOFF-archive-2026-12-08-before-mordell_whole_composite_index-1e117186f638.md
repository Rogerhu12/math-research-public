# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-mordell_denominator_five_all_primes-ac1ff3e5b5a1.md](HANDOFF-archive-2026-12-08-before-mordell_denominator_five_all_primes-ac1ff3e5b5a1.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：mordell_denominator_five_all_primes

**R2119-the-denominator-five-mordell-index-classes-are-empty-at-every-coefficient-prime**（已证明）：[完整证明](results/R2119-the-denominator-five-mordell-index-classes-are-empty-at-every-coefficient-prime.md)。把固定j5,v1的finite例外全部清掉：四原Mordell曲线对每个实际p>37均不可能同时[5r]G=±G及D_5r=D_r=1。故ordinary的完整period类与SS的5r≡±e_u modp²−1全部为空，不只充分大p。四个固定division resultant完全分解后，d19/43因子皆小或在原CM域分裂；d67/163仅余四factor，gcd各强制唯一原J，其good模型有显式点P满足[p+1]P≠O，违原own潜超奇异。完整58素数递归Lucas/试除、4gcd和4点乘证书均根独立精确核。

根全读4c79461eb7015f8edf560b013b4d1f5a83625cb3，独算四行product及Legendre留下恰四factor；17组Lucas递归共58素数全部证实。四次模多项式Euclid均得给定w+b，逐核J=-1728w、model j(E)=J、P/W在曲线上及[s+1]P=W≠O。所有计算是固定[5]⁻¹G的有限证书，不扫描原p、不据probable-prime。依赖15f8e9c已发布，保留其它无界指数类。

本次实际同步：run48167530304/job148523064303 actual git pull --rebase：公2026-12-09T17:45:15Z已读2c6144ae9fc2327bf9a1d05be2053a25b54414b5，私2026-12-09T17:45:22Z已读43da7a236616d001e07fe25c394952883c8cffb5；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_minus_two_prescribed_local_obstruction

**R2119-a-global-obstruction-with-prescribed-local-comparisons-to-one-cm-curve**（已证明）：[完整证明](results/R2119-a-global-obstruction-with-prescribed-local-comparisons-to-one-cm-curve.md)。对任预先给定有限素集S，构造任大p与每p无穷非CM原J，真den J=(qℓ)^p，qinert−1、ℓsplit+1及两真Tate参数p幂；在S∪{p,q,ℓ}的projective p-module均精确匹配同一j8000 CM曲线，own p goodSS，可任高局地近似。显式conic给C上R和B=C^−2上Q：q处R分量±1与Q primitive unram类真非零配对，ℓ二类unram，余位finite，所以全排K=Q√−2的这个p；其它>37候选由den仅可能p。U/V所有隐藏分母逐位消掉，CM/Kummer/cyclotomic交域严核。还能删有限参数避全部有理素度同源；不宣排其它旋转域或全素数局部匹配。

根全文核b13abf1fde128084488785c7542a97da8bf9e8ba（相对d1a8修正61/67/73三格）及9164919；aux独核全残数表、2处squareclass3、CM交域、两pole与component1,p−1。根逐式核F/H/J、所有U/V分母取消、p次power在不同local unit群的确切条件、CM A的2-isog与全Nns inertia、finite étale Hensel局部常值及global cup配对。§5独核2(r+1)简单branch/genus2g+r并亲读Mazur1978 Th1、Faltings本人1984 §§2/5；仅可选无同源删有限用Faltings，主排除由同一实际点配对直接完成。S先定、p>maxS量词明确，绝对G1未完。 接续脚本hydrate保留较新的actual pull/job；本轮rebase后重建。旧范围主定理e3337be9亦亲读，§6明确新族不在全局CM两层删去支。

本次实际同步：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_minus_two_all_finite_tests_after_p

**R2119-prescribing-every-finite-local-test-after-fixing-the-coefficient-prime**（已证明）：[完整证明](results/R2119-prescribing-every-finite-local-test-after-fixing-the-coefficient-prime.md)。把前条量词强化为：一个固定正密度素集中的任p>P₀先定，再任意选finite S（可含全部v≤F(p)、v1modp）及有限torsion精度；仍有无穷原J、den=(qℓ)^p、无Q素度同源，全部所选位精确匹配同一CM参考，K=−2却由真实配对排。固定辅助curve V(t)=W(h)与p无关，V的degree24几何Galois惯性(3,4,2)，Wdegree10且1/4上有simple原像使拉回满monodromy；Weil给全部大v局地解。令ℓ≈4/q直接给Z=(L/q)²，无需v处p-power满射；两prime CRT交域仍有效，即使其度含p。

根全文核b0d9ee7c0f52758d6c01ee92760bce90d10bf756；展开V(S)真degree6、conic degree4及各branch index，Galois closure RH迫|G|24；W极阶4,2,2,2和W(2)=3,W′(2)=4 mod11手核，含3/4惯性的index2中间盖只余单branch不可能。固定normalization及finite boundary给绝对C/P₀；大v无需p根、小v均p>C，own p条件不动。只加强先p后S，不把finite-local匹配等同全局同模。 aux全文独核通过；依赖8fda8d2已提交，旧覆盖e333主定理核定。

本次实际同步：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_quadratic_reduction_order_cofactor

**R2119-the-quadratic-period-in-the-actual-reduction-order-class-of-each-mordell-index**（已证明）：[完整证明](results/R2119-the-quadratic-period-in-the-actual-reduction-order-class-of-each-mordell-index.md)。引用R1605已证明的完整整倍点表，不重计该结论。原素指标r、实际约化阶t≥3与s≡±r (mod t)、(s,6)=1、s≠±1满足 p|D_s^{12E}−1 且右侧非零，其中 E=(p−1)/gcd(p−1,(r²−s²)/t)，故 E≳log p/s²。消费同一原Eisenstein下降给出的s=−1±6n₀：全有效窗口E≳log p/W₀²，r/p=o(√log log p)时E≥(log p)^{1−o(1)}；SS时去除t至多损失因子2。这约束r−s与r+s共同吸收p−1素因子的程度，不预定固定小指标；小交叠情形仍保留。

根逐式核对Silverman平移、b²=a^t、12次方消除全部坏位归一化和符号、零二次指数的gcd惯例、R1605原整点表适用范围、原下降6n₀V_s t|(r−s)及SS的最多2倍损耗。R1605 cf3b2f82f9f06cf4925c8cbe487d65c03cce5dd8已完整读取；整点表及固定除数有限性均为旧结论，仅引用。先前候选稿中的另证与计算证书全部删除，不计新覆盖。新结论是二次指数补因子下界，未给所有r,p的统一排除。

本次实际同步：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
