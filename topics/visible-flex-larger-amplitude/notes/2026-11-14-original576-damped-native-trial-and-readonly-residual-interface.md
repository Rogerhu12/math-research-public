# 原 576 段 R273 方向：原十试探与完整只读残差记录接口

- 作者：geometry agent
- 日期：2026-11-14
- 分类：可执行接口；源码与语法已核；本接口冻结时尚无 request59 科学结果
- 对应理论：[R273](../results/R273-complete-native-damped-square-root-chain.md)
- 前一实际结果：[actual57 原十试探](2026-11-14-actual57-original-ten-trial-no-decrease.md)

## 1. 本次对象和范围

新入口应用本次 **原 576 段完整保存系统**产生的一个 R273 阻尼方向。输入是 actual28 的原 J、完整 residual、cut、far、H、原 sigma 及同一基态；没有新 RHS/J/ODE，也没有把 actual57 的 1372 段方向或其 577 节点限制重贴新标签。

上游生产者是 `exact_20261114_original576_damped_chain_qr.py`。方向是完整原坐标的 `[577,224]` 数组，已经恢复 sigma 列坐标。原 cut/far 是 R273 目标中的软行，因此方向的 cut/far 分量可能不为零；试探必须原样使用，不能投影或改零。H、far graph 和 sigma 本身保持原字节。

本入口只做一次原始十步长线搜索。原 worker 首次 `initial` 注入同 actual23/28 完整基态，并置 `predicted=true`；原 first-with-J baseline 调用被明确替换为 actual28 已保存结果，first-correction 调用被完整新方向替换。原十试探正文、原非线性 no-J 求值、guard、严格范数下降、原失败语句都保留。

任何首次接受只产生可继续的完整 selected state。随后计划停止，不进行下一次 Newton 迭代、端点 J 或 fresh audit，不声明达到原 native 容差或课题完成。

## 2. 冻结来源

