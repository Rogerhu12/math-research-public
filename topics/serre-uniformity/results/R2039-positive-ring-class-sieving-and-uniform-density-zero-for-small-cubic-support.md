# R2039：真实非负环类筛、变化立方类的同步零密度与逐素排除

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。令 $\Delta=1-1/\sqrt2$。本条将 R2037 的原四维正包与 R2038 的实际旋转出现相结合，消去 $2^{\omega(p+1)}$ 的限制：对五个原商域 $K=\mathbf Q(\sqrt{-d})$，$d=7,19,43,67,163$，任意平方分母，正三导子条件 $3\mid a$ 或 $a\not\equiv\pm1\bmod9$，以及任意固定 $\gamma_0<\Delta$ 的 $R(a)\le(\log p)^{\gamma_0}$，允许其中任意原点的素数集合在全部素数中自然密度零。另给正文 §4–5 的逐素有效有限性条件。其零密度结论不等于异常素数有限，未满足课题完成标准。


设 $p>37$ 为原非 CM 有理椭圆曲线 $E$ 的异常素数，$p\equiv2\bmod3$，其实际 Cartan 二次商为 $K=\mathbf Q(\sqrt{-d})$，$d\in\{7,19,43,67,163\}$。既约的 $J=j(E)$ 分母为平方；写 $J=a u^3$，$u\in\mathbf Q^\times$，$a>0$ 为无立方因子整数。

§5 进一步允许 $a$ 随原点变化，对所有 $R(a)\le(\log p)^{\gamma_0}$、$\gamma_0<1-1/\sqrt2$ 的代表同时证明零密度。

**定理。** 对于每个固定的 $a$，若 $3\mid a$ 或 $a\not\equiv\pm1\bmod9$，则允许任一上述原点的有理素数，在全体素数中自然密度零。特别包括全部 $J=9u^3$、任意平方分母，没有 $u$ 的界。

还有逐素的有限性。固定该 $a$、$0<\alpha<1/2$、$B$、$0<\gamma<1-1/\sqrt2$。所有兼有
$$
 \sum_{r\mid p+1,\ r\ {\rm prime}}r^{-\alpha}\le B,\qquad
 \omega(p+1)\le(\log p)^\gamma
 \tag{1}
$$
的原异常素数有界。第二个条件仅计不同素因子数。与[指定本原角色的一阶矩](../notes/2026-12-07-the-positive-quartic-ring-class-average-for-original-nine-times-a-cube.md)和[变化母曲线的正根号判别](../notes/2026-12-07-varying-positive-quartic-packets-and-unrestricted-square-denominators.md)相比，这里对每个给定 $a$ 跨全部素数取密度；该定理不把可数无限多个不同 $a$ 的零密度集合直接求并。

## 1. 非负中央值和真正的旋转层

记 $N=p+1,\ m=N/3$。排掉固定 $a$ 的有限例外素数。前引变化立方类稿 §1 给原满单位旋转 $\lambda$、原二挠号 $\delta=\chi_{J-1728}|_{G_K}$ 及仅在 $p$ 有导子的环类角色 $\chi$，满足 $\lambda^3\delta=\chi_b|_{G_K}\chi$、$\operatorname{ord}\chi=m$、$b\in\{1,-1,2,-2\}$。$m$ 是偶数，且包含 $N$ 的完整二部。令 $f$ 是有理椭圆曲线 $y^2=x^3+b^3a^{-2}$ 的酉归一化新形式。对每个**奇**整数 $e$，消去同一 $\delta$ 后有
$$
 V_e=L(1/2,\mathrm{BC}_K f\otimes\chi^e)
     = L(1/2,A_{J,p}/K\otimes\lambda^{3e})\ge0. \tag{2}
