# WXX / Fan–Wan 的中央混合权互反律与原 Rubin 商：全局适用性审计

日期：2026-12-03。范围：文献身份、已登记证明接口和真实剩余命题；不是新的算术结论。本文没有使用 WXX 的秩一主定理推出本题的秩二结论。

## 1. FW26 的准确身份与可信度

Wan–Xiang–Xu，arXiv:2611.29641v1，Appendix A.5.3 的引用 [12] 是 Yangyu Fan–Xin Wan，*p-adic Waldspurger Formula for Non-split Primes and Converse of Gross–Zagier and Kolyvagin Theorem*，arXiv:2304.09806v2，2026-03-29（68页）。已直接读 arXiv 版本记录、FW §5.4 的 Proposition 5.9 / Remark 5.10 及其证明、WXX A.5.3–A.5.4。

- FW 当前 arXiv 记录未给 journal reference；WXX 的参考书目也只给 2026 与 arXiv 链接。本轮未取得发表或接受的一手确认。检索无结果本身不是未发表的证明，也不据此判断其正确性。
- 因而不能把它未经说明地登记成已发表定理。若确实必须采用其新论证，仍须遵守本题对外部未公认论证的完整证明要求。
- 对本题所需的混合权互反律，已有可直接引用的母题完整接口，不必把 FW 新稿作为独立黑箱。

原文：
https://arxiv.org/abs/2304.09806
https://arxiv.org/html/2304.09806v2#S5.SS4
https://arxiv.org/html/2611.29641v1#A1.SS5

## 2. A.157–159 实际说了什么

WXX 的 A.6 是逐个 Hecke 角色的显式互反律。对无穷型 (-r1,r2)、r1≥1、r2≥0 的 Ψ，原 full elliptic-unit twist 的局部 dual exponential 经规定的复 period map，等于去 p 与模数 Euler 因子的 L(overline Ψ,r1−r2)，乘同一 Betti 标签。

取 r1=k、r2=k−1。A.157 选定实际 tensor 基
γ_(E,k)=γ_E^(⊗(2k−1))⊗e_(k−1)^B，
b_(E,k)=ω_E^(⊗(2k−1))⊗b_(k−1)^Tate；
A.158 精确给 period 因子 (a_E d_K)^(2k−1)/(2πi)^(k−1)。
A.159 因此为
exp*_Ψk(loc_p z_(Ψk,f)(γ_(E,k)))
= L_(pf)(ψ_E φ_k,1) (2πi)^(k−1)/(a_E d_K)^(2k−1) · b_(E,k)。

这只是原类与原值的身份，不断言中央导数非零，也不提供任意变动权 period 的单位有界性。在当前 m=(p+1)p^ν 的中央角色中，应准确代 k=m+1；不能把 WXX 主文另一个 analytic family 的分支要求混入或删除。其 Theorem 4.1 的 N|k、2(p²−1)|N 是那个几何插值家族的假设，不是 Appendix A 逐角色互反律的前提。

FW Prop5.9 / Rem5.10 的证明直接说明：纯型由 Kato 15.9；混合型沿 cyclotomic twist，用 Kato (15.16.1) 识别同一椭圆单位类与 CM 模形式的 zeta 元，再用 Kato Theorem 12.5。这里可追到已发表来源；FW 的一般局部 ± 理论、Waldspurger 和秩一反向定理均不需要引入。

## 3. 母题已支付的同一接口

直接全文读：

1. results/R50-inert-central-integral-comparison.md，blob 8e4de47d448c64b54f03f09e43767b84d01f3a2c。
2. results/R54-inert-analytic-half-factor-and-central-slope.md，blob faa9a14a4c39cab4abee64f35796749c63d598ae。
3. notes/2026-11-27-mixed-weight-period-audit-and-height-difference-scope.md，blob 748bdc6f5d24f9a0f5e9914f227d3f09abe04a82。

