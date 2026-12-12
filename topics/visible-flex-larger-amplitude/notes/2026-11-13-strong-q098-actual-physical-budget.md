# q098/M28：实际接受后的物理尺寸与振幅预算

## 本条结论及其范围

原实际非线性 BVP 已正式 `exit 0`，最终审计不是待补状态。完整结果和资源见 [2026-11-13-strong-q098-accepted-recovery-manifest.json](2026-11-13-strong-q098-accepted-recovery-manifest.json)。本条只评估这个新的 q098 设计点。它与 q096 的物理剖面不同，不能把两者之间误差的变化叫作同一 `g` 的加密收敛。

在完整 28 模核上，轴向支撑函数差为 **0.19512909318712157**；对当前中央对称候选前缀，采样尺寸 `S = 2 max ||X||` 为 **3.925501732144566**，比值为 **0.049708064472186425**。这仍只约为目标 `0.2` 的四分之一。若尺寸保持不变，所需 gap 为 `0.78510034642891324`，还差 `0.58997125324179167`，约需把当前 gap 增至 `4.02349200524` 倍。这里没有把参数 q 本身当成几何幅度。

`S` 来自全 3387×768 共同网格，完整均值使用原 1360 角及 Gauss 6。对于真正中央对称的连续前缀，其直径等于 `2 sup ||X||`，但这里仍只采到了有限网格；尚未接上的完整无限尾和闭合面也不在此尺寸证明中。核支撑差尚不是全闭曲面的 held 下界。由此本条不宣称达到 README 完成标准。

## 原门、完整实际场和局部曲率

项目|实测值|范围
-|-:|-
原 collocation 节点|2212|M28，角分辨率 1024
原 RMS|9.9818525038520027e-08|原阈值 1e−7
真物理边界最大误差|5.6422017428450159e-14|原阈值 1e−10
完整真尾残差|1.1080697263706002e-09|原阈值 2e−9，最终 full-J/audit 已完成
原物理后处理度量 Fourier l1|7.9989611050842691e-10|实际物理前缀采样
原实际 quintic 曲率|8.2558573637160269|9644 径点×768 角，含二阶导数内部极值位置，mean 1360
raw cubic 设计场曲率|8.2558815445333664|3387×768 完整设计网格；与 quintic 需区分
quintic 曲率 × S|32.408382381605733|局部设计预算
cubic 曲率 × S|32.408477303446084|局部设计预算
前缀半高|1.9347093607087742|真实物理均值
水平半径|1.3468361575111159|与三维 `S/2` 不同

若要得到 `reach ≥ .03 D`，全域曲率必须满足相应的必要约束 `κmax D ≤ 100/3`。当前较大的有限样本乘积约为 `32.4084773034`，距离 `33⅓` 只有有限余量；其倒数 `0.0308561241751` 不是 reach 下界。曲率采样通过并不能排除远处两片面接近，也不控制采样点之间的曲率峰。

原实际 quintic 的曲率见证为 `s=0.9694668898968043`、`psi=1.9880391010997911`，位于 768 角网格 index 243。因此新共同几何网格保留 768 角，并加入该径向位置。固定设计视图通过完整 SHA 和 123 项同场身份核验保留原 quintic 审计来源，未改写审计的 input SHA。

## 同一个接受点的物理参数

表示 gauge 保持 `0.09`；实际前三个核系数为 `[0.098, -0.006702354864108033, -0.00041767340155827136]`，其余 25 模全部保留于本条 JSON 和原主包。完整物理剖面为：

```json
{
  "direction": "outward",
  "cycles": 1,
  "ramp": 0.4,
  "ramp_law": "hermite_boost_neck",
  "delta": 0.16418490163771843,
  "vu": 0.3202000081865586,
  "vd": 0.98,
  "start_acceleration": 0.45,
  "boost_speed": 0.8613018867648412,
  "boost_length": 0.12485272534014924,
  "coast_outward": 0.0,
  "loop_radius": 0.35,
  "loop_ratio": 1.1,
  "loop_speed": 0.985,
  "loop_curvature": 7.5,
  "descending_turn_curvature": 6.745249237965955,
  "descending_sync_curvature": 2.0,
  "terminal_peak_fraction": 0.1,
  "boost_law": "angle"
}
```

子午线长度为 `3.159195779648813`。固定视图只把已接受的三个设计偏移从参数向量去掉，以已接受物理剖面作为 Fixed factory 的输入。原 x/y/cubic、物理 quintic 块、全部核系数、完整尾高和 RMS 数组逐位保持不变；该转换没有重新 Newton，没有改变 g。

## 原始证据和后续实际作业

- 原物理主包：[2026-11-13-strong-q098-m28-newjac-actual-r1.json.gz](2026-11-13-strong-q098-m28-newjac-actual-r1.json.gz)，SHA `88175797998edbbe6d7ed18065fb8786cc58cec5e255b0efb95da9d08c728699`。
- 原最终真尾：`2026-11-13-strong-q098-m28-newjac-actual-r1-tail-response_0003.json.gz`，SHA `1e0af8ea57b700b46c78e1fb09cc5babd72c54dd7132e2cb3be377979e62ca57`。
- 实际 quintic/完整均值审计：[2026-11-13-strong-q098-interior-fullmean-audit.json](2026-11-13-strong-q098-interior-fullmean-audit.json)。
- 同接受点完整设计几何场摘要：[2026-11-13-geometry-m28-q098-r1-baseline-screen.json](2026-11-13-geometry-m28-q098-r1-baseline-screen.json)；其 16 个完整几何块由几何归档 manifest 逐块绑定。
- 机器可读的全部数值、完整核系数、物理参数和 SHA：[2026-11-13-strong-q098-actual-physical-budget.json](2026-11-13-strong-q098-actual-physical-budget.json)。

已继续新接受点上的六个完整控制响应，包含真正 core-held 的 `start_acceleration` 列和原 half-step 检查；其结果将驱动下一次实际增幅方向。唯一同 H 的原 full-J/audit 同时重建全 stage 流切向，随后做逐位存取和原 predictor 全状态回环。两项作业在本条写入时仍运行，不能提前声明其完成。后续仍用真正的新 H 非线性尾、原 Newton、边界、RMS 和物理审计验收，并在失败时缩步。
