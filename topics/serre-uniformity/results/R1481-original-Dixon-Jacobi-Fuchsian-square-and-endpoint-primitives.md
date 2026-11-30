# R1481　原 Dixon 的 Jacobi 全谱平方、三个 Fuchs 指标及短块双 Beta 原函数

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述同源恒等与充要条件**；原 e、K₄ 共同零仍未排除。全文纸证。


取 $p=6k-1\equiv-1\bmod12,\ p>37$，$N=k-1,\ a=2k,\ n=a-1$。于 $\mathbf F_p$ 有 $k=1/6,\ a=1/3$。设 $x=1-z$。以下均为 R1194 的原 $q_s(\lambda)$，特别 $q_0=1$。在空间 $V_j=\mathbf F_p[x]_{<j}$ 取配对
$$
 \langle f,g\rangle=\int_0^1(1-x)^a fg\,dx .
$$
需要的空间 $V_n$ 上非退化。本篇的局部微分变量是 $x$；$\lambda$ 是原三对角行的谱参数。

## 1. 原 Jacobi 基、全切点和有界源

定义 $J_s(x)={}_2F_1(-s,s+a+1;1;x)$。R1476/78 的 $Q_s(z)={}_2F_1(-s,s+a+1;a+1;z)$ 满足
$$
 J_s(x)=Q_s(1-x)/Q_s(1),\qquad Q_s(1)=(-1)^s s!a!/(a+s)! .
$$
这是 Jacobi 的反射，可分部或直接在 $1$ 展开证明。$Q_N$ 正是移动六次盖的原 $Q$。置 $d_s=2s+a+1$。由 $J_s=(1-x)^{-a}\partial^s[x^s(1-x)^{a+s}]/s!$ 对 $s<n$ 分部 $s$ 次，得到和所有低于 $s$ 次的正交性与 $\langle J_s,J_s\rangle=1/d_s$。$J_n$ 与 $V_n$ 的交叉也严格正交，因被积次数至多 $a+2n-1=p-2$；不取其未定义的自范数。

同一指定多项式源为
$$
 S(x)=a\,\frac{x^N}{(1-x)^a}\int_x^1 t^N(1-t)^{a-1}dt,\qquad
 c_S=\langle1,S\rangle=2\frac{(n!)^2}{(2a-1)!}.
 \tag{1}
$$
分子原函数在 $1$ 恰有 $a$ 阶零，所以 $S$ 为恰 $2N$ 次多项式，$S(1)=1$。在 $x=0$ 原积分为非零的 $N!(a-1)!/(N+a)!$，故 $S$ 恰有 $N$ 阶零。普通有限积分分部给
$$
 \frac{\langle x^i,S\rangle}{c_S}
 =\frac{(a)_i(k)_i}{(2a)_i(k+1)_i}\qquad(0\le i\le n-1).
$$
具体地先取 $x^{N+i+1}/(N+i+1)$ 的原函数，剩下 $a/(k+i)$ 乘 $\int_0^1 t^{a-1+i}(1-t)^{a-1}dt$。最高原函数次数 $2a+i-1\le p-2$。由此
$$
 \frac{\langle J_s,S\rangle}{c_S}
 ={}_4F_3(-s,s+a+1,a,k;\,1,2a,k+1;\,1)
 =q_s(0)\qquad(0\le s<n).                                      \tag{2}
$$
末等式将由下节同一算子独立证明。在 $s\le N$ 也直接对应 R1471.11：$(s+1)_k(k+s+1)_k=(s+1)_{n+1}$，$a_0^{(s)}=s!n!/(n-s)!$，$W_{n,s+1}=n!(n+1)_{s+1}/(n-s-1)!$，所以 $C_s a_0^{(s)}/W_{n,s+1}$ 为常数乘 $1/(n-s)$，而 $(3s+2)/(n-s)=-3$。$s=0$ 的真实首行亦有 $U_N(1)=0$，原 $q_0=1$ 固定比例。

## 2. 原全谱有一个真局部六阶平方

记 $\theta=x\partial_x$，
$$
 L=-x(1-x)\partial_x^2-[1-(a+2)x]\partial_x,\quad
 R=(a+1)^2+4L,\quad
 H=(3xR+Rx)/4-x+7/9,\quad H^\dagger=(3Rx+xR)/4-x+7/9 .
