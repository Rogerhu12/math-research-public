# R1582　原模九投射变形的完整三个 Miller 商及同一族小素数上的立方检测

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明所列完整三类及同一族小素数条件；未排空原完幂。**沿 R1336、R1368、R1531、R1548、R1579 的同指标四域，$p\equiv-1\bmod12$、$B_p(G_d)=Z^p>1$、$F=F_p$、$A_d$ 为实际参考。用 $H=H_2=\mathbf Q(\zeta,r_1,r_2)$、$D=\mathbf Q(\sqrt{3d})$、$E_0:Y^2=X^3+1$、$2R=P$、$e_i=-\zeta^i$、$T_i=(e_i,0)$、$g_i=Y/(X-e_i)$，$i=0,1,2$。$\zeta$ 是固定的原三次 Weil 根。在含它的域，写 $\kappa_x(g)=\log_\zeta(g\sqrt[3]x/\sqrt[3]x)$。取 R1579 的原 CM $\mathbf F_9=k$ 坐标，$j^2=-1$、$\phi:z\mapsto z^3$。以下给出全部三个同一原点的数
$$
           L_i=\frac{g_i([p]R)}{g_i(R)}=z_i^p U_i^{a_i}               \tag{K9.1}
$$
的全局解释。$z_i,U_i,a_i$ 正是 R1548 (QG.2)，其中 $(z_0)=\mathfrak z/\bar{\mathfrak z}$，$z_0,U_0,L_0\in D$。原半点单位指数可为零。

## 1. 固定变形的四个标记及其矩阵

用实际模三标记 $A_d[3]\to F[3]$（辛），在其任一模九基提升下取 R1579 §1 的无迹余循环 $C(g)=a(g)j+w(g)\phi$。在 $G_H$ 上原模三矩阵是标量，故 $C|_{G_H}$ 是到 $\mathfrak{sl}_2(\mathbf F_3)$ 的同态。也可在 $\mathrm{PGL}_2(\mathbf Z/9)$ 中取差：其第一同余核是 $M_2(\mathbf F_3)/\mathbf F_3 I$，用 $M\mapsto M-\mathrm{tr}(M)I/2$ 识别于 $\mathfrak{sl}_2$。在 $G_H$ 上两个投射表示自身都落在这个阿贝尔核内，彼此相减与 R1579 的同态一致。

令 $v_S\in A_d[3]$ 为一条直线的任一非零生成，$S=O,T_0,T_1,T_2$。定义它的顺序如下：按[原半点域与真实 Tate 三线札记](../notes/2026-11-30-original-projective-three-torsion-line-and-six-marked-critical-trace.md) §§1–2 的四根 $(+++),(+--),(-+-),(--+)$ 给实际 $F$ 标号，再沿指定的模三标记送回 $A_d$。这避免从两种投射标记仅有相同分裂域推定它们按相同号。取 $k$ 的基使 $v_O=1$，固定 $j$ 及 $\alpha\in\mathbf F_3^\times$ 使
$$
 \log_\zeta e_3(v,z)=\alpha\operatorname{Tr}_{k/\mathbf F_3}(j v z^3).
$$
此式约定 Tate 基上 $e_3(\zeta,q_T^{1/3})=\zeta$，若原 Weil 配对整体采用相反定义，则同时以其负对数归一。定义
$$
 N_v(z)=v\log_\zeta e_3(v,z),\qquad
 \varepsilon_{i,S}=\begin{cases}1&S=O,T_i,\\-1&\text{其余两点},\end{cases}
 \qquad K_i=-\frac{2}{4}\sum_S\varepsilon_{i,S}N_{v_S}.              \tag{K9.2}
$$
这里 $N_{-v}=N_v$。四条线在任一基下有代表 $u,v,u+v,u-v$，故 $\sum_S N_{v_S}=0$（素数三）；$N_u,N_v,N_{u+v}$ 线性无关，由两个相反的三角初等矩阵和一个非零对角分量即见。三个 $\varepsilon_i$ 是 Klein 四群上全部非平凡符号，因四在 $\mathbf F_3$ 可逆，(K9.2) 的 $K_i$ 是 $\mathfrak{sl}_2(\mathbf F_3)$ 的一组基，且 $-\sum_i\varepsilon_{i,S}K_i=2N_{v_S}$。

