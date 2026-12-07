# 一个原极点上的深度零超尖型及指定实二次环类角色的中央零

设 $E/\mathbb Q$ 非 CM，$p>37$ 是原异常素数，$J=j(E)>1728$ 非整，$H=\mathbb Q(E[2])$ 具有群 $S_3$。设 $F$ 为一个二挠点的三次域，$k=H^{A_3}$ 为实二次域，$\delta=\chi_k$，$\theta$ 为 $H/k$ 的一个忠实三次角，$W=\operatorname{Ind}_k^{\mathbb Q}\theta$。原 $p$ 射影像的虚二次商为 $K$，号为 $\epsilon$；它在 $p$ 未歧。固定同一个 $q\mid\operatorname{den}(J)$、同一个几何 $q$ 位及同一个 Tate 标架。

令 $C=\ker(N:\mathbb F_{p^2}^\times\to\mathbb F_p^\times)$。用 $y\mapsto y/\bar y$ 识别 $\mathbb F_{p^2}^\times/\mathbb F_p^\times=C$。对 $\beta\in\widehat C$、$\operatorname{ord}\beta>4$，记 $\pi_\beta=\pi_{\beta^{-1}}$ 为 $\operatorname{PGL}_2(\mathbb F_p)$ 的尖表示；$(-1)^e=-\beta(-1)$。对充分大的 $p$，每一个 $e=0,1$ 都有 $\gg p^{1/48}$ 个不同的非序型，使此型的每个精确层 $p^2$、平中心权二特征形式 $g$ 都满足
$$
 W\epsilon^e\ \subset\ A_g(HK)\otimes\overline{\mathbb Q},
 \qquad L(g\otimes W\epsilon^e,1)=0 .
$$
包含式指 $g$ 的指定 Hecke 嵌入。取 $G=g\otimes\epsilon^e$，在两种情形都有 $\operatorname{rank}A_G(F)>\operatorname{rank}A_G(\mathbb Q)$。若 $p\nmid D_k$，则三项零阶还分别满足
$$
 \operatorname{ord}_{1}L(GW)\ge2,\qquad
 \operatorname{ord}_{1}L(G/F)\ge3,\qquad
 \operatorname{ord}_{1}L(G/H)\ge6 .
$$
允许 $H/k$ 在 $p$ 分歧。若 $p\mid D_k$，中央零来自负根号。结果涉及原点的真角色；尚须在被选中的同一型证明一个指定正号中央值非零，才可能反向排除原点。

## 一、同一 Whittaker 首槽

写 $\psi(x)=\zeta_p^x$，$b\ne0$ 为真实首频。用上三角换标把非裂环面表示为乘法矩阵，其非恒等射影元素为 $h(u)=\left(\begin{smallmatrix}u&d\\1&u\end{smallmatrix}\right)$，$u\in\mathbb F_p$，$d$ 非平方。令 $e_T$ 为环面平均，$e_b$ 为上三角幺群 $U$ 的 $\psi_b$ 幂等元。设 $c=db^2/4$，选任一 $N(v)=c$，$\eta_C$ 为 $C$ 的二次号。则
$$
 p(p+1)\operatorname{tr}_{\pi_\beta}(e_Te_b)
 =\left|\sum_{z\in C}(\beta\eta_C)(z)\,
       \psi(\operatorname{Tr}(vz))\right|^2. \tag{1}
$$
把 $\psi$、$\beta$ 换为逆角不改变此等式。等号右侧的复共轭因子是原因子的根单位倍：共轭 $v z\mapsto\bar v z^{-1}$ 和 $z\mapsto-z$ 都只重新排列 $C$。所以在所选 $q$ 位，式 (1) 是单位当且仅当这一个圆上的 Fourier 和是单位。

给出有限算式。尖角色在恒等、非平幺、非中心分裂正则和特征根比 $z$ 的非裂半单元素处，依次为 $p-1,-1,0,-\beta(z)-\beta^{-1}(z)$。对 $h(u)n(x)$，迹为 $2u+x$、行列式 $u^2-d$。记 $\eta$ 为有理二次号，$\operatorname{Kl}(y)=\sum_{l\ne0}\psi(l+y/l)$。对 $z\ne\pm1$，取 $T=2+z+z^{-1}$，固定根比的一个无序共轭类给圆锥
$$
 (2u+x)^2=T(u^2-d).
