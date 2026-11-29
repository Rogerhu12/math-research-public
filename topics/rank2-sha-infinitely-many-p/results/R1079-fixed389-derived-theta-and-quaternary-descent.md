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

## 2. 原两惰性对数核的有限 Fourier 变换、固定层四元 theta 与模 p 非零门

**状态。** 本节的局部恒等及整下降在模 $p^e$ 成立；通常全 $\Sha$ 的无条件后果只使用原始 $J\bmod p$，不将除去高精度共同内容后的首位换入§1。无穷研究素上的原 $J\bmod p$ 非零仍待证明。

取§1的 $E=389{\rm a}1$、本原 Brandt 向量 $\phi$、父顶点 $i$、端点 $i(v_1,v_2)$。在 $A=\mathbf Z/p^e$ 中假设 $a_{q_j}=q_j+1=0$。可忠实平坦地添入所需素于 $p$ 阶单位根。固定正平方自由非方 $c$，$(c/q_j)=-1$，$M=q_1q_2$。选两 $q_j$ 在固定坏处的同余以固定 $M$ 的单位平方类；例如 $c=2$ 时二者取 $3\bmod8$、在 $3,389$ 取同一平方为一的剩余。假定研究 $p$ 素于固定坏处与下文辅助全层。

**局部三元 Fourier。** 记 $\mathscr P=\mathbf P^1(\mathbf F_q)$，$W=A^{\mathscr P}/A{\bf1}$，$e_q(t)=\zeta_q^t$。对非方 $a$ 固定根 $\eta_a$，对 $x^2=a$ 令其 $\eta_a$-特征直线为 $z=s+t\eta_a$，$s\in\mathbf F_q,t\ne0$，在指定框架下
$$
 x=t^{-1}\begin{pmatrix}s&at^2-s^2\\1&-s\end{pmatrix}.
$$
取 $h_{a,x}(v)=L((v-z)/(v-\bar z))$、$h_{a,x}(\infty)=0$，$L$ 是范数一群上的满同态。商 $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 到范数一群由 $t\mapsto t/\bar t$ 同构；选特征直线及原 Artin 倒号固定与§1的同号或反号。更换 $\eta_a$ 给负号。对 $g\in \mathrm{PGL}_2(\mathbf F_q)$，分式线性变换交比只使 $h_{a,gxg^{-1}}-g h_{a,x}$ 为常数，故商值精确协变。改变原点的常数在每条父边另一轴固定时由 $T_q\phi=a_q\phi=0$ 消去。

定义 $\widehat h_a(y)=\sum_{x^2=a}e_q(\operatorname{Tr}(xy))[h_{a,x}]\in W$。若 $y^2=b$ 非方，置 $k=\eta_a/\eta_b\in\mathbf F_q^\times$。$T_y$ 共轭 $x$ 的轨上相位恒定。除 $x=\pm ky$ 外每轨都是自由 $T_y$ 轨。实际迹零矩阵的稳定子是 Cartan。两个不同 Cartan 不共非恒等项目，因为两边的整套代表矩阵分别在一个交换二次代数内，若共一个非标量代表，其实际矩阵中心化子已唯一确定该二次代数。自由轨的 $W$-范数为零，因为 $T_y$ 在 $\mathscr P$ 上单传递，任意函数的范数为常数。只剩两个相反的交换点，于是
$$
 \widehat h_a(y)=(e_q(2kb)-e_q(-2kb))[h_{b,y}].
$$
括号在研究位为单位，因 $\zeta_q^{4kb}$ 约化后仍具 $q$ 阶。若 $y=\mathrm{diag}(u,-u)$，令 $A_u=\sum_w e_q(2uw)L((w+\eta_a)/(w-\eta_a))$。写 $s/t=w$，$v=0$ 得 $(q-1)A_u$，$v=\infty$ 得 $0$。其余 $v$ 随 $t$ 取遍非零元，得 $-A_u$，因全部 $w$ 的 Cartan 对数和为零。所以 $\widehat h_a(y)=A_u[\delta_\infty-\delta_0]$，用的是 $q=-1$ 于 $A$。幂零样本 $y=E_{12}$ 有 $\operatorname{Tr}(xy)=1/t$，固定 $t$ 的全部 $s$ 的对数和为零，故所有幂零频率及 $y=0$ 全零。其余样本由共轭给出。

**四元式。** 对 $q\mid M$ 固定 $\eta^2=c$，令 $\Phi_q(x,n)=[h_{cn^2,x}]$ 支撑在 $n\ne0$ 且 $x^2=cn^2$，取根 $n\eta$。取 $V=B^0\oplus\mathbf Q$ 及 $Q'(x,n)=(\mathrm{Nr}(x)+cn^2)/M$。设
$$
 J_{q_1,q_2,c}(\tau)=\sum_i {1\over|\Gamma_i|}
  \sum_{x\in\mathcal L_i,\,n\in\mathbf Z}
  \sum_{v_1,v_2}\phi(i(v_1,v_2))
       \Phi_{q_1}(x,n)(v_1)\Phi_{q_2}(x,n)(v_2)
     {\bf1}_{\rm fixed}(\mathrm{Nr}(x)) e^{2\pi i Q'(x,n)\tau}.
$$
取§1固定 $2,3,389$ 的支撑条件，此处不作 $p$-depletion。两个商可任选原代表，因常数逐边已消。每项指数为整数。格余类 theta 的 $S,T$ 变换可见 F. Strömberg, *Weil representations associated to finite quadratic modules*, §5，https://arxiv.org/abs/1108.0202 ，亦可由 Poisson 公式给出。

在 $q$ 部，以 $q\mathcal L$ 作辅助整格，缩放二次型的对偶是 $\mathcal L$，判别模是四维 $\mathbf F_q$ 空间，二次型为 $\ell_q(\mathrm{Nr}(x)+cn^2)/q$，其中 $\ell_q$ 是由 $M/q$ 给出的非零单位。Fourier 配对取 $\ell_q(-\operatorname{Tr}(xy)+2cnm)$。若 $y^2=cs^2$、取根 $s\eta$，三元实式给出未归一的四元 Fourier 和
$$
 [h_{cs^2,y}]\sum_{n\ne0}
 (e_q(-2\ell_q c n s)-e_q(2\ell_q c n s))e_q(2\ell_q c n m)
 = q(\mathbf1_{m=s}-\mathbf1_{m=-s})[h_{cs^2,y}]
 = q\Phi_q(y,m).
$$
对 split $y$，留下一个仅依其两个特征值、$m$ 的标量乘 $[\delta_{v_+}-\delta_{v_-}]$，互换两特征值时总函数相同。幂零和零频率全零。归一 Fourier 尺度为 $q^{-2}$，Gauss 指数为 $-1$：split 坐标 $\mathrm{Nr}(x)=-x_0^2-x_1x_2$ 的 Gram 行列式为平方 $1/4$，四元类为 $c$，四个一维 Gauss 因子及缩放 $\ell_q$ 给 $(c/q)=-1$。因此 $\omega(S_q)$ 的 inert 部是 $-q^{-1}\Phi_q=\Phi_q$。上幺子在本支撑相位为一，同时单位缩放 $(x,n)$ 保持选根。

逐全局系数核 split 余项。固定 $\mathrm{Nr}(y)$、$m$，再固定 $y$ 的内容与最优嵌入导子。若 $y\bmod q$ split 正则，则其二次阶在 $q$ 处分裂且导子素于 $q$。两个固定线即此阶上 $\mathfrak q,\bar{\mathfrak q}$ 两个可逆素理想给出的保持导子的边。各自作用都置换同一完整最优类群轨。另一 $q'$ 处的框架变化只加常数，由原 $a_{q'}=0$ 消去。固定处的其他条件只依范数。故两线差逐完整类群轨全消。此处不要求 Fourier 余项逐函数为零；实际在两方向的全迹才消。

于是每处一次局部 $S_q,T_q$ 变换后的全局 $q$-展开等于原形。在固定处可取共同 $\Gamma_0(L_c)$：在 $2,3,389$ 及 $c$ 的支持用格的有限余类及其对偶支持取界；$M^{-1}$ 在这些处为单位，不改变共同正规层界。上幺子保留整支撑，单位缩放保留 $\mathrm{Nr}(x)$ 的颜色，充分深的下幺子通过有限 Fourier 在整个对偶支撑上相位为一。其单位对角的 Weil 角色等于四元判别角色 $\chi_{\operatorname{disc}(\mathbf Q(\sqrt c))}$，特别 $c=2$ 取 $\chi_8$。这里单一 $\Gamma_0$ 与角色可直接核，而非由深主同余群猜得。对 $v\mid 2\cdot3\cdot389\cdot c$，取 $\Lambda_v=\mathcal L_{i,v}\oplus\mathbf Z_v$ 及其范数颜色函数 $F_v$，选择固定 $k_v$ 使 $F_v$ 按 $v^{k_v}\Lambda_v$ 的余类常值。所有 $M$ 在此为单位；$Q'$ 在原支撑取整，所以 $n(\mathbf Z_v)$ 固定它。实际 $Q'$ 的 Fourier 变换支撑在 $(v^{k_v}\Lambda_v)^\vee$，与 $M$ 的单位变化无关；取固定 $h_v$ 使 $v^{h_v}Q'$ 在该对偶支撑上取整，便得下幺群 $\bar n(v^{h_v}\mathbf Z_v)$ 固定。对 $u\in\mathbf Z_v^\times$，$F_v(ux,un)=F_v(x,n)$，因为 $d\mapsto u^2d$ 保持所有范数颜色，二进处用 $u^2\equiv1\pmod8$。rank 四的单位对角 Weil 因子为 $(c,u)_v$：原迹零范数的行列式为平方，而 $M^{-4}$ 仍为平方。$K_0(v^{h_v})$ 的上下幺及单位对角分解遂给精确二次角色；取 $L_c$ 为这些固定 $v^{h_v}$ 的共同倍数（含所需 $4c$）即得上述 $\chi_{\operatorname{disc}(\mathbf Q(\sqrt c))}$。即使只保留主同余群层，整指数 $T$ 不变也已给固定 $\Gamma_1$，后面的非零门在其全部固定角色直和上同样成立。

在 $q$ 处有限 Weil 数据因子化过 $\mathrm{SL}_2(\mathbf F_q)$，由 $S,T$ 生成。CRT 可使相应模群元素只在当前 $q$ 作用、固定其余有限层。添非 $p$ 阶单位根、取固定 prime-to-$p$ 辅助全层以除自同构后，用模 $p^e$ 的整 $q$-展开原理识别截面。开模曲线上全层遗忘是有限 étale 忠实平坦覆盖，以上截面对甲板群不变便逐步下降；没有除以群阶。尖点通过 Tate 参数处理，整格余类在所有尖点有整展开，下降截面亦正则（局部只允许高层规则且甲板不变的 Tate 幂级数）。故 $J$ 的模形式空间可取权二、上述 Nebentypus，level 与 $q_1,q_2,p,e$ 无关。

在 $J$ 的第 $t$ 个系数内，$\mathrm{Nr}(x)=Mt-cn^2$；若 $t/c$ 是研究位非方，则 $M\equiv1\bmod p$ 强迫每项范数素于 $p$。当 $e=1$ 且该系数非零时，沿固定 $n$ 分组，至少一个§1的原双对数 theta 系数模 $p$ 非零；用§1完整 Hecke 树回到基本判别式，再用§1已核适用条件的 Bertolini–Darmon 分量图及 Zhang 模 $p$ 论证，得通常全 $\Sha(E/\mathbf Q)[p^\infty]=0$。$e>1$ 的非零不在此直接推出同一结论。目前还未证明对无穷研究素有这样的 $t$。亦需保留固定 $c$ 的原特征：若以 $\omega_g=\chi_c$ 的固定 $g$ 尝试普通对角周期，正 Asai 由 tensor induction 计算为 $\mathrm{As}^+(\mathrm{BC}_{\mathbf Q(\sqrt c)}g)=\mathrm{Sym}^2g\oplus(\det g\otimes\chi_c)$，其中后一角色在幺正归一下平凡，对原 $f$ 普通三重积仍含 $L(f,1)$。本稿没有把已构造的两个真实对数余项换成该普通周期。

### 2.1. 固定层消去研究位的平方类条件

