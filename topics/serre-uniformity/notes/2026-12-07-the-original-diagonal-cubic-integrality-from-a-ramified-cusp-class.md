# 一个真实三挠尖差迫使同三商原点整

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。设 $p>37$，$p\equiv5\bmod24$，$3\parallel p+1$，且 $3\nmid h(\mathbf Q(\sqrt{-3p}))$。设 $E/\mathbf Q$ 为非 CM 原异常曲线，原 $p$ 正规化子商域为 $K=\mathbf Q(\zeta_3)$，$J=j(E)$ 为非立方，且 $K(\sqrt[3]J)$ 与原射影旋转域的唯一三商相同。则
$$
                               J\in\mathbf Z.
$$
更精确地，[真同三商曲线](2026-12-07-a-genuine-rank-zero-gross-quotient-on-the-original-diagonal-cubic-curve.md)上有一份 $K$ 上秩零模商，一对几何尖的差在该商上有精确阶三。这条整性判据不需要原分母过去满足任何高度或固定支撑上界。$h(-3p)$ 指最大整环类数。本文不估计满足该类数条件的素数密度。

## 全部几何分歧及固定部分

用上一稿的 $X=X_G$，$u$ 为 $K$ 上的相对三次甲板生成元，$f:X_K\to Y=X_K/\langle u\rangle$。$Y$ 在 $K$ 上就是有向非裂 Cartan 曲线 $X_{\rm ns}(p)$：在 $K$ 上三水平行列式为一，图的 $p$ 投影为 Cartan，三端交旋转条件只保留循环三覆盖。素于 $3p$ 且在 $K$ 分裂的 Hecke 对应 $T_l$ 保留这一定向描述、与 $u$、$f^*$ 交换。可直接在完整层看：$l$ 同源对两端水平输运并乘 Weil 配对的 $l$ 次幂；此时 $l\equiv1\bmod3$，恢复三配对的矩阵行列式一，在三商中是旋转。$p$ 配对由范数为 $l^{\pm1}$ 的 Cartan 元恢复，同样与旋转交换。两端校正的旋转可在相同三陪集内选取，因为范数一模标量的群对三商仍满。由此商下的对应恰是通常 $Y$ 上的 $T_l$。

$X\to Y$ 在所有尖全歧：$Y$ 的尖宽 $p$，三端的上幺幂三商阶三。有限平面只需看椭圆支点。$1728$ 的几何稳定子阶二不能引入三分歧。$j=0$ 中，真正带射影三稳定子的有向 $p$ 标记恰两枚。真实三阶自同构生成的 $\mathbf F_{p^2}$ 是它唯一的 Cartan 中心化子，选定该代数到预置 Cartan 的同构有两种，彼此反向。其它标记的稳定子平凡。在两枚上，模三真自同构是非平凡幺幂，其三商非零；$p$ 端真三自同构的三商因 $3\parallel p+1$ 非零，且在两个标记上符号相反。因此恰一个有向 $j=0$ 点的稳定子落入图群（该点上不歧），另一个全歧。故所有歧点除尖以外只有一枚 $P_*$，以下把 $P_*$ 也用于其唯一原像。

写 $J_X=\mathrm{Jac}(X_{\bar K})$、$J_Y=\mathrm{Jac}(Y_{\bar K})$、$B=J_X/f^*J_Y$。$f^*$ 是注入：若非零线丛被消去，范数给它三次幂平凡，其相应连通未歧循环三覆盖被 $f$ 平凡化，这与 $f$ 本身有分歧矛盾。在 $B$ 上 $1+u+u^2=0$，$\varpi=1-u$ 是同源且 $\varpi^2=-3u$。对 $\bar K$ 几何点有与上述 $T_l$ 相容的正合段
$$
 0\longrightarrow J_X^u/f^*J_Y
   \longrightarrow B[\varpi]\xrightarrow{\partial}J_Y[3].
$$
具体取 $z\in J_X$ 提升 $b\in B[\varpi]$，则 $uz-z=f^*y$ 与提升无关，求范数给 $3y=0$。这给 $\partial(b)=y$ 及所列核。无需右边满射。

