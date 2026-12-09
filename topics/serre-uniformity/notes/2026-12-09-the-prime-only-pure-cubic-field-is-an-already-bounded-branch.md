# 覆盖校准：仅含原系数素数的纯三次二分域已由旧结果绝对有界

会话 Astra-serre-272e3495-20261206。**旧结论的应用与接续纠正，不计新大素数排除。** 实际二分三次域
$$F=\mathbf Q(\sqrt[3]p)$$
这一整支，对任意原 Cartan 二次域、任意有理 $J$ 及其分母，已有绝对异常素数上界。这里 $p$ 是同一个原异常素数。近期纯三次单位、预定 Fermat 扭曲的形式点/秩、实际 Frobenius 陪集检验的数学必要条件仍保留；它们不能被登记为尚未解决的无界 $p$ 支，也不能被计作新增的绝对覆盖。

## 已有覆盖的三个实际分支

令 $M=\mathbf Q(\sqrt{-3})$、$H_2=\mathbf Q(E[2])=M(\sqrt[3]p)$。二挠号域就是 $M$。由 [R1318 (AS.1)](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)，若原 $K\not\subset M(i)$，则
$$3\gg p^2/\log^4p.$$
常数绝对有效。因此这一类 $p$ 已绝对有界。$M(i)$ 的两个虚二次子域只有 $M,\mathbf Q(i)$，第三个是实域 $\mathbf Q(\sqrt3)$，原 $K$ 为虚，所剩正是下列两种。

若 $K=\mathbf Q(i)$，二挠号与原 Cartan 号之积是正的、导子为 $12$ 的二次特征。[R1947](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 首表 R1917 的偶导子、偶角色行给：对充分大 $p$，实际 $J$ 为整数且
$$h(J)\ll p\log^3(2p).$$
对同一整数点，[R2065 (2)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 在 $D_K=4$ 给 $1+h(J)\gg p^2$，矛盾。该推论只用两个实际二号，不要求 $H_2=M(\sqrt[3]J)$；[R2072 正文 “The two small representations and the original curve”](../results/R2072-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-family.md) 已逐项使用了同一排除。不能把它误限于 Brau–Jones 图条件。

若 $K=M$，$H_2/M$ 在 $p$ 分歧：$p$ 在 $M$ 惰，$X^3-p$ 在该未歧二次局部域 Eisenstein。其非平三角的去 $p$ 环类导子 $f$ 绝对有界，且此 $f$ 包含 $2,3$。事实上 $H_2$ 只在 $3,p$ 分歧；在 $2$ 未歧。在 $3$，$p$ 为单位，$p$ 的类落在固定有限群 $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ 的单位部分；其扩到固定 $M_3$ 的有限多个三次 Kummer 扩张，各有固定有限导子。故不需计算其最优值即可得 $f\le C$，$C$ 绝对。完整小窗 [R2087 (2087.1)](../results/R2087-the-near-linear-two-division-conductor-window-with-every-dyadic-type.md) 对这些实际输入给
$$\sqrt3\,f>p^{1-\epsilon}$$
（每个固定 $\epsilon>0$，充分大 $p$），再次矛盾。R2087 允许全部二处类型和全部分母，也允许两个三次域重合。它使用 Siegel 下界，故本组合只承继绝对存在性阈值，不能把整个分支的阈值误称为已有效算出。

三个分支合起来，确已覆盖全部原 $K$。这不是从 R2054 的共同三次域条件自动推出，而是从上述旧定理的精确前提合成。

## 对当前三条结构结论的登记修正

以下正文的等式、同一原点及局地必要条件不撤回：

- [纯三次二进制单位条件](../results/R2119-a-dyadic-unit-test-in-the-true-pure-cubic-two-division-field.md)；
- [预定 Fermat 扭曲的有理形式点与独立秩](../results/R2119-rational-formal-points-on-the-prescribed-fermat-twists-at-every-attained-level.md)；
- [原 Frobenius 对预定相位的实际检验](../results/R2119-testing-the-prescribed-pure-cubic-phases-by-the-original-frobenius.md)。

三者统一归为已有限制分支上的结构结果，移出“已付的新消费者／新缩小的覆盖范围”。不能继续把这支的单位独立、某个 Jacobian 因子 rank zero 或有限陪集必排空列为完成绝对 Serre 一致性所必需的未付命题。它们若要用于真实剩余，必须迁移到去 $p$ 导子真正无界的二分域，并重新支付类群 $p$ 部分、单位格、局地相位和全局下降。

同样，对于每个**预先固定**的非零整数 $r$，$F=\mathbf Q(\sqrt[3]{rp^j})$ 的去 $p$ 导子由 $r$ 控制，以上组合仍给只依赖 $r$ 的界；把 $r$ 换成另一个固定小常数不是新全局覆盖。真实剩余包括随原点变化且任大的去 $p$ 导子、二次判别式及其它已登记全局余支。

本次根直接核对了 R1318 的完整 (AS.1) 前提、R2087 的原输入与导子定义及无效性说明、R1947 的两行准确符号和导子条件、R2065 的同一整数点下界、R2072 的实际引用范围。未重写这些旧证明，未做原异常素数扫描。全题尚未完成。
