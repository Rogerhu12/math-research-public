# R1883：原偶单位与两个挠参考迫出的三个固定基Wieferich析取
## 与 R1360 的准确对应

**定位修正（2026-12-04）：本文是 [R1360](R1360-original-equal-index-three-fixed-Wieferich-alternatives.md) 三固定基条件经 R1882 水平公式的独立重证，不是新增算术排除条件。** 原 R1360 的 $A$ 就是本文 $a$；取 $\zeta=\omega$、$\theta_t=(a-\omega t)/(a-\omega^2t)$，有
$
 \frac{a+\omega^2}{a+\omega}=\theta_{-1}^{-1},\qquad
 \frac{2-\omega a}{2-\omega^2a}=\omega^2\theta_2^{-1}.
$
$\delta$ 消根单位且对乘积可加，故两个新写法分别给 $-\delta(\theta_{-1})$、$-\delta(\theta_2)$。对范数一单位，$Q_p^-(\theta)=\overline{(\theta^{p+1}-1)/p}=(p+1)\delta(\theta)$，所以式(4)与 R1360 (TW.1) 完全同一；原文已给两基的乘法独立及所有 Wieferich 边界。本文保留完整水平推导供 R1882 归一交叉核验，不再作为 open 的新增进展。后续从 R1360 已登记的未排分支继续。

2026-12-04，Astra-serre-c6b3cebf-20261204。取 R1795、R1797、R1870 及R1882的同一实际 $(d,c)=(19,3),(43,9),(67,21),(163,231)$，$a=c^2-1$。每列保留自己的充分大 $p\equiv11\bmod12$、在 $\mathbf Q(\sqrt{-d})$ 的惰性、有向实支和原 $B_p(G_d)=Z^p>1$。$K=\mathbf Q(\omega),\ \omega^2+\omega+1=0$，$k=\mathbf F_{p^2}$，$\delta(u)=\overline{(u/[\bar u]-1)/p}$，$\operatorname{Im}z=z-z^p$。所有 $\delta$ 均取固定代数数的真本位值。以 $E:y^2=x^3+1,\ T=(-1,0)$ 和 $K_p=(\nabla_{p-1}x-k_0)/p\bmod p$ 记 R1870 的几何原点函数，整常数 $k_0\equiv B=\binom{(p-1)/2}{(p-2)/3}\ne0$。$K_p$ 只按横坐标写值且在 $\mu_6$ 下不变。

## 1. 两个原参考的完整水平和

对 $r=a,0,2$ 取 $F_r=(x-r)/(x+1)=U_r/U_{-1}$；直接在 R1795 的同一个原分点 $P_p$ 上取值。$F_a=W_cW_{-c}$ 是原正、负有向因子的积。$U_0=1$，$U_2$、$U_{-1}$ 是 R1795 §1 已付的真正六挠、二挠参考。在二处 $U_a,U_2$ 为单位、$v(U_{-1})=-2/3$；在三处 $U_a,U_2,U_{-1}$ 各有共同 $1/2$，$U_0=1$。这些估值对每一个 Cartan 共轭相同，因而相除后的 Cartan 差也在二、三处是单位。在其余好位 R1795 已给 $U_a$ 的非零估值是 $p$ 倍，两个挠参考不碰撞；$d$ 处也无例外。故对两个输入的一切非平凡 Cartan 差，唯一 $p$ 位外的 Hilbert 符号为一。

记 $R_w(a,r)$ 为 $F_a(P_p),F_r([w]P_p)$ 的实际本位 Hilbert 指数。用 $\sigma_\omega-1,\sigma_{\omega^2}-1$ 的同一全球配对得到 $R_\omega-2R_{\omega^2}+R_1=0$。因为 $F_a,F_r$ 均为实函数、复共轭关于唯一 $p$ 位给范数一的生成元变换并反转 $\mu_p$，有 $R_1=0,\ R_{\omega^2}=-R_\omega$，所以 $R_\omega(a,r)=0$。其中 $r=0,2$ 两者各自成立。

对 $K_r=K_p(x=r)$，$K_T=K_p(T)$，$\Delta K=K_a-K_T$，水平驯符号定理给
$$
 \operatorname{Im}\left\{(K_r-K_T)\delta\left(\frac{r-\omega a}{r+\omega}\right)
       -\Delta K\delta\left(\frac{\omega a-r}{\omega a+1}\right)\right\}=0 .
                                                                  \tag{1}
