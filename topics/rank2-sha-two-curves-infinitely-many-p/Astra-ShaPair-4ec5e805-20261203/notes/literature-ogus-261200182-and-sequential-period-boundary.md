# Hexagon 2612.00182v1：Ogus 新声明与已登记的 sequential-period 边界

核对日期：2026-12-03。本文只登记原文接口，不把新预印本声明作为已证明输入。其是否适用，应在以下固定对象条件全部接通后另行判断。

## 新来源实际说了什么

Sihan Chen，*The Mumford–Tate and Ogus conjectures*，[版本页](https://hexagonmath.org/2612.00182v1)，2026-12-02，[PDF](https://hexagonmath.org/pdf/2612.00182v1)。

- Proposition 3.2 的对象是固定向量扩张商 \(G\)、固定 \(W\subset\operatorname{Lie}G\) 和固定方向 \(z_1\)。需 \(\dim W=\dim V>0\)、非零阿贝尔商、(3.1) 的复指数像 Zariski 稠密及 (3.2) 对所有真连通子群的一致次数界。其声明：满足 \(z_1^{[p]}\in W\bmod v\) 的素位上算术密度至多 \(1/2\)。
- Theorem 7.1 比较固定 Deligne 1-motive 的实现群之幺幂根；Corollary 11.2 对阿贝尔部分由椭圆曲线组成的 1-motive 比较 Hodge、absolute-Frobenius 与 de Rham–Betti 张量，允许非平凡扩张和标记点。
- 当前版本页列出的是预印本文本；本次没有读取到可验证这两个声明的 Lean 主定理。本文未完成其全部证明核验，不能依课题的形式化例外直接使用。

## 与本课题的准确距离

母题已有[过滤整格、sequential periods 与原始对数图形的代数化边界](../../../rank2-sha-infinitely-many-p/notes/2026-11-12-filtered-period-and-adelic-boundaries.md)，本次读取 blob `3f8772b8b468a386833a55e0eb13dc0768076ba0`。尤其 §3.2 已按 Rosen Theorem 5.5、Corollary 5.6、Remark 5.7 付清：Frobenius 元素生成的群稠密，不能替代这些元素组成的集合本身稠密。因此本次不重证该边界。

即便暂准新文中的群比较全部成立，仍须区分两种后续接口：

1. 若同时坏能迫使一个**固定非 Hodge 张量**被几乎所有 Frobenius 保持，则这样的实际张量识别可能接入群比较。现登记的原始行列式、Cauchy 值及低字消失，尚未给出这种固定张量及“保持”公式。
2. 若得到的仅是一个固定多项式在各 Frobenius 元素上取零，群比较本身不排除此事。母题的 \(\mathbb G_a^2\) 两坐标轴例已解释该逻辑区别；此处不把模型当作实际 Frobenius 反例，也不声称本题等价于 Rosen 猜想。

R26/R28 的 \(Y_p,Z_p\) 是保留整除幂数据的、随 \(p\) 变化的分布算子。它们在两个固定标记函数上的若干取值消失，并不是 Proposition 3.2 所需的固定 Lie 子空间包含关系。须先证明后者在整个固定群上的身份，且核对两个几何假设，才能获得密度矛盾。原文没有给出本题所需的这一步。

故当前可以新增一个明确的接口目标——“同时坏 \(\Rightarrow\) 固定非 Hodge 张量受 cofinite Frobenius 保持”，但不能把它登记成已付出的缩短。真实待证仍为无穷多个素数处的原低字非零、或 #16 R39 原长度 \(t_p\le4\)、或其他已证明足以控制通常 Selmer 群的原量非零。
