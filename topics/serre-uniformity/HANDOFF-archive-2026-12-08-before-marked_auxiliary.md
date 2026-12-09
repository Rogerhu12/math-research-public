# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-sparse_height.md](HANDOFF-archive-2026-12-08-before-sparse_height.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：sparse_height

**R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places**（已证明）：[完整证明](results/R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md)。任实际 p>37、任 K、整或非整 J、无 ω(p+1) 上界：固定 CM 型若缺 exact m|n=p+1 的整轨，取 e=1、s=(n/m)2^{ω(m)}；缺一个 CM 半轨则 e=2、s=3(n/m)2^{ω(m)−1}。同一非零整数 norm 同时满足 den(J)^{2/p}≤N≤[p(s−1)/(p−1)]^{e(p−1)/2}，并由同一复处两因子取消得 h(J)≤e p(p−1)log[p(s−1)/(p−1)]/4+C p log(2s)。稀疏整CM算子 T₀∏(1−R_r) 配反转共轭，支付各真 q 的两个不同嵌入；Parseval 取全 norm，不对不同 q 重收费用。故缺 primitive 半轨的统一高度门降为 O(p²(1+ω(n)))，并同时强迫 index≤L 的所有 m-order 轨（门另加 p²logL）。无界ω下比旧 p²logp 少一个趋无穷因子；足够多最浅真极点也强全部primitive。任意小高度、负号每χ仅rank1和孤立大p仍未排除。

根全文核新证明，重读全旋转证明 §§2–3 与整个 attained modulus 的 torsion §1。R_r 仅要求 quotient 中 order r；独立素序槽保证 s 个无重系数。半轨共轭反转式给同一 norm 的两个不同嵌入；非零性由 Φ_p 在 Q/M 上不可约，非模q不可约。B(DM) torsion exponent720直接适用 CM 算子；arch 两因子和各 q 两因子付同一整数，常数绝对有效。实际 pull 已完成并逐份核根/题/私根README均无变；未把有限深度或高度门称为原题完成。

本次实际同步：run48167530304/job147982785690 actual git pull --rebase：公2026-12-09T02:02:34Z已读9eeeb626ed0ca07f0fd5f227c2ef36b59c9fe471，私2026-12-09T02:02:43Z已读2c088ac667983b31bf3d7451ab847a3bcd38f282；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：aux_seven

**R2119-the-auxiliary-seven-star-remains-transitive-over-every-original-cartan-field-with-rotation-field-M**（已证明）：[完整证明](results/R2119-the-auxiliary-seven-star-remains-transitive-over-every-original-cartan-field-with-rotation-field-M.md)。同一原异常 p>37 若 Kp=M=Q√−3，则全部8个辅助7循环核在 DpM=Dp 上仍单轨，含整J。Zywina2015 §4.4 的真实 Xns(7) 双覆盖 y²=−Q(t)、Q=2t⁴−14t³+21t²+28t+7 在 P¹(F3) 无零，故K7恒在3不分歧；若共享实二次域，p3mod4迫K7=Q√−21p矛盾，p1mod4则迫自身e4且j1728超奇异矛盾。一般K下 D7∩DpM 只可平凡/C2/V4，大自身惯性排D8/D16，额外中心C2不能补缺旋转；7星恰分4+4 iff 唯一实二次R7=K7Q√−7已含DpM。此排除了M分支的裸7轨第二向量路线；未排携六根标记角色的加权迹，也不把别域分轨当同χ独立性。

根全文亲核，亲读 Zywina arXiv1508.07660 §4.4 Lem4.4 的双覆盖推导及 CM t=1 定号。mod3四个射影值2,1,2,1直接核对；逐个D16的指数2子群检查两奇偶轨，唯一实二次判据准确。D2(p+1)×C2 到 D8/D16 的满射必须把r映为满旋转，b=1/3奇性迫自身惯性阶≥4，与辅助projective e/gcd(e,2)≤3冲突。不移用7处超奇异或K7不在7分歧的错误前提。

本次实际同步：run48167530304/job147982785690 actual git pull --rebase：公2026-12-09T02:02:34Z已读9eeeb626ed0ca07f0fd5f227c2ef36b59c9fe471，私2026-12-09T02:02:43Z已读2c088ac667983b31bf3d7451ab847a3bcd38f282；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：joint_support

**R2119-a-strict-joint-cubic-support-bound-and-three-class-number-tests-at-the-same-eisenstein-companion**（已证明）：[完整证明](results/R2119-a-strict-joint-cubic-support-bound-and-three-class-number-tests-at-the-same-eisenstein-companion.md)。对 [Δ]=[−3] 且同一实际 j0伴随 A 满足 E[N]≅A[N] 的整个原 M-Cartan N，无条件 U T≥c₀N^{2+c}：U为原J正非三倍支撑，T为负非三倍支撑。3分划置换 r 与四线标准 σ 的逐幂迹满足 |σ|≤r，正Euler下界来自固定χ−3；同时检测4cycle及split双换位，后者用A的有理3同源在mod3与原E迹异，得到严格超过平方的幂而无留数比假设。若还同A[2N]，以 α=κJ、β=κ4dA 的四条真实立方线给三个单向检测：l_j≤(2−η)l_0时分别强 H_b=20+UT²、H_+=20+UTU_−、H_−=20+UTU_+ ≥CηN^{4+cη}，其中U_+U_−=U。条件均是原pure cubic域删去6UT后的真类数-regulator比；β平/β=α±的退化立方类逐项列出，未强用反向三循环差。全符号、无ω/height门；U/T任大、三留数条件均失败及原全部p仍未排除。

根全文亲核及R2040完整导子、度3/4移线与D8真J立方分支，auxiliary独立全文核验。单极仅用于非平α；J立方另由原R2040有效常数界处理。split一侧α=1,β非平时，A的maximal CM Frobenius判别式v3=1，E若同迹则projective scalar并迫9整除，故是真不等迹；反向未使用。逐素幂 t0/tj∈[−1/2,1] 经乘积仍保持，D(n)≤0对全部非检测整数成立；三个Hj与共删Euler、同N及同A均未放宽。

本次实际同步：run48167530304/job147982785690 actual git pull --rebase：公2026-12-09T02:02:34Z已读9eeeb626ed0ca07f0fd5f227c2ef36b59c9fe471，私2026-12-09T02:02:43Z已读2c088ac667983b31bf3d7451ab847a3bcd38f282；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
