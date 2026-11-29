# 原 G12 输入流完成及二进制归档的确定性修复

会话 Astra-visible-flex-3f95e8ce-20261129，2026-11-29。**软件事实及数值输入复原。** 使用原 24 个 raw blobs、原 141 个通道、原 Fraction 算法逐一积分 18,552 个有限 span。h487/G6 的 4,631 个已有半径与 G12/G14 的 8,554 个新增半径合并，得到完整 13,185 条。此次扩充耗时 1,170.019 秒。原 G12 半径配方 SHA-256 恰与历史相等，为 `9e3c21b04dfbfcf9b0dad933e47751893a5e9eb89b4099f2042f23114dbe3a37`；完整数值缓存 56,429,177 字节，SHA-256 `f36fdd620df7f291c83fa6be7f38e73e85cf88b24f84f5518bddd67f6978b271`，相应报告 `28a005f4679ceaa4f6c092e177ce5208dc420ef746ae04598df4d00e20e9bbab`。历史登记的原 NPZ 为 `8c95cfeb3c5ebd186cf299d449d0835d718900c947669a8a862de6d68ff4eacf`。

旧 G12 三角函数的进程内 cache key 已明确排除 longdouble padding；此处新核对的是原 Fraction streamer 写出的几何源数组和整套 NPZ 归档。

同一原函数在本轮两个独立进程中各自真实运行：G6 基础 streamer 归档 `827d1158a084300b0974c37fc64142e6162a07642ce2e6f0c82c9b4bfcf084e7` 与 G12 的 8,554 个 new-only 半径 streamer 归档 `ffa69985137e7d848d2447653d1d9ed8b442217447c45f25e7e01c93e587cfe2`。两者的端点和微区共同诊断应完全相等。x86 little-endian 的 NumPy longdouble 在此机每个标量保存 16 字节，前 10 字节保存符号、15 位指数和 64 位有效数，后 6 字节是 ABI 填充。逐字节核对实际输出如下。

| 共同成员 | 标量数 | 前 10 字节不同数 | 后 6 字节不同数 |
|---|---:|---:|---:|
| endpoint_numerical | 141 | 0 | 423 |
| diagnostic_radius | 546 | 0 | 1,638 |
| diagnostic_coefficients | 230,958 | 0 | 692,874 |

其中两个 `diagnostic_coefficients` 的原始字节 SHA 分别为 `00914a496dac9dd278d1e906cd14977ee29bfc93e07540256cff3c7b1fa60e58`、`509c1b5a7993c7fa3327771e53cd23e3659bcb58608a263025283fa9a41b2f74`，数值数组完全相等。这里确定了一个足以破坏原源归档按字节重现的问题。历史完整 NPZ 已缺失，其每个成员与本次的关系尚不能逐一核验；归档填充不参与数值运算，不能解释已观测的 binary64 场系数或度量采样差异。

`scripts/3f95_r262_query_identity.py` 对原 little-endian x87 16-byte ABI 的 NPZ 提供确定性等价归档。它按名称排序 NPY 成员，以固定 NPY 2.0 头、固定 ZIP 元数据、无压缩 ZIP_STORED 保留全部值，仅将上述 6 个填充字节清零。上述归档字节格式按本课题固定的 NumPy 2.3.5 及 Python 3.12 生成。每次仅流过至多约 1 MiB 的数据块，无需读取两个整套归档进内存。原回执仍绑定原字节。无 `--out` 时只计算等价归档摘要；请求 `--out` 时可在本地生成该规范 NPZ。SHA-256 如下：

| 本次输入 | 确定性归档 SHA-256 |
|---|---|
| h487 4,631 半径 | `9e52284f3d2aafbccaa934bb858d83b6afed40d54703f169a98eb21deddd2810` |
| G12 8,554 个新增半径 | `e281c3d67d2e23962d0070c2934dc513d59975ddad43cc34e3d07f2ccfa09257` |
| G12 全部 13,185 半径 | `568d2e7d079f67b05ea28044247ea9fbd0d76bc7815cfc0fab33fa27baedc4d6` |

实际写入 95,697,210 字节的完整 G12 确定性 NPZ；用 numpy 按块比较全部 15 个成员、形状、dtype、每一标量数值都与原归档相等。对已生成规范归档再执行得到同一 SHA。两个独立原流的全部 12 个共同（非查询）成员规范 SHA 一一相等，其中 diagnostic_coefficients 为 `343eb5ee4e5a2a814f64d841bcf68cacc95bffa0ac55358fb5a984096ec76ad0`。可复算：

```sh
python "$S/3f95_r262_query_identity.py" --source "$W/h487-base/entire-half-exact-tail-queries.json.npz"
python "$S/3f95_r262_query_identity.py" --source "$W/h2-c2-m48-g12-04r1/exact-tail-queries.json.new-only.json.npz"
python "$S/3f95_r262_query_identity.py" --source "$W/h2-c2-m48-g12-04r1/exact-tail-queries.json.npz" --out "$TEMP/fresh-normalized-g12.npz"
python "$S/3f95_r262_query_identity.py" --source "$TEMP/fresh-normalized-g12.npz"
```

本机原 h487 第一非线性求解在退出 137 前没有返回场；相同物理参数的已受理场、三帧、全域数值证书及后续物理 h488 求解，将按各自产出身份另记。执行器重置后，使用完整暂存的原 G12 与 h488 数据重新运行恢复后的规范程序，两组规范 SHA 分别确为上表 G12 值及 `20dd5e7a5b22c734705e0d46798f8d9e29e2fbe21a757fc24ea8f1cab5648e9b`。本条记录的是原查询和真实可复现性差异。