三者在公开仓库 topics/rank2-sha-infinitely-many-p 下。R50 的原曲线为 y²=x³−17x，参考为 E1。11-27 audit 另审 j=0 的实际接口；不能把那些有限导子账单直接冒称本题账单。

R50 使用的 A_p 是局部的原 Rubin 系数：
loc ξ_target = A_p(T) ξ_reference，
两边位于同一个完整 signed 整 rank-one 模，且 rank-zero 参考 ξ_reference 是原始整基。它不是任取的全局 H¹ 生成元之商。其 BKO 正根号、平凡角色控制给整个通常 Selmer 余秩
s_p ≤ ord_0 A_p；
不是仅 Mordell–Weil 秩，不要求 rank≤1，也没有在此符号处附加 +1。

R50/R54 已逐权给出准确相对赋值；两个 m!、两个 (1+1/p) 及真正 tensor 基比较同时处理。R54 在实际解析半因子 J_p 上证明
v_p A_p(x_( (p+1)k ))=2 v_p J_p(k)，
从 k=p^ν 得 ord A_p=2 ord J_p，因而 J'_p(0)≠0 蕴含通常 Sha[p∞] 有限。它并没有证明 J'_p(0) 对无穷 p 非零。

11-27 audit 已给 Kato 两张定义性 period 图与 (15.16.1) 的具体复合消去。作者在 Kato p.263 对高权 motivic 比较的保留，并不自动否定这个已证明的复合；同时也不能把两张不同图直接当同一图。当前所需的引用链可用该既有完整证明，避免依赖未核的新 period 身份。

## 4. 搬到本题需要保留的准确账单

本轮与 pair_mechanism 对象确认：拟取 A_(d,p)=loc ξ_d/ξ_b，(d,b)=(137,1),(219,3)，为同地同 + 线的原 Rubin 整元；E3 的秩零非零中央值在本会话 R4 已登记。有限导子、tame 及通常局部条件的逐项适用由该代理专门核对。

在此定义下，若适用完成，BKO 实际应给 s_d=2+δ_d≤ord A_(d,p)。即使只采用较弱 1+δ_d≤ord A，也应明确另一个 cofactor 是否已除去一项固定零，不能混同定义。

必须保留：
- 两条光滑整模型 / Tate 格的真实局部同构和 signed 格的保持；
- m 被 p+1 整除时 tame 及有限 CM 扭转确实处在同一支；
- full ray-class 原源、primitive 导子及所有因扩大参考模数而新增的 Euler 因子；
- 原参考是单位基所需的固定有限例外集合，而非只证明参考某一点不为零；
- 每个 m 的完整非单位公共因子准确相消；不能改称各自 period 为单位；
- 固定 p 下 x_m 的 v_p(x_m)=v_p(m)+1，A 是真实非零有界幂级数；
- R27 给出的原 Cauchy 平均和全平方 identity 的归一化、方向、参考值不变。

只要以上身份准确，相对估价沿 m=(p+1)p^ν 比较只需要每项所保留单位的赋值为零，不必额外假设这些单位随 m 解析。

## 5. 真正的新剩余命题

若本题上述适用完成，R27 的原 I_(theta,d,p)≠0 能给原中央根的斜率 1，平方后原 A 的阶数为 2，故通常 Sha[p∞] 有限。这是有用的目标缩短：不再需要原 I 的模 p 首位是单位。

仍须证明：
对任意 X，存在 p>X，使 I_(theta,137,p)、I_(theta,219,p) 至少一个非零。

BKO 的非零整函数或 Greenberg 的余有限高权复 L 值非零只保证整个函数非零；它们不保证这个指定中央一阶 Cauchy 功能非零。#14 R28 已给另一个 CM 诱导域中固定非挠单位的 Katz 值非零，但其正文已准确记录有限特征抵消与 CM 类型不合，因此尚不能代替原 I。#16 R16 的四个混合高度线性独立亦未给这两个原 Cauchy 功能的显式身份。没有使用这些输入宣布无限 p 已解决。
