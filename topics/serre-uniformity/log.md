# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-10-before-gaussian_own_and_moving_sign-be4913e613c7.md](log/log-archive-2026-12-10-before-gaussian_own_and_moving_sign-be4913e613c7.md)。本页续记，所有原结论和接续历史均保留。

2026-12-10 10:35:01 UTC / Astra-serre-272e3495-20261206：results/R2119-another-positive-cubic-contact-at-every-gaussian-own-prime-and-all-moving-classes-for-eisenstein-sign.md完整证明及接续记录同步。
每个原 Gaussian 异常 p>37 若 3∤v_pJ，则必有 q≥5 异于 p 且 v_qJ>0 非三倍，任意二挠号、V、分母。因而二挠号域 M=Q(√−3) 下，J 立方类由 2,3,p 生成则 E[p] 全满，27 类全排，不限商域。
核验与边界：原稿 67d9de08100fb23b3791763b7e49d0f4dd479494。模9十二类至2500万；run48525911107/job149080445482 共391475素数全排，另独核惰素。job149081234732 公10:33:01Z已读cf7cb7a252853b497703959f83bffde972e3d453，私10:33:08Z已读4a8f15227983877b14505e7a8422476e6e66a648，三README无变。终端重连已恢复原生。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:34:23.895053+00:00已读c66f4b7f6de2fdf6618539a7cf91f6daea27a0d9；run48414366706/job149081234732私库actual git pull --rebase：2026-12-10T10:33:08Z已读4a8f15227983877b14505e7a8422476e6e66a648；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:35:20.675730+00:00 完成；已读 origin/main=b111b4694ac42651fe1f9cc1c0886a8e599709de，根与本课题 README blob 核对无变。

2026-12-10 10:36:43 UTC / Astra-serre-272e3495-20261206：新增 .github/workflows/serre-sole-quartic-prime.yml 和 scripts/serre-sole-quartic-prime.cpp，公开 Actions 检验 V=p、M 商域的真实 θ，p≡11 mod12、37<p≤10^9、e=2,3；仅此课题、只读权限，尚未声称排除。
公2026-12-10T10:35:20.675730+00:00已读b111b4694ac42651fe1f9cc1c0886a8e599709de，私2026-12-10T10:33:08Z已读4a8f15227983877b14505e7a8422476e6e66a648；三个 README 未变；QUEUE 已核；旧 Gaussian 计算不重跑。

原生实际 git pull --rebase 已于 2026-12-10T10:37:06.389104+00:00 完成；已读 origin/main=35c5e21ad0fa2f9312e0107e7c555c86c53f3042，根与本课题 README blob 核对无变。

2026-12-10 10:43:53 UTC / Astra-serre-272e3495-20261206：results/R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths.md完整证明及接续记录同步。
任意 h(K)>1 的原旋转域，同类裂素同层计数给 T/t≪√D log³(2D)。按复角分组，全部增强深度积从 D^(24+o(1)) 降到 D^(18+ε)，以 1/gcd(12,p+1) 加权的积 ≪D^(3/2+ε)，有效；任意原分母。
核验与边界：重读 R2118 同类计数及有限环恒等式；大类数 dyadic 合并改取 Z=√D H³，单对整数先在复嵌入压缩再同时计入。上次工作流提交 f2c7150b 的十次非快进已全部重放并记录。 当前原生重连失败，已核索引未落地，按规则8用小文本接续。
实际pull回执：run48414366706/job149087259453 actual git pull --rebase：公2026-12-10T10:43:00Z已读830390c6b4029a00e99d6cc36026ea3b0aae0bd2，私2026-12-10T10:43:08Z已读f8df164c0e3b35108397a8f5fed7a588e43bef33；根/题/私根README blob核对无变。

2026-12-10 10:47:32 UTC / Astra-serre-272e3495-20261206：results/R2119-a-second-positive-odd-contact-at-every-original-eisenstein-quartic-prime.md完整证明及接续记录同步。
商域 M=Q(√−3) 的异常 p>37 若 v_p(J−1728) 正奇，必有另一个 q≥5 也使 v_q(J−1728) 正奇。不限二挠号、原分母和 J 的三次接触。
核验与边界：三处同剩余域好迹强迫 θ(𝔱)=1，仅余 e=2,3。模八十二个射影类给 p<10^9；run48527569528/job149086224752 两行各83333330候选全排。工作流步骤沿用旧 inert 名称，实算分裂素。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:47:08.582824+00:00已读d9ea794e3bb710595fd1ae08e9a01a22cd610783；run48414366706/job149087259453私库actual git pull --rebase：2026-12-10T10:43:08Z已读f8df164c0e3b35108397a8f5fed7a588e43bef33；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:47:43.195273+00:00 完成；已读 origin/main=d9ea794e3bb710595fd1ae08e9a01a22cd610783，根与本课题 README blob 核对无变。

2026-12-10 10:48:33 UTC / Astra-serre-272e3495-20261206：results/R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md完整证明及接续记录同步。
所有同 K 原 p 的局部有限惯性指数 e 整除 gcd(12,各 p+1)，e 偶时 e/2 次符号在主理想比上共用。h(K)>1 时增强深度积有效 ≪D^(3b/2+ε)，b=e/gcd(e,2)≤6；全积最坏指数降到9+ε，整 J 的实际层积降到9/2+ε。
核验与边界：稿源 c10bf43a693bcb8569fc082621be00de4d5e0fe1。含 own 纠正、每个 K_v 的实际限制及全深唯一提升。利用上篇 T²/t 的 log⁹ 改进。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:47:43.195273+00:00已读d9ea794e3bb710595fd1ae08e9a01a22cd610783；run48414366706/job149087259453私库actual git pull --rebase：2026-12-10T10:43:08Z已读f8df164c0e3b35108397a8f5fed7a588e43bef33；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:48:52.850754+00:00 完成；已读 origin/main=678f19098dd5b2362440afd1bd11816fc1bd6135，根与本课题 README blob 核对无变。

2026-12-10 10:49:51 UTC / Astra-serre-272e3495-20261206：results/R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md完整证明及接续记录同步。
每个类数>1 的真实商域，D=|disc K|，任一原增强深度 p^k≪D log⁶(2D)，有效。若 gcd(12,所有选定 p+1)=2 或几何惯性指数整除2，整组增强积亦受此界。整 J 的实际单层 ≪√D log³(2D)。
核验与边界：同色真迹在模各 p^k 的理想格上为线性式。三行独立用体积得 √D log⁶；共面用图格余体积同时控斜率与指数，非主性排精确范数二。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:48:52.850754+00:00已读678f19098dd5b2362440afd1bd11816fc1bd6135；run48414366706/job149087259453私库actual git pull --rebase：2026-12-10T10:43:08Z已读f8df164c0e3b35108397a8f5fed7a588e43bef33；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:50:09.430948+00:00 完成；已读 origin/main=3e5d60fd0eb9d3347a4ccaca8a88c5f5ee658c40，根与本课题 README blob 核对无变。

2026-12-10 10:50:43 UTC / Astra-serre-272e3495-20261206：新增 .github/workflows/serre-class-four-signs.yml 和 scripts/serre-class-four-signs.py，公开 Actions 检验原类数四商域的分歧符号、Hasse 整迹及剩余素数；仅此课题、只读权限，尚未声称排除。
公2026-12-10T10:50:24.779399+00:00已读4e6ec99c4522dc1ae0af24636b0cc3c48c90b8ed，私2026-12-10T10:43:08Z已读f8df164c0e3b35108397a8f5fed7a588e43bef33；三个 README 未变；QUEUE 已核；类数二旧结果不重计。

原生实际 git pull --rebase 已于 2026-12-10T10:51:01.067378+00:00 完成；已读 origin/main=efd9cedb4f92d984bc74d4e61843bdfc0c5d3470，根与本课题 README blob 核对无变。

2026-12-10 10:56:12 UTC / Astra-serre-272e3495-20261206：results/R2119-common-ramified-signs-and-the-seven-class-number-four-candidates-at-depth-one.md完整证明及接续记录同步。
实际类数四域：由所有分歧理想的一致符号得到仅七个必要 (D,p) 对，各必有极且极阶公因子的 p 赋值恰一；同一 E、同一 K 至多一个 p，未证存在。
核验与边界：公开 Actions 48529415116 / 149092612971；配对拉取 149088068509 另已读公开 7b4464ad92960d4c573499a3614b441dbf46ecc3（10:44:20Z），规则未变。临时工作树重置后重建部分克隆。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:55:43.552623+00:00已读5af63d2ad3d455b6506a4c356b86296c279b90f0；run48414366706/job149088068509私库actual git pull --rebase：2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:56:29.397563+00:00 完成；已读 origin/main=e02c400720a3638be3cb4207a0c9533d29440d7e，根与本课题 README blob 核对无变。

2026-12-10 10:57:24 UTC / Astra-serre-272e3495-20261206：results/R2119-both-cardano-sides-in-the-original-double-depth-cm-comparison.md完整证明及接续记录同步。
原 K=k₂=M 且有极时，同一 H 同时约束 A_{b/U}、A_{b/V}：全深两侧有理秩正，浅层两侧各新增至少 2(p−1) 维。零 p-Selmer 强迫某浅极阶为 6p 倍，若分裂则 q≥3p²−3p+1 且 U、V 均为当地立方。
核验与边界：稿源 ea406c9b7a6534593e2a65eaf44802bf05546b4c。六层二处投影首系数 1/2，三处符号翻转，利用各极阶偶性；核对对照曲线、秩零出处及负平方匹配。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:56:44.094771+00:00已读c74c1a8c5fcd31a568897f8a8353791bc4e203dd；run48414366706/job149088068509私库actual git pull --rebase：2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T10:57:39.742502+00:00 完成；已读 origin/main=fbbb3e63b5fc9e7080e056f03c3b243362904ede，根与本课题 README blob 核对无变。

2026-12-10 11:01:22 UTC / Astra-serre-272e3495-20261206：results/R2119-a-homogeneous-determinant-for-all-actual-levels-over-a-moving-rotation-field.md完整证明及接续记录同步。
同一变动商域 h(K)>1 的全体原增强层积 P≪_ε D^{b+ε}，b=e/gcd(2,e)≤6；最坏从 9 降到 6，整 j 的实际层积从 9/2 降到 3（均带 ε）。不限制分母，D 仍可增长。
核验与边界：大样本用首一同余的各次幂列与非等边盒有理点界；直线公共范数差只损失一份二行行列式；小样本用幂迹格及光滑平面曲线。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T10:57:39.742502+00:00已读fbbb3e63b5fc9e7080e056f03c3b243362904ede；run48414366706/job149088068509私库actual git pull --rebase：2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:01:42.681788+00:00 完成；已读 origin/main=bf0ec8c0ac7ea14bdb230d2d9d22d204592819f0，根与本课题 README blob 核对无变。

2026-12-10 11:02:12 UTC / Astra-serre-272e3495-20261206：results/R2119-an-effective-three-point-fiber-for-integral-invariants-on-either-original-cardano-side.md完整证明及接续记录同步。
原 K=k₂=M 且 j 整时，任一真实 Cardano 比较曲线秩零即落在只依 p 的固定非恒定映射的 18 点原像；除立方类 1、4 外仅需三点。给出终止构造，不要求先求秩或给定比较类，尚无统一排空。
核验与边界：稿源 4060e8ac9051b3af88ff63c902dd4f21b54adb11。Q₈ 商上三循环差、独立系数拆成整同态，精确等变；由 5、11 的剩余域消挠，显式核对 A₁[3] 的 κ₄。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:01:42.681788+00:00已读bf0ec8c0ac7ea14bdb230d2d9d22d204592819f0；run48414366706/job149088068509私库actual git pull --rebase：2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:02:41.514957+00:00 完成；已读 origin/main=222cfb57b6f9e8d4441e6c892cf5809d33728dd2，根与本课题 README blob 核对无变。

2026-12-10 11:05:15 UTC / Astra-serre-272e3495-20261206：新增 .github/workflows/serre-minus-eight-cubic.yml 和 scripts/serre-minus-eight-cubic.cpp，公开 Actions 检验K=Q(√−2) 的三次比较和可能混入的四次相位，p≤25000000；仅此课题、只读权限，尚未声称排除。
公2026-12-10T11:03:56.566662+00:00已读2590e4a955c16c23098ef50672a6782822af2cb1，私2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三个 README 未变；QUEUE 已核；短暂断连后已恢复部分克隆。

