# R1079：固定 389a 的导出 theta 与四元下降

曲线与有理秩至少二沿用 [R2](R2-explicit-rank-two-curve.md)，不重做已登记结论。下面只登记完整证明；对无穷研究素的原形式非零仍是开放问题。

## 1. 固定 389a 的两素 Kolyvagin 导数与同一半整权 theta

**已证明。** 当地整系数恒等对每个固定精度 $b\ge1$ 成立；本节对通常全 $\Sha$ 的无条件接口只使用模 $p$ 的已发表证明。

取 R2 已证有两个独立有理点的强 Weil 曲线 $E=389{\rm a}1$，其对应新形式为 $f$。固定普通 $p>5$，避开 $389$ 并令 $E[p]$ 绝对不可约（可取满像）。取两个不同奇素数 $q_1,q_2\nmid 3\cdot389p$，满足 $p^b\mid q_j+1$ 及 $p^b\mid a_{q_j}(f)$，此处 $b\geq1$ 是固定精度，记 $A=\mathbf Z/p^b$。可在满像下指定 Frobenius 为复共轭来取这样的素数，若需高精度则要求相应的满 $p$ 进像或直接假定该同余。$B$ 为判别式 $389$ 的定四元数代数，$R$ 为极大整环，$X=B^\times\backslash B^\times(\mathbf A_f)/\widehat R^\times$。$\phi$ 是取整本原的 $f$ 的 Jacquet--Langlands 向量，满足 $T_\ell\phi=a_\ell\phi$。以下所有边和顶点都按 Brandt 多重数计。

取 $d>0$，$d\equiv3\bmod4$，$(d,3p\cdot389q_1q_2)=1$，$-d$ 在 $389,q_1,q_2$ 都是非方。每个 $q_j$ 处给每个非方 $s$ 固定 $t_{j,s}^2=s$ 在 $\mathbf F_{q_j^2}$ 中的一个根，并固定满同态 $L_j:\mathbf F_{q_j^2}^\times/\mathbf F_{q_j}^\times\to A$。每个顶点 $i=[g]$ 的左整环为 $R_i=B\cap g\widehat Rg^{-1}$，三元格为 $\mathcal L_i=(\mathbf Z+2R_i)^0$，$q_j$ 进基架由 $g_{q_j}$ 给出。给长度二路径端点记号 $i(v_1,v_2)$，其中 $v_j\in\mathbf P^1(\mathbf F_{q_j})$ 指在 $q_j$ 走对应的一条邻边；两处修改可交换。任选两个当地起始直线 $o_j$。

对 $x\in\mathcal L_i$ 且 $x^2=-d$，令 $\iota_{x,j}:\mathbf F_{q_j^2}\hookrightarrow\operatorname{End}(\mathbf F_{q_j}^2)$ 把 $t_{j,-d}$ 送到 $g_{q_j}^{-1}xg_{q_j}$ 在所用基架的剩余。对每个 $v$，存在唯一 $t$ 模 $\mathbf F_{q_j}^\times$ 使 $\iota_{x,j}(t)o_j=v$，置 $h_{x,j}(v)=L_j(t)$。定义
$$
H_i(x)=\sum_{v_1,v_2}h_{x,1}(v_1)h_{x,2}(v_2)\phi(i(v_1,v_2))\ \in A .
$$
改变 $o_j$ 只给整条 $h_{x,j}$ 加常数。固定另一条边，全部 $v_j$ 的和是 $a_{q_j}\phi(i(v_{3-j}))=0$，故每一个这样的补偿与两个同时出现的常数严格为零。不能除以 $q_j+1$。于是 $H_i$ 对框架同步变换协变，对 $\Gamma_i=R_i^\times/\{\pm1\}$ 不变，只取决于 $x\bmod q_1q_2$ 及这两处的非方范数。$x\mapsto-x$ 同时使两条 $h$ 变号，$H_i(-x)=H_i(x)$。根 $t_{j,s}$ 换号同样仅使整个相应范数格变号。这些陈述在 $A$ 中都成立。

令
$$
\mathcal H(z)=\sum_{i\in X}|\Gamma_i|^{-1}
   \sum_{x\in\mathcal L_i} H_i(x)\,\mathbf1_{\rm supp}({\rm Nr}(x))
            e^{2\pi i{\rm Nr}(x)z}\quad(\bmod p^b),
