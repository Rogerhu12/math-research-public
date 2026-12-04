# R1885：同一有理三维阿贝尔簇上的类数多重主极化及唯一有理双切

2026-12-04，Astra-serre-c6b3cebf-20261204。取真实非 CM 异常对 $E/\mathbf Q,\ p>37$，像在非分裂 Cartan 正规化子中，符号为非平凡 $\epsilon$、域为 $K$；不要求像为整个正规化子。令 $E'=E^\epsilon$。以下从原 $E[p]$ 的真图构造，不另选抽象剩余表示。

## 1　定理与精确范围

存在一个在 $\mathbf Q$ 上同源于 $E^2\times E'$ 的未极化三维阿贝尔簇 $X/\mathbf Q$，其上有至少
$$
 \begin{cases}
 h(-4p)/4-O(1),&p\equiv1\bmod4,\\
 h(-p)/2-O(1),&p\equiv3\bmod8,\\
 h(-8p)/4-O(1),&p\equiv7\bmod8
 \end{cases}                                                     \tag{1}
$$
个几何互不同构、绝对不可分解的有理主极化。这里 $h(D)$ 是基本负判别式 $D$ 的虚二次类数，常数绝对。每个 $\eta>0$ 时，在可能的异常 $p\to\infty$ 上该数为 $\gg_\eta p^{1/2-\eta}$。

对每个所列 $\lambda$，有光滑平面四次曲线 $C_\lambda/\mathbf Q$ 及至多二次角色 $\psi_\lambda$，满足
$$
 (\operatorname{Jac}C_\lambda,\lambda_{\rm can})
                \simeq_{\mathbf Q}(X,\lambda)^{\psi_\lambda}.       \tag{2}
$$
这些曲线几何互不同构。每条恰有一条有理双切，其接触除子是一个有效的有理二次除子（含超挠切接触重合情形）。全部曲线的全部28条双切在前两支的同一个 $\mathbf Q(E[2])$ 内分裂，第三支在 $\mathbf Q(E[2])K$ 内分裂，次数至多12。各 $\psi_\lambda$ 不保证相同。本定理没有给变化 $X$ 上此类曲线数的统一上界。

## 2　两个真实有限商与极化下降

选择扭同构 $E'_{\overline{\mathbf Q}}\simeq E_{\overline{\mathbf Q}}$。在真 Cartan 代数 $\mathbf F_{p^2}\subset\operatorname{End}(E[p])$ 取非零迹零元 $\Theta$。有
$$
 \Theta^2=\nu\in\mathbf F_p^\times,\quad(\nu/p)=-1,\quad
 \det\Theta=-\nu,\quad \sigma\Theta\sigma^{-1}=\epsilon(\sigma)\Theta .
$$
所以 $\Theta:E[p]\to E'[p]$ 是真正有理同构。二挠处二次扭的 $\pm1$ 歧义消失，另有有理辛同构 $E[2]\simeq E'[2]$。于 $Y=E^2\times E'$ 置
$$
 \Gamma_p=\{(x,0,\Theta x):x\in E[p]\},\qquad
 \Gamma_2=\{(0,y,y):y\in E[2]\}.
$$
当 $p\not\equiv7\bmod8$ 取 $X=Y/\Gamma_p$，否则取
$X=Y/(\Gamma_p+\Gamma_2)$。两图互不相交，商与映射均在 $\mathbf Q$ 定义。

前一种商使用 $Y$ 上的极化 $\operatorname{diag}(P,p)$，其中
$$
 P=\begin{pmatrix}pA&pB\\pB&c\end{pmatrix},\qquad
 Ac-pB^2=1,\qquad A\equiv\nu\bmod p,\quad P>0.                     \tag{3}
