# R39 的反圆分自对偶与无高度非零假设的长度入口

日期：2026-12-03。下述 R39 与 R53 补充正文已全文核读；R54 的固定对象及原测度归一化也已读。本条只做原对象与量词审计。

## 原第三反圆分变量并不给新的非零切向

#16 R39，提交 b18eefa48bbdb560918bc914ed163294487e9949，blob 9bcb15642529f1c63a21af9f4ffa300ac4db7cc1，文件 results/R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md。

在惰 Gaussian 素数且 η(p)=−1 的原支上，三变量 strict/full 复形经实二次 M 上诱导，具有恒等系数 involution 的交替极化。选定 w′ 的一维局部子模恰是 Lagrangian；其他有限局部修正由原表示的无不变量消去。在 k=L((Z)) 上，反圆分平面的最小复形只有一个 1×1 微分，其交替性使该微分严格为零。因此 D(0,Z,H)=0 是整个平面恒等式，原 primitive strict 组合对 H 的 obstruction 全消。先前把 H 一阶或第三变量的非零当作可能独立输入的 GAPS 应更新；原 Q 只读取纠正后的唯一 unramified-at-w 全局方向。

## 一个不要求混合高度非零的充分条件

令 A=L[[Z]]，t_p=length_A H²(strict)_tors。原对偶与 Smith 分解给 t_p 偶数，并且

t_p ≥ s137+s219−2，  s_d=2+corank_Zp usual Sha(E_d/Q)[p∞]。

所以 t_p=2 推两条通常主部都有限，t_p≤4 推至少一条有限。此结论不假设 cyclotomic Bockstein 高度非零。原 normal 是 Q_p=unit·Z^{t_p} h_c(e,e)；若高度另有零，它只会增大 normal 的阶，不能阻断这个长度充分条件。

对各原 Gaussian 全局复形，令 h_d=length_A H²(G_K,S,barψ_dρ_Z)，b_d=ord_Z A_d−h_d，其中 A_d 是原局部 Rubin 类在共同 signed 线的系数。两量均为非负有限整数，原 adjugate/PT 接线给

t_p=h137+h219−|b137−b219|。

因此一个准确的另选全局存在性目标是：对无穷多个上述 p 证明该差值≤4。不必先计算指定原 normal，也不必证明其高度因子非零。但 h_d 是原 elliptic 角色的反圆分全局 H² 长度；它不等于固定数域类群的 p 部，也不等于通常 Iwasawa μ。不应以一般 μ=0 或固定类数无 p 因子替代此上界。正文没有跨 p 的长度上界。

## 大素分母的残余型门已明确

#14 R53 supplement，提交 3302580981772c7c17c80580247a413b799f28a7，blob c6c84111a47b96a430df76054c7dc98c8f93c703，文件 results/R53-supplement-high-prime-cyclotomic-mass-and-residual-cm-types.md。

中央角色 η_dm=ψ_d(ψ_d/ψ_d^c)^m 在 p 的残余惯性与原目标一致只能 m≡0,−1 mod M，M=p−χ_I(p)。原 4 倍支持只留第一类；projective 的额外 m=M/2 是随 p 分歧的 cyclotomic 二次扭，两个固定 d 不能供应它。对于 p>2n+3、0<m≤n，连 projective 匹配也不存在，而这些高 p 仍承担 R47 全部二次分母主项。这排除的是“借同一残余表示把 usual bad 传给这些低 m 系数”的具体桥；没有排除另一种真正跨权关系。

## 固定正 theta 线还需原 logarithmic moment 非零

#14 R54 的真实非零正次数 theta 截面 Ψ 已固定，且其规范 elliptic Taylor 系数在一个数域。在充分大 full-ray ordinary p 上，实际 bounded measure ν_p 满足其原点 germ 的 Amice 公式，原导数恰为

Kθ′(0)=(1−barπ^{-1})∫_{Zp×} log_p(y)/log_p(1+p) dν_p(y)。

固定 section 的非零和高阶 classical moment 非零不推出这个特殊的 weight derivative 非零；在 p-power torsion 上要用 Amice continuation，不能把原点 Taylor 公式中 log ζ=0 直接代入。这里尚未识别为固定代数 theta 值或 elliptic unit 的对数。故该入口目前比单纯“存在 theta 容器”更精确，但素数量词仍欠原 unit logarithmic moment 的非消失。
