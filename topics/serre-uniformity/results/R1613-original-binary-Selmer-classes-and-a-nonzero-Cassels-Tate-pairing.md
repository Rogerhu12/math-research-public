# R1613　同一原三次域的二下降类与两负位上的非零 Cassels–Tate 配对

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1606 的同指标原四域全负分支，沿用 $p,d,K,A,F,F'=F^{(-d)},Z,N,S,b_\ell,e_2,U$。$S$ 为 $F$ 的真实分裂乘法支，$F'$ 的分裂支为 $S^c$。所有的 $p$ 检测均可为零。本文给出同一固定有理 $A[2]=F[2]=V$ 两个具体全球上同调类，并证明，在 §4 指定的两负位分支，它们在 $F/K$ 的 Cassels–Tate 配对为 $1/2$，在 $\mathrm{Sel}_4(F/K)$ 中均无倍二原像。这里不需要预设 $\Sha(F/K)$ 有限。

## 1. 固定点类与原 $S_4$ 类是两个独立的放宽 Selmer 类

第一个类 $\alpha=\delta_{2,A}(U)$；给定的模二标记在所有识别中保留。第二个类在 R1606 §1 的范数平方模型里给出。取 R1366 的原三点 $\pi Q_i=P$，$\pi=\sqrt{-3}$，$a_i=X(Q_i)$，$\delta_i=\Psi_p(a_i)/\Psi_p(2)$。对固定二根 $e_i$，$C_i=\mathbf Q(e_i)=\mathbf Q(a_i)$，令
$$
                   \gamma_i=\delta_j\delta_k,\qquad\{i,j,k\}=\{0,1,2\}.
$$
三者按原 $S_3$ 置换，范数是 $(\prod\delta_i)^2$。取任一 $i$ 给同一 $\gamma\in H^1(\mathbf Q,V)$。R1578 (S2) 已在 $C_i$ 本身证明该类也是 $f'_F(e'_i)/f'_A(e_i)$，其中两 $f$ 是相应完成平方并首一的三次式。R1578 §1 的 $S_4$ 域即添这些坐标的平方根及全二挠域所得。各处取同一 $\gamma$。

