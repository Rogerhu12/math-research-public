# 奇阶行列式轨与 Lehmer 五次素导子上的原首层

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>37$ 为原非裂 Cartan 正规化子异常素数，$D=|\operatorname{disc}K|$ 为原二次商域判别式。令 $d\ge3$ 为固定奇数，$d\mid p-1$。记 $F\subset\mathbf Q(\zeta_p)$ 为唯一次数 $d$ 的子域，$h_F,R_F$ 为其普通类数及调节子。充分大的 $p$ 上有
$$
1+h(J)\ll_d p(1+R_F)\log(2p)
 \ll_d p\log(2p)+p^{(d+1)/2}\log^d(2p)/h_F. \tag{1}
$$
常数与原 $K,J$ 无关。Bajolet–Sha 定理 1.1 在同一 $d$ 给 $O_d(p^{6d+5}\log^2p)$；$d=3$ 的 (1) 已是 R2069。这里给出全部固定奇 $d$ 的降秩和首项证明，并在 $d=5$ 得到新的孤立原素数推论。 [Bajolet–Sha 原文](https://arxiv.org/pdf/1203.1187)；[R2069](../results/R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md)。

## 奇数个真实行列式轨

选定阶 $d$ 的角色 $\chi:\mathbf F_p^\times\to\langle\zeta\rangle$。它为偶角色，$F$ 全实。给原线性 Cartan 取标架，将其范数形式写作各向异性的 $Q(x,y)$。在真实满标记纤维定义
$$
 O_i=\{(x,y)\ne(0,0):\chi(Q(x,y))=\zeta^i\},\quad
 U_i=\prod_{(x,y)\in O_i} g_{(x/p,y/p)}^{12p},
 \qquad E_i=U_i/U_{i+1}.
$$
指数模 $d$。Cartan 内外元分别使 $Q$ 乘以行列式和负行列式，两个乘子在 $\chi$ 下相同。Siegel 函数的满级变换律给 $U_i\in F$ 且可取 $\sigma U_i=U_{i+1}$。非 $p$ 处的整性由 $J$ 整及 Siegel 函数和其逆的整式性质给出。$p$ 在 $F$ 唯一素处全分歧，所以共轭 $U_i$ 的 $p$ 赋值相等，$E_i$ 是普通单位。 [Bilu–Parent，§4.1](https://arxiv.org/pdf/0907.3306)。

令 $q=\exp(2\pi i\tau)$，$L=-\log|q|$，$\tau$ 取标准基本域，$1+h(J)\asymp1+L$。对 $L>100p\log(2p)$ 使用同一满标架上的尖展开
$$
 U_i=\gamma_i q^{v_i}\{1+O(p^3e^{-L/p})\},\qquad
 v_i=6p\sum_{(x,y)\in O_i}B_2(\{x/p\}),\quad
 \gamma_i=\prod_{\chi(Cy^2)=\zeta^i}(1-\zeta_p^y)^{12p},
 \qquad C=Q(0,1)\ne0.                                      \tag{2}
$$
$p v_i$ 是整数。每个向量的相位为 $\zeta_p^{6xy}$；$\ker\chi$ 内有平方不为一的标量使整个 $O_i$ 不变，故相位积为一。所有剩余 Euler 因子的首深度至少 $1/p$，总误差如 (2)。由于 $2$ 在 $\mathbf Z/d$ 可逆，$\gamma_i$ 每个恰有 $(p-1)/d$ 因子，并均属于同一 $F$，在 $p$ 的赋值相同。故 $G_i=\gamma_i/\gamma_{i+1}$ 也是普通单位。其各嵌入的绝对对数皆为 $O(p^2\log(2p))$。无需假设 $\gamma_i$ 的循环标号与 $U_i$ 一致。

对 $1\le m<d$，令 $\psi=\chi^m$。有 $\psi,\psi^2$ 非平凡，且 $\psi$ 不为二次号；这里允许 $d$ 为合数。固定 $x\ne0$ 用 $y=xz$，完成平方并用 $B_2$ 的绝对收敛傅里叶级数，得
$$
\left|\sum_i\zeta^{mi}v_i\right|
=6p\left|\sum_z\psi(Q(1,z))\right|
 \left|\sum_{x\ne0}\psi^2(x)B_2(x/p)\right|\asymp p^2.     \tag{3}
$$
第一和是模一常数乘二次号与 $\psi$ 的 Jacobi 和，其模为 $\sqrt p$；第二和的模是 $\sqrt p\,|L(2,\bar\psi^2)|/\pi^2$。$x=0$ 的贡献为零。常值频率 $\sum_i v_i=0$ 由 Bernoulli 分布关系给出，故也有 $|v_i|\ll_d p^2$。

择 $i$ 使 $v_i-v_{i+1}\ne0$。设 $a=p(v_{i+1}-v_{i+2})$，$b=-p(v_i-v_{i+1})$，$M_0=\max(|a|,|b|)\ll_d p^3$。单位
$$
 W=(E_i/G_i)^a(E_{i+1}/G_{i+1})^b
$$
满足 $|W-1|\ll_d M_0p^3e^{-L/p}$。若 $W=1$，对等式施全部 $\sigma^j$，左侧 $E$ 按真实标号移位。$c_j=a(v_{i+j}-v_{i+j+1})+b(v_{i+j+1}-v_{i+j+2})$ 的一次循环 Fourier 系数之模为 $|1-\zeta|\,|a+b\zeta^{\pm1}|\,|\sum\zeta^kv_k|\gg_d M_0p^2$；因 $\zeta$ 非实，实数 $a,b$ 无抵消到零的可能。故有一项 $|c_j|\gg_d M_0p^2$。所有 $G$ 侧共轭及 $E$ 侧的尖首系数绝对对数均为 $O(M_0p^2\log(2p))$，(2) 给 $L\ll_d\log(2p)$。在 $W\ne1$ 支，$W$ 在所取嵌入为正且接近一。

## 全实单位格

在 $r=d-1$ 维实超平面，将普通单位模扭用全对数嵌入。取实现逐次极小量的 $r$ 个独立向量，原像记 $\epsilon_j$。由 Minkowski 第二定理及 Hadamard 不等式，长度乘积 $\ll_d R_F$，所生子格指数 $I\ll_d1$，基逆作用的第 $j$ 行范数 $\ll_d\|\log|\epsilon_j|\|^{-1}$。固定次数非挠单位的高度有正下界，故逆矩阵范数 $\ll_d1$，并有 $\prod_j\max(1,h(\epsilon_j))\ll_d 1+R_F$。于是
$$
 W^{2I}=\prod_j(\epsilon_j^2)^{n_j},\qquad
 \max_j|n_j|\ll_d M_0p^2(L+\log(2p)).
$$
这里用了 $W$ 的各共轭由 (2) 得到的界。Baker–Wüstholz 对固定次数和至多 $d-1$ 个正实代数数的非零对数线性形式给
$$
 L/p\ll_d\log(2p)+(1+R_F)\log\{2+p^5(L+\log(2p))\}.       \tag{4}
$$
零系数可删。所有系数为零会使正实 $W=1$，此前已处理。导子判别式公式给 $|\operatorname{disc}F|=p^{d-1}$；解析类数公式和非主 Dirichlet 角色在 $1$ 的 $O(\log(2p))$ 界给 $h_FR_F\ll_d p^{(d-1)/2}\log^{d-1}(2p)$。因此 $\log(2+R_F)\ll_d\log(2p)$，在 (4) 将 $L$ 除以 $p(1+R_F)$ 即得 (1)。 [Baker–Wüstholz 线性形式原文](https://doi.org/10.1515/crll.1993.442.19)。

## 五次行列式及 Lehmer 素导子的孤立首层

$d=5$ 时，每个充分大的 $p\equiv1\bmod5$ 的原整数点满足 $h(J)\ll p^3\log^5(2p)$。若有真实 $p^2$ 层，或另一 $\ell\ge p$ 在相同 $K$ 异常，R2065 的原两层比较（选择 $P=p^2$ 或 $P=p\ell$；签名余因子至多 $144$）给 $D\gg p^2/\log^{14}(2p)$：当 $D\le p^2$ 用 $1+h(J)\gg p^4/(\sqrt D\log^2(2D))$，其余 $D$ 直接满足。即使两层有不同原商域，R1838 对任意四层的 $P\ge p^4$ 及 $d_T\le16$ 与 (1) 冲突，所以一条原曲线在所有 $\ell\ge p$ 的深度之和至多三。[R2065，(2)、(8)–(10)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)；[R1838，§1](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)。

若素数本身还有形状
$$
 p=t^4+5t^3+15t^2+25t+25,\qquad t\in\mathbf Z ,
$$
则上述 $F$ 正是 Emma Lehmer 的循环五次域。其五个共轭单位为同一整首一多项式的根，该式常项 $1$ 且所有系数 $O(1+|t|^4)=O(p)$：可直接用 Darmon §1 式(1)及其次页的 Gaussian period 等式识别为所取 $F$ 的五个不同元素。根界给每个单位及其逆各共轭绝对对数 $O(\log(2p))$。五次素阶循环群在单位对数格张量 $\mathbf Q$ 上为四维有理不可约表示：范数使固定部为零，$\Phi_5$ 次数四。取任一根，其单位非挠，故其共轭中有四个独立，子格体积即给 $R_F\ll\log^4(2p)$。无需确定基本单位指数。[Darmon 原文 §1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/03.Lehmer/lehmer.pdf)；[Spearman–Williams 原文 §1](https://www.numdam.org/item/10.5802/jtnb.443.pdf)。

于是对这种素数的每一原整数点，
$$
 1+h(J)\ll p\log^5(2p),\qquad
 |\operatorname{disc}K|\gg p^2/\log^{14}(2p).
$$
第二式分别在 $D\le p^2$ 用 R2065(2)、在 $D>p^2$ 直接得到。特别，给定 $\varepsilon>0$，若 $D\le p^{2-\varepsilon}$，这些形状上的所有充分大原首层都排除，包括孤立的一枚 $p$ 和所有类数一原 $K$。对全部 $D$，R1838 在任意两层上已经要求 $1+h(J)\gg p^2$，故 $p$ 只有一层，同一曲线不能再有任何另一枚 $\ell\ge p$。$t\equiv-1,1\bmod24$ 分别给素值的同余类 $11,23\bmod24$，其中并无 $p\equiv1\bmod3$ 或 $p\equiv1\bmod8$ 的要求。推论没有使用多项式取无穷多个素值的假设，且保留 $J$ 整的范围。
