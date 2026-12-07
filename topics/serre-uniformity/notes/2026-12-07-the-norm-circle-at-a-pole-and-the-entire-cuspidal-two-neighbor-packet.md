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


## 六、虚二次二挠号及在 $p$ 分歧的正号行

若 $J<1728$ 非整且原二挠群仍为 $S_3$，则 $k$ 为虚二次域，三次域 $F$ 有一个实嵌入。于同一个原 $q$ 和每个奇偶性仍有 $\gg p^{1/48}$ 个深零尖型，使该型每个精确 $p^2$ 系统满足
$$
 W\epsilon^e\subset A_g(HK)\otimes\overline{\mathbb Q},\qquad
 \operatorname{rank}A_{g\otimes\epsilon^e}(F)>
 \operatorname{rank}A_{g\otimes\epsilon^e}(\mathbb Q),\qquad
 L(gW\epsilon^e,1)=0 .
$$
$k\ne K$ 时 $HK$ 的 Galois 群仍为直积；$k=K$ 时，三点的置换和定向按照同一个 $S_3$ 元素同时作用，故增广空间为 $W\delta^e\simeq W$。前三节在本分支毫无改动。二次扭的秩比较仍只用 $W$ 的换位不变线，并不要求三次域全实。

现在 $k/\mathbb Q$ 是 CM，$\theta_e=\theta(\epsilon^e\circ N_{k/\mathbb Q})$ 是有理 idèle 上平凡的有限阶角。所选 $g$ 非 CM，其阿贝尔簇满足 Eichler–Shimura 的相容性。若该中央值非零，则 [Nekovář，Canad. J. Math. 64 (2012)，Th. A′，pp. 592–593](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=5) 给 $A_g$ 在 $\theta_e$ 与 $\theta_e^{-1}$ 各自的真实分裂域上的对应角色部分有限；可取该定理给出的正密度辅助素来满足 (A1′)–(A3′)，不要求三种导子互素（见同文 §0.12）。而上述 $W\epsilon^e$ 在 $G_k$ 上正是这两个角色之和，其对应非零向量由角色核固定，于有理系数点空间按有限群下降到相应的实际分裂域。矛盾。

无穷处 $W$ 是两个相反符号，权二离散系被实符号扭后同构，故张量无穷号仍为正。第五节在其余各处的局部计算保留，但 $\delta_\infty(-1)=-1$。因此
$$
 w(gW\epsilon^e)=
 \begin{cases}-1,&p\nmid D_k,\\ +1,&p\mid D_k.\end{cases}
$$
特别地，当 $p\mid D_k$ 时 $K\ne k$ 且 $\operatorname{ord}_{1}L(gW\epsilon^e)\ge2$。这给 $B_{p,\infty}$ 的同一个虚二次环面正号分量，无须假设 $H/k$ 的判别式小，亦未主张该分量已有一个反向非零中央值。

## 七、有限首项及指定嵌入的算术分量

为列明两个可同时核查的局部归一，令 $\gamma=\beta\eta_C$，$S_\gamma(t)=\sum_{z\in C}\gamma(z)\psi(\operatorname{Tr}(tz))$。复共轭先用 $z\mapsto z^{-1}$、再以 $z\mapsto-\bar t z/t$ 换元，精确给出
$$
 \overline{S_\gamma(t)}=\gamma(-t/\bar t)S_\gamma(t).
