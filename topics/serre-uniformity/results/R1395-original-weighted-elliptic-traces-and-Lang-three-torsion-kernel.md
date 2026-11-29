# R1395　原椭圆有理点上的两条加权和、可分 Lang 核与共轭三挠角色的一阶差异

2026-11-29。**已证明。** 设 $p=6k-1>37,\ N=k-1,\ M=2k-1,\ L=4k-1,\ m=3k-1$。取 R1380、R1392 的原 $E:V^2=U^3+v^2,\ v^2=-108,\ v^p=-v,\ Q=(0,v),\ \omega=dU/(2V),\ D=d/\omega$。$D\Psi=\delta\in\mathbf F_p^\times$，$\Psi\sim(-U/V)^{-p}$ 于 $O$，$z=(V+v)/(V-v),\ F_Q=z^k$。令 $a_0=\delta/(2v^2),\ \kappa=-v^5/32,\ c^3=4v^2,\ c\in\mathbf F_p,\ C=\binom LM$。外部常数用原相对 Cartier；撇表目标坐标。下文所有整指数和系数槽先按所列整数取。

## 1. 用原三挠平移确定两个有限卷积的尺度

取 $t=(V-v)/(2v),\ u_0=U,\ u_0^3=4v^2t(1+t),\ \omega=2v\,dt/(3u_0^2)$。R1380.1 的多项式 $C_{\rm old}(H),q(H)$ 满足
$$
 H=-2V/v=-2-4t,\quad R(t)=-C_{\rm old}(-2-4t)/(2a_0),\quad
 \Psi=v a_0 u_0R(t),\quad \Psi^3=\kappa(q(H)+\gamma_0 H^p),\quad
 q'(H)=8a_0 C_{\rm old}(H)^2.
$$
此处 $\gamma_0$ 是 R1380.1 的原首项。$R(0)=1$，且 $3t(1+t)R'+(1+2t)R=1$，故 $R=\sum_{j=0}^M\binom L{M-j}t^j/C$，逐项比为 $(1-3j)/(1+3j)$。置
$$
 J_{\rm tr}(t)=\sum_{i=0}^M\binom Li t^i,\quad
 v_b=[t^{L-b}](1+t)^L J_{\rm tr}(t),\qquad H_b=(-1)^b v_b .
$$
这些 $H_b$ 为数，不是上式坐标 $H$。写 $P(z)=\sum_{j=1}^M H_jz^{j-1}$，$J(z)=\int_0^zP(s)ds$。则
$$
 e=\frac{v a_0c}{C}\,H_k,\qquad
 e=0\ \Longrightarrow\ K_4=-\frac{64\kappa v a_0^4 c}{\delta^2 C^3}\,S,\quad
 S=\sum_{j=1}^N H_jH_{j+k}/j=[z^N]P(z)J(1/z).                    \tag{1395.1}
$$
$[z^N]P=H_k$。令 $c_\flat=ck/v$，上述两因子等于 $3\delta c_\flat/C,\ -192\kappa c_\flat a_0^3/(\delta C^3)$，因 $6k=1$ 于底域。

