# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-weighted_joint_sign_steinberg_cusps-9f5b25e5de21.md](HANDOFF-archive-2026-12-09-before-weighted_joint_sign_steinberg_cusps-9f5b25e5de21.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生曾磁盘满并offline，22:01实际pull已恢复，当前以终端git push；GitHub小文本与actual-pull工作流保留作可用通道。新run48414366706恢复，旧run48167530304第50次startup_failure不再使用。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：weighted_joint_sign_steinberg_cusps

**R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps**（已证明）：[完整证明](results/R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps.md)。同一原曲线、任浅极保留集D及任a0∈A=Gal(H/Q)，令κ_U=∏_{q∈U}Frob_H(q)、M(a)=∏_{χ_s(a)=−1}s^{h_s}，所有真实St sign lifts同时给2^{e0}Σ_{U⊂D}(2M(a0κ_U)−1)≤I(L_D)/6。每个符号纤维都在原p^{h+1}非零，首单位项≥2M(a)−1；W_U将F_a精确换至F_{aκ_U}，全部对应cusps各自DVR正规化后累加，不要求最低π阶相同。此比只取AL核的2N−1界多计其余正项，仍依赖原导子及浅极。

核两种χ_p(a)的实际有限非零：外侧用FH上仍满W与trace pairing，内侧用G_H中rotation squares和唯一tracezero line；finite系数保同一原整数及Tate M|q+1，π最低价<b后才用首单位项。所有exact-divisor cusps宽Q的Q个平移贡献同一s_a，逐因子正规化使p|L也合法。没有使用任何平均秩或未证全局上界。

本次实际同步：run48414366706/job148699932711 actual git pull --rebase：公2026-12-09T21:57:12Z已读8ecf09273b25c109add581d04c2d70af2037e306，私2026-12-09T21:57:18Z已读f8d95d1f4fd3785d4f268b8bd58302f57dd18397；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 当前后续

St全型商及radical全层积已推a62e84384b027bdedffe912fde7fbd9c4418a72a，本次全部sign cusps已登记。height继续resonant selected-inert浅极的q²中间cusps真正首逃（v_p(q+1)>h），及omitted共振极在平方界自动零系数；未完成部分不得当定理。auxiliary两固定行外q乘积稿已推5b92d68cc3fb973356a3d3ced05dd5f0a1dd3669；首次原生push非快进后立即actual pull --rebase并推成功，根/题未变；同原标架3p/6p倍频尚在写。global专职全局，真图节点与固定theta低秩消费者f91f25f634e8aea895a13da1493975fc1dd9b697待登记，进一步canonical doubling双坐标独立另稿；都没有变化field的全局秩上界。三槽均显式gpt-6.2-astra/ultra。原完成标准保持。

## 本次完成：external_prime_product_fixed_cubic_rows

**R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows**（已证明）：[完整证明](results/R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md)。固定两原C行的同位共同理想下降到实cyclotomic域：e=k mod2、U=(E1−E2)/(ζp−ζp^{-1})^e整，脱p理想范数J|gcd(M_B,M_G)，每允许q的坏频率及深度正由各实素位min(vB,vU)计，避免rational norm跨位假阳性。Parseval给M_B<√e·p^{(p−5)/12}；原频率精确为Birch平方参数，Katz SL2的二次拉回及Sym^j/GOS/Weil界、正规化log级数再给logJ≤(p−5)logp/12−(p−1)/4+O(p^{3/4})及全p显式式(5)。排除所有超窗外q；窗内两原行同位单位仍未证明，不计原p绝对排除。

root核real/anti-real下降的整性、两个own-p精确指数、所有允许q在实域全裂与频率±配对；AM–GM范数指数逐项算清。已读Katz1987 Th17/19/Cor20/Rem21，平方pullback保持connected SL2，Sym^j的最高break≤3不随j增大，GOS给H_c1≤3(j+1)，log上界一侧正则化无需小共轭下界。先前p59结果只作实例，不扩扫描。

本次实际同步：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
终端补充回执：2026-12-09T22:03:20.255568+00:00 actual git pull --rebase；public 已读a38bd02452922f83508136ac8d26be8c54216201；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

## 本次完成：actual_cartan_nodes_and_uniform_rank

**2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion**（已证明）：[完整证明](notes/2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion.md)。同一原反等距Cartan图的genus2 Jacobian，经补同源u到E²：统一大p后像恰有p²−1个普通节点，全部非挠，{±节点}与原ker(u)\{0}/±真Galois等变，故其Kummer标记有同一实际Cartan域mod±的剩余域。Baker–Poonen+已刊GGK对C³差像deg≤768给三点torsion packet差阶的一致界，再由Merel和原K上椭圆子簇/商排三重与相切。任有限秩Γ内节点满足2#nodes≤c(2,2)^{1+rankΓ}，原标记张成秩≫logp；同域上各实际δ扭的秩和同受下界。变化域/节点秩没有上界，未排G1。另校正Gao–Gu的Q(i)-simple分支并保留其高度条件，三新预印本不作证明输入。

root已读Baker–Poonen Theorem2/Cor3、GGK Theorem1.1作者版及已刊条目、Merel开头corollary。核theorem-of-square度768、所有torsion tuple的Ueno排除、原K(T)绝对度≤2B与同源椭圆kernel/image；核theta交数2、无切线/三点及真实Cartan stabilizer。额外rank估计在自身principal theta deg2上应用，未对增长度像直接使用固定常数。单独修正显示公式$$；完整源边界保留。

本次实际同步：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

在队列中：height共振惰浅极真首逃blob96d478cae20a449dba6f08cef6851a4ef414f845已完整；每浅极cusp精确表75bba2205f636beb6f35ec1d20ffafb86a14f20b；带惰uniformizer的全W生成869ea3287922fbe305dd4b547a1ef36fe7348324。aux原3p/6p双width高度稿新版32b995c646a8e91f3bcc1b3adca428f458f773dc，global已校正非整旧r<p/12基线与整支原v_pJ依赖，未重计旧窗口。global节点低秩本次登记，canonical doubled双坐标/正交后续blob939cca7610ed55b4c346c67a9931ac0bf880267c单独核。所有输入依赖及实际G1缺口不变。
终端补充回执：2026-12-09T22:05:09.645813+00:00 actual git pull --rebase；public 已读23915928034c7680caa902942738f0d87e5ba78b；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。
