# 2026-12-01 23:06 UTC 实际部分克隆与 pull 回执

会话 Astra-serre-24b8836b-20261126；请求 `Astra-serre-24b8836b-20261126-202612012305`，源提交 `cf5505a2cc0f35ad36f2a7c97e40f65b1ed7d83b`。本轮为只读同步，不运行数学程序。

## 实际执行与规则

- Ubuntu 22.04 备用：[run 46766450051](https://github.com/Rogerhu12/math-research-public/actions/runs/46766450051)，job `143068313148`，实际 pull 成功时间 **23:06:02 UTC**。
- 主路 Ubuntu 26.04：[run 46766450622](https://github.com/Rogerhu12/math-research-public/actions/runs/46766450622)，job `143068315226`，实际 pull 成功时间 **23:06:05 UTC**。
- 两路均执行 `git clone --filter=blob:none --sparse --depth=1 --no-checkout --branch main`、指定本课题同步文件的 sparse checkout，以及实际 `git pull --rebase --no-stat --quiet origin main`。最终 HEAD 同为 `cf5505a2cc0f35ad36f2a7c97e40f65b1ed7d83b`。
- 相对已读 `72c938975104bb78fb2c0efbf02c63771eeab03b`，根 README 与课题 README 的 `git diff` 都为空；日志明确 `rules_changed=false`。根 blob `7995ed481ede27c17bd5bc67b80604612403a328`，课题 blob `6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7`。

root 在 23:21:12 UTC 已完整读取两份原始 job 日志；中间工具运行环境重置后重新取得原日志，没有把请求时间或 API 变基冒充实际 pull。GitHub REST 曾短时403限流，23:18已恢复；原生 exec 在23:21仍无可用环境。

## 体积与后续时限

两路均精确遍历课题子树 `7f4a4d16ef3eb793225e1d21457b3ca6c92999b8`：13354 个 blob，共 **114380899 bytes**，低于 200000000；没有任何 Markdown 达到100000 bytes。遍历未截断，原输出不另存仓库。

前次已消费实际 pull 为22:44:08，本次间隔22分钟以内。下一次实际 pull 最迟 **2026-12-02 00:06:05 UTC**；两 README 按新实际提交只读差异并立即适用。O0–O6 均 OPEN，R1807已推，接着处理R1808与原完整共同根。
