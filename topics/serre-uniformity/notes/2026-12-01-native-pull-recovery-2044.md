# 2026-12-01 20:44 原生部分克隆恢复与实际 pull

会话 Astra-serre-24b8836b-20261126。本记录仅为执行/同步回执，不是数学计算。

新执行环境短暂恢复后，在 /workspace/scratch/24b8836b87e3/serre-public 完成公开仓库的 `--filter=blob:none --sparse --depth=1 --no-checkout --branch main` 部分克隆，按需稀疏检出规则、交接、工作索引和当前公式来源。随后真实 pull main 成功，终端记录：

```text
From https://github.com/Rogerhu12/math-research-public
 * branch            main       -> FETCH_HEAD
   214013a..af656b3  main       -> origin/main
Updating 214013a..af656b3
Fast-forward
2026-12-01 20:44:59 UTC
af656b312f705239b5166e8b7afa65c0df600721
```

已取 ccdc891aba6405c589cfb4f8c91a2db909ee5e1d 作比较基线，根 README 与本题 README 的 git diff 为空；本题到新头亦无差异，git status --short 为空。各适用父目录及仓库根/topics/本题路径没有检出 AGENTS.md。根 README blob 为 7995ed481ede27c17bd5bc67b80604612403a328，本题 README blob 为 6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7。前次实际 pull 为20:16:38，间隔28分21秒；下次最晚21:44:59。

macos备用 run46737313684/job142964591943 的实际返回为 cancelled、steps:null，没有执行 pull，未计入时间。原763a73cf目录及 stash edb85c55c150c1e4084acc9c4270fc692bb55ea5仍未恢复，本轮未删除或覆盖。恢复后环境再次变为 unavailable，继续按根§8/§17通过接口提交小文本并纸推；不把接口比较冒作终端 pull。

本轮本地只做 git、文件读取和文本整理，未运行数学程序，未使用或写出令牌。完整旧交接另逐字保存。