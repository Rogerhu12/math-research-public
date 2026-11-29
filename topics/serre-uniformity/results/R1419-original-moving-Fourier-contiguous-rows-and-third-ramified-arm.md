# R1419　原 Fourier 移动分支的两条平移相邻行、属二异常图与四点分歧的第三臂

设 $p=6k-1=6N+5>37,\ m=3k-1,\ M=2k-1$，几何底域为 $\mathbf k$。保留原 $E:V^2=U^3+b,\ b=v^2=-108,\ v^p=-v,\ Q=(0,v)$，$\omega=dU/(2V)$，$D=d/\omega$，$F$ 为 $\mathbf F_p$ 模型的相对 Frobenius。原 $D\Psi=\delta\ne0,\ \Psi=VU S_\Psi(U^3),\ S_\Psi(0)=a_0=\delta/(2b)$。在 Picard 轴 $S$ 记
$$
 w=U(S),\quad P=w^p,\quad V_a=-V(S)^p,\quad \psi=\Psi(S),\quad h(w)=w^3+b.
$$
原刚化核的线性相对 Fourier 记为 $\Phi$，$\Phi(1)=1,\ \Phi^2=[-1]^*$；$\mu$ 是外部标量。取 $\sigma=\pm1$，令
$$
 J_\sigma=S+\sigma Q,\quad a_\sigma=(V(S)-\sigma v)/w,\quad
 g_\sigma=g_{-\sigma Q}(J_\sigma),\qquad
 g_{\sigma Q}(T)=K(T,-\sigma Q)=U(T)/(V(T)-\sigma v)^{2k}.
$$
对 $f\in L((p-1)O)$ 且 $f(\sigma Q)=0$ 的原合法输入，$W_\sigma f(T)=g_{\sigma Q}(T+\sigma Q)f(T+\sigma Q)$。这仍在同一个 $L((p-1)O)$：乘 $g_{\sigma Q}$ 消去 $O$ 处至多 $p-1$ 的极，只在 $\sigma Q$ 留至多 $p-1$ 的极，再平移把它移到 $O$。以下用三条实际多项式
$$
 G(\mu,w)=\Phi((U-\mu)^m)(S),\quad
 H_\sigma(\mu,S)=\Phi\big(W_\sigma((U-\mu)^m-(-\mu)^m)\big)(J_\sigma),
 \quad A_\sigma=(m-\mu\partial_\mu)H_\sigma.
$$
$H_\sigma$ 是 R1345.1 的原先减常数输入，现连同 Picard 轴移动。$P a_\sigma^p=\sigma v-V_a$，$a_+a_-=w$。下文全图等式含有两条真正的 $\mu$ 分支；固定 $\mu=0$ 或仅取 Laurent 多项式部分不能确定其交长。写 $q=1+3d$，$d$ 是 R1305.1 的实际共同重数。

## 1. 精确移动的源核

先取一般 $S$、源点 $T$，写 $A=-FS=(P,V_a)$，$h_T^B=(V(T)+V(B))/(U(T)-U(B))$。在 $T$ 轴有
$$
 \frac{g_{\sigma Q}(T)K(T-\sigma Q,J_\sigma)}{K(T,S)}
 =-\frac1{g_\sigma}\left(1+\frac{h_T^{\sigma Q}-h_T^A}{a_\sigma^p}\right).       \tag{1419.1}
$$
原 R1061.57 以 $(p-1)[O]+[-FS]-F^*[S]$ 为 $K(T,S)$ 的源除子，$O$ 处刚化首项为 $t^{p-1}$，$t=-U/V$。因 $FQ=-Q$，移动核的 $p$ 重极与原核相消；其简单零移到 $\sigma Q-FJ_\sigma=A-\sigma Q$。左边完整除子为 $[-\sigma Q]+[A-\sigma Q]-[\sigma Q]-[A]$。$h_T^{\sigma Q}-h_T^A$ 的两个 $O$ 处单极及常项相消，在 $\sigma Q,A$ 各有单极；它与 $1$ 构成 $L([\sigma Q]+[A])$ 的基。左边在 $O$ 的值是 $K(-\sigma Q,J_\sigma)=-1/g_\sigma$，用原严格互易。又 $h_T^{\sigma Q}-h_T^A$ 在 $T=-\sigma Q$ 的值为 $(V_a-\sigma v)/P=-a_\sigma^p$。两次取值唯一确定 (1419.1)，随后作函数域延拓。