原生实际 git pull --rebase 已于 2026-12-10T11:05:37.087404+00:00 完成；已读 origin/main=b0eb29052218675df7efdf834c1ec2ed12df4a6c，根与本课题 README blob 核对无变。

2026-12-10 11:09:35 UTC / Astra-serre-272e3495-20261206：results/R2119-the-mixed-trace-lattice-for-discriminant-minus-eight-and-all-unshifted-moving-cube-classes.md完整证明及接续记录同步。
实际 K=Q(√−2) 的 3∤v_pJ 原异常素，必有另一 q≥5 的正非三倍接触，容许任意四次支。故任意商域、二挠号，若 J 非立方且立方类支撑于 6p，J−1728 在 ≥5 无正奇赋值，则全部 p>37 满射。
核验与边界：公开 Actions 48532007402 / 149101521980，391354 枚无余项；大 p 同时计纯三次二维与混合三维格，倒数和 <0.09。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:06:22.359296+00:00已读f6203139ed7ebf3fb44c392e261125309a3e2f66；run48414366706/job149088068509私库actual git pull --rebase：2026-12-10T10:51:29Z已读2566e560e62d23dc366ef06cb4c9145cfab241a7；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:09:52.535244+00:00 完成；已读 origin/main=5afbd068942698a6057382183d7661e935760e5b，根与本课题 README blob 核对无变。

2026-12-10 11:13:48 UTC / Astra-serre-272e3495-20261206：results/R2119-one-prime-across-class-numbers-two-through-four-and-no-class-one-partner.md完整证明及接续记录同步。
跨所有实际商域，类数 2 至 4 的原 p>37 合计至多一枚。一旦出现，其他原 p 的商域类数全都至少五。整 j 仅余类数一或至少五。
核验与边界：同一几何二惯性和由 j 确定的当地二次域，结合 5、11、13、17、19、29、31 的共同迹逐项排除跨域伙伴。 终端断连期间按根规矩8使用实际拉取和小文本接续。
实际pull回执：run48414366706/job149105469743 actual git pull --rebase：公2026-12-10T11:13:18Z已读5b6f9338b3ad22c59e354e5d0b0792d3d75d3f41，私2026-12-10T11:13:27Z已读741f33891f78a1733efcd7a505c3bd2d73ed8e11；根/题/私根README blob核对无变。

2026-12-10 11:15:54 UTC / Astra-serre-272e3495-20261206：results/R2119-the-original-1728-numerator-determines-every-rotation-field-without-restricted-quartic-inertia.md完整证明及接续记录同步。
J=A/B 既约，s=A−1728B。真实 K 上限制惯性无四阶时，所有同余类的实际商域统一为 Q(√−sf|s|)；一般情形精确确定奇素差集和二处条件。共同分歧 q≡1 mod4 还给全部这类层积的同一高斯坐标整除。
核验与边界：稿源 2e94212233d42ff68bc256341192fdc47af29934；核对 Freitas–Kraus Prop. 6 Table 5 的 C₄ 行，补充真实 e 必偶与二处一般修正。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:15:29.019168+00:00已读c9c0178c15585180b3edf88671cae656b66fb855；run48414366706/job149105469743私库actual git pull --rebase：2026-12-10T11:13:27Z已读741f33891f78a1733efcd7a505c3bd2d73ed8e11；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:16:04.935341+00:00 完成；已读 origin/main=c9c0178c15585180b3edf88671cae656b66fb855，根与本课题 README blob 核对无变。

2026-12-10 11:16:43 UTC / Astra-serre-272e3495-20261206：新增 .github/workflows/serre-class-four-global-units.yml 和 scripts/serre-class-four-global-units.cpp，公开 Actions 检验类数四七对候选的共同圆单位坐标，理论适用性待证；仅此课题、只读权限，尚未声称排除。
公2026-12-10T11:16:04.935341+00:00已读c9c0178c15585180b3edf88671cae656b66fb855，私2026-12-10T11:13:27Z已读741f33891f78a1733efcd7a505c3bd2d73ed8e11；三个 README 未变；QUEUE 已核；只把筛查当探索，未把程序判断视为原曲线结论。

原生实际 git pull --rebase 已于 2026-12-10T11:17:06.351377+00:00 完成；已读 origin/main=611638cc432af7b9d759f93f6318d36c564ddf90，根与本课题 README blob 核对无变。

2026-12-10 11:20:16 UTC / Astra-serre-272e3495-20261206：扩展 .github/workflows/serre-class-four-global-units.yml 和 scripts/serre-class-four-global-units.cpp，公开 Actions 检验类数三的 17 对候选的共同圆单位坐标，理论适用性待证；仅此课题、只读权限，尚未声称排除。
公2026-12-10T11:18:32.033589+00:00已读096857c1742fb84c89bc124fa4504f82c0e8d7a1，私2026-12-10T11:13:27Z已读741f33891f78a1733efcd7a505c3bd2d73ed8e11；三个 README 未变；QUEUE 已核；只把筛查当探索，未把程序判断视为原曲线结论。

原生实际 git pull --rebase 已于 2026-12-10T11:20:38.479653+00:00 完成；已读 origin/main=a0933307e78399435f444279c9060e313f42b7bf，根与本课题 README blob 核对无变。

2026-12-10 11:26:01 UTC / Astra-serre-272e3495-20261206：results/R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md完整证明及接续记录同步。
全部原 p>37 的商域类数四无条件排空。由 ψ₃ 真值构造绝对圆单位坐标，真极处同余保证赋值可除；惰性 q≡1 mod p 的外反射穷举使七对的公共向量全空，不限分母。
核验与边界：稿源 ab549c687e97d8b49113aff46b5f670d3bac9c8d，改用单位表示及首探针证非零。公开 48534111594 / 149108807328。配对拉取另已读公 89237ba77fdeaaa11d2fe1cc6d89e0b3cb68c8c0（11:14:08Z），两规则无变。 断连后重建部分克隆确认旧稿未入 main，重新提交。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:25:55.935381+00:00已读801eabb4b8a7ba0ef8b1951c0a339473b5763eab；run48414366706/job149105973888私库actual git pull --rebase：2026-12-10T11:20:51Z已读1946309a1c76509b4bed98375cb0c3475067d0a6；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:26:14.193505+00:00 完成；已读 origin/main=801eabb4b8a7ba0ef8b1951c0a339473b5763eab，根与本课题 README blob 核对无变。

2026-12-10 11:26:36 UTC / Astra-serre-272e3495-20261206：results/R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md完整证明及接续记录同步。
所有同一实际 K、h(K)>1 的增强层乘积 P 满足有效 h(K)P≪_ε D^{1+ε}。因此 P≪_ε D^{1/2+ε}；整 j 或全部极阶含实际层积平方时，实际层积 ≪_ε D^{1/4+ε}，后二者用 Siegel 不保证有效。
核验与边界：扩大同类取样同时匹配所有 p，统一扣真极；迹平面二元伴随范数落回原类，跨类计重。终端断连及查询限流期间证明已保留。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:26:14.193505+00:00已读801eabb4b8a7ba0ef8b1951c0a339473b5763eab；run48414366706/job149105973888私库actual git pull --rebase：2026-12-10T11:20:51Z已读1946309a1c76509b4bed98375cb0c3475067d0a6；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:26:53.087788+00:00 完成；已读 origin/main=3263f3609964fb643bebd2b7a574eaac2455c5e5，根与本课题 README blob 核对无变。

2026-12-10 11:28:00 UTC / Astra-serre-272e3495-20261206：results/R2119-genuine-supersingular-frobenius-in-the-joint-complex-conjugation-class-of-the-original-levels.md完整证明及接续记录同步。
任一原非 CM E、任意奇 n 和任意 m，存在无穷多真好素 q 满足整数迹零、−q 模 m 为单位平方，且 Frobenius 在真实模 n 像内共轭于 t·复共轭，tI 本身属于该像。全部原异常层可同时取；无最小 q 上界。
核验与边界：核对 Elkies 1989 两命题及推论，选择两枚普通辅助素排零 Jacobi，奇次位降到一次位，再用奇模交换子在实际联合像内消去上三角部分。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:26:53.087788+00:00已读3263f3609964fb643bebd2b7a574eaac2455c5e5；run48414366706/job149105973888私库actual git pull --rebase：2026-12-10T11:20:51Z已读1946309a1c76509b4bed98375cb0c3475067d0a6；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:28:20.163338+00:00 完成；已读 origin/main=f6607a5a4bbb291255681d17e8f8e2a6bcca2416，根与本课题 README blob 核对无变。

2026-12-10 11:31:10 UTC / Astra-serre-272e3495-20261206：results/R2119-uniform-absolute-unit-characters-without-vandiver-and-the-limit-of-unramified-orientation-probes.md完整证明及接续记录同步。
任意 p 无 Vandiver 前件，至少 ≫p/log p 个绝对除法多项式圆单位坐标有一维比较。固定有非堆叠 CM 点的 p 时，即使检遍所有未分歧 q≡1 mod p，此层 CM 标签和取向也允许无穷多 K；不产生非 CM 有理点。
核验与边界：以 Herbrand–Ribet、Kummer 反射及截断形式幂级数证单角，奇类数估计计数；奇次 Kummer 覆盖与定向二覆盖分离，给出方法边界。 临时目录重置后已重建部分克隆。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:31:02.879274+00:00已读15a95d5f7d1941d1a4befe6f0bc09396d09ccf98；run48414366706/job149105973888私库actual git pull --rebase：2026-12-10T11:20:51Z已读1946309a1c76509b4bed98375cb0c3475067d0a6；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:31:20.523388+00:00 完成；已读 origin/main=15a95d5f7d1941d1a4befe6f0bc09396d09ccf98，根与本课题 README blob 核对无变。

2026-12-10 11:39:06 UTC / Astra-serre-272e3495-20261206：results/R2119-no-class-three-field-and-mandatory-splitting-sets-for-arbitrary-rotation-fields.md完整证明及接续记录同步。
商域类数三的 17 对全部排除，合并类数二、四知 h=1 或 h≥5。对任意类数给出必有分裂素数的探针组，允许分歧；41、53 的高阶 p 主部也覆盖。
核验与边界：公开 48534514758 / 149110220243，three 全空，3 41 正对照留三轨。 原生非快进立即 rebase 期间终端断连，核对远端未入后用配对实际拉取及小文本恢复。
实际pull回执：run48414366706/job149119911154 actual git pull --rebase：公2026-12-10T11:37:54Z已读5274f5c23cd13a640f03e4ff42d45d722518eb8c，私2026-12-10T11:38:01Z已读ae073d018d28f27e03f4b6179219798c5c7658af；根/题/私根README blob核对无变。

2026-12-10 11:42:04 UTC / Astra-serre-272e3495-20261206：results/R2119-curve-independent-forbidden-split-poles-and-global-denominator-tuple-densities.md完整证明及接续记录同步。
每个 p>37 都有只靠 p 的正密禁止分母素数集及两组各自过筛但不能共存的素数。无 Vandiver 或 K 限制，s 个 q≡1 mod p 真极的联合密度上界为 p^d(np^{-L})^s，L≫p/log p。
核验与边界：逐项核清 Tate 参数本体为 p 次幂、任意运送范数的根单位相位和目标权三角独立。供稿 43cc47e43f3821abbd1344c2a63f4ed0fa532ec0。 备用实际拉取工作流第50次尝试启动失败，已恢复终端部分克隆与实际拉取。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:41:56.187589+00:00已读b5874b1293f55c9cc3ed07d3ddd9bb52539b2b89；run48414366706/job149119911154私库actual git pull --rebase：2026-12-10T11:38:01Z已读ae073d018d28f27e03f4b6179219798c5c7658af；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T11:42:19.277168+00:00 完成；已读 origin/main=d1f9716d0fa74d5b5b9083ac622e10c1761ac879，根与本课题 README blob 核对无变。

