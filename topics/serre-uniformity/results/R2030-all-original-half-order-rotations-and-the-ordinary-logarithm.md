# R2030：所有原曲线的精确半阶旋转与普通形式对数

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。这里的新增结论是同一原邻点轨中的精确旋转成分及其秩、中央零；没有由这些必要条件推出全体异常素数有界。正文同时处理任意原商域、任意有理分母以及两个堆栈剩余纤维。


令 $E/\mathbf Q$ 非 CM，$p>37$ 为真实非满素数，$J=j(E)$，$K$ 为原非裂正规化子二次域，$H=\mathbf Q(\mathbf P E[p])$，$C=\operatorname{Gal}(H/K)$，$N=p+1$。Furio–Lombardo 的定理给出全球 $|C|=N$。原 $p$ 位潜好超奇，$v_p(J)\ge0$。全篇允许任意有理 $J$、原有理分母和原 $K$。令 $e=\pm1$ 为 $p\bmod3$，并用同一个有理伴随
$$
 A_{J,p}:Y^2=X^3-1728\,J^{2e}/(J-1728)^3.
$$
称 $d$ 出现，指单个真 $p$ 线邻点的全 $C$ 轨在 $A_{J,p}(H)\otimes\mathbf Q$ 生成的子表示有 $\mathbf Q(\zeta_d)$ 成分。因此所有精确阶 $d$ 的复旋转角色同时出现，且每个真正 $L(A_{J,p}/K,\chi,1)=0$，由 [R2020 的字段与秩桥](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md)。若 $H_d=H^{C^d}$，则扣除 $d$ 的所有真因子的域所给有理张成后，在 $H_d$ 上有至少 $\varphi(d)$ 维新秩。任取复共轭反射 $c$，在所选实嵌入的固定域 $H_d^{\langle c\rangle}$ 有至少 $\varphi(d)/2$ 维新秩（$d>2$，$c$ 两两交换互逆非实特征线）。

1. 若 $p\not\equiv11\bmod12$，**精确 $N/2$ 出现**。
2. 若 $\bar J=0$ 或 $1728$，**精确 $N/2$ 出现**，包括所有 $p\equiv11\bmod12$。在 $\bar J=0$ 时精确 $N/3$ 也出现（此时 $3\mid N$）。
3. 在余下的 $p\equiv11\bmod12$、$\bar J\notin\{0,1728\}$，若 $N/2$ 缺失，则 $N/3,N/4,N/6,N/(N,8)$ 全部出现，集合内同阶只计一次。另对任意原非堆栈 $J$，$N/(N,3),N/(N,9),N/(N,27)$ 中至少一阶出现，最后这条允许删去 [R2027](../notes/2026-12-07-three-original-neighbor-coefficients-and-the-fixed-lame-equation.md) 的固定整数结式及内容所含有限素数。前三项定理的低阶部分只用 $p>37$。

## 1. 真局部坐标与低估值

在足够大的严格未歧 Witt 环 $W$ 上取一个完整素于 $p$ 的细标架。有效六标记曲线 $A_0:s^2=t^3-1728$ 的两个椭圆稳子均已消掉，细标架至此在内部 étale。对每个原 $p$ 线 $L$，R2020 构造的 $Q_L$ 在同一 $A_{J,p}$ 上；选 $t^3=J,s^2=J-1728$ 后，解扭得真实的 $P_L=(t^eU_L,sW_L)$，$U_L,W_L$ 是原线域中的有理标记函数。记 $X,Y$ 为输运的真源、靶形式坐标，细 $p$ 对应在唯一超奇核处的 Katz–Mazur 方程是
$$
 (X-Y^p)(X^p-Y)+p\,u(X,Y)=0,\qquad u(0,0)=u_0\in W^\times .\tag{1}
$$
可取两点 Legendre 坐标减 Witt 提升，模 $p$ 的两支沿互相 Frobenius。在 $\bar J=0$ 或 $1728$，也可在源取 $t$ 或 $s$ 为中心零点的参数，靶取相应输运及 Frobenius 的参数；改变到另一套兼容参数是两端的单位线性项加高阶。固定一个剩余细标，升起六标记与之等同于升起此细标。这里 $X$ 以该堆栈标记的 $t=0$ 或 $s=0$ 的经典提升为中心；对一般剩余点任选未歧提升即可。

