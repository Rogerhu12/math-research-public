# 变化原立方类、任意平方分母与四维同导子中央值

2026-12-07，Astra-serre-272e3495-20261206。[九倍立方的原四维一阶矩](2026-12-07-the-positive-quartic-ring-class-average-for-original-nine-times-a-cube.md) 的绝对值筛在变化母曲线上仍有一致余量。下文给出所需的统一对角下界、行筛常数与真正原点应用。

**定理。** 固定 $0<\gamma<1-1/\sqrt2$。设非 CM 的 $E/\mathbf Q$ 有异常素数 $p\equiv2\bmod3$，原非裂正规化子二次域 $K=\mathbf Q(\sqrt{-d})$，$d\in\{7,19,43,67,163\}$。写 $J=j(E)=a u^3$，$a>0$ 是正无立方因子整数，$u\in\mathbf Q^\times$ 可带负号。既约分母是平方，含分母一。令 $R=\prod_{q\ge5,\ q\mid a}q$。若
$$
    3\mid a\quad\text{或}\quad a\bmod9\notin\{1,-1\},\qquad
    R\,2^{\omega(p+1)}\le(\log p)^\gamma,
    \tag{1}
$$
则 $p$ 有只依 $\gamma$ 的绝对上界。实际正三导子分类等价于排去 $3\nmid a,\ a\equiv\pm1\bmod9$。没有对分母、$u$ 或分子的高度上界假设。该结论是对随 $p$ 变化的原 $a$ 的同步界。

## 1. 同一个实际角色及变化的母曲线

充分大时 $p\nmid6a$。R2 排去 $p$ 属于原分母，故 $v_pJ\in3\mathbf Z$，R66 与 R2027 给原惯性旋转满 $N=p+1$。写 $\lambda$ 为原忠实旋转，$\delta=\chi_{J-1728}|_{G_K}$。在 $q\nmid2p$ 的潜好处，$\lambda^3\delta$ 在惯性平凡，理由见引稿 §1。若 $q\mid\operatorname{den}J$，潜乘 Tate 惯性在射影上平凡（射影非裂正规化子阶素于 $p$）；分母赋值偶，又使 $\delta$ 在奇 $q$ 未歧。二处若为潜乘，$\lambda$ 的惯性仍平凡，否则沿用有限惯性循环像的三次幂至多二阶。于是仍有
$$
 \lambda^3\delta=\chi_b|_{G_K}\,\chi,\qquad
 b\in\{1,-1,2,-2\},\quad \operatorname{ord}(\chi)=N/3 ,
