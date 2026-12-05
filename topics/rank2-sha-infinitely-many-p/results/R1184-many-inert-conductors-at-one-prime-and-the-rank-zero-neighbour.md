# R1184 — 同一研究素数上任意多独立惰性导子的全支撑首矩，以及真正秩零的唯一素位邻

取 [R1183](R1183-pure-ring-class-neighbours-with-a-unique-coefficient-prime.md) 的 $E=E_{17}:y^2=x^3+17,\ K=\mathbf Q(\sqrt{-3}),\ P=(-2,3)$。其有理秩二的完整三次同源下降见 [R294](R294-jzero-exact-rank-two-by-rational-three-isogeny.md)，CM 坏导子与根数见 [R290](R290-jzero-original-schwartz-local-weil-and-full-weight-square.md)、[R295](R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md)。令 $\psi$ 为其 CM Hecke 角色。以下的每个环类层均是其自身的三次单位商上的真实角色。

**定理。** 存在常数 $\eta>0$。对无界的 $X$，可取无界的研究素数 $p$ 及不少于 $X^\eta$ 个互异惰素组成的集合 $\mathcal Q(p,X)$，其中 $cX\le q\le X,\ p=P^+(q+1)\ge X^\delta,\ \delta=.6687,\ v_p(q+1)=1$。每个 $q$ 均使指定 $P$ 在 $E(\mathbf F_q)/p$ 非零。给定固定 $s\ge1$，在所有充分大的这些 $X$ 上，从此集合任取不重复的 $q_1,\ldots,q_s$，均存在一组全部非平凡的真实阶 $p$ 角色 $\vartheta_i$（分别属于 $q_i$-环类层），使
$$
 f=\theta(\psi\vartheta_1\cdots\vartheta_s)
$$
的解析秩在 $s$ 偶时为零，在 $s$ 奇时为一。此结论对所选角色组的每个共同 Galois 幂同样成立；没有声称每个比例方向都非零。其简单模阿贝尔簇 $A$ 具有限的通常 $\Sha$，且真实系数域 $F=(K(\mu_p))^+$ 的唯一素位 $\lambda\mid p$ 全分歧，剩余域 $\mathbf F_p$。不同 $q_i$ 的阶 $p$ 循环域在 $K$ 上线性无交，因为每个在自己的新处全分歧而其余域的合成在该处未分歧。

特别地，若 $s=2$，有一真实秩零 $A$ 满足
$$
  \dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]
  \ \le\ \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
  \ \le\ 2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
$$
若原 Selmer 到两处旧未分歧线的联合局部化满射，则左侧为等号。这把原剩余群的上界交给一个秩零模阿贝尔簇；单独的中心非零及其通常 $\Sha$ 有限没有给出其唯一素位上与 $p$ 无关的秩界。

## 取同一研究素数上的许多好导子

Fouvry 的原定理给 $\gg X/\log X$ 个 $q\in[cX,X]$，其中 $q\equiv2\bmod3,\ P^+(q+1)\ge X^\delta$，$c>0$ 固定足够小。R1183的实际估计说明，删去 $o(X/\log X)$ 个 $q$ 后 $P\bmod q$ 对相应 $p$ 非零，并且
$$
 \sum_{\substack{0<|b|\le X^{1/3},\ b\ \mathrm{primitive\ nonaxis}\\
 (b/\bar b)^{(q+1)/p}=1\bmod q}}\frac1{|b|}=o(1) . \tag{1}
$$
此处 $3\mid b\bar b$ 的被剔除方向可始终排除，根单位例外只有轴与已被旧导子排掉的分歧轴。具体地，上式左边在候选素数上的平均为 $O(X^{1/3+2(1-\delta)-1}\log X)$，可选一支统一趋零的阈值。旧点检测的例外数为 $O(X^{3(1-\delta)}/\log X)$。[Fouvry，原文第 383 页，Théorème 1](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0079/LOG_0027.pdf)

对任何充分小的固定 $a>0$，其中 $p>X^{1-a}$ 的个数至多 $C aX/\log X+o(X/\log X)$，常数独立于 $a\in(0,1/10)$。写 $q=kp-1$；这些 $k\le 2X^a$。逐个偶 $k$ 给对无平凡共同根的两线性式 $n,kn-1$ 的上界筛；奇 $k$ 对奇 $p,q$ 不出现。令 $Y=2X/k,\ z=Y^{1/16}$，每个素数 $\ell$ 的坏类数 $\rho(\ell)$ 在 $\ell\mid k$ 时为一，否则为二。对平方自由模数 $d$ 的计数为 $Y\rho(d)/d+O(\rho(d))$。Selberg 二次上界筛的对角化给主项 $Y/G(z)$，其中
$$
 G(z)=\sum_{d\le z}\mu^2(d)\prod_{\ell\mid d}
                \frac{\rho(\ell)}{\ell-\rho(\ell)} .
