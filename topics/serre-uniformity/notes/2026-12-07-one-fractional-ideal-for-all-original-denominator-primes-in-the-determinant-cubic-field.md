# 把任意原分母的全部素位压成一个三次域分式理想

设 $E/\mathbf Q$ 非 CM，$p>37$ 是其异常素数，$p\equiv1\bmod3$，$J=j(E)$ 为非整数有理数。由 R2 写既约分母为 $B^p$。以下常数绝对有效，对原 Cartan 商 $K$、$B$ 的素因子个数及其大小均统一。令 $F=\mathbf Q(\zeta_p)^{\ker\chi}$ 为三次行列式域，其中 $\chi$ 是模 $p$ 本原三次角色，$R,h$ 为其调节子、普通类数。下面由原输入构造 $F$ 中的一个分式理想，其理想类阶 $t$ 整除 $h$。有
$$
 \begin{split}
 1+\log^+|J|
  &\ll p(1+R)\log(2p)
   \bigl(1+t\log B+((1+R)t\log B)^{1/3}\bigr),\\
 1+h(J)&\ll p^2\log^3(2p)\log B+
              p^{7/3}\log^{11/3}(2p)(\log B)^{1/3}.              \tag{1}
 \end{split}
$$
(1)提供原复尖高度对每个实际分母的统一上界，独立于素支撑个数。下面也列出三层比较仅作数值校验；对非整点，[R2065 末段](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 已由 Tate 惯性给更强的两层结论：任意两个计重的原深度 $\ell\ge p$ 使 $\log B\ge p\log(2p-1)$，无需同一商域。整数原点用[三色前稿](2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md)，其界不含 $B$。

## 每个分母素处的同一循环尖阶

沿用前稿的三个真正 Siegel 单位 $U_i$，$\sigma U_i=U_{i+1}$，$E_i=U_i/U_{i+1}$，尖首常数 $\gamma_i,\ G_i=\gamma_i/\gamma_{i+1}\in\mathcal O_F^\times$，归一伯努利阶 $v_i$。$U_i$ 的非整数性只可能来自 $pB$；$p$ 是 $F$ 中唯一的素位，所以所有 $E_i$ 在此仍为单位。令
$$
 w_i=p(v_i-v_{i+1})\in\mathbf Z,\qquad w_0+w_1+w_2=0,\quad
 \max|w_i|\asymp p^3.
$$
最末估计来自前稿的 Jacobi 和。任一 $q\mid B$ 由 R2 有 $q\equiv\pm1\bmod p$，所以 $q\ne p$ 且完全分裂于 $F$。在 $\overline{\mathbf Q}_q$ 上取原 Tate 参数与满标架；可统一使用同一固定 Weil 配对值 $\zeta_p$。它与复尖所用标架的变换具有行列式一：两边都先用原全局代数 $E[p]$ 作识别且都归一到同一 Weil 配对。Tate 二扭仅有标量 $-1$，也不改色。在不同嵌入选择导致行列式改变时，以下计算本身仍只改变三色编号。

具体地，二次型 $A'x^2+B'xy+C'y^2$ 的判别式 $\Delta\ne0$ 固定至平方，$C'\ne0$。令 $\eta$ 为二次号。在非竖直向量作 $z=y/x$，再对 $A'+B'z+C'z^2$ 完成平方，得
$$
 \sum_{z\bmod p}\chi(A'+B'z+C'z^2)
 = \eta(\Delta)\chi(\Delta/4)\chi(C')^{-1}J(\eta,\chi).
$$
这里 $\chi(-1)=1$，$x=0$ 的三次加权和为零。故不同尖标的三色阶 Fourier 系数只相差三次根（即使 $\Delta$ 乘一个平方，$\eta(\Delta)$ 仍不变）。零频为零，另一频是其共轭，因此整个真实阶向量严格只循环移位。在 $q$ 处首常数均为单位，余 Euler 积为单位，而原 Tate 参数的赋值恰 $p\,v_q(B)$。因此可在 $F$ 的 $q$ 上方唯一选一素理想 $\mathfrak q$ 使 $v_{\mathfrak q}(E_i)=w_i v_q(B)$ 对所有 $i$ 同时成立。唯一性只需阶向量非恒定，不需它的三个坐标两两不同。

取 $I=\prod_{q\mid B}\mathfrak q^{v_q(B)}$，$NI=B$。Galois 运输给
$$
 (E_i)=\prod_{j=0}^2(\sigma^j I)^{w_{i-j}}.
$$
对复尖原选 $a=w_1,\ b=-w_0$，置 $W=(E_0/G_0)^a(E_1/G_1)^b$。有
$$
 (W)=\mathfrak a^C,\quad \mathfrak a=\sigma I/\sigma^2 I,\qquad
 |C|=w_0^2+w_0w_1+w_1^2\asymp p^6 .                               \tag{2}
$$
因为三个指数之和为零且第零个恰为零，此式不要求不同 $q$ 预先使用同一个有理素理想标号。$\mathfrak a$ 的分子分母互素且均有绝对范数 $B>1$，故 $W\ne\pm1$。$t$ 是 $\mathfrak a$ 的实际理想类阶，亦整除 $C$。

## 一个小生成元代替随分母变化的对数个数

令 $\Lambda$ 为 $F$ 的普通单位对数格，位于实三维的零和面。其余体积 $\asymp R$，最短向量长 $\asymp\sqrt R$。事实上任一最短向量 $v$ 与 $\sigma v$ 的夹角为 $120$ 度，它们的子格面积 $\asymp\|v\|^2$ 至少为 $\operatorname{covol}\Lambda$，另向不等式是 Minkowski。由二维 Gauss 约化可取真基的两个长度均 $\asymp\sqrt R$、夹角正弦绝对有界离零。后面以 $R+1$ 代 $R$ 可无条件使用固定次数非挠单位的高度下界。

选 $(\beta)=\mathfrak a^t$，其绝对范数一，三维绝对对数向量处于同一零和面。对任意整数 $Q\ge1$，把 $\Lambda$ 的基平行四边形按基座标分成 $Q^2$ 个小格，比较 $0,\log|\beta|,\ldots,Q^2\log|\beta|$ 的剩余。得 $1\le k\le Q^2$ 及普通单位 $e$，使 $\alpha=e\beta^k$ 满足
$$
 (\alpha)=\mathfrak a^{kt},\qquad
 \max_j |\log|\sigma^j\alpha||\ll\sqrt{1+R}/Q,\quad
 {kt\log B\over3}\le h(\alpha)\ll kt\log B+\sqrt{1+R}/Q .
$$
下界用互素分母的真实有限位贡献。取
$Q=\max(1,\lfloor(\sqrt{1+R}/(t\log B))^{1/3}\rfloor)$。写 $H_3=\max(1,h(\alpha^2))$、$d=kt$，则
$$
 H_3\ll 1+t\log B+((1+R)t\log B)^{1/3},\quad H_3\gg d\log B,\quad
 d\ll p^{O(1)} .
$$
最后一界来自 $hR\ll p\log^2(2p)$ 和 $B\ge2$。与 $B$ 的因数分解长度无关。

## 归一系数的三对数下界

取 $T=-\log|q_\infty|$。若 $T\ll p\log(2p)$ 已足。由前稿真实尖积及 $a(v_0-v_1)+b(v_1-v_2)=0$，
$$
 \big|\log|W|\big|\ll p^6 e^{-T/p},\qquad
 \max_j\big|\log|\sigma^j W|\big|\ll p^5(T+\log(2p)).
$$
由(2)，$W^d/\alpha^C$ 是普通单位。用上述二维基的单位 $e_1,e_2$ 写出
$$
 \Lambda_0=2d\log|W|=m_1\log(e_1^2)+m_2\log(e_2^2)+C\log(\alpha^2)\ne0 .
$$
所有对数在指定的实嵌入上取。令 $H_j=\max(1,h(e_j^2))$，真约化基与反演界给
$$
 H_1H_2\ll1+R,\qquad
 \max_{i=1,2}|m_i|H_i\ll d p^5(T+\log(2p))+|C|H_3 .
$$
使用 [Bugeaud《$B'$》定理1.1式(1.4)](https://arxiv.org/pdf/2209.00275#page=2) 的归一参数 $B''=\max(3,|C|,\max_{i\le2}|m_i|H_i/H_3)$。最后一个系数 $C\ne0$，由 $H_3\gg d\log B$，
$$
 B''\ll p^{O(1)}(1+T/\log B).
$$
即使某个 $m_i=0$，相应单位也可删去。这条下界结合首项给
$$
 T/p\ll (1+R)H_3\{\log(2p)+\log^+(T/\log B)\}.
$$
因 $H_3/\log B\ll p^{O(1)}$ 及 $R\ll p^{O(1)}$，除去 $(1+R)H_3$ 后可吸收未知量的对数，得到 $T\ll p(1+R)H_3\log(2p)$。这一步消除了 $\log\log B$。最后用 $t\le h$、$hR\ll p\log^2(2p)$ 与 $R\gg1$ 得(1)，并有 $h(J)=p\log B+\log^+|J|$。若有三层 $\ell\ge p$，在 [R1838](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 中仅取这三层，真实扩域次数至多八，故 $1+h(J)\gg p^3$。将 $\log B\le c p/\log^3(2p)$ 代入(1)，第二项是 $o(p^3)$，第一项常数可由 $c$ 选够小，得到这个较弱的三层数值校验。此深度范围已由前述局部整除涵盖；新上界(1)约束的是独立的无穷位。