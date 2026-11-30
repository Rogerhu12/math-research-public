# 原 primitive 与同点 Legendre 的公共根：有限精确计算及失败方向

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126。

**状态：公开 Actions 的有限精确计算证据。** 此检查只否定不使用四个固定点及原完幂条件的“一般超奇异标记必互素”路线。它没有给出 Serre 反例，没有排除原固定点，也不声称已检查全部请求上界。

## 1. 原对象和运行

[方法及来源](2026-11-30-original-primitive-Legendre-common-root-probe-method.md) 已从 [R1363](../results/R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) 对齐同一个标记 $x=t^2=1+A^{-3}$。对于 $p=6n+5\equiv11\bmod12$，
$$
G(x)=\sum_{j=0}^{n}\frac{(-1)^{n-j}\binom nj}{2j+1}x^j,\qquad
L(x)=P_n(t)/t,\qquad F_n(t)=\frac C3G(t^2).
$$
脚本先作首一多项式 gcd；对每个有理共同根再直接核原二项和 $F_n$，恢复唯一 $A$，并用 Euler 判据检查 $A^3+1$ 是否为非零平方。所有计算均在本公开仓库 Actions 中以整数及有限域精确算术完成，未在本地执行数学程序。

- 脚本：[original_primitive_legendre_gcd_probe.py](../scripts/original_primitive_legendre_gcd_probe.py)。
- 参数：--bound 2000 --stop-after 1；遇首个给出 $\mathbf F_p$ 点的共同标记即停止。
- 源提交：5e25b5445c88ee2646eaaf4f6416b9fe869e32db。
- 脚本 SHA-256：37794556f3563c2a086af3cb1c7acb37b0007eb76aaf39c93e771eac4930533e。
- [Actions run 46371323045](https://github.com/Rogerhu12/math-research-public/actions/runs/46371323045)，job 141688574632，工作流 Serre current exact research，结论 success，数学进程 exit code 0。实际运行 2026-11-30 07:07 UTC。

该次从 $p=47$ 开始共检查 **32 个**指定同余类素数，最后是 $743$；达到首个所需见证后提前停止，**未运行 $743<p\le2000$**。它不重跑旧 R929 的移位 Legendre、R1154 的加权高幂，或固定 CM / Cartier 窗口。

## 2. 两个必要的小见证

以下首一 gcd 的系数按常数项在前；仅列用于说明失败方向的小见证，不保存可重算数组。

| $p$ | $n$ | $\gcd(G,L)$ | $x=t^2$ | 恢复的 $A\bmod p$ | $A^3+1\bmod p$ | 是否给非零 $\mathbf F_p$ 纵坐标 |
|---|---:|---|---:|---:|---:|---|
| 659 | 109 | $x+84$ | 575 | 198 | 32 | 否 |
| 743 | 123 | $x+283$ | 460 | 118 | 260 | 是 |

两处 $x\ne0,1$，直接代原 $F_n$ 的断言均通过。第一处的有理平方标记尚不给 $\mathbf F_p$ 的 Mordell 点，故程序没有在这里停。第二处的 $260$ 为非零平方，确有 $P=(118,Y)\in E_0(\mathbf F_{743})$、$Y^2=260$，使同一原 $F_n$ 与 $P_n$ 条件同时成立。这里 $t$ 允许在 $\mathbf F_{p^2}$，仅要求 $t^2$ 及原 $P$ 属于所需底域。

两处恢复的 $A$ 都不等于四个指定整数 $8,80,440,53360$ 的模 $p$ 值。有限域上的共同标记也不蕴含 $B_p(G_d)=Z^p$，更不构造原特征零完幂。

## 3. 可复现输出与后续实际入口

脚本完整行数组的规范 JSON SHA-256 为

5c0bdadd7ef0fea5a1e3404225d983fc539c93b6b231dcdbc35934b034d9bbc1。

最终报告规范 JSON（脚本行 PRIMITIVE_LEGENDRE_GCD）的 SHA-256 为

e61ea20a71ad1919e2bd374a11ddae43c48fb5d8cae87e8c4de331e382c9a35a。

二者由同一次 Actions 直接打印；后者不是含运行时间戳的整份 runner 日志哈希。原始数组、日志包和可重算证书不提交、不上传 Release。

这关闭的是更强的、已经不成立的一般互素入口。下一步保留原四个 $A$、同一 CM 曲线的 Hasse 条件、R1363 的完整 PL.2，以及 R1474 的真实三原像与调节子；不能从本次共同根删除 $\tau_P=0$、$V=0$ 或原高 $B$ 导数同时零的分支。O0–O6 和 README 的绝对统一目标仍 OPEN。
