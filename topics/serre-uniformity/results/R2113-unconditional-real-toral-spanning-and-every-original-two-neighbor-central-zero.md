# R2113：固定实二次域的无条件环面张成与每个原二邻系统的中央零

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 本页给出一个不使用 GRH 的固定域复同调张成定理，并在同一个原点、同一个原二挠三次域和同一个指定新形式上消费它。证明不要求原 Cartan 域、二挠判别式或辅助环类导子有界。

## 结论和量词

对任意实二次域 \(k\) 及任意同余子群 \(\Gamma\subset\mathrm{SL}_2(\mathbf Z)\)，特征值生成 \(k\) 的双曲元所给闭测地线张成
\[
 H_1(X(\Gamma),\mathbf C).
\]
这里是紧化模曲线的复同调；没有额外声称整同调的生成、指数或域/水平上一致的周期下界。固定 \(k,\Gamma\) 后，在一个分裂辅助素的幂上取极限，直接给出一个非零傅里叶系数。长端和倒数短端的误差分别为 \(O(C^{-1/3+2\varepsilon})\)、\(O(C^{-1/6+2\varepsilon})\)。

实际消费者如下。设原非 CM \(E/\mathbf Q\) 在 \(p>37\) 异常，\(J=j(E)>1728\) 非整，\(H=\mathbf Q(E[2])\) 的群为 \(S_3\)，\(F=H^{C_2}\)、\(k=H^{A_3}\)，\(W=\operatorname{Ind}_k^{\mathbf Q}\theta\) 是同一原二挠的标准表示。令 \(K\) 为该原 \(p\) 的虚二次 Cartan 商、\(\epsilon_K\) 为其号。固定原极点 \(q\)、同一非平方 \(d_0\)、频率 \(a\) 及剩余嵌入。对每个阶大于四的真实主系角 \(\beta\)，要求
\[
 S_\beta(a)=\sum_{x\in\mathbf F_p}\beta^{-1}(x^2-d_0)\zeta_p^{ax}
\]
在这同一 \(q\) 位为单位。写 \(\beta(-1)=(-1)^e\)。每个精确层 \(p^2\)、平凡中心特征、该指定 \(p\) 型的新形式 \(g\) 都满足
\[
 L(g\otimes W\epsilon_K^e,1)=0,\qquad
 \operatorname{ord}_{s=1}L(g\otimes W\epsilon_K^e,s)\ge2.
\]
令 \(G=g\otimes\epsilon_K^e\)，还有
\[
 \operatorname{rank}A_G(F)>\operatorname{rank}A_G(\mathbf Q),\quad
 \operatorname{ord}_{s=1}L(G/F,s)\ge3,\quad
 \operatorname{ord}_{s=1}L(G/H,s)\ge6.
\]
不要求 \(p\nmid D_k\)，不要求 \(L'(g,1)\ne0\)。同一原首项非零的精确 \(2p^2\) 层、二处为未扭 Steinberg 的指定 \(g\)，也满足上述单个中央值为零；其自身根数为正时零阶至少二。每一奇偶型的 \(\gg p^{1/3}\) 活动角支撑是 R2074 的既有计数，不重记为新增计数。

R2111 已由原点给出了非挠标准分量及一批在 \(L'(g,1)\ne0\) 下的双零。本页的新结论覆盖**每一个满足同一物理首项条件的 \(g\)**；固定实二次域无条件张成提供的辅助非零因子与该 \(g\) 完全相同，辅助角色允许任意有限导子。一般 \(J\)、非活动型、全体活动 \(g\) 的指定原 \(W\) 反向非零问题仍未解决；中央零本身不排除原异常素。

不可变完整主源 [无条件实环面张成](../notes/2026-12-07-unconditional-real-quadratic-toral-spanning-and-the-central-zero-of-every-original-two-neighbor-form.md)，commit `3d8540dd4c603adeb700edeb3e38740adbfb6dfc`，blob `abf8c28a35170dfc292e97c3e9e24b5c0fd7e0d0`。root 已全文独核，特别重新算进度矩阵、两个不同截断长度、全部复谐调类、实符号元、Tate 提升、导子一次扭曲、四条局地线与实际点的对数。kummer 另核张成核心。下面保留完整证明，并在第六、七节展开主源所引用的原点/三重积接口。


设 $k$ 为任意实二次域，$\Gamma\subset\mathrm{SL}_2(\mathbf Z)$ 为同余子群。称 $\gamma\in\Gamma$ 为 $k$ 型双曲元，指其两个实特征值生成 $k$。其不变轴在模曲线上投成有向闭测地线。本文无条件证明这些闭轨张成 $H_1(X(\Gamma),\mathbf C)$。只使用固定 $k,\Gamma$ 后趋于无穷的一个辅助分裂素的幂，无需对 $k,\Gamma$ 有效一致。Ash–Yasaki 在 GRH 下的定理 12.7 给出同一复张成命题；下文没有声称他们的整群生成或积分指数结论。

对此前原二邻结论，取 $E/\mathbf Q$ 非 CM，异常 $p>37$，$J=j(E)>1728$ 非整，$H=\mathbf Q(E[2])$ 全实且群为 $S_3$，$k=H^{A_3}$，$\theta$ 为 $H/k$ 的一个忠实三次角，$W=\operatorname{Ind}_k^\mathbf Q\theta$。在同一个原分母素 $q$ 的同一个非零首项主系型中，令 $g$ 为 [R2111](../results/R2111-original-two-isogeny-packets-over-the-true-cubic-field.md) 所用的每个精确 $p^2$ 权二新形式，或[真二新稿](../notes/2026-12-07-the-two-new-neighbor-packet-and-the-integral-real-quadratic-torus-test.md)中每个精确 $2p^2$、二处为指定 Steinberg 的形式，确切要求原主系角为偶角、阶大于四且原首系数 $S(a)$ 在上述 $q$ 位为单位。则对每个这样的 $g$ 有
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

据[前稿关于同一原点的 BSV / 解析子群定理证法](../notes/2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md)，取辅助大素 $\ell_0$ 在实乘域 $k$ 惰、避开全部有限导子且 $a_{\ell_0}(g)\ne0$。因 $g$ 非 CM 可作此选；系数域中可选一普通素位，并避去残余可约及分歧的有限集合。有限阶扭不改原普通性，混合的两权一因子在 $\ell_0$ 均正则、无在 $\ell_0$ 分裂的实乘，三张量亦非例外。Bertolini–Seveso–Venerucci 的 Astérisque 434 版定理 B 及其四个稳定化、局部互偶、[前稿](../notes/2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md)的真 $A_g$ 对数论证于是排除原有 $W$-Mordell–Weil 分量。这里做解析子群及 Kummer 局地化的是未扭的 $A_g$，因整个张量已识别回原表示。与同一个 $g$ 在实际极点所得的一份非挠 $W$ 矛盾。第三节已证明辅助因子非零，故只能有 $L(g,W,1)=0$。对精确 $p^2$，各有限号之积为 $\prod_{v<\infty}\chi_{k,v}(-1)=1$，无穷处两个权二因素给正号，所以中央零阶为正偶数。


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

**下降。** 在 $X_{\rm ns}(p)$ 上给 $E$ 的原 $p$ 标记定向；这个点定义在 $K$。对三条 $2$ 核沿真同源运输同一个定向，$2p^2$ 层同时标记靶上的对偶核。三点定义在 $HK$。因 $H$ 全实而 $K$ 虚，$\operatorname{Gal}(HK/\mathbf Q)=S_3\times C_2$。第一因子在三点上按原两挠核置换，另一因子在每点上同时作用切换定向的 $w_p$。在 $V_\alpha$ 的真非裂 Cartan 固定线上，$w_p$ 的作用为 $\alpha(-1)$：共轭映射保持二元范数型且行列式为 $-1$。这条线到实际 $A_g$ 的取值可经完整算术 $p$ 标记曲线在全部 Weil 分量上的有理映射构造：每双横截的 $p$ 直线给以两同源组成的真 $p^2$ 循环同源，再取归一化特征形式商及 Cartan 平均。加标 $2$ 对偶核时此映射同时运输与 $p$ 互素的 $2$ 标记。完整标记上的右平移、平均与 $w_p$ 的关系见[有向原点的算术映射](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md)。

在同一个 $q$ 标架，两条横截 $2$ 核给靶参数 $t,-t$，$\mu_2$ 始终是两靶的对偶核。两处有限首频用相同的 $C_{\rm ns}$ 固定向量、相同的 $d_0,a,\zeta_p$；两差的积分首项是 $2S_\alpha(a)t$ 乘 $q$ 单位。正规化 $2$ 处向量在这两个宽一的尖均取同一首系数。原 $v_q(t)\ge1/2$ 和 $q\ge2p-1$ 给每个 $n\ge2$ 的积分项严格较深。故三点增广空间至指定 $g$ 的像非零；$S_3$ 的标准增广模不可约，连同上述 $C_2$ 作用得到 $W\epsilon_K^e$。具体地可以先对三点的差取像，无需选 Galois 不变的单个基点。二次下降把这个分量识别为 $A_g^{\,\epsilon_K^e}(H)$ 中的 $W$。对 $e=1$，$A_g^{\,\epsilon_K}$ 的好素 Tate 迹给 $G$ 的真二次扭，Hecke 域不变，两簇在 $\mathbf Q$ 上同源。$W$ 在 $F$ 的稳定子下有一维不变子空间，在 $S_3$ 下没有不变向量，得所述秩增长。

**同一中央因子。** 原角现在是 $\theta_e=\theta\,(\epsilon_K^e\circ N_{k/\mathbf Q})$；它在有理 idèle 上平凡，诱导为 $W\epsilon_K^e$。当 $e=1$，它在两个实处均为奇。第三节改选 $J_0$ 正不变的非零谐调类，闭轨张成与同一实标架的 Fourier 反演给一个全偶的有限环类角 $\alpha'$，满足 $L(g,\operatorname{Ind}\alpha',1)\ne0$。即使 $\alpha'$ 平凡或二次也适用：张量分解逐项成立，两张权一诱导旋转之比 $\theta_e\alpha'$ 与 $\theta_e/\alpha'$ 在无穷处全奇，故两张均不可约。第四节中把 $\theta,\alpha$ 换为 $\theta_e,\alpha'$，两张权一因子仍有混合符号、相逆行列式和唯一实乘域 $k$； $p$ 的导子一次扭曲仍作用在原 $g$。两诱导的行列式继续同为 $\delta=\chi_k$，在无穷处给各两份实标量（$+1$ 或 $-1$），与 $g_\infty$ 的参数相乘均有正局部号。所以原 BSV 反证给 $L(g\otimes W\epsilon_K^e,1)=0$。

在 $p^2$ 层，有限处的互逆局部对依然给 $w_v(g\otimes W\epsilon_K^e)=\delta_v(-1)$，故该零阶为正偶数。$w(g)=-\alpha(-1)$；对任意二次号 $\xi$，在该层各有限处扭后的互逆对把局部号乘 $\xi_v(-1)$，无穷权二离散系的号不变。因此 $w(G)=w(G\delta)=-1$，包括 $p\mid D_k$。就 $F,H$ 使用 Artin 分解 $1+W$ 和 $1+\delta+2W$ 得三项零阶结论。

所用非例外性可直接对照 [BSV《Reciprocity laws for balanced diagonal classes》§1.2 式 (3)、(5) 及 §9.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf)。两种例外都要求辅助素 $\ell_0$ 在权二形式的导子中恰出现一次。这里 $\ell_0$ 在三形式处均好；权二的两个 Frobenius 根复绝对值为 $\sqrt{\ell_0}$，权一的根为单位根，所以 §9.1 中 $\beta_f\alpha_g\alpha_h\ne\ell_0$ 对四个普通稳定化均成立。定理 B 在此取未改善的同一对角类，推论 8.2 给平衡局地条件，坏素的局部三重符号已在第四节支付。

## 六、实际原点的非零对数与四个三重积局地类

本节把第四节用到的 Selmer 严格性完整写出，避免把一条非晶类误当四维局部满射。令 \(U=W\epsilon_K^e\)，并令 \(U'=\operatorname{Ind}_k^{\mathbf Q}\alpha\) 为第三/五节在同一 \(g\) 得到的相反实奇偶辅助因子。两者均自对偶、行列式为 \(\delta=\chi_k\)。反设 \(L(gU,1)\ne0\)，而 \(L(gU',1)\ne0\) 已由非零环面积分给出。前述权一形式 \(a,b\) 满足 \(a\otimes b=U\oplus U'\)。

### 辅助普通位与系数嵌入

\(g\) 非 CM。若精确层为 \(2p^2\)，Steinberg 的非零幺幂已排 CM。若为 \(p^2\)，任何 CM 诱导域的判别式只能由 \(p\) 支撑，所以在 \(p\) 歧；一个二次域诱导在当地可约时其两角色之比只能为该二次号，而本页主系比 \(\beta^2\) 的阶大于二，矛盾。

选足够大的辅助素 \(\ell_0\)，在 \(k\) 惰，避开 \(g,a,b\)、用于降低水平的 Dirichlet 扭曲、系数域判别式及有限残余大像例外，并且 \(a_{\ell_0}(g)\ne0\)。非 CM 的零迹素密度零与 Chebotarev 保证可选。至少一个嵌入 \(\tau:K_g\hookrightarrow\overline{\mathbf Q}_{\ell_0}\) 下 \(a_{\ell_0}(g)\) 为单位：否则未歧性使其非零整数范数被 \(\ell_0^{[K_g:\mathbf Q]}\) 整除，而 Deligne 界给其绝对值至多 \((2\sqrt{\ell_0})^{[K_g:\mathbf Q]}\)，与 \(\ell_0>4\) 矛盾。权二的普通残惯性两线为平凡与圆分，所以 distinguished。

两张权一形式在惰 \(\ell_0\) 的迹都是零，各自两根不同；它们的唯一实二次诱导域为 \(k\)，已在第四节逐一验证，故无在 \(\ell_0\) 分裂的实乘例外。全部四个普通稳定化同时满足 BSV Assumption 1.1。不要求四个乘积根彼此不同。

### 原 Mordell–Weil 分量在该嵌入的局地化非零

\(K_g\) 全实。原 \(U\) 表示有理：\(W\) 为 \(S_3\) 的有理标准表示，\(\epsilon_K\) 也有理。故可对一个实际点施有理群环投影、清分母，取得非挠
\[
 P\in A_g(HK)
\]
属于原 \(U\) 分量。再乘整数使其处于所选 \(\ell_0\) 位的形式邻域。证明 \(e_\tau\log P\ne0\)。

令 \(\mathcal O\subset K_g\) 为作用于 \(A_g\) 的一个整序。取 \(\mathcal O P\) 的 Zariski 闭包，并乘固定整数使之连通，得正维、\(\mathcal O\)-稳定的阿贝尔子簇 \(B\)。若 \(e_\tau\log P=0\)，\(\mathcal O P\) 的一个有限加群生成系的对数全在 \(e_\tau\operatorname{Lie}(B)_{\overline{\mathbf Q}}\) 的核。这个线性子空间在代数数上定义。对每个非挠生成点使用 Fuchs–Pham 的 \(p\) 进解析子群定理（Theorem 2.2），得到含其整数倍、切空间在该核中的代数子群；取连通分量与和，包含这些点的 Zariski 闭包。因此
\[
 e_\tau\operatorname{Lie}B=0.
\]
但 \(H_1(B(\mathbf C),\mathbf Q)\) 是非零 \(K_g\) 向量空间，每个嵌入都有相同正重数。\(K_g\) 全实，复共轭保持各嵌入，并互换其 \(H^{1,0}\)、\(H^{0,1}\) 部，故每个嵌入在 \(\operatorname{Lie}B\) 也有正重数，矛盾。

这不要求 \(A_g\) 绝对单。局部 Kummer 和形式对数将上式识别为 \(V_{g,\tau}\otimes U\) 的实际全局有限类在 \(\ell_0\) 非零：若其局地化为零，限制到劈裂 \(U\) 的有限域后，原有理 \(U\) 基的各点坐标对数都为零，与 \(P\) 冲突。这里使用的是未扭的实际 \(A_g\)；降低水平的一次扭曲在完整三张量中已抵消。

### 平方自由公共导子、非例外性和四维奇商

取第四节的三元组
\[
 (g\otimes\omega_p,\ a\otimes\omega_p^{-1},\ b).
\]
它的第一母形式导子为 \(p\) 或 \(2p\)，故三母导子的 gcd 平方自由；其他两母的导子可任大并与 \(2pD_k\) 相交。乘积中心角色为一。每个有限处局部三重号为正，已在第四节支付：除二外由互逆主系对公式，二处由全局正号及其余局部正号补足。普通、残余不可约和 distinguished 给 BSV Assumption 6.3 的余项。

辅助 \(\ell_0\) 在三个母形式处均好。BSV §1.2 的两种例外 (3)、(5) 都要求 \(\ell_0\) 在权二导子中恰出现一次，因而不发生。也可直接由权二好处的两 Weil 根复绝对值 \(\sqrt{\ell_0}\)、权一根绝对值一，核 §9.1 中相关 Euler 因子均非零。

写 \(V=V_{g,\tau}\otimes a\otimes b\)，取 Kummer 自对偶归一并扩系数使局部权一根分裂。固定权二的普通 refinement，独立选择 \(a,b\) 的两组根，共四次应用 Astérisque 434 的 Theorem B。在所假设的非零中央乘积下，各得一个全局类，其 \(\ell_0\) 奇局地化非零。原文满水平的旧形式重数空间是平凡 Galois 因子；逐次选取一个坐标投影到一份 \(V\)，可以保留非零奇像，不改变两个权一的所选线。

Corollary 8.2 的 balanced 性及 §9.1 (192)–(193) 给关键定位：奇像经 Bloch–Kato 对偶指数只落在
\[
 D_{\rm cris}(V_g^-)\otimes
 D_{\rm cris}(a^+)\otimes D_{\rm cris}(b^+).
\]
每一所选直和项为一维。四次 refinement 对应四个不同的张量坐标，因此线性独立，纵使乘积 Frobenius 特征值有重复也无影响。Lemma 9.1 与好处权重给奇商维数四；四像遂张成它。

对任一有限 \(r\ne\ell_0\)，在劈裂 Artin 因子的有限扩域上，权二来自实际阿贝尔簇，其当地 \(\ell_0\)-初挠群有限。因此 \(H^0(\mathbf Q_r,V)=H^0(\mathbf Q_r,V^*(1))=0\)，局部 Euler 特征和 Tate 对偶给 \(H^1(\mathbf Q_r,V)=0\)。全局互反配对于是迫任一全局有限类在 \(\ell_0\) 的像与上述四个奇类全正交。局部配对在有限群和自对偶奇商之间完美，所以该像只能为零。上一小节的实际 \(U\)-类局地化非零，矛盾。这证明 \(L(gU,1)=0\)。

本节的不可变详细源是 [同一原点的两中央值与 BSV 接口](../notes/2026-12-07-two-central-values-for-the-same-original-real-cubic-neighbor-and-an-integral-torus-period.md)，commit `d620b9cec7632985469f44d8d5c1257b27e0501b`、blob `9d4b14befe9c66fcb596618f369280d9a7c94208`。本页用一次全张量扭曲处理任意辅助导子；没有把该源固定伴随角色的互素导子特例硬套于任意角色。

## 七、精确二新层的实际原首项

为明确 \(2p^2\) 的原点消费者，下面给出不改变原三次域的标记和首项；此处不需要二新源后半部的额外非零计数或整周期单位假设。

Use the normalization of $X_0(2)\times_{X(1)}X_{\rm ns}^+(p)$. For each cyclic two-kernel $L$, mark $E/L$ with the dual kernel $\ker(\widehat\phi_L)$ and the $p$-mark transported along $\phi_L$. The triple is Galois equivariant over the original $H$. At a denominator prime $q$ the Tate condition gives $q\equiv\pm1\bmod p$, hence $q\ge2p-1$, and $p\mid v_q(Q)$ for the Tate parameter $Q$. On the two transverse kernels the target parameters are $Q_b=(-1)^bQ^{1/2}$. Each dual kernel is the multiplicative subgroup $\mu_2$ on its target. Both points therefore specialize to the infinity cusp of $X_0(2)$ with width one. Their full $p$-markings have the same diagonal change by 2 and common-frame parameters $t_b=(-1)^b Q^{1/(2p)}$.

The standard vector at 2 of the true two-new $g$ has first coefficient 1 at infinity, with no translation. At $p$ use the actual $N_{\rm ns}$-fixed vector in $V_\alpha$, using $\alpha(-1)=1$. The leading coefficient of the local integral of the difference is, up to a $q$-unit,
$$
 2S_\alpha,\qquad S_\alpha=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d)\zeta_p^{a x},\qquad
 (d/p)=-1,\quad a\in\mathbf F_p^\times .
