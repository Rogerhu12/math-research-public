# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-moving_selmer.md](HANDOFF-archive-2026-12-08-before-moving_selmer.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：moving_selmer

**R2119-two-dyadic-selmer-lines-in-the-common-cubic-field-of-the-specified-mordell-targets**（已证明）：[完整证明](results/R2119-two-dyadic-selmer-lines-in-the-common-cubic-field-of-the-specified-mordell-targets.md)。对真实p≡2,4,5,7(9)的两指定width靶，参数b=2p^jJ^e与b^−1确互逆（s3s6=(2p)^3），故两2-Selmer共嵌移动F=Q∛b。若3∤v2b、b非Q3立方、原D3/D6的奇素支持并集每素在F仅一处，则所有Selmer理想赋值偶。hF奇时只剩同一正unit线，若其2处平凡便造普通class二商，故非平凡。实证dyadic model i=1/2/4/5的Kummer像各是阶2线，depth1与depth5不同；两行指标c3≠c6时一指定靶必Sel2=0。因此hF偶或log denJ≤L(p)，odd hF还给非整原深度1及全实际N/p<(p−1)/2。原v2J=0、J3mod4自动给两线不同，覆盖p1/2mod3：p1支只测试d2，完全不界K；原v2J=9、p2/5mod9亦自动不同，保留p3mod4。移动J立方类和D支持可无界；hF偶、多处分裂、3处立方、整J及首层小分母仍未排。

根全文核10967字源b5e1155e97db607a7e715c566521d0114d0583ca，母表/双width物理指数与s3s6立方逐式付。独核所有F素位的square norm、h奇principal平方理想和普通Hilbert二商（real split），不混narrow class。Q2唯一cubic识别及所有i/u行构造有理局部点，i2/u1精确展开w²=13+8θ+7θ²，depth1/5之比非平方；E(Q2)/2阶2由无2tors与formal rank1付。R2102两个原dyadic分支已读；未抹p处立方抵消、D3D6共同素或3局地不可约条件。仅指定实际双靶至少一零秩，未用generic/平均rank或声称全部G4闭合。

本次实际同步：run48167530304/job148077214810 actual git pull --rebase：公2026-12-09T05:40:49Z已读993253e819efd0a796df95cf3242b76b0e5401f5，私2026-12-09T05:40:57Z已读366a881a2b1af90fda3094fde8d3609880a7c465；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：arch_height

**R2119-the-full-height-at-either-specified-rational-mordell-target**（已证明）：[完整证明](results/R2119-the-full-height-at-either-specified-rational-mordell-target.md)。任意实际 p>37、任一母表指定有理 Mordell 靶秩零，均给原 J 的完整高度 h(J)≪p²log p，包含整 J；不假设 Manin 常数。用固定有限型 O(p) 重数、整 Hecke 对应给归一化周期 exp(−Cp log p) 下界，真实 CM 投影与多项式挠阶先迫同一路径复积分为零，再用原首系数正范数矛盾。接 R1838 真合成域次数界，充分大 p 时所有 ≥p 的实际异常层重数和≤2，即整 J 的 p 深度≤2。非整已有深度一；仍保留第一层、整二层与两指定靶均正秩。

主代理已全文核验16729字原源；亲读R1928 §§3/5/6及R1838 §1全部证明，固定三点覆整周期及实际整层同源周期判据范围相符。核对有限型有理性/精确导子/坏系数消失、Hecke乘积Galois整性、自伴两维像、CM阶有界分母、Galois满标记域度O(p²)及挠阶多项式；仅在全部实际积分零后做外部ζp Fourier，不把ζp当椭圆自同态。完整高度随p增长，三层排除不是绝对Serre一致性。

本次实际同步：run48167530304/job148100759078 actual git pull --rebase：公2026-12-09T06:35:04Z已读28057c8fd999649197cd03df0689f2e159221f95，私2026-12-09T06:35:09Z已读35235d562d2349caa8547b6ad2680283ea5970ce；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：squared_trace

**R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole**（已证明）：[完整证明](results/R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md)。同一母表实际Q靶rank0时，把每个g∈PGL₂(Fp)的真实输入平移在同一pole、同一Tate frame上同时积分；Schur反演给e_a e_C∈q^(n_q/p)O[ρ(G)]，N(C)中固定尖点的反射及自对偶反算子再给e_C e_a同除性，故原正迹整数T_a有v_q≥2n_q/p。所有pole共用一个范数，得den(J)²|Norm(T_a)^p及log den(J)≤L(p)/2。对同曲线所有已达大素幂积N，非整支N/p<(p−1)/4，真六重pole支<(p−1)/24；原三次/2-Selmer两个消费者都继承，无q在标记域惰性的假设。整J有限位断言空泛，孤立第一层和双正秩仍在。

主代理全文独核7381字源：所有g只改变输入向量，最后C投影及原3/2角色固定；小处字符保次项指标1+dj。Schur系数dim/|G|在q>p+1整，反射斜率−1，双线性转置固定ζp且反送e_−a至e_a，不偷换q-adic共轭处。trace(O[ρ(G)])整，所有原pole共享同一实循环域范数；全N与6N阈值按单pole重算。仍非p的绝对界。

本次实际同步：run48167530304/job148100759078 actual git pull --rebase：公2026-12-09T06:35:04Z已读28057c8fd999649197cd03df0689f2e159221f95，私2026-12-09T06:35:09Z已读35235d562d2349caa8547b6ad2680283ea5970ce；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：selmer3_targets

**R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets**（已证明）：[完整证明](results/R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md)。两实际Mordell靶的3同源下降已完整付清：J为cube且d₂=dK、K负奇基本D并与6p互素时，twisted行d₃≤2r₃(ClK)+1；untwisted行d₃=2含真3挠点。3∤hK则两靶3∞-Selmer corank均恰1，log den(J)>L(p)/2由原点迫两rank恰1且Sha[3∞]=0；四CM d=19/43/67/163皆在此范围，不能误由奇偶推出小高度的正MW秩。另给真实扩大：p2/5 mod9、width3 A_(4m)^(D_K)，m=[p^jJ]正cube-free，p∤6Dm、每q|m为1mod3且惰K、3∤hK，原d₂任意；两下降的valuation总维≤1，明确mod9/(D/3)的W+行迫full Sel₃=0。真log den≤L/2、全N/p<(p−1)/4，且每q|m必为原pole，m^p|den，m≤[p(p+1)/(p−1)]^((p−1)/4)。D及m素支撑可任大但孤立p仍未界。

主代理全文核验19120字；亲读Cohen–Pazuki Def1.3/局部下降、Watkins §1.1根号与导子原式、DD Annals2010 Th1.4及其p∞-Selmer量词。Scholz取实m=−3D，mirror9D，方向r′≤r；2-good和3-unit支逐行核对。Cassels–Tate只用于有限quotient偶维，未删divisible Sha；正MW秩仅从实际模点及平方阈给出。旧two-descent Theorem D的单ℓ1mod9/t=1或−3与新v_pJ≠0mod3、D_K扭不重复；有限位阈已接最新平方范数。

本次实际同步：run48167530304/job148100759078 actual git pull --rebase：公2026-12-09T06:35:04Z已读28057c8fd999649197cd03df0689f2e159221f95，私2026-12-09T06:35:09Z已读35235d562d2349caa8547b6ad2680283ea5970ce；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
