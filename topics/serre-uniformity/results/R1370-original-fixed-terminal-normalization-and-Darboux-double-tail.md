# R1370　原 Racah 非齐次系数的固定末值、指定 Darboux 邻行和双尾配对

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 设 $p=6k-1=6N+5>37,\ N=k-1,\ M=2k-1,\ m=3k-1$。R1294、R1296 的实际输入系数为
$$
 g_j=(5/6)_j/(4/3)_j,\quad b_j=(1/2)_j/j!,\quad H_{-1}=0,\quad
 (j+1/3)H_j-(j-1/6)H_{j-1}=-b_j/(6j+1).
$$
记 $V_j=(1/3)_j(1/2)_j(1/6)_j/[j!(5/6)_j(7/6)_j]$。上式除以齐次行即 $H_j/g_j=-3\sum_{i=0}^j V_i$。R1352.8 已识别这段前缀，R1358.2–4 保留了自由的齐次倍数，使 $H-hG$ 严格降次。本篇确定这个 $h$ 的无条件固定值，并在 R1358 的同一指定终端系数 $p_j$ 与源分量 $f_j$ 上付出简单的单步式、邻行单位及完整的两个尾和。以下 $H_j$ 指 Newton 系数，$H(s_*)$ 才是标记点读数。

## 1. 原 $H_N$ 的固定值

令 $A(z)=\sum_{j=0}^N g_j z^j$，直接逐项有
$$
 6z(1-z)A'+(2-5z)A=2 .
$$
在 $x^2=1-z$ 上写 $F=x A(z)$，于是 $(3z\partial_z+1)F=1/x$。式 (1365.1) 的同一椭圆平方低项是以下多项式，恒等式本身不需要 $e=0$：
$$
 B(z)=B_E(108z)=-\frac{(1-z)A(z)^2+g_N^2z^M}{108},\qquad
 B_j=[z^j]B=-\frac{g_j}{54(3j+2)}\quad(0\le j\le N),\quad \deg B=N . \tag{1370.1}
$$
确实最高次 $M=2N+1$ 抵消，且 $(3z\partial_z+2)F^2=2A$，$3M+2=p$。减最高项后这段以内的系数全由微分式确定；$3j+2$ 在 $0\le j<M$ 为单位。

取真正的短多项式原函数 $I_b(x)=\int_0^x B(1-t^2)\,dt$，每个分母至多 $2N+1<p$。为读 $I_b(1)$，原函数
$P(x)=(1-x^2)(xA(1-x^2))^3$ 满足 $P'=-2x^2 A(1-x^2)^2$，由 $\partial_z(zF^3)=F^2/x$ 得到。其次数恰为 $p$，最高系数 $\ell=(-1)^{3N+1}g_N^3$，且 $P(1)=P(0)=0$。因此规范次数 $<p$ 的积分应使用 $P-\ell x^p$，给
$2\int_0^1 x^2 A(1-x^2)^2dx=\ell$；该被积式次数 $4N+2<p-1$。另一项
$\int_0^1(1-x^2)^Mdx=M!/(3/2)_M$ 可先在有理数上分部再约化，$2M+1<p$。结合 $g_N=(-1)^NN!(2k)!/m!$ 及 $(3/2)_M=- (m-1)!/N!$ 得
$$
 I_b(1)=-\frac{1}{216}\{\ell+2g_N^2 M!/(3/2)_M\}
       =\frac{g_N^2 N!M!}{216m!}(2k+2m)\ne0.                    \tag{1370.2}
$$
这里 $2k+2m=-2/3$。两个原项分别来自最高 $p$ 次幂补偿和 (1370.1) 的 $z^M$，不可将其任一省去。

$I_b$ 是奇多项式。置
$$
 J(z)=\frac{I_b(x)/x-I_b(1)(1-z)^m}{z},\qquad x^2=1-z .
$$
在 $z=0$ 分子为零，所以 $J$ 为次数 $m-1$ 的多项式；$I_b(x)/x$ 在 $z$ 中次数至多 $N$。对 $xzJ=I_b(x)-I_b(1)x^p$ 取 $x$ 导数得
$$
 [-2z(1-z)\partial_z+3z-2]J=B .
