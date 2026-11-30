# R1539　两臂同一多项式、原 Cauchy 留数的 Hasse 族及平方原函数的两个无穷标记

2026-11-30。Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明：原两臂同一输入、旧Cauchy核的物理Hasse来源及真平方原函数两端；原两读数共零仍开放。**

取 $p=6k-1\equiv 11\bmod12,\ p>37,\ N=k-1,\ n=2k-1,\ a=2k,\ m=3k-1$。系数在 $\mathbf F_p$ 中。下标 $k,N,n,a,m$ 始终取上述非负整数表示。以下两次比较分别保留 R1537 的实际截尾和 R1334 的实际核向量。

## 1. 一个 $J$ 在两个臂上的全部读数

令 $C_r=(k)_r^2/[(1-a)_r r!]$，$D(T)=\sum_{r=0}^N C_r\binom{n+T+r}n$，$R(T)=n!D(T)/(T+k)_k$。R1537 证明 $\deg R\le N$，$e=0\iff R(0)=0$。置
$$
 A_-=(-1)^{n+k}n!/k!,\qquad
 b_h=\frac{(-n)_h(1/2)_h(a)_h}{h!(1+k)_h(1+a)_h},\quad
 K_t=\sum_{0\le h<t} b_h,\quad
 Q_h=\frac{(1-a)_h^2}{h!(3k)_h}.
$$
$b_h$ 可用到 $h=n$，$K_0=0$。在 $e=0$ 时取 $J(T)=R(T)/T$，$\deg J\le N-1$。令
$$
 H_t=\frac{(1-k)_t(a)_t}{(1-a)_t^2},\qquad
 \widehat H_j=\frac{(1-k)_j(1+a)_j}{(1+k)_j^2}.
$$
对原 $\mathscr R=\mathfrak W(\operatorname{rem}_{\Pi}(G_m\Phi))$ 有
$$
 \mathscr R=-\frac{\kappa_{37}a Q_N}{A_-}
 \sum_{\substack{0\le t,j\le N\\t+j>N}}
          H_t\widehat H_j J(t)J(j+1/2).
 \tag{1}
$$
这里 $\kappa_{37}=g_*k d_N B_0(k)_k/(4A_G n!)$ 正是 R1537.7 的原单位，亦即 $\mathscr R=\kappa_{37}\sum_{t=1}^N H_tJ(t)K_t$。$g_*=k(1/3)G(1/2)$，$d_N=(5/6)_N(2/3)_N/[(4/3)_N(7/6)_N(2N+1)]$，$B_0=(1+k)_N^2(N!)^2/[(1-k)_N(3/2)_N N!(5/3)_N]$；$A_G$ 为 R1537 保留的原 Wilson 规范。故与 $K_4$ 的比率仍是 R1533/35 的比率。

确实 R1537.5 给 $R(-a-h)=A_-(3k)_h^2/[(4k)_h(1+k)_h]$，$0\le h\le N$。由于 $4k=1-a,\ 3k=1/2,\ -n=1-a$，
$$
 b_h=-aQ_h J(-a-h)/A_- .
$$
将 $h=N-j$ 代入，$-a-h=j-m=j+1/2$，倒序阶乘给出 $Q_{N-j}/Q_N=\widehat H_j$。不把 $t+j=N$ 添入严格前缀。两权确由一个方程给出。令 $\theta=z\partial_z$，$\mathcal O=(\theta-a)^2-z(\theta+1-k)(\theta+a)$，则
$$
 \mathcal O\sum_{t=0}^N H_t z^t=a^2,\qquad
 \mathcal O\left(z^{1/2}\sum_{j=0}^N\widehat H_jz^j\right)=k^2z^{1/2}.
$$
按相邻比直接相消；第二式在可分二盖上取 $\theta z^{1/2}=z^{1/2}/2$。两个顶阶的升因子各是 $N+1-k=0$ 与 $N+1/2+a=0$；两种首强迫都保留。

## 2. 返回 R1334 的同一 Cauchy 块

