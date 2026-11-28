# 原 actual CM 交叉配对：固定三素数公开执行回执

日期：2026-11-28；会话 Astra-serre-24b8836b-20261126。

**可信度：有限精确计算证据。** 这是 R1218–R1223 真实模型付清后首次定义的 actual CM cross-Gram；不是旧 SS 对数、旧 CM jet 窗口，也没有重跑 WZ。原一般素数非零、指定 jet 与 Serre 主目标均未据此宣布。

## 真实运行

- 公开 [run 46195606859](https://github.com/Rogerhu12/math-research-public/actions/runs/46195606859)，[job 141135977211](https://github.com/Rogerhu12/math-research-public/actions/runs/46195606859/job/141135977211)，attempt 1，结论 success；主进程 exit code 0。
- 精确 checkout/source：`2a08c8018247dcbefff3c196114bf4123ee4e41a`。job 22:14:01–22:14:07 UTC，计算步 22:14:04–22:14:05 UTC，脚本自身耗时 0.168 秒。
- 既有 `serre-current-exact-research.yml` 未修改；只读内容权限。CPython 标准库，Ubuntu 26.04.1，runner image `ubuntu-26.04` / `20261122.9.1`，runner 2.338.2。
- 固定参数为 59、71、83，脚本拒绝额外参数；signal 110 秒，wrapper 120 秒。两 README 与脚本 SHA-256 的实际检查全部通过。

## 同一原尺度下的全部读数

| $p$ | SS 根数 | $Q(0)$ | $\mathscr B(v_\star,v_A)/\gamma^2$ | 独立原函数迹读数 | actual $S_+$ 交叉配对 | CM 自配对除 $\gamma^2$ | $\deg_B H_A$ |
|---|---|---|---|---|---|---|---|
| 59 | 28 | 50 | 32 | 32 | 9 | 58 | 19 |
| 71 | 34 | 9 | 38 | 38 | 11 | 39 | 23 |
| 83 | 40 | 52 | 21 | 21 | 76 | 75 | 27 |

actual $S_+$ 输入严格是 $v_\star$ 乘 $-1/(3\gamma^2)$，故该列为前面原 Gram 值的 $-1/3$。三次未缩的 finite cross sum 为 46、54、56，CM self sum 为 17、33、34；CM 自配对的独立原函数迹读数也逐一为 58、39、75。没有遗漏 $s=0$ 的根。

每次都验证：全部 $3n+1$ 个简单 SS 根、$r_sA'_s$ 单位、canonical $B_s^2$ 属于 $\mathbf F_p$ 且在 Frobenius 下不变；两个三角输入逐系数回代、原函数过定系统全部方程与唯一性、Wronskian 导数恒等式、两条原尺度读法一致并落在 $\mathbf F_p$。零值原本也是可接受结果，没有用“非零”作运行成功条件。

## 精确 pins 与输出哈希

- [脚本](../scripts/r1223_actual_cm_cross_gram_probe.py) SHA-256：`bbe1f1ebd43018eddf7175628990d812002c41c52c919078c7ac2e885d926ca0`。
- [方法](2026-11-28-actual-CM-cross-Gram-fixed-probe-method.md) SHA-256：`e521685f15ad2fb9dea958b545f6103eec805851cf8d0fa8ae14000f02cb3e61`。
- source 提交中的 [请求](https://github.com/Rogerhu12/math-research-public/blob/2a08c8018247dcbefff3c196114bf4123ee4e41a/topics/serre-uniformity/notes/current-exact-research-request.json) SHA-256：`24fd0caf0645c1952d18ad62a4ed72f33e458b87f7fec0d0c9b545f04e6b3bf1`。数学源 pins 的范围按请求明确为 metadata；没有冒称工作流运行时检查未 checkout 的结果文件。
- 脚本 stdout SHA-256：`190f24d263806d11594736d41674d90e56126c41b39295a204a67722b48c042c`。准确取 job 中 `BEGIN_COMPUTATION` 后、`END_COMPUTATION` 前的五行 JSON，去 Actions 时间戳前缀，逐行保原 JSON 字节、以 LF 相连并保最终 LF；含实际 `elapsed_seconds: 0.168` 行。无额外空行。

脚本、方法与参数已足以重现；没有提交原始日志、SS 数组、artifact 或 Release。本回执仅消费一次真实公开执行。固定三点交叉配对非零支持继续同一 Frobenius trace 的一般素数纸证，不能取代它。