在二处实际有 $\gamma_i\in C_{i,v}^{\times2}$。为证之，在 $E_0:Y^2=X^3+1$ 上按 R1598 §2 取 $T=(0,\pm1)$，使 $P-T$ 在 $X=2^{2/3}x',Y=2y'+1$ 的好模型上的形式深度为 $v_2(A)-2/3\ge7/3$（此处 $A=X(P)$，估值取 $v_2(2)=1$）。在有限好扩域上，$\pi$ 是度三、微分为单位的同源。$\pi^{-1}T$ 中恰一 $W_i$ 与 $Q_i$ 同约化，且 $Q_i-W_i$ 深度同为至少 $7/3$。确因三条核线上的三个核点特化互异，平移后 $\pi$ 在形式群上整可逆。又 $\pi T=O,\ \pi^2=-3$，故 $W_i$ 为阶三且不在 $\ker\pi$；三除多项式给 $X(W_i)^3=-4$。所有 $\Psi_p(W_i)$ 都等于一个有理数，因 $p\ne3$ 且 $\Psi_p(X)\in\mathbf Z[X^3]$（R1598 §1）。在好坐标上 $\Psi_p(2^{2/3}x')$ 除去共同尺度有整系数：其根是非零 $p$ 挠横坐标，在好模型均为整，而首项去尺度后是单位 $p$。它在 $\bar W_i$ 的值为单位，因阶三且 $p>3$。两点在好模型同至深度 $7/3$，故 $\Psi_p(Q_i)/\Psi_p(W_i)\in 1+\{v_2\ge7/3\}$。每个 $\gamma_i$ 除以共同**有理平方** $(\Psi_p(W_0)/\Psi_p(2))^2$ 后属于同样的深单位。该比本身在 $C_{i,v}$，在此域内以 $1$ 作近似、用 $v_2(\text{误差})>2v_2(2)$ 开平方；不需要从二次扩域下传平方。

在 $d$，R1574 §2 给 $A,F$ 或其未分歧二次扭之间提升 $\varphi$ 的整 $T_2$ 同构；二次扭在 $\{\pm1\}$ 商上平凡。因此对给定的有理于 $C_{i,v}$ 的 $T_i$，四个解 $2Q=T_i$ 的两对 $\{\pm Q\}$ 对应，而且 Galois 作用相同。二点平移的射影不动点给这两对的横坐标 $e_i\pm\sqrt{f'_A(e_i)}$，$F$ 同理，故在 $C_{i,v}$ 上两平方根角色相等，(S2) 说明 $\gamma_i$ 已在该域为平方。其余 $q\nmid2dZ$ 皆是奇好位，R1366 §2 给所有 $\gamma_i$ 赋值偶，所得上同调类未分歧。在无穷位 $H^1(\mathbf R,V)=0$。以上证实 $\gamma$ 属于 R1606 的原放宽群 $\mathrm{Sel}_{\mathcal R}$，限制到 $K$ 给实际 $\mathrm{Sel}_2(F/K)$ 类。

令 $M_\ell=v_\ell(Z)\bmod2$。R1578 (S1) 的固定指数二有限性已保证 $M=(M_\ell)_N\ne0$。当 $M_\ell=1$，R1366 给三次域中唯一的度二素理想在 $\gamma_i$ 上有奇赋值。$\alpha$ 在该位未分歧，故两类独立。限制到 $K$ 仍独立，因 R1606 的限制单射。

## 2. 同一负位上的两个有理 Tate 条件

将 $H^1(\mathbf Q_\ell,V)$ 写成两比特 $(x,y)$。$x$ 是在度二素的赋值奇偶，等价于驯惯性 cocycle 在唯一不动二线上取的值；$y$ 是度一素对应连通标记的剩余单位非平方位。该度一值赋值恒偶，由三次域 $1+2$ 的范数平方条件。等价地，取算术 Frobenius，$y$ 是 cocycle 在 $V/C_\ell$ 的值，因为 Weil 配对于连通点 $T_c$ 的核为 $C_\ell$；惯性值本在 $C_\ell$。度二标记与连通点的 Weil 配对非平凡，给 $x$ 的识别。未分歧线由 $(0,1)$ 生成，局部 Euler 维数二，所以二坐标准确。R1574 (T2) 及 R1578 §2 的坏位有向检测给
$$
             \alpha_\ell=(0,b_\ell),\qquad
             \gamma_\ell=(M_\ell,h_\ell),\qquad
             h_\ell=(\ell+1)/2\bmod2.                                \tag{G1}
$$

分裂 Tate 由 $k^\times/q^{\mathbf Z}$ 给出，$k=\mathbf Q_\ell$。$v_\ell(q)=6p\,v_\ell Z$，且 $q$ 非 $k$ 平方但在未分歧二次扩张 $k'$ 变为平方，因为有理二挠恰一条线而 $V$ 在 $k'$ 全有理。取 $k$ 的素元作为点，取半点用平方根；惯性值为连通点且其余值亦在该线。由 $\dim F(k)/2=1$ 得分裂条件为 $\langle(1,0)\rangle$。

非分裂 Tate 是同一 $q$ 的未分歧二次扭。选 $u\in k'^\times$ 使 $N_{k'/k}u=q$，可行因 $v(q)$ 偶、未分歧单位范数满。$u$ 的像在反转下降中给有理点。其半点由 $\sqrt u$ 表示，惯性值由 $v(u)=v(q)/2=3p\,v_\ell Z$ 读出。非分裂算术 Frobenius 的 Kummer 差在乘法坐标是 $(\mathrm{Fr}(\sqrt u)\sqrt u)^{-1}$，平方为 $q^{-1}$，所以在 $V/C_\ell$ 非零。该类已生成一维有理 Kummer，即 $\langle(M_\ell,1)\rangle$。这适用于 $M_\ell=0$ 的情形。

对所有 $q\notin N$，$\alpha$、$\gamma$ 在 $F$ 和 $F'$ 都满足有理局部条件。$\gamma$ 由 §1 已足够。对于 $\alpha$，在 $d$ 可加强 R1606 §2 的 $k'$ 论证：在包含 $k(\sqrt[4]{-d})$ 的有限 Galois 好扩域上，两好特殊纤维的同构保持指定的六标记，因满水平六细模性而唯一。好模型的半线性下降由 Néron 唯一性给出；对任一 $g\in G_{\mathbf Q_d}$，共轭后的剩余同构又诱导原有理的指定六标记，故就是原同构。有限 étale 专化等变，得到提升原 $\varphi$ 的 $G_{\mathbf Q_d}$-等变 $T_2$ 同构，因而 $A,F$ 有理 Kummer 相同。这里使用 R1606 中同一原参数 $Q$ 与 $(A,\mathrm{id})$ 确实碰合。对 $F'$，扭上这同构，并用 $A\to A^{(-d)}$ 的有理奇次同源：在 $K$ 为真 CM 元 $\sqrt{-d}=2\omega-1$，故诱导自然标记下的二挠恒等。二处亦用 R1574 原有限平坦同构及相同扭/奇次同源；其余位照原好约化或实位条件。因此原两类在有理底上的任意组合 $a\alpha+c\gamma$ 属于 $\mathrm{Sel}_2(F/\mathbf Q)$ 当且仅当以下每一行成立：
$$
 \begin{array}{ll}
 b_\ell a+h_\ell c=0,&\ell\in S,\\
 b_\ell a+(h_\ell+1)c=0,&\ell\in S^c,\ M_\ell=1 .
 \end{array}                                                        \tag{G2}
$$
$\ell\in S^c,M_\ell=0$ 无额外方程。$F'$ 将 $S,S^c$ 交换。两曲线完整有理 Selmer 都含于 R1606 的同一放宽群：在 $N$ 外两者的全部 Kummer 如上，尤其不只这两个特定类相容。故 $n+e_2=2$ 时 (G2) 直接给完整群。

## 3. 一、两素支撑的有理下降

负 $\ell$ 有 $(\ell/3)=-1$（R1529），故 $Z_*=\prod(-\ell)^{v_\ell Z}$。R1598 有 $Z_*\equiv1\bmod4$，从而
$$
                         \sum M_\ell h_\ell=0\pmod2 .
$$
同时 R1574 (T1) 给 $\sum M_\ell b_\ell=0$。

若 $n=1$，则 $M=1,b=h=0$，由 (G2) 原两条曲线中分裂的一条的有理二 Selmer 是 $\langle\alpha,\gamma\rangle$，另一条为 $\langle\alpha\rangle$。若原 $(\ell+1)/p$ 检测非零，R1572 (B) 给分裂者秩零，所以 $\alpha,\gamma$ 在它的**有理** $\Sha[2]$ 中给一组基。

若 $n=2$ 且 $F$ 在其中恰一处分裂，以下表直接按 (G2) 与 R1606 计算。$F'$ 在另一处分裂。

| 原二标记与赋值 | 两条有理二 Selmer 维数 |
|---|---|
| $b=(0,0)$ | 各为二 |
| $b\ne0$，两 $M$ 均一 | 各为零 |
| $b\ne0$，仅一个 $M=1$ | 在该奇指数位分裂的曲线为二，另一条为零 |

第一行的放宽群维数三，每一条曲线含 $\alpha$。因其有理二挠和 $p$ 挠皆零，Selmer 的维数模二等于相应无穷 Selmer 余秩模二（$\Sha$ 除最大可除群后的主部分有偶数个循环因子，来自椭圆曲线的交替 Cassels–Tate 配对）。Dokchitser–Dokchitser 的有理 $p$-parity 定理对所有素数成立，而 R1572 (B) 给两条有理 $p$ Selmer 维数均偶。故有理二 Selmer 的维数是 $[1,3]$ 中的偶数，即二。第二行 $b=(1,1)$ 且 $h_1=h_2$；两行 $(1,h_1),(1,h_1+1)$ 无关。第三行以奇指数位为第一位，则 $b_1=h_1=0,b_2=1$。第一位非分裂才有方程 $c=0$，第二位分裂才有方程 $a+h_2c=0$；两者都出现则独立，两者都不出现则无约束。以上所有分支直接读实际 $\ell$；没有选辅助素数。[T. Dokchitser and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. of Math. 172 (2010), Theorems 1.4 and 4.19](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

## 4. 真正的四下降障碍

现取表的第二行。因为两条曲线的有理二 Selmer 均为零，二者有理秩为零，且
$$
       \Sha(F/\mathbf Q)[2^\infty]=\Sha(F'/\mathbf Q)[2^\infty]=0 .
$$
任意非零二主挠类都能乘二的某次得到非零二挠，故该结论无须假设 $\Sha$ 有限。两条有理秩之和等于 $\operatorname{rank}F(K)$，所以此秩也为零。对任意 $z\in\Sha(F/K)[2^\infty]$ 先作普通核限制，再用真 $K$-同构 $F_K\simeq F'_K$ 作扭曲核限制。所得两类局部处处平凡，分别落上述两个零群。限制回 $K$，分别得 $(1+\sigma)z=0$ 和 $(1-\sigma)z=0$，从而 $2z=0$。原二挠模在 $K$ 无不动向量；结合 R1606 (1606.3)、两类独立，得到
$$
 \Sha(F/K)[2^\infty]=\Sha(F/K)[2]
             =\langle\mathrm{res}\,\alpha,\mathrm{res}\,\gamma\rangle
             \simeq(\mathbf Z/2)^2 .
$$
此有限二群没有非零可除部分，且与其它素数主部分正交。椭圆曲线的 Cassels–Tate 配对交替，其核恰为最大可除子群，故在该二维空间上非退化。对指定的原两生成元，唯一可能是
$$
             \big\langle \mathrm{res}\,\alpha,\mathrm{res}\,\gamma
                  \big\rangle_{\mathrm{CT},F/K}
                 =\tfrac12\pmod{\mathbf Z}.                           \tag{G3}
$$
因 $F(K)/2=0$，Kummer 序列及乘二相容性还给 $\mathrm{Sel}_4(F/K)\to\mathrm{Sel}_2(F/K)$ 的像为零：任何像的 $\Sha$ 像都在 $2\Sha(F/K)[4]=0$ 中。因此两类均无真四 Selmer 提升。这里 (T1) 只给有理局部标记的加权偶和；(G3) 的非零值由变量曲线两条实际有理下降及核限制另行证明。$p$ 检测及三检验不参与 §4；尚无来自原完幂的相反四 Selmer 提升，此必要条件本身没有排除该支。[B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Ann. of Math. 150 (1999), pp.1109–1111, §1](https://math.mit.edu/~poonen/papers/sha.pdf)

## 5. 核查范围及继续的原门

root 回读 [R1578](R1578-original-marked-quadratic-character-and-odd-valuation-radical-bound.md) (S1)–(S4) 的固定三次域、真正平方因子和坏位标签，以及 [R1598](R1598-original-signed-denominator-at-two-and-the-ramified-CM-prime.md) §2 的同一深三挠盘。二处使用 $\pi$ 在形式群的整可逆性，所得深单位本身在 $C_{i,v}$，因此 Hensel 开平方也在该原域进行；没有把扩域后的平方冒认成原域平方。$d$ 处的原标记完整提升已随 [R1606](R1606-original-inert-denominator-and-the-complete-binary-Selmer-module.md) §2 推送。

另独核两种 Tate 下降的半点、$v(q)/2$ 的奇偶及三个表格分支。亲读 Dokchitser–Dokchitser Theorem 1.4，所用为所有有理椭圆曲线、所有素数的无穷 Selmer 余秩奇偶；没有将未知的变量 $\Sha$ 有限性偷换为秩奇偶。亲读 Poonen–Stoll §1 的椭圆曲线交替型与最大可除核。§4 先由两个真正有理零 Selmer 群和普通/扭曲核限制证明整个二主群被二杀死，再由 R1606 算出它恰为四元群，最后才用非退化性锁定 (G3)。四 Selmer 的零像是在同一个 $F/K$、同一个 Kummer 图中读取。原完幂尚未提供相反的四 Selmer 提升，故这些是原分支的必要条件，O0–O6 主目标未完成。全文纸证，无数学程序。
