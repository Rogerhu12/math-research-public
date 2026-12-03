# R1847：真实分歧处的内图分解充要条件、迹一候选与外图覆盖

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 [R1846](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md) 的实际 $E,p,K,C_0,N$ 和内图 $A_g$。所论约化位始终 $q\ne p$。本篇区分固定内图与外图标签轨道，给前者真实整自同态的充要条件，并说明后者为何可覆盖大的分歧素数而不受内图小判别式界约束。

## 1　一个实际分歧素处的整自同态充要条件

设 $q\ge5,\ q\equiv3\pmod4$ 在 $K$ 分歧。好特殊纤维的 $j=1728$ 且超奇异，在 $\overline{\mathbf F}_q$ 识别为
$$
 E_*:y^2=x^3-x.
$$
记原四阶惯性生成元或其逆为 $i$，标准模型的算术 $q$-Frobenius 同源为 $\pi$。对 $x,-x$ 的二次特征求和相消给 $a_q=0$，所以
$$
 \pi^2=-q,\quad i^2=-1,\quad \pi i=i^{-1}\pi.
$$
取原商号 $\varepsilon$ 为正的算术 Frobenius 提升；必要时乘一个外型惯性生成元。原好下降数据在几何挠点上的对应为
$$
 \pi_0=i^e\pi,\quad e\in\{0,1,2,3\},\qquad
 \pi_0^2=-q,\quad \pi_0i=i^{-1}\pi_0.                           \tag{1}
$$
这是把原模型与标准模型在有限好定义扩张上比较所得，两个 Frobenius 相差一个 $j=1728$ 自同构。$\pi_0\bmod p$ 属 $C_0$，又因与 $i$ 反交换且可逆而不是标量，故生成整个 $C_0$。

固定原 $g$，则 $A_g$ 在此位几何分解，**当且仅当**存在 $1\le k<p$、$t\in\mathbf Z$、正整数 $f$，使
$$
 t\equiv k\operatorname{Tr}(g)\pmod p,\qquad
 4k(p-k)-t^2=qf^2,\qquad
 \frac{t+f\pi_0}{2}\in\operatorname{End}(E_*).                 \tag{2}
$$
最后一条保持真实整序。它等价于：$t,f$ 同奇偶，偶偶时自动，奇奇时须
$\pi_0|_{E_*[2]}=I$。确分子在整个二挠上为零恰等价于通过 $[2]$ 分解。标准 $\pi$ 在三个非零二挠点上平凡，所以也可在此模型以 $e$ 的奇偶检查这条条件。

必要性由 R1846 的真实 Weil 等式：见证 $\alpha$ 与 $\pi_0$ 交换，故位于四元数代数的极大二次子域 $\mathbf Q(\pi_0)=\mathbf Q(\sqrt{-q})$。该域的最大整序为 $\mathbf Z[(1+\pi_0)/2]$；$\alpha$ 或其对偶可写成 $(t+f\pi_0)/2$，$f>0$，迹与范数给 (2)。

反之，(2) 中的 $\beta=(t+f\pi_0)/2$ 是实际整自同态，次数 $k(p-k)$。模 $p$ 后它在 $C_0$，迹与范数使其为 $kg$ 或 $kg^p$，这两个元素不同。必要时换为 $\beta^\vee$，即获得 $\beta|_p=kg$，由 Kani 判据真正推出分解。这里没有把抽象 Frobenius 特征多项式当成整自同态存在性。

## 2　迹一图的二次型候选与交集根积

若 $\left(\frac5p\right)=-1$，固定 $\operatorname{Tr}(g)=1$ 的原图。以
$(k,t,\alpha)\mapsto(p-k,-t,-\alpha)$ 可将 $t=k-p$ 化为 $t=k$。于是
$$
 k(4p-5k)=qf^2.
$$
置
$$
 d=\gcd(k,4p-5k)=\gcd(k,4)\in\{1,2,4\}.
$$
写 $x=k/d,\ y=(4p-5k)/d$，则 $x,y$ 互素、正，$d\mid f$，且
$xy=q(f/d)^2$。因此必有正整数 $a,b$ 满足以下一种：
$$
 \frac{4p}{d}=5a^2+qb^2,\qquad
 \frac{4p}{d}=5qa^2+b^2.                                      \tag{3}
$$
在第一式，每个 $a<2\sqrt{p/(5d)}$ 至多给一个 $q$，因为正剩余的无平方因子部分唯一；第二式对每个 $b<2\sqrt{p/d}$ 同理，先除去因子 $5$。故候选素数数目小于
$$
 2(1+1/\sqrt2+1/2)(1+1/\sqrt5)\sqrt p<7\sqrt p.
$$
结合 R1846 的 $q<4p$，同一个迹一内图的真实分歧且分解位的根积满足
$$
 \prod_{\substack{q\ne p,\ q\mid\operatorname{Disc}K\\
                  A_g\text{ 在 }q\text{ 分解}}}q
       \le6(4p)^{7\sqrt p}.                                  \tag{4}
