# R1578　原三原像的二次角色、四循环的迹检测与 Z 的奇指数根基

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明所列无条件定量下界，尚未排除原完幂。**沿 R1336、R1366、R1448、R1574 的同指标四域，取充分大的 $p\equiv-1\bmod12$、$d=19,43,67,163$、$K=\mathbf Q(\sqrt{-d})$、原 $B_p(G_d)=Z^p>1$。记 $A=A_d$，$F=F_p$，令
$$
 R=\prod_{v_\ell Z\ {\rm odd}}\ell .
$$
则对任意 $\eta>0$ 有
$$
                         R\gg_{d,\eta}p^{256/103-\eta}.                 \tag{S1}
$$
不要求 $Z$ 的素因子全负，也无需原局部单位、椭圆第二位或调节子非零。如果只有一个奇指数素因子，(S1) 是对该素数本身的下界。全部素因子可含任意偶指数。对固定 $d$，充分大 $p$ 时 $R>1$，因为 $R=1$ 会使 $B_p$ 本身为平方，固定指数二的 Everest–Reynolds–Stevens 定理给此类指标有限，见 R1336 §5。

## 1. 从两条原曲线的二根差下降到一条固定三次域

令 $H=\mathbf Q(A[2])$，$\operatorname{Gal}(H/\mathbf Q)=S_3$。取配方并使首项为一的短三次函数 $f_A,f_F$，按原模六标记以 $e_i,e'_i$ 记两组三根，$i=0,1,2$。有理伸缩同时乘同一标量的根差，其导数比只变一个平方，故也可用 R1366 §1、R1448 §1 中与短模型有理二次扭相差的三次式。令 $C_i=\mathbf Q(e_i)$，$\pi Q_i=P$、$T=(0,1)$、$\delta_i=\Psi_p(X(Q_i))/\Psi_p(2)$ 皆用 R1366 的实际 $E_0$ 标记。$Q_0,Q_1,Q_2=Q,Q+T,Q-T$ 按这个次序取。

置 $D_{ij}=(e'_i-e'_j)/(e_i-e_j)$，$g_i=f'_F(e'_i)/f'_A(e_i)=D_{ij}D_{ik}$。对相异 $i,j,k$ 写 $u=(e_i-e_j)/(e_i-e_k)$，有
$$
       D_{ij}/D_{ik}=u^{p^2-1}(\delta_k/\delta_j)^3,\qquad
       g_i=(\delta_j\delta_k)
        \left(\frac{D_{ik}}{\delta_j}
          u^{(p^2-1)/2}\frac{\delta_k}{\delta_j}\right)^2.            \tag{S2}
$$
首式先取 $(i,j,k)=(2,0,1)$。R1366 §1 同一排序给 $u=(1+Y(Q))/2$；F 用 $[-p]Q_i$，见 R1448 §1，且 $[-p]T=T$，因此新交比为 $1-\lambda([p]Q)$。原 (TU.4) 第二式恰给首式。循环换基点或取逆给其余排序；也可对已有式用 $S_3$ 运输，所有横坐标和 $\delta_i$ 按原二根同步置换。在换位 $j\leftrightarrow k$ 下，$h=u^{(p^2-1)/2}(\delta_k/\delta_j)$ 变为其逆；由首式 $h^2=(D_{ij}/D_{ik})/(\delta_k/\delta_j)$。故括号里的 $D_{ik}h/\delta_j$ 本身被换位固定，确在 $C_i$。这排除了在 $H$ 中取平方根再降到三次域可能引入的 $-d$ 扭。

