# R1818：任意有理 j 的全局线性 Cartan 标记、固定二处符号与低导子 CM 比较

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。以下均为原问题的必要条件。

## 1. 假设及扭曲

设非 CM 的 $E/\mathbf Q$ 在 $p>37$、$p\equiv1\pmod{12}$ 的剩余像不满。Furio–Lombardo 定理 1.5 使其像为完整非分裂 Cartan 正规化子 $N$。以 $C=\mathbf F_{p^2}^\times$ 表示其中的 Cartan，以 $K$ 表示真实商号 $N/C$ 的核域，$d_K<0$ 为其基本判别式，$D=|d_K|$。$K$ 虚二次、$p$ 惰性且不分歧，见 [R5](R5-quadratic-self-twist-and-inertness.md)。$K$ 不能是 $\mathbf Q(i)$ 或 $\mathbf Q(\sqrt{-3})$，因为 $p$ 在两者分裂；故 $\mathcal O_K^\times=\{1,-1\}$。以下允许非整 $j$。

有一条有理二次扭 $F$，在 $p$ 具有好超奇异约化，且其剩余表示在所有 $q\nmid 2pd_K$ 不分歧。说明如下。在 $p$ 用 [R27 §§4–5](R27-fixed-quotient-field-at-one-mod-twelve.md)：潜在超奇异且 $0,1728$ 在该剩余特征普通，取得好约化后的保原点自同构只有 $\pm1$，一个至多二次的惯性扭给好约化。对 $q\nmid2pd_K$，惯性像在 $C$ 内、行列式为一。潜在好时，有限惯性单射到 $E[p]$（其阶素于 $p$）且成为循环群。椭圆曲线保原点自同构的个别阶只有 $1,2,3,4,6$，故其阶整除 $\gcd(12,p+1)=2$，只余标量。在潜在乘法时，Tate 表示是至多二次扭的单幺幂惯性；$p\nmid|N|$ 使单幺幂项在模 $p$ 消失。两种情形有同一消去方法：奇剩余特征的两个分歧二次特征在惯性上相同。将需要消去符号的各奇素数及 $p$ 处所需的素数因子一次各乘一次，得到有理扭 $F$；别的奇单位因子只改变未分歧部分。这个论证允许 $q=3$，并只要求剩余表示在乘法处不分歧。

记 $\lambda:G_K\to C$ 为 $F[p]|_{G_K}$ 的实际线性特征，$\kappa_x$ 为所属基域 $\sqrt x$ 的二次特征。选定 $\delta=\sqrt{d_K}\in K$，定义
$$
       \lambda'=\lambda\kappa_\delta .
$$
这是 $A=(F_K)^{(\delta)}$ 在其 $\mathbf F_{p^2}$ 结构上的真实 $p$ 挠表示。若 $q\ne2,p$ 分歧于 $K$，则不可能潜在乘法，否则上述残余标量惯性不能映满 $N/C$。潜在好时，$I_q\cap G_K$ 的像仍至多为 $\{\pm I\}$。对 $I_q$ 取 Cartan 外矩阵 $h$，写 $h(x)=b x^p$。行列式 $-b^{p+1}=1$，所以 $h^2=-I$。于是 $I_q$ 的像恰为 $C_4$，而 $I_{K_w}=I_q\cap G_K$ 的像恰为 $\{\pm I\}$；$w$ 为 $q$ 上唯一处。奇分歧素数满足 $v_q(d_K)=1$，所以 $v_w(\delta)=1$，二次扭 $\kappa_\delta$ 杀掉当地唯一分歧惯性符号。在其余奇 $w\nmid p$，$\delta$ 为单位，扭未分歧。若 $j$ 整，上述所有 $q\ne p$ 的有限特征零惯性忠实约化，故 $A/K$ 在二以外处处好；允许非整 $j$ 时结论则为 $A[p]$ 在 $2,p$ 以外处处不分歧。

