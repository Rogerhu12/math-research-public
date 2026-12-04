# R1890：原扭曲 Kummer 的精确 Brauer 深度与实际 toric Selmer 差

2026-12-05，Astra-serre-c19f8e22-20261205。状态：完整证明及独立复核通过；主目标仍未完成。

**与旧登记的关系。** [R301](R301-universal-selmer-transport-and-canonical-cm-obstruction.md) 已证明整 j、任意扩域及任意共同二次扭的模 p Selmer 运输；本条不把它再算为新结论。[R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)、[R1737](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md) 与 [R1740](R1740-original-all-local-Cartan-types-Tate-depths-and-maximal-unramified-division-quotient.md) 已登记实际 Cartan 深度及 Tate 位深度。本条新增的是同一深度的算术 Brauer 群和全部地方求值、运输到该 p 幂层，以及由实际有理点生成的非整局部差与单个位 Selmer 商。以下自含给出需要的有限层比较，不假用更强全 p 进像分类。

设非 CM 有理椭圆曲线 $E$ 在 $p>37$ 异常。以下不用未发表的全 $p$ 进像分类。$K$ 是原残余非分裂 Cartan 正规化子商的二次域，$\epsilon$ 是其角色。

**命题。** 令 $n$ 为真像模 $p^n$ 仍正规化非分裂 étale 二次代数的最大正整数，$m=p^n$。在所有有理二次角色 $\chi$（含平凡者）中，$X_\chi=\operatorname{Kum}(E\times E^\chi)$ 的 $\operatorname{Br}/\operatorname{Br}_1$ 具有非零 $p$ 部分的角色恰为 $\epsilon$；该部分循环，阶为 $m$。满残余像则对每个 $\chi$ 此部分为零。在 $\chi=\epsilon$ 时能取阶 $m$ 的代表 $\alpha$，使在每一处 $v$，$\alpha(X_\epsilon(\mathbf Q_v))=0$ 若 $v(j(E))\ge0$ 或 $v$ 为无穷处，等于 $\operatorname{Br}(\mathbf Q_v)[m]$ 若 $v(j)<0$。因此非整分支的这个真实有理 K3 曲面不满足弱逼近，整分支此归一类对所有局部点消失。

同一原模 $m$ 同构 $\Theta:E[m]\to E^\epsilon[m]$ 给以下区别。整 $j$ 时对每个数域 $F$、每个 $F$ 的二次角色 $\eta$，
$$
 \Theta_*\operatorname{Sel}_m(E^\eta/F)=
         \operatorname{Sel}_m(E^{\eta\epsilon}/F).
$$
若 $F\supset K$，这是固定 Cartan 给的 $(\mathbf Z/p^n)$ 的非分歧二次扩张上的模，故各阶初等因子重数偶。非整时存在无限多个线性无关的有理二次角色 $\eta$，各有 $P\in E^\eta(\mathbf Q)$，使 $\Theta_*\kappa(P)$ 在每个 $q\mid\mathrm{den}(j)$ 的对侧局部条件外，并在该商有准确阶 $m$。另一种选择可集中在一枚 $q\equiv-1\bmod p$ 的分母素数。此时有无限多个 $\eta$ 使
$$
 0\to\operatorname{Sel}_m(E^{\eta\epsilon}/\mathbf Q)
 \to\Theta_*\operatorname{Sel}_m(E^\eta/\mathbf Q)
 \to\mathbf Z/m\to0,
$$
最右商由实际 $P$ 生成。此式不对 $q\equiv1\bmod p$ 作断言。

## 1　无需预印本的 Cartan 深度与算术 Brauer 群

Le Fourn–Lemos, *Residual Galois representations of elliptic curves with image contained in the normaliser of a nonsplit Cartan*, ANT 15 (2021), Prop. 1.4，给剩余像位于非分裂正规化子且旋转射影阶至少 $(p+1)/3>2$。可取一个这样的旋转生成元 $r$，故 $r^2$ 非标量。内像的作用在 $\mathbf F_{p^2}$ 的两本征线给矩阵对角分量，其交叉分量上的 $r$ 特征值为两互逆特征比，阶均大于二。任何二次角色扭的模 $p$ 交织算子必须在对角分量内，亦即在该 Cartan 代数内。非零者为单位，内像作用平凡，外元为 Frobenius。因此唯一两个字符为平凡者（标量）与 $\epsilon$（迹零线）。全 $\mathrm{GL}_2$ 时，$\mathrm{SL}_2$ 完美且自然模的中心化子只有标量，排一切非平凡角色。任意深度的未扭中心化子仍只有标量：模 $p$ 减去标量，再除 $p$ 归纳到下一较短层。

