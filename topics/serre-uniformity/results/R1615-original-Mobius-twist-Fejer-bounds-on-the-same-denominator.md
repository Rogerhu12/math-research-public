# R1615　原 Möbius 扭点可除时同一分母的模四质量和必需的分裂素数

2026-11-30，Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。全文纸证。**状态：原第二个类为零时的必要支撑条件已证明，未排全部原完幂。**沿 R1614 全部原四域全负假设及符号。令 $\mathcal E=F^{(D_F)}$、$P_F$ 为该稿的实际有理扭点，$\beta_p$ 为其 Kummer 类经原 $p$ 标记之像。$m_\ell=v_\ell Z,\ n_\ell=6pm_\ell$。本篇对 $\#N$ 无界也适用。在条件 $\beta_p=0$ 下证明
$$
 \sum_{\substack{\ell\mid Z\\\ell\equiv1\ (4)}}m_\ell\log\ell\ll_d p^{1/3},
 \qquad
 \max_{\ell\mid Z}m_\ell\log\ell\ll_d p^{3/5},
 \qquad
 \#\{\ell\mid Z:\ell\equiv3\bmod4\}\gg_d p^{2/5}.                       \tag{1615.1}
$$
三个量都取在原 $B_p(G_d)=Z^p$ 的实际素因子上。若任一个必要界被破坏，R1614 的第二个全球类 $\beta_p$ 非零；$s\ge3$ 时它给同一个 $L$ 上第二条独立的严格类。

## 1. 扭曲后的切锥与固定 CM 曲线

原负 $\ell$ 避开 $2,3,d,p$，$\ell$ 惰于 $K$，$A/\mathbf F_\ell$ 迹零，原二挠 Frobenius 为换位。沿 R1614 (M2)，$e'_j,e'_k$ 有同一剩余 $h$，$e'_c$ 不同，$\bar e_c$ 为 $A$ 的唯一非平凡有理二挠横坐标。置 $t=h-\bar e'_c\ne0$。原完成平方的 $F$ 切锥是 $y^2=t(x-h)^2$，因为其模型在 $\ell$ 极小。$D_F$ 的赋值 $n_\ell$ 为偶，除以 $\ell^{n_\ell}$ 取单位 $d_F$。单位扭 $\mathcal E$ 分裂当且仅当 $d_F t$ 为剩余平方。这只使用同一个 $D_F$ 的当地平方类。

$x_F-e'_c\equiv t$，其余两差各赋值 $n_\ell/2$。由 R1614 的实际 $x_F-e'_i=\Delta_0/(cm_i)$，归一乘积给
$$
 d_F t\equiv ( \bar m_j\bar m_k)^{-1}
       \equiv f'_A(\bar e_c)^{-1}\quad
       \pmod{\mathbf F_\ell^{\times2}}.                                \tag{1615.2}
$$
确实所除的 $\Delta_0/\ell^{n_\ell/2}$、$t$、单位 $c$ 全在有理剩余域，其贡献均为平方；$\bar m_i=\bar c(\bar e_i-\bar e_c)$。两个非有理根在二次剩余域的乘积在 $\mathbf F_\ell$，(1615.2) 在 $\mathbf F_\ell$ 内成立。

