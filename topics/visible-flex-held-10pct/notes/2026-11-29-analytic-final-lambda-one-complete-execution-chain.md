# 最终 λ1 到完整同 g 闭图证据：实际入口、输入与输出合同

这是现有来源的只读执行接口清单，不是新的数值结果。编写时设计链真实接受至 λ=.256/M48，后继 .512 仍在原求解；尚无真实 λ1、完整 DN 锚或 own fixed-g 场。本清单没有运行模型、矩阵、native、连续证书或假阳性输入。

下文从仓库根调用；`A=topics/visible-flex-held-10pct/scripts/resume_20261128/analytic`，`T=topics/visible-flex-held-10pct/scripts/resume_20261128/tail`，`G=topics/visible-flex-held-10pct/scripts/resume_20261128/geometry`。所有数值输出位于原已建立的普通盘执行根。变量均须从对应实际回执取值；不要按历史 stage 数、节点数或旧 λ=.002 目录猜路径。

## 1. 定义与最终交付对象

必须区分三个对象。

| 对象 | 本链的含义 | 可继承的结论 |
| --- | --- | --- |
| 原族 $F_t$ | 本次 own 场的字面系数、真实积分核心、原完整尾/中心/cut/固定帽，$\alpha(t)=(4/5)t$ | 每场完整 metric、geometry、held、E3 直接证明这一个解析族；不需要时间插值误差 |
| 理想 $P_N$ | 用同一 $F_{j/N}$ 定义的分段线性时间插值 | 需该场 R98/R99 timecertificate；若引用两时点 E3，选偶数 N 保留 $t=0,1/2,1$ |
| 有限 GL 网格查询 | 实际机器对上述字段的求值与 PLY 显示 | 是近似显示；其 supplied jets 不能自动作为浮点位置函数的导数，有限采样不能替完整域证明 |

若最终声明 $F_t$ 满足完成线，E3 使用原场证明。若声明 $P_N$ 也满足完成线，则 geometry/metric/reach 必须使用该 $P_N$ 的时间证书，且两个 E3 见证时间必须作为原场节点保留。不可在同一结果中默换两种定义。

全链固定 `--phase-end 4/5 --held-width 27/50`，两个参数由所选 own geometry/time/held/mesh/pair 入口精确读为 Fraction。cut 宽和柱半长另按同一实际定义传递；以下 `CUT_WIDTH`、`HALF_LENGTH` 是本场显式选择，当前候选 .12/.0025 的旧场成功不替新场付证。

## 2. 真实逐阶段 λ1 → 第五 DN

独立 bridge 已修复实际 stage 与旧 controller-summary schema 不相容的阻断：

```bash
python "$T/prepare_secondary_ext4_stage_lambda_one_dn_command.py" prepare \
  --work "$WORK" --source-run "$L1_RUN" \
  --command-record "$L1_STAGE_COMMAND" --owner-terminal "$L1_OWNER_TERMINAL" \
  --outdir "$WORK/lambda-one-DN-from-actual-stage"
```

WORK 必须通过原 bootstrap。L1_RUN 必须是 ee1db 同 M incremental prepare / 15a42 entry 的真实原接受 λ1；owner terminal 必须真 0 且子树归零。完整 command inventory（目前真实下一阶段是 259 项，未来数量不写死）、原 full accepted gate 与实际 argv 一并绑定。若最终 λ1 首次由其他升模或更严恢复 schema 接受，须明确新的来源适配，不能套本 schema。

此命令只写新 frontier、字节复制及 owner command。执行输出 `stage-frontier-preparation.json.actual_owner_command` 后，仍须取得真实 owner/原 DN 终态。数值目录为该 out 下 `actual-dn`。后继使用真实内层：

| 所需输入 | 准确来源 |
| --- | --- |
| DN summary | `actual-dn/summary.json` |
| 最终 prefix run | 该 summary 的 `result.run` |
| 最终 physical-H binding / packet | `result.full_height_binding` / `result.full_height_packet` |
| native 来源 | 同 inner summary 实际 native manifest、memory sidecar、native-source/native-runs |
| 真外层终态 | 该准备目录下 observer 的实际 joined 回执 |

新 stage-frontier、launcher 摘要和准备成功均不是 accepted DN summary。原 8 outer、chord3、native4、完整 H/J/audit 与末 physical-H 门没有省略。

### 第五 DN 的实际资源分支

本 bridge 选择 be1436 协调器 → 87fcbc integral outer → 8011 full-J entry → b231 / 14c / 3fa / 650 / ef3。它是完整 partial、direct CSR、完整 QR constructor 后 factor 映射，RHS/Jac8、assembly16、512 MiB 外 RAM，DN 最低工程盘余量仍为 512 MiB；eef64 和 c56 已接。它没有自动继承设计 15a42 / 7633 / 8593 的即时 factor 映射。

