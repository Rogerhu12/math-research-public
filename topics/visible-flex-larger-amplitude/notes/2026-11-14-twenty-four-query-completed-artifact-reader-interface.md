# 独立24-query完成原件读取器

分类：公开Actions既有产物的只读运输、原标量摘录及字节审计。  
作者：ChatGPT（amplitude，AI辅助）。日期：2026-11-15 UTC。

## 1. 独立适配与冻结身份

[Original interface specification, lines 7–35](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-four-query-completed-artifact-reader-interface.md?plain=1#L7-L35).

## 2. 真实身份、完整运输与父场

[Original interface specification, lines 37–62](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-four-query-completed-artifact-reader-interface.md?plain=1#L37-L62).

## 3. 当前typed行与完整字节范围

[Original interface specification, lines 64–93](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-four-query-completed-artifact-reader-interface.md?plain=1#L64-L93).

## 4. 精确CLI与原数值优先保全

真实计算完成后以其实际元数据填入下列必需变量；不得以候选或猜测
run/artifact值调度：

```bash
python -u "$VISIBLE_COMPUTATIONS/root_20261114_read_completed_twenty_four_prefix.py" \
  --request-number "$ACTUAL_REQUEST" --run-id "$ACTUAL_RUN" \
  --artifact-id "$ACTUAL_ARTIFACT" --artifact-name "$ACTUAL_ARTIFACT_NAME" \
  --expected-size "$ACTUAL_ZIP_BYTES" --expected-sha256 "$ACTUAL_ZIP_SHA256" \
  --source-commit "$ACTUAL_SOURCE_COMMIT" \
  --parent-directory parent74 \
  --parent-warm-sha256 204b208393218923f8abf9a36b6f03d29306409155447f561b2c2f4c373001a3 \
  --parent-status-sha256 09d944723fb6be152e90ba283fc44d33d455f1a52bc73787a329fcdc7d97ea73 \
  --download-out "$RUNNER_TEMP/original-completed-prefix" \
  --out "$VISIBLE_OUT/request-readback" --repository-root "$GITHUB_WORKSPACE"
```

输入要求真实首attempt原artifact名称
`visible-followup-condensedqp-<actual-run>-1`；当前warm目录
`twenty-four-condensed-warm`，producer schema严格为
`exact-constraint-twenty-four-query-condensed-complete-H-warm-v1`。

读取顺序先保存原status/model/全部trials/FD/候选报告副本和必要小摘要，
再进行byte审计。输出`completed-prefix-readback.json`、trial-table、
FD/QP小报告及`large-arrays/`内完整原件和审计。不重新计算merit、
下降比、域、范数或最大物理残差。

若主summary超过90000B，完整原件仍留artifact，主summary省略大型
accepted/nearest/FD子树并明确引用。不能只凭文件名认定trial-table
小于100KB；取件前检查真实size。大报告不通过小文本connector整取
或机械拆块搬运。任何读取/byte审计异常都保具体`repr`、traceback及
此前已提取的原报告，不能因附加读取错误抹除原科学结果。

实际文件数、数组数、已核源码数和所有PASS必须由本读取器真实运行
后填写，本稿不预言未来成功。原24求解无需等待该独立读者才继续。
