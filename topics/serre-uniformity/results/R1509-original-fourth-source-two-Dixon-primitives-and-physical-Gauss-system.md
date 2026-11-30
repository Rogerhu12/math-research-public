# R1509　原第四端的两个 Dixon 原函数、无自由常数的半步和同一物理 Gauss 系统

2026-11-30；Astra-serre-24b8836b-20261126。**已证明原第四端半步的两个指定Dixon原函数、全域pth歧义消除及原实际多项式的一阶可逆运输。** 最后Beta投影非零仍待；全文纸证。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\rho=2^{2k},\ \rho^3=4$。以下式子在几何常数域上证明，并保持原物理标记。R1372 §3 的
$$
 L(z)={}_2F_1(-N,k;2k+1;z)=\sum_{j=0}^N l_jz^j,\quad X=(\theta+1/3)^2-z(\theta+7/6)(\theta+1/6),
 \quad \theta=z\partial_z
$$
给实际唯一的次数 $<N$ 多项式 $f=SF$，满足
$$
 (2\theta+1)(X-1/9)f=-\theta L/(12A_G),\qquad A_G\ne0 .
$$
这里 $2k=1/3,\ k=1/6$ 在底域成立。写
$$
 D_L(z)=\sum_{j=0}^N\frac{l_jz^j}{2j+1},\qquad
 g_X=(X-1/9)f=\frac{D_L-L}{24A_G}.                              \tag{1}
$$
分母最大 $2N+1<p$；零次项相消。R1372 已给 (1) 的逐系数原源，本篇确定 $D_L$ 在原有向盖上的两个物理椭圆原函数，严格去除可能的非恒定 $p$ 次项，并给后续实际多项式 $f$ 的可逆一阶运输。

## 一、两条有界微分的完整分部

沿 R1504、R1507 使用
$$
 b^3=(1+y)/2,\quad s^3=(1-y)/2,\quad W^2=y,\quad
 z=\frac{(y-1)(y+3)^3}{16y^3},\quad
 C_1=(b/W)^p,\quad C_2=(s^2/W)^p .
$$
在此标记 $z=B(2H)$ 而非 $B(H)$。另添 $r^2=(y-1)(y+3)$，取 $S=(y+3)r/(4W^3)$，故 $S^2=z$。在函数域内
$$
 L=4C_1 bW/(y+3)-2\rho C_2 W/(s(y+3)),\qquad
 W\,dS/(y+3)= (y-3)^2\,dy/(8y^2r).
$$
前式是 R1507 的两支完整 tetrahedral 公式，后式由
$2\,\partial_y\log S=(y-3)^2/[y(y-1)(y+3)]$ 得。因此设
$$
 \nu_1=\frac{b(y-3)^2}{y^2r}\,dy,\qquad
 \nu_2=\frac{(y-3)^2}{s y^2r}\,dy,\qquad
 L\,dS=C_1\nu_1/2-\rho C_2\nu_2/4.
$$
在同一个标准 $E_\beta:Y^2=1+4x^3,\ \omega_\beta=3dx/Y$ 上取两个真实点
$$
 P_1=\left(-\frac1{\rho b^2},\frac r{1+y}\right),\qquad
 P_2=\left(-\frac{\rho}{2s},\frac r{1-y}\right).
$$
各自代入 $Y^2$ 即核方程。写 $\omega_i=P_i^*\omega_\beta$，并令 $v_1=r/2,\ v_1^2=b^6-1$。直接计算得
$$
 \nu_1=d(3br/y)-6\,db/v_1=d(3br/y)-\rho\omega_1,\qquad
 \nu_2=d(3r/(sy))+2\,dy/(sr)=d(3r/(sy))-(4/\rho)\omega_2.       \tag{2}
$$
为核两剩余项，把 $C=(y-1)(y+3)$ 写成 $r^2$。对 $d(br R)$ 除去 $b\,dy/r$ 后的算子为
$C\partial_y+4(y+1)/3-4/(3(y+1))$，对 $d(r R/s)$ 除去 $dy/(sr)$ 则为 $C\partial_y+2y/3$。代 $R=3/y$，第一结果是 $(1-3/y)^2+4/(y+1)$，第二结果是 $(1-3/y)^2-2$。再以 $dy=6b^2db=-6s^2ds$ 校正两椭圆尺度，得 (2)。

## 二、在固定属一曲线上消除全部 $p$ 次歧义