证明用平移 $P_E\mapsto P_E+Q$。原加法给 $z(P_E+Q)=1/(1-z(P_E))=-t$，且 $\Psi(P_E+Q)=\Psi(P_E)+((V-v)/U)^p$。原 $\beta_0=0,\beta_1=e$，若 $e=0$ 则 $\beta_j=0$ 对 $0\le j\le3$、$\beta_4=4\delta^2K_4$（R1305.2、R1380.4）。平移保持 $\omega$；对首、第四插入依次用这些实际低项的零消去所加的 $p$ 次幂（第四端只在 $e=0$ 时使用）。因此输入可用 $(-t)^k\Psi\omega$、$(-t)^k\Psi^4\omega$。第二式的 $\gamma_0 H^p$ 项在 $e=0$ 时也由第一式消去。用
$u_0^{-1}=u_0^{-2p}(4v^2t(1+t))^L$，相对目标 $\omega'=2v^p\,dt'/(3u_0'^2)$，首式常数为 $(-1)^{k+1}v a_0(4v^2)^L$ 乘 $[t^N](1+t)^L R$，因为 $p-1-L-k=N,\ (4v^2)^L=c$。只可能有这一高于等于 $p-1$ 的槽，因输入多项式次数 $k+2L+M<2p-1$。第四端加入 $q$ 后可能有更高槽；这里仅取输出关于 $t'$ 的常项，原输出已确知为常数 $4\delta^2K_4$，不将其余槽另作新假设。

对 $0\le b\le N$，$[t^{N-b}](1+t)^L R=-v_{k+b}/C$。事实上全卷积 $\binom{2L}{L-k-b}=0\bmod p$，因为 $2L=p+M$ 而 $M<L-k-b<p$；被截的尾部以 $i=M+1+h$ 反序即左式乘 $C$。同样在 $1\le b\le N$，$\binom{2L}{L-b}=0$，两对称截段的交集给 $[t^{b-1}]R^2=2v_b/C^2$。于是 $[t^b]q(-2-4t)=-256a_0^3 v_b/(C^2 b)$。$b=0$ 整项乘 $e$，得 (1395.1)。$S$ 的 Laurent 式中 $j\le M-k=N$ 恰是所列整段。

## 2. 原 Dixon 模型上的三个有界原函数

有 $H_0=0$，因 $L$ 奇、全中央 $\binom{2L}L=0$，其对称两半相等。置 $c_j=(j+2k)(j+4k)$，$A_s=c_0 H_1\ne0$（此处 $c_0=8k^2$）。由
$$
 ((1+t)\partial_t-2L)((1+t)^LJ_{\rm tr})=-2kC t^M(1+t)^L
$$
逐系数得 $(L-b+1)H_{b-1}+(L+b)H_b=2kC(-1)^b\binom L{2k-b}$。特别 $b=1$ 给 $H_1\ne0$。右边相邻比 $(b-2k)/(b+2k)$，清母得
$$
 c_b H_{b+1}+c_{b-1}H_{b-1}+(4kL-2b^2)H_b=0,\qquad 1\le b\le M.
$$
末端 $c_M=0$。令 $u=z(1-z)$。把递推乘幂相加，或比较 $z^{b-1}$ 系数，得
$$
 (u^2 P')'+(2/9-20u/9)P=A_s.
$$
最低项为 $2H_1/9=A_s$，最高越界系数含 $c_M$。该算子在 $z=0$ 的第 $j$ 对角为 $(j+1/3)(j+2/3)$，$0\le j<M$ 全单位。因方程不变于 $1-z$，该次数界内的唯一性给 $P(1-z)=P(z)$，特别 $P(1)=9A_s/2$。

用 R1305 §3 原三次商 $x^3=z(1-z),\ y=1-2z,\ \gamma^3=-v/4,\ s_0=v/\gamma$，选择 $s_0$ 为 $s_0^3=-4v^2$ 的唯一 $\mathbf F_p$ 根，于是 $\gamma^p=-\gamma$。这是真实同一 $E$ 的坐标
$$
 U=s_0 x/(z-1),\quad V=v(z+1)/(z-1),\qquad
 D_*=x^2\partial_z=D/(6\gamma),\quad D_*x=y/3,\ D_*y=-2x^2 .
$$
置
$$
 W_2=x^2P/A_s,\quad \tau=D_*W_2,\quad W_3=(J(z)-J(1)/2)/A_s,\quad G=6\gamma/\delta.
$$
上一微分方程即 $D_*^2(x^2 P)=A_s$，并有 $D_*W_3=W_2$。在 Dixon 无穷置 $t_*=-6x/y$，则 $x\sim-9t_*^{-2},\ y\sim54t_*^{-3},\ D_*t_*\sim1$。$W_2,W_3$ 只有此极，阶数至多 $p-1,p-2$；$\tau$ 的极阶至多 $p$，记 $A=[t_*^{-p}]\tau$。因 $D_*(\tau-G\Psi)=0$，且两个可能极仅在 Dixon 无穷及 $z=1$（原 $O$），阶至多 $p$，其 $p$ 次根落在这两个简单极构成的二次除子空间，基为 $1,z/x$。$z=0$ 时 $\tau=\Psi=0$，无常项；无穷时 $z/x\sim3/t_*$。在原 $O$，$z/x=(V+v)/(2\gamma U)\sim-1/(2\gamma t_E)$，$t_E=-U/V$。比较该处 $p$ 极与相位得
$$
 \tau=G\Psi+\frac A3(z/x)^p,\qquad A=-6\gamma G=-36\gamma^2/\delta\in\mathbf F_p^\times.
$$
进一步有
$$
 W_2=(\tau^2+A^2x^p/9)/2,\quad
 W_3=(\tau^3+A^2x^p\tau/3+A^3y^p/27)/6,\quad
 J(1)=-A_s A^3/81.                                               \tag{1395.2}
$$
两右式的导数分别为 $\tau,W_2$。第一式的 $2p$ 阶首项消去，差是仅在无穷极阶 $<2p$ 的 $p$ 次幂，故常数；在 $z=0$ 为零。第二式的 $3p$ 阶首项按 $1-3+2=0$ 消去；差的 $p$ 次根只在无穷至多二阶极。但 $z\mapsto1-z$ 固定 $x$、取反 $y,\tau,W_3$（用 $P$ 的反射），而 $L(2\infty)=\langle1,x\rangle$ 全偶，故差为零。在 $z=0$ 读出 $J(1)$。
## 3. 同一 $\mathbf F_p$ 椭圆点群上的两个和，含原点项

写 $G_0=E(\mathbf F_p)$。$P_E\mapsto z$ 给 $G_0\longleftrightarrow\mu_{p+1}$ 的集合双射：有限 $V\in\mathbf F_p$ 各有惟一立方根 $U$，$z^p=1/z$，$z=1$ 对应 $O$。所有有限点 $U\ne0$。定义 $\chi(P_E)=z^{2k}$、$\chi(O)=1$，$\chi_2(U)=U^m$。$\chi$ 是满三次群角色，在下一节用原 Lang 核证明。有限点上 $U^m=(U^3)^m=(V-v)^{(p^2-1)/2}=z^{3k}$，故 $z^{-k}=\chi_2(U)\chi$。令
$$
 a=(V-v)/U,\quad b=(V+v)/U,\qquad
 \mathcal A=U\Psi^2+2(V-v)\Psi+U^2,\quad
 \mathcal B=\Psi^3+3b\Psi^2+3U\Psi+V+v .
$$
这两个函数在整个仿射 $E$ 正则，$b$ 在 $Q$ 的简单极由 $\Psi^2$ 抵消。

有限有理点上 $a^p=b,\ x^p=-x/z,\ z^p=1/z,\ G^p=-G$，故
$$
 \tau=G(\Psi+a),\quad \tau^p=-G(\Psi+b),\quad
 W_2=G^2(\Psi^2+2a\Psi+U)/2,\quad
 J(1/z)=-A_s G^3\mathcal B/6 .
$$
例如 $a=2\gamma/x,\ b=2\gamma z/x,\ a^2+4\gamma^2 x^p=b^2+4\gamma^2x=U$。将 (1395.2) 的第三次式取 $p$ 次幂后，常项 $b^3+12\gamma^2xb+8\gamma^3 y=V-v$，再加 $J(1)/2$ 正给括号中的 $V+v$。

对 $P$ 和 $P(z)J(1/z)$，所有可能幂分别在 $[0,M-1]$ 和 $[-M,M-1]$ 内，只一项同余 $N\bmod(p+1)$。有限 Fourier 投影、$z/x^2=-U/s_0$ 和 (1395.2) 给
$$
 \begin{aligned}
 (p+1)H_k&=9A_s/2-\frac{A_sG^2}{2s_0}
       \sum_{R\in G_0\setminus\{O\}}\chi_2(U_R)\chi(R)\mathcal A(R),\\
 (p+1)S&=-A_s^2 A^3/18+\frac{A_s^2G^5}{12s_0}
       \sum_{R\in G_0\setminus\{O\}}\chi_2(U_R)\chi(R)\mathcal A(R)\mathcal B(R).
 \end{aligned}                                                     \tag{1395.3}
$$
两式的首项分别来自 $z=1$ 处的 $P(1)$ 和 $P(1)J(1)$，均为单位。这里 $p+1=1$ 于底域，保留群的真实阶。

## 4. 可分 Lang 核的三次根与所有留数

以原坐标模型的 Frobenius $F$ 定义 $\pi=1-F:E\to E$。$d\pi$ 为恒等，故 $\pi$ 为可分 étale 同源，核为 $G_0$，且 $\pi Q=2Q=-Q$。过 $P$、$-F P$ 的弦的纵截距为 $n=(-V^p U-VU^p)/(U-U^p)$。在函数域内定义
$$
 H_+(P)=\frac{n+v}{(V+v)^{2k}}=
 \frac{(V+v)^p+U^{p-1}(V+v)}{(U^{p-1}-1)(V+v)^{2k}},\qquad
 H_+^3=V(\pi P)-v.                                                \tag{1395.4}
$$
后三次式因弦的第三点为 $-\pi P$，三个 $(V_i+v)$ 的积是 $(n+v)^3$（将交点三次方程在 $V=-v$ 的横坐标处取值，或 R1382 §3）。其中第二因子为 $-(V+v)^p$，第三为 $-(V(\pi P)-v)$。故 (1395.4) 为整个光滑曲线的有理恒等。$\operatorname{div}(V-v)=3[Q]-3[O]$，因此 $H_+$ 的全部零为 $\pi^{-1}(Q)$ 各简单零，全部极为 $\pi^{-1}(O)$ 各简单极；两纤维不交。特别 $-Q$ 是简单零，$Q$ 处两边正则且非零。公式中的其它零分母均以该除子消解。

在 $O$ 用 $t_E=-U/V$，(1395.4) 的分式首项为 $-1/t_E$。在 $R=(U_R,V_R)\in G_0$、$V_R\ne0$，分子值为 $2V_R$，$D(U^{p-1}-1)(R)=-2V_R/U_R$；故以平移后的不变局部一阶参数计，$H_+$ 的极首系数为 $-U_R/(V_R+v)^{2k}$。惟一有理非零二挠 $R=(u,0)$ 处取 $\omega=(1+O(s))ds$，则 $V=3u^2s+O(s^2),\ U=u+3u^2s^2+O(s^3)$；$U^{p-1}-1=-3u s^2+O(s^3)$，分子是 $3u^2s+O(s^2)$，得到相同首系数。两个非有理二挠均不在核，若属 $\pi^{-1}(Q)$ 则其像须同时为二挠与非零三挠，故这些点为单位。在每个有限有理点 $U_R=(V_R^2-v^2)^L$，$3L\equiv1\bmod(p-1)$，由 $(V_R-v)^p=V_R+v$，得到 $U_R/(V_R+v)^{2k}=z_R^{2k}$。

对任意 $R\in G_0$，$H_+(P+R)/H_+(P)$ 的立方恒一，在域内是常数；比较 $P=O$ 的首项正得 $\chi(R)$。这同时证明 $\chi$ 的群角色性；因 $z$ 遍历整个 $\mu_{p+1}$，像恰为 $\mu_3$。于是 $-H_+\omega$ 在每个 $R\in G_0$ 的留数为 $\chi(R)$，没有其它极。对 $Z=\mathcal A,\mathcal A\mathcal B$，$\chi_2(U)=U^m$ 于有限有理点，原两和均有准确单留数式
$$
 \sum_{R\in G_0\setminus\{O\}}\chi_2(U_R)\chi(R)Z(R)
           =\operatorname{Res}_{O} H_+ U^m Z\,\omega .            \tag{1395.5}
$$
(1395.3) 中的两个 $O$ 值仍须加回。

## 5. 同一 Miller 输入的相反角色在原点的真实一阶值

记 $T_\rho f(P)=\sum_{R\in G_0}\rho(R) f(P+R)$。则
$$
 \begin{aligned}
 (T_\chi F_Q)(O)&=(T_{\chi^{-1}}F_Q)(O)=0,\\
 (D T_\chi F_Q)(O)&=v\binom{5k-2}{3k-1}(-v^2)^{2k-1}\ne0,\qquad
 (D T_{\chi^{-1}}F_Q)(O)=0.                                     \tag{1395.6}
 \end{aligned}
$$
$F_Q(O)=1,\ DF_Q(O)=0$，后式因 $z-1$ 在 $O$ 的阶为三。两个常项分别是 $\sum_{\zeta\in\mu_{p+1}}\zeta^{3k},\sum\zeta^{-k}$。有限点 $D\log F_Q=-v/U$；第一导数为 $-v\sum_{V\in\mathbf F_p}(V^2-v^2)^{5k-2}$，因 $U^{m-1}=(V^2-v^2)^{5k-2}$。次数小于 $2(p-1)$，只有 $V^{p-1}$ 的项贡献，且该幂和为 $-1$。所列二项式全部阶乘小于 $p$。另一导数的有限输入为 $z^{-k}/U=(V-v)^{3k-1}(V+v)^{k-1}$，次数 $4k-2<p-1$，幂和为零。另外 $T_\chi\Psi=-H_+^p$：在每个 $R$ 它仅有局部负项 $\chi(-R)t^{-p}$，这和 $-H_+^p$ 一致（$H_+$ 的首项负、$\chi^p=\chi^{-1}$）。差无极，是常数而带非平凡角色，故为零。

(1395.1)、(1395.3)、(1395.5) 在固定相位下将原两 jet 的同一卷积移到实际可分 Lang 核。(1395.6) 确定的是一个群投影的一阶值；原 $e,K_4$ 是否同时为零仍须判定。本篇为纸面证明。

原来源：[R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md)、R1380 §§1–2、[R1382](R1382-original-off-diagonal-zeta-cover-and-marked-weighted-trace.md)、[R1392](R1392-original-translation-tensor-and-bidegree-apolar-corank.md)。