固定一个 $i$，令 $C=C_i$，$\chi$ 是 $C(\sqrt{\delta_j\delta_k})/C$ 的二次 Hecke 角色。令 $L=H(\sqrt{\delta_1\delta_2},\sqrt{\delta_2\delta_0},\sqrt{\delta_0\delta_1})$。三根号的积可取为有理数 $\prod_i\delta_i$（R1366 TU.3），故在这些根号及三根的同时作用中只出现偶数个变号。$L/H$ 的群嵌入二维偶变号模，并在 $S_3$ 下稳定。对任一 $\ell\mid R$，R1366 §2 给唯一标记 $c$ 的赋值 $v_\ell(\delta_c)=p v_\ell Z$，其它两个为零，$H/\mathbf Q$ 在 $\ell$ 未歧。含 $c$ 的两个乘积赋值奇，故群非零。偶变号模对 $S_3$ 不可约，所得群为整个四元群，包含原 $S_3$ 商的总群因此是全部偶变号置换群 $V_4\rtimes S_3=S_4$。此处将 $S_4$ 实现在四个积为正号的符号向量上；其符号角色 $\epsilon$ 正是原 $K/\mathbf Q$ 的角色。三个根号线给三维表示 $V=\operatorname{Ind}_{G_C}^{G_{\mathbf Q}}\chi$，为该四点置换表示去掉常数（在四个符号向量上取三个坐标函数）。取 $\chi'=\chi\epsilon|_{G_C}$。二者对 $V_4$ 的限制均非平凡，因此都是非平凡 Hecke 角色。

这两个角色的有限导子 $\mathfrak f$ 都满足
$$
                       R^2\le N_C(\mathfrak f)\ll_d R^2.               \tag{S3}
$$
在 $\ell\mid R$ 取上面同一几何位，$\delta_j\delta_k$ 在 $i=c$ 的标签为单位，另外两个标签恰为奇赋值；三次域的素位按 Frobenius 轨排序。负位分解 $1+2$，分歧的是度二位；正位分解 $1+1+1$，分歧的是两个真正的非连通标签。奇剩余特征的二扩只有驯导子一，故两者共同给 $\ell^2$。在 $\ell\mid Z$ 但 $v_\ell Z$ 偶时，各赋值皆偶，二角色未歧。其余奇位除固定 $d$ 之外由 R1366 §2 的准确支撑同理，包含 $3,p$；$\epsilon$ 只在 $d$ 或无穷处改变导子。在二处 $C$ 的完成域固定，其乘法群模平方有限（单位过滤足够深即为平方），导子有固定上界；$d$ 处亦只有固定可能。故 (S3) 对变动 $p,Z$ 一致。

## 2. 真四循环的好素数下界和负 Tate 位的读数

取 $q\nmid6dpZ$。要使算术 Frobenius 在 $S_4$ 中成为四循环，须其在 $H$ 上为换位，即 $\epsilon(q)=-1$。对这类素数，原 $A$ 的 CM 迹为零，$F$ 在 $q$ 好，模 $6,p$ 的两个真表示同构给 $a_q(F)\in6p\mathbf Z$。设 $c$ 为其固定二根，$\mathfrak q_c$ 为对应的度一位。另两根号的变号乘积被固定根号的变号决定；于是此有符号换位是四循环当且仅当 $\chi(\mathfrak q_c)=-1$。

