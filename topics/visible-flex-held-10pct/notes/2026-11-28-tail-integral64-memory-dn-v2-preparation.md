# 第五来源：integral64、完整 QR 与完整 native-memory 的实际 DN 入口

本条完成独立可执行来源接线与 source-only 检查，尚无真实 λ=1 输入，也没有运行新的 BVP、完整 J、native 尾或八轮 outer。旧四号 provider 保持冻结；它的原清单路径问题与 v1 的嵌套恢复问题见 [实际失败记录](2026-11-28-tail-integral64-original-inventory-and-loader-failures.md)。

## 实际选择的来源

四个当前入口位于 `scripts/resume_20261128/tail/`：

| 入口 | SHA-256 |
| --- | --- |
| `prefix_actual_dn_integral_qr_driver_v2.py` | `87fcbc52f7c148abf1517bf91eaa94f033cba7d79fd3914e65eba88161c2c0cd` |
| `continue_original_actual_dn_integral_memory_qr.py` | `be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a` |
| `integral_memory_qr_actual_coupled_prefix.py` | `e1c0b75b55d78f97254ed7b05392f2046ee3be2ffbcd453f5d4daf46dc34c813` |
| `run_lambda_one_actual_dn_integral_memory_qr.py` | `652482163cb4475d69dd412c645a4f1548558eb80979642af1030cba214723c5` |

协调器 schema 为 `original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1`；读取器 source kind 为 `actual_lambda_one_integral64_full_jacobian_qr_native_memory_final_physical_height`。原 `accepted_coupled(source_run, coupling_summary)` 及 `load_coupled_prefix` API 保持完整返回来源合同，不能把它贴成旧四号来源。

前缀外层 schema 为 `original-actual-dn-integral64-complete-prefix-partials-csr-qr-execution-v2`。它在当前进程真正委托原 `8011d60a…` 主函数，保其完整原偏导张量、全部 CSR、同一完整 CSR 的 QR、后构造映射、原残差和全部科学门。委托参数与外层操作系统命令分别记录。source-only 清单唯一映射也包住原完整执行 checker，原文件没有变。

## integral64 与 private loader 的准确生命周期

新外层在真实原 material factory 返回其模块之后、首个 core 构造之前，向真实 `material_flattened_support_core.py` 安装已冻结 `eef095af…` adapter，再交由原 lifetime 包装器安装 c56。它仅将两个独立积分行分成 64 行，保留每行全部原 Gauss 节点、权重、全部参数列、外层累和、中心与完整缓存。原 RHS/Jacobian 径向批大小仍为 8。

`ef4906f6…` 是已阅读并绑定的 design 参考入口，没有被本外层执行；新记录明确 `design_entry_invoked=false`，真实操作是本外层直接安装 eef。原内层全部返回后，c56 已恢复；本外层先恢复 eef，再退休该进程私有 portable 模块上的全部嵌套加载器，最后保存实际终态。正在内层调用时拒绝退休。终态须有正整数个实际 private modules，且 loaded/restored 数相等；唯一实际 material 安装仍严格为一项。

## native 与最终物理场的范围

本入口沿已发布 `native_complete_memory.py`，在旧环境设置之后显式选真实 typed-COO helper。新准备源、原 staged-write manifest、完整 worker 请求/响应序列、最终正常关闭、typed 完整线性存储回执分别绑定。原 native4、chord3、八轮 outer、全部 H、完整状态和最终真实 fresh J/height-J/audit 均保持；prefix 的资源余量不被当成全部未来 native 写入的上界。

bounded point cache 的上限仍是登记中的 packed backing 逻辑字节，不是 GC 或 RSS 已立即释放的证明。每个原响应完整序列化后才瘦身 `last`；这些已发布资源改动没有再次求解或验证旧场。当前新前缀来源明确增加 eef，不由旧 native-memory 标签推断它存在。

最终 binding 仍来自真实 saved physical PPoly 的 endpoint H，并与 raw H 分列；source mean、全部参数/模式、最终完整 packet 与原 profile 身份都由原科学 gate 核。未来 own-fixed 分支必须显式注册本 source kind，不能靠字符串重贴迁移旧锚。

## 已实际执行的有限检查

断线恢复后实核三个新高层入口仍指向 v1，中断补丁及其 receipt 均未落盘；随后保存原字节并真正完成 v2 指向、协调器 SHA 与读取器 pin 更新。

`check_integral64_dn_source_lifetimes.py` 的 SHA 为 `a87b92e4365bea4a6384c1d4f5efa234d2993e938a4decaab890c64242c2f25e`。一次实际 source-only 检查完成四源内存编译、三个 CLI `--help` 返回 0、读取器导入/来源 pin、原完整清单回调的安装与恢复，以及真实 eef/c56 安装和逆序恢复。

两个明确标为 synthetic 的透明包装器，只复现已读真实链的嵌套拓扑；没有声称执行真实内层 `main`。在 active 状态尝试退休被拒且没有改变顶层；退出 active 后完整私有链、外层加载器及原 class 方法均恢复。两个原积分的所有计数均为 0；factory 函数、core、model、BVP、J、native 都未调用。

报告为 scratch `held10-tail-preparation/integral64-DN-v2-source-lifetime-check-20261128.json`，SHA `d356ec74f8103e136d43559eecfa8ee21ef23c76d6721cb467b21e23c55fd297`；真实检查耗时 1.3118612700018275 秒，峰 RSS 67096 KiB。工具返回了完整末条成功输出，下一次 session 查询已不存在；本条不补造工具未显示的顶层进程退出码。逐个 `--help` 的子进程退出码由报告实际保存。此前 v1 的 28182/56084 历史范围没有回写。

## 真 λ=1 后的入口

启动器从设计完整终态 summary 读取实际 `result.run`，要求真实 λ=1 与全部原门，然后解析该 run 实际 port 绑定的 baseline config。不能用 `.128`、metric-failing `.256` 或推测 attempt 目录替代。

```bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/run_lambda_one_actual_dn_integral_memory_qr.py run \
  --repo /workspace/scratch/7c4e33ee17de/math-research-public \
  --work /workspace/scratch/7c4e33ee17de/held10-design-work \
  --design-summary /absolute/path/to/the/real/terminal/design-summary.json \
  --outdir /workspace/scratch/7c4e33ee17de/held10-design-work/new-integral64-actual-dn \
  --rhs-block 8
```

这里的 summary 占位符必须换成真实终态文件；以上没有被当作已执行命令。首个真实新场仍须支付原完整 inner/full-H/八轮 outer 及后继全图验收。
