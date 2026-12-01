# R1727　原 CM 核线商的完整水平周期零点、物理微分范数与指定整 Abel 行的一次返回

2026-12-01。会话：Astra-serre-24b8836b-20261126。全文纸证，主要目标未解决。

沿 R1486、R1516、R1682、R1693、R1699、R1721、R1725。明确保持 R1699 的 $p=6k-1\equiv11\pmod {12}$、$p>37$ 分支，写 $q=p+1=3a=6k,\ n=k-1,\ m=3k-1$。$q$ 在本文指核线数。$X=v^3,\ b^3=1-X,\ b(0)=1$，$f(v)=F(X),\ g(v)=vG(X)$ 取 R1725 的**完整特征零**正规解，其中
$F={}_2F_1(1/6,1/6;2/3;X)$、$G={}_2F_1(1/2,1/2;4/3;X)$，$w_C^q=p$ 是原标记的全部 $p+1$ 条线参数，$\lambda_C$ 是实际物理微分乘子，$c=\rho^2\bar h_1,\ c^3=-A_1^3$。工作于含这些标记和外系数的足够大未分歧整数环 $W$；所有有限测试均在有限扩张已定义。

## 1. 同一 $p$ 商的两个真实水平线

在 $\epsilon=-1$ 靶盘，R1486.(10–11) 在中心值规范的水平基中给相对微分的两坐标 $(f,-g/2)$。$\epsilon=+1$ 靶盘与其有相同 $v,L$、相反 $M$，整同构 $(x,y)\mapsto(-x,iy)$，$i^2=-1$，将 $\omega,\eta=x\omega$ 的规范分别乘 $i,-i$。故在此盘两坐标为 $(f,+g/2)$。这两个系数前的常数只在下文归入同一个经定标的等式，零点绝不受影响。相应 Wronskian 为 $f g'-g f'=b^{-2}$，既由原标量方程的 Abel 恒等式及零端初值推出，也就是 R1672 的 $d(g/f)/dv$。两个 Gauss 级数均在 $|v|<1$ 收敛：各 $p^h$ 层的升阶乘赋值为 $\lfloor j/p^h\rfloor$ 加至多一，非底层仅有 $O(\log j)$ 层，故其系数赋值下界为 $-O(\log j)$。水平基的行列式由同一个非零 Wronskian 控制，因而在此盘一致平凡化有理联络。

原闭相对 Frobenius 合短式同构（R1682 §1、R1721 §1）给高度一的闭准同源。其前后的 CM 三次自同构，均按 $x\mapsto\zeta_3 x,\ y\mapsto y$ 取几何坐标，分别在 $\omega,\eta$ 上作用为 $\zeta_3,\zeta_3^2$。闭相对 Frobenius 把该 $\zeta_3$ 变到 $\zeta_3^p=\zeta_3^{-1}$；后合的短式缩放与此三次群交换。故在两 CM 中心识别的等晶体中，闭同源交换两个不同本征线。源 CM 的 Hodge 线是 $\omega$ 那一条；对任一实际提升 $\phi_C$，靶 Hodge 线在水平识别后必落另一条本征线。这里用 Gross–Hopkins Prop.23.11（以及 (23.10) 的高度二 Frobenius 矩阵）：实际同源提升的两个周期点由其闭准同源作用相接。其周期点的定义是在水平平凡化的普遍向量扩张 Lie 上取到 Lie 线的商，取对偶即 Hodge 微分线。对本好超奇椭圆曲线，$p$-可除群全连通，用同一 Serre–Tate 形变/普遍向量扩张的 de Rham 实现，正是 R1486 的 Gauss–Manin 水平 Hodge 线。也可同时对偶两个本征线说明上述交换。原具体 $\rho$ 影响不同本征线间的比例，无权改变两线；本段不认未标记的同 $j$ 之任意另一靶。因此
$$
                             F(v_C^3)=0                              \tag{1}
$$
在特征零逐条成立。R1725 的 $F_{<a}$ 在这些点为单位；不得用 (1) 将 R1725 的短权置零。

