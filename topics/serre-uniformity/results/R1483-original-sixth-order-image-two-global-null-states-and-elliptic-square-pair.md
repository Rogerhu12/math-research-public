# R1483　原六阶的指定有界源、两个全核解及同一椭圆二次原函数的两条平方行

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述原短链、同源函数及两平方身份**；原 e、K₄ 同时零仍未排除。全文纸证。


取 $p=6k-1\equiv-1\bmod12,\ p>37,\ a=2k,\ N=k-1,\ n=2k-1$。沿用 R1481 的 $V_j=\mathbf F_p[x]_{<j}$、$J_s(x)={}_2F_1(-s,s+a+1;1;x)$、$\Delta J_s=d_sJ_s$，$d_s=2s+a+1$，以及其 (3) 的 $H,H^\dagger,R$。$R J_s=d_s^2J_s$，特设 $\Delta J_n=0$。写 $\Pi_j$ 为 Jacobi 截断，$K_j=\Pi_j\Delta H|_{V_j}$；原物理 $\lambda$ 矩阵是 $(27/2)K_j$。配对为 $\langle f,g\rangle=\int_0^1(1-x)^a fg\,dx$。移动六次盖上的 $Q$ 始终为 R1475–1478 同一 $Q_N(z)$，因此 $J_N(x)=Q(1-x)/Q(1)$。

## 1. 真短块长二链恰等价一个无附加列的全六阶有界方程

若 $d$ 为原 $q_N(\lambda)$ 在零的重数，则
$$
 d\ge2\quad\Longleftrightarrow\quad
 \exists W\in V_{N-1}:\ H^\dagger R H W=J_N
 \quad\Longleftrightarrow\quad J_N\in\operatorname{im}(K_n^2).      \tag{1}
$$
R1481.7 中原 $N$ 截块的末坐标秩一项一般非零。以下通过真正的短链来移除它。

首末邻系数在原区间为单位，故 $K_N$ 在零的几何重数至多一；所有零 Jordan 块均为单链。若 $d\ge2$，R1481.10 给唯一 $T\in V_N$ 满足 $HT=J_N$，故 $K_NT=0,\ K_nT=d_NJ_N$。由长二链取 $W_0\in V_N$ 使 $K_NW_0=T$。$K_nW_0=T+cJ_N$。将 $W_0$ 替为 $W_0-cT/d_N$，全式变成 $K_nW_0=T$。由 R1481.4，$K_n$ 在次数 $j<n-1$ 的最高升项精确非零，故调整后的 $W_0$ 次数恰 $N-2$。再除以 $d_N$，R1481.6 给 (1) 中的 $W$。反之 $K_n^2W=J_N,\ \deg W\le N-2$ 迫 $\deg K_nW=N-1$、$K_nW\ne0$；故 $K_NW=K_nW$ 且 $K_N(K_nW)=0$，确为短块的长二链。

对第二个等价，R1194 HC.6 之前引用的原 $q_n(\lambda)={\rm unit}\cdot\lambda^n$ 及 R1301 的完整谱给 $K_n$ 的特征多项式 $\lambda^n$，同一非零邻系数使其为一个正则幂零块。因而 $\operatorname{rank}K_n^2=n-2$。由上面的最高升项，$K_n^2$ 在 $V_{n-2}$ 上无核，故像正好是完整的像。若 $J_N$ 在像中，取此补空间中的解，最高次数必升二到 $N$，于是解自动在 $V_{N-1}$。这一步没有以局部形式解数目代替截块。

## 2. 两个指定全局核解及第一非齐次高段

令 $S$ 为 R1481.1 的真实多项式源，$H^\dagger S=0,\ \deg S=n-1$。由 R1481.3，$H$ 在 $V_n$ 的每个最高次数都升一且系数为单位，故 $H:V_n\to V_{n+1}$ 单射。$H^\dagger$ 在 $V_n$ 的 $x$ 单项基中是双对角，次数对角 $-4(j+5/6)(j+2/3)$ 只在 $j=N$ 为零，因此 $\ker H^\dagger|_{V_n}=\langle S\rangle$。$R$ 在 $V_n$ 可逆，而 $RJ_n=0$。$K_n^2=H^\dagger R H$ 与上节的核维数二因而给确切的像
$$ H(\ker K_n^2)=\langle J_n,\ R^{-1}S\rangle. $$
这里 $R^{-1}$ 只在 $V_n$ 中取。写
$$
 Z=R^{-1}S-(R^{-1}S)(0)J_n,\qquad HT_1=J_n,\qquad HT_2=Z
 \quad(T_1,T_2\in V_n).
