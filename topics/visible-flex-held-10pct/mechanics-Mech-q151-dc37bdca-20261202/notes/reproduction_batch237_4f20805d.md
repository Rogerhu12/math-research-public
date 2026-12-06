# 第237批：两条真实握持接续与六组方位往返

会话 Mech-q151-4f20805d-20261202。范围仍为本工程目录；Q5的用语更正沿用，Q0—Q4继续。已接受场直接使用，本批不把尚在执行的任务记作数值结果。参数、原文件字节数、SHA-256、原提交和运行号统一见[本批来源](../results/source_receipts/public_batch_237_sources_4f20805d.json)。

## 1. 两条必要的Q0计算

| 稳定作业参数 | 已有实际来源 | 本次计算 |
|---|---|---|
| [H8软指同步70°—90°细角](../parameters/contact_H080_refined_history_from_recorded_70_to90_coarse_angles_4f20805d_job.json) | 原19个0°—90°粗角实际场；70°母场x为3d499a73a6e0fdcb65a1794607453d67696f859f53c4d90d0fda6ca147b1f899，端点ca730aaf4509723d6f727d0f9495103fd2acf49a71f058beeb2f292907b68727 | 从原70°真实母场依次求72.5°、75°、77.5°、80°、82.5°、85°、87.5°、90°，保持原接触、两弹簧、允许材料空间和逐点接受门槛 |
| [H8软指自由270°独立源续读](../parameters/contact_H080_soft_free_3011_8192_from_actual_first_scalar_checkpoint_4f20805d_job.json) | run47571135896/job145834018523，ZIP15965012855，1393604 B；原物理末场x为1f49b43302d17af021c07ca4cc60d0f7d52cc62f84d3f12d4711a644af71d20c | 从36620 B的真实8192源部分数组续读，不重组已保存的4096/G3本场数据 |

细角原任务并未接受任何新细角节点。第236批读回的原失败文件5953 B明确给出fine_nodes=[]、local_pointer=null。19个原粗角的场、端点及前驱一致；唯一错误是把原二进制角14.999999999999998°、29.999999999999996°、59.99999999999999°强求等于整数15°、30°、60°。本次仍逐字核行与原文档的实际角，并恢复原物理生产者的绝差小于1e-10°检查。没有舍入或改写原数据，也不跳过实际70°母场到新节点的关系。

独立源任务原停止为TimeoutError，正在8192源的同场积分内。25个续算成员的SHA逐项与原run.json相符；新的计数从原NPZ游标读出，不能从预算或旧计划推测。二进制数据不读入对话、不提交副本。

## 2. 只改变搜索效率的三个限定模块

四个已测H2固定指距/下极自由控制为50°、55°、60°、65°。原完整成本表记有188次G5梯度调用、累计7348.565677357 s，25次真材料矩阵调用、累计4309.775203744 s；这两类调用中梯度占63.0327%。四控制各用44.68—51.80 min。初始真实步长约.334、.315、.314、.307，原首方向11个实际试探中7个拒收；原拒收点的接触分量没有保存，实测速率改进仍为空。[原成本与拒收](../results/source_receipts/contact_H020_fixed_free_measured_first_trial_scales_and_rejections_4f20805d.json)。

本次仅在上述H8同步细角实例装入三个模块：

1. 首步使用相邻已接受场的原G5梯度弦信息，在原试探预算中优先选择一个受限候选；保留原后备试探及完整材料接受。
2. 接触与弹簧的当前能量超过原Armijo上界且留足数值裕量时，利用经核正材料二次型的非负壳能下界提前拒收。该事件记作下界拒收，不伪造完整能量或梯度；其余候选仍做原完整G5读数。
3. 独立搜索矩阵仅用同一控制、同一W、两个实际接受场的完整原壳梯度更新。真实材料H保持原样，接触/弹簧矩阵逐态按原式计算，原每六个接受步刷新H及其他刷新条件不变。曲率、字段或数值检查失败立即回原搜索矩阵；全量最终驻定、姿态、两源与谱检验不变。

新增材料割线日志保留真实y−H0s与y−Bs、曲率及是否采用；本批尚无这些模块的实测速率，不能预填节省比例。旧235批四条正在计算的握持历程不作在线修改。

## 3. 六组完整的自由方位循环

H150的.1、.2、.4、.6、.8 mm与D150/.6 mm现在各有5°步73点及2.5°步145点的实际0°→180°→0°路径。H1/H8两组及H2/H4/D三组分别由第234、236批的原档短读得到；不是重新积分已接受状态。全部原CSV、自己的天然材料参考、终态x和文档签名均由接收器逐项核对。

[六组共同角步和同角去返表](free_phase_loading_step_and_return_comparisons_4f20805d.md)把两类比较分开。近零参照处的相对超过2%项保留，同时列绝对差及零分母；不能把这些项改记为通过。D150在135°的去返幅差约1.5391e-7 mm、矩差约3.2251e-9 N·m，大于舍入尺度。H1/H8在45°到135°各37个细步控制近零幅，邻点42.5°和137.5°仍有非零幅；该采样只给转入/离开区间，不给精确连续跳变角。

加载步长核对依然限于各自F5材料空间。它不替代材料方向加密，也不由响应量回零推断全部位移场逐点回到A。现有已实出的完整PNG继续引用，新增145点CSV可直接复画。

## 4. 90°临界厚度及H6实际松极

90°M11局部折点h=0.00227999044496 mm的两侧现均有同支实场：薄1%为正/负/正反力三截面；厚1%的局部最小反力区间为[1.7875920644e-8,1.9223376178e-8] N，位置C=7.383490632487265 mm。厚侧六项G3/G5工程响应过2%。M9→M11的临界厚度相对差0.71829555%已过，折点C相对差2.29348220%另列未过。同厚井鞍差能的18.05%误差仍由正在计算的M13两条支路核对，不能被临界厚度已过代替。[原同支两侧与折点](../results/source_receipts/a90_M11_measured_two_neighbor_walls_and_local_fold_4f20805d.json)。