$$
具体地，$f=F_a,g=F_r\circ[\omega]$ 的零分别是 $x=a,\omega^2r$ 的两点，极分别是 $x=-1,-\omega^2$ 的单个二挠，各有重数二。二零组各有同一 $K$ 权；极权同为 $K_T$。在 $\operatorname{Im}\sum K_p\delta((-1)^{mn}f^n/g^m)$ 中由 Weil 互反先减同一常数 $K_T$，再除二，便得 (1)。两相同 $p$ 位中的参数均使用原整数。$r$ 的标记均是真素于 $p$ 的挠提升。$f$ 若按一般水平证明从同还原挠提升变到实际整数 $a$，唯一附项是原点留数 $-\operatorname{Res}K_p Fd\log g$；因四组水平支撑在特征零无碰撞，全部移动零、固定零极贡献正是 (1) 两处真除 $p$ 的 $\delta$。故此处可独立应用同一水平证明，不依赖奇参考或R1882的有向半点和 $D_Q$。

当 $r=0$ 时第一个 $\delta$ 的输入为 $-a$，在 $\mathbf Q_p$，且 $\operatorname{Im}\delta(\omega a)=0$。当 $r=2$ 时 $2+\omega=1-\omega^2$ 与其共轭的比为六次单位根，故 $\operatorname{Im}\delta(2+\omega)=0$。写
$$
  X_a=\operatorname{Im}\delta(a+\omega^2),\qquad
  Y_a=\operatorname{Im}\delta(2-\omega a).
$$
$\omega a+1=\omega(a+\omega^2)$。先用 $r=0$ 的式，再代入 $r=2$ 的式，可得
$$
          \Delta K X_a=0,\qquad
          (\Delta K-K_2+K_T)Y_a=0 .                              \tag{2}
$$

## 2. 六挠与二挠两权的真除 $p$ 差

令 $\alpha=1-\omega$，则 $\ker[\alpha]=\{O,(0,1),(0,-1)\}$ 且
$$
     \sum_{\delta_0\in\ker[\alpha]}x(Z+\delta_0)=\alpha^2 x([\alpha]Z).
$$
对同一复切参数 $z$ 可由双极和首系数得两边相差常数；$O$ 处 $x$ 无常数项，另两点 $x=0$，故真常数零。也可直接用三同源 Vélu 公式。在 $Z=T$ 平移以原 LT 参数作 $\nabla_{p-1}$，因为 $\mathscr L(X)=X+O(X^{p^2})$，这一窗在特征零字面给右边的 $\alpha^{p+1}\nabla_{p-1}x([\alpha]T)$。$[\alpha]T$ 是非零二挠，在 $K_p$ 上与 $T$ 同权；$x(T\pm(0,1))=2$。$\alpha^2=-3\omega$、$12\mid p+1$，给
$$
 \alpha^{p+1}=3^{(p+1)/2},\qquad
 \frac{\alpha^{p+1}-3}{p}\equiv\frac32 q_p(3)\pmod p,\quad
 q_p(3)=\frac{3^{p-1}-1}{p}\bmod p .
$$
后式用 $(3/p)=1$ 后，在 $3^{p-1}-1$ 的乘积分解中另一因子模 $p$ 为二。先减各份实际 $k_0$ 再除 $p$，遂得
$$
             K_2-K_T=\frac{3B}4 q_p(3).                           \tag{3}
$$

## 3. 完全由固定数给出的析取

将 (3) 代 (2) 并乘、相减，利用 $B\ne0$，每一个朝向原 $c$ 都必须满足
$$
 \boxed{\quad q_p(3)\;
      \delta\left(\frac{a+\omega^2}{a+\omega}\right)\;
      \delta\left(\frac{2-\omega a}{2-\omega^2 a}\right)=0.\quad} \tag{4}
$$
换 $\omega$ 为其逆时两个非实因子同时反号。三个基只取决于 $a$；去掉其零极和固定碰撞素数后，(4) 说三个基中至少一个的 $(p^2-1)$ 次幂在该本位是 $1\bmod p^2$。第一个基为 $3$，也可等价用其 $(p-1)$ 次幂。后两个基范数一，亦等价于其 $(p+1)$ 次幂为 $1\bmod p^2$。

(4) 不含 $K_p$、$D_Q$、模 $p$ 可选标记或独立的有向平方根。它使用原完幂的必要条件，并不排除三个固定基的 Wieferich 素数可能在所需的惰性类中仍有任意大的成员；据此尚不能推出全大素数排除。