若 $v_p(X)=a<1$，在两个堆栈盘中只需考虑 $a=1/3,2/3,1/2$。因 $pa>1$，方程中常数项赋值 $1$、一次项赋值 $a$、第 $p+1$ 项赋值 $0$，余项在相应两斜边之上（$p$ 次项的另一贡献为 $-X^p$）。Newton 多边形有 $p$ 个根赋值 $a/p$（另一个根赋值 $1-a$）。原射影 $p$ 域及固定完整六标记域在 $p$ 的分歧指数均素于 $p$（分别整除 $2N$ 与 $|\mathrm{GL}_2(\mathbf Z/6)|$）；这些根不可能。本证只需完整六级，若加额外细标亦可取同一六级。于是每个原点在此处都可写 $X=p x$，$x$ 整；$\bar J=0$ 时 $v_pJ\ge3$，$\bar J=1728$ 时 $v_p(J-1728)\ge2$。这两型分别有 $p\equiv2\bmod3$ 或 $p\equiv3\bmod4$，故六层源特化所需的三次或二次驯扩张都在 $W[\pi]$，其中 $\pi^N=-pu_0$。

## 2. 节点的根单位是整个原 Cartan 的射影坐标

在任何 $X=p x$ 特化，(1) 给全体真邻点 $\alpha_L=\overline{Y_L/\pi}\in\mu_N$，各一次。以下证明这一标号对全球 $C$ 的等变意义，包括当地惯性 $I\subsetneq C$。

在(1)正则局部环记 $\xi=X-Y^p,\ \upsilon=X^p-Y$；$\xi\upsilon=-p u$，它们是两支的素参数。取局部基下的正向同源 $\phi:E_X\to E_Y$ 的微分因子 $c_\phi$。在 $\upsilon=0$ 的普通泛点其约化是 Frobenius，在 $\xi=0$ 的普通泛点其约化是 Verschiebung。与对偶的微分因子相乘为 $p$。因此
$$c_\phi=u_1(X,Y)\,\upsilon,\qquad u_1\text{ 为单位}.\tag{2}$$
确切地，$c_\phi$ 被 $\upsilon$ 整除、另一因子被 $\xi$ 整除，将两式代入乘积即见两商都是单位。于是 $\overline{c_{\phi_L}/\pi}=-\bar u_1(0,0)\alpha_L$。

选在共同细模点的普适好模型上定义的源靶形式群坐标 $z,z'$，取微分在原点的标架与之相容。每个特殊化同源的约化都是同一余点的、核 $\alpha_p$ 的纯不可分度 $p$ 同源。Weierstrass 预备给
$$ z'(\phi_L)=v_L(z)\prod_{P\in L}(z-z(P)),\qquad v_L(0)\text{ 为单位}.$$
所有 $\bar v_L(0)$ 都是这个共同特殊同源的 $z^p$ 系数。一个给定核内的 $z([a]P)$ 首项为 $a z(P)$，$a\in\mathbf F_p^\times$。对上式取线性项并用(2)，便得**每个非零 $P\in E[p]$** 都有同一赋值 $v_p(z(P))=1/(p^2-1)$。这也直接证明所需的单一 Newton 斜率：全体真 $p^2-1$ 个根已计完。求根时可扩大标架的好化域，且对原二扭，所有项目线及其作用相同。取 $\varpi^{p-1}=\pi$，则
$$ \alpha_{\langle P\rangle}=u\,\overline{z(P)/\varpi}^{\,p-1}\quad(u\ne0\text{ 与 }P\text{ 无关}).\tag{3}$$
形式加律给 $w:P\mapsto\overline{z(P)/\varpi}$ 是 $\mathbf F_p$ 线性且单射（差若更深就不可能是非零 $p$ 挠）。以一个 $P_0\ne0$ 归一，由 $\alpha_L^N=1$ 得每个非零 $w(P)/w(P_0)$ 的 $(p^2-1)$ 次幂为一。因此该映射给出真线性同构 $E[p]\simeq\mathbf F_{p^2}$。在这个具体坐标下，$\alpha_L$ 是常数乘 $w(P)^{p-1}$。

