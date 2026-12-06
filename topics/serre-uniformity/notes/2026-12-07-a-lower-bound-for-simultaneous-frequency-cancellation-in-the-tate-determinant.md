# 圆分行列式的指数放大不能单独越过线性高度

这是[平滑频率行列式](2026-12-07-the-cyclotomic-determinant-at-smooth-frequencies-and-the-second-exceptional-level.md)的适用界限。对同一真六层 Tate 尖积分，设 $p>37$，$U\subset\mathbf F_p$ 是线性无关频率列，$D\subset U\cap\mathbf F_p^\times$ 是可读首项的嵌入集。若要在每个 $a\in D$ 的嵌入下，仅通过从首列加减**已经保留的其他频率列**，删除所有次数 $2\le n\le M$ 的非零项，便须有
$$
  an\bmod p\ \in U\quad (a\in D,\ n\le M,\ b_n\ne 0,\ p\nmid n).
$$
落回首列的项也已在 $U$ 中；允许将其小量并入归一单位。这里 $b_n$ 来自 $\eta(6z)^4$ 的实际尖积分。每个与 $6$ 互素的 Eisenstein 整数范数 $n$ 都有 $b_n\ne0$：固定权二 CM 新形式的系数于惰素的偶次非零，于分裂素 $\mathfrak r\bar{\mathfrak r}$ 的每一正次非零，因为两个 Satake 数之比为根单位会令 $\mathfrak r$ 与 $\bar{\mathfrak r}$ 的适当正次幂相等。互素乘法给全部 $n$；从微分到积分的因子 $n^{-1}$ 不影响特征零的非零性。

对于任一缺失圆分分量 $d\mid(p+1)$，可用的独立行至多 $\varphi(d)\le(p+1)/2$。在上述条件下有绝对界
$$
  |U|/|D|\gg \max(1,(M/p)^2). \tag{1}
$$
特别是单靠增加 $M$ 或选择更巧的低秩 $U$，其高度估计中的前因子 $p^2|U|/(M|D|)$ 始终至少是 $p$ 的绝对常数倍，即使把所有行的 Hadamard 代价先形式上降为一。若使用保留列以外的有理线性组合，则需另证该组合系数在真实分母处的整性或补偿；(1) 只限制上面明确的删列法。

为证 (1)，先取 $1\ll M\ll p^2$，$R=\lfloor c\sqrt M\rfloor$，绝对 $c$ 充分小，使 $R<p/10$ 且
$$
 n(x,y)=N(1+6x+6y\zeta_3)\le M\qquad (|x|,|y|<R).
$$
这些正整数范数皆与 $6$ 互素。以两个三角权 $w_R(u)=(1-|u|/R)_+$ 相乘，将 $n(x,y)$ mod $p$ 分布在 $\mathbf F_p^\times$，忽略 $p\mid n$ 的项，记分布为 $\nu$。主字符质量 $\widehat\nu(1)\gg R^2$：每个一维权的总和为 $R$，而坏对在分裂情形属于两条仿射直线，在惰性情形至多一个剩余点，给 $O(R)$ 损失。

任一非平凡乘法特征 $\chi$ 满足 $|\widehat\nu(\chi)|\le p$。事实上在 $\mathbf F_p^2$ 全域对 $\chi(n(x,y))$ 作加性 Fourier 变换。仿射变换 $(x,y)\mapsto1+6x+6y\zeta_3$ 可逆。分裂时是 $\chi$ 的两个一维 Gauss 和之积，绝对值为 $p$ 或零；惰性时是 $\mathbf F_{p^2}$ 上非平凡 $\chi\circ N$ 的 Gauss 和，同样如此。这些 Gauss 界由有限域单位群的正交性直接得，扩张为零的特征值包括输入零。周期化三角权是一段长度 $R$ 指示函数与其反转的加性卷积除 $R$；因此其 Fourier 系数非负，归一 $\ell^1$ 范数等于 $w_R(0)=1$，两个变量相乘仍为一。故平滑后的每个非主频均不超过 $p$。

对 $W=U\cap\mathbf F_p^\times$ 按乘法 Fourier 展开。原包含条件给
$$
 \sum_{a\in D}\sum_t\nu(t)1_W(at)=|D|\widehat\nu(1).
$$
主项为 $|D|\widehat\nu(1)|W|/(p-1)$，非主项由上界、Cauchy–Schwarz 与乘法 Parseval 得至多 $p\sqrt{|D||W|}$。$|W|/(p-1)\le(p+1)/(2(p-1))$ 有界离一，故 $|U|/|D|\gg R^4/p^2\gg(M/p)^2$；较小的 $M$ 用 $D\subset U$ 即足。实际 $M$ 不能超过固定小倍数的 $p^2$：否则截断至该界已给 $|U|/|D|\gg p^2$，与 $|U|\le(p+1)/2$ 矛盾（有限小 $p$ 也可直接在每个非零剩余类选同范数解并取有界代表，故固定常数足够）。这完成全部范围。