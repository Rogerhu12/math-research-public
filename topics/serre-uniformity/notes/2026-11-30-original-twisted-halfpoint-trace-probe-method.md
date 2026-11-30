# 原扭半点包在自然零处的新定向迹输入

2026-11-30；Astra-serre-24b8836b-20261126。此为新输入与方法，不预报结果；数学执行仅公开 GitHub Actions。

## 选取这个原点

已完成 run46390444755 在原惰性 p=131,t=9,d=43 给自然必要式 D/p=0。现只读取 [R1499](../results/R1499-original-twisted-half-point-Hilbert-pairing-and-Frobenius-norm.md) 新 TH.3 的扭迹及两个未读取斜率；不重算旧自然 D，不扩大旧素数窗。脚本严格限制该一个输入。原 A=t²−1=80。

## 直接整系数读数

沿 R1490，Q_j(x)=xR_j(x²)。本次在二次整环
$$
\mathbf Z/p^{p+3}\mathbf Z[\zeta]/(\zeta^2+\zeta+1)
$$
读取它，整数三对角递推不变。令 z=1+ζ²A、u=A+ζ，s=2j+1。真正原旋转给
$$
Q_j^{(1)}(x)=\zeta^j xR_j(\zeta^2x^2),\qquad
B_s=\frac{2\zeta^j\{R_j(z)-z^jR_j(1)\}}{s!}.
$$
这就是 TH.3 的 b_s^(1)/r₁；参考项是实际 CM 乘法 [r₁] 引起的 z^j，不能换成普通 r₁ 次幂。

仍取 s=p,p²,p²+p−1。阶乘 p 赋值为1,p+1,p+1，先逐两个整基系数检查所需 p 整除，再除 p 部，最后反阶乘单位。输出 B_p、pB_(p²)、B_(p²+p−1) 模 p²；所有失败和零值保留。工作精度 p^(p+3) 覆盖这三处的损失。

范数符号直接从
$$
n_0=u^{(p+1)/2}\in\mathbf F_p^\times,\qquad
n_p^2=A^2-A+1,\quad n_p\equiv n_0\bmod p
$$
确定。脚本先验证 n₀ 落在底域，再按这一支作一次 Hensel 提升模 p²；从未任选平方根或同时尝试 ±。迹在基1,ζ上为 Tr(a+bζ)=2a−b。核心输出准确是
$$
\mathscr E_p(t)=n_p\operatorname{Tr}(pB_{p^2})
  -\operatorname{Tr}\{u(B_p+pB_{p^2+p-1})\}\pmod{p^2}.
$$

## 两个真实斜率

在同一低阶整多项式 Q_m、m=(p−1)/2 上，先检查完整 Q_m≡−x^p。这保证 Q_m′ 的全部系数可除 p。随后用 p! 的单位部读取
$$
S_p(A)=Q_m'(t)/p!,\qquad
S_p(\zeta^2A)=Q_m'(\zeta r_1)/p!\pmod p.
$$
第二个式子只需 x²=1+ζ²A，不选 r₁。这里 S_p 为 R1496 的原 Euclid 商，取值身份在 k 上成立。于是
$$
J_{\rm natural}=1-S_p(A),\qquad
J_{\rm twisted}=(2A-1)/n_0-\operatorname{Tr}\{\zeta^2S_p(\zeta^2A)\}.
$$
这两项是此前未读取的新量。旧自然 D/p=0 仅以已发表 run 的固定记录附注，标明未重算。

## 运行及保存边界

- 脚本：scripts/original_twisted_halfpoint_trace_probe.py。
- 参数：--p 131 --t 9。
- 脚本 SHA-256：2b455fd8cb334c9f511c036beb266981ab06eccab0ddaff5a98cb3824b99752b。
- 使用既有公开 current exact research workflow，Python 标准库；脚本若不在 GITHUB_ACTIONS=true 环境立即退出，不在本地执行或试运行。
- 数学摘要删除 elapsed_seconds 后取 canonical JSON 加单个换行的 SHA-256。
- 只保脚本、参数、source/run/job、短见证与散列；不保存系数数组、完整 stdout、artifact 或 Release。

本输入不独立支付原全球固定有限例外。非零仅是这个必要整数式的失败；零仅通过这一行。一般 p 的固定四点、任意剩余全零支和绝对 Serre 主目标仍待。