$$
故在每个 $q$ 位都可同时对两个因子取赋值。若原正规化子反射的两种标记之一为 $e$，取 $\sigma=-(-1)^e\eta_C(-1)$。行 $P_t+\sigma P_{-t}$ 在 $\gamma$ 的 Mellin 系数为 $(1+\sigma\gamma(-1))S_\gamma(t)$，在目标标记上为 $2S_\gamma(t)$，在相反标记上为零。固定同一个实际 $q$ 位和 $\psi$，$t\in S$ 只把该系数乘以 $\gamma$ 的根单位。第二节在 $\overline{\mathbb F}_q$ 的秩因而逐个给出第三节 $e_b e_T e_b$ 的实际单位。投影作用在算术满层：在两条有序不同 $p$ 线确定的分裂环面线上用精确层 $p^2$ 新形式，再施 $e_b$ 选取此满尖的第一频。限制于 $U$ 的每个非零频各一次，真实首 Fourier 泛函除其本频外全零，故最后 $e_T$ 所得首系数确是矩阵系数 $\operatorname{tr}(e_b e_T)$。完整同一 $2$ 标的两个横核的满尖参数分别为 $t_0$ 及 $-t_0$；若 $q$ 是原极点，则 $v_q(t_0)\ge1/2$，且对 $n\ge2$ 有 $n v_q(t_0)-v_q(n)\ge2v_q(t_0)$。因此该差的非零性是在同一 $q$ 的同一首项检出。

第四节的局部标架可以始终选成真正的全局嵌入。就所需未歧二次代数而言，$\mathcal O_{k,p}$ 的两种整最优嵌入由 $\operatorname{GL}_2(\mathbb Z_p)$ 共轭（模格分别为未歧整环的秩一自由模或两个 $\mathbb Z_p$ 直加因子）。以中央化子的单位范数调共轭矩阵的行列式为一，再提升 $\operatorname{SL}_2(\mathbb Z/p^v)$ 的所需元素至 $\operatorname{SL}_2(\mathbb Z)$。于是第四节可从全局整 $i_0$ 开始，逼近每个指定的整邻域。一般固定有理基变换的分母亦可通过选取保持整数格的子序之全正单位先行清除。

在 $p$ 处取剩余环面上的指定单位特征向量 $v_p$，把 $\mathbb F_p^\times$ 标量包括在其稳定子里。取 $K'_p$ 为 $\operatorname{GL}_2(\mathbb Z_p)$ 中该单位角核的逆像。此处只需阶一或三的角，故其核含非平方行列式（整个环面行列式满、核指数为奇数），配合全体标量单位即有 $\det K'_p=\mathbb Z_p^\times$；其它有限处可直接取整最大紧群。为了在每个有限标架都获得同一无穷号，令 $j_\infty=\operatorname{diag}(-1,1)$，在权二离散系中由权 $+2$ 极小向量 $v_+$ 取
$$
 v_\infty=v_+ + s\,\pi_\infty(j_\infty)v_+,\qquad s=\pm1 .
$$
同一有限张量的实右反射恒取本征 $s$，无需假设 $j$ 的有限部固定 $v_p$。对竖直切向量，这两个实权给相应全纯及反全纯谐调分量。其在恒等有限标架、正行列式组件上的谐调类非零：全纯权投影是 $v_+$；$\det K'=\widehat{\mathbb Z}^\times$ 以及 $\operatorname{SL}_2$ 的强逼近给 $\operatorname{GL}_2(\mathbb Q)^+\backslash\operatorname{GL}_2(\mathbb A_f)/K'$ 为单点。若真全纯微分在该组件恒零，便在所有正组件恒零；负组件也由有负行列式、有限像入 $K'$ 的有理矩阵交通（取固定行列式 $-1$ 的有限开条件再用同一强逼近）。这与 $v_+\otimes v_f\ne0$ 矛盾。固定有限向量的 $+2$ 与 $-2$ 两权也不能在全部切向量上互相抵消。

在主同余覆盖上可将宽统一为 $M'$，取该谐调类自身一个非零频率 $n_0$，并依其全纯或反全纯部分选用相应符号的平均。第四节近端取 $n_0$ 的一个主项；相反权频率在 $Q/B_*>2n_0$ 后不会含这一项。选择的矩阵 $\gamma$ 确定一个实共轭标架 $h_\infty$，把其正向选为基准对角轴。对环面 idèle 在实处的另一符号分量右乘的作用，代至同一实标架严格为 $(t h_\infty)j_\infty$，所取的 $s$ 在每个有限理想类上于是相同。若稳定子有负范数单位会迫某一号的周期为零；这里从指定号的非零轴周期出发，故有限环类 Fourier 分解恰得到同号的非零分量。$p$ 单位作用在 $v_p$ 上由同一 $i_0$ 的剩余嵌入给出；周期取其逆特征或改取倒数角后得到第四节所需的 $\alpha'|_{\mathcal O_{k,p}^\times}$。该步骤不把用来证非零的辅助角色当作原 $\theta$。

