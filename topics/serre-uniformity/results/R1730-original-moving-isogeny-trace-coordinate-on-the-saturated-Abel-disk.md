# R1730　原有理 Abel 圆盘的移动同源商、整幂和坐标与同一个饱和读数

2026-12-01。沿 R1374、R1486、R1516、R1672、R1682、R1699、R1721、R1725、R1727。$p=6k-1\equiv11\bmod12,\ p>37,\ q=p+1=3a,\ m=3k-1,\ n=k-1$。原有理盘是 $a_{\rm src}=1+p^3w$。用 $F(X),G(X)$ 表示 R1725 的两个特征零 Gauss 正规解，$f(v)=F(v^3),g(v)=vG(v^3), b^3=1-v^3,\ b(0)=1$。暂以 $z$ 表示外部移动参数，它在最后一节就是 R1374 的 $\lambda$。$\lambda_C$ 始终指同源的物理微分乘子。所有未分歧标记先置于足够大有限未分歧整数环 $W$。下证的有理盘坐标最终在 $\mathbf Z_p$ 上。

## 1. 从同一个变动源点取全部商

在 R1727 的节点上，源靶两个 CM 水平基的 Hodge 坐标是 $(f_i,d_i g_i)$，$d_i=\epsilon_i/2$，$\epsilon_i$ 是相应短式 $M=\epsilon_i(1-2v_i^3)$ 的符号。源 $y^2=x^3+1$ 时 $\epsilon_s=1,\epsilon_t=\rho^6$；R1682 的源 $y^2=x^3-1$ 可以通过同时作已付的 $(x,y)\mapsto(-x,iy)$ 运输到这一规范，$v_i,b_i$ 均不变。中心的水平基取 $\omega_i^0,\eta_i^0$，杯积相同且为单位。实际同源矩阵在同一连通节点环带上水平，因而常数。R1727.(1–4) 在源中心给 $\phi^*\eta_t^0=(K/d_t)\omega_s^0$：此处靶 Hodge 坐标首项为零，$g_t$ 非零。反过来在靶中心取同一节点的实际对偶同源，用同一 Gross–Hopkins Prop.23.11 的闭相对 Frobenius 交换两 CM 本征线，得 $\widehat\phi^*\eta_s^0$ 属于 $\omega_t^0$ 线。对偶闭标记若含中心 $[-1]$，两本征线都保持。靶、源投影一般纤维都有限满，靶中心确有这类点；也可在两形变基各自的 CM 中心用闭同源的晶体常矩阵作同一计算。$\widehat\phi^*\phi^*=[p]^*$ 及杯积乘 $p$ 遂锁另外一列：
$$
 \phi^*\omega_t^0=-p\,d_t\eta_s^0/K,\qquad
 \lambda_C f_s=K g_t,\qquad
 \lambda_C d_s g_s=-p d_t f_t/K .                                  \tag{1}
$$
$K$ 即 R1727.(4) 那个实际根，未改物理微分。特别 $K^6\in\mathbf Z_p^\times$：$K^q=-p/\prod_Cg(v_C(0))\in\mathbf Q_p$，因 $f,g$ 系数有理且该组是 R1727 给出的全零点；$\bar K^6=A_1^6/\rho^6\in\mathbf F_p^\times$。对 $(K^6)^q$ 以单位导数作 Hensel 提升即得。

对任何 $|z|\le1$，在 $|v_s|\le|p|$ 唯有一个源满足
$$
 g_s/f_s=-p d_t z/(d_s K^2).
$$
事实上 $g(v)/f(v)=v+O(v^4)$ 在这个小盘上缩放成单位线性项及系数范数严格小于一的误差；第2节的系数界也直接证明该断言。由 (1)，所有核线商在各自标记的靶盘都满足
$$
 H_z(v)=f(v)-z g(v)=0 .                                             \tag{2}