[Gross–Hopkins, *Equivariant vector bundles on the Lubin–Tate moduli space*, (23.10), Prop.23.11](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf)；[Hopkins–Gross, *The rigid analytic period mapping*, Th.1 及其后水平向量扩张的构造](https://arxiv.org/pdf/math/9401220)。

## 2. 收敛圆盘、全分解及未分歧定常

设 $F_j=[X^j]F$。在第 $p^h$ 层，$2\#\{1+6i=0\bmod p^h:0\le i<j\}-\#\{2+3i=0\bmod p^h:0\le i<j\}-\lfloor j/p^h\rfloor\ge-1$。因而 $v_p(F_j)\ge-\lfloor\log_p(6j+4)\rfloor$，并未断言总分母只含一个 $p$。$1\le j<a$ 的 $F_j$ 整，而 $j=a$ 的分母首次逢 $p$、分子尚未逢 $p$，故 $v_p(F_a)=-1$。$a<j<p$ 时只有首层可亏且 $j/a>1$；$j\ge p$ 时 $3j/(p+1)>\log_p(6j+4)$，可先验 $j=p$ 再比导数。故 $F(v^3)$ 在 $|v|\le |p|^{1/q}$ 的缩放 Tate 环中，只有 $v^0,v^q$ 两槽达到范数一。R1725.(2) 给 $v_C/w_C\equiv c^{-1}$ 于最大理想，故 $q$ 个 $v_C$ 在缩放圆盘的约化互异。(1) 已列全此闭盘的零点并且各简单；直接用 Weierstrass 次数 $q$，或用 Wronskian 排重根后按 Gauss 次数计点。

置
$$
 A(X)=\sum_{j<a}F_j X^j,\qquad B(X)=p\{F(X)-A(X)\}/X^a,\quad B_0=pF_a .
$$
$A$ 与 $B/B_0$ 在上述缩放 Tate 环均为常项一加上范数严格小于一的一项；这是刚证的加权界，不要求 $B\in W[[X]]$。由任一 (1) 的最低两槽与 $v_C/w_C\equiv c^{-1}$，$-B_0\equiv c^{q}=A_1^2\bmod p$。取 $c^\sharp\in W^\times$ 为满足 $(c^\sharp)^q=-B_0$ 且 $\bar c^\sharp=c$ 的唯一根。由于 $q$ 为单位，下面的 $1/q$ 次幂在该 Tate 环中取唯一的一加小量分支：
$$
 w^\sharp(v)=c^\sharp v\left(\frac{B(v^3)}{B_0A(v^3)}\right)^{1/q},
 \quad f(v)=A(v^3)(1-w^\sharp(v)^q/p),\quad
 w^\sharp(v_C)= w_C.                                                  \tag{2}
$$
最后等号因为两侧 $q$ 次幂均为 $p$ 且相除约为一，而其它 $q$ 次根约化均不同。缩放变量 $v=w_1 u,\ w_1^q=p$ 后，$w^\sharp(w_1u)/(c^\sharp w_1)$ 为 $u$ 加系数范数严格小于一的误差；用该误差作压缩迭代可得闭盘解析逆。式 (2) 保留 $F$ 自 $X^a$ 开始的全部真实负赋值系数；其单位根并非从任意同首项的升参数挑取。

在 R1516 同一节点的刚性开环带 $xy=p$ 上，源、靶两个 good 参数均在自身的开圆盘。两个水平基中的实际同源矩阵水平，故其系数是环带上的常数（Laurent 级数导数为零且特征零）。对于所有源中心分支，(1) 及第二个水平坐标等于同一非零常数乘 $g(v_C)$ 给同一个 $K\ne0$ 使 $\lambda_C=K g(v_C)$。Wronskian 和 (2) 进一步给
$$
 g(v_C)=-\frac1{b_C^2 f'(v_C)}
     =\frac{w_C}{q b_C^2 A(v_C^3)(w^\sharp)'(v_C)} .                 \tag{3}
$$
特别由 (2–3)，$g(v_C)/w_C\equiv1/c$，$K\equiv-c/\rho$。原微分的整单位 $K$ 亦可全定：在带实际规范微分的源曲线上，遍取 $q$ 个子群，规范商微分使其拉回为源微分。判别式分布给各商判别式的乘积为 $p^{12}\Delta_s^{p+1}$。确实这是同权的整特征零模形式等式，在 Tate 尖 $\mu_p$ 商贡献 $p^{12}\Delta(Q^p)$，其余给 $\prod_{j=0}^{p-1}\Delta(\zeta_p^j Q^{1/p})$；按 $n$ 是否整除于 $p$ 分开 Euler 积，恰有 $\Delta(Q^p)\prod_j\Delta(\zeta_p^j Q^{1/p})=\Delta(Q)^{p+1}$。两侧在模曲线上的同权恒等由 $Q$ 展开成立，亦可直接在复格上再作代数延拓。各物理源和靶的 $\Delta=-432$ 相同，故 $(\prod_C\lambda_C)^{12}=p^{12}$。又 $\prod_C w_C=-p$、$12\mid q$，(1721.3) 给 $\prod_C\lambda_C/p\equiv-1$，锁准该十二次根。于是
$$
              \prod_C\lambda_C=-p,\qquad K^q=-p/\prod_C g(v_C),
                       \qquad\bar K=-c/\rho .                         \tag{4}
$$
这条规范对全部商共同使用。此处的 $K$ 不是 R1699 的 $\widehat K_\diamond$。

## 3. 原两整 CM 行的 tame 迹及准确返回项

令 $x_C=v_C^3$，为免与 (1721.2) 的 Vélu 横坐标混同，此处小写 $x_C$ 仅为基参数值。因 $w^\sharp$ 是 $v$ 乘 $v^3$ 的函数，$q$ 个 $v_C$ 遇 $\mu_3$ 恰成三元轨。各 $x_C$ 取一项共 $a$ 个，均为估值 $1/a$ 的共轭。其极小多项式
$$
 M(X)=\prod_{C/\mu_3}(X-x_C)=X^a+p L(X)\in W[X]
$$
是 Eisenstein，$\deg L<a$，所取 $x_*$ 生成的整数环为 $W[x_*]$。于 $M(x_*)=F(x_*)=0$ 对照得 $L(x_*)=A(x_*)/B(x_*)$。对 $0\le j<a$ 有
$$
 \overline{pF_{a+j}}=\bar B_0\,\frac{(1/2)_j^2}{j!(4/3)_j}.
$$
因 $a\equiv1/3$，在 $F_{a+j}/F_a$ 的两重移位分母上均无 $p$。且 $j\ge a$ 时 $v_p(pF_{a+j})+j/a\ge1$：当 $a+j<p$ 用首层界；$a+j\ge p$ 用上节对 $3(a+j)/(p+1)$ 的界，具体在 $a+j< p^2/6-1$ 仍至多亏一层，其后线性项超过对数至少一（从该端点比导数）。故在 $W[x_*]/p\simeq\mathbf k[X]/X^a$，$B$ 的全部其后项都消去，给
$$
                   \bar L(X)=-A_1^{-2}[F(X)/G(X)]_{<a}.              \tag{5}
$$

现在取 R1699.(2),(4),(12) 的 $C_\pm(B)$，$\deg C_+\le m,\ \deg C_-\le m-1$。对 $D(X)$ 记 $\mathfrak j_\pm(D)$ 为 (1699.12) 的字面整常数项，其中被测 $C(1-X)$ 换成 $D(X)$；两种 $\widehat\Psi,\ b^{-2}$ 或 $1$、$\mathcal A(b)^{-2}$、$12d_T^{\mathsf K}$ 和原 $\hat y$ 均依该式。其最高读数为 $X^n$，$n<a$。取 $D=C_\pm(1-X)$ 的任意同系数整提升，写 $D=M Q+R,\deg R<a$。则
$$
 \begin{split}
 \mathcal J_\pm={}&
 \operatorname{Tr}_{W[x_*]/W}
 \left\{\frac{D(x_*)}{M'(x_*)}\,
      \mathfrak j_\pm\!\left(\frac{M(X)}{X-x_*}\right)\right\}\\
 &\quad+p\,\overline{\mathfrak j}_\pm\!
         \left(\bar L\,\frac{\bar D-[\bar D]_{<a}}{X^a}\right)
                  \pmod{p^2}.                                      \tag{6}
 \end{split}
$$
第一行只在整个域迹下称整；将 $\mathfrak j$ 对外系数线性延伸。证明是 $R(X)=\sum_{C/\mu_3}D(x_C)M(X)/((X-x_C)M'(x_C))$ 的逐系数 Lagrange 公式。$X^aQ$ 的全部项超出原窗；$pLQ$ 化到模 $p^2$ 时 $\bar Q$ 是 (6) 所写，正、负次数分别至多 $n,n-1$。因多项式商根为 tame 整基，或直接由同一插值读各幂、$M'$ 的逆不同理想，$D(x_*)$ 在 $p^2W[x_*]$ 内改变不会改第一行模 $p^2$。这里 (5) 的一次返回有确定符号；它不因 $D$ 只在短窗被测试而可删除。

在 (1699.5),(17–20) 的同一深 whole 支，将 (6) 的两**整个**标量分别代 $J_{\rm CM},L_{\rm CM}/L_\circ$，仍只对 $\widehat K_\diamond(\hat x_+\mathcal J_++\hat x_-\mathcal J_-)-p\widehat{x_+G_{\star,+}+x_-G_{\star,-}}$ 在原共同根处合计除 $p$。于是已经读到 R1699 的同一指定本位向量，不是将其映成另一随机单位。原 $G_\star$、导数相消及两导皆零的替代行都不变。(6) 可用 $C_\pm$ 的真实清分母整提升。特别若要把正列直接换成特征零 $F_{\mathsf K}$ 的原整分子 $P_{\mathsf K}$，必须把 $P_{\mathsf K}-D_{\rm Has} C_+$ 的整余项一起除以 $D_{\rm Has}=(BX)^{4k-1}\widehat P(B)^{2p-1}$。在本环 $v_p(D_{\rm Has}(1-x_*))=(4k-1)/a>1$；知道分子差有 $p^2$ 因子并不足以在单个节点上删除此商。另一整列同理。原指定 $u_d$ 或两行的楔积单位性尚未由 (6) 推出。

## 4. 完整复核及原范围

冻结稿 bfd821f1c01e3ab4b111e87aa6f2b189ae2293ce 已由 O2 全文独审，root 逐式终核。root 亲读 Gross–Hopkins 的 (23.10)、Proposition 23.11，以及 BAMS 原稿 Theorem 1 和普遍向量扩张的水平构造；另回读 R1486.(10–11)、R1699.(1),(12–14) 的实际框和整行。

逐项核验了两次加权系数界、$w^\sharp$ 的同根标号、Wronskian 的负号、Tate 尖全部 $p+1$ 个规范商的判别式积，以及 $M$ 的整幂基与逆不同理想。$12\mid p+1$ 是当前原分支的明确条件。式 (6) 的 $pLQ$ 返回来自完整 Euclidean 除法，不能因测试只取低系数而删掉。整分子在真根处被高赋值分母放大时，仍须整体保留其误差。未运行数学程序或扩扫已登记窗口。
