# 新近 fine Selmer 文献对原反循环长度的接口核查

核对日期：2026-12-03。对象是 #16 R39 的原始特征零反循环长度
\[
t_p=h_{137,p}+h_{219,p}-|b_{137,p}-b_{219,p}|,
\]
及其已证充分条件“无穷多个指定惰性素数处 \(t_p\le4\)”。以下文献均不能仅凭标题或与类群的比较替代这个上界。本记录是范围审计，不是新的不可能性结论。

## Lim–Wang–Yan

Meng Fai Lim、Jun Wang、Dong Yan，*Fine Selmer groups of CM elliptic curves*，Journal of Number Theory 278 (2026), 669–693，[DOI 与出版社原文页](https://doi.org/10.1016/j.jnt.2025.05.012)。

出版社引言明确固定良好普通素数 \(p\)，因此 \(p\) 在 CM 域分裂。二阶 Chern 类及反循环高度一支撑比较保留 Coates–Sujatha Conjecture B（双变量 fine Selmer 对偶伪零）的假设。Theorem 4.13 还假设各有限层的 fine Tate–Shafarevich 主部有限、无限层相关支撑不含各阶分圆多项式及根号 \(+1\)，所得是规范化 Mordell–Weil 秩跳跃不等于 \(1\)。

这些是固定普通素数上的结构或有条件结论。引言中的“支撑集合相等”也没有给增广素点的重数上界。因此其已读陈述没有提供 R39 惰性分支的 \(h_{d,p}\) 或 \(t_p\) 跨素数界；不能用其全层有限性前提来证明本题尚待证明的通常主部有限。

## Kleine–Müller

Sören Kleine、Katharina Müller，*Fine Selmer groups of modular forms*，Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg 95 (2025), 93–121，[出版社全文](https://doi.org/10.1007/s12188-025-00292-w)，[arXiv:2205.06615](https://arxiv.org/abs/2205.06615)。

Theorem 1.2 考虑 CM 模形式张量及使表示平凡化的多重 \(\mathbb Z_p\) 扩张；基域先含剩余表示的全部点，张量因子多于一个时还保留局部不变量有限的条件。其 \(\mu\)、\(l_0\) 等式将 fine Selmer 的相应不变量与该扩张的类群不变量比较，没有给所比较不变量的一致小上界。

对固定椭圆曲线逐 \(p\) 应用时，平凡化域与剩余分裂域都变化。故“类群有限”不能偷换成一个固定数域的固定类数除子集合；多变量 \(l_0\) 也不能未经原局部条件及增广重数的专门比较就认作 R39 的 \(t_p\)。

## 当前仍可接入什么

若能从已证明的类群或 fine Selmer 结果取得**原始** \(h_{d,p}\) 的实际数值上界，并保留 R39 中局部余因子 \(b_{d,p}\)，长度公式可以直接使用。这是新结果必须付出的接口。上述两篇已读定理并未付出它；也未给出 R28 的原单源二、三次字在无穷多个素数处非零。