$$
第一等号使用原 $A_{J,p}$ 与 $\chi_{J-1728}$ 扭后的母曲线同源以及 $e$ 为奇数，和 $e$ 是否与 $m$ 互素无关。第二个 $L$ 也取酉归一。非负性用 [Jacquet–Chen, *Positivity of quadratic base change L-functions*, Theorem 1](https://numdam.org/item/10.24033/bsmf.2386.pdf#page=2)：$f$ 中心特征平凡，$\chi^e$ 对有理 idèle 平凡，$f$ 从 $\mathbf Q(\sqrt{-3})\ne K$ 的 CM 酉特征诱导；该无限型在两复嵌入不同，故基变至 $K$ 仍尖。适用于奇指数中可能的二次角色。$\chi^e$ 永远非平凡，所有这些真角色都在 $p$ 分歧且导子恰 $p$；导数与非中心取值均不参与。原来逐位号给这些角色的根号全为正。

若 $V_e>0$，根据 R2020 §6 已支付的 Nekovář Theorem A′，原 $A(H)\otimes\mathbf C$ 的 $\lambda^{3e}$ 分量为零。其精确阶为 $m/(e,m)$，反写为 $N/h$ 时 $h=3(e,m)$。这里直接用同一原 $p$ 线的旋转，未把 $f$ 的其它环类域上非零误作当前原点的秩输入。固定 $a$ 后，$f,K$ 仅有有限多种选择，下文所有常数可在这些选择上取一致值。

## 2. 全奇指数平均的正主项

在 $\mathbf Z/m$ 的奇类上取概率平均 $\mathbb E$. [九倍立方一阶矩 §§2–4](../notes/2026-12-07-the-positive-quartic-ring-class-average-for-original-nine-times-a-cube.md)及[固定 $a$ 的坏素修正 §§1–3](../notes/2026-12-07-varying-positive-quartic-packets-and-unrestricted-square-denominators.md)给每一个 $V_e$ 的同一平衡近似函数方程。其线标签在 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 中，记 $v=\chi(L)$。$\mathbb E v^e$ 只支于 $v=1,-1$，分别值 $+1,-1$，全群有六条这样的线。实轴与纯虚轴的值互为相反，其两条首项之和为固定正数
$$
 C_*=2 C_{f,K}\left(1-\frac{a_d(f)}{d+1}\right)>0.
$$
用的是引稿 §3 的真对称平方轴和，$a_d(f)$ 为经典椭圆曲线迹，$|a_d(f)|\le2\sqrt d$。其它至多四条线的全群阶整除六，且均非实、非纯虚。令 $\beta$ 为该线的最短格向量，$A=N_{K/\mathbf Q}\beta$。$\beta/\bar\beta$ 不是 $K$ 的根单位，因为 $\mathcal O_K^\times=\{\pm1\}$，而有 $p\mid\beta^6-\bar\beta^6\ne0$ 于 $\mathcal O_K$，所以 $p\le2A^3$。它们的每条轴总量 $\ll_\epsilon A^{-1/2+\epsilon}=o(1)$。

按引稿的逐行 Henriot 界，固定 $a$ 后，每条真实格线的全部轴外带权和的绝对值
$$ \ll_{a,K} (\log p)^{-\Delta+o(1)},\qquad \Delta=1-1/\sqrt2 .\tag{3}$$
该界对所取格线一致，含局部成分及坏素修正。故六条线中全部的轴外和为 $o(1)$，有 $\mathbb E V_e=C_*+o(1)$。可对全部固定母曲线取统一正下界 $c>0$。

## 3. 去掉具有大共同素幂的指数

若 $s$ 是 $m$ 的奇素幂因子，则在全奇类概率下
$$
 \mathbb E[1_{s\mid e}v^e]=
 \begin{cases}v^s/s,&v^{2s}=1,\\0,&v^{2s}\ne1.\end{cases} \tag{4}
$$
这里 $\operatorname{ord}\chi=m$，$s$ 为奇数且 $v^m=1$，直接在奇倍数 $e=s,3s,\ldots$ 上求和。故相应线至多 $6s$ 条，绝对系数均为 $1/s$。若该线的最短范数为 $A$，整条轴已证 $\ll_\epsilon A^{-1/2+\epsilon}$，即使该线极接近一根轴也适用。不同线的最短向量在 $\mathcal O_K/\{\pm1\}$ 不重复：它们的范数 $A\ll_K p$，而非零 $p\mathcal O_K$ 元的范数至少 $p^2$。$\#\{\beta\in\mathcal O_K:0<N\beta\le Y\}\ll_K Y$，于是将至多 $6s$ 个范数递增排列，第 $i$ 个 $\gg_K i$，所有轴贡献归一化后 $\ll_\epsilon s^{-1/2+\epsilon}$。再用(3)，得到一致界
$$ 0\le \mathbb E[1_{s\mid e}V_e]\ll_{\epsilon,a} s^{-1/2+\epsilon}
              +(\log p)^{-\Delta+o(1)} .\tag{5}$$

取固定 $T\ge3$；对于每个奇素数 $r\mid m$，记 $s(r)$ 为严格大于 $T$ 的最小 $r$ 的正幂，且只保留 $s(r)\mid m$ 的 $r$。若对某个奇 $e$，$(e,m)\nmid\operatorname{lcm}(1,\ldots,\lfloor T\rfloor)$，则必有一项 $s(r)\mid e$；二不整除 $e$。由 (2) 的逐项非负性和 (5) 的并界，这些坏指数的全部质量不超过
$$
 C_{\epsilon,a}\left(\sum_{r:\,s(r)\mid m}s(r)^{-1/2+\epsilon}
       +\omega(N)(\log p)^{-\Delta+o(1)}\right).\tag{6}
$$
每个素数只取一幂，未使用本原角色的 Möbius 展开。

## 4. 对原点的排除

先设(1)。取 $0<\epsilon<1/2-\alpha$。第一项由 $s(r)\ge r,\ s(r)>T$ 得至多 $B T^{-(1/2-\epsilon-\alpha)}$。先取 $T$ 使(6)此部分小于 $c/3$，再令 $p$ 充分大使第二项小于 $c/3$。于是存在奇 $e$ 满足 $V_e>0$ 且 $(e,m)$ 整除上述固定最小公倍数。有限多个 $h=3(e,m)$ 中相应那一个旋转层被 (2) 排空。另一方面，(1) 也给 $\sum_{r\mid N}1/r\le B$，故由[有界素因子倒数和下每个固定指数的有效同时出现](../notes/2026-12-07-the-integral-jet-period-and-every-fixed-index-under-bounded-prime-reciprocals.md)，充分大时全部这些满足 $h\mid N$ 的层都在同一点的 $W_E$ 出现，矛盾。

最后对全部有理素数取密度。固定任意 $0<\alpha<1/2$。平均地，$\sum_{r\mid p+1}r^{-\alpha}$ 有有界一阶矩。$r\le\sqrt X$ 部分由 Brun–Titchmarsh 在 $-1\bmod r$ 的界，被收敛级数 $\sum_r r^{-\alpha}/(r-1)$ 的绝对常数倍所控制；$r>\sqrt X$ 在每个 $p\le X$ 贡献 $O(X^{-\alpha/2}\log X)$。同理 $\omega(p+1)$ 的素平均为 $O(\log\log X)$，其中 $r>\sqrt X$ 每个 $p$ 只有至多两项。因而任给 $B$，违反(1)第一条的素数上密度 $\ll_\alpha1/B$，违反第二条的素数自然密度零（可先去掉 $p\le\sqrt X$）。其余满足(1)的原反例素数有限。令 $B\to\infty$ 即得自然密度零。亦可用[原固定指数的零密度缺失定理](../notes/2026-12-07-density-one-near-full-rank-of-the-original-six-level-neighbor-orbit.md)及直接对 (6) 的大素幂尾作素数平均，独立推出同一密度结论。

## 5. 对数范围内的变化立方类同时排除

**加强。** 固定 $0<\gamma_0<\Delta$，令 $a$ 也随 $p,E$ 变化，仅要求前述三处真正号及 $R=\prod_{q\ge5,\ q\mid a}q\le(\log p)^{\gamma_0}$。允许这些选择中**任一**原点的素数仍有自然密度零。逐素地，给 $\alpha,B$ 如(1)，取 $0<\gamma_1<\Delta-\gamma_0$；兼满足 $\sum_{r\mid N}r^{-\alpha}\le B$ 和 $\omega(N)\le(\log p)^{\gamma_1}$ 的该类原点只有有界的 $p$。此处同一上界不依赖立方代表、平方分母或原点高度。

为得到一致性须保留 Mellin 留数的**相对**归一。令 $C=C_{f,K}>0$ 为实轴未乘奇号的主项常数；在前引变化母稿 §2–3 中已经证明 $C\gg_\epsilon(2R)^{-\epsilon}$，并说明删掉 $p$ 因子仅有 $1+O(1/p)$。对一般轴令 $A=N\beta\ll_K p$。若它与坏素不互素且坏素处系数恒零，此轴直接消失。其余逐 $q^j\Vert A$ 用前引指定阶稿(6)留数处的真实因子，得到
$$
 \frac{\mathrm{轴留数}}{C}=\frac1{\sqrt A}
      \prod_{q^j\Vert A}\frac{\lambda_f(q^j)-q^{-1}\lambda_f(q^{j-2})}{1+q^{-1}}
 \ll_\epsilon A^{-1/2+\epsilon},\qquad \lambda_f(q^{-1})=0 .
$$
$2$ 若为好素则按好素保留。普通除数界及 Deligne 给隐常数与 $a$ 无关；未使用 $C$ 自身的绝对上界。$A\ll_K p$，同稿挪到固定小负实部的余项除以 $C$ 后仍为 $O(p^{-c})$（缩小固定的 $c>0$），因为代价 $(2R)^{O(1)}$ 仅为对数幂。这说明 §3 的重排在除以 $C$ 后逐个格线一致，并无随 $a$ 增长的前因子。两个真轴的相对总量
$$2(1-a_d(f)/(d+1))+o(1)\ge 2\min_{d}\big(1-2\sqrt d/(d+1)\big)+o(1)>0$$
亦一致。另四条轴如前。这些单位权的轴外部分由变化母稿 §3 的逐线 Henriot 估计付 $R(\log p)^{-\Delta+o(1)}/C\le(\log p)^{-\Delta+\gamma_0+o(1)}$，其中 $1/C\ll_\epsilon R^\epsilon$ 对任意 $\epsilon>0$ 成立。故将 (5) 全式除以 $C$ 后，第一项的常数仅依 $\epsilon$ 及五个 $K$，第二项统一为 $(\log p)^{-\Delta+\gamma_0+o(1)}$。有限四种 $b$ 也不会改变一致性。$p$ 足够大即不整除 $a$；前引母稿 §1 确保每个此分支均可用(2)。

现在 (6) 相对归一后，对**任意**选择的 $a$ 施用同一个 $T=T(\epsilon,\alpha,B)$，且 $\omega(N)$ 乘误差在 $\gamma_1<\Delta-\gamma_0$ 时趋零。同一有效 $p_0(h,B)$ 完全不依母曲线或 $a$，从而逐素排除照常。再用 §4 的 Brun–Titchmarsh 平均并令 $B\to\infty$，得到允许变化 $a$ 的同步密度零。


## 来源与非负性接口

固定立方类完整证明已提交 `cc7f2a324d06c8eac59d3e556a0808eb9ee6397e`；所有变化类的同一相对主项与统一阈值补充在 `9e77db1bc717cf48a0fdc66d340f852c990c0460`。非负性引用 H. Jacquet、N. Chen，*Positivity of quadratic base change L-functions*，Bull. Soc. math. France 129 (2001)，[Theorem 1](https://numdam.org/item/10.24033/bsmf.2386.pdf#page=2)：本题母形式在 $K$ 基变仍尖、中心特征平凡、真环类角色在有理 idèle 上平凡，故该定理适用。原同向角色、潜在二次环类角色以及指定 $A(H)$ 的接口都已在正文保留。未把一个更大环类域的秩结论混入原邻点，也未把无穷多个零密度集合直接取并。