2026-12-10 11:43:50 UTC / Astra-serre-272e3495-20261206：results/R2119-a-first-differential-at-every-genuine-cubic-contact-on-one-original-cardano-side.md完整证明及接续记录同步。
p≡5 mod12、K=k₂=M、H=M 时，任一 ℓ≥5 异于 p 的真三次接触都迫 vℓc≡vℓJ mod3 的指定单侧 A_c 正秩。以实际 CM 微分、椭圆 theta 群和 Wronskian 计数去掉接触素数大小限制，含整 J。
核验与边界：核实宽度 6p² 的三处正号、右作用、低格、同一对称一阶框、阶三惯性投影及积分的精确赋值。底稿 38c3793ee0e21080b892908210de8303d7e85007。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:43:35.767214+00:00已读a01035a0fb9ad702d66430760e65c27fee5271a1；run48414366706/job149119911154私库actual git pull --rebase：2026-12-10T11:38:01Z已读ae073d018d28f27e03f4b6179219798c5c7658af；三README blob核对无变；私QUEUE本会话进行中已核。

2026-12-10 11:43:50 UTC / Astra-serre-272e3495-20261206：重启现成实际拉取回执，旧 run 48414366706 第 50 次无任务、CLI dispatch 403；使用题内请求路径触发，不改共享工作流。

原生实际 git pull --rebase 已于 2026-12-10T11:44:05.187411+00:00 完成；已读 origin/main=774eb6a66e75d02cdb961ff8c07cf78c728a9466，根与本课题 README blob 核对无变。

2026-12-10 11:47:25 UTC / Astra-serre-272e3495-20261206：results/R2119-joint-supersingular-reflections-through-arbitrary-dyadic-depth.md完整证明及接续记录同步。
真超奇异 Frobenius 可同时命中所有指定原奇 Cartan 层及任意 2^a 的联合射影复共轭类。假设模二 S₃，正判别式无额外前件（亦可 C₃），负判别式要求 √2 不在 L(i,√Δ)；仅此层存在性，不给最小 q 或 p 界。
核验与边界：正支用整投影；负支由行列式 5 mod8 和换位子产生各层迹一修正，首层只换一次符号，此后保持线性匹配。
实际pull回执：run48538412779/job149123801584 actual git pull --rebase：公2026-12-10T11:44:29Z已读3a8b6053b03f31328b2a734e543de767992d4cfd，私2026-12-10T11:44:36Z已读ac9655fb764cfa47752beeeafead3c053d790d04；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T11:47:43.578312+00:00 完成；已读 origin/main=161009cd66aa9f80d11a1b799e0686283a04558f，根与本课题 README blob 核对无变。

2026-12-10 11:55:21 UTC / Astra-serre-272e3495-20261206：results/R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole.md完整证明及接续记录同步。
二次范数权 ψ₂ 的实二次范数一值，所有真极上的阶精确为 ±L m_q，L=(p²−1)/4。惰极也有实际禁素类；固定值在相容进位中比例≤96/(p²−1)，无第二异常层。统一有理量 C 读出全分母同余。
核验与边界：保留 ± 向量和 Tate 首项的符号，区分固定值及整场的 Kummer 排除；底稿 e8c8f3acc8f5812d16aad0347ef691380e2488b5。 原生推送中终端离线；核远端未入。job 149126764552 公共实际拉取与规则检查步骤已成功，私库步骤仍在执行；精确回执待日志开放补录。最新 main 两 README 已核。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T11:48:28.142581+00:00已读e99a9ba7ce432397e75385f6bf8b1b261f6300ec；run48538412779/job149123801584私库actual git pull --rebase：2026-12-10T11:44:36Z已读ac9655fb764cfa47752beeeafead3c053d790d04；三README blob核对无变；私QUEUE本会话进行中已核。

2026-12-10 11:58:25 UTC / Astra-serre-272e3495-20261206：results/R2119-the-specified-cardano-contact-for-every-inert-coefficient-prime.md完整证明及接续记录同步。
指定 Cardano 侧的真三次接触正秩推广到全部原 p（含 p≡11 mod12），仍要求 K=k₂=M、H=M、ℓ≥5 且 ℓ≠p。已有 V₄=1 的六次比较保证变动全部温和角色时物理目标不变。
核验与边界：旧六次比较只用不重计；补 B_* 到 A₁ 的三扭、低处分量和全部 μ₆ 轨的 Fourier 延拓。底稿 5776f634fa952049e0bf3023fcd0a4b724062369。 补前一配对实际拉取 run48538412779/job149126764552 11:49:35Z公7de321a9a8e8d338c1173c8eb3b4a20ae213fe0e、11:56:15Z私0e63892d4fcd69bf34ef4dcf9f7ee9dad471006f，已读规则无变。
实际pull回执：run48538412779/job149131547582 actual git pull --rebase：公2026-12-10T11:57:45Z已读15058eaa8199e5b8e14cfbdaf990b3e255318686，私2026-12-10T11:57:50Z已读067a49e1a80c5fa91b8510a4885e8232b641a538；根/题/私根README blob核对无变。

2026-12-10 11:59:25 UTC / Astra-serre-272e3495-20261206：results/R2119-at-least-one-positive-rank-cardano-side-for-every-integral-common-eisenstein-invariant.md完整证明及接续记录同步。
每个整 J 且 K=k₂=M 的原输入都存在 q∤6p 真三次接触并至少一条实际 Cardano 侧正秩。若 A_{b/U} 秩零则 b=(U/V)t，t 只支 2,3,p；对侧为 tJ 且正秩。
核验与边界：以混合迹格和 A₁(Q) 六点穷尽无接触支，再按实际惯性逐素核对。底稿 59ee130470a3a87a86716434ffa1f716add77930。
实际pull回执：run48538412779/job149132223465 actual git pull --rebase：公2026-12-10T11:58:59Z已读bb379a7b8a6e77ebc546bdfc7c109ca0cbbf9865，私2026-12-10T11:59:06Z已读5289f2bfca22342324fef9d0380c901a2173e12c；根/题/私根README blob核对无变。

2026-12-10 12:00:43 UTC / Astra-serre-272e3495-20261206：results/R2119-the-half-product-negative-norm-ideal-and-unbounded-quartic-obstructions.md完整证明及接续记录同步。
p≡3 mod4 时精确半乘积迫 M=Q√(pd) 的 p 歧理想在普通类群中为 L 次幂，并有窄号及定向范数。每个 p≡7 mod8 都构造无穷 K，2、3 惰且满足原分歧互反条件，但未歧实循环四次扩张排它们的所有分母与整 J。
核验与边界：核对代表翻号、窄射线两槽、2 处无歧及 p 处非平二次剩余。底稿 1472dea0c5fc35282c5dc40e17bf9ec0ae4c2885。
实际pull回执：run48538412779/job149132626636 actual git pull --rebase：公2026-12-10T11:59:54Z已读686bd9b3734347956686a29850d1d28f92bce800，私2026-12-10T12:00:00Z已读39b5453e472f0a8179a7d997b6c09c632853bec3；根/题/私根README blob核对无变。

2026-12-10 12:03:39 UTC / Astra-serre-272e3495-20261206：results/R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once.md完整证明及接续记录同步。
所有实际层 N 及任意分母，联合 Cartan 取向与可选二挠符号的每个特征上，原点 Hecke 循环秩 ≫η N^(1−η)，素数幂 ≫ N/log N。N=p 时两种实际 4p² 扭各有 ≫p/log p 个中心消失本征系，含整 J，按嵌入计。
核验与边界：真标记无碰撞、5 处消挠、gonality 阻短关系及整 Hecke 谱格装箱。双号几何谱复用 R330/R1917/R1923；只计原点活跃谱，不推全空间消失。
实际pull回执：run48538412779/job149133498343 actual git pull --rebase：公2026-12-10T12:01:11Z已读5290873e384fdbf51ca9a4bd8ee99dd003a75405，私2026-12-10T12:01:18Z已读f8c17549024750eb0084930a169bfb2335db7202；根/题/私根README blob核对无变。

2026-12-10 12:07:26 UTC / Astra-serre-272e3495-20261206：results/R2119-a-second-original-cardano-rank-from-the-inverse-cubic-contact.md完整证明及接续记录同步。
K=k₂=M 的每个原整 J：任一 q∤6p 真三次接触若 v_q b≡−v_q J 则两侧均正秩。任一秩零的实际 c 本身必在 27 个 2^i3^jp^k 立方类内。以二阶微分、Frobenius 饱和子束和 5 处 Cartier 清掉小特征例外。
核验与边界：核对右标记与 CM 切向、Welters (2.12)、行列式次数同余和同分量消五次系数。底稿 cd8eb507a3f87bdd07bf70b6f1e4152c6600b508。 终端离线，job 149135279393 公库实际拉取和规则检查步骤已成功，私库步骤日志开放后补录精确提交。最新 main 两 README 已核。
实际pull回执：run48538412779/job149133498343 actual git pull --rebase：公2026-12-10T12:01:11Z已读5290873e384fdbf51ca9a4bd8ee99dd003a75405，私2026-12-10T12:01:18Z已读f8c17549024750eb0084930a169bfb2335db7202；根/题/私根README blob核对无变。

2026-12-10 12:10:59 UTC / Astra-serre-272e3495-20261206：新增 .github/workflows/serre-actual-quartic-shell.yml 和 scripts/actual_quartic_shell_redei_seed.py，公开 Actions 检验四次范数权 Rédei 构造的高斯与二进槽候选，理论适用性待证；仅此课题、只读权限，尚未声称排除。
公2026-12-10T12:10:44.700825+00:00已读0cfd427a2d521e738f2d8177d8435228b8d6455f，私2026-12-10T12:01:18Z已读f8c17549024750eb0084930a169bfb2335db7202；三个 README 未变；QUEUE 已核；只把筛查当探索，未把程序判断视为原曲线结论。

原生实际 git pull --rebase 已于 2026-12-10T12:11:10.981176+00:00 完成；已读 origin/main=0cfd427a2d521e738f2d8177d8435228b8d6455f，根与本课题 README blob 核对无变。

2026-12-10 12:38:06 UTC / Astra-serre-272e3495-20261206：results/R2119-maximal-simultaneous-auxiliary-adic-images-over-a-fixed-full-six-field.md
固定 B 且 E[6] 全在 B，除有限 j 外，每个预先指定的有限 S 的全部联合 ℓ 进像恰为模六及行列式准许的最大群。四固定 CM 比较若 p 充分大，原 E 的二进像必满；排除模四非满及全部更高首逃。 真极阶 gcd 除以 6 后最小素因子趋于无穷。
尖点惯性共轭生成整个相对 SL 核，Faltings 只用在一个有限层，全塔由主核提升。
继续在原标记的指定 Hecke 商上寻找非挠投影，并确定其实际 Galois 分量和消失所需的非零输入。

2026-12-10 12:44:38 UTC / Astra-serre-272e3495-20261206：results/R2119-a-quartic-relative-norm-and-a-compulsory-nonresidue-in-the-original-denominator.md
p≡5 mod8 时原标记的四次半乘积给负相对范数。若实际四次域容许指定的未歧循环扩张，则真分母必有 (D/b)=−1，两个极号均适用。
循环四次中间域上两对极位只有一对贡献奇偶障碍；反例不是原曲线。
在同一原曲线的固定可解辅助层上，利用四个有理 CM 中心和良约化微分逐个激活所有指定的 p² 本征系，并判断实际 Artin 分量的符号。

2026-12-10 12:45:18 UTC / Astra-serre-272e3495-20261206：results/R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies.md
非立方 J 的三邻、满模四的四邻分别迫 ≫p/log p 个非 CM 活跃 p² 系统，整 J 同样适用。三维表示在 p 未歧时各得正号双中心乘积零；四固定 CM 比较的四邻无须另假设。
53 处 Dickson 多项式杀有界度域挠点，PGL₂(3) 分拆式、CM 计数与 R1933 §4 逐项对应。
在同一原曲线的固定可解辅助层上，利用四个有理 CM 中心和良约化微分逐个激活所有指定的 p² 本征系，并判断实际 Artin 分量的符号。

2026-12-10 12:45:53 UTC / Astra-serre-272e3495-20261206：results/R2119-every-large-order-principal-type-on-the-original-marking.md
每个充分大阶的 F_p^× 角色 α，在 p² 惯性对 α,α⁻¹ 中均有实际正秩系统；非立方 J 的三邻、满模四的四邻各迫该型至少一个正号双中心乘积零。含整 J，低层在 p 处分歧亦可。
在满层除标量的两个几何分支上做整数稀疏投影，固定 211 去挠，降到有序线对并用 R1933 §6.4。只得每型至少一个，不声称整型。
在同一原曲线的固定可解辅助层上，利用四个有理 CM 中心和良约化微分逐个激活所有指定的 p² 本征系，并判断实际 Artin 分量的符号。