$$
其中支撑条件正是上面 $d$ 的同余与互素条件。$\Gamma_i$ 在 $p>5$ 下阶可逆。每个支撑函数为固定模 $4\cdot3p\cdot389q_1q_2$ 的颜色，可在每个顶点对各格余类任取整数提升，再对 $\Gamma_i$ 平均。有限个格余类的普通正定三元 theta 级数是某公共有限主同余子群上的权 $3/2$ 形式（用其标准 Weil 乘子）；此式定义的模 $p^b$ 形式与提升无关。这里没有把提升选作特征零的 $f$ 分量。

若 $d$ 是基本负判别式的绝对值，则对应向量除 $\Gamma_i$ 恰为 $\mathcal O_{-d}$ 的最优嵌入。固定 $389$ 的地方方向后，各顶点并起来的嵌入包是 $\mathrm{Pic}(\mathcal O_{-d})$ 的一个轨；有两个相反方向，$x\mapsto-x$ 给出保持 $H$ 的双射。$-d\ne-3,-4$ 给平凡稳定子。对轨中每一父类，两个 $q_j$ 的邻居皆为升导子，由同一抽象惰性二次域的 $t$ 作用给出全部 $(q_1+1)(q_2+1)$ 条，且无重数遗漏。全体恰是导子 $q_1q_2$ 的最优 CM 包；两个实际 Galois 生成元可由上述 $L_j$ 定向。互反用逆会在各个 $h_j$ 引入一个负号，两者乘积保留。因逐父类已消掉常数，任选导子 $q_1q_2$ 的上提代表均给相同结果。因此 $\mathcal H$ 的第 $d$ 系数为 Sweeting 定义的 $2\lambda_b(q_1q_2,1)$，至多差选择本原 $\phi$ 与生成元带来的共同单位。特别不需 $p\nmid h(-d)$。若 $L_j$ 所选满同态使抽象生成元不同于原文，倍率也是 $A^\times$。

对于任意非基本 $d$，写 $d=d_0 h^2$（$-d_0$ 基本）。去掉向量 $x$ 的整内容后得到导子 $c\mid h$ 的最优嵌入，各权等于对应基本域的 Cartan 权至统一符号，因为乘以当地非零有理标量不改变该 Cartan，两个所选平方根只可差符号。对全父类最优和 $A_c$，$\ell\nmid c\,3p\cdot389q_1q_2$ 时写 $\eta=(\tfrac{-d_0}{\ell})$。当地 Bruhat--Tits 树上第一层有 $1+\eta$ 条保持导子的边（在全父类求和时给 $1+\eta$ 倍同和），余 $\ell-\eta$ 条升导子；其后每顶点有唯一降边与 $\ell$ 条升边。故
$$
 A_{c\ell}=(a_\ell-1-\eta)A_c,\qquad
 A_{c\ell^2}=a_\ell A_{c\ell}-(\ell-\eta)A_c,\qquad
 A_{c\ell^{n+1}}=a_\ell A_{c\ell^n}-\ell A_{c\ell^{n-1}}\quad(n\ge2).
$$
这些式采用与基本域一致的 Cartan 定向，颜色根号所致的统一符号另记。$\ell$ 处和 $q_j$ 处真实邻边可交换，故递推对上述带权的真正全和成立。三元格中 $h$ 的所有素因子都不在 $3p\cdot389q_1q_2$，且 $h$ 为奇数，所以递推涵盖全部。由此，若某个允许的 $d$ 的系数非零，则同一 $d_0$ 的基本系数非零。这里无须给一般模 $p$ 半整权形式套基本系数非零定理。

Sweeting, *Kolyvagin’s conjecture, bipartite Euler systems, and higher congruences of modular forms*（2021 预印本，2026 年作者版本）的 Definition 5.3.4、§8.2.7 使用上述经典导数定义；其 Theorem D 与 Corollary 8.2.8 对全精度非零及紧 Selmer 秩有更强陈述。本节不以该高精度定理为依据。对原通常全 $\Sha$，下面只使用已发表的模 $p$ 路径；不能先把一个被 $p$ 除过的高精度第一位当作原模 $p$ 导数非零。

