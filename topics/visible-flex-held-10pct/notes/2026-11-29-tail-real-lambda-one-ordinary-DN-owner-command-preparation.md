# 真正 λ1 返回后：普通盘第五 DN 的直接 owner 命令准备

可信度：**源码准备及实际 source-only 检查。没有 λ1 阳性输入，没有启动 DN。** 本条接续 [普通 ext4 源码 bootstrap 的实际回执](2026-11-29-tail-secondary-ext4-DN-source-bootstrap-actual.md)，补齐真实设计返回后从现有来源自动生成直接 owner 命令的步骤。

新入口为 [prepare_secondary_ext4_lambda_one_dn_command.py](../scripts/resume_20261128/tail/prepare_secondary_ext4_lambda_one_dn_command.py)，SHA-256：
`a1bea90b385c8a81880d9d5016747b500efee3d203c9511562ebcc39d0c9dbad`。

## 复用的实际入口

已有第五 launcher `run_lambda_one_actual_dn_integral_memory_qr.py` 能从真实 controller 的 `result.run` 解析最终场和端口，但其整个 `resolve` 要求 summary、run 和 baseline 全在同一个 work。当前源场、原配置和新的普通盘 DN work 分处不同目录，因此不能把 work 扩成公共大祖先来掩盖来源。

新 helper 使用已有的三项接口，数值 provider 仍是原第五身份：

1. `import_literal_lambda_one_for_dn.true_frontier` 要求真实 terminal status 为 `declared_finite_design_stages_passed`、`accepted_lambda=1`，再由原 `material_design_secant_predictor.accepted_original` 核完整原 R53 接受门。模式数、profile、gauge、warp、mean、raw 和 physical 都从这个真 run 读取，不猜 attempt，不拿 metric-only 或未返回场代替。
2. 原第五 `resolve_tail_config` 从该 run 的 `--port` 及端口的真实 `execution.json` 取得 exact baseline；保留原 explicit baseline 和旧 `tail-M{M}.json` 分支。真正改动只有 **复制前不要求 baseline 位于目的 work** 这一条路径条件。完整函数经唯一文本替换后逆变换逐字恢复；端口执行来源、完整 config SHA、M 和所有其余检查保留。复制后的 baseline 仍必须在目的 work，交原协调器重新核其原完整路径条件。
3. 已冻结 `import_literal_lambda_one_for_dn.prepare` 执行原字节复制，保存原 terminal summary、run、raw、physical 和 baseline 的来源映射。原 run 内的 command、绝对输入引用和原 summary 的 `result.run` 均不改写。随后只生成直接调用 `continue_original_actual_dn_integral_memory_qr.py` 的命令。

新的命令准备来源没有改第五协调器 schema、reader、native4/chord3/8outer 或全部物理 H、全 J、audit 接受门。`--streamed-rhs-block 8`、默认四个原 warm factors 和现有完整 prefix/native 资源门均沿原入口保留。它不选择第六 tmpfs provider，也不改变 own fixed-g 的来源注册。

## owner 与来源绑定

`prepare` 只接受已经真实完成的普通盘 `source-preparation.json`，核其原 owner、完整 bootstrap 和可执行文件。目标必须是该 work 内新的直属命令目录。

真正 λ1 输入通过后，生成：

- `literal-import/literal-import.json`：原件和复制件的完整字节长度、SHA 及绝对依赖。
- `actual-command.json`：完整第五 coordinator argv、真实源/输入/复制件哈希、原 prefix/native 来源和新 bootstrap。
- `owner-command-preparation.json`：调用现有 `observe_owned_original_command_v4.py` 的完整 argv、独占 observer 路径、准确 nonce 和 future terminal 路径。

控制 request 只记录匹配格式，**不创建 termination-request 文件**。helper 没有 `Popen`、没有资源等待循环，也不会创建数值 output 或 observer。真正执行以后，仍应由 v4 的原 owned SID/PID/start-time 清理合同取得真实 join；数值结果仍须调用原第五 reader 的
`accepted_coupled(actual_summary.result.run, actual_summary_path)`，不能由命令准备成功推断。

copy 的 32 MiB 余量只属于原字节导入。这里没有把设计 P/E 门或 prefix 512 MiB 余量冒充 native 活动峰值 RAM 界，也没有采用 tmpfs backing 信用、CSR 迁移信用或 mmap 立即回收假设。

## 本次实际检查

2026-11-29 本次新源的内存编译、`--help`、`describe` 均真实返回 0；两个 CLI 的合计检查墙钟为 0.7883955809993495 秒，内核 joined-child 最大 RSS 为 14720 KiB，这不是多个进程的同时总峰值。`describe` 实际检查了上述唯一 location 变换的完整逆变换身份及全部冻结入口哈希。

完整 source-only 回执：

```text
/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/command-source-only-check-20261129-a/summary.json
```

其 SHA-256 为 `346dcd7095f50eb205e2741d00f715ed8c2ce1a307b0f0b5d05acfbc9c992567`，9058 字节。仓库同行 JSON 只保存此引用和实际小标量。

没有使用真实 λ1 场或虚构正向场，没有执行 literal scientific import，没有形成某个数值场的 actual owner 命令，也没有启动模型、core、client、native、J、BVP、audit 或等待进程。本条不是数值完成结论。

## 真输入返回后的使用

`ACTUAL_ACCEPTED_SUMMARY` 必须取自设计主线真正返回的 terminal summary 路径。它是待真实返回后填入的路径变量，不是一个预猜的 attempt。

```sh
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/prepare_secondary_ext4_lambda_one_dn_command.py prepare \
  --work /workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a \
  --design-summary "$ACTUAL_ACCEPTED_SUMMARY" \
  --outdir /workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/lambda-one-owned-command-a
```

若真实 port 不使用上述已有自动 baseline 路径，显式传入其原 exact config 的 `--tail-config`；完整 config SHA 门照旧。新 helper 没有 `run` 子命令。真正准备成功后，使用其输出 JSON 中的 `actual_owner_command` 原列表执行一次，由原 owner 负责全部子进程；本记录没有执行这个步骤。
