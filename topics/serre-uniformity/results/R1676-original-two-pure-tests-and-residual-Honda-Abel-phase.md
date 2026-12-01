# R1676　原有理盘中两个 Abel 展开的相位与共同系数

2026-12-01。取原最高纯型的 $p\equiv11\bmod12,\ p>37$，记 $k=(p+1)/6,\ n=k-1,\ m=3k-1$；用 $\mathbf k$ 表示剩余域。$A_1=A(1)$。本篇比较 R1374 与 R1636/R1642/R1651 的同一个整积分
$$
 \mathcal H_\Omega(w)=\pi_0^{-m^2}\int_{c_1}^{x(w)}\Omega,\qquad
 w=(a_{\rm src}-1)/p^3.
$$
其中 $a_{\rm src}$ 指原移动盘的粗坐标（R1636.(2),(8) 的 $a$ 与 $m^2$ 分别按该两式的语境读取）。$\Omega$ 取原整纯型格，首中心 $S=\mathcal S\bar\Omega$。下文两次选取的 $\Omega$ 只用来比较整源的参数，均不须消去整个 MW。

在 R1651.(4) 的原 good CM 与 Honda 标记中
$$
 A_\diamond=B_1\widehat\vartheta,\qquad
 K_\diamond=\frac{\widehat c^{\,m-1}m A_\diamond^m}{2\widehat\tau H_F'(0)},
 \qquad\beta_{\rm src}=-\kappa_{\rm src}^3/3.
$$
令 $C_*$ 为 R1642.(10–11) 的整共同系数。则
$$
 \boxed{\quad
 (\bar\beta_{\rm src}\bar A_\diamond^3)^{-1}=-3A_1^6,\qquad
 -\bar C_*\bar K_\diamond
  =K_{\rm old}:=\frac{4\beta_0^{m+1}}
    {3\tau_{\rm old}A_{\rm tail}A_1}\in\mathbf F_p^\times .
 \quad} \tag{1}
$$
尤其 R1672/74 的 Abel 测试变量满足 $y=-3A_1^6 w$ 于剩余域。对来自原 $\mathbf Q_p$ 有理盘的剩余点 $w_0$，有 $y_0\in\mathbf F_p$；对 $\mathbf k$ 中的一般几何根，(1) 只给 $y$ 与 $w$ 的比例。

## 一、同一有限系数的旧读取

在 $b^3+z^3=1$ 的 $b=1$ 支置 $X=z^3$。取 R1209/R1275 两个原 Gauss 解的安全窗，$F(0)=G(0)=1$，$\xi=zG(X)/F(X),\ T=\xi^3$。因 $T=X+O(X^2)$，存在逆 $X(T)$；记 $f=F(X(T)),h=G(X(T))$。运送到同标记后，R1374.(16) 的 $t_{\rm per}$ 就是 $\xi$，并有
$$
 \mathcal E_S=-z^2F^3S(b)/A_1
    =-\xi^2 f^5 S(b(X(T)))/(A_1h^2).
$$
因此 $e_{n-i}(S)=-A_1^{-1}[T^{n-i}] f^5 S/h^2$。由 R1374.(15),(19),(21)，对 $1\le i\le n$，
$$
 [w^i]\overline{\mathcal H_\Omega}
 =K_{\rm old}\binom{m+2}{3i}(-3A_1^6)^i
        [T^{n-i}]f^5 S/h^2. \tag{2}
$$
这里共同系数为正，来自 (1374.21) 的负号与 $\mathcal E_S$ 的负号。原常数 $\tau_{\rm old}=4A_1$，$A_{\rm tail}=-3\gamma^2/B_{\rm good}^{2p}$，$B_{\rm good}=-2A_1$。由 $\gamma^p=-\gamma$ 及 $(\sqrt{-3})^p=-\sqrt{-3}$ 得 $\sqrt{A_{\rm tail}}\in\mathbf F_p^\times$；$\beta_0=2c_1\sqrt{A_{\rm tail}}$ 且 $c_1^{m+1}=\tau_{\rm old}^m/A_1$，从而 $K_{\rm old}\in\mathbf F_p^\times$。这个论证不要求 $c_1$ 或 $\beta_0$ 自身属于 $\mathbf F_p$。

## 二、同一积分的新读取及两次定标

R1636.(2),(18) 与该篇 §7 末沿用同一 $w$、同一积分的基点和整尺度。R1642.(16) 给 $\bar{\mathcal H}_\Omega(w)=\bar C_*R_0(w/\bar\beta_{\rm src};\Omega)$。R1651.(4–7),(11),(15) 的两 deck 完整无穷留数给
$$
 [w^i]\bar{\mathcal H}_\Omega=
 -\bar C_*\bar K_\diamond\binom{m+2}{3i}
 (\bar\beta_{\rm src}\bar A_\diamond^3)^{-i}
        [T^{n-i}] f^5 S/h^2 . \tag{3}
$$
具体地，R1672 §3 的留数换元对任一实际纯型的 $S$ 线性成立。两个主部分别乘 $b,b^2$，合并后 $b^2db=-dX/3$，无穷处分歧三消去分母三，无穷留数给负的 $X^{-1}$ 系数。置 $j=n-i$，取 $b=(1-X)^{1/3}$，用 $\xi'(z)=b^{-2}F^{-2}$ 得
$$
 [X^j] b^{-2} S F^{4+3j}/G^{3+3j}
 =[T^j] S f^5/h^2,\qquad TX'(T)/X=b^2FG .
$$
严格正次的主部余项在这里不贡献，$i=k$ 不能读到 $-1$ 槽。只在 $j<p$ 的短窗用了 $F^p=1+O(X^p)$。对应系数取 $\binom{3/2}{3i}=\binom{m+2}{3i}$，因 $3i\le 3n<m+2<p$，全部是单位。(2),(3) 都是整积分的系数，不需要 $w$ 为共同根。

实际纯首中心像含 $b\,\mathbf k[b^3]_{\le n}$（R1219/R1273 的该块，亦见 R1622 的 $\ker\mathfrak c$ 与原首中心）。取 $S=b$ 在 $i=n$ 读常项，值为一；取 $S=b(1-b^3)=bX$ 在 $i=n-1$ 读 $[T]$，因 $X(T)=T+O(T^2)$ 亦为一。这两个 $i$ 均在 $1,\ldots,n$。分别除去单位二项式，(2),(3) 给两个相邻整指数的等式。上式除以下式，即得 (1) 的第一式，再代回任一式得第二式。全过程只比较实际两行同时共有的参数与乘子，并没有逐个等同两套框中的 $\tau,c_1,B_1,\widehat\vartheta$。

## 三、原有理盘及第一位

在 R1636.(24) 和 R1374.(26–27) 的有理盘，$a_{\rm src}\in1+p^3\mathbf Z_p$ 给 $w\in\mathbf Z_p$。因而 $\bar w_0\in\mathbf F_p$，(1) 此时才给 $\bar y_0\in\mathbf F_p$。在一般 $\mathbf k$ 上则有 $\bar y^p-\bar y=-3A_1^6(\bar w^p-\bar w)$。这区分了原有理点条件和整个几何根集。

$\beta_{\rm src}$ 在整式中仍是 R1636.(8) 的真实 source。若 $\beta_{\rm src}=[\bar\beta_{\rm src}](1+p b_{\rm src})\pmod {p^2}$，R1636.(23) 仍给 $\mathbf F=\mathbf F^\natural-pb_{\rm src}w\bar{\mathbf F}'\pmod {p^2I}$。第一位的这个修正只在相应 Hensel 导数商中消失。(1) 未给 $b_{\rm src}$，也未给 $B_0,B_1$ 两端 period 的同时下降。R1672 的实际 $r_0$、R1674 的两个 whole 测试、导数全零分支和完整下一位障碍均按原式保留。