在 $p$，$K_p/\mathbf Q_p$ 未分歧二次且 $F$ 好超奇异，$\kappa_\delta$ 未分歧。Serre 1972 Proposition 12(a)–(d)（绝对分歧指数一）给整个惯性 $C$，野惯性平凡，且两个取向为基本特征 $\omega_2,\omega_2^p$。以下选择 $\mathcal O_K/p\hookrightarrow\mathbf F_{p^2}$ 的取向使算术互反映射在 $K_p$ 单位上的 $\lambda'$ 为剩余元取逆。[Serre 原文，§1.11，p. 275](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf#page=18) [同一互反取向的平方公式见 R58 §3](R58-ring-class-splitting-and-small-split-primes.md)

在二处的每个 $w$，$\lambda(I_{K_w})$ 的阶至多二，理由同上述循环惯性及 Tate 情形；$\kappa_\delta$ 也二次。故当地单位特征 $\eta_w=\lambda'_w|_{\mathcal O_w^\times}$ 只取 $\pm1$。若 $e_w=v_w(2)$，Hensel 对 $X^2-u$ 在 $X=1$ 给 $1+\mathfrak p_w^{2e_w+1}\subset K_w^{\times2}$。因 $v_w(8)=3e_w\ge2e_w+1$，$\lambda'$ 的射线导子整除 $8p\mathcal O_K$，在 $p$ 的指数恰一。二处用的是单位特征，未将 Frobenius 的值限成符号。

## 2. 完全线性射线标记与同一个dyadic符号

记 $\mathrm{Cl}_K(m)$ 为模 $m\mathcal O_K$ 的射线类群。中国剩余定理及射线正合列给
$$
1\to(\mathcal O_K/p)^\times\xrightarrow{i}\mathrm{Cl}_K(8p)
\longrightarrow\mathrm{Cl}_K(8)\to1.
$$
具体地，$i(x)$ 可取模八为一、模 $p$ 为 $x$ 的整数所生成的主理想类。$\mathrm{Cl}_K(8)$ 内的单位歧义只有 $1$，因为 $-1\not\equiv1\pmod8$。同一中国剩余定理或用分式理想弱逼近给右侧满射。全局主幺元互反与第 1 节的取向给 $\lambda'(i(x))=x$，故该正合列分裂。相应地，$K(A[p])/K$ 循环、次数 $p^2-1$、在 $p$ 全分歧且与模八射线类域在 $K$ 上线性不交。对任意分式理想 $\mathfrak a$ 素于 $2p$，若 $\mathfrak a^n=(\alpha)$、$\alpha\equiv1\pmod8$，则 $\alpha\bmod p$ 必须是 $\mathbf F_{p^2}^\times$ 的 $n$ 次幂。

更精确地，若 $\alpha\in K^\times$ 在 $2p$ 上的各处均为单位，首节的二处特征给
$$
 \lambda'((\alpha))=\eta(\alpha)\, (\alpha\bmod p),
 \qquad \eta(u)=\prod_{w\mid2}\eta_w(u_w).                 \tag{1}
$$
主幺元的有限处乘积是一，$p$ 处的贡献是剩余元的逆，二处的贡献自逆。这里的 $\eta$ 在全体主理想公式中同一个，并定义在
$$
 V_K=\prod_{w\mid2}\mathcal O_w^\times/\mathcal O_w^{\times2}.
$$

