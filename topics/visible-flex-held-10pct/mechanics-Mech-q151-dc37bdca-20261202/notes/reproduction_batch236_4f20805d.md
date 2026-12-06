# 第236批：原60°材料方向、实际相位档与H6剩余原曲线

会话 `Mech-q151-4f20805d-20261202`；仍仅原工程目录。第235批已推主`6525aad02042abbc3ec2083feb5519edaab81050`，实际run47595560239规划成功，四条真实握持已启动，作业分别为H4软自由145911634597、H2固定同步145911634629、H6固定同步145911634632、H4固定同步145911634653。本批四项独立调度，不改变这些正在运行的握持程序。

## 已保存的H150/.6 mm四条固定瓣幅曲线来源

0°、45°、60°、90°各25个原2985系数场，共100个控制；其中有97个不同x及97个不同的同x G5向量，四个登记零幅控制共用一个原场。仅0°自然A有完整同x G3（解析零向量）。原625控制库存与本次四角的原模型不同，必须按各自参数使用；现有H6/30的25个原控制继续由原材料空间任务处理。

92个正幅内部控制中88个由真实前一控制场接续；另外四个原producer明确标为own_signed_original：0/60/90°的i12、45°的i23。正式接收器把这些起点另列，不声称100个原场已经构成同一细空间连续支。四个零端各自还有从i23实际校正得到的末场，和登记公零的位移差约3.94–4.28e−8 mm；原x、父场、独立末场和共有场身份分别保留，不用近似相等替代原哈希。

原run47584571911/job145876525765，计算源提交ac3e4b463056e566170bf967a5deaec2b17ed9b3，原结果发表1e5bffb77a99a8f595845d96c3392d04070cb076。ZIP15963648560为4425301 B，SHA-256 03ebdf4775ce4a24fb121056ba92d965bf33643ed1f60ceedf7fd5af6f680282。正式小JSON登记所有源数组NPZ、原payload及记录索引哈希，大数组不提交。

根在当前可用JavaScript运行时执行原未修改receive函数：9份原输入逐件完整读取并核字节/SHA，总393350 B，单件均小于100000 B；13103 B输出与原正式JSON逐字相同。无新平衡、无新源积分；库存本身不使任何新增材料空间比较通过。

```sh
node scripts/receive_H060_four_fixed_curves_100_actual_fields_and_same_field_source_arrays_4f20805d.mjs . > "$Q151_OUT/H060_four_curve_inventory.json"
```

## 本批四个实际任务

| 任务 | 继续或读取的真实对象 | 仍保留的范围限制 |
|---|---|---|
| 60°M11材料方向 | 原run47565662588的227232586 B档；原.028 mm参考、4525行坐标和四个真实端点 | 先核原9行物理约束空间、白化和完整源响应；固定弦保留，未转成无约束60°稳定结论 |
| H8细角停止/H6松极全谱 | 原5815743 B和1424318 B两个ZIP | 按真实失败trace和候选；只从原谱读最低值及阈，不先改中性或未分辨分类 |
| H2/H4/D细方位档 | 原372531290/372253145/429734835 B三个ZIP，顺序处理后删除临时档 | 每体自己的145点上限、73粗场、真前驱、两源和四个天然参考；完整点数以原档为准 |
| Git原短对象探针 | 原登记catalog的不可变Git blob，再试八个来自不同原提交的小对象 | 仅传输诊断，不改原恢复器、不宣称全仓吞吐提速 |

60°原停止的141 B文档明确记录“Different original physical state, quadrature or eight-row affine frame”。修复不放松这个物理要求：先核原9行约束（6姿态+2谐波+固定弦）、原H0白化及原场；原D/L字节不同时，以相同物理允许子空间与真实源响应逐项重放确认。仍用原固定弦值.1682177821，仍是仿射诊断。

Git原探针先绑定了396295 B原catalog，而实际执行提交中的当前catalog为398564 B；两者Git blob不同，原前置身份检查无法通过。这是根据原代码与元数据的定位；没有读取未知大小的整份作业日志，也没有声称已测试过直接blob网络传输。新脚本只恢复已登记的原catalog对象，校验原长度和Git blob后继续；任何失败另出短JSON，现有恢复器保持。

四个稳定job参数文件已在第235批保存，运行时绑定如下：
- [fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d_job.json](../parameters/fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d_job.json)，SHA-256 ab9610aa22912a4887c3d0ad1f00dc9b8f40c2d89517b05ce38894d7c976d822。
- [read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d_job.json](../parameters/read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d_job.json)，SHA-256 84ec92170a6ac1eceb780704b64d626e1d3b353a51bf264ffb423865b24b7fc5。
- [read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d_job.json](../parameters/read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d_job.json)，SHA-256 2b4a308a394b8e889e75ad325f704935e05947e43d0feeafebdb29460c058e2b。
- [probe_registered_git_blob_transport_4f20805d_job.json](../parameters/probe_registered_git_blob_transport_4f20805d_job.json)，SHA-256 a28ecbb525c24dd1af606e53a27abe0cb438d560c312b183a14c75ed0cd17e2a。

在工程目录恢复原依赖后：

```sh
export Q151_GRID=/tmp/q151-original-grid
mkdir -p "$Q151_GRID" "$Q151_OUT"
python scripts/fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/a60-M11-endpoint-work-with-original-affine-rows-and-true-source-replay" --request parameters/fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d.json --request-sha b8644bd78fa8024e1bda3da2423382e1a954d3e6cf54e2d55977ad9b996a8232 --minutes 265
python scripts/read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d.py --plan ./parameters/read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d.json --plan-sha256 09ff83b817bbe057a566a70522a722aa43f91c0b86cd4be63e011f765e744367 --grid-dir "$Q151_GRID" --out "$Q151_OUT/read-H080-fine-angle-stop-and-H060-actual-polar-spectrum"
python scripts/read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d.py --plan ./parameters/read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d.json --plan-sha 225a9ee5f1d8d4a431d5a2b58482c7b0d5ee98cb3f3a55ae943ac20f0909bfa6 --grid-dir "$Q151_GRID" --out "$Q151_OUT/H020-H040-D150-actual-fine-history-tables-from-own-material-fields"
python scripts/probe_registered_git_blob_transport_4f20805d.py --registration ./parameters/probe_registered_git_blob_transport_4f20805d.json --sha256 b3715efcbea94b79c3da28069df6898c8cd37f351b592708a045f0de42f5886d --grid-dir "$Q151_GRID" --out "$Q151_OUT/probe-exact-registered-public-Git-blobs-without-donor-trees"
```

## 原规则刷新与验证

R49实际公共/私有仓main pull完成于2026-12-06 01:54:39.057898和01:54:41.969351 UTC，与R48间隔1798.819392和1798.746575秒；两仓根README及公开课题README未变。原规则job145911207257、ZIP15964512330为1722 B；完整rules1548 B和run1429 B已与官方ZIP元数据、原来源及成功状态核对。下一轮由唯一执行者约02:24继续。

[本批来源收据](../results/source_receipts/public_batch_236_sources_4f20805d.json)包含脚本、参数、原文本、实际归档和输出SHA。第235批的未修改原接收器与本批接收器各自报告对应原范围。正式真实握持仍224点，完整细空间往返仍0/16；各新任务的实际完成和2%比较等待回件，不用运行状态代替数值结论。