左项由尖差生成。为说明这一点，在不变线丛上选 $\langle u\rangle$ 线性化（原三次合成为常数，可以取三次根校正）。Hilbert 90 给不变亚纯截面，故可用不变除子。非歧轨道和为底曲线点的拉回；以一个歧尖 $c_0$ 为基，$3[c_0]$ 也是拉回，所以每个度零不变类模 $f^*J_Y$ 均是歧点差的和。取一个非零本征函数 $t$ 使 $u^*t=\zeta_3t$（函数域的 Kummer 定理）。其主除子不变，在 $P_*$ 的系数模三非零，因当地参数上 $u$ 的倍率是本原三次根。该关系消去唯一非尖 $[P_*]-[c_0]$；余下仅有尖差。

## 同一个原零秩包上的三进特征

用只含 $l\equiv1\bmod3$ 的上述 Hecke 算子所生成的整代数 $\mathbb T$。在完整有向 Gross 包取最佳、$\varpi$ 稳定的商 $C$。具体可把 $B$ 上真 $g$ 商及其两个 $u$ 平移的联合核取连通分量，再求商。若要在 $\mathbf Q$ 上表述，同时加其二号共轭；在 $K$ 上它们仍在同一规范 CM 有理等型中。故 $C(K)$ 秩零，而 $B\to C$ 的核连通。上一稿给出的两个真非平凡旋转线及模商保证 $C\ne0$。$\varpi$ 在该连通核上仍为同源，故
$$
                              B[\varpi]\twoheadrightarrow C[\varpi].
$$
这是整三挠的满射，不能以一个带三分母的同源分解代替。

固定一处模三嵌入与模 $p$ 四次 Dirichlet 角色 $\alpha$。记 $M=\mathbf Q(\sqrt{-3p})$，$\psi$ 为规范 CM 角色。对素于 $3p$ 的主元 $\gamma$，模三的剩余在 $\mathbf F_3^\times$，所以 $\gamma(\gamma/3)=1$；又 $N\gamma$ 在 $p$ 的剩余为 $\gamma_p^2$。于是
$$
                         \bar\psi((\gamma))=\bar\alpha(N\gamma).
$$
两者的比经 $\mathrm{Cl}(M)$，其模三值的逆有复类群角色的 Teichmüller 提升 $\nu$。规范族全共轭保证 $g_{\psi\nu}$ 属于上述同一有理包，其模三 Galois 半单化为
$$
                    \bar\alpha\oplus \bar\alpha^{-1}\bar\chi_{-3}.
$$
这是因 $M$ 的二号为 $\alpha^2\chi_{-3}$。令 $\mathfrak m$ 为在 $\mathbb T$ 上只取分裂 $l$ 的该剩余极大理想（或先在有限剩余域扩标量）。$C[\varpi]_{\mathfrak m}\ne0$：特征零对应的 $3$ 进 Tate 格在 $\mathfrak m$ 的分量非零；因 $\varpi^2=-3u$，其模 $\varpi$ 不可能零。$\varpi$ 同源把此格模 $\varpi$ 识别为 $C[\varpi]$。若全部尖差在 $C$ 中为零，上节正合段表明 $J_Y[3]_{\mathfrak m}\ne0$：此时 $C[\varpi]$ 是 $\partial(B[\varpi])$ 的商。

## 模三旧谱的唯一候选与一个非零常数

上面的后果会给 $Y$ 的特征零权二形式 $F$，在某个三进素位具有
$$
                    a_l(F)\equiv\alpha(l)+\alpha(l)^{-1}
                 \quad(l\equiv1\bmod3,\quad l\nmid 3p).
