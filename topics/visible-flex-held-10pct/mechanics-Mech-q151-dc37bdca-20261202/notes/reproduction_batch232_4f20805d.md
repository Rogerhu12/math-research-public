# 第232批：真实手持续程、局部折点邻厚及原工件读回

会话Mech-q151-4f20805d-20261202。本批接收三个已经完成的数值来源，root逐字核过31份原文本共718,137字节，直接执行原三个JavaScript接收函数，结果与待发布小JSON逐字及SHA-256一致；没有为接收重算平衡。

## 新接收的实际范围

| 原计算 | 本次接收的量 | 接收文件 |
|---|---|---|
| 第221次run47561527976，H150/.4 mm、固定指距、下极自由 | 原12个节点之后，去60°/65°/70°三个实际受理点；每指2.7801258365/2.8690240194/2.8857015630 N，上端及合矩+.060986996317/+.059995972723/+.055594839981 N·m。60°另有独立源及面读数，65°和70°为普通受理点。 | [原控制、梯度及真实前驱](../results/source_receipts/contact_H040_fixed_free_221_original_measured_load_extension_4f20805d.json) |
| 第226次run47577725236，30° K81/M9及45° K65/M11 | 30°的两源局部折点为h=.0040537828926264525 mm、C=6.609392475220471 mm；G5固定截面最低特征值+.000507791213。45°的M11中心增厚1%至.003122944693559952 mm后，局部最小幅反力区间为[2.38945877715,2.49025514295]×10⁻⁸ N。 | [实际源切线、局部折点与厚侧](../results/source_receipts/a30_K81_first_measured_fold_and_a45_M11_positive_neighbor_wall_4f20805d.json) |
| 第222次run47565662588，H150/.8 mm、固定指距、下极自由的独立去50°场 | K32→K36每指开口差.3641%、上/合矩差.2472%；细级每指13.0671330540 N、矩+.403564545761 N·m、总势.101654646239 J。1857维固定指垫切线全正，最低+.006806445120。共同面网11量中10项过2%，中面绝峰仍差2.51782048%。 | [独立受持、两源和逐量比较](../results/contact_H080_fixed_free_out50_true_K36_fine_kp256_4f20805d.json) |

30°局部折点还没有相邻空间与本级两侧确认，不记为已收敛h_c。45°厚侧的正区间为本局部支的实测，不称全局极小证明。独立50°场不并入从自然A开始的连续载荷历史；其已通过的量直接保留，中面峰的失败值保留，下一次空间细化按实际整圈控制峰区安排。

正式聚合表目前仍159点。第231批正在读49个既有点；第230批另八点及本批三点均已有真实前驱。全部实际接收并按工况/节点作并集后为219，不能在原读取完成前提前改表。

## 五个后继作业

### H150/.4 mm 固定指距、下极自由

从已签原419,366字节ZIP `15961236864` 恢复，SHA-256 `d4d18ec3d5ec5555dc14abe4e4d8605199cfd55b5940dc4686c13b9f95260b99`。原15个已受理节点全留；下一75°候选的实际x为 `f87b076e7e54056bdf3a3a0de9946c2f49e0509ad9e192fae8651b9e4f183ac1`，不是一个新的受理点。固定指垫没有弹簧坐标。恢复原G5梯度及已保存的材料切线作搜索工具，后续仍用当前形状的原源重新验收。

### H150/.8 mm 软指、两极同步

原第221批的数值工件已上传，但小结果发布失败。作业先验证ZIP `15961615371` 的6,229,966字节与SHA-256 `b8f3a1f5e3b1d83e047247cc0462a902dc663468f6a52f2411af6ab3b9cd4ad0`，核自身物理模型、原19节点和连续编号，再从原pointer确定实际末场及节点数，生成 `resolved_221_parent_registration.json`。之后仍由原恢复程序逐点核x、两弹簧位移d、全G5梯度、算子和真实前驱。没有按运行时长猜末端角，也没有再次求旧平衡。原ZIP只下载一次。