置 $U_j=(-N)_j(3k)_j/(1-a)_j^2$，$x_j=U_j b_j$，$0\le j\le N$。无须先假设 $e=0$，有
$$
 R(0)=\frac{A_-(a)_k}{aN!}\sum_{j=0}^N x_j.
 \tag{2}
$$
在 $e=0$ 时有
$$
 \mathscr R=-\frac{\kappa_{37}A_-(a)_k}{aN!}
   \sum_{t,j=0}^N\frac{U_tK_t\,x_j}{a+t+j}.
 \tag{3}
$$
证明用 $J_*$ 表示在 $-a-j$ 上插值 $R(-a-j)/(-a-j)$ 的次数 $\le N$ 多项式。上节比值对这些逐点商无条件成立，Lagrange 分母为 $(-1)^j j!(N-j)!$，从而
$$
 J_*(T)= -\frac{A_-}{aN!}(T+a)_k\sum_{j=0}^N\frac{x_j}{T+a+j}.
$$
$R(T)-TJ_*(T)$ 整除以 $(T+a)_k$，商为 $-[T^N]J_*$，代入 $T=0$ 即 (2)。若 $e=0$ 则商为零，$J=J_*$。利用 $H_t(t+a)_k=(a)_k U_t$，这来自 $a+k=3k$，代入 R1537.7 即 (3)。全域 $a\le a+t+j\le 4k-2<p$，$(1-a)_j=(-n)_j$ 在所用范围为单位。

R1334 的 $I_2=\{3j+2:0\le j\le N\}$，$(C_{22})_{i,l}=1/(i+l)$。此处
$$
 \frac1{a+t+j}=-3(C_{22})_{3(N-t)+2,\;3(N-j)+2}.
$$
所以 (2) 是同一输入 $x$ 的总和，(3) 是其经真实 $C_{22}$ 后与 $U_tK_t$ 的配对。R1334 的规范 $\xi_i=\operatorname{Res}_{T=-i} f(T)dT$，$f=\prod_{s\in I_0}(T-s)/\prod_{i\in I_2}(T+i)$，$I_0=\{3,\ldots,3N\}$ 取三的倍数。它另有如下源。写 $\xi^\#_j=\xi_{3(N-j)+2}$。从
$$
 \xi_{3s+2}=\frac{(s+1+2/3)_N}{(-1)^{N-s}s!(N-s)!}