令 $\sigma$ 为非平凡共轭。非分裂 Cartan 正规化子的作用给 $\lambda^\sigma=\lambda^p$，而 $\delta^\sigma=-\delta$，所以
$$
       (\lambda')^\sigma=(\lambda')^p\kappa_{-1}|_{G_K},
       \qquad (\lambda')^{p+1}=\chi_p|_{G_K}.             \tag{2}
$$
这里 $\chi_p$ 为模 $p$ 圆分特征。设 $\operatorname{Ver}:G_{\mathbf Q}^{\rm ab}\to G_K^{\rm ab}$ 为转移。指标二表示的行列式公式给 $\lambda\circ\operatorname{Ver}=\varepsilon_K\chi_p$：在 $G_K$ 内转移为 $g\sigma g\sigma^{-1}$，Cartan 外元的转移为 $g^2$，而诱导矩阵为反对角、其行列式带一个负号。对 $\kappa_\delta$ 的转移为 $\kappa_{N\delta}$。可直接验证：取 $\sqrt\delta$ 及其共轭的平方根，两根之积的平方是 $N\delta$；Galois 元或逐根作用、或交换两根，两个符号之积恰为转移值。$N\delta=-d_K$，故
$$
       \lambda'\circ\operatorname{Ver}=\kappa_{-1}\chi_p.
                                                               \tag{3}
$$
类域论将基域幺元向扩域对角嵌入对应到转移，故定义在 $\mathbf Z_2^\times$ 上的对角限制为
$$
             \eta(u,\ldots,u)=\chi_{-4}(u)=(-1)^{(u-1)/2}.
                                                               \tag{4}
$$
因为 $\chi_p$ 在二未分歧，$\kappa_{-1}$ 在二处的单位特征为模四非平凡特征。尤其 $\prod_{w\mid2}\eta_w(-1)=-1$；若二分裂，此处只知道两项的乘积。

[R15 §4](R15-ramification-splitting-and-cube-numerator.md) 已用奇分歧素数及互反律排去 $p\equiv1\pmod4$ 时 $v_2(d_K)=2$ 的整个分支。式 (4) 给独立解释：该情形的完备化为 $\mathbf Q_2(\sqrt{-1})$ 或 $\mathbf Q_2(\sqrt{-5})$，分别有有理单位 $-1,-5$ 成为当地平方，而两单位的 $\chi_{-4}$ 都等于 $-1$。这项排除以及其中的参数族均已包含在 R15 的结论内。

## 3. 预先指定二处字符

可以先对每种容许的二处代数 $K\otimes\mathbf Q_2$ 选择任一满足 (4) 的 $\eta_0\in\operatorname{Hom}(V_K,\{\pm1\})$。将 $F$ 再作一次由 $s\in\{1,-1,2,-2\}$ 给出的有理扭后，式 (1) 用的实际符号恰为 $\eta_0$。在二以外前述惯性结论保持；这一步若在二引入新的二次惯性，则不会同时保证先前另一个规范化所要求的二处最小有理导子。

证明如下。局部二次 Kummer 特征 $\kappa_s|_{K_w}$ 在单位上的乘积就是对角有理扭造成的改变量，在有理对角单位上平凡（局部范数积为其平方）。二次数域局部 $L$ 的单位模平方维数为 $[L:\mathbf Q_2]+1$；例如写 $\mathcal O_L^\times$ 为奇阶根、二幂根与 $\mathbf Z_2^{[L:\mathbf Q_2]}$ 的乘积，二幂根的循环商贡献一维。$\mathbf Q_2^\times/\mathbf Q_2^{\times2}$ 以 $-1,2,5$ 为基，$5$ 给未分歧特征。三种情形如下。

* 二分裂时 $\dim V_K=4$，有理对角单位有二维，故 (4) 有四个延拓。$\kappa_s$ 在两处做相同改动。$-1,2$ 在 $\mathbf Q_2$ 的惯性给独立的两个字符，已给全部四种差值。
* 二惰性时 $L=\mathbf Q_2(\sqrt5)$，$\dim V_K=3$。有理单位的平方类中仅 $5$ 在 $L$ 变成平方，所以对角像一维，有四个延拓。取有理 $s$，其限制至 $L$ 惯性平凡当且仅当其平方类在 $\langle5\rangle$。确实，若 $L(\sqrt s)/L$ 未分歧而非平凡，塔上方就是 $\mathbf Q_2$ 的唯一未分歧四次扩张，后者群为 $C_4$；两个不同二次域的合成却为 $C_2\times C_2$。因此 $-1,2$ 给全部差值。
* 二分歧时已知 $v_2(d_K)=3$，$L=\mathbf Q_2(\sqrt b)$、$v_2(b)$ 奇。$\dim V_K=3$ 而有理单位嵌入维二，因为 $L$ 唯一的有理平方类核由 $b$ 生成，其赋值奇。所以 (4) 有两个延拓。有理 $s$ 限至 $L$ 单位平凡当且仅当 $s\in\langle b,5\rangle$：$L(\sqrt5)/L$ 是唯一未分歧二次域，若 $L(\sqrt s)=L(\sqrt5)$，则 $s$ 代表同一双二次域中的三条二次子域之一或平凡类。$-1,2$ 因而生成所需的唯一一维差值。

即使不预先知道 $\eta$ 存在，本表也说明 (4) 一致，惰性时注意 $\chi_{-4}(5)=1$。对于非分裂 $L$，单位上的共轭还应满足 $\eta(u^\sigma)/\eta(u)=\kappa_{-1,L}(u)$；对于分裂二处应对两个分量交换使用同一式。它不进一步减少单个二处字符的上述计数，因为 $\eta(u^\sigma u)=\chi_{-4}(N u)=\kappa_{-1,L}(u)$，分裂时同样对两个分量之范数积成立。

## 4. 与旧结果及量词的关系

[R58](R58-ring-class-splitting-and-small-split-primes.md) 研究 $\lambda^2$ 的主理想公式与阶 $p+1$ 的射影环类分裂，本稿保留实际线性标记、阶 $p^2-1$ 的惯性、共轭差特征以及一个可预先指定的二处符号。所得约束对所有变化的真 $K$、所有有理 $j$ 同时成立；仅凭射线正合列分裂并未推出变化的 $K$ 或 $p$ 有上界。R15 重复覆盖的二处排除不能累作新的异常分支。

## 5. 随域预先选定的特征零参考及其准确模级

可选 $\eta_0$ 使上述对角限制成立且它的导子范数 $M_2$ 恰为
$$
 M_2=4\quad(2\text{ 分裂}),\qquad
 M_2=16\quad(2\text{ 惰性或分歧}).                           \tag{5}
$$
在各类内，这是全部可选符号的最小导子范数。

二分裂时在两处指定 $(\chi_{-4},1)$ 即可，而 (4) 要求至少一项在 $-1$ 上为负，故其导子指数至少二。二惰性时，剩余域 $\mathbf F_4$，$U^1/U^2\simeq(\mathbf F_4,+)$ 由 $1+2x\mapsto\bar x$ 给出。选一个在 $1$ 处非零的 $\mathbf F_2$ 线性泛函，在奇阶 Teichmüller 单位上取平凡，即得导子指数二的二次特征，在 $-1$ 上为负，在 $5$ 上为正。导子指数一无法在 $-1$ 上非平凡。

在上述两种 $d_K$ 奇的情形，亦可直接选 $\eta_0=\kappa_\delta|_{\prod\mathcal O_w^\times}$。对有理单位 $u$，局部 Hilbert 符号范数相容性给 $\eta_0(u)=(u,N\delta)_2=(u,D)_2=\chi_{-4}(u)$，因为 $D\equiv3\pmod4$ 且为奇。每个 $\delta$ 为二进单位，二次代数 $X^2-\delta$ 的整判别式指数二给每处的特征导子指数至多二。若二分裂，两处对应 $\delta_1,-\delta_1\in\mathbf Z_2^\times$，仅其中一项在单位上非平凡（据奇单位 Hilbert 符号公式）；二惰性时 (4) 已强迫导子指数二。故此取法也达到 (5)，并可使原 $F[p]$ 在二不分歧。此选法依赖固定的 $K,\delta$，仍与 $p$ 无关。

二分歧时取 $L=\mathbf Q_2(\pi)$，$\pi^2=2u$，$u\in\mathbf Z_2^\times$。模 $\pi^4$ 每个单位平方是 $1$ 或 $1+\pi^2+2\pi$：将任意单位写为 $1+a\pi+b\pi^2+c\pi^3\bmod\pi^4$（$a,b,c\in\{0,1\}$），展开即可。而 $-1=1-2\equiv1+\pi^2\bmod\pi^4$，因为 $1+u$ 为偶数。故 $-1$ 在 $\mathcal O_L^\times/(\mathcal O_L^{\times2} U^4)$ 的类非平凡，可以选其上为负的线性符号。$5\in U^4$，于是 (4) 成立。模 $\pi^3$ 时 $-1$ 与 $(1+\pi)^2$ 同余，所以导子不能低于四。$L$ 剩余度一，范数即 $16$。

现在对每个容许 $K$、一种复嵌入及指定的最小符号 $\eta_0$，预先选择一个代数 Hecke 特征 $\Psi_K$，有限导子为上述二处导子、无穷型 $(1,0)$。显式构造如下。对素于二的分式主理想定义
$$
       \Psi_K((\alpha))=\alpha\,\eta_0(\alpha).
$$
因 $\eta_0(-1)=-1$ 且全局单位仅 $\{\pm1\}$，此式与主生成元选择无关。以素于二的理想代表普通理想类群的一个循环直和分解；对第 $i$ 个代表 $\mathfrak a_i$、阶 $h_i$，$\mathfrak a_i^{h_i}=(\alpha_i)$，任取 $\alpha_i\eta_0(\alpha_i)$ 的 $h_i$ 次代数根作为 $\Psi_K(\mathfrak a_i)$。唯一表示一类为各基类的乘积及前述幂关系给全体理想上的乘法特征。其值位于固定数域；$\alpha\equiv1$ 模所选导子时它在主理想取 $\alpha$，从而确是所述无穷型的 Hecke 特征。若某局部导子可降低，弱逼近给一个在其它二处任意接近一、在该处检出被降掉之单位符号的全局 $\alpha$，与主理想公式矛盾。其导子因而恰为所选者。

选兼容第 1 节取向的 $p$ 进嵌入。对每个素于 $2p$ 的理想 $\mathfrak a$，$\Psi_K(\mathfrak a)$ 是此嵌入下的 $p$ 单位：取理想类阶 $h$，$\mathfrak a^h=(\alpha)$，则 $\alpha$ 已是 $p$ 单位。故可约化其理想值。由 (1)，$\lambda'(\mathfrak a)/(\Psi_K(\mathfrak a)\bmod p)$ 在所有素于 $2p$ 的分式主理想上平凡。此商因而经由**普通** $\operatorname{Cl}(K)$：任一理想类皆可用素于 $2p$ 的理想表示，相等两类相差恰是这些主理想。所得有限特征的阶素于 $p$；用固定剩余嵌入将其值提升为同阶单位根，得到普通类群特征 $\xi$。因此
$$
       \lambda'=\overline{\Psi_K\xi}
       \quad\text{于全部 }G_K,\qquad
       \xi\in\operatorname{Hom}(\operatorname{Cl}(K),\mathbf C^\times).
                                                               \tag{6}
$$
两边为相应 Hecke 特征的 $p$ 进实现及约化；在所有远离 $2p$ 的理想上的相等，由类域互反或 Chebotarev 给连续 Galois 特征相等。每个 $K$ 的参考集合大小至多 $h_K$，可在 $p$ 之前选定；$K$ 随原异常对变化。

Hecke–Shimura 的 theta 系列定理给 $\Psi_K\xi$ 对应的 CM 权二新形式 $g$，其准确模级为 $M_2D$，Nebentypus 为 $\varepsilon_K\chi_{-4}$。确实，正奇整数 $n$ 上 $(\Psi_K\xi)((n))/n=\eta_0(n)=\chi_{-4}(n)$；类群特征在主理想平凡。应用的是任意代数系数的 theta 新形式定理，不假定 $g$ 系数有理。[Schütt, Theorem 1.4（Hecke–Shimura）](https://arxiv.org/pdf/math/0511228)

在 $M=\mathbf Q(i)$ 上，这条低导子参考与原表示有直接关系。取 $z^4=d_K$、$z^2=\delta$，置 $\nu(g)=g(z)/z$ 于 $G_M$；$\mu_4\subset M$ 使之为特征。$KM=M(\delta)$，且 $\nu|_{G_{KM}}=\kappa_\delta$。将值借 $p\equiv1\pmod4$ 识入 $\mathbf F_p^\times$。因为 $K\ne M$，限制与二次诱导相容，对 $G_{KM}\subset G_M$ 用张量诱导公式得
$$
       \overline\rho_g|_{G_M}
       \simeq \bar\rho_{F,p}|_{G_M}\otimes\nu
       \quad(\text{在 }\overline{\mathbf F}_p\text{ 上}).         \tag{7}
$$
具体地，两端分别等于 $\operatorname{Ind}_{G_{KM}}^{G_M}(\lambda\kappa_\delta)$ 及 $(\operatorname{Ind}_{G_{KM}}^{G_M}\lambda)\otimes\nu$。这里张量的是 Galois 表示；没有声称任意 $j$ 的椭圆曲线自身存在四次几何扭。这给每个变化 $K$ 一个线性于 $D$ 的 CM 参考层，至今仍无变化判别式或异常素数的绝对上界。
