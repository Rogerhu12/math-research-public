# Actual89：26 查询完整原件读回入口与接线

作者：geometry；日期：2026-11-15。状态：独立源码、请求及工作流草稿已冻结；仅作源文本、AST、shell 语法及已有 JSON/文件 SHA 核对。尚未执行本入口、未下载原大包、未导入数学模块，也没有新的科学结果。

本入口补齐 actual89 尚未在本地取得的导出数组证据。原 actual89 的 warm、所有 trial、QP 与 FD 结论已经从公开原件读出，不以本次 byte audit 作为这些结果或 request94 的前置门。本入口不重新解释原 success 标志，不改原方程、方向、预算、容差或验收。

## 1. 为什么需要独立 26 reader

[Original interface specification, lines 8–26](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-actual89-complete-prefix-byte-reader-interface.md?plain=1#L8-L26).

## 2. 绑定的唯一实际大 artifact

[Original interface specification, lines 28–53](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-actual89-complete-prefix-byte-reader-interface.md?plain=1#L28-L53).

## 3. 26 个 typed queries 与来源

[Original interface specification, lines 55–78](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-actual89-complete-prefix-byte-reader-interface.md?plain=1#L55-L78).

## 4. 原件字节检查和导出范围

下载器仍为 `exact_20261114_fetch_pinned_public_artifact.py`，SHA256 `51224788078acff0a522b4850c8d971a29cbc6d3cecd1c7cd1a724aaa24aa859`。只在内存中替实际 tuple、metadata head 绑定和 adapter schema；安全提取、完整 ZIP 验证、每个 member CRC/size/SHA、readonly 原件发布与 receipt 逻辑不变。

检查按以下顺序进行，原 outcome 与 trial/FD 小报告先写，随后才核完整导出字节：

1. 原 status/model、全部原 trials、accepted 和 nearest 标量视图；原 QP、C 比较、actual full-model evidence；原 FD。原值只复制，不重算任一 merit、norm、失败角、最坏行或误差。
2. `domain-operator/manifest.json` 的全部 NPZ。每个 archive 的完整 member 集合、dtype/shape/byte count、原 identity SHA、可用 raw SHA 均核；全 rows/Gamma/Pi/beta 分块再按原顺序核完整数组身份。
3. `condensed-array-manifest.json` 的全部声明文件与结果引用。完整 parts 清单必须逐 descriptor 一致，重复完整数组按相同 identity 去重记录，所有引用数仍记录。不会运行 H/B/BT、QR、CG 或任何 model action。
4. `condensed-root/status.json` 声明的全部 14 个原 raw 输出，逐文件 SHA/size/dtype/shape 核。仅靠这些导出件不能审原 RAM-only 完整 factor；输出保持 `full_factor_files_independently_audited=False`，不把它改成真。
5. 所有 `collocation-observer/evaluate-*.json` 和原 run summary，核保存的返回值/残差字节未改变标志，并复制原 argmax 读数。遍历原 model 中所有 midpoint NPZ 引用，核文件和各 member 身份；分别导出 present/matched 列表，是否覆盖全部保存 midpoint 文件使用实际 equality 结果，不凭期待写真。

NumPy 仅用于读取 NPY/NPZ、dtype/shape、C-order bytes、原父 JSON 数组到其声明 dtype 的字节比对和整数索引列表。没有数值模型 import、RHS、Jacobian、ODE、FD、QR、求根、矩阵作用、范数计算或新增区间算术。

`large-arrays/complete-original-byte-audit.json` 导出每项原 payload/数组身份及完整拼块报告；`large-arrays/complete-transport-receipt.json` 导出完整原 archive member 收据。五件原报告（status/model/FD/C-comparison/QP-summary）直接复制到 `large-arrays/original-reports/` 并核复制前后 SHA；不重序列化。

**读回 artifact 不再次复制数百 MB 的 NPZ/raw 数值 payload。** 它保存完整验证明细与原来源索引；完整 raw 原件仍由已锁 actual89 artifact 保持。这个范围与 shared25/已完成 actual86 reader 相同。本稿没有把未运行的新 reader 或未取得的 payload 写成 PASS。

## 5. 唯一 completed-reader 工作流接线

基线为 root 指定的 `visible-larger-public-completed-readback.yml`，20,778 B，SHA256 `8953f0c350fab99d1a1dedf73374c1b3414ffa9be80b2ada6412f62c3d5ab1de`。草稿不创建第二条并发入口；仍只有原 request path push trigger、同一 concurrency group，`cancel-in-progress: false`。

工作流文本只加四处 `prefix26`：source reader map、CLI reader map、prefix CLI family tuple，以及已有 publication-recovery allowlist。其余 step 正文、固定 setup、token scope、artifact/publisher、所有旧路由均逐字保持。实际 request 中 `recover_original_publication=false`；未请求 R276，所以两个通用条件 step 只正常退出，不能在回执中冒称执行了 R276 或恢复出版。

新 request 只锁三件可执行来源：本 reader、上述 512247 下载器、原 publisher `root_20261114_publish_actions.py` SHA256 `22e640bb764936215e0bf0d2a4cefcb69808e27b2c81cf0c6b94a751a1e5b9ca`。四个 actual26 科学入口只被读取 SHA，不导入执行。

runtime 沿原 Python 3.12.14、NumPy 2.3.5、固定 checkout/setup/upload SHA；原 job 120 分钟及 4 GiB 原件读取空间声明不变。这是 storage budget，不是数学门。仅 original-byte fetch step 与已有 publisher/recovery step 获 token；本请求不激活任何科学 step。原件中保存的父86已足够，无第二次 fetch。

实际 CLI 由工作流生成，等价于：

```bash
python -u "$VISIBLE_COMPUTATIONS/root_20261114_read_completed_twenty_six_prefix.py" \
  --request-number 89 \
  --run-id 43671882961 \
  --artifact-id 14145231618 \
  --artifact-name visible-followup-condensedqp-43671882961-1 \
  --expected-size 687750414 \
  --expected-sha256 e2859210d8baf814f4b6f88fbea5a0157ebbfce55c4c6a02429d4c64848c3583 \
  --source-commit 032c513ab5db8aff98a6efca2070375418846098 \
  --parent-directory parent86 \
  --parent-warm-sha256 d38c6968225535cb26c46c9dc3f9892603ef0c94942d9c571356fa016bccf69e \
  --parent-status-sha256 7d6e7fa1fa3e92397d353f1e9b7c2a9c12d750f9714c2e79b1cfdfc40862a235 \
  --download-out "$RUNNER_TEMP/original-completed-43671882961" \
  --out "$VISIBLE_OUT/request89-readback" \
  --repository-root "$GITHUB_WORKSPACE"
```

唯一 request 目标仍为 `topics/visible-flex-larger-amplitude/computations/public-completed-readback-request.json`；lane 仍 `receipts`，上传名字仍 `visible-completed-readback-${run}-${attempt}`。科学 run89、后续 reader run 以及 request94 三者身份分开。本地没有 dispatch。

## 6. 失败保全和实际回执判读

原 scalar/status/trial/FD/QP 报告在 full payload audit 前保存。若后续检查失败，保留已读原值和独立 traceback，记录实际 failed stage；`original_successful_scientific_run_not_reclassified=True`，不把 byte/transport 错当原求解失败。

全部数组核完成时，实际 report 才设置 `completed=True`、`byte_audit_completed=True`。这些是本次读取工作完成标志，不是原 `success`、coupled/native/closed field 接受，也不是连续曲率、metric、reach 或 δE 证明。

完整 derived report 无论大小均留 artifact；有界 public summary 超过原 90,000 字节阈值时仅缩小公开视图，完整内容保留原 artifact 路径。这一文件传输机制不删 scientific arrays、不降低数值门。

## 7. 本地已完成的静态证据与冻结清单

独立文件目录：`/tmp/visible-larger-twenty-six-readback/`。请求目录：`/tmp/visible-larger-request89-readback/`。reader 全 diff、四处 workflow diff、86→89 request 全 diff 均在相应目录。

已完成：新 reader AST/compile-only；34/35 顶层定义 AST 不变；全部源修改可逆；既有四个26入口和三request pins 的原 bytes SHA；actual89 原 model/status/query metadata 的一致性；唯一 trigger/concurrency/三项变动 step 的结构比较；8 段 shell `bash -n` 与 5 段 inline Python AST/compile。上述检查程序不导入 reader，不执行 workflow 命令。

文件|bytes|SHA256
-|-:|-
新 reader|50,510|`36743c90d689525b975cec0acc66cdfa8051588ff8ce38f61e52120ad94c8527`
completed-reader workflow 草稿|见冻结清单|`0b11f0796b268e98812b18e167f2862336093ea983df5fd036dd1162499be720`
actual89 request 草稿|见冻结清单|`3ac6ac20b7f993b9a71900283738f3dcf1758056823e88450e8bfc569345dca9`
request89 静态检查 JSON|14,801|`91e9d445e284ed55dbe098596f08c7242fcb4d47c16c2d2e25b905cb75f44b1f`

source 及 workflow 没有待填科学 SHA，也没有新数学结果占位；未来 actual reader run/artifact tuple 必须等真实运行产生。root 统一审读、复制和普通 Git 发布，本稿不要求另设审核门，也不阻 request94。