$$
最优筛权绝对值至多一，故求平方后总余项 $\ll(\sum_{d\le z}2^{\omega(d)})^2\ll z^2\log^2(2z)$。为看清 $k$ 一致性，取 $w=z^{1/8}$，全 $\ell\le w$ 的对应 Euler 乘积 $\gg(\phi(k)/k)\log^2 w$。这是 Mertens 乘积，因为每个 $\ell\mid k,\ell>2$ 的修正 $(\ell-2)/(\ell-1)$ 除以 $1-1/\ell$ 后的全乘积有绝对正下界。此乘积作概率权时 $\log d$ 的期望 $\le2\sum_{\ell\le w}(\log\ell)/\ell\le 2\log w+O(1)$，故至少一半权重落在 $d\le z$。这证明 $G(z)\gg(\phi(k)/k)\log^2Y$。筛过的小素数 $n$ 或 $kn-1\le z$ 在本来 $q\asymp X,\ p>X^{1-a}$ 的集合不出现。于是每个 $k$ 给 $O(X/(\phi(k)\log^2X))$。由 $k/\phi(k)=\sum_{d\mid k}\mu^2(d)/\phi(d)$，有 $\sum_{k\le2X^a}1/\phi(k)\ll\log(2X^a)$，如断。关于所用经典二次筛可参阅 [Green–Tao，正文 1.1 与附录](https://www.numdam.org/articles/10.5802/jtnb.538/)。

取 $a$ 使此项小于 Fouvry 保留常数的一半。所余 $\gg X/\log X$ 个导子使用至多 $X^{1-a}$ 个 $p$。不拥有 $X^{a/2}$ 个剩余导子的 $p$ 总共贡献 $\le X^{1-a/2}=o(X/\log X)$ 个 $q$。取 $\eta=a/2$ 即得；尤其可保留 $\gg X/\log X$ 个从属于这样大集合的导子。

## 同一个完整多字符平均

记 $Q=\prod q_i,\ K_0=2X^{1-\delta},\ R=X^{1/3}$。各旧处及无穷位保持原根数，所列每个惰素的归一 trace Gauss 和为 $+1$，原未分歧酉 CM 角色取统一元为 $-1$，逐处翻转，故完整符号是 $(-1)^s$。显式权二中心公式在正号为核 $e^{-x}$，在负号为 $V(x)=\int_x^\infty e^{-u}du/u$ 并除以 $\log Q$；长度 $c_EQ$，书写 $x=|nb|^2/(c_EQ)$。对原始方向 $b$ 的正整数倍 $nb$ 先对固定的 $\chi_K(n)/n$ 作 Abel 求和。固定旧导子及有限 $s$ 个 $q_i$ 的互素条件由有限容斥给一致界。每方向的绝对贡献在上述归一后至多
$$
 C_{E,s}|b|^{-1}\exp(-|b|^2/(2c_EQ)).
$$
删除轴与分歧轴后取这些非轴方向的完整和。被单独保留的实轴贡献，在两种符号下都趋于同一非零常数 $2L^{(2\cdot3\cdot17)}(1,\chi_K)>0$，由固定周期字符有界部分和及各 $q_i\to\infty$；归一的奇号公式用 $V(x)=-\log x+O(1)$。每个 $b$ 的独立 $s$ 个非平凡角色平均相乘，因子是
$$
 \prod_{i=1}^s\frac{p\,1_i(b)-1}{p-1},\qquad
 1_i(b)=1_{\{(b/\bar b)^{(q_i+1)/p}=1\bmod q_i\}}. \tag{2}
$$
取其中某个子集 $J$ 的指标乘积，令 $j=|J|$；系数绝对值 $O_s(p^{-(s-j)})$。对每个非空子集，$T\le R$ 的绝对原始权重由其中任一导子的 (1) 统一控制。对任意 $h$ 个不同指定导子，CRT 给至多 $K_0^h$ 个模 $\prod q_i$ 的项目射线，每条逆像为行列式 $\prod q_i\asymp_s X^h$ 的二维格。每格半径 $2T$ 中本原向量个数 $\ll 1+T^2/X^h$：若只有一行则至多两个，若有两独立方向则用短向量行间距计数。于是只要求 $h$ 项指标的环带原始权重为
$$
                         O_s(K_0^h/T+K_0^h T/X^h). \tag{3}
$$
对 $j\ge1$，在 $R\le T\le X^{j/2}$ 的每个 dyadic 环带选 $1\le h\le j$ 使 $K_0^h\ll X^{-\epsilon_s}T$ 且 $T\ll X^{-\epsilon_s}(X/K_0)^h$。这些开区间覆盖所需范围：第一开始于 $X^{1-\delta}<R$，相邻的指数满足 $(h+1)(1-\delta)<h\delta$（最紧是 $h=1,\ 2(1-\delta)<\delta$），最后 $j/2<j\delta$。固定 $s$ 时可取统一正余量。仅使用 $J$ 中的 $h$ 个指标已给每环带 $O_s(X^{-\epsilon_s})$。对于 $T>X^{j/2}$ 使用全 $j$ 项 (3) 及指数截断；这一段总和
$$
 \ll_s K_0^j X^{-j/2}+K_0^j X^{s/2-j}.
$$
若 $j=s$ 第二项也是 $o(1)$。若 $j<s$ 乘回 (2) 的 $p^{-(s-j)}$，第二项 $\ll_s X^{s(1/2-\delta)}=o(1)$，第一项亦趋零。空指标项是 $O_s(X^{s/2}/p^s)=o(1)$。这完整付清包括所有尾项的联合平均。所有界只依赖固定 $s$ 与 (1) 的统一阈值，故对所取 $q_i$ 组一致。

至少一个未归一值或一阶导数非零。若 $s$ 偶，Shimura 代数值等变性给整个共同幂轨子新形式秩零。若 $s$ 奇，沿R1183使用 Gross–Zagier 与 Kolyvagin–Logachev 对任一简单权二模商的定理，推得同一轨每个复特化均单零。两种情况下实际通常 $\Sha$ 有限，系数秩等于该解析秩。每个含 $s$ 个非平凡分量的角色仍恰为阶 $p$，其值域为 $\mu_p$，共轭后两个无穷型相反；原单导子系数域证明完整适用，故唯一 $\lambda$ 如定理所述。

## 双新处分歧与原通常剩余群

在 $\lambda$ 的真实饱和格，$A[\lambda]=E[p]$。$p$ 处双方良好，$e(\mathbf Q_p)=1<p-1$ 的有限平坦模型唯一性给相同局部 Kummer 条件，这对研究 $p$ 在 $K$ 分裂或惰性均成立。所有固定旧坏处及其余好处亦同R1183。每个 $q_i$ 处其余 $\vartheta_j$ 恰在有理统一元 $(q_i)$ 上为一，并在该处未分歧；实际两个局部迹特征相同于单导子情形。固定算术 Frobenius 提升后其矩阵为 $\left(\begin{smallmatrix}0&-q_i\\1&0\end{smallmatrix}\right)$，在提升 $(1,1)/(\zeta_p-1)^2$ 上的差为 $(-q_i-1,0)/(\zeta_p-1)^2$ 属整数格。因此新线在 Frobenius 上读零，在 tame 惯性上的值属于特征值 $-1$ 的一维线。它是各向同性的纯奇异线，横切原未分歧线。

故在 $s=2$ 时，记 $S$ 为原通常剩余 Selmer 群，$d$ 为到两个未分歧线的局部化秩，$1\le d\le2$，第一条不等式来自固定点检测。原、新两种剩余 Selmer 的交为严格核，维数 $\dim S-d$。双处放松全球像是四维局部对称 Tate 空间中的自正交平面。它与原未分歧平面的交维数为 $d$，与新横切平面的交至多 $2-d$，因为属于新平面的向量必须与上述 $d$ 维正交。于是
$$
 \dim S-d\ \le \dim \operatorname{Sel}_\lambda(A)\ \le\dim S+2-2d.
$$
代 $\dim S=2+\dim\Sha(E)[p]$ 与 $A(\mathbf Q)$ 秩零、无全局剩余挠点，得定理。不需要假定 $P,Q$ 的两处像独立。对两各向同性横截平面及自正交放松像，若 $d=1$，也可得与新平面交恰一维：去掉旧交线后，写余下一向量 $u+t$，其中 $u$ 在旧平面，$t\ne0$ 在新平面。$t$ 正交旧交线，且放松像各向同性给 $0=\langle u+t,u+t\rangle=2\langle u,t\rangle$。旧平面中正交 $t$ 的正是该旧交线，故 $u$ 可删去，$t$ 自身在放松像。于是双处分歧秩零曲面的准确两种可能是
$$
 \dim\Sha(A)[\lambda]=
 \begin{cases}
 \dim\Sha(E)[p],&d=2,\\
 \dim\Sha(E)[p]+2,&d=1 .
 \end{cases}
$$
原固定曲线的无穷素数通常 $\Sha[p^\infty]$ 有限仍需横向估值或剩余维数上界。