只需模 $p$，并令 $p$ 大于一切固定层的坏素数及 Sturm 界。固定层的权二 Katz 空间此时可由特征零的固定整格约化取得：在固定模曲线的整模型上对有限生成的 coherent cohomology 避开基变换的有限扭素，即得 $H^0$ 的基变换。可取经典所有 newforms、老形 $g(d\tau)$ 及 Eisenstein 本征系统的基，添入固定系数域并避开该基在整格内的固定指数。所用好 Hecke 算子在同一 oldpacket 上为相同标量。若保留 Eisenstein 部分，所有双 Dirichlet 字符在研究位不分歧，以下惯性迹仍为 $t_o$。

固定一个驯惰性元素 $\sigma$，使基本二级特征 $u=\omega_2(\sigma)$ 生成 $\mathbf F_{p^2}^\times$，记 $a=u^{p+1}$。权二、层素于 $p$ 的半单剩余表示限制于惯性：普通型为 $\{1,\omega\}$，非普通型为 $\{\omega_2,\omega_2^p\}$，故所有本征系在同一 $\sigma$ 的迹只可能 $t_o=1+a$ 与 $t_s=u+u^p$（Deligne–Fontaine；见 Edixhoven, *The weight in Serre's conjectures on modular forms*, Invent. Math. 109 (1992), 563–594, Theorems 2.5–2.6，https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html ）。此处所有固定 Dirichlet 角色在研究位惯性上为一；普通型中的非分歧因子也在同一惯性元素上为一。先添全部固定系数域并排其判别式及固定本征基指数的素因子，系数嵌入只交换二级基本特征的两个共轭，$t_s$ 仍在 $\mathbf F_p$ 且不变；野上三角部分不改变迹。二者非零，因为 $a$ 是 $p>5$ 的生成元，且 $u^{p-1}$ 为阶 $p+1$ 的元素。$t_s\ne\pm t_o$：否则 $u$ 是 $(X\mp1)(X\mp a)$ 的根，与 $u\notin\mathbf F_p$ 矛盾。

在全固定层本征系的剩余域、固定角色域及 $\boldsymbol\mu_p$ 的合成 Galois 域以 Chebotarev 选择同一好素数 $\ell$，其 Frobenius 与 $\sigma$ 共轭。于是 $(\ell/p)=-1$，且所有好 $T_\ell$ 的剩余特征值都在上面两个值中。可插值 $P\in\mathbf F_p[X]$ 使 $P(t_o^2)=t_o^{-1}$、$P(t_s^2)=t_s^{-1}$，所以
$$T_\ell P(T_\ell^2)=1$$
在整个固定层的权二剩余空间上成立。傅里叶系数公式 $a_n(T_\ell H)=a_{\ell n}(H)+\chi_c(\ell)\ell a_{n/\ell}(H)$ 表明，在 $p\nmid n$ 范围，每一个 $T_\ell$ 奇次将模 $p$ 的平方类支持与非平方类支持交换。若非零 $H$ 的全部 $p$-单位正指数只支持两类之一，则此恒等将之送到另一类，故所有 $p$-单位正系数都应为零。对 $J$ 来说其常数项本就为零（实无穷正定，$x=n=0$ 被当地支撑排除）。固定 Sturm 界小于 $p$，于是 $J=0$，矛盾。故对于足够大的 $p$，原 $J\bmod p$ 一旦非零，就有适用于§1的已发表原典证明的一项 $(t/c\,|\,p)=-1$ 非零正系数。高精度中除去最小共同 $p$ 次后得到的第一位未必是原 $J\bmod p$，不将那种第一位代入 Zhang 模 $p$ 证明。

## 3. 行列式上的源核

设 $B$ 是判别式 $389$ 的定四元数代数，$R_i$ 是极大整环。令 $f$ 为曲线 $389{\rm a}1$ 的归一化新形式，$\phi$ 为对应的本原整 Brandt 本征函数。沿用 R1079 §1 的辅助素 $q_1,q_2$，记 $M=q_1q_2$、$A=\mathbf Z/p^e$。令 $p>5$，$q_j$ 相异且在以下固定虚二次域 $K$ 中惰性，满足 $q_j+1=a_{q_j}(f)=0$ 于 $A$。若还要使有限个固定代数数在剩余域中为 $p^e$ 次幂，可在包含 $E[p^e]$、$K$、$\mu_{p^e}$、这些数的 $p^e$ 次根及其共轭的有限 Galois 扩张内取复共轭 Frobenius。它在 $K$ 非平凡、在 $E[p^e]$ 上迹零、行列式为负一，其平方为一。由 Chebotarev 可取相异且任意大的两素；每次略去所有固定格子的分母。

在 CM 父 $i$ 的每个 $q$ 处，记 $h(v)=L_*(t)$，其中 $t\cdot o=v$，$L_*$ 是 $\mathbf F_{q^2}^\times/\mathbf F_q^\times\to A$ 的满同态。$\sum_{v\in\mathbf P^1}h(v)=0$，因为每个对数值出现相同次数且 $p$ 奇。在 $M_2(\mathbf F_q)$ 上令
$$
F_q(C)=\mathbf1_{\operatorname{rank}C=1}\,h(\ker C).
$$
对固定直线 $u$，子平面 $V_u=\{C:C u=0\}$ 在 $\det$ 的极化形式下自正交。这是因为其维二、行列式恒零，而极化在全空间非退化。未归一有限 Fourier 对 $1_{V_u\setminus 0}$ 给 $q^2 1_{V_u}-1$，与配对乘任何非零标量相容。乘 $h(u)$ 求和时自由常数消去，在零矩阵处其余也消去。故 $\widehat F_q=q^2F_q$ 在各秩上逐点成立。分裂四元数范数的 Weil 指数为正一。对除以 $M$ 的范数，归一有限 Fourier 和上幺矩阵均固定 $F_q$。同一式在特征零对任一非平凡乘法角色在 Cartan 扭集上的取值也成立，因为其和为零。

取 $I_{ij}=B\cap g_j\widehat R g_i^{-1}$ 为从父 $i$ 到靶 $j$ 的态射格，$Q_{ij}=\mathrm{Nrd}/\nu_{ij}$ 为整次数，$\nu_{ij}$ 是正的一维范数理想生成元。求和中每个靶通过 $w_j=|R_j^\times|$ 个同构重复。定义
$$
\mathcal B_i(S)=\sum_j{S(j)\over w_j}\sum_{\gamma\in I_{ij}}
 F_{q_1}(\gamma)F_{q_2}(\gamma)\,q_\tau^{Q_{ij}(\gamma)/M}.
$$
所有非零项的指数为整数。两动处由已证 Fourier 式下降。其余分裂素处为偶整自对偶的行列式格，包括 $2$；在 $389$ 处分歧极大整环的范数格有对偶 $\mathfrak P^{-1}$、级 $389$。维四判别平方，所得平凡特征。对四元数理想的局部主生成元换基只将二次型乘当地单位。这给固定权二空间 $M_2(\Gamma_0(389);A)$，下降可按 R1079 §2 的有限 étale 整下降。常数项零。

若 $(t,389M)=1$，第 $t$ 系数是
$$
\sum_{v_1,v_2}h_1(v_1)h_2(v_2)(T_t S)(i(v_1,v_2)).
$$
确实 $Mt$ 次同源在各 $q_j$ 核唯一给出已选直线，其余 $t$ 次核按完整 Brandt 多重数计算。$\gamma$ 的靶同构恰消 $w_j$。因此在 $S=\phi$ 时等于 $a_t(f)H_i$。固定 Sturm 界为 $65$，取 $q_j>65$ 即在整个固定空间有 $\mathcal B_i(\phi)=H_i f$。类似地，对任何固定好 Hecke 算子，由系数的 Hecke 乘法与 Sturm 有 $\mathcal B_i(T_\ell S)=T_\ell\mathcal B_i(S)$；取 $q_j$ 避开这些 $\ell$ 及 Sturm 检查涉及的素。全 $q$ 层无需抽去任何理想类。

例如 $K=\mathbf Q(\sqrt{-43})$ 类数一，$(-43/389)=(2/43)=-1$，可用单一 CM 父，另一 $389$ 方向使两条对数同时变号。下节改用有两个必要父的域，使另一槽有固定、纯粹的非零对偶周期。usual full $\Sha$ 的反推在此只用 $e=1$ 的原 R1079 §1 的 Zhang 模 $p$ 论证。


## 4. 两 CM 父及固定对偶

以下 $K=\mathbf Q(\delta)$，$\delta^2=-15$，$\mathcal O=\mathbf Z[(1+\delta)/2]$，$\alpha=(1+\delta)/2$。判别式 $-15$ 的两约化形式 $[1,1,4]$、$[2,1,2]$ 给类数二。取 $\mathfrak a\mid 2$ 使 $\mathfrak a^2=(\alpha)$，令 $\theta=2/\alpha$，则 $\bar{\mathfrak a}=\theta\mathfrak a$，$N\theta=1$，$\theta=4\bmod\delta$。取 $\psi$ 为二元类群的非平凡属特征，对应判别式分解 $-15=5(-3)$。曲线 $E^{(5)},E^{(-3)}$ 的两个中央值均非零。在 Cremona 的 allbsd 原表，$9725{\rm a}1$ 的最小模型为 $[0,-1,1,-58,143]$，其精确 $L/\Omega=4$；$3501{\rm b}1$ 的模型为 $[0,0,1,-21,-27]$，精确 $L/\Omega=2$。表见 John Cremona ecdata 的 allbsd.00000-09999，数据解释见 https://johncremona.github.io/ecdata/ 的 Table FOUR。两模型由原式的二次扭及平移 $x\mapsto x-2,x+1$ 各得。Gross, *Heights and the Special Values of L-series*, Proposition 11.2、Corollary 11.3（印刷页 164–166，https://wstein.org/papers/bib/Gross-Heights_and_the_Special_Values_of_L-series.pdf ），亦可直接用蔡丽、舒捷、田野 *Explicit Gross–Zagier and Waldspurger Formulae* (2014), Theorem 1.10（https://arxiv.org/pdf/1408.1733 ，此处 $F=\mathbf Q,c=1,N=389,(D_K,N)=1$，判别分歧为 $389,\infty$）的本原最优嵌入环类周期公式在 $389$ 惰、其余极大整环境下将 $\left|\sum_i\psi(i)\phi(i)\right|^2$ 与这两个非零中央值之积相连；其固定正因子不影响非零。记这个周期为 $P_\psi$. 在 Hecke 函数格上取质量内积 $\langle u,v\rangle=\sum_j u(j)v(j)/w_j$。有限 Hecke 代数中有投影 $e_f$，可选为固定好 Hecke 算子的有理多项式，避开分母与 $\langle\phi,\phi\rangle$ 的有限素集。定义 $S_\psi(j)=w_j\sum_{b:i_b=j}\psi(b)$，则 $e_f S_\psi=C\phi$，$C=P_\psi/\langle\phi,\phi\rangle$ 是非零固定数。全 parent 始终取 $\sum_i$，两类均权一。于是
$$
 e_f\sum_{i=0}^1\mathcal B_i(S_\psi)=C(H_0+H_1)f .
$$
这里直接使用 §1.1 的局部已发表途径，而不调用 §1 的三元级数所选 $3\nmid d$ 支撑。对 $K=\mathbf Q(\sqrt{-15})$，$p>5$ 给 $p\nmid D_K$、单位群仅 $\{\pm1\}$；$389$ 惰性，所选 $r$ 亦惰性且 $r\not\equiv\pm1\bmod p$，$N^+=1$。Zhang 的所有假设及 $H^1(\mathbf Q_r,E[p])=0$ 如 §1.1，$3,5$ 只在 $K$ 中分歧、均不整除新层 $389r$，不引入新条件。两个 CM 父按同一环类迹给 $\partial_r c_g(q_1q_2)=u(H_0+H_1)$；不加属权。故该和模 $p$ 非零仍迫 usual full $\Sha(E/\mathbf Q)[p^\infty]=0$。若 $p$ 是原坏素，则上式为零。$P_\psi$ 仅位于对偶槽；此处没有把 $H_0-H_1$ 当作坏条件。


## 5. 实际四张 CM 乘积

取 $B=K+jK,\ j^2=-389,\ ju=\bar u j$。此 Hilbert 代数仅在 $389,\infty$ 分歧；在 $3,5$，$-389$ 局部是平方，在 $2$，$K$ 分裂。可固定父极大环
$$
 R=\{Z/\delta+jW/\delta:\ Z,W\in\mathcal O,\quad Z\equiv W\bmod\delta\}.
