# 原 Eisenstein 四阶商、Gross 中央值与 $p^2$ 中间纤维的零投影

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。令 $p>37$、$p\equiv23\bmod24$，$E/\mathbf Q$ 非 CM，原模 $p$ 像为非裂正规化子，商域 $K=\mathbf Q(\sqrt{-3})$。以下允许任意有理 $j(E)$。证明一个真实中央非零和原取向两线对应上恰好消失的同一个角色。本节没有排除这样的 $p$。

## 原二面体四阶商

设 $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^{\times}$、$N=p+1$，$H_4$ 为 $\mathbf Q(\mathbf P E[p])$ 中将 $C$ 降为 $C/C^4$ 的域。Furio–Lombardo 定理 1.5 给 $\mathrm{Gal}(H_4/\mathbf Q)=D_8$。取此群的忠实二维有理表示 $D$。射影行列式的平方类切出 $M=\mathbf Q(\sqrt{-p})$，在 $C$ 上是非平凡二号，故 $M\subset H_4$，$\mathrm{Gal}(H_4/M)=V_4$。在 $M$ 上 $D$ 分解为二次角色 $\xi_+\oplus\xi_-$，都在中心旋转 $r^2$ 上取 $-1$。它们被 $M/\mathbf Q$ 的共轭交换。