## 八、所有深零型的整分母反向界

对前述实或虚 $k$，若任一 $\operatorname{ord}\beta>4$ 的一份精确 $p^2$ 系统 $g$ 未出现上述 $W\epsilon^e$，则
$$
 \log\operatorname{den}(J)\ \le\ \frac{p(p-1)}{2}\log\!\left(\frac{p(p+1)}{p-1}\right).
 \tag{2}
$$
因而分母超过 (2) 时，两种奇偶性的**全部**这些型的每一份 $g$ 都出现原角色，且全有上述中央零。此推论是本地深零型的指定系统检验。主系列已有相应整分母方法，见 [原证](2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md)。

固定一个非平方 $d_0$ 及一个非零 $v_0$，使 $N(v_0)=d_0/4$。记
$$
 T_\beta(a)=|S_{\beta\eta_C}(a v_0)|^2,\qquad a\in\mathbb F_p^\times .
$$
任意原极点的 $d$ 都与 $d_0$ 同平方类；改变 $b$ 或规范化的 $v$ 只重标 $a$、按 $C$ 乘一个根单位，或以逆角交换定向，故式 (1) 的分子在每个 $q$ 恰等于某个 $T_\beta(a_q)$。当 $\gamma=\beta\eta_C$ 且 $\gamma^2\ne1$，所有 $S_\gamma(a v_0)$ 在特征零中都非零。将和按 $x=\operatorname{Tr}(v_0 z)$ 分组：由于 $N(v_0)$ 非平方，每个非空纤维恰有两个点且有空纤维。若在 $a\ne0$ 处为零，$\Phi_p$ 在 $\mathbb Q(\beta)$ 上不可约，会迫所有纤维的系数相等，故全为零。可是每个二点纤维的两项若均相消，就会使 $\gamma(z)^2=-\gamma(\bar v_0/v_0)$ 对全部 $z\in C$ 成立，矛盾。同一二点计数给出精确的 Parseval 等式
$$
 \sum_{a\in\mathbb F_p^\times}T_\beta(a)=p(p+1).
$$
事实上对所有 $a$ 用加性正交，保留 $z'=z$ 和 $z'=\bar v_0/(v_0 z)$ 两个互不相交的支；第二支给 $\sum_C\gamma(z)^2=0$，而 $S_\gamma(0)=0$。

令 $F_\beta=\mathbb Q(\beta+\beta^{-1})$（写作该角色值所生成的最大实子域），$b_\beta=[F_\beta:\mathbb Q]$，$F_p^+=\mathbb Q(\zeta_p+\zeta_p^{-1})$。由式 (1)，$T_\beta(a)$ 是 $F_\beta F_p^+$ 的代数整数：$\beta\mapsto\beta^{-1}$ 不改类型，$a\mapsto-a$ 也不改平方模。这两域无交。若一个指定 $g$ 的原增广分量为零，$A_g$ 上的有理 Hecke 作用及有理 Galois 模使同一 Hecke 轨的全部共轭都为零。因此对所有 $\sigma\in\operatorname{Gal}(F_\beta/\mathbb Q)$，头三节的微分可以在同一个 $q$ 和同一标架用于相应的 $g^\sigma$；该两邻差在该分量的形式积分为零。系数在 $q$ 处整，两个横核是 $t_0,-t_0$，所以只剩奇数项。$h=v_q(t_0)=v_q(\operatorname{den}J)/(2p)\ge1/2$，奇数 $j\ge3$ 满足 $(j-3)h\ge v_q(j)$。由首系数为 $T_{\beta^\sigma}(a_q)/(p(p+1))$ 得
$$
 v_q(T_{\beta^\sigma}(a_q))\ge2h=\frac{v_q(\operatorname{den}J)}p .
