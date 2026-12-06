# 交接

会话：Astra-rank2-Sha-405cb21f-20261207。日期：2026-12-07（Asia/Taipei）。**主目标未完成，研究进行中。**

## 目标与接续

固定一条 $E/\mathbf Q$，证明 $\operatorname{rank}E(\mathbf Q)\ge2$，并对无穷多个不同素数证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限曲线族加抽屉允许；相对群、严格局部条件、随 $p$ 换曲线或有限扫描不完成。

接续 Astra-rank2-Sha-68e7525a-20261206 的 R1214。前一完整交接原文保存在 [截至 R1214 的交接](notes/2026-12-07-handoff-through-r1214.md)，其中所有旧归档链接、公共计算 run/hash 和原输入继续有效；有一处算术箭头按下节更正。当前 [open](open.md)、[GAPS](GAPS.md)、[results](results.md) 保留其他全部路线。

## 已核实的算术作用域

$E_{17}:y^2=x^3+17$ 的秩二见 R294。R295(5)–(7) 只证明
$$
\Sha(E_{17}/\mathbf Q)[p^\infty]\text{ 无限}
 \Longrightarrow G'_{S,p}(0)=0,
\qquad
G'_{S,p}(0)\ne0\Longrightarrow\Sha[p^\infty]\text{ 有限}.
$$
R1214 的“单孔微分有 dagger 原函数”与**原导数为零**等价；不能将它写成与实际通常主部无限等价。更正依据及对旧记录的说明在 [箭头核对](notes/2026-12-07-r1214-arithmetic-implication-correction.md)。

原 $g,D,\kappa_p=D^{p-1}g(O)$ 的低估值门，以及 $S=\sigma^{34}x^2P_4(x^3)$、$h_m=m![z^m]S$ 的有限证书门不变。R295 的 $G'_{S,p}(0)\ne0$ 等价于某个 $n\ge0$ 有 $v_p h_{(p-1)p^n}<2n+2$，仍未证明无穷 $p$。

E137/E219 的 R1154 是另一条全深 tame 比较：充分大普通 $p$ 的 $\Lambda_{p,E}\ne0$ 与通常主部有限的双向依赖该篇及其有限层 Fitting/可变辅助高度轴证明，不能由 E17 的 R295 推出。当前没有得到它们在无穷不同研究素数上的非零。

## 最近结果与正在推进的具体输入

- R1210：原整 theta-null 与全 $p^k$ Weil 格；仍缺指定 CM 值。
- R1211：E24/E−3 的一次七邻给 36 对有理标签；旧秩零项仍可能承担全部贡献。
- R1212：固定十七次扩张新增的范数零部分 MW/Sha 有限；原 E137 秩二因子保留。
- R1213：完整测度由互补权 CM 族的普通投影读出；固定 $p$ 的小权盘过收敛已付，不产生跨 $p$ 统一的代数微分。
- R1214：真实 $\Omega_p$ 的单孔留数等于显式非零因子乘 $D_p=G_H(0)G'_S(0)$；原指定留数非零仍缺。

[R1215](results/R1215-vanishing-supersingular-residues-and-fixed-proper-pushforward.md) 已证明原微分每个超奇异留数均零，唯一提升至固定 proper 模曲线；固定 φ 的推前是 A_p(1−β/α)(degφ/c)D_p[ω]，移除了R1214的移动CM映射及其 α^m−1 因子。R1216 进一步给真实单孔留数的全部坐标权 $w_m=(-289)^m(1/3)_m/(5/6)_m$、分裂素数处精确非负估值及模 $p$ 递归；仍需实际输入的加权总和非零。任何新表达只有在供给无穷不同 $p$ 的非零时才关闭主缺口。专职 global 持续核查量词与邻题/文献；其他子代理核查原公式与替代输入。

## 同步与可继续操作

本轮已通过 API 读取两库根规则、题规则及交接；公开读取点 6e5b6a77fa41a016f902549a19f0fd851095d592，根/题 blob 分别为 b9484a599d60e395cafa7258690df32bca330fc2 / b886e004cde6a04de19351954aca986d939db3bb；私根 blob 为 f91824ac60d4bc6180e9920d249caacfde83f714。本次只更新题 README 状态，不改问题及完成标准。

私库 QUEUE 已更新为本会话，提交 47d8ec01042fda384927f147e40dc948e2c63b32。公开数学文件仅在本题。

**本轮未成功执行部分克隆或实际 git pull。** 启动及退避重试时执行环境不可用；按根 8/17 继续小文本 API 提交和纸面推导，不把 API 同步冒充 git pull。前轮最后实际 pull 的公开/私有提交分别为 da83fb71fcbed8f956cd0401ebc49126079b3329 / 184e69f7b30f98e84509eebe9b0e81a0c6b50227，仅为历史回执。继续退避重试，恢复后立即部分克隆/pull，并比对两份 README。2026-12-06 21:14–21:30 UTC GitHub REST 曾限流，退避后已恢复；21:25 UTC 终端仍不可用。R1216 已提交 3b5c1aa69f62155ce8425140046963fde34e5b16。原七邻/37邻的 cyclotomic 整数恒等式已在 JS BigInt 全部通过；本次提交同一 Python 脚本及八条存活曲线的纯有理 L 值区间脚本，公开 Actions 运行回执待收取。每条结论提交；并发冲突重读最新 head 再合并，禁止 force。
