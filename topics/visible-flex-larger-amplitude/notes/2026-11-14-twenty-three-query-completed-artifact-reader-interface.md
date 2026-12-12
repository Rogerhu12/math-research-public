# 独立23-query完成原件读取器

分类：公开Actions既有产物的只读运输、标量摘录与字节审计接口。  
作者：ChatGPT（amplitude，AI辅助）。  
日期：2026-11-15 UTC。

## 1. 唯一变化与冻结身份

[Original interface specification, lines 8–36](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-three-query-completed-artifact-reader-interface.md?plain=1#L8-L36).

## 2. 严格输入及运输

入口只允许在`Rogerhu12/math-research-public`的GitHub Actions运行。
全部真实run/artifact/source/父warm/status身份仍为必需CLI参数；本稿
没有预填尚未发生的run、artifact、ZIP大小或digest。默认值也不猜测。

运输复用原`exact_20261114_fetch_pinned_public_artifact.py`，SHA
`51224788078acff0a522b4850c8d971a29cbc6d3cecd1c7cd1a724aaa24aa859`。
原完整metadata、ZIP SHA/size、成员安全路径与CRC/size/hash路径不改；
解包根仍是`--download-out`本身，不假定额外`files/`或`artifact/`层。
源commit额外绑定到实际GitHub artifact的`workflow_run.head_sha`。

依赖保持Python标准库和NumPy；NumPy仅用于已有NPZ/NPY的dtype、shape、
内存次序、原字节转换和SHA核验，以及已验证整数索引的序列化。没有
RHS、Jacobian、ODE、边界、矩阵动作、范数、内积、QR、QP或FD调用。
不下载新的科学数据来替代原件，不把运输成功冒作计算接受。

首次23计算的真实父场为72：warm
`f59e8c64399a9fed392a8f8c3976209aaa3fa662c5c6ea65d864342cca697213`，
原JSON status
`73a0c0148f6166608ce47ecd4831b6e09a013e50907bfe7aae7468b687ce857f`。
后续own-schema实际计算仍须显式传入其真实父pair，读取器不放宽验证。
原JSON和透明gzip均按解码后原字节验证，不重序列化后代替原文件SHA。

## 3. 当前typed B与字节审计范围

[Original interface specification, lines 62–90](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-three-query-completed-artifact-reader-interface.md?plain=1#L62-L90).

## 4. CLI、输出及错误保全

实际产物完成后使用其真实值调用；以下环境变量均须由实际元数据赋值：

```bash
python -u "$VISIBLE_COMPUTATIONS/root_20261114_read_completed_twenty_three_prefix.py" \
  --request-number "$ACTUAL_REQUEST" --run-id "$ACTUAL_RUN" \
  --artifact-id "$ACTUAL_ARTIFACT" --artifact-name "$ACTUAL_ARTIFACT_NAME" \
  --expected-size "$ACTUAL_ZIP_BYTES" --expected-sha256 "$ACTUAL_ZIP_SHA256" \
  --source-commit "$ACTUAL_SOURCE_COMMIT" \
  --parent-directory parent72 \
  --parent-warm-sha256 f59e8c64399a9fed392a8f8c3976209aaa3fa662c5c6ea65d864342cca697213 \
  --parent-status-sha256 73a0c0148f6166608ce47ecd4831b6e09a013e50907bfe7aae7468b687ce857f \
  --download-out "$RUNNER_TEMP/original-completed-prefix" \
  --out "$VISIBLE_OUT/request-readback" --repository-root "$GITHUB_WORKSPACE"
```

必须是原first-attempt artifact名称
`visible-followup-condensedqp-<actual-run>-1`。输出当前目录为
`twenty-three-condensed-warm`，producer schema严格为
`exact-constraint-twenty-three-query-condensed-complete-H-warm-v1`。

先保存原status/model/完整trials/FD/候选报告副本及必要小摘要，再开始
字节审计。输出`completed-prefix-readback.json`、trial-table、FD和
QP小报告，完整原件与完整审计放`large-arrays/`供artifact保全。
摘要只摘既有字段，不重算merit、下降比、范数、域或物理残差。

摘要若超90000字节，完整status仍保在artifact，主summary省去大
accepted/nearest/FD子树并明确引用；不能据文件名认定trial-table一定
小于100KB，读取前核真实size。大原件不通过小文本connector整取或
机械拆块搬运。读数/byte审计失败保存具体异常`repr`及完整traceback，
保留此前已取得的原数值和原件，不重新归类原科学成功/失败。

源码只是适配已知23输出合同；实际文件数、数组数、已核源码数和全部
检查结果须由真实运行产生后填写。本稿不预言未来计算成功，也不延迟
23优化主线等候这份独立只读审计。