$$
这里没有假设该首系数预先是单位。

取 $C_\beta(a)=\prod_\sigma T_{\beta^\sigma}(a)\in\mathcal O_{F_p^+}$。全部 $C_\beta(a)$ 互为共轭，因此 $N_0=|N_{F_p^+/\mathbb Q} C_\beta(1)|$ 为同一个正整数。对每个 $q\mid\operatorname{den}J$，在给定的 $q$ 位取相应 $a_q$ 即得 $p\,v_q(N_0)\ge b_\beta v_q(\operatorname{den}J)$。这也可直接从 $q=\pm1\bmod p$ 故其在 $F_p^+$ 全裂读出。另一方面，按 $\pm a$ 取一半，逐个 $\sigma$ 用上述 Parseval 等式和算术几何平均，得
$$
 \operatorname{den}(J)^{b_\beta}\ \mid\ N_0^p,\qquad
 N_0\le\left(\frac{p(p+1)}{p-1}\right)^{b_\beta(p-1)/2}.
$$
这给 (2)，不收费 $b_\beta$，也不要求不同极点的 $a_q$ 或所选 $q$ 位固定。

## 九、每一种奇偶性的八次秩界

在第二节记号下，同一实际 $q$ 的每种奇偶性有 $s\gg p^{1/8}$。以下是代数闭剩余域中的线性秩估计；用到的 Weil 计数只数标记的 $\mathbb F_p$ 坐标，不对原曲线或异常素数作计算筛选。

取 $\mathbb F_p^\times$ 的非零平方作左顶点，非平方作右顶点。令 $x=A^2$、$y=d B^2$，各顶点分别只记 $A,B$ 至符号。对 $1\le j\le4$，若 $x-y=4cj^2$，即连一条标号 $j$ 的边。置 $A_t=P_t+\sigma P_{-t}$ 如前；对任意 $j\ge1$，$P_{jt}+\sigma^j P_{-jt}$ 为 $A_t$ 的 $j$ 次多项式，由初值 $2,X$ 与递推 $Q_j=XQ_{j-1}-\sigma Q_{j-2}$ 可见。对于一条上述边，$t=(A+B\tau)/(2j)$ 与 $\bar t$ 均属 $S$。将两条行的 $j$ 次多项式相乘，得到
$$
 D_A+\sigma^jD_{B\tau},\qquad D_v(z)=P_v(z)+P_{-v}(z).
$$
所以全部边像的秩至多 $\binom{s+8}{8}$。

从图的自由顶点空间映到 $C$ 上的函数，分别送左顶点到 $D_A$、右顶点到 $D_{B\tau}$。仅左顶点的像就有至少 $p/4-O(1)$ 维：在 $X=\operatorname{Tr}(z)$ 上，$D_A=\psi(AX)+\psi(-AX)$，这些行与常数构成 $\mathbb F_p$ 偶函数空间的一组基，限制到 $\operatorname{Tr}(C)$ 上仍张成全部偶函数，而该集合包含 $p/4+O(1)$ 个模符号的坐标。去掉常数至多损一维。全顶点空间中，带号边 $[x]+\sigma^j[y]$ 的张成空间之余维至多为图的连通分支数：在其正交补中，一个点的系数决定同分支上所有系数。