$$
The same $q,d,a,\zeta_p$ and residual embedding work for the entire family. The finite vector normalization involves the $p$-Gauss sum and $|\mathrm{PGL}_2(\mathbf F_p)|$, both $q$-units. The normalized eigenform has integral coefficients. Terms of degree $n\ge2$ have valuation at least $n v_q(t_0)-v_q(n)>v_q(t_0)$ since $v_q(t_0)\ge1/2$. The even-character support theorem of R2074 gives the asserted number of active pairs. For each such system the augmentation representation on the three kernels maps nontrivially, hence injectively, into the Mordell–Weil representation after rationalization over $K_g$.


这段原点输入的完整源 [二新原邻点包](../notes/2026-12-07-the-two-new-neighbor-packet-and-the-integral-real-quadratic-torus-test.md)，commit `71c3dbabc8c16c2030ce403d98a496f0f6580230`、blob `c82bfc015bb52924996a75602de6b4a2a5ccbe60`，root 全文读并独核。奇型时只把正规化子固定线换为同一物理 Cartan 固定线，在 \(HK\) 上保留两个取向；第五节的有理下降给 \(U=W\epsilon_K\)，不更换 \(q\)、\(a\)、\(d_0\)、\(\zeta_p\) 或二处尖点。

有向映射和单奇偶支撑的不可变源 [两种原 Cartan 取向](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md)，commit `c96e58499b83be1259a23240ac4dc19070359db3`、blob `5d1841c06b99108948f68bba20928ecf024c3445`，root 全文读。其有理双线映射在本页取 \(n=p\)；额外二标沿奇次同源唯一运输。右平移及 Cartan 平均在完整算术标记曲线的全部 Weil 分量上定义，所得是实际 \(A_g\) 上的点。