$$
其中 $\chi$ 是仅在 $p$ 有导子的真正环类特征。$p\equiv5\bmod12$ 时 $1728$ 普通而原点超奇，故 $\delta_p$ 在单位平凡；$p\equiv11\bmod12$ 时真单位指数 $3$ 至多加 $N/2$，不改精确阶。$q=d$ 既不整除 $a$ 也不整除原分母：原 $\varepsilon_K$ 在该奇素分歧，迫 $v_q(J-1728)>0$ 为奇，因 $q\ge5$ 得 $v_q J=0$。[Zywina, *On the surjectivity of mod $\ell$ representations associated to elliptic curves*, Lemma 2.2(i) 与其前奇素集合的定义](https://arxiv.org/pdf/1508.07661#page=5)。

母曲线 $f$ 为 $y^2=x^3+b^3a^{-2}$ 的有理新形式，等式按有理六次幂解释（R2020 的 $-27$ 用天然三同源消去）。它仍有 CM 域 $M=\mathbf Q(\sqrt{-3})$；对 $r=1,3,9$ 整轨上的原四维 $L$ 函数等于 $L(f/K,\chi^r,s)$。$q\ge5$ 整除 $a$ 时整短式的常项赋值为二或四，缺陷三，导子指数二。在二处 CM 从未歧 $M_2$ 诱导，导子指数偶且绝对有界（有理二进六次幂类有限）。三处把常项记为 $B$，将其赋值减至 $0,\ldots,5$。若 $v_3(a)=2$，则 $v_3 B=2$，Tate 型 IV、导子指数五。若 $v_3(a)=1$，则 $v_3B=4$，$v_3\Delta=11$；Tate 算法在三重根后测试的二次式 $Y^2-\overline{B/3^4}$ 有不同根，故 IV$^*$ 有七个几何分量，导子指数五。若 $3\nmid a$，则 $B\equiv\pm a^{-2}\bmod9$；在 (1) 中它是模九的 $\pm4$ 或 $\pm7$，平移 $x$ 到模三的三重根后新 $a_6$ 恰有三赋值一。故为 II，$v_3\Delta=3$、一个几何分量、导子指数三。所有情形 $N_f\asymp R^2$，$(N_f,d)=1$，三导子指数奇，其余偶。$\chi_K(-N_f)=+1$。引稿中 $p$ 处两个 Gauss 因子与其余未歧扭的检验不变。

## 2. 对变化无穷型 Hecke 特征的统一估计

取酉 CM 角色 $\psi$，$\nu=\psi^2$。在 $M$ 以及必要时沿范数基变到固定 $KM$，$\nu,\nu^2$ 无穷型固定且非零，有限解析导子为 $(2R)^{O(1)}$。用固定次数 Hecke 函数方程、右开半平面绝对收敛和 Phragmén–Lindelöf 凸性，即有对每个 $\epsilon>0$，$1\le\sigma\le2$，
$$
 |L(\sigma,\nu)|+|L'(\sigma,\nu)|+|L(\sigma,\nu^2)|
   \ll_\epsilon (2R)^\epsilon .
 \tag{2}
$$
导数由半径为充分小固定 $\epsilon'$ 的 Cauchy 圆给出，把凸性指数吃入 $\epsilon$。删 $2,3$、$R$ 与 $p$ 的局部因子，可在 (2) 中以更小的 $\epsilon$ 起步：$R$ 处分母与分子至多 $\prod_{q\mid R}(1-1/q)^{-O(1)}$，$p$ 单独给 $O(1)$（导数 $O(\log p/p)$）。这里及下面 $R=1$ 时所有界取固定常数。

此外对每个 $\epsilon>0$ 有 $|L(1,\nu)|\gg_\epsilon(2R)^{-\epsilon}$，不需可能出现例外零的实二号下界。证明时在正实 $\sigma>1$ 对删掉相同有限 Euler 因子的三个函数用 $3+4\cos t+\cos(2t)\ge0$：
$$
 \zeta_M^{(S)}(\sigma)^3
 |L^{(S)}(\sigma,\nu)|^4 |L^{(S)}(\sigma,\nu^2)|\ge1 .
$$
令 $\sigma=1+(2R)^{-h}$，$\zeta_M^{(S)}(\sigma)\ll(2R)^h$，再用 (2) 的任意小 $e>0$ 得 $|L^{(S)}(\sigma,\nu)|\gg_e(2R)^{-(3h+e)/4}$。由 (2) 导数，从 $\sigma$ 到 $1$ 损失 $\ll_e(2R)^{-h+e}$，取 $5e<h$，然后 $h$ 任意小即证；有界 $R$ 用非实 Hecke $L(1)$ 非零。实际 CM 对称平方的有理 $L(1)$ 是正值：$\operatorname{Sym}^2 f=\chi_M\boxplus\mathrm{AI}_M\nu$，酉 Euler 因子在实 $\sigma>1$ 合并共轭为正。另两个固定非主 $L(1,\chi_K),L(1,\chi_M)$ 删 $q\mid R$ 的界和逆界均 $\ll_\epsilon(2R)^\epsilon$。故真正两轴主项满足
$$
 C_{f,K}\left(1-a_d(f)/(d+1)\right)
               \gg_\epsilon (2R)^{-\epsilon};
$$
此处是删掉全坏素的 $C_{f,K}$，$|a_d|\le2\sqrt d$ 对全部母一致。由于 $R\le(\log p)^\gamma$，这是 $(\log p)^{-o(1)}$ 级下界。保留 $p$ Euler 因子或删去它们只相差 $1+O(1/p)$。

## 3. 一阶矩中的全部误差

引稿 §2 的 Euler 恒等式中将 $S$ 取为全部坏素及 $p$。在有导子的 $q\ge5$ 上，$K$ 未歧，基变仍没有惯性不变量，$\chi$ 未歧，故真局部因子恰是一。二处若母好，须保留该真局部因子；此时将 $2$ 从 $S$ 移出即可。好素二的有限例外在下文 Euler 筛仅改变绝对常数。$W_p$ 小变量界因删坏素多出至多 $\prod_{q\mid N_f}(1+1/q)$（容斥项的 $k^{-1}$ 保留）；各快速下降界相同。平方根 AFE 长度 $dN_f p^2\asymp (Rp)^2$，故范数半径是 $O(Rp)$。大于 $p^2$ 的尾由固定任意次下降一致可忽略。大斜线 (6) 的留数上界为 $A^\epsilon R^\epsilon A^{-1/2}$；挪到固定小负实部的余项多出 $(2R)^{O(1)}(A/p^2)^{c}$，因 $A\ll_K p$ 一致幂小。两条主轴的余项也幂小。设 $\tau=\log(2^{\omega(N)})/\log\log p\le\gamma$，仍取固定 $2\gamma<u<2$ 分割，其余轴的两个小量是负对数幂乘 $(\log p)^{o(1)}$，可压过上述统一正下界。

为使第四节行筛的 CM 素系数界对 $R$ 一致，取 $p^{1/10}\le Z\ll p^2$，$\sigma=1+1/\log Z$。$q\le Z$ 的 $q^{-1}$ 改为 $q^{-\sigma}$，因 $\lambda^2\le4$ 损失 $O(1)$，由素数 Chebyshev 界分部求和即可。非负总和可补齐所有 $q$。在两域皆裂的素数上照旧有 $|\lambda(q)|^2=2+2\Re\psi(\mathfrak q)^2$；取 $KM$ 的固定 Dedekind $\zeta$ 及 $\nu\circ N_{KM/M}$ 的 Euler 对数，二次以上素幂及非一次剩余度素理想贡献 $O(1)$，删坏素多出 $O(\log\log(3R))$。得到
$$
 \sum_{q\le Z}\frac{(1+\chi_K(q))|\lambda(q)|^2}q
   \le \log\log Z+O_\epsilon(1)+O(\log\log(3R))+\epsilon\log(2R).
$$
这一步只需 (2) 对基变 Hecke 角色的**上**界。$\epsilon$ 可先任意小，误差为 $o(\log\log p)$，素数的 CM 惰性支撑仍固定。Cauchy 的损失仍恰为 $(\log p)^{-1+1/\sqrt2+o(1)}$。Henriot 用的乘法函数均 $\le\tau$，常数对 $a$ 不变。若原二进全行都偶而 $f$ 在二好，则将原二的真权留在 $F_y$，直接用 Henriot Theorem 5 或 Corollary 2（其好素积本来只取 $q>\deg Q_y$，该定理本身不假无固定素因子）。故同一结论含此情形。坏素积乘 $R$ 的支撑至多把 $(\log\log p)^{O(1)}$ 改变常数。

因而在半径 $H$ 的轴外壳上，真总上界在引稿中只需把 $(1+H^2/p^2)^{-3}$ 替为 $(1+H^2/(Rp)^2)^{-3}$，其余为 $(H/p)(\log p)^{-1+1/\sqrt2+o(1)}$。所有壳相加花 $O(R)$，整个指定轨的 Ramanujan 绝对权至多 $27\cdot2^{\omega(N)}$。故轴外总额至多
$$
    R\,2^{\omega(N)}(\log p)^{-1+1/\sqrt2+o(1)} .
$$
由 (1) 这是负对数幂，严格小于正主项。对三阶 $N/(N,3r)$，$r=1,3,9$，每个整轨有一份非零中央值。相同 $A(H)$ 的真 MW 轨于是全零，R2027 在原共同 $p$ 盘给出矛盾。这个结论同时容许变化 $a$ 与任意大的平方分母，未给一般奇赋值分母或超过 (1) 的全素数界。
