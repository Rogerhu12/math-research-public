# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-three_negative_integral_invariants_per_original_field-26b122ce216b.md](HANDOFF-archive-2026-12-09-before-three_negative_integral_invariants_per_original_field-26b122ce216b.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生曾在22:54和23:17恢复，23:26完成终端推送后再次离线；当前按根规则8用小文本接口及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：three_negative_integral_invariants_per_original_field

**R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field**（已证明）：[完整证明](results/R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field.md)。指定 $p\equiv5(12)$、$p\equiv2/5(9)$ 与 $[J]_3=[2p^j]$ 的整 $J<1728$ 全支，不限原 $K=\mathbf Q\sqrt{-d}$ 的分歧支撑。剔除 R2079 已排的 dyadic 4 行后，实镜像 $F=\mathbf Q\sqrt{3d}$ 的两种 dyadic 估值与真实虚单位给至多 $6|\mathrm{Cl}(F)[3]|$ 个原三次二分域候选。每域恰一理想 $I=\mathfrak l_2^2\mathfrak P_p^j$ 的迹零格范数式 $H=1$；其判别式负且被 p 整除，Delone–Nagell 的所有四/五解例外均被排，故每实际域至多三个 J、每对 $(p,d)$ 至多 $18|\mathrm{Cl}(F)[3]|$。实际域唯一≥5全歧素为 p，所以每域界跨 p 仍有效；$d=3$ 的两纯三次域只作完整列举，不重计旧排除。

逐项核读 R2102 原表与 R2079 精确 dyadic 行；证明包含任意实基本单位的 norm−1、普通 Cl[3] 的准确扭子数、S3×C2 唯一正规二阶核的实际二分域识别、二与p的全歧 Newton polygon、整范数格的 mod p 三步滤过与负判别式例外分类。Bennett Th1.3 p1509 原文已核。未将固定域/固定对的候选数当成所有变化域的绝对素数界。

本次实际同步：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

2026-12-10 00:11 UTC：原生临时克隆在负J稿 commit 90fd4bd6c75b12c24975417157ef5ab4107e2175 后、推送完成前离线；GitHub main 未含该文件已核。完整证明和五表已在会话缓存保留，run48414366706/job148778968604已再次实际pull --rebase，公私README均无变。本次按根规则8由GitHub小文本接口继续推送；原生恢复后只清理本会话已被该远程提交取代的未推分支。普通 regulator d414eedb已成功推送。

## 本次完成：all_actual_pole_orders_exact_deep_log

**R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines**（已证明）：[完整证明](results/R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines.md)。任意有理 J、实际 full-normalizer 项目域 F 和原 p 非二次好化类型，把全部真实极 q 的精确阶 m_q 与原 Tate 线同时保留。对主化原线理想的普通 p 进对数构造 C_q，得同一实际参数的严格恒等式 Z(T)=Σ_q(m_q/p)C_q；主化和单位选择均不改变该数。普通单位两权对数的 Brumer 独立性及已付首阶型计算给 Z′(0)≠0，从可计算 F 依赖半径起 Z/Z′(0) 为双射等距，故原深度和 T 由这个全极和唯一决定；固定全部分母与标记至多一个深 J，全极和零则无深解。包括 p|h_F、任意多浅极，不要求任何单个 C_q 非零。

逐项证明实际极在全部线标签上的除子、类数主化的选择独立性、普通单位 W 余项、首阶非零与显式 Gauss/Hensel 逆盘。没有对对数乘积使用 Brumer；阈值依赖实际 F，未给全变化域单位/类群界，未排全部浅层或孤立 p。

本次实际同步：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

2026-12-10 00:26 UTC：原生恢复。负J的旧未推90fd4bd6和中断工作树均已备份；只撤销本会话中断rebase及已被f5fe5da4取代的旧提交。实际pull至10580fe421e1db38d9964db01558e39b6e2e9a3e，根/题README无变；f5fe5da4及其完整证明确在主线。改为根目录稀疏索引（589 bytes）后继续原生逐条push。GitHub API当前限流不阻断终端工作。
终端补充回执：2026-12-10T00:27:57.599633+00:00 actual git pull --rebase；public 已读0686fd5c7ac4246a4eb62b32eb85c15313f64b66；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

## 本次完成：exact_cubic_cm_orders

**R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator**（已证明）：[完整证明](results/R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator.md)。原 p 的三/六型有限局部表中，两 faithful 权邻居对数的精确消失阶分别为1、2；四型两者都恰为1。证明用带原 p 标记的 CM 格形变、Kronecker 极限公式和显式 Hecke 角特征；Euler 乘积正性直接给所有单位允许阶的系数非零。故三/六型 R=Y_+/Y_- 的首项是非零 R₁T，普通单位调节子深盘中的 m 恰为1、R₀=0，达到该 p 依赖盘的原整 J 至多一个，且 t=v(A_+/A_-)−v(R₁)。

展开格匹配、面积归一化、纯形变导数、Epstein 延拓及 s=1 非消失；已核 Siegel 1961 Tata 讲义第一章§1定理1及 Δ 与 η²⁴ 的常数转换。所有 T 系数代数，复形变只证非零，未换原 p 或普通单位；全变化 F 的调节子界仍未付。

本次实际同步：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
终端补充回执：2026-12-10T00:28:55.266107+00:00 actual git pull --rebase；public 已读b6bccf8bc4ca19f113284f0270eadda7f40a33f9；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。