取同一 $E_\beta$ 的规范函数
$$
 \tau(x,Y)=3xY\sum_{j=0}^N e_j x^{3j},\qquad
 e_0=1,\qquad e_j/e_{j-1}=-2(6j-1)/(3j+1)\quad(1\le j\le N).
$$
各比均为单位。除 $d\tau$ 以 $\omega_\beta$，对 $T=x^3$ 的算子为
$(1+10T)+3T(1+4T)\partial_T$；第 $N+1=k$ 槽的分子 $6k-1=p$，故 $d\tau=\omega_\beta$。$\tau$ 在 $O$ 有且仅有一个 $6N+5=p$ 阶极，两点 $(0,\pm1)$ 皆取零。经 $x=-U/\gamma,\ Y=V/v_0$，$3dx/Y=-6v_0\,\omega_0/\gamma$，其中 $\omega_0=dU/(2V)$。所以
$\tau=-6v_0\Psi/(\gamma\delta)$：原 $d\Psi=\delta\omega_0$ 有同一唯一 $p$ 阶极、$Q$ 值零，两原函数差为 $p$ 次，其根在 $L(O)$ 中，故常值及该差均零。此 $\Psi$ 是原 R1380 的 Dixon 函数。因 $\gamma^3=-4v_0^2$，同一比例亦为 $3\gamma^2/(2v_0\delta)$。

现有完整有理函数恒等式
$$
 \boxed{\quad S D_L(z)=\frac{3r}{2y}\left(C_1b-\frac{\rho C_2}{2s}\right)
                   -\frac{\rho}{2}C_1\tau(P_1)+C_2\tau(P_2).\quad}        \tag{3}
$$
确由 $d(S D_L)=L\,dS$ 和 (2) 可知左右差 $T_0$ 导数为零。余下的域与极界不可略去。两三次甲板分别乘 $b,s$ 以 $\zeta_3$，保持其他根；它们独立，因为 $y=-1$ 与 $y=1$ 处的三次分歧不同，两个独立二次扩张（$y,\,(y-1)(y+3)$）与九次扩张不交。右侧每项在两三次作用下不变，例如 $C_1\tau(P_1)$ 的 $b$ 权为 $p-2$，$C_2\tau(P_2)$ 的 $s$ 权为 $2p-1$，均是三的倍数。两边在 $r$ 或 $W$ 单独反号时均反号。所以差在 $E_*:R^2=y(y-1)(y+3),\ R=rW$ 的函数域内。此光滑属一曲线在 $0,1,-3,\infty$ 各二重分歧，其函数域中导数的核正为 $p$ 次幂。写 $T_0=H^p$。

于 $y=0$ 按 $E_*$ 的分歧尺度，$S$ 极阶三、$z$ 极阶六，左端极阶至多 $6N+3=p-2$。右边有理项极阶至多 $p+2$，两个 $P_i$ 均有限，$\tau$ 项至多 $p$。以上可先在共同盖取有理估值再限制到 $E_*$；总界 $p+2<2p$ 足够。在 $y=-1$ 处 $r,W,s$ 皆为单位；$x_1,Y_1$ 在 $b$ 参数的极阶为 $2,3$，故 $\tau(P_1)$ 的至多 $p$ 阶极由 $C_1$ 消尽。在 $y=1$ 处按 $s$ 的有理阶，$x_2,Y_2$ 极阶为 $1,3/2$，$\tau(P_2)$ 极阶至多 $p/2$，由 $s^{2p}$ 消尽；$r/s$ 亦正则。在 $y=-3$ 以及其他有限点均正则。

于 $\infty$，以 $y$ 计，$b,s$ 的增长阶为 $1/3,\ W$ 为 $1/2,\ r$ 为一。左端增长至多 $N+1/2$。右边 $C_1 b$ 与 $C_2/s$ 分别至多 $y^{-p/6+1/3}$ 与 $y^{p/6-1/3}$；$Y_1,Y_2$ 有限，$\tau(P_i)=O(x_i)$ 随 $x_i\to0$，其两项同样不超过后一上界。换 $E_*$ 的二重分歧尺度，极阶至多 $\max(2N+1,(p-2)/3)<p$。因而 $H$ 唯一可能的极是 $y=0$ 上的单极。属一曲线在一个指定点的 $L(P)$ 只有常数；再用反号可知 $H=0$，证完 (3)。该证明也覆盖两项单独在原坐标有极的标记，不能在清极前逐项赋值。