最后核查局部核的性质。$T=\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 简单传递作用于 $\mathscr P=\mathbf P^1(\mathbf F_q)$。在
$$
0\to A {\bf1}\to A^{\mathscr P}\to A^{\mathscr P}/A{\bf1}\to0
$$
里，$\bar h_{x}$ 的边界为 $L$ 或 $-L$（依作用约定）。中项为诱导正规模，故 $H^1(T,A^{\mathscr P})=0$；$h_x$ 确给一个非零、整级数精度的商不变量。用特征零域替换 $A$，商的 $T$ 不变量为零。这解释为何上述模 $p^b$ 核不能由一个带同一 $T$ 协变的普通特征零局部函数给出，并不证明 $\mathcal H$ 已经非零。无穷多个 $p$ 上存在一对 $q_i$ 使此原形式模 $p$ 非零，仍待证明。

预印本原文：[Sweeting 作者稿](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/7/2334/files/2026/06/kolyvagin-conj.pdf)。下节独立使用 Wei Zhang, *Selmer groups and the indivisibility of Heegner points* (2014), §3.7、(4.10)、Theorem 5.2、Lemma 8.4。

### 1.1. 模 $p$ 的已发表途径

下述证明只取 $e=1$，独立于 Sweeting 的全精度定理。取 $E: y^2+y=x^3+x^2-2x$，其最小判别式为 $389$、$c_6=-856$，$(-c_6/389)=(78/389)=1$，故 $389$ 处分裂乘性、$w(E)=+1$；Tate 参数的 $389$ 赋值一使 $E[p]$ 在 $389$ 处分歧。以下取满剩余像的普通 $p>5$，再避开仅依固定层 $389$ 的有限重数与整格指数。

固定一个前稿允许的基本判别式 $D_K=-d$。由于 $\mathrm{GL}_2(\mathbf F_p)$ 的最大交换商为行列式，$\mathbf Q(E[p])$ 的唯二次子域是 $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$。$p\nmid d$，故能由 Chebotarev 取素于 $389p d q_1q_2$ 的 $r$，在 $K$ 惰性，且实 Frobenius 共轭于 $\mathrm{diag}(-1,-a)$，$a\in\mathbf F_p^\times\setminus\{\pm1\}$。行列式给 $r=a\bmod p$。这样 $r$ 是符号 $-$ 的 admissible prime。Zhang Thm 2.1（Ribet、Diamond–Taylor）升到真正层 $389r$ 的特征零新形式 $g$，在 $r$ 的特征值 $U_r=-1$，其余包括 $389$ 的特征值与原同余；$\pm1$ 在剩余域不同，故旧 $U_{389}=+1$ 亦原样保留。新的两个局部根数分别为 $-1,+1$，无限根数 $-1$，故 $w(g)=+1$。其剩余 Hecke 域 $k_0=\mathbf F_p$，满剩余像、普通性、$p\nmid 389r d$ 都保持。Zhang 的 Hypothesis ♡ 满足：两个乘性素数在 $K$ 均惰性、$N^+=1$，$389$ 真剩余分歧，$r\not\equiv\pm1\bmod p$，没有平方整除层的素数。增大 $p$ 避开有限集合不影响所需无穷素数门。

取 $V=E[p]$。在 $\mathbf Q_r$，$V$ 不分歧且既无 Frobenius 特征值 $1$ 也无 $r$，故未分歧和 tame 商均零，$H^1(\mathbf Q_r,V)=0$。在 $K_r$ 上本不为零，两条不同的有限/奇异局部线须保留。Zhang **Theorem 5.2** 在共同 $k_0$ 结构上给所有旧位置（包括 $p$）相同的有限条件，在 $r$ 把原未分歧线换成奇异线。原 $\mathbf Q$ 的每个通常 $\mathrm{Sel}_p$ 类在这里都限制为零；$[K:\mathbf Q]=2$ 给限制单射。故
$$
 \mathrm{Sel}_p(E/\mathbf Q)\otimes_{\mathbf F_p} k_g
       \longhookrightarrow \mathrm{Sel}_{\mathfrak p_g}(A_g/K)^+ .
$$
该句含原 $\Sha$ 槽，并未选取两个已知点为子空间代替全槽。