$$
原子环 $\mathcal O+j\mathcal O$ 的约化判别为 $15\cdot389$，在所写 $R$ 中指数 $15$。乘法公式 $(z+jw)(u+jv)=(zu-389\bar wv)+j(\bar z v+wu)$ 给
\[
 Z_{\rm new}=(ZU+389\bar W V)/\delta,\qquad
 W_{\rm new}=(WU-\bar ZV)/\delta .
\]
两个分子模 $\delta$ 都为零。若 $Z=W+\delta A,U=V+\delta B$，其差为 $\delta(A-\bar A)V+\delta^2AB+390\bar W V$；因 $A-\bar A\in\delta\mathcal O$、$390\in15\mathbf Z=(\delta^2)$，被 $\delta^2$ 整除，故新坐标仍胶合。故 $R$ 是判别 $389$ 的极大环，且 $R\cap K=\mathcal O$。两个父和靶分别以 $i,j=0,1$ 的 $\mathfrak a^i,\mathfrak a^j$ 标记。真实态射格 $\mathfrak a^jR\mathfrak a^{-i}$ 中有
$$
 Z\in\mathfrak a^{j-i},\qquad W\in\bar{\mathfrak a}^{\,j}\mathfrak a^{-i},\qquad
 Z\equiv W\bmod\delta,\qquad Q_{ij}={N Z+389N W\over15\cdot 2^{j-i}} .
$$
这里 $\mathfrak a^jR\mathfrak a^{-i}$ 指这些局部平移的全局交格；它不要求 $\mathfrak a$ 全局主。在 $2$ 处选其局部生成元 $\lambda$，左乘 $\lambda^j$ 对 $j$-坐标乘 $\bar\lambda^j$，右乘 $\lambda^{-i}$ 同乘两坐标，给上述两理想。在其余处 $\mathfrak a$ 为单位理想，特别在 $3,5$ 处原胶合完全保持；范数理想比恰为 $2^{j-i}$。

在 $q$ 的分裂矩阵表示，$\gamma=z+jw$ 给 $\left(\begin{smallmatrix}z&-389\bar w\\w&\bar z\end{smallmatrix}\right)$。行列式为零秩一时，$z,w$ 都非零，$r=-v_2/v_1=-z/(389\bar w)$ 满足 $Nr=-1/389$。若 $L_N(t/\bar t)=L_*(t)$，置 $\lambda_q(y)=L_N(y/\bar y)$。则
$$
 h(v)=-L_N(r/r_o)=-\tfrac12\lambda_q(ZW)+\tfrac12\lambda_q(r_o).
$$
因为 $K_q^\times$ 的 $t$ 对该直线比的作用为 $\bar t/t$，且 $\lambda_q(\delta)=0$。起点自由且不同选择逐 $a_q\phi=0$ 在投影后等同。对下列精确未投影稿，明确选取 $\lambda_q(r_o)=0$ 的起点：固定范数的 $r$ 是范数一群的扭集，$\lambda_q$ 在该群上为满同态的二倍，所以可选。另以开头的 Chebotarev 真选素使 $\lambda_q(\theta)=\lambda_q(\alpha)=0$。

在 $i=j$ 两格，将 $(1,1)$ 的 $W$ 换成 $\theta W'$，两者均用单位理想 $\mathcal O$ 的 $Z,W'$。在 $i\ne j$ 两格，$(0,1)$ 的 $W$ 换成 $\theta W'$，$(1,0)$ 将两坐标均乘 $\alpha$，两者均用 $\mathfrak a$ 的坐标。归一的范数每次恰不变，对数的固定平移由真实选素为零。两组的靶符号各给同一胶合差
$$
 {\bf1}_{Z\equiv W\bmod\delta}-{\bf1}_{Z\equiv4W\bmod\delta}.
$$
若两坐标在 $5$ 上的分歧素理想中为零，胶合差已零；若两坐标在 $3$ 上的分歧素理想中为零，变换 $Z\mapsto-Z$ 将两个可能条件互换，范数和实际两对数不变。其余非单位格两项都无。对单位，$(\mathcal O/\delta)^\times=(\mathbf Z/15)^\times$ 阶八，符号偶性只保留 $\eta(-1)=1$ 且 $\eta(4)=-1$ 的两个角色
$\eta=\chi_{-3}\chi_{5,4}^{\pm1}$，每条的系数为 $1/4$。

对于 $I=\mathcal O,\mathfrak a$ 与 $S\subset\{1,2\}$，令
$$
 T_{\eta,I,S}(\tau)=\sum_{\substack{Z\in I\\(Z,15M)=1}}\eta(Z\bmod\delta)
 \prod_{r\in S}\lambda_{q_r}(Z)\,q_\tau^{NZ/N(I)} .
$$
这里互素是对所列各素均为单位，$N\mathfrak a=2$。记 $T^{(389)}(\tau)=T(389\tau)$，定义 $U_n(\sum b(m)Q^m)=\sum b(nm)Q^m$。在 $\mathcal O$ 上共轭保持 $\eta$、翻转每条 $\lambda$，故两单角 $T_{\eta,\mathcal O,\{r\}}=0$；在 $\mathfrak a$ 上 $Z\mapsto\theta^{-1}\bar Z$ 保持格及范数，乘 $\eta(\theta^{-1})=-1$，翻转每条 $\lambda$，故 $T_{\eta,\mathfrak a,\varnothing}=T_{\eta,\mathfrak a,\{1,2\}}=0$。把两个 $(-1/2)$、胶合 $1/4$ 与两靶完整计数合起来，若
$$
 \mathcal D={1\over16}U_{15}\sum_\eta\Big[
 T_{\eta,\mathcal O,12}T_{\bar\eta,\mathcal O,\varnothing}^{(389)}
 +T_{\eta,\mathcal O,\varnothing}T_{\bar\eta,\mathcal O,12}^{(389)}
 +T_{\eta,\mathfrak a,1}T_{\bar\eta,\mathfrak a,2}^{(389)}
 +T_{\eta,\mathfrak a,2}T_{\bar\eta,\mathfrak a,1}^{(389)}\Big],
$$
则逐系数 $U_M\mathcal D=\sum_i\mathcal B_i(S_\psi)$。在 $q\mid M$ 处，$M\mid Q_{ij}$ 与两坐标均单位恰是需要的秩一条件，即使 $q^2$ 整除原次数也成立。


## 6. 一个完整外部系数

在 $\mathcal D$ 的第 $28$ 格，$15\cdot28=420=389+31$。$\mathfrak a$ 的最小归一范数为二，因为 $2$ 在 $K$ 分裂且无范数二的整元。因此只有单位理想格上的 $W=\pm1$，$NZ=31$ 的解为 $Z=\pm(4\pm\delta)$：写 $Z=(s+t\delta)/2$，$s^2+15t^2=124$ 强迫 $|t|=2$、$|s|=8$。对每个 $Z$ 恰有一个 $W$ 给负胶合，无正胶合。于是
$$
 [q_\tau^{28}]\mathcal D=-\lambda_{q_1}(4+\delta)\lambda_{q_2}(4+\delta).
$$
固定 $p>43$ 避开上述常数，并可在两个辅助素都使此值为单位。令 $b=(4+\delta)/(4-\delta)$。其除子在两分裂 $31$ 素上的阶数为 $\pm1$，而先前根号的数在这些素处都是单位。$E[p^e]$ 在 $31$ 未分歧，$\mu_{p^e}$ 及上述单位的 $p^e$ 次根在 $31$ 上也未分歧。因此在此正规合成域上，加入 $b$ 的 $p^e$ 次根得到有全阶 $p^e$ 的独立 Kummer 循环群。复共轭对 $b$ 和 $\mu_{p^e}$ 都取逆，故对这个循环群作用平凡。选其生成元 $\tau$，对两素取 $\tau c$ 的 Frobenius；平方限制为 $\tau^2$，于是 $b$ 的剩余 $p^e$ 次幂符号有满阶，在 $\mathbf F_{q^2}$ 给所需原 $\lambda$ 单位，$\alpha,\theta$ 的剩余符号仍零。所有选素仍有先前条件。

最后这个非零系数发生在 $e_fU_M$ 之前。给整个规则函数取 $V_qU_q$ 恰投到指数被 $q$ 整除的一支，其余 $q$ 单位指数可非零。已证的通常全 $\Sha$ 强迫只及 $e_fU_M\mathcal D$。证明这个具体量跨无穷 $p$ 非零仍待完成。


## 7. 每个固定好 Hecke 测试在 $U_M$ 之前的原非零

固定任何非零的有限算子
$$
 \mathscr Q=\sum_{m\in\mathcal S} c_m T_m,\qquad
 c_m\in\mathbf Q,\qquad (m,2\cdot3\cdot5\cdot389)=1 .
$$
以上 $e_f$ 可在低层选为此种表达式，由强重数一可在剔除这些固定素后分离所有不同本征系，再以好 Hecke 关系将乘积化为各 $T_m$。在 $\mathcal D$ 所在的较高层，$\mathscr Q$ 表示同一组有限好 Hecke 对应。此处的 $\mathscr Q$ 在较高层不预设幂等。各二元 theta 按固定的有限余类给权一同余形式；单位对角的两个 $\eta$ 相消，两个二次判别特征之积亦一。充分深共同级只需含 $2,3,5,389,M$ 的素因子：上幺保持整指数，下幺充分深在全对偶格的有界支撑作用平凡，如 R1079 §2。$U_{15}$ 可由标准同余子群的有限陪集公式定义，不引入其他坏素。故 $\mathscr Q$ 在本式可按平凡特征的通常好 Hecke 系数公式施行。

令 $m_*$ 是 $c_m\ne0$ 的最大索引。存在固定分裂素 $r=N\beta>43$，$\beta\in\mathcal O$，满足
$$
 r\equiv-389\bmod 15m_*,\qquad \beta\equiv1\bmod\delta .
$$
在 $3,5$ 处 $-389$ 为单位平方且可取模其素理想等于一的平方根。其余整除 $m_*$ 的素处不分歧，非分裂时非分歧单位范数满，分裂时两因子的单位积也满。各处选定这样的单位、用 CRT 合并，在该剩余类的主射线理想类内按 Chebotarev 取度一素理想。度大于一的素理想不足正密度，且射线类确保可在所需剩余类选生成元。取 $r$ 大于所有固定分母，令
$$
 n_0=(r+389)/15,\qquad m_*\mid n_0 .
$$

在 $\mathcal O$ 中列出所有范数不超过 $2(r+389)$、在两条 $r$ 素上都为单位的非零元。该集合是有限且固定的。用上节的 Kummer 选素，使其中全部元、$\alpha$、$\theta$ 在两个 $q_j$ 的角均为零，而 $\lambda_{q_j}(\beta)$ 均是单位。具体在包含这些 $r$ 单位、其共轭的根以及 $E[p^e],\mu_{p^e},K$ 的正规域上，所有 $r$ 位均未分歧（只取 $p\ne r$），$\beta/\bar\beta$ 的 $r$ 阶数为 $\pm1$。因此其 $p^e$ 次根给满阶的独立循环群，同样选 $\tau c$ 的实际 Frobenius。可同时令 $q_j$ 超过所列范数、远离 $\mathcal S$。

所有 $n<n_0$ 的 $[q_\tau^n]\mathcal D$ 严格为零。在单位理想格中，有角的坐标必须被某个 $r$ 素整除，其范数至少 $r$；另一坐标非零且整，若角落在 $W$ 上，其代价至少 $389r$，否则总成本至少 $r+389$。在非主 $\mathfrak a$ 格，两坐标各带一角，每个范数均至少 $r$，所以归一总成本至少 $195r$。各候选坐标均在前述有限范数界内。第 $n_0$ 格只剩 $W=\pm1$ 及 $Z=\pm\beta,\pm\bar\beta$；正胶合每个 $Z$ 有一个 $W$，负胶合无项。因此
$$
 [q_\tau^{n_0}]\mathcal D=\lambda_{q_1}(\beta)\lambda_{q_2}(\beta).
$$
取 $t=n_0/m_*$。$\mathscr Q$ 的各项在第 $t$ 格仅涉及索引 $mt/d^2$，$d\mid(m,t)$。惟一达到 $n_0$ 的是 $m=m_*,d=1$，故
$$
 [q_\tau^t]\mathscr Q\mathcal D
       =c_{m_*}\lambda_{q_1}(\beta)\lambda_{q_2}(\beta).
$$
排除 $c_{m_*}$ 的有限坏素，便在每个充分大研究素，确有满足全部原约束的两辅助素使这个指定的 Hecke 测试非零。在低层把 $\mathscr Q$ 取为 $e_f$ 的同一固定表达式，因 $(m,M)=1$ 有 $U_M\mathscr Q\mathcal D=e_fU_M\mathcal D$。上述首非零格在 $U_M$ 之前。原坏条件排除的是后式；本文未证明其跨研究素的非零。