2026-12-10 12:50:15 UTC / Astra-serre-272e3495-20261206：results/R2119-a-simultaneous-division-root-and-a-first-kloosterman-coefficient-at-every-pole.md
全部二次范数权 ψ_m 同出一个显式根 Y，真极阶降至 D=(p²−1)/12；中心化后第一项是实 Kloosterman 和，原有理数给出模 b 的整多项式检验。3|D 时覆盖 q≡4,7 mod9 的禁极类。
以 p²−12D=1 恢复中心化参数，两种极号均保留；九次分圆基上的三次 Kummer 计数不用错误的二阶提升。
在同一原曲线的固定可解辅助层上，利用四个有理 CM 中心和良约化微分逐个激活所有指定的 p² 本征系，并判断实际 Artin 分量的符号。

2026-12-10 12:50:51 UTC / Astra-serre-272e3495-20261206：results/R2119-every-specified-hecke-system-on-a-bounded-solvable-attachment-of-the-original-marking.md
所有充分大的实际 p、任意分母，每一个指定的平凡特征 p² 新形式在固定附加 2 和 3 幂的原射影挠点域上有真非挠点。实际分量维数被四整除且复共轭迹零；主系列的自对偶分量根号全正。
四个 CM 中心用 S 单位方程付清非尖接触；原雅可比上的饱和微分检出指定商。尚须同时控制同一系统真正出现的各 Artin 分量。
把固定可解辅助域上的非挠像降到可用三重积定理的二维乘二维表示，逐处计算根号，并控制同一实际系统的全部候选分量。

2026-12-10 12:52:23 UTC / Astra-serre-272e3495-20261206：results/R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md
整 J 且 K=k₂=Q(√−3) 时，任一实际 A_{b/U} 秩零迫 ([V],[b/U]) 仅为 (2,9)、(4,2)、(12,18) 三对之一，且 3|v_p J。适用于所有充分大的原 p 和任意 U 的外素支撑。
R2092 的 γ=b⁻¹ 和两条真实旋转积去掉 p 的自由度，局部迹和三进线筛至三个固定对。
把固定可解辅助域上的非挠像降到可用三重积定理的二维乘二维表示，逐处计算根号，并控制同一实际系统的全部候选分量。

2026-12-10 12:56:30 UTC / Astra-serre-272e3495-20261206：results/R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md
原接触处检出的同一个代数系数对数分量在每个辅助位都非零，含非实 Hecke 域、非有理 Artin 投影。每个指定系统可固定一个分量，给每处局地化非零的有限 Kummer 类。
对代数点元组的一条代数线性关系用解析子群定理；不将单纯的复系数非挠断言偷换为指定对数非零。
把固定可解辅助域上的非挠像降到可用三重积定理的二维乘二维表示，逐处计算根号，并控制同一实际系统的全部候选分量。

2026-12-10 13:01:59 UTC / Astra-serre-272e3495-20261206：results/R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md
若原曲线在 3 和 p 均可二扭到好约化，则每个 9p 层、特征 αχ₋₃（α 奇且阶>2）的新形式，均有原 p 与 3 挠点给出的正号三重积中心零。在同一原 p 射影分域上，指定限制的中心零阶至少四，任意分母。
两个奇中心去掉一维例外；上层接触对数传至 BSV 普通位。尚不能保证有一个系统的所有真实角同时非零。
把三重积统一零阶障碍从 3,p 好扭推广到实际分歧输入；逐个控制 3 处局部符号及同系统的所有真实角。

2026-12-10 13:19:11 UTC / Astra-serre-272e3495-20261206：results/R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md
每个原有理立方 J、所有充分大的实际 p、每个 3p 奇中心新系统（非 CM），均迫真实双诱导三重积零。不同旋转域时张量不可约，固定合成域的中心阶至少四；同域时两负号可自动给零。无好扭条件。
原三分线 D₈、四稳定化与局部 Tate 对偶。区分整体正号和分解负号；不将同域自动消失视为新的排除。
在每个指定 3p 或 9p 形式上控制实际中心零的角支撑；从共同零阶上界或单个系统同时非零导出矛盾。

2026-12-10 13:19:56 UTC / Astra-serre-272e3495-20261206：results/R2119-signed-frobenius-on-the-three-cardano-pairs-and-an-unavoidable-large-split-contact.md
三个固定 Cardano 对给指定侧秩零的充要条件。真实全局二扭使加深的对角特征含符号相等；(2,9) 必有 q|s²+s+1 在 Q(√−3) 分裂、指数非三倍且 q≥p⁴/4。
按原二进深度固定唯一二次误差；逆惯性与同一 CM 嵌入区分活跃素与三倍赋值素，不假定完整模 p² 像为 Cartan。
在每个指定 3p 或 9p 形式上控制实际中心零的角支撑；从共同零阶上界或单个系统同时非零导出矛盾。

2026-12-10 13:20:32 UTC / Astra-serre-272e3495-20261206：results/R2119-an-unavoidable-elliptic-contact-on-the-original-curve-without-neighbors.md
任意原异常层均有 q≥5 异于 p 在原曲线上接触 0 或 1728。逐系统非挠与严格局地化可去掉所有二邻附件；全部 9p 奇中心系统的原二乘二 Kummer 非零无好扭要求。
原 K 有大于三的分歧素就取之；否则类数二排除与惰于 5 或 7 的整数迹迫出接触。
在每个指定 3p 或 9p 形式上控制实际中心零的角支撑；从共同零阶上界或单个系统同时非零导出矛盾。

2026-12-10 13:21:02 UTC / Astra-serre-272e3495-20261206：results/R2119-recombining-the-true-dihedral-inductions-in-the-eisenstein-noncube-case.md
K=Q(√−3) 的任意原曲线、任意分母，每个 3p 双奇中心非 CM 系统均迫实际不可约四维 Artin 扭的正号中心零。原射影域上直接指定三分划扭和标量，中心阶至少二。
主系同构于八面体旋量乘三分划标准表示；两份同域诱导重配，四维子块不可约，复用 3p 的平方自由三重积局地论证。
在每个指定 3p 或 9p 形式上控制实际中心零的角支撑；从共同零阶上界或单个系统同时非零导出矛盾。

2026-12-10 13:26:25 UTC / Astra-serre-272e3495-20261206：results/R2119-square-root-simultaneous-angular-support-on-a-whole-principal-family.md
任一真极在全体同型 3p 或 9p 系统上给同一批 p 端角色，a(a+1)/2≥p+1，且两两乘积覆盖所有延拓。3p 立方异域的两个三端都能取，K=Q(√−3) 时可固定同一低三方向。
原尖首项和对偶反标记逐点相乘，仅缺一个射影点；傅里叶支撑卷积给整族共用下界。9p 的一般算术结论先不要求根号。
在每个指定 3p 或 9p 形式上控制实际中心零的角支撑；从共同零阶上界或单个系统同时非零导出矛盾。

2026-12-10 13:27:54 UTC / Astra-serre-272e3495-20261206：results/R2119-a-fixed-frequency-second-moment-on-the-original-rotation-and-the-remaining-integral-cardano-pair.md
固定频率二阶矩给出原旋转每个大于 p^(1/2+δ) 的阶及 CM 分轨（真无穷高度 > A p log(2p)，类数一整点自动）。去掉素因数个数约束；K=k₂=Q(√−3) 整点的秩零 Cardano 对只余 (2,9)。
在同一频率用 Kloosterman 界控制每个 Möbius 陪集的误差；另两对的实际偶向都正号且消去全部远导子。
控制唯一剩下的 (2,9) 对的实际分裂因子与负号；在非整点用同一真实极点的权标支持求共同正号投影。

2026-12-10 13:28:51 UTC / Astra-serre-272e3495-20261206：results/R2119-a-linear-divisibility-from-the-original-split-numerator-of-the-integral-cardano-pair-two-nine.md
剩余 (2,9) 对的各实际加深素幂乘积 P 满足 P² 整除原分裂分子给出的非零整数。N=(s²+s+1)/3 无正三倍指数时得到 P²|s+1 或每个 p|P 均有 p³|s−1，依真实二扭而定。
固定原符号逐素相乘，剥去惰性立方因子后仍为非零整数；有限多个外素迹检验与后一排除族相容。
控制剩余 (2,9) 真实秩零侧的负号与分裂分子立方因子，同时从原极点共同权标强制正号三重积。

2026-12-10 13:31:50 UTC / Astra-serre-272e3495-20261206：results/R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md
非立方原 J 的每个 9p 双奇中心系统均迫不可约四维 Artin 扭中心零。唯一可能负号在 3：两侧温和不可约，或都狂分歧且野惯性核相同；其余情形均为正号且阶至少二。
Prasad 的除代数张量判据区分两种负号；共同导子非平方自由时用 BSV §9.1 的存在结论。
在真极点上逐个指定三次惯性权强迫共同正号零；再用偶中心三分划表示处理温和负号。

2026-12-10 13:34:04 UTC / Astra-serre-272e3495-20261206：results/R2119-forcing-any-wild-cubic-weight-simultaneously-from-one-original-pole.md
真极点的三项权投影在每个指定的三次特征下都非零。非立方原 J 的全部 9p 双奇中心形式共有同一正号零权，包括野核相同；只余温和 e=4 且三旋量局部不可约一支。
在缺一条线的三元轨道上，另两项的 p 次相位无法抵消；按原曲线的野惯性选取共同权。
在温和 e=4 负号支改用双偶中心与原三分划表示，并保持在同一曲线、同一权标上；整点仍要控制消掉野惯性的投影。

2026-12-10 13:37:51 UTC / Astra-serre-272e3495-20261206：results/R2119-the-even-resolvent-and-positive-zeros-through-the-tame-order-four-obstruction.md
非立方且 K≠Q(√−3) 的温和 e=4 障碍改用原三分划表示，借同一双二次射影提升重配，两诱导行列式抵消。逐个 9p 偶中心超尖系统迫正号中心零，拆分后各因子也正；有极点还得共同的不可约权标族。
Tate 提升在合成域上逐项抵消；用 3 处四阶惯性与三分划的真实局部作用独立验号。
把分裂三分划处的偶中心法延展到其他原低标，优先排除有理立方且 K=K₃ 的自动零及整点同野核余支；再控指定实际系统的中心零阶。

2026-12-10 13:42:56 UTC / Astra-serre-272e3495-20261206：results/R2119-every-prescribed-rotation-at-a-pole-and-many-common-central-characters.md
在原极点上可先指定任意旋转方向，再得至少 ⌈√((p−1)/2)⌉−4 个范数扭，各对该中心整族形式同时给出非零对数。两张平移矩阵的逐项积为单位阵；可预先指定忠实权。
二次 Fourier 变换的零集恰由斜率的二次剩余决定，秩界在原极点剩余域内成立。
在无极点时，用同余曲线的 gonality 与整数群环投影强制指定旋转阶；再以实际三分划和旋量逐项控制符号。

2026-12-10 13:45:41 UTC / Astra-serre-272e3495-20261206：results/R2119-a-uniform-small-divisor-theorem-for-the-original-marking-by-hecke-at-five.md
任意非 CM 原异常层，X₁(p) 联全三标记上每个逐分支零次、正部次数 < 7(p²−1)/800 的原标记非零整数除子均非挠。用 T₅ 同余在原域制造零约化，再以上述次数同 gonality 矛盾，整 j 也适用。
在普通和超奇异特殊纤维上逐点核算 1+5 重数；原域局部绝对分歧指数至多三。
用新的任意小除子定理同时指定 p 旋转阶和中心阶，配合三旋量切出原曲线同野核时也有效的正号零。

2026-12-10 13:48:26 UTC / Astra-serre-272e3495-20261206：results/R2119-both-character-orders-on-the-original-integral-or-nonintegral-point.md
整与非整原点统一：可先指定任一奇 Cartan 权（中心阶 h>2，范数一限制阶 d，hd>p^ε）再得某个真实 9p 系统的该块非零局地化。固定原始中心后每个延拓皆可；非立方的同野核负号余支逐个指定权改成正号零。
两个短整数算子在原标记上不抵消；先取阶，再由系数共轭指定完整权。形式可随权改变。
推进固定原权的 Hecke 谱非零密度与局地正号消失的冲突；有理立方同域仍需打破自动负号，负号情形不能计作解析矛盾。

