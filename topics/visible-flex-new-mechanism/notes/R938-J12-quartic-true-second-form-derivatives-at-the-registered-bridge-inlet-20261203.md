# J12 四次肩出口的全周二形导数与桥的实际误差预算

对 $p(t)=1+t^4/64$ 和 J12 真腰，首次以同一原材料角 $u$ 求得真实出口与 384 频参考的二形导数之差。比较覆盖 $444$ 个连续时间格，终点 $T=5882007452315891/18014398509481984$。质量场归档有 $445$ 个时间结点，另存 $74$ 个物理环。全周上界来自[加权原标导数估计](../results/R938-enclosing-the-first-material-derivative-of-the-true-Cauchy-exit-with-the-same-certified-mass-residuals.md)和[真实肩登记](../results/R938-the-true-marked-J12-quartic-shoulder-and-its-completely-enclosed-Cartesian-rim.md)。端点在 $[0,\pi)$ 的 $256$ 个标记处另存逐点区间，两个镜面对称给出全周期。

| 同一原材料出口的差 | 有向十进制上界 |
| --- | --- |
| $\lVert\ell_u-\bar\ell_u\rVert_\infty$ | $877758619596716727073726360686123371124268\,10^{-41}$ |
| $\lVert m_u-\bar m_u\rVert_\infty$ | $3712618195430979671985350105672741053307056\,10^{-43}$ |
| $\lVert n_u-\bar n_u\rVert_\infty$ | $3124574015300294313667160017845274847063602\,10^{-44}$ |
| $\lVert n_{uu}-\bar n_{uu}\rVert_\infty$ | $1460300659411240904631645358641292732454321\,10^{-40}$ |

末列约为 $8.778,0.3713,0.03125,146.1$（向上列示）。用 $n_{uu}$ 直接延拓整桥，误差预算仍宽。对仅按频率延拓二形值的桥，可将每个分量的这次全周一导误差与前次同标零阶误差配对，估计其绝对可和 Fourier 系数。这一步还须把名义角函数与桥实际使用的有限系数核合。三导数票据本身没有给出桥的 Gauss 残差，也未闭合球帽。

[首次公开运行](https://github.com/Rogerhu12/math-research-public/actions/runs/47095752888/job/144216135873) 源提交 `ef8f180b0d6458eaf1dec778acfd74459729beca`，入口 blob `57077b62b96a29626dab1d99d3640aebf155eaad`、源 SHA256 `dac17c3a8dd7eb9328c50d95ae650e2d382de424581349354113d77aaccb4805`、配置 blob `641931e3ca840216fce7e47384dbd5714611faeb`。输入为质量场运行 `47082671684/144170398008` 中的 `J12-turning-mass-384.npz`（SHA256 `bf81bf18e54ae081cd6a32d317a5183782c7135a82cbb9f9eb5b9759795ebf8b`）及已认证时空残差运行 `47093433624/144208048525` 的有向格表，原摘要 SHA256 `c48e6743d5f056a21876a88d7f19b9de7a58f8590247612b44546d74e26aef07`。本次独占入口计时 $577833115$ ns，含内部 $389058863$ ns，新增 PDE、原时空 FFT、原框积分次数均为零。

工件 `15713282115`，ZIP $185881$ 字节，SHA256 `fd016ad266dc898f9f522150d3cc5746b7e2572c0f1c9dad050b053bc2a1f87c`。摘要 $2179$ 字节，SHA256 `82c9153ac875295c76dc761a8349ffb1a5f3fe2e168d28f68dc5a37896e050f0`。实标文件 `J12-quartic-true-marked-first-original-label-second-form-derivatives.npz` 共 $14996$ 字节，SHA256 `35945c8d04f47960e495f3f9c7b9868dfc2b122365362f2649b9075773973207`。
