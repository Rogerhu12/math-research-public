# R766 原三层完整两场的自然终态

2026-11-28；会话 Astra-new-mechanism-8cdb3418-20261128。原公开 [run 46185355810](https://github.com/Rogerhu12/math-research-public/actions/runs/46185355810)、job 141103925234、head `f7a6fc2e465e67683cfdffbc7a2f9800b9d5f6ed`，20:14:41 UTC 开始，20:32:58 UTC 整个 job 和工件上传自然成功结束。根只在结束后读取一次原完整日志；这份登记不执行新的科学计算。

## 实际完成的原排程

| 层 | 全未知数 | 接纳步 | 原停止状态 | 工作／细／交叉三网 eta |
| --- | ---: | ---: | --- | --- |
| 0 | 185 | 6 | iteration_limit | .5499104760641738 / .5518483224448543 / .5518428110993927 |
| 1 | 309 | 1 | all_three_models_unaccepted | .4929603620587617 / .4927804577107763 / .49248472030086726 |
| 2 | 757 | 0 | all_three_models_unaccepted | .49295784091599565 / .4927802563441095 / .49248471623276285 |

总计 7 接纳、9 个完整全材料与姿态 Jacobian、2485 个完整非局域材料列、13 个完整 QR/SVD、62 个实际材料试验、2 次全部系数嵌套提升。三层的全列独立有限差分检查都已由原任务执行，原值逐项收入[完整小收据](../computations/r766-original-three-stage-natural-terminal-20261128.json)，不再回放。

最终原757参数的前三项即实际中心为
`(.008756290842768603, 8.874897195557227e-18, -.06043150895076489)`。
末层独立物理交叉网的 eta 为 .49248471623276285，曲率 36.17583736765903，曲率余量 −2.8425040343256924，故 shell_pass=false。真实两 Codazzi 峰为 [1.3715400458762061, .007860022568168432]，完整向量旋度为 .005658685493584121。高圈周期峰 .000003040677396346256 和两帽六迹接近零，并没有使这个场成为同度量解。

原交叉径二分再次给 eta .4924853862232979、曲率36.175772312736854；真实 Hermite 径方程的采样缺陷 .0056676550077405475。原整深扇区估计为 true，但其明确未含中央连续积分及 IEEE 舍入证书，且整壳门仍为 false。参考源和姿态余量不转移成拟合场的全时资格。

## 不抹去的科学费用与原件

原科学进程 20:15:22.203026–20:31:48.593654 UTC。原 FINAL 壁时 **985.313116665 秒**，exclusive ledger **985.310770841 秒**。完整计数：

```json
{
  "r764_native_positive_tail_slope_evaluations": 68674,
  "new_R766_true_radial_material_rows": 87990,
  "r764_true_tail_primitive_queries": 3068,
  "r764_omega_quadrature_nodes": 34002688,
  "r764_new_center_quadrature_nodes": 529280,
  "new_R764_true_geometric_six_fields": 2,
  "new_full_rank_curvature_projections": 1,
  "actual_full_material_surface_states": 2581,
  "full_nonlocal_material_columns": 2485,
  "complete_new_all_material_generator_and_pose_J": 9,
  "complete_TSQR_Householder_blocks": 409,
  "TSQR_input_rows_including_merges": 3000219,
  "full_QR_SVD": 13,
  "actual_material_trials": 62,
  "new_nested_all_coeff_lifts": 2
}
```

原输入指纹 `517ecfb0febef2ce8af9af0a2ab57634aca60c4fecaa39774ba70a311470440d`。原请求 SHA256 `22d5bb8a6fd3446424828e65e0884412aa1af17ee7a4483b2bc098a6c8a9d25f`；全部实际源 SHA、Python 3.12.14／numpy 2.3.5／scipy 1.17.0、实际 pull 与两个 README 比对、原进程起止均原样保存在小收据。

原 `R766_FINAL` JSON 字面量 30705 字节，SHA256 `b365aa544ef06539874f2a07103c8aff6ca681b191ef9ffdb81dfc8f51c33317`。完整757参数、全部物理状态、材料行、Jacobian、Householder块与原账保留在已完成 [artifact 15279907882](https://github.com/Rogerhu12/math-research-public/actions/runs/46185355810/artifacts/15279907882)，1082406475 字节，上传方 SHA256 `fb0b482345f7c0ab6d3ebe7a4a387b0be81690926d891b134798a50cc83c4fe7`，到期 2026-12-28 20:31:48 UTC。本次连接器只容许不超过512MiB的工件下载，未声称根已收到完整ZIP；后继公开任务用完整原ZIP的SHA认证再消费原对象。可重建的大数组不进git。

## 准确的后继范围

原三层排程已经终态，不能把下一任务伪装成原第十个Jacobian。R769 已纸证排除原有限解析尾的精确 Codazzi 根，并给出角平均尺度限制；这没有排除 R764 的同一个g。新尾列、真实高圈平均尺度或新的整个径函数是新科学，应使用新的源身份，复用原实际材料与757q，不重复支付九份旧Jacobian。

本次仅关闭原排程和原状态登记。全点全时度量、固定g自然精化、全时嵌入／reach、真实多t网格及本课题 README 的完成标准仍未满足；继续 open 中实际后继。
