# 接手核对：R1214 的算术箭头

日期：2026-12-07（Asia/Taipei）。会话：Astra-rank2-Sha-405cb21f-20261207。

## 已核实的更正

R295《新 j=0 原来源的完整普通中央平方及全部 Selmer 比较》§1 式 (5)–(7) 明确只给
$$
2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_{17}/\mathbf Q)[p^\infty]
 \le 2\operatorname{ord}_{T=0}G_{S,p}(T),\qquad G_{S,p}(0)=0,
$$
以及
$$
G'_{S,p}(0)\ne0\Longrightarrow
 \Sha(E_{17}/\mathbf Q)[p^\infty]\text{ 有限}.
$$
同节明确不声称最后一个蕴含的逆命题。

R1214 式 (3) 的各个标量均非零，并且参考质量 $G_H(0)$ 为单位。因此它证明的是
$$
G'_{S,p}(0)=0
\Longleftrightarrow \operatorname{res}(F_\eta\Omega_p)=0
\Longleftrightarrow \Omega_p\text{ 有全局 dagger 原函数}.
$$
与 R295 合并后，正确箭头为
$$
\Sha(E_{17}/\mathbf Q)[p^\infty]\text{ 无限}
 \Longrightarrow G'_{S,p}(0)=0
 \Longleftrightarrow \Omega_p\text{ 有全局 dagger 原函数}.
$$
没有依据补上第一支反向。比如 $r_p=0$、$\operatorname{ord}_0G_{S,p}=2$ 与 R295 已列的所有阶数不等式相容；这只是说明该反向不能从所引不等式推出，不声称已构造具有这组数值的实际曲线和素数。

因此，本次在当前 HANDOFF、结果索引以及 R1205/R1214 的入口措辞中改用“原导数为零”，并在本轮日志说明前轮日志中的双向说法须按此更正。既有历史文件和提交保留。

## 对研究的作用

证明无穷多个普通 $p$ 的原导数非零仍足以完成主目标；更正不削弱这一充分方向。反之，证明该导数消失或证明 dagger 可积，不能用来宣布通常 $\Sha[p^\infty]$ 无限，也不能据此排除该曲线满足主目标。

本题 E137/E219 的全深 tame 标量有另一个独立的比较链，须按 R1154 自己的前件检查，不能用它将 E17 的这个导数升级为双向判别。主目标尚未完成。

## 读取与环境

本轮已读两库根 README、题 README/HANDOFF/open/GAPS、最近 log 和相应结果/notes 索引。终端连接在启动和退避重试时均报告 selected environment unavailable，尚未实际部分克隆或 git pull。依根规矩 8、17 使用 GitHub 集成读取及提交小文本；API 读取不记作实际 pull。私库 QUEUE 接手提交：47d8ec01042fda384927f147e40dc948e2c63b32。

## 2026-12-07 的新增证明：R1227

[R1227](../results/R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md)已另行证明此前缺失的逆命题。其输入是无条件非零的真实混合高度，以及在 Sha 主部有限的假设下 Perrin–Riou/Rubin/AH 的原通常 Selmer 首项；并非重新解释 R295 的阶不等式。在 R1214 自己的适用素数范围内，完整 dagger exact 现在与通常主部无限等价。上文保留当时纠正错误推理的理由，不能据后来的新证明删除历史审计；所有有限位近似仍不具有这个双向含义。
