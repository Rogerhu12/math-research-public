

# R295 续：原 S 的指定惰性极与 Cartier 读者

接 [原固定CM投影续卷](R295-original-fixed-cm-projection-and-oriented-hecke-readers.md) §§39–40，保同一原S、标号与通常全Sha目标。


## 41. 原惰性 q-log 的指定最高极与真实野字符提升

### 41.1 固定输入、同一分支与逐系数恒等式

接§§39–40，固定原高斯数据 $b,\Phi$、标号 CM 点 $A$、微分及全部 tame 算子；不更换原 $S$ 或物理有限字符。设 $p\equiv11\pmod {12}$，去掉这些固定数据的有限坏素。沿同一 fine tame 模曲线 $X$ 写

$$
\Delta_p=\frac{h_{p+1}^{-}-h_{p+1}^{+}}p,\qquad
\mathcal L_p=\frac{p^2-1}{p\sqrt b}
 \sum_{x\ {\rm p\text{-}unit}}\Phi(x)
 \log_p(x/\bar x)\,q^{Nx/b}.
$$

前式是整模形式，后式是§40的实际原 $q$-范数极限。固定 cusp 参数与宽度，$\theta=q\,d/dq$ 对实际指数 $Nx/b$ 相乘，不以整数指数替换物理指数。对 $p$ 单位 $z$，$z/\bar z$ 的剩余范数为一，所以 $(z/\bar z)^{p+1}\in1+p\mathcal O_{K_p}$，并且

$$
\frac{z^{p+1}-\bar z^{p+1}}p
 \equiv Nz\,\frac{p+1}p\log_p(z/\bar z)\pmod p.
$$

这里先用 $\exp(v)-1\equiv v\pmod {p^2}$，再用 $\bar z^{p+1}\equiv Nz\pmod p$。非单位项在 $\bar\Delta_p$ 中为零。保留行列式 $b$ 后逐项得到

$$
\bar\Delta_p=\kappa_p\,\theta\bar{\mathcal L}_p,\qquad
\kappa_p=\frac{(b/p)}{p-1}\in\mathbb F_p^\times .
\tag{41.1}
$$

因子来自 $b^{-(p-1)/2}(p+1)/(p^2-1)$，故不是可随意丢弃的常数。$(b/p)$ 对固定有理 $p$ 单位 $b$ 取 Legendre 值。

### 41.2 原 q-log 的有理延拓

令 $H$ 为 weight $p-1$ 的 Hasse 截面，固定 Tate 框下 $H(q)=1$。fine level 下其超奇异零点均简单。记 $D_k$ 为 Serre 导数，定义对有理截面同样有效的

$$
\Theta_k(f)=H D_kf-\frac{k}{p-1}fD_{p-1}H.
\tag{41.2}
$$

两项中的 quasimodular 部分抵消，故此为 weight $k+p+1$ 的真截面；其 $q$ 展开是 $\theta f$。定义

$$
F_p=\kappa_p^{-1}H^{-(p+1)}\Theta^{p-2}\bar\Delta_p.
\tag{41.3}
$$

分子 weight 为 $p^2$，所以 $F_p$ 是原 $X$ 上 weight one 的有理截面。原 $\mathcal L_p$ 只有 $p$ 单位指数，故 $\theta^{p-1}\bar{\mathcal L}_p=\bar{\mathcal L}_p$；(41.1)–(41.3)给

$$
q(F_p)=\bar{\mathcal L}_p,\qquad
\Theta_1F_p=\kappa_p^{-1}\bar\Delta_p .
\tag{41.4}
$$

第二式由同一分支的 $q$ 展开原则成立。这里证明的是同一原 $q$-log 的有理延拓，并未给出§40已排除的通用连续跨超奇异读者。在此前 DLR 普通变形确已识别的射线上，(41.3)也就是该实际普通函数降模后的有理延拓，不能把另一 Hecke 等型混入。

### 41.3 只有两种允许的极阶，原门就是指定点的最大极

设 $P$ 为几何超奇异点。由 (41.3)，$F_p$ 在 $P$ 的极阶至多 $p+1$。迭代 (41.2)时权为

$$
k_j=p+2+j(p+1)\equiv 2+j\pmod p,\qquad0\le j\le p-3.
$$

在 $H=0$ 处首项消失，而 $\prod_{j=0}^{p-3}(2+j)=-1$。于是精确地有