2026-12-10 13:51:33 UTC / Astra-serre-272e3495-20261206：results/R2119-all-but-boundedly-many-full-weights-and-the-entire-projective-rotation.md
完整 Cartan 群的每个阶超过绝对常数的权标，均在同一原标记某个 9p 超尖系统上给出非零对数，包括任意充分高阶的射影旋转。中心阶非二时还能取非 CM；不要求极点。
用原向量全集作一个循环投影，并用 T₂ 去除剩余 CM；T₅T₂ 的十次邻点与二次邻点不碰撞。
对平凡中心的所有真实高阶权，验证 Steinberg 处符号并处理有理立方 K=K₃ 分歧行。继续从共同正号谱研究指定权与指定形式之间的缺口。

2026-12-10 13:54:14 UTC / Astra-serre-272e3495-20261206：results/R2119-positive-projective-zeros-including-cubes-with-ramified-common-rotation-field.md
K≠Q(√−3) 时，每个杀 3 处野惯性的充分高阶射影特征都迫某个平凡中心 9p 新系统中心零。非立方为不可约正号；有理立方且 3 在 K 分歧时，两因子均正，含 K=K₃；3 不分歧的立方仍是两负号。
在 p 处用无惯性不变量去掉单值修正，在 3 处用偶超尖的全二次自扭；同域拆分后分别核算全局符号。
处理真正剩下的 (2,9) 参数：核查固定低标 CM theta 行的首项、实际符号与同一条周期链的共轭一致性；全局仍需控制指定权的零点分布。

2026-12-10 13:56:53 UTC / Astra-serre-272e3495-20261206：results/R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md
对原 6p 层所需的 Eisenstein 二元 CM theta 行，给出同一 Manin 链的逐共轭公式与整周期多项式分母。若实际商给出共同链，所有共轭的指数小尖积分迫零；此步不预设原商与首项已取得。
除法函数对数导数清分母，Weil 配对的范数相似变换与系数作用相容，允许同一多分支整链。
在剩余 (2,9) 对上实现正号低标 CM theta 行的实际商，核对 3 方向、p 处矩阵系数和同一周期链，再检验是否对更一般有向接触也有统一消导子。

2026-12-10 14:00:02 UTC / Astra-serre-272e3495-20261206：results/R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient.md
真实非分裂环面相对尖点任意。超尖类型中平凡及 ±2 倍环面权对固定非零加性线的投影，在指定本原半轨上平均为 (1+o(1))/(p+1)；给两种低三方向所需的多项式首项。
虚特征的自内积为一；二倍权的相关和在有两个简单极点的有理曲线上估计。
将已得周期整性和超尖首项放进同一真实低标 CM 商，分别核对两种三次方向及其导子，目标是消掉最后的整点秩零对。

2026-12-10 14:06:35 UTC / Astra-serre-272e3495-20261206：results/R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md
K=k₂=Q(√−3) 原整点强制四个实际 CM 特征空间均非零：x=U,V 配 Ξθ，x=U/b,V/b 配 Ξθ⁻¹，指定本原半轨内每一 θ 均成立。通过同一有理同源种子、真实标记方向和共同周期链；非整大实尖亦给原标记公式。
由 ∛j 的尖展开确定三分划反向，实际同态作用取逆；对两种 p 权分别比较首项下界与同一整数周期的范数。
将上述实际四商与有界远导子的正号本原均值相交，首先处理剩余 (2,9)，再研究任意 U,V 的支撑增长以及不含 K 的投影。

2026-12-10 14:08:53 UTC / Astra-serre-272e3495-20261206：results/R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md
K=k₂=Q(√−3) 的任意原整点、所有充分大异常 p，两侧 A_{b/U} 与 A_{b/V} 的有理秩都正。最后 (2,9) 对由 U/b=3 立方类上的有界导子正号轨完全排除。四个原支撑分别获得独立近线性导子条件。
用 U/b 而非 b/U；A₃ 的三处导子指数五，两小根号均负，指定本原半轨总号正。
去除 K=M 的假设：p 处取非分裂正规化子不变线，在 3p 或 6p 上强制只含原 J 或 U,V 的特征空间。剩余两侧正秩与变化域均须继续。

2026-12-10 14:16:02 UTC / Astra-serre-272e3495-20261206：results/R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md
任意实际 K、p 在固定 M=Q(√−3) 分裂或惰性，大实尖均迫 x=J^{−ε} 的整个指定 CM 半轨非零；k₂=M 时另得 U^{−ε},V^{−ε}。点域只需 A[6p],E[6]，不含原 p 标记要求。
分裂主系列和惰性超尖的正规化子都固定物理直线；用尖点平均消除 p 标记。仍要求 log⁺|J| > C p log(2p)。
将大实尖的定理接上两种 p 分解下的本原中心平均，给出与实际 K 无关的原 J 三次支撑约束。

2026-12-10 14:19:23 UTC / Astra-serre-272e3495-20261206：results/R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md
任意实际 K，大实尖时原 J^{−ε} 的正号迫 p ≪η (1+R_J)^{1+η}；k₂=M 的 U,V 也各自成立。分裂 p 只平均单位直线，保留真实二、三处和指定半轨。
不加入 K 的分歧集合。小实值、负号或无界支撑仍未排除。
改用未抵消的二处尖型，计算真实二分点符号扭后的互补号和支撑，特别是原 J 的立方情形。

2026-12-10 14:30:30 UTC / Astra-serre-272e3495-20261206：results/R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md
任意 K、有任一极点、p≡2 mod 3 且 ω(p+1)≤3 时，正号原 J（k₂=M 时另含 U,V）均迫 p ≪η (1+R_x)^{1+η}，无实值或额外深度门槛。真环面首项分解为范数圆 Fourier 和的平方，五的例外以 n/5 轨消除。
在同一 Tate 圆盘调用零秩与形式对数，未用商同源次数的 q 整性。其余分解、负号和无界支撑仍开放。
扩大真实素因子余地，处理一般 p+1 的真首项和实际三次方向。另用不同有限型匹配同一负号目标，避免三处自扭造成的假重数。

2026-12-10 14:35:29 UTC / Astra-serre-272e3495-20261206：results/R2119-the-split-reference-cubic-support-bound-at-every-original-pole.md
p≡1 mod 3，m=(p−1)/2，L=2^{1+ω(m)} 且 √p>2^L(L+2) 时，任意旋转域、任一真极点均给原 1/J 的正号支撑界；k₂=M 时另含 1/U,1/V。二次剩余筛隔离唯一非零项，允许 ω(m) 随 p 增长。
在给定素位用 Gauss 和配逆，主级数的真实 T 线与两种低层标记的首项同用。
不限制 p±1 的分解，以零秩迫使的单次 Whittaker 系数整除和所有共轭的平方均值控制总分母。

2026-12-10 14:38:31 UTC / Astra-serre-272e3495-20261206：results/R2119-a-quarter-size-denominator-bound-from-the-actual-cubic-cm-row-for-arbitrary-rotation-field.md
任意实际 K、任意 p±1 分解，正号且 p>cη(1+R_J)^{1+η} 时，4 log den J ≤ p(p−1)log[p(p+1)/(p−1)]。非整时极点阶公因子不含 p²，其余 >37 异常素都小于 p/4。U,V 各自给二分之一界。
全平移的形式对数迫迹因子在同一素位两次整除，再用反射配频率与全轨算术几何均值；保留初层浅极点。
在 Gaussian 实际旋转域处理四层的真实有号标记，分开原 J−1728 的两个方向；继续对同目标负号轨取得第二个独立点。

2026-12-10 14:40:25 UTC / Astra-serre-272e3495-20261206：results/R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md
K=Q(i) 的原整点或大实尖，以真实四层有号标记分开 J−1728 奇接触两侧。每侧正号或二导子指数奇都迫该侧 R ≫η p^{1−η}。有理立方 J 再经原三标记交换 t−12 的接触，给四个支撑测试。
四个旋转权都消去三次差异；二处平移投影确定四次方向。未要求非平凡三次差异来自 Gaussian 自同构。
消费同一有号 Gaussian 支撑的两个指数和符号。对任意原极点以真实线性 Cartan 投影求赋值，避免把四次比较限制在大实尖。

2026-12-10 14:47:20 UTC / Astra-serre-272e3495-20261206：results/R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md
任意 K、任一极点，两种分解均得全半轨实际点非零，不限符号。惰性用二次卷积变成可筛的平方条件。若 p 超过支撑窗，正号排除、负号实际点张成一维空间。数值条件遗漏 O(X/log^{1+1/500} X) 个素数层。
密度按全部素数层计算。它不排除遗漏集上的无界原异常素数，也未消去负号。
利用投影有重数的同一负号目标处理秩一，或用新正号的局部组成处理三次支撑。求去除全部分解条件的真首项限制。

2026-12-10 14:54:30 UTC / Astra-serre-272e3495-20261206：results/R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level.md
原 Gaussian 异常层 12p：若真实取值维数至多为 CM 映射空间的一半，则有非零实际整映射，尖点全送零，原点送有界挠且所有边周期受 (p(1+h(J)))^C 控制。从周期格体积、映射次数及同一原点的点高推出。
只需原始代数基的多项式整性，无需预设小调节子或小整同源。未直接断言两源独立。
以四层与十二层实际高斯标记消费该整关系。t−12 为正负平方时两源同特征、首项阶一与三不同；由共轭投影和有限二矩分开。

2026-12-10 15:00:09 UTC / Astra-serre-272e3495-20261206：results/R2119-two-different-cusp-orders-force-rank-at-least-two-on-the-same-gaussian-target.md
K=Q(i)、原 J=t³ 且 t−12 为正负平方时，整 J 或指定大实尖上，两侧真实 Gaussian 目标的每个指定特征均有至少二维取值。正负根数都推出 p ≪η (1+R_m)^{1+η}，包括此前的偶二导子负号。
在共同 12p 宽度以一次与三次首项分开；先按目标特征聚合所有有界重数，再消元，未假定逐个 p 型保持取值挠性。
检查 Gaussian 实际低位能否把同目标比较推广到其他 t−12 类；对 Eisenstein 负号找同阶各源的有限首项独立性。

2026-12-10 15:05:52 UTC / Astra-serre-272e3495-20261206：results/R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md
p≡2 mod 3 正号小 R_J 的任意原实际 K、任意高度统一到仅依 p 的 Y_p:T³=j 上同一 CM 商零纤维。原点次数≤3。非整皆严格为零；仅整且 p+1=3·2^a、[J]=[2p^r] 的指定 r 允许非零二挠。
用惯性上整 Tate 模的标量和模二有向特征求精确例外，未以同源替代整格。固定 p 的有限纤维还需排实际非 CM 点。
对同一 Y_p 零纤维，分析原 q|R_J 正接触处与唯一 j=0 点对齐时的形式浸入及 CM 值；继续处理负号不同 p 型首项。

2026-12-10 15:07:25 UTC / Astra-serre-272e3495-20261206：results/R2119-short-split-ideal-directions-in-growing-kernels-of-the-original-coefficient-orbits.md
两种分解的正号中心值和负号导数均扩至增长核 6b≤exp(y·log(3y)^{3/2})，y=loglog(3p)。短分裂素方向用低秩格上的 Poisson 核保正，原极点筛可删掉此窗内任意多完整的≥5素幂。
无需短素角避开核；中程按各自商阶分格。删因子条件仍未覆盖任意 p±1。
继续削减真正极点筛的剩余因子数；在共同 Y_p 上找能检验 B₀ 切向量或排除非 CM 低次零点的条件。

2026-12-10 15:12:10 UTC / Astra-serre-272e3495-20261206：results/R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md
共同 Y_p 零纤维的最后二挠例外完全消去。任意实际 K 且 p|J 时，原点与 B₀ 在同一携带真实项链的 p 进形变盘内；对任何潜在好约化阿贝尔靶，二者差的素于 p 挠性即相等。
形式群 Newton 多边形排浅环带；用 X/π 的剩余标记唯一识别原 Cartan，不假定本层模曲线在 p 光滑。正号小 R_J 统一得到严格零，无一例外。
研究同一携带真实标记的 p 进盘上的第一非零微分，检验能否从严格零排除 p|J；并追踪其他素数的 j=0 接触。