$$
反过来 (2) 在 $|v|\le |p|^{1/q}$ 上的 $q$ 个零点就是这些全部商。为说明这里的整族量词，置 $A(X)=F_{<a}(X),\ B(X)=p(F-A)/X^a,\ B_0=pF_a$，取 R1727.(2) 的 $(c^\sharp)^q=-B_0$。在前述缩放靶盘，
$$
 w_z^\sharp=c^\sharp v\{ B(v^3)/(B_0(A(v^3)-zg(v)))\}^{1/q},
 \qquad H_z=(A-zg)(1-(w_z^\sharp)^q/p).
$$
括号取一加小量的根。该变换在 $W[p^{1/q}]$ 的缩放闭盘上有整解析逆，且在整个 $z$ 单位盘一致：缩放后是一项线性单位加严格压缩。由此 $q$ 个标号 $w_C^q=p$ 给出两两不同的整解析函数 $v_C(z)$；$z=0$ 时恰为原 CM 核线。对实际有限阶 $p$-子群的基变，特征零中未歧，靶参数沿每个局部截面解析；在 $z=0$ 的足够小邻域 (1)、简单根及原标号使两组值逐个重合。整个源盘内，这个有限覆盖上的靶坐标是解析函数：所有源点均专化到同一 SS，唯一闭子群为相对 Frobenius 核，靶闭标记由同一短式同构运输，故在整个逆像取到同一靶形变开盘；对该有限平坦覆盖取乘法特征多项式，其系数是源盘解析函数。以刚性恒等原理，它与 $\prod_C(V-v_C(z))$ 在整个盘相同。此论证不将 GH 的前向提升条件反过来认成无条件充分，也未将 $z\ne0$ 时原固定 $w_C$ 认作变动形式群的 CM 生成元。

真正的源 $a_{\rm src}$ 由 $v_s^3=1-(1+p^3w)^3$ 给出。因此
$$
 z^3=(d_s/d_t)^3K^6(3w+3p^3w^2+p^6w^3)
                \left(\frac{G(v_s^3)}{F(v_s^3)}\right)^3.          \tag{3}
$$
右边是 $\mathbf Z_p\langle w\rangle$ 中的 $3w$ 乘有理单位；模 $p^3$ 该单位恒为 $(d_s/d_t)^3K^6$。特别 $(d_s/d_t)^3\bar K^6=A_1^6$，故 $\bar z^3=3A_1^6\bar w$ 正是 R1374.(24–26)。一般 $w$ 可在扩域取三次根，所有降到 $z^3$ 的式子不依此根。

## 2. 原 $p$ 次幂和的整反演及首个修正系数

设 $P_z(V)=\prod_C(V-v_C(z))=V^q+pL_z(V)$。各低系数都能除 $p$：在 $W[p^{1/q}]\langle z\rangle$ 各根为 $p^{1/q}$ 倍整级数，全部初等对称函数在地环 $W\langle z\rangle$，所以其正估值至少一。因 (2) 和原式定义于 $\mathbf Q_p$，未标记乘积在 $\mathbf Z_p\langle z\rangle[V]$。给定
$$
 D_z(V)=\frac{A(V^3)-zV G(V^3)}{B(V^3)},\qquad
 S_p(z)=\sum_C v_C(z)^p .
$$
令 $\theta=|p|^{1/(3q)}$。在 $|V|\le\theta$，$A,B/B_0,G$ 的常项一以外部分范数严格小于一。详证：$F_j,G_j$ 的每个 $p^h$ 层至多欠一，故相应总亏不超过 $\lfloor\log_p(6j+4)\rfloor$；当 $6j+4<p^2$ 至多欠一。$G_j$ 于 $0\le j\le p$ 整，因为第一层分子 $(1/2)_j$ 的首 $p$ 因子早于 $(4/3)_j$ 的首 $p$ 因子，而 $j=p$ 两边的全段准确抵消。$j=p+1$ 时第一层也整（去掉 $j=p$ 的一整块，所余一格无 $p$）；$j>p+1$ 后缩放权 $j/q>1$。$B_j=pF_{a+j}$ 故 $6(a+j)+4<p^2$ 的所有项整。在首个剩余端 $j\ge(p^2-4)/6-a$，$j/q$ 已严格超过 $\log_p(6(a+j)+4)$，其后线性项导数也较大。对 $G$ 同样界足以处理 $6j+4\ge p^2$。所以 $D_z$ 在这个更大圆盘有界。其每个 $V^h$ 系数的 $p$ 估值（取 $z$ 的 Gauss 范数）至少 $-h/(3q)$。

