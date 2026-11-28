# 原 Hahn 双和 WZ 首次有界运行回执：前两阶完成，第三阶预算截止

本记录只读取已经结束的公开运行，不重新执行或扩大原请求。

## 原运行与源

- 运行：[46182457620](https://github.com/Rogerhu12/math-research-public/actions/runs/46182457620)，attempt 1。
- Job：[141094852232](https://github.com/Rogerhu12/math-research-public/actions/runs/46182457620/job/141094852232)，名称 `original_hahn_companion_double_certificate`。
- 实际 checkout：`12fab4ff9d9feb669b0d0ff5ab4042ea966be8ab`。
- 请求：`serre-original-hahn-companion-double-wz-v1`。
- 论文输入：R1194 的 HC.21、HA.8、HA.22，源提交 `f4ea26f17ac3c96baecc29e1ebb1d172731a9e03`。
- 数学任务是对 literal-\(N\) 的同一 \(W_N\) 寻找 \(\mathbf Q(N)\) 上的完整双变量证书；没有素数扫描、零点拟合或旧窗口重跑。

实际源回执核准的 SHA256：

| 输入 | SHA256 |
|---|---|
| `original_hahn_companion_double_wz.py` | `96578c5f0d91743935d2a1110cfd343fc82b5eb3d6871dfd943e0ac3296aa8e1` |
| 方法说明 | `8a657fb629f0df1030f50a4c204408f0108d827c23aff8e5a16e1bf536144cab` |
| 请求 JSON | `22c3fa7c9ff57df135b7f51d237493f0e4926154765d3ea20546878fb73b8c8d` |
| 根 README | `539f1ea02feb8a63c5aa734ed560ab6ecbf3ff7f570212e46788413bb072f444` |
| 主题 README | `6ce1403bd2d2587bb9cca70bd0095a1264b1167fe2c4b62f0652ae671e6277a5` |

使用 pinned 官方 SageMath 10.6 镜像
`sha256:60dfb09e8d1399e127a0d7b62b45eef1044574bae397df51bb6ba38df5498879`。
容器读取 `/work` 的只读挂载，限制 4 CPU、14 GB；
数学软预算 3510 秒，保留 90 秒；外层 `timeout` 为 3570 秒、再保留 30 秒终止。
所有读取和数学执行均在该公开 Actions 上完成。

## 实际完成范围

日志中的 `elapsed_seconds` 是该脚本报告的累计秒数。

| 阶数 \(\tau\) | 清分母总次数 | \(\deg P_s,\deg P_t\) | 矩阵行 × 列 | 实际状态 |
|---|---:|---:|---:|---|
| 1 | 9 | 4, 6 | 55 × 45 | 22.858481326 秒时完成；核维数 3；`nonzero_last_shift=false` |
| 2 | 12 | 7, 9 | 91 × 94 | 465.920525744 秒时完成；核维数 15；`nonzero_last_shift=false` |
| 3 | 15 | 10, 12 | 136 × 161 | 466.903535606 秒时矩阵已构造；求核尚未完成即触及软预算 |
| 4 | — | — | — | 未开始 |

前两阶的结论只针对该请求中明确给定的双有理证书分母和多项式次数范围：
它们没有返回最高移位系数非零的有效递推。
特别不能把非零的证书核维数本身称为已找到递推；
也不能由这个有限证书范围声明原序列不存在更一般的相应阶数递推。

第三阶的调用停在
`basis = mat.right_kernel().basis()`。
日志的栈显示它正进行 \(\mathbf Q(N)\) 分式系数矩阵的行消元，
最后进入 FLINT 有理多项式除法；没有返回第三阶核、秩或证书。

## 终止与准确解释

2026-11-28 20:40:24 UTC，脚本打印完整终止行：

\[
\texttt{elapsed\_seconds}=3510.1804614589996,\quad
\texttt{exception}=\texttt{AlarmInterrupt},\quad
\texttt{status}=\texttt{failed},\quad
\texttt{mathematical\_nonvanishing\_proved}=\texttt{false}.
\]

20:40:25 UTC，该步骤以 exit code 1 结束。
工作流 setup、checkout、镜像拉取和 cleanup 都成功；失败发生于预设的数学软预算。
本次没有生成可消费的完整 recurrence/certificate，也没有执行成功证书后的有限和审计。

所以第三阶是**未决**，第四阶是**未尝试**，而不是“无核”或数学反例。
本次运行不支付 \(e,K_4\) 非同时零，也不支付任何新的序列非零结论。
后继若利用 R1194 新付的 Ore 右因子、二重前导因子或实际 \(J_K=\mathcal H W_K\)
改变问题结构，应另写明确请求和预算；本记录没有触发重跑。

本回执由已经结束的 GitHub job 完整日志读取整理。没有在本地运行、编译数学，
没有修改原脚本、方法或请求，没有复制大型日志数据。
