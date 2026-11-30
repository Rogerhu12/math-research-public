# R1494　原倒数标记深同余的有理微分、三处系数及第二位斜率

日期 2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。全文纸证。**已证明下述原有理微分、三处整截断和第二位斜率。** 原固定四值的一般排除与 Serre 主目标仍开放。

取 R1490 的 $E_0:Y^2=X^3+1$、$g=Y/(X+1)$、$\partial X=2Y$、$w=(\partial\log g)/2$，以及原 $R,T_3$、$w(R)=t,\ w(T_3)=-1$、$2R=P$、$A=X(P)=t^2-1$。四个 $t$ 是 $3,9,21,231$。$p\equiv-1\pmod{12}$ 充分大、在相应 $\mathbf Q(\sqrt{-d})$ 惰，$B_p(G)=Z^p>1$。置 $m=(p-1)/2,\ e=p^2-1,\ h=e/2,\ J=p^2+p-1$。定义 $Q_i,b_s$ 按 R1490 (RC.5)，并写
$$
 \mathscr D_p(t)=p b_{p^2}-b_p-p b_J .
$$
原候选必须满足 $\mathscr D_p(t)=0\bmod p^2$。本文给出只用原短 Weierstrass 模型的单个有理微分计算式和这个必要条件在真实 $t\bmod p^2$ 上的斜率。斜率为零的情形也保留。

## 1　四半点的亚纯恒等式

在 $O$ 取奇参数 $u=X(S)^{-1/2}$，选取 $Y(S)=-u^{-3}\sqrt{1+u^6}$ 的支，$z=u^2$；于是 $dX/(2Y)=du/\sqrt{1+u^6}$。令 $X_i=X(R+T_i)$，$Y_i=Y(R+T_i)$，$T_i$ 遍历含 $O$ 的整个二挠，令 $n_i=\operatorname{ord}_{T_i}g$。四个 $X_i$ 的首一多项式为
$$
 D_A(x)=x^4-4Ax^3-8x-4A .
$$
这是实际倍点公式；四个横坐标不同，因为 $P\ne-P$。R1490 §1 给 $n_i=-\epsilon_i$、$w(R+T_i)=\epsilon_i t$，故
$$
 n_i Y_i=-(X_i^2+2X_i-2)/(2t).
$$
考察关于 $S\bmod\{\pm1\}$ 的函数
$$
 \tfrac12\big((\partial\log g)(R+S)+(\partial\log g)(R-S)\big)
              =2t+\sum_i\frac{n_iY_i}{X_i-X(S)} .