$$
两个逆像都存在且唯一。$K_n$ 对 $\langle\, ,\,\rangle$ 自伴（R1481 的 $\Delta H=H^\dagger\Delta$），整个 $V_n$ 非退化，故 (1) 等价于
$$\langle J_N,T_1\rangle=\langle J_N,T_2\rangle=0.                \tag{2}$$
$J_n$ 不和自身作积分。

更具体地，置 $c_S^*=aN!(a-1)!/(a+N)!$。R1481.1 的一阶式或其积分在 $0$ 展开给
$$ S=c_S^* x^N\sum_{i=0}^N (a)_i x^i/i! . $$
的确积分至 $x$ 的差在 $x^{N+1}$ 才出现，且 $S$ 总次数 $2N$。$R=(2\theta+a+1)^2-4x^{-1}\theta^2$，故 $RZ=S$ 且 $Z(0)=0$ 迫 $\operatorname{ord}_0 Z=k,\ [x^k]Z=-c_S^*/(4k^2)$。完整高段是
$$
 [x^{k+h}]Z=-\frac{c_S^*}{4k^2}
 \frac{(-N)_h^2}{(k+1)_h^2}\sum_{i=0}^h
 \frac{(a)_i(k)_i^2}{i!(-N)_i^2}\qquad(0\le h\le N).             \tag{3}
$$
确将 $d_j^2 Z_j-4(j+1)^2Z_{j+1}=S_j$ 从 $j=N$ 向上解；$d_{k+h}/2=h-N$。分母直至 $h=N$ 全为单位。$H$ 在 $x^j$ 的同次系数 $-4(j+k)(j+a)$ 于 $j\le k$ 都非零，故 $\operatorname{ord}_0T_2=k$，其第 $k$ 项恰为 $[x^k]Z/[-4(2k)(a+k)]\ne0$。相较之下 $T_1(0)=-1/(4ka)$。这些是 (2) 的实际全局解的两个不同端值，并不确定 (2) 中的指定配对。

## 3. 变换后的 Legendre 源、无附加高项的平方导数与椭圆 Hasse 对

对 $u=x/(x-1)$，若 $\deg P\le n$，写 $h(u)=(1-u)^nP(u/(u-1))$。由两次链式法则
$$
 RP=4(1-u)^{1-n}\mathscr L_n h,\quad
 \mathscr L_n=\partial_u\,u(1-u)\partial_u+n(n+1).               \tag{4}
$$
例如 $u'=-(1-x)^{-2}$ 锁定二阶项及正号；一阶系数由 $1-(a+2)x$ 和 $-n=(a+1)/2$ 得 $1-2u$。令 $C_N(u)=\sum_{i=0}^N c_i u^i,\ c_i=\binom{2i}i/4^i$。于是 $Z$ 的变换满足
$$
 \mathscr L_n h_Z=\frac{(-1)^N c_S^*}{4}u^NC_N(u),\qquad
 u^NC_N(u)=-\frac{\partial_u[(1-u)C_N(u)^2]}{n c_N}.              \tag{5}
$$
从 (3) 之前的 $S$ 式，$(1-u)^{n-1}S(x)$ 等于 $(-1)^N c_S^*u^N$ 乘以次数 $\le N$ 的多项式；其前 $N+1$ 项恰是 $(1-u)^{N+a}$（代 $x=-u/(1-u)$），而 $N+a=3k-1=-1/2$ 于底域。第二式来自 $2(1-u)C_N'-C_N=-n c_Nu^N$，末项全保。