$$
每点的权是 $\psi(bx)$。以加性乘子展开并分别完成 $u,2u+x$ 的平方，得到 $\eta(T)\operatorname{Kl}(db^2(4-T)/4)$；$\eta(T)=\eta_C(z)$ 由 $T=N(1+z)$。$z=-1$ 时仅 $\eta(d-u^2)=-1$ 的零迹元素属于非裂类。其双份权为 $2\sum_{\eta(d-u^2)=-1}\psi(-2bu)=-\eta(-1)\operatorname{Kl}(db^2)=\eta_C(-1)\operatorname{Kl}(4c)$。$z=1$ 的几何圆锥写成 $(2u+x-2u)(2u+x+2u)=-4d$，其权和为 $-1$，配上非平幺的负号得 $1$。余下 $h=1$ 按恒等与非平幺合计 $p$。故角色和的常项为 $p+1$。

对于 $z\ne1$，$\sum_{Ny=c}\psi(\operatorname{Tr}(y(1-z)))=-\operatorname{Kl}(cN(1-z))$。确实，按迹 $t$ 数给定非零范数 $l$ 的元素，个数为 $1-\eta(t^2-4l)$，再用二次 Gauss 和；等价地，分裂方程 $x+l/x=t$ 的解数为 $1+\eta(t^2-4l)$。$z=1$ 时圆和恰 $p+1$。将它乘 $(\beta\eta_C)(z)$ 在全 $C$ 求和，代 $y=vw$ 再令 $z\mapsto w^{-1}z$，即为式 (1)。

## 二、同一 $q$ 上两种奇偶型各自的支撑

以下的行秩和 Fourier 支撑都在 $\overline{\mathbb F}_q$ 计算。$q\ge2p-1$，所用有限群阶及 $2$ 均为单位。对每个 $\sigma=\pm1$，令
$$
 P_t(z)=\psi(\operatorname{Tr}(tz)),\qquad
 A_t=P_t+\sigma P_{-t},\qquad
 t\in S=\{Nt=c\},\quad z\in C.
$$
所有 $A_t$ 是同一行在 $C$ 下的平移。设其行秩为 $s$；因 $q\nmid p+1$，$s$ 等于 $\beta\eta_C$ 属指定奇偶性时式 (1) 的非零角个数，暂时容许两个小阶例外。记 $D_t=P_t+P_{-t}$。每个偶 $m$，$D_{mt}$ 是 $A_t$ 的次数 $m$ 多项式：从 $D_{2t}=A_t^2-2\sigma$ 和二倍递推即得。因此这些行的有限次数乘积都在 $s$ 个基行的相应次数多项式空间。

取 $\tau^2=d$、$\bar\tau=-\tau$。按 $B\in\mathbb F_p$ 取两处同时为非零平方的值
$$
 A^2=dB^2+16c,\qquad A'^2=dB^2+64c .
