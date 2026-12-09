# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-fixed_mordell_inert_order-f7ef0b7e7073.md](HANDOFF-archive-2026-12-08-before-fixed_mordell_inert_order-f7ef0b7e7073.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：fixed_mordell_inert_order

**R2119-the-large-prime-in-the-reduction-order-of-a-same-index-mordell-generator-is-inert-in-the-eisenstein-field**（已证明）：[完整证明](results/R2119-the-large-prime-in-the-reduction-order-of-a-same-index-mordell-generator-is-inert-in-the-eisenstein-field.md)。四固定 CM 真同指标 B_p(G_d)=Z^p>1 的点阶 t=ℓ 或2ℓ 中，进一步完整排掉 ℓ≡1 mod3，故剩余大素 ℓ 必须在 Eisenstein 域惰。取 αᾱ=ℓ，P=αG、P′=ᾱG 的两个 norm-one V 值及 doubling/有理2扭平移积；任何非单位因子都令同一原 [6n]G 形式化、故 J_p 接触同一 j(A_d)。π_q² 非标量时优化 jet 迫因子总深度有界，余因子在模 p 只给±号，得到固定有限 k 值表。精确双矩恒等式恢复有限几何点表；用 p 处两相反非零 ℓ-CM 线与 rational2扭平移迫所有 G_Q 仅置换 [3]P、[3]P′，因此其和下降到固定有限 M_d(Q) 表。Tr α 与 Tr(ζα) 同时有界，矛盾 Nα=ℓ→∞。此处 ℓ 非另一个异常系数；不假 fine6 局部取向，不扫原 p。仍保留惰性 ℓ、一般 r/p 无界与全部 G1 变化输入。

根完整核对 q 上 [6α]G 接触、Frobenius平方中央化、K,D 双矩与反 k 倒数关系、固定候选同一位专门化、2阶/3阶相减下降；height 另独审通过。此为原同指标直接排除整条 split-ℓ 支，未声称 prime-order 惰性支消失。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：gaussian_fixed_content

**R2119-the-gaussian-content-of-the-four-original-mordell-sequences-and-a-comparison-at-two-supersingular-reductions**（已证明）：[完整证明](results/R2119-the-gaussian-content-of-the-four-original-mordell-sequences-and-a-comparison-at-two-supersingular-reductions.md)。任一固定有理 Mordell 源 G 的原 Gaussian 标记 rational content 满足 m_I(J_r)=o_G(r)：小除点固定第三平方类，与原 [z]₃、[z−1]₂ 合成有限个光滑 genus2，Northcott–Faltings给有限性；更一般变化 J 的两标同时除数 m_M,m_I 必须 H/min(m_M²,m_I²)→∞。四原 B_r=Z^p、r≤Dp 因而在全部 p 同余下 Gaussian 标记最终 p-primitive。双惰 r=p 行另付有效 p>2^128：两套精确 Lattès doubling 高度误差47/23、四固定两次迭代证件使两canonical heights差>1；SS模p匹配与小源高度强同一源值，矛盾。r≠p 两原点全primitive；r=p 换固定G并在torsion底多一层，付所有真实pole的全split，得到full4 Kummer；p11单位行普通full2，固定c=2深1参考给普通full4，均pD分裂。普通类群不预设消失，不能作为整体排p。

根全文核对且global独审显式高度部分；根以精确BigInt得到 M=(80,236,354,686)、I=(144,304,422,754)，最小差下界63log2/16−70/48>1，完整整数算法附文。补明prime-index r,p量词，核对坏位与额外torsion层的真实pole全split。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：simultaneous_inert_division

**R2119-a-height-cost-for-simultaneous-division-of-the-two-rational-marks-at-an-inert-coefficient-prime**（已证明）：[完整证明](results/R2119-a-height-cost-for-simultaneous-division-of-the-two-rational-marks-at-an-inert-coefficient-prime.md)。一般原曲线的双惰 p≡11 mod12：若两实际有理 CM 标记同时被 p^t 全局除，则充分大 p 下统一 H≥p^(2t)(logp−40)，不限制 own contact、K、正负号、integral/非integral J。低H反设先用全部实际pole≥2p−1迫两源值1728s_L整，再由两个固定SS Lattès模p为p^(2t)次Frobenius及小整数同余迫同一 rational s。明确2/3局地迭代使finite height差仅有限值；自足从二幂挠平移不变推出Haar，CM单位对称消低阶harmonic，∞高度差首正c|s|^(−1/3)，与24/p^(2t)冲突。有限小s以固定三类genus2/Faltings处理。结合split两腿和已付half-orbit完整height上界，任实际p的任一适用缺轨道都迫至少一个真标记p-primitive；没有指定哪一腿，也未把primitive当原p消失。

根逐项核对源den保留、坏原twist下的SS quotient reduction、18/40绝对常数、2/3每一valuation循环、Haar概率与近O正二次项、uniform t及finite-source Faltings收束；亲读De Marco–Wang–Ye pp4–5作参照，主要近O论证文内自足。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：common_predecessor_all_heights

**R2119-a-height-cost-for-simultaneous-division-of-the-two-rational-marks-at-an-inert-coefficient-prime**（已证明）：[完整证明](results/R2119-a-height-cost-for-simultaneous-division-of-the-two-rational-marks-at-an-inert-coefficient-prime.md)。一般原曲线两真 CM 标记同时被p^t除时，全同余类统一 logden(J)≥p^(2t)(logp−41)，阈与t无关：双惰先付H首常数1，split腿有2/3，再用同一Mordell固定模型David反收有限高度。任整J或logden(J)<p²(logp−41)必有至少一个真实p-primitive标记，无缺轨道/own-contact前提；既有missing半轨上界亦给全p至少一primitive。新附全height消费者：两个CM的乘n quotient对任大(n,6)=1不能在同一有理先行s（分母有固定界）取得同一非挠output。实际每true pole>n+1且prime-to-n时，源pole形式首系数迫q|n²−1，自动1728s整，故任已达p^a的n=p^t,t≤a适用。无界s时有限高度差须为0且随倍法保持0；∞处|s|≫n^6，Gaussian输出~s/n^4却M领先高度差比例须n²，与n^(4/3)矛盾。有限s用固定genus2。不同先行值、primitive后的普通类群及一般原p仍未排。

根复核finite David误差o(n²)对t统一、所有p的split补齐、源pole首系数比、finite校正0的2/3刻画与传播、两套∞指数不相容。actual p^t消费者须t≤已达a或明列pole条件，不从q≥2p−1跨至任意t。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
