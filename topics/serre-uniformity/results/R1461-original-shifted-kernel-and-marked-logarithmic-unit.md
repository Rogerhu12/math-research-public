# R1461　原偶窗的移位核、有理函数多项式部分与固定三挠对数行的单位

2026-11-30。**已证明：原偶窗的整参数核、准确多项式部分与标记对数行的单位；它到原短平方和的接口仍未证明。**

取 $p=6k-1>37,\ a=2k,\ n=a-1,\ m=3k-1,\ N=k-1$，$p=3a-1$。下文 $\beta=\binom{2a-1}a$，$C_j=(-1)^j\binom n j a/(a+j)$ 是 R1313 的实际源，$a_0=[y^0]z^a$、$K_e$ 是 R1444 的实际长度 $a$ 斜窗。记 $h_j=(-1)^j\binom n j,\ 0\le j\le n$，$h=(h_0,\ldots,h_n)^{\mathsf t}$。R1458 已付 $e=0$ 当且仅当其由两个实际端点限定的短解存在，且此时 $K_4$ 为该解的普通系数平方和乘固定非零标量。本篇将相同源放进整个偶窗，从变参数左核获得同三个原函数的指定 $p$ 次共振读数。

## 1. 真实边向量与整参数核

令 $U e_i=e_i-e_{i+1}$，并对任意标量 $\lambda$ 定义从 $n$ 列到 $n+1$ 行的算子
$$
 L_\lambda e_i=(i-n+\lambda)e_i-(i+1+\lambda)e_{i+1},\qquad 0\le i<n .
$$
R1444.3 在每一个坐标都给 $K_eh=-a_0 C$。由 $n+k=3k-1\equiv-3k$，R1458.8 是
$$ L_{-k}T=a\beta^2 C=-a\beta^2 K_e h/a_0.                         \tag{1}$$
此处 $T$ 是同一 $J_-=t^{3k}(1-t)^a T(t)$ 的系数列，$T_{-1}=T_n=0$。特别没有用只在一格同值的另一个 $\lambda$ 算子替换原窗。

设
$$ p_j(\lambda)=(\lambda-n)_j(\lambda+j+1)_{n-j},\quad
     Q(\lambda)=\sum_{j=0}^n C_jp_j(\lambda).                      \tag{2}$$
$L_\lambda^{\mathsf t}p(\lambda)=0$ 是逐列恒等。每个有限 $\lambda$ 的列满秩：最高 $n$ 行与最低 $n$ 行给两个三角小行列式，其可能零的 $\lambda$ 分别为 $1,\ldots,n$ 与 $-1,\ldots,-n$，两组在底域不交。$p_0,p_n$ 也没有共同零，故 (2) 的列确生成整条核。$p(0)=n!h$。在 $\lambda=-k$，$p_j=0$ 于 $j<k$；置
$$p_*=p_k(-k)=(-m)_k N!\ne0,$$
则在 $k\le j\le n$ 有 $p_j(-k)=p_*h_{j-k}$，由相邻比直接得。故 (1) 可解正等价于 $Q(-k)=0$；也等价于 R1444 的两个真实边向量 $h$ 与 $p(-k)$ 的 $K_e$ 配对零。此刻 $e$ 的判定是原 R1458 的双向结论。

## 2. 完整有理核与多项式部分的准确常数

设
$$
 P(X)=\prod_{r=0}^n(X-a-r),\quad F(X)=\frac{X^p-X}{P(X)^2},
 \qquad \Pi(X)=\operatorname{pol}_\infty F(X).
$$
这里 $\operatorname{pol}_\infty$ 保常数，即普通欧氏除法所得多项式部分。则
$$
 Q=a(n!)^3\Pi,\qquad
 F(X)=\Pi(X)-\frac1{(n!)^2}\sum_{r=0}^n\frac{\binom n r^2}{X-a-r} .   \tag{3}
$$
后式在每根 $a+r$ 只有简单极，因为 $(X^p-X)'=-1$，其留数为 $-1/P'(a+r)^2=-\binom n r^2/(n!)^2$。此外没有其它有限极。

为核前式，在所有整数 $-n\le\lambda\le n$ 上将 (2) 写为
$$
 \frac{Q(\lambda)}{a n!}
  =\sum_{j=0}^n\binom{n-\lambda}{j}\binom{n+\lambda}{n-j}\frac1{a+j}
  =[z^n](1+z)^{n+\lambda}\int_0^1 x^{a-1}(1+xz)^{n-\lambda}dx .
$$
这是有界多项式逐项积分；所取 $z^n$ 槽只用 $a,\ldots,a+n$ 的分母，整积分的其余分母亦不超过 $a+2n=p-1$。也可先在特征零作同一有限等式后约化。在积分中置 $u=1+xz$，展开 $(u-1)^{a-1}$，得到
$$
 \frac{Q(\lambda)}{a n!}
 =[z^{n+a}]\sum_{r=0}^{n}
 \frac{(-1)^{n-r}\binom n r}{a-\lambda+r}
 \left\{(1+z)^{2n+1+r}-(1+z)^{n+\lambda}\right\}.
