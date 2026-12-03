# R1821：原角的单个有理留数与真实平方 Frobenius 的整精度

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

2026-12-04，Astra-serre-c6b3cebf-20261204。已证明以下等式。沿[R1817](R1817-original-square-Frobenius-Dwork-Cartier-remainder-and-arithmetic-digit.md)中的同指标 $r=p$、四个 $c,d$、原实标记与全部前提。目标是保住每个 $L_{q+i-1}+T_i$ 的校准总值，并在一个有理函数中处理其原 LT 前缀，不另选整数位。

## 1. 精度不随所挑的角更换

令 $\Phi(Y)=[-p]^*Y$ 为原四次曲线的特征零函数。它因原二张对合与 $[-p]$ 交换而在 $\mathbf Q(Y)$。在 $Y=0$ 有整正式展开，$\Phi\equiv Y^q\bmod p$，$\Phi'(0)=-p$。取
$$
       \widetilde S=(Y^q-\Phi(Y))/p,\qquad
       K=\widetilde S/Y,\qquad S=\widetilde S\bmod p=-\Xi_Y.
$$
$\widetilde S$ 是一份真实的有理函数并在原盘系数整，$K(0)=1$。令 $F=X(Y)/Y$ 为原 LT 单位。以下两个精度同时成立：
$$
  F\equiv K\pmod {p^2,\;Y^{q}},\qquad
  F\equiv K\pmod {p,\;Y^{q+p-1}} .                                  \tag{1}
$$
此处模 $(p^2,Y^q)$ 表示第 $0,\ldots,q-1$ 个系数各自模 $p^2$。原共轭 $X(\Phi(Y))=X(Y)^q-pX(Y)$ 字面给
$$
 F=K F(\Phi(Y))+
                 \frac{Y^{q-1}}p\{F(Y)^q-F(\Phi(Y))\}.              \tag{2}
$$
因 $F=1+O(Y^2)$，$\Phi=Y^q+pB(Y)$，$B$ 整且零常项，$F(\Phi)\equiv1\bmod(p^2,Y^q)$；纯模 $p$ 则到 $Y^{2q}$ 前恒为一。括号常数严格零，故 (2) 的末项从 $Y^q$ 起不妨碍第一同余。又 $F(Y)^q\equiv F(Y^p)^p\bmod p^2$，右侧常数后一切次数至少 $2p$，且 $F(\Phi)\equiv1\bmod(p^2,Y^p)$。所以 (2) 的整末项在模 $p$ 时到 $Y^{q+p-2}$ 仍为零，证第二同余。未给 $\Phi$ 中的 $p^2$ 系数擅作零。

因此
$$
 A=\overline{p^{-1}\log(F(Y)^p/F(Y^p))}
   \equiv \frac{\Psi_S}{S^p}\pmod{Y^q},\qquad
 \Psi_S=\overline{\frac{\widetilde S(Y)^p-\widetilde S(Y^p)}p}.       \tag{3}
$$
分式是 $Y$ 的有理函数的剩余，原点的 $S^p$ 在分子中已可除，宜先在单位 $K$ 处计算：$\Psi_S/S^p=(K^p-K(Y^p))/(pK(Y^p))\bmod p$，故 (1) 足付 (3)。把整数有理函数作约化可在 $p$ 的 Gauss 赋值环中进行。$\Phi$ 有好约化 $Y^q$，从椭圆曲线良模型下降的 $Y$ 函数域即给这个 Gauss 位的整数性，$\widetilde S$ 属其赋值环。给定有理数系数，若整 Taylor 展开一致且其剩余有非零首项，则这一剩余等同于 Gauss 剩余在原点的局部展开；本处也可用规范化 $\Phi=A/B$ 的原点邻域良模型，$B(0)$ 为单位。后一良性可由 $[-p]$ 及 $Y$ 到 $\mathbf P^1$ 的对合商在好约化上构成的态射得到，特纤在 $0$ 有有限像。因而 (3) 在原盘与有理函数的解释一致。它包括第一角需要的第 $q-1$ 项，不再另有一个任选边界值。

事实上 $S$ 与 $\Psi_S$ 均为剩余**多项式**。在任一几何有限 $Y$ 值的良模型局部环，$\Phi$ 的剩余为 $Y^q$，故无极且差可整除 $p$。同一事实应用于 $Y^p$ 的有限像即付 $\widetilde S(Y^p)$；它与 $\widetilde S(Y)^p$ 模 $p$ 特纤相等，在该局部环中再次可除 $p$。若下降后的有理函数有有限极则其曲线原像也有极，矛盾。这亦覆盖 $Y$ 的分歧点。R1803 给 $\deg S\le2q-1$，$S(0)=0,S'(0)=1$；$S'=P_0(Y)^{(q-1)/2}$ 由前篇 $P=H^q S$、$dP=H\,dY$ 直接得。本证明不用对 $\Psi_S$ 的次数作统一常数假设。

## 2. 两个深项的同一个原点

