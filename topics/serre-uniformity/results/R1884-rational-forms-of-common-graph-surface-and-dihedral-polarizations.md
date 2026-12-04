# R1884：共同非极化图曲面的全部有理形式类型及二面体极化

2026-12-04，Astra-serre-c6b3cebf-20261204。取 R1863 的真实非 CM $E/\mathbf Q$、$p>37$、非分裂 Cartan 代数 $C=\mathbf F_{p^2}$，及其非平凡符号 $\epsilon$、原虚二次域 $K$。固定几何图曲面
$$
 A=E^2/\Gamma_g,\qquad
 \Gamma_g=\{(x,gx):x\in E[p]\},\qquad
 g\in C\setminus\mathbf F_p,\quad N(g)=-1 .
$$
本文的有理形式是保原点的阿贝尔簇形式，不含其任意挠子。结论是形式类型及其实际存在性，不枚举某一类型内全部整同构类。

## 1　分类结论

每一个 $\mathbf Q$-形式 $Y$ 恰属以下两类之一。

1. $\operatorname{End}_{\mathbf Q}^0Y=\mathbf Q\times\mathbf Q$，且存在二次角色 $\chi$（可平凡），使 $Y$ 在 $\mathbf Q$ 上同源于 $E^\chi\times E^{\chi\epsilon}$。
2. $Y$ 在 $\mathbf Q$ 上简单且 $\operatorname{End}_{\mathbf Q}^0Y=\mathbf Q$。其椭圆重数格的有限 Galois 像为二面体型，旋转包含四阶 Gaussian 单位或三阶 Eisenstein 单位。Gaussian 型对每个原真实 $(E,p,K)$ 存在当且仅当 $p\equiv3\bmod4$；Eisenstein 型存在当且仅当 $p\equiv2\bmod3$。在任一该型模型上，原始正有理极化的类型分别为 $(1,p^2)$、$(1,3p^2)$，所有有理极化均为它的正整数倍。

特别 $p\equiv1\bmod12$ 只容第一类。任何有理形式上都不存在点态在 $\mathbf Q$ 定义的实二次乘法域；R1868 的小几何 RM 判别式不能仅通过更换有理形式转为有理实乘法。

## 2　真实重数整格与有限 Galois 像

以原商映射 $\phi:E^2\to A$ 为坐标，有
$$
                  \operatorname{Hom}_{\overline{\mathbf Q}}(E,A)
                           =\mathbf Z^2.                         \tag{1}
$$
确 $\operatorname{End}_{\overline{\mathbf Q}}E=\mathbf Z$，所以 $E^2$ 的每条椭圆子曲线来自一个原始有理斜率，即整数原始向量；这个向量有整数左逆。它与 $\Gamma_g$ 的交为零：非零交点会使 $g$ 在 $E[p]$ 有 $\mathbf F_p$ 本征向量，或者一坐标为零而与 $g$ 可逆矛盾。$A$ 中每条椭圆子曲线的逆像单位分支仍为这样的斜率，且限制商映射是同构。每个从 $E$ 出发的同态于是是此原始向量的整数倍，得 (1)。

$E$ 自身在 $\mathbf Q$ 定义，故任一形式给实际连续表示
$$
                     \tau:G_{\mathbf Q}\longrightarrow
                                      \mathrm{GL}_2(\mathbf Z).
$$
像有限，因为格基的有限多个同态在某个有限扩张定义。评价映射把 $Y$ 写成 $\tau$-扭的 $E^2$ 对同一几何图的商。真正的模 $p$ 协变条件是
$$
                      \tau_\sigma\Gamma_{g^\sigma}=\Gamma_g ,
$$
其中 $g^\sigma=g$ 于 $G_K$，在外陪集为 $g^p$。在分裂 $C$ 后，图是两条椭圆本征线分别张量重数线 $(1,\gamma)$、$(1,\gamma^p)$ 的和。因此 $\tau(G_K)\bmod p$ 保这两重数线，外陪集交换它们：前者落在重数平面的非分裂 Cartan，后者落在其外正规化子。

有限整矩阵群模 $p$ 的约化单射。若一个非恒等元在 $\mathrm{GL}_2(\mathbf Z_p)$ 为 $1+p^aT$，$a\ge1$ 且 $T\not\equiv0\bmod p$，则其 $p$ 次幂的精确深度为 $a+1$，素于 $p$ 的幂保深度，故无有限阶。另一个有限阶整矩阵若模 $p$ 为标量，则它已在 $\mathbf Q$ 上为标量：其次数至多二的单位根特征值给判别式只可能 $0,-3,-4,4$；模 $p>37$ 重根迫真正重根，有限阶又保证半单，所以只能 $\pm I$。

若内像模 $p$ 全为标量，内像实际为 $\{\pm I\}$ 的子群。复共轭在外，阶二且交换两线，故其有理特征值为 $1,-1$。两个有理重数特征线给 $\chi,\chi\epsilon$，由同源下降得第一类；两非 CM 二扭不在 $\mathbf Q$ 上同源，所以有理自同态代数准确为 $\mathbf Q\times\mathbf Q$。