固定六标记的当地惯性在 $\alpha$ 上以 $\sigma\pi/\pi$ 相乘，含阶至少 $N/3>2$ 的子群：非堆栈及源参数未歧时为 $N$；$t$ 或 $s$ 分歧时分别至少 $N/3,N/2$。这可在大未歧基变后由(1)的唯一 Hensel 根逐个算出。阶大于二的非裂射影乘法元在 $\mathrm{PGL}_2(\mathbf F_p)$ 的中央化子恰为乘法 Cartan（交换两本征线会反演之）。全球的原 $C$ 与上述惯性子群交换，故全部 $C$ 在(3)上作普通乘法，标号的一次重排对每个精确阶一致。这一步用到了真二维 $\mathbf F_p$ 线性结构，仅有三个惯性轨的抽象置换不能得出该结论。若须看实际惯性大小，$\bar J=0$ 直接取 $Y=t_L$，则 $\alpha(\sigma L)=\overline{\sigma\pi/\pi}\,\overline{(t/\sigma t)^e}\,\alpha(L)$，阶为 $N/(N,1+(N/3)v_pJ)$。$\bar J=1728$ 取 $Y=s_L$，相应因子为 $(s/\sigma s)$；$4\mid N$ 时，分歧情形 $1+N/2$ 仍与 $N$ 互素。
## 3. 普通靶的第 $p$ 个对数系数

保持同一源闭盘 $X=px(z)$；可取 $z=X/p$，也可取 $t/p$ 或 $s/p$，此时 $\bar x(z)=a+bz,\ b\ne0$。在 $W[\pi]\langle z\rangle$ 中有 $Y_\alpha=\pi\alpha(1+h_\alpha)$、$h_\alpha\in\pi W[\pi]\langle z\rangle$。这些是(1)逐个 Hensel 正则提升。靶 $Y=0$ 的固定提升作平移，取 $A_0$ 的真形式积分 $\mathcal L(Y)=\sum_{i\ge1}w_{i-1}Y^i/i$，$w_i$ 整且 $w_0$ 单位。对 $1\le k<p-1$，定义
$$ F_k(z)=(N\pi^k)^{-1}\sum_{\alpha\in\mu_N}\alpha^{-k}\mathcal L(Y_\alpha).\tag{4}$$
精确阶 $N/(N,k)$ 若缺失，由(3)这整个圆分整权和在 $A_{J,p}(H)$ 中为挠（按圆分整数的一组整基读各系数）；解扭、减共同靶点，再作真对数，给出(4)在该特化为零。此处的(3)使结论对同一个原 $C$，包括两个堆栈纤维的各原标记。

对普通或超奇靶，$\mathcal L$ 的系数都有 $-v_p(i)$ 的下界。若 $i>p$，那么 $i-Nv_p(i)\ge p-1$：先看 $p\nmid i$ 与 $p\parallel i$，后者最小 $i=2p$；若 $p^2\mid i$ 则用 $p^a-aN\ge p^2-2N$。各项深度趋于无穷。在 **$i=p$** 处，$v_\pi((1+h_\alpha)^p-1)\ge p$；因此
$$ (w_{p-1}/p) Y_\alpha^p
   =(w_{p-1}/p)\pi^p\alpha^p+O(\pi^{p-1}) $$
在整个 Tate 代数上成立。第一项的频率是 $p\equiv-1\bmod N$，与 $1\le k<p-1$ 不同，字符和严格为零。其余项在除 $\pi^k$ 后仍模 $\pi$ 消失。因而在 $A_0$ 普通时也可用同一个固定短窗；无需声称普通对数的第 $p$ 项本身整。

低于 $p$ 的有限项中，(1) 至这些低阶给 $Y=\pi\alpha((u(0,Y)-xY)/u_0)^{1/N}$；误差可从 $\pi^N$ 的高阶归一中删去。按 $\pi\alpha$ 作 Lagrange 反演，低于 $k$ 的幂字符不符，故 $F_k$ 属整 Tate 代数，且
$$
 \bar F_k(z)=\frac1k[Y^{k-1}]\bar{\mathcal L}'(Y)
 \left(\frac{\bar u(0,Y)-\bar x(z)Y}{\bar u_0}\right)^k .\tag{5}
$$
这里 $k/N\equiv k\bmod p$，所用各级数分母都素于 $p$。$\bar F_k$ 关于 $z$ 的次数恰为 $k-1$：最高项为 $\bar w_0(-b/\bar u_0)^{k-1}z^{k-1}$。Weierstrass 预备给整个闭盘至多 $k-1$ 个几何零点，含重数。

## 4. 精确阶与同一点的系数

