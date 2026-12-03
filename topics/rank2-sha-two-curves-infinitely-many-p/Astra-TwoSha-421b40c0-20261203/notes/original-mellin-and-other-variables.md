# 固定 Robert 单位与原 Mellin 小阶的外部比较

本会话使用 #17 R6 的原样归一化。对 $\Phi=\mathbb Q_{p^2}$，$N=p^2-1$，联合单位 $R_*$ 的原算术分支为
$$
M_{*,p}(U)=-\tfrac14\,\mu_{R_*}\!\left(1_{\mathcal O_\Phi^\times}
                  \exp(NU\log\langle x\rangle)\right).
$$
在该处 $e_{*,p}=\min(e_{137,p},e_{219,p})\ge2$。若无穷多个惰素有 $e_{*,p}\le 3$，则至少一条固定曲线在无穷多个研究素数的整个通常主部有限。对每个 $p$，这只需两个特征零矩 $\mu(1_{\mathcal O_\Phi^\times}\log^2\langle x\rangle)$、$\mu(1_{\mathcal O_\Phi^\times}\log^3\langle x\rangle)$ 不同为零。R6 已证 $M_{*,p}(1)\ne0$，故各 $e_{*,p}$ 有限。[#17 R6](https://github.com/Rogerhu12/math-research-public/blob/119d0638ea05bfd790c5c394cc003e88db9a684e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)

Schneider–Teitelbaum 在 §5、命题 5.1 和 5.2 对固定 $p$ 识别 Fourier 变换和单位上的 Mellin 变换，并插值整数幂矩。此处的系数对象是局部 $\Phi$-解析分布；§5 的前言专门区别其超奇异构造与有界测度。定理未证明二次或三次对数矩在无穷多个研究素数非零。Bannai–Furusho–Kobayashi 的定理 1.2 对好超奇异素也成立，输入是几何点变量 $z$，输出在 $K_0^{\mathrm{col}}(0,z,1)$ 处的 theta 对数。其命题 1.3 的 $s$ 变量第一极限公式要求好普通素，仍是另一个输入。BKO 的 Rubin 函数则在反圆分 $\mathbb Z_p$ 扩张上评价有限阶角色；其附录定理 A.6 是负根数时圆分一阶导数差。若写 $z=\log x$、$\sigma$ 为 $\Phi/\mathbb Q_p$ 的共轭，范数和反圆分单位线性化为 $z+\sigma z$、$z-\sigma z$，单嵌入 $z$ 不与其中任何一条成比例。没有额外的多变量比较和混合矩控制，任一条轴上的结论不足以辨认 R6 的两个矩。[Schneider–Teitelbaum，§5](https://arxiv.org/pdf/math/0102012) [Bannai–Furusho–Kobayashi，定理 1.2 与命题 1.3](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf) [Burungale–Kobayashi–Ota，§1.2 与附录 A.6](https://doi.org/10.1017/S147474802300021X)


完整跨p差分构造及原单位的有理来源原始性现见 [R9](../results/R9-isogeny-differences-and-original-mellin-primitivity.md)。它不把不同权方向的已有公式接成原二/三阶非零。