有以下实际等式：
$$
            C|_{G_H}=\sum_{i=0}^2 K_i\,\kappa_{L_i}.                 \tag{K9.3}
$$
其对角投影在 $D$ 上给
$$
       [\gamma] =2\alpha[L_0]=2\alpha\{p[z_0]+a_0[U_0]\}
                          \quad\text{于 }D^\times/D^{\times3}.       \tag{K9.4}
$$
其中 $\gamma$ 表示原 $a$ 的 Kummer 类。确切地说 $a$ 的系数原是 $\mathbf F_3(\epsilon_K)$；在 $G_D$ 上 $\epsilon_K=\epsilon_{K_0}$，以同一 $\zeta$ 识别于 $\mu_3$。$D$ 的非平凡有理共轭取该类的负号。

## 2. 四尖的函数域计算与未分歧部分在两个真点的相等

在 $H(E_0)$ 以 $V\in E_0$ 为变量，$l=3d$，取
$$
 \mathcal F_V:y^2=x^3-3lX(2V)x-2l^{3/2}Y(2V).
$$
这里 $\sqrt l\in H$，固定变量 $V$ 的倍法确在原 $E_0$ 上。离开四个二挠点，这是光滑族，因为判别式恒为 $-1728l^3$。写 $k_i(V)=3X(V)^2/(2Y(V))-g_i(V)$，切线公式给 $k_i(V)^2=X(2V)+\zeta^i$、$\prod_i k_i(V)=Y(2V)$。同一源札记 §1 的三分多项式表明 $\sqrt l\sum_i\epsilon_i k_i(V)$（$\prod\epsilon_i=1$）给全部四条投射三线；在函数域中互异并保持上述次序。因此泛纤维的投射模三表示在 $G_{H(E_0)}$ 上平凡。用与 §1 恰同的四线基识别其投射模九表示，从而它给第一同余核中的一个同态 $c_{\rm fam}$。模九的基提升任意，因为此核阿贝尔，模三标号固定后的两种提升对该同态作用相同。这个同态在上述光滑开集处处未歧，来自有限 étale 九挠。

在 $V=S$ 的形式盘，$2V$ 的参数是一阶单位倍，$j(\mathcal F_V)$ 有恰六阶极。过几何剩余域，该族是 Tate 曲线的至多二次扭，Tate 参数有赋值六，投射表示杀该二次扭。以抽取盘参数三次根所给的正驯生成元测量，$q_T^{1/9}$ 的乘法变换在投射第一同余核是 $2N_{v_S}$：Tate 基 $(\zeta_9,q_T^{1/9})$ 的幺幂系数为六，除三得二，$e_3(\zeta,q_T^{1/3})=\zeta$。$S=O$ 时三个 $k_i$ 的同一首项使 $(+++)$ 为离开三点簇的唯一根，Tate 商中正是连通 $\mu_3$ 线；$S=T_i$ 时平移 $V\mapsto V+T_i$ 保 $2V$、保 $k_i$ 的号而变另外两号，故离簇根按同一原四标号运输。最后一个号也可由切线–半点反公式核：$k_i$ 是选定的三个平方根，平移 $T_i$ 改变另两个根的号，且在 $T_i$ 盘的首项比为 $(+,-,-)$ 及其置换。

$\mathrm{div}\,g_i$ 在 $O,T_i$ 是一阶极、其余两二挠点是一阶零，所以其盘上的三 Kummer 驯值是 $-\varepsilon_{i,S}$。由 (K9.2)，
$$
        c_{\rm fam}-\sum_i K_i\kappa_{g_i(V)}
$$
在四尖亦未歧，故延为整个光滑射影 $E_0/H$ 上的 étale 一次上同调类，系数为三个平凡 $\mu_3$。此处只需光滑曲线的 Kummer 留数正合性：标量分量由有理函数给出；各点赋值被三整除，则归一化三次根盖在每点 étale（局部除去均匀元的三次幂后只抽单位的三次根）。这在非几何点也成立，因为基域特征零。

