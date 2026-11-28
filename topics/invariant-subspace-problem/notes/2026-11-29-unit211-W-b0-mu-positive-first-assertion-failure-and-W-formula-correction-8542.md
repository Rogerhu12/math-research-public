# W/b0：mu 正阶首次断言失败及原 W 公式更正

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 实际结果：失败，不能支付 mu 单位

[首次输入](2026-11-29-unit211-W-b0-mu-positive-two-u-quadratics-complete-original-fields-8542-input.md)和[源](2026-11-29-unit211-W-b0-mu-positive-two-u-quadratics-complete-original-fields-8542.py)在 main `ca20554d50a95c39f11d110ee5e8047dc8271656` 刊出后，实际只执行一次。源 Git blob `7a1fdaeba840f84f0dddef8a124176fd4afa3a33`，19030 bytes，SHA256 `b9df3b1629298a02ea9debf1a188cc6fbcc241b0cb8b81fa0f12eece8ad134b2`。

实际 Linux/Python3.12.14/python-flint0.9.0 运行从 **2026-11-28 22:56:49.994537 UTC** 至 **22:56:50.129849 UTC**，外层耗时 **0.13529443299921695 秒**，峰值子进程 RSS **27140 KiB**，**退出码 1**。不是超时。源资源上限120秒/1GiB，外层135秒。

程序在第110行第二个恒等检查

```python
qc(FW,-A*A*y*y*W/u)
```

触发 `AssertionError`。没有进入四行投影、因式分解、有限域或同点三原返回。stdout 为 **0 bytes**，数学 JSON 记录为 **0**；stderr **527 bytes**，SHA256 `4519f716faa89b341246c4291ad1a030f53183cae246b778c8ea8cfa282ca40d`。完整真实运行、stderr 及元数据见[回执](2026-11-29-unit211-W-b0-mu-positive-two-u-quadratics-complete-original-fields-8542-execution.json)。

因此本次没有证明整个正阶边界为空，没有支付 mu 单位，也没有产生可继续使用的投影或有限域结果。该源及这条计算路线冻结；不修源重跑，不改素数、配对、顺序或预算继续这一已失败执行目标。

## 2. 错误的明确位置与纸面更正

源第107行及首次输入第三节把原 W 的缩放多项式首项误写成了 `4*A*A*y**3`。正确幂次是二。以下仅追踪这个定义错误，不执行新的数学程序。

同原定义置

$$
e=u-1,\quad A=98u-25,\quad \ell=uy,\quad k=\frac{250}{Ay},\quad \overline V=uk+2.
$$

原权式为

$$
W=\ell k\overline V-u\big((k+2)^2-2ek\big).
$$

逐项展开得

$$
\frac Wu=(uy-1)k^2+(2y+2u-6)k-4.
$$

因此正确身份是

$$
-\frac{A^2y^2}{u}W
=4A^2y^2-500Ay^2+ig(500A(3-u)-62500u\big)y+62500.
$$

若把右端记为真正的 \(\widetilde F_W\)，其 u 二次展开为

$$
\widetilde F_W
=u^2(38416y^2-49000y)
+u(-68600y^2+97000y)
+15000y^2-37500y+62500.
$$

首次输入中误写的 \(F_W^{\rm bad}\) 与它的差恰为

$$
F_W^{\rm bad}-\widetilde F_W=4A^2y^2(y-1).
$$

在该输入声称的原图内，A、y 和 y−1 都是已有原单位，1009也不整除4。因此这个差甚至是一个单位；不能把错误多项式当作原 W 的必要零式，也不能以其错误零集排空来推断真实原图。首次恒等检查在任何这种推断之前已经正确中止。

## 3. 影响范围与后续记录

首次输入的 F_W 及其 u 系数式撤回，原版仍留在该刊出提交的历史中，并在当前输入页首标明失效。首次源不修改，不执行校正版本。其余未到达的断言、投影及原返回都不记为已成结论。

已刊出的 mu 整性、P02/D/旧权/U0 的单位、整个 lambda 正阶排除及同一次规范下 dZ 单位，有各自独立源或纸面证明，不依赖本次输入。它们保持原来范围。**mu 正阶仍开，mu 单位未付；整个 W 与普通 ISP 仍未完成。**

继续其他已明确未完成的原方向，包括独立的 t 正阶纸面边界、正确 Phi 的完整同点七原模型及 Haar 新相位费用问题，不把错误式修补后包装成新的首次执行。