$$
(H^{p+1}F_p)(P)=
 -\kappa_p^{-1}\bigl(D_{p-1}H(P)\bigr)^{p-2}
 \bar\Delta_p(P).
\tag{41.5}
$$

$D_{p-1}H(P)\ne0$，因为 Kodaira–Spencer 将其识别为 Hasse 简单局部方程的微分，框变化只乘非零单位。

还须控制较小极。选 $\omega$ 的局部基 $e$，以 $h=H/e^{p-1}$ 为局参。若 $F_p/e$ 的极阶为 $t>0$，则 (41.2)的首极系数为同一 KS 单位乘 $(1-t)$；其余项较高。由于 $\Theta_1F_p$ 全纯，$t\equiv1\pmod p$。结合 $t\le p+1$，可能的极阶恰只剩

$$
t=1\quad\hbox{或}\quad t=p+1.
\tag{41.6}
$$

对原标号 $A$，因 $12\mid p+1$，§39的原整个截面识别与正支零给

$$
\Delta_p(A)=
 c_G\,34^{-(p+1)/2}\frac{(p+1)!}{p}\,s_{p+1}.
\tag{41.7}
$$

固定例外外前面系数是单位。因此

$$
F_p\text{ 在原 }A\text{ 有精确 }p+1\text{ 阶极}
\iff s_{p+1}\in\mathbb Z_p^\times .
\tag{41.8}
$$

右侧由原 R303(29)足以推出通常 full $\Sha(E_{17}/\mathbb Q)[p^\infty]$ 有限。必须保留原标号、原有限平均及原微分；在其他超奇异点出现最大极，或整个 $F_p$ 非零，都不支付 (41.8)。

### 41.4 同一原 q-log 的真实 wild weight-one 实现

令 $\delta^2=-3$。对远离 $p$ 的主理想 $\mathfrak a=(z)$，定义

$$
e_p(\mathfrak a)=
 \frac{(z/\bar z)^{p+1}-1}{p\delta}\pmod p
 \in\mathbb F_p .
\tag{41.9}
$$

$6\mid p+1$ 使其与生成元的根单位选择无关。共轭将分子的一阶项取负，除以 $\delta$ 后落在 $\mathbb F_p$；主单位的一阶乘法给加法，且有理单位取零。该字符由模 $p^2$ 数据决定；$z=1+p\delta$ 时值为 $2$，所以其导子恰为 $p^2\mathcal O_K$。因此

$$
\chi_p=\zeta_p^{\,e_p}
$$

是真实的 $p$ 阶反圆分 Hecke 字符。

对原 weight-one theta 表示的每个固定有限字符分量 $\mathcal A$，$\theta(\mathcal A\chi_p)$ 是真实尖点形式：wild pro-$p$ 上 $\chi_p$ 与其共轭 $\chi_p^{-1}$ 不同。$K_p/\mathbb Q_p$ 未分歧二次，故其有理 $p$ 导子指数为 $4$。两项均用同一个 $p$ 外理想支撑；于是

$$
\frac{\theta(\mathcal A\chi_p)-\theta(\mathcal A)^{[p]}}
 {\zeta_p-1}\pmod{\zeta_p-1}
 =
 \sum_{\mathfrak a}\mathcal A(\mathfrak a)e_p(\mathfrak a)q^{N\mathfrak a}.
\tag{41.10}
$$

这里 $(\zeta^j-1)/(\zeta-1)\equiv j$，没有更换 character 或使用任意 wild $L$ 值。又

$$
e_p(\mathfrak a)\equiv
 \frac{p+1}{p\delta}\log_p(z/\bar z)\pmod p.
$$

所以 primitive $q$-log
$(p^2-1)p^{-1}\sum\mathcal A(\mathfrak a)\log_p(z/\bar z)q^{N\mathfrak a}$
恰为 (41.10)的 $(p-1)\delta$ 倍。施以原固定有限字符分解、全部 tame 算子及 $b^{-1/2}$，正好恢复 (41.3)的同一个 $F_p$。

这给出了原指定最大极门的真实模 $p$ 算术实现；尚未证明它在无穷多个 $p$ 处非零，更未把一般 wild theta 的非零移作原 $J'_S(0)$ 非零。

原典：N. M. Katz, *p-adic properties of modular schemes and modular forms* (1973), Lecture Notes in Mathematics 350, pp. 69–190, §§1.6、2.0–2.1 及 Appendix 3，
<https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf>；原 full-Sha 充分门仍为 R303(29)。本节全部为手工推导，无新增数学执行。