$$
各二次多项式无重根，彼此无共同根，二次 Weil 界给 $p/4+O(\sqrt p)$ 个 $B$。按 $\pm B$ 配对后，得到约 $p/8$ 条不同边 $[A]\longleftrightarrow[A']$，方括号忽略符号。一个顶点作为左端及右端各至多一次；由 $A'^2-A^2=48c\ne0$，没有自环或反边重计。贪心可取至少 $p/24-O(\sqrt p)$ 条顶点不交的边。对应行
$$
 X\longmapsto\psi(AX)+\psi(-AX)-\psi(A'X)-\psi(-A'X)
$$
在全 $X\in\mathbb F_p$ 上线性无关，因它们的四个加性 Fourier 支撑两两不交。

写 $a=(A+B\tau)/2$、$a_1=(A-B\tau)/2$ 及带撇的同式。由上述方程 $a,a_1\in2S$，$a',a_1'\in4S$。对 $1\le j\le6$，
$$
 D_{ja}D_{ja_1}-D_{ja'}D_{ja_1'}=D_{jA}-D_{jA'},
$$
因为两积中的 $D_{jB\tau}$ 完全相消。右侧在 $z\in C$ 的值，是相应独立行在 $jX$、$X=\operatorname{Tr}z$ 的值。左侧属于次数至多 $8j$ 的行乘积空间，故各限制矩阵秩 $\ll (1+s)^{8j}$。令 $\mathcal D=\operatorname{Tr}(C)$，它由 $X^2-4$ 为非平方或零的 $X$ 构成。$\bigcup_{j=1}^6j\mathcal D$ 漏掉的列至多 $p/64+O(\sqrt p)$，因为漏掉要求全部六个 $X^2-4j^2$ 同为非零平方；这些二次式各自及所有非空子积均无重根，逐项用固定次数 Weil 界。全矩阵的秩至多为六个限制秩与漏掉列数之和。故 $s\gg p^{1/48}$，同时适用于两种 $\sigma$。将 $\beta$ 换为 $\beta\eta_C$ 只换奇偶标签，去掉 $\operatorname{ord}\beta\le4$ 并识别 $\beta,\beta^{-1}$ 不改量级。

## 三、积分首项与原点下降

满算术 $p$ 层的分裂环面固定微分可取精确层 $p^2$ 的正规化形式，实际满尖首系数为一。$q$ 避开群阶。$U$ 的每个非平加性角在 $\pi_\beta$ 中恰一维，其向量可从正规化微分用 $e_b$ 取得，并按真实尖的对角换标使首系数为一。再施 $e_T$，真实同一首频系数变为 $\operatorname{tr}(e_b e_T)$：在一维 $e_b$ 子空间上 $e_b e_T e_b$ 正是该标量。群平均与右移保持所有尖的 $q$ 整性；完整算术水平上的映射取自两条横截 $p$ 线给出的循环 $p^2$ 同源。可先用各有理右移及 $T$ 平均再用根单位系数取其线性组合，因此检出的是同一个 $A_g$。满算术分量、归一化和尖型的有限模型亦见 [Mercuri–Schoof，Props. 4.1、5.1、6.3](https://reneschoof.github.io/mcom3503.pdf)。

两条横截原 $2$ 核仍给同一标架的 $t,-t$，$v_q(t)=v_q(\operatorname{den}J)/(2p)\ge1/2$。首项为 $2t$ 乘上述 $q$ 单位，积分的所有高阶项严格较深。$T$ 正规化子内的反射在固定线上作用 $-\beta(-1)$：陪集内的对合恰一半为非裂对合，另一半分裂，按角色表取均值。三点增广表示随 $HK/\mathbb Q$ 给出 $W\epsilon^e$；原三次域的不变线及二次扭下降与 [R2113 §五](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 相同。每个本地型可取到实际的新形式：例如用 $X(p)$ 的 Eichler–Shimura/Manin 符号，在每个有限尖表示上的重数为 $(p-1)/12+O(1)$（取两算术行列式分量的通常分解，亦可用下段的群表示计算）。下面中央值论证对每个实际系统分别适用，无须挑选共同非零的两个不同系统。

有关重数的群计算如下。取行列式平方类上的一个几何分量，甲板群为 $G^+=\operatorname{PSL}_2(\mathbb F_p)$；满算术分量由它诱导到 $G=\operatorname{PGL}_2(\mathbb F_p)$。$\pi_\beta|G^+$ 在阶 $>4$ 时不可约，因为与二次行列式扭同构必迫 $\beta^2=\eta_C$。从 $\operatorname{PSL}_2(\mathbb Z)=C_2*C_3$ 的一次群上同调得到 $\dim H^1=\dim\pi_\beta-\dim\pi_\beta^{C_2}-\dim\pi_\beta^{C_3}$；尖的幺不变向量为零，故这是紧曲线的一次上同调。有限角色在非恒等的二、三阶元素上绝对值至多二，实值性使全纯与反全纯重数相等。以强重数一及深零尖型的精确导子 $p^2$ 得断言。

## 四、给实环面周期指定 $p$ 处单位角

用到 [R2113 固定实二次域的张成证法](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 的一个局部加强。取 $k\hookrightarrow M_2(\mathbb Q)$ 的一个固定嵌入 $i_0$，用整格将 $\mathcal O_k$ 嵌入 $M_2(\mathbb Z)$。在任意给定的 $p$ 进邻域内取嵌入，其正向闭测地线仍张成任意同余群紧曲线的复一次同调。下面给出保持原辅助小型的细节。

下推到一份主同余层 $\Gamma(M)$；可把 $p$ 放进 $M$。选全正范数一单位 $\lambda=x_0+y_0\sqrt d_k\ne1$，其中 $k=\mathbb Q(\sqrt{d_k})$，使 $\gamma_0=i_0(\lambda)\in\Gamma(M)$。写其两行 $(A_0,B_0),(C_0,D_0)$。$C_0\ne0$ 因特征根非有理，取逆后可令它为正。取 $M'$ 为 $M$ 的足够高次幂，使 $p$ 处近似精度超过 $v_p(y_0)$ 加指定精度。$Q_0=C_0M'$。取正整数 $l$ 使 $\lambda^l=1\bmod Q_0\mathcal O_k$，以后指数 $n=1\bmod l$。相应 $x_n,y_n$ 按 $\lambda^n=x_n+y_n\sqrt{d_k}$ 定义；在 $p$ 未歧时所需分母皆是 $p$ 单位。

设真非零谐调类在宽 $M'$ 的一个全纯或反全纯 Fourier 系数 $n_0>0$ 非零。选新的奇素 $\ell$ 在 $k$ 分裂、避开 $Q_0n_0$，并固定一个 $\ell$ 处嵌入。在 $\mathbb Z_\ell^\times$ 中 $\lambda^l$ 无穷阶，故其整幂闭包包含 $1+\ell^s\mathbb Z_\ell$。取 $m\to\infty$ 使 $\ell^m=1\bmod M'$，设 $C_0\ell^m=C_*$、$Q=M'C_*$。取 $a\bmod Q$ 满足 $a=A_0\bmod Q_0$ 及 $a=\lambda\bmod\ell^s$。$a$ 与 $Q$ 互素。对每个 $a$ 可取 $n>0$，$n=1\bmod l$ 且在选定的 $\ell$ 处 $\lambda^n=a\bmod\ell^m$。令
$$
 d_*=\operatorname{Tr}(\lambda^n)-a,\quad b_*=(a d_*-1)/C_*,\quad
 \gamma=\begin{pmatrix}a&b_*\\ C_*&d_*\end{pmatrix}.
$$
在 $Q_0$ 部分 $d_*=D_0$，在 $\ell^m$ 部分 $d_*=a^{-1}$；$b_*$ 为整数且 $\gamma=\gamma_0\bmod M'$。这里用了 $\ell^m=1\bmod M'$ 及 $A_0D_0-1=C_0B_0$。故 $\gamma\in\Gamma(M)$，它所给的嵌入把 $\sqrt{d_k}$ 送到 $(\gamma-x_n I)/y_n$，在 $p$ 处落于指定的 $i_0$ 邻域。

为完整起见，$a$ 在模 $B_*=Q_0\ell^s$ 的一个单位类上变化，且 $d_*=D_*a^{-1}\bmod Q$，$D_*=A_0D_0\bmod Q_0$、$D_*=1\bmod\ell^m$。按 R2113 取 $z=a/C_*+i C_*^{-4/3}$，$\gamma^{-1}z=-d_*/C_*+i C_*^{-2/3}$。两端原函数差等于此闭轨的周期。用 $e(-n_0a/Q)$ 挑全纯项（反全纯时反号）；近端选同余 $n=n_0$，其余频率 $n\equiv\pm n_0\bmod Q/B_*$ 的总误 $\ll C_*^{-1/3+o(1)}$，常数可依固定微分与固定层。远端的归一化 Kloosterman 和第一系数是 $-n_0+jQ/B_*$，与 $\ell$ 互素，与 $Q$ 的最大公因子有固定界 $Q_0$。第二系数变为 $\pm nD_*$ 不影响 Weil 界，故远端全部 $\ll C_*^{-1/6+o(1)}$。原第一系数非零，遂得所需的指定邻域张成。这是复同调结论。

若 $p\nmid D_k$，在 $i_0(\mathcal O_{k,p}^\times)$ 选择有限向量，其角使环面 Fourier 所选的辅助角 $\alpha'$ 在这些单位上取 $\theta_e^{-1}$，其中 $\theta_e=\theta(\epsilon^e\circ N_{k/\mathbb Q})$。该要求可以逐个在真实的 $\pi_\beta$ 中支付：分裂环面限制为正则表示；非裂环面限制为正则去掉 $\beta,\beta^{-1}$；$\theta_e$ 在 $p$ 的单位上阶至多三，$p>3$，因此来自剩余域并且没有被去掉。嵌入足够接近 $i_0$ 使每个单位的模 $p$ 矩阵相同。取原无穷号 $(-1)^e$ 的反号谐调类，求上述非零周期。有限向量保持固定，右无穷反射的特征用 [R2113 §三](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 的全分量下降；此处在 $p$ 处的有限标架取原环面单位的逆像，行列式全满：在全单位群的角核内仍有非平方行列式（角的阶至多三），再乘标量单位的平方，行列式仍全满。在紧 idèle 环面上对全正实部的周期作有限 Fourier 分解，便有一个相反无穷号的 $\alpha'$，满足上述实际 $p$ 单位条件及
$$
 L(g,\operatorname{Ind}_k^\mathbb Q\alpha',1)\ne0
$$
（Waldspurger，Théorème 2，见 [原刊 pp. 221–222](https://www.numdam.org/article/CM_1985__54_2_173_0.pdf#page=50)）。除指定的 $p$ 单位外，不预设辅助角的导子。

## 五、尖型的 BSV 与中央符号

按 R2113 的 Tate 提升写两张混合无穷号的尖权一形式 $a,b$，使 $a\otimes b=W\epsilon^e\oplus\operatorname{Ind}\alpha'$。它们各在 $k$ 上的射影转动角为 $\theta_e\alpha'$ 与 $\theta_e/\alpha'$（可以各自取逆）。第一角在 $p$ 的惯性上平，且 $k$ 于 $p$ 未歧，因此 $a$ 的 $G_{\mathbb Q_p}$ 惯性像全为标量。该标量角色在 Frobenius 共轭下不变，可延到 $\mathbb Q_p^\times$ 的有限阶角色：在惯性商上因 Weil 群的非歧商为循环，可任选有限阶的均匀子值。再用模 $p^j$ 的有理 Dirichlet 角色调整 $a$ 并对 $b$ 作互逆扭，把第一张的 $p$ 惯性全消去，而不改总张量、权一混合符号、不可约性及实乘域。此时三导子的最大公因子为一，因为 $g$ 只有 $p$ 歧。

若反设 $L(gW\epsilon^e,1)\ne0$，两中央因子均非零，全局三重号为正。无穷处权 $(2,1,1)$ 非平衡；任有限 $v\ne p$ 的 $g_v$ 为未歧互逆对，对每张诱导表示的局部符号均是 $\delta_v(-1)$，三重积为正。唯一剩余的 $p$ 处三重号因此为正。$\operatorname{ord}\beta>4$ 排 $g$ 的 CM：若有虚二次 CM 域，其判别式只支持 $p$，故在 $p$ 分歧；而 $\pi_\beta$ 的射影转动阶 $>2$，其唯一二次诱导域是未歧二次扩张。对辅助素依 R2113 选在 $k$ 惰且全部好、权二普通、避开残余例外；两张权一的唯一实诱导域均为 $k$。因此 BSV Astérisque 434 的定理 B、推论 8.2 及同一 $A_g$ 的解析子群定理逐嵌入论证全可用。与第三节物理点的 $W\epsilon^e$ 分量相矛盾。

最后算各个号。深度零酉参数为自未歧二次扩张诱导的 $\widetilde\beta$，单位上即 $\beta$，在有理均匀子 $p$ 取 $-1$ 以使行列式平。标准导子零加性角色的局部号为 $-\beta(-1)$：有限 Gauss 和按 $\mathbb F_p^\times$ 的直线分组，只有迹零线多出 $p$ 倍，而该线在 $C$ 的标签为 $-1$。未歧二次诱导的 $\lambda$ 常数为一。若 $p$ 在 $k$ 裂，$W\epsilon^e$ 在此为互逆对，故张量局部号为 $1$。若 $p$ 在 $k$ 惰，基变换给两个同域诱导角 $\widetilde\beta\theta_e^{\pm1}$。它们都是真导子一次，单位上 $\theta_e$ 阶至多三，$\theta_e|_{\mathbb Q_p^\times}=1$；两 Gauss 号之积仍是一。其余有限号 $\delta_v(-1)$ 全乘为一（$p$ 处 $\delta$ 未歧、无穷为偶），权二无穷号的平方为一，故 $L(GW)$ 的号正。又 $w(g)=\beta(-1)$，而有理二次号 $\xi=\epsilon^e$ 或 $\epsilon^e\delta$ 在 $p$ 未歧，$g$ 的导子指数二，故 $w(g\xi)=w(g)\xi_\infty(-1)=-1$。Artin 分解如 R2113 得三、六阶结论。

若 $p\mid D_k$，原 $H$ 在 $p$ 的惰性因 $p>3$ 为循环，含一个换位；其正规化子在 $S_3$ 恰为相同的二阶群，所以 $W_p=1\oplus\delta_p$。$\delta_p$ 的惯性非平二次。其对 $\widetilde\beta$ 的扭在剩余域上乘 $\eta\circ N$，且在均匀子 $p$ 的范数 $p^2$ 上平凡。上述两个有限 Gauss 号之积即 $\eta(N(\sqrt d))=\eta(-d)=-\delta_p(-1)$，$\epsilon$ 未歧扭不动。乘其它各处得到 $w(GW)=-1$。这一步独立于辅助环类角的导子。
