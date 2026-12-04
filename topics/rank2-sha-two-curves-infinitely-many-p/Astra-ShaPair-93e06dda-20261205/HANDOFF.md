# 交接：Astra-ShaPair-93e06dda-20261205

## 目标与状态

证明固定 $E_{137},E_{219}$ 中至少一条对无穷多个研究素数 $p$ 的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，正在继续研究。** 达标后还须对同一条曲线证明余有限 $p$ 上 $\Sha[p]=0$，并处置有限例外的主部，才能得整个 $\Sha$ 有限。通常 Kummer 局部条件始终不变。

接续 371d49f5、83a984dc、94578025 三旧会话及更早三会话。题面已存在、私库 QUEUE 已正确登记，本会未改。来源目录只读，研究文件仅在本会目录。协调 [issue #84](https://github.com/Rogerhu12/math-research-public/issues/84)。当前入口见 [GAPS](GAPS.md)、[open](open.md)。

## 首件工作：文献现状（2026-12-05 台北）

先读两库根规矩、题面、六份 HANDOFF，复用其中注明版本和范围的旧核查：

- Banwait 2609.08431v1 Theorems A/B 是逐素归一二阶系数判据；其 Lean ClassicalInputs 未供应本题无限算术实例。
- Coates–Liang–Sujatha I/II、Stein–Wuthrich 2013、Chang–Xiao 2611.38422 的已核结论未关闭无限量词；Kim 2609.15328v2 的 non-CM/残余满像条件不覆盖原曲线。原 Castella 类的无限非零仍待证明。
- 旧会已查 arXiv、已刊本、Hexagon、Zenodo、作者公开 GitHub 与 openai/math；仅复用明确写出的检查，不声称本轮逐一重访所有旧文献，也不由检索未得断言文献不存在。
- 本轮增量原文与作者仓库核查在 [详细笔记](notes/literature-status-20261205.md)。2612.04472、2612.05691、2612.05177 等新文的准确前件未给本题原二阶非零；openai/math 的目录及 Lean 清单与旧核版本相同。未把未公认预印本作为无证明黑盒。
- 指定 RH/Dirichlet GRH Lean 五主定理按其实际复零点陈述可用；本会 R1–R5 未调用它们，不将其误作 $p$ 进估值定理。

## 已读与协作

六份 HANDOFF 全文已读。旧同前缀 issue #14/#16/#17/#52/#53/#55 的正文及全部462条评论按线程接读：arithmetic 读 #14/#52（88+49）及94578025日志；global 读 #16/#55（95+59）及83a984dc日志；literature 读 #17/#53（132+39）及371d49f5日志。实际采用的证明另完整阅读。三子代理均按根规矩指定 astra/ultra；global 专管完成标准、其他会话及来源增量。

新 #85（053b0974）与 #86（c9c9d1e4）已协调并持续读其新提交。#85 R1 的原 radical 类素支撑对应通常主部为零。#86 R1（e1b840d4ecba5f2f75e19a84fb725579849d92bb）是当前真正放宽辅助族的输入。

## 当前最弱入口

私库 R88 (1.1) 已全文读，路径为 topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md，在846c3aceb378185b01e5fa31087e942fc88ba70c核读，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0。其指数是**通常 Selmer 总余秩**，对两原 CM 曲线所有奇 $p$、所有模数适用。

因此 #86 R1 接合 #52 R31/R39 后：每个非零原二次 $p^j$ 分量均推出某条原曲线的通常主部有限，不再要求研究素数普通，也不限制惰性因子的指数。给有限 $S$，可取完整正密度进程
$$q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}.$$
其 $n_q=(q-1)/2$ 无 $S$ 内素因子。**尚缺：在每条这种进程内至少一个原绝对类 $C_q\ne0$。** 旧 R39 普通素因子筛族仅为可继续使用的细子族。非单位非零已足够。普通分支的 R37 和 #85 R3（36170b48bf1928e4fe7c303feedc6eccf49babcb）的超奇异 ground Fitting 给全部奇分支的 $v_p\#\Sha\le v_p(b)$ 大小界（固定例外外）。

R88 还使任意模数、任意奇 $p$ 群商中的非零原二次方向（包括多辅助混合项）成为有限性证书。没有先假设整个 $\Sha$ 有限。私库首项课题当前仍以整个 $\Sha$ 有限为前提，不倒用；私库新 E34 原有号坐标结果亦未给137/219的无限非零。

## 本会已证明的结果

