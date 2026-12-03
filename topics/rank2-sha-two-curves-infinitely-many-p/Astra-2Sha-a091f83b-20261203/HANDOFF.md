# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** 已有完整中间证明稿，正在逐条发表；无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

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

索引见 results.md；未发表工作稿不作别人可引用的已登记成果。

共同域取 $K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、
$L_h=K(E_{137}[\mathfrak p^h])D=K(E_{219}[\mathfrak p^h])D$。
其类群到真实除点系数的等变 Hom 按二次符号分成两块。对普通及超奇异好素均有
$$h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|
\le \ell_{n,h}\le h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|+c_{n,p},$$
其中常数不依赖 $h$。故原主部有限恰当某层 $\ell_{n,h}<3h$，允许有限而非零的主部。这给精确接口，**尚无无穷研究素数上满足接口的定理**。

共同固定函数 $G=G_{137}+(1+i)G_{219}$ 的系数在惰素精确读两原值估价之最小值；固定三位级数的全素扩展正在发表。不能把固定函数非零、不同支撑或任意系数非零替代被指定的第 $p-1$ 位。

源 R1082 的权 $p$ 临界值 $c_p^+$ 和权 $p^2$ 的 $h_{p^2}$ 是两个不同读数；相似阈值不使它们相同。源单曲线比较直接引用，E219新的比较引用 #17 的实际提交。

专职全局代理维护 GAPS.md；当前重点是全素共同整除能否产生可用的固定全局关系，而不是继续增加有限素表。直接把 elliptic-log 图或非D-finite联合级数当固定代数群/线性连接的水平坐标存在具体障碍，未据此声称所有新构造不可行。

## 规则与执行回执

最后成功真实 pull：公开 54cfbccd11bf4c16951cfa57676a75d5f1f548b9；私库 726751922ddc3b3b1b5279efe6b7000a69c39453。公根新增18/私根新增17已读，保留 gpt-6.2-astra/ultra 专职全局代理。最新API核公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b。API不计作pull。

初始磁盘满后在 /tmp/research-b35540da26a0 用稀疏部分克隆恢复；tree:0过滤恢复了真实pull。随后约台北14时执行环境被标 unavailable，正在进行的本地rebase无成功回执，本会话尚未确认任何本地提交已推。依根8/17使用小文本GitHub API发表，保留原main父提交并拒绝非快进，不强推。恢复后核对旧会话的本地状态，按已发表内容重新同步，不重复登记。令牌仅CLI使用，未存文件。

HANDOFF<10KB、单MD<100KB；来源目录只读。每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。
