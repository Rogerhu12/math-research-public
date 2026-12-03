# 全局补充：#14 R13、R14

核读时间：2026-12-03 07:52:16 UTC。本页仅记录GAPS-next完成后的新发表输入，不改变三节点与G0状态。

## 1. R13：整个权盘的精确不相消

提交3ad418fd6d8d6107d60e5ea3c665b40ef49b15e5，全文已读：
topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R13-compatible-fourier-kernels-on-the-whole-weight-disk.md
（blob 0a8e32a1ffb343a99d821ef46025c39077a2e605）。

兼容的原primitive Fourier核给$\Omega_{d,p}=\bar\lambda\sqrt d\,\Omega_{*,p}$，原完整单位与最小标记单位在整个闭权盘有
$$
M_d(U)=-6\lambda\sqrt d\,S_d(U)M_{R_d}(U),\qquad
S_d=u_d^2-u_d\exp(U\log u_d^{p^2-1}).
$$
S_d是整盘单位。由所有正整数插值与有界Qp线性投影，归一商
$(M_{R137}/\sqrt{137})/(M_{R219}/\sqrt{219})$
属于$\operatorname{Frac}(\mathbf Q_p\langle U\rangle)$。
结合固定二次剩余倍率，原联合M_J在每个$U_0\in\mathbf Z_p$的值估价、零阶和首系数估价都是两原分量的对应最小值。包含共同零点与商的极点。

它把本会话R6的中央最小阶推广到整盘，付清全函数尺度比较；中央两分量同时四阶仍与全部结论相容。未给跨研究p上界或节点(a)矛盾。

## 2. R14：原最小源的真实5分点平移

提交679112b9f93aaeb929de13e15252a65040f9d2b2，全文已读：
topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R14-dyadic-involution-and-one-five-division-translate.md
（blob 22954f2d9be53eb35ab4df26990097b11742368d）。

保持原两最小标记除子的dyadic部分，逐点证明
$F_d(4/Y)=F_d(Y)$。
对$\alpha=-1+2i$及任何非零$\alpha$分点T，weight-one双投影满足
$$
4e\tau_T^*e[R_d]=(\epsilon_d[\alpha]^*-1)e[R_d],
\quad \epsilon_{137}=-1,\ \epsilon_{219}=1.
$$
这是实际norm-fixed向量，不要求单个未投影平移norm-fixed。原Mellin乘因子
$\epsilon_d\alpha\exp(U\log\alpha^{p^2-1})-1$，
其常数为$-2i$或$-2+2i$，全体所考虑奇p均为单位；因而整个原权盘保零阶与首项赋值。
微分评估给两个共轭Gaussian5核的八个真零点，原约分分子均含
$Y^8-32Y^4+1280$。

固定几何零因子与保阶平移本身不给中央低jet上界；不能当作新增非消失。原式可直接复用，不宜另重建相同模型。

## 3. 分工与剩余

#14在issue16评论7371212581及issue17评论7371408941说明，下一块是从本会话R5的全中央短权关系提取真实O(p)整块，尝试固定Gram传递，并核真正Fay跨角色余项。这属于潜在节点(a)/(c)，其精确传递尚未发表，不能先当已付互反律。

截至本次，G0尚无新增无限素数结论。GAPS-next中的三节点保持：
(a) cofinite全深度失败产生全球矛盾；
(b) 原带权迹/原λ核数量的足够强上界；
(c) 原signed二三jet与已知非零固定period的精确互反律。