$$
所有新分母在 $1,\ldots,3a-2=p-1$ 内。第二项因 $n+\lambda\le2n<n+a$ 不贡献；第一项的二项式系数为 $\binom{2n+1+r}{r}=(2a)_r/r!=(-1)^r\binom n r$，因为 $2a\equiv-n$。因此
$$Q(\lambda)=(-1)^n a n!\sum_{r=0}^n\frac{\binom n r^2}{a+r-\lambda}.$$
$n$ 为奇数。这 $2n+1$ 个点正好是 $\mathbf F_p$ 去掉 $P$ 全零点的集合。在这些点 $F=0$，与 (3) 的后式比较即得第一式；$\deg Q\le n,\ \deg\Pi=p-2a=n$，点数足够。

还有一条真实整参数 Pearson 边界。因 $(X+1)^p-(X+1)=X^p-X$，以及 $P(X+1)/P(X)=(X-n)/(X+a)$，故 $(X-n)^2 F(X+1)=(X+a)^2 F(X)$。代 (3)，严格分式部分在无穷为 $-S/X+O(X^{-2})$，其中 $S=\binom{2n}{n}/(n!)^2\ne0$。两边相减后的多项式部分只余常数 $S(1+2n+2a)=aS$。于是
$$
 (X-n)^2\Pi(X+1)-(X+a)^2\Pi(X)=-a S.                               \tag{4}
$$
例如 $e=0$ 时 $\Pi(-k)=0$、$\Pi(1-k)=-aS/m^2\ne0$。这只是已确定的相邻格，不把它作 $K_4$ 读数。

## 3. 原 $p$ 次槽与标记对数微分

以下 $e=0$。在 $\lambda=-k$ 对 $p(\lambda)^{\mathsf t}L_\lambda=0$ 取导，再乘 (1) 的真实 $T$，得
$$a\beta^2 Q'(-k)=-p(-k)^{\mathsf t}UT=p_*[t^p]J_-(t).             \tag{5}$$
最后一式的下端 $i=k-1$ 也在内：$p_i(-k)-p_{i+1}(-k)=p_* (-1)^{i-k}\binom a{i-k+1}$ 于 $k-1\le i<n$，再因 $a$ 偶，恰是 $-p_*[t^m](1-t)^aT$ 的所列系数，$m+3k=p$。$J_-(1)=0$ 是 R1455 已付的真实 $t^p$ 项选择，不允许在 (5) 中再添自由倍数。

此点 $P(-k)$ 为单位，$F'(-k)=-1/P(-k)^2$。对 (3) 求导得到
$$
 \Pi'(-k)=-\frac1{P(-k)^2}
       -\frac1{(n!)^2}\sum_{r=0}^n\frac{\binom n r^2}{(3k+r)^2}.
$$
R1455 的 $H_+$ 满足 $H_+(0)=0,\ dH_+=t^k dB$ 且 $\deg H_+=5k-1<p$，故
$$
 H_+(t)=a\beta\,t^{3k}\sum_{r=0}^n
      \frac{(-1)^r\binom n r}{3k+r}\,t^r,\qquad H_-=t^pH_+(1/t).
$$
相同系数的平方和乘 $(a\beta)^2$ 恰为 $[t^p]H_+H_-$。这证明
$$
 \boxed{\quad [t^p](p_*J_-+n!H_+H_-)
       =-\frac{a^2\beta^2(n!)^3}{P(-k)^2}\ \ne0 .\quad}              \tag{6}
$$
亦是整个相对 Cartier 的单输出：$G=p_*J_-+n!H_+H_-$ 的全部 $t$ 次数严格落在 $(0,2p)$。因此
$$
 \mathcal C(G\,d\log t)=-\frac{a^2\beta^2(n!)^3}{P(-k)^2}\,dt'.      \tag{7}
$$
回到 R1458 的 $w^3=1-q^6,\ t=q^6,\ s=q^2$，$(sw)^3=t(1-t)$，故
$$\frac{d\log t}{dB}=(sw)^{-p}\frac{w^2}{a\beta s}.$$
这里 $s^3+w^3=1$，在不变微分 $ds/(2w^2)$ 的对偶导数 $D_E$ 下有 $w^2/s=(D_Es)/(2s)$。这明确了 (7) 和 R1458 的 Hodge 配对所相差的实际标记对数因子。式 (6) 锁住两个共振读数的同一个组合；尚无从 (7) 到 $\sum_{j=0}^{a-2}T_j^2\ne0$ 的推论。全文为纸面证明。
