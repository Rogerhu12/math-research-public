# R1234：原第四 jet 的高半 Cauchy 桥与完整齐次伴随

日期：2026-11-28。**已证明。** 本文用 [R1194](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md) (HA.17)–(HA.23) 的同一实际谱 companion 与 [R1232](R1232-original-finite-Cauchy-source-and-last-moment-reflection.md) 的完整有理函数。以下均为有限域中的纸面推导。

## 1. 全长加权 Cauchy 函数在原网格上的确切值

取素数 $p=6N+5\ge41$，$k=N+1$、$\ell=2N+1$。在 $\mathbf F_p$ 中，$N=-5/6$、$k=1/6$、$\ell=-2/3$。设
$$
u_j=\frac{(2/3)_j(1/6)_j(1/2)_j}{(4/3)_j(j!)^2},\qquad
P_0=\frac{N!(4/3)_N}{\ell!},\qquad Q(t)=(2t+1)(6t+1).
$$
$P_0$ 是 R1232 的 $P(0)$。原 HA.17 中的 $f$ 与这次的全长函数分别是
$$
f(x)=\sum_{j=0}^N\frac{Q(j)u_j}{x-k-j},\qquad
f_{\rm all}(x)=\sum_{j=0}^{\ell}\frac{Q(j)u_j}{x-k-j}.
$$
令 $t=x-k$。因为 $Q(t)-Q(j)=(t-j)(12t+12j+8)$，R1232.6–7 的 $\sum_0^\ell u_j=0$、$\sum_0^\ell j u_j=-1/P_0$ 给
$$
f_{\rm all}(x)=Q(t)F_{\rm all}(t)+12/P_0,\qquad
F_{\rm all}(t)=-\frac{1}{P_0}\frac{(t+1)_N(t+4/3)_N}{t^{\underline{\ell+1}}}.
\tag{1234.1}
$$
上标下划线记下降阶乘。对 $1\le n\le N$，$t=n-k$ 的整数代表位于 $5N+5,\ldots,p-1$，故由 R1232 的二重根区，$F_{\rm all}(t)=0$。在 $n=0$，$t=5N+4$ 对应一次根，$F_{\rm all}$ 在该点正则，$6t+1=0$。因此两端在内均有
$$
f_{\rm all}(n)=12/P_0\qquad(0\le n\le N).
\tag{1234.2}
$$

式 (1234.1) 还在整个 $\mathbf F_p(x)$ 中给出完整齐次解
$$
G(x):=f_{\rm all}(x)-12/P_0
=-\frac{12}{P_0}\frac{(x-N)_{k}(x+7/6)_{k}}{(x+1/2)_{2k}}.
\tag{1234.3}
$$
确实，$Q(t)=12x(x+1/3)$，$t+1=x-N$、$t+4/3=x+7/6$。第一个长度 $N$ 的积补上因子 $x$，第二个补上 $x+7/6+N=x+1/3$；分母首因子为 $t-\ell=x+1/2$。取平移比得到
$$
\frac{G(x+1)}{G(x)}
=\frac{(x+1)(x+4/3)(x+1/2)}{(x+5/6)^2(x+7/6)}
=\frac{D(x)}{B(x)},
\tag{1234.4}
$$
其中 $D=(x+1/2)(x+2/3)$，$B=(x+7/6)(x+5/6)^2(x+2/3)/((x+4/3)(x+1))$，恰为 HA.17–19 的实际伴随 $\mathcal A g=Dg-Bg(x+1)$。这是有理函数身份。$(x-N)_k$ 在 $0,\ldots,N$ 均有一次零。令 $m=3N+2$；分母的根在 $x=m-h$、$0\le h<2k$，即 $k,\ldots,m$。另一分子的根在 $x=-7/6-h$、$0\le h<k$，即 $4N+3,\ldots,5N+3$，故 (1234.2) 的每个零 $G(n)=0$ 都恰为一次。

## 2. 反序后得到原第四 jet 的真实高半读数

