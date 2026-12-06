# 原模二循环整支的两个非自对偶中央零点

设 $E/\mathbf Q$ 非 CM，$p>37$ 是它的原异常素数，实际二挠域 $H_2=\mathbf Q(E[2])$ 循环三次。设 $\beta,\bar\beta$ 是 $H_2/\mathbf Q$ 的两个非平凡特征，$K$ 为原 Cartan 商域，$n=\ell^j\ge3$ 为 $p+1$ 的任一素数幂因子，$\chi$ 为原旋转商的任一指定本原 $n$ 次角色。记 $D_\chi=\operatorname{Ind}_K^\mathbf Q\chi$。对所有充分大的 $p$，至少 $c\sqrt p/\log^2p$ 个不同正规化复特征系统 $g\in S_2(\Gamma_0(p))$ 同时满足
$$
 L(g\otimes D_\chi\beta,1)=L(g\otimes D_\chi\bar\beta,1)=0.
$$
两种表示互为对偶、各自非自对偶。每个所列系统在原复合域的真实 Mordell–Weil 群中，两种指定表示均出现。若 $\ell$ 奇，可同时指定 $U_p(g)=+1$，即 $W_p(g)=-1$。常数绝对，不加 $J=j(E)$ 的整性、立方性、约化类型或 $\operatorname{cond}\beta$ 的上界。不同复嵌入按不同系统计。

## 原分支与真实秩

