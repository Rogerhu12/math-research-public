# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1452-1a1ac8e3e1bf.md](notes/2026-12-08-handoff-before-R1452-1a1ac8e3e1bf.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1452：两有理点的水平Weil配对与原有限域符号的精确主阶

固定E225的两个独立有理点在完整辅助射线条件下具有满Kummer像。JLK原Robert determinant、高权整降层及BSS第一Fitting等式给两锚公式，无须除以被测辅助素的坐标；同一研究p的所有原q符号满足d_q²=C_p b_q²至统一有界精度损失。原p处双指数归一、反向tame生成元及严格群长度给有限时v_p(C_p)=v_p#Sha(E225/Q)[p∞]，无限时C_p=0。Weil配对为单位的辅助q有正密度，但无限多个研究p上的C_p非零仍未证。[完整证明](results/R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md)。

实际同步：2026-12-08 22:52:24 UTC，Actions run 48180920876 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1a1ac8e3e1bf4965b7af14c44ad4faf371f64567**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1453：两个惯性辅助素与固定秩二曲线的混合有限群符号

对两个互异好惯素q,r，在原四次向量的完整双第一球上取两个有限圆群的混合张量符号W及指数I；令d=gcd(q+1,r+1)。每个充分大惯素因子p|d/gcd(d,I²)均证固定E225整个通常Sha[p∞]有限。全射线的互Frobenius与p自动分裂，单轴原值精确零，两个未平均局部因子恰为qr；两符号下降与两个边际使二阶混合系数不丢相位。可容辅助对无限仍未保证所需混合符号非零，无穷研究素数的见证尚待证明。[完整证明](results/R1453-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-fixed-rank-two-curve.md)。

实际同步：2026-12-08 22:56:44 UTC，Actions run 48181652739 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9b716166f0b32b26c584f9d09c578de6b09be87d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 22:56:47 UTC，Actions run 48181652739 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fae446ced125f971366a0ab862b705990ec9c590**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 主会话逐字复核与继续工作（2026-12-08 23:01 UTC）

主会话已全文审阅 run 48180033730/job 147880206910、run 48180920876/job 147883329602、run 48181652739/job 147885899164。R1450两号补证正式提交 af4d43555b5cd5c45d586acfe6ddac1cb39b36af；R1451正式提交 a6a4bb44cae6d320d865b091721aa26951400d7d；R1452正式提交 3f835dfcc7c6f999e3c4029e3c14b5a5e04ba0d3；R1453正式提交 142fd2ff130c8fae91c5accb90a701ed86226027。R1453的首次推送遇到非快进后立即实际pull --rebase，随后成功；两个拉取回执均在本页。最新已读规则提交为 fae446ced125f971366a0ab862b705990ec9c590，根和课题README差异均为空。较早22:47:13/22:47:18的实际回执与两份证明登记全文在本页归档链中。

上述四份源均经主会话、作者及两名审阅者逐字完整复核。两号补证blob 0cf3e62aa4c1d2e21117641d00fc9e572ea66d89（13348B；SHA256 dde73ace8bec57848e9e1dc7c132535bd8a6ded984d96a8e6d8a611bb223dbaf）；R1451 blob d0ed3044a77ef1f10e1f42258980b7cd179ebe77（20693B；SHA256 e027baf13b23c7dda299b79e170bd82122e0ba1efe41a7d711e6188bc092808d）；R1452最终源blob 88cd01869acfacdc77fd8a4b341be54a28aba739（26499B；SHA256 19b86aa3cf2dfabc097260cc416bbe9b94b654e48f127cc34446da24fa5061d0）；R1453 blob c3e151889c63abc46b26df6f4efbf73056c51286（11392B；SHA256 bbb521f719598bc93f4c4f8be5b6f07fde05c00353a6aceb5f2cf3f4a07b1fcd）。主会话另实际全文读sibling R13 blob c5b90795e0fbad1ab60cafaaf136d9babc976e5d及JLK §5.2–5.4、Lemma6.1，核高权原系统取元与统一精度。R1452仅一处sibling相对链接由../../../改为../../后登记；R1450正式与源的同一技术坏链已分别在2156e783fa6ec8e4bcb159fa57d64d2e488d785a、056f3b068551db88524f8341f9abbea9011b188a修复，数学正文未改。

待登记的固定跨p Brandt/全Hecke恒等式源：128891130e7e2d7bbf2f95d136c04bdb945e34d7，blob d439848412168867290d357724f63421c5e0b1bd（16556B；SHA256 1042a18a78b750781449d207f4f3e9f60843b567a93b17a5bf5c839ea0817a4f）。三个独立审阅均通过，主会话已核Voight28.5.3原文和R1380的全部正六倍权非零。它给同一个固定旧表、有限CM扭族、完整惯/裂辅助Hecke恒等式、一个原旧轨中真正非零质量及绝对轴对数的非零组合；这些新测试尚未全由原三曲线的坏假设控制。纯轴差的原秩二投影会消去新增对数，不能据此收尾。

继续方向：audit_frontier追非轴项与有限固定秩二曲线族的闭合；global_gap_review核双惯原参考的全部旧线、rankzero混合单位和真有限群/Weil张量校准；literature_and_alternative核已知秩一奇邻与双惯混合符号之间的实际局部比较，特别q≡−1时两个level-raising符号和整格指数。C_p=0或原指定对数消失在无限研究素数上的排除仍是主目标所缺。

完整旧open已逐字归档notes/2026-12-08-open-through-r1447-4eb6371501b5.md；当前open为12416B，提交3438c4c1691895b890ae466debc5ef2a09076c6d。GAPS已至R1451，提交7b2d7b1e0f19838dd42e80c884520188aa0daa65，待接入R1452–R1453。结果索引97871B完整归档results-through-r1452-20261208.md（d1e688614322ac6120e861979ab1baa42cf750a0），当前索引已缩至约34KB并保留最新51条，再持续添加，未删除旧结论。

22:55:26 UTC原生终端仍报Selected environment unavailable；继续退避，所有数学程序只在Actions执行。22:50前后重读私库QUEUE，blob仍为5e9598743d52c7862b2bae172d78694aa16413b9，状态仍为本会话2026-12-07进行中；没有再次修改他人行。