## 八、原文核验与未完成接口

root 直接核了以下原文，而非仅根据二手摘要或子代理结论引用。

- Ash–Yasaki, *Steinberg homology, modular forms, and real quadratic fields*, §12、Theorem 12.7：[作者全文](https://math-sites.uncg.edu/sites/yasaki/publications/Ash-Yasaki-GL%282%29-submitted-v2.pdf#page=28)。其 GRH 下的复张成与更强整群问题区分；本页独立的解析平均不使用 GRH。
- Carmichael–Kimmel, *Non-vanishing of Poincaré series on average*, Lemma 2.5：[全文 p.9](https://arxiv.org/pdf/2508.17242#page=9)。取平凡特征，给任意复合模数 \(|\operatorname{Kl}(m,n;Q)|\ll\tau(Q)(m,n,Q)^{1/2}Q^{1/2}\)。本页第一参数在增长的 \(\ell\)-部分为单位。
- Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie*, Compositio 54 (1985), Theorem 2，印刷 pp.221–222：[原文](https://www.numdam.org/article/CM_1985__54_2_173_0.pdf#page=50)。取分裂四元数代数和任意有限阶环面角色，非零实际周期推出基变中央值非零；不限制导子，不假定 newvector 是测试向量。
- Darmon–Rotger, *Diagonal cycles and Euler systems II*, Lemma 6.9、Theorem 6.10：[原文 p.50](https://www.math.mcgill.ca/darmon/pub/Articles/Research/63.DR2/DR2.pdf#page=50)。本页使用 Tate 提升本身；没有套用其为去掉水平处分歧而附加的最后一步。
- Bertolini–Seveso–Venerucci, *Reciprocity laws for balanced diagonal classes*, Astérisque 434 (2022)，Assumptions 1.1、1.2、1.7、6.3，Theorem B，Corollary 8.2，§1.2 (3)/(5)，§9.1 (190)–(193)：[作者全文](https://esaga.uni-due.de/f/massimo.bertolini/publications/Ast-BSV1.pdf#page=74)。本页已逐项付普通、唯一实乘域惰、每处正号、公共导子平方自由与四条独立奇线。
- Fuchs–Pham, *The p-adic analytic subgroup theorem revisited*, Theorem 2.2：[原文](https://arxiv.org/pdf/1502.00768#page=2)。第六节在实际 \(K_g\)-稳定点闭包上使用，既不假定绝对单，也不把任意系数嵌入的形式对数非零当作无条件公理。

本页仍缺的原排除输入是：在实际 \(q\) 所留下的某个指定 \(g\) 上，证明同一原 \(W\epsilon_K^e\) 中央值非零，或给与已得原点/零阶相矛盾的统一上界。辅助环类角的非零可以在固定域中任意升导，不能偷换成那个指定原角色。任大判别式、任分母及未入本页原分支的非 CM 曲线继续保留。