现在在判别式 $389r$ 的真正不定 Shimura 曲线上取 $n=q_1q_2$ 导子的 CM 点及 $g$ 的导出 Heegner 类 $c_g(n)$。Zhang §3.7 的 $D_\ell=\sum j\sigma_\ell^j$ 与所有 $\mathrm{Pic}(\mathcal O_K)$ 上提代表之和正是定义的模 $p$ 双对数。$r$ 在 $K[n]/K$ 完全分裂，因为 $r$ 惰性、$(r)$ 是与 $n$ 互素的真有理主理想，给相对环类群平凡。故所有点可在同一 $K_r$ 完备化并行取导数。按 Zhang §4.2 式 (4.10) 的坏约化一侧，其每个正向 CM 标的奇异 Kummer 坐标为 $\phi(\mathrm{Sp}_r x)$，相差共同非零标量。这里单素升层采用 Bertolini–Darmon, *Iwasawa’s Main Conjecture for elliptic curves over anticyclotomic $\mathbf Z_p$-extensions*, *Annals* 162 (2005), Prop. 5.13、5.14，以及 Thms 5.15、5.17、Cor. 5.18(1) 的模 $p$ 证明。其 §5.6 的 Iwasawa 表述另有 $p\mid N^+$ 的设置，不能将该设置略掉后直接援引原陈述。此处具体如下：固定 $389$ 字符群在原 $f$ 理想处自由秩一，由特征零 JL 重数一并避开固定整格与 Hecke 阶的有限指数取得，完全不依赖 $r$。Prop. 5.13、5.14 对任意 $M^+$ 的图描述，其核与余核为 Eisenstein；在该非 Eisenstein 理想约化后，两个顶点坐标上的算子为
$
 U=\begin{pmatrix}a_r&-1\\ r&0\end{pmatrix},\qquad a_r=-(r+1).
$
两个特征根为 $-1,-r$。因 $r\not\equiv\pm1$，$(U^2-1)$ 的商只有 $-1$ 槽，且左向量 $(1,1)$ 给此一维商，两顶点坐标的像均非零。因此分量群商为 $\mathbf F_p$。再用该文 Thm 5.17 的 Tate 均一化及剩余半单性证明：若整个剩余 Tate 商含 $k$ 份 $V$，其 $K_r$ 奇异局部维数为 $k$，而均一化的正合列把它限制在上述一维分量商；非零商又给 $k\ge1$，故 $k=1$。同一正合列给分量商到 $H^1_{\rm sing}(K_r,V)$ 的同构，这就是 Cor. 5.18(1) 的局部证明。在上述步骤中没有使用 $p\mid N^+$；Zhang 在 $p\nmid N$ 的 (4.10) 正使用这一分量图。取 $g$ 的 $\mathfrak p_g$-optimal 参数化后，剩余 Tate 映射非零，因绝对不可约而为同构；只差一个公共非零标量。于是两份原判别式 $389$ 顶点中所定那一份的线性坐标正由原本原 $\phi$ 计算。Hecke 等变的次数零修正按 Zhang Remark 6 取一个素于剩余理想的平滑算子；非 Eisenstein 性给适当素数，其增益为非零公共标量。因此只用了 (4.10) 的单条分量图；没有把需要两个 admissible 素的 (4.5) 原样套在单素上。对全相容 $D_n$ 和全父类上提代表施线性性，如原文 (4.11) 后的论证，
$$
  \partial_r c_g(q_1q_2)=u\,A_1,\qquad u\in k_g^\times ,
$$
其中 $A_1$ 是原方向的基本判别式两素矩，$u$ 与被求和的父标与两条边均无关。

若 $A_1\ne0$，则 $c_g(q_1q_2)\ne0$，残余系统 vanishing order $\nu\le2$。Zhang Lemma 8.4(1) 给整个 $\mathrm{Sel}^{\epsilon_\nu}$ 维数 $\nu+1$、相反整个 eigenspace 维数至多 $\nu$，(3.24) 为 $\epsilon_\nu=w(g)(-1)^{\nu+1}$。当 $\nu=0,1,2$，正分量分别至多 $0,2,2$。从而 $\dim_{\mathbf F_p}\mathrm{Sel}_p(E/\mathbf Q)\le2$。R2 和 Kummer 正合列给等号、精确秩二、$\Sha(E/\mathbf Q)[p]=0$，从而 usual FULL $\Sha(E/\mathbf Q)[p^\infty]=0$。这是本稿实际主接口，只需所构造模 $p$ 形式的一个系数非零。Sweeting 的全精度陈述仅作文献对照，不用于上述结论。

已发表原文：[Wei Zhang (2014)](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)；[Bertolini–Darmon (2005)，作者全文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/27.Main-conjecture/pub27.pdf)，[期刊记录](https://annals.math.princeton.edu/2005/162-1/p01)。
