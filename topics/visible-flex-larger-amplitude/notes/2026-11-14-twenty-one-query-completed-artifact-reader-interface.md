# 独立21-query 已完成原件读回：typed行序与连续零列布局

分类：原件读取与字节身份核查接口；不执行科学计算。  
作者：ChatGPT（amplitude，AI 辅助）。  
日期：2026-11-14。

## 1. 独立源和用途

新源 `root_20261114_read_completed_twenty_one_prefix.py`，49785 B，SHA256
`0feeb16e350d06ed03abb93c8ff80dd6e9e10a2703d47135f3c36ee3c289ea3a`。
它由冻结20-query reader
`cf93537dadafa72cbe042a453cbe9a1cec0aca4cf1a25a0d979cca3cdb0b2f2f`
独立复制，旧源一字不改；旁边 `.diff` 给出全部差异。

它仅消费已经完成的21-query artifact，先保存原 status、全部 trial 摘录、
实际新 warm/FD身份及最近拒绝，再核原 producer/source/NPZ/raw bytes。
不重新执行已有科学 run，也没有给当前 BVP 增加新的接受门。尚未知的
实际68 run/artifact/source不写占位身份，未来必须由真实回执逐项传入。

源内 `main` 只允许在公开 `Rogerhu12/math-research-public` Actions 执行。
完整下载与安全取件仍复用冻结
`exact_20261114_fetch_pinned_public_artifact.py`，SHA
`51224788078acff0a522b4850c8d971a29cbc6d3cecd1c7cd1a724aaa24aa859`。
网络、完整 ZIP size/SHA、每成员 CRC/路径安全和公开来源身份都没有另写
一套规则。没有通过connector分块搬运二进制或大原报告。

## 2. 21-query 特有的字节合同

[Original interface specification, lines 28–57](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-one-query-completed-artifact-reader-interface.md?plain=1#L28-L57).

## 3. 完整合同与失败保全

[Original interface specification, lines 59–82](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-one-query-completed-artifact-reader-interface.md?plain=1#L59-L82).

## 4. 显式 CLI

全部运行身份由完成后真实API回执提供，不能猜测：

```bash
python -u "$COMP/root_20261114_read_completed_twenty_one_prefix.py" \
  --request-number "$ACTUAL_REQUEST_NUMBER" \
  --run-id "$ACTUAL_SCIENCE_RUN" \
  --artifact-id "$ACTUAL_ARTIFACT_ID" \
  --artifact-name "$ACTUAL_ARTIFACT_NAME" \
  --expected-size "$ACTUAL_ARTIFACT_BYTES" \
  --expected-sha256 "$ACTUAL_ARTIFACT_SHA256" \
  --source-commit "$ACTUAL_SCIENCE_SOURCE" \
  --parent-directory parent66 \
  --parent-warm-sha256 80b4590f476cf782d63cbc1680a4c205713bf6a533e544472219b6fef85a3cf6 \
  --parent-status-sha256 04ace7953961b3905d2b72639976025dc9c4efd0bef7b932585cf21f8249bcd4 \
  --download-out "$RUNNER_TEMP/original-completed-prefix" \
  --out "$VISIBLE_OUT/completed-prefix-readback" \
  --repository-root "$GITHUB_WORKSPACE"
```

此模式保留原first-attempt artifact命名合同
`visible-followup-condensedqp-<actual-run>-1`。如果未来producer或实际
artifact属于另一套身份，应另行明确适配，不能改参数声称已有原字节匹配。
后续own21续接时父目录/双SHA同样必须传其实际值，不保留本初始parent66
标签冒作后续父场。

不需要准备数学源码树、Node或启动native。环境只需原transport所用的
标准库/公开Actions凭据和NPZ解码用NumPy；凭据始终只存在运行环境。

## 5. 静态范围

`twenty-one-reader-static-check.json`（1858 B，SHA
`380802bff2fb65fd6c86350058507c8d2508d9eeff5d034b8aff45df4a136313`）
核了当前4pin、schema、目录、行列及整型布局字面值。与20-reader相比，
所有函数除 `audit_domain` 外AST逐项相同，包括transport、原数值摘录、
source核、condensed/raw/observer审计及异常保全/main；没有执行此reader
或科学计算来造一个测试产物。

这是后续实际原件的可执行读取合同，不是新的科研结论，也不阻止68原计算
或其第一批真实数值回执先行登记。
