# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-10-before-one_positive_density_class_excludes_all_four_original_mordell_sequences-d17e7fd03dae.md](HANDOFF-archive-2026-12-10-before-one_positive_density_class_excludes_all_four_original_mordell_sequences-d17e7fd03dae.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生终端可用时优先git；中断时按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：one_positive_density_class_excludes_all_four_original_mordell_sequences

**R2119-one-positive-density-class-excluding-all-four-original-mordell-perfect-power-sequences**（已证明）：[完整证明](results/R2119-one-positive-density-class-excluding-all-four-original-mordell-perfect-power-sequences.md)。已证存在一个正密度素数类，对 d=19,43,67,163、任意正指标 r 同时排除 B_{d,r}=Z^p>1（p 充分大）。5 的公共 Frob 类在后三域惰且满 6p 比较只留 j(A_d)，首域分裂；另有 13 的类在首域惰且亦只留参考 j。仅四条原序列及指定素数类。

固定小素数仅提供带标记有限域见证：Actions run48508480304/job149020348978，脚本与 stdout SHA-256 见证明。至多两移位传给每个惰性类；同一 5 处无分歧合成后取共轭类；R1336 §5 由大素指标还原到所有正指标。 另 run48414366706/job149024476719 双库拉取进行中，回执后补记。

本次实际同步：原生公库actual git pull --rebase：2026-12-10T08:59:32.175400+00:00已读00117ec71eb00b7c1ab1960da60c9743ce38ffb3；run48414366706/job149021978852私库actual git pull --rebase：2026-12-10T08:53:43Z已读6c25215becea00b3cdcf892f5ad38983422e8eb2；三README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T09:00:01.856298+00:00 完成；已读 origin/main=b599383c2798982e8cb0802d94ca7a3926e8d38d，根与本课题 README blob 核对无变。

## 本次完成：rank_dependent_distance_for_every_actual_eisenstein_subspace

**R2119-rank-dependent-distance-for-every-subspace-of-the-actual-eisenstein-cubic-differences**（已证明）：[完整证明](results/R2119-rank-dependent-distance-for-every-subspace-of-the-actual-eisenstein-cubic-differences.md)。同 E 的实际 Eisenstein 三次差张成空间中任一 r 维子空间，H 仅计组合后仍分歧的 q≥5，L 为各组加深模数积之最小，θ=1 时 s=2 否则 s=1。固定 r，H≫L^(2sρ⁻¹(3^−r)−ε)，两组指数提高一半；统一大 r，H>L^((2s log3−ε)r/log r)。逐个共二标匹配且 N 非平方时 P_mat≪(UT₁)^(.25+ε) U^(1/(4exp(2/3)))。

每个实际组合保留一个共同良约化 Frobenius 的迹比较，所有删素同时填一。个别短和对全空间统一省幂，正交性只付 3^r=T^o(1)。固定维用 Dickman 递推，变维用变长前缀的直接乘法计数，未外推固定维误差。 job149024476719 私库拉取尚未出日志，待返回后核两 README 并补记。

本次实际同步：原生公库actual git pull --rebase：2026-12-10T09:00:01.856298+00:00已读b599383c2798982e8cb0802d94ca7a3926e8d38d；run48414366706/job149021978852私库actual git pull --rebase：2026-12-10T08:53:43Z已读6c25215becea00b3cdcf892f5ad38983422e8eb2；三README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：elliptic_contact_norm_with_full_orbit_multiplicity

**R2119-a-level-one-modular-norm-for-the-complete-matching-contact-at-the-elliptic-fibers**（已证明）：[完整证明](results/R2119-a-level-one-modular-norm-for-the-complete-matching-contact-at-the-elliptic-fibers.md)。任一已供的真实秩零尖点分量、φ 在 C[t] 非平凡时，全部 q≥5、q≠p 的真正匹配正接触乘积（全赋值）整除一个显式整数。单张 log≪p² log p；遍举所有标准资料的统一整数 log≪p¹¹ log p。未修剪的纯主分裂类适用，含 q|(p²−1)，无互素余部和原分母限制。未排除完全落在容许因子内的输入。

CM 升点固定真实惯性，积分首项由层一乘法模范数的最低非零多项式系数支付。行列式一 Cartan 轨道同时压低消失阶和重复首项；所有系数嵌入在同一个 q 上用同一有理底曲线重新做局部比较。上次待补 run48414366706/job149024476719 公库 08:58:04Z 已读 a251f46e0e3264e880b2465d3ecfdb97e950db1d，私库 09:05:41Z 已读 12a45a0a2e703cd4f14730db29a137725c96df74，三 README 无变，QUEUE 已核。

本次实际同步：原生公库actual git pull --rebase：2026-12-10T09:07:56.015004+00:00已读62b687ab5a1e05505b485ee28b5f2d0f8bedf6b0；run48414366706/job149024476719私库actual git pull --rebase：2026-12-10T09:05:41Z已读12a45a0a2e703cd4f14730db29a137725c96df74；三README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T09:08:52.395310+00:00 完成；已读 origin/main=a40b18124ea9bdd0094f59295343e9cf9f79a901，根与本课题 README blob 核对无变。

非快进后已实际 rebase；已读 origin/main=96ff3d27a44f5d8b6bf8ddd1f81a499c073a4d79，时间 2026-12-10T09:09:13.331336+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=0703c60597718960bcd6dc9daa6428166e80a912，时间 2026-12-10T09:09:33.051226+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=72f80c814b2323516d3e2235cc3e8fc712b907ae，时间 2026-12-10T09:09:50.689987+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=6b154b62d4e94b58fd8365c829ce574261c31298，时间 2026-12-10T09:10:07.784304+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=24b32a9809936b0c937d499f6ce1fa6f0c7f89ed，时间 2026-12-10T09:10:26.792488+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=1c29cf59878a6d4833d7394d23a1a5803974afc6，时间 2026-12-10T09:10:53.579278+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=70e2385790572fe7ec3d9a4348428ba2c592bac9，时间 2026-12-10T09:11:18.435143+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=c37caa974a0bdab4ef610f13d3844e2008b3616c，时间 2026-12-10T09:11:41.777235+00:00，两 README 无变。