$$
令 $J_i=[z^i]J$，由第 $0,\ldots,N$ 行、$J_{-1}=0$，
$$
 \frac{J_i}{b_{i+1}}=\frac1{108}\sum_{r=0}^i t_r,\qquad
 t_r=g_r\,\frac{(2/3)_r r!}{(5/3)_r(3/2)_r}.
$$
这是将 $-2(i+1)J_i+(2i+1)J_{i-1}=B_i$ 除以 $b_{i+1}$ 的相邻乘积。另一方面在 $i=N$，$I_b(x)/x$ 对分子第 $N+1$ 次项无贡献，$(1-z)^m$ 的该系数为 $b_{N+1}$，故 $\sum t_r=-108 I_b(1)$。反序 $t_{N-i}/t_N=V_i$：其相邻比为 $(i+1/3)(i+1/2)(i+1/6)/[(i+1)(i+5/6)(i+7/6)]$，首项一。又 $t_N=2g_N N!/[m(3/2)_N]$，$(3/2)_N=(-1)^N(m-1)!/M!$。代回 (1370.2) 得
$$
 \boxed{\quad
 \sum_{i=0}^N V_i=(-1)^N g_N/6,\qquad
 H_N=(-1)^{N+1}g_N^2/2,\qquad
 h=H_N/g_N=-1/(2\binom mN).\quad}                               \tag{1370.3}
$$

沿 R1358 的原 $\Omega=CG,\ Y=C(H-hG),\ s_i=i+1/2$，其 $i=N$ 的端点式为
$(2N+1)Y(s_N)=-(N+1/6)(N+1/3)(H(N)-hG(N))$。在整数 $N=-5/6$，原 Newton 基除常项外全零，故 $G(N)=1,\ H(N)=-3$；同式对 $G$ 给 $\Omega(s_N)=1/2$。因此以 R1358.6 的实际增量 $t_n^{\rm arm}$ 书写，整个整臂的降次规范为
$$
 \frac{Y(s_i)}{\Omega(s_i)}=-3-h-\sum_{n=i+1}^N t_n^{\rm arm}
 \qquad(0\le i\le N).
$$
这里 $t_n^{\rm arm}$ 与本节系数 $t_r$ 含义不同。

## 2. 原终端系数的单步式及其倒数第二行

取 $a=5/6,\ c=1/3,\ s_*=1/4,\ P_i^u(s)=(u+s)_i(u-s)_i$。R1358 的实际终端系数 $p_j=(C^{-1}P_j^a)(s_*)$ 满足
$$
 y_j:=\frac{p_j}{j!(7/6)_j}=2\,4^{-j}[t^j](1+t)^{2j+1}I_N(t),
 \qquad
 I_N(t)=\sum_{i=0}^N\binom Ni\frac{t^i}{2i+1} .
$$
注意 $p_j$ 指指定评价的这一族数，与 R1365 中 $P(T)$ 的最高系数 $p_N$ 是不同对象。作为生成函数取 $z=4t/(1+t)^2,\ x=(1-t)/(1+t)$、$x(0)=1$；令
$Y_0(z)=2(1+t)^2I_N(t)/(1-t)=4I_N(t)/[x(1+x)]$。由 $dz/z=(1-t)dt/[t(1+t)]$ 得 $[z^j]Y_0=y_j$ 对 $0\le j\le N$。由于 $(2\theta_t+1)I_N=(1+t)^N,\ \theta_t=x\theta_z$，完整求导得到
$$
 [2(1-z)\theta_z+1-2z]Y_0=2\left(\frac{1+x}{2}\right)^{-k}.
$$
右边的一半等于 $(1+t)^k$，其 $z^j$ 系数是
$$
 \ell_j=4^{-j}\frac{k}{2j+k}\binom{2j+k}{j}.
$$
在 $j>0$ 可用 $t=z(1+t)^2/4$ 的 Lagrange 留数一次取系数，$j=0$ 直接为一。$0\le j\le N$ 时 $2j+k\le3k-2<p$，故 $\ell_j$ 均为单位。逐项有
$$
 \boxed{\quad(2j+1)y_j-2j\,y_{j-1}=2\ell_j,\qquad
  y_j=\frac{2j!}{(3/2)_j}\sum_{i=0}^j b_i\ell_i .\quad}         \tag{1370.4}