H6实际去45°松开极片、保留腰部的完整4131维谱，最小值−3.9156620525e-5，原数值分辨阈值25.0914351787，4130个值位于零带内、没有值低于负阈值。绕两球心连线的刚体中性转动由原场直接核出；正交于它的其余方向正定性仍未分辨。此前实测幅比1.000018433584812、总势能2.6450253819e-11 J、两指残力约.00013 N直接保留，不把此谱写成严格稳定或失稳。[实际谱、两步方向核对及原场](../results/source_receipts/H060_out45_polar_release_complete_tangent_and_mode_resolution_4f20805d.json)。

## 5. 原件重放与复现入口

五个原JavaScript接收函数在独立完整原件上逐字重放，通过字节及SHA核验。按每个接收器消费计为53件、920483 B；每个原文件均小于100000 B。重叠引用仍各自按其原归属核对。重放只用原纯函数，不声称本地已执行Python或Node命令行。

在本工程目录、取对应运行的source_sha后，数值作业按以下原参数运行；Q151_GRID指定恢复源文件目录，Q151_CACHE为工件缓存，Q151_OUT为输出目录。环境和源恢复见[REPRODUCE](../REPRODUCE.md)。

```sh
'python' \
  'scripts/contact_H080_refined_history_from_recorded_70_to90_coarse_angles_4f20805d.py' \
  '--registration' \
  './parameters/contact_H080_compliant_sync_first_return_phase_4f20805d.json' \
  '--registration-sha256' \
  'b47e464f03ab9bbc1b7199a0e6397e61187392bd891dd83ab1d54a9a55f656c5' \
  '--cache' \
  "${Q151_CACHE}" \
  '--grid-dir' \
  "${Q151_GRID}" \
  '--out' \
  "${Q151_OUT}/contact-H080-soft-sync-from-true70-to90-eight-fine-controls" \
  '--through-index' \
  '144' \
  '--kernel-cache-mib' \
  '-1' \
  '--tile-rings' \
  '4' \
  '--minutes' \
  '270' \
  '--resume' \
  './parameters/contact_H080_soft_sync_206_actual_first_return_4f20805d.json' \
  '--resume-sha256' \
  'bfb4f36bce0676c6945c9fb1c3f99634f0d7fbe98868b08a7f4e1ff6983b099a' \
  '--segment' \
  './parameters/contact_H080_refined_history_from_recorded_70_to90_coarse_angles_4f20805d.json' \
  '--segment-sha256' \
  '8f93d1f7f5b75bf5787d11cc01a6595e3062ba8f3a0aa10a8eeb3ea8c667e452'

'python' \
  'scripts/contact_H080_soft_free_3011_actual_4096_upper_source_cursor_4f20805d.py' \
  '--plan' \
  './parameters/contact_H080_soft_270_pressure36_and_twelve_phase_4f20805d.json' \
  '--plan-sha256' \
  'b65dd125fb7627e75aa0b9133e0341da746dc86ccf82894df4ee4c9e48c81ecb' \
  '--cache' \
  "${Q151_CACHE}" \
  '--grid-dir' \
  "${Q151_GRID}" \
  '--out' \
  "${Q151_OUT}/contact-H080-soft-free270-from-actual-8192-source-tile-checkpoint" \
  '--kernel-cache-mib' \
  '14000' \
  '--tile-rings' \
  '2' \
  '--minutes' \
  '270' \
  '--resume' \
  './parameters/contact_H080_soft_free_3011_8192_from_actual_first_scalar_checkpoint_4f20805d.json' \
  '--resume-sha256' \
  'ce1d13e53f2355f48fea5256a37b3a9ff6791aac74504c95ec680f552b0a5637'
```

纯读接收器和输入清单分别在scripts/receive_*.mjs、parameters/同stem.json。H1/H8、H2/H4/D、90°接收器以工程目录作为第一个参数输出JSON；松极接收器依次取工程目录、参数文件和输出文件；四控制成本接收器取参数文件和输出文件。参数中的原提交与路径可恢复原小文件，随后逐字核对结果。

## 6. 原Git对象运输与规则刷新

第236批run47595795869/job145912396759的传输探针确实取回八个登记的短Git blob，来自八个不同原提交。空bare仓库的运输耗时0.244147663 s，八个原件逐字节数/Git SHA/SHA-256全部通过；这里只证明该小样本的精确运输，不代表完整归档吞吐，也未改变既有恢复脚本。原输出6739 B，SHA eab4f71abb9554d841a1e3e7878fea4bf73858c5ffecb545aee9321beb3dd4ca，ZIP15965263447/3164 B/SHA014d6dc28f234b8b8c1bb0cf5a8c077af270755544beb290214450b52edfe68b。

R50实际两仓pull在2026-12-06 02:24:45.172699/02:24:47.959146 UTC完成；与前次分别间隔1806.114801/1805.989795 s，根README及公开题目录README未变。[原pull结果](../results/source_receipts/rules_run150_attempt50_original_4f20805d.json)及[实际job和工件](../results/source_receipts/rules_run150_attempt50_artifact_4f20805d.json)。02:05—02:24 API限流期间保留已准备内容，按唯一退避探针恢复；没有把请求成功代替实际pull成功。

本批保留REPORT第1—10节、第11.7节和20个原图链接的原字节，仅更新已完成的自由壳覆盖与局部数值来源。正式受理的Q0控制聚合仍224，完整细空间握持往返仍0/16；实际新历程回件前不改这个计数。