下面证明连通分支数至多 $0.241p+O(\sqrt p)$。以 $4c$ 作坐标缩放，四个步长为 $a_i\in\{1,4,9,16\}$。固定一个左根顶点，给定其二次号，第一层的四个新坐标是根减 $a_i$，第二层十二个候选是根加 $a_j-a_i$、$i\ne j$。这些偏移在足够大的 $p$ 下互异，也都非零：六个正差为 $3,5,7,8,12,15$，与四步长无交。右根同理，把全部偏移取负。逐项展开至多十七个互异一次式的 Legendre 号并用 Weil 界，给每个指定号型的根数为其独立公平符号概率乘 $p$ 加 $O(\sqrt p)$；包含零值的有限多个根另计。因此给定根所属一侧时，半径二邻域的大小按如下有限分布计数，误差为 $O(\sqrt p)$：
$$
 1+D+X,\qquad
 D\sim\operatorname{Bin}(4,1/2),\qquad
 X\mid D\sim\operatorname{Bin}(3D,1/2).
$$
的确先要四个邻点中号合者，再对这些点各自的三个互异新点取相应的号。这一步只估半径二的大小，不假定更远的路径独立。每个连通分支的所有顶点贡献的 $1/|\mathrm{ball}_2|$ 之和至少一；故总分支数至多
$$
 p\sum_{d=0}^{4}\frac{\binom4d}{16}
 \sum_{x=0}^{3d}\frac{\binom{3d}{x}}{2^{3d}(1+d+x)}
 +O(\sqrt p) < 0.241p+O(\sqrt p).
$$
此有限有理和恰为 $2301530953/9559080960<1/4$。于是带号边的函数像至少有 $(1/4-0.241)p-O(\sqrt p)$ 的秩，得 $s\gg p^{1/8}$。去掉小阶和共轭倒数照第二节，故原两邻的所有中央零与实际秩结论都可以用此改进的数目。

## 十、本原环面线、两个复端高度及虚域的 Artin 零阶

式 (2) 可加强为
$$
 \log\operatorname{den}(J)\le
 \frac{p(p-1)}4\log\!\left(\frac{p(p+1)}{p-1}\right).
 \tag{3}
$$
取一个有限扩张的 $q$ 进整数环 $\mathcal O$，含本地型、系数和所需单位根。固定第七节 $w_b=e_b f$，真满尖首系 $\ell(w_b)=1$，记 $G=\operatorname{PGL}_2(\mathbb F_p)$、$\Lambda=\mathcal O[G]w_b$。所有向量在此尖积分，且 $\Lambda$ 张成原 $\pi_\beta$。$q\nmid |G|$，其绝对不可约表示在足够大的分裂整环上有绝对不可约剩余：通常的整中心幂等元将分裂的半单剩余群环分块，各剩余块维数等于特征零的平方维数（特征不整除群阶时普通特征标与模特征标逐一相同）。因此 $\Lambda$ 作为 $G$ 格可以配一份 $G$ 不变的完美双线性形式。具体先取自对偶性的有理配对，整体缩放使之整且有一项单位，剩余根基由不可约性为零。$e_T$ 关于此配对自伴，$e_b$ 对偶于 $e_{-b}$；在一维 $e_T\Lambda$ 上限制必完美，因此配对为对称型。$e_{\pm b}\Lambda$ 之间也完美对偶。$w_b$ 为 $e_b\Lambda$ 的本原基（$\ell(w_b)=1$ 且 $\ell(\Lambda)\subset\mathcal O$）。

令 $v$ 为 $e_T\Lambda$ 的任一基。$r=\operatorname{diag}(-1,1)$ 正规化同一显式环面，交换 $b,-b$；$rv=(-1)^e v$。于是 $e_bv=\ell(v)w_b$，$e_{-b}v=(-1)^e\ell(v)r w_b$。对实际格上的两条本原对偶线取迹即得
$$
 \operatorname{tr}(e_Te_b)
 =\frac{\langle e_bv,e_{-b}v\rangle}{\langle v,v\rangle}
 =\ell(v)^2\cdot u,\qquad u\in\mathcal O^\times .
$$
若本包缺失，则全部 $T$ 固定物理微分在 $t_0,-t_0$ 的积分差为零；特别适用于本原 $v$，因为它在 $\mathcal O[G]w_b$ 中，且 $e_T v=v$，所有系数的任何一份 $q$ 进线性组合仍积分且仍是同一精确系统。第八节的奇次尾给 $v_q(\ell(v))\ge v_q(n)/p$。故 $p v_q(T_{\beta^\sigma}(a_q))\ge 2 v_q(n)$，对全部 $\sigma$ 共用同一原尖。代入同节的 $N_0$ 得 (3)。

