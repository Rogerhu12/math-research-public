# 从外部临时目录向冻结第五 DN 入口转存原字节

本条解决一个实际路径合同：第五 coordinator 要求 `source_run`、其完整 raw、exact baseline 和新输出都位于同一个 `--work` 下。设计若在 `/tmp` 求解，而实际 native bootstrap/chord 源位于已有 workspace work，直接把该 run 传给旧入口会被拒。第五 launcher 还会沿真实 controller summary 的绝对 `result.run` 读取，因此单纯复制 summary 并不能改变该来源位置。

新增独立 `scripts/resume_20261128/tail/import_literal_lambda_one_for_dn.py` 不修改第五 launcher、coordinator、reader、prefix wrapper 或 own-fixed 注册。其作用是验证真正终态，然后在现有合法 work 下创建一个明确的文件副本进口，并直接委托原第五 coordinator。

## 实际依据与保留的来源

冻结 coordinator `continue_original_actual_dn_integral_memory_qr.py` 的 SHA256 为 `be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a`。它要求 copied run/raw/baseline/output 在 work 内，但不会把旧 run 中真实 `--outdir` 当成 copied run 必须曾经执行的位置。

原 `material_design_secant_predictor.accepted_original` 和 `material_design_continue.complete_initializer` 通过当前 run 父目录读取完整 raw 和 physical，并逐 SHA、完整原 PPoly、所有状态/参数、原 RMS/BC/metric 门核验；其绝对 `inputs`、`source_hashes` 仍从原记录的真实位置读取。冻结第五 reader `integral_memory_qr_actual_coupled_prefix.py` 最后沿实际 summary 的 `input.source_run` 再调用该原门，并核其完整 profile/chart/gauge/mean/port/参数声明。没有要求复制后的文件曾在新目录执行。

因此原字节副本是合法的文件位置转换，不是新求解，也不是改写执行报告。新源码明确区分这两件事。

## 通道的顺序

1. 在创建任何进口目录或启动 native 之前，读取真实 controller summary，要求原 `declared_finite_design_stages_passed`、数值 `accepted_lambda=1` 和实际 `result.run`。随后要求真 R53 原族、`homotopy=curvature_blend=1`、完整 $1\le M\le64$，再调用原 `accepted_original` 全门。没有对旧低 $\lambda$ 或 metric-failing 场的豁免。
2. 显式提供该最终 port 所绑定的原 baseline。其完整字节 SHA 必须等于 port 的 `config_sha256`，模式数相同，且不得已有 `chordMaxCorrections/traceFile/initialCheckpoint` runtime 增补。原 work 的 recovery setup、真实 executable/native manifest/chord install 也只读核原身份；本桥不重新编译或生成它们。
3. 在全新 owned import 下流式复制且保留五类原件：原 terminal summary、原 run、完整 raw、完整 physical、exact baseline。每份复制前后都重新核原件 SHA/bytes，副本逐完整 SHA/bytes 核同；未重新序列化报告、系数或 PPoly，未使用 symlink，也不删除原件。
4. 单独的 `literal-import.json` 记录每份 original→copied 映射及原实际依赖。原 summary 的 `result.run` 仍指真实原目录，原 run 的 command、输入/源码 hash 和原 `--outdir` 原样保留。进口摘要不被冒充成原 controller summary，因而不调用旧 launcher 的 `resolve` 来伪改路径。
5. `run` 动作直接启动冻结第五 coordinator，仅传入 copied source-run、copied baseline 和合法 work 下的全新 DN out。仍为原 native4/chord3/8outer、完整 H/J/audit 和完整 prefix 资源入口。真正返回后仍由冻结第五 reader 付款全部原门；新外层不能自己宣布 accepted DN。

实际第五 schema 和最终 source kind 准确保留为：

```text
original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1
actual_lambda_one_integral64_full_jacobian_qr_native_memory_final_physical_height
```

`prepare` 只付真实输入进口，不启动 DN；`run` 在一个全新的进口目录中先完成同样的准备，再直接委托。已有 prepare 进口的 literal source-run/baseline 也可直接交原 coordinator，不必重新复制。调用形状为：

```text
python -u scripts/resume_20261128/tail/import_literal_lambda_one_for_dn.py run
  --repo [实际公共仓库]
  --work [已拥有原 bootstrap 与 chord 的普通工作目录]
  --design-summary [实际已完成 λ1 controller summary]
  --tail-config [该真最终 port 绑定的 exact baseline]
  --outdir [work 下新的 owned import]
```

复制只付完整待复制 bytes 加单独 32 MiB 元数据/共享盘余量，并逐份重读 free。该余量不是 DN 或完整雅可比预算。所有原 prefix/native 资源门随后继续执行。此处也没有把第五 prefix wrapper 偷换为新的 tmpfs wrapper：DN 的输出存储与资源路线仍是另外一项真实执行责任。

## 真实准备验证与未付范围

源 SHA256：`07397fe60f6ae5b2f6c583a0a1d0b101384534cb82c03cfccdd69882ac02e9ef`。实际内存 compile、`--help`、`describe` 均返回 0，检查总墙钟 0.11123895799755701 秒、峰 RSS 12544 KiB。

唯一实际负向输入是早已真实终止的 `.256/M32` run：`held10-design-work/R87-strict-lambda256-M32-event-complete-J-recovery-20261128/run.json`。它被明确当作错误的 frontier 类型送入最早 JSON 门；该门在任何数组读取、复制、安装器或 DN 之前拒绝：不是实际完整 accepted λ1 controller summary。这不是对旧场重做 audit，也没有构造虚假 λ1 记录。

完整私有检查报告：

`held10-tail-preparation/literal-lambda-one-DN-import-source-check-20261129.json`

SHA256：`f472f88372189c5537b89e545ae69d0dee7ab0e57c7fd515fe6d1cee2a8e3889`。

本次新进口目录数、科学文件复制/修改数、`accepted_original` 数组读取数、installer/native/J/BVP 调用数全为 0。尚无真 λ1 可供该通道作正向执行，不能将准备检查说成路径进口或完整 DN 已经成功。

原绝对依赖必须继续存在并保持完整 hash；本桥不提供匿名路径拦截，也不声称把一个含绝对引用的原报告迁成完全独立目录。原点位、原 finite mean、原 profile、所有模和全物理 H 来源均未改变。未来若需释放某个原临时目录，应先据这份真实依赖清单决定可否释放，不能因 run/raw/physical 有副本而删除它仍引用的原输入。
