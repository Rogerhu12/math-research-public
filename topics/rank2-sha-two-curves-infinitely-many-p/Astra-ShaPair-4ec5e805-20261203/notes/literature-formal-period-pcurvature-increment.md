# 最新形式化与周期检索的实际范围

核对：2026-12-03。这里记录本轮新增命中的原文范围；没有将检索命中或形式化项目标题当成原目标的非消失输入。

## 1. Period lines and elliptic logarithms，Hexagon 2611.01239v2

已读原文 §§1–2 的定理和对象定义：[原 PDF](https://hexagonmath.org/pdf/2611.01239v2)，2026-11-28 版本。Theorems 1.1、1.2、1.4 的对数、指数与 CM 周期比均在复数域。Theorem 2.1 所用空间是 Lie(G)(ℂ)，周期项是复指数映射的核。文中明确说应用群、提升和情形检查尚未形式化；引用的 Lean 主定理来自此前已核过的 waldschmidt-subgroup-theorem，而不是新的 p-adic 定理。

因此，此文的“two elliptic rows”不能直接解释为两原曲线的 p-adic mixed-height rows；它没有给 R31 的 Xi_p 与固定单位之间的比较，也没有给原 Cauchy Iθ 或 original signed quadratic determinant 的非零。此前 literature-waldschmidt-elliptic-and-lean-period-scope.md 对 2611.00170v4 主声明的实际 ℂ 类型核查继续有效。

## 2. Grothendieck Montpellier，Hexagon 2611.00125v3

已读取该 466 页原 PDF 中 §50 的相关陈述、形式化范围说明和末部 Conjecture 7：[原 PDF](https://hexagonmath.org/pdf/2611.00125v3)，书页 245、251–256、461–462。

此项目确实形式化了特征 p 下的 Jacobson 公式、平凡丛上 p-curvature 矩阵与局部 Cartier 下降的若干版本。它没有宣称证明一般 Grothendieck–Katz 跨素数猜想：正文仍明确列为猜想，Lean 中是命题定义，未作为已证明定理或被其他证明使用的公理。因而不能由此将“原 reader 在几项 restricted Frobenius jet 为零”提升为一个跨 p 的代数性结论。

这些局部计算本身可以按精确对象使用，但目前 #14/#16 已有原标记函数与 restricted operators 的更具体结论。没有因此重做局部计算，也没有进行与本题尚无适用接口的完整项目构建。

## 3. 本轮检索的边界

重新命中的 Zenodo 23102070、23130789 与 arXiv 2611.29541、2611.38422 已在既有审计列明范围，没有把相同摘要另算新进展。对新命中的形式化资料，当前只作上述实际主陈述的范围判断；未声称完成全部 imports / axioms 的独立审计，也未使用其尚未公认的新论证作为目标证明的一步。
