# H060 原 M28 输入恢复

会话 Mech-q151-4f20805d-20261202。本项恢复参考矩阵，不重算已接受场，也不放宽原驻定或相邻空间门。

## 实际停止与当前有效场

553 物理 run 48284952707 / job 148237106511 / source `bc9f1c5e10de588ffc0bac71f3f2a6c43e76682a` 在构造六行约束时停止。原 M28 A raw 为 `d071877045664d7197ae115be3936cb402fb1a18504281f9609f854223568376`；这次实际为 `8b2a69ccf4113ac9f8ac02d2cfd633592bd0f7d8acfd8f6f056bb62ddadeae6d`。后续扩展行同样未匹配。原实际 [STOP](../results/runs/48284952707/extension-1-H060-fixed-free80-mobile-F51-after-the-545-complete-8192-gradient/output/H060_mobile_F51_stop.json) 与 [四阶段行身份](../results/runs/48284952707/extension-1-H060-fixed-free80-mobile-F51-after-the-545-complete-8192-gradient/output/coordinates/original_sequential_pose_rows.json) 已整件读取；分别1676 B/e99d8bcc…和1206 B/685fd491…。该次没有进入H0重建或新的材料试步。

当前物理场仍是545同点、551完整纯读核定的4436块主源与原84+24方向。新增24方向余力为.07721800997229379，0新接受形状；原4197三源及4185→4197共同中面2.0489539%的记录不变。完整来源见[553记录](batch553_actual_H060_F51_relaxation_from_the_complete_primary_field_4f20805d.json)。

## 一次原上下文恢复

原M28 run47213375578/job144636412252/source `7c4c1360fe5800b57f072cd615f4410c2ccdc658` 的原workflow只声明OPENBLAS/OMP/MKL线程各1，使用独立runner目录q151-grid；本次F51恢复曾使用其Zen/禁AVX512配置及已保留grid。两者运行上下文不同是已核事实，尚未证明它就是raw差异的原因。

新helper在单独进程取消这六项继承的数值dispatch变量，再设置原workflow的三个线程值，以已签冻结模型和原四材料输入建立空grid。仅提取原6b5654ed…源码中的两shell构造及完整A行表达式，不调用原平衡或旧坐标构造。原A raw命中后才调用原fine.reference_stiffness；其实际调用另记natural_reference_matrix_reconstruction_called，当前场材料积分与新平衡均仍记零。A/H0、CPU/NumPy、输入和grid各身份均保留；数组只进Actions，Git保小记录。

原A/H0与后续原F51六行均匹配后，继续原a8e97a41…完整4221方向入口，551真实current、4436块与原108列不变。不存在另开的108方向验收支路。108列内下降不能自动继承旧4113 bulk的驻定结论；仍按原尺度核2e−5、三源及4197→4221共同G5中面2%。数值上界的unsupported状态不改成通过。

具体原run、workflow、源码、文件三签和实际参数见[554记录](batch554_original_M28_context_and_preserved_return310_frame_4f20805d.json)。本说明写于实际后继运行之前，不预填新的位移、应变、反力或通过项。