$$
等式两边均只可能在 $X(S)=X_i$ 有单极。用 $S=R+T_i+S'$ 的不变局参，$\partial\log g(R-S)$ 的首系数取 $-n_i$，而 $X_i-X(S)$ 的首系数是 $-2Y_i$；两端相同。在 $O$ 的值同为 $2t$，故等式成立。代入上一式并使用 $D_A'/D_A=\sum_i1/(x-X_i)$，所加四项是
$$
 \frac{(x^2+2x-2)D'_A/D_A-4x-4A-8}{2t}
 =4tz\frac{(2A-1)+3z+6z^2+2(A+1)z^3}{1-4Az-8z^3-4Az^4}.
$$
对 $T_3$ 同理用 $-1$ 代 $t$、零代 $A$；$2T_3=-T_3$ 的横坐标为零，仍有四个不同根。令 $f_t(S)=g(R+S)g(R)^{-1}\{g(T_3+S)g(T_3)^{-1}\}^t$。则 $d\log f_t/du$ 在 $u$ 的偶次部分准确为
$$
 W(z)=\frac{8tA z\sqrt{1+z^3}(1-2z+6z^2+4z^3+4z^4)}
                      {(1-8z^3)(1-4Az-8z^3-4Az^4)} .                 \tag{RD.1}
$$
证明是将四项式在 $t$ 的值减去 $t$ 倍的 $1$ 处值，再除以 $\sqrt{1+z^3}$。根常数精确取一。这保留八个原半点迹的尺度。特别 $W(0)=0$ 且首项为 $8tAz$。

## 2　不变时间的整数截断

写 $\lambda=\int_0^u ds/\sqrt{1+s^6}=uL(z)$。其源为原不变微分，因此在 $\log f_t$ 中的 $\lambda^s$ 系数，对奇 $s$ 恰为 (RC.5) 的 $b_s$。明确地
$$
 L(z)=\sum_{i\ge0}\frac{(-1)^i\binom{2i}{i}}{4^i(6i+1)} z^{3i}.
$$
截至 $H=(J-1)/2=h+m$，$L$ 唯一可能非整的项是 $(a/p)z^h$，其中 $a\in\mathbf Z_p^\times$。确实 $p\mid6i+1$ 时 $i\equiv(5p-1)/6\pmod p$，个位的双倍发生一次 $p$ 进位。若 $p^2\nmid6i+1$ 这已付尽分母。若 $6i+1=p^2$，写 $p=6k-1$，则 $i=(k-1)p+(5k-1)$，两倍时出现恰一次进位。精确 $a=(-1)^{e/6}\binom{e/3}{e/6}/(4^{e/6}p)$。更有 $a\equiv-1\bmod p$。用本参数的 $[p]u\equiv-u^{p^2}\bmod p$（$E_0$ 的 Frobenius 平方即 $[-p]$，且奇参数定义在 $\mathbf Z_p$）。在 $\lambda([p]u)=p\lambda(u)$ 取 $u^{p^2}$；左边模 $p$ 只余线性项贡献的 $-1$，因所有较低次数对数系数均整，唯一非整系数乘 $p^{p^2}$。右边则为 $a$。

令 $L_0$ 在该截断中将整个 $z^h$ 项置零，余系数照取，并定义
$$
 C_s=[z^{(s-1)/2}] W(z)L_0(z)^{-s}\quad(s=p,p^2,J).
$$
Lagrange 反演给 $s b_s=[u^{s-1}](d\log f_t/du)L(u^2)^{-s}$。因 $s$ 奇只用 (RD.1)。至 $H$ 有 $2h>H$，只保一次非整项，故
$$
 p b_p=C_p,\qquad p^2 b_{p^2}=C_{p^2},\qquad
 p b_J=(p/J)C_J-a[z^m]W L_0^{-J-1}.
$$
第二式用了 $W(0)=0$。低 $z^m$ 段上 $L_0^{-p^2}=1\bmod p^2$，由 $m<p$ 直接用 binomial 展开；$J+1=p^2+p$。此外 $p\mid C_p$ 已由 R1490 的整性证明，即当地首导消去。由 $J\equiv-1\bmod p$、$a\equiv-1\bmod p$ 得
$$
 \boxed{\quad \mathscr D_p(t)\equiv0\pmod {p^2}
       \quad\Longleftrightarrow\quad
           C_{p^2}-(1+p)C_p+p^2 C_J\equiv0\pmod {p^3}.\quad}          \tag{RD.2}
$$
左端是原点上已证的必要条件。右端的三个截断在整数系数环中分别只需模 $p^3,p^3,p$。整数 $Q_i$ 给独立的计算入口；(RD.1–2) 不依赖任何有限窗口的输出。

## 3　原剩余点附近的第二位变化

在 $K=\mathbf Q_{p^2}$ 上取 R1490 相同的位和点。略去固定有限 $p\mid t(t^4-3t^2+3)$。对任意 $t'\in t+p\mathbf Z_p$，存在唯一与 $R$ 同剩余且 $w(R')=t'$ 的点；因为 $(\partial w(R))^2=4(t^4-3t^2+3)$ 是单位，这是固定好模型上的 Hensel 反演。$t'$ 次幂在 $f_{t'}$ 的正规化参考主单位上用 $p$ 进 binomial 解释，给 $1+O(u^2)$ 整级数。按同一 (RC.5) 定义 $b_s(t'),\mathscr D_p(t')$；这些值在 $\mathbf Q_p$。设
$$
                       J_p(t)=1+Q_m'(t)/p\pmod p.
$$
这是有整系数的剩余多项式。事实上 $\partial^p=0$ 在超奇异特殊纤维；对一个非零有理函数 $g$，$(\partial-M_{\partial\log g})^p=0$ 由 $M_g\partial M_g^{-1}$ 得到。Jacobson 的一阶导子加乘法公式（亦可将 $(\partial+M_f)^p$ 作用在1并将分拆中间项按 $p$ 分组）给 $\partial^{p-1}\partial\log g=-(\partial\log g)^p$。因 $w=(\partial\log g)/2$ 非常数，遂为多项式恒等 $Q_m(x)=-x^p\bmod p$。所以 $p\mid Q'_m$ 的全部系数。

写 $t'=t+p\delta$。同一余类内有
$$
 \boxed{\quad
 \mathscr D_p(t'),\mathscr D_p(t)\in p\mathbf Z_p,\qquad
 \frac{\mathscr D_p(t')-\mathscr D_p(t)}p=2\delta J_p(t)\pmod p .
 \quad}                                                            \tag{RD.3}
$$
为付坐标精度，取 R1349 (LV.3–6) 同一 tame 参数 $v$，$\lambda(v)=c v+d v^{p^2}+\cdots$、$c\equiv1\bmod p$，$\varpi^e=p$。若以 $A_f,B_f$ 表自然轨对数的 $\varpi,\varpi^p$ 坐标，则 $A_f-(1+p)B_f^\sigma=\mathscr D_p(t)\bmod p^2$，同样适用于 $t'$（R1490 §4 的参数代换逐项等同）。两者皆在 $p\mathbf Z_p\bmod p^2$：正规化单位置 $A_f,B_f$ 整，(LV.4) 第一列在此泛函下消至 $O(p^2)$，第二列在 $p\mathcal O_K$。对任一 $p$ 次幂主单位，该泛函消至 $p^2$，即 (LV.5)。

以不变时间写 $R'-R$ 的形式对数 $s=p\delta/(\partial w(R))+O(p^2)$。因 $g$ 在该剩余点非零有穷，对于每个 $p$ 挠形式点 $V$ 的整平移，取对数后有
$$
 \log(f_{t'}(V)/f_t(V))
 =s\{2w(R+V)-2w(R)\}
       +p\delta\log\{g(T_3+V)/g(T_3)\} \pmod {p^2\mathcal O_{D_w}}.
$$
这是先在 $R$ 方向的整局参以深度一平移，再在 $V$ 求值；当地 $p>3$，对数一次误差之后的项均在 $p^2\mathcal O_{D_w}$。最后一项为 $p$ 次幂的对数，整投影后其泛函如上为零。对第一项的整函数 $2w(R+V)-2w(R)$，投影后只需次数 $1,p$：各自的下一同轨次数大 $e$，再带已有因子 $p$ 即到 $p^2$。低两项系数按不变时间和 $c$ 分别为
$$
       2c\partial w(R),\qquad
       2c^p\partial^p w(R)/p!
             =2c^p\partial w(R) Q'_m(t)/p! .
$$
先乘真实 $s$，再作 $\sigma$；$\partial w(R)$ 与分母抵消，$\delta,t$ 的剩余值在 $\mathbf F_p$。Wilson 给 $(p-1)!=-1\bmod p$，因此两坐标的差除 $p$ 即为 (RD.3)。误差模 $p^2\mathcal O_{D_w}$ 对两个坐标均在 $p^2\mathcal O_K$，因 $1,p<e$ 且自然型投影整。

特别当 $J_p(t)\ne0$，该剩余点的 $p$ 个第二位中恰一个使 (RD.2) 成立。若 $J_p(t)=0$，整条局部余类的第二位有相同读数，需要该共同值另行判定。首项 $[x^{p-1}]Q'_m(x)/p=4^m(p-1)!$，故 $J_p$ 作为多项式非常数；这不判定它在任一指定 $t$ 上的值。本文既未给四个固定整数的统一非零性，也未据此排除其原完幂。计算程序没有参与证明。