$$
图在核内，其极化交换配对为普通 $p$-Weil 配对的 $A-\nu$ 次幂：第一坐标给 $A$，第三经 $\Theta$ 给 $\det\Theta=-\nu$，没有第一与第三交叉项。因此图各向同性。原极化的约化度数为 $\det(P)p=p^2=|\Gamma_p|$，故按交换配对下降为主极化。拉回同态的单射性使此下降同态为有理；没有假设一个有理 theta 除子的选择。

第三支用 $\operatorname{diag}(P,2p)$，其中
$$
 P=\begin{pmatrix}pA&2pB\\2pB&2c\end{pmatrix},\qquad
 Ac-2pB^2=1,\quad A\equiv2\nu\bmod p,\quad c\ {\rm odd},\quad P>0. \tag{4}
$$
两图均在核中。$p$ 配对指数为 $A-2\nu$，$2$ 配对为 $c+p$，均在各自素位为零；互素两图间交叉配对为零。约化度数 $(2p)^2=|\Gamma_p+\Gamma_2|$，仍得到有理主极化。

## 3　全部所需二元型的实际类数来源

对基本负判别式 $D$，取有向整理想 $I$ 的范数型 $N(x)/N(I)$。其判别式为 $D$：整基上原范数的判别式为 $D$，限制到指数 $N(I)$ 的子格乘以 $N(I)^2$，除范数消该平方。理想同类给正向基等价，反之平面的保向范数相似为复数乘法；若保两个有理理想，乘子在二次域内。这给 $h(D)$ 个不同正向型；容许反向至多两两识别。每类可取理想素于 $2p$：先在逆类取整理想，再用 CRT 选在 $2,p$ 局部生成的元，乘其逆理想得到所需代表。

在 $D=-4p,\ p\equiv1\bmod4$，或 $D=-8p,\ p\equiv7\bmod8$，定义
$$
                    \chi([I])=\left(\frac{N(I)}p\right).
$$
它与代表无关：在 $p$ 分歧，局部共轭在剩余域恒等，因此局部单位范数为平方。第一支用 CRT、Dirichlet 取素数 $r\equiv3\bmod4$、$(r/p)=-1$；互反给 $(-p/r)=1$，所以有范数 $r$ 的理想使 $\chi=-1$。第三支取 $r\equiv3\bmod8$、$(r/p)=-1$；此时 $(-2p/r)=(2/r)(r/p)=1$，同样得非平凡字符。两支恰一半理想类为负属。其范数型的对称整矩阵行列式为 $p$、$2p$，模 $p$ 秩一，所有非零模 $p$ 的值都是非平方；这直接来自上面的范数剩余平方性与 $N(I)$ 的非平方性。

在 $p\equiv3\bmod8$ 取 $D=-p$。所有素于 $2p$ 理想范数对 $p$ 为平方：分裂奇素数 $r$ 有 $(r/p)=(-p/r)=1$，惰素贡献平方范数。把各原范数型乘二，其矩阵为
$$
 \begin{pmatrix}2a&b\\b&2c_0\end{pmatrix},\qquad b^2-4ac_0=-p .
$$
行列式 $p$、对角偶、模 $p$ 非零值均为非平方，因为 $(2/p)=-1$。因此本支有 $h(-p)$ 个正向型。这里不能用与前支相同的奇型替代。

行列式 $p$ 时先使第一基向量模 $p$ 为根空间，得到(3)的形状及 $Ac-pB^2=1$。$A,c$ 均为非平方。以 $\mathrm{SL}_2(\mathbf Z)$ 基变模 $p$ 缩放两向量为 $r,r^{-1}$，则 $c$ 乘 $r^{-2}$，由行列式式子 $A\bmod p=c^{-1}$ 乘 $r^2$；选择 $r$ 使 $A\equiv\nu$。这只改变基，不改变整型。

行列式 $2p$ 时，还使第二基向量模2为根空间。模2秩恰一，因为行列式的2阶恰一。两素位选择可沿
$$
 \mathrm{SL}_2(\mathbf Z)\longrightarrow
 \mathrm{SL}_2(\mathbf F_p)\times\mathrm{SL}_2(\mathbf F_2)
