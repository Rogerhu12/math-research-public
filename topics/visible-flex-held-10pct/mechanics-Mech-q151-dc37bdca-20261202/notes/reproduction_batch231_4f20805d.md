# 第231批：原握持载荷读回与 H150/.2 mm 的30°整条定幅曲线

会话：Mech-q151-4f20805d-20261202。本批没有新增受理物理解；正式连续握持表仍为159点，已受理半幅点直接沿用。当前提交只登记下列两个作业及两个已实际完成的两仓规则刷新。

## 1. 读取已实测的49个连续握持控制

第229次运行 `47584571911` 的作业 `145876525783` 在原读取程序的高阶源梯度归属检查处停止。原完整日志68,940字节，SHA-256 `36caae24360b7100ee16d74ee99a1ce2bcad268f6b009fd864e8c15dce54fccd`；失败清单和原档登记见[本批参数](../parameters/read_ten_actual_grip_prefixes_from_registered_fields_4f20805d.json)。

生产者在原ZIP中把接触参数记作 `[96,3072,128.0,1.0]`，登记JSON记作数值相同的 `[96,3072,128,1]`。对JSON文字签名时，两种写法分别得到 `7a3b54b8c633a4363e5d3b7e92df96dfe6a61abd56d93065eda792971df012f2` 和 `647f2cfb66f0f6fc94c5893359758cef2f6f9fc3b4e54338816504371f6512c8`。修复在核过完整ZIP、原物理模型与登记模型相等、原路径指针和旧受理节点之后，按原ZIP中的原写法计算归属哈希。639个系数、同形状全梯度、有限性、每个形状和梯度的哈希以及真实前驱检查均不变；不进行新的积分或平衡求解。

[稳定作业JSON](../parameters/read_ten_actual_grip_prefixes_from_registered_fields_4f20805d_job.json) · [读取程序](../scripts/read_ten_actual_grip_prefixes_from_registered_fields_4f20805d.py)。原十档带来的49点全部读回并核过后，才能把当前159点更新为208点；第230批已接收的另八点随后作实际并集，不能预先写成216点。数量变动表示原结果收录范围，不表示新增物理解。

## 2. H150/.2 mm、30°的25个原定幅控制

原625场保存在运行 `47577725236` 的数值工件 `15957288169`，29,019,861字节，SHA-256 `5fb601366b978bf7f53482aa72b2058924594223c5f7718f16cdfd4c93a85c56`。本作业只读取其中H150/.2 mm、30°的25场：`C_i=8.977422205948898(1-i/24) mm`。每场原2985个系数、相邻真实前驱、原点结果和已存在的同形状G5梯度按原哈希复用；零端还已有同形状G3全梯度。

该壳自身的24个材料方向和36个中点方向构成3045个物理系数，保留两个幅值/方位条件与六个整体位姿条件后，固定截面为3037维。原自身自然态矩阵及原中点边块直接读回，不把其他厚度的矩阵作为本壳物理算子。必要的新方向扫块同时给出同一物理形状上的能量，初始松弛目标使用这一同形状能量，原标量另存为两级比较基线。所有原源读数、材料方向、自然态补空间及积分规则的身份检查保留。

`i=12` 的已接受半幅结果来自 `47553641714`，文件 `material_midpoint_responses.json` 的SHA-256为 `f06b823e86bb704cb5d8e1444beab2c2d2d72971dc803c54a6d02d6bef6d985b`。其原2985→3009→3045场的联系分别由已登记场哈希绑定。本批不再次积分或松弛该点。其余24个控制各自从本控制的原场开始，在同一完整材料空间内松弛，逐项报告能量、膜能、弯曲能、反力、力矩和中/内/外面最大应变的两级相对差。仅通过各项实际门槛的量才标为已收敛；对原625场的保存不等于曲线空间收敛，本批同控制松弛也不自行证明不同C之间唯一的连续分支或全局极小。

[稳定作业JSON](../parameters/H020_fixed30_preserved_fields_own_material_space_4f20805d_job.json) · [参数与原工件身份](../parameters/H020_fixed30_preserved_fields_own_material_space_4f20805d.json) · [原场读取](../scripts/amplitude_H020_fixed30_preserved_curve_fields_4f20805d.py) · [同形状新方向积分](../scripts/amplitude_H020_fixed30_shared_material_sources_4f20805d.py) · [松弛与逐量比较](../scripts/amplitude_H020_fixed30_from_preserved_fields_in_own_material_space_4f20805d.py)。

原G3/G5峰值的最终形状归属按原生成程序的调用链核对；没有把预测种子的峰值或另一个积分源的峰值代入当前场。[原生成程序与最终形状归属复核](H020_fixed30_original_G3_face_peak_field_ownership_4f20805d.json)记录各源文件的提交、字节数和哈希。

## 3. 原命令

在本批运行的 `source_sha` 检出后，从本工程目录执行，先按[复现入口](../REPRODUCE.md)恢复原输入。稳定作业JSON中的参数与下列命令一一对应。

```sh
python scripts/read_ten_actual_grip_prefixes_from_registered_fields_4f20805d.py \
  --plan parameters/read_ten_actual_grip_prefixes_from_registered_fields_4f20805d.json \
  --plan-sha256 3c6171383819d651e9ca61ee2a2dcb9147faf0fed416a1e8579f476c0b562071 \
  --grid-dir "$Q151_CACHE" --out "$Q151_OUT/grip49-read"
python scripts/amplitude_H020_fixed30_from_preserved_fields_in_own_material_space_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_CACHE" --out "$Q151_OUT/H020-30-curve" \
  --plan parameters/H020_fixed30_preserved_fields_own_material_space_4f20805d.json \
  --plan-sha ed931c2fac8f2feb1037231764dd700bd42ba898f549c8a1ec639548d374d49b --minutes 268 --max-steps 80
```

脚本按实际形状和已完成块写游标；若时间预算用尽，后继从该真实游标继续，不将预算截止当作受理点。大数组仅保存在原工件，仓库只提交生成代码、参数和哈希。当前终端仍不可用，本批代码经过原接口逐项检查，尚不把未启动的远程运行称为运行验证。

## 4. R45/R46实际规则刷新

R45在2026-12-05 23:54:45.310343 / 23:54:50.870317 UTC分别完成公开/私有仓库部分检出后的真实main pull。R46在2026-12-06 00:25:04.117683 / 00:25:09.085397 UTC完成，距各自上一次实际pull分别1818.807340 / 1818.215080秒。两个根README及公开课题README均未变；不重复读取未变正文。

[45原结果](../results/source_receipts/rules_run150_attempt45_original_4f20805d.json) · [45工件](../results/source_receipts/rules_run150_attempt45_artifact_4f20805d.json) · [46原结果](../results/source_receipts/rules_run150_attempt46_original_4f20805d.json) · [46工件](../results/source_receipts/rules_run150_attempt46_artifact_4f20805d.json)。root已核原结果、原运行清单以及官方ZIP字节数和SHA-256。
