# R1341　原对数补项给出的第二 Padé 对、完整 Bézout 恒等式和两块 Gauss 矩阵

2026-11-29。**已证明。** 取 $p=6N+5>37,\ k=N+1,\ m=3k-1,\ \ell=2N+1$，保持 R1137(T47–52)、R1330、[R1333](R1333-original-global-second-order-Fourier-Cartier-and-logarithmic-Pade.md) 和 [R1339](R1339-original-three-torsion-Fourier-cycles-and-terminal-boundary.md) 的实际椭圆、相对 Fourier 及标记 $R_0=-Q_E=(0,-v)$。本文为区别点和原多项式，将 R1137 的两多项式写作 $P,Q$，将 R1333 的对角坐标 $w^p$ 写作 $P_F$。置 $w=U(R_E),\ x=-w^3/v^2,\ a_0=\delta/(2v^2),\ c=(v^2)^{2k}=a^{p+1}$（$a^3=-v^2$），$\kappa=v^2/c^2$。在 $R_0$ 取 $F(x)=\sqrt{1-x}G_N(x)$，平方根常数为一，$G_N=S_{\Psi}(-v^2x)/a_0$ 为 R1137 的指定多项式。已付
$$
 \deg P=N,\quad \deg Q\le N,\quad QF-P=\varepsilon_0 x^\ell+O(x^{\ell+1}),\quad
 \varepsilon_0 P_N\ne0,\quad P_N=[x^N]P .
$$
定义 $G(\mu,w)=\Phi((U-\mu)^m)(R_E)$、$R(\mu,w)=-[G L]_{\mathrm{pol},\mu}$ 是 R1333 的整有理补项，$L_\mu=\kappa(w\mu-c)/h(\mu),\ h(\mu)=\mu^3+v^2$。$L$ 只在无穷远按 R1333.5 读取，积分常数为零。以下 $g_i=[\mu^i]G,\ r_i=[\mu^i]R$，所以 $g_0=wQ,\ g_1=m a_0 w^2P$。

## 1. 第二实际行与整分母

有真正的多项式 $S,T,A_2,C_2$ 满足 $r_0=S(x),\ r_1=wT(x),\ g_2=A_2(x),\ r_2=w^2C_2(x)$，其中 $\deg S\le N+1,\ \deg T,\deg A_2,\deg C_2\le N$。确实对 $\zeta^3=1$，$g_i(\zeta w)=\zeta^{1+i}g_i(w)$ 为 R1061.51 的实际角色。将 $(\mu,w)$ 换作 $(\zeta^{-1}\mu,\zeta w)$ 时 $G$ 乘 $\zeta$，R1333.5 的每项 $L$ 乘 $\zeta^2$，所以 $R$ 不变，$r_i(\zeta w)=\zeta^i r_i(w)$。各 $g_i$ 的 $w$ 次数至多 $m$，各 $r_i$ 至多 $m+1$；这给所说的界。

令
$$
 \widehat P=(T-Q/c)/(m a_0),\qquad
 D_*=-(-v^2)^\ell/(m a_0 v^2).
$$
则
$$
 \boxed{\quad Q\widehat P-P S=D_* x^\ell,\qquad
       F S-\widehat P=O(x^{\ell+1}).\quad} \tag{1341.1}
$$
第一式直接用 R1333.6 的整 Wronskian
$$
 h(GR_\mu-RG_\mu)=\mu-P_F-\kappa(w\mu-c)G^2. \tag{1341.2}
$$
令 $\mu=0$ 并除 $v^2w^2$，用 $w^{p-2}=(-v^2)^\ell x^\ell$ 即得。

第二式须使用同一个 $R$ 的对角方程。写 $y=\mu-P_F,\ V_a=-V(R_E)^p,\ \psi=\Psi(R_E)$，并令 $\mathcal L_2$ 是 R1333.1 的二阶算子。由 (1341.2) 有 $(R/G)_\mu+L_\mu=y/(hG^2)$。其右侧是 $\mathcal L_2$ 的标准二解 Wronskian 密度，因一次导数系数除最高系数为 $h'/h-1/y$。纯用该导数关系分部，不需要全局选一个对数函数，就得到
$$
 \mathcal L_2R=-8\kappa\,y(w\mu-c)G_\mu-4\kappa(c-wP_F)G.
 \tag{1341.3}