对 $q\ne3,p$ 原 $K$ 未分歧，惯性射影像在循环 $C$ 中。潜乘时此像平凡，因为其幺幂部分为 $p$ 群。潜好时在 $q\ge5$ 特殊自同构的射影阶只可能 $1,2,3$，在 $2$ 处超奇自同构除中心为 $A_4$、普通情形亦无更大的循环子群。$8\mid N$ 故 $C\to C/C^4$ 杀全部此类循环惯性。$3$ 处野惯性在 $D_8$ 平凡，驯惯性为含反射的循环群，仅为该反射生成的 $C_2$。$3$ 在 $M$ 分裂，它的两个素理想中 $\xi_+$ 与 $\xi_-$ 各只在一枚分歧，导子指数一；将 $\xi_+$ 分歧的一枚记作 $\mathfrak f$。在 $p$ 处原射影惯性在 $C$ 的指数为 $1$ 或 $3$，所以在 $C_4$ 的像满。$M$ 在 $p$ 驯分歧，$\xi_\pm|I_{M_p}$ 都是唯一的驯二次号。所用惯性指数亦见 [Zywina，Lemma 8.2](https://arxiv.org/pdf/1508.07660)。

## 两个真正中央值

固定 $M$ 的一个复嵌入，令 $\psi$ 为 Gross 的规范型 $(1,0)$ Hecke 角色，有限导子 $\mathfrak p=(\sqrt{-p})$，其在 $\mathfrak p$ 的单位部为剩余 Legendre 号。令 $\nu$ 走遍 $\mathrm{Cl}(M)$ 的全体角色，$g_\nu=\mathrm{AI}_{M/\mathbf Q}(\psi\nu)$。于是 $\phi=\psi\xi_+$ 的精确有限导子为 $\mathfrak f$，范数三。其无穷型仍为 $(1,0)$。对与 $3$ 互素的正整数 $n$，
$$
\phi((n))= n\,\chi_{-3}(n).
$$
事实上主理想公式中的剩余有限角因子经 $(\mathcal O_M/\mathfrak f)^\times=\mathbf F_3^\times$，原始性强制其为唯一非平凡二次号。

记 $C_0=\sqrt{3p}/(2\pi)$。权二的 Hecke 完成式 $C_0^s\Gamma(s)L(s,\phi\nu)$ 与系数共轭的 $2-s$ 完成式互换，因子为模一的 $W(\phi\nu)$。将 theta 的 Mellin 积分在自对偶界分开，或对两半取 $\Gamma(1+z)/z=\Gamma(z)$ 的 Mellin 逆，得到精确公式
$$
L(1,\phi\nu)=
 \sum_{\mathfrak a}\frac{\phi\nu(\mathfrak a)}{N\mathfrak a}e^{-N\mathfrak a/C_0}
 +W(\phi)\nu(\mathfrak f)\!
 \sum_{\mathfrak a}\frac{\overline{\phi\nu(\mathfrak a)}}{N\mathfrak a}e^{-N\mathfrak a/C_0}.
$$
两和在与 $\mathfrak f$ 不互素的理想上系数为零。这里不固定所有 $\nu$ 的根数。以局部均匀化元的角色值作理想系数，未歧扭在局部 epsilon 因子上乘 $\nu(\varpi)^{a(\phi)+v(\mathfrak d_M)}$；在有限 Gauss 和中，将加性角色写成 $x\mapsto e(x/c)$，$c$ 生成有限导子乘不同，未歧角只保留 $\nu(c)$。由于 $\mathfrak d_M=(\sqrt{-p})$ 主，变号因子恰为 $\nu(\mathfrak f)$。

取类群平均。第一和只余主类。非有理 $\alpha\in\mathcal O_M$ 满足 $|N\alpha|\ge p/4$，剩余有理主理想精确给 $\sum_{n\ge1}\chi_{-3}(n)e^{-n^2/C_0}/n$，不重复计 $\pm n$。第二和只余 $[\mathfrak a]=[\mathfrak f]$，于是 $\mathfrak a\bar{\mathfrak f}=(\alpha)$。若 $\alpha$ 有理，则 $3\mid\alpha$，从而 $\mathfrak f\mid\mathfrak a$，该系数零。否则 $N\mathfrak a\ge p/12$。以 $\#\{\mathfrak a:N\mathfrak a=m\}\le d(m)$ 及 $|\phi(\mathfrak a)|\le\sqrt{N\mathfrak a}$ 控制两条指数尾部。Dirichlet 角色的部分和有界，分部求和给
$$
\frac{1}{h_M}\sum_{\nu}L(1,\phi\nu)=L(1,\chi_{-3})+O(p^{-1/4})
$$
主项严格为正，因而复平均在充分大的 $p$ 时非零。

Miller–Yang 引理 6.1 的证明直接给出：固定 $M$ 的全部复嵌入作用在规范 $\psi$ 上所得正是 $\{\psi\nu\}_\nu$，每个出现一次。因为 $\xi_+$ 的值在 $\mathbf Q$，这个轨在扭曲后仍固定分支。权二 CM 新形式的临界值代数性和共轭等变性将一次非零推广到全轨；这一步没有把复数中央值本身称为代数数。再由 $\psi^c=\bar\psi,\nu^c=\bar\nu,\xi_+^c=\xi_-$，
$$
 L(g_\nu\otimes D,1)=
 L_M(\psi\nu\xi_+,1)L_M(\psi\nu\xi_-,1)
 =|L_M(\psi\nu\xi_+,1)|^2\ne0 .
$$
参见 [Miller–Yang，引理 6.1](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf#page=16)、[Coates–Li，§2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/615/12105-liyx4.pdf)、[Shimura, The special values of the zeta functions associated with cusp forms](https://doi.org/10.1002/cpa.3160290618)。以上为原 $\xi_\pm$ 重新取平均，未套用仅针对有理二扭的非零定理。

若 $A_g$ 为规范 Gross 形式的模阿贝尔簇，则这也给 $(A_g(H_4)\otimes\mathbf Q)[D]=0$。解释如下。对 $\mathrm{Res}_{H_4/\mathbf Q}A_g$ 取 $\mathbf Q[D_8]$ 的 $D$ 幂等像。它的有理 Tate 模复化由 $\rho_{g_\nu}\otimes D$ 的拷贝组成，每份分为两份 $\mathrm{AI}_M(\psi\nu\xi_\pm)$。取全共轭轨后为真正权二 CM 新形式的整份模阿贝尔簇，重复维数按正则表示的 $D$ 重数计。Faltings 同源定理比较同一 $\mathbf Q$ 上阿贝尔簇；亦可先取足够多次幂后比较有理 Tate 模以消整重数的公分母。Kato 对解析秩零的模阿贝尔簇给有理秩零，包括 CM 情形。[Kato，定理 14.2、14.3 及 §15](https://www.numdam.org/item/AST_2004__295__117_0/)。

## 同一角色恰好从原线对中消失

$\mathrm{AI}_{M_p/\mathbf Q_p}(\psi_p\nu_p)$ 为深度零超尖表示 $\pi$。取驯惯性生成元 $\tau$，在分歧二次域 $M_p$ 上 $\tau^2$ 的规范有限角为 $-1$。归纳后 $\tau$ 的本征值为 $i,-i$，Frobenius 以 $p$ 次幂交换二者。于是其不分歧二次诱导参数的两个有限剩余角正是 $\omega,\omega^p=\omega^{-1}$，其中 $\omega$ 是 $C$ 的真四阶号；无分歧正规化常数不影响此结论。中心角色平凡，模 $p$ 有限型为 $\mathrm{GL}_2(\mathbf F_p)$ 的 cuspidal $\rho(\omega)$。它在 $C$ 的单位元取 $p-1$，在其余元 $t$ 取 $-\omega(t)-\omega^{-1}(t)$，故
$$
  \rho(\omega)|_C=\mathrm{Reg}_C-\omega-\omega^{-1}.
$$
这两枚恰是 $D|_C$ 的全部角色。[Vatsal，pp. 4–6、§3](https://arxiv.org/pdf/1806.07856)。

[R1929，§1](../results/R1929-complete-middle-fibres-and-real-quadratic-isogeny-fields.md) 给中间值 $j(E)$ 的整个 $X_0(p^2)$ 纤维。每个点都是真实有向链 $E/L_i\to E\to E/L_j$、$L_i\ne L_j$，相应曲线从模 $p$ 的整标架取商。共轭换基 $\operatorname{diag}(p^{-1},1)$ 将 $\pi$ 的 $K_0(p^2)$ 新向量搬到 $K(p)$ 不变有限型，$\mathrm{GL}_2(\mathbf F_p)$ 各平移都留在它内。因此对链的源靶选择、反向、取线对轨或在线对上施任何有理系数的轮转加权，都无这两个四阶分量。更内在地，线对的通用映射是由全 $p$ 标记曲线经取商及有向同源诱导到 $X_0(p^2)$；其拉回新微分在上述有限型。四阶群代数投影拉回后微分为零，对应 Jac 上同态为零。对一条原纤维上的零次投影除子，还可减去一个尖点作基点，对该基点的轨作同一加权；所差尖点群由 Manin–Drinfeld 为挠。这里的消失是有理化后的整对象。

还有一条局部范围校准。对 $\mathbf Q_p$ 的不分歧二次域 $L$、$T=L^\times$，任一将 $\omega^{\pm1}$ 由 $C$ 膨胀且中心平凡的角色 $\widetilde\omega$ 都有
$$
\operatorname{Hom}_T(\pi,\widetilde\omega)=0 .
$$
用 $\pi=\mathrm{c\!-\!Ind}_{ZK_p}^{\mathrm{GL}_2(\mathbf Q_p)}\widetilde\rho(\omega)$，此处 $K_p=\mathrm{GL}_2(\mathbf Z_p)$。双陪集由 $T$ 固定顶点到顶点的距离 $a\ge0$ 参数化。半径 $a\ge1$ 的顶点即模 $p^a$ 本原直线，不分歧环面传递，稳定子精确为 $\mathbf Q_p^\times(1+p^a\mathcal O_L)$。取 $\mathcal O_L=\mathbf Z_p[\sqrt u]$、$u$ 非平方单位，基底格用 $\operatorname{diag}(p^a,1)$ 搬回。稳定子中 $1+p^a x\sqrt u$ 搬回后模 $p$ 运行整条非平凡幺幂群。$\widetilde\omega$ 在它平凡，而 cuspidal 型在其上无不变。$a=0$ 已由有限角色公式排净，Mackey 给所断。该论证只针对这两个驯角色。在真正 $p$ 进像层面，Bisatt–Furio–Lombardo 预印本定理 1.1 若予采用，还给同一基下全局像是某层非裂正规化子的全逆像，因而包含 $\mathcal O_L^\times$；原 $p^2$ 线对结论无需该项。[BFL，定理 1.1](https://arxiv.org/pdf/2603.04021#page=2)。

此零投影已发生在通用模对应。Gross 中央非零和同一角的 Mordell–Weil 秩零均无法由该对应反推出原 $E$ 不存在。用另一目标或另一真实标记时，仍须独立给出同一非 CM 原点在该非零包里的投影。
