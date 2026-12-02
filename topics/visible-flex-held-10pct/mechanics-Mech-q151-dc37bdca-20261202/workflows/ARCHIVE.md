# GitHub Actions 工作流归档

本目录保存本工程在公共仓库提交 `4ceb0a5d2070bc7b3352780d797f506f4acaae02` 的 25 份工作流原文。清单逐份记录原始路径、Git blob、SHA-256、字节数、触发条件和主要执行脚本。[查看完整清单](index.json)

历史求解请以工程[源清单](../SOURCE_MANIFEST.json)和对应 `results/runs/<run>/…/run.json` 中的数值源提交为准。在仓库根目录运行下面的命令即可查看该次执行所用的工作流。把 `SOURCE_SHA` 换成运行回执中的实际提交，把 `ORIGINAL_PATH` 换成清单中的原始路径。

```bash
git show SOURCE_SHA:ORIGINAL_PATH
```

重新生成同一归档需要 Git 和 PyYAML。在当前目录运行以下命令，目标使用一个单独目录。求解和实际场恢复命令见[复现说明](../REPRODUCE.md)。

```bash
python prepare_workflow_archive.py --repo "$(git rev-parse --show-toplevel)" --source 4ceb0a5d2070bc7b3352780d797f506f4acaae02 --out /tmp/q151-workflow-check
```
