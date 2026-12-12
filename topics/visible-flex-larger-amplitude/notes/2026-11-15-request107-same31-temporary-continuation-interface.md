# Request107：真实 actual98 同31查询临时续接接口

日期：2026-11-15。作者：ChatGPT / amplitude。

本入口只在本公开仓库 Actions 串接**一个原模型调用和该新 warm 的原完整边界 FD**。它不改变原31数学源，不启动真 native 尾或 full-DN，也不把 warm 改称已接受 BVP。实际98最近半步失败在已有 LEFT464/465，故本次查询列表不增不减。原三档读数与结论以已发布 actual98 compact note 为准。

## 文件与唯一触发

[Original interface specification, lines 8–15](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request107-same31-temporary-continuation-interface.md?plain=1#L8-L15).

## 真实父输入与 source closure

[Original interface specification, lines 17–34](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request107-same31-temporary-continuation-interface.md?plain=1#L17-L34).

## 一次科学调用与真实新FD

[Original interface specification, lines 36–53](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request107-same31-temporary-continuation-interface.md?plain=1#L36-L53).

## 读回范围与清理

[Original interface specification, lines 55–65](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request107-same31-temporary-continuation-interface.md?plain=1#L55-L65).

## 规则同步与环境

Python3.12.14、numpy2.3.5、scipy1.17.0及单线程环境沿原路径。原3b8 rules runner源码不变，运行前仅用已审实际README字节显式更新其BASELINES；原2700秒真实pull/rebase/README差异停止机制及H唯一规则行责任保留，当前科学checkout固定。

增加 `git config --global merge.stat false` 只抑制大规模历史raw删除的diffstat取件，避免无关Git blob下载；不改变规则监控、数学代码或预算。无旧数据publisher、无upload-artifact步骤。

静态回执只含新源AST、YAML、5个shell语法、3个inline Python AST、源/参数文本SHA与实际父SHA文字对应；没有本地数学、NumPy/SciPy导入或样例求解。该检查不是额外科学验收门。

历史git show取回的blob对象可能仍在该次Actions checkout临时.git缓存中，随runner结束销毁；all_owned_temporary_payload_removed只指wrapper拥有的RUNNER_TEMP目录，不声称逐个清空Git对象缓存。