令 $\langle f\rangle=C_{T,\mathrm{rel}}(fK(T,S)\omega_T)/\omega_{FT}$，在超出原 Fourier 极界时仍保其有理输出。将 $H_\sigma$ 的源平移 $T\mapsto T-\sigma Q$；可分平移在 Cartier 靶上产生 $-F(\sigma Q)$ 平移，而所求总输出为标量，不改变它。对 $f_\mu=(U-\mu)^m-(-\mu)^m$，分部用 $D_T\log K=h_T^A+\psi$，得 $\langle-h_T^A f_\mu\rangle=\langle Df_\mu\rangle+\psi\langle f_\mu\rangle$。写 $I_\mu=f_\mu/U,\ \theta=\mu\partial_\mu$，则
$$
 h_T^{\sigma Q}f_\mu+D f_\mu=\sigma v I_\mu+V\theta I_\mu/m.
$$
确实 $I_\mu+2\partial_Uf_\mu=-\mu((U-\mu)^{m-1}-(-\mu)^{m-1})/U=\theta I_\mu/m$，用 $2m=-1$。所以
$$
 -a_\sigma^p g_\sigma H_\sigma
 =(a_\sigma^p+\psi)(G-(-\mu)^m)+\sigma v\langle I_\mu\rangle+
     \theta\langle V I_\mu\rangle/m.                                \tag{1419.2}
$$
$VI_\mu$ 的可能越界项仅为与 $\mu$ 无关的 $VU^{m-1}$；(1419.2) 的 $\theta$ 杀去此项，未把它本身当作原空间的标量。

## 2. 两个相邻行与第三个图

记 $B_0=\langle D(U-\mu)^m\rangle=-2\partial_\mu\langle V(U-\mu)^m\rangle$。二项系数逐项给 $(m-\theta)\langle I_\mu\rangle=-G_\mu,\ (m-\theta)\langle V I_\mu\rangle=B_0/2$，第二式按上节的有理读取。R1323.3 原双分部给 $(P-\mu)\partial_\mu B_0=(V_a-(P-\mu)\psi)G_\mu+\psi G/2$。对 (1419.2) 作 $m-\theta$，利用它与 $\theta$ 交换并杀掉 $(-\mu)^m$，再用 $P a_\sigma^p=\sigma v-V_a$ 合并，得到
$$
 a_\sigma^p g_\sigma(P-\mu)A_\sigma
 =(\sigma vP-a_\sigma^p\mu^2)G_\mu+
       \tfrac12\{a_\sigma^p(P-\mu)+P\psi\}G .                       \tag{1419.3}
$$
等价地，置
$$
 E_0=2(P+\mu)G_\mu+G,\qquad J_0=(2V_aG_\mu+\psi G)/(\mu-P).
$$
其中 $J_0$ 为 $\mu$ 多项式，因为 R1323、R1333.1 的原对角式是 $2V_aG_\mu(P,w)+\psi G(P,w)=0$；不在某个特殊纤维先取消零因子。$E_0,J_0$ 的次数均至多 $m-1$，前者用 $2m+1=0$。准确有
$$
                   2g_\sigma A_\sigma=E_0-(P/a_\sigma^p)J_0.        \tag{1419.4}
