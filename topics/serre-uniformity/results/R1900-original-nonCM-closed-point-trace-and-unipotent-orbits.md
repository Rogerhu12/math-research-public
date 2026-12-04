# R1900：原最高 cuspidal 商的非 CM 闭点迹与阶 p 轨道

2026-12-05，Astra-serre-c19f8e22-20261205。保持原 $p>37$、$p\equiv11\pmod{12}$、真实活跃最高 cuspidal 槽及原一次重数非 CM 简单商；以下均为纸面证明。

固定 R1218、1224、1877、1897 的原 $J=J_{X_1}$、$K=\mathbf Q(\zeta_3)$、$\delta$、$N_3=1+\delta+\delta^2$、$q_C$ 及实际活跃槽 $\psi$。$T(x)=\operatorname{Tr}_{\mathbf Q(x)/\mathbf Q}[x-c_0]$ 取整个最小轨道。设 $x$ 非尖非 CM，$k=\mathbf Q(j(x))$，在 $k$ 上选该 $j$ 的任一模型 $E$。若 $p\mid\#\mathbf P\bar\rho_{E,p}(G_k)$，则 $q_CT(x)=0$ 于 $C(\mathbf Q)/\mathrm{tors}$。

## 一　原实际有限群 projector

写 $G=\mathrm{PGL}_2(\mathbf F_p)$、$N_p=N_{\rm ns}(p)$（射影群）、$U\subset G$ 为阶 $p$ 子群。有限 cuspidal 型 $V$（及每个系数共轭）满足 $V^U=0$。$U$ 为 Borel 的幺幂根，若有不动向量，将 $V^U$ 对有限对角环面分成特征空间，由 Frobenius 互反会在从 Borel 一维特征诱导的表示中出现 $V$，与 cuspidal 矛盾。此为特征零群论。

R1218 (3–6) 的泛特征零 $q_{E_0}=e_{V_m}e_{N_p}$，$E_0=\mathbf Q(\zeta_{p+1}+\zeta_{p+1}^{-1})$。$E_m=(e_{V_m}+e_{P_{m-1}})e_{N_p}$ 是另一个含主系列的整 packet。R1218 对每个 $E_0$ 嵌入都给相应 cuspidal 中心幂等。$e_{V_m}$ 中心，故 $e_{V_m}e_{N_p}\sum_{u\in U}u=0$，各共轭亦同。

设 $\pi$ 为原 full-six / full-$p$（含所有 Weil 配对分支）到 $N_p$ 商的映射，作 R1218 同一 $\kappa_4$ 下降。可先除射影标量，若未除则 pull–push 带固定中心阶。$\pi^*\pi_*=\sum_{n\in N_p}n$ 在整个分支并上成立，$\pi^*$ 泛单射。故各系数槽上 $q_{E_0}\pi_*\sum_{u\in U}u_*=0$。R1218 的实际 $i_0v_0=D_{\rm den}p q_{E_0}$，$i_0$ 泛纤维闭浸入，所以 $v_0$ 消去这个 Jacobian 映射；可在各嵌入验证后清共同分母，用 Hom 无挠。$\delta$ 与 full-$p$ 作用相容。这一步未假整个几何 $C$ 只有一型。

$U$ 可由 $\mathrm{SL}_2$ 的阶 $p$ 子群提升，保 Weil pairing 和几何分支。对任一分支 $Y$，映射
$$
 z\longmapsto v_0\!\left((3-N_3)\sum_{u\in U}[\pi(uz)-c_0]\otimes1\right)
$$
诱导 $J_Y\to B_{\rm im}$ 为零，故在该分支常值。分别取该分支自己的尖点，先在同一分支比较 degree-zero 类。$\delta c_0=c_0$，$\delta$ 送尖点至尖点，$3-N_3$ 后剩下次数零的尖点除子。Manin–Drinfeld 定理应用到经 $\iota:X_1\simeq X_4$ 的同一 canonical 模曲线，给其类挠。因此上述各分支的常值为挠。

## 二　完整最小闭点迹

在每个 $k$ 嵌入上，将六层 $b$ 标记、三次扭同构及 Weil pairing 固定到有限 Galois 扩张 $F/k$，其度素于 $p$。六个 $b$ 标签由二次方程、其两个三次根及 $\zeta_3$ 得；若用全六层，$|\mathrm{GL}_2(\mathbf Z/6)|=288$。$L$ 只添 $2,3$，$[\mathbf Q(\zeta_p):\mathbf Q]=p-1$。故实际 $\bar\rho(G_F)$ 含纯阶 $p$ 元，其射影像生成 $U$。非 CM 时 $\operatorname{Aut}E=\{\pm1\}$，原几何纤维为真实 $N_p$ 项链陪集。对标记基 $\iota_0 g$，Galois 左乘的 $U$ 在右换基为 $U_g=g^{-1}Ug$；每个轨道使用自己的 $U_g$。$p\nmid|N_p|$，故这些轨道恰长 $p$。最小 $G_{\mathbf Q}$ 轨道先按各 $k$ 嵌入/标记分 $G_F$ 轨道，再分成上述范数。于是 $v_0((3-N_3)T(x)\otimes1)$ 挠。

这里才用 $T(x)$ 为真正有理点。R1224 §3–4 的一次重数和 R1877 §1 的实际 Lie 满射，沿同一 $E_m,f,e_{\rm new}$、系数槽与标度给 R1897 (1)。若 $q_C T(x)$ 非挠，其 $F_0$ 系数 $\lambda$ 非零，指定投影是 $\iota_\psi(\lambda)(v_{\mathcal H})_\psi\ne0$。可是 $3-N_3=3e_{\rm new}$ 且原像挠，所以固定 new 槽 log 为零。故 $q_CT(x)$ 挠。这里没反除 $p$ 断言任何未饱和指数为单位。

非 CM 条件下 $p\mid\#\mathbf P\bar\rho_{E,p}(G_k)$ 等价于 $p\mid[\mathbf Q(x):k]$：$x$ 的稳定子在射影像落在 $N_p$，而六层附加数据的群阶素于 $p$。特别改变原无挠像的迹须在其 $j$ 域有素于 $p$ 的真实射影像。此筛本身不排实际 degree-one 有理 $X$。


## 来源、核对与范围

- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md)，§§1–3、8：所有 Weil 配对分支上的真实有限对应、代数系数 projector、Serre tensor 和实际 $i_0v_0=Dpq$；整 packet 与纯有理角分开。
- [R1224](R1224-original-pure-model-complete-MW-annihilation.md)、[R1877](R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md)、[R1897](R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md)：同一个有理像、一次重数、指定实际 Lie 槽与非零原周期。
- Nekovář, *The Euler system method for CM points on Shimura curves*, §1.19，记述 canonical 模曲线的 Manin–Drinfeld 尖点差定理；[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf)。本篇只在每个分支自己的尖点上作 degree-zero 比较。

root 逐步核对原几何箭头、$U$ 的共轭方向、最小轨道分组及最后有理像的非挠判据。结论为原无挠商中消失，不是完整点必为零，也不给真实指数的 $p$-单位性。原有理点的次数为一，未被本定理排除；Serre 主目标继续开放。