$$
$R J_s=d_s^2 J_s$，因为 $LJ_s=s(s+a+1)J_s$；$H^\dagger$ 是所用有限度数界内的积分伴随。把 $H,H^\dagger$ 在 $x$ 的单项式上展开，有准确的一阶因式分解
$$
 \begin{split}
 H&=4(\theta+k)\{x(\theta+2/3)-(\theta+a)\},\\
 H^\dagger&=4(\theta+2/3)\{x(\theta+7/6)-(\theta+5/6)\},\\
 R&=(2\theta+a+1)^2-4x^{-1}\theta^2 .                          \tag{3}
 \end{split}
$$
因 $\theta x=x(\theta+1)$，这里因子的先后有用。特别 $H^\dagger x^j$ 的升项系数为 $(d_j+1)(d_j+2)$；$d_{n-1}=-2$ 使 $H^\dagger V_n\subset V_n$。
由 (1) 微分，
$$ x(1-x)S'=[a x+N(1-x)]S-a x^n. $$
这正令 (3) 的 $H^\dagger$ 右因子把 $S$ 送到 $a x^n$，左因子因 $n+2/3=0$ 杀去此项。故 $H^\dagger S=0$。

在 $J_s$ 基下 $x J_s=A_sJ_{s+1}+B_sJ_s+C_sJ_{s-1}$，其中
$$
 A_s=-\frac{(s+1)(s+a+1)}{d_s(d_s+1)},\quad
 C_s=-\frac{s(s+a)}{d_s(d_s-1)},\quad
 B_s=-A_s-C_s=\frac{d_s^2-1-a^2}{2(d_s^2-1)} .
$$
前式来自相邻最高系数之比，后式由 $J_s(0)=1$；中式由正交及上述范数，首个下邻系数为零。所有分母在 $0\le s<n$ 非零。令 $\mathfrak b_s=(s+1)(s+a+1),\ \mathfrak d_s=s(s+a)$。它们是 R1194.6 的两邻系数。于是
$$
 H J_s=-\mathfrak b_s J_{s+1}
          +(\mathfrak b_s+\mathfrak d_s-2/9)J_s
          -\mathfrak d_s J_{s-1}.                               \tag{4}
$$
例如升项给 $A_s[(3d_s^2+d_{s+1}^2)/4-1]=-\mathfrak b_s$。因 $\mathfrak d_{s+1}=\mathfrak b_s$，这个矩阵在基的坐标中对称。用 $H^\dagger S=0$ 和配对于 $H J_s$，再以 (1) 的首值一，即由 R1194 原零谱递推锁定 (2)。$s=n-1$ 的越界 $J_n$ 与 $S$ 也正交，不能利用 $J_n$ 的自范数。

定义 $\Delta J_s=d_s J_s$ 于 $s<n$，并在需要时置 $\Delta J_n=0$。令 $\Pi_j$ 取 $J_0,\ldots,J_{j-1}$ 的分量，$\mathsf K_j=(\Pi_j\Delta H)|_{V_j}$。在 $1\le j\le n$ 的真实截块上，R1194.5–6 的谱方程恰为
$$\lambda I-(27/2)\mathsf K_j .                                 \tag{5}$$
确实原 $(3s+2)=3d_s/2$，原行是 $\lambda+9(3s+2)(\mathscr L+2/9)$，而 (4) 的矩阵为 $-(\mathscr L+2/9)$。因此其行列式与原 $q_j(\lambda)$ 仅差原递推的非零常数首项，在 (5) 中未重定标 $\lambda$。在 $V_n$ 有 $H^\dagger\Delta=\Delta H$（$J_n$ 分量被杀），由 (4) 的坐标对称及 Gram 对角 $1/d_s$ 逐项可核。故
$$
 \mathsf K_n^2=(H^\dagger R H)|_{V_n}.
 \tag{6}
$$
在 (6) 中 $H$ 顶端可能生出 $J_n$，但 $RJ_n=0$ 精确消去，使全六阶微分式合法。在真实 $j<n$ 截块则为
$$
 \mathsf K_j^2=\Pi_j H^\dagger R H|_{V_j}
 -d_{j-1}d_j\mathfrak b_{j-1}^2
    \operatorname{pr}_{J_{j-1}} .                              \tag{7}
$$
因为两步中越界再回来的唯一路径是 $j-1,j,j-1$；系数由 (4) 和两行各自的 $d$ 给出。原 $\lambda^2$ 的矩阵须在 (6–7) 乘 $(27/2)^2$，(7) 的边界在 $j=N$ 本原非零。