### 90° M13井鞍及M11薄侧，只读

已完成的两个数值作业都在发布阶段失败。本次顺序读取原工件：

| 原作业 | ZIP ID | 字节数 | SHA-256 |
|---|---:|---:|---|
| M13同厚.00218 mm的内部场、相连两支与实际源游标 | 15961920734 | 3,520,602,185 | `6f147a3790fa80d4b7a9ff17ffc27b5c222a062320c1e6d1e99199dad1ede729` |
| M11局部折点减薄1%的同支极小及有条件两翼 | 15960872269 | 2,729,190,533 | `c86304e982e04e9a1ff623abc29e7ae1f4200cb502286fc8a3304ee5a6a73de5` |

每次核完整ZIP后读取其本身索引、状态哈希和来源；上一个大ZIP退出临时目录后才读取下一个。只有M13共同负反力内部场到两根的真实连续关系和各自两源成立，才填写本级能垒、膜/弯差及其归一化值。完成状态、单根和保存游标分别可记录，不以原作业success推定这些条件通过。本作业不调用新的平衡求解。

### 30°局部折点减薄/增厚各1%

从同一个实测K81/M9 G5中心 `fffeba4f4f63be9452ae73eaf33b7b99ffe8ff8868707effc24c6442eb4842aa` 出发，分别取h=.004013245063700188及.004094320721552717 mm。恢复该壳本身的自然参考、4656×4648允许空间、八个约束和原556块全切线；原径向和厚度响应向量w、vh直接取该场。后继在新厚度求真实平衡和局部幅反力极小；仅在极小为负时继续两翼以检查正／负／正。原中心的切线不重组，其他厚度或方位的算子不作本案物理替代。

## 复现命令与准确参数

稳定作业JSON依次为：
- [parameters/contact_H040_fixed_free_221_actual_first_return_4f20805d_job.json](../parameters/contact_H040_fixed_free_221_actual_first_return_4f20805d_job.json)，SHA-256 `9eaa37efb02f3a82d85040cab2e27403e5f8d72cc6301fd98e105355704f8807`。
- [parameters/contact_H080_soft_sync_221_signed_archive_to_first_return_4f20805d_job.json](../parameters/contact_H080_soft_sync_221_signed_archive_to_first_return_4f20805d_job.json)，SHA-256 `12bfa4835ff2a3fad65e6ffc16b7ce0620d2ffa7b1d3f53615150ecacbebed52`。
- [parameters/read_a90_original_M13_pair_and_M11_thinner_wall_4f20805d_job.json](../parameters/read_a90_original_M13_pair_and_M11_thinner_wall_4f20805d_job.json)，SHA-256 `8ff0f673cb32adec9ea551d3f4ca6253799736a08681e0da3c11526868a3f5f2`。
- [parameters/fold_a30_K81_actual_099_neighbor_wall_4f20805d_job.json](../parameters/fold_a30_K81_actual_099_neighbor_wall_4f20805d_job.json)，SHA-256 `b45c822755c23bca35cfd693db24c0588d48f9a0021ed5f427966298e5115213`。
- [parameters/fold_a30_K81_actual_101_neighbor_wall_4f20805d_job.json](../parameters/fold_a30_K81_actual_101_neighbor_wall_4f20805d_job.json)，SHA-256 `71892cbafcef91bb98e1fbd52a7e5c442aab361bb5c99b84970278931dd32dca`。

在对应运行的 `source_sha` 检出本目录，按[复现入口](../REPRODUCE.md)恢复输入和依赖后执行：