在 $\bar J=1728$，$s,-s$ 两个真六标记在同一剩余点（固定 $t\bmod p$），在同一 $z=s/p$ 盘是两个不同的点；在 $\bar J=0$，有三个 $t,\zeta_3t,\zeta_3^2t$，固定 $\bar s$，在同一 $z=t/p$ 盘给三个不同点。三者/两者是解扭同一真邻点时改变同一立方根或平方根，只对靶 $A_0$ 复合固定的 CM 自同构；细层的各提升由 étale 性在同一个剩余细标唯一给出。故若精确 $N/(N,k)$ 缺失，则同一 (4) 必在两点或三点全部取零。$k=2$ 在两情形均矛盾；$k=3$ 在 $\bar J=0$ 也矛盾。$\bar J=0$ 时自同构三次与 $\bar J=1728$ 时二次的限制在真轨上均已由(3)支付，不将 $\alpha$ 的纯局部置换当作整个全球旋转。

其余情形使用 [R2027 §3–4 的 KS 与拉梅等式](../notes/2026-12-07-three-original-neighbor-coefficients-and-the-fixed-lame-equation.md)。这里只需 $k\le8$（若取追加的三阶择一结论才用 $k\le27$）。该等式是原**源曲线**超奇、穿孔普通处 canonical Frobenius 的微分与真正六层 $dt/s$ 的比较；对 $A_0$ 在 $p$ 的约化型没有假设，它在(5)的使用已由上节另付。以 $L=\lambda(1-\lambda),\ h^3=L,\ dZ=d\lambda/h^2$，记
$$ X_0=(1-L)/(9h^2),\quad Y_0=\tfrac12 D_ZX_0,\quad Y_0^2=X_0^3-1/108.$$
则 $X_0=0$ 恰在 $\bar J=0$，$Y_0=0$ 恰在 $\bar J=1728$。令 $T=1/(\bar u(0,Y)/Y-\bar x(z))$，经非零常数归一后取 $f=(dT/dZ)^{-1/2}, f(0)=1,\ g=D_Z f$。R2027 的 $\{T,Z\}=X_0/2$ 在所需截断深度成立，所以 $D_Zg=-X_0 f/4,\ D_Z Y_0=3X_0^2$。若 (5) 为零，那么同一基点的
$$P_k=(f^2D_Z)^{k-1} f^2=0 .$$
$P_2=2f^3g$。若 $N/2$ 缺失，必 $g(0)=0$。在 $g=0$ 上直接用同一四个微分规则逐项迭代得
$$
 P_3=-X_0 f^6/2,\quad P_4=-Y_0 f^8,\quad
 P_6=-X_0Y_0 f^{12},\quad P_8=48X_0^2Y_0 f^{16}. \tag{6}
$$
在非堆栈点四者全非零。若 $p\equiv1\bmod4$，则 $(N,4)=2$，与 $P_4\ne0$ 矛盾。若 $p\equiv1\bmod3$，则 $(N,6)=2$，与 $P_6\ne0$ 矛盾。这两种覆盖 $p\not\equiv11\bmod12$。$p\equiv11\bmod12$ 时 (6) 的四个非零值分别给开头第三项。R2027 的 $P_3,P_9,P_{27}$ 无共同非堆栈零点的证明只使用同一个局部 $\bar x$，依(3)–(5)该结论也适用于所有原 $K,J$。最后，正秩给精确阶的所有真中央零所需的 $K=M=\mathbf Q(\sqrt{-3})$ 和 $K\ne M$ 两个全局消费者均已在 R2020 §5 逐一支付；在函数方程本来是负号的情形，秩与新域点仍按上文计数。

一手来源另见 [Furio–Lombardo，关于原全球像的定理](https://arxiv.org/abs/2305.17780)，[Katz–Mazur，6.6.1、13.4.6](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf)，[Nekovář，Theorem A′ 及 §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf)。

## 5. 每个非堆栈有理闭盘中的唯一可能缺失点

固定 $\bar J\in\mathbf F_p\setminus\{0,1728\}$ 和一个剩余细标记。其提升盘到 $J$ 盘为 étale 同构；所有原有理 $J$ 在同一相容未歧提升中均能放进同一个盘，原商域 $K$ 可以随 $J$ 改变。若某点缺失精确阶 $N/2$，§2 的真全局标定及 §3 使同一个 $F_2$ 在该点为零。式 (5) 的剩余次数恰为一且首项是单位，Weierstrass 预备给整个闭盘恰至多一个几何零点。因此每个这样的有理剩余盘，至多有一个原有理 $J$ 能缺失半阶；这里按 $J$ 值计数，不按二次扭曲线数计数。这个结论不把随 $J$ 改变的商域预先固定。