仅对当前已接受 M48、1717 点，把原源码整数公式代入（未调用场或预算 provider）：完整 CSR 为 1,010,992,784 B，内部 QR records 为 1,252,327,300 B，原 postmapping warm 阶段为 2,288,485,908 B。在原默认 baseline 180.578125 MiB、misc64、external512 下，该已列阶段对应 3,081,815,572 B；真正门仍以实际新节点数、实际 pre-J RSS 和全部阶段最大值计算。父进程/native 当前占用和完整 native trial 写入另付。以上不是峰值保证或负码原因推断；真实 λ1 到来时不能用设计增量分支已过来宣称第五资源必过。

## 3. DN 锚 → own1 → own2 / 同 g 升频

same-mode 首 own：

```bash
python "$T/prepare_same_mode_fixed_actual_command.py" prepare \
  --repo "$REPO" --work "$WORK" --source-run "$DN_RUN" \
  --origin-repo "$ORIGIN_REPO" --coupling-summary "$DN_INNER_SUMMARY" \
  --execution-root-owner-sha256 "$ROOT_OWNER_SHA" \
  --outdir "$WORK/own-01" --tol "$TOL_1" --radial-refine 2 \
  --own-child-session
```

TOL_1 必须比真实父门更严。执行新 `command.json.actual_owner_argv`，真正接受场是 `command.json.actual_fixed_run`。首锚使用内层 summary；own2 的 `--source-run` 换成真实 own1 run，去掉 `--origin-repo/--coupling-summary`，取更小 TOL_2、新 outdir。同 fixed_problem、原完整物理参数和 mean 保留；原 PPoly/全节点/完整 q 辅变量/真实 H 重新求解与验收。

升频只接受真实 own 父：

```bash
python "$T/prepare_frequency_fixed_actual_command.py" prepare \
  --work "$WORK" --source-run "$OWN_RUN" \
  --outdir "$WORK/own-frequency-next" --execution-root-owner-sha256 "$ROOT_OWNER_SHA" \
  --modes "$M_NEXT" --tol "$TOL_NEXT" --radial-refine 2 --own-child-session
```

先真实执行 `input-plan.json.exact_port_export_command` 和 `exact_native_preparation_command`，取得原完整 port 与 native/memory 来源，再：

```bash
python "$T/prepare_frequency_fixed_actual_command.py" finalize \
  --input-plan "$WORK/own-frequency-next/input-plan.json"
```

最后执行 `owner-command.json.actual_owner_argv`。M≤64 的 native scope 必须保留。mean 固定为原锚整数值；own 的实际 model/acceptance 只要求 mean≥16 且同锚，不另要求随 M 达到 16(3M+1)。随 M 增长的是 audit angular。此接口没有均值下界阻断，但新场仍须真实通过原全门。own 当前 complete-J 也是其自己的明确 postconstructor 分支，不能因设计使用 incremental 就重贴资源标签。

## 4. 每个 own 场的完整尾与前缀

以下流程对每个实际 own 场分别执行，不能搬旧场几何或 metric 数字。

```bash
python "$T/qr_fixed_complete_tail_geometry_chunks.py" \
  --source-run "$OWN_RUN" --outdir "$TAIL_FULL" --phase all --chunk-stages 8
python "$A/qr_fixed_actual_prefix_continuous.py" geometry \
  --source-run "$OWN_RUN" --outdir "$PREFIX_GEOMETRY"
python "$G/cartesian_prefix_curvature_rounding.py" \
  --certificate "$PREFIX_GEOMETRY/summary.json" --out "$PREFIX_CURVATURE"
python "$A/qr_fixed_actual_prefix_continuous.py" tables \
  --source-run "$OWN_RUN" --outdir "$TABLES"
python "$A/qr_fixed_actual_prefix_continuous.py" metric \
  --tables "$TABLES/summary.json" --outdir "$PREFIX_METRIC"
```

每个程序使用独立进程，保持原 source-tree 选择。完整尾使用 own 的最终 physical-H、原全模式和全部 mean；不要求曾有失败大导出，也不固定 1152 或旧 mean1168。

尾 pipeline 若完整返回但某个原 allocation 未过，可以保留其真实全段 certificate；这不等于最终全几何失败，也不等于成功。后续仍按下表完整门判断，不凭单一 exitcode 代替原字段。