$$
取相邻比，得到
$$
 L(y)=\sum_{j=0}^N\frac{\xi^\#_j}{\xi^\#_0}y^j
 =\sum_{j=0}^N\frac{(-N)_j(k)_j}{(j!)^2}y^j
 =\mathsf P_N(1-2y),
 \tag{4}
$$
$\mathsf P_N$ 为 $\mathsf P_N(1)=1$ 的 Legendre 多项式。因而对于规范原函数
$$
 I(y)=\int_0^y z^n L(z)^2\,dz
$$
有 $\xi^{\mathsf t}C_{22}\xi=-(\xi^\#_0)^2 I(1)/3$。这一步只积分次数 $\le n+2N$，$\deg I=2a-2<p$。由 R1334.2/.4，原 $e$ 为该二次式乘固定单位 $-2vK(\det H)^2/\det C_{22}$，其中 $v,K,H$ 保 R1334 规范。于是 $e=0\iff I(1)=0$。上述 $x$ 与 $\xi^\#$ 的定义分别来自 (2)、(4)，未将其互换。

## 3. 同一个 $\xi$ 多项式在第四读数的两个实际椭圆商上

在 R1475 的属五族 $y^2=(1-X^6)(1-zX^6)$ 中，记 $A(z)={}_2F_1(-n,-m;1+k;z)$，$A_h=[z^h]A$。原 $\chi^4$ Hasse 标量为 $(-1)^n\binom mn A(z)$，另一 $\chi^2$ 分量还乘 $z^k$。上文 $b_h=aA_h/(a+h)$ 由 $-m=1/2$ 得到；完整有界原函数
$$
 H_a(z)=az^{-a}\int_0^z x^{a-1}A(x)dx=\sum_{h=0}^n b_hz^h
$$
和 R1475 以 $k+h$ 为除数的原函数有不同边界。由于实际 $A(z)=z^n A(1/z)$，且 $a+n=-a$，有
$$
 b_{n-h}=-b_h,\qquad H_a(z)=-z^n H_a(1/z),\quad
 H_a(1)=0,\quad H_a'(1)=aA(1)\ne0,\quad K_{a-t}=K_t\quad(0\le t\le a).
 \tag{5}
$$
这里 $(\theta+a)H_a=aA$，$a+h\le a+n<p$，$A(1)=\binom{2m}n/\binom mn$。$K_t$ 是严格截至 $t-1$ 后才在 $z=1$ 取值，不能以 $H_a(1)$ 取代。

先核通用短模型 $Y^2=x^3-3x+2v_*$、$\omega=dx/(2Y)$ 的字面 Hasse：
$$
  [x^{p-1}](x^3-3x+2v_*)^m=3^m\mathsf P_N(v_*).
 \tag{6}
$$
左端 $v_*^{N-2j}$ 系数为 $m!(-3)^{1+3j}2^{N-2j}/[(n-j)!(1+3j)!(N-2j)!]$，$0\le j\le\lfloor N/2\rfloor$。这些是全部项，因为三种选取数须为 $n-j,1+3j,N-2j$。对应相邻比等于 Legendre 系数比 $-(N-2j)(N-2j-1)/[(2j+2)(2N-2j-1)]$：使用 $(27/4)(n-j)(2j+2)(2N-2j-1)=(3j+2)(3j+3)(3j+4)$。各阶乘小于 $p$。在 $v_*=1$ 形如 $(x-1)^{p-1}(x+2)^m$，所取系数为 $3^m$，故定标。

现取 $r^2=z,\ A_{\rm mod}=r+r^{-1}$，$\epsilon=\pm1$。R1475 的真实两个椭圆商为
$$
 E_\epsilon:Y^2=(u+2\epsilon)(u^3-3u-A_{\rm mod}).
$$
设 $d=-A_{\rm mod}-2\epsilon,\ c_\epsilon=5-2\epsilon A_{\rm mod},\
 d_\epsilon=A_{\rm mod}^2-14\epsilon A_{\rm mod}+22$。置 $V=3+d/(u+2\epsilon),\ Z_1=dY/(u+2\epsilon)^2$，直接展开给
$$
 Z_1^2=V^3-3c_\epsilon V+d_\epsilon,\qquad du/(2Y)=-dV/(2Z_1).
$$
取 $\lambda^4=c_\epsilon,\ s=\lambda^2$，再作 $(V,Z_1)=(\lambda^2 x,\lambda^3Y_*)$ 得 $v_*=d_\epsilon/(2\lambda^6)$。字面 Hasse 乘 $\lambda^{p-1}$，微分的负号因 $p-1$ 偶消去。原归一槽 $[T^n](T^2-A_{\rm mod}T+1)^m$ 乘 $r^n$ 还原，$du/Y$ 拉回属二商为 $(x-\epsilon)dx/y_2$，Cartier 交换两个方向，各乘同一归一槽，故本征值为该槽乘 $-\epsilon$。综上有
$$
 (-1)^n\binom mn A(r^2)=-\epsilon r^n 3^m\lambda^{p-1} L(b(-s)),
 \quad b(s)=\frac{(s-1)(s+3)^3}{16s^3}.
 \tag{7}
$$
事实上从 $A_{\rm mod}=\epsilon(5-s^2)/2$ 得 $v_*=(s^4+18s^2-27)/(8s^3)$ 及 $(1-v_*)/2=b(-s)$。这是 R1525/27 对应的同一个 $b$。在 (6) 每一项中 $\lambda^{p-1}v_*^{N-2j}=2^{-N+2j}c_\epsilon^{1+3j}d_\epsilon^{N-2j}$，故没有遗留分支选择。对 $A_{\rm mod}$ 的次数至多 $2N+1=n$，乘 $r^n$ 后无 $r=0$ 分母。$c_\epsilon=0$ 时 $d_\epsilon=-27/4$，所以此处零为简单；$r=\pm1$ 的奇异纤维读清母恒等式及 $A(1)$。$r=0,\infty$ 分别用 $A(0)=1$、$[z^n]A=1$。这给出 (3) 外权的整来源，仍保留 (5) 的前缀。

## 4. 原平方原函数与两份 $B=\infty$ 标记

R1486 标记族写成 $Y^2=x^3-3ux-v$，其中 $v=2B-1,\ v^2=1+4u^3$，$u=-bs=-U/\gamma$。以 $P(B)$ 表示原首一 Jacobi 多项式，则这个模型的 Hasse 为 $-uP(B)$。取 $D_*^2=u$，并设
$$
 t=(v+1)/(2D_*^3),\qquad t^{-1}=(v-1)/(2D_*^3),\quad
 B=\frac{t^2}{t^2-1},\quad X=1-B=-\frac1{t^2-1},\quad
 y=\frac{(t+1)^2}{4t}.
$$
选 $\lambda^2=D_*$ 用 (6)，模型参数为 $v_*=-v/(2D_*^3)$，$y=(1-v_*)/2$。比较真实标量得 $-D_*^2P(B)=3^m D_*^m L(y)$。因 $2-m=-3N$，$D_*^3=t/(t^2-1)$，两边在 $t$ 线上给出整分式身份
$$
 L(y(t))=-3^{-m}\left(\frac{t^2-1}{t}\right)^N P(B(t)).
$$
再用 R1525 的实际 $W'=X^aP^2/3,\ W(1)=0$，得到
$$
 dI(y(t))=-\frac{3}{2\,4^a}(t+1)^p(t-1)
       \left(\frac{(t+1)(t-1)^2}{t^2}\right)^a\,dW(B(t)).
 \tag{8}
$$
直接核尺度时，$3^{2m}=1$，左端为 $4^{-a}(t+1)^{p-2}(t-1)^n t^{-(4k-1)}P(B)^2dt$；$dW=-(2/3)t(t^2-1)^{-a-2}P(B)^2dt$，$a$ 偶。右式中的 $p$ 次因子保持在原位置。

有界原函数为字面 $I(y(t))$，在 $t=0,\infty$（分别 $B=0,1$）各有恰 $2a-2<p$ 阶极，其余无极。$B=\infty$ 的两个原像 $t=-1,+1$ 各是 $B$ 的一阶极。$y$ 在前者有二阶零，且 $I$ 在 $y=0$ 有恰 $a$ 阶零；在后者 $y-1$ 有二阶零，$I'(1)=L(1)^2=1$。故 $I(y)$ 在 $t=-1$ 的零阶恰为 $2a$，在 $+1$ 的常数为 $I(1)$，去掉常数后零阶恰二。此常数由 (4) 精确读取 $e$。两极阶小于 $p$ 也表明在指定极界中同一微分的原函数最多差常数，$t=-1$ 的规范已固定它。这里得到与实际 $W$ 的微分和端点关系；(8) 自身不解原 P3 的 $W(\beta)^p$ 所有条件，(2) 与 (3) 的两个读数共同零仍待排除。

来源：R1334.2–5、R1475、R1486.5–7、R1525/27、R1533/35/37。全文纸证。

**根核验。** 同一 $R$ 的负臂插值、首系数和完整严格前缀分别核定 (1–3)，并回读 R1334 的实际 $\xi,H$ 与 (1334.2–4) 全尺度。R1475 §2–3 原两个椭圆商的拉回微分、本征负号及相同 $n$ 槽给 (7)，所有简并参数以清母多项式延拓。R1486 (5–7) 的同一 $u=-bs$、$v=2B-1$ 使字面 Hasse 为 $-uP$；(8) 的 $4^{-a}$、$3/2$、完整 $(t+1)^p$ 和两个 $B=\infty$ 端逐项保留。没有把 $I(1)=0$ 变成全部 P3 条件，亦未混同 $x_j$ 与 $\xi_j^\#$。
