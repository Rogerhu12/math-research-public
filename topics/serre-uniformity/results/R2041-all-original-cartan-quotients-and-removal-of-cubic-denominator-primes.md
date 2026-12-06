# R2041：任意原商域的三挠非零迹与立方倍分母素数的消去

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。原三射影为全 $S_4$（包含全部非有理立方 $J$）时，对任何实际非裂 Cartan 商域 $K$、同一 $E$ 该商域下的最高整深度积 $\Pi_K$，有有效绝对界
$$\Pi_K^2\ll AB\log^5(3AB).$$
$A=\prod_{q\ge5,3\nmid v_qJ}q$，$B=\prod_{q\ge5,v_q(J-1728)>0\ {\rm odd}}q$。分母任意，不再计入赋值为三倍的分母素数。证明比较两个真实四维 Artin 表示，保所有坏 Euler 因子，再用原迹同余剔除潜乘素数贡献。若原输入只有 $D_8$ 且原商与三 Cartan 商相同，本条消费为空；其旧门仍保留。


设 $E/\mathbf Q$ 无 CM，$\epsilon$ 是某个异常素数 $p>37$ 的真实非裂 Cartan 正规化子二次商号，$K$ 是其虚二次域。假设原三挠四线的射影像是全 $S_4$。这包括全部 $J=j(E)$ 不是有理立方的输入（Lemos 与三除多项式分拆预解式，见[原三挠四线稿](../notes/2026-12-07-the-original-projective-three-torsion-and-the-eisenstein-quotient-support-bound.md) §1）。设
$$ A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q,\qquad H=AB. $$
$\Pi$ 是同一 $E$ 所有真实商域等于 $K$ 的异常 $\ell>37$ 的最高整正规化深度 $\ell^{b_\ell}$ 之积。对全部有理 $J$，不设分母平方、立方或二十七次幂条件，有有效绝对常数使
$$                             \Pi^2\ll H\log^5(3H).             \tag{1} $$
若上述异常素数中至少有一个 $\ell\equiv1\bmod4$，则 $B$ 恰为 $|\operatorname{disc}K|$ 大于三的素因子之积。若 $\Pi$ 大于某有效绝对常数乘 $\log^5(3H)$，可在 $q\ll H\log^5(3H)$ 找到一个原势好素数和一次真实 Frobenius，使其同一 $\mathbf F_q$ 好模型上非零整数迹被 $\Pi$ 整除。

## 1. 四维整 Artin 比较与全分歧支撑

令 $\sigma$ 为四点置换去常数的标准三维，$s$ 为模三行列式号，$\rho=\sigma s$ 为旋转三维。把这些表示拉回到 $K\mathbf Q(\mathbf P E[3])$ 的真实 Galois 群；无需假设两域独立。用两个诚实四维表示
$$              U_+=1\oplus\rho,\qquad U_-=\epsilon\oplus\epsilon\rho. $$
$\epsilon$ 非平凡，$\epsilon\rho$ 是不可约三维。$\rho$ 由正方形稳定群的一维角诱导；在合成域中取该子群的逆像，再扭 $\epsilon$ 仍由一维角诱导。该角不平凡，否则诱导会含常数，与不可约矛盾。因此 $L(z,U_-)$ 整。于恒等、换位、双换位、三循环、四循环上，
$$                     1+\operatorname{tr}\rho=4,0,0,1,2.       \tag{2} $$
模三可逆矩阵迹零当且仅当射影阶二。若迹零，其平方标量；若射影阶二，则非标量而其平方标量，由 Cayley–Hamilton 迹零。非零标量在特征三迹非零。