## 8. 穿过第一处真实行列式零锥的首项

沿用§§5–7的 $K=\mathbf Q(\sqrt{-15})$、$\delta^2=-15$、$\alpha=(1+\delta)/2$、$\mathfrak a^2=(\alpha)$、$\theta=2/\alpha$ 及 $\mathcal D$。令 $\mathscr Q=\sum c_mT_m$ 是§§5–7的非零固定好 Hecke 算子，$m_*$ 为其最高非零索引。对每个充分大的原普通研究素 $p$ 及每一固定精度 $e$，可按先后次序选择两处 $q_1,q_2$，使
$$
                     \mathscr Q U_{q_1}\mathcal D\ne0\bmod p .
$$
此处 $\mathcal D$ 使用这两处真实对数；$U_{q_1}$ 已施加第一处的真实秩一条件。结论在 $\mathbf Z/p^e$ 上还有如下单位系数式。

先按§§5–7在固定 Kummer 扩张取复共轭 Frobenius，选择任意大的 $q_1$，使 $\lambda_1(\alpha)=\lambda_1(\theta)=0$，$q_1+1=a_{q_1}(f)=0\bmod p^e$ 且 $q_1$ 在 $K$ 中惰性。取 $q_1$ 远离 $15\cdot389\mathcal S$。这次在 $K$ 的主射线素理想选取里额外指定
$$
  r=N\beta\equiv-389\bmod15m_*q_1,\qquad
  \beta\equiv1\bmod\delta,\qquad
  \lambda_1(\beta)\in(\mathbf Z/p^e)^\times .
$$
确实在 $\mathbf F_{q_1^2}$ 中先择任意范数为 $-389$ 的单位。乘范数一群只改变其角，$\lambda_1$ 在此群为满同态的二倍，所以可任意指定角。其余各处照§§5–7选本地单位，以 CRT 合为 $\mathcal O$ 的一个可逆剩余类。在对应主射线理想类中取度一素理想，令其生成元为该剩余类的 $\beta$。可令 $r$ 足够大并避开 $p,q_1$ 与所有固定例外。

现在只在第二处使用有限 Kummer 消去。列出范数 $\le2(r+389)$ 的所有非零整元中，在两条 $r$ 素处都为单位的元。取 $q_2$ 为§§5–7的 $\tau c$ 的 Frobenius，消这些元及 $\alpha,\theta$ 的 $\lambda_2$，且 $\lambda_2(\beta)$ 为单位。真实扩张在 $r$ 的未分歧性及 $\beta/\bar\beta$ 的两条奇阶数保证这一独立选择。这里分别保留两行对数；没有要求 $\lambda_1$ 消去前述整元。令 $M=q_1q_2$。

置 $n_0=(r+389)/15$。若 $n<n_0$，单位理想格的两角都在同一坐标上，所以该坐标的 $\lambda_2$ 非零要求它被 $\beta$ 或 $\bar\beta$ 整除，其最小范数为 $r$。另一个坐标的范数至少一。故成本 $NZ+389NW$ 至少 $r+389$。在 $\mathfrak a$ 格，虽只一坐标需有非零 $\lambda_2$，但若 $Z\in\mathfrak a$ 被 $\beta$ 或 $\bar\beta$ 整除，则商仍在 $\mathfrak a$，因为这两个主素与 $\mathfrak a$ 互素。$\mathfrak a$ 没有范数二的元，最小归一范数 $NZ/2$ 是二。因此该坐标的归一成本至少 $2r$，另一坐标的归一成本至少二。两种放置的合计至少 $\min(2r+778,2+778r)>r+389$。用到的每个坐标都在 $q_2$ 选取的有限范数界内。这证明 $[Q^n]\mathcal D=0$ 对所有 $n<n_0$ 成立。

在 $n_0$ 处只有 $W=\pm1$ 与 $Z=\pm\beta,\pm\bar\beta$。真实正胶合每个 $Z$ 给一个 $W$，所以
$$
                  [Q^{n_0}]\mathcal D=\lambda_1(\beta)\lambda_2(\beta).
$$
这批矩阵的归一次数全被 $q_1$ 整除，而各坐标在 $q_1$ 皆为单位，故其行列式的 $q_1$ 零锥确为秩一而无零矩阵。更一般地，$U_{q_1}$ 所保的每个原项都由相同条件进入真实 $q_1$ 秩一支。按所选合同 $m_* q_1\mid n_0$。取 $t=n_0/(m_*q_1)$。好 Hecke 系数涉及的原索引为 $q_1mt/d^2$，$d\mid(m,t)$，其唯一最大者是 $n_0$，从而
$$
 [Q^t]\,\mathscr Q U_{q_1}\mathcal D
       =c_{m_*}\lambda_1(\beta)\lambda_2(\beta)\in(\mathbf Z/p^e)^\times .
$$
可把 $\mathscr Q$ 取为低层 $e_f$ 的同一固定表达式。这一系数在第二处 $q_2$ 的可逆矩阵支上（可取 $q_2$ 超过一切这里的指标），还需检验第二处的真实 $U_{q_2}$ 之后的非零。


## 9. 两条原 Cartan 零锥与 389 处的实际局部旧分量

记 $\ell=389,\ M=q_1q_2,\ K=\mathbf Q(\sqrt{-15}),\delta=\sqrt{-15}$，沿§§5–8保留两父、属特征靶与质量。设 $R_k$ 在 $\ell$ 外与 $R$ 相同，在 $\ell$ 为 $\mathcal O_{K,\ell}+j\ell^k\mathcal O_{K,\ell}$。此为整环，因为 $j^2=-\ell$。$\gamma=(Z+j\ell^k W)/\delta$ 的原胶合为 $Z\equiv\ell^kW\bmod\delta$。对 $i,j$ 的真实同态整格，将 $R$ 换成 $R_k$ 后原式只把 $389 NW$ 换成 $D NW$，$D=\ell^{2k+1}$。$\ell$ 为有理数，在两条 $q$ 角均为零。取 $\ell^k\equiv1\bmod15M m_*$，两父各自的归一、胶合差、非单位相消和 $\mathfrak a$ 的奇角分解均如初稿。于是令 $\mathcal D_k$ 为四个二元乘积中把 $T(\ell\tau)$ 换成 $T(D\tau)$ 的级数。$U_M\mathcal D_k$ 逐项施加了两条真秩一条件。在这段证明中靶数按带完整局部层结构的同构类约分；直接采用四格的带符号全元素和与初稿的 $1/16$ 已计入该因子。

给定任一真固定好 Hecke 算子 $Q=\sum_{m\le m_*}a_mT_m,\ a_{m_*}\ne0$，先选两素 $q_i$ 避开支撑并满足原 $p^e$ 的 Frobenius 条件及 $\lambda_i(\alpha)=\lambda_i(\theta)=0$。在 $\mathcal O$ 选择度一主射线素 $(\beta)$，使 $r=N\beta\equiv-\ell\bmod15m_*M,\ \beta\equiv1\bmod\delta$，并使 $\lambda_i(\beta)$ 为单位。各 $q_i$ 处范数 $-\ell$ 的纤维是范数一群的扭集，$\lambda_i$ 在范数一群上为原满角的二倍；在 $3,5$ 取同于一的局部平方根，其余处用未分歧单位范数满射。由 CRT 与主射线类的素理想定理得 $\beta$，并可使 $r>\ell,m_*$。取 $k$ 为 $\ell$ 在 $(\mathbf Z/15m_*M)^\times$ 中阶的充分大倍数，使 $D>\max(1,m_*-1)r$。置 $t_0=(D+r)/(15M)$。

在所有 $n<D/(15M)$ 的壳层，$U_M\mathcal D_k$ 为零，因为每个候选 $W$ 是非零整元且归一范数至少一。在 $t_0$，非主格的 $NW/N\mathfrak a\ge2$，故只剩主格的 $W=\pm1$ 与 $Z=\pm\beta,\pm\bar\beta$。每个 $Z$ 唯配一个 $W$ 提供正胶合，负胶合为空。两辅助素处都是实际秩一矩阵，因 $r\equiv-\ell\bmod q_i$，两坐标均为单位。由两原 $-1/2$ 及四个 $Z$，真值为 $\lambda_1(\beta)\lambda_2(\beta)$。在 $t_0/m_*$ 的好 Hecke 系数中，除 $m=m_*,d=1$ 外，$mt_0/(m_*d^2)<D/(15M)$。故
$
 [q_\tau^{t_0/m_*}]\,Q U_M\mathcal D_k
      =a_{m_*}\lambda_1(\beta)\lambda_2(\beta)\ne0\bmod p
$
（排除 $a_{m_*}$ 分子分母）。此处允许把 $Q$ 取为原固定级上投影 $e_f$ 的同一算子。上述等级上它仅是有限 Hecke 对应。

实际旧分量可独立算出。$K_\ell/\mathbf Q_\ell$ 未分歧；极大环中 $z+jw$ 为单位当且仅当 $z\in\mathcal O_{K,\ell}^\times$。模去中心单位，在 $\ell$ 处写 $G=R_\ell^\times/\mathbf Z_\ell^\times,\ H_k=R_{k,\ell}^\times/\mathbf Z_\ell^\times$。约去 $1+\ell^kR_\ell$，两群的基数比为 $\ell^{2k}$，因为 $z$ 可取相同的全部单位，而 $w$ 在前者有 $\ell^{2k}$ 个剩余，在后者为零。对任一极大环单位 $\gamma$，有且仅有一个 $uH_k\in G/H_k$ 满足 $u^{-1}\gamma\in R_{k,\ell}$。所以真正左局部平均在任何 $\ell$ 单位壳逐点为 $\ell^{-2k}$ 乘原完整壳；在上述 $t_0$（以及 $t_0/m_*$ 的所有相应好 Hecke 项，只要其索引有贡献）范数均是 $\ell$ 单位。深标记首格从这个平均的一项来，其余陪集仍有原来两个 $q$ 的源权。

最后，普通 $U_\ell$ 在这批核中真正需要的尺度也可以逐点复核。在 $0\le a\le k$ 时，$U_{\ell^{2a}}U_M\mathcal D_k$ 的壳条件迫 $\ell^a\mid Z$，因为 $K_\ell$ 未分歧且另一项已被 $\ell^{2k+1}$ 整除。换 $Z=\ell^a Z'$ 后，所得全系数正是 $U_M\mathcal D_{k-a}$，其中较浅格的胶合须用真正 $\ell^{k-a}\bmod\delta$，而不擅作一。此等式同时保留两真实 $q$ 零锥，因为有理单位 $\ell$ 不改两角且齐次行列式按原整式除以 $\ell^{2a}$。相应奇步 $U_\ell^{2a+1}$ 在 $a<k$ 时仅含 $\ell$ 倍指数（范数的两项阶的奇偶不同）。所以已得未平均真实双零锥的首个特指单位，而当地旧投影或 $2k$ 次降层才回到原通常全 $\Sha$ 读者；上述首格本身没有支付其余 $\ell$ 标记补项。


## 10. 两次负的 admissible 升层上实际属对偶周期的单位

令 $K=\mathbf Q(\sqrt{-15})$, $H=K[1]=\mathbf Q(\sqrt{-3},\sqrt5)$, $V=E_{389}[p]$。原两父的真属差记为 $D_\psi=x_0-x_1$。取 $p$ 为足够大的原普通素，避开初始 Gross 周期 $P_\psi$ 的固定分子分母；由§4 的两 rank-zero 扭及 Gross 定理，$P_\psi$ 在 $\mathbf F_p$ 非零。以下不把该周期原样搬到任何提高的等级。

取负 admissible 的素 $r$ 惰于 $K$，在 $V$ 上 Frobenius 共轭于 $g=\operatorname{diag}(-1,-t)$, $t=r\bmod p\notin\{0,1,-1\}$。用同一原剩余系统的模 $p$ 互反，在不定判别式 $389r$ 的 Shimura 曲线取两带同一方向的 CM 点，真差 $D_\psi$ 自带零次数。将它用真实的 $r$-升层商及 Kummer 送到 $z\in H^1(H,V)$（取原剩余域结构，若写系数扩张则逐分量取）。$(r)$ 在 $K$ 为主理想，故在 $H/K$ 全裂。选定同一 $r$ 上方素和特定分支，Zhang §4.2、式 (4.10) 的逐点特化给 $\operatorname{loc}_r z=u_r P_\psi\ne0$ ，$u_r$ 为单位；这只用两点的线性差。原 BD §5.14–5.18 的两个分支任一所取相应端点均给同一单位归一。因 $H_r=K_r$、$H^1(\mathbf Q_r,V)=0$，非平凡 $\operatorname{Gal}(K_r/\mathbf Q_r)$ 在整个 $H^1(K_r,V)$ 上作用为负一。令 $s=\operatorname{Fr}_r|_H$，它阶二且生成所选位的分解群。则 $z_-=(1-s)z/2$ 的该处限制仍非零。