| 变量 | 从真实输出读取 |
| --- | --- |
| BUNDLE | TAIL_FULL/summary.json 的 `result.geometry_bundle.path` |
| TAIL_CERT | 同 summary 的 `result.tail_certificate_summary.path`，是合并原 certificate |
| CONST / NORM | TAIL_CERT 的 `constants.path` / `normalization.path` |
| CERT0 / CERTREST | TAIL_CERT 的 `component_certificate_summaries` 两条实际 summary |
| DIR0 / DIRREST | 上两条 summary 的父目录，其中实际存放 `stage-xxxx.json` |

可传 `--background-summary` 复用真正同 R58 定义的重建回执；原函数仍检查完整 constants/normalization。不能用另一几何场 certificate 作背景。

```bash
python "$T/qr_fixed_geometry_entry.py" radius \
  --source-run "$OWN_RUN" --geometry-bundle "$BUNDLE" \
  --constants "$CONST" --normalization-certificate "$NORM" --outdir "$RADIUS"

python "$A/qr_fixed_actual_prefix_continuous.py" cut \
  --tables "$TABLES/summary.json" --geometry-bundle "$BUNDLE" \
  --base-metric "$PREFIX_METRIC/summary.json" --base-geometry "$PREFIX_GEOMETRY/summary.json" \
  --base-curvature "$PREFIX_CURVATURE" --cut-width "$CUT_WIDTH" --outdir "$CUT"
```

radius 输出是 `RADIUS/radius-identity.json`。当前完整公共图链要求真正的 c=Rc；若实际不等，原门会给非恒等半径图，不能把它当已通过或放宽相等检查。corrector、真材料角与中心图两 jet 全部保留。CUT 输出 `summary.json` 及本场完整 cut tables。

## 5. 绝对 placement、完整闭图、metric 与 reach

```bash
python "$T/qr_fixed_geometry_entry.py" placement \
  --source-run "$OWN_RUN" --geometry-bundle "$BUNDLE" \
  --constants "$CONST" --normalization-certificate "$NORM" \
  --cut-summary "$CUT/summary.json" --radius-identity "$RADIUS/radius-identity.json" \
  --original-summary "$CERT0" --original-summary "$CERTREST" --outdir "$PLACEMENT"

python "$T/qr_fixed_geometry_entry.py" definition \
  --source-run "$OWN_RUN" --geometry-bundle "$BUNDLE" \
  --cut-width "$CUT_WIDTH" --cylinder-half-length "$HALF_LENGTH" --outdir "$DEFINITION"

python "$T/qr_fixed_geometry_entry.py" geometry \
  --source-run "$OWN_RUN" --cut-prefix-report "$CUT/summary.json" \
  --placement-report "$PLACEMENT/summary.json" --complete-original-certificate "$TAIL_CERT" \
  --complete-map-definition "$DEFINITION/definition.json" --phase-end 4/5 --outdir "$WHOLE_GEOMETRY"
```

definition 输出 `definition.json`，不是 summary.json。geometry 的 extended definition 绑原 atlas、整个完整尾与 canonical marker，给连续全时 C²/embedding/正支撑/reach；不能以有限 mesh 代替。

原完整有限尾 metric 补证入口：

```bash
python "$T/tail_metric_complete_supplement_v2.py" \
  --geometry-bundle "$BUNDLE" --constants "$CONST" --normalization-certificate "$NORM" \
  --original-certificate-dir "$DIR0" --original-certificate-dir "$DIRREST" \
  --outdir "$FINITE_METRIC"
python "$T/closed_map_complete_metric.py" \
  --closed-geometry "$WHOLE_GEOMETRY/summary.json" \
  --finite-tail-metric "$FINITE_METRIC/summary.json" --outdir "$WHOLE_METRIC"
```

该补证只支付本场尚未通过的原 span；原 passed span 原样保留。完整 collector 逐项核全部 stage/span/叶、相同 accepted packet、mean、deep collar、原 cut、零扰动旋转段与固定帽。必须有 `actual_complete_marked_column_closed_metric_certified`，且本场 whole relative error<1e-6。前缀 audit 的有限采样成功不替这项。

whole geometry 的 R/正支撑是未握持图关于原点的界。握持刚体变换后使用共同移动中心 c(t)=O−R_(k alpha)O；reach 与 diameter 刚体不变。时间误差的参考场和插值同伦共同减去 c(t)，不能声称平移后的支撑仍关于固定原点。

## 6. held 和 full E3

```bash
python "$T/qr_fixed_complete_held_bound.py" certify \
  --source-run "$OWN_RUN" --geometry-report "$WHOLE_GEOMETRY/summary.json" \
  --held-width 27/50 --outdir "$HELD"
```