$$
具体地 $\mathcal L_2(G I)=8yhG_\mu I_\mu+
4(yh I_{\mu\mu}+(y h'-h)I_\mu)G$，先取 $I_\mu=y/(hG^2)$ 左式为零，再减去 $I_\mu=L_\mu$ 所给的右项；$(hL_\mu)'=\kappa w$。在 $\mu=P_F$ 代入得
$$
 R_\mu(P_F)+\frac{\psi}{2V_a}R(P_F)
   =\frac{\kappa(c-wP_F)}{V_a^2}G(P_F).
$$
在 $R_0$，$w$ 是参数，$P_F=w^p,\ V_a=-v+O(w^{3p})$，$\psi=-v a_0 w F(x)$ 为准确局部恒等。各整多项式在 $P_F$ 、零点的值相差 $O(w^p)$。代回，得到 $r_1-m a_0 wF r_0-g_0/c=O(w^p)$，其中 $m=-1/2$ 于原域。除以 $w$ 后左边是 $x$ 的完整形式级数；$p-1=3\ell+1$，故它的 $x$ 阶至少 $\ell+1$。这证明了 (1341.1)。

右边 $D_*$ 是单位。比较 $x^\ell$ 最高次项，只有 $-PS$ 能贡献，故
$$
        \deg S=N+1,\qquad -P_N[x^{N+1}]S=D_* .
 \tag{1341.4}
$$
又 $S(0)\ne0$：原标记处 $G(\mu,0)=(-1)^m\mu^m P_N^{\rm Leg}(1+2v^2/\mu^3)$（R1326.4 的逆序零谱），故
$$
 A_2(0)=(-1)^m(v^2)^N\binom{2N}{N},\qquad
 S(0)=-1/(2v^2 A_2(0)).
 \tag{1341.5}
$$
后式由 (1341.2) 求一次 $\mu$ 导再在原双点 $\mu=w=0$ 取值。由 (1341.1)、原第一误差还得 $D_*=\varepsilon_0 S(0)$。尤其 $\gcd(S,\widehat P)=1$：共同根只能在零，而这里 $S(0)$ 是单位。故此为真实的既约 $[N/(N+1)]$ 对，分母未以点值零的向量伪作规范。

同一次导数在整条 $\mu=0$ 上有
$$
 2v^2(g_0r_2-S A_2)=1-\kappa w g_0^2+2\kappa c g_0g_1,\qquad
 \boxed{\quad -2v^2 S A_2\equiv1\pmod{xQ}.\quad} \tag{1341.6}
$$
这里 $h'(0)=0$，而 $g_0r_2=w^3 Q C_2,\;w g_0^2=w^3Q^2,\;g_0g_1=m a_0 w^3 QP$，所以余数保留了 $Q$ 的全部根及重数。设 $d=\operatorname{ord}_0Q$，则在原点给至 $x^d$ 的整个乘积逆。

## 2. 原 Gauss 矩的两个可逆方阵

写 $f_j=[x^j]F=(1/2)_j/(j!(3j+1))$，本节只取 $0\le j\le2N+1$，分母均可逆。则
$$
 M=(f_{i+j})_{0\le i,j\le N},\qquad M_1=(f_{1+i+j})_{0\le i,j\le N}
 \quad\text{均可逆。} \tag{1341.7}
$$
定义 $s(Z)=Z^{N+1}S(1/Z)/S(0)$、$t(Z)=Z^N\widehat P(1/Z)/S(0)$。$s$ 首一，$s(0)$ 单位，$t,s$ 互素；零点不可能是反序带来的共同根，因为 $s(0)\ne0$。由 (1341.1)，
$$
 \frac{t(Z)}{s(Z)}
   =\sum_{j=0}^{2N+1} f_j Z^{-j-1}+O(Z^{-2N-3}).
$$
若 $A(Z)$ 次数至多 $N$ 且系数列在 $M$ 的核内，则 $At/s$ 的 $Z^{-1},\ldots,Z^{-N-1}$ 系数全零。除掉多项式部分，其分子次数小于 $N+1$，故这个商的此段系数全零迫分子为零，即 $s\mid At$。互素和次数界迫 $A=0$。将 $A$ 换为 $ZA$ 证明 $M_1$：若 $M_1 A=0$，同样有 $s\mid ZAt$，而 $s(0)\ne0$。使用的最高系数确为 $f_{2N+1}$。

置 $q(Z)=Z^N Q(1/Z)$，用自然升幂顺序表示系数列。原 contact 本身给出
$$
 M q=P_N e_0.
$$
因为第 $i$ 行就是 $[x^{N+i}]QF$。若 $d\ge1$，则 $Zq$ 次数仍至多 $N$，又有
$$
 M(Zq)=\varepsilon_0 e_N,\qquad M_1q=\varepsilon_0 e_N .
 \tag{1341.8}
$$
由同一卷积的第 $N+1,\ldots,2N+1$ 槽得。特别 $d\ge2$ 等价于 $M^{-1}e_0$ 的最后两坐标均零。大矩阵 (1341.7) 的可逆性本身没有排掉这两个指定坐标同时消失。

## 3. 对数补项和真实三挠第二输出的同一端点

R1339 的 $H_1=\Phi(z_0^k)$，$z_0=(v-V)/(2v)$，作为 $\mu_3$ 不变输入的 Fourier 输出是 $V$ 的多项式。其 $O$ 处最高次数为 $\ell-d$。下面确定它的另外两个端点以及原补项在其中的位置。置 $h_\beta=(1/3)_k/(2/3)_k=2^{1-2k},\ h_\beta^3=2$，为 R1061.23 的原常数。准确有
$$
 H_1(Q_E)=2^{1-4k}\binom mk=4(-1)^N\binom{2N}{N},\qquad
 H_1(-Q_E)=\binom mk=h_\beta H_1(Q_E). \tag{1341.9}
$$
在 $R=Q_E$，源是 $z_0^k g_{-Q_E}$。将源点平移 $T\mapsto T-Q_E$，由 R1339.1 及反号式，其函数为 $(2v)^{1-4k}U^{m-1}(V+v)$。平移后的 Cartier 输出为同一常数乘不变微分；此时 $VU^{m-1}\omega=U^{m-1}dU/2$ 恰当。$U^{m-1}\omega=U^{m-1}(U^3+v^2)^m dU/(2V^p)$，分子次数 $4m-1<2p-1$，唯一槽 $[U^{p-1}]$ 取 $k$ 个 $U^3$，输出为 $\binom mk(v^2)^{m-k}\omega'$。合并 $v$ 和各常数即得首式第一值。

在 $R=-Q_E$，将 $z_0^k g_{Q_E}$ 用 $T\mapsto T+Q_E$，准确为 $-(2v)^{1-3k}U(V+v)^{k-1}$。因 $\omega=dV/(3U^2)$，将 $U^{-1}=(V^2-v^2)^{4k-1}/U^{2p}$ 代入，所读分子为 $(V-v)^{4k-1}(V+v)^{5k-2}$。总次数 $9k-3<2p-1$，故在 $V-v$ 坐标仍只有一个 $p-1$ 槽，取值 $\binom{5k-2}{2k-1}(2v)^{3k-1}$。这给 $-\binom{5k-2}{2k-1}=\binom mk$，其中最后一式逐因子模 $p$ 反射。由 $2^{p-1}=1$ 和 $h_\beta^3=2$ 得两个值的比。再用 R1061.23 的 $(-1)^k m!N!/( (2k-1)!)^2=2^{1-2k}$，及 $(2k-1)/k=-4$ 于本域，得到 (1341.9) 中的中央二项值。

为了固定所比较的源，记
$$
 f_R(U)=-\frac{v^2}{c}\sum_{i=3j+2,\ 0\le j\le N}
           \frac{(-1)^i\binom mi(-v^2)^j U^{m-i}}{i}.
$$
由 $R=-[G L]_{\mathrm{pol},\mu}$ 在 $w=\mu=0$ 取值（$L$ 的 $w$ 部分消去），$\Phi(f_R)(-Q_E)=R(0,0)=S(0)$。而 $f_R(0)=-(v^2/c)(-1)^m(-v^2)^N/m$。将 (1341.5)、(1341.9) 及 $c=(v^2)^{2k}$ 相乘即给
$$
                    R(0,0)H_1(Q_E)=-f_R(0)\ne0. \tag{1341.10}
$$
这条倒数等式使用归一后的真实对数源；它确定的是 $H_1$ 的有限端值，原 $e,K_4$ 所在的最高两槽仍需另外控制。全文为纸面证明。