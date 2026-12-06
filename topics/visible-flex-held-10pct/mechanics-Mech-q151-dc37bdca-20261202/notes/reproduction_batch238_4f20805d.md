# 第238批：真实握持续算、60°新增材料方向与共有零场

本批仅修改本工程目录。固定自然A、PA12、E=1300 MPa、ν=0.38及原几何非线性/材料线弹性Koiter模型，验收仍为原相邻两级相对差2%。已接受的数值和原积分数组直接复用。Q0正式受理仍224个真实控制、完整细材料空间往返0/16；新增作业的排队或进程成功不计作新的平衡或收敛结果。原第1—10节、11.7节及20个图引用保持逐字不变。

## 1. 60°原井与鞍的M11新增虚功

纯接收器 `receive_a60_M11_measured_virtual_work_at_the_two_affine_M9_roots_4f20805d.mjs` 按16份独立完整原短文件、155193字节输入重放，输出18553字节与已签结果逐字一致。运行47595795869、作业145912396702、源提交21ad5683033cfd43cb4c96b04638e0ec59269276；原发表9520373f929367300ce95cf2200e01c311846121；原ZIP 15965808584、228386868字节、SHA-256 `0ccfe89736df6dd621d382532d6d68b7105ea8470aa727fcd3743742ad7b67de`。完整准确身份以[本批收据](../results/source_receipts/public_batch_238_sources_4f20805d.json)内官方工件字段为准。

在同一实际h=0.0019089911941051888 mm、原仿射材料弦0.16821778205495375处，M11共有4525物理系数、4516固定控制方向。新增780个方向的原G5虚功无穷范数：井2.52967289e-5、鞍2.03737590e-5；原允许空间残差约1.4352e-11和1.3121e-11。扩大空间后的这两个原场尚非新驻点。已测的选定方向曲率为正，并不足以给出完整空间稳定性；原M9差能5.61165781169e-10 J继续保留，M11差能、临界厚度和完整惯性本批不填数。

新增M11作业先在原共同负曲率中场测缺失材料块并松弛，再由该实际中场追踪同支井、鞍。恢复六套原3745维源场梯度/完整切线和四套已测4525维端点虚功，避免重算原780方向。新位置的源积分仍按原完整实现计算。单job共享实际中场，不能将互不相连的低能场相减叫同支能垒。

## 2. 两项Q0实际续算

H150/.6 mm固定指距、下极自由的原47574088671/job145843383540在预算结束时已保存真实连续档；其step7停止，工件上传成功，原主分支小档发表未成功。已核官方ZIP 15966038840、134138998字节、SHA-256 `26948424754965546bc63d90989bd1e877f400b695c3d33a0061b9ad348081f1`。新入口由该已签ZIP实际节点数决定末点，复核14个旧前缀控制、原梯度/切线、模型和前驱；本批不预猜新末角。原4131系数/4125方向保持，未套用639系数的搜索更新。

H150/.2 mm软指、下极自由去295°原1931系数2048积分终场已保存。第226批4096独立读回在任何新积分之前因原ZIP未含附加诊断 `field/fine_trials.jsonl` 停止。原完整错误2277字节、SHA-256 `dfd5a5db37ee674fdb99e76c67f23a26996dc90af158c7fd70f9ed4032ecea28`。修复仅在原工件确实没有此逐次附加日志时保存其缺失声明；原终场、两源数据、梯度、坐标、前驱和已有部分积分仍严格核验。物理参数8838cf8c…和原恢复参数c264757d…未改。

## 3. H150/.6 mm共零场：从实际第2次迭代继续

原47574088671的共有零场job写出 `incomplete.json`，理由是未完成的源能量试算前保存了已接受迭代。即使包装的solver_step为success，这也不是完成平衡。原G3 328/328块、G5 556/556块与24个新增材料方向均已保存。第0、1、2次迭代实际总能分别为0.043882930486140344、0.04388290388186875、0.04388288038879587 J；完整允许方向梯度无穷范数分别0.014028360976489714、0.01048761777082198、0.006678511064187081，原状态仍为correcting。

第2次3009系数物理场SHA-256为 `3036ead93998c84bac00a400498a3139b67cdf0c55825dc24e25d4d9039232f6`。原同x的3001维梯度与真实迭代BFGS逆已保存，不从初始场重走。原25次标量能量试算累计12710.012327821秒；3次普通梯度试算1542.333972881秒。新入口仅为原模型启用已有的材料样本映射缓存，读取相同Koiter采样，仍走原校正、线搜索、约束和验收。缓存不可用则回到原采样；不因缓存宣告任何物理收敛或实测加速。