要求真终态 `actual_own_fixed_complete_image_held_gates_certified`，同时核整个初始 D、握持区直径≥.2D、held≥.1D。消费者从真正 oracle 元数据与完整 returned_support_coefficients 取得真实核心，不能把有限 GL 位置中心当精确圆心。

活动/E3 链（tail 已独立核当前 11 个 pins/完整来源）：

```bash
python "$T/qr_fixed_activity_entry.py" prefix \
  --source-run "$OWN_RUN" --tables "$TABLES/summary.json" --bundle "$BUNDLE" \
  --cut-width "$CUT_WIDTH" --outdir "$PREFIX_ACTIVITY"
python "$T/qr_fixed_activity_entry.py" tail \
  --source-run "$OWN_RUN" --placement-report "$PLACEMENT/summary.json" \
  --complete-original-certificate "$TAIL_CERT" --outdir "$TAIL_ACTIVITY"
python "$T/qr_fixed_activity_entry.py" combine \
  --source-run "$OWN_RUN" --prefix-moment-report "$PREFIX_ACTIVITY/summary.json" \
  --tail-flux-report "$TAIL_ACTIVITY/summary.json" \
  --closed-geometry-report "$WHOLE_GEOMETRY/summary.json" --out "$ACTIVITY"
python "$T/qr_fixed_third_activity_euclidean_bound.py" certify \
  --source-run "$OWN_RUN" --activity-report "$ACTIVITY" --outdir "$E3"
```

要求 `same_actual_own_fixed_full_E3_distance_positive_lower_bound_certified`。此处 t=1/2、1 的 witness 对初态，包含 E3 中的平移/旋转/反射，没有额外 y 反射假设。高阶 `complex_high_order_phase_bound` 目前只有条件代数 API，没有实际 own 高阶完整 moment reader/覆盖，不能在三阶未过时假称已有可执行生产替代。

## 7. 全时连续常数、P_N 与时间加密

必须选已修实际 pins 的五个 v2 源，旧五源保留历史但不用于此链：

```bash
python "$T/qr_fixed_prefix_time_bounds_v2.py" \
  --source-run "$OWN_RUN" --tables "$TABLES/summary.json" --cut "$CUT/summary.json" \
  --phase-end 4/5 --held-width 27/50 --cylinder-half-length "$HALF_LENGTH" --outdir "$PREFIX_TIME"
python "$T/qr_fixed_complete_time_bounds_v2.py" \
  --source-run "$OWN_RUN" --prefix-time "$PREFIX_TIME/summary.json" \
  --tail-certificate "$TAIL_CERT" --complete-definition "$DEFINITION/definition.json" --outdir "$COMPLETE_TIME"
python "$T/qr_fixed_complete_spatial_hessian_v2.py" \
  --complete-time "$COMPLETE_TIME/summary.json" --outdir "$HESSIAN"
python "$A/qr_fixed_actual_linear_time_certificate_v2.py" \
  --complete-time "$COMPLETE_TIME/summary.json" --spatial-hessian "$HESSIAN/summary.json" \
  --complete-metric "$WHOLE_METRIC/summary.json" --outdir "$TIME_CERT"
```

完整 time 必须终态 `actual_complete_closed_map_R98_time_constants_certified`，覆盖明确 11 个组件；Hessian 必须 `actual_complete_same_atlas_spatial_Hessian_certified`。timecertificate 不传 --intervals 时求其充分 metric/reach 最小整数 N。若同时交付 P_N 的两时点 E3，选不小于该 N 的偶数（可上取二次幂），用新目录与原 `--intervals N` 重核纯标量。要求终态 `actual_complete_same_field_ideal_linear_time_geometry_metric_certified`。

该自动 N 只付既定 metric/reach门，不自动支付任意指定 C² 求解容差。对明确 ε，须从实际同场 M2 取 $M_2/(8N^2)\le\varepsilon$ 并保当前 target/phase；标量不满足时继续增 N。

独立有限查询诊断：

```bash
python "$A/qr_fixed_actual_linear_time_refinement_v2.py" \
  --source-run "$OWN_RUN" --geometry-bundle "$BUNDLE" --time-bounds "$COMPLETE_TIME/summary.json" \
  --phase-end 4/5 --held-width 27/50 --cut-width "$CUT_WIDTH" \
  --cylinder-half-length "$HALF_LENGTH" --intervals 32 64 128 256 \
  --angular-stations 7 --common-time-sampling-factor 4 --outdir "$TIME_QUERY"
```

入口没有 32 上限，接受任意后一个被前一个整除的嵌套整数链；若需更大 N 可继续 512、1024 等。按 station 分配共同时间数组，样本误差是诊断；全域时间上界仍来自实际 M2/Mg2/Vg1。有限 GL 的位置/导数评价债要在展示/机器误差解释中单列。

