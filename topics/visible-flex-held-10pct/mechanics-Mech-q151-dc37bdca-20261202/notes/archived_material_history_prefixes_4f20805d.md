# 原材料数组恢复后的三条方位历史

会话：Mech-q151-4f20805d-20261202。这里记录工程数值续算，不改变课题文件或模型验收门槛。

## 原有实际前缀

来源均为 run 47280244657（#85），源码提交 cf3d90ec3e9965621020002fb0f316d52f2ca229。H150 的原执行入口是 scripts/amplitude_canonical_F5_recovered_history_4f20805d.py（529356b3ed08a2215cd08c9008a66357548611e350cc3b8cd39b3ccbdbe304e4），D150 为 scripts/amplitude_canonical_D150_F5_history_4f20805d.py（cf2d0c947808de80828356860bdb45f44a27398722ac82edd1fac4c066f2df22）。

- H150、h=0.2 mm：实际 5° 点在原 3009 系数材料空间已通过两套源积分驻定及相邻源积分 2% 核对；瓣幅 8.825543238023926 mm，总能 0.00006258513574335579 J，拉伸能 0.0000008503147568158619 J，弯曲能 0.00006173482098653993 J。最大两面应变为 0.0003788940269672626。文件为 results/runs/47280244657/extension-1-H020-exact-runtime-canonical-F5-actual-history-step5/output/points/cycle_001/point_result.json，SHA-256 e0c012224d507db043b64d8298d5880d60cc8217fa130f7e138b4a724b3fe82d。10° 的 G3 评估已完成，其同一实际场的 G5 尚未完成；续算读取原进度，不重求该 G3 平衡。
- D150、h=0.6 mm：原 A、5°、10° 前缀已通过两套源积分驻定及相邻源积分 2% 核对；10° 的瓣幅为 6.900200954775463 mm，总能 0.0059786857188103395 J，拉伸能 0.00024692653799670905 J，弯曲能 0.00573175918081363 J，最大两面应变 0.002549474033008053。文件为 results/runs/47280244657/extension-1-D150-actual-canonical-F5-phase-history-step5/output/points/cycle_002/point_result.json，SHA-256 18699a4f577060fbbf0f3a7ffe70b25f118a7c8fe58c36216da7ca78542da604。下一 15° 实际迭代的 G3 余力仍为 0.0011925393196112039，未达 0.00002 门槛，不计为平衡点。
- H150、h=0.8 mm：#85 在运行环境恢复阶段失败，实际新平衡求解与天然张量积分次数均为零；新任务从原解析 A 开始，不把不存在的物理前缀写成续算。

这些前缀尚不能宣称位移空间或 5°→2.5° 控制步长收敛，也不代表完整往返过程、失稳位置或滞回已经得到。

## 本次恢复方式

scripts/amplitude_archived_frame_cached_history_4f20805d.py 在新执行入口中保留原物理程序及其参数 SHA。读取 run 47289328048（#89）存档的 13 个网格数组、39 个材料列和六行刚体规范；原 53 数组的归档、逐数组哈希、天然矩阵及白化合同均须通过原检查。独立当前解析采样与原材料列比较，并记录 37 个原材料控制例及实际首个 5° 场的 C/S、规范差异。没有存档的两行谐波控制逐数组字节不伪称已经复现。

53 数组安装参数为 parameters/amplitude_observed_canonical_material_frame_4f20805d.json，SHA-256 44dd5a8f1714c6cd0339c844c9fe32eea9eac9ede39ac0f77bfb1935b9b1b153。共享恢复器为 scripts/amplitude_archived_canonical_material_frame_4f20805d.py，SHA-256 3a7f7cb6765b3c4dac137cd0ab8059c74d95ba8a46a0a9582ad2e308f0fcf25d。控制观察器为 scripts/amplitude_archived_native_harmonic_replay_4f20805d.py，SHA-256 6c5835c4e9598de1e697916e617113306b82b3f6f064f60e96c9404c3a45cc97。

恢复器先保留原函数引用，避免把材料准备函数绑定回自身。D150 仍由原入口在 H150 材料框架上施行原缩尺及原目标厚度天然参考。既有源采样磁盘缓存只搬运固定几何数组，不更换当前场的能量、导数、控制、校正或验收规则。

三任务及其真实来源归档在 parameters/H020_D150_H080_archived_material_history_jobs_4f20805d.json。H0.2、D150 的已完成点、下一实际迭代和部分源积分从各自原 ZIP 恢复。运行前提是原 archive 与参数逐一核对，不能将其他厚度或方位的状态替代为该点的父状态。大数组保留在 Actions 工件，仓库仅登记来源、脚本及哈希。

终端因 exec-server HTTP 502 暂不可用；本批小 UTF-8 源按根 README 第 8、17 条发布。尚未在终端执行 Python，首次实际恢复、源积分和续算由新 Actions job 记录；此文件不预报新平衡或收敛成功。