$$
在 $wV(S)\ne0$ 的有限轴上，$g_\sigma,a_\sigma$ 是单位，且 $P/a_+^p-P/a_-^p=-2v/P$，故两移行的理想是 $(E_0,J_0)$。若两者共零，则 $G,G_\mu$ 不能都零：R1330.1 的唯一可能是 $\mu=P$ 的恰双根，而此时 $J_0(P)=2V_aG_{\mu\mu}(P)$ 非零。由
$$
 V_a E_0-(P+\mu)(\mu-P)J_0=\{V_a-(P+\mu)\psi\}G,\qquad
 \psi E_0-(\mu-P)J_0=2\{(P+\mu)\psi-V_a\}G_\mu
$$
可见 $\psi=0$ 处没有这两行的有限共零。$\psi\ne0$ 处整个共零概形在图 $\mu=R(w)=V_a/\psi-P$ 上，局部理想恰为 $(\mu-R(w),J_0(R(w),w))$。确实在共零处 $G,G_\mu$ 至少一个为单位，上面两式先给 $\mu-R$；在该图上第二式给 $E_0=(R-P)J_0/\psi$。这还包括 $R=P$ 的情形。二挠处 $V_a=\psi=0$，本句不在其上断言两移行仅有一个共同根。

## 3. 每个单臂的真实异常曲线及范数

在有限 $w\ne0,\ V(S)\ne0$ 处，R1330 已证明 $G$ 的纤维不是全单根，就是在 $\mu=P$ 有唯一恰双根。后一情形，令 $\mu\to P$ 于 (1419.3)，$(\sigma vP-a_\sigma^p P^2)=PV_a\ne0$，从而 $A_\sigma(P)=-PV_aG_{\mu\mu}(P)/(a_\sigma^p g_\sigma)\ne0$。在其它 $\mu$ 的共同零点，$\mu-P$ 及 $G_\mu$ 均为单位，(1419.3) 给整局部理想
$$
 (G,A_\sigma)=(G,\mu^2-\lambda_\sigma^2),\qquad
 \lambda_\sigma^2=\sigma vP/a_\sigma^p=\frac{2b}{U(J_\sigma)^p}.    \tag{1419.5}
$$
末等号用 $( -\sigma v\,a_{-\sigma})^p=\sigma vP/a_\sigma^p$ 与 $U(J_\sigma)a_{-\sigma}=-2\sigma v$，后者直接是 R1339.1 的加法式。$\mu=P$ 不在此异常图上，因为否则 $V_a=0$。该图的正规化就是原 genus two
$$
 C:\quad y^2=U(J_\sigma),\quad V(J_\sigma)^2=y^6+b,\qquad
        S=J_\sigma-\sigma Q,\quad \lambda_\sigma=(c/y)^p,\quad c^2=2b .
$$
在 $U(J_\sigma)$ 非零有限的开放上，这个双盖用 $\lambda_\sigma$ 也生成：$y^p=y\,U(J_\sigma)^m$，且其平方类正是 $U(J_\sigma)$。$\pm c$ 交换两支。

若 $N_G(H)$ 指 $H$ 在 $(-1)^mG$ 的全部 $m$ 个根上的积（即该首一代数中乘 $H$ 的行列式），则
$$
 N_G(A_\sigma)=(-1)^{m(m+1)/2} c_\Delta
             \frac{G(\lambda_\sigma,w)G(-\lambda_\sigma,w)}
                  {(g_\sigma h(w))^m}.                              \tag{1419.6}
$$
此处 $c_\Delta\ne0$ 为 R1330.4 的 $\operatorname{disc}_\mu G=c_\Delta G(P,w)/h(w)^m$。在一般点取 (1419.3) 模 $G$：$N_G(P-\mu)=(-1)^mG(P,w)$，$N_G(G_\mu)=(-1)^{m+m(m-1)/2}\operatorname{disc}_\mu G$；两个 $G$ 的首项从 $N_G(\mu^2-\lambda_\sigma^2)$ 相乘时相消。故得到 (1419.6) 的准确常号。此为函数域恒等，下一节核其在碰撞点的实际消阶。

