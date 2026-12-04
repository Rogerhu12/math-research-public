# 固定材料 F5 的坐标重放与原生缓存恢复（4f20805d）

会话：Mech-q151-4f20805d-20261202。此项处理已签几何字典的重放，沿用原几何、材料、壳模型与验收门槛。

## 实际停止位置

第64批 [run 47244827216](https://github.com/Rogerhu12/math-research-public/actions/runs/47244827216)、job 144745384322 的首点在恢复物理列身份时停止。其 manifest SHA256 为 `beabea204b8f8446fb7cd57437a1cc2d0c4a26573f4c62de0a013586934e9970`，唯一输出 incomplete.json 的 SHA256 为 `ab8718eda26548f3bd5aac52ed492acb91b3093dedc51104a93782321124c06d`。天然积分和新平衡数均为零。

第65批 [run 47247251839](https://github.com/Rogerhu12/math-research-public/actions/runs/47247251839)、job 144753617831 随后完成只读身份诊断；[原始小件](../results/runs/47247251839/extension-1-H060-canonical-F5-exact-source-replay-diagnostic/output/source_identity_replay.json)为 22652 B，SHA256 `ed2101729ef31d6b12d9bb00a59e04cd0483aa73c2a7792648bb2aae8ffa2f34`，manifest SHA256 `26fc1f23fe59ec1fd7d84b4a1808f58e65840a4e1d61f6fe467bd1b113f663e1`。五个相位坐标数组和两套源积分规则精确相同；15个原生规范列的字节散列全异，原15条三角变换行仅第0条相同。六个已存图册数组仍完全相同。当前归一化原生 Gram 最大误差为 1.340483279932414e-12，这不能替代原坐标的身份判定。NumPy为2.3.5、SciPy为1.17.0，原生产代码与依赖版本的文件相同。

## 本次可执行恢复

`q151_ritz.Grid` 首次构造后会保存原生网的 NPZ；新构造数组可以带非连续内存步幅，保存后读取的逻辑数组值相同而内存排列可以不同。FreeShell 的质心与两遍正交化含归约运算，因此这是本次实际字节差的一个待检原因，尚不据此认定物理差可以忽略。

新辅助入口先按原流程构造并逐项核15个原生列和15条三角行。若全部匹配，直接使用。若不匹配，只允许从本次已存在且文件 SHA256 不变的同一原生 NPZ 再构造一次；必须同时满足全部原生网数组的逻辑值散列不变、原15列和15行逐项精确匹配，才继续原首点求解。两次排列、质心、三角实数和原生六jet差均写入小回执。若仍不匹配，记录停止，不组天然矩阵。

原有 `verify_source_identity` 原样保留；全部16组已通过的源几何审计不重做，原物理天然矩阵和驻点门槛不变。首次物理计算仍只补39个新增或重建方向，保留已接受的2970列体部块。完整历史入口使用相同的原生坐标恢复函数，仍须等待首个真实合格点后才能排程。

## 注册源码与参数

- scripts/amplitude_canonical_native_replay_4f20805d.py — SHA256 `3b3be6076b33ef481d985da8aa338e0f2fb723e20941e0bb0eafba86ed42943e`。
- scripts/amplitude_actual_canonical_F5_first_point_4f20805d.py — SHA256 `b67f58b857597c4ee10fa15133303eab6b88c8055e3f41c92082eb639cc78334`。
- scripts/amplitude_canonical_F5_phase_history_4f20805d.py — SHA256 `40736164cc6a79691b60ee9f32ce88cbcaf327074f6434fa28ebc31a0802b48e`。
- parameters/amplitude_H060_canonical_F5_exact_native_replay_first_point_4f20805d.json — SHA256 `a53b427694c6ea5a18dc7caaf1cdffb49cd612c3a39a1650d5b12a5842a97c9a`。
- parameters/extension_jobs_canonical_F5_native_replay_first_4f20805d.json — SHA256 `b8142fcdb3b0ca547364e92308e951fb01772f1df5a52f21fb71be9d2f779b6d`。

这是一项有严格停止条件的恢复候选；本文件没有把恢复尝试、几何资格或文件散列等同于物理收敛。
