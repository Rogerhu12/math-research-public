# 0.6 mm 独立 2.5° 路径的真实断点续算

所属会话：`Mech-q151-4f20805d-20261202`。这里只改执行层，不更改原方位控制、自然 A、材料坐标、壳能或验收门槛。

## 已有来源与续算范围

run `47309669649`、case `H060-cached-canonical-F5-actual-prefix-resume-step2p5` 的实际 17 行为 0° 至 40°。原 `run.json` SHA 为 `9bb55b4049bfa63b7da2d154c7df1f716c057ae88f1c84c1d7049ebcac91ba3a`；artifact `15850652197` 的 ZIP SHA 为 `4870b1317a900b4dfc214b0ef22fc0c5b93d2f9667946222fe5eef1cd52a674c`。已完成的点、逐点实际父、两源梯度和自然参考直接恢复。

42.5° 的真实断点是 `cycle_017` 第 5 次迭代，节点合同 `1d77d52c4938209ed9e40e576e8bae8d464dcd5d00a02f7e12f56d4ae010f848`，x SHA `b166f2275723a0f3115d540ee1664d91b8859cdb0327f0e3651730da93b45400`。它尚非驻定，也没有保存可恢复的数值梯度或 BFGS 逆；续算先对该真实状态补一次源梯度，后续数值超时才保存相应同状态数值缓存。数值逆的特征值不用于物理稳定性结论。

执行参数为 [`amplitude_H060_actual_iteration_cached_history_step2p5_4f20805d.json`](../parameters/amplitude_H060_actual_iteration_cached_history_step2p5_4f20805d.json)，SHA `84c7410a8b99ebe028776d70e7c1eea563380f7d3f54c15430b32038256d7f3f`。其原物理程序为 `04ca5ad247f10eca7f396ae2a8977693273c9df7226dc460c79dc9e4fb28803f`，原物理参数为 `663f74412b3a30b0f7c5f3410ee19a081ffa8ee7b0113ff12387ddad28ad6a4a`，原物理合同仍为 `3ddc0cf3763678ec9ed1c69b0cd4640ebb9f9ecb49caae9f04b16aeaebeff4e7`。145 个预定角位置都保留；单次运行时限只影响何时保存断点。

## 已执行的检查

对本参数实际导入原程序并调用两个 AST 适配器，反向撤去执行层修改后都与原语法树完全一致。原 work AST SHA 为 `7e70a3eb7315c73a3ddbdb2e2054fd17dff04dc9466a248cdadfcf3100ad1401`，只改未开始节点的两句初值预测；原 corrector AST SHA 为 `497f9c2c79e3e5625440b6708c782cf89cf5bf7802d7dbf33d4aea41e564d2cc`，只增加实际数值状态的保存与恢复。此检查没有进行新的壳积分或求解。全部登记依赖 SHA、移除执行元数据后的原物理参数相等性均已实际通过。

可复现运行参数完整保存在 [`amplitude_H060_actual_iteration_cached_history_step2p5_job_4f20805d.json`](../parameters/amplitude_H060_actual_iteration_cached_history_step2p5_job_4f20805d.json)。由同一工作流执行该 job，`{cache}`、`{grid}`、`{out}` 使用工作流创建的位置。

## 收敛边界

两条独立角步路径只在共有的 5°–40° 八点通过九种物理量的原 2% 核对，见[接收结果](../results/source_receipts/H060_actual_F5_step5_vs_step2p5_prefix_to40_4f20805d.json)。这是实际加载前缀的角步核对，尚不是完整往返路径或空间收敛。粗步 45° 零面事件有自己的真实前驱；本细步路径保留自己的 40°→42.5° 前驱，不能把粗步事件伪装成独立细步的既有节点。