$$
原第一端 $e=\xi\gamma p_N$（$\xi,\gamma$ 为 R1358.2、.4 的单位）给出 $e=0$ 恰当且仅当 $\sum_0^N b_i\ell_i=0$。取 $j=N$，
$$
  e=0\quad\Longrightarrow\quad
  p_{N-1}=-(N-1)!(7/6)_{N-1}\ell_N/N\ne0 .                      \tag{1370.5}
$$
这是同一指定终端族的相邻行，使用真实非齐次项 $\ell_N$。

## 3. 原强迫分量的单尾及同端配对

由 R1358，$A_G=G(1/3)\ne0,\ F=-D_cG/(12A_G)=\sum_{j<N}f_jP_j^c$，其中 $D_c$ 为原半步差分。$D_cP_i^a=-iP_{i-1}^{c+1}$。将 $P_{i-1}^{c+1}$ 展入 $P_j^c$ 时，两参数之差为一，因此 R1358 的有限换基公式给出的系数准确为
$(i-1)!(5/3+j)_{i-1-j}/j!$。把 $G=\sum g_iP_i^a/[(7/6)_i i!(2i+1)]$ 代入，使用 $(5/3)_{i-1}=(3/2)(2/3)_i$，得
$$
 f_j=\frac{\sum_{i=j+1}^N d_i}{8A_G\,j!(5/3)_j},\qquad
 d_i=\frac{(5/6)_i(2/3)_i}{(4/3)_i(7/6)_i(2i+1)}
 \qquad(0\le j<N).                                                \tag{1370.6}
$$
尤其 $f_{N-1}\ne0$。R1358 的 $\eta=-6v u_* a_0\kappa 4^N g_N(2N+1)/(\alpha\delta^2)$ 为实际第四端单位。将 (1370.4)、(1370.6) 代入 $K_4=\eta\sum_{j<N}f_jp_j/(j-N)$；仅在原 $e=0$ 时以相反号的右尾替换第一端前缀，给
$$
 \boxed{\quad K_4=-\frac{\eta}{4A_G}\sum_{j=0}^{N-1}
 \frac{(7/6)_j\, j!}{(5/3)_j(3/2)_j(j-N)}
 \left(\sum_{i=j+1}^Nd_i\right)
 \left(\sum_{i=j+1}^Nb_i\ell_i\right) .\quad}                    \tag{1370.7}
$$
原两段从同一真实末端取和，$j-N$ 从未跨过零。该末端 $j=N-1$ 的整项为确定单位。

两尾的反序亦锁住实际来源。由 R1296.5 的原格值，以及 $\ell_i=(k/2)_i((k+1)/2)_i/[(k+1)_i i!]$，有
$$
 \frac{d_{N-i}}{d_N}=\frac{G(1/3+i)}{A_G(3i+1)},\qquad
 \frac{b_{N-i}\ell_{N-i}}{b_N\ell_N}
  =\frac{(2/3)_i(5/6)_i^2}{(4/3)_i(5/4)_i(7/4)_i}
  \qquad(0\le i\le N).
$$
每式用反序 Pochhammer 与首值核定。第二式是 R1236.1 的真 Cauchy 分子乘 $(i!)^2/[(5/4)_i(7/4)_i]$，故仍带其显示的四分之一移位。两尾的多个项可相消；(1370.3)、(1370.5) 的固定单位没有支付 (1370.7) 的全和非零。全文为纸面证明。

## 原来源

- [R1294：两原 Fourier 读数与 Newton 系数](R1294-original-two-Fourier-jets-on-one-Catalan-row.md)；[R1296：原 Racah 格值及半步强迫](R1296-original-Racah-half-step-derivative-and-forcing-at-the-marked-zero.md)。
- [R1352：同一非齐次前缀](R1352-original-full-reciprocal-Cauchy-product-and-derivative-endpoint.md)；[R1358：原 Darboux 因式和指定终端行](R1358-original-Darboux-factors-and-terminal-Green-row.md)。
- [R1365：商椭圆的实际平方低项](R1365-original-weighted-trace-and-Hermite-terminal-prefix.md)；[R1236：原 Cauchy 分子的完整系数](R1236-original-marked-jet-separated-triangular-source.md)。