[R1325 §4](../results/R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 给 $K=\mathbf Q(i)$、$p\equiv11\bmod12$。原二挠判别式平方，故 $J-1728\in\mathbf Q^{\times2}$。$J$ 在 $p$ 整且潜超奇；若 $\bar J=0$，该平方模 $p$ 等于 $-3\cdot24^2$，违反 $(-3/p)=-1$。$\bar J\ne0,1728$ 时稳定化惯性至多二阶。若 $\bar J=1728$，其阶整除四；四阶惯性 $a$ 在 $T_2E$ 上满足 $a^2=-1$，不可能 $a=I+2A$，故其二挠像是换位，亦被 $C_3$ 排除。这里 $p>3$，潜好惯性在不同特征的 $T_2E$ 上忠实。因而总有好超奇异二次扭。射影惯性是完整 $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$，二挠在 $p$ 未歧。好模型的 Frobenius 平方为 $[-p]$，在 $E[2]$ 上平方为一；$C_3$ 中只可能恒等。三条原二线 $L_i$ 和 $S_i=\overline{j(E/L_i)}$ 全定义于 $\mathbf F_p$。

设 $\ell^a\parallel p+1$，$H_\ell$ 为原最大该初旋转二面体域。$H_\ell/K$ 在 $p$ 全歧，$F=KH_2$ 在 $p$ 未歧且 $K\cap H_2=\mathbf Q$。故 $\operatorname{Gal}(H_\ell H_2/\mathbf Q)=D_{2\ell^a}\times C_3$，在 $F$ 上的群为 $C=C_{\ell^a}$。在 $X_0(p)_F$ 上取原循环代数 $(\lambda_\ell,(j-J_i)/(j-J_j))$，$J_i=j(E/L_i)$。其水平零极点域同时保 Cartan 定向与一条原 $p$ 线，旋转限制为标量。由 R1999 的尖点归一得 $H^1(C,J_0(p)(H_\ell H_2))$ 中的类；在同一 $w\mid p$ 的连通分支，节点评价正是 $[S_i]-[S_j]$ 配满阶 $\ell^a$ 单位角色。未歧基扩张 $F_w/K_p$ 保持单位范数满。

精确秩论证沿用[小旋转稿 §§1–3](2026-12-06-the-small-rotation-primes-in-the-original-standard-central-zero-packet.md)与 R1999 的原格。该段只用三个源上三循环 $r$。若 $\ell\ne3$，对循环范数零代表取 $1-(1+r+r^2)/3$；若 $\ell=3$，取 $1-r$。后者先于全局用 $r\gamma_{ij}=\gamma_{jk}$ 再在同一位局部化，节点成为 $[S_i]-2[S_j]+[S_k]$。特征零这两操作均只留 $\beta\oplus\bar\beta$。因 $\bar J\ne0$，三邻不全重合。充分大 $p$ 可选带单位系数的非堆栈邻 $A$；若不相同的邻全堆栈，则度四同源迫 $p\mid\Phi_4(0,1728)\ne0$。二行时选含 $A$ 的差，三行时每个实际不同邻出现一或两次，系数均为三进单位。奇 $\ell$ 再作用 $1+U_p$；在特殊环面字符格 $U_p$ 是 Frobenius，对全部 $S_i$ 固定，局部满阶仍保，特征零上只余 $U_p=+1$。

取 $q_0=5$ 若 $\ell=3$，其余取 $3$。以前稿固定 $U=P_{6,q_0}(T_{q_0})-(1+q_0^6)$ 消 $H^1(C,\mathrm{tors})$，所需商群的指数整除六。R1999 同一原格格点排除适用：竞争源至多两个，皆从 $A$ 经同一原曲线以度四相连；$U$ 的最高循环系数为一。得 $k\gg\sqrt p/\log^2 p$ 个原 Hecke 平移的单位三角评价表。对每层取 $Q_j(X)=\prod_{1\le i\le a,i\ne j}\Phi_{\ell^i}(X)$，$Q_j(1)=\ell^{a-1}$，在同一本原层的自由 Hecke 循环格给至少 $k$ 个不同复系统。固定一个这样的 $g$，其 Hecke 本征值全实。有理点空间的复化在系数复共轭下交换 $\chi,\chi^{-1}$ 和 $\beta,\bar\beta$；二面体反射又在固定 $\beta$ 下交换 $\chi,\chi^{-1}$。所以同一系统的两类 $D_\chi\beta^{\pm1}$ 均出现。二面体诱导只要求 $n>2$，容许 $n=3,4$。

## 从原点到真正的 Rankin 中央值

令 $\rho=D_\chi\beta$ 或 $D_\chi\bar\beta$，$H$ 为其有限分裂域。$\rho$ 是虛二次域的非共轭不变有限阶 Hecke 特征之诱导，给奇不可约权一尖点形式 $h$。两者在独立的 $C_3$ 中心上互为逆的非平凡标量特征，故分别非自对偶。直接用 [Kings–Loeffler–Zerbes §11.1、Th. 11.7.3、末页 2023 勘误](https://arxiv.org/pdf/1503.02888#page=53)。椭圆曲线特例 11.7.4 陈述了互素层这一充分条件；本处层可相交，在一般定理中直接付三项大像。

$g$ 素水平、平凡中心特征，因而无 CM 和非平凡内扭：中心特征迫任何内扭为二次；在 $q\ne p$ 分歧的扭将未歧主系列变为有导子，在 $p$ 歧的扭会把 Steinberg 导子从一升到至少二。无处有限分歧的二次特征平凡。记 $L_g$ 为全实系数域。取任意大的好素数 $s$ 完全裂于 $L_g$ 的正规闭包、在 $H$ 上 Frobenius 为复共轭的共轭类，并有 $a_s(g)\ne0$。前两项相容是因为该正规闭包全实。对固定另一适当大的系数素数，开像给每个上述开陪集含迹非零元素（迹不可能在 $\mathrm{SL}_2$ 的开子陪集恒零）；细化有限商再用 Chebotarev 得无限多个 $s$。取 $s\nmid pN_h|\operatorname{im}\rho|$ 且足够大。Deligne 界给至少一个 $\mathfrak s\mid s$ 使 $a_s(g)$ 为单位，否则 $a_s(g)/s$ 是所有共轭绝对值小于一的非零代数整数。权二普通剩余惯性对角特征相异；$h$ 的两普通根由 $\rho(c)$ 的 $+1,-1$ 得到相异。

由 [Loeffler, Th. 2.2.2、Cor. 2.2.3](https://arxiv.org/pdf/1411.1789#page=6)，在此大分裂素数处，$g$ 在 $G_{\mathbf Q(\mu_{s^\infty})}$ 的像为 $\mathrm{SL}_2(\mathbf Z_s)$。$H$ 在 $s$ 未歧、与该全歧的 cyclotomic 塔交于 $\mathbf Q$，此核亦满射到 $\operatorname{im}\rho$。二者为直积，因为对大 $s$，$\mathrm{SL}_2(\mathbf Z_s)$ 无阶不超过 $|\operatorname{im}\rho|$ 的非平凡商（主同余核 pro-$s$，剩余群完美且射影单）。两系模 $\mathfrak s$ 皆非 Eisenstein。KLZ 11.1.2(i) 由直积的绝对不可约外张量给出；(ii) 取 $(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right),\rho(c))$，余核自由秩一；(iii) 取 $(-I,1)$。扩充系数、取对偶、在此核扭 cyclotomic 均保三项。两剩余表示不可约，故 2023 勘误对 Eisenstein 分支的同余模区别不发生。

权 $(2,1)$ 临界算术参数为一。$q\ne p$ 时 $g$ 未歧：如 $h$ 分歧，其有限惯性不变维数为零或一，KLZ 的 imprimitive Dirichlet convolution 局部因子正是张量 Euler 因子；如两系均未歧则定义所补的一维因子给完整局部因子。$p$ 处 $\chi$ 的两非平凡共轭惯性特征均非平凡，$\beta$ 未歧，故 $a_p(h)=0$ 且 $g\otimes h$ 的真 Euler 因子也是一。若 $L(g\otimes\rho,1)\ne0$，11.7.3 与其后 11.7.4 证明中的 Nekovář 对偶给相应 $\mathfrak s$ 分量的 $\rho$ 型有理秩零：Kummer 把带该嵌入的等变点嵌入 Bloch–Kato Selmer，往 $H$ 限制、张量 $\rho^\vee$ 并取不变，在有理系数下无有限群误差。经 $\overline{\mathbf Q}$ 的系数嵌入输运，前节同一系统的原非零点与之矛盾。两种 $\rho$ 分别适用。

## 反向消费的范围

三初特例有 $D_\chi\beta\equiv1\oplus\varepsilon_{\mathbf Q(i)}$ 的半单剩余。在 $\bar J=1728$ 上，原二邻是一条水平线和两条同 $j$ 的向下线；设 $e$ 为判别式 $-4$ 的 Gross 节点，$e'$ 为向下节点，则 $T_2 e=e+2e'$，真实源差为 $(3-T_2)e/2$。在度零尖商，它的特征零谱含于原 Gross 公式 $L(g,1)L(g\varepsilon_{\mathbf Q(i)},1)\ne0$ 的谱。要排除原点仍须高非零谱的整算子在这个同一节点模三不消；删去的分歧 Euler 因子与 $p$ 处的迹都可能有积分损失。