若 $\beta$ 是这样的未歧类，$n\equiv1\bmod3$，则 $[n]^*\beta=\beta$。在几何 $H^1(E_0,\mu_3)=\mathrm{Pic}^0(E_0)[3]$ 上，$[n]^*$ 作用为 $n$，这是椭圆曲线的自对偶或次数零除子的群律；于是差来自 $H^1(H,\mu_3)$。在有理原点 $O$ 的拉回为零（$[n]O=O$），故该常数也为零。取 $n=-p$。在 $-pR$ 与 $R$ 评价并相减，所有未歧分量精确消去，$g_i(-pR)/g_i(R)$ 与 (K9.1) 只差是立方的 $-1$。

在两个端点，$k_i(-pR)=-k_i(pR)$，对短模型的 $x\mapsto-x$ 和相应二次扭给同一带标号投射表示；在 $R$ 处是固定模型 $A_d$ 的投射表示（$k_i(R)$ 为原 $r_i$，直接由 $g_i(R)=r_j+r_k$ 与切线式）。更明确，若起点按四根识别与原 $A_d$ 的实际基有投射差，它在 $\operatorname{PGL}_2(\mathbf F_3)=S_4$ 中与完整原 $D_4$ 交换，故只可能为 $1$ 或非分裂 Cartan 的中央对合 $[j]$。取其实际 CM 提升 $[\sqrt{-d}]$；在 $G_H\subset G_K$ 上它与固定 $A_d$ 的整个模九表示交换，基提升的第一同余差亦因原投射值已经落在阿贝尔核内而无影响。端点 $-pR$ 则从一开始按原 $F$ 的真标记选基。这样所得表示之差恰是 (K9.3)，未将可变 $F$ 的投射换标任意吸收。

最后，$N_v(z)$ 在线性项为 $-\alpha j N(v)z$。$(+++)$ 与 $(+--)$ 是两条复共轭稳定的投射线，分别有 $k$ 代表 $1,j$，另两条有代表 $1+j,1-j$；前两范数 $1$ 后两 $-1$。所以 $N(v_S)=\varepsilon_{0,S}$。由 (K9.2) 正交，$K_i$ 在 $j$ 的分量为 $2\alpha$ 当 $i=0$、否则为零。$[H:D]=4$ 的限制在模三 Kummer 类上单射，给 (K9.4)。

## 3. 原整数的标记根、模九整格及小素数行

(K9.3) 还识别具体复合域：
$$
 H(\mathbb P A_d[9],\mathbb P F[9])
    =H(\mathbb P A_d[9],\sqrt[3]{L_0},\sqrt[3]{L_1},\sqrt[3]{L_2}).
$$
这里 $\mathbb P$ 明指 **PGL 表示的核**，即完整模九的投射标记。为了核等式，先限制到固定 $\mathbb P A_d[9]$ 的群，两个群的核由 (K9.3) 与 $K_i$ 线性无关严格相同。对 $\ell\mid R_3$，每个 $S$ 标记各有上位，$v(L_i)=-\varepsilon_{i,S}p v_\ell Z$。四行矩阵秩三；固定 $A_d$ 在 $\ell$ 好且 $\ell\ne3$，其模九域未歧，故扩底后该秩也不损。因 R1579 §1 的固定三次幂排除给 $R_3>1$，这三个 Kummer 类在两种底域上都独立。

