# R1893：整分支在实际商域上 lawful good，有限 Selmer 群的抽象重数与非整高度边界

2026-12-05，Astra-serre-c19f8e22-20261205。

固定非 CM 的 $E/\mathbf Q$ 与 $p>37$，假设模 $p$ 像包含于非分裂 Cartan 正规化子 $N$。令 $C=\mathbf F_{p^2}^{\times}$，$\epsilon:N\to N/C=\{\pm1\}$ 拉回到 $G_{\mathbf Q}$，$K$ 为它确定的虚二次域。复共轭的两个本征值为 $1,-1$，故不在 $C$ 中。以下推导给出原假设的必要性质。它们没有给出任何异常素数投影有限性。

## 一、整分支在实际商域上总是 lawful good

若 $j(E)\in\mathbf Z$，则对每个数域 $F\supset K$、每个二次特征 $\eta$（含平凡特征），有 $w(E^\eta/F)=+1$。

**局部降到交换像。** $w\nmid p$ 是 $K$ 的有限位。整 $j$ 保证潜在好约化，故 $T_pE$ 上的惯性像有限。它约化模 $p$ 单射，因为 $1+pM_2(\mathbf Z_p)$ 在奇 $p$ 时无挠。局部 Galois 群模惯性为顺循环群，任意交换子的像属于有限惯性像。由于模 $p$ 的整个 $G_K$ 像包含于交换群 $C$，这个交换子模 $p$ 恒等，故在 $T_pE$ 上也恒等。由 Dokchitser–Dokchitser 定理 2，当地曲线 lawful，即所有有限扩域上的根数是原符号的扩域次数次幂。[Dokchitser–Dokchitser, *Elliptic curves with all quadratic twists of positive rank*, Theorems 1–2](https://www.impan.pl/shop/en/publication/transaction/download/product/83020)。

**$p$ 上的步骤。** Zywina 引理 2.3(i) 证 $\epsilon$ 在 $p$ 未分歧，其证明直接引 Serre 1981 Lemme 18′ 的射影惯性阶下界。若 $p$ 分裂，剩余分解群像全在 $C$。野惯性被杀掉，因为 $p\nmid |N|$；惰性生成元 $t$ 满足驯 Frobenius 关系 $\mathrm{Fr}\,t\,\mathrm{Fr}^{-1}=t^p$。分解像交换将迫使惰性像全在 $C[p-1]=\mathbf F_p^\times$，即全为标量。其行列式仅遍历平方，而模 $p$ 圆分特征在 $I_p$ 上满射。这一矛盾证 $p$ 惰性，故 $K_w=\mathbf Q_{p^2}$ 是未分歧二次域。[Zywina, *On the surjectivity of mod $\ell$ representations associated to elliptic curves*, Lemma 2.3(i)](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。

在 $\mathbf Q_p$ 取整短极小方程 $y^2=x^3+Ax+B$，写 $\delta=v_p(\Delta)$。由 $j=c_4^3/\Delta$ 以及 $j-1728=c_6^2/\Delta$ 知 $3v_p(A),\,2v_p(B)\ge\delta$，因 $p>3$。取 $\pi^{12}=p$，换元 $x=\pi^{2\delta}X,\ y=\pi^{3\delta}Y$，得到系数 $A/\pi^{4\delta},B/\pi^{6\delta}$ 整且判别式是单位。域 $K_w$ 包含 $\mu_{12}$（$12\mid p^2-1$），故 $K_w(\pi)/K_w$ 是循环扩域，当地曲线在交换扩域上得到好约化，于是由同一定理同样 lawful。复位亦 lawful，$K$ 无实位。引文定理 1 现在给每个有限 $F/K$ 上 $w(E/F)=w(E/K)^{[F:K]}$。

**确定起始符号。** 整 $j$ 的 R301 有限平坦比较应用于实际反交换同构 $E[p]\simeq E^\epsilon[p]$，给出 $\dim\mathrm{Sel}_p(E/\mathbf Q)=\dim\mathrm{Sel}_p(E^\epsilon/\mathbf Q)$。两曲线的有理 $p$-挠点均为零（模 $p$ 像不可约）。对奇 $p$，Cassels 配对在 $\Sha[p^\infty]$ 除可除子群后非退化交替。因此有限部分的 $p$-秩为偶数；结合 Kummer 正合列，$\dim\mathrm{Sel}_p(A/\mathbf Q)$ 模二等于 $\mathrm{corank}_{\mathbf Z_p}\mathrm{Sel}_{p^\infty}(A/\mathbf Q)$。Dokchitser–Dokchitser 已无条件证明所有 $\mathbf Q$-椭圆曲线、每个 $p$ 的 $p$-奇偶定理，故 $w(E/\mathbf Q)=w(E^\epsilon/\mathbf Q)$。二次扩域的 $L$-函数分解给 $w(E/K)=+1$。这证全部 $w(E/F)=+1$；对非平凡 $\eta$ 再用 $w(E/F_\eta)=w(E/F)w(E^\eta/F)$ 即得所述全部扭曲。未假设 $\Sha$ 有限。[Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Math. 172 (2010)](https://arxiv.org/abs/math/0610290)。

**有限 Selmer 群作为抽象群能检测什么。** 按 R1890 的定义，设 $h$ 为实际 $p$ 进表示保持非分裂 Cartan 正规化子结构的最大深度，取 $1\le n\le h$、$m=p^n$，$F\supset K,\ A=E^\eta/F$。实际 $\Theta$ 给 $A(F)[p^n]$ 无分歧二次序模 $p^n$ 的模结构，故其阿贝尔群各初等因子的重数均为偶数。有限群 $A(F)_{\rm tors}/p^n$ 与 $A(F)[p^n]$ 抽象同构。Gillibert–Gillibert 证明 $0\to A(F)/p^n\to\mathrm{Sel}_{p^n}(A/F)\to\Sha(A/F)[p^n]\to0$ 作为群分裂。有限的 $\Sha[p^\infty]$ 除可除子群部分的初等因子由 Cassels 配对两两出现。可除部分在 $\Sha[p^\infty]$ 中抽象分裂，其 $p^n$-挠只贡献阶 $p^n$ 的因子。写 $r=\operatorname{rank}A(F)$、$d=\operatorname{corank}_{\mathbf Z_p}\Sha(A/F)[p^\infty]$。由抽象分裂，$\mathrm{Sel}_{p^n}$ 是 $A(F)_{\rm tors}/p^n$、有限配对部分的 $p^n$ 挠和 $(\mathbf Z/p^n)^{r+d}$ 的直和。因此低于 $p^n$ 的初等因子自动成双，而阶 $p^n$ 的重数奇偶性就是 $r+d$，即 $\mathrm{Sel}_{p^\infty}(A/F)$ 的余秩奇偶性；后者已经由 R301 的实际模 $p$ 运输、$\Theta$ 的不可约二次关系及上述 Cassels 配对得偶。这里不需任意数域上的 $p$-奇偶猜想。不应将 R1890 深层局部条件在**指定** $\Theta$ 下相等的结果，误认成能通过新奇数重数判别高层的独立途径。[Gillibert–Gillibert, *On the splitting of the Kummer exact sequence*, Remark 1.3(4), 及 §1.3–1.4 对非规范性的说明](https://arxiv.org/pdf/1705.08195)。

## 二、分母下界已使同源高度估计自动成立

令 $j=a/b$ 既约，$b>1$。Zywina 定理 1.5 给每个 $q\mid b$ 满足 $p\mid v_q(b)$ 且 $q\equiv\pm1\pmod p$，因而 $\log b\ge p\log(2p-1)$。稳定 Faltings 高度公式在任一半稳定扩域上计算。各非阿基米德位稳定极小判别式的正规化对数贡献之和是 $\log b$：潜在好的位贡献零，乘法约化的判别式估值为 $-v(j)$，而 $\sum_{v\mid q}e_vf_v=[L:\mathbf Q]$。全部无穷位有相同复模数。Furio–Lombardo 式 (2.4) 的正规化下有
$$
12h_F(E)=\log b-\log\bigl(|\Delta(\tau)|(\operatorname{Im}\tau/\pi)^6\bigr).
$$
在标准基本域上，右侧对数中的函数连续且在尖点趋于零，故有统一上界。于是 $h_F(E)/p\ge\frac1{12}\log(2p-1)-O(1/p)\longrightarrow+\infty$。Furio–Lombardo 定理 4.1(2) 对所有有理曲线的同源估计是 $p<2908(h_F+2\log p+\tfrac32\max(0,\log\operatorname{Im}\tau)+2)$；其大虚部版本把系数换为 $2530$。因此两式在非整候选上都已由分母条件渐近自动满足。它们并不给 $\log b$ 关于 $p$ 的上界。[Zywina, Theorem 1.5](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)；[Furio–Lombardo, Theorem 4.1 and (2.4)](https://arxiv.org/html/2305.17780v2)。

以上只证明原异常假设的必要性质，并核定两个候选检验为何不能提供独立的绝对界。没有删除整或非整 $j$ 的异常素数投影。整支仍须新的跨 $E,p$ 输入；非整支仍缺高度上界或其它全局约束。$p$ 惰性及模 $p$ 局部 Selmer 运输分别沿用旧 R5、R301，不计作新结论。