## 8. 空间/谱/求解容差的真实同 g 序列与全闭 finite pair

每次 own2 或更高 M 真接受后，重新生成其完整 representation 与证书，并记录相同 fixed_problem/mean/target/phase/cut/h/cap 的误差随网格、频率及更严 tol 的真实变化。不能用原设计跨 λ 的收敛替代固定 λ1 同 g 收敛。

两 own 的严格 finite-pair：

```bash
python "$A/qr_fixed_complete_prefix_c2.py" \
  --left-source-run "$LEFT" --right-source-run "$RIGHT" \
  --left-tables "$LEFT_TABLES" --right-tables "$RIGHT_TABLES" \
  --left-cut "$LEFT_CUT" --right-cut "$RIGHT_CUT" --outdir "$PREFIX_PAIR"
python "$T/qr_fixed_complete_tail_c2.py" \
  --left-source-run "$LEFT" --right-source-run "$RIGHT" \
  --left-tail-certificate "$LEFT_TAIL_CERT" --right-tail-certificate "$RIGHT_TAIL_CERT" \
  --left-prefix-tables "$LEFT_TABLES" --right-prefix-tables "$RIGHT_TABLES" --outdir "$TAIL_PAIR"
python "$T/qr_fixed_complete_closed_pair_c2.py" certify \
  --left-source-run "$LEFT" --right-source-run "$RIGHT" \
  --prefix-pair "$PREFIX_PAIR/summary.json" --tail-pair "$TAIL_PAIR/summary.json" \
  --left-complete-definition "$LEFT_DEFINITION" --right-complete-definition "$RIGHT_DEFINITION" \
  --phase-end 4/5 --held-width 27/50 --outdir "$CLOSED_PAIR"
```

这里只走 own/own，避免把第五 DN 锚硬喂旧 anonymous-anchor geometry分支。固定 rCut/rCuff 来自完整 fixed_problem；各场 stop/deep/Ri 可不同，以共同 R 分区完整比较。公共 signed arclength 接 prefix 的同物理 theta，两极 Cartesian disk 覆盖，marker导数按同定义相消。c=Rc、cut/h/canonical身份仍是实际门。一个 finite pair 不等于 Cauchy或精确解存在证明。

现有 metric helper 能证明固定1e-6完成线；它默认的证书细分停止阈值不应被解释为真实误差必须停在该值。若加密数字停滞，先区分实际场误差与区间上界/原 default target 的停止余量；不能以单个 solver RMS 或一格 FFT 声称全场已达到机器或求解容差。原完整 q/full-H/source均须逐新场支付。

## 9. 多时刻完整网格

```bash
python "$A/qr_fixed_actual_export_closed_mesh.py" \
  --source-run "$OWN_RUN" --geometry-bundle "$BUNDLE" --outdir "$MESHES" \
  --frame held --phase-end 4/5 --held-width 27/50 \
  --cut-width "$CUT_WIDTH" --cylinder-half-length "$HALF_LENGTH" \
  --times 0 1/4 1/2 3/4 1
```

输出 `closed-t00.ply` 等与 summary，保全模式/真实mean/拓扑/两个极点；单文件真正小于5,000,000字节。时间参数和报告 phase_exact 用精确 Fraction；位置实际有限查询用 float。默认网格不是限制完整场频率，也不是连续证书。若提高 angular/radial可视化密度，原5 MB检查仍执行；无需把全部精化网格塞入单文件。

## 10. 已清除的接口阻断与仍须实际取得的输入

已清除：逐阶段 λ1 不兼容旧 controller summary、新 time/Hessian 五源旧 pins、R87 的 phase/held-width 精确解析、当前 own mean 升频接口疑点、prefix/tail共同 atlas 半径责任。没有因本清单修改任何已冻结科学源。

仍须真正取得：λ1设计全门和owner、第五完整DN最终physical-H、own同g序列、每场全部新闭图/连续metric/held/E3/时间证书以及误差持续下降的真实记录。第五与own资源仍是各自的postconstructor分支；若真实预算或实际执行暴露具体容量阻断，应另显式资源版本，保所有原科学门及新来源身份。此处不预先换实现，也不把未知负码归因为OOM。

README第5项的“同g、同参数和t范围，加密至机器精度或求解容差”仍是需要实际序列支付的责任。现有 finite-pair、R101 后验合同及时间标量定理没有给未运行场的精确等距存在性。最终说明应分别报告已经数值/区间验证的范围和严格极限尚缺的责任。

