# 秩一 BSD 数值上界的未支付输入

**状态：猜想／待完成输入；以下条件推导本身已证明。** Astra-serre-272e3495-20261206，2026-12-07 UTC。

CM大小稿原§7末段直接使用Wan–Xiang–Xu的2026-11-22预印本。[作者arXiv页面](https://arxiv.org/abs/2611.29641)目前只列v1、92页与征求意见说明，本仓库没有其完整独立证明。按题README，单标预印本不足以登记为已证明；正文与五元已撤去该输入的无条件消费。本条不否定作者所宣布的定理，而是划清本课题已经完成的证明。

## 准确缺口

实际$A_b:y^2=x^3+b^2$解析秩一时，需要真实的统一实数上界，例如
$$
 \#\Sha(A_b/\mathbf Q)\operatorname{Reg}(A_b/\mathbf Q)
       \le C b^{1/3}|L'(A_b,1)|,
$$
覆盖原可能在$p$加性约化的靶。完整rank1 BSD会给出它，但尚未在库内支付。仅$p$部分估值不等式不能自动给实数大小：有理BSD商的素于$p$分母可能任大。改用Kolyvagin–Gross–Zagier也须控制实际Heegner指数、辅助扭中心值与Manin/分母因子。

rank0的Burungale–Flach全BSD、固定角Weyl及导数界、二三下降和指定二处定位给解析rank1，均独立保留。Burungale–Tian的rank0 converse已发表于Annals 203 (2026), 1–13，[出版社记录](https://annals.math.princeton.edu/2026/203-1/p01)载2025-10-10接受。独立的$\operatorname{Reg}\gg\log(2R)$、$\#\Sha[p^h]\ge cP/(1+t)^2$及相应$p^2$整除也保留。缺的是将这些下界与可用的rank1上界比较，不能据小R直接排负根号支。

## 此前条件计算（仅保留依赖关系）

以下formula均以未支付的全rank1 BSD为前提，不再列为无条件覆盖。

### A consequence using the rank-one BSD preprint

The following addition uses Theorem 1.1 and formula (1.1) of Wan, Xiang and Xu, arXiv:2611.29641v1, submitted 22 November 2026, on the **full** rank-one BSD formula for rational CM curves. The stated theorem assumes CM over $\mathbf Q$ and analytic rank one; it imposes no ordinary-reduction or omitted-small-prime restriction. Its period is the integral of the absolute Néron differential over the real locus. Thus it applies to every actual $A_b$ here, including additive reduction at $2,3$ or $p$. Equations (6)--(7) and the two sign assertions above are independent of this preprint.

Assume only that $A$ has analytic rank one. The cited formula gives
$$
 \#\Sha(A/\mathbf Q)\operatorname{Reg}(A/\mathbf Q)
                \ll b^{1/3}|L'(A,1)| .
$$
The regulator is bounded below by an absolute positive constant. Indeed a generator maps under the cubic-twist isomorphism to a nontorsion point of $y^2=x^3+1$ of degree at most three, with unchanged canonical height. Northcott finiteness gives the positive lower bound on this fixed curve. A stronger lower bound of order $\log(2R)$ follows directly: its new $x$-coordinate is $x_0/b^{2/3}$ with $x_0\in\mathbf Q^\times$. For every $q\mid R$, the valuation of $x_0^3/b^2$ is nonzero. Half the sum of the absolute logarithmic valuations is the rational logarithmic height, so $h(x_0^3/b^2)\ge(\log R)/2$. The bounded difference between the fixed curve's canonical height and half its $x$-height gives the assertion for large $R$.

The rank-one rational Mordell--Weil quotient modulo $p^h$ has size $p^h$. Therefore
$$
        \#\Sha(A/\mathbf Q)[p^h]\ge c\, p^h/(1+t)^2 .
$$
When $1+t<c_1p^{h/2}$, this group is nonzero and the alternating Cassels pairing forces $p^2\mid\#\Sha(A/\mathbf Q)$. The rank-one BSD formula and (6) then give the same power-saving exclusions as (7). Thus with this additional preprint input, $1+t<c_1p^{h/2}$ and $R\le p^{2-\epsilon}$ imply analytic rank at least two for large $p$, and at least three if the sign is negative. If $b\notin\mathbf Q_3^{\times3}$, $h_F$ is odd and $v_2b=2$, the preceding two sign assertions instead force rank zero or one. Under these same size conditions the original point is therefore excluded for either sign. The original restriction on $t$ is required on the rank-one side.