先定辅助 $q_1,q_2$，使之满足原两条模 $p$ Kolyvagin 合同与角归一，且按需要将任一预定有限算子之好素略去。令 $b$ 为尚需在 $\ell$ 上规定的固定互素模数，素因子仅来自 $15,M=q_1q_2$ 与预定有限算子（均与 $p,389,r$ 互素；若有限算子依赖 $p,r$，其导子须仍避开这三个素）。选择 $\ell$ 的模 $b$ 可逆类，使 $\ell\equiv r^{-1}\bmod 15$，同时满足稀疏壳所需 $\ell$ 在 $15Mm_*$ 的值。特别先令 $r_0=N\beta\equiv-389\bmod15Mm_*$，则可直接取 $\ell\equiv r^{-1}\bmod15Mm_*$。令 $L=H\mathbf Q(\mu_b,E[p])$。$\mathbf Q(E[p])$ 的最大阿贝尔子域为 $\mathbf Q(\mu_p)$，其同 $\mathbf Q(\mu_{\mathrm{lcm}(b,15)})$ 交为 $\mathbf Q$。故可取 $\operatorname{Gal}(L/\mathbf Q)$ 中一元 $x$ 同时满足模 $b$ 的条件、$x|_H=s,\ x|_V=g$。在 $L/H$ 的群中可取中心标量 $-I$ 且在圆分因子上恒等；Sah 引理给 $H^1(L/H,V)=0$。所以 $z_-|_{G_L}$ 非零。其像为 $V$ 的一个加法子群，受 $\operatorname{Gal}(L/H)$ 的全 $\mathrm{GL}_2(\mathbf F_p)$ 作用，故满 $V$。若商的系数曾扩张，取一个使 $r$-定位非零的 $k_0$-线性坐标，所得同论证已足。

取含这些 cocycle 及其 $\operatorname{Gal}(H/\mathbf Q)$ 共轭的有限正规域；在其内任意提升 $x$，可用 $yx$ 改提升，$y$ 在 $L$ 上恒等。置 $v=z_-(y)\in V$。因 $x|_H=s,\ sz_-=-z_-$，在 $G_L$ 的同态上精确有 $z_-(xyx^{-1})=-g v$。由 $(yx)^2=y(xyx^{-1})x^2$，且前两因子在 $V$ 上恒等，平方在 $V/(g^2-1)V$ 中的评价增量为 $(1-g)v$。该商是 $g$ 的 $-1$ 线，这个增量在那里为 $2v$，可任意指定。按 Chebotarev 取这样提升的 Frobenius，以使 $\ell$ 任意大且 $\operatorname{loc}_\ell z_-\ne0$。它仍为负 admissible，且在 $H/K$ 全裂，$s$-正部分的当地限制为零。Zhang §4.2、式 (4.9) 的逐点有限 Kummer 式在 $\ell$ 的两 CM 约化给
$
        P_\psi(\bar\phi_{389r\ell})
            =u_\ell\operatorname{loc}_{\ell}z\in\mathbf F_p^\times .
$
其中 $\bar\phi_{389r\ell}$ 是原 $V$ 的同余本征行，(4.8) 说明该行的唯一性；这里的数量是对偶点差的真实读数。每个新增 $v=r,\ell$ 均有 $H^1(\mathbf Q_v,V)=0$，Zhang Theorem 5.2 的当地条件比较因此逐步保留原全体有理正槽。此推导无需把原两个 rank-zero 扭的 Euler 因子直接当作单位。通常 $\Sha$ 坏仍只强迫同一 $\bar\phi_{389r\ell}$ 的两父无权双对数读数为零。完整增长 Brandt 空间的单位系数与上述真实对偶单位尚不足以推出该无权读数非零。

原文为 W. Zhang, *Selmer groups and the indivisibility of Heegner points*, §4.2 (4.8)–(4.10), §5.1 Lemma 5.1 与 Theorem 5.2，https://math.mit.edu/~wz2113/math/online/Kconj.pdf 。


## 11. 增长的极大判别式上的三个真实本原符号

固定负 admissible 的 $r$，其余设定见两次升层的属周期稿。取好 Hecke 算子 $Q=\sum_{k\le k_*}a_kT_k$，在 $389r$ 及 $p,2,3,5$ 处均无支撑，各 $q_i$ 避开该有限支撑。固定 $q_i$ 与原角后，按双范数一扭集及主射线素理想定理选 $r_0=N\beta\equiv-389\bmod 15Mk_*$，$\beta\equiv1\bmod\delta$，$\lambda_i(\beta)$ 均为单位，且 $r_0$ 避开各固定素。最后选负 admissible 的大素 $\ell\equiv r^{-1}\bmod15Mk_*$，并满足下列额外有限条件。置 $D=389r\ell$。

三素 $389,r,\ell$ 在 $K$ 中均惰，$-D$ 在各处的赋值为一，故不是未分歧二次扩张的范数；$3,5$ 处 $-D\equiv1\bmod15$ 是当地平方，$2$ 处分裂。因此 $B_D=K+jK,j^2=-D$ 恰在三素与无穷处分歧。保持相同 $\delta$ 胶合的 $R_D=\{(Z+jW)/\delta:Z\equiv W\bmod\delta\}$ 为极大环，前稿的闭乘只将 $390$ 换为 $D+1$，仍是 $15$ 的倍数。源、带属号靶及两原 $q$ 的秩一公式、质量均照前稿。令 $\mathcal S_D$ 为两个父对属靶的完整双零锥 theta。可按原格直接定义其每个 $U$ 已施加的系数。

定义 $W_m$ 为目标在各 $v\mid m,\ m\mid D$ 的真实除法四元数均匀元所给的无权局部 Atkin–Lehner（惟一双边极大素理想），其余素取恒等；这在 Brandt 目标类是置换。$W_D$ 可用全局 $j$ 实现，且 $j$ 正规化 $R_D$（共轭对坐标同时取域共轭，对胶合只变共同符号）。将 $j$ 由左侧移走后，两个 CM 靶变为其共轭理想，均在原类，因为类数二。因此 $W_D S_\psi=S_\psi$ 精确成立，$W_{D/m}S_\psi=W_mS_\psi$。真实 $f^{(r\ell)}$ 的局部均匀元本征值为 $(+1,-1,-1)$：$389$ 为原符号，两负 admissible 的 $U$ 值为 $-1$。投该三符号的真算子对靶成为
$
 {1\over4}(S_\psi+W_{389}S_\psi-W_rS_\psi-W_{389r}S_\psi).
$

写 $t=(D+r_0)/(15Mk_*)$。$Q$ 在 $t$ 格所用的各索引 $kt/d^2,\ d\mid(k,t)$，引入固定的 $s=k/(k_*d^2)\le1$。为预选 $\ell$，可对每一 $d\mid k$ 先预留，实际需要的只是其子集。$m=1$ 时所有 $s<1$ 的项在 $D$ 充分大时都低于最小 $W$ 成本；$s=1$ 且仅该格，恰有 $I=\mathcal O,W=\pm1,Z=\pm\beta,\pm\bar\beta$，正胶合，给 $\lambda_1(\beta)\lambda_2(\beta)$。$I=\mathfrak a$ 最小归一 $W$ 范数为二。

对另三个 $m=389,r,389r$，在每个 $v\mid m$ 处极大素理想迫第一坐标被 $v$ 整除，第二坐标任意；原 $I_{ij}$ 态射格相应写 $Z_{\rm old}=m Z$，并在归一范数中除以 $m$。完成两理想类的原变量变换后，各实际项必须满足
$
              mNZ+(D/m)NW=N(I)s(D+r_0),\qquad I=\mathcal O,\mathfrak a .
$
新胶合有 $mZ$ 而非 $Z$；以下在满足范数等式的必要条件处已全部排除，所以无需忽略这项胶合。因 $I,s,m,r_0$ 均已定，取 $\ell$ 充分大便只需 $NW\le N(I)ms$：最小严格大于该有理数的整数距离为固定正数。若等号成立，则 $mNZ=N(I)s r_0$ 不可能，因 $m$ 同 $2r_0k_*k$ 互素。若严格小，则
$
 NZ=A\ell+B,\qquad A={389r\over m^2}(N(I)ms-NW)>0,\quad B={N(I)s r_0\over m}\ne0 .
$
这是一组固定有限有理直线，仅依 $NW$ 而不依 $\ell$。对每条择一个不同的 $K$-惰性素 $h$ 同所有分子分母及旧支撑互素，在 $h^2$ 指定 $\ell$ 的单位剩余类使 $v_h(A\ell+B)=1$。未分歧二次域的整范数不可能有该奇阶。故三个非平凡 $m$ 的所有原候选逐项为空。这些合同只扩张前稿 Chebotarev 的阿贝尔圆分因子并不含 $p$ 的导子，依然可同时强迫 $\operatorname{loc}_\ell z\ne0$ 以及上述原同余。因此在实际 $(+,-,-)$ 本原符号块、真正双 $U$ 和给定 $Q$ 全施加后，指定系数为 $a_{k_*}\lambda_1(\beta)\lambda_2(\beta)/4$，在排除 $a_{k_*}$ 分母分子的充分大 $p$ 为单位。同一个提升本征向量的完整属靶周期亦为单位。此处按本原符号对所有同符号的全局剩余本征系取和；其中原 $V$ 的单一本征行上的无权双角读数仍须支付。


## 12. 同一剩余本征函数的有符号双对数行

结论以 $e=1$ 为准。在前文基本假设下，可同步使增长曲线的两条真值
$
  \phi_{389r\ell}(i_0)-\phi_{389r\ell}(i_1),\qquad
       H_0(\phi_{389r\ell})-H_1(\phi_{389r\ell})
$
均非零，并保留真实 $(+,-,-)$ 符号级数与其已证稀疏单位系数。若原 $E$ 的通常全 $\Sha[p^\infty]$ 无限，还满足 $H_0+H_1=0$。因此在该假设下，两个单父的原双角各为单位、互为相反数。此处第二个非零已使用原剩余本征函数。

