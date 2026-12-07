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


## 应用补充：原实、虚二挠号的深零超尖整包与本原首项

固定同一非CM原曲线、异常 \(p>37\)，其二挠分裂域为 \(H/\mathbf Q\)，群 \(S_3\)。令 \(F\) 为一个非零二挠点的三次域，\(k=H^{A_3}\)，\(W=\operatorname{Ind}_{k}^{\mathbf Q}\theta\) 是其真实三点增广表示。原 Cartan 商记作虚二次域 \(K\)、二次号 \(\varepsilon_K\)。以下 \(k\) 可实可虚，且可在 \(p\) 分歧。每个深零超尖型由
\[
 C=\ker(N:\mathbf F_{p^2}^{\times}\longrightarrow\mathbf F_p^\times),
 \quad \beta\in\widehat C,\quad \operatorname{ord}\beta>4,\quad
 \pi_\beta=\pi_{\beta^{-1}},\quad (-1)^e=-\beta(-1)
\]
标记。

若 \(J\) 非整，在**同一个**实际极点 \(q\) 和同一个 Tate 标架，每个 \(e=0,1\) 都有 \(\gg p^{1/8}\) 个不同非序型，使该型的每一个准确水平 \(p^2\)、平凡中心、权二新系统 \(g\) 在原二邻点上有非零 \(W\varepsilon_K^e\) 分量。因此
\[
 W\varepsilon_K^e\subset A_g(HK)\otimes\overline{\mathbf Q},
 \qquad L(gW\varepsilon_K^e,1)=0 .
\]
每型的复系统数为 \((p-1)/12+O(1)\)，所以每种奇偶性实际检出 \(\gg p^{9/8}\) 个复系统；不是只在不同尖点各挑一个型。置 \(G=g\otimes\varepsilon_K^e\)，则
\(\operatorname{rank}A_G(F)>\operatorname{rank}A_G(\mathbf Q)\)。
计数为充分大 \(p\) 的绝对渐近断言；对任一已检出的具体系统，中央零及下列精确反向界无需把渐近常数作为计算筛选。

根号与零阶为：

| 原 \(k\) | \(p\) 在 \(k\) 是否分歧 | \(w(GW)\) | 对已经检出的同一系统 |
|---|---|---|---|
| 实二次 | 未分歧 | \(+1\) | \(GW\) 至少二零；\(G/F,G/H\) 至少三、六零 |
| 实二次 | 分歧 | \(-1\) | \(GW\) 中央零；不以负号本身作排点 |
| 虚二次 | 未分歧 | \(-1\) | \(GW\) 中央零；原三次域的真实新秩仍成立 |
| 虚二次 | 分歧 | \(+1\) | \(GW\) 至少二零；\(G/F,G/H\) 至少三、六零 |

实域的正号行用指定 \(p\) 处嵌入和单位角的环面张成，取得**同一 \(g\)** 的反奇偶辅助角，再把一张权一形式的 \(p\) 惯性标量消去；三导子最大公因子为一。BSV和同一阿贝尔簇的解析子群定理遂作用于实际 \(W\varepsilon_K^e\)。虚域用 [Nekovář，Theorem A′及§0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=3)，直接对原有限阶 \(\theta(\varepsilon_K^e\circ N)\) 的角色部分应用非零值到有限Mordell–Weil群的结论，不要求导子互素；辅助素取该定理的正密度集合。真实 \(g\) 非CM的验证在完整证明中。两种途径都没有用另一个 \(g\) 的非零值替代原系统。

### 整分母和完整高度的严格反向

若某一 \(\operatorname{ord}\beta>4\) 的准确系统在原二邻增广投影上为挠，则
\[
 \log\operatorname{den}(J)\le
 \frac{p(p-1)}4\log\!\left(\frac{p(p+1)}{p-1}\right),\qquad
 h(J)\ll p^2\log(2p).
\]
第一式为明确有限位界，空分母时仍正确；第二式独立支付无穷位，因此包含整 \(J\)。这里缺失指这份真实原点投影，不能把未指定的另一份同型系统当作同一包。