(4) 的有界齐次解 $J_n(x)=(1-x)^n\mathsf P_n(1-2u)$，其中 $\mathsf P_n(1-2u)={}_2F_1(-n,n+1;1;u)$。它也是 R1475 §3 的真实椭圆 Hasse 读数：令 $A_{\rm mod}=4u-2$，则
$$[t^n](1-A_{\rm mod}t+t^2)^m=(-1)^n\mathsf P_n(1-2u),\qquad m=3k-1.$$
展开 $(1+t)^2-4ut$，用 $\binom{p-1-2j}{n-j}=(-1)^{n-j}\binom{n+j}{2j}$ 及 $4^j\binom mj=(-1)^j\binom{2j}j$ 即得。两椭圆商原有的相反符号仍在 R1475 的各自帧中。相同 $A_{\rm mod}$ 对应的六次盖参数可取 $z^\sharp=((1-\sqrt x)/(1+\sqrt x))^2$，其平方根取 $-(1-\sqrt x)/(1+\sqrt x)$，使 $(1+z^\sharp)/\sqrt{z^\sharp}=4u-2$。这不是一般的原源纤维 $z=1-x$。

## 4. 固定椭圆上的真实二次原函数

取 $E:y^2=\xi^3-1,\ u=\xi^{-3},\ w=y/\xi^2$，于是 $w^6=u(1-u)^3$。$\omega_E=w\,du/[u(1-u)]=-3\,d\xi/y$ 是全纯无零微分，$D_E=-y\partial_\xi/3$ 表示按它取导数。在曲线函数域上这一公式亦决定 $D_Ey$。若 $T\in V_n$、$Y=(1-u)^{n-1}T(u/(u-1))$，则
$$
 (1-u)^n (HT)(u/(u-1))=-4D_E^2\big(w^2Y(u)\big).                 \tag{6}
$$
证明如下。置 $U=u(1-u)\partial_u$，则 $\theta_x=U$ 且 $U\log w=(1-4u)/6=k+nu=\ell$。代 $T=(1-u)^{1-n}Y$ 入 R1481.3 的右一阶因子，得到 $-(1-u)^{-n}(U+2\ell)Y$；左一阶因子在 $(1-u)^{-n}$ 帧是 $U+\ell$。故结果 $-4(U+\ell)(U+2\ell)Y=-4(w^{-1}U)^2(w^2Y)$，而 $w^{-1}U=D_E$。特别 $T_1,T_2$ 的两条右侧分别是同一 $\mathsf P_n(1-2u)$ 和 (5) 的 $h_Z$。

取原 $J_N(x)$ 为 $HT$ 的指定源。因 $N+a+1=3k=1/2$ 于底域，Pfaff 给
$$J_N(x)=(1-x)^N J_N(u),\qquad f(u)=(1-u)^kJ_N(u).$$
故对应到唯一
$$
 A_E=\xi^{-1}\mathcal B(u),\qquad \deg\mathcal B\le n,\qquad
 D_E^2 A_E=-f(u)/4.                                               \tag{7}
$$
这里即使原 $HT=J_N$ 无有界多项式解，(7) 也定义唯一的源输入。对 $r=3j+1$，实际双导为
$$
 9D_E^2(\xi^{-1}u^j)
  =(3j+1)(3j+1/2)u^j-(3j+1)(3j+2)u^{j+1}.
$$
$0\le j\le n$ 时次数对角均非零：$3j+1\le p-1$，$6j+1<2p$ 且模 $6$ 不可能等于 $p$。终端 $3n+2=p$ 正好消去升项。因此这是两个 $(n+1)$ 维实际函数空间的同构；$A_E$ 仅在 $\xi=0$ 的两个点有至多 $p-1$ 的极（按 $\xi$ 阶），在原点 $\xi=\infty$ 正则。

有完整的端点等价
$$
 e=0\ \Longleftrightarrow\ \mathcal B(1)=0
 \ \Longleftrightarrow\ (1-u)^{k+1}\mid\mathcal B.                \tag{8}