$T=(\bar e_c,0)$ 的两个半点横坐标是 $\bar e_c\pm\sqrt{f'_A(\bar e_c)}$。若平方，至少有一个有理横坐标的半点；它在 $A$ 或其非平方扭上给有理四挠。两者点数都为 $\ell+1$（迹零），故 $4\mid\ell+1$。反之若 $4\mid\ell+1$，因 $A(\mathbf F_\ell)$ 恰一非平凡二挠，其二 Sylow 循环，有有理四挠，故上式为平方。因此
$$
 \mathcal E\text{ 在 }\ell\text{ 分裂乘法}
           \quad\Longleftrightarrow\quad \ell\equiv3\bmod4.            \tag{1615.3}
$$
这是扭曲后的分裂支，原未扭 $F$ 的分裂集仍取 R1572 的实际 $S$。

## 2. 同一绝对规范的局部高度

设 $\beta_p=0$。原标记是模 $p$ 群同构，故 $P_F=[p]R$ 对某个有理非挠 $R\in\mathcal E(\mathbf Q)$。R1614 §5 不限制 $\#N$ 的上界给 $\hat h(R)\ll_d1$。在 $\ell\equiv1\bmod4$ 的各位，非分裂环面的 Frobenius 在几何分量群上取负，有理分量群阶至多二，故 $2R$ 属恒等分量。在 $\ell\equiv3\bmod4$ 处只知道 $pR=P_F$ 的分量为 $n_\ell/2$；不能令 $R$ 也在中点。记 $\theta_\ell$ 为 $2R$ 的分量除以 $n_\ell$ 所得 $\mathbf R/\mathbf Z$ 的元素，则 $p\theta_\ell=0$。

统一局部绝对值延拓自 $\mathbf Q$，取与 $\hat h=\sum_v\lambda_v$ 相容、在同构及基变下不变的椭圆规范局部高度。好约化时它等于与零截面的非负交数；潜在好位经有限好扩域仍非负。特别是 $D_F$ 的其余新增分歧、$2,3,d,p$ 都不引入负误差，因为所有这些位 $j$ 为整。在 $\ell\mid Z$ 过至 Tate 域计算，若 $\theta$ 为点的分量角，有
$$
                 \lambda_\ell \ \ge\ \tfrac12 B_2(\{\theta\})
                             n_\ell\log\ell,\qquad B_2(t)=t^2-t+1/6 .
$$
这里 $-\log|q_{T,\ell}|_\ell=n_\ell\log\ell$ 不因未分歧二次基变改变。参 [Hindry–Silverman, *The canonical height and integral points on elliptic curves*, Invent. Math. 93 (1988), §4 (23)–(26), pp.431–432](https://webusers.imj-prg.fr/~marc.hindry/MarcJoe.pdf)。

实位在复基本域取格参数 $\tau$、$q_\infty=e^{2\pi i\tau}$、$D_\infty=-\log|q_\infty|$。$0<|q_\infty|\le e^{-\pi\sqrt3}$。Tate 复乘积给同一规范的
$$
 \lambda_\infty(P)\ge \tfrac12 B_2(\{\theta_\infty(P)\})D_\infty-C ,
 \qquad \theta_\infty(P)=\operatorname{Im}(z)/\operatorname{Im}(\tau)\bmod1,
$$
$C$ 为绝对常数。确实取 $u=e^{2\pi iz}$、$|q_\infty|<|u|\le1$，非 Bernoulli 因子的模积至多
$2\prod_{n\ge1}(1+|q_\infty|^n)(1+|q_\infty|^{n-1})$。$j(q)=q^{-1}+744+\cdots$ 和基本域截断后的紧性给 $D_\infty\le\log^+|j|_\infty+O(1)$。故
$$
 D_\infty+\sum_{\ell\mid Z}n_\ell\log\ell\le h(j(F))+O(1)\ll_d p^2.   \tag{1615.4}
$$
并未把每个点的实位误差粗估为 $h(j)$ 再逐项累加。见 [Silverman, *Canonical Heights on Abelian Varieties*, AWS 2024, §7 (7.4), (7.8), pp.39–40](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=40)。

## 3. 总质量与单素幂

令 $w_k=1-k/(M+1)$，$1\le k\le M$。Fejér 核对任意实 $\theta$ 给
$$
 \sum_{k=1}^M w_k B_2(\{k\theta\})\ge-1/12.
$$
这是因 $B_2$ 的余弦系数为 $1/(\pi^2 n^2)>0$，而 $1+2\sum w_k\cos(2\pi nk\theta)\ge0$；见上引 Hindry–Silverman §3 Corollary 3.2, (18), p.430。另 $\sum w_k=M/2,\ \sum k^2 w_k\ll M^3$。

先取 $[2k]R$，在每个 $\ell\equiv1\bmod4$ 恒有 $\theta_\ell=0$，故其加权局部高度和至少 $Mn_\ell\log\ell/24$。在其余 $\ell\in N$ 用 Fejér，在实位同样用 Fejér 加 $O(M)$。把各项合回 $\sum w_k\hat h([2k]R)\ll_d M^3$，得
$$
 \sum_{\ell\equiv1\ (4),\,\ell\mid Z} n_\ell\log\ell
                  \ll_d M^2+p^2/M+1 .
$$
取 $M=\lfloor p^{2/3}\rfloor$ 后除 $6p$，得 (1615.1) 第一式。

再固定任一个 $\ell_0\equiv3\bmod4$ 属于 $N$。将 $0,\theta_{\ell_0},\dots,10M\theta_{\ell_0}$ 置于 $10M$ 个等长圆区间，可取整数 $1\le b\le10M$ 使 $\|b\theta_{\ell_0}\|\le1/(10M)$。于是对所有 $k\le M$ 有 $B_2(\{kb\theta_{\ell_0}\})\ge B_2(1/10)>0$。改取 $[2kb]R$，指定素位的加权局部贡献 $\gg M n_{\ell_0}\log\ell_0$。其它负位和实位的 Fejér 下界对新的角 $b\theta$ 仍统一，故
$$
 n_{\ell_0}\log\ell_0\ll_d b^2 M^2+p^2/M+1\ll_d M^4+p^2/M+1 .
$$
取 $M=\lfloor p^{2/5}\rfloor$ 后除 $6p$，对所有此类 $\ell_0$ 得同一常数的单素幂界。其它 $\ell$ 由第一式已界。最后 R1396 §4 的固定分母高度（David 的固定曲线与非零对数形式，固定坏位只出低阶）给 $\log B_p(G_d)=p^2\hat h(G_d)+o_d(p^2)$，故 $\log Z\asymp_d p$。去掉第一式的 $O_d(p^{1/3})$ 后用第二式逐项除，得到第三式。

这些约束只在 $\beta_p=0$ 同时成立，此时 R1614 §3 还要求 $s\ge3$。在它们全部相容时，原固定 CM 扭的第一条严格类仍存在；目前的 $\omega(Z)\ll_d p/\log p$ 尚不足以排除 (1615.1)。


## 4. 同一有理除点的不同分量标签也必须很多

仍只在 $\beta_p=0$ 下取 $P_F=pR$。原模 $p$ 同构及固定 CM 曲线在本位的不可约惯性给 $\mathcal E(\mathbf Q)[p]=0$，所以这个有理 $R$ 唯一。在各 $\ell\mid Z$ 的 Tate 分裂域中，$p\theta_\ell=0$；因此可以写
$
 \theta_\ell(2R)=a_\ell/p\pmod{\mathbf Z},
 \qquad a_\ell\in\mathbf F_p/\{\pm1\}.
$
商掉符号对应同一 Tate 均匀化的逆变换，并非逐素另选有理除点。所有非分裂位的标签为零。令
$
 D_a=\sum_{\substack{\ell\mid Z\\a_\ell=a}}m_\ell\log\ell .
$
则 §3 的证明逐字给出更强的同标签质量界
$
 \boxed{\quad
 D_0\ll_d p^{1/3},\qquad
 D_a\ll_d p^{3/5}\ (a\ne0),\qquad
 \#\{a\ne0:D_a>0\}\gg_d p^{2/5}.
 \quad}                                                        \tag{1615.5}
$
第一式把原非分裂集合扩大为全部零角集合，仍对每个 $[2k]R$ 有 $B_2(0)=1/6$。第二式对一个指定非零标签 $a$ 只选一次 $1\le b\le10M$，使 $\|ba/p\|\le1/(10M)$；该组全部素位同时有正贡献，因为 $B_2$ 为偶的周期函数。其余位和无穷位照旧作同一 $b$ 的 Fejér 求和，故得到的是整组 $D_a$ 的统一界。最后用 $\sum_aD_a=\log Z\asymp_d p$。这还要求许多真正不同的分量标签，强于仅有许多素因子；但标签总数可随 $p$ 增长，尚无矛盾。

**root 核查。** 已按 R1614 的同一原始 Möbius 矩阵逐项核 $d_Ft$ 的平方类；$m_jm_k$ 在有理剩余域，碰撞两根虽非有理仍不能另选符号。四阶点横坐标的判据同时对 $A$ 及未分歧二扭使用，迹零使两者阶数相同，确得到 (1615.3)，没有偷换为原未扭 $F$ 的 split 集。

亲读 Hindry–Silverman Corollary 3.2 的 (18) 及 Silverman AWS Theorem 7.1、Remark 7.3、Theorem 7.6 和 (7.8)：椭圆曲线的归一局部和常数为零；好扩域后的非负性和复乘积式属于同一规范。所有额外扭分歧皆潜在好，未按不同位独立重调常数。复基本域的乘积统一上界先付，Fejér 后仅损 $O(M)+D_\infty/24$，不能先把每个复项粗化再累加。

直接用 $\sum w_k k^2=M(M+1)(M+2)/12$ 核两次不等式：第一次总正贡献为 $M D_{\rm ns}/24$，代价 $O_d(M^3+p^2+M)$；第二次先选单一指定素位的 $1\le b\le10M$，其余位仍用同一全局 $b$，代价 $O_d(b^2M^3+p^2+M)$。两次除 $M$ 后分别取 $M\asymp p^{2/3},p^{2/5}$，再除 $6p$，即为各指数。计数下界最后才用旧原分母 $\log Z\asymp_d p$；没有把 (1615.1) 与较弱的 $\omega(Z)\ll p/\log p$ 称作矛盾。全文未运行数学程序。
