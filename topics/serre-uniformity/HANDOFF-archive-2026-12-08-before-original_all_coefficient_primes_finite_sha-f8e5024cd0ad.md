# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-mordell_rough_divisor_packet-94f3eb5efe4e.md](HANDOFF-archive-2026-12-08-before-mordell_rough_divisor_packet-94f3eb5efe4e.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：mordell_rough_divisor_packet

**R2119-a-bounded-set-of-residue-classes-for-all-divisors-of-the-large-eisenstein-neighbour**（已证明）：[完整证明](results/R2119-a-bounded-set-of-residue-classes-for-all-divisors-of-the-large-eisenstein-neighbour.md)。在原四条Mordell序列的精确下降窗口内，非实邻元的整个rough部分h=β/α_s的全部primary约数模双向消点理想I只有≤K=72ℓ个类（p≡2 mod3可24ℓ），ℓ为V_s任一素因子。两条同一地点的signed norm关系化为度≤2ℓ的非恒等Lattès方程；稳定子H之外带重素因子≤⌊K/|H|⌋−1，并得Ω(Nh)≤K(1+logNh/(2log(t/√3−1)))及P⁺(Nh)≥(t/√3−1)^{2/K}。小范数约数v<t²/12至多K个；若t>2√3(Nh)^{1/4}则τ(Nh)≤2K。全部作用于原同一r,p，无预设support界；最后order条件是明示额外条件，未给绝对p界。

根逐行复核冻结稿21ec95d8c590614c44693dd6e859dd2a4539dcd0及引用的精确下降2769262；补证小范数约数单射和τ界。核对primary normalization、κ²≠1、同一几何地点、每个divisor为I-unit、stabilizer商集合严格增长、I=(t)或(t/π)及素幂重数；不假设p²/普通层，不以小范数阶假设充当无条件结论。

本次实际同步：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_mestre_tamagawa_unit

**R2119-tamagawa-unit-companions-with-two-explicit-points-and-large-sha-or-analytic-rank**（已证明）：[完整证明](results/R2119-tamagawa-unit-companions-with-two-explicit-points-and-large-sha-or-analytic-rank.md)。固定实际旋转域K，对原同一J的Mestre两点族另选真pole处residue：C的split号为−χK(q)，两个给定点在torus阶q+χK(q)的单位分支，故对全部实际p^{a_p}|N_K严格。C′=CχK在所有pole非裂乘法，余处potentially good，全部有限Tamagawa数与N_K互素；两点仍独立且全s≥13饱和，计数≫X^{1/7}/logX，Sel_N含(Z/N)²及全部basic迹N可除保持。若C′ analytic rank≤1则有限Sha含(Z/N_K)²。J>1728时两种root号各保留同阶计数，分别给analytic rank≥3或≥2与上述大Sha的替代结论；不预断nonvanishing，不把此按K选族的严格性扩成任m。

根及global分别全读冻结稿72b0dfa77c9caa1219e402b5f6fc4dd9558f04df；根修正为固定K的实际层严格，补独立记号及旧两点论证接口。核 nodal split号=(2(t²+1)/q)、excluded roots计数、Gaussian带角度CRT、新ram素高度下界及Cassels–Tate配对。Rohrlich1996原PDF根亲读Prop8(i) p332（good base的quadratic twist root=detχ(−1)），与实符号/有限同squareclass比值公式相合。未证明所选族中analytic rank≤1存在。

本次实际同步：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

写入拒绝后的最新规则回执：run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变；QUEUE无变，本课题仍为本会话进行中。 保留本条完整内容，按最新父提交重建后重推。

## 本次完成：nonordinary_kolyvagin_source_boundary

**2026-12-09-nonordinary-kolyvagin-source-boundary**（原文核对；不计新增覆盖）：[完整核对](notes/2026-12-09-nonordinary-kolyvagin-source-boundary.md)。核Sweeting六月2026作者版94页及Castella–Liu–Wan九月21日版原文：Sweeting非普通延伸仍依赖对所有匹配残表示及一般系数环形式的Hyp8.5.4，而some derived class nonzero不给basic迹模p非零。CLW integral zeta元Prop2.12与integral main-conjecture divisibility不同；Th5.2整性升级需ℓ||N处残ramification，原p′ normalizer像使此处unipotent为零。root-number替代条件不自动付清该整性或Sweeting全称输入。该核对只封存来源边界，不缩小G1/G2。

GLOBAL watcher逐页读两作者原稿，根复核Sweeting ThA、§1.1、Hyp8.5.4/Remark8.5.5及CLW ThA、Prop2.12、Th5.2和§5.5。不得从模糊large-image术语单独推mod-p满像；本边界使用明示ℓ||N残分歧门槛。非普通conditional与basic trace primitivity分别记录，不把some derived nonzero计新增原p排除。

本次实际同步：run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：original_rotation_finite_sha

**R2119-a-finite-tate-shafarevich-group-containing-the-attained-levels-of-the-rotation-field-twist**（已证明）：[完整证明](results/R2119-a-finite-tate-shafarevich-group-containing-the-attained-levels-of-the-rotation-field-twist.md)。对原固定K的两点伴随B，构造一个真正Q上连通relative Weil-restriction核A，λ=1−τ的整数Galois核恰B[T]。足够深但指定长度的多素圆分区间使A中心值非零、MW及整个Sha都有限；两原Kummer类按各p真strict线与SS局地norm进入同一Sha(A)[λ]，至少含Z/N；goodSS或双strict的p还保留第二份完整P。SS的全深窗口仅b=2a−1；一般b≥a第二份p^{min(a,ceil(b/2))}，最短T=N亦保留ceil(a/2)。可同时选全部own-unit p为goodSS、全部p≡1 mod4双strict，保留显式twist计数。有限性用Rohrlich固定S非零+Kato14.3整Selmer，非单用14.4；A维数=[F:Q](T−1)，无统一Sha上界，自然极化经λ因子不产生矛盾。

根全读24e9b73b8392713d23e8427e2af2cdc1006b7600，aux及global独审；根提出并三方验证奇长度2a−1和一般第二因子。原文核Kato p227 Th13.5(2)、p235 Th14.2/Cor14.3及p236整parts/quotients/14.4；Kobayashi作者PDF§4.4 Lem4.4.1/Prop4.4.5 integral trace。逐核ΔQ−Z局地cocycle、p′好化、局地分解分量、全局H¹注入、|G|eχ清分母与有限bounded torsion、λ在有限A(Q)双射；natural polarization不能给大小上界。相对R1971保留原non-CM companion同一A内全实际prime powers，付清rankzero/finiteSha门，未付绝对量词。

本次实际同步：run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