```sh
python scripts/contact_H040_fixed_free_H080_soft_sync_selected_material_from_221_4f20805d.py \
  --registration parameters/contact_H040_fixed_free_own_first_return_4f20805d.json --registration-sha256 2f2e39e52e968c85ba9a0b894c9959c499f57bbf50ebabdfa41022c9c35be2c0 --cache "$Q151_CACHE" --grid-dir "$Q151_CACHE" --out "$Q151_OUT/contact-H040-fixed-free-from-70-to-first-return" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume parameters/contact_H040_fixed_free_221_actual_first_return_4f20805d.json --resume-sha256 6db2c5ff6f04ea2feab7626835bc89d2302f7c857156cdd68d23419834668433

python scripts/contact_H080_soft_sync_221_signed_archive_to_first_return_4f20805d.py \
  --registration parameters/contact_H080_compliant_sync_first_return_phase_4f20805d.json --registration-sha256 b47e464f03ab9bbc1b7199a0e6397e61187392bd891dd83ab1d54a9a55f656c5 --cache "$Q151_CACHE" --grid-dir "$Q151_CACHE" --out "$Q151_OUT/contact-H080-soft-sync-from-signed-221-archive-to-first-return" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume parameters/contact_H080_soft_sync_221_signed_archive_to_first_return_4f20805d.json --resume-sha256 bc8b8f6fddef4ae841760f16767661da2bb3d09ca5c5e784ce82db0c0f5910ca

python scripts/read_a90_original_M13_pair_and_M11_thinner_wall_4f20805d.py \
  --grid-dir "$Q151_CACHE" --out "$Q151_OUT/a90-original-M13-pair-and-M11-thinner-wall-readback" --registration parameters/read_a90_original_M13_pair_and_M11_thinner_wall_4f20805d.json --sha256 bd521843989496f55a286fa75f46920935dee96630eef37f786f1043fc98b0c4

python scripts/fold_a30_K81_actual_neighbor_walls_from_first_local_center_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_CACHE" --out "$Q151_OUT/a30-K81-first-local-fold-099-neighbor-wall" --request parameters/fold_a30_K81_actual_099_neighbor_wall_4f20805d.json --request-sha 7cbc42b53fecec60253c964adb22ba7d62bfee3f75c772ef3e860219fc11d1f8 --minutes 265

python scripts/fold_a30_K81_actual_neighbor_walls_from_first_local_center_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_CACHE" --out "$Q151_OUT/a30-K81-first-local-fold-101-neighbor-wall" --request parameters/fold_a30_K81_actual_101_neighbor_wall_4f20805d.json --request-sha 9053e198f4ccd5a21c2d47ab2e18a269f386293aef7aedec663edf2accf4e200 --minutes 265
```

原三个纯接收入口为[三点载荷](../scripts/receive_contact_H040_fixed_free_221_original_measured_load_extension_4f20805d.mjs)、[30°/45°原源](../scripts/receive_a30_K81_first_measured_fold_and_a45_M11_positive_neighbor_wall_4f20805d.mjs)、[H8独立细化](../scripts/receive_two_H080_fixed_actual_local_refinements_4f20805d.mjs)，对应参数逐一绑定原提交、路径、字节数及哈希。新任务尚未形成物理结果；静态接口及原接收器重放不等于新数值任务已经运行通过。

## 文稿、规则与容量

REPORT第1–10节、11.7节及20幅原图链接保持；本批只更新上述实际范围与逐量状态。H8旧K32行及旧相邻比较保留在专题记录。根/课题README沿用R46实际两仓pull的未变哈希，下一次规则刷新仍按实际完成时间计。

第231a提交 `6d0d5978a2b2de7048ef3fd8671951e38754f388` 将129份同字自有重复记录换成指向109份已核常规原件的相对链接，净释放1,298,659字节。该提交没有修改物理数据、报告或流程；原身份与恢复路径在 `parameters/exact_registered_grip_replays_from_runs_219_220_4f20805d.json`。本批按实际新树重新核总量，不重复计算此前已释放额度。大数组留原工件，仅提交生成脚本、参数及哈希。
