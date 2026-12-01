# R1754　原 Fricke 三边的共振系数、特征零整约化与超奇边上的分离 Frobenius 方程

2026-12-01。保持 R1752 的 $p=12h-1>37,\ n=(p^2-1)/6=2N,\ N=h(p-1),\ m=6h-1$，及原四个 $J_*=-x(P_d)^3$、同一 $\tau(Q)$ 和三标记。置 $k=3h-1,\ b=4h-1,\ C=\binom mb\bmod p$。$S$ 始终是 (1752.1–4) 从实际 $[-p]$ 获得的那个多项式。我们证明其全系数恰来自一个特征零积分，随后把每个原标记处的实际取值写成两个次数分别为 $h-1,2h-1$ 的多项式与一次 Frobenius。原超奇边的两个方向全为二十四次幂，三条原标记中的 Frobenius 系数均为正一。一条固定边可以真为零，故仍需保完整三次代数。

## 1. 从实际共振槽推到有理整系数

写 $S(2+Y)=\sum_j s_jY^j$，$W(V)=\sum_{l=0}^{h-1}s_{k+lp}V^l$。设 $H_i=[x^i](1+x)^b\log(1+x)$，只用 $1\le i\le m<p$；置 $H_{\le m}(x)=\sum_{i=1}^mH_i x^i$，
$$
 D(x)=(2+x)H_{\le m}(x)-H_m x^{m+1}.
$$
(1752.8) 已由整平方 Frobenius 的截断和同一分歧二参数给出真共振 $s_{k+lp}=-[x^{m+2l+1}](1+x)^{l-h}D(x)$。下面所有等式都对这些系数计算。先在 $\mathbf F_p(V)$ 中对 $l$ 作有限几何和，分母为 $x^2-V(1+x)$。所得负的零点留数带有两项，分子分别为
$$
             D(x)x^{-m}(1+x)^{-h},\qquad -V^h D(x)x^{-m-2h}.
$$
在分母两个根上它们恰好抵消，且在无穷均正则。第二项在 $-1$ 正则，故零点的负留数转到第一项在 $x=-1$ 的留数。代 $u=1+x$ 得到多项式恒等式
$$
 W(V)=[u^{h-1}] D(u-1)(u-1)^{-m}\,P,\qquad
 P=\frac1{(1-u)^2-Vu}.                                                 \tag{1}
$$

计算到 $u^{h-1}$。在
$$
 [u^j]\sum_{i=0}^m\binom{b+T}{i}(u-1)^i
 =(-1)^{m-j}\binom{b+T}{j}\binom{b+T-j-1}{m-j}
$$
取 $T$ 的一次项。因 $j<h,\ b-j-1<m-j$，只须微分最末二项式，得
$$
 [u^j]H_{\le m}(u-1)=(-1)^{b+j}\binom mj/(C(b-j)).
$$
令 $K=C(u-1)^{-m}H_{\le m}(u-1)$。因 $b,m$ 同奇，将上式乘 $b-u\partial_u$，得
$$
 u(1-u)K'=(b+(m-b)u)K-(1-u)\pmod {u^h}.
$$
从 (1748.10) $H_m=-1/(2hC)=-6/C$。置 $K=(9/2)F-6$；用 $b=-2/3,\ m-b=1/6$ 在特纤的值，即
$$
 F(0)=1,\qquad u(1-u)F'+(2/3-u/6)F=2/3\pmod{u^h}.
$$
于是 (1) 分子 $E=C D(u-1)(u-1)^{-m}\equiv(9/2)(1+u)F-12\bmod u^h$。

令 $\theta=V\partial_V$。由 $P$ 的分母直接得
$$
 \theta P=\frac{1-u}{1+u}\,uP'-\frac{2u}{1+u}P,\qquad
 [u^{h-1}]P=U_{h-1}(1+V/2).
