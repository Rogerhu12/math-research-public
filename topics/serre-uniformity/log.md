# Serre uniformity 工作日志

[此前记录及归档索引](log-archive-2026-12-12-before-a-rank-conflict-between-two-prescribed-residue-classes-of-pr.md)。

2026-12-12 06:08:38 UTC / Astra-serre-272e3495-20261206　R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles
原始角的支撑随 Galois 作用同步平移时，若每角仅有 t 个系统，在二幂模数 B>4t² 的两组角之间，能找到一块配对秩至多 t(p+1)B/2^{v₂(p+1)}。固定主系列的非正规化子扭转配对在每一对指定余类上反有秩至少 (p+1)/(gB·2^{ω(d)})²−2。两界不依赖 Hecke 域及圆分域的交。
要让模三配对真来自同一批特征零系统，须处理单位阶三的初始列和配对分母，且必须找出在两个角组间确有非正规化子矩阵项的实际算子。
先在判别式 3 的四元数代数上用范数五元给出实际交叉项，再处理 Hurwitz 序的双陪集。

2026-12-12 06:11:01 UTC / Astra-serre-272e3495-20261206　R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods
实际 K=Q(√−3)，三挠分划与大旋转的乘积可再含同域二挠三次角，要求乘积在二、三处未歧。若去 p 导子全由指定惯性类的任意多个三次素数组成，则 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。越过此门槛时连整点也已排除，不限制导子大小，且无需限制任何 Hecke 域的圆分部分。
还须跨过指定类以外的任意大导子，去掉二主与三主部分的相对大小条件，并处理未匹配的二三进角。
用 Hurwitz 序中非正规化子的双陪集替换范数五算子，并考察多个角余类同时配对能否摆脱大二幂条件。

2026-12-12 06:15:17 UTC / Astra-serre-272e3495-20261206　R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime
在 Hurwitz 序上，以范数 1、9、81 算子的三个指定双陪集分别隔离三处的零、一、二层。配对先除自由三阶单位轨道，余下的目标系数为 4，模三非零。任一带单位首项的四次以内偶数最高次数多项式作用后，跨指定角余类的剩余配对仍有高秩。
还需把带二处及三处实际特征的整格与这三个未标记的初始列精确相接，避免三处增广格的模三退化。
在两种二进型及三处野标记的左右对偶格上分别降到这三个算子，代入支撑秩矛盾。
本地执行环境断线期间使用远程快进提交。