系数 \(1/4\) 来自本原整格而非重新缩放微分：取
\(\Lambda=\mathcal O_q[\operatorname{PGL}_2(\mathbf F_p)]w_b\)，其中真首槽 \(\ell(w_b)=1\)。因 \(q\ge2p-1\)，群阶在 \(q\) 为单位，剩余表示绝不可约；自对偶配对可缩到完美。唯一环面线的配对完美且为对称型，两个相反Whittaker线也完美互对，故本原环面基 \(v\) 满足
\[
 \operatorname{tr}(e_Te_b)=u\,\ell(v)^2,\qquad u\in\mathcal O_q^\times.
\]
两原核 \(t_0,-t_0\) 的奇次积分尾给
\(v_q\ell(v)\ge v_q(\operatorname{den}J)/p\)。
于是同一 \(q\) 下全部型域共轭的有限首项平方范数各多得一倍赋值；精确Parseval和算术几何平均给上式。没有改换实际尖点或选择有利的加性频率。

更细地，记 \(L_\infty=1+\log^+|J|\)、\(b_\beta'\) 为固定非序型中缺失原二邻分量的复系统数。若
\[
 d=\operatorname{ord}\beta\ge8\sqrt p\,2^{\omega(d)},
\]
则 \(b_\beta' L_\infty\ll p^2\log(2p)\)。两种奇偶性总共缺失至多
\[
 p^{3/2+o(1)}+O\!\left(\frac{p^3\log(2p)}{L_\infty}\right)
\]
个深零系统。对整 \(J\)，若原 \(K\) 的判别式满足
\(|\operatorname{disc}K|\le p^{2-\delta}\)（固定 \(\delta>0\)），先前混合CM周期下界给 \(L_\infty\gg p^{1+\delta/2}/\log^2(2p)\)，从而除 \(o_\delta(p^2)\) 个以外全部系统实际承载原点。此整性消费者没有借用不存在的有限极点。

若 \(J\) 非整且在这个 \(p\) 的真实正规化子深度至少二，或同一曲线还有一枚更大的异常素数，则每枚原分母估值至少 \(p^2\)，且 \(q\ge2p-1\)，直接超出明确反向界。因此两种奇偶性的**每一个**阶 \(>4\) 深零型、每份准确系统都承载原分量，仍不是对孤立大异常素数的排除。

### 完整性与核验

固定源为 d9b342d32f2e0b04ab7d31de978f4240655ee8a6、blob 7998ec1fff138045738e1d01315fcf1935d839e9，[完整note](../notes/2026-12-07-the-norm-circle-at-a-pole-and-the-entire-cuspidal-two-neighbor-packet.md)。以下保留其十节；第二节的 \(1/48\) 是中间界，第九节的八次秩论证已将最终结论加强到 \(1/8\)。root全文独核有限角色恒等式、同一 \(q\) 的共轭因子、实际算术分量、实周期局部嵌入、四种根号、本原整格及完整高度接口。半径二图的分支常数由root作一次固定有理数计算，恰
\(2301530953/9559080960<1/4\)；没有运行或扩展任何原异常 \(p\) 扫描。

root另全文读 [R1928](R1928-one-torsion-projection-full-j-height.md)、[R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md)，并核对混合周期源blob ca169d6b5069a21773d006c53851b5aacac206d0的原 \(K\) 与整高度量词。算术满层、型域和归一微分取 [Mercuri–Schoof，Propositions 4.1、5.1–5.2、6.3](https://reneschoof.github.io/mcom3503.pdf#page=7) 的实际模型，主文由root直接读取。

有两个精度细节应明确。指定实嵌入时 \(y_0\) 可以被 \(p\) 整除；取 \(M'\) 的精度超过 \(v_p(y_0)\) 加目标精度，因 \(y_n\equiv y_0\) 到该精度，除以 \(y_n\) 的损失已经支付，不要求它为单位。消除 \(HK\) 上挠时，在五用好约化注入杀素于五的挠、在七杀素于七的挠；取两份Eichler–Shimura消子的乘积即可杀全部挠，不需声称五处形式核无五挠。两消子在每个存活嵌入上由Deligne界皆非零。

辅助角非零、真实MW分量及原中央零现在都付清。尚缺的是指定正号因子的反向非零或足够统一的秩上界。曾提出的 \(\Delta=D_kf^2<p^{1-\epsilon}\) 实域窗已由旧R2098更强条件包含，未作为本条新排点登记。

### 完整超尖整包证明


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

### 一、同一 Whittaker 首槽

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

### 二、同一 $q$ 上两种奇偶型各自的支撑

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

### 三、积分首项与原点下降

满算术 $p$ 层的分裂环面固定微分可取精确层 $p^2$ 的正规化形式，实际满尖首系数为一。$q$ 避开群阶。$U$ 的每个非平加性角在 $\pi_\beta$ 中恰一维，其向量可从正规化微分用 $e_b$ 取得，并按真实尖的对角换标使首系数为一。再施 $e_T$，真实同一首频系数变为 $\operatorname{tr}(e_b e_T)$：在一维 $e_b$ 子空间上 $e_b e_T e_b$ 正是该标量。群平均与右移保持所有尖的 $q$ 整性；完整算术水平上的映射取自两条横截 $p$ 线给出的循环 $p^2$ 同源。可先用各有理右移及 $T$ 平均再用根单位系数取其线性组合，因此检出的是同一个 $A_g$。满算术分量、归一化和尖型的有限模型亦见 [Mercuri–Schoof，Props. 4.1、5.1、6.3](https://reneschoof.github.io/mcom3503.pdf)。

两条横截原 $2$ 核仍给同一标架的 $t,-t$，$v_q(t)=v_q(\operatorname{den}J)/(2p)\ge1/2$。首项为 $2t$ 乘上述 $q$ 单位，积分的所有高阶项严格较深。$T$ 正规化子内的反射在固定线上作用 $-\beta(-1)$：陪集内的对合恰一半为非裂对合，另一半分裂，按角色表取均值。三点增广表示随 $HK/\mathbb Q$ 给出 $W\epsilon^e$；原三次域的不变线及二次扭下降与 [R2113 §五](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 相同。每个本地型可取到实际的新形式：例如用 $X(p)$ 的 Eichler–Shimura/Manin 符号，在每个有限尖表示上的重数为 $(p-1)/12+O(1)$（取两算术行列式分量的通常分解，亦可用下段的群表示计算）。下面中央值论证对每个实际系统分别适用，无须挑选共同非零的两个不同系统。

有关重数的群计算如下。取行列式平方类上的一个几何分量，甲板群为 $G^+=\operatorname{PSL}_2(\mathbb F_p)$；满算术分量由它诱导到 $G=\operatorname{PGL}_2(\mathbb F_p)$。$\pi_\beta|G^+$ 在阶 $>4$ 时不可约，因为与二次行列式扭同构必迫 $\beta^2=\eta_C$。从 $\operatorname{PSL}_2(\mathbb Z)=C_2*C_3$ 的一次群上同调得到 $\dim H^1=\dim\pi_\beta-\dim\pi_\beta^{C_2}-\dim\pi_\beta^{C_3}$；尖的幺不变向量为零，故这是紧曲线的一次上同调。有限角色在非恒等的二、三阶元素上绝对值至多二，实值性使全纯与反全纯重数相等。以强重数一及深零尖型的精确导子 $p^2$ 得断言。

### 四、给实环面周期指定 $p$ 处单位角

用到 [R2113 固定实二次域的张成证法](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 的一个局部加强。取 $k\hookrightarrow M_2(\mathbb Q)$ 的一个固定嵌入 $i_0$，用整格将 $\mathcal O_k$ 嵌入 $M_2(\mathbb Z)$。在任意给定的 $p$ 进邻域内取嵌入，其正向闭测地线仍张成任意同余群紧曲线的复一次同调。下面给出保持原辅助小型的细节。

下推到一份主同余层 $\Gamma(M)$；可把 $p$ 放进 $M$。选全正范数一单位 $\lambda=x_0+y_0\sqrt d_k\ne1$，其中 $k=\mathbb Q(\sqrt{d_k})$，使 $\gamma_0=i_0(\lambda)\in\Gamma(M)$。写其两行 $(A_0,B_0),(C_0,D_0)$。$C_0\ne0$ 因特征根非有理，取逆后可令它为正。取 $M'$ 为 $M$ 的足够高次幂，使 $p$ 处近似精度超过 $v_p(y_0)$ 加指定精度。$Q_0=C_0M'$。取正整数 $l$ 使 $\lambda^l=1\bmod Q_0\mathcal O_k$，以后指数 $n=1\bmod l$。相应 $x_n,y_n$ 按 $\lambda^n=x_n+y_n\sqrt{d_k}$ 定义；除以 $y_n$ 的估值损失按上文 $M'$ 的精度支付，不要求 $y_n$ 为单位。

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

### 五、尖型的 BSV 与中央符号

按 R2113 的 Tate 提升写两张混合无穷号的尖权一形式 $a,b$，使 $a\otimes b=W\epsilon^e\oplus\operatorname{Ind}\alpha'$。它们各在 $k$ 上的射影转动角为 $\theta_e\alpha'$ 与 $\theta_e/\alpha'$（可以各自取逆）。第一角在 $p$ 的惯性上平，且 $k$ 于 $p$ 未歧，因此 $a$ 的 $G_{\mathbb Q_p}$ 惯性像全为标量。该标量角色在 Frobenius 共轭下不变，可延到 $\mathbb Q_p^\times$ 的有限阶角色：在惯性商上因 Weil 群的非歧商为循环，可任选有限阶的均匀子值。再用模 $p^j$ 的有理 Dirichlet 角色调整 $a$ 并对 $b$ 作互逆扭，把第一张的 $p$ 惯性全消去，而不改总张量、权一混合符号、不可约性及实乘域。此时三导子的最大公因子为一，因为 $g$ 只有 $p$ 歧。

若反设 $L(gW\epsilon^e,1)\ne0$，两中央因子均非零，全局三重号为正。无穷处权 $(2,1,1)$ 非平衡；任有限 $v\ne p$ 的 $g_v$ 为未歧互逆对，对每张诱导表示的局部符号均是 $\delta_v(-1)$，三重积为正。唯一剩余的 $p$ 处三重号因此为正。$\operatorname{ord}\beta>4$ 排 $g$ 的 CM：若有虚二次 CM 域，其判别式只支持 $p$，故在 $p$ 分歧；而 $\pi_\beta$ 的射影转动阶 $>2$，其唯一二次诱导域是未歧二次扩张。对辅助素依 R2113 选在 $k$ 惰且全部好、权二普通、避开残余例外；两张权一的唯一实诱导域均为 $k$。因此 BSV Astérisque 434 的定理 B、推论 8.2 及同一 $A_g$ 的解析子群定理逐嵌入论证全可用。与第三节物理点的 $W\epsilon^e$ 分量相矛盾。

最后算各个号。深度零酉参数为自未歧二次扩张诱导的 $\widetilde\beta$，单位上即 $\beta$，在有理均匀子 $p$ 取 $-1$ 以使行列式平。标准导子零加性角色的局部号为 $-\beta(-1)$：有限 Gauss 和按 $\mathbb F_p^\times$ 的直线分组，只有迹零线多出 $p$ 倍，而该线在 $C$ 的标签为 $-1$。未歧二次诱导的 $\lambda$ 常数为一。若 $p$ 在 $k$ 裂，$W\epsilon^e$ 在此为互逆对，故张量局部号为 $1$。若 $p$ 在 $k$ 惰，基变换给两个同域诱导角 $\widetilde\beta\theta_e^{\pm1}$。它们都是真导子一次，单位上 $\theta_e$ 阶至多三，$\theta_e|_{\mathbb Q_p^\times}=1$；两 Gauss 号之积仍是一。其余有限号 $\delta_v(-1)$ 全乘为一（$p$ 处 $\delta$ 未歧、无穷为偶），权二无穷号的平方为一，故 $L(GW)$ 的号正。又 $w(g)=\beta(-1)$，而有理二次号 $\xi=\epsilon^e$ 或 $\epsilon^e\delta$ 在 $p$ 未歧，$g$ 的导子指数二，故 $w(g\xi)=w(g)\xi_\infty(-1)=-1$。Artin 分解如 R2113 得三、六阶结论。

若 $p\mid D_k$，原 $H$ 在 $p$ 的惰性因 $p>3$ 为循环，含一个换位；其正规化子在 $S_3$ 恰为相同的二阶群，所以 $W_p=1\oplus\delta_p$。$\delta_p$ 的惯性非平二次。其对 $\widetilde\beta$ 的扭在剩余域上乘 $\eta\circ N$，且在均匀子 $p$ 的范数 $p^2$ 上平凡。上述两个有限 Gauss 号之积即 $\eta(N(\sqrt d))=\eta(-d)=-\delta_p(-1)$，$\epsilon$ 未歧扭不动。乘其它各处得到 $w(GW)=-1$。这一步独立于辅助环类角的导子。


### 六、虚二次二挠号及在 $p$ 分歧的正号行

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

### 七、有限首项及指定嵌入的算术分量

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

### 八、所有深零型的整分母反向界

对前述实或虚 $k$，若任一 $\operatorname{ord}\beta>4$ 的一份精确 $p^2$ 系统 $g$ 未出现上述 $W\epsilon^e$，则
$$
 \log\operatorname{den}(J)\ \le\ \frac{p(p-1)}{2}\log\!\left(\frac{p(p+1)}{p-1}\right).
 \tag{2}
$$
因而分母超过 (2) 时，两种奇偶性的**全部**这些型的每一份 $g$ 都出现原角色，且全有上述中央零。此推论是本地深零型的指定系统检验。主系列已有相应整分母方法，见 [原证](../notes/2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md)。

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

### 九、每一种奇偶性的八次秩界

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

### 十、本原环面线、两个复端高度及虚域的 Artin 零阶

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
任意 $d>4$ 只要 $b_\beta'>0$，亦有 $L_\infty\ll p^2\log(2p)$。此处不假设有限极点存在。证明沿 [R1928 §§3–5](../results/R1928-one-torsion-projection-full-j-height.md)、[R1947 §3](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 及 [主系列两邻的短格证明](../notes/2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md)；说明变化的原曲线和首系如下。

用有向 $Y=X_{\rm ns}(p)$，三条 $2$ 核所运的 $P_i\in Y(HK)$；算术正规化子对合 $w$ 与所有远 Hecke 对应交换。先取整 $1+(-1)^e w$，再用满标记群的有限中心型投影乘 $|G|$，推拉到 $Y$；这在所取型保留唯一 $T$ 线。清分母后的型轨迹算子是有理整对应，其 Hodge 范数 $\ll p^{O(1)}$。该型每份精确系统的 $p$ Euler 因子为一，因此好 $T_m,m\le Cp^2$ 的系数由标准权二 Sturm 界分开全部系统，且 $k$、$K$ 不影响其积分 Hecke 格。固定型全部有理共轭中，挠系统所占比例是 $b_\beta'/s_\beta$，因为该性质对有理 Hecke/Galois 轨不变。按 R1947 的整格抽屉法：把 Hecke 整格基在遗留的系统上看作代数整数向量，任两不同向量在全部共轭的 sup 距离至少一；取盒中整系数使其投影相同，但在全谱中为不同向量，所得整对应 $V$ 只支撑在挠包、并在至少一整个有理包非零，$\log(2+\|V\|)\ll(s_\beta/b_\beta')\log(2p)$。$5,7$ 处 $Y$ 有好约化，$HK/\mathbb Q$ 的 Galois 群指数整除六（此处指每个元素阶整除六）。用两处 Eichler–Shimura 多项式 $D_6(T_\ell;\ell)-1-\ell^6$（$D_6(z+\ell/z;\ell)=z^6+(\ell/z)^6$）杀光所有挠；Deligne 界保证在幸存系统上同源。得到同量级的整 $V'$。

无穷处三条实际 $2$ 邻点中也有同一有向满标架的两点，其参数 $t_0,-t_0$ 满足 $t_0^{2p}=q_E$，$J=q_E^{-1}+O(1)$。R1928 §4 的 Cauchy/均值界给短 Abel 路径 Hodge 对偶范数 $O(|t_0|)$。$V'$ 把它送入 $H_1(Y,\mathbb Z)$ 的整周期格；$Y\to X(1)$ 的次数 $p(p-1)$，最短非零周期由 R1928 §5 至少是 $p^{-O(1)}$。因此 $|t_0|<\exp[-C(s_\beta/b_\beta')\log(2p)]$ 令该像为零，幸存包的每一嵌入、每一物理微分的同一路径积分都应为零。在半径 $1/2$ 的尖圆上，R1928 §6 直接对每一满群平移取整数代表，矩阵项大小 $p^{O(1)}$；斜线变换仍在虚部至少 $p^{-O(1)}$ 处计算规范化新式，用 $|a_n|\le 2n$ 即给多项式 Cauchy 常数。$e_Te_b$ 是至多 $p^{O(1)}$ 个这类平移之和，归一首槽的参考向量正是 $e_b$ 作用于首系一的原满水平微分，不需要除任何小的有限矩阵系数。

对任意固定物理 $a\ne0$，在本型的 $d$ 阶共轭上平均式 (1)。记 $\mu$ 为 Möbius 函数，$\varphi$ 为 Euler 函数。$\beta^u(z)$ 对 $(u,d)=1$ 的均值为 $\mu(e')/\varphi(e')$，其中 $e'$ 是 $z$ 在模 $\ker\beta$ 商内的阶。各 $z$ 的绝对均值之和为 $(p+1)2^{\omega(d)}/d$。除 $z=1$ 的主项 $p+1$ 外，第一节的每个核项均为 $\eta_C(z)$ 乘非零自变量的 Kloosterman 和，其复绝对值至多 $2\sqrt p$。故 (4) 的阶门内，至少一个幸存包共轭在同一物理 $a$ 有 $T_{\beta^u}(a)\ge p/2$。其首系与奇次尾比较，在上述小路径上严格主导，矛盾。这给 (4)。对任意 $d>4$，第八节表明 $C_\beta(a)$ 非零、整数范数至少一；每个其它共轭绝对值至多 $(p+1)^{2[F_\beta:\mathbb Q]}$，故在这个同一物理 $a$ 有某个 $u$ 使 $T_{\beta^u}(a)\ge\exp(-C p\log(2p))$。以 $|t_0|<\exp(-C'p\log(2p))$ 比较即可给不带 $b_\beta'$ 的断言。合并 (3)，只要任一所取包缺失原邻点，就有 $h(J)\ll p^2\log(2p)$。

(4) 对两奇偶均成立。各类 $d$ 小于其门槛时 $d\le p^{1/2+o(1)}$，故全部漏掉的型至多 $p^{1/2+o(1)}$ 个。总遗失系统数于是至多
$$
 p^{3/2+o(1)}+O\!\left(\frac{p^3\log(2p)}{L_\infty}\right).
$$
在整 $J$ 时，代入已证的 [变化 $K$ 的主 CM 周期高度界](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) 得：若 $|\mathrm{disc}\,K|\le p^{2-\delta}$ 且 $\delta>0$ 固定，就有除 $o_\delta(p^2)$ 以外的全部深零系统承载原邻点。对 $D>p^2$ 不由此得近满。对实 $k$、$p\nmid D_k$ 及虚 $k$、$p\mid D_k$ 两种正号情形，所有承载者的指定单因子均有至少二阶中央零。

最后在虚 $k$、$p\mid D_k$ 的正号支，还同时有 $\operatorname{ord}_1L(G/F)\ge3$ 与 $\operatorname{ord}_1L(G/H)\ge6$。确实 $w(G)=-1$；二次 $\delta$ 扭在 $p$ 的局部根号比为 $-\delta_p(-1)$，在其它有限处之积为 $\prod_{v<\infty,v\ne p}\delta_v(-1)=-\delta_p(-1)$（$G$ 在 $p$ 外的二次标量扭若与 $\delta$ 同处歧，可用先对 $g$ 分别作单一全局二次扭 $\epsilon^e$、$\epsilon^e\delta$ 计算）。所以 $w(G\delta)=-1$。用 $L(G/F)=L(G)L(GW)$ 及 $L(G/H)=L(G)L(G\delta)L(GW)^2$ 即得。

特别地，若同一非整原曲线在此 $p$ 的真实正规化子深度至少二，或另有一枚比 $p$ 大的异常素数，则 R1838 的极点指数律使每个 $q\mid n$ 有 $v_q(n)\ge p^2$，且 $q\ge2p-1$。这直接超过 (3)；两种奇偶性的每一个高深零系统因而在同一原 $F$ 上有新秩。这不排除一条曲线只有孤立的一枚大异常素数。