## 3. 三个指标表和短块的真实零边界

对 $H^\dagger R H y=(2\lambda/27)^2 y$，首系数除非零常数为 $x^5(1-x)^3$。在 $x=0,1,\infty$ 都是正则奇点。可从 (3) 逐因子看有限点的最大降阶分别为一、三，或将各点的局部参数乘导数写为 Euler 形式。三个指标按其剩余类为
$$
\begin{array}{c|l}
 x=0&0,0,\;1/6,-1/6,\;1/3,-1/3\\
 x=1&0,1,2,\;-a,1-a,2-a\\
 x=\infty&(a+1+j)/2,\quad j=0,1,2,2,3,4 .
\end{array}                                                       \tag{8}
$$
在 $0$，$H x^j$ 的同次项为 $-4(j+k)(j+a)$，$R$ 的降项为 $-4j^2$，$H^\dagger$ 在 $j-1$ 的同次项为 $-4(j-k)(j-a)$；积即 $-64j^2(j^2-k^2)(j^2-a^2)$。在 $1$ 写 $v=1-x$，每一因子对 $v^r$ 的最低项均为 $-4r(r+a)v^{r-1}$，后两次相应降 $r$。在 $\infty$ 对 $x^j$ 的最高项系数为 $d_j(d_j+1)(d_j+2)^2(d_j+3)(d_j+4)$，此处以局部解 $x^{-r}$ 报指标。$\lambda^2$ 项不影响上述分别低一阶、低三阶、高两阶的系数。这是同一原参数作为谱值、在 $x$ 上的局部方程，没有证明 $q_N$ 作为 $\lambda$ 的多项式满足另一个相同指标的微分方程。由最小非负代表可见 $x=0$ 的首个正指标为 $k$，短块的投影边界 (7) 先在 $N=k-1$ 出现。

记 $F$、$J$ 为以下指定的普通多项式原函数：
$$
 F=x^{-k}\int_0^x y^{k-1}J_N(y)\,dy,\qquad
 J(x)=\int_0^x y^{a-1}(1-y)^{a-1}F(y)\,dy .                      \tag{9}
$$
$\deg F=N$，$\deg J=2a+N-1=5k-2<p$。由 (3)
$$
 q_N(0)=0\ \Longleftrightarrow\ J(1)=0,\qquad
 T=-\frac{J(x)}{4x^a(1-x)^a}\in V_N
 \quad\text{在该条件下唯一满足 }HT=J_N .                          \tag{10}
$$
详细地，$(\theta+k)F=J_N$，且次数至 $N$ 的对角 $j+k$ 都是单位。$B=x(\theta+2/3)-(\theta+a)$ 满足
$$
 BT=-x(1-x)[x(1-x)]^{-a}
           \partial_x\{[x(1-x)]^a T\}.
$$
所以 $BT=F/4$ 的正则解必为 (10) 的有理式。在上述次数范围内没有额外的 $p$ 次幂项：若 $T\in V_N$，则 $[x(1-x)]^aT$ 次数至多 $2a+N-1<p$，其在 $0$ 必为零。反之 $J$ 在 $0$ 有 $a$ 阶零，且 $J'$ 在 $1$ 至少有 $a-1$ 阶零；若 $J(1)=0$，由于 $\deg J<p$ 得 $(1-x)^a\mid J$，商次数 $N-1$。这完整支付了普通多项式解与端值的等价。

为识别到原谱，写 $T_0=\sum_{s<N}q_s(0)J_s$。由 (4)，
$$ H T_0=\mathfrak b_{N-1}q_N(0)J_{N-1}-\mathfrak b_{N-1}q_{N-1}(0)J_N.$$
若 $q_N(0)=0$，则 $q_{N-1}(0)\ne0$ 由原不可约两侧系数和 $q_0=1$，故 $T=-T_0/(\mathfrak b_{N-1}q_{N-1}(0))$。反之 $HT=J_N$ 迫 $V_N$ 的截矩阵有非零核，沿首行逐格确定即迫 $q_N(0)=0$。这里没有把相邻高范数当作原谱导数。

因此在 $e=0$ 时原第四行带真实单位尺度为
$$
 \boxed{\displaystyle
 K_4=\frac{\delta^2\Gamma\,\mathfrak b_{N-1}^2 q_{N-1}(0)}
              {v_0^2(3N)(3N+1)}
             \int_0^1(1-x)^a T(x)^2\,dx .}                         \tag{11}
