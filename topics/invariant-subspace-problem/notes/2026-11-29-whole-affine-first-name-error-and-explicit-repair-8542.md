# 完整仿射九源第1次调用的大小写错误及明确修复续行

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

3793 的数学调用实际开始后，在第477行发生 Python NameError：上一行赋值为 EDraw，条件判断写成 EDRaw。二者大小写不同。**这不是只发生在解析阶段的错误，不能把已经开始的调用记为0次。**

## 真实回执

- 固定提交：8a06d4e86b98aa22ce7c1f966e8a7814e743863a。
- run：46296069823；job：141450226552；Actions attempt：1；本输入数学调用：第1次。
- 开始：2026-11-29T18:35:21.640511+00:00。
- 结束：2026-11-29T18:35:21.755282+00:00。
- 时间：0.11458374599999743 秒；退出码1；峰值RSS19428 KiB。
- stdout为0 B，SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。
- stderr为327 B，SHA256 bd393e99569f85b31d9b3db9d2d121a2becc5aad6bb17235d1c4c8519270f884。
- driver原execution.json为1118 B，SHA256 baca74964a0d401fbbe63f28249642fbc02db1f2b4fa7a3b7dc91625946ffc70。
- 内层120秒、1GiB，外层135秒；没有资源超界。

准确异常为：

~~~text
if EDRaw != Rat(0):
   ^^^^^
NameError: name 'EDRaw' is not defined. Did you mean: 'EDraw'?
~~~

源码原blob 2c0dbad0f6b87fd6fc31efe74af8b6bea25879d4，21999 B，
SHA256 faf33b894e7d5783e7281133e506734956002e596a03221dae89cc3db655bbd5。
输入原blob d515ec1b3faeeff1db7488cbeba1529707e916f5，9073 B，
SHA256 c1da9251d0d8e6da95495a756d0542a40fd57eafb827f8025716d0fe700bdab8。
原字节和回执保留，不覆盖或抹去失败。

## 实际没有取得的结论

首个完整九源检查点没有返回。不能声称已经完成全部五节点、Theta实际mean回乘、联合gcd、旧单位目标、最后八原ordinary返回或整个仿射排空。workflow success只表示driver收集了回执，数学子进程实际失败。

此前3790的纯mean二次恢复和真实D边积付款保持其纯证明身份；非仿射列的二次系数尚未因本次失败而成为全局单位。

## 修正先前过严的自设流程

预注册输入写了“一次后不重跑”的自设限制。对此处确定的一字节实现错误，直接永远冻结目标会妨碍用户已授权的工作；这也不符合根README第12条“不为防错设流程”的原则。root据此修正这个流程选择：**只把条件中的 EDRaw 改成 EDraw，其余源码字节不变，登记后继续完成原计算。**

下一调用将明确记作数学第2次、修错续行，不称首次，不称本次是parse-only，也不改数学目标、完整来源、算法或预算。不会把旧失败回执转换为成功。其它既有数学失败、资源尾和已登记冻结对象不因这项实现修复而重新打开。

## 本次真实 pull

runner于2026-11-29T18:35:20.528859+00:00实际部分clone并pull --rebase，
读到eee9f04f750485fc0885c361355afbdba79d84e5。
根README blob 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
课题README blob 5fbd905291dd044c88d35bd9c07ac0e586ff795a均未变。