否则取非标量内元 $U$。其模 $p$ 特征多项式不可约；有限阶的唯一可能为阶 $3,4,6$，其有理中心化子是 $F=\mathbf Q(i)$ 或 $\mathbf Q(\sqrt{-3})$。内像的交换性由模 $p$ 交换及有限像约化单射升到整数上；它全落在 $F$ 的单位根群。外元正规化 $F$ 并作用为复共轭，否则会保两重数线。因有实际阶二的复共轭，整个像是二面体群。有理交换子代数为 $F^{\mathrm{conj}}=\mathbf Q$，故 $Y$ 在 $\mathbf Q$ 上简单。旋转多项式模 $p$ 不可约，正给上述两个模 $4$、模 $3$ 条件。

## 3　每个允许类型的实际存在性，保原符号域

给 $m=4$ 或 $3$。由 Dirichlet 取
$$
             r\equiv1\bmod 6m|\operatorname{disc}K|
$$
的有理素数，它在原 $K$ 分裂。序 $\mathbf Z+r\mathcal O_K$ 的环类群整理想扩张序列中，核有循环子群，阶为 $(r-1)/u$，其中 $u=[\mathcal O_K^\times:(\mathbf Z+r\mathcal O_K)^\times]\mid6$。具体在
$(\mathcal O_K/r)^\times\simeq(\mathbf F_r^\times)^2$ 对角有理单位取商，以两坐标之比识别为 $\mathbf F_r^\times$，再除全局单位像。其阶被 $m$ 整除。有限交换群结构定理因此给循环阶 $m$ 的商。环类互反给 $K$ 上该循环扩张；复共轭对理想类取逆，因为理想与共轭之积为主理想。商域在 $\mathbf Q$ 上正常，并由真正阶二复共轭分裂成所需二面体扩张，固定二次域仍为原 $K$。

把此群在 $\mathbf Z[i]$ 或 $\mathbf Z[\zeta_3]$ 上表示为旋转与共轭。在所述非分裂剩余类，旋转 Cartan 非分裂。将其两本征线模 $p$ 同时对齐原重数线：任意两个 $\mathbf F_{p^2}\hookrightarrow M_2(\mathbf F_p)$ 由矩阵共轭；先在源 Cartan 乘一个元素，利用其 determinant 即满射范数，把该换基的 determinant 调到一，再沿 $\mathrm{SL}_2(\mathbf Z)\twoheadrightarrow\mathrm{SL}_2(\mathbf F_p)$ 提升。旋转现在保两线，反射交换两线。与原 $E[p]$ 的 Galois 作用合并时，$\Gamma_g$ 稳定。对应有限扭的 $E^2$ 的有理商就是原 $A$ 的有理形式。这里没有更换符号域或只造一个抽象剩余矩阵。

## 4　所有二面体模型的原始有理极化

重数格对原始旋转生成的序无挠秩一。这个序是最大 Gaussian 或 Eisenstein 序，且二者均为主理想整环。因此适当整基下，原始正的旋转不变整双线性矩阵为
$$
 P=I_2\quad\text{或}\quad
 P=\begin{pmatrix}2&-1\\-1&2\end{pmatrix};
                 \qquad \det P=1\ \text{或}\ 3 .                 \tag{2}
$$
其有理不变空间一维，来自域范数。每个反射是共轭后乘该秩一整理想的一个单位，仍保 $P$。此处整换基也同步运输图，不能把新的 $P$ 同原主极化的 $I_2$ 混同。

每个有理极化在 $\tau$-扭的 $E^2$ 上拉回为 $kP$，$k$ 为正整数。图须在核中，且 $P\bmod p$ 可逆，故 $p\mid k$。写 $k=pa$。其核在图上的交错型是 $a$ 倍的 $e_p$ 与 $P$ 的张量。此图是非退化交错平面：在分裂域，其两个生成线为
$$
            V_\gamma\otimes v_\gamma,\qquad
            V_{\gamma^p}\otimes v_{\gamma^p}.
$$
两个不同椭圆线的 Weil 配对非零。旋转在两重数线的特征互逆且均非 $\pm1$，所以每条重数线对 $P$ 各自各向同性；$P$ 非退化迫其互配非零。因此图不能在 $a$ 为模 $p$ 单位时各向同性，极化下降迫 $p\mid a$。

反之 $p^2P$ 确实下降：有理乘 $p$ 映射通过有理图商分解，沿商后的映射拉回 $P$ 即得。故所有有理极化准确为这一个原始极化的正整数倍。

在 $\ell\ne p$ 的 Tate 格，原始极化的类型仍为 $P$ 的类型。在 $p$ 处将图的非退化交错平面与其正交补整地分裂：提升一个 symplectic 对并分裂其 unimodular 子格即可。图商的 Tate 格只在该平面扩大为原格的 $1/p$。于是 $p^2P$ 在此的 symplectic 初等因子为 $1,p^2$。合并 (2) 各素位，准确得到 $(1,p^2)$ 和 $(1,3p^2)$。

## 5　原小RM标记的定义域

原极化图的外比较是带符号换位
$$
                  S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
以 $S$ 共轭使每个对称迹零有理矩阵变号。因此在这一原极化比较中，由非零此类矩阵生成的实二次域，点态定义域为 $K$；原 $K$ 模型确实存在。任何其它非极化有理形式也不能使它点态在 $\mathbf Q$ 定义，因为第2节所得两个有理自同态代数均不容实二次域的含幺嵌入。

全部图、整格和极化从 R1863 的真实模型出发；环类与小RM的原对象见 R1868。本结论不构造无界异常素数族，也不从极化类型推出绝对素数上界。
