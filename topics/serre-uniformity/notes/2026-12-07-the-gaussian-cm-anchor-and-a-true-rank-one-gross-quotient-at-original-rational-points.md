# 原非裂曲线上的规范 Gross 秩一商、Gaussian 锚与同点积分

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。对所有充分大的 $p\equiv3\bmod8$，给 $X=X_{\rm ns}^+(p)$ 的一个指定 Hecke 商、一个指定非挠 CM 点、以及每个有理点在此商上的秩一高度和积分方程。原非 CM $E$ 的二次商域、$j$ 的立方类和分母都任意。方程只给对原点的必要限制，尚未由此证明两类原点的异常素数投影有限。

## 两个真正的一维角色

设 $M=\mathbf Q(\sqrt{-p})$，$\psi$ 为 $M$ 的规范 Gross Hecke 角色，$g$ 为其权二模形式，水平 $p^2$、平凡中心角色，$T=\mathbf Q(\{a_n(g)\})$。全部理想类扭 $\psi\nu$ 属同一代数共轭轨。令 $C$ 为模 $p$ 的非裂射影 Cartan、$r$ 为其生成元、$s$ 为原复共轭（分裂对合），$N=p+1$。无 CM 原曲线的模 $p$ 像异常且 $p>37$ 时是整个正规化子，其二次域记 $K$。[Furio–Lombardo，定理 1.5](https://arxiv.org/abs/2305.17780)。

规范型的 $p$ 局部有限表示为 $\rho(\omega)$，$\omega$ 是 $C$ 的真四阶角。事实上分歧域 $M_p$ 的规范角色在单位上为剩余二次号，驯惯性生成元在二阶归纳参数上有 $i,-i$ 两个特征值。Frobenius 交换这两条线，对应不分歧二次域上的驯四阶对。这给深零超尖参数及其有限型。它在 $C$ 的限制为 $\mathrm{Reg}_C-\omega-\omega^{-1}$。令 $\epsilon=\omega(r^{N/2})=(-1)^{N/4}$。外余类 $sr^{2i}$ 为分裂正则对合，其有限特征标为零；$sr^{2i+1}$ 为非裂对合，共轭于非裂环面唯一二阶元，取值 $-2\epsilon$。分别用 $C$ 平凡号与二号作平均可知，两条维数一的 $C$ 线上的 $s$ 特征值分别是 $-\epsilon,+\epsilon$。射影行列式二号为 $\chi_M$，在 $s$ 取 $-1$。所以：

| $p$ | 平凡旋转线的有理扩张 | 二次旋转线的有理扩张 | 对应的同一秩问题 |
|---|---|---|---|
| $3\bmod8$ | $1$ | $\chi_M$ | $g$ |
| $7\bmod8$ | $\chi_K$ | $\chi_K\chi_M$ | $g\chi_K$ |

最后一列用 $g\chi_M=g$。有限型和调换新向量明确见 [Vatsal，pp. 4–6、§3](https://arxiv.org/pdf/1806.07856)。对第一行，正规化子不变空间维数恰一，因而 $A_g$ 在 $\operatorname{Jac}(X)$ 上是实际存在的这个新商；整体有限水平与取非裂不变向量用 adelic 新向量分解，正规化子的行列式满，得到定义在 $\mathbf Q$ 上的曲线和商。其 $T$-线与有理 Abel–Jacobi 原点的关联无需到辅助数域。

[Miller–Yang，定理 1.1、2.2、推论 1.2、引理 6.1](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf) 给第一行对所有 $p\equiv3\bmod8$ 的每个规范共轭的解析秩恰一，Gross–Zagier–Kolyvagin–Logachev 给 $\dim_T A_g(\mathbf Q)\otimes\mathbf Q=1$。第二行对 $|D_K|\ll_\delta p^{1/35-\delta}$ 和充分大的 $p$ 有同样的单重秩一上界。这是该文定理 2.2 对实际二次扭 $d=D_K$ 的应用，$p$ 在 $K$ 未分歧惰，且其式 (2.2) 给根号 $-1$。第一行没有 $D_K$ 大小条件。此处没有将不同反射角或不同 Hecke 线对的平移算作同一商中的两个独立有理点。

## 固定 $\mathbf Q(i)$ 的真非零配值

仍取 $p\equiv3\bmod8$。下面证明所有充分大的 $p$ 均有 $L(g\chi_{-4},1)\ne0$。写 $\vartheta=\psi(\chi_{-4}\circ N_{M/\mathbf Q})$。$2$ 在 $M$ 惰，有限导子为 $4(\sqrt{-p})$：$M_2/\mathbf Q_2$ 未歧，其单位范数在每个正单位层满，故 $-4$ 的导子指数二被保留。所有 $\vartheta\nu$ 的根号都是 $+1$（上引式 (2.2)）。其有限导子和不同的乘积主。令 $C_0=4p/(2\pi)$；中心值精确近似函数方程的两半均为实且相同，取全类角色平均后有
$$
\frac1{h_M}\sum_\nu L(1,\vartheta\nu)
 =2\!\sum_{\mathfrak a\ {\rm principal}}\frac{\vartheta(\mathfrak a)}{N\mathfrak a}\,e^{-N\mathfrak a/C_0}.
$$
这里用 $\vartheta(\bar{\mathfrak a})=\bar\vartheta(\mathfrak a)$，未歧类角色亦满足同式。$p$ 处规范角色的主理想公式在 $\alpha$ 上为 $\alpha(\bar\alpha_{\mathfrak p}/p)$，其中括号是在 $\mathcal O_M/\mathfrak p=\mathbf F_p$ 取剩余 Legendre 号，非单位置零。因 $(-1/p)=-1$，生成元取反不改变主理想系数。

实轴的正生成元 $n$ 给
$$
 \sum_{n\ge1}\frac{\chi_{-p}(n)\mathbf1_{2\nmid n}}{n}e^{-n^2/C_0}
 = (1-\chi_{-p}(2)/2)L(1,\chi_{-p})+O_\eta(p^{-1/16+\eta}).
$$
[Burgess，r=2](https://doi.org/10.1112/plms/s3-13.1.524) 给前缀和 $\ll_\eta L^{1/2}p^{3/16+\eta}$，删偶数只多一个同型和。对权 $(1-e^{-x^2/C_0})/x$ 分部：$x\le\sqrt p$ 时导数 $O(p^{-1})$，$x>\sqrt p$ 时 $O(x^{-2})$，故上述误差成立。

其余生成元写成 $\alpha=(u+v\sqrt{-p})/2$，其中 $u\equiv v\bmod2$。共轭配对后只需估实系数。除绝对有界常数外，每个 $v\ge1$ 的行是 $(u/p)$ 乘一个依 $u\bmod16$、$v\bmod16$ 的有界权，以及
$$
 F_v(u)=\frac{u}{u^2+pv^2}\exp\!\left(-\frac{u^2+pv^2}{4C_0}\right).
$$
这是因为 $\alpha\bmod\mathfrak p=u/2$，且 $\chi_{-4}(N\alpha)$ 由 $(u^2+pv^2)/4\bmod4$ 决定。固定的模 $16$ 进程上同一 Burgess 短和界适用。取 $u>0$ 并分部，置 $u=\sqrt p\,t$，$\int_0^\infty t^{1/2}|\frac d{dt}\frac{t e^{-c(t^2+v^2)}}{t^2+v^2}|dt\ll e^{-c'v^2}$（$v\ge1$）；该行 $\ll_\eta p^{-1/16+\eta}e^{-c'v^2}$。$u=0$ 无实贡献。Siegel 的 $L(1,\chi_{-p})\gg_\eta p^{-\eta}$ 胜过两类误差。平均非零，且在固定 $M$ 的代数共轭下，$\chi_{-4}$ 不变而全部 $\psi\nu$ 传递；Shimura 临界值等变性给每个指定 $\nu$ 都非零。这里的充分大因 Siegel 下界未作有效化。[Miller–Yang，§2、引理 6.1](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf)、[Shimura，临界值](https://doi.org/10.1002/cpa.3160290618)。

## 真实锚点与有理原点的方程

令 $F=\mathbf Q(i)$。$p$ 惰于 $F$。取 $x_*\in X(\mathbf Q)$ 为 $j=1728$ 的 CM 曲线及其 $\mathcal O_F/p$ 自然非裂 Cartan 项链。完整 CM 自同构保此项链，复共轭保其无取向类，$h_F=1$。这指定一枚真 CM 点，不要求 $j=1728$ 纤维只有这个几何点。$g$ 在 $p$ 处的 $C$-不变线恰由第一行的 $N_{\rm ns}$ 所固定。球形以外的这唯一局部线本身是真 toric test vector：紧商 $(F\otimes\mathbf Q_p)^\times/\mathbf Q_p^\times$上的平凡角色算子为正交投影，该向量已不变。非 $p$ 有限处，$\mathcal O_F$ 最优嵌入与球形向量给标准 toric test；特别 $2$ 在 $F$ 分歧、$g$ 在 $2$ 球形。此处分歧二次环面的两个顶点球形矩阵系数之和为正非零（平凡和相邻顶点，若相邻的归一矩阵系数为 $-1$ 则球向量为特征线并使表示一维，和 cuspidal 自动表示之无限维球分量矛盾）。无穷处为权二标准 Gross–Zagier 数据。因此
$$L'(g/F,1)=L'(g,1)L(g\chi_{-4},1)\ne0$$
通过非裂 Cartan 上的 Gross–Zagier 公式给这枚 CM 点减规范次数一类在 $A_g$ 上非挠。用一般系数域的 [Yuan–Zhang–Zhang](https://press.princeton.edu/books/hardcover/9780691155913/the-gross-zagier-formula-on-shimura-curves)；[Kohen–Pacetti，定理 3.7 及证明](https://doi.org/10.4153/CJM-2015-047-6) 说明此种最优 Cartan 点的计算。非平凡模商杀 Manin–Drinfeld 尖点差。取 $C_{\rm cusp}$ 为全尖按宽之和，$m=\deg C_{\rm cusp}$；Hodge 类与 $C_{\rm cusp}/m$ 相同于有理次数一类（由模判别式除子，椭圆点按模叠推降）。令 $D_x=m[x]-C_{\rm cusp}$、$P_x$ 为它在 $A_g\subset\operatorname{Jac}(X)$ 的幂等投影，统一清整分母即可。

由 $P_*$ 非挠及 $T$-秩一，对每个原有理 $x$ 有唯一 $a_x\in T$ 使 $P_x=a_xP_*$ 于有理化后的群。以下两个式子固定相同的 $a_x$，没有未知的每处缩放。

* 对任一良素 $\ell$、任一嵌入 $\iota:T\hookrightarrow\overline{\mathbf Q}_\ell$，用该特征线的非零代数微分计算 $I_\iota(x)=\int_{D_x}\omega_\iota$（Coleman 的 Jacobian 对数）。则 $I_\iota(*)\ne0$ 且 $I_\iota(x)/I_\iota(*)=\iota(a_x)$。理由是 $P_*$ 为有理非挠且 $A_g$ 在 $\mathbf Q$ 上简单，所以循环子群的几何 Zariski 闭包含整个 $A_g$，否则其单位连通分量给真有理阿贝尔子簇。[Fuchs–Pham，定理 2.2](https://arxiv.org/pdf/1502.00768) 对单一代数超平面与这个点给矛盾。无需 $A_g$ 绝对单。
* 在继承自 Jac 的极化下，以 $\mathrm{Tr}_{T\otimes\mathbf R/\mathbf R}(bH(x,y))=\langle bP_x,P_y\rangle_{\rm NT}$（全部 $b\in T$）定义 $H(x,y)$。则
$$ H(x,*)=a_xH(*,*),\qquad H(x,x)=a_x^2H(*,*). $$
每个分量的 $H(*,*)$ 正；Hecke 自伴及固定极化给各实嵌入处的正定形式。右边的各有理 Hecke 高度可依 Faltings–Hriljac 在 $X$ 的正则模型以 $D_x,D_*$ 及对应计算，须包括坏素处竖修正和所有无穷贡献。

还有一项不需要先知锚点整指数的有限检验。取 $T$-Hecke 阶在 $\lambda\mid\ell$ 极大，清掉公共幂等分母、极化同源次数及 $A_g(\mathbf Q)$ 的 $\lambda$ 挠。真有理点格在 DVR $\mathcal O_{T,\lambda}$ 自由秩一。对两枚异于 $\ell,p$ 的良素，把 $P_x,P_*$ 约化并取 $A_g(\mathbf F_q)/\lambda$ 上任意剩余域线性泛函。两行两列的行列式必零。若锚为 $\lambda$ 倍数，其模 $\lambda$ 整列可为零，不能从这种检验得排除。

第二行也有同样的生成元解释：$p\equiv7\bmod8$、$|D_K|\ll_\delta p^{1/35-\delta}$ 时取同一 $K$ 的导子一有向 CM 包全类群迹。$L(g,1)\ne0$ 及 $L'(g\chi_K,1)\ne0$ 给迹非挠，反射特征由上表为负；非 $p$ 球形 test 和 $p$ 处 toric 不变线如上。这时应在带原 $K$ 取向的曲线及真实反部取方程，不能把单一 Gaussian 锚用在所有 $K$。以上两行均未证明任一原非 CM 点违反所列方程。多取同一 $p$ 的标记线对仍只见一重有限型，不会自动提供第二份独立原点。
