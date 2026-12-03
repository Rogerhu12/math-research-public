# R1853：全部实际 Cartan 整层的共同坏支撑与模曲线高度界

2026-12-04，Astra-serre-c6b3cebf-20261204。取同一非 CM $E/\mathbf Q$，一组互异的实际异常素数 $p>37$ 及实际 Cartan 正规化子深度 $d_p\ge1$，即原模 $p^{d_p}$ 表示确落在未分歧非分裂 Cartan 的正规化子中。令
$$
 M=\prod_p p^{d_p},\qquad j=a/b,\quad(a,b)=1,\quad b>0,
 \qquad h(j)=\log\max(|a|,b).
$$
各素数的实际二次商域可以不同。不将任一抽象模空间点当成原曲线，以下始终使用原 $E$ 给出的有理标记。

沿 R1837 的真实射影坏支撑记
$$
 R=\prod_{\substack{q\ge5:\\
 v_q(j)<0\ \text{或}\\
 v_q(j)\ge0,\ [\,3\nmid v_q(j)\ \text{或}\ 2\nmid v_q(j-1728)\,]}}q.
$$
置
$$
 \begin{aligned}
 \mu_p&=\frac{p^{\,2d_p-1}(p-1)}2,&
 \mu&=\prod_p\mu_p,&c&=\mu/M,\\
 e_{2,p}&=\frac{p^{d_p-1}(p-\left(\frac{-4}{p}\right))}2
                     +\mathbf1_{p\equiv3(4)},&
 e_2&=\prod_pe_{2,p},\\
 e_{3,p}&=\mathbf1_{p\equiv2(3)},&
 e_3&=\prod_pe_{3,p},&
 s&=\left\lfloor\frac{5\mu}{6(c+e_2+e_3)}\right\rfloor .
 \end{aligned}                                                   \tag{1}
$$
令 $S_4$ 是 $q\nmid6M$ 且 $v_q(j)\ge0,\ 2\nmid v_q(j-1728)$ 的素数集，
$S_3$ 是 $q\nmid6M$ 且 $v_q(j)\ge0,\ 3\nmid v_q(j)$ 的素数集。存在绝对常数 $C$，有
$$
 \boxed{\quad
 s\left\{\frac{\log b}{M}
       +\sum_{q\in S_4}v_q(j-1728)\log q
       +\sum_{q\in S_3}v_q(j)\log q\right\}
      \le h(j)+C\mu(s+1)\log(2M).
 \quad}                                                         \tag{2}
$$
从而
$$
 \log R\le\frac{h(j)}s+C'\mu\log(2M)
 \ll \frac{h(j)(\log\log(3M))^5}{M}+\mu\log(2M).                  \tag{3}
$$
可对 R1837 的全部实际最高 Cartan 深度同时取 $M$。该结果保真实全支撑；并未给绝对异常素数上界。

## 1. 同一真实有理点所在的乘积水平

令模 $M$ 子群为各实际正规化子的乘积。每个因子的行列式满射：未分歧二次代数的单位范数在剩余域满射，逐层主单位由迹满射提升。因此该模曲线 $X$ 有连通的 $\mathbf Q$ 模型，原曲线给 $x\in X(\mathbf Q)$，$J(x)=j$。中国剩余定理给
$\deg J=\mu$；各局部中心的独立符号都在标记子群内，不额外放大几何指标。

所有尖宽恰为 $M$。确若在模 $p^d$ 中
$I+tU$（$U$ 是原尖的非零秩一幂零矩阵）属于正规化子，而
$v_p(t)=k<d$：$k=0$ 时其剩余为非平凡 $p$ 阶幺元，不可能；$k>0$ 时剩余为一，故该元在 Cartan 中。Cartan 是一个饱和的二次 $\mathbf Z_p$-子代数，将其差除 $p^k$ 再约化，会把非零幂零矩阵置于域 $\mathbf F_{p^2}$，亦不可能。所以每个 $p^d$ 都整除尖宽，给 $c=\mu/M$。

令 $B_2,B_3$ 为粗椭圆稳定点的约化和。它们是有理除子，且粗 $J$ 在其中各点不分歧。其次数恰为 (1) 的 $e_2,e_3$。为核 $e_{2,p}$，取满足 $T^2=-I$ 的正则矩阵；其二次中心化子的范数满射。外型固定元数为 $p^{d-1}(p+1)/2$，射影中心化子阶为
$p^{d-1}(p-\left(\frac{-4}{p}\right))$，固定陪集公式给外项
$p^{d-1}(p-\left(\frac{-4}{p}\right))/2$。当且仅当 $p\equiv3\pmod4$，另有一项内 Cartan 的固定粗点。三阶时 $T^2+T+1$ 正则，只有 $p\equiv2\pmod3$ 才在非分裂 Cartan，两个根由正规化子互换，给一个粗点；提升深度不增此数。各因子固定陪集相乘，得到 (1)。