用两条曲线的好配方极小模型计算 (S2)，在 $q>3$ 的根差比例只经有理公共伸缩而改变平方类。对剩余方程 $Y^2=f(X)$ 的唯一有理二根 $e$，一半 $(e,0)$ 的横坐标恰为 $e\pm\sqrt{f'(e)}$，可由二点平移 $X\mapsto e+f'(e)/(X-e)$ 的不动点得出。若两横坐标都不在 $\mathbf F_q$，没有有理半点；若横坐标在 $\mathbf F_q$，Frobenius 对选定半点 $Q'$ 的差在 $\{0,(e,0)\}$ 内，另一条非有理二线的 Frobenius 差正为 $(e,0)$，所以平移某个二点可取有理半点。有限群的二主部循环（唯一有理非零二点），所以有理半点等价于 $4\mid q+1-a_q$。商 (S2) 由此给出
$$
      \chi(\mathfrak q_c)=(-1)^{a_q(F)/(6p)}
         =\left(\frac{\delta_j}{\mathfrak q_2}\right),                \tag{S4}
$$
其中 $\mathfrak q_2$ 是三次域另一度二位，符号由 $\delta_j\delta_k$ 是其剩余范数而得，$3p$ 为奇数。四循环迫 $|a_q(F)|\ge6p$，Hasse 界遂给 $q\ge9p^2$。若换位不成立，Frobenius 不为四循环。

另在实际负 $\ell\mid Z$，度一素 $\mathfrak l_c$ 仍未分歧。$F$ 极小模型的简单根与两个重合根的差之积在 $\mathbf F_\ell^\times$ 是平方；重合的剩余根由 Frobenius 固定。原 $A$ 的唯一有理二根则按上段由 $\#A(\mathbf F_\ell)=\ell+1$ 检测。因此
$$
      \chi(\mathfrak l_c)=(-1)^{(\ell+1)/2}
        =\left(\frac{\delta_j}{\mathfrak l_2}\right).
$$
右端在度二位取单位 $\delta_j$ 的元素符号，即使 $\chi$ 在该度二位分歧亦可如此读。并未将坏位冒认作全 $S_4$ 扩张的未分歧 Frobenius。

## 3. 相同的小素数 Euler 因子与变动坏位的总误差

比较以下真 Hecke 乘积；两边同时去掉有理 $2,3,d,p$ 的全部 Euler 因子，用上标 $*$ 记。
$$
       A_1(s)=(\zeta(s)L_C(s,\chi'))^*,\qquad
       A_2(s)=(L_{\mathbf Q}(s,\epsilon)L_C(s,\chi))^* .
$$
其四维表示为 $1\oplus(\epsilon\otimes V)$、$\epsilon\oplus V$。对偶置换其角色相同；对换位，$V$ 迹一，两边的迹也相同；对四循环，$V$ 迹负一，两边的迹之差四。非四循环的任何正次幂仍非四循环，所以在这全部共轭类上由迹的幂和确定的 Euler 多项式完全相同。由 §2，在所有 $q<9p^2$、$q\nmid6dpZ$，两边真 Euler 因子一致。这里 $p$ 指给定素指标，而两边包含 $p$ 的整数系数已一并删掉。

设 $a_i(n)$ 是这两个级数的系数。各局部 Satake 特征值绝对值至多一，度合计至多四（含分歧位的不变子空间），故 $|a_i(n)|\le d_4(n)\ll_\varepsilon n^\varepsilon$。取固定非零非负 $w\in C_c^\infty((1,2))$，$X=p^2$。在 $n<2X$，除非有 $\ell\mid(n,Z)$，两系数相等。每个 $\ell\mid Z$ 均为 $\pm1\bmod p$（R1411、R1529），所以
$$
   \sum_{\substack{\ell\mid Z\\\ell\le 2X}}\frac1\ell
      \ll\sum_{1\le j\le(2X+1)/p}\frac1{pj-1}
      \ll \frac{\log(2X)}p .
$$
故
$$
 \left|\sum_n(a_1(n)-a_2(n))w(n/X)\right|
       \ll_\varepsilon X^{1+\varepsilon}\frac{\log(2X)}p .            \tag{S5}
$$
此处对偶指数的所有变动坏素同样扣除；没有在中心线删去无界多个 Euler 因子所产生的乘积损失。

## 4. 极点留数、次凸性与原整数的不等式

$A_2$ 整，$A_1$ 在一处有一个简单极点，留数 $\gg_d L_C(1,\chi')$。所删四个有理素的有限多项式在一处的绝对值下界为 $\prod_{q\mid6dp}(1-1/q)^4\gg_d1$。令 $J=C(\sqrt{-d\,\delta_j\delta_k})$，则 $[J:\mathbf Q]=6$，正规闭包包含在上面的 $S_4$ 域，$\zeta_J/\zeta_C=L_C(s,\chi')$。导子–判别式公式和 (S3) 给 $|\operatorname{disc}J|\asymp_d R^2$。固定六次、判别式趋于无穷的任何互不同构子列为 asymptotically bad：所有定范数素位数及实复位数有固定上界，除以 $\log\sqrt{|\operatorname{disc}J|}$ 皆趋零。Dixit 的无条件定理给 $\log\operatorname{Res}_{s=1}\zeta_J=o(\log|\operatorname{disc}J|)$。有界判别式只有有限多域，固定 $\operatorname{Res}\zeta_C>0$，于是每个 $\varepsilon>0$ 都有 $L_C(1,\chi')\gg_{d,\varepsilon} R^{-\varepsilon}$。[A. B. Dixit, *On the Generalized Brauer–Siegel Theorem for Asymptotically Exact Families of Number Fields with Solvable Galois Closure*, IMRN (2021), Th. 3.2，作者稿 §§2–3 及 §5.2](https://arxiv.org/pdf/1906.11910)

记 $b=103/512$。对 $\xi=\chi,\chi'$，把 Han Wu 的 Hecke 字符混合次凸界施于 $\xi|\cdot|^{it}$，其有限导子范数 $\ll_d R^2$，无穷解析导子 $\ll_d(1+|t|)^3$，实处符号只有有限选择。GL$_2$ 的可用 Ramanujan 指数对所有数域均为 $7/64$，因而 $(3+2(7/64))/16=b$。所以
$$
     |L_C(1/2+it,\xi)|\ll_{d,\varepsilon}
                         R^{2b+\varepsilon}(1+|t|)^{O(1)} .
$$
$\zeta$、固定 $\epsilon$ 的函数在该直线上至多按 $t$ 多项式增长；删四个有理素引入的有限多项式在该直线有统一绝对上界。若只用凸性，同式取 $b=1/4$。[H. Wu, *Burgess-like subconvexity for GL$_1$*, Compositio 155 (2019), Th. 1.1，作者稿 p. 3](https://arxiv.org/html/1604.08551v6)；[V. Blomer、F. Brumley, *On the Ramanujan conjecture over number fields*, Annals 174 (2011), Th. 1, p. 583](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p18-p.pdf)

以 $w$ 的 Mellin 变换从 $\Re(s)=2$ 移到 $1/2$。Hecke 函数的解析延拓、纵带多项式界及 $\widehat w$ 的任意次速降给
$$
   \sum_n(a_1(n)-a_2(n))w(n/X)
   =X\widehat w(1)\operatorname{Res}_{s=1}A_1+
           O_{d,w,\varepsilon}(X^{1/2}R^{2b+\varepsilon}).
$$
$\widehat w(1)>0$；取 $R\le p^3$（其它范围已胜过 (S1)），将此式和 (S5) 相比。$\varepsilon$ 充分小时，$X^\varepsilon\log(2X)/p=o(R^{-\varepsilon})$，故
$$
                p=X^{1/2}\ll_{d,\varepsilon}R^{2b+2\varepsilon}.
$$
令 $\varepsilon$ 依赖给定 $\eta$ 而趋小，得到 (S1)，仅用凸性则得 $R\gg_{d,\eta}p^{2-\eta}$。此证明比较同一三原像二扩张在全部小好素数的真实迹，再计入同一 $Z$ 所有坏素的倍数。现有 $\log Z=O_d(p)$ 仍允许 (S1)，故未由此排空原全负支。全文纸面。
root 独核：逐读 R1366 的原排序、TU.4 第二式及全部有限赋值，(S2) 的平方因子确在固定三次域，不添 $-d$ 扭；唯一有理二点的半点判据和全部非四循环的正次幂均已核准。亲读 [Everest–Reynolds–Stevens, Theorem 0.1](https://arxiv.org/pdf/math/0606003)，其固定完幂指数的底数允许任意整数，故 $R=1$ 的有限排除有效；未误套底数须为素数的另一条定理。另亲读 Dixit Theorem 3.2 的完整量词、Wu Theorem 1.1 的全数域解析导子界及 Blomer–Brumley Theorem 1 的 $7/64$。固定次坏族、有限坏位 Euler 因子和全部 $Z$ 位的 $O(X^{1+\varepsilon}\log X/p)$ 误差均保留；常数允许无效，原全局门仍 OPEN。
