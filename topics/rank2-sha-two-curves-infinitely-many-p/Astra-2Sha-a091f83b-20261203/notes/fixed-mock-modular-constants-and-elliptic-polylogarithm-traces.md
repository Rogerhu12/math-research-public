# 两条原曲线的 mock 模形式非零常数与分点对数迹

令 $E_d:y^2=x^3-d^2x$，$d=137,219$。下列比较针对惰素 $p\equiv3\bmod4$ 和这两条曲线随 $p$ 变化的通常群。已有一个同曲线、同素数集的非消失定理。把它用于本题仍需从原始 Mellin 二、三阶至少一个量到该定理非零坐标的等式或核包含关系。

## 一个在所有大惰素非零的有理 $p$ 进坐标

设 $g_d$ 是 $E_d/\mathbf Q$ 的归一化新形式，$a_{g_d}(1)=1$。它的权为二，Nebentypus 平凡，Hecke 域为 $\mathbf Q$，具有 $\mathbf Q(i)$ 复乘。为见全局导子，可从导子 $32$ 的 $E_1$ 分别以奇基本判别式 $137,-219$ 作二次扭。两个判别式在 $2$ 处不分歧，且相应扭曲模型是给定的 $E_d$（系数只依赖 $d^2$）。在新增的每个奇素因子处，原曲线的不分歧二维表示扭上驯分歧二次特征，Artin 导子指数等于二。在 2 处不分歧扭保留原指数。故 $N_{137}=600608$、$N_{219}=1534752$，均为 $32d^2$。对 $p\equiv3\bmod4$，$p\nmid6N_d$，有 $a_{g_d}(p)=0$，Hecke 根为 $\beta,-\beta$，$\beta^2=-p$。[基曲线](https://www.lmfdb.org/EllipticCurve/Q/32/a/3)

固定 $g=g_d$，取权零调和 Maass 模形式 $F$，其在各尖点的主部属于 $\mathbf Q[q^{-1}]$，并按 $\xi_0 F=g/\|g\|^2$ 归一化。这样的好提升存在；复乘情形其全纯部分 $F^+$ 的系数在 $\mathbf Q$。置
$
 E_g(q)=\sum_{n\ge1}a_g(n)q^n/n,\quad D=q\,d/dq,\quad
 C=[D(F^+-a_{F^+}(1)E_g)]\in M_{\rm dR}(g).
$
Tajima 定理 2.12 的尖点主部配对给出 $\langle C,g\rangle=1$；$g$ 与自身配对为零。在上述每个 $p$，两个 Hecke 根的斜率都是 $1/2$，故 $g,V_pg$ 给出 $M_{\rm dR}(g)\otimes\mathbf Q_p$ 的基，其中 $V_pg(q)=g(q^p)$。写作
$
 C=A_p g+B_p V_pg,\qquad
 B_p=\frac{1}{\langle V_pg,g\rangle}\in\mathbf Q_p^\times .
$
这里第二式由第一式与配对得到；特别是 $B_p$ 不依赖在指定配对归一化下所选的好提升。Tajima 2026 年预印本的推论 1.2 正是此处适用的非消失结论。文中并未以通常 $\Sha$ 有限性或中央值非零为假设。[Tajima，定义 2.2、定理 2.3、2.5、2.12、推论 1.2、备注 4.6 及第 5 节](https://arxiv.org/html/2604.20520v1)

比较具体数值时须指定 Eichler 积分的排列。按 Bringmann–Guerzhoy–Kane 定理 1.3 和 Tajima 第 4.2、5 节的 de Rham 约定，$B_p$ 乘的是 $E_{g|V_p}$。因 $E_{g|V_p}(q)=p^{-1}E_g(q^p)$，若改写成 $F^+-b_pE_g(q^p)$，则 $b_p=B_p/p$。这是同一校正项在两种写法下的精确换算。Tajima 引言使用 $E_g(q^p)$，陈述非零时此比例无影响；不能由未指定的写法推断估值。原 BGK 还把这个 de Rham 规范的常数表示为沿 Fourier 指标 $p^{2m+1}$ 的一次系数极限。[BGK，定理 1.3](https://www.mi.uni-koeln.de/Bringmann/padic-submit.pdf) · [Tajima，第 4.1–5 节](https://arxiv.org/html/2604.20520v1#S4.SS1)


针对当前权二情形，Tajima II（*Research in Number Theory* 11, article 79, 2025）有更强的已刊比较。采用该文 $\Gamma_0(N)$ 好提升与 BGK 归一化，令 $\alpha_{g,p}$ 为 $E_{g|V_p}$ 的校正系数，$C_g$ 是由新形式的固定周期格定义的模参数化的度。其定理（预印本 v1 定理 1.1）给 $C_g\alpha_{g,p}\in\mathbf Z_p^\times$，假设 $p\ge5$ 惰且其固定 Weierstrass 模型在 $p$ 好。因此两条原曲线对应的新形式各自在所有充分大惰素有这个线性调节常数为单位。论文以 $\Gamma_0$ 好提升书写。跨文献比较绝对数值须匹配 Petersson 归一化以及 $E_{g|V_p}$ 的约定。2026 稿给单一 de Rham 坐标的说明；2025 已刊定理及 2017 已刊的形式晶体比较均未证明下述标记迹非零。[Tajima II，刊本](https://doi.org/10.1007/s40993-025-00662-6) · [2024 预印本 v1，定理 1.1](https://arxiv.org/html/2412.12811v1#S1)

## 原算术迹的核

本会 [R8，第 (8)–(10) 式](../results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md)给出同一固定有理标记 $H$、同一通用向量扩张上的有理函数 $W$。两个原算术系数同时为零当且仅当 $s=2,3$ 的两个极限同时为零，其中
$
 \lim_{n\to\infty}(-p)^{-n}\sum_{P\in E_1[p^n]_{\rm prim}}
                      H(P)\,(\log_p W(P^\natural))^s .
$
在已发表的[本会 R10](../results/R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md)（提交 122c513d0f4533336b8d094fc754ed0671be9d90）中，$W$ 可换成 $Q$，其中 $dQ=-x\,\omega$，$Q$ 是奇的，主部为 $1/t$；平方极限仍为原二阶系数的已知非零倍数，立方极限多加二阶系数的倍数。该替换保留原标记 $H$。判定两个极限不能在所有充分大惰素同时为零，仍需证明原标记与非零模形式坐标间的算术关系。特别地，$B_p$ 从未标记的二维 $M_{\rm dR}(g)$ 取得，而固定除子经已知有理变换可以升高原 Mellin 零阶；任何比较须保留原始除子以及两种二次角色。


对同一 $E_1$ 和同一 $H$，R10 还给出真实的核正规化。令 $L(t)=\int\omega$，$\phi(t)=t^p$。Bannai–Kobayashi–Yasuda 推论 3.8 的形式晶体基给
$
 -Q(t)+1/t=A_1 L(t)+(A_2/p)L(t^p)+B(t),
 \qquad A_1\in\mathbf Z_p,\ A_2\in\mathbf Z_p^\times,\ B\in t\mathbf Z_p[[t]] .
$
在 $p^n$ 分点上 $L(t(P))=0$，原标记乘 $1/t-B$ 有界；R10 的整迹估计处理这个可加项在归一化极限中的贡献。在平方迹中，换成 $L(t(P)^p)$ 不改变极限。非零因子 $-A_2/p$ 只使外层对数增加常数，因第零和第一矩已为零而消去。若平方迹也为零，立方迹同样保持。每个充分深的原始分点处，内层椭圆对数 $L(t(P)^p)$ 本身非零。这给出进入两条原算术系数的核正规化；尚缺对整个原始轨道取 $H$ 加权后，两个极限不会在所有大惰素同时相消的证明。[Bannai–Kobayashi–Yasuda，刊本，推论 3.8](https://doi.org/10.1007/s00209-016-1783-x) · [Tajima II 预印本 v1 的写法，第 4 节定理 4.3](https://arxiv.org/html/2412.12811v1#S4)

对上述核有一条逐点超越性结论。每个充分深的原始分点 $P$ 给一个 $E_1(\overline{\mathbf Q})$ 中的非挠形式点 $T_P$，其参数等于 $t(P)^p$，且 $u_P=L(t(P)^p)\ne0$。因为 $E_1$ 是单阿贝尔簇，Fuchs–Pham 定理 2.3 给 $u_P$ 对 $\overline{\mathbf Q}$ 超越。若 $T_P$ 在形式指数的逆映射收敛域外，先将它乘以充分大的 $p^j$；缩小后的代数点的对数是 $p^j u_P$，结论相同。取 $\log_p p=0$ 的分支，其在 $\mathbf C_p^\times$ 中的核属于 $\overline{\mathbf Q}^\times$。事实上对零对数的元素 $x$，先取正整数 $b$ 及整数 $a$ 令 $x^b/p^a$ 是单位；其剩余类为有限阶，再取幂进入 $1+\mathfrak m$ 并以 $p$ 幂进入对数单射的小圆盘，故 $x^b/p^a$ 是单位根。因此
$
  \log_p u_P\notin\log_p(\overline{\mathbf Q}^{\times});
  \qquad \text{特别地}\quad\log_p u_P\ne0 .
$
否则 $\log_p u_P=\log_p c$ 且 $c$ 代数会迫使 $u_P/c$ 位于上述核。这排除把每个新外层对数逐点认成代数椭圆单位的对数。R8 的 $W(P^\natural)$ 却是代数数。R10 给等式的地方是原标记下的极限，而这个逐点结论不控制取和后的相消。[Fuchs–Pham，Glasnik Matematički 51 (2016)，335–343，定理 2.3](https://web.math.pmf.unizg.hr/glasnik/51.2/51%282%29-04.pdf#page=4)

Bannai–Furusho–Kobayashi 定理 1.2 在超奇异素数也给 Kronecker 第二极限公式。其右端为 $-\log_p\theta-(\log_p\Delta)/12$。第 5 节 (18)–(19) 说明归一化 theta 的对数沿不变方向求导才给 $F_{z_0,1}$；对方格晶格 $z_0=0$ 的第二类原函数是上述 $Q$。引理 3.12 与推论 5.3 确有 $p$ 幂分点平移和 theta 值的插值。它们未计算 $\log_p Q(P)$ 的平方、立方对 $H(P)$ 的归一化原始分点迹。Bannai–Kobayashi–Tsuji 定理 4.23 在好惰素同样有效，所算的 syntomic 椭圆多对数特殊化位于素于 $p$ 的非零扭点，其值是线性组合的 $p$ 进 Eisenstein–Kronecker 数。这两条结果都没有给出原分点迹的跨素数非零。[BFK，第 1、3、5 节](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf) · [BKT，定理 4.23](https://arxiv.org/pdf/0711.1701#page=50)

Fonseca–Matthes 在特征零的 $E^\natural$ 上研究允许沿 $\pi^{-1}Z$ 有对数极点的复形，$Z\subset E$ 是有限挠点集。对一般基点，纤维是仿射直线，R8 的 $W=J/H-iMu$ 与 $u$ 都在其上有一个简单零。因而 $d\log W$、$d\log u$ 在支配 $E$ 的各自零除子上留数为一。相应的对数连接在横截零除子的小环上的单值非平凡；仅在 $\pi^{-1}Z$ 允许极点的连接在那里延拓。这给出两者不能直接同一的几何原因。特殊扭点迹仍可能另有恒等式。Sprang 进行 syntomic 椭圆多对数计算时所用模曲线的底为普通部分。Besser–de Jeu 的三重指标公式则要先提供在指定复形中代表 $K_4^{(3)}$ 类的符号，公理性公式本身不把这两个加权极限辨认为同一固定符号的调节子。[Fonseca–Matthes](https://arxiv.org/abs/2301.12560) · [Sprang](https://ems.press/journals/dm/articles/8965632) · [Besser–de Jeu](https://msp.org/pjm/2012/260-2/pjm-v260-n2-p03-p.pdf)

一个可检验的新来源应给出同时保留 $H$、原标记以及 $s=2,3$ 的实现。例如，若原两个极限为零能推出同一个 $g_d$ 的 $\langle C,g_d\rangle=0$（或 $B_p=0$），Tajima 已足以给出矛盾。现有比较尚未给出这个蕴涵。


## 本题已经付清的 syntomic 坐标接口

另一会话 #17 已在提交 bc323c5548b98e38ef65ee446fea126083879ef7 的 [R10](../../Astra-ShaPair-4ec5e805-20261203/results/R10-original-signed-syntomic-coordinates-without-periods.md) 用 BKT 发表版 Theorem 5.7 对同一完整原除子 D 给出准确的 signed syntomic 坐标。若 e 为原联合 Mellin 零阶、C_e=p[U^e]M_J，则对充分大的 a，
$$v_p(\mathcal E_{(p^2-1)p^a})=-p^{a+1}+ae+v_p(C_e)-1.$$
原二、三系数的尺度极限也已在该文式(3)给出，Lubin–Tate 周期全部消去。故现阶段已有忠实的 syntomic 表达；仍缺无穷多个研究 p 上剩余斜率 e≤3 的上界。这里的层数增大改变所选 CM 特征及 Hodge 型，即使每个坐标是一维，也不能由坐标非零推出所需斜率。此接口没有给出原两个矩同时为零会迫使本笔记的固定 mock 校正常数为零的蕴涵。


## 新固定函数与旧核的区别

上述零除子障碍针对R8的旧W和dlog W。R14新构造的F_a是另一族固定函数，其极点只在原tame标记的逆像，故本笔记不据旧障碍排除这族函数进入真正KZB连接。R15已经给这族固定函数的指定原点评值；仍须把原坏条件升级为完整水平子商的整性，或证明这些实际算子值的无穷非消失。
