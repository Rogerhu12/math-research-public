# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-original_rotation_rank_sha-87ab9c65a2a3.md](HANDOFF-archive-2026-12-08-before-original_rotation_rank_sha-87ab9c65a2a3.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：original_rotation_rank_sha

**R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist**（已证明）：[完整证明](results/R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md)。任原K、任实际P=p^a、任二扭C，C′=C^χK的同一P同模给完整局部表：pot-good含2/3及own全部SS型相同，additive pole皆零；正余数split pole两边各秩2且相交零，负余数mult各秩1且相交零。令d为这两类真实pole分别权2/1计数，原有理秩r、r′迫Sha(C′/Q)[P]含(Z/P)^{max(0,r−r′−d)}，反向亦然；有限Sha再给偶数 elementary-divisor下界。r≥d+2（或r′=0且r≥d+1）时所有合格非挠basic Heegner迹的真实自由指数必含P，H无须p-split、own无须good。整J的d=0适用每个原二扭。尚未强迫任意原曲线满足秩差或小指数，G1仍开。

root逐式核局部Tate规范线、q=±1全P自由秩/交零、Raynaud e=12<p−1及单位次数下降；两次Smith给真实Sha subgroup。亲读Matar–Nekovář已刊Th0.3及作者2021更正版§0.1–0.14，核无额外good/split p条件；原−I/Sah条件逐层有效。不是单凭same residual而宣称Selmer相同，真实pole差异全计入d。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_eisenstein_ray_neighbour

**R2119-eisenstein-ray-classes-of-the-large-primes-in-the-linear-mordell-neighbour**（已证明）：[完整证明](results/R2119-eisenstein-ray-classes-of-the-large-primes-in-the-linear-mordell-neighbour.md)。四固定原B_r=Z^p，X=1+(r/p)²、W=e^{C_dX}：每个ℓ>W|n=|δr−1|/6均有ℓG=(ℓ/3)G modp，不需logp>W⁴。若ℓ在Q√−3分裂，两素生成元λ各满足λG=μG，其中μ唯一由λ mod2√−3确定；λ/μ−1落(t)，唯一3因素例外落(t/√−3)，t=ord_pG，故该ℓ真在相应ray class field全分裂且ℓ≥(t/√3−1)²。用w相对norm与三非kernel三挠纤维V的norm乘积、两倍点和G+T₂锁定unit，负w分支由固定四次域在d未歧排。特别p≡1(3)且p|n迫r≫p√logp，排固定ratio r=6ap±1中的合格原支。若t>√3(√n+1)，剩余rough部分只能是单个inert prime≡−1 modt；其存在尚未排。

root逐式核全部局地深度匹配、q²定义域、fixed negative-w quartics在d未歧、D(i)和±i排除、G与G+T₂唯一μ、(t/π)的3因子及own p-Frobenius动作。固定ratio最后n0>1使用刚推双邻元定理，引用已改到实际证明。没有把单个remaining inert factor或整个双惰支误排。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_own_prime_nonreal_neighbour

**R2119-a-coefficient-prime-dividing-the-nonreal-neighbour-in-the-four-marked-mordell-sequences**（已证明）：[完整证明](results/R2119-a-coefficient-prime-dividing-the-nonreal-neighbour-in-the-four-marked-mordell-sequences.md)。四固定原B_r=Z^p>1，若系数p整除V_r=(r²+δr+1)/3，则r≫_d p√loglogp，全部固定r/p支排。更精确，p>W=e^{C_d(1+(r/p)²)}且p|V_r时，每个别的素ℓ|V_r均须logp≪_dℓ。实际ordinary Frobenius λ|β与νλ同向norm比较先把[p]G锁到G或固定real Q_*的μ₃轨道；正号强非零Rν⁴−1模p零，负号提升两个真代数等式到特征0。d-adic两源depth 1/2、1/6给限制级数A≡z、B≡z³，同一Fp_d残根的Jac −3/12/60及swap对称迫ν=±barν，违背split prime的共轭互素。与已付small-divisor界合并给全ratio结论；p∤V_r余支保留。

root全文独审固定域高度提升、同一real Q_*共轭符号、d-place两个Lie参数及限制级数整性、F_d残域非±根排除、invertible Jacobian同初值唯一性。height_recover独立逐式复核PASS。只消费原actual Frobenius，不把另一个normalizer P²或假primitive原点引入。p|V_r自动p1(3)，没有误排p∤V_r。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_noncm_squared_congruence

**R2119-squares-of-the-attained-cartan-levels-in-the-congruence-number-and-modular-degree-of-a-non-cm-curve**（已证明）：[完整证明](results/R2119-squares-of-the-attained-cartan-levels-in-the-congruence-number-and-modular-degree-of-a-non-cm-curve.md)。同一非CM原E的任有限实际P_p=p^{a_p}层积M：任二扭C有M|r_C，若无multiplicative reduction则M²|r_C；own good的对应层乘积（或平方）整除最优非CM类的modular degree。可仅由E坏约化显式选一个共同二扭，使所有真pole additive，并在全部可二扭好化的系数p同时得平方整除。真正P²来自原P层矩阵diagonal字符、transfer exact trivial neb及partial ray theta，不是新增normalizer层；(f+f′)/2的混合inert指数逐项核，无误当乘法。§4全mult在K split时精度b₁=min(2a,各真pole深度)，同一两Heegner规范log之和落Euler像至p^{b₁}；一边basic torsion且有split pole时另一边真局地p^{b₁}可除。陈2002首层是away-pN弱同余，完整坏系数由本stabilization支付。没有任何绝对模次数上界。

root亲读doubled-character原证明(1)–(3)与局地有限平坦段、ARS已刊Th2.1及Chen原Lemma1.4/Prop1.5/定义，核 exact neb、全部bad conductor、mixed inert indices、整格Smith/faithfully-flat下降。global独审PASS。§4明确同一H和两各自固定Manin单位，不把任意Néron log直接相加；只在另一边torsion时移除unit得到实际可除性。原生终端16:28:23重试仍不可用，继续既有授权小文本路径。

本次实际同步：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