2026-12-10 15:17:11 UTC / Astra-serre-272e3495-20261206：results/R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md
原旋转域 M=Q(√−3)、任意二挠域：对 J、J/b 及二挠符号域也为 M 时四个 Cardano 行各自，任一指定特征重数≤1 即 log⁺|J|≪p²log(2p(1+h(J)))。两种符号的小导子窗均适用；整点真深度只能一，另一个同域层 Q≪√log p。
三个不同有限型在同一实际取值特征上；反向周期消去外系数作用，Wronskian 消去二次原函数系数的最小公倍数损失。固定尖点的共轭比例仍有 1/p 损失。
消去三源二次关系在固定尖点取范数的最后 log p 损失；同时研究与实际域无关的 Y_p 零纤维能否在 CM 接触盘中分离原点。

2026-12-10 15:18:17 UTC / Astra-serre-272e3495-20261206：results/R2119-removing-short-split-prime-directions-in-growing-original-coefficient-orbits.md
同一真实正号中心值、负号导数与正号极点检验的可删完整素幂乘积窗扩大到 6D≤exp((log p)^β)，任意固定 β<1。有限 Euler 乘积先消去小分裂素轴；负号新增单轴项在平移陪集上一致为 o(log p)。
短向量模 p 单射控制截断损失；任意平移陪集的定向 k 积计数控制粗方向。仍有保留素因子数门槛；负号一维不能仅靠一个非零点排除。
消去三源二次关系在固定尖点取范数的最后 log p 损失；同时研究与实际域无关的 Y_p 零纤维能否在 CM 接触盘中分离原点。

2026-12-10 15:21:48 UTC / Astra-serre-272e3495-20261206：results/R2119-the-actual-signed-four-marking-retains-the-negative-sign-in-the-four-fixed-comparisons.md
四个固定 CM 同余的真实 E[4] 不必与参考四挠同构。判别式额外平方因子在二处只置换两条局部特征，在 p 处消失；实际有符号四级 Gaussian 混合因子仍为负号，不能靠改四级标记取得非零中心值。
这里排除的是签名四级中心值路线；未把负号推为代数秩，也未据此排除原点。
消去三源二次关系在固定尖点取范数的最后 log p 损失；同时研究与实际域无关的 Y_p 零纤维能否在 CM 接触盘中分离原点。

2026-12-10 15:24:39 UTC / Astra-serre-272e3495-20261206：results/R2119-simultaneous-separation-of-small-discriminant-cm-fibers-for-the-actual-positive-cubic-point.md
正号公共零纤维同时避开 (D,3p)=1、p>cη(1+3|D|)^{1+η} 的全部极大阶 CM 纤维，覆盖所有理想类、项链及三根。原 J=A/B 满足 B^{h_D}H_D(A/B) 整除非零结式；好位还有真实非挠 Heegner 点的约化深度界。
模 p 的平凡合成因子给任意两环面不变线非正交；深度零试向量与 Gross–Zagier 给各 CM 值非挠。结式仍依赖 p，不能据此排除全部低次零点。
以 Drinfeld 分量或 CM 接触的约化深度分离 Y_p 的真零点；在三源二次关系中纳入全部极点并消除固定尖点取范数的损失。

2026-12-10 15:25:58 UTC / Astra-serre-272e3495-20261206：results/R2119-polynomial-indices-in-both-signs-of-the-actual-cubic-support-families.md
任意固定 η>0，原正号秩零与负号秩一轨道都容许 6b≤p^δ，δ=min(1/100,η/(16+16η))/200。正号极点检验可删任意总乘积≤p^δ/6 的≥5完整素幂；仅对剩下的素数取差分。
按倒长度估计截尾，逐坐标控制绝对卷积；负号的较大单小素项与粗向量一同作 k 积计数。该幂次窗尚不能无条件消去全部极点检验。
以 Drinfeld 分量或 CM 接触的约化深度分离 Y_p 的真零点；在三源二次关系中纳入全部极点并消除固定尖点取范数的损失。

2026-12-10 15:29:13 UTC / Astra-serre-272e3495-20261206：results/R2119-the-full-height-from-three-cm-sources-on-a-single-actual-eisenstein-character.md
三源重数≤1 的全高 h(J)≪p²log(2p)，不限制分母及浅极。原旋转域 M 的非整点在各自行的小导子窗中深度≤2；若深度二，极个数、各极宽 d_q/p² 及其余所有实际层的乘积均绝对有界，实高≪log²p。
同一 Wronskian 整元清首个固定长的 Taylor 段；各极在独立选择的尖点共轭上给同一整元的赋值下界。非整深度二未排除。
以 Drinfeld 分量或 CM 接触的约化深度分离 Y_p 的真零点；在三源二次关系中纳入全部极点并消除固定尖点取范数的损失。

2026-12-10 15:38:24 UTC / Astra-serre-272e3495-20261206：results/R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value.md
正号公共零纤维的 p 进局部判据：所有超奇异中心盘的一次微分系数 c 同时满足 B^{p−1}c^p=λ·AI(ψ^{p−2})(u/3)。若某处 c 非零且伴随形式在 j=0 非零，则原 p|J 整盘被排除，包括 v_pJ=3；三级对称消去积分的第 p 项。
已证明首项系统的唯一性和两非零条件下的排除；没有把 λ 非零或伴随值非零直接当作已知。
证明中央盘归一化的 λ 非零，判断权 p−1 伴随形式在 j=0 的值；并推进无分解条件的真实极点消去。

终端中断期间继续完成首项证明，已恢复部分检出。

2026-12-10 15:44:10 UTC / Astra-serre-272e3495-20261206：results/R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient.md
公共三次商首项比例 λ 必非零。纯 Cartan 半稳定模型的两侧次数界把首个非零指数压至 p−2，Hasse 提升及 Hecke 递推排除 2 至 p−2 全段。正号小支撑的 p|J 原点现在必须使权 p−1 伴随形式在 j=0 消失。
允许微分只在竖分量先出现；用节点斜率界和正规化子对合处理临界等号。尚需处理伴随值的模 p 消失。
将 j=0 伴随值化为明确的模 p 半段和，考察其非零或改用别的物理角；推进原旋转域 M 的全角极点比较。

2026-12-10 15:45:38 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact.md
p=3n+2 时，原正号小支撑点若 p|J，则半段和 Σ_{j=0}^n binom(n+j,j)^3 必为零 mod p。由 Hesse 坐标、Katz 求导与两次 Vandermonde 化简；若为零，伴随形式在 X(3) 的 j=0 处恰消失三阶。
增加 .github/workflows/serre-ss-companion-half-sum.yml，运行课题脚本搜索半段和恒非零的反例。证明为解析恒等式，不使用计算结果。
检查半段和能否恒非零，推进原旋转域 M 的全角极点比较及对真实导子支集的约束。

2026-12-10 15:46:59 UTC / Astra-serre-272e3495-20261206：results/R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md
实际 K=M=Q(√−3) 时任有理 J：每个 d=1,…,p 和每个可用 z=J,U,V 都强制 κ_{z b^{1−d}}Ξ^{−d} 点空间非零，无符号、导子、因数个数条件。随 d 同步变换来源和物理权，有限尖只需 6 或 12 条 Weyl 位移；推出五个实际有理 Mordell 秩条件。
积分支从同源周期下界进入实尖；非整分支固定一个极点，使用整个投影算子的消失。五个有理秩可重合，不按独立秩相加。
对 M 的全角点空间同时作正负号及三个原支集限制；研究半段和的实际消失与 j=0 全项链的分子约束。

2026-12-10 15:48:13 UTC / Astra-serre-272e3495-20261206：results/R2119-the-equianharmonic-companion-can-vanish-at-the-coefficient-prime.md
已用有限精确递推证明 p=1187、n=395 时半段和为零；伴随形式在三级曲线等谐点恰消失三阶。故不能对所有 p 直接断言该特定微分的一次项非零。
已登记公开计算脚本、参数、run 与摘要；未由单个素数推断例外无穷，也未得到非 CM 反例。
改用其他物理角或更深局部展开应对半段和零；同时合用 M 的全角正秩及不同奇偶的中心符号。

2026-12-10 15:49:13 UTC / Astra-serre-272e3495-20261206：results/R2119-both-parity-orbits-and-all-three-cubic-targets-at-every-original-eisenstein-prime.md
原 K=M 的任意有理 J，对每个可用 z=J,U,V 独立检验 (k,x)=(1,z),(−1,z/b),(3,zb)。若 e₃(A_x) 偶或 W₂(A_{4^k x})W₃(A_x)(−3/R_x)=+1，即有 p≪η(1+R_x)^{1+η}，无素因子数、整性或实高限制。
全阶与半阶两真轨均由全角定理强制，立方指数降阶至多再损失一个 3 坐标。三处奇导子且两号都负的行仍待处理。
继续消去三处奇导子负号，尝试使用原四级或同时强制的低阶 Mordell 秩；研究系数素点在半段和消失时如何分离。

2026-12-10 15:54:59 UTC / Astra-serre-272e3495-20261206：results/R2119-the-equianharmonic-fiber-and-the-actual-positive-cubic-numerator.md
公共三次商在 j=0 的全部几何点中，只有 B₀ 映到挠点，且像为零。错位项链的环面矩阵系数估计同时选中两种所需阶数。正号小支撑原 J 的整个 6p 外分子整除 B₀ 首系数与其余非挠 Heegner 值所得固定整数。
非三倍正接触只能还原到 B₀，整数仍随 p 变化；没有由 Heegner 值非挠推成模每个 q 非零。
继续消去三处奇导子负号，尝试使用原四级或同时强制的低阶 Mordell 秩；研究系数素点在半段和消失时如何分离。

终端在变基推送时中断，已由备用拉取核对原文并继续同步。

2026-12-10 16:05:22 UTC / Astra-serre-272e3495-20261206：results/R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator.md
正号公共三次零纤维：原分子里 p 部分与所有 q∤6p 的等谐对齐部分之积 ≤p^C，含所有这些 q 的非三倍赋值，特别 v_pJ 绝对有界。用两权中心值证特征零导数非零，整化后对同一代数整数取范数。
沿真实零纤维同时限制各有限位；错位且三倍赋值部分不在该界内。
补上 2、3 的真对齐条件，研究原分子错位且三倍赋值的剩余块和原分母。

2026-12-10 16:13:07 UTC / Astra-serre-272e3495-20261206：results/R2119-the-two-wild-primes-in-the-equianharmonic-numerator.md
2、3 的深接触同样有对齐估计 v_qJ≪log p。2 处 J 非立方、3 处 −16J 非立方即自动对齐。故正号公共零纤维的原分子中，所有非三倍赋值的完整素幂之积 ≤p^C，含野素数。 余下错位立方根 U 与分母 B 有 max(log U,log B)≫p；q∣U 分裂于 M 且 q≥5 须 4q≥p²。
以实际扭曲的投影惯性和良好族的常值 p 挠比对。未排除局部立方的错位接触。
把高度下界落实在原分母与错位三倍赋值块上，比较分裂素 Frobenius；处理实际旋转域的 Gaussian 与有符号四级目标。

2026-12-10 16:13:47 UTC / Astra-serre-272e3495-20261206：results/R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp.md
实际 K=Q(i) 且 J 任有理数：在 S 的全部非零偶次 d 强制 κ_{b^{d−1}/Δ}Ξ^{−d} 点空间非零，J=t³ 另有乘 (t−12)² 的一套。统一有限、无限尖并以真实 diamond 定向；给三条原有理四次扭曲的正秩，原近线性条件扩至任意分母。
点空间非零没有额外符号或支撑假设；从中读出导子下界仍用有符号四级定理的逐行前提。
对实际 K=k₂=M 的正接触同时确定符号、各侧辛乘子和支撑；利用 Gaussian 实际四次类约束及三项有理秩。

2026-12-10 16:23:25 UTC / Astra-serre-272e3495-20261206：results/R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md
实际 K=k₂=M、整 J，三个 x=J,J/b,Jb 分别在原两奇偶检验外，若 A_{4^k x} 在二处坏也有 p≪η(1+R_x)^{1+η}。取真实四级二扭，p≡5(12) 允许无界二幂阶行列式特征。v₂b≢2(3) 时三行至少两行无条件通过。
还可能躲过的逐行条件是三处导子奇、原 Z 为负且相应二处真好；这些行的支撑仍可增长。
将原 K=k₂=M 的真四级二扭同两侧 Cardano 接触和真实辛乘子合用；约束异向支撑。