对于整 $J$ 或实无穷端占主导的有理 $J$，尚能独立控制每个型遗失了多少实际原邻点分量。设 $L_\infty=1+\log^+|J|$，$s_\beta$ 为固定非序型的系统数，$b_\beta'$ 为其中原两邻差在 $(-1)^e$ 有向商上为挠的系统数。$s_\beta=(p-1)/12+O(1)$。有
$$
 b_\beta' L_\infty\ll p^2\log(2p)
 \quad\text{若}\quad d=\operatorname{ord}\beta\ge8\sqrt p\,2^{\omega(d)}.
 \tag{4}
$$
任意 $d>4$ 只要 $b_\beta'>0$，亦有 $L_\infty\ll p^2\log(2p)$。此处不假设有限极点存在。证明沿 [R1928 §§3–5](../results/R1928-one-torsion-projection-full-j-height.md)、[R1947 §3](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 及 [主系列两邻的短格证明](2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md)；说明变化的原曲线和首系如下。

用有向 $Y=X_{\rm ns}(p)$，三条 $2$ 核所运的 $P_i\in Y(HK)$；算术正规化子对合 $w$ 与所有远 Hecke 对应交换。先取整 $1+(-1)^e w$，再用满标记群的有限中心型投影乘 $|G|$，推拉到 $Y$；这在所取型保留唯一 $T$ 线。清分母后的型轨迹算子是有理整对应，其 Hodge 范数 $\ll p^{O(1)}$。该型每份精确系统的 $p$ Euler 因子为一，因此好 $T_m,m\le Cp^2$ 的系数由标准权二 Sturm 界分开全部系统，且 $k$、$K$ 不影响其积分 Hecke 格。固定型全部有理共轭中，挠系统所占比例是 $b_\beta'/s_\beta$，因为该性质对有理 Hecke/Galois 轨不变。按 R1947 的整格抽屉法：把 Hecke 整格基在遗留的系统上看作代数整数向量，任两不同向量在全部共轭的 sup 距离至少一；取盒中整系数使其投影相同，但在全谱中为不同向量，所得整对应 $V$ 只支撑在挠包、并在至少一整个有理包非零，$\log(2+\|V\|)\ll(s_\beta/b_\beta')\log(2p)$。$5,7$ 处 $Y$ 有好约化，$HK/\mathbb Q$ 的 Galois 群指数整除六（此处指每个元素阶整除六）。用两处 Eichler–Shimura 多项式 $D_6(T_\ell;\ell)-1-\ell^6$（$D_6(z+\ell/z;\ell)=z^6+(\ell/z)^6$）杀光所有挠；Deligne 界保证在幸存系统上同源。得到同量级的整 $V'$。

无穷处三条实际 $2$ 邻点中也有同一有向满标架的两点，其参数 $t_0,-t_0$ 满足 $t_0^{2p}=q_E$，$J=q_E^{-1}+O(1)$。R1928 §4 的 Cauchy/均值界给短 Abel 路径 Hodge 对偶范数 $O(|t_0|)$。$V'$ 把它送入 $H_1(Y,\mathbb Z)$ 的整周期格；$Y\to X(1)$ 的次数 $p(p-1)$，最短非零周期由 R1928 §5 至少是 $p^{-O(1)}$。因此 $|t_0|<\exp[-C(s_\beta/b_\beta')\log(2p)]$ 令该像为零，幸存包的每一嵌入、每一物理微分的同一路径积分都应为零。在半径 $1/2$ 的尖圆上，R1928 §6 直接对每一满群平移取整数代表，矩阵项大小 $p^{O(1)}$；斜线变换仍在虚部至少 $p^{-O(1)}$ 处计算规范化新式，用 $|a_n|\le 2n$ 即给多项式 Cauchy 常数。$e_Te_b$ 是至多 $p^{O(1)}$ 个这类平移之和，归一首槽的参考向量正是 $e_b$ 作用于首系一的原满水平微分，不需要除任何小的有限矩阵系数。

