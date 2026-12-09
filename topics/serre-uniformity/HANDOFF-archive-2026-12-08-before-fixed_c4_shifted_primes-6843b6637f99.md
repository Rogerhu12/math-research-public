# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-moving_root_position-e098abf3f2c7.md](HANDOFF-archive-2026-12-08-before-moving_root_position-e098abf3f2c7.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：moving_root_position

**R2119-a-uniform-bound-from-the-position-of-the-original-two-torsion-roots-in-a-moving-cubic-field**（已证明）：[完整证明](results/R2119-a-uniform-bound-from-the-position-of-the-original-two-torsion-roots-in-a-moving-cubic-field.md)。任整数 $t\ge3$ 的真实 $F_t=\mathbf Q(\theta),\theta^3+t\theta^2-t=0$，同一原E二挠根唯一写作有理affine归一的 $\rho_i=c\theta_i^2+(ct+a)\theta_i$。设 $Q=(4t^2-27)_{3'},B=|(4a^2-3c^2)(a^2-3c^2)|,M=\gcd(Q,B^2)$。全部原层积 $N$ 在 $M<Q$ 时有效 $N\ll(1+\log M)\log(2+\log M)$，无 $d_T$ 成本，且该支自动真非整；$M=Q$ 时非整 $N\log(2N)\ll1+h([a:c])$，整 $N/d_T\ll1+h([a:c])$。固定 $M$ 的任何原异常 $p>37$ 更迫 $t$ 在有效有限表，允许参数高度无界；固定root-position高度故对充分大 $t$ 全满像。关键是每个原判别式素的真实线性标值，余数成本由同一 $M$ 支付，再移入固定PID $\mathbf Q(\sqrt3)$ 的三log BW及ST。容许所有原分母、各素独立深度、$r_q$任奇偶、$p\nmid t$，不需cubic class、rank或固定素支撑；任大重叠 $M$ 及参数高度仍保留。

root逐字复核b7c70a6c07a5fcbca4eb421d95431e69fc9d0aec全部10470字并独立重推相邻三根的r/r2精度、r>2vB时真实线性w正值、M<Q的T≫N与BW除T、M=Q的period/Tate混合层、C正有理与Z整的ST精确式；global已全文独审确认。不在非pole任意挑标签，不删own p；有界M才取固定有限C，未把可变系数ST误作绝对。12:02原生环境仍不可用；V8重置后从已审不可变helper及main精确五表恢复，已提交内容无遗失，三README核无变。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：small_place_cubic_mass

**R2119-the-small-prime-cubic-contacts-on-the-whole-original-cartan-level**（已证明）：[完整证明](results/R2119-the-small-prime-cubic-contacts-on-the-whole-original-cartan-level.md)。原全层 $N$ 的positive-contact determinant新增真实小位权重：$L_2=v_2J-9$（$v_2J>12,3\nmid v_2J$），$L_3=v_3J-9/2$（$v_3J\ge5,[2J]_{\mathbf Q_3^3}\ne1$，含三倍赋值的noncube unit）。两真good模型与同一惯性平方在整个truncation给order3图，故与全部旧 $q\nmid6N$ 正接触同时满足 $G_N(X+L_2\log2+L_3\log3)\le3\cdot2^{\omega(N)-1}C(H,d_N)$；任何固定正质量比例迫全 $N$ 有效有界。新消费者为全部真实 $F_t$、$t=6^{3k+1}$ 内任意整原 $J$，其全 $N$ 绝对有效有界，含 $p\nmid t$：非canonical由既证整值唯一性，canonical的2/3真接触共同支付几乎全部height。旧single-prime已覆盖单处主导的canonical $2^n,3^n,5\cdot3^n$，明确不重计；未判一般少质量输入消失。

root逐字审核23b13004e73c26300a649d30ecc41c340a3a3255全部11802字，独推2处Hensel与rational descent、3处wild noncube/K0良约化、reference automorphism的真translation、同一σ²杀二扭及全部N-torsion finite-etale graph。重读mother aab82b1b1b0bcba5b4f43ce71b87ee7341852e90 §§2–4，Smith/Cartier/ample证明仅需N可逆，特征2/3无漏；同时亲读旧single-prime 2e19478fb07cd5899530411d0f6c4c4b82f5e13d首段及§5–6，撤换已覆单素消费者，换为两深处各不达旧单素阈的6^(3k+1)原整族。global查重指出旧覆盖后已在正文与全部索引纠正；不把原q^n族另算新结论。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mixed_ramified_unramified_denominator

**R2119-an-independent-unramified-block-in-the-denominator-of-a-moving-cubic**（已证明）：[完整证明](results/R2119-an-independent-unramified-block-in-the-denominator-of-a-moving-cubic.md)。在真实 $F_t,t=9u$ 奇、$D_0=12u^2-1$ 全奇赋值条件下，允许独立任深块 $D_1=3t+8$、$13\nmid D_1$，原分母 $D_0^eD_1^{2f}$。新块每q的原positive标须为 $\theta\equiv2$（$(13/q)=-1$ 自动，完全split保显式真实标条件）。norm-one $W=(2-\theta)^3/D_1$ 同步主化第二块，四log Yu在两块都有 $q^{f_q}\ll t^2$；五函数degree8 Padé矩阵恒det $S^{40}$，原全体q给同五整数 $D_0^{10}$ 整除，固定坏素全部支付，迫充分大t有e≤19。ST遂给全 $N\mid e$，排所有 $p>37$；余有限t亦全N有效有界。不要求两块同比例/质量或 $p\mid t$、class条件。根 $\theta_i^2+(t+2)\theta_i$ 的真实双块例已核exact denominator；其固定root-position本已覆，不重计，新增量词为全部真实位置及独立f任大。

root逐字审核df9bc3ab3e7e8284d7786bf12ed2d23aeabfe7d2全部8365字，独推W两类local valuations、F4/F5 arctanh addition与S参数、两组Yu真residue degree、D0^10同整数与size；在V8独立重算40×40det156mod1009。aux全文独审、另独算det156并补核显式cubic/J与2、3精确分母。q13只排D1，不从D0偷删；所有11/13/17/19损失由固定常数支付，全split正标条件保留。旧b=2点与旧主分母定理不重计为新增族，真实新消费者为独立第二块f无界、原位置可变。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