对 $2\le i\le p$，$N=q+i-1$。Lagrange 公式先在特征零给
$$
       [X^N]\log(1-bY)=-\frac bN[Y^{N-1}]
                                \frac{F(Y)^{-N}}{1-bY}.
$$
这里 $b$ 可取原整提升，$N\bmod p=i-1\ne0$；$F^{-q}\equiv1\pmod{p,Y^{2q}}$，因为 $F-1$ 至少二阶。$N-1\le q+p-2$，故 (1) 给
$$
       L_{q+i-1}(b)=\frac{1}{i-1}
                  \operatorname{Res}_{0}Y^{-q} S^{1-i}\eta_b.
$$
前篇 (8) 的 $T_i=\operatorname{Res}_0 X(Y)^{-pi}A\eta_b$ 中，只需 $A$ 到 $pi-1\le q-1$；$X^{-pi}$ 的单位部分只需 $F\bmod p$ 并取 $p$ 次幂。由 (1)、(3) 得
$$
       T_i(b)=\operatorname{Res}_{0} S^{-p(i+1)}\Psi_S\eta_b
             =\operatorname{Res}_0 S^{-i-1}\mathcal C_Y(\Psi_S\eta_b).
$$
末式在有理剩余参数，$\eta_b=-b\,dY/(1-bY)$，绝对 Cartier 的开根保该值。$T_1$ 用同一后一公式 $i=1$ 单独取出。故
$$
  \boxed{\ L_{q+i-1}+T_i=\operatorname{Res}_{Y=0}
    \left\{\frac{Y^{-q}S^{1-i}}{i-1}\eta_b+
                      S^{-i-1}\mathcal C_Y(\Psi_S\eta_b)\right\}.       \tag{4}
$$
普通原角以 $t_b f'_i(b)$ 加 (4) 的 $\Delta_i$，首角以 $(1-\rho(b))t_b$ 加 $i=p$ 的 (4) 扣 $T_1$ 后的 $\Delta_1$。$b$ 与 $1$ 共用同一 $S,\Psi_S$，$t_b$ 始终为固定整数 $c$ 的 Teich 第二位。如此把两个高项的所有所需系数换成 $\mathbf F_p(Y)$ 中一个真正有理微分在指定根 $Y=0$ 的留数；只需同一实际 $\Phi$ 模 $p^3$，不再使用任意整局部延拓。

(4) 涉及次数可随 $p$ 增长的 $S$，其非零根并未全部识别为同源核。迹或全域留数和会同时包括那些根的局部贡献；$S'$ 的有限零点只有 $P_0$ 的四个根，并不消去 $S^{-i-1}$ 在其它 $S=0$ 点的极。本文未从该有理化得到跨素数的有界次数证书，也未断定其他根的留数自动相消。

## 3. 无穷点、固定有向点与其余单根的数目

$\deg S=2q-1$，因为 $S'=P_0^{(q-1)/2}$ 的次数是 $2q-2$ 而已有上界。还可令 $\deg\Psi_S\le3pq$。确 $\Phi$ 是在 $\mathbf Z_p$ 上良约化的次数 $q$ 自映射 $\mathbf P^1\to\mathbf P^1$：光滑椭圆模型的 $[-p]$ 与二张对合交换，$p>3$ 时对合商是光滑的 $Y$ 直线，群态射在商上下降；特纤为 $Y^q$。因此可取相对原始的同次齐次坐标对，特纤无公共零点，在 $Y$ 仿射片写 $\Phi=(Y^q+pB_0)/(1+pB_1)$，$\deg B_i\le q$。$\widetilde S=(Y^qB_1-B_0)/(1+pB_1)$ 模 $p^2$ 是次数至多 $3q$ 的整多项式。代 (3) 即得所称界。$\mathcal C(\Psi_S\eta_b)$ 除 $Y=1/b$ 的简单分式外，多项式系数次数至多 $3q-1$。所以 (4) 的两项对 $i\ge2$ 都在 $\infty$ 正则，单独的 $T_1$ 对应的微分也在那里正则。

若 $S(1/b)\ne0$，写 $w=1/b$，则 (4) 中微分在 $w$ 的全部留数为
$$
          \frac{w^{-q} S(w)^{1-i}}{i-1}
               +S(w)^{-i-1}\Psi_S(w)^{1/p}.
$$
尚余 $S^{-1}(0)$ 的其它留数；$S(w)=0$ 时两种来源必须在同一局部展开里计算，参考 $w=1$ 就属此类。$S'$ 的四个不同根的导数零阶均为 $h=(q-1)/2$。若某个这样的根是 $S$ 的重根，重数 $m$ 要么 $p\nmid m$ 且 $m=h+1$，要么 $p\mid m$ 且 $m\le h$，故后者至多 $(q-p)/2$；若不是根则以零计。其它根均为单根。四重数若全为 $h+1$ 总计 $2q+2>2q-1$，故至少一处重数至多 $(q-p)/2$。由次数可知在四个固定分歧点之外至少有 $(p-5)/2$ 个不同单根，其中含 $0$。因而使全部这些根有界不会是有效的跨素数归约；它们在 (4) 的留数是否共同抵消是另一个问题。
