# 任意实二次域的闭测地线张成及每个原二邻形式的同一中央零点

设 $k$ 为任意实二次域，$\Gamma\subset\mathrm{SL}_2(\mathbf Z)$ 为同余子群。称 $\gamma\in\Gamma$ 为 $k$ 型双曲元，指其两个实特征值生成 $k$。其不变轴在模曲线上投成有向闭测地线。本文无条件证明这些闭轨张成 $H_1(X(\Gamma),\mathbf C)$。只使用固定 $k,\Gamma$ 后趋于无穷的一个辅助分裂素的幂，无需对 $k,\Gamma$ 有效一致。Ash–Yasaki 在 GRH 下的定理 12.7 给出同一复张成命题；下文没有声称他们的整群生成或积分指数结论。

对此前原二邻结论，取 $E/\mathbf Q$ 非 CM，异常 $p>37$，$J=j(E)>1728$ 非整，$H=\mathbf Q(E[2])$ 全实且群为 $S_3$，$k=H^{A_3}$，$\theta$ 为 $H/k$ 的一个忠实三次角，$W=\operatorname{Ind}_k^\mathbf Q\theta$。在同一个原分母素 $q$ 的同一个非零首项主系型中，令 $g$ 为 [R2111](../results/R2111-original-two-isogeny-packets-over-the-true-cubic-field.md) 所用的每个精确 $p^2$ 权二新形式，或[真二新稿](2026-12-07-the-two-new-neighbor-packet-and-the-integral-real-quadratic-torus-test.md)中每个精确 $2p^2$、二处为指定 Steinberg 的形式，确切要求原主系角为偶角、阶大于四且原首系数 $S(a)$ 在上述 $q$ 位为单位。则对每个这样的 $g$ 有
$$
L(g,W,1)=0.
$$
根数为正时零阶至少二。特别，精确 $p^2$ 的全部上述形式都满足这个双零，包括 $p\mid D_k$ 与 $L'(g,1)=0$。中央值中的 $W$ 固定为该原曲线的二挠表示。此式自身没有排除所有大 $p$。

## 一、在同一实二次域中实现一整条有理尖点进度

先取 $\Gamma=\Gamma(M)$，$M\ge1$。取实二次域 $k$ 的全正、范数一、无限阶单位 $\epsilon$。取奇素 $\ell\nmid M$ 分裂于 $k$，固定 $k\hookrightarrow\mathbf Q_\ell$。后面还可让 $\ell$ 避开一个固定正整数。选 $h\ge1$ 使 $\epsilon^h=1\bmod M^2\mathcal O_k$ 且在这一个 $\ell$ 进嵌入下 $\epsilon^h=1\bmod\ell$。令 $s=v_\ell(\epsilon^h-1)\ge1$。单位非挠，故 $s$ 有限。奇素处对数同构把 $\epsilon^h$ 生成的闭包识别为 $1+\ell^s\mathbf Z_\ell$。另一 $\ell$ 进嵌入上的值是其倒数。

固定 $B=M^2\ell^s$。对 $m>s$，置 $C=M\ell^m$，$Q=MC=M^2\ell^m$。对每个 $a\bmod Q$ 满足 $a=1\bmod B$，均可取任意大的正整数 $j$，使第一嵌入的 $\epsilon^{hj}=a\bmod\ell^m$。整数 $t=\operatorname{Tr}_{k/\mathbf Q}(\epsilon^{hj})$ 于是满足 $t=a+a^{-1}\bmod Q$。这是同时在 $M^2$ 和 $\ell^m$ 上的同余。取任意相应整数代表 $a$，写
$$
d=t-a,\qquad b=(ad-1)/C,\qquad
\gamma=\begin{pmatrix}a&b\\ C&d\end{pmatrix}.
$$
此时 $d=a^{-1}\bmod Q$，$M\mid b$，$\gamma\in\Gamma(M)$。其特征值为 $\epsilon^{\pm hj}$，均正且不等于一，且 $\gamma\infty=a/C$。对任一谐调尖微分，$\infty$ 到 $a/C$ 的周期等于此双曲元的闭轨周期。实际上原函数在 $\gamma$ 下的增量与基点无关，可把基点从尖点换到不变轴上。即便 $\gamma$ 是一个本原稳定子的幂，这个等式也只使本原周期乘一个非零整数。

## 二、非对称截断及倒数相位的 Weil 界