在半径 $\theta$ 上最后 $H_z=B(V^3)V^q(1+pD_z/V^q)/p$ 的括号范数差于一，取对数微分及分部系数留数。$B(V^3)$ 在盘内为单位，$q/V$ 亦不给 $p$ 次正幂和，故
$$
 \frac{S_p(z)}{p^2}
    =\sum_{j\ge1}\frac{(-1)^j p^{j-1}}j
          [V^{qj-p}]D_z(V)^j .                                    \tag{4}
$$
这是刚性留数定理，也可从 $P_z$ 的 Newton 恒等对 $V^p\,d\log H_z$ 在边缘取 Laurent 系数证明。$(j-1)-v_p(j)-(qj-p)/(3q)>1$ 对 $j\ge3$ 成立（$j=3$ 直接验，再用 $p>37$）；各项估值为整数。因此其尾属于 $p^2\mathbf Z_p\langle z\rangle$ 且收敛。下文将两个明确有限系数记为
$$
 U=[X^a]A/G,\qquad V_1=[X^{a-1}](A/G)(G'/G)\quad\bmod p .
$$
$B/B_0=G\bmod (p,X^{a+1})$：$F_{a+j}/F_a$ 的系数比在 $0\le j\le a$ 没有新分母 $p$，移位 $a\equiv1/3$ 逐项给 $G_j$。$j=1$ 的 (4) 项为 $z/B_0$；$j=2$ 读取 $V^{q+1}$，只留一次 $z$ 项。于是
$$
 \frac{S_p(z)}{p^2}\equiv \frac{z}{B_0}
                    \left(1-\frac{pU}{B_0}\right)\pmod{p^2}.        \tag{5}
$$
$-B_0\equiv A_1^2$。此外 $H_{\zeta z}(\zeta^{-1}V)=H_z(V)$ 对 $\zeta^3=1$ 恒真，故 $S_p(\zeta z)=\zeta S_p(z)$。从而 $S_p/p^2=z E(z^3)$，$E\in\mathbf Z_p\langle z^3\rangle$（以其自变量理解），$\bar E=-A_1^{-2}$。全 $z$ 盘上 $- [A_1^2]S_p/p^2$ 约化为恒等，其解析逆由压缩唯一得到。此处方括号单指 $\mathbf F_p$ 元的 Teichmüller 提升。

还需消除实际 $K^6$ 的首位。设 R1727 的 $M_0(X)=X^a+pL_0^{\,x}(X)$，其根 $x_i=v_C(0)^3$ 各取一个三元轨代表。$D=A/B$，$L_0^{\,x}(x_i)=D(x_i)$。$D$ 的 $2a$ 以上项在此根上均入 $p^2$：$2a\le j<3a$ 的系数整（$G$ 与此处 $B$ 到 $3a$ 的整性同上），$j\ge3a$ 用 $v_p(D_j)+j/a\ge2j/(3a)\ge2$。把 $D_{<2a}=D_{<a}+X^a D_1$ 中的 $X^a$ 换为 $-pL_0^{\,x}$；余式中再过 $X^a$ 才需第二个 $p$。$W[x_i]$ 为 $W$ 自由整幂基，比较常项得
$$
 L_0^{\,x}(0)\equiv B_0^{-1}(1-pU/B_0).
$$
在 $X$ 半径 $|p|^{1/(3a)}$ 作同一边缘留数，
$$
 \log\prod_iG(x_i)=
 -\operatorname{Res}\log(1+pD(X)/X^a)\,d\log G(X)
 \equiv -p V_1/B_0 \pmod{p^2}.
$$
此处 $\operatorname{Res}$ 取边缘 Laurent 的 $X^{-1}dX$。$\|G'/G\|\le|p|^{-1/(3a)}$，所以 $j\ge2$ 项估值至少 $2j/3-v_p(j)>1$。$\prod_iG(x_i)\in1+p\mathbf Z_p$，可在该群取指数。三元轨内 $\prod v_C=x_i$，$a$ 偶，故 $\prod_C g(v_C(0))=p L_0^{\,x}(0)(\prod_iG(x_i))^3$。由 R1727.(4)
$$
 K^q\equiv-B_0\{1+p(U+3V_1)/B_0\}\pmod{p^2}.
$$
因为 $K^6\in\mathbf Z_p^\times$，$(K^6)^p\equiv[\bar K^6]\bmod p^2$。结合 (3),(5)，得到实际有理盘的全幂和参数及其第一位：
$$
 \begin{split}
 w_{\rm tr}(w)&=-\tfrac13\bigl(S_p(z)/p^2\bigr)^3
       \in\mathbf Z_p\langle w\rangle,\qquad
 w_{\rm tr}(w)\equiv C_{\rm tr}w\pmod{p^2},\\
 C_{\rm tr}&=-\frac{B_0^3}{[A_1^6]}
       \left(1+\frac{3p(U+6V_1)}{B_0}\right),\qquad
                 C_{\rm tr}\equiv1\pmod p .                         \tag{6}
 \end{split}
$$
式中 $U,V_1$ 任取整举升。(6) 对 $w=0$ 也成立。整个 $w$ 盘解析可逆，因为它是 $w$ 加 $p$ 倍整 Tate 函数。$\epsilon_s,\epsilon_t,\rho$ 的全部符号经 $(d_s/d_t)^3[\bar K^6]^{-1}=[A_1^6]^{-1}$ 才抵消。若求导，各单个实际商还满足 $dv_C/dz=-b_C^2 g(v_C)^2$，是 (2) 与 R1727 的原 Wronskian 的直接隐函数式。

## 3. 对原全 $I/pI$ 和同一个首 $p$ 位的作用

模 $p$ 时 $L_z$ 是同一实际商的短多项式
$$
 \bar L_z(V)=-A_1^{-2}
       \big\{[F(V^3)/G(V^3)]_{<q}-\bar z V\big\}.                   \tag{7}
$$
证明取 $v_*=v_C(z)$，由 (2) 得 $L_z(v_*)=D_z(v_*)$。所有 $V^q$ 以上项在该剩余幂基为零，具体 $q\le h<2q$ 的 $D_z$ 系数整，$h\ge2q$ 由上节界使 $v_p([V^h]D_z)+h/q\ge1$。更可在整族不用逐点插值：$V^q=-pL_z(V)$ 先在 $\mathbf Z_p\langle z\rangle[V]/P_z$ 作同一归约，该 $q$ 维幂基自由；$P_z$ 的根不相交且全域在上述范围，故 $L_z=D_z\bmod P_z$。$B/B_0=G$ 通过所需次数给 (7)。这里须区别 $P_z$ 与 R1621 中的 Jacobi 多项式 $P$。

取 R1374.(23–26) 的原 $\mathbb T=\eta\mathbb V-\xi\mathbb U\in\mathscr T\otimes (I/pI)$，也可先取同空间任一输入 $T$。取 R1672 原
$$
 H=(1-X)^aP(X)/P(0),\quad
 r=[H^{-3}]_{<k}+\rho_1X^k+\rho_2X^{k+1},
 \quad \Xi=vG/F .
$$
$H\equiv G\bmod X^k$ 来自原 $P/P(0)={}_2F_1(5/6,5/6;4/3;X)$ 的 Euler 变换（亦见 R1672）。原 $A_{\rm Ig}(b)=bP(b^3)\equiv A_1G(X)$ 通过所需 $k$ 窗。将 $[\Xi^{m+1}](1-z\Xi)^m T(b)/A_{\rm Ig}(b)$ 写作系数留数，用 $d\Xi=b^{-2}F^{-2}dv$ 后，得到
$$
 L_z^{\rm per}(T)-L_0^{\rm per}(T)
 =\frac{(-A_1^2)^m}{A_1}\,[v^{m+1}]
   T(b)b^{-2}r(v^3)\{\bar L_z(v)^m-\bar L_0(v)^m\}.                 \tag{8}
$$
在作 (7) 前，被幂乘子恰是 $(F/G-zv)^m-(F/G)^m$，外权准确为 $T(b)b^{-2}G^{-3}/A_1$。乘 $v^3$ 函数只读三的倍数；差有零常项，故第一项能被读的 $v$ 次数至少三，外权只需至 $X^{k-1}$。这正容许使用同一整个 $r$；它的两个自由槽对这里的读取无贡献，在原 P2 的 $[X^a]r(1-X)^{a-1}H$ 和 P3 的 $D(r)=\chi D_*$ 中仍保原值，并未据 (8) 解去。

再取 R1374.(26) 的 $\epsilon_{\rm pol}\epsilon_\infty^{-1} C_{\rm CM}$ 乘 (8) 并用 $T=\mathbb T$，即得原全部饱和 whole 行的模 $p$ 积分多项式，仍在 $I/pI$ 内运算，含 inactive 分量。$L_0^{\rm per}(\mathbb T)=0$ 的来源是原 $yx_0-x_0y=0$ 经该模作用，不能把 $I/pI$ 嵌入 $\mathcal R/p\mathcal R$ 来删。几何根与有理盘分别依 R1374/R1682 的量词。对实际有理共同根 $w_0\ne0$，记 $e_{\rm tr}=(C_{\rm tr}-1)/p\bmod p$。若在 $w_{\rm tr}=[w_0]+p\delta_{\rm tr}$ 测试，同一个原点在 $w=[w_0]+p(\delta_{\rm tr}-e_{\rm tr}w_0)$。因此 R1682.(5) **完整**首 $p$ 行等于
$$
       N_y+(\delta_{\rm tr}+u_\ell w_0-e_{\rm tr}w_0)D
                        \qquad\text{于 }I/pI .                     \tag{9}
$$
这里 $y_0=-3A_1^6w_0$；$N_y$ 含 R1699 的完整整核、$G_\star$ 及真实 whole 总合后在 $I$ 内的除 $p$，$u_\ell$ 是 R1682 的实际规范；一个 $\mathbf F_p$ 数字同时用于所有行。$D=0$ 时仍须 $N_y=0$。深度等同及相差一层的第三端照 R1672 保留。故 (6) 收回的确为同一个原盘及其共同数字，原 (1699.20) 指定深轴或两实际行在指定根的不相容仍未由幂和的一次系数推出。

## 来源及独立核验

冻结全文 60eee1de878b3d3317b08df74708d91d8180e8ec，O2 全文独审通过，root 全文终核。root 另亲回读 R1374.(23–26a)、R1682 全文、R1672 原仿射前缀与 P2/P3，以及 R1486 §4 的物理 Gauss–Manin 基；R1727 的 GH 原文 (23.10)、Prop.23.11 已在同一段工作中逐项核验。可核对 [Gross–Hopkins 原文 §§23–24](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf#page=27) 与 [BAMS 说明中的周期映射、水平向量扩张](https://arxiv.org/pdf/math/9401220)。这里只消费实际闭同源的本征线交换及水平性，未把有限 jet 的近似误作完整周期零点。

终核分别验了对偶矩阵的负号、全族真实商与刚性恒等原理、加权大圆盘的逐层分母界、全部留数尾、Eisenstein 幂基中的常项归约，以及 $K^q$ 到 $K^6$ 的 Teichmüller 消元。式 (8) 所需外窗只到 $X^{k-1}$，不求解原 $r$ 的两个高槽；式 (9) 直接在原 $I/pI$ 用 R1682 的同一 Taylor 数字，未取消 inactive、浅第三端或导数为零的支。全文纸证，无数学程序。O0–O6 仍全部开放。