## 三、原第二阶段的可逆运输与两个物理参数

为避免与盖坐标 $s$ 混，记数 $\alpha=1/6,\ c=2/3$。在 $z$ 上取
$$
 H_C=z(1-z)\partial_z^2+(c-(2\alpha+1)z)\partial_z-\alpha^2,\quad
 H_X=(X-1/9)/z ,
$$
$$
 \mathcal B=(1-z)\partial_z-\alpha,\qquad
 \mathcal J=z(1-z)\partial_z+c-\alpha z .
$$
这里 $H_X$ 的一阶系数是 $c+1-(2\alpha+2)z$，零阶为 $-\alpha(\alpha+1)$。在整个函数域上逐乘得
$$
 \mathcal J\mathcal B=(1-z)H_C-1/12,\qquad
 \mathcal B\mathcal J=(1-z)H_X-1/12.                               \tag{4}
$$
例如第一式常项与 $(1-z)H_C$ 之差为 $-\alpha(c-\alpha)=-1/12$，两式二阶首系数均为 $z(1-z)^2$。设 $K=(1-z)g_X/z$。因 $g_X(0)=0$，它是次数至多 $N$ 且 $K(1)=0$ 的实际多项式。令 $q=\mathcal J f$，则 (4) 给
$$
 (1-z)H_C q=\mathcal J K,\qquad f=12(K-\mathcal Bq).                \tag{5}
$$
$\deg q\le N$；取唯一与 $\deg f<N$ 相容的解。反之任一满足该次数边界及 (5) 的 $q$ 都给原 $f$：$ \mathcal J[12(K-\mathcal Bq)]=q$，继而 (4) 还原 $H_X f=g_X/z$。$X-1/9$ 从次数 $<N$ 单射，由其逐最高项升次因子 $-(j+\alpha)(j+\alpha+1)\ne0,\ j<N$ 得，故无自由边界解。

令 $u=1/z$，在特征 $p$ 用整数幂 $q=z^{-k}Y(u)$。确切有
$$
 z H_C[z^{-k}Y(1/z)]=-z^{-k}\mathcal D_uY(1/z),\quad
 \mathcal D_u=u(1-u)\partial_u^2+(1-5u/3)\partial_u-1/12.         \tag{6}
$$
这是把 $\theta_z$ 换为 $-\theta_u-k$ 后在 $\theta(\theta+c-1)-z(\theta+\alpha)^2$ 中逐项得到。此 $Y=u^{-k}q(1/u)$ 是只含 $-k-N,\ldots,-k$ 的 Laurent 多项式。由此 (5) 真读为 $\mathcal D_uY=-z^{k+1}\mathcal J K/(1-z)$；$K(1)=0$ 与 $\mathcal J$ 的导数首项含 $1-z$，使此源在 $z=1$ 正则。原首端上 $\deg g=N,\ \mathcal D_u g=-(2/9)b_N^G u^N$ 的有限首漏项仍在，不能把 $g$ 作为该方程的无源水平解。

(6) 是 R1484 的原物理族 $E_u:Y_f^2=X_f^3-3(1-u)X_f+(1-u)(2-u)$ 的 Gauss 算子，保留 R1484 的微分规范：正规 cusp 周期为 $(1-u)^{-1/6}{}_2F_1(1/6,1/2;1;u)$，所以从 (6) 的 Gauss 未规一坐标到此物理周期须乘 $(1-u)^{-1/6}$。$u=1/z$ 时同一 $j=6912(u-1)/u^2=6912z(1-z)$；与 R1486 的物理坐标恰为 $u=b_{\rm target}^{-3},\ b_{\rm target}^3=z=B(2H)$，用的是已付 Weierstrass 扭标架。原 (1372.3) 对 $SH$ 的另一个算子在 $z$ 自身处作用，两处的原曲线参数由 (6) 明确区分。(3–6) 确定原 $f$ 的新物理非齐次输入；尚未判定其在最后 $SH$ 和实际 Beta 泛函中的投影。

**来源。** R1372 §§2–4 的原有限输入及次数，R1376 的共同四次盖，R1380/R1495 的 Dixon 标记，R1484/1486 的物理 Gauss 规范，R1504/1507 的有向三挠与 $[2]$ 真实输入。全篇纸证。
