# R1834 原四次曲线的全部除 p 周期与显式二项式超同余

**状态：已证明下述全素数公式；四个指定标记的完整非零目标仍开放。**

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1826 的真实四次 $F=1-3Y^2+3Y^4,\ H=F^{-1/2}=\sum h_jY^j,\ H(0)=1$，$p>37,\ p\equiv11\bmod12$。置 $\omega=H\,dY,\ m=(p-1)/2$，$B=\binom{(p-1)/2}{(p-2)/3}\in\mathbf F_p^\times$。有
$$
 \boxed{\quad \beta=-3/B,\qquad \gamma=\beta/2,\qquad
       \alpha=-\beta/3,\qquad
       \overline{h_{p-1}/p}=-1/(2B)=-1/(6\bar h_{p-3}).\quad}        \tag{1}
$$
对一切 $n\ge1$，R1826 的整个被 $p$ 除的槽列为
$$
 \sum_{n\ge1}\overline{h_{pn-1}/p}\,Y^{n-1}
                    =-\frac{1}{2B}(1-6Y^2+3Y^4)H^3.                 \tag{2}
$$
特别若 $z=\int_0^Y H,\ u=\int_0^Y t^2H(t)\,dt$，令
$\Theta=u-z/3+YH/2-Y^3H$，则 R1826 的原 $U$ 满足
$$
 U=M_p H^p+\beta\big([\Theta]_{<p}\big)^p\bmod Y^{q+p-1},
                  \qquad q=p^2,\quad M_p'=F^m,\ 
                         M_p(0)=[Y^p]M_p=0.                          \tag{3}
$$
所有实际倍数槽遂只共用一个有上述二项式真值的非零数。原三行组合与原真实整数位的量词照旧，此处没有从 (3) 单独判定四个指定横坐标处的非零。

## 1　互反直接确定正合项

以 $\mathscr P$ 抽系数 $[Y^{pn-1}]$ 至 $Y^{n-1}$，取原整
$$
 G=F^m,\quad K=(F(Y)^p-F(Y^p))/p,\quad c_p=[Y^{p-1}]G.
$$
R1826 已证 $p\mid c_p$，且 $N=(c_p/p)F-\mathscr P(GK)/2\bmod p$ 为偶四次以下多项式，$NH^3\,dY$ 为 (2) 的待定左边，唯一分解为
$$
 N=\alpha F+\beta(-2Y^2+3Y^4)+\gamma(1-3Y^4),\qquad
 NH^3 dY=(\alpha+\beta Y^2)\omega+
                                 d(\gamma YH-\beta Y^3H).
