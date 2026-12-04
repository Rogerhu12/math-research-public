# 四条实际方位历史的控制观测接口修复

会话：`Mech-q151-4f20805d-20261202`。本记录属于工程计算；没有修改几何、材料、壳能量、加载顺序或原验收门槛。

## 实际失败与修复

`47329819390`（第107次运行，提交 `0fd7ecd58b2a2063a6b3cb2314fb99af9c54203f`）的四条历史均已恢复原始材料数组，并通过原参考矩阵检查；随后只读谐波观测把 Python 列表传给内建 `abs`，报 `TypeError: bad operand type for abs(): 'list'`。这四个任务没有得到新平衡态。

修复只将记录中的规范行转为 NumPy 数组后取绝对值。脚本 `scripts/amplitude_archived_native_harmonic_replay_4f20805d.py`：2989 B，SHA-256 `3c3a1c8727965879e0e2b201a1c1a224c0d8c6e05afb0bf66a7e30192615b73a`。数值入口仍为 `scripts/amplitude_archived_frame_cached_history_4f20805d.py`，SHA-256 `96b82e6ac1335cae666444b00cae7e4a0f9a841ea57b76542b872a659812698f`。

## 继续的实际来源

|对象|实际输出清单 SHA-256|历史身份 SHA-256|
|---|---|---|
|H020|79611016b0f0f01ea02a4fab6e3e1a4b92a6f7ecf9930dd6880286c54fb4904c|8b91449797e4189fac0d7068d989c7e1e9a9aa0736200c078c72abf26cdc035b|
|D150|a24c147b0f52739e3fca84b7391c8f96039ea7dbfd96349d2228074a8e457720|d5adf85dc930522502cdd5d55aac667db0e8a694141d46bdcb2948686373212b|
|H080|f18f3a834c7cbb3a255d2b0fc884f7dbc53dbf46b6e5d6be3608bbf464ea02ff|e8103d4da68d6930d6ce72e855a4ec74983d5b9ea392227b0c2b2390c476b807|
|H010|0a128cc1013748afb3d2f131e56864c1fe837ca220691a28c3921d0d7c86c3c5|e9d31d69151a525811532fd6babf945fb216a3bcfa8bd03b86cb42608d84da4a|

四份 `parameters/amplitude_*_archived_material_cached_history_step5_4f20805d.json` 精确记录上表所属工件编号、ZIP 哈希和实际进度。恢复既有合格点和未完成点，不从自然形状重新求一遍；原物理参数文件、固定材料字典、控制和相邻两级 2% 比较保持原样。

H080 在第107次运行新完成的两份厚度参考分别为：完整参考 `72fc7f3948d57869b3511ac170bd5cd8b02c1eb2639fb20b5d8e1b829b8a6ea3`、保留字典参考 `4e24296041f30ba1a8c67ddf5c00d474552aac3bcd3ef8db16551a560fd65c58`。白化误差分别为 `4.71377048505417e-10` 和 `3.966469375171755e-10`，均满足原 `1e-5` 门槛；未裁剪特征值。后继直接读取这两份实际参考，不重复积分或分解。

D150 的本次观测在进入尺寸变换前失败；本记录只确认原 H150 材料帧校验通过，以及既有 D150 厚度参考和进度已保存，不声称 D150 后继重新校验已经执行。

第107次同批五个半幅场任务的自然补空间未通过原正定检查，是独立问题，不在本次四历史恢复中重启。其实际交叉作用已保存，由独立恢复脚本继续；这里没有把该失败改写为合格。

## 运行与规则

四个后继名称及完整命令见两个 `parameters/*archived_material_history*job*_4f20805d.json` 文件。请求提交的工作流编号由后续实际 Actions 回执登记；本记录不预报数值结果。大型状态和矩阵保留在 Actions 工件，仓库只保留脚本、参数、清单和哈希。

规则刷新第10次实际双仓拉取已完成，回执为 `results/runs/46952928086/extension-10-rules-refresh/output/rules.json`，1550 B，SHA-256 `287d7ba47ad9dd662748fe3e9a673c23415cdb1ac72580beb27c932edf863541`；根 README 与前次一致。本地终端仍不可用，按根 README 第8、17条仅发布小型 UTF-8 文本。