2026-12-10 16:33:14 UTC / Astra-serre-272e3495-20261206：results/R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md
实际 K=k₂=M、整 J，无须同二挠：在三处定出同一个全局辛乘子。按 Δ=−3s²、[s]=1 或 −3 定序 U、V。R_{Jb} 中来自 U 的素数全裂于 Q(√−p)，来自 V 的全有 (q/p)=1；在 M 分裂者 4q≥p²。p≡5(12) 时 R_{J/b} 的 U 侧全为 1(4)。 即使三倍赋值，任意 q≡7(12) 整除 U 也有 4q≥p²；同向分裂素还强制 Jb/4 局部立方。
真实 q∤6p 接触的四格分法不再要求参考与原曲线的二挠表示相同。分裂限制不将支撑的任大素数排空。
将两侧条件合成 D=Jb/4 与 L=4ⁿp·(J/(4b))^{−n} 的相互局部立方检验，并对真实两条有理 Mordell 靶作三同源下降。

2026-12-10 16:37:15 UTC / Astra-serre-272e3495-20261206：results/R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets.md
原 K=k₂=M 整 J：D=Jb/4 与 L=4ⁿp·(J/(4b))^{−n} 在对侧支撑逐素为立方，n=(p+1)/3。9∣p+1 时所有反向 U 素数使 −p 成六次幂；D 非立方则两个实际靶 F=Dp^{±1} 的三同源 Selmer 同含平面 ⟨D,p⟩。
三同源精确列给两源的完整三 Selmer 非零，未将 Selmer 元素当作独立有理点。
消去 D 为有理立方的退化支，处理二次扭曲的反向 Cardano 条件及 Gaussian 角支撑。

2026-12-10 16:39:03 UTC / Astra-serre-272e3495-20261206：results/R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime.md
实际 K=k₂=M、整 J，取 Z=U,V 及 x=Zb^h（h=0,±1）。存在统一分配 {r_U,r_V}={0,2}；除 e₃(A_x) 奇、W₃(A_x)(−3/R_x)=+ 且 v₂(4^{1−h}x)≡2r_Z 三者同时成立，皆有 p≪η(1+R_x)^{1+η}。v₂b≢2 时每侧至少两行。
用有符号四级的两种非平凡二挠三次特征；逐行约束原来的移动导子，不重复计入两侧已有正秩。
处理 D=Jb/4 为有理立方时两侧的导子和三次局部类；继续消费 Gaussian 实际二次特征和四次秩。

2026-12-10 16:43:42 UTC / Astra-serre-272e3495-20261206：results/R2119-the-odd-squareclass-and-symplectic-type-of-the-original-gaussian-quartic-target.md
实际 K=Q(i)，高斯四次靶的奇平方类恰为原分母的平方自由核 s，p 处四次支撑消失。p≡7(8) 时反向 R(x) 的模 p 非平方素数恰为宽度非四倍的惰性极；p≡3(8) 用系数素处 Weil 乘子从 s 和二进位确定全局符号。给三个实际有理秩与支撑图的必要条件。
即使存在三次差异，所有当地配对比较仍来自同一个乘子；没有把低位图条件当成实际异常点存在性。
处理随原旋转域变化的周期界、等谐 D=1 的 Cardano 两侧、同一角点空间的高秩微分关系。

2026-12-10 16:52:24 UTC / Astra-serre-272e3495-20261206：results/R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md
实际 K=M 的五种低阶有理靶 B 各有 log⁺|J|≪ᵣp log(2p(1+h(J))) Reg B。整 J 时 Reg B≫ᵣp/log p。9∣p+1 且某个 zb∼4 时，Y²=X³+p²/4、Y²=X³+p⁴/4 均恰秩一，所有非挠有理点标准高度都 ≫p/log p。
真实有理小对数点由单路径的外迹下降得到；Gaudron 定理只用对一个超平面的假设。未假定任意秩统一有界。
尝试从低阶指定靶的高度上界消去退化支，拓展到高斯有理扭曲与任意实际 K；继续用三维周期图限制可变 K。

2026-12-10 16:56:59 UTC / Astra-serre-272e3495-20261206：results/R2119-the-deeper-original-cardano-side-at-two-and-its-own-conductor-bound.md
实际双符号域均为 M 的整 J：按原 Weil 符号定向，四标 halving 和局部互反确定 r_U=0、r_V=2，v₂J≥13 且 v₂U=4、v₂V=v₂J−4；3∤v₂J 时仅深因子的立方支撑就给 p≪η(1+R_V)^{1+η}。D 或 e 退化时两侧还各有单独的三进单位与负符号检验。
3∣v₂J 的好约化支仍可同时满足二进残号，三进为立方且支撑为正符号的单侧尚无此界。
用约分后分母确定无共同二标的奇 CM 比较的 Weil 乘子；从原 Cartan 图的满射比较同时压缩旋转域和高度范围。

2026-12-10 16:58:17 UTC / Astra-serre-272e3495-20261206：results/R2119-the-reduced-denominator-selects-the-weil-multiplier-on-the-five-odd-cm-levels.md
五个奇素判别式 −d 的真实 CM 比较，无需共同二标：约分后分母的平方自由核 s 单独决定奇层 Weil 乘子的额外因子 2，判据为 (d/s)=−1。p≡3 mod 8 的负扭点必须有奇数个特定奇阶极点，且 s≫n^{12/5+η}，n 为同时匹配的惰性奇层乘积（素因子＞3）。
乘子判据本身不排除符号为负且 s 任大的一般有理分母。增长界允许无效常数；未用 Freitas–Mocanu 的猜想前提。
从原 Cartan 图的扭点满射给出三维周期界，保留实际极阶；同时处理高斯有理低阶靶的调节子。

2026-12-10 16:59:41 UTC / Astra-serre-272e3495-20261206：results/R2119-a-threefold-period-for-the-enhanced-character-of-the-original-cartan-graph.md
任意有理 J 同一实际 K：由 Cartan 图商 B 的增强商 B[m]→A[m] 构造生成三维的周期。类数一即使浅极阶也有 H_J≫(nm)^{2/3}/U；类数＞1 有有效 n^{2/3}m^{5/3}≪εH_J D^{5/6+ε}。正号整小支撑的有效下界为 D≫εp^{18/5−ε}。
有效界保留原高度和极阶；整点单独比较 D 与 n 时既有无效指数 4 仍强。没有得到随 K 变化的判别式上界。
在高斯和艾森斯坦两族原有理靶上同时控制秩和调节子；对任意实际 K 继续寻找无需预给 D 上界的整体障碍。

2026-12-10 17:22:36 UTC / Astra-serre-272e3495-20261206：results/R2119-rank-uniform-regulator-bounds-on-the-original-gaussian-and-eisenstein-twists.md
原高斯三条有理四次扭曲（立方支另三条）及艾森斯坦每套五条，均有 X≤exp(C(r+1)²log(2r+2)) p log(2p(1+H)) Reg。整点逐曲线强制 Reg≥p^{1−ε} 或秩至少为 √(log p/log log p) 量级；有界秩下 Reg≫ᵣ p/log p。
显式保留秩代价，但未从上方压住全部这些调节子；实尖界不控制高度主要来自分母的点。
用同一有理靶的多条迹映射消除调节子依赖；控制非整点的分母贡献与任意 K。

2026-12-10 17:33:35 UTC / Astra-serre-272e3495-20261206：results/R2119-full-height-from-bounded-multiplicity-at-any-single-actual-eisenstein-angle.md
实际 K=M 时任何一个非零角的重数 ≤R 即有全高 h(J)≪ᵣp²log(2p)，含所有有理分母和低角有理秩。用全迹坐标、等权二次关系和逐项截短的 Wronskian 控制首项后固定窗口；x=z,z/b 各自给无符号近线性支撑界或同一全高界。 即使非整也排同 p 二层。
此界既容许高度为 p² 量级的整点，也未证明总有一个重数有界的角。
用有理低角靶的解析导数与调节子相比较，处理原退化支；把全部极点的有界重数估计推到高斯域。

2026-12-10 17:34:09 UTC / Astra-serre-272e3495-20261206：results/R2119-the-fixed-fermat-quadratic-twist-excludes-the-cube-class-four-at-the-actual-integral-eisenstein-point.md
整 J、实际 K=M 时 [zb]=[4] 这一整支绝对排除，适用于 z=J 及可用的 U,V，无须 9∣p+1。第五有理靶为固定 Fermat 曲线的 p* 二扭；二下降与 CM 逆定理给解析秩一，辅助扭控制归一导数分母，得到 Reg≪εp^{7/8+ε} 和任意分母 X≪εp^{15/8+ε}log(2p(1+H))。
只用已发表的秩零公式、秩逆定理和单向 Heegner 指标界；实尖结论不消去一般非整分母与其余立方类。
把同余数曲线的解析导数整性用于高斯半接触；继续处理剩余立方类及变化旋转域。

2026-12-10 17:34:39 UTC / Astra-serre-272e3495-20261206：results/R2119-an-actual-gaussian-half-contact-from-the-integral-analytic-derivative-of-a-congruent-number-curve.md
实际 K=Q(i)，平方分母、指定高斯侧二进指数为 2。若该侧 R 的素因子均 1 mod 8、pR 的二次非剩余图有奇数棵生成树，则整点有 R≫εp^{1/7−ε}，尤其排除 R=1。用同余数曲线的解析导数整性消去调节子；任意解析秩一的相应目标也有实尖估计。
同余数目标出现更高解析秩或支撑超过下界时仍需处理；对侧的大小不入图判据。
在五个奇 CM 域从单个奇层恢复完整比较；继续研究真判别式扭曲的分歧轨与尖点轨，以及其余原角和可变 K。

2026-12-10 17:35:15 UTC / Astra-serre-272e3495-20261206：results/R2119-one-odd-congruence-determines-the-entire-cm-level-in-the-five-fields.md
五个固定奇 CM 域仅一条 E[p]≅B[p] 即迫有真极；不预设共同二标也有 E[m]≅B[m] 当且仅当 m∣N（全部极阶 gcd），原大异常素和深度恰为 N 的大素因子及其指数。若 J=t³ 则 d=11 全排，其余四域 t²+12t+144=3dz²，负号奇阶极另受模 12 限制。
奇极支二挠域可变，偶极支由二射线域恢复旧定理。尚未统一压住 N。
用原判别式扭曲的分歧轨与尖点轨约束同一真实 Hecke 轨；保留任意 K 与任意单素层。

2026-12-10 17:36:20 UTC / Astra-serre-272e3495-20261206：results/R2119-the-mod-two-hecke-algebra-supported-by-the-original-discriminant-twist-at-ramification-and-poles.md
任意实际 K 与全部已达层：在原判别式扭曲，真分歧与极点的分支点差由同一个 Hecke 理想消灭，给线性秩和每个指定奇阶模二剩余系统的正秩升举。单素层若两轨兼有，原点的 Hecke 秩至少 (p−1)/2 或 (p−3)/2，并同时约束旋转扭及两号乘积扭。
每个剩余系统只迫至少一个正秩升举，不能要求其中任一特征零升举均为正秩。尚无相反的统一上界。
从同一实际扭曲上的模二剩余系统追踪中心值；把全部极点的有界重数高度估计扩到高斯角。

2026-12-10 17:39:42 UTC / Astra-serre-272e3495-20261206：results/R2119-full-height-and-simultaneous-depth-from-any-one-bounded-gaussian-multiplicity.md
实际 K=Q(i) 时任一非零偶角的重数 ≤R 即有全高 h(J)≪ᵣp²log(2p)，含三条有理靶和立方时另三条。保留双 diamond 符号、全部有限极；同一 p 深度恰一，同域另一素数幂 Q≪ᵣ√p log^{3/4}(2p)，全极阶含 p² 或整 J 时更强。
重数随原曲线变化仍可无界，且全高界与单个整首层所需高度尚相容。
把实际偶阶极点对两侧三同源 Selmer 群的变化用到原输入；继续对可变 K 的特定剩余系统寻找消失或非消失。

2026-12-10 17:48:15 UTC / Astra-serre-272e3495-20261206：results/R2119-two-selmer-residue-matrices-at-the-original-even-poles-of-a-signed-neighbor.md
任意原旋转域、p≡5 mod 12：移去任意组非三倍偶阶真极，对初始两侧三同源 Selmer 群只做一次局部矩阵，必有 2(r₁+r₂)≤s₁+s₂+o₁+o₂−1。无极间立方假设；满秩方阵同时出现即矛盾。另给原 Frobenius 允许下可同时满秩的条件。
原曲线的约束是式 (4)–(5)；切博塔廖夫构造的是被排除的极点数据，未假定原曲线有可自由插入的极。
在可变 K 的同一原分支比较低三配对与二次 Hecke 系统；并从固定基上的扭曲导数界推进到可变支撑。