[Original interface specification, lines 20–32](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-original576-damped-native-trial-and-readonly-residual-interface.md?plain=1#L20-L32).

## 3. 完整方向身份

[Original interface specification, lines 34–58](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-original576-damped-native-trial-and-readonly-residual-interface.md?plain=1#L34-L58).

## 4. 原始调用及完整只读观察

### 4.1 原试探保持

原十步长仍为 $1,1/2,\ldots,1/512$，仍由原循环形成候选数组，并调用原 `evaluate(trial,target,false,scales)` 一次。记录器自己不形成 `base+alpha*delta`，不重新调用求值器，也不补一次 baseline。

原基态范数仍取 actual28 保存的 with-J 数值和 bits，明确标为 cached。原 trial 的目标、所有 stage/far/cut 残差、原 sigma 范数和原 guard 都由真实原代码求值。严格下降才选择状态；一轮全部拒绝则返回原 line-search-failed 消息。

### 4.2 两个只读插入点

在原 `evaluate` 的函数入口、任何原 stage flow 前，插入 `beforeNoJ`。在原完整 return 前插入 `afterNoJ`。两者仅对 `withJac=false` 启用；原返回语句及所有数学运算原文不变。

`beforeNoJ` 保存实际传入的全 577×224 states、target/sigma/far 来源 SHA，并记录相对原基态的逐字变化数、变化节点数和最多32个原始 word 对照。这个对照只比较 bits，不计算新候选或新的物理差量。

原 Float64Array 直接复制底层字节为 little-endian f64；负零与非有限 payload 保留。非有限 trial input 仍交原求值器处理，记录器不增加 finite-domain veto。保存元数据中的有限/非有限计数也不改变原验收。

若原求值器完整返回，保存：

数组|shape|来源
-|-:|-
实际 trial input|`[577,224]`|原函数实际传入的数组
全 stage residuals|`[576,224]`|原返回的 `residuals`，直接复制原字节
far residual|`[1,112]`|原返回的 `end`，直接复制原字节
cut residual|`[1,112]`|原函数未保留 cut 数组；返回后只读重写同一 `states[0][j]-target[j]` 减法，明确标记此范围

完整 `norm/minA/minD` 按原返回值及 f64 bits 保留。no-J 路径的 `minA/minD` 原为 Infinity 占位符，不能称其为实测 guard 裕量。

若原求值器在某 stage 抛错，完整 trial input 已在调用前落盘，原 callback 的 stage/rawCell/rawSegment/error 保留；不能伪造未返回的完整 residuals 或 norm。已有的原失败 stage input 记录也保持。

### 4.3 原尺度 argmax 诊断

记录器只读扫描已返回的 stage/far/cut residual，用相同 `Math.abs(r)/sigma`，按原 stage→far→cut 次序记录首次及全部并列最大位置。位置记录包含 global row、stage/rawCell/rawSegment、Q/Pi、mode、frequency、原 residual/sigma/scaled 值与 bits。

同时记录扫描范数与原返回 norm 的 bits 是否相同，**不将该相等关系或扫描结果用作门，也不替换原 norm**。全部 ties 和非有限行可放 gzip payload；遇 NaN 时明确 argmax 未定义。此设计区分全状态不变、非最大行改善、最大位置切换及原 guard 失败，冻结时不预定任何一种是 actual57 范数不变的原因。

### 4.4 原生事实和记录失败分开

原 evaluate 的实际进入数与返回数由两个观察点直接计数；不从完成回调数量推测。完整每次记录以原 trial callback 收尾。如果记录器文件写入、来源或序列检查发生问题，单列 `READONLY_TRIAL_OBSERVER_FAILURE` 与 `trial-observer-failure.json`，不把它冒作原数学 guard。

十次完整返回的新增 raw input/residual/cut/far 总量约20.7MB，全部放独立 `large-arrays/`，只归 artifact。所有数组有大小、shape、dtype、order、SHA和负零/非有限计数。每次小 JSON/gzip 记录完整引用；不删物理状态或残差来压缩报告。

## 5. 真实源码身份：不伪装 Function.toString

[Original interface specification, lines 101–123](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-original576-damped-native-trial-and-readonly-residual-interface.md?plain=1#L101-L123).

## 6. CLI 与工作流合同

方向实际完成后计算真实结果 SHA。以下变量由工作流绑定已校验的原件，历史17/19/21/22/23路径沿原57接口；59 trial 不再需要41/54目录，也不直接消费57 QR目录。

```bash
C=topics/visible-flex-larger-amplitude/computations
QR_OUT="$VISIBLE_OUT/native-original576-damped-chain-qr"
QR_RESULT_SHA=$(sha256sum "$QR_OUT/result.json.gz" | cut -d' ' -f1)

python "$C/geometry_20261114_native_original576_damped_trial_replay.py" \
  --failed-directory "$FAIL17" \
  --cold-probe-summary "$COLD19" \
  --first-candidate-summary "$FIRST21" \
  --v2-candidate-summary "$V2_22" \
  --candidate-directory "$CANDIDATE23" \
  --capture-directory "$CAP28/native-correction-capture" \
  --direction-directory "$QR_OUT" \
  --direction-result-sha256 "$QR_RESULT_SHA" \
  --source-topic "$SOURCE_TOPIC" \
  --node-heap 6144 \
  --out "$VISIBLE_OUT/native-original576-damped-chain-original-trial"
```

Python spec 用完整 gzip 保存，Python/Node/launch/result 均绑定压缩文件 SHA，另记 raw JSON 大小与 SHA。Node 按 magic 解压。没有新增运行包：沿用原绑定器的 NumPy、原 TailClient 依赖及 Node24.22.1；trial 不调用新 QR 或 SciPy。

`result.json` schema 为 `original-native576-damped-trial-replay-result-v1`；小 summary 为 `original-native576-damped-trial-replay-summary-v1`。真实一轮接受保存完整 selected f64 gzip、全 rows/负零 checkpoint 和来源，随后计划停止标记：

```text
VISIBLE_NATIVE_ORIGINAL576_DAMPED_TRIAL_REPLAY_ACCEPTED_STOP_V1
```

退出0表示这一原线搜索确有接受并观察到计划停止；**不表示 native 或课题完成**。十次拒绝保原失败并退出2。两种情况下始终上传完整 artifact。selected 的 `success/converged/native_tail_response/endpoint_J_computed/fresh_endpoint_audit_computed/task_completed` 均保持 false。

## 7. 已付与未付

已付：源码静态合同、Python AST、Node syntax、generated insertion program syntax、实际原 runtime source 重建、完整core/solve/evaluate插入精确逆变换、原十 trial 正文逐字身份。旧 `validate_capture` 仍原样消费 actual28 `result.json`。

未付：本次实际方向、其原十 trial、任何 selected state 或完整 native/J/audit；这些都须等同一公开仓库 Actions 的真实回执。本接口不把新原576表示必然更好、eta=1必然可行或 actual57 唯一失败原因当成已证结论。