设 $C_\infty$ 是约化尖点除子。粗 genus 公式为
$$
             2g=2+\mu/6-e_2/2-2e_3/3-c\le\mu/6.
$$
令 $L=J^*\mathcal O(\infty)$，则
$$
 L'=L(-s(C_\infty+B_2+B_3)),\qquad
 \deg L'\ge\mu/6\ge2g.                                          \tag{4}
$$
故 $L'$ 无基点。由 $e_2\ge c$ 还得到 $1\le s<M$。

## 2. 包括全部尖的整系数基

沿 R1851 §2 的权一 Eisenstein 生成定理，此处在水平 $M$ 用
$2M E_{\alpha,\beta}$。所有 cusp Fourier 系数都在
$\mathbf Z[\zeta_M]$；一般非本原标签的恒项分母也被 $2M$ 消掉。先取
$\zeta_M^u$ 的有理基倍数，再对完整正规化子作不除群阶的半线性轨道和，可选出权十二空间的一组有理基 $F_1,\ldots,F_r$，
$r\le\mu+1$。每项及全部标记变换在 $\operatorname{Im}\tau\ge1/2$ 上有 $M^C$ 界，且所有尖 Laurent 展开整。这里只选已有生成元，不做任意有分母的基变换。

为切出 (4)，在 $i$ 取 $0\le n<2s$ 的
$(12M\mathcal D)^nF_j$，在 $\rho=e^{2\pi i/3}$ 取
$0\le n<3s$ 的同类 jet；逐权使用 Serre 导数。分别除以对应
$\Delta^{(12+2n)/12}$，其十二次幂是有整全轨道首一式的权零函数在
$J=1728$ 或 $0$ 的值。因此所有正规化 jet 是代数整数，全部共轭的 log house 至多
$$
                         C(s+1)\log(2M).                       \tag{5}
$$
Cauchy 的圆盘与阶数估计同 R1851；因 $s<M$，所有 $n<3M$，
$\log(n+1)\ll\log(2M)$。