在 $q\ge5$，原三射影惯性若不平凡，或为三循环（$q\mid A$），或为双换位（$q\mid B$）。这包括 $q=p$ 和潜乘分母，具体 Kodaira 型及 Tate 模型见前引四线稿 §1。若 $\epsilon$ 在 $q$ 分歧，则 $q\ne p$（原 $p$ 在其商域未歧）。潜乘时 Tate 幂零惯性为 $p$ 群，原正规化子阶与 $p$ 互素，剩余二扭标量在 Cartan 内，故不能如此分歧。潜好有限惯性在 $E[p]$ 忠实；若越出 Cartan，则惯性行列式一的外元平方是 $-I$。因此其循环阶必四，三射影惯性为双换位 $d$。该同一个四阶惯性在原模三及 $\epsilon$ 上的阶二商相同，因为平方 $-I$ 同时在两者的核内，二商均非平凡。故在合成域实际惯性是 $\langle(d,-1)\rangle$，而非额外独立多一个二因子。$\epsilon$ 未歧时，合成惯性为原三射影惯性配平凡号。

$U_+$ 在三循环和双换位的不变维数均为二。$\epsilon$ 未歧时 $U_-$ 同维；$\epsilon$ 歧时 $d$ 在 $U_+$ 上正负各二，扭 $\epsilon$ 交换两空间，还是维二。因此
$$                         Q(U_\pm)\ll H^2.                      \tag{3} $$
二、三处由次数至多四十八的合成域与不同指数 $e-1+e v_q(e)$ 付绝对有效常数。反过来，若有同 $K$ 异常 $\ell\equiv1\bmod4$，每个 $q\mid B$ 使 $v_qJ=0,\ v_q\Delta_{\min}=3$ 或 $9,\ e_q=4$。$q$ 不可能是 $\ell$（该素上的 $j=1728$ 普通，与原超奇异矛盾）。在 $q\ne\ell$，阶 $\ell+1$ 的范数一 Cartan 无四阶，故惯性在 $\epsilon$ 上分歧。连同以上逆向即得 $B$ 的断言。

## 2. 每个当地 Euler 差给一次真 Frobenius

$U_+-U_-$ 的迹为 $(1-\epsilon)(1+\operatorname{tr}\rho)$，由 (2) 非负。若 $q\ge5$ 的两个 Euler 多项式不同，取合成域中一次算术 Frobenius 陪集 $gI$。有某 $k\ge1$ 使 $g^k$ 在两个惯性不变部的迹不同；对 $I$ 平均上述虚迹可知，$g^kI$ 中有 $\epsilon=-1$ 且三射影阶非二的元素。

当 $\epsilon$ 未歧，$g$ 必负且 $k$ 奇。$g$ 自身三射影阶非二时即取之；否则 $g$ 作为 $S_4\times\{\pm1\}$ 之子群的元素有 $g^k=g$，故原陪集即有候选。当 $\epsilon$ 歧，$I=\langle(d,-1)\rangle$；令 $x$ 为 $gI$ 中唯一的负号代表。如果 $x$ 的三射影阶二，则 $x^2=1$。奇 $k$ 时 $x^kI$ 的负号代表是 $x$，偶 $k$ 时是 $(d,-1)$，两者三射影皆二，与正平均矛盾。因此总可在原一次算术 Frobenius 上选真实 $g_q$，有 $\epsilon(g_q)=-1$ 且 $\operatorname{tr}\bar\rho_{E,3}(g_q)\ne0$。

若 $E$ 在 $q$ 潜好，把惯性在一个素外 Tate 模上的核 $I_0$ 除去，$g_q$ 闭生成剩余 Galois 群 $\widehat{\mathbf Z}$ 的截面，逆像给有限全歧域。Néron–Ogg–Shafarevich 给同一 $E$ 好化，同一 $g_q$ 在 $\mathbf F_q$ 的真纤维读到整数迹 $a_q\ne0$。若 $q$ 自身原异常，$q>3$ 的超奇异素域迹为零，矛盾。故 $q$ 对所有 $\ell\mid\Pi$ 为素外，两边在模 $\ell^{b_\ell}$ 的外 Cartan 迹零给 $\Pi\mid a_q$，Hasse 给 $\Pi^2\le4q$。若 $q$ 潜乘也不可能是原异常素数，此时同一次 Tate 半单化的迹是 $\pm(q+1)$，故
$$                                q\equiv-1\bmod\Pi.              \tag{4} $$
在 $q\equiv1\bmod3$ 时潜乘确实可以给模三迹非零；不能直接在此支套 Hasse。

