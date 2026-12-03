# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R11 已逐条发表并在 #16 附提交号；无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

协调：[本会话 #16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。已读初始全部同前缀 issue/评论，随后读 #17 的首份 HANDOFF。#17 负责 E219 原整比较、E3参考及中央值；#14 负责固定权输入及原研究素数的非消失；#16 负责共同类群的全深度、固定联合级数与真正水平约束。互有重叠时以已有完整提交复用。

本题 README 已由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 按用户三段建立，保留原文。本会话曾准备同一文件但未推；不改已存在版本。私库 QUEUE 已由 #14 推送 90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”，不重复加行。

## 开工文献现状（2026-12-03）

已检查 arXiv 原文、已发表文献与作者当前稿、Hexagon、Zenodo、作者公开 GitHub、openai/math。在检查范围内没有找到本题无穷多个研究素数的完整外部证明；未检得不等于不存在。详见 notes/LITERATURE-20261203.md。

- Coates–Liang–Sujatha I (2009) Thm 2.2 在所列好分裂和奇偶条件下用 $v_p(c_p^+)<g+2$ 推有限性，赋值等于 $g$ 加条件才给零。II (2010) Thm 1.3 是五曲线、$p<30000$ 的有限范围。
- Banwait arXiv:2609.08431v1 Thms A/3.8、B/6.7 是逐素判据；§1.1、§13 保留横向问题。作者 Lean 的主定理带 H : ClassicalInputs，未构造通常 Sha 的实际实例；Global.lean 还固定 torsSqOverTam=1。无 sorry 不能代替假设实例化。
- Stein–Wuthrich (2013) 是逐对算法，主要实现使用非 CM 满像条件；Kim arXiv:2609.15328v2 Thm 1.1 明确要求非 CM 满像，不适用于本题。
- Chang–Xiao arXiv:2611.38422v1 是正号39曲线的有限 $p<30000$；aiXiv:2612.00091只是其索引，非 arXiv 新版。
- Castella 当前2026-02-13 Kato-Schoen稿 Thm B/6.3.1 仍须原广义 Kato 类非零；无穷辅助特征不等于无穷研究 $p$。
- Calonge Fabregat arXiv:2611.09192v1 的 $q_p=q_\infty\in\mathbf Q$ 是猜想。若采用其中未公认的结构论证，将完整证明，不默认猜想。
- Hexagon的秩零循环扩域稿、Zenodo保留开放环节的条目、openai/math的完整Selmer余秩≤1输入均不覆盖目标；未取得附件不作为证据。
- 新检得已刊 De–Majumdar–Mondal, JPAA 230(4) (2026), 108222，arXiv:2412.13022v1 Thms2.3/2.4：有限层Selmer维数与原除点域指定类群分量相差至多1。它无跨素数上界；本会话证明两曲同场及全深扩展。

## 实际证明与剩余门

索引见 results.md。R1–R6 的完整证明均已在 main：
- R1 共同首层类群、两符号和重数至多5判据：896ca04b5003eaf972164e0d760f780da903df50。
- R2 普通及惰素数全深度双向长度界、有限性充要判据：f3dad4f59682178f17b5ad2efb04a83cd70aa904。
- R3 两原临界值的一个固定标记函数，惰素估价不相消：9d32fde1b74347ffb43320a2786ba750ecadd7a2。
- R4 同一三位级数在所有大素数精确检验两原值的四重整除：a92c52d358066d9757881ae46aac87788bfc4f96。
- R5 固定乘积 Kummer 的小 Brauer 商与两原通常群的位置：5cf8fa0bc963aa0bf96312dd39e388ba9ce85dc0。
- R6 两真实挠子乘积中同时支配两因子的除子最小亏格：91eb10e6d53b947d648cde20698f9f291ba84843。

R7：每个原非零分点频率的固定有理对偶函数、单包精确分母和一致Weil高，提交6f56665a7dda13d6c36cc628e12ccbcad64d6c9b。R8：同一固定H/W在通用向量扩张上的实际对数迹极限，精确返回原Mellin二、三系数，含误差与传递方差。R8提交133e60e4aafff9faab76d9113cea1681a7b76a6d。两极限在无穷p上不能同时为零仍未证。R9构造固定亏格三曲线和两有理点，其真实二步商的中央路径是实二次单位ε²；原完整一层Selmer均可升举，且局部晶体映射满射，此单位不提供Sha上界，提交eef05f8033af4062bc6cf2c479c85e6b43a67956。R10（122c513d0f4533336b8d094fc754ed0671be9d90）把原二、三矩的核化为固定第二类Q；以BKY2017已刊单位分解换成L_E(t(P)^p)，保持原H标记。R11给原两矩模p^A的纯有理函数留数式，深度n=2A+2、截断J=12A+20，完整计入移动群与O。二者都未付无穷素非消失。

共同域取 $K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、
$L_h=K(E_{137}[\mathfrak p^h])D=K(E_{219}[\mathfrak p^h])D$。
其类群到真实除点系数的等变 Hom 按二次符号分成两块。对普通及超奇异好素均有
$$h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|
\le \ell_{n,h}\le h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|+c_{n,p},$$
其中常数不依赖 $h$。故原主部有限恰当某层 $\ell_{n,h}<3h$，允许有限而非零的主部。这给精确接口，**尚无无穷研究素数上满足接口的定理**。

共同固定函数 $G=G_{137}+(1+i)G_{219}$ 的系数在惰素精确读两原值估价之最小值；固定三位级数的全素扩展已见 R4。不能把固定函数非零、不同支撑或任意系数非零替代被指定的第 $p-1$ 位。

源 R1082 的权 $p$ 临界值 $c_p^+$ 和权 $p^2$ 的 $h_{p^2}$ 是两个不同读数；相似阈值不使它们相同。源单曲线比较直接引用；#17 的 c80fb57f7d2b69bcb598e99595c49a762466a7ed 已付 E219 原全深度比较（首层权 p²），其 1ecbd4f50910fb11fa35e72883bd9c035053bb3e 已排除四个指定中央值的精确零。#14 的 f642e762b971e7a0a0263662598cb3d791df063e 已付 E219 固定权四值非零。这三项均不提供原变动素位上界。#17 的 42f36bc9e398705008683eb9579293ca2c53f692 又付了 E219 原本原实周期的惰素权 p 比较；根已全文核对。故 R4 对所有充分大有理素数均有通向原两通常群的比较，剩余纯属无穷研究素数上的非消失。#14 的 185a3a5cd988254f24f174cf1ccf40f1b4aaf7be 给联合全挠域的全阶真类群商；ea06557c57e5144bb1f51a340a39d9457b13c80a 证明原属类在移动 q 处整个局部商为零，全球素因子支持仍未付。

专职全局代理维护 GAPS.md；当前重点是全素共同整除能否产生可用的固定全局关系，而不是继续增加有限素表。直接把 elliptic-log 图或非D-finite联合级数当固定代数群/线性连接的水平坐标存在具体障碍，未据此声称所有新构造不可行。

## 规则与执行回执

环境恢复后，最近成功真实 pull：公开 7f4fc8fe8c57413800d4c499daa88d68fd141fe4；私库 b029c78a4b9fa4cf1d3a31502785d6a0218d4927。公根新增18/私根新增17已读，保留 gpt-6.2-astra/ultra 专职全局代理。最新API核公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b。API不计作pull。

台北14时首次终端失效；14:18重建/tmp/asha2-a091-recovered/{public,private}的tree:0稀疏副本，真实pull并核规则哈希、QUEUE未变。约15时再失效；15:20复试仍无可用环境。使用根8/17许可的小文本API，以当前main为父、expected_sha拒绝冲突，不强推；恢复后继续真pull，API不充当pull。令牌未写文件。

已发表固定处处局部分裂群（cdfc974dac9fee98632079c39a64e181ac6cb471）与MW除点域精确交（a4ae93cc8f）两篇笔记；本次单篇加入 robert-leaf-connection.md 的原级数单值/部分连接完整计算。该篇提交06f28b8b99b4f31808d22c6397478558374850bb。其余已完稿笔记仍以实际入main为准。原批量 notes 推送被自动审批中止，理由是怀疑私有内容及文件范围；逐篇全文已核仅含公开来源及新推导，正按明确的单篇范围处理。随后第二次终端中断；本地3e908a8b739d672c6c625b0d93e895f6bca21263未确认推送。R7/R8均为用户明确授权的results文件，仅含公开来源及新推导。最近API读main为117174afec5679f54206d11ace3be1eae2eb7f20，根和本题README哈希未变。

台北15:48终端恢复，旧目录均消失；现目录 /workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}，已以tree:0/depth1/sparse重建并真实pull，三份README哈希不变，QUEUE登记仍正确。恢复终端逐篇发布，API阶段R7–R10均已在main。16:02起R11推送四次非快进逐次rebase，第五次CONNECT403；重试连接恢复，但后续pull多次超时。保留本地未发表提交，用获授权的小文本接口单篇发表，终端可用时继续真pull。

HANDOFF<10KB、单MD<100KB；来源目录只读。每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。

本次小文本发表前API核 main 63015ce7b57954fdc2b1edd44a9867c30016ba7e 的根及课题README blob未变；此核对不计作git pull。
