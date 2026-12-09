# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-sparse_original.md](HANDOFF-archive-2026-12-08-before-sparse_original.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：sparse_original

**R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support**（已证明）：[完整证明](results/R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md)。任原非CM E/Q、任整/非整J，固定r及非零整数系数的不同真p邻点短和W满足[Q(W):Q]≫p^{1−δ}，故绝对大p时非挠。固定原有理j作为HP2016参数，让全部真共轭共用中心；uniform计数给经过真tuple的弱特殊块，同源树迫该块仍是真p邻点星，cusp六根日志首项产生少于p项的Φp矛盾。故任固定k个(p+1)素因子的完整幂同时出现在一个真角色，所有原输入R≫_A(log p)^A；ω(p+1)≤k强制primitive(p+1)，固定d的C[d]迹亦强制primitive((p+1)/d)当该商ω有界。没有令k随p增长，没有闭合全体原p。

直接核HP2016 Cor7.2的参数一致性、第一投影有理高度和起点在所选Σ；直接读Pila2011 Th6.8/定义6.5。详证Nash弧包含原端点、finite lift上一致群和、非CM唯一循环同源次数、p格树共同中心及未选线cusp，避免一般CM独立性或固定Hecke-source文献量词错用。短和tors由已付72界排；CRT展开标签无重复，固定d/k的范围及所有A的Chebyshev推导均明写。

本次实际同步：run48167530304/job147909341387 actual git pull --rebase：公2026-12-08T23:37:00Z已读a8ae5f415467c799cf7f6417d3dbb2ea9d239720，私2026-12-08T23:37:07Z已读a3ac70afa6f1a6babb3b5dbec5d65e15c874d6a9；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：all_j_selmer

**R2119-faithful-selmer-rotation-for-integral-invariants-and-the-specified-second-quadratic-pair**（已证明）：[完整证明](results/R2119-faithful-selmer-rotation-for-integral-invariants-and-the-specified-second-quadratic-pair.md)。合并真实旋转忠实性与单角色下降后，对每个实际p>37、p≡1(3)、每ℓ^a∥p+1，任整或非整J的T=C_{(p+1)/ℓ^a}在Selℓ(B/F)非平部分都忠实，无额外大p阈值；维数≥Σ_{r^b∥m,r^b>2}φ(r^b)，m2至少一维。p1(4)只删平凡角色，p3(4)的满二幂≥4不被唯一二号缺陷删除。故所有p=2ℓ^a−1都强制第二指定pair {B^(p),B^(pd_K)}的有理ℓ-Selmer和非零，首次把该pair条件付到整J浅层，不擅加第一pair或普遍vanishing。

重证所引Selmer restriction的全局和全部局地步骤均不需要原pole，明确D/F在p外不分歧及ℓ处形式群逐层trace。使用完整MW格的整T幂等元，避免未饱和orbit lattice模ℓ消失；ell′根不并合且保阶，删除δ后逐素幂核lcm=m。两次quadratic descent保留实际K和p；新量词由已推两稿组合，未重复登记母稿的非整结论。 GitHub ref更新于00:10:53 UTC返回GraphQL错误（未落main）；已立即触发本次actual pull --rebase并核两README无变后重推，无force。

本次实际同步：run48167530304/job147927719322 actual git pull --rebase：公2026-12-09T00:11:08Z已读58ad65143aca329c6b369062a3c0f51225886387，私2026-12-09T00:11:15Z已读55ffdc9ae94f3d3385348d377c484382c20f1c24；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：primitive_horizontal

**R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime**（已证明）：[完整证明](results/R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md)。任实际K_p=Q√−3、任整/非整J，若靶B_−根数−1且ω((p+1)/6)≤k，则p≪_k√N_B(1+loglog(3N_B))²，包含bad p。解析部分逐个CM系数轨给primitive环类中央值非零：index-p格最短线用χ−3有符号抵消，其余行给√(√N_B/p)；Möbius和、3整除时两个轨分别估，阈值解析上有效。与真实6·2^k项短和强制primitive组合矛盾，整体常数未称有效。[Δ]=[−3]且全部pole阶被3整除时变U得p≪_kU(1+loglog(3U))²。删掉旧t素/3互素限制，但k、U和相反根数仍未全部控制。

完整推了每条余数线最短向量、非中央a^{rs}−ξabar^{rs}的p整除、倒长packing及同一正交1/(rs)；确认trivial人工项在Möbius后消失，两个CM型均有对应非零值。直接组合已推15e01895固定d=6且任J的角色结论；p|N_B用导子指数≥2，U·D_pole导子等价保持原pole信息。没有把固定k阈值当对ω无界一致。

本次实际同步：run48167530304/job147927719322 actual git pull --rebase：公2026-12-09T00:11:08Z已读58ad65143aca329c6b369062a3c0f51225886387，私2026-12-09T00:11:15Z已读55ffdc9ae94f3d3385348d377c484382c20f1c24；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
