# R1941：原整立方的共同迹、稀疏二次域及实际异常素数对

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。

设 $j$ 为非 CM 有理整 $j$ 值，$T_j$ 为其全部 $p>37$, $p\equiv1\pmod {12}$ 的非分裂 Cartan 正规化子异常素数，取 $P_j=\prod_{p\in T_j}p$。二次扭曲只乘标量，故 $T_j$ 对所有同 $j$ 的有理模型相同。以下在 $T_j\ne\varnothing$ 时，写 $k=\mathbf Q(\sqrt{j-1728})$ 及 $D=|\operatorname{disc}k|$。

[R1837 (11)](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 已给同一曲线所有异常素数深度幂之积的最坏上界。下文 (1) 记下既有比较和本文指定见证共用的量，负支的有效对数比较已在 R1939 登记，亦不作为本文新增结果；本文新增结论是 (2)、(3) 的跨域和实际对稀疏性。

**定理。** 有绝对 $\delta_0>0$，使对所有上述 $j$ 同时有
$$
 P_j\ll_\epsilon
 \begin{cases}
 D^{5/12-\delta_0+\epsilon},&j>1728,\\
 D^{1/2}\log^{5/2}(3D),&j<1728 .
 \end{cases}                                                        \tag{1}
$$
对任意 $\epsilon>0$，存在 $B_\epsilon,C_\epsilon$，使对每个 $X\ge3$，在 $X\le D\le2X$ 中至多有 $C_\epsilon X^\epsilon$ 个二次域 $k$ 需要排除，其余每个 $k$ 的全部相应原 $j$ 同时满足
$$
                     P_j\le C_\epsilon(\log X)^{B_\epsilon}.       \tag{2}
$$
在同一判别式段中，违反 (2) 的实际对 $(j,p)$（$p\in T_j$）也只有 $O_\epsilon(X^\epsilon)$ 个。这里按不同 $j$、不同素数计数；同一 $j$ 的无限多个有理二次扭曲共同计算。

特别地，固定 $A>0$，对任意 $\epsilon>0$ 有实际跨素数计数
$$
 \#\{(j,p):p\in T_j,\ p\le Y,\ D(j)\le p^A\}
                  \ll_{A,\epsilon}Y^\epsilon .                       \tag{3}
$$
取素数投影后仍有同一上界。这特别适用于 R1938 的原正整点 $D\le p^{4-\eta}$ 窗口。R1940 已证明 R1935 假定的负整二分歧支为空，本文不把该空支算作新增覆盖。

## 1. 不依赖异常素数的共同见证

选定 $j$ 的一个有理模型。若 $j>1728$，[R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 给每个 $p\in T_j$ 的正规化子商域均为 $k*\mathbf Q(i)$，星号指两个二次角色的乘积。$k$ 实二次，原二除法域 $H$ 为 $S_3$。记模二标准表示为 $\tau$、符号为 $s$，$i$ 的二次角色为 $\eta=\chi_{-4}$。在 $q$ 属于原 $H$ 的三轮换时有 $s(q)=1$，故共同见证恰是 $q\equiv3\bmod4$ 的原三轮换未分歧素数。由 [R1325 §3](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 此类有一个 $q\ll_\epsilon D^{5/6-2\delta_0+\epsilon}$。同文的实际好模型论证给剩余域 $\mathbf F_q$ 上的一个奇整数迹 $a$。每个 $p\in T_j$ 均有 $q\ne p$（亦由同余类不同即得）且 $p\mid a$。

若 $j<1728$，全部原商特征均为 $s$。模四满时取 R1325 §5 的 $S_4$ 域，模四非满时取 [R1939](R1939-original-four-eight-torsion-effective-four-cycle-witness.md) 的原八阶线旋转商 $S_4$ 域。任一形中该域只依赖所定 $E$，四循环在原模二上的符号为负。模四满的见证给 $a\equiv2\bmod 4$，模四非满的见证给 $a\equiv4\bmod8$。R1939 对两种指定域均给有效的 $q\ll D\log^5(3D)$，并在同一全分歧好约化扩张上给出同一个 $a\ne0$。若 $q\in T_j$，潜在超奇异在素域给 $a=0$，矛盾。故 $p\mid a$ 对每个 $p\in T_j$ 成立（原商号为负即给模 $p$ 迹零）。两种签名皆有 $P_j\mid a$，由 Hasse 得 (1)。特别对每个 $j$ 有 $\#T_j\ll\log(2D)$。

## 2. 每个坏自守表示只排除一个二次域

在正支，对 $H(i)/\mathbf Q$ 上的群元素 $g$ 用类函数
$$
 A(g)=(1-\eta(g))(1+s(g)-\operatorname{tr}\tau(g)).
$$
它在见证上为六，别处零。其不可约分量中固定的只有 $1,\eta$，变化的为 $s,s\eta,\tau,\tau\eta$，系数均为 $\pm1$。后两个是实二次域的有限阶诱导的二面体尖表示及其扭，实无穷型允许两个偶角色。$s$ 和 $s\eta$ 在已知是否乘 $\eta$ 后唯一决定 $k$。$\tau$ 和 $\tau\eta$ 的射影核固定域均是 $H$，因为 $S_3$ 的标准表示忠实且没有非平凡元素为标量；而 $H$ 有唯一二次子域 $k$。

在负支用上述 $S_4$ 域 $N$ 的 $A(g)=(1-s(g))(1-\operatorname{tr}\sigma(g))$，$\sigma$ 为四点标准三维表示。它在见证上为四，别处零。变化分量为 $s,\sigma,\sigma s$。两个三维表示的射影核固定域均为 $N$，同理因 $S_4$ 无中心且标准表示忠实；$k=N^{A_4}$ 唯一。其自守性可由八面体 $S_4\hookrightarrow\operatorname{PGL}_2(\mathbf C)$ 的 Tate 有限像提升、Langlands–Tunnell 和 Gelbart–Jacquet 伴随提升得到。复共轭在 $k$ 非平凡，所以二维提升奇；其像八面体而非二面体，故伴随提升为尖。两个表示相差一次扭。[Calegari，Langlands 方案中 $S_4$ 的三维表示和原始引文，第 2 页](https://www.math.uchicago.edu/~fcale/papers/S5.pdf#page=2)

对各签名、各角色类型分别去重。若同一尖表示由两组数据得到，强重数一与未分歧 Euler 因子相等相容；在两个有限像域的合成上用 Chebotarev 和特征标判别，得到底层 Artin 表示同构。因此上段从射影核恢复的域确属同一个嵌入 $\overline{\mathbf Q}$ 的 Galois 域。若同一个一次表示分别发生为 $s$、$s\eta$，总体至多排除两个域；按有限多个角色类型分别计数即可。此推论未要求固定 $k$ 的三次域或四次域数量有一致上界。

对 $X\le D\le2X$，各变化表示的有限导子 $\ll X^2$，见 R1325 的 (VL.2)、§5 及 R1939 (6)。无穷型取自固定有限列表。相关 Galois 域次数有界且判别式 $\ll X^C$，故候选域和表示的数目为 $O(X^{C'})$：固定次数的判别式至多 $Y$ 的域数多项式有界（例如在 Minkowski 逐次极小基的有界整数线性组合中选本原元，各共轭 $\ll Y^{O(1)}$，计最小多项式）。有限像给 Ramanujan 界，标准和成对 Rankin–Selberg 的近边界凸性对这些固定次数及有界无穷型的尖表示统一成立；成对导子满足分析导子标准乘积界。这满足 Kowalski–Michel Theorem 2 对互异表示集合的条件，亦见 Pierce–Turnage-Butterbaugh–Wood §5.1 的 Condition 5.1 与 Theorem E。[Kowalski–Michel，*Zeros of families of automorphic L-functions close to 1*](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p08-s.pdf)；[Pierce–Turnage-Butterbaugh–Wood，§5.1](https://arxiv.org/pdf/1709.09637#page=28)

取 $T=(\log(3X))^2$。对每个固定的 $\epsilon>0$，取 $0<\gamma<1/5$ 足够小。对三维和二维表示按次数、无穷型分别使用上述 Kowalski–Michel 定理，始终满足它的 $n>1$ 假设，得
$
       \sum_\rho N(1-\gamma,T,\rho)
         \ll T^{C_1}X^{C_2\gamma/(1-2\gamma)}
         \ll_\epsilon X^\epsilon .                            \tag{4}
$
变化的一次本原角色 $s,s\eta$ 单独使用
[Jutila, *On Linnik's constant*, Math. Scand. 41 (1977), Theorem 1 (1.8), pp. 45–46](https://www.mscand.dk/article/download/11701/9717)：
$
 \sum_{d\le Q}\sum_{\chi\bmod d}^{*}N(1-\gamma,T,\chi)
       \ll (Q^2T)^{3\gamma},\qquad Q\ll X^C.                   \tag{5}
$
这里在原定理的 $(2+\varepsilon)\gamma$ 中固定取 $\varepsilon=1$；缩小同一个 $\gamma$ 亦使 (5) 为 $O_\epsilon(X^\epsilon)$。它不依赖把一次表示套入 $n>1$ 的定理。

(4)、(5) 计的是存在 $\Re\beta\ge1-\gamma,\ |\Im\beta|\le T$ 的非平凡零点的变化表示。每个这样的表示按所属的有限角色类型至多排除一个 $k$。固定的 $\eta=\chi_{-4}$ 不加入零密度筛，后面只用固定模数素数定理。

## 3. 从零密度到共同小素数

取固定非负平滑权 $w$ 支于 $(1/2,1)$ 且积分正。对每个未被排除的 $k$ 和任意实际原标记，上述每个变化因子的权和
$$
     \sum_n \Lambda_\rho(n)w(n/x)
       \ll_w x^{1-\gamma}\log(3X)
             + x\log(3X T) T^{-2}+O_w(\log(3X))
$$
在 $x\ge2$ 成立。这里 $-L'/L$ 定义系数。确实，平滑显式公式的零点项是 $-\sum_\beta x^\beta\widehat w(\beta)$，且每一单位高窗零点数 $O(\log(3X(2+|t|)^C))$。低窗使用统一无零带和 Mellin 快降，高窗使用 $\Re\beta\le1$ 及四次以上快降；有界无穷型的平凡零项和常数均被余项包含。对固定 $1,\eta$ 的素数和直接用固定模四的素数定理，主项分别为 $x\widehat w(1)$ 与 $o(x)$，无须对 $L(s,\eta)$ 假设固定宽度的无零带。非一阶素数幂的贡献 $O(\sqrt{x}\log^2(2x))$；未分歧限制可删去实际分歧素数，贡献 $O(\log(3X))$，因其支撑积 $\ll X^{O(1)}$ 且表示维数有界。

取 $x=(\log(3X))^{B}$ 且 $B>2/\gamma$，所有误差均为 $o(x)$，固定小 $X$ 以常数吸收。两种 $A$ 的平凡特征系数均为一，故每个实际标记均在 $q\le x$ 有一个见证。由 §1 同一迹整除关系得 (2)（重命名 $B_\epsilon$）。

## 4. 对原整 $j$ 与素数对计数

写 $k=\mathbf Q(\sqrt d)$，$d$ 为带号平方自由整数。R15 给 $j=t^3$，$t\in\mathbf Z$；$t^3-1728=d u^2$ 中 $u$ 为整数，因为 $d$ 平方自由且左边整。于是
$$
        (d t,d^2u)\in C_d(\mathbf Z),\qquad
        C_d:\ Y^2=X_1^3-1728d^3.
$$
不同 $t$ 给不同横坐标。$C_d$ 有有理二挠点 $(12d,0)$，平移后方程为 $Y^2=x(x^2+36d x+432d^2)$，对偶二同源式的一次项系数为 $-432d^2$。两个二同源下降的平方类像都支于 $6d$ 及符号，故秩 $r(C_d)\le 2\omega(6|d|)+O(1)$。为准确应用整点定量定理，令
$c=2\cdot3^{[3\mid d]}$，并换为短式
$$
 Z^2=X^3+B_0,\qquad
 B_0=-1728d^3/c^6,\qquad X=dt/c^2,\quad Z=d^2u/c^3.
$$
$B_0$ 是整数。在 $2$ 处 $v_2(B_0)=0$ 或 $3$，在 $3$ 处 $v_3(B_0)=0$ 或 $3$，其他素位也是 $0$ 或 $3$。故这个模型的判别式在 $2$ 处赋值 $4$ 或 $10$、在 $3$ 处 $3$ 或 $9$、其他处 $0$ 或 $6$，全部小于十二。因此它是全局极小整模型，特别满足准极小假设。这里不是仅用“常数项无六次因子”代替判别式的极小性。

所有所得 $X,Z$ 在固定 $S=\{2,3,\infty\}$ 外为整，且这个辅助曲线的 $j$ 恒为零。由
[Silverman, *The Arithmetic of Elliptic Curves*, IX.3.5–3.6(a), pp. 279–280](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=294)，其 $S$ 整点数不超过 $C^{\#S+r(C_d)}$，$C$ 在此为绝对常数。因此
$$
 \#\{j:T_j\ne\varnothing,\ \mathbf Q(\sqrt{j-1728})=k\}
       \le C^{1+2\omega(6|d|)}
       \ll_\epsilon D^\epsilon.                              \tag{6}
$$
不同 $t$ 仍给不同横坐标；在阶数及平方类界中的固定常数已吸入 $C$。该处用的是无条件的整 $j$ 辅助曲线定量结论，没有假设 ABC。

对 §2 的 $O_\epsilon(X^\epsilon)$ 个例外域使用该界，再按 (1) 乘每个 $j$ 的 $O(\log(2X))$ 个候选素数。重取各小指数，得到定理中实际对的界，亦包括在该段中有任一 $p>C_\epsilon(\log X)^{B_\epsilon}$ 的全部 $(j,p)$。

为得 (3)，先按 $Z<p\le2Z$ 分段，则 $D\le(2Z)^A$。只要 $Z$ 超过依赖 $A$ 和零密度指数的常数，(2) 的上界 $C_\nu(\log(2D))^{B_\nu}$ 就小于 $Z$。所以全部实际对都落入上述例外，按判别式的 dyadic 段求和得 $O_{A,\nu}(Z^{A\nu}\log(2Z))$。再对素数段求和并取 $A\nu<\epsilon/2$。有界 $Z$ 时 $D$ 也有界，使用前面的逐域整点估计吸收。

本结果允许判别式无限增长，且允许每个稀疏例外域出现实际孤点。即使只看 $p\equiv1\bmod12$ 的整 $j$，仍未证明异常素数投影有限。