原ZIP 15966501415、285366697字节、SHA-256 `364a1b058fc071e36aa35843631dc01a70255306d8fa63e81ef3413cee11a8a2`。最终入口源码2875字节、SHA-256 `e489d277d04433b5c840fa5d86b52a87e5faf05768159a11da53eeba15d68e4c`；哈希函数的两处路径参数已在复核时改为Path。该修改仅修入口类型。

## 4. 实际细方位图与原文件恢复

五条已完成的145控制方位历程只读原CSV、各场来源和原图索引。脚本依次读取五个原工件，核来源、145个真实控制与逐场哈希，再把原PNG完整字节作为一维uint8数组保存在标准压缩NPZ。没有重画或重积分；若原档没有完整图则明确记录缺失。原H6已有三图继续引用。

原图取回命令：

```sh
python scripts/read_five_complete_fine_phase_original_plot_members_4f20805d.py \
  --extract-from /tmp/q151-downloaded-output --out /tmp/q151-original-fine-phase-png
```

取回会核整个NPZ及每张原PNG的字节和SHA，才写出PNG。此次NPZ属于Actions工件，不提交大数组。附带普通JSON精确重复候选检查只列建议，既不改文件也不删除原数据。

公共恢复器新增可选Git短对象预取，限已登记且原校验认定缺失的普通文本小对象；先核实际对象类型与字节。原逐文件donor提交恢复、模式、字节、Git blob及SHA-256门全部保留，任何可选预取故障均走原路径。第236批实测8个原blob的传输是0.24414766299992152秒，该数不外推为全档加速。新预取的实际耗时与完整原收据校验结果由本批必要作业记录。

## 5. 准确调度与复现

所有相对路径从本工程目录解释。统一入口文件只表示最近一次调度；下表各稳定job文件和本批收据保留准确argv。工件中的run.json绑定实际源提交；尚未发生的作业输出不预先登记结果。

| 顺序 | 原入口或稳定job | 作用 |
|---:|---|---|
| 1 | `rules_pull_private_sparse_index_4f20805d.py` | 真正部分检出并pull两个仓库，记录根README身份 |
| 2 | `contact_H060_4131_continue_from_signed_latest_measured_history_4f20805d_job.json` | 从已签最新实际末场继续首个往返 |
| 3 | `contact_H020_1931_independent4096_from_signed_terminal_arrays_4f20805d_job.json` | 完成原295°终场独立4096积分 |
| 4 | `fold_a60_M11_actual_connected_pair_at_the_measured_wall_4f20805d_job.json` | 同一实际中场的M11井和鞍 |
| 5 | `read_five_complete_fine_phase_original_plot_members_4f20805d_job.json` | 读取原PNG和普通JSON重复候选 |
| 6 | `H060_common_zero_joined_field_mapped_from_actual_iteration_two_4f20805d_job.json` | 原共有零场第2迭代及原数值逆接续 |

实际请求：