R1232.9 的 $u_{\ell-j}=u_\ell v_j$ 使用
$$
v_j=\frac{(2/3)_j^2(1/3)_j}{(3/2)_j(7/6)_j j!},\qquad 0\le j\le N.
$$
同时 $Q(\ell-j)=Q(j)$，因为 $2(\ell-j)+1=-(2j+1/3)$、$6(\ell-j)+1=-3(2j+1)$。故
$$
Y_j:=Q(j)v_j=\frac{(2/3)_j^2(1/3)_j}{(1/2)_j(1/6)_j j!},\qquad
Y(z)=\sum_{j=0}^N Y_j z^j.
$$
这里分别使用 $(3/2)_j/(1/2)_j=2j+1$ 与 $(7/6)_j/(1/6)_j=6j+1$。原高半 $k\le r\le\ell$ 以 $r=\ell-j$ 反序，$x-k-r=x+j+1/2$。于是 (1234.2) 在原每个网格点准确成为
$$
\boxed{\displaystyle
f(n)=\frac{12}{P_0}-u_\ell\sum_{j=0}^N\frac{Y_j}{n+j+1/2}}
\qquad(0\le n\le N).
\tag{1234.5}
$$
这里 $1\le 2n+2j+1\le4N+1<p$；所有 $Y_j$、$u_\ell$ 与各 Pochhammer 分母均为单位。

使用原 HA.7、HA.21 的多项式
$$
M(z)=\sum_{n=0}^N c_na_nz^n,\quad
c_n=\frac{(-N)_n(5/6)_n(2/3)_n}{(4/3)_n(7/6)_n n!},\quad a_n=\frac{(1/6)_n}{n!},\qquad
Z(z)=\sum_{j=0}^N Q(N-j)u_{N-j}z^j.
$$
对分母均非零的次数区间，记 $\mathcal I_b(\sum_s h_sz^s)=\sum_s h_s/(s+b)$。HA.21 逐项给 $\mathcal I_{2/3}(MZ)=\sum_{n=0}^N c_na_nf(n)$。把 (1234.5) 代入，得到无条件的准确桥
$$
\boxed{\displaystyle
\mathcal I_{2/3}(MZ)=\frac{12 M(1)}{P_0}-u_\ell\,\mathcal I_{1/2}(M Y).}
\tag{1234.6}
$$
原 $e=0$ 等价于 $M(1)=0$。这时原 HA.22 的单位 $K,C_N,u_N,\delta,\Gamma,v_0$ 给
$$
\boxed{\displaystyle
w(-1/2)=-\frac{K C_N u_\ell}{16u_N}\,\mathcal I_{1/2}(M Y),\qquad
K_4=\frac{3\delta^2\Gamma K C_N u_\ell}{32v_0^2u_N}\,\mathcal I_{1/2}(M Y).}
\tag{1234.7}
$$
两个读数始终来自 R1194 (HC.5)、(HC.8) 的实际谱导数。反序改变了分母平移和多项式，保留了整个高半的贡献。

## 3. 高半原系数的完整方程和首个共振

写 $\theta=z\,d/dz$。由相邻 $Y_j$ 的比，全部 $1\le j\le N$ 的系数相消；零次项被 $\theta$ 消去。最高端保留 $-(N+2/3)^2(N+1/3)Y_N=Y_N/72$。于是
$$
\boxed{\displaystyle
[\theta(\theta-1/2)(\theta-5/6)-z(\theta+2/3)^2(\theta+1/3)]Y
=\frac{Y_N}{72}z^{N+1}.}
\tag{1234.8}
$$
此端项的外部标量是单位。$\mathcal I_{1/2}$ 的首个不可除分母出现在次数 $m=(p-1)/2=3N+2$。故原乘积度 $2N$ 及一次升阶 $2N+1$ 均可逐项读取。这里没有把 (1234.8) 的强迫项或改换后首共振的位置当作 (1234.7) 的配对非零性；指定 $M(1)=\mathcal I_{1/2}(MY)=0$ 是否可能仍未解决。

root逐式对照R1194 HA.17/21/22与R1232全Cauchy源，核全长留数常数、n=0权零、反序Q、两端根区、原K4符号尺度及Y末端1/72；未执行数学程序。