$$
取 $\lambda=1/\sqrt3\in\mathbf Z_p$, $\delta=\lambda^{p-1}=1+pa$。
$F(\lambda/Y)=F(Y)/(3Y^4)$，$\delta^2=3^{1-p}$。将
$3^pY^{4p}F(\lambda^p/Y^p)=\delta^2 F(Y^p/\delta)$ 展至模 $p^2$，
结合 $G$ 的精确互反，得
$$
 3^{p+m}Y^{6p-2}(GK)(\lambda/Y)
 \equiv GK(Y)+aG(Y)\{Y^p F'(Y^p)-2F(Y^p)\}\pmod p .
$$
两边抽 $Y^{p-1}$ 项，末项因 $\bar c_p=0$ 消失。左系数中的
$3^{p+m}\lambda^{5p-1}\equiv1/3$，因为 $(3/p)=1$。故
$[Y^{5p-1}]GK=3[Y^{p-1}]GK\bmod p$。这给 $[Y^4]N=3N(0)$，
令上式三基分解系数相等即 $\gamma=\beta/2$。

## 2　微分迹及高阶项的整个整格损失

在特征零证明其射影 de Rham 类所在的直线，再把显式降极后的两个系数取剩余。写 $\mathcal E$ 为 $H^2=1/F$ 的光滑射影模型，取开集删 $Y=0,\infty$ 与 $F=0$ 的原像。边界在 $p>37$ 是良约化下不相撞的几何点。用 Monsky–Washnitzer 的弱完备 de Rham 复形并张 $\mathbf Q_p$。在此开集取剩余 Frobenius 的提升
$$
     \phi(Y)=Y^p,\qquad\phi(H)=H^p
          \big(F(Y)^p/F(Y^p)\big)^{1/2},
$$
第二因子取 $1\bmod p$ 的根，故 $\phi(H)^2=1/F(Y^p)$。这是次数 $p$ 的有限提升，有理化后在本开集是 étale。具体地在目标环加入 $y$、$y^p=Y$；$y$ 可逆，$F(y)^p=F(Y)+pK(y)$ 可逆，两侧原对合的支由
$H(y)=G(y)H(Y)(1+pK(y)/F(Y))^{-1/2}$ 唯一恢复。幂级数在弱完备中收敛（$K$ 固定，次数线性增长）。故所加自由基为 $1,y,\ldots,y^{p-1}$，且特征零导数 $p y^{p-1}$ 可逆。

用其**微分迹** $\psi$，即将源微分经 $dY=p y^{p-1}dy$ 写成目标微分的倍数后取域迹。于是 $\psi\phi^*=p$，且
$\psi(y^jdy)$ 仅保留 $j=pa-1$ 时的 $Y^{a-1}dY$。它与微分交换，
在有理系数的上同调上同样有 $\psi\phi^*=p$。有限维 Frobenius 因此可逆，$\psi=p(\phi^*)^{-1}$。使用光滑仿射 MW 的函子性以及良紧化的有理 de Rham 比较。此处删去的原像构成相对正规交叉边界；射影 $H^1$ 注入开集 $H^1$，像为边界留数全零的部分，对应关系及 Frobenius 均保该子空间。可把系数扩到非分歧二次域以作 CM 分解。参见 [Monsky–Washnitzer 函子性、比较与切除，Kedlaya，定理 13.1.11、13.1.14 及引理 13.1.15](https://kskedlaya.org/weil-cohom/Weil-cohom-15.html)；[Kedlaya，2001，§§2–3 的原弱完备 Frobenius 与双曲降极](https://arxiv.org/pdf/math/0105031)。

将 $H(y)$ 的上式整段展开再取微分迹，得特征零等式
$$
   \psi(\omega)=\sum_{k\ge0}p^k\binom{-1/2}{k}
          B_k(Y)H^{2k+1}dY,\qquad B_k=\mathscr P(GK^k).              \tag{4}
$$
$B_k$ 偶且 $\deg B_k\le4k$，因为 $\deg GK^k\le(4k+2)p-2$。
其中 $B_0=c_p$、$B_1=\mathscr P(GK)$。每项均是二类微分：在两个无穷点正则；在分歧平方根参数下 $H^{2k+1}dY$ 系数为偶 Laurent 级数，故无留数。新删的 $Y=0$ 也正则。

下面实付 (4) 在射影基 $[\omega],[Y^2\omega]$ 上降极的全部 $p$ 分母。对 $k\ge2$、$\deg D\le4k$ 的整偶多项式，取奇多项式 $R$ 次数至多三使 $RF'\equiv D\bmod F$；$F,F'$ 的结式在 $p>3$ 是单位，故 $R$ 整。令 $Q=(D-RF')/F$，则
$$
 DH^{2k+1}dY=-\frac2{2k-1}d(RH^{2k-1})
       +\left(Q+\frac2{2k-1}R'\right)H^{2k-1}dY.                   \tag{5}
$$
新分子为偶多项式、度至多 $4(k-1)$。重复至 $k=1$，末三基分解行列式为 $3$，只出现单位分母。因而所得两射影系数和各有理原函数的分母均至多损失
$$
  v_p((2k-1)!!) \le (2k-1)/(p-1)< k-1\quad (k\ge2).
$$
此估计亦证无限归并合法：乘 $p^{k-1}\binom{-1/2}k$ 后，每项所有原函数系数赋值至少 $k-1-(2k-1)/(p-1)$，而其中 $H$ 的最高幂、$\deg_Y$ 均至多 $O(k)$；整理为弱完备的过收敛元，项逐项可微。因此 $[\psi(\omega)/p]$ 的两个系数 $p$ 整，且在这同一特征零射影基上模 $p$ 恰是 $(\alpha,\beta)$。这是先作特征零正常化后保留的整系数。在特征 $p$ 把有 $p$ 阶极的函数的微分径直当射影上同调的零类，不能取代此估计。

## 3　二同源的两个 CM 本征线

$\mathcal E\to E_0:Z^2=x^3+1$ 定给 $x=3Y^2-1,\ Z=3Y/H$。
$\omega_0=dx/(2Z)$ 拉回为 $\omega$，$x\omega_0$ 拉回为
$(3Y^2-1)\omega$。该次数二映射可平移目标以对齐原点；平移在射影一阶上同调作用恒等。两个所列拉回类线性无关并成整个射影 $H^1$，因双向函子迹复合乘二，两个椭圆曲线的射影空间均二维。源为二同源四次曲线，不需假设其有三阶自同构。

在 $E_0$ 上 $j:(x,Z)\mapsto(\zeta_3 x,Z)$ 对两类的本征值分别为 $\zeta_3,\zeta_3^2$。$p\equiv2\bmod3$，特殊纤维的相对 $p$-Frobenius 与 $j$ 的关系为 $\mathrm{Fr}\circ j=j^p\circ\mathrm{Fr}$。在非分歧二次域上线性延拓来自 $\mathbf F_p$ 的 Frobenius 作用；此关系给其作用交换两条线，逆作用亦然。用函子性及原二同源，$(\phi^*)^{-1}[\omega]$ 属 $(3Y^2-1)\omega$ 的直线；由前节 $\psi(\omega)/p$ 正给该类。因此在已付分母的两系数中 $\alpha=-\beta/3$。这一步在真正的有理射影上同调中锁掉潜在的全纯分量。

最后求 $\beta$ 的二项式。$E_0$ 特征 $p$ 上
$$
 \mathcal C(x\,\omega_0)=B\,\omega_0 ,
$$
因为 $x(x^3+1)^m$ 可见的 Cartier 槽只有 $x^{p-1}$，其系数 $B$；常数 $2$ 的逆 Frobenius 不改。源曲线 $\mathcal C(\omega)=0$，$\mathcal C(Y^2\omega)=\bar h_{p-3}\omega$，由 $Y^2F^m dY$ 在 $p-1$ 的槽直接得，$2p-1$ 的奇项为零。原点取值时 $H^p=1+O(Y^{2p})$。二同源交换 Cartier，故 $3\bar h_{p-3}=B$。R1826 的 $\beta\bar h_{p-3}=-1$ 给出 (1)，代三基即得 (2) 及 (3)。这些结论均对每个所列 $p$ 成立，未使用抽样值。

## 4　同一固定准周期的原椭圆 zeta 表达

仍以 $z=\int_0^YH\,dY$ 作切向一的形式变量。另一个真正次数二映射为
$$
 x=Y^{-2}-1,\qquad y=-Y^{-3}/H,\qquad y^2=x^3+1,\qquad dx/(2y)=dz.
$$
它把所给 $Y=0,H=1$ 分支送到原点。定义 $\zeta_{E_0}(z)$ 为满足
$\zeta_{E_0}'(z)=-x(z)$、首项 $z^{-1}$ 且常项为零的奇形式 Laurent 级数；这就是同一不变微分归一的 Weierstrass zeta。直接微分给
$$
 d\!\left(\frac1{YH}\right)=(3Y^2-Y^{-2})H\,dY,
$$
所以
$$
 3u-z=\frac1{YH}-\zeta_{E_0}(z).
$$
两端在原点的常项都是零，两个一阶极准确抵消。因而
$$
 \boxed{\quad
 3\Theta(Y(z))=H(Y)\left(\frac1Y-\frac32Y\right)-\zeta_{E_0}(z).
 \quad}                                                        \tag{6}
$$
这是原固定函数的恒等式，不另选准周期常数。式 (3) 所用的 $<p$ 截断在组合消极后取，不能把式 (6) 两个有极的部分分别任意归一。它把全部一次除 $p$ 槽接回同一个 CM 椭圆函数及已确定的 $\beta$；后续原换标、全部深卷积和共同参考余项仍须按 R1825/R1831 合计。