```json
{
  "jobs": [
    {
      "name": "rules-refresh",
      "script": "rules_pull_private_sparse_index_4f20805d.py",
      "args": [
        "--work",
        "{grid}/rules-checkout",
        "--out",
        "{out}/rules.json"
      ]
    },
    {
      "args": [
        "--plan",
        "{task}/parameters/contact_H060_first_phase_and_chronology_4f20805d.json",
        "--plan-sha256",
        "35c1e69ca49d8f70d8e26600da47a0ca583b431acc8038c887f3518a248825e9",
        "--cache",
        "{cache}",
        "--grid-dir",
        "{grid}",
        "--out",
        "{out}",
        "--through-index",
        "144",
        "--release-action",
        "register",
        "--kernel-cache-mib",
        "-1",
        "--tile-rings",
        "4",
        "--minutes",
        "270",
        "--resume",
        "{task}/parameters/contact_H060_4131_continue_from_signed_latest_measured_history_4f20805d.json",
        "--resume-sha256",
        "1fd8ee50b1d1ed90928ae0bd13e603efc6172e403feee971465c95fb2d76f75a"
      ],
      "name": "contact-H060-fixed-free-from-last-actual-4131-state-through-first-return",
      "script": "contact_H060_4131_continue_from_signed_latest_measured_history_4f20805d.py"
    },
    {
      "args": [
        "--plan",
        "{task}/parameters/contact_H020_K36_membrane_window_measured_source2048_4f20805d.json",
        "--plan-sha256",
        "8838cf8c1fa9b0cb4151c03653e07607ea3f1c5ecc7660040d627df84ebc8375",
        "--cache",
        "{cache}",
        "--grid-dir",
        "{grid}",
        "--out",
        "{out}",
        "--minutes",
        "270",
        "--kernel-cache-mib",
        "14000",
        "--tile-rings",
        "4",
        "--resume",
        "{task}/parameters/contact_H020_soft_free_1931_actual2048_independent4096_partial_4f20805d.json",
        "--resume-sha256",
        "c264757df6e9e0bd1e88554d94e07a147d3102211bd2dbbe52b35ee1c32aa72d"
      ],
      "name": "contact-H020-soft-free-295-1931-finish-independent4096-from-terminal-arrays",
      "script": "contact_H020_1931_independent4096_from_signed_terminal_arrays_4f20805d.py"
    },
    {
      "name": "a60-M11-connected-affine-well-and-saddle-from-original-middle-and-endpoint-work",
      "script": "fold_a60_M11_actual_connected_pair_at_the_measured_wall_4f20805d.py",
      "args": [
        "--cache",
        "{cache}",
        "--grid-dir",
        "{grid}",
        "--out",
        "{out}",
        "--request",
        "parameters/fold_a60_M11_actual_connected_pair_at_the_measured_wall_4f20805d.json",
        "--request-sha",
        "65722e5572e8d71f98213e4c2d9bf10a35bc4bdf1fc148157a963ab7f4147d33",
        "--minutes",
        "265"
      ]
    },
    {
      "name": "read-five-complete-fine-phase-original-plot-members",
      "script": "read_five_complete_fine_phase_original_plot_members_4f20805d.py",
      "args": [
        "--registration",
        "parameters/read_five_complete_fine_phase_original_plot_members_4f20805d.json",
        "--sha256",
        "9d2e7bae0dfbe9d4e18f3696324d21be41ef956d542c459d74101d6e3bddbafa",
        "--grid-dir",
        "{grid}",
        "--out",
        "{out}"
      ]
    },
    {
      "name": "H060-common-zero-joined-field-from-iteration-two-and-saved-real-inverse",
      "script": "amplitude_H060_zero_from_its_saved_joint_iterate_with_mapped_samples_4f20805d.py",
      "args": [
        "--cache",
        "{cache}",
        "--grid-dir",
        "{grid}",
        "--out",
        "{out}",
        "--plan",
        "parameters/H060_common_zero_field_fixed_CS_joint_24_material_directions_4f20805d.json",
        "--plan-sha",
        "0771b673d4d82871a5b752da52efc5a13fd0074619dd6f20d1467226711c2a1b",
        "--minutes",
        "268",
        "--max-steps",
        "80",
        "--resume",
        "47574088671/1/H060-common-zero-joined-material-field-five-rotated-actual-controls/15966501415/364a1b058fc071e36aa35843631dc01a70255306d8fa63e81ef3413cee11a8a2"
      ]
    }
  ]
}
```

## 6. 规则、容量与范围

上次已成功R50真实双仓pull为2026-12-06 02:24:45.172699/02:24:47.959146 UTC，public根README b9484a599d60e395cafa7258690df32bca330fc2、private根f91824ac60d4bc6180e9920d249caacfde83f714，均未改变。旧rules运行第50次后的单job重跑未产生新attempt，不能算R51；本批首项重新执行原已受理双仓pull脚本，实际回件后登记。

所有文本原件整份读入且每件少于100000字节，二进制只核元数据和签名，实际数组由Actions操作。最近容量整理主a0f5af5f43fd5f9c4cc90f0a8ee6f517feb1a663、工程tree 409685f57d5cc32b8b5f2e755bdff6edb537e92f为199611077字节；实际推送再按新树增量检查严格小于200000000字节。整理只把已核逐字重复文件变为指向既有原件的相对链接。正常expected-head CAS保留并行研究更新。

六条自由方位粗/细圈、既有能量和手力读数直接复用。加载步长与材料空间分别列。0.6 mm实物反复手玩的全程峰值、全细空间往返和完整松手判断仍待正在运行的真实接触数据；不把未收敛计算写成证明。