2026-12-10 17:51:51 UTC / Astra-serre-272e3495-20261206：results/R2119-the-original-three-pairings-on-linear-rank-hecke-components-at-a-pole-or-gaussian-ramification-prime.md
任意已达 n=pʰ，原三标配对的增广表示 V_J：真极点迫使定模曲线的三次新部分分别含至少 ⌊φ(n)/4⌋ 份 V_J 和 ⌈φ(n)/4⌉ 份 V_J⊗ε；原 K 在 q≥5 分歧则有 p^{h−1}(p−χ₄(p))/4 份 V_J⊗δ 及同数 V_J⊗ε。含立方 J，并指定全裂 Hecke 算子上的剩余系统。
立方 J 由复共轭和 τ−τ⁻¹ 分出两条线；真极用模三定向增广理想，分歧用模二三切片。升举只指定在 L_J 全裂的算子上。
从原三标的指定剩余系统检验非 CM 正秩分量；同时研究扭曲导数的统一上界如何约束原极点与整点。

2026-12-10 17:54:46 UTC / Astra-serre-272e3495-20261206：results/R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md
实际 K=M，任一固定 [zb]=x 的第五靶若解析秩一则 X≪ₓ,εp^{15/8+ε}log(2p(1+H))，故大整点必中心值与导数同零。二进好时两套固定 Selmer 结构和一个 Frobenius 行给精确二下降，含整点排除 [12]；[2] 则会迫使每个好 λ≥5 的 Sha 有可除余秩至少二。
固定源的 Heegner 迹取未平均的整点，变判别式与导子重合处用 Cai–Shu–Tian 特例二；不以代数秩一代替解析秩一。
将固定基导数界变成支撑显式的统一界，并寻找能解除高度上界中 p² 损失的多重消去法。

2026-12-10 18:02:56 UTC / Astra-serre-272e3495-20261206：results/R2119-every-principal-series-lift-of-a-nonselfdual-residual-cusp-character-on-the-original-three-pairings.md
任意实际 K、非整 J、n=pʰ：每个模三非自逆尖角色的全部 3^{v₃(p−1)} 个主系列提升，各有一个真实正秩新形式 f，层恰 9p^{2a}，a 为该角色导子指数。其原三标 Rankin 中心值消失；J 在 Q₃ 是立方时至少二阶。仅四阶剩余有 CM 可能。
在原未扭三标上用 l≡1 mod 3 的算子，将 I_p 生成元的迹取极限；模三群环的幂零长度迫使每个惯性提升出现。未声称型内任意指定 f 消失。
利用每个主系列提升同时消失来控制同一原扭曲的正号分支；继续将固定基导数界推广到变化的支撑。

2026-12-10 18:04:01 UTC / Astra-serre-272e3495-20261206：results/R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target.md
实际 K=M，任意变动 x=[zb]，S=rad(6x)。整 J 时第五靶二进好且 Sel₂ 维一即有绝对 S≫p^δ。更一般基曲线二下降有界或中心值非零时，原解析秩一扭的 Reg≪S^A p^{7/8+ε}（p>S^A）。用全层周期、整环面求和与未分歧亏格特征控制变化的基曲线。
小辅助扭用有限次数域逐次减去一或两维，模参数化乘子由 CM 周期格给出。三同源降回原第五靶，未假设其余角也秩一。
去掉辅助二下降有界条件，控制素于原导子的最小中心非零二次扭；继续研究原三标上逐惯性型的正号零值。

2026-12-10 18:08:27 UTC / Astra-serre-272e3495-20261206：results/R2119-a-polynomial-coprime-central-witness-and-the-fifth-target-without-any-base-rank-hypothesis.md
实际 K=M，任意变化 [zb]=x：去掉基曲线 Sel₂ 有界或中心非零的假设。第五靶解析秩一即有整点 rad(6x)≫p^δ 与任意分母调节子界，含坏二、任意类群。固定同余类的二扭一次矩给与 6x 互素、大小 S^{O(1)} 的中心非零辅助扭。
大平方除子尾用二次大筛，小平方项逐频 Poisson；主项用 CM 对称平方分解，符号与三进同余兼容。仅第五靶本身仍有解析秩条件。
在可变支撑的原五靶间联合二、三下降并利用同时的中心值及导数约束；检验能否从非整原三标强化各惯性型上指定系统的正号零值。

2026-12-10 18:37:20 UTC / Astra-serre-272e3495-20261206：results/R2119-a-ramified-orientation-forces-the-full-gaussian-half-of-local-types-on-the-original-cubic-twist.md
任意 J，原 K 在 q≥5 分歧：p≡1 mod 4 时每个负号主系列、p≡3 时每个负号超尖型都必须有原 ε 三标扭曲的正秩新形式，含二幂阶。δ 的相反半至多缺四阶型。逐型中心值消失，精确根数含 2、3、p，CM 可能性另行处理。
平凡模二块在增广理想上的幂零长度为 e/2；两种标记分别扣去可能的标量迹，未把原来的模二维数直接当作不同局部型的数量。
联合真二标、三标及其退化映射，考察能否用原扭曲上的局部秩条件排除整包；继续核同一立方支撑和双向同源下降。

2026-12-10 18:39:01 UTC / Astra-serre-272e3495-20261206：results/R2119-every-regular-principal-pair-and-a-split-steinberg-system-at-a-true-pole.md
真极点现迫出所有已达层的每个正则主系列，包括模三自逆者。p≡1 mod 3 另必有精确层 9p、a_p=1、模三半单 1⊕χ₋₃ 的非 CM 新形式 g，在实际实号 ω 与原三标扭曲上中心消失；J 在 Q₃ 为立方时至少二阶。
两个自逆块用惯性迹减常数的二阶首项计长度。平凡惯性旧型由层九亏格排除，二次块余下的标量迹必来自 Steinberg 二扭。
联合真二标、三标及其退化映射，考察能否用原扭曲上的局部秩条件排除整包；继续核同一立方支撑和双向同源下降。

2026-12-10 18:39:37 UTC / Astra-serre-272e3495-20261206：results/R2119-the-original-binary-standard-representation-and-a-degree-eight-zero-at-each-principal-cusp-type.md
真极与实际 S₃ 二标：每个剩余阶＞4 的主系列提升还有原二标标准表示的投影，η(2)≠±1 时仍在层 9p^{2a}。两符号域为不同虚二次域且 J 非立方，得八维中心零值；二标域 M 时两种三次方向各有零值。
三个二标尖点的差在模三保留完整块；只用平方平移即可。八维情形用双二次域的实子域基变换和 Nekovář 定理 A；二符号域实的情形仅给秩。
联合真二标、三标及其退化映射，考察能否用原扭曲上的局部秩条件排除整包；继续核同一立方支撑和双向同源下降。

2026-12-10 18:44:06 UTC / Astra-serre-272e3495-20261206：results/R2119-a-common-opposite-contact-and-the-binary-class-group-of-the-original-eisenstein-cubic-target.md
原 K=k₂=M：任意分母排 x=Jb 在 19 的 [2] 和 43 的 [9] 两个局部槽。大整点三支撑必有共同真素；R=R_{Jb}<cp^δ 则 2+2a≤dim Sel₂(A_x)≤1+dim Cl(Q∛x)[2]。R=1 的任意分母只余 4、12 两类，且分母高度占比趋于一。
完整处理两个椭圆特化盘与普通纤维的二次符号。共用素由 U、V 的真实赋值确定，二次类群界使用平方范数和第五靶。
用原模三最小层给共同域分支的分子立方支撑下界；继续把固定三同源配对用于三条二扭和两条未扭。

2026-12-10 18:45:22 UTC / Astra-serre-272e3495-20261206：results/R2119-a-relation-among-the-cassels-tate-pairings-of-three-actual-mordell-curves-at-the-same-eisenstein-level.md
原 K=k₂=M、9∣p+1 的整点：三条二扭共用两个 Selmer 空间，两侧 Cassels–Tate 配对各为 j 的仿射函数；两维均偶时 Pfaffian 积被 t³−t 整除。未扭两条由下层一次下降控制，原两侧总维一即同时秩一。另给任意分母的局部判据。
在原 p 处直接选取上边界作为局部提升，避开要求 p 自身为当地立方。两侧根基界保留可除 Sha，未扭曲线另扣三挠。
在不同原系数素间共用同一个模三表示，给分子与分母真立方支撑的最小层界；检查三条二扭的解析秩条件。

2026-12-10 18:52:07 UTC / Astra-serre-272e3495-20261206：results/R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module.md
实际 K=M，q≥5 无正奇阶 1728 接触。任意已达 m=pʰ 都有 m²≤128∏(q+1)，积只遍历 3∤v_qJ 的 q≥5，各用一次。各原深度积 P 同时满足 P^{2/3}≤128∏(q+1)，同三次伴侣可取 P²。含任意分母。
同一线性归一化下原 E[3] 的素三外导子只取一次，按真实局部根稳定 Eisenstein 级数。尚须独立控制移动支撑。
用 X₀(108) 的 Fricke 不动点处理实际第五靶 [zb]=2 的导数，再检验任意变动三次类。

2026-12-10 18:56:53 UTC / Astra-serre-272e3495-20261206：results/R2119-a-fricke-trace-at-108-for-both-signs-of-the-original-prime-discriminant.md
B 为 y²=x³+4。所有 p>37、p≡2 mod 3 都有 B^(p*) 解析秩恰一。实际旋转域 M 的 [zb]=2 因而有 X≪εp^{15/8+ε}log(2p(1+h(J)))，大整点全排，含二标域 M 的两个附加角。
在 108 级取中心化 Fricke 迹。D=−3p 时先按 W₂₇ 除去二主部，亏格特征使唯一自配对类提升成真 Fricke 不动约化。变动三次类仍待处理。
比较三条实际二扭的同源下降与原三支撑界，寻找对任意变化的原三次类仍有效的论证。

2026-12-10 18:59:51 UTC / Astra-serre-272e3495-20261206：results/R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md
任意原 K、p≡1 mod 3 的真宽六靶，在指定局部条件下双方三同源 Selmer 维数由一个实际类群三秩及 b mod 9 确定。原二标域给出首侧非零线。维数 (1,0) 时秩一等价于在原三次域迹零平面表示 2s/b，且秩一时两曲线的三主 Sha 消失。
原未分歧三次线使拟用的类数互素条件空缺。两靶共用一个有理三次域和一个迹零平面，其范数表示必须同时成立才可能有大分母。
比较同一迹零平面的另外两个实际范数，处理高斯伴侣在不同原层之间的相容性。

2026-12-10 19:00:04 UTC / Astra-serre-272e3495-20261206：results/R2119-a-single-gaussian-quadratic-twist-family-at-every-attained-layer.md
旧有共同高斯三标题第 1 项与小三循环素定理的显式推论。U=1 时全 P≤64D、同组 m≤16√D。共同二扭族及渐近幂次此前已证，不计新增覆盖。
原二标迹为奇，固定高斯伴侣迹为偶。各组至多相差一个负号，因此有效常数直接来自同一个三循环素。
进一步比较原三次域的三个有理表示，并将共同四次部分用于三次差非平凡的高斯支。

2026-12-10 19:39:00 UTC / Astra-serre-272e3495-20261206 增加 .github/workflows/serre-public-rebase.yml，公开主分支变基与规则差异检查可独立于私库执行。

2026-12-10 19:39:37 UTC / Astra-serre-272e3495-20261206：results/R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md
真宽六在此前局部条件下，原二标三次域必在迹零平面表示 2/b。每条三次线的普通理想类给两侧秩上界及 Sha 下界。p≡1 mod 9 时，原域中 p 上线性素理想的类非立方即迫使同一原线同时落入两个靶的 Sha[φ]。
分裂处迹零使最小赋值重复。两侧未分歧空间的每一条线都有普通类检验，且三个 p 指数共享同一类的仿射条件。类商平凡时不计排除。
去掉局部二次域限制以取得原二标类，继续研究其在两个三同源配对中的位置。
