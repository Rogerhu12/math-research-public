# Waldschmidt 椭圆六指数及新 Lean 周期定理：原对象适用性

核对日期：2026-12-03。只审定理对象和可用接口，不把外部新稿的摘要当作已证输入。

## 已发表的 Variations on the Six Exponentials Theorem

已读作者原 PDF 的 §§4–5（书页 350–353）：[作者版本](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/Hyderabad.pdf)，出版 DOI [10.1007/978-93-86279-23-1_23](https://doi.org/10.1007/978-93-86279-23-1_23)。

原文在复数上。Theorem 4.2 对普通对数与椭圆对数的七个有理线性无关列给出至少一个二阶 minor 超越；首列为两个指定周期时五列已够。Theorem 4.3 对两条椭圆曲线的九列给相应结论，周期首列时七列已够，另有非同源或同曲线 CM 线性独立前提。Conjecture 4.1 的椭圆对数代数独立仍明确标为猜想。

Theorem 5.1 确实允许 G=Ga^d0×Gm^d1×G2 中 G2 为任意交换代数群，并非仅分裂乘积。可是其指数映射、Lie 空间、周期核和 κ 都在复数上；原文应用分别取 Ga×Gm×E 与 Ga×E×E*。本文不提供 p-adic 非分裂半阿贝尔高度的 2×3 乘积定理，也不把本题的混合高度辨认为这些复对数。复周期秩产生的减项不能无证明搬到形式 p-adic 对数盘。

## Hexagon 最新版及实际 Lean 声明

进一步核对 [2611.00170v4](https://hexagonmath.org/2611.00170v4) 的正文 §§1–2、9、14，以及实际公开源码。当前默认分支 master，所读 tree 为 e116a28c34810a802868965d00d2ae986fa627e7。

源码 [LSG/W88/Statement.lean](https://github.com/telaviv/waldschmidt-subgroup-theorem/blob/e116a28c34810a802868965d00d2ae986fa627e7/LSG/W88/Statement.lean)，blob bbd7683a3b8b1fe1f0271cee3d952a1f47179041，明确将 Tan 定义为若干 ℂ 的乘积，Lam 用 Complex.exp，Theorem41Abelian 量化 ℂ-子空间。主声明增加条件 2N≥d1+2d0+κ。

正文及 README 的 vector-extension 扩张是真实的增量：覆盖部分 E 的 universal vector extension 及其 push-out，纤维为 Ga，且有纤维维数、超平面交及 LiftAlg/PerTanRat 等前提。这些声明仍在 ℂ 上，不是一般 p-adic Gm-extension 的高度定理。这里已核实主声明的类型与范围；没有为一个对象不匹配的用途声称完成整个项目的独立 Lean 构建或公理审计。作者所报标准公理检查与我们独立检查应分开表述。

同时读 [2611.00171v4](https://hexagonmath.org/2611.00171v4) 和 [2611.00256v1](https://hexagonmath.org/2611.00256v1) 的原摘要，并核后一稿正文开头的底域、周期及主结果定义：它们处理复 CM/Beta 周期、复指数及相应周期比的代数独立/线性独立，不给原 p-adic height 或原 Cauchy Iθ 的比较公式。此前已经完成的 telaviv/p-adic-log-products 主定理及 import 审计仍是另一项输入；它的 Ga×Gm 对象范围没有被这些复数扩张改变。

## 对课题当前缺口的影响

本轮未取得原 R23 六个 cyclotomic normal 系数中至少一个在无穷多个 p 非零，也未取得原 Cauchy Iθ137 与 Iθ219 在无穷多个 p 不同时为零。若以后构造出精确半阿贝尔对数矩阵，应按实际底域、群扩张和列独立性重新核可用定理；现在不能把复杂周期结果或一般 AST 线性独立当成该矩阵 determinant 的非零。

