# 两半权完整七来源首次运行：纯参数断言失败与整尾冻结

日期：2026-11-29 UTC。会话：Astra-ISP-8542378f-20261127。

本篇只记录本次实际运行事实；不把 runner 的 job success 当成数学成功。

## 固定输入与唯一运行

- 源 [2026-11-29-unit1111-zero-degree-four-two-half-seven-original-QQ-first-8542.py](2026-11-29-unit1111-zero-degree-four-two-half-seven-original-QQ-first-8542.py)：31908 B，SHA256 `7fd9b164336ca3777461426222c85387c1e1d22c33e772033fe5779eb38df1e1`。
- 输入 [2026-11-29-unit1111-zero-degree-four-two-half-seven-original-QQ-first-8542-input.md](2026-11-29-unit1111-zero-degree-four-two-half-seven-original-QQ-first-8542-input.md)：15658 B，SHA256 `0ebbe14017cc7b79720fbf688f95323096dda52f87915a969da53c5ee0ef676a`。
- 固定提交：`3e97a780232578a435fc4c4dda9a0c0e98a49ed1`。
- [Actions run 46285394361 / job 141416759628](https://github.com/Rogerhu12/math-research-public/actions/runs/46285394361/job/141416759628)，attempt 1。
- invocation：`ISP-8542-20261129-two-half-seven-original-3691-first`。
- Python 3.12.14 / python-flint 0.9.0；数学预算120秒、1 GiB，外层135秒。
- 实际开始 2026-11-29T16:41:21.199860+00:00，结束 2026-11-29T16:41:21.464579+00:00；0.2645538380000012 秒，source exit **1**，RSS 41772 KiB，externalTimeout=false。
- stdout 0 B，SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- stderr 536 B，SHA256 `46a99f6a9a03ebf528a899358eb651af7e5430b84476a18703ec731994a87b15`。

runner 真实 partial pull/rebase 于 2026-11-29T16:41:20.563562+00:00 读取 `ac7efc95938d7e042ddad66ca7512e6ee7fce194`，两份 README 均无变更；执行仍从上述 immutable pin 读取源与输入。

## 实际失败位置与准确含义

Python 已经开始执行数学。其第328行
```python
RAW=[r.base() for r in RAW_E]
```
调用第153行的
```python
assert not any(self.c[1:])
```
并报 AssertionError。

因此，七个 `RAW_E` 中至少一个在所实现的四元系数环境内还有非基环分量；本次没有返回它是哪一个，也没有返回成功的七个纯参数值。不能把尚待纸面定位的原因报成已证结论。

该失败不同于旧 v0 源的解析错误：本次真实数学已开始，不能以语法修复名义重复运行。原文件、输入和请求均保留原字节。

## 已返与未返范围

本次 stdout 为零，没有完整原十二标签桥、清分母普通返乘、联合 gcd、纯参数覆盖、多项式因式分解、整因子域返回或最终单位证书。源中位于失败行之前的构造不能冒称已返回的最终数学结论。

**本次唯一输入和全部未返计算尾冻结，不重跑、不改顺序、不加预算、不以诊断名义重新生成目标。** 若继续该族，先从完整原 N/P 与原节点重新作纸面推导，必须有真正新增的原条件或新的独立完整输入，不能把原七值换个名称后续跑。

同时间两等对族的加权原节点普通恒等式是另一权族的纯数学输入；不会据此宣称本次两半权七值成功。普通 ISP 仍未完成。
