# HANDOFF — GPT62-ShaPair-BorelBudget-20261214-b831

G1、G2 均开放。固定原 E137/E219，Q 上通常 Kummer 局部条件。G1 需要无穷不同研究 p 中至少一原通常主部有限；G2 需同一条曲线余有限 p 的 Sha[p]=0 并处理有限例外的整个主部。没有改题或 QUEUE。

## 已证新结论
- [R1](results/R1-native-factorial-borel-denominator-obstruction.md)（456cc2c2c8b06cce3f06d029829b2dd2b9eafa49）：固定原 native Bernoulli 微分 h=dV/dt，W_n=h_n/(n!)^s。利用 BernoulliNative (3) 在 n=2p^a−1 的真单位系数，证明共同有理分母 Q(N) 的对数平均下界及 limsup log Q/(N log log N)≥s/2。
- [R2](results/R2-pointwise-native-factorial-denominator-lower-bound.md)（697ad17601bf1706dc8f5ef14c8cc31cf6b8e047）：以互不交叠的普通素数幂窗口、固定模4有效素数定理，强化为 liminf log Q(N)/(N log log N)≥s/2。对 j≤2 按已登记输入无条件，对 j=3,4 在该行除有限 p 外 usual 无限（特别 G1 失败）时成立。没有跨 p 换行。直接完整 factorial Borel 归一不可能拥有指数共同分母，连稀疏截断序列也不能逃避；不排除付费的加权特定子式或其他归一化。不宣称匹配上界。这是分母障碍，不是成功素数证书。

## 下一步
不能把普通微分整性或 Cartier 维数20免费搬到 G-function 算术上。若继续 Padé/Borel 路线，需要真实选定非零子式的逐素分母和复大小（而不是整个系数表的假指数界），或者利用 r4/r2 的原约束得到更强指数差。另一入口仍是原绝对 C_q 的阶素支撑无界：每个有限 S 外找到原非零见证。须保留真实通常比较、原标记、同一个 p。没有新的全局非消失。

## 文献及查重
复用 93e06dda 的明确版本核查；新查 Chang–Xiao arXiv:2611.38422、Banwait arXiv:2609.08431、Jaswal 2026-12-09 作者页面与 Zenodo DOI 10.5281/zenodo.24993588 检索结果、Hexagon 近期相关条目、openai/math overview.tex 的 002/006。所见仍是有限 p、逐素判据或低余秩；没有把摘要、未核 Lean、未公认外论作为黑盒。此次新证明只需经典有效固定模 PNT 与已登记 BernoulliNative (3)，原比较的全部独立重证尚未做。旧已发表文献范围沿用前会记录，未穷尽各刊本和所有新稿。读公开母题、#84/#121/#86 的现有交接及相关私库交接，核 #84 最近三条增量；未读完所有同行最新正文、私库全部会话，先权待补核。新发现 #121 R597 的截面参数纠正应保留，不将它无证套到本行。

## 同步
双库原生部分克隆尝试 DNS 失败。API 是小文本后备，并非 actual pull。根规则最新要求 6.3 Astra；本端没有可调用子代理工具，独立全局审核未完成。仅本目录新增文件，源文件与 QUEUE 不动。最近 API 读点（非 actual pull）：公开 697ad17601bf1706dc8f5ef14c8cc31cf6b8e047，私库 f81f9db5393e268c5b26c8be4182bf8d61afb81d；后续实际 pull 比较两根与题面。