$$
确实 $\mathbb T$ 在 $T_3J_Y$ 上有限且无 $\mathbf Z_3$ 挠，非零剩余支撑至少在一条特征零本征支上。由 [Chen–Edixhoven 的有向 Cartan 同源](https://arxiv.org/abs/alg-geom/9604008)，$F$ 可取平凡中心角色、水平整除 $p^2$ 的规范新形式。这里只借素于 $3p$ 的 Hecke 相容和特征零提取，不把 Chen 同源的度数假为素于三。

在 $G_K$ 上，Chebotarev 与 Brauer–Nesbitt 把这个迹等式给成 $\bar\rho_F^{ss}|_{G_K}=\alpha\oplus\alpha^{-1}$。两角在 $I_p$ 不同且均来自有理 Dirichlet 角；$[G_{\mathbf Q}:G_K]=2$ 素于三，Clifford 理论或对两不同特征线的保持说明全 $\mathbf Q$ 的两成分分别只可再乘 $1$ 或 $\chi_{-3}$。行列式为 $\chi_{-3}$，故对一个 $\beta\in\{\alpha,\alpha^{-1}\}$ 全部良素有
$$
                      a_l(F)\equiv\beta(l)+l\beta(l)^{-1}.
$$
$E_2^{\beta,\beta^{-1}}$ 是水平 $p^2$、规范首系数一、无穷尖常数零的权二 Eisenstein 形式。把 $F$ 作 $p$-depletion，仍是水平为 $p$ 幂且素于三的尖形式：若局部 Euler 逆多项式为 $1-a_pX+cX^2$，用 $F(z)-a_pF(pz)+cF(p^2z)$ 即可。$E_2^{\beta,\beta^{-1}}$ 已无 $p$ 倍频率。故模三两者之差在无穷尖只含三倍频率（好素上的高幂由相同 Hecke 递推给出）。

在素于三的足够细完整层比较权二截面。两者均三整，由连通好模型及 $q$ 展开原理。将差除以权二 Hasse 不变量，其展开为 $1$，故所得函数的微分为零，即是函数域中的立方。Hasse 的零点全为简单零点，这里也能从 Legendre 模型的 Hasse 多项式 $1+\lambda$ 直接看；细层在椭圆栈上 étale。故该函数至多简单极点，而立方的极点阶为三倍，只能为常数。两形式在无穷尖的常数都是零，故常数为零。由此 Eisenstein 形式在所有尖的约化都必须为零。

在 $1/p$ 尖恰相反。[Billerey–Menares，§1.4 命题4 与 §1.5 的权二证明](https://arxiv.org/pdf/1604.01173) 取 $M=1$、$c_1=c_2=c_0=p$、$\gamma=\left(\begin{smallmatrix}1&0\\p&1\end{smallmatrix}\right)$。该尖常数等于根单位乘 Gauss 和之比乘 $B_{2,\chi_p}/4$，Euler 余因子为一，$\chi_p=(\cdot/p)$。Gauss 和的素因子均在 $p$ 上，故其余乘子全是三进单位。增高素于三的水平不改变这一非零常数的判别。

最后 $B_{2,\chi_p}=p^{-1}\sum_{a=1}^{p-1}a^2\chi_p(a)$，因 $\chi_p$ 非平凡且为偶。$\chi_p(3)=-1$ 给
$$
 B_{2,\chi_p}\equiv p^{-1}\sum_{1\le a\le p/3}\chi_p(a)
                   =h(-3p)/(2p)\pmod3 .
$$
最后的整数等式可直接用奇基本判别式类数公式。将 $-\frac1{3p}\sum_{n\bmod3p}n\chi_{-3}(n)\chi_p(n)$ 按 $n=a+kp$、$0\le k<3$ 求和，$p\equiv2\bmod3$ 给 $h(-3p)=\sum_{a\equiv1(3)}\chi_p(a)$；其余两类由 $a\mapsto p-a$ 成对，三倍数一类的和为 $-\sum_{a\le p/3}\chi_p(a)$。按假设此尖常数非零。矛盾证明 $C$ 上至少一对尖有非零差，精确阶三。

## 同一个有理原点

$X$ 的尖是一个有理 Galois 轨，详见[尖与统一分母估计](2026-12-07-the-cyclotomic-whittaker-integer-at-an-original-diagonal-cubic-cusp.md)。可在 $\mathbf Q$ 上取上述共同 $u$ 稳定最优商：全 Galois 共轭的 $g$ 轨原已定义于 $\mathbf Q$，$u^\sigma=u^{\pm1}$ 使三份核之交的连通分量稳定。若 $J$ 有原分母素 $q$，点 $x$ 与相应几何尖 $c$ 在未歧良约化扩张的模 $q$ 纤维相遇，$q>p+1$。$[x]-[c]$ 在 $C$ 的像为挠，因为尖差为挠、某个倍数落在 $C(\mathbf Q)$ 且此群秩零。它又在未歧的良约化形式群中，只能为零。对所有 $\sigma\in G_\mathbf Q$ 共轭，$[c]-[\sigma c]$ 的像也全零，与严格非零的尖差相矛盾。故 $J$ 为整数。这条证明没有依赖尖处第一微分在每个 $q$ 均为单位。