$$
计算 $[u^{h-1}]\{(E+12)\theta P+(E/4+6)P\}$。第一项将 $uP'$ 分部：$[u^{h-1}]a\,uP'=[u^{h-1}]((h-1)a-u a')P$。合并后系数之内，除去公共的 $9P/2$，只余
$$
 -u(1-u)F'+\{h-3/4+(1/4-h)u\}F+2/3=0,
$$
其中 $h=1/12\bmod p$。从而
$$
 C(\theta+1/4)W=-6(2\theta+1)U_{h-1}(1+V/2).
$$
因 $l+1/4\ne0$ 对 $0\le l<h$，已逐个算出
$$
 \boxed{\quad
 s_{k+lp}=-\frac6C\frac{2l+1}{l+1/4}\binom{h+l}{2l+1}.\quad}          \tag{2}
$$

在 $\mathbf Q_p$ 取 $a_j=\binom{N+j}{2j+1}/(j+3/4)$。非共振时 (1752.7) 已给 $s_j=\bar a_j$。共振 $j=k+lp$ 时分母恰为 $p(l+1/4)$；二项式上下及差的两位分别是
$$
 (h+l)p+2h-1,\qquad (2l)p+m,\qquad(h-l-1)p+(8h-1).
$$
故恰一进位。先将二项式除 $p$，再约化：阶乘的 $p$ 单位部分用 Wilson 分块，得到
$$
 -\frac{(2h-1)!}{m!(8h-1)!}\,(2l+1)\binom{h+l}{2l+1}.
$$
前因子中正阶乘比乘 $C$ 后等于 $1/(2h)=6\bmod p$，因为 $(8h-1)!(4h-1)!=1\bmod p$。这与 (2) 完全相同。于是
$$
 \boxed{\quad
 S(2+Y)=\overline{\sum_{j=0}^{N-1}
        \frac{\binom{N+j}{2j+1}}{j+3/4}\,Y^j},\qquad a_j\in\mathbf Z_p.\quad}  \tag{3}
$$
右边是特征零一阶方程 $(Y\partial_Y+3/4)S_\mathbf Q=U_{N-1}(1+Y/2)$ 的唯一多项式解。方程约化后有 $h$ 个自由槽；以上使用真首 $p$ 数据证明了 (3)，不会从约化方程的解空间中自行选择该解。

## 2. 真有限 Fourier 值与中心分块

记上升阶乘为 $(a)_j$。在 $\mathbf Q$ 置 $R_\mathbf Q(t)=t^{N-1}S_\mathbf Q(t+t^{-1})$。由第1节方程，精确有
$$
 t(t-1)R_\mathbf Q'+((7/4-N)t+N-1/4)R_\mathbf Q
       =(t^{2N}-1)/(t-1).
$$
若 $r_i=[t^i]R_\mathbf Q,\ r_{-1}=0$，则
$$
 -(i-N+1/4)r_i+(i-N+3/4)r_{i-1}=1\quad(0\le i\le n-1).
$$
常数 $2$ 为一个特解，故设
$$
 g_j=(3/4-N)_j/(1/4-N)_j,\qquad b_j=(3/4)_j/(1/4)_j .
$$
得到 $r_i=2(1-g_{i+1})$，包括末端 $r_{n-1}=0$。$g_{N+j}=b_{|j|}/b_N$ 对 $-N\le j\le N$ 都成立，负下标由倒数有限积直接核出。于 $t^n=1,\ t\ne1$ 的原剩余点，$1+t+\cdots+t^{n-1}=0$。将 $g_0=g_n=1$ 用此同一根单位循环一次，给
$$
 S(2+Y)=-\frac{2}{\bar b_N}
       \sum_{j=-N}^{N-1}\bar b_{|j|}t^j,\qquad Y=t+t^{-1}-2.           \tag{4}
$$
此式由 (3) 而来，下面顺证所用系数全整及 $\bar b_N=1$。

把下标写为 $lp+r,\ -m\le r\le m$。对正的完整 $p$ 块，分子 $i+3/4$ 在块中 $i\equiv k\bmod p$ 时先给 $p(l+1/4)$，分母 $i+1/4$ 在 $i\equiv 9h-1\bmod p$ 时后给 $p(l+3/4)$。余下单位的积模 $p$ 在两边同为 $-1$。本窗口 $|l|\le h$，这些因子皆只含一重 $p$。故 $\bar b_{lp}=1/\bar b_l$。从块中心向正负两方移动到 $r$：$|r|\le k$ 全是单位，向负方得到同一个 $b_{|r|}$，因为 $(1/4-i)/(3/4-i)=(i-1/4)/(i-3/4)$；$k<|r|\le m$ 时，向前遇分子 $p$ 或向后逆遇分母 $p$，均给真零。对负 $l$ 先同时变 $l,r$ 之号。结果为
$$
 \bar b_{|lp+r|}=
 \begin{cases}
   \bar b_{|r|}/\bar b_{|l|},& |r|\le k,\\
   0,&k<|r|\le m .
 \end{cases}                                                          \tag{5}
$$
只对 $|lp+r|\le N$ 使用。特别 $N=hp-h$ 给 $\bar b_N=1$。

现置下列三个 $\mathbf F_p[Y]$ 多项式，其中 $t^j+t^{-j}$ 是 $Y=t+t^{-1}-2$ 的首一 $j$ 次多项式（$j\ge1$）：
$$
 \begin{split}
 L(Y)&=\frac{(-Y)^k}{\binom{2k}{k}},\\
 H(Y)&=1+\sum_{j=1}^{h-1}\frac{t^j+t^{-j}}{\bar b_j},\\
 T(Y)&=\bar b_h+\sum_{j=1}^{2h-1}\bar b_{h+j}(t^j+t^{-j}) .
 \end{split}
$$
对 $|r|\le k$，$\bar b_{|r|}=(-1)^r\binom{2k}{k+r}/\binom{2k}k$，因 $-k=3/4,\ k+1=1/4$。完整中心低块的 Laurent 和即 $L(Y)$。$|l|\le h-1$ 的各完整块给 $L(Y)H(Y)^p$。在 (4) 的左边端 $l=-h$ 时仅保 $r\ge h$，右端 $l=h$ 仅保 $r\le-h-1$。由 $\epsilon=t^N=\pm1,\ t^{hp}=\epsilon t^h$，两尾共同给 $\epsilon\,T(Y)/\bar b_h$，其中 $r=h$ 的常项只有一份。因此在所有 $t\in\mu_n,\ t\ne1$ 上有带原尺度的式子
$$
 \boxed{\quad S(2+Y)=-2\{L(Y)H(Y)^p+\epsilon T(Y)/\bar b_h\}.\quad}    \tag{6}
$$

## 3. 原超奇边上的 Frobenius 符号

令 $t=4u(1-u)$。原 Legendre Hasse 多项式满足
$$
 \mathcal H(u)=(1-2u)P_k(t),\qquad
 P_k(t)=\sum_{j=0}^k\binom kj^2t^j .
$$
直接将右边代 $(u(1-u)\mathcal H')'=\mathcal H/4$，化成 $t(1-t)P''+(1-5t/2)P'-9P/16=0$。$k=-3/4\bmod p$ 确给此式；$u=0$ 常项为一，次数 $2k+1=m<p$ 的各槽由递推唯一固定。置 $d_0=\lfloor k/2\rfloor$，写
$$
 \Pi(Y)=\sum_{j=0}^{d_0}\binom{k}{2j}\binom{2j}{j}(Y+4)^{d_0-j}.
$$
二项式给 $P_k(t)=t^{d_0}\Pi(Y)$（$k$ 偶）或 $(1+t)t^{d_0}\Pi(Y)$（$k$ 奇）；可从 $(1+t)^k\sum_j\binom{k}{2j}\binom{2j}j [t/(1+t)^2]^j$ 逐项 Vandermonde 展开。$\Pi$ 首一，根简单，因 $\mathcal H$ 根简单、$t\ne\pm1$ 时各坐标变换未歧。$Y=0$ 对应 $t=1$ 的单独椭圆分歧点；$t=-1$ 若超奇则是 $k$ 奇时被单独提出的根。二者均不计入 $\Pi$。其余超奇无向边的 $Y$ 均为 $\Pi$ 的根。

两个方向 $t,t^{-1}$ 在 $\mathbf F_{p^2}$ 中其实都是二十四次幂。设 $u$ 为上述任一超奇 Legendre 参数。Auer–Top, *Legendre elliptic curves over finite fields*, J. Number Theory **95** (2002), 303–312, Proposition 3.1（印刷页 307），证明的是 $-u\in(\mathbf F_{p^2}^\times)^8$。$1-u$ 给几何同构的 Legendre 曲线亦为超奇；两式相乘直接给 $u(1-u)$ 为八次幂，毋须将 $-1$ 判作八次幂。因 $4\mid p+1$，循环群 $\mathbf F_{p^2}^\times$ 的 $\mathbf F_p^\times$ 整个子群都为四次幂；写 $2=c^4$ 便有 $4=c^8$。另一方面 R1745 §1 证明 $u(1-u)$ 为立方（包括 $1-u+u^2=0$ 的 $u(1-u)=1$），$p\equiv2\bmod3$ 使 $4$ 也在 $\mathbf F_p$ 为立方。循环群中的立方且八次幂恰为二十四次幂。这证明 $t^{N/2}=1$，于是 $t^h$ 是 $\mathbf F_p^\times$ 中的平方，$\epsilon=t^N=1$ 对 $\Pi$ 的每个几何根成立。式 (6) 在一般 $\mu_n$ 上仍按原式保留两种号。[Auer–Top 原文，第 307 页](https://pure.rug.nl/ws/portalfiles/portal/14410242/2002JNumberThAuer.pdf#page=6)。

Frobenius 号也在这一个低次数算术代数中确定。沿 R1745 §1 真 $r_{55}=(u(1-u))^{2h-2}/\mathcal H'(u)^2\in\mathbf F_p^\times$；在 $P_k(t)=0$，$\mathcal H'(u)=4(1-t)P'_k(t)$，故 $K=t^{2h-2}/[(1-t)^2P'_k(t)^2]\in\mathbf F_p^\times$。写 $e=1+\mathbf1_{k\ {\rm odd}}$。由上列 $P_k$ 的表示并用 $dY/dt=1-t^{-2}$ 化简，得
$$
 T_\Pi(Y):=\frac{1}{Y^2(Y+4)^e\Pi'(Y)^2}
             = t^h K,\qquad T_\Pi(Y)^p=\epsilon T_\Pi(Y).              \tag{7}
$$
故全部几何超奇边上 $T_\Pi^p=T_\Pi$。若有理无向边的两个方向被 Frobenius 交换，即 $t^p=t^{-1}$，还得 $t^h=1$，因 $\gcd(p+1,N/2)=h\gcd(12,(p-1)/2)=h$。

以 $\mathbf F_p[Y]/(\Pi)$ 表示这些无向边。分母均在该环可逆，(6)、(7) 合起来给真边零的等价式
$$
       H(Y)^p=-T(Y)/(\bar b_h L(Y)),
       \qquad (T_\Pi H)^p=-T_\Pi T/(\bar b_h L).                   \tag{8}
$$
对原 (1752.5) 的三个 $Y_i=Z_i-2$，$A_J(2+Y)$ 整除 $\Pi$，这里避开的固定有限素数、合并或分歧端均沿 R1752 §3。原三倒数失配同零恰等价 (8) 在三次剩余代数 $\mathbf F_p[Y]/(A_J(2+Y))$ 中成立。要取得四个真实椭圆对数全零还须 (1752.3) 的同一原长二点 $\tau(Q)$ 行。迄今未证 (8) 在四个指定 $J$ 上不成立，亦未从单边或部分共轭边非零推广至全部素数。


**单边例。** 原公开核算 run 46663643213、job 142699583781 在 $p=59$ 给 $\gcd(S(2+Y),\Pi(Y))=Y+43$。此边的 $Y=16,\ t=36,41$；两数相乘为一。在 $d=19$ 的原标记 $J_*=-8^3\equiv19$，$(\!-\!19/59)=(2/19)=-1$。由 $\lambda(36)=(4-36)^3/(27\cdot36^2)=19$，$\lambda(41)=46$，且 $1-36=24$ 为 $\mathbf F_{59}$ 的非平方，$t=36$ 正是此源唯一的换位固定方向。故实际标记的固定边也可满足 (8)，而这次另两条共轭边并未满足。前述二十四次幂及 (8) 的简化对全部 $p$ 来自群论和原文定理。[公开运行日志](https://github.com/Rogerhu12/math-research-public/actions/runs/46663643213/job/142699583781)。
