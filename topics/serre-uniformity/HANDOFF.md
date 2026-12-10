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