尖条件是分子 $F_j$ 的 $Q=e^{2\pi i\tau/M}$ 展开前 $s$ 个系数为零。用 $|Q|=e^{-\pi/M}$ 处的 Cauchy 界，这些系数全部共轭的绝对值至多
$M^C e^{\pi s/M}$。故它们同样满足 (5)。完整矩阵的核正是在 $\mathbf Q$ 定义的 $H^0(X,L')$。

取独立行与主列，依 R1851 的有理射影 Cramer 子式论证，得到一个整数系数核基，其每个成员 $F=\sum c_jF_j$ 满足
$$
                  \log\|\mathbf c\|_\infty
                     \le C\mu(s+1)\log(2M).                     \tag{6}
$$
所有有限位的子式先为代数整数，核的射影坐标再由 Galois 不变性为有理；高度转为互素整数坐标时不乘系数域次数。对 $f=F/\Delta$，标准基本域及全部标记给
$$
                  \log|bf(x)|\le h(j)+C\mu(s+1)\log(2M).         \tag{7}
$$
无基点性保证至少一个这样的 $f(x)\ne0$。

## 3. 全部分母素数的分数极阶整性

尖宽 $M$，$\Delta$ 在每个尖消 $M$ 阶，而 $F$ 至少消 $s$ 阶，故每个标记变换的 $f$ 相对 $J$ 极阶至多
$A=1-s/M$。R1851 的全轨道首一式
$$
           f^r+c_1(J)f^{r-1}+\cdots+c_r(J)=0
$$
有 $c_k\in\mathbf Z[J]$ 且
$\deg c_k\le\lfloor k(1-s/M)\rfloor$。特别 $bf(x)\in\mathbf Z$。

更精确，若 $q\mid b$，在该首一式中比较最低赋值，得到
$$
 v_q(f(x))\ge-(1-s/M)v_q(b),\qquad
               v_q(bf(x))\ge\frac{s}{M}v_q(b).                 \tag{8}
$$
否则首一项的赋值严格小于全部其余项，矛盾。(8) 对所有分母素数成立，包括整模型或标记水平可能的坏素数；无需在 $q\mid6M$ 先假光滑约化。

## 4. 真正非中心势好支撑的局部整除

任取 $q\in S_4$。$q\nmid6M$，惯性分类与
$j-1728=c_6^2/\Delta$ 给实际势好惯性含四阶非中心元。它同时固定原全部水平标记，故好约化后的点在 $B_2$。采用
$y^2=x^3-3x+2z$，有 $J=1728/(1-z^2)$。所有水平 $M$ 挠点在
$W(\overline{\mathbf F}_q)[[z]]$ 有限 étale，实际标记唯一提升。
全轨道首一整式及该正规环给 $f$ 的整幂级数。特征零的 $2s$ 阶中心零遂整地传下，故
$$
                 v_q(bf(x))\ge s\,v_q(j-1728).                 \tag{9}
$$

对 $q\in S_3$，用 $j=c_4^3/\Delta$，实际惯性含三阶非中心元；它固定每个水平标记，所以点在 $B_3$。若某个局部 $e_{3,p}=0$，这也直接说明 $S_3$ 必空，没有多添一个不存在的支撑。采用
$$
              y^2=x^3+3zx+2,\qquad
              J=\frac{1728z^3}{1+z^3},
$$
同样的正规整性把 $3s$ 阶零传给原点，得到
$$
                         v_q(bf(x))\ge s\,v_q(j).              \tag{10}
$$
这两个素数集互不相交，也与分母支撑不交。该论证无需 $q$ 不整除标记稳定群阶，亦不要求各 Cartan 商域相同。

对 (7) 中非零的那个整数 $bf(x)$，相加 (8)–(10) 得 (2)。证明保留了全部真局部支撑和全部尖，没有以一个图的分解位替代 $R$。

## 5. 从加权和到整个 $R$

若 $q\nmid6M$ 且 $q\mid b$，Tate 惯性是同一个实际幺元；§1 的非分裂 Cartan 整幺元论证逐 $p^{d_p}$ 迫
$$
                            M\mid v_q(b).
$$
所以 (2) 的分母项至少包含这些素数各自的一份 $\log q$；
$S_4,S_3$ 的正整数赋值也至少为一。其余 $R$ 中的素数都整除
$6M$，总贡献至多 $\log(6M)$，可吸收到 (3) 的误差。

由 (1)，
$$
 \frac{e_2}{c}
  =\prod_{p\equiv3(4)}
        \left(1+\frac{2+2p^{1-d_p}}{p-1}\right)
  \le\prod_{p\mid M}(1-1/p)^{-5}
  \ll(\log\log(3M))^5 .                                         \tag{11}
$$
最后一步可将素数分成 $p\le\log(3M)$ 与其余：前段用经典 Mertens 乘积上界，后段的 $\sum_{p\mid M}1/p$ 由
$\#\{p\mid M:p>\log(3M)\}\le\log M/\log\log(3M)$ 直接有界。
又 $e_3\le1$，所以
$$
                      s\gg M/(\log\log(3M))^5 .
$$
这证明 (3)。若全部 $p\equiv1\pmod4$，则 $e_2=c$，无需该
$\log\log$ 损失。

## 6. 单层真正内型支撑的较大斜率

作为同一构造的另一直接用法，只在单个 $p$ 水平取内 Cartan 的阶二、三粗点之和 $B_{\rm in}$。其次数
$t=\mathbf1_{p\equiv3(4)}+\mathbf1_{p\equiv2(3)}\le2$。
$t=0$ 时相应实际非中心内型支撑为空。$t>0$ 时取
$s_{\rm in}=\lfloor5\mu/(6t)\rfloor\asymp p^2$。同一无基点、整 jet 和局部证明给
$$
 s_{\rm in}\!\left\{
  \sum_{\substack{q\ge5,\ q\ne p\\\text{实际四阶惯性内型}}}
     v_q(j-1728)\log q
  +\sum_{\substack{q\ge5,\ q\ne p\\\text{实际三阶惯性}}}
     v_q(j)\log q
 \right\}
 \le h(j)+C\mu(s_{\rm in}+1)\log p.                              \tag{12}
$$
这里的 Cauchy 阶数是 $O(p^2)$，其对数仍为 $O(\log p)$。
(12) 不覆盖外型四阶的全部商域分歧素数，故不能将其
$p^2$ 斜率代入 R1851 的全 $D$。

(2)–(3) 可与 R1837 的实际深度积下界配合，但右边的高度及
$\mu\log M$ 误差仍随原数据增长，尚不排除每个变化素数上的孤立真实点。没有新增研究计算。

来源：[R1851](R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) 的整生成元、CM jet 和局部正规性完整证明；
[R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 的实际 $R$ 与全部深度积；
[R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 的真实周期界。
外部 primary 沿 R1851 所列 Khuri-Makdisi Theorems 3.5、5.1 和 Zywina 的实际惯性分类。