$$
原 $HT=J_N$ 的有界解次数 $<N$，由 (6–7) 及 $w^2=\xi^{-1}(1-u)$ 给 $\mathcal B=(1-u)^n T(u/(u-1))$，从而有显示整除。反之若仅知 $\mathcal B(1)=0$，考察每个 $y=0$、$\xi^3=1$ 的点。$1-u$ 的零阶为二，$A_E$ 作 $y$ 的偶函数，$D_E$ 是单位微分的导数。若 $\operatorname{ord}_{u=1}\mathcal B=r$ 且 $1\le r\le k$，则 $2r,2r-1$ 都是单位，双导的 $y$ 阶正为 $2r-2$，与 (7) 的源恰有 $2k$ 阶零矛盾。$J_N(1)=1/Q(1)\ne0$，故零阶实际恰为 $r=k+1$。此时取 $T=(1-u)^{-n}\mathcal B(u)$ 再写回 $x$：它在 $u=\infty$ 有界，在 $u=1$ 至多 $N-1$ 阶极，其余点正则，所以是 $x$ 的次数 $\le N-1$ 多项式。(6) 给 $HT=J_N$，故 R1481.10 确给 $e=0$。三个二挠点的相同 $u$ 条件来自同一函数而非任意指定三个初值。

## 5. 原第四行与原 Cartier 余核是同一个 $A_E$ 的两条平方

把 R1478 的原 $V$ 保持其 $A_1^{-2}$ 归一并代入 $z=1-u$。它满足
$$
 \boxed{\displaystyle
 \partial_u V(1-u)
   =-\frac{16Q(1)^2}{3}\,u^{a-1}(D_E^2A_E)^2 .}                  \tag{9}
$$
确实 $V'(z)=z^a(1-z)^{a-1}Q(z)^2/3$，而 $Q(1-u)=Q(1)J_N(u),\ a=2k$。原 $V(0)=0,\ (1-z)^a\mid V,\ \deg V\le p$ 的两端条件仍固定其可能的 $z^p$ 项；(9) 的导数单独不能恢复该项。特别 R1478.2 的额外 $\infty$ 行 $M_a=-\Lambda V_p$ 保留。

在 $e=0$ 时，取 R1481.10 的真 $T$，则
$$
 \boxed{\displaystyle
 \langle T,T\rangle
   =-\int_0^1\frac{\mathcal B(u)^2}{1-u}\,du .}                    \tag{10}
$$
右侧被积式此时为多项式。严格核负号及 $p$ 次补偿：由 $\mathcal B=(1-u)^n T(x)$、$dx=-du/(1-u)^2$，原 $(1-x)^a T(x)^2dx$ 成为 $-(1-u)^{-p}\mathcal B^2du/(1-u)$，因为 $a+2n+2=3a=p+1$。设 $I(u)=\int_0^u\mathcal B(t)^2dt/(1-t)$，次数 $\le2n<p$。换元前那一个从 $0$ 起、次数 $<p$ 的原函数，换元后正是
$$
 -\frac{I(u)-I(1)}{(1-u)^p}-I(1).
$$
其导数正确，在 $u=0$ 值零，在 $u=\infty$ 有界，在 $u=1$ 的极严格低于 $p$；与换元来的原函数之差是同一极界下的 $p$ 次幂，故只可能是常数。$x=1$ 对应 $u=\infty$，给 (10)。原 $K_4$ 与 (10) 的乘子是 R1481.11 的 $\delta^2\Gamma\,\mathfrak b_{N-1}^2q_{N-1}(0)/(v_0^2(3N)(3N+1))$。式 (9–10) 的输入相同，一条用双导的平方，另一条用真实有界原函数的平方。作为校准，$\int_0^1 f(u)^2du=1/(a+2N+1)$ 由同一 $J_N$ 的 Jacobi 范数给出。该单位、(5) 的导数和首个高系数均未推出 (2) 的两实际正交式不能同时成立。

**来源。** R1194 及 R1301 的原全 nilpotent 谱。R1475 的移动六次盖及两个椭圆商。R1478 的 $V$ 与 Frobenius 主部。R1481 的原 Jacobi 全谱平方与短块秩一边界。R1313、R1359 已有原六次角色和三挠曲线上的 primitive；本文的新增来源是有界的 $HT=J_N,\ H^\dagger R H W=J_N$ 经 (4)、(6) 送到 (7)，并保留原 $V(1-u)$ 的完整 $p$ 次补和原 $K_4$ 的两端值。全文纸证。
