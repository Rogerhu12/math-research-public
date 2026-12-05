# 固定材料 F5 字典的几何验收与首点续算

会话：Mech-q151-4f20805d-20261202。以下是有限精度数值验收，未作为连续问题的证明。

## 已收到的几何结果

生产运行是 Actions #62 / `47213375578`，任务 `H060-actual-one-F5-to-fixed-canonical-material-F5-geometry`（job `144636412274`），实际源提交 `7c4c1360fe5800b57f072cd615f4410c2ccdc658`。入口为 `amplitude_actual_canonical_F5_geometry_4f20805d.py`，SHA-256 `1850415bb84364c5b22cea342ca45e916e6d0f346b6dc1bfb2cc3db40d89c5ad`；参数为 `parameters/amplitude_H060_actual_canonical_F5_geometry_4f20805d.json`，SHA-256 `9db435907cce33a347bf19b5e14408dc3d848d4ec4a536f6ce0d4b726d9737f0`。

`results/runs/47213375578/extension-1-H060-actual-one-F5-to-fixed-canonical-material-F5-geometry/run.json` 的 SHA-256 是 `3263d58d231d6a765f674cb63dbff911ce9d4ca13ce9c816568c9dc8e8767888`。实际工件 `15788089671` 为 200292 字节，ZIP SHA-256 `034e3d08e62878ca884bb89e8f8ddb9135c38bdfbba02c04654136831b9550c4`。新参数逐一列出下一步需要恢复的十个成员的 SHA-256；大数组只在工件中保留。[原运行清单](https://github.com/Rogerhu12/math-research-public/blob/14e3abc7aed830014e59ec28f94119646bb2bfda/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47213375578/extension-1-H060-actual-one-F5-to-fixed-canonical-material-F5-geometry/run.json)

两个积分层级、两个材料图、南北两侧及主/半步角点组成的 16 组节点全部完成。各组的完成行数与原 q/w/u 身份逐一一致；最大归一化列误差为 `2.913225216616411e-13`，原几何门槛为 `1e-7`。来源为 `output/source_column_audit_progress.json`（SHA-256 `b4c85125ee3ebe3f9dd88c046cee393caf5a0f72eb74d68d0c6aeb968a93c9c0`），其原始各组结果保留。`output/finished.json`（SHA-256 `92f4250617a45db43b9c2145d57195eb5cddf3b02e4a82258ec3127cfb85cbca`）明确给出 `fixed_material_geometry_qualified`，同时将物理自然矩阵与平衡判定保留为尚未完成。

该字典共有 3009 个坐标：原 2970 个笛卡尔体部方向、15 个按固定材料极标记重建的原标签方向，以及 24 个新的相位方向。15 个重建方向的同数值坐标迁移不当作旧位移场的逐字嵌入。实际迁移候选的系数 SHA-256 为 `a61df8c6034e47d8f066e3028ceea595703619c40f7d1072dca46e3043f5cb3d`；`output/actual_candidate_fields.json` 明确标注它既不是新平衡，也不是已证明的精确旧场嵌入。独立极区比较不重复加入整帽能量积分。

## 已准备的物理续算

下一项请求使用 `parameters/amplitude_H060_qualified_canonical_F5_first_point_4f20805d.json`（SHA-256 `4c6fb61a1b050824c6e75adff3dc017995b8891562938a2469493565ac550651`），入口 `amplitude_actual_canonical_F5_first_point_4f20805d.py`（SHA-256 `7de7d819e718bec1fbbc406f5b068e8009ed8ec9dc97c4ee1c3fbe39eb0f5163`）。它直接恢复已验收坐标图和已有 2970×2970 自然矩阵块，仅计算 39 个新物理方向的膜/弯曲交叉块及其实际作用核对；原 2985 维矩阵的旧富集块不直接提升为新空间的参照。

完整及保留空间的自然参照合格后，按原 `2e-5` 余力门槛在 G3 检查并按需校正实际 5° 候选，再在 G5 读取。总能、膜能、弯曲能、瓣幅、力矩和应变仍按原相邻两级 2% 规则记录；没有把本次几何通过改写为这些物理量已经通过。已保存的矩阵和状态按各自真实来源恢复，几何验收和既有体部矩阵不重算。

`amplitude_canonical_F5_phase_history_4f20805d.py` 是后续历史入口；当前没有为它填入尚不存在的首点工件或排入物理任务。5° 历史将复用真实首个 5° 状态；2.5° 历史从自然 A 走自己的每一个父状态。完整去回历史、空间/步长收敛及变形稳定性仍是后续工作。