在同一 $C$ 上，异常图还有完整反向 Cartier。令 $Z=G((c/y)^p,w)$，$\omega_S$ 表示从 $S$ 轴可分拉回的原微分。对独立的一般外标记 $R_1$ 有
$$
 C_{C,\mathrm{rel}}(Z K(S,R_1)\omega_S)
             =(U(R_1)-c^p/y')^m\omega'_{S} .                         \tag{1419.7}
$$
这里 $y'$ 是目标 twist 坐标，$S'=FJ_\sigma-F(\sigma Q)$。逐 $i$ 展开原 $\Phi(U^{m-i})(S)$；$(c/y)^{pi}$ 是 $F_C$ 拉回 $(c^p/y')^i$，余下微分的相对 Cartier 与可分拉回相容。R1061.59 在固定 $\mathbf F_p$ 坐标上线性平方是 $[-1]^*$，故每项留下 $U(R_1)^{m-i}$。该有理式在 $\Phi$ 可取的有限非原点标记延拓；例如 $R_1=-Q$ 时，输出在 $y=\infty$ 的两个点各恰 $m$ 阶零。此式保留了奇 $i$ 的目标 $y'$ 及 $c^p$。

## 4. 两个极、三处碰撞和全部有限交长

在 $C$ 的两处 $y=\infty$，$J_\sigma=O$，$S=-\sigma Q$。双盖在此分裂且不分歧，$w$ 有简单零，$\lambda_\sigma$ 的零阶为 $p$。原 $G(0,w)=w\mathsf Q(-w^3/b)$ 在各点恰 $q$ 阶，$q<p$；余 $\mu$ 项在此的系数均整。故 $Z$ 在两处分别恰 $q$ 阶零。

其极仅可在两个 $y=0$ 点。在 $J_\sigma=-\sigma Q$，$S=\sigma Q$，$w$ 正则，$\lambda_\sigma$ 有 $p$ 阶极且 $G$ 的 $\mu^m$ 系数恒为 $(-1)^m$，故 $Z$ 极阶 $pm$。在 $J_\sigma=\sigma Q,\ S=O$，$w=2\sigma v(V(J_\sigma)+\sigma v)/y^4$ 有四阶极，而 $\lambda_\sigma$ 仍有 $p$ 阶极。$[\mu^{m-1}]G=(-1)^{m-1}m\Phi(U)$；R1061.64、68 给 $2\Phi(U)=\Psi^2-U^p$，为 $U$ 次数恰 $m$ 的多项式。具体地，由 R1137(T52) 可写 $\Psi^2-U^p=b a_0^2 U^2 D_N(-U^3/b)$，$D_N$ 次数 $N$ 且首项为 $2[x^N]G_N/(3N+2)\ne0$；$G_N(x)=S_\Psi(-bx)/a_0$。故 $\mu^{m-1}$ 项的极阶为 $p(m-1)+4m=pm+p-2$；$\mu^m$ 项极阶 $pm$，其它项由 $\deg_w[\mu^i]G\le m$ 至多 $p(m-2)+4m=pm-2$。因此该点恰有 $pm+p-2$ 阶极，整个 $Z$ 的零度严格为 $2pm+p-2=p^2-2$。

令 $S=(a^p,0)$，$a^3=-b$，则 $P=a$，$\psi=V_a=0$。在该纤维 (1419.4) 给 $g_\sigma A_\sigma=(P+\mu)G_\mu+G/2$。R1330.2 的 $G$ 平方自由，在 $\mu=P$ 有单根，故 $A_\sigma(P)$ 是单位。该点仍在几何异常图与 $G=0$ 的交集中，需要算出其全部多重度。两支在此都 étale；取 $t=V(S)$，$w-a^p$ 恰二阶，$\lambda_\sigma=P+O(t^p)=a+O(t^p)$ 于正支（$\lambda_\sigma$ 是正则 $p$ 次幂且常项 $a$）。R1326.2、R1330.3 给 $G(a,w)=-(3a^2)^m(w-a^p)^m$；故 $G(\lambda_\sigma,w)$ 恰有 $2m=p-1$ 阶零。分母 $h(w)^m$ 恰移去此阶。

负支 $\lambda_\sigma=-a$ 若有零，则 $P-\mu,G_\mu$ 仍是单位，(1419.5) 局部不变。在整条二挠纤维，
$$
                   G(-a-\mu,a^p)=(-1)^m G(\mu,a^p).                  \tag{1419.8}
$$
确实 R1330.2 换 $u=az$ 后读取 $(a/3)^m$ 乘 $(z^3-1)^m((1-\mu/a)z+(2+\mu/a))^m$ 的 $z^{2m}$ 槽。二元四次式的反序 $(X,Y)\mapsto(Y,X)$ 保持中央系数，$z^3-1$ 的负号给 $(-1)^m$，且第二因子的两个系数交换即 $\mu\mapsto-a-\mu$。所以此负支出现恰当且仅当 $G(0,a^p)=0$，等价于 R1407 的 $E_*:Y^2=X^3+X^2+X$ 超奇异。

在 $S\notin\{O,Q,-Q\}$ 的整个有限 $\mu$ 轴，包含上述三条二挠纤维，$(G,A_\sigma)$ 的总交长因而严格为
$$
             (p^2-2)-2q-3(p-1)=p^2-3p+1-2q .                        \tag{1419.9}
$$
确实普通点由 (1419.5) 局部同构到异常曲线的零除子；二挠的负支同样，正支无共同零。所删三个标记的原曲线上只有两类 $y=0$ 极及两个 $q$ 阶零。这里没有把 $\lambda=P$ 的 $p-1$ 重接触当作共同根，也没有另减可能出现的负支。

两个符号同时使用时，(1419.5) 的两图仅在 $U(S+Q)=U(S-Q)$ 相交。这等价于 $2S=O$：两点相等不可能，相反才可行。在每个非零二挠，正支仍无共同零。若 $E_*$ 普通，三个原行 $G,A_+,A_-$ 在上述整个开放上无共同零。若 $E_*$ 超奇异，共同概形仅在 $(S,\mu)=((a^p,0),-a)$ 三处，其局部长为
$$
                         2\operatorname{ord}_{w=a^p}G(-a,w).         \tag{1419.10}
$$
两图的平方差 $\lambda_+^2-\lambda_-^2=2v V(S)^p/P$ 在 $t=V(S)$ 恰 $p$ 阶，负支上两根之和为单位，故图的差也恰 $p$ 阶。代入一条图后 $G(\lambda_\sigma,w)\equiv G(-a,w)\pmod{t^p}$。后者不是零多项式，因为 $\Phi$ 可逆且 $(U+a)^m\ne0$；次数至多 $m$，所以在 $t$ 中的零阶至多 $2m=p-1$。这证明长度，没有以 $G$ 的 $\mu$ 单根性替代其 $w$ 阶。

## 5. 第三臂的准确有理函数与全部分歧

置 $x=-w^3/b,\ A=2k,\ D_M(x)=\sum_{i=0}^M(-1)^i\binom mi x^i$。则 §2 的图参数严格为
$$
 R(w)=-\frac{b^m D_M(-w^3/b)}{w S_\Psi(w^3)},\qquad
 R'(w)=\frac{\delta (w^3+b)^{m-1}}{2w^2 S_\Psi(w^3)^2}.              \tag{1419.11}
$$
这里 $v^p=-v$ 也给 $b^m=-1$。为付截断，$V_a/\psi-P=-(h(w)^m+w^{p+1}S_\Psi(w^3))/(wS_\Psi(w^3))$。原加法 R1061.95、R1308.4 给 $\Psi(S\pm Q)=\psi+a_\pm^p$。故
$$
 w^p\{\Psi(S+Q)+\Psi(S-Q)\}
    = 2V(S)\{h(w)^m+w^{p+1}S_\Psi(w^3)\}.
$$
大括号左边的两 $\Psi$ 之和在 $S=O$ 取零且导数为 $2\delta$，有恰单零。左侧极阶因此是 $2p-1$。右侧的 $V$ 极阶三，$x$ 极阶六，所以右侧第二因子是次数恰 $M$ 的 $x$ 多项式。它除以 $b^m$ 至 $x^{A-1}$ 的各系数就是 $(1-x)^m$ 的各系数，因 $w^{p+1}=b^A x^A$。这证明 $D_M$ 及 (1419.11) 第一式。一般处由 $D\psi=\delta,\ DP=DV_a=0,\ D w=2V$ 对 $V_a/\psi-P$ 求导，得到第二式。

分子与 $wS_\Psi(w^3)$ 互素。在 $w=0$ 分子非零；在 $S_\Psi=0$ 用未截断式只余 $h^m$，而 R1137(T52) 前的 $6x(1-x)G_N'+(2-5x)G_N=2$ 在 $x=1$ 给 $G_N(1)=-2/3$。同方程还给 $G_N$ 根全单，且不在 $0,1$。因而有限极全单。分子次数 $3M=p-2$，分母次数 $1+3N=m-1$，故 $\deg R=p-2$，无穷处极阶 $m$。在 $w_0^3=-b$ 的三个点，导数各恰 $m-1$ 阶零；$p>\deg R$，各分歧指数就是 $m$，并由未截断式得值 $-w_0^p$。其它有限正则点导数非零。连同 $\infty\mapsto\infty$ 的指数 $m$，总分歧 $4(m-1)=2(p-2)-2$。

还可在 $\mu_3$ 商上令 $X'=-R(w)^3/b$。由于 $R(\zeta w)=\zeta^{-1}R(w)$，这是 $x$ 的度 $p-2$ 有理函数；临界值仅为 $0,-1,\infty$。确切地，$D_M$ 的根皆非零也不在 $1$（在 $1$ 用未截断式及 $G_N(1)\ne0$），且全单，因为 (1419.11) 在这些提升处非零；故 $0$ 的 $M$ 个原像指数皆三。$\infty$ 的原像是 $x=0$（指数一）、$G_N$ 的 $N$ 个根（指数三）及 $x=\infty$（指数 $m$）。$x=1$ 在 $-1$ 上指数 $m$，其余该纤维各点全单。这从上段及 $w\mapsto x$、$R\mapsto X'$ 的两个三次映射在 $0,\infty$ 的指数逐点相除即得。

在原 $S\to-Q$ 时，$\psi=-v a_0 w F(x)$（取 $\sqrt{1-x}$ 常项一），且 $V_a=-v+O(w^{3p})$，$G_\mu(0,w)=m a_0 w^2\mathsf P(x)$。于是
$$
 E_0(0,w)=w\mathsf Q(x)+2P G_\mu(0,w),\qquad
 J_0(0,w)=v a_0 w^{2-p}\{\mathsf Q F-\mathsf P\}
                        +O(w^{2p+2}).
$$
R1137(T48) 的 $\mathsf Q F-\mathsf P=\varepsilon_0 x^M+O(x^{M+1})$ 使 $J_0(0,0)=v a_0\varepsilon_0(-1/b)^M$ 为单位，$E_0(0,w)$ 则恰 $q$ 阶。标记 $+Q$ 给反号的第二个值。交长 (1419.9) 与此两行的实际极、零都保留 $q$；是否对所有原素数有 $q\le4$（即 $d\le1$、原两个 jet 不同时为零）仍待证明。全文为纸面推导。

来源为 R1061 §§16–19、R1137(T47–52)、R1305.1、R1308.4、R1323.3、R1326.2、R1330.1–5、R1333.1、R1339.1、R1345.1、R1407.4。

审计：o1_theta_resume 推导；root 全文独立纸核移动核刚化、原输入极界、两相邻行、判别式常号、属二正规化和逐点交长，并回读 R1061.57–59/64/68、R1137(T52)、R1330 的实际来源。所有正负二挠分支及原三挠端点均保留；未运行数学程序。