对任意固定物理 $a\ne0$，在本型的 $d$ 阶共轭上平均式 (1)。记 $\mu$ 为 Möbius 函数，$\varphi$ 为 Euler 函数。$\beta^u(z)$ 对 $(u,d)=1$ 的均值为 $\mu(e')/\varphi(e')$，其中 $e'$ 是 $z$ 在模 $\ker\beta$ 商内的阶。各 $z$ 的绝对均值之和为 $(p+1)2^{\omega(d)}/d$。除 $z=1$ 的主项 $p+1$ 外，第一节的每个核项均为 $\eta_C(z)$ 乘非零自变量的 Kloosterman 和，其复绝对值至多 $2\sqrt p$。故 (4) 的阶门内，至少一个幸存包共轭在同一物理 $a$ 有 $T_{\beta^u}(a)\ge p/2$。其首系与奇次尾比较，在上述小路径上严格主导，矛盾。这给 (4)。对任意 $d>4$，第八节表明 $C_\beta(a)$ 非零、整数范数至少一；每个其它共轭绝对值至多 $(p+1)^{2[F_\beta:\mathbb Q]}$，故在这个同一物理 $a$ 有某个 $u$ 使 $T_{\beta^u}(a)\ge\exp(-C p\log(2p))$。以 $|t_0|<\exp(-C'p\log(2p))$ 比较即可给不带 $b_\beta'$ 的断言。合并 (3)，只要任一所取包缺失原邻点，就有 $h(J)\ll p^2\log(2p)$。

(4) 对两奇偶均成立。各类 $d$ 小于其门槛时 $d\le p^{1/2+o(1)}$，故全部漏掉的型至多 $p^{1/2+o(1)}$ 个。总遗失系统数于是至多
$$
 p^{3/2+o(1)}+O\!\left(\frac{p^3\log(2p)}{L_\infty}\right).
$$
在整 $J$ 时，代入已证的 [变化 $K$ 的主 CM 周期高度界](2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) 得：若 $|\mathrm{disc}\,K|\le p^{2-\delta}$ 且 $\delta>0$ 固定，就有除 $o_\delta(p^2)$ 以外的全部深零系统承载原邻点。对 $D>p^2$ 不由此得近满。对实 $k$、$p\nmid D_k$ 及虚 $k$、$p\mid D_k$ 两种正号情形，所有承载者的指定单因子均有至少二阶中央零。

最后在虚 $k$、$p\mid D_k$ 的正号支，还同时有 $\operatorname{ord}_1L(G/F)\ge3$ 与 $\operatorname{ord}_1L(G/H)\ge6$。确实 $w(G)=-1$；二次 $\delta$ 扭在 $p$ 的局部根号比为 $-\delta_p(-1)$，在其它有限处之积为 $\prod_{v<\infty,v\ne p}\delta_v(-1)=-\delta_p(-1)$（$G$ 在 $p$ 外的二次标量扭若与 $\delta$ 同处歧，可用先对 $g$ 分别作单一全局二次扭 $\epsilon^e$、$\epsilon^e\delta$ 计算）。所以 $w(G\delta)=-1$。用 $L(G/F)=L(G)L(GW)$ 及 $L(G/H)=L(G)L(G\delta)L(GW)^2$ 即得。

特别地，若同一非整原曲线在此 $p$ 的真实正规化子深度至少二，或另有一枚比 $p$ 大的异常素数，则 R1838 的极点指数律使每个 $q\mid n$ 有 $v_q(n)\ge p^2$，且 $q\ge2p-1$。这直接超过 (3)；两种奇偶性的每一个高深零系统因而在同一原 $F$ 上有新秩。这不排除一条曲线只有孤立的一枚大异常素数。