先在固定好 Hecke 算子之后选择负 admissible 的 $r$，另外规定它在 $H$ 上的作用 $s$ 与通常复共轭一致，即 $\chi_5(r)=1,\chi_{-3}(r)=-1$。这与 $\operatorname{Fr}_r|V\simeq\operatorname{diag}(-1,-t)$ 可同时由 Chebotarev 获得。用前稿的真两父的带符号差得到 $z_\psi(1)^-\ne0$，其中 $\pm$ 指 $s$ 在 $H^1(H,V)$ 的作用。各 $K[n]/K$ 是环类域，$n$ 为以下互异 Kolyvagin 素的积。选 compatible 的两个理想类上提，在 $K[n]/H$ 上用 $\prod_{v\mid n}D_v,\ D_v=\sum_{j=1}^{v}j\sigma_v^j$ 作用两父之差。因原 $V$ 在 $K[n]$ 上没有不变量，限制给导出 Kummer 类的唯一下降至 $H^1(H,V\otimes k')$；此处 $k'$ 是真实升层商的剩余系数域。无不变量源于 $K[n]/\mathbf Q$ 广义二面体可解且 $V$ 满像。换上提代表的差在模极大理想的 Kummer 类上消去：$(\sigma_v-1)D_v=v+1-N_v$ 及 $N_vP(n)=a_vP(n/v)$ 两项均被剩余素理想整除。这也保证先于最后取角时两父各自的归一是同一原归一。

在 $q\nmid n$ 的每个指定 $H$ 处，$K[n]/K$ 中的 $(q)$ 是主射线环类理想并全裂，故未加 $q$ 导子的旧标签都真在 $K_q=\mathbf Q_{q^2}$。这里 $\mathbf Q_{q^2}$ 表示关于 $\mathbf Q_q$ 的无分歧二次扩张。新增 $q$ 后的当地环类扩张完全分歧，$\sigma_q$ 为所定惯性生成元。记 $F$ 为相对 $\mathbf F_q$ 的算术 Frobenius 端同态，$\varpi$ 是实际升层系数环的均匀元；以下在该商的 $\mathfrak p$ 部分作除法。Kummer cocycle 的两项定义，以及每个 CM 标签的范数关系/模 $q$ Frobenius 同余，给有限与横向两读数
$
  z_\psi(n)(F^2)=(F^2-1)\,\overline P_n/\varpi,\qquad
  z_\psi(nq)(\sigma_q)
       =(a_q-(q+1)F)\,\overline P_n/\varpi .
$
第一式是未分歧 Kummer；第二式从 $-(\sigma_q-1)D_q/\varpi$ 来，因惯性固定残域、$\mathrm{red}_qP(nq)=F\mathrm{red}_qP(n)$。这里 $\overline P_n$ 包括之前的 $D_n$ 和两父真差，分母可用同一几何除点，两分子在 $\mathfrak p$-挠上均零。这是 Zhang §8.1 (8.1) 的点级当地计算；亦见 Howard, *The Heegner point Kolyvagin system*, Proposition 1.7.4, 印刷页 1457–1458（其中公式的 $a_q-(q+1)F$ 即上述原分子）。在 GL2 型商，Eichler–Shimura 给
$
 a_q-(q+1)F=(F^2-1)(F-a_q),\qquad F-a_q=-qF^{-1}.
$
故由有限评价到横向评价在剩余 $V\otimes k'$ 上乘可逆的 $F-a_q$，且与 $F$ 对易。$s$ 固定 $F^2$ 而将 $\sigma_q$ 取逆，故这两种 $s$ 型互换。若使用逆的 Artin 规范，横向式整体改一个单位，结论相同。这段局部计算逐父成立，因此可先施属差，无需引用只对无权全类迹成立的陈述。

现在在两个 $q$ 处依次作 Chebotarev。若 $z^\epsilon$ 是已知非零的 $s$-型 $\epsilon$ 类，让 Frobenius 在 $H$、角根域及原剩余表示上均取实际复共轭。其 $V$ 上矩阵 $g_c$ 有 $+1,-1$ 两特征线。与前稿同样，改变提升 $x\to yx$ 在平方评价上增加 $(1+\epsilon g_c)v$，可任意调节其 $\epsilon$ 线。对系数域 $k'$ 中的非零，选择一个在所需局部读数上非零的 $k_0$-坐标即可。这里可加入 $\alpha,\theta$ 的固定 $p^e$ 次根与其共轭来保原角零；正规根域可解，而 $\mathrm{SL}_2(\mathbf Z/p^e)$ 对 $p\ge5$ 完美，故其与满像扭域之交至多在行列式域。元素 $(-I,1)$ 因而在上层存在、在 $L/H$ 中中心且作用 $V$ 为负一。Sah 引理及不可约性仍给任一非零坐标在 $G_L$ 上满 $V$。如仅需这里的结论，$e=1$ 即足。

首先取 $q_1$ 检测 $z_\psi(1)^-$；有限–横向换型说明 $z_\psi(q_1)^+\ne0$。再取 $q_2$ 检测这个正分量，得 $z_\psi(M)^-\ne0$，$M=q_1q_2$。依此前次序选分裂 $r_0=N\beta$ 和其他惯性 $h^2$ 合同。最后选择负 admissible 的 $\ell$，使 $s_\ell=s$。两个非零负类 $z_\psi(1)^-,z_\psi(M)^-$ 的有限定位可同时指定为非零：在共同 Kummer 核的像上，每个选定非零 $k_0$-坐标的零条件是一真仿射超平面，两个此类集合不能覆盖 $p>2$ 的向量空间；不需假定两类线性独立。在 $\ell$ 处正分量的定位自动为零。Zhang §4.2 (4.9) 对导子 $M$ 的每个原 CM 点适用，在同一 $H_\ell$ 完成上逐项施 $D_{q_1}D_{q_2}$ 并取两父之差，就得本段开头的第二个单位。原坏对无权两父的和给零，仍需单独打破这一正槽；不能由两父差的单位推出其和非零。

出处复核：Howard, *The Heegner point Kolyvagin system*, Compositio Math. 140 (2004), Proposition 1.7.4，pp. 1457–1458，给同一实际分子；原文 https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1BF8414258216C1575963BBDA814CB2F/S0010437X04000569a.pdf/the-heegner-point-kolyvagin-system.pdf 。此处使用的是上述逐点范数与约化计算在真实 Shimura 商的实现，不将 Howard 的经典全分裂 Heegner 全局假设直接套到 389 惰性场。Zhang 同文 §4.2 (4.9)、§8.1 (8.1) 给对应的原不定 Shimura 局部图；https://math.mit.edu/~wz2113/math/online/Kconj.pdf 。

## 13. 有符号的两个 Kolyvagin 导数在原判别式 389 上非零

令 $E=389{\rm a}1$，$K=\mathbf Q(\sqrt{-15})$，$H=\mathbf Q(\sqrt{-3},\sqrt5)$，$s$ 为通常的复共轭。取充分大的原普通素 $p$，$V=E[p]$，$V_-=V\otimes\chi_{-3}$。Cremona 3501b1 的秩零代数中央值为 $L(E^{-3},1)/\Omega_{\mathrm{Cremona}}=2$。由解析秩零的 Gross–Zagier–Kolyvagin 秩与有限性定理，避开有限多个 $p$ 后，$S=\mathrm{Sel}_p(E^{-3}/\mathbf Q)=0$。以下所有导数只取模 $p$。

在上一节指定 $s_r=s$ 的一处负 admissible 素数 $r$ 作不定的 $389r$ 升层。沿用该节在真实剩余商上构造的 $z_\psi(n)$。两个父点之差在 $\mathrm{Gal}(H/K)$ 下为负，故其 $s$-负分量属于 $\chi_{-3}$，正分量属于 $\chi_5$。在 $n>1$ 时，父标签换代表的平移由 $(\sigma_q-1)D_q=q+1-N_q$ 在模 $p$ 消去，故这个分解同样成立。由 $P_\psi(\phi_{389})\ne0$ 与 (4.10)，$z_\psi(1)^-\ne0$。取 $q_1$ 的 Frobenius 依前节为固定角根域上的复共轭并检出其有限定位，得到 $z_\psi(q_1)^+\ne0$。

在任一这样的 $q$，$V_-$ 的未分歧 Frobenius 有相异特征值 $1,-1$，$q=-1\bmod p$。$H^1(\mathbf Q_q,V_-)$ 为二维，未分歧直线 $F$ 及从 $K_q$ 上真环类惯性线下降的横向直线 $T$ 互补。这里的下降取相应的二次特征，并使用 $2$ 可逆。两线各向同性。对 $F$，杯积因子化过未分歧商。对 $T$，取 $\mathbf Q_q$ 剩余 Frobenius 的半单特征分解；横向代表在 $K_q$ 上取值于原表示的一个特征直线，Weil 配对在该直线上为零，而次数二限制在标量 $H^2$ 上单射。由非退化局部 Tate 对偶，得到一个分裂对称双曲平面。在奇特征上其各向同性直线恰为 $F,T$。

在 $q_1$ 放松 $S$ 并保留所有其他原局部条件。Poitou–Tate 的局部条件差正合列及 $S=S^\perp=0$ 给放松群到 $H^1/F$ 的同构。其当地像各向同性，因为全域互反及每个其他有限条件均自正交。因此像是 $T$。把 $q_1$ 的有限条件换成横向条件的 $S(q_1)$ 为一维，取非零 $u$。现在选择 $q_2$ 同时检出 $u$ 与 $z_\psi(q_1)^+$ 的有限定位。限制到 $H$ 后，$u$ 为 $s$-负而后一类为 $s$-正。前节的 Sah 与双超平面论证在同一个有限正规扩张上给此次 Frobenius，并保持两个角根条件。可对后一类先选一个非零的真实剩余域坐标。两个指令都只要求非零，毋须相互独立。有限–横向关系给 $z_\psi(q_1q_2)^-\ne0$。

只在 $q_2$ 放松 $S(q_1)$ 时，整个当地像仍各向同性，并且已经包含 $u$ 给出的 $F$。故当地像等于 $F$，而 $S(q_1)$ 的 $q_2$ 严格子群为零。改用 $T$ 后的 $S(q_1q_2)$ 遂为零。

若 $z_\psi(q_1q_2)^-$ 在 $r$ 的奇异投影为零，它在原良约化 $r$ 处满足未分歧有限条件。在 $q_1,q_2$ 两处满足真实横向条件；这是环类惯性导出点的局部条件（Zhang §8.1，逐父同一惯性扩张，见前节的点级公式）。其余各处满足原有限条件：在 $p$ 上有限平坦由 Zhang Theorem 5.2 的有限平坦模型给出，在 $389$ 上原剩余表示分歧，局部条件为该表示规定的未分歧条件；在其余良处有未分歧扩张的有限条件。$3,5$ 与 $\chi_{-3}$ 的下降也无例外：良约化时 $p\ne v$ 的有限条件为未分歧，扩域次数整除 $4$ 的限制与余限制在 $p$ 上分裂，若惯性上某 cocycle 的限制无类则原惯性类也为零；扭曲在 $3$ 加性约化，$p>3$ 的本地 $H^1$ 本来为零。$H$ 中新 $p$ 处均未分歧；有限平坦的无分歧下降同样保持。对非零的剩余域坐标取 $\mathrm{Gal}_\mathbf Q$ 等变 $k_0$-线性投影，便得 $S(q_1q_2)$ 中的非零元，矛盾。因此原 $r$ 的奇异定位非零。该分解群就是 $\langle s\rangle$，正部分当地恒零。

最后 $K[q_1q_2]/K$ 在 $(r)$ 全裂，故 Zhang §4.2 的 (4.10) 可在固定 $r$ 完成逐项施于每个母点；$D_{q_1}D_{q_2}$ 与两父差均交换。我们得到原判别式 $389$ 的本征函数上的确切结论
$$
 H_0(\phi_{389})-H_1(\phi_{389})\ne0 \pmod p .
$$
对几乎所有原普通 $p$ 均可作这样的 $q_1,q_2$，并保留前稿固定 Kummer 角的 Frobenius 指令。若通常全 $\Sha(E/\mathbf Q)[p^\infty]$ 无限，原无权和 $H_0+H_1$ 仍为零。因而此时固定层的两个单父读数均为单位且互为相反数。属差与无权和的区分在固定层依然存在。

主要原典为 Wei Zhang, *Selmer groups and the indivisibility of Heegner points*, §4.2 (4.10), Theorem 5.2, §8.1, https://math.mit.edu/~wz2113/math/online/Kconj.pdf ，以及 Benjamin Howard, *The Heegner point Kolyvagin system*, Prop. 1.7.4，https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1BF8414258216C1575963BBDA814CB2F/S0010437X04000569a.pdf/the-heegner-point-kolyvagin-system.pdf 。

更精确地，将 $u$ 与 $z_\psi(1)^-$ 作全局 Tate 配对。除 $r,q_1$ 外的局部项均零，在 $q_1$ 是一非零有限向量与非零横向向量的积，故 $u$ 在 $r$ 的有限局部值非零。选定这个 $u$ 和局部对应单位，在每一允许的 $q_2$ 将 $u$ 与 $z_\psi(q_1q_2)^-$ 作同一个全局配对。$q_1$ 两边均横向，其项为零。若用 $\mathrm{fs}_{q_2}$ 表示原惯性生成元与 $F-a_{q_2}$ 给出的有限–横向传送（连同 $\chi_5\to\chi_{-3}$ 的当地型变化），便得到
$$
 \langle \operatorname{loc}_r u,\,
       \operatorname{sing}_r z_\psi(q_1q_2)^-\rangle_r
   =-\langle\operatorname{loc}_{q_2}u,\,
                   \mathrm{fs}_{q_2}(\operatorname{loc}_{q_2}z_\psi(q_1)^+)
            \rangle_{q_2}.
$$
式左边由 (4.10) 是固定非零单位乘原 $H_0-H_1$；涉及 $k'$ 时固定任一非零坐标并经双线性延标。右边是两条原未分歧评价经规范局部配对后的乘积。在 $\chi_5$ 扭，$r$ 处 $H^1=0$，其余除 $q_1$ 外均为原有限条件。由 $E^{(5)}$ 的秩零中央值与同一横向替换，$z_\psi(q_1)^+$ 位于一条定义在 $k_0$ 上的一维非零改 Selmer 线中。因而其系数域向量只是固定 $k'$ 标量乘原线生成元。相应 $k_0$ 的两条 Kummer 限制落在 $V\otimes\chi_{-3}$ 与 $V\otimes\chi_5$，它们作为 $\mathrm{Gal}(L/\mathbf Q)$ 模不可同构：在 $\mathrm{SL}_2$ 上的互换必为标量，而 $\chi_{-15}$ 在满像域的行列式域外还有独立作用（$p$ 与 $15$ 互素）。共同核像对两个单模都满，故为直和。可在同一个允许的 Frobenius 陪集中分别指定右边两个真有限评价。在不同 $q_2$ 之间比较数值时须同时固定当地惯性发生元与 Tate 定向；非零、零及每个 $q_2$ 上的上述等式不依这些单位。

## 14. 原无权两父双导数为一个有理 Selmer 类的线性评价

以下使用同一个 $E=389{\rm a}1$、$K=\mathbf Q(\sqrt{-15})$、$H=K[1]$ 及通常复共轭 $s$。原曲线的 $-15$ 扭有最小方程 $[0,0,1,-525,-3344]$，其 $c_4,c_6$ 分别为 $25200,2889000$。Cremona 原表 allbsd.80000-89999，blob 4e1344cd614b16c395319aa17a708cd43c8ebd95，原行
$$87525\quad t\quad1\quad [0,0,1,-525,-3344]\quad 0\quad1\quad2
\quad1.01820097082651\quad2.03640194165302\quad1.00000000000000\quad1.$$
按该作者 ecdata 的 Table FOUR 秩零有理因子、解析 Tate–Shafarevich 数的精确约定，这给 $L(E^{-15},1)/\Omega_{\mathrm{Cremona}}=2$。因而 $\mathrm{Sel}_p(E^{-15}/\mathbf Q)=0$ 对一切充分大的 $p$。同样已有 $E^{-3}$ 与 $E^5$ 的此结论。本节对 $E$ 的原 Selmer 群完全保留。

先取任一使残余 Frobenius 为规定复共轭、又保原角根约束的 $q_1$。如需在下文得到严格原 Selmer 类，选这处检出固定非挠原 MW 点的模 $p$ Kummer 类。对 $d=-3,-15$，将 $E^d$ 的 $q_1$ 有限条件换成原环类横向线，其群均为一维。固定非零生成元 $u_d$。原本的两个横向线确可用同一条当地扩张：对 $K$ 惰性时 $K_{q_1}$ 是未分歧二次域，环类惯性扩张在次数的 $p$ 部上对应本地单位商，保 $\mathbf Q_{q_1}^\times$ 的规范扩张；若换用下面的 $K'=\mathbf Q(\sqrt{-3})$，两者相同。对 $H$ 的限制及指定特征下降用 $4$ 可逆。

选固定的一处负 admissible $r$，$s_r=s,\ \rho(\mathrm{Fr}_r)=\operatorname{diag}(-1,-t)$；同时使两条 $u_d(r)$ 非零。两限制均为 $s$-负，平方 Frobenius 的变化在实际 $-1$ 线上为乘二；前节的 Sah 与双超平面引理给这次选择。令 $z_{\chi,r}(n)$ 表示在真正不定 $389r$ 升层的同一剩余商上，对原两父点按角色 $\chi=1,\psi$ 先相加再作各 $D_q$ 的导出 Kummer 类。$\chi=1$ 时须用张文的规范 Jacobian/Hecke 除去点的次数；取原同一本征商，固定 Hecke 辅助也可用 $(T_t-(t+1))/(a_t-(t+1))$ 且分母为研究位单位。由 (4.10) 与已证 $P_\psi$ 单位，第一次在全域配 $u_{-3}$ 与 $z_{\psi,r}(1)^-$，立得 $z_{\psi,r}(1)^-$ 在已先取的 $q_1$ 有限非零，故原属差线也未损失。

置 $w_{K,r,q_1}=z_{1,r}(q_1)^+$。这是 $H^1(\mathbf Q,V\otimes k')$ 的原有理分量。$r$ 处 $H^1(\mathbf Q_r,V)=0$，两父、共轭射线的其余地方均在原有限局部条件之内，$q_1$ 处为横向。若 $q_1$ 检出原 MW 点，则原 Selmer 的 $q_1$ 有限像已经满直线；在只放松 $q_1$ 后全体局部像仍各向同性，所以仍恰有限线。于是 $w_{K,r,q_1}$ 属
$$
 \ker\big(\mathrm{Sel}_p(E/\mathbf Q)\otimes k'\longrightarrow
                        H^1(\mathbf Q_{q_1},V)\otimes k'\big).
$$
这个结论没有假设原 $p$-Selmer 的任何上界。

对每个允许的第二素数 $q_2$ 置 $M=q_1q_2$。无权 $z_{1,r}(M)^-$ 属 $\chi_{-15}$。配 $u_{-15}$ 与该类，$q_1$ 是横向–横向，各处只剩 $r,q_2$。因此
$$
 \langle u_{-15}(r),\, \operatorname{sing}_{r}z_{1,r}(M)^-\rangle_r
  =-\langle u_{-15}(q_2),\,\mathrm{fs}_{q_2}w_{K,r,q_1}(q_2)\rangle_{q_2}.
$$
左式依 Zhang (4.10) 是固定 $r$ 的非零归一乘 $H_0(\phi_{389})+H_1(\phi_{389})$。右式是两个规范 Kummer 评价的 Tate 配对，用原发生元、真正的相对 Frobenius 与前节给出的 $F-a_{q_2}$。如 $w_{K,r,q_1}\ne0$，取其非零 $k_0$-坐标。对任一其他固定可解角根约束，用同次 Frobenius 复共轭及双超平面选择使右边两个有限评价同时非零。反之 $w=0$ 时对所有 $q_2$ 原无权双导数皆零。于是对已选 $q_1,r$，有真等价
$$
 w_{K,r,q_1}\ne 0\quad\Longleftrightarrow\quad
 \exists q_2:\ H_0(\phi_{389})+H_1(\phi_{389})\ne0 .
$$
此条件按原 R1079 §1 足以推出通常全 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。故坏必使所述原有理 Selmer 类本身为零。尚需对无穷 $p$ 证出这样的 $w$ 非零。

原表与周期约定来源：John Cremona, [ecdata Table FOUR](https://johncremona.github.io/ecdata/)，原数据 [allbsd.80000-89999](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.80000-89999) 的 blob 如上。这里 Ω_Cremona 指该原表的实周期，不将它与另一最小正周期规范混用。原表的精确秩零有理因子给 L 值非零；未假设实际 Sha 的数值等于表内解析 S。


## 15. 实二次基变换中的两父、确切导子与属特征

令 $F=\mathbf Q(\sqrt5)$，$K'=\mathbf Q(\sqrt{-3})$，$\omega=(-1+\sqrt{-3})/2$，$H=FK'=FK$。$F$、$K'$ 的判别式互素，故 $\mathcal O_H=\mathcal O_F[\omega]$。然而
$$
 (1+\sqrt{-15})/2=(1+\sqrt5)/2+\sqrt5\,\omega,\qquad
 \mathcal O_F\mathcal O_K=\mathcal O_F+\sqrt5\,\mathcal O_H .
$$
真导子是 $\mathfrak b=(\sqrt5)$。$H$ 的判别式为 $5\cdot(-3)\cdot(-15)=225$；Minkowski 界为 $22.5/\pi^2<3$，而 $2$ 惰于 $F$ 故 $H$ 无范数二理想。于是 $H$ 的类数为一。$H$ 的单位根恰为 $\mu_6$，由次数至多四的圆分域及它的三个二次子域直接得出。对 $u\in\mathcal O_H^\times$，$u/\bar u$ 的所有共轭绝对值为一，故为单位根。若不在 $\mu_6$ 的平方中，乘适当单位根可使 $u/\bar u=-1$。此时 $u=t\sqrt{-3}$，$t\in F$，其相对范数 $3t^2$ 在 $3$ 上有奇赋值，矛盾，因为 $3$ 在 $F$ 未分歧。因此 $\mathcal O_H^\times=\mu_6\mathcal O_F^\times$。

$\mathfrak b$ 在 $H/F$ 惰性，局部商 $\mathbf F_{25}^\times/\mathbf F_5^\times$ 阶六。由阶的导子类群正合列及 $h(H)=1$，
$$
 \operatorname{Pic}(\mathcal O_F+\mathfrak b\mathcal O_H)
 \simeq(\mathbf F_{25}^\times/\mathbf F_5^\times)/\operatorname{im}(\mu_6).
$$
根单位的像有阶三，因为 $\omega$ 在 $\mathbf F_5$ 没有值。故此阶恰有两父。取 $\mathfrak a^2=((1+\sqrt{-15})/2)$ 为原 $K$ 的二次理想类。若 $t=(\sqrt5+\sqrt{-3})/2$，则 $t^2=(1+\sqrt{-15})/2$ 且 $N_{H/F}t=2$。由理想分解唯一性，$\mathfrak a\mathcal O_H=(t)$。但 $t\bmod\mathfrak b=\sqrt{-3}/2$ 在六阶局部商中有阶二，不能由三阶单位像消去。因而 $\mathfrak a$ 在这个实际的非极大阶上仍非主，两原父分别给两类。只有来自 $K'$ 的极大阶才在此直接给 $H/F$ 的单个父点。

取模 $5$ 的本原四阶 Dirichlet 角色 $\eta$，$\eta^2=\chi_5$。在 $G_F$ 上 $\eta$ 限制为二次并在 $G_H$ 上等于 $\eta\circ N_{H/\mathbf Q}$ 的类域角色。它在 $\mathbb A_F^\times$ 上平凡，因为 $a\in\mathbb A_F^\times$ 的值是 $\chi_5(N_{F/\mathbf Q}a)=1$。它在 $\mathfrak b$ 以外不分歧，在 $\mathfrak b$ 的单位上的值为
$$
 \eta\big(N_{\mathbf F_{25}/\mathbf F_5}(x)^2\big)
                 =\chi_5\big(N_{\mathbf F_{25}/\mathbf F_5}(x)\big).
$$
平方源于 $F/\mathbf Q$ 在 $5$ 的分歧指数二。这个局部角色在 $\mathbf F_5^\times$、$\mu_3$ 上平凡，且 $N_{\mathbf F_{25}/\mathbf F_5}(t\bmod\mathfrak b)=3/4=2\bmod5$，给负号。故此角色精确给非极大阶的属差。由此在 $F$ 作环类比较时，两父之和与这个带 $\eta|_{G_F}$ 扭的差保留为不同分量。原有理曲线在 $F$ 上的自然限制可传递通常 Selmer 类，却不能据此将其未扭分量的零传给该差。

## 16. 原单素导数的二阶 Witt Hecke 模与管常数消去

取 R136 的 $E=389{\rm a}1$、$\phi:X_0(389)\to E$ 及 $K=\mathbf Q(\sqrt{-7})$，固定位于 $389$ 上的 Heegner 方向。取除固定有限集合外惰于 $K$ 的好普通素数 $p>5$，规定 $a_p(E)\not\equiv\pm1\pmod p$，$E[p]$ 绝对不可约。R136 已证明固定父点 $x_1$ 有 $\phi(x_1)=O$，且 $\phi^*\omega_E$ 在此处的值为固定非零代数数，在所取 $p$ 为单位。R144 已使用 Zhang 的原 Kolyvagin 系统。下面取辅助素数 $q$ 惰于 $K$、$q+1\equiv a_q(E)\equiv0\pmod p$，与 R139、R144 关于辅助范数一簇的 $p\nmid a_\ell$ 条件不同。

### 原仿射变形模和真 Hecke 作用

令 $k=\overline{\mathbf F}_p$，$\mathcal S$ 为带循环 $389$ 阶子群的超奇异椭圆曲线的几何同构类。其粗模点均在 $\mathbf F_{p^2}$ 上；可选具有标量 $p^2$-Frobenius 的超奇异模型，其所有几何循环 $389$ 阶子群均定义在该域。对每个 $s$ 取带约化识别的 $W_2(k)$ 变形，所得集合是沿着模叠切线的一维仿射空间，因为 $389$ 与 $p$ 互素，循环 $389$ 阶标记唯一提升。取每个仿射直线的所有仿射线性函数中固定于 $\mathrm{Aut}(s)$ 的部分，直和记 $\mathcal W$，管内取常数的子空间记 $\mathcal C=k^{\mathcal S}$。这里沿模叠操作等价于先加固定素于 $p$ 的细水平再取遗忘此水平的甲板不变量。例如可取全三级且 $p>5$，所有相关稳定子阶均为单位。对 $\ell\nmid389p$，每个特定的 $\ell$ 阶循环核唯一提升，所得目标变形是原变形的仿射函数，其线性部由该同源在切线上的同构给出。故真正 $T_\ell$ 保持 $\mathcal C\subset\mathcal W$，逐核一次计数。由互异素数的真双同源交换，生成有限维交换代数 $\mathbb T\subset\mathrm{End}_k\mathcal W$。

写 $u=\#E(\mathbf F_{p^2})$。任一上述几何 $W_2$ 点 $x$ 都有 $[u]\phi(x)\in\ker(E(W_2(k))\to E(k))$。经 $pW_2(k)\simeq k$（送 $p[t]$ 到 $t$）和所定不变微分 $\omega_E$，定义
$$
 L(x)=\frac{\log_{\omega_E}([u]\phi(x))}{pu}\in k .
$$
在平方零理想上形式对数只是线性项。$L$ 的斜率是 $\phi^*\omega_E$ 的真正切向值 $k_s$。在实际 $\mathbf F_{p^2}$ 有理 CM 管内，这一式恰给 $E(\mathbf Q_{p^2})/p$ 的原有限对数。对每个好 $\ell$，$T_\ell L=a_\ell(E)L$，因为 $T_\ell$ 在固定尖点 $\infty$ 的像为 $(\ell+1)\infty$，而 $\phi$ 从原 Jacobian 商得到。R136 给 $k_{s_0}\ne0$，$s_0$ 是 $x_1$ 的约化。这里的 $L$ 是真实 Hecke 本征函数。

管常数的整数 Hecke 格是带循环 $389$ 阶子群的经典超奇异 Brandt 函数。特征零非 Eisenstein 部分经 JL 为权二、平凡 Nebentypus、$p$-new、级整除 $389p$ 的形式。可用两成分模曲线 $X_0(389p)$ 的 $\mathbf Z$-角色群识别其度零部分，其余一维为 Eisenstein；或直接用有向 Eichler 理想类。参见 Ribet, *Bimodules and abelian surfaces*, §§2–4，及 Kohel, *Hecke module structure of quaternions*, §§3–4。若原远离 $389p$ 的剩余特征 $\mathfrak m_f$ 出现在 $\mathcal C$，则在上述整数格的有限平坦 Hecke 像中，它有一个特征零极小素提升：取联合本征特征的整数阶，无 $p$ 扭，在一个极大理想下取极小素，由整性其特征为零。剩余绝对不可约排除 Eisenstein。所余新形式 $g$ 在 $p$ 是 Steinberg，$a_p(g)=\pm1$。普通局部表示的两个剩余惯性特征为 $\omega$、$1$，前者非平凡。其唯一一维未分歧商的算术 Frobenius 为 $\overline{a_p(g)}$；确实普通特征零上三角表示的对角是 $\chi_{\rm cyc}\eta^{-1},\eta$（此处 $\eta$ 未分歧，$\eta(\mathrm{Frob})=\pm1$），在任意稳定格取子线的饱和交即可逐项约化。对 $f$ 的同一普通序列，该商的 Frobenius 为单位根的约化 $a_p(E)\bmod p$。普通局部表示定理可见 Wiles, *On ordinary $\lambda$-adic representations associated to modular forms*, Thm. 2.2.2。全局 Chebotarev、Brauer–Nesbitt 和绝对不可约给两剩余表示真正同构，故这两个唯一未分歧商同构，与非异常条件矛盾。

现在在实际 $\mathbb T$ 作 Artin 局部分解，令 $e$ 为 $\mathfrak m_f$ 分量的幂等元。于是 $e\mathcal C=0,\ eL=L$。任取各管仿射原点，写 $t_s$ 为相对该原点的切坐标，则
$$
                     L=e\big((k_st_s)_{s\in\mathcal S}\big).
$$
若某管有额外自同构且 $k_s\ne0$，其切作用必平凡，因为 $k_s$ 是不变余切向量。素于 $p$ 的有限群在斜率为一的仿射群中也只能平凡作用；若 $k_s=0$ 则零函数本身不变。因此任意所选原点均可入式。$e$ 是有限个好 Hecke 算子的多项式。由普通整数 Hecke 乘法律可以写作有限和 $\sum_m c_mT_m$，其中 $p389\nmid m$，$T_m$ 按全部 $m$ 阶有限子群求和（允许非循环）。下取 $q$ 避开这些 $m$ 的支撑。

原始参考：[Ribet, Bimodules and abelian surfaces](https://math.berkeley.edu/~ribet/Articles/bimodules.pdf)，[Kohel, Hecke module structure of quaternions](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/hecke.pdf) §§3–4（尤其四元数 Hecke 格与角色群的比较），及 [Wiles, Invent. Math. 94 (1988), 529–573](https://doi.org/10.1007/BF01394275) 的普通局部表示定理。此处只用普通上三角序列；本段已逐项说明从稳定格约化到唯一未分歧商的推论。


## 17. 原 q 核对数与晶体位移的同一四元数格公式

沿用 §16 的固定曲线、父 CM 点、真实有限 Hecke 模及其幂等元。以下所有同源保留原 389 级方向。

### 原核位相和晶体位移

固定 $\mathcal S$ 每个 $s$ 的一个同源 $\delta_s:s_0\to s$ 保持 $389$ 级结构，次数 $d_s$ 素于 $389p$。它可由对应可逆 Eichler 理想类中素于 $389p$ 的整代表取得；从一分式代表出发，在 $389,p$ 的局部主生成元处用弱逼近选相同余类的元素，然后清除其余分母。以 $\delta_s$ 作用在实际父 $x_1$ 上给该管的原点。相应 $\mathrm{Hom}(s_0,s)$ 通过 $\delta_s^{-1}$ 标于 $B=\mathrm{End}^0(s_0)$，保持 $389$ 标记的全同源构成实际有向格 $\Lambda_s$（要求整同源将源循环子群映入目标子群）。若 $p389\nmid mq$，则同源次数为 $mq$ 时映入就是映到。每个目标核由 $|\mathrm{Aut}(s)|$ 个同源代表。$K$ 在 $B$ 的嵌入由 $x_1$ 的真实 CM 给出。取
$$
 B=K+Kj,\qquad jz=\bar z j,\quad j^2=-p .
$$
确实 $-p$ 在无穷处及惰性 $p$ 处不是范数，在分歧的 $7$ 处是范数，因为 $(p/7)=(-7/p)=-1$，$(-1/7)=-1$，所以 $-p$ 是当地平方单位。在 $2$ 域分裂，其余未分歧处单位均为范数。分类及 Skolem–Noether 使该模型尊重原 CM 嵌入。各 $\Lambda_s$ 与同一个 $K^2$ 标准格可公度。

写 $\delta_s^{-1}\gamma=z+w j$，则物理次数条件是
$$
             n=z\bar z+p w\bar w=mq/d_s .
$$
在 $s_0$ 逆变晶体的 $W_2$ 上取 $O_{K,p}$ 两特征线的基 $e_0,f_0$，第一条为真 $x_1$ 的 Hodge 线。经 $\delta_s^*$ 同一化目标晶体。所定 $p$ 嵌入下
$$
 z^*=\operatorname{diag}(z,\bar z),\qquad
 j^*=\begin{pmatrix}0&b\\-p/b&0\end{pmatrix},\quad b\in W(k)^\times.
$$
$j$ 的局部赋值为 $1/2$，其平方是 $-p$。其模 $p$ 矩阵平方零、秩一，保持 Hodge 线，故下左项被 $p$ 整除，上右项为单位。特别 $z,w$ 均为 $p$ 整数，因 $\mathrm{End}(s_0)\otimes\mathbf Z_p=O_{K,p}+O_{K,p}j$。由逆变次序 $(wj)^*=j^*w^*$，$\gamma^*$ 的矩阵为
$$
 \begin{pmatrix}z&b\bar w\\-p w/b&\bar z\end{pmatrix}.
$$
目标 Hodge 线 $e_0+pt f_0$ 拉回到父 Hodge 线的条件给 $t=w/(b\bar z)$，由 Grothendieck–Messing 得到实际唯一提升同源的目标管位移。又因 $n$ 是 $p$ 单位，格上就有
$$
                              t=zw/(bn)\pmod p .
$$
在所有矩阵中 $b$ 的约化相同，$k_s$ 是用 $\delta_s^*$ 搬运后这个 $t$ 坐标的相应真实余切值。

在 $q$ 处将 $s_0[q]\simeq\mathbf F_{q^2}$ 作一维 $O_K/q$ 空间，选任一生成元，把标记的基准线记为 $\mathbf F_q$。$j(v)=t_q\bar v$，$t_q\bar t_q=-p$。取 $q$ 避开全部 $\delta_s$、固定全格分母和指数。若 $\mathrm{Nr}(\alpha)=mq/d_s$，其 $q$ 行列式赋值恰一，其模 $q$ 矩阵秩一。因 $K/q$ 惰，约化一旦有 $z$ 或 $w$ 为零，范数式将迫两个同时零，与秩一矛盾。令 $h:\mathbf F_{q^2}^1\to\mathbf F_p$ 为真环类发生元的加法对数，按 $v\mathbf F_q\mapsto v/\bar v$ 标记。交换 Artin 互反规范只将 $h$ 换为 $-h$。实际核角是 $h(-t_q w/z)$，而像角是 $h(t_q w/\bar z)$；两者不得互换。因 $v\mapsto v/\bar v$ 在范数一群上是平方，
$$
 2h(-t_qw/z)=h(t_q/\bar t_q)+h(w/\bar w)-h(z/\bar z).
$$
原 $\mathrm{Pic}(O_q)$ 已等于全 $q+1$ 个核。基准线变化给公共常数，完整无权和为 $T_qL(x_1)=a_qL(x_1)=0$。故其原单素局部导数有实际等式
$$
 \sum_{C\subset s_0[q]}{\rm ind}_q(C)L(x_1/C)
 =
 \sum_{s,m}\frac{c_m k_s}{2|\mathrm{Aut}(s)|\,b\, n}
 \sum_{\substack{z+wj\in\Lambda_s\\z\bar z+p w\bar w=n}}
   zw\,\big\{h(w/\bar w)-h(z/\bar z)\big\},\qquad n=mq/d_s .
$$
左端只计阶 $q$ 子群。证明是将§16 的真 $e$ 转置到每个 $x_1/C$；互素 $m,q$ 的两个核的复合唯一，每个真 $mq$ 核均计一次。公共 $t_q$ 项乘的是同一完整 $e$ 后的无权和。左右均按所选同一 $p$ 嵌入取值。右边的两项是同一 $K^2$ 格中两个变量各自的环类对数，保原 $389$ 方向和全部 $s,m$。它也可写为固定格陪集上两列权二 CM 二元 theta 的形式反向一阶变分：在 $k[J]/J^2$ 内给 $z$ 乘 $1-Jh(z/\bar z)$，给 $w$ 乘 $1+Jh(w/\bar w)$，取范数壳 $n$ 的 $J$ 系数。此处只使用 $z,w$ 为 $q$ 单位的真壳；若定义全级数，应把非单位项明确置零。已证的 $k_{s_0}\ne0$ 并不决定该带全对数差的单个壳。

### p 处必须保留的晶体框架

在 $O_{B,p}^{\times}$ 上令 $\eta(z+wj)=z/\bar z\bmod p$、$\tau(z+wj)=w/\bar z\bmod p$。二者实际满足
$$
 \eta(gg')=\eta(g)\eta(g'),\qquad
 \tau(gg')=\tau(g)+\eta(g)\tau(g').
$$
这是由 $(z+wj)(v+yj)=(zv-pw\bar y)+(zy+w\bar v)j$ 直接得到。特别地，在本文右置 $j$ 的约定下，$\tau(1+yj)=y\bmod p$。它把 $\tau(g)$ 在左乘时送至 $\tau(g)+y$，在右乘时送至 $\tau(g)+\eta(g)y$。当 $y$ 为单位时两个增量都非零。由此在 $p$ 处实际用到的是保 Hodge 线的二维仿射作用及原函数所在的切线系数；对右手 $O_{K,p}^{\times}$ 不变，并未对整个 $O_{B,p}^{\times}$ 取不变量。把 $\tau$ 在每个固定范数壳改写成 $zw/n$ 后，此局部作用与固定 $\delta_s^*$、$b$ 和 $k_s$ 全部仍在。好位幂等 $e$ 是先在真正 $\mathcal W$ 上消去管常数，然后转置为全部 $m$ 同源。其定义没有用到标量权四、$p$ 处最大阶不变的 Brandt 本征投影，不能从这条谐多项式壳式读出那种局部型。

## 后续全域比较

§18起移至[原Cartan扭体与整Heegner父迹续卷](R1079-original-cartan-torsor-and-integral-heegner-trace.md)，避免单文件超过100KB。原各节保留。