任一非零复谐调尖微分分解为 $f(z)\,dz+\overline{u(z)}\,d\bar z$。先设 $f\ne0$，选其一个非零傅里叶系数 $a_{n_0}$ 并使 $\ell\nmid n_0$。在宽 $M$ 的尖点，用合适的非零常数正规化其原函数为
$$
F(z)=\sum_{n\ge1}a_n e(nz/M)/n,\qquad e(v)=\exp(2\pi i v).
$$
对 $u$ 作同样正规化，保留两项原有的常数。两个系数列在固定群均满足 $|a_n|,|b_n|\ll_\varepsilon n^{1/2+\varepsilon}$。例如把 $f(Mz)$ 限制到 $\Gamma_1(M^2)$，再用固定层的新旧分解及 Deligne 界。确实 $\left(\begin{smallmatrix}A&MB\\C'/M&D\end{smallmatrix}\right)\in\Gamma(M)$ 对每个 $\left(\begin{smallmatrix}A&B\\C'&D\end{smallmatrix}\right)\in\Gamma_1(M^2)$ 成立。

置 $y=C^{-4/3}$，$z=a/C+iy$；严格有
$$
\gamma^{-1}z=-d/C+i/(C^2y).
$$
全纯部分的周期正比于 $F(z)-F(\gamma^{-1}z)$。以 $e(-n_0 a/Q)$ 加权平均上述 $a$。正端加性正交保留 $n=n_0\bmod Q/B$，且每项只有模长一的固定相位。当 $m$ 充分大，唯一有界的保留项是 $n=n_0$，其相位为一，贡献趋于 $a_{n_0}/n_0$。反全纯正端保留 $n=-n_0\bmod Q/B$，没有有界项。两端其余别名的绝对和均为
$$
\ll_{M,B,n_0,\varepsilon}
 \sum_{j\ge1}(jQ/B)^{-1/2+\varepsilon}
                  \exp(-c_{M}jQ/(B C^{4/3}))
 \ll_{M,B,n_0,\varepsilon} C^{-1/3+2\varepsilon}.
$$

倒数端因为 $d=a^{-1}\bmod Q$，对任意 $n$ 的已归一加性和严格为
$$
\frac1Q\sum_{j\bmod B}e(-j/B)
 \operatorname{Kl}(-n_0+jQ/B,\,\mp n;Q).
$$
这里每个 $a=1\bmod B$ 都与 $Q$ 互素；插入进度的加性正交后才在全部单位上求和。由于 $m>s$ 且 $\ell\nmid n_0$，第一个参数在 $\ell$ 为单位，所以两个参数及 $Q$ 的最大公因子至多 $M^2$，不依赖 $n,m$。经典任意模数 Kloosterman 和界给此平均 $\ll_{M,B,n_0}\tau(Q)Q^{-1/2}$。乘上长度 $MC^2y=MC^{2/3}$ 的指数权和，两个倒数端总共
$$
\ll_{M,B,n_0,\varepsilon} C^{-1/2+\varepsilon}
 \sum_{n\ge1} n^{-1/2+\varepsilon}\exp(-2\pi n/(MC^{2/3}))
\ll C^{-1/6+2\varepsilon}.
$$
故这个复调和类的加权周期平均趋于非零常数。如果仅 $u\ne0$，将加性权反向即可。于是没有非零谐调类消灭全部 $k$ 型闭轨。Hodge 对偶证明 $\Gamma(M)$ 的复张成；对任意包含 $\Gamma(M)$ 的同余子群，非零尖上同调拉回仍非零，所取闭轨亦向下投为该群的 $k$ 型闭轨，得一般情形。