$$
$v_0$ 是 R1194 的非零 Weierstrass 常数，$\delta,\Gamma$ 同原规范。确因 $\langle T_0,T_0\rangle=\sum_{s<N}q_s(0)^2/d_s$ 且 $3s+2=3d_s/2$，套 R1194.19、HC.8 即得 (11)。$T(0)=-1/(4ak)$；因为 (9) 中 $F(0)=1/k$。若 (11) 的积分也为零，则还有唯一普通多项式 $P_*$ 满足
$$
 x(1-x)P_*'+[1-(a+2)x]P_*=T^2,\qquad \deg P_*\le 2N-3.
$$
确将 $\int_0^x(1-y)^aT(y)^2dy$ 同时除以 $x(1-x)^{a+1}$；次数低于 $p$，两端与逆向均合法。这给同一 $J_N=Q(1-x)/Q(1)$ 上两次有界原函数和一条平方原函数的准确联合条件；尚未排除它们同时存在。

## 4. Gegenbauer 的原乘法列与端点反射

可独立核查 (1) 的来源。取 $G_s={}_2F_1(-s,s+a+1;k+1;z)$，$W=z^a Q,\ W_s=z^a Q_s$。逐系数有
$$ W_s^{(k)}=(a!/k!)z^k G_s. $$
R1471 的全切点有限和还可写成
$$
 q_s(0)=\frac{(-1)^N n!}{k!N!B_0}
 \int_0^1 z^k(1-z)^k G_N(z) z^N G_s(z)\,dz,\quad
 B_0=\frac{(n!)^2}{(2a-1)!},\quad 0\le s<n .
$$
确实对 $G_s$ 的第 $i$ 项用 Beta 矩 $(a)_i/(2a)_i$ 和 $\partial^N z^{N+i}/(N!z^i)=(k)_i/i!$；将该 $N$ 次导数移到 $z^n(1-z)^n$，其导数是 $(n!/k!)z^k(1-z)^kG_N$，含 $i=0,s$ 两端。特别两个 $k$ 阶导都作用于同一个 Jacobi 族。若定义
$$
 A_Q(z)=\partial_z^k[(1-z)^k z^{-1}\partial_z^k(z^aQ(z))],
$$
则它是 $2N$ 次多项式，分部 $k$ 次给 $q_s$ 为同一单位乘 $\int_0^1 z^aQ_s A_Q$。在 $0$ 因 $W_s$ 有 $a$ 阶零，在 $1$ 因括号有 $k$ 阶零，所有分部边界都消失。

更具体的 Jacobi 反射 Beta 算子为
$$ (\mathcal T f)(z)=a\int_0^1(1-u)^{a-1} f(1-zu)\,du .$$
$Q_s(1-zu)=Q_s(1)J_s(zu)$，各单项式的 Beta 因子立刻给 $\mathcal T Q_s=Q_s(1)Q_s$，所以它在此旗内对 $z^a dz$ 自伴。还有整多项式图像
$$
 \mathcal T A_Q(z)=-a! S(1-z).
$$
将算子写成 $a z^{-a}\int_0^z(z-u)^{a-1}f(1-u)du$，把 $A_Q$ 外面的 $k$ 次导数移到核，$0$ 端有 $u^k$、$z$ 端有 $(z-u)^{a-1}$。因为 $k$ 偶、$G_N(1-u)=-G_N(u)$，所得为
$$
 -\frac{(a!)^2}{k!N!}z^{-a}
   \int_0^z(z-u)^N u^k(1-u)^N G_N(u)\,du.
$$
代 $u^k(1-u)^kG_N=(k!/n!)\partial_u^N[u^n(1-u)^n]$，再分部 $N$ 次，使用
$$ \partial_u^N[(z-u)^N/(1-u)]=N!(z-1)^N/(1-u)^{N+1} .$$
两端先前的零仍足够，遂得 (1) 的原函数和系数 $-a!$。所有计算在最高被积次数低于 $p-1$ 的范围完成；$\mathcal T$ 所用单项最高为 $2N$。本篇的固定 Fuchs 方程与 (7)、(9–11) 保留原截块；一般有限域平方和的非消失没有作为前提。

**来源。** R1194.5–6、.19 及 HC.8 的原 Hahn 扩大、Dixon 谱参数和物理 $e,K_4$ 单位。R1471.11 的真实 balanced 全切点臂。R1475–1476 的实际移动 $Q$、Jacobi 规范及其同源的有限 Beta 配对。全文为纸证。