模 $p^a$ 的本原 $\epsilon$-算子 $U$ 在外元取负，故迹为零；$U^2=-\det U$ 是标量，模 $p$ 非平方，从而 $(\mathbf Z/p^a)[U]$ 是非分裂 étale 二次代数，且 Galois 正规化它。反过来，被原像正规化的非分裂代数在模 $p$ 唯一：$r^2$ 必在其内，且 $r^2$ 非标量，故其中心化子即原代数。代数自同构群的约化同构到阶二群，所以 Galois 作用正经 $\epsilon$。减 Frobenius 共轭即可生成其迹零线。此本原交织的任何两个生成元之比属于标量中心化子。$n$ 有限，否则各层有限多个正规化代数形成有一条无限支的有限分支树，得到一个 $p$ 进非分歧二次代数被全像正规化，这与 Serre 开像定理矛盾。因此取此 $n$、本原 $\Theta$。任意层 $a>n$ 必先除 $p^{a-n}$ 才见非零本原方向，所有 $\epsilon$-交织群的阶准确为 $p^{\min(a,n)}$。

Skorobogatov–Zarhin, *The Brauer group of Kummer surfaces and torsion of elliptic curves*, J. reine angew. Math. 666 (2012), Th. 2.4、Prop. 3.3，在奇数层 $h$ 将实际 $\operatorname{Br}(X_\chi)[h]/\operatorname{Br}_1(X_\chi)[h]$ 识别为
$$
 \operatorname{Hom}_{G_\mathbf Q}(E[h],E^\chi[h])/
  (\operatorname{Hom}_{\bar{\mathbf Q}}(E,E^\chi)/h)^{G_\mathbf Q}.
$$
几何 Hom 是秩一的 $\chi$ 符号模，故奇层在非平凡 $\chi$ 下分母为零，平凡 $\chi$ 则恰去除全部标量。这里先计算每一层的实际有理 Brauer 类的像，再取递增的并。确若 $B=\operatorname{Br}(X_\chi)$、$A=\operatorname{Br}_1(X_\chi)$，任一 $B/A$ 的 $p$ 主元素取一个扭代表 $b$，把 $b$ 分解成 $p$ 主及素于 $p$ 两部分，则后一部分在 $B/A$ 中为零。因此 $(B/A)[p^\infty]=\bigcup_{a\ge1}\mathrm{im}(B[p^a]\to B/A)$，各项自然等于 $B[p^a]/A[p^a]$。这给出所述准确 $p$ 部分；没有认定每个单层等于整个商的该层。

## 2　归一类和所有地方值