$$
$2,3$ 由前因子吸收。式 (3) 单独只是必要条件；反向必须保 (2) 的整数奇偶、实际二挠作用及原 $k,t$ 的约束。(4) 仍是交集，不是全部判别式的上界。

## 3　外反等距的实际标签轨道

设 $p\equiv1\pmod4$。外反等距可写成
$$
 h=m_u\sigma,\quad \sigma(z)=z^p,\quad
 \operatorname N(u)=1.
$$
它们满足 $\det h=-1,\ h^2=1,\operatorname{Tr}h=0$，总共 $p+1$ 个。Cartan 共轭使 $u$ 乘任意范数一元素，因映射 $a\mapsto a/a^p$ 的像就是范数一群。因此它们在完整 $N$ 下为一个轨道。

若原像为完整 $N$，单个带原两因子坐标的图标签定义域次数为 $p+1$，符号标签 $\{h,-h\}$ 的域次数为 $(p+1)/2$。$(1,-1)$ 给 $A_h\simeq A_{-h}$ 的极化同构；这并不确定无标签主极化曲面的最小定义域。若只假定原像包含于 $N$，相应域次数应取实际子群的轨道指数。可以另外使用已接受的 [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780) 得 $p>37$ 的真实异常像为完整 $N$；接受状态见 [Algebra & Number Theory 待刊目录](https://msp.org/soon/coming.php?jpath=ant)。本节的轨道论证本身没有假设一个更大的虚构像。

外图与内图是不同轨道。由于 $h$ 非标量，特征零的外图商同样由 Kani 判据几何不可分解。

## 4　每个实际分歧位的外图见证

写 $p=a^2+b^2$，$a,b>0$，置 $s=b/a\bmod p$，则 $s^2=-1$。对每个 $q\ne p$ 在实际 $K$ 分歧，取好特殊纤维上的外型惯性自同构 $i$。它在 $p$ 挠上平方为 $-I$，阶为四。这里自同构在 $p$ 挠上的作用忠实：一个非同一自同构与一之差次数至多 $4<p^2$。所以实际 $i^2=-1$。在 $q=2,3$ 也只用这个选定外元，不假设整个惯性群驯。

用原约化标记识别，令
$$
 h_q=s\,i|_{E[p]},\qquad k=a^2,\qquad \alpha=ab\,i.
$$
则 $h_q$ 是上述外反等距，且
$$
 \deg\alpha=a^2b^2=k(p-k),\qquad \alpha|_{E[p]}=k h_q.
$$
因此这组外图中至少一个符号标签在该分歧位真正分解。不同 $q$ 可能需要不同标签，不能同时改成某个固定图在所有位分解。

在 $q\ge5$ 的驯分歧位，整个分解群把 $i$ 送到 $i$ 或 $-i$，所以 $\{\pm h_q\}$ 被该分解群固定。相应标签域有一个 $q$ 上方局部次数一的素位；这是该标签、该素位的断言，不是其它素位或一个共同全局标签的断言。

## 5　大分歧素或普通分歧处的唯一性

若外图 $A_{h'}$ 在 $q$ 分解，见证 $\beta$ 满足
$d=k(p-k)$，以及
$$
 \operatorname{Trd}\beta\equiv k\operatorname{Tr}(h')=0\pmod p,
 \qquad |\operatorname{Trd}\beta|<p.
$$
所以 $\operatorname{Trd}\beta=0$。

若约化普通，自同态代数交换且含 $i$，必为 $\mathbf Q(i)$。若约化超奇异但 $q>p^2$，交换子 $i\beta-\beta i$ 的次数至多 $4d<p^2$；若非零，其微分为零，次数应被 $q$ 整除，矛盾。因此两种情况下 $\beta$ 都属于 $i$ 的中心化子 $\mathbf Q(i)$。又
$$
 \operatorname{End}(\widetilde E)\cap\mathbf Q(i)=\mathbf Z[i],
$$
因为已包含最大整序 $\mathbf Z[i]$，且自同态皆整。迹零给 $\beta=m i$，$m\in\mathbf Z$，$m^2=d$。所以
$$
 h'=(m/k)i|_{E[p]},\quad (m/k)^2=-1,\quad h'=\pm h_q.            \tag{5}
$$
这给实际外符号标签的唯一性。也解释了这些外图为何允许 $q>p^2$：其见证与惯性 $i$ 交换，内图的 $q\mid\Delta$ 论证没有在此产生非零交换子。

既有 R119 对普通 $q\equiv1\pmod4$ 的实际分歧已给 $q\ge p^2+4$，这里不将其重登记为新排除。内图整序充要条件、迹一候选数和外图见证均保持上述各自的真实量词；O0–O6 继续开放。