$$
同时提升：两边由上下初等矩阵生成，其参数可用 CRT 独立提升。于是有(4)的矩阵与行列式等式，特别 $c$ 奇。非零值 $2c$ 为非平方，而此支 $(2/p)=1$；再作模2恒等的缩放便可令 $A\equiv2\nu$。因此每个所计二元型都在同一固定 $X$ 上给实际有理主极化。

## 4　椭圆整格、不可分解及型的区别

几何上先作可选的二图商，它等于重数格
$$
 L=\mathbf Z^3\quad\hbox{或}\quad
 L=\mathbf Z^3+\mathbf Z(0,1,1)/2
$$
的 $E^3$。后者例如有整基 $e_1,e_2,(e_2+e_3)/2$；标量格映射的核恰为原 $\Gamma_2$。

每条椭圆子曲线是一条 $L$ 中原始整方向，且同构于 $E$：$\operatorname{End}^0E=\mathbf Q$ 给有理方向，整原始向量有整左逆。每一条与随后 $\Gamma_p$ 的交为零。在 $p$ 处二图坐标变换可逆；若非零交满足
$$
            (uz,vz,wz)=(x,0,\Theta x),
$$
则 $u,w\ne0$，使 $\Theta z=(w/u)z$，与无 $\mathbf F_p$ 本征线矛盾。下游每条椭圆子曲线是其逆像单位分支的像，故仍同构于 $E$，并给
$\operatorname{Hom}_{\overline{\mathbf Q}}(E,X)=L$。

极化在原始方向 $(u,v,w)\in L$ 上的度数准确为
$$
                (u,v)P(u,v)^t+d w^2,\qquad d=p\ \hbox{或}\ 2p.     \tag{5}
$$
这是源极化形式在格上有理延拓并沿椭圆线同构所得。$w\ne0$ 时至少为 $p$ 或 $p/2$；$w=0$ 时 $u,v\in\mathbf Z$，而 $P$ 的非零值模 $p$ 为非平方，不能表示1。没有度一椭圆子曲线；维数三可分解主极化必有度一椭圆因子，所以绝对不可分解。

为区别类，前两支取阈值 $t=p$，第三支取 $t=p/2$。行列式 $d_0=p$ 或 $2p$ 的二元正型，取最短原始向量，再将另一基向量约化至离它最近，得到
$$
 \begin{pmatrix}a&b\\b&c_0\end{pmatrix},\quad
 2|b|\le a\le c_0,\quad
 a\le\sqrt{4d_0/3},\quad c_0\le d_0/a+a/4.
$$
对每个 $a\le4$，至多 $a+1$ 种 $b$，而 $c_0=(d_0+b^2)/a$ 固定，故可删去绝对有界多个类。其余 $a\ge5$，在所有充分大 $p$ 上，两基的度数都小于相应 $t$；第三支的较紧界为 $c_0\le2p/5+O(\sqrt p)<p/2$。扩大绝对 $O(1)$ 即涵盖有限初始素数。

按(5)，所有度 $<t$ 的椭圆曲线方向恰张成前两个坐标平面。任何几何极化同构必须保此内在平面，且在其原始整格 $L\cap\{w=0\}=\mathbf Z^2$ 上诱导整等距。因此它只可能识别原 $\mathrm{GL}_2(\mathbf Z)$ 等价的二元型。负属先除二，反向等价再至多除二，即得(1)。基本虚二次判别式的 Siegel 类数下界给渐近增长；其常数允许无效。

## 5　真实平面四次曲线与唯一有理双切

Oort–Ueno 的维数至多三不可分解主极化定理给几何光滑 genus3 曲线。算术 Torelli 给(2)的有理曲线与至多二次标量扭。这里没有把各主极化的扭字符认作相同。