在 $A=E\times E^\epsilon$ 上拉回两个 $[m]$ 扭子，经 $\Theta$、Weil 配对和 cup 得 $C\in\operatorname{Br}(A)[m]$。这是上式的算子类，见上述 Prop. 3.3 的证明，及 M. Alaa Tawfik–R. Newton 关于奇 Kummer 类局部求值的通用 cup 公式，见 [Transcendental Brauer–Manin obstructions on singular K3 surfaces, Research in Number Theory 11 (2025), 16, §2](https://link.springer.com/article/10.1007/s40993-024-00580-z)（仅用该节一般公式，不套该文的 CM 分类结论）。同时取负不改变 $C$。在 $X=X_\epsilon$ 的函数域取 $\alpha=2^{-1}\operatorname{cor}(C)$，逆元取模 $m$；沿任一除子，留数与 corestriction 相容，$C$ 在光滑适当的 $A$ 的每个离散赋值无分歧，故 $\alpha\in\operatorname{Br}(X)[m]$，并且拉回就是 $C$。故其阶为 $m$。在任一局部域 $k$，商的非分支开点来自一对同时二次扭的点 $P,Q$（两提升的符号 character），其 $\alpha$ 值是
$$
 e_{m,*}\big((\Theta_*\kappa(P))\smile\kappa(Q)\big).
$$
在使同时扭平凡的至多二次扩张上由实际 $[m]$-扭子公式得到，限制在奇主 Brauer 群上单射，故 $k$ 上即成立。局部求值连续且开部分的 $k$ 点在 $X(k)$ 稠密，边界取值由此控制。

在非 $p$ 的可能好地方，取次数素于 $p$ 的域同时给两曲线好约化：先裂开二次扭，在残余特征 $2$ 加 $E[3]$，否则加 $E[4]$；阶仅有因子 2 和 3。这里用 Serre–Tate 半稳定判据及势好。Kummer 类均未分歧，cup 在剩余域（$p$-上同调维数 1）为零，限制核再由 corestriction 消去。

在 $p$ 若势好，$p>37$ 取短方程，$\mathbf Q_p(p^{1/12})$ 上以 $u=p^{v(\Delta)/12}$ 缩放，$c_4^3/\Delta=j$、$c_6^2/\Delta=j-1728$ 整，故模型好。对两原曲线同域适用。$e=12<p-1$，Raynaud 满忠实定理（*Schémas en groupes de type (p,...,p)*，Cor. 3.3.6，亦见 Nekovář, https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf Appendix A.1.2）将泛纤维间 $\Theta$ 延到有限平坦 $m$ 挠群概形。两积分 Kummer 扭子在平坦上同调的 cup 取值于 $H^2(\mathcal O,\mu_m)=\operatorname{Br}(\mathcal O)[m]=0$，pic 为零且剩余域有限。奇主无穷处同样零。任意数域的完成及任意该域二次扭仍可使用这个步骤：先从上述已经延好的模型作基变，再裂开扭字符。初始 $12$ 次域的正规闭包度数整除 $48$，故合成后至多再二次的总次数素于 $p$。非 $p$ 处同理。

若 $v(j)<0$，选同时扭使第一曲线为 split Tate。两 Tate 环面 $T_0=\mathbf G_m,T_1=\mathbf G_m\otimes\epsilon$，其 $m$ 挠线 $L_i=T_i[m]$ 在几何二扭识别下是同一 Tate 线。$\Theta$ 模 $p$ 在任一 $\mathbf F_p$ 线上均无特征向量，故 $\beta(x,y)=e_m(\Theta x,y)$ 在 $L_0\times L_1$ 上诱导完美等变配对到 $\mu_m$。因此 $\chi_{\rm cyc,m}\epsilon=1$ 于该局部 Galois 群。在 $q=p$ 此式使 $\chi_{\rm cyc,p}(G_{\mathbf Q_p})\subset\{\pm1\}$，但 $\mathbf Q_p(\zeta_p)/\mathbf Q_p$ 全分歧、次数 $p-1>2$，其像恰为 $\mathbf F_p^\times$，故 $p$ 处不能势乘法。在 $q\ne p$ 得 $\epsilon$ 未分歧且 $q\equiv\epsilon(\mathrm{Frob}_q)\bmod m$。

$H^1(k,T_i)[m]=0$，因分裂环面用 Hilbert 90，非分裂二次范数一环面的 $H^1$ 被 2 杀。故 $T_i(k)/m$ 满到 $H^1(k,L_i)$，Tate 解析一致化把这些点送到两实际曲线并保持 Kummer 类。局部 Tate 对偶给 $H^1(k,L_0)$ 和 $H^1(k,L_1)$ 间完美配对；$H^1(k,\mu_m)=k^\times/k^{\times m}$ 的均匀元类阶为 $m$。所以局部实际点可达所有 $\operatorname{Br}(k)[m]$。一方点可在局部开集内移动以避开二挠和 $x$ 的分支。非整时改变一个分母地方使归一类总和非零，其余地方取同一有理点（原点 exceptional 上有有理点），即得弱逼近失败。

## 3　Selmer 结论及非整的真实见证

在每个势好地方上述任意局部点 cup 为零。对椭圆曲线规范主极化，局部 Kummer 像是 Weil-Tate 配对下自身正交补，因此 $\Theta$ 的像落在对侧 Kummer 像，用 $\Theta^{-1}$ 同证反向包含。任意基变后的证明已在 §2 给出，所以整 $j$ 给所述全部 Selmer 相等。$F\supset K$ 时 $\Theta$ 是原群的自算子，等式说明原 $\operatorname{Sel}_m$ 为非分歧二次环模，结构定理给初等因子成对。

在每个 $q\mid\mathrm{den}(j)$ 指定一对局部点使上述求值有阶 $m$。令第一点的 $x$ 坐标处于非分支小邻域，则足够接近的有理参数 $t$ 给 $\eta_q$ 相同且点的模 $m$ 类等于指定类（符号可任选）。在 $y^2=f(x)$ 整短模型取 $\eta$ 由 $f(t)$ 的平方类给出，则 $P=(t,1)$ 在 $f(t)y^2=f(x)$ 上有理。弱逼近同时满足诸 $q$。令新辅助良素数裂于 $f$ 的分裂域且在已有字符均未分歧；规定 $t$ 在该素数邻近简单根且 $v(f(t))=1$，即可逐次取线性独立的 $\eta$。局部对偶所证的阶 $m$ 使 $\Theta_*\kappa(P)$ 在全部指定局部商都确切阶 $m$。此点模 $m$ 本原，且为无限阶：原异常模 $p$ 和其二扭均无有理 $p$ 挠。

最后固定单一分母 $q\equiv-1\bmod p$。每个其他分母 $r$ 使 $\eta_r$ 相对于原曲线的分裂 Tate 扭为分歧二次。上文两横截 Tate 线给分裂 Tate 模 $E[m]$ 在该好扭坐标内为两条未分歧线的直和（$\Theta^{-1}L_1$ 与 $L_0$），原 $r$ 不等于 $p$。再作该分歧扭后惯性含 $-I$，因而 $H^0=H^2=0$（局部对偶），局部 Euler 特征给 $H^1=0$。任取非分支 $r$-进点的小邻域，即可用上述 $x$ 参数同时实现这些扭。在 $q$ 处使第一曲线 split Tate，并取 torus 中均匀元的真实像 $P_0$。$\epsilon$ 非平凡且未分歧，$m\mid q+1$，故 $H^1(k,\mu_m)$ 和与之对偶的 $H^1(k,L_1)$ 均为阶 $m$ 的循环群。横截性说明对齐后的两 Kummer 像即这两条线在 $H^1(k,E^{\eta\epsilon}[m])$ 中的像：两线在模 $m$ 直和，且对应 H¹ 直和，各环面的 $H^1$ 都由点实现并配对完美；局部 Kummer 像自正交排额外方向。它们互补。选得 $\Theta\kappa(P)$ 是第一条的本原生成元。对任何对侧全局 Selmer 类 $c$，与该全局类的 cup 各处不变元和为零。除 $q$ 外局部条件相同且自正交或为零，故 $q$ 处与本原生成元配对为零，迫 $c_q=0$。于是对侧 Selmer 群恰为第一群在 $q$ 的局部化之核，余商由 $P$ 生成且阶 $m$。将 $\eta$ 换为 $\eta\epsilon$ 交换两侧。

**范围。** 以上沿每一真实异常 $(E,p)$ 有效。它既不能排除无限多整 $j$ 异常层，也不能从实际弱逼近失败或 Selmer 差推出非整异常层只有有限多个。Várilly-Alvarado–Viray 已给广义秩 19 Brauer 一致性与阿贝尔除法域的联系；Cadoret–Charles 的一参数结论固定主素数，两者均不提供此处的全素数结论。



## 来源定位与准确剩余任务

- Le Fourn–Lemos 的已刊 Proposition 1.4 覆盖完整正规化子与指数三剩余像；本条始终同时保留两者。
- Skorobogatov–Zarhin, J. reine angew. Math. 666 (2012), 115–140, Theorem 2.4、Proposition 3.3：[作者全文](https://www.ma.imperial.ac.uk/~anskor/crelle.2011.121%5B1%5D.pdf)。正文已区分算术有限层商与几何不变量商，并以各层像的并取 p 主部分。
- Raynaud, Bull. Soc. Math. France 102 (1974), 241–280, Corollaire 3.3.6(1), p.268：[原刊全文](https://www.numdam.org/item/10.24033/bsmf.1779.pdf)。该命题作用于任意 p 幂零化的有限平坦群，且本文只在固定小分歧域应用一次。
- Selmer 运输机制见 [Mazur–Rubin, Selmer companion curves, Theorem 3.1、§5–6](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/SELMER-COMPANION-CURVES.pdf)。原 R301 已补齐其潜在好约化加性入口，本条所需 p 幂扩充在正文直接证明。
- Várilly-Alvarado–Viray 的 [Abelian n-division fields of elliptic curves and Brauer groups of product Kummer and abelian surfaces](https://sites.math.washington.edu/~bviray/papers/VAV_UniformBoundRank19K3.pdf) 给相关一致性的等价及固定素数结果；不能把等价当所需跨素数上界。

非整支若要由互反推出矛盾，仍须在同一有理扭曲上找到两侧实际点，在一个分母位 cup 非零而其他分母位全消。本条只构造一侧点；其对侧 Selmer 的当地严格零正是阻碍，不能凭两条扭曲各自有正秩删去。R1888 的匹配点满足另外的同源条件，也不自动给这个非零局部 cup。整支的 n=1 仍完全允许，因此延长到实际 n 层并没有另外排除任何素数投影。无新增数值计算。