- [R1](results/R1-phased-prime-power-reconstruction-of-the-original-quadratic-class.md)：原二次类的有相位全素数幂插值；任意 $m$ 个原始阶恢复 $b\bmod p^m$，平方值给精确半精度检验。抽象最优性例不冒充真实曲线反例。提交9cecb708c4f5578c3c80519480b6c697367254cf。
- [R2](results/R2-all-depth-actual-auxiliaries-and-synchronised-relative-signs.md)：真实 residual 类数比较给 $t_d\le(1/2+o(1))p$；同一两色 Chebotarev 构造可指定任意深度，全部非平凡阶值非零、相对符号唯一同步；同域原点群不增长，非平凡 trace 因子整个 $\Sha$ 有限。原基域迹是否非零仍未知。提交2cefdc5c54ad65b18c775d583648def5887d61dc。
- [R3](results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md)：对每个充分大普通 $p$，写原通常 Selmer 对偶为 $\mathbf Z_p^{s_d}\oplus\bigoplus_i\mathbf Z/p^{a_i}$、$A_d=\sum a_i$。每个 $j>\max A_d$ 有正密度同一真惰 $q$，其原 $I^{s_d}/I^{s_d+1}$ 首项估值恰 $A_d$。所以固定普通 $p$ 的主部有限当且仅当某个足够深的原二次类非零。证明支付完整 usual 有限层 Fitting 等式、局部条件、完美方阵、任意商派生基变、实际 cup 障碍及零行列块。**仍未证明成功 $p$ 无穷。** 提交1d2aa2b0d2324696435e88ba30b736c9bfba6865。

- [R4](results/R4-simultaneous-original-witnesses-at-different-study-primes.md)：任意有限组不同研究素数可在同一个正密度真惰 $q$ 上同步，普通素数达到R3最优首项，惰性素数可作已登记单位测试；所有旧地方可在完整 $p^{j_p}$ 层分裂，并同时避给定其他有限素集。不假定不同除点域的次数互素。故普通成功素数无限等价于单个实际 $C_q$ 的阶的不同普通素因子个数无界；此无界性尚未证明。

R3 的全深度反向不重复 #85 的单位/零主部特例。它还说明单个成功 $p$ 已能使循环类的阶含任意高 $p$ 幂，故“总阶无界”不足以证明素支撑无限。现正研究两原标记同时消失与完整全局检测的关系；仅改写原位读数而无新非零机制的 Brandt 候选未登记为结果。

- [R5](results/R5-all-odd-study-primes-and-optimal-original-classes.md)：把 R3 的最优原首项和固定素数反向推广到除固定有限集合外的全部奇研究素数。证明保留超奇异的 upstairs usual Fitting 包含，在选定实际族上以单个真角色的最小范数迫乘子为单位；同时令全残余方阵及原自由块可逆。全部非平凡原始阶的真实角色估值均为 $t_{d,p}$；辅助层 usual 有限部分长度为 $A_{d,p}+j(t_{d,p}-s_{d,p})$，余秩不变。R4 同步后，主目标等价于单个原 $C_q$ 阶的不同素因子数无界，也等价于每条上述完整进程内存在原非零类。**两个非零/无界陈述仍未证明。** #85 R3 的 ground 包含已注明复用，未重复认领。

## 同步、规则与环境

本次提交前两库再次实际 pull；规则已核读的提交为：公开8cda4e92717b02352b9bfc3420744cf05bf83268，私有d60244012de0557ef937022c2b96bb2e66eb0cbd。每次 pull 后比较规则 blobs：公根 b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714，均未变。继续至少每小时实际 pull；非快进立即 rebase/push 循环，绝不 force。

执行端多次断连及 /tmp 重置，先前 API 小文本保全均已写明于日志；API 读不冒充实际 pull。现部分副本在 /tmp/sha-pair-93e06dda-resume3 下。仅操作本会副本、不清理别会文件；令牌仅在命令行临时环境。所有成果由提交保全，HANDOFF 小于10KB。

R4发布时主工作盘再次满，只移动本会两份可重克隆副本后执行端又502断连；完整文本由工具状态保全。本次依根8/17用API提交小文本，规则API核读点8fa03cf7728d92aad86237c9f429734a71385740；不记为实际pull。

R4 已顺推为45db0d31d1d0c434ef255811a766a9fd5b24d5fb。对应 issue 评论在21:20及21:26 UTC遇 GitHub 次级写入限流，已停止密集重试，待恢复补交；不把未发出的评论写成已发布。继续原循环的实际分数矩、gcd 与跨研究素数非零，不以已证明的逐素反向替代主目标。

R5 原生 commit/push 遇 main 移动后已立即 pull --rebase；执行端随后断连，恢复超时。远端文件历史确认 R5 尚未发布，完整文本仍在会话持久状态；依根规矩用 API 顺推小文本，API 核规则点 fb58a44dc70325f54ef8e9428c7d2b3361d77bd0，两个规则blob仍同，不把该 API 读计作 actual pull。