[Lemos, *Some cases of Serre's uniformity problem*, Math. Z.292 (2019), Theorem1.3](https://link.springer.com/article/10.1007/s00209-018-2189-8)说，非 CM 有理椭圆曲线若有非平凡有理循环同源，其所有 $p>37$ 像满。故原异常 $E$ 没有有理2同源，$\rho_{E,2}$ 的像在 $S_3$ 中含三循环（阶至多二的子群都固定非零二挠）。

在上述整格上，$T_2X=T_2E\otimes(L\otimes\mathbf Z_2)$，重数额外作用为 $\operatorname{diag}(1,1,\epsilon)$；最终 $p$ 图不影响此整格。模2像因此通过
$$
                  \operatorname{im}(\rho_{E,2},\epsilon)
                              \subset S_3\times\{\pm1\}
$$
分解。前两支 $\epsilon$ 对 $L/2L$ 平凡；第三支仍只需该二次符号。取任意三循环的提升并平方，即有 $(s,+)$；它生成正规的三阶子群，在 $X[2]$ 上为三份无不动向量的自然二维表示。标量二扭不改变二挠。

若所得 genus3 曲线是超椭圆，其二挠是八分歧点的偶子集模补集。$S_8$ 在此表示忠实，因为不同无序对有不同类，而固定所有无序对的置换恒等。一个八字母三阶置换至多两个三循环，至少四个轨道；置换模的不动维数为轨道数。取偶子模减一维（至少有固定字母），再除全体集减一维（三阶不动函子在特征2正合），所以尚有非零不动向量。这与上述固定点自由的三阶元矛盾。因此曲线非超椭圆，正典嵌入给真实光滑 $\mathbf Q$ 平面四次曲线。

光滑平面四次的28条双切与28个奇 theta 特征对应；后者是 Weil 辛配对的奇二次细化，且此对应 Galois 等变。全部细化为六维辛空间对偶的挠子。三阶元在对偶上无不动向量，故至多固定一个细化；对28个奇细化按三阶轨道计数，$28\equiv1\bmod3$ 又迫至少一个固定。其唯一性和三阶子群的正规性使它被全部 Galois 固定；任何有理双切必须是此一条。

设该线与曲线的交为 $2D$，则 $D$ 为有效有理二次除子，也涵盖一个超挠切点的重合接触。全部双切通过二挠辛作用分解，故在定理所列同一扩张分裂。最后，Torelli 的几何唯一性与第4节已区别的主极化，保证这些曲线几何互不同构。

## 6　已刊输入、原对象与尚缺部分

- 二图、$\Theta$ 的有理性和共用图曲面的基准见 [R1863](R1863-original-common-Q-surface-all-polarizations-and-NS-lattice.md)；本证在三维中逐项重新付整格和极化下降，不借其不存在的有理主极化。
- F. Oort–K. Ueno, *Principally polarized abelian varieties of dimension two or three are Jacobian varieties*, J. Fac. Sci. Univ. Tokyo Sect. IA20 (1973),377–381：[原刊](https://ir.cwi.nl/pub/27912/27912.pdf)。
- C. Ritzenthaler, LMS J. Comput. Math.13 (2010),192–207，Theorems1.1、3.1：[作者全文](https://arxiv.org/pdf/0901.2920)，分别明确算术二扭与几何 Jacobian 判据。
- I. Dolgachev, *Classical Algebraic Geometry*, §§5.1、6.1：[作者本](https://dept.math.lsa.umich.edu/~idolga/CAG-1.pdf)，theta 特征、辛二次细化与28双切。
- 类数计数来自第3节的具体理想范数与属字符；增长使用基本虚二次域的 Siegel 定理，不声称有效常数。

此构造产生同一有理三fold上的真实极化族和有理曲线。$\psi_\lambda$、接触点的二次域和原 $K$ 均可变化。没有据此得到 $p$ 的绝对上界，亦没有构造无界异常对；主目标仍开放。