R1579 的模三域给 $3$ 处满非分裂惯性与外 Frobenius。$F,A_d$ 均好且 $a_3(F)=a_3(A_d)=0$。[G. Bosco, *The 3-adic representations arising from elliptic curves over $\mathbf Q_3$ with potential good reduction*, JTNB 37 (2025), §4.1.1, Prop.4.1 p.87 及 §5.2](https://orbi.umons.ac.be/bitstream/20.500.12907/54162/1/JTNB_2025__37_1_79_0.pdf) 给相同的滤过晶体：Frobenius 多项式为 $X^2+3$，其中心化子 $\mathbf Q_3(\sqrt{-3})^\times$ 在有理滤过直线上传递，晶体函子全忠实。有理同构按相对格乘三的幂，使剩余非零，再用模三不可约及 Nakayama 即为整同构。剩余中心化子同时与 $k^\times$ 和非线性 Frobenius 交换，恰为 $\mathbf F_3$，故最后乘 $\mathbf Z_3^\times$ 标量可对齐原指定标记。于是 $C$ 在 $3$ 处为余边界，在原投射模三已平凡的每个 $H_w$ 上该余边界为零，三个 $L_i$ 在所有 $w\mid3$ 都是真正当地立方。

设 $q\nmid6dpZ$ 为有理素数。若 $a_q(F)=a_q(A_d)$ 且 $A_d[3]$ 的投射 Frobenius 非平凡，则三个 $L_i$ 在每个 $w\mid q$ 都是当地立方。确实，模三矩阵属于阶十六的正规化子，非标量时正则半单。其三进特征多项式模三可分，$\mathbf Z_3[X]/(\mathrm{charpoly})$ 为二次 étale 代数；两个格在其上各为秩一（模三为自由秩一，提升生成元，按 $\mathbf Z_3$ 秩二判同构）。原模三等变同构是该代数模三的同构，把单位乘子提升便得与原标记对齐的整 Frobenius 共轭。在 $G_{H_w}$ 上模三射影已平凡，故如上 $C$ 为零，而 $K_i$ 独立。由于这些位未歧、$L_i$ 单位、剩余特征不为三，结论也等价于三个数同时为剩余立方。原 $6p\mid a_q(F)-a_q(A_d)$ 给所有 $q<9p^2/4$ 的迹相等；若 $q$ 在 $K$ 惰，$a_q(A_d)=0$ 且 $q<9p^2$ 已足。特别同一个 $z_0^pU_0^{a_0}$ 在每个这类 $D$ 位均为立方（$H/D$ 局部次数除四），原单位指数是同一个，未因换素数而重选。

余下当 $A_d[3]$ 的 Frobenius 为标量 $b I$，$b=\pm1$ 取真实整数提升，$q$ 在 $H$ 全裂。即使一阶迹本身不见任何无迹矩阵，仍有新二次行。在 $w\mid q$ 处取 $c_i=\log_{\bar\zeta}(\bar L_i^{(q-1)/3})$，$M_A=(\rho_{A_d,3^\infty}(\mathrm{Fr}_q)-bI)/3\bmod3$。当 $a_q(F)=a_q(A_d)$ 时
$$
       \det\left(M_A+b\sum_i K_i c_i\right)=\det M_A
                                    \qquad(\bmod\,3).                 \tag{K9.5}
$$
两完整矩阵的 $\det(\mathrm{Fr}_q-bI)=q-b a_q+b^2$ 精确相等；两边都有因子九，先除九再约三。模九一阶差在该位是 $b C(\mathrm{Fr}_q)$，由 (K9.3) 即得。若 $A_d$ 的投射模九亦为标量，$M_A$ 是标量，故 $C(\mathrm{Fr}_q)$ 或为零，或在四条 $\mathbf F_3 N_{v_S}$ 中一条（非零无迹行列式零的核与像为同一直线）。$K_i$、$c_i$、各几何位均取相同原标记。三进好素数、各惰性指数、$\rho_i,\tau,c_0$ 与所有单位调节子仍按原范围保留。这里的整包和二次约束没有排除所有可能的 $Z$。
root 独核：回读原四根/连通线札记及 R1548 QG.2 的全部四个赋值行。泛族判别式为 $-1728l^3$，四尖的投射驯值确为 $2N_v$；Hadamard 基、对角系数 $2\alpha$、$[-p]^*$ 在未歧类上的精确恒等及 $[H:D]=4$ 的限制单射均逐式核准。端点可能的中央 $[j]$ 差使用真实 CM 整提升消除，未在可变 $F$ 上任选换标。三处的完整整标记已另由 [R1581](R1581-original-integral-three-adic-mark-and-oriented-cubic-conductor.md) 支持；非标量好素数使用二次 étale 的秩一整模，标量补集保两整行列式先除九再模三。三个 $L_i$ 和原全部单位指数始终固定相同，未引入随素数改选的常数或单位。全文纸证，未运行数学程序。

