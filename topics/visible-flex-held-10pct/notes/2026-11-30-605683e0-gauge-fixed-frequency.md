# 从真实 gauge 设计 DN 冻结同一度量，分别求 M48 与 M64

**原方程入口。** [独立入口](../scripts/resume_605683e0/g_branch/frequency_fixed.py)以 slow36 或 mixed15 的原目标 $G=.1422$ 全高度设计 DN 为父场。原 `first_fixed_actual.anchor` 核查接受身份、完整 raw 和物理五次场、返回的 $\delta$、完整物理高度及已解全列 DN 包，再交原家族的 `slow36_actual.py` 或 `mixed15_actual.py`。两个 fixed 场分别引用同一设计锚。生产求解冻结整个返回的物理轮廓、原径向材料图和导数、规范、原有限均值、外领、切口与物理脉冲，释放物理支撑，保留全部自由模、边界、全非线性 DN 及八外层、RMS、物理 BC 和两种 metric 审计。相同 fixed problem 的规范 JSON SHA 可跨分辨率逐字比较。原 M48 设计锚可先运行旧同 M 径向 fixed，再由此求 M64；原设计若已是 M64，本入口没有更高分辨率。

令 `DN` 为原完整门通过的设计耦合 summary，`P48` 为 artifact 15334753534 的 `accepted/linear-port.json`，`P64` 为 artifact 15327106363 的 `cold-seed/linear-port.json`。从 M24 的例子为

```sh
python scripts/resume_605683e0/g_branch/frequency_fixed.py --family slow36 \
  --work "$WORK" --coupling-summary "$DN" --modes 48 --returned-port "$P48" \
  --outdir "$WORK/fixed-M48" --tol 1e-7 --radial-refine 2
python scripts/resume_605683e0/g_branch/frequency_fixed.py --family slow36 \
  --work "$WORK" --coupling-summary "$DN" --modes 64 --returned-port "$P64" \
  --outdir "$WORK/fixed-M64" --tol 5e-8 --radial-refine 3
```

**实际绑定与验证。** 两个原端口 SHA-256 分别为 `4d61825a57e16c090353c56bfcce4b149cdbafb562d34b79e02d84b2c15ea65d`、`2df63b001ea1a48e9bade209d1a4662f1fa600c1ef71d3148d724bf7a21f3d81`。本机 24→48→64 对切口、物理参数与每条低模线性斜率逐字核对，并重新生成匹配原 SHA 的两个 baseline。Node 24.22.3 重导上阶端口的一次试验中，原 worker 正常退出，若干 common linear slopes 的末位和归档不同，原严格导出门退出 2。生产入口采用上述完整原端口并逐字检查。

[冻结构造实算](../scripts/resume_605683e0/g_branch/fixed_transfer_probe.py)使用[第七档实际前缀](2026-11-30-605683e0-slow36-G006-field.md)，保全 1325 原节点、图及导数、24 个 $a_j$，补高模为零。固定 $\delta=.07496654082046836$ 后在材料点 $s=.27400051469469433$ 计算原 Frenet 全状态列、全部自由参数列和线性末端的边界 Jac 形状。两档完整入口残差均小于 $5.78\,10^{-14}$。这里的父场为线性末端前缀。

| 模数 | 状态导数矩阵 | 控制导数矩阵 | 边界条数 | 状态方向中心差分相对误差 | 控制方向中心差分相对误差 |
|---:|---:|---:|---:|---:|---:|
| 48 | 145×145 | 145×48 | 193 | $3.491\,10^{-11}$ | $1.161\,10^{-7}$ |
| 64 | 193×193 | 193×64 | 257 | $3.755\,10^{-11}$ | $3.590\,10^{-7}$ |

[独立物理尾段实算](../scripts/resume_605683e0/g_branch/native_frequency_stage.mjs)使用原 C++ 编译开关、原安装器、并行 wire、原 1024 点角网与每段 16 个 RK 步。[第六档](2026-11-30-605683e0-slow36-G005-field.md)完整高度经原线性图取得实际 24 模初态，补零后，在 1152 个物理段的首段求原 F 与 96/128 列 J。两档 F 单算与变分模式给的 F 逐字相同，各列均非零，最小列最大值分别为 .131728 和 .118563；混合方向中心差分相对误差均 $9.13\,10^{-11}$，原护栏最小 $A=.9872486$、$D=.99959097$。这个试验没有求整个非线性边值问题。生产入口要求全段。

M96 仍须独立验证。原 C++ 数组按 $2M+2$ 及 $(2M+2)2M$ 动态配置，但内核 ABI、wire 解析、并行输入头、设计协调器、fixed 定义与接受回读均显式限制 $M\le64$。原角网还要求 $N>12M$，故 M96 至少须用当前幂次规则的 2048 点。源绑定、原物理端口、全部边界与变分矩阵、存储和验收都须同时更改。

```sh
OPENBLAS_NUM_THREADS=1 python scripts/resume_605683e0/g_branch/fixed_transfer_probe.py \
  --archive "$G006" --work "$RECOVERED" --returned-port "$P64" --out "$DEST/prefix64.json"
node scripts/resume_605683e0/g_branch/native_frequency_stage.mjs \
  --native "$NATIVE64" --calibration "$BOUNDED_ORIGINAL_SOURCE" --baseline "$BASE64" \
  --field "$G005/run.json" --out "$DEST/native64"
```

第一个检查的 `RECOVERED` 含原 `multistage-source` 与 `runtime-source`。第二个检查使用原 `prepare_recovered_native.py` 的 scoped 目录及原 bounded point-cache 导出器的源副本。本记录没有新的完整 DN、闭曲面或可见性结论。