## 3. 整系数级数剔除潜乘污染

$U_+$ 的正极点残数为 $L(1,\rho)$，由原 $S_4$ 域而不是合成域计算。前引四线稿 §2 的 [Stark 式 (16)](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=148) 完整适用：该域判别式 $\ll H^{16}$；其中 $\rho$ 的真重数是三，避窄窗例外零；奇分歧时 $\rho^I$ 一维，未歧诸正次幂的迹皆 $\ge-1$。故 $L(1,\rho)\gg1/\log(3H)$ 有效。删固定 $2,3$，取非零光滑 $0\le w\le1$ 紧支于 $(1/2,1)$。用 (3) 与四次完整函数方程，移线至 $\Re z=-1/(100\log(3H))$，误差 $O(H\log^4(3H))$。取 $X=C_1 H\log^5(3H)$ 且 $C_1$ 为充分大的有效绝对常数，两个删部 Dirichlet 级数的系数满足
$$ \sum_n(a_+(n)-a_-(n))w(n/X)\gg X/\log(3H).                   \tag{5} $$
$\log(2X)\ll\log(3H)$。

假定 $q\le X$ 中没有势好且其 Euler 因子不同的素数。若 $n\le X$ 之系数不同，必有某 $q\mid n$ 的局部因子不同，故由 (4)，$q\equiv-1\bmod\Pi$。四维有限像的 Euler 根绝对值至多一，$|a_\pm(n)|\le d_4(n)$。又 $d_4(qm)\le4d_4(m)$，$\sum_{m\le Y}d_4(m)\ll Y\log^3(2Y)$，故 (5) 左边绝对值
$$ \ll X\log^3(2X)\sum_{\substack{q\le X\\q\equiv-1\ (\Pi)}}\frac1q
    \ll X\log^4(2X)/\Pi. $$
最后一步以上和**全部整数** $k\Pi-1$ 的倒数；$\Pi>37$，不依赖素数分布或原分母素因子数。若 $\Pi>C_2\log^5(3H)$，与 (5) 矛盾，故有势好见证 $q\le X$，得 (1)。若 $\Pi\le C_2\log^5(3H)$，由 $\log^5(3H)\ll H$ 亦得 (1)。

这排除全部全 $S_4$ 原点在 $H\le p^{2-\eta}$ 的分支，但不能为任意大的 $H$ 给绝对异常素数界。若真三射影为 $D_8$ 且其 Cartan 商恰与所检原商一致，则所有外元在三项目已阶二，(2) 的正消费也确实为空。

## 新旧范围的逐项校准

完整稿提交 `17d76a0ec434f6dc5ca0ca97066c76937385c8a7`。令 $T_c=\prod_{q\ge5,v_qJ<0,3\mid v_qJ}q$。旧 R1837 的总支撑严格为 $R_{\rm old}=ABT_c$，其 §6 式 (11) 对不同原商域的总积给 $P^2\ll_\epsilon R_{\rm old}^{1+\epsilon}$。本条目前只对同商域 $\Pi_K$，但去掉全部 $T_c$，给有效绝对固定对数界；不能把两个量词混写。

旧 R1939 的检测适用于一个 $p_0\equiv1\bmod12$、整数立方 $J<1728$、同一个指定商域，另一个四/八层的 $S_4$；它不提供本条非立方、任意商域及任意分母的论证。旧 R2008 的 $p^2\ll(6D_2UV)^C$ 中，$U$ 计正的非三倍赋值，$V$ 计负的非二十七倍赋值，$D_2$ 还计奇分母平方类；本条删去其中赋值是三倍但不是二十七倍的分母素数，以及赋值为奇的二十七倍分母素数。R2008 对 $D_8$、包括三商相同的覆盖仍独立保留。

三挠表示、有效留数、同一次潜好 Frobenius 的构造与文献出处见 [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md)。本条没有给 $AB$ 独立于原点的一致上界，故全题尚未完成。