可对照 [Ash–Yasaki，第 12 节，尤其定理 12.7](https://arxiv.org/abs/2006.01257) 与[经典 Kloosterman 和界的复合模版本，Carmichael–Kimmel，引理 2.5，取平凡特征](https://doi.org/10.1112/mtk.70074)。此处长端由加性正交逐频处理，短端才取 Kloosterman 上界。

## 三、同一个 $g$ 上得到全奇的有限环类角

现取 $\Gamma_0(N)$，$N=p^2$ 或 $2p^2$，$g$ 平凡中心特征。令 $J_0=\operatorname{diag}(-1,1)$，在上半平面作用为 $z\mapsto-\bar z$。取 $g$ 的非零 $J_0$ 反不变谐调尖微分 $\omega$。它存在，因为复共轭在 $g$ 的全纯与反全纯线之间互换，而 $g$ 的特征值为实数。由前两节，在某个 $\iota:k\hookrightarrow M_2(\mathbf Q)$ 的有向轴上 $\omega$ 周期非零。

令 $T=k^\times/\mathbf Q^\times$ 为投射环面。取正行列式实标架 $h_\infty$，把竖直有向轴送到这条轴。将 $\omega$ 评价在向上单位切向上，再平移标架，得 $\pi_g$ 的自守函数；两种无穷型向量均属于同一个 $\mathrm{GL}_2(\mathbb A)$ 表示。对其作无穷分量右平移 $J_0$ 会乘 $-1$。在有限标架为一时，这用同一个有理矩阵 $J_0$ 把负行列式分量带回正分量，其有限部分在 $K_0(N)$，其本身固定竖轴及向上切向。因 $\mathrm{GL}_2(\mathbf Q)^+\backslash\mathrm{GL}_2(\mathbb A_f)/K_0(N)$ 只有一项，右本征等式对所有有限标架成立。

在紧商 $T(\mathbf Q)\backslash T(\mathbb A)$ 上先积分于连通实轴并对有限开稳定子取商，得到有限阿贝尔群上的函数 $P$（连通轨的周期按共同 Haar 测度取）。它在单位类的值是上述非零闭轨周期的非零倍。无穷符号元 $s_\infty=h_\infty J_0 h_\infty^{-1}$，其有限部分为一，满足 $(t s_\infty)h_\infty=(t h_\infty)J_0$，故 $P(ts_\infty)=-P(t)$。若符号元在该有限商中为一，这会迫单位类周期为零，已被实际非零值排除。有限 Fourier 反演遂给一个有限阶 $\alpha:T(\mathbf Q)\backslash T(\mathbb A)\longrightarrow\mathbf C^\times$，$\alpha(s_\infty)=-1$，其真加权环面积分非零。作为 $k$ 的 Hecke 角，它在 $\mathbb A_\mathbf Q^\times$ 上平凡，两实处皆奇、$\alpha^\sigma=\alpha^{-1}$。Waldspurger 的自守环面积分公式的正向蕴含给
$$
L(g,\operatorname{Ind}_k^\mathbf Q\alpha,1)\ne0.
$$
这里只用非零积分推出非零中央值，不需要给该 $\alpha$ 的非歧/最小标架公式。参见 [Waldspurger 定理 2，第 221–222 页](https://www.numdam.org/article/CM_1985__54_2_173_0.pdf#page=50) 及 [Popa，第 6 节的实环面测地线约定](https://imar.ro/~apopa/spval.pdf#page=48)。$\alpha$ 的有限导子可与 $N,D_k$ 不互素。

## 四、同一原点与不受导子限制的 BSV 接口

$\theta$ 是原全偶三次环类角。对 $\theta,\alpha$ 分别写 $\theta=\theta_0/\theta_0^\sigma,\ \alpha=\alpha_0/\alpha_0^\sigma$。这是 [Darmon–Rotger 引理 6.9、定理 6.10 的证明](https://www.math.mcgill.ca/darmon/pub/Articles/Research/63.DR2/DR2.pdf#page=50) 的 Tate 提升部分：由角在 $\mathbb A_\mathbf Q^\times$ 上平凡，其循环扩张在 $\mathbf Q$ 上为广义二面体；例如一个惰且不歧的有理素的 Frobenius 平方对应主有理理想，给反射提升。把二面体投射表示提升为有限像线性表示，限制至 $k$ 的两特征之比为原角。无需引理最后为去掉 $N$ 上分歧所作的扭曲。也可取 $\theta_0=\theta^2$。

令 $a=\operatorname{Ind}(\theta_0\alpha_0)$、$b=\operatorname{Ind}((\theta_0^\sigma\alpha_0)^{-1})$。两者均混合符号诱导，给经典全纯权一尖形式，且行列式相逆。其诱导角色与其共轭之比分别为 $\theta\alpha$ 与 $\theta/\alpha$；全奇保证比非平凡，故两者不可约。每个的实乘域只有 $k$：旋转阶大于二时循环旋转子群唯一；为二而投射像 $V_4$ 时，复共轭是旋转子群中的非单位元，所以三个指数二子群中仅它对应实域。真张量恒等式为
$$
a\otimes b=W\oplus\operatorname{Ind}\alpha .
$$

原 $g_p$ 是两个互逆、导子为 $p$ 的主系角色，令 $\omega_p$ 是模 $p$ 的 Dirichlet 角，惯性限制等于其中一个。将三元组写成
$$
(g\otimes\omega_p,\ a\otimes\omega_p^{-1},\ b).
$$
这是同一个三张量；第一因子的导子在 $p$ 的指数变为一（所选主系角的阶大于二），在二处仍分别为零或一。其导子平方自由，三导子的最大公因子自动平方自由，包括 $\alpha$ 在 $p$ 具有任意导子的情形。三个中心特征之积为一。反证两个中央值均非零，则两个自对偶 $L$ 函数的全局号均正。除二处外，$g_v$ 为两个互逆酉角色之和；对任一 $U=W,\operatorname{Ind}\alpha$，$\epsilon(g_v\otimes U_v,1/2)=\det U_v(-1)=\chi_{k,v}(-1)$，这是自对偶局部 ε 因子公式。两个根号相乘为正。无穷处 $(2,1,1)$ 为非平衡，三重局部号正。故剩下的二处三重号也正，这包括二处 Steinberg 时辅助角在二处的全部允许值。

据[前稿关于同一原点的 BSV / 解析子群定理证法](2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md)，取辅助大素 $\ell_0$ 在实乘域 $k$ 惰、避开全部有限导子且 $a_{\ell_0}(g)\ne0$。因 $g$ 非 CM 可作此选；系数域中可选一普通素位，并避去残余可约及分歧的有限集合。有限阶扭不改原普通性，混合的两权一因子在 $\ell_0$ 均正则、无在 $\ell_0$ 分裂的实乘，三张量亦非例外。Bertolini–Seveso–Venerucci 的 Astérisque 434 版定理 B 及其四个稳定化、局部互偶、[前稿](2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md)的真 $A_g$ 对数论证于是排除原有 $W$-Mordell–Weil 分量。这里做解析子群及 Kummer 局地化的是未扭的 $A_g$，因整个张量已识别回原表示。与同一个 $g$ 在实际极点所得的一份非挠 $W$ 矛盾。第三节已证明辅助因子非零，故只能有 $L(g,W,1)=0$。对精确 $p^2$，各有限号之积为 $\prod_{v<\infty}\chi_{k,v}(-1)=1$，无穷处两个权二因素给正号，所以中央零阶为正偶数。


## 五、有向原点同时给出另一种奇偶型

保持同一个 $E,p,H,F,k$ 和有限极点 $q$。记原非裂 Cartan 正规化子的虚二次商为 $K$，二次号为 $\epsilon_K$。对每个 $\alpha$ 写 $(-1)^e=\alpha(-1)$，$e=0,1$。在两个层上对各自指定的任何 $g$，若同一原首系数 $S_\alpha(a)$ 在该 $q$ 位非零，则
$$
 W\epsilon_K^e\ \subset\ A_g(HK)\otimes_{\mathbf Z}\overline{\mathbf Q},
 \qquad L(g\otimes W\epsilon_K^e,1)=0 .
$$
点空间的包含取 $g$ 的指定 Hecke 嵌入。对 $p^2$ 层，令 $G=g\otimes\epsilon_K^e$，还得到
$$
 \operatorname{rank} A_G(F)>\operatorname{rank} A_G(\mathbf Q),\qquad
 \operatorname{ord}_{s=1}L(G\otimes W,s)\ge2,\quad
 \operatorname{ord}_{s=1}L(G/F,s)\ge3,\quad
 \operatorname{ord}_{s=1}L(G/H,s)\ge6 .
$$
每个奇偶型各有 $\gg p^{1/3}$ 个合条件的非序对，使用的是 R2074 已证的单个奇偶型支撑估计。

**下降。** 在 $X_{\rm ns}(p)$ 上给 $E$ 的原 $p$ 标记定向；这个点定义在 $K$。对三条 $2$ 核沿真同源运输同一个定向，$2p^2$ 层同时标记靶上的对偶核。三点定义在 $HK$。因 $H$ 全实而 $K$ 虚，$\operatorname{Gal}(HK/\mathbf Q)=S_3\times C_2$。第一因子在三点上按原两挠核置换，另一因子在每点上同时作用切换定向的 $w_p$。在 $V_\alpha$ 的真非裂 Cartan 固定线上，$w_p$ 的作用为 $\alpha(-1)$：共轭映射保持二元范数型且行列式为 $-1$。这条线到实际 $A_g$ 的取值可经完整算术 $p$ 标记曲线在全部 Weil 分量上的有理映射构造：每双横截的 $p$ 直线给以两同源组成的真 $p^2$ 循环同源，再取归一化特征形式商及 Cartan 平均。加标 $2$ 对偶核时此映射同时运输与 $p$ 互素的 $2$ 标记。完整标记上的右平移、平均与 $w_p$ 的关系见[有向原点的算术映射](2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md)。

在同一个 $q$ 标架，两条横截 $2$ 核给靶参数 $t,-t$，$\mu_2$ 始终是两靶的对偶核。两处有限首频用相同的 $C_{\rm ns}$ 固定向量、相同的 $d_0,a,\zeta_p$；两差的积分首项是 $2S_\alpha(a)t$ 乘 $q$ 单位。正规化 $2$ 处向量在这两个宽一的尖均取同一首系数。原 $v_q(t)\ge1/2$ 和 $q\ge2p-1$ 给每个 $n\ge2$ 的积分项严格较深。故三点增广空间至指定 $g$ 的像非零；$S_3$ 的标准增广模不可约，连同上述 $C_2$ 作用得到 $W\epsilon_K^e$。具体地可以先对三点的差取像，无需选 Galois 不变的单个基点。二次下降把这个分量识别为 $A_g^{\,\epsilon_K^e}(H)$ 中的 $W$。对 $e=1$，$A_g^{\,\epsilon_K}$ 的好素 Tate 迹给 $G$ 的真二次扭，Hecke 域不变，两簇在 $\mathbf Q$ 上同源。$W$ 在 $F$ 的稳定子下有一维不变子空间，在 $S_3$ 下没有不变向量，得所述秩增长。

**同一中央因子。** 原角现在是 $\theta_e=\theta\,(\epsilon_K^e\circ N_{k/\mathbf Q})$；它在有理 idèle 上平凡，诱导为 $W\epsilon_K^e$。当 $e=1$，它在两个实处均为奇。第三节改选 $J_0$ 正不变的非零谐调类，闭轨张成与同一实标架的 Fourier 反演给一个全偶的有限环类角 $\alpha'$，满足 $L(g,\operatorname{Ind}\alpha',1)\ne0$。即使 $\alpha'$ 平凡或二次也适用：张量分解逐项成立，两张权一诱导旋转之比 $\theta_e\alpha'$ 与 $\theta_e/\alpha'$ 在无穷处全奇，故两张均不可约。第四节中把 $\theta,\alpha$ 换为 $\theta_e,\alpha'$，两张权一因子仍有混合符号、相逆行列式和唯一实乘域 $k$； $p$ 的导子一次扭曲仍作用在原 $g$。两诱导的行列式继续同为 $\delta=\chi_k$，在无穷处给各两份实标量（$+1$ 或 $-1$），与 $g_\infty$ 的参数相乘均有正局部号。所以原 BSV 反证给 $L(g\otimes W\epsilon_K^e,1)=0$。

在 $p^2$ 层，有限处的互逆局部对依然给 $w_v(g\otimes W\epsilon_K^e)=\delta_v(-1)$，故该零阶为正偶数。$w(g)=-\alpha(-1)$；对任意二次号 $\xi$，在该层各有限处扭后的互逆对把局部号乘 $\xi_v(-1)$，无穷权二离散系的号不变。因此 $w(G)=w(G\delta)=-1$，包括 $p\mid D_k$。就 $F,H$ 使用 Artin 分解 $1+W$ 和 $1+\delta+2W$ 得三项零阶结论。

所用非例外性可直接对照 [BSV《Reciprocity laws for balanced diagonal classes》§1.2 式 (3)、(5) 及 §9.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf)。两种例外都要求辅助素 $\ell_0$ 在权二形式的导子中恰出现一次。这里 $\ell_0$ 在三形式处均好；权二的两个 Frobenius 根复绝对值为 $\sqrt{\ell_0}$，权一的根为单位根，所以 §9.1 中 $\beta_f\alpha_g\alpha_h\ne\ell_0$ 对四个普通稳定化均成立。定理 B 在此取未改善的同一对角类，推论 8.2 给平衡局地条件，坏素的局部三重符号已在第四节支付。
