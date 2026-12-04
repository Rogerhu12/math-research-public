# R1886：真实 Mordell–Weil 联合分点域、四次域判据及原 Cartan 域的恢复

2026-12-04，Astra-serre-c6b3cebf-20261204。本文把原图同源的相交 Kummer 类落实为真实点，不把抽象 Selmer 元素或剩余矩阵当作点。所有结果覆盖 $p>37$ 的全部非满像分支，包括指数三子群；不使用整 $j$ 假设。

## 1　结论

设非 CM $E/\mathbf Q$ 的 $\rho_{E,p}$ 非满，$p>37$。令 $\epsilon$ 为真非分裂 Cartan 符号，$K$ 为其虚二次域，取 Cartan 代数的非零迹零元 $\Theta$。它是有理同构 $E[p]\simeq E^\epsilon[p]$，并在 $K$ 上成为 $E[p]$ 的非标量自同态。置
$$
 B=(E\times E^\epsilon)/\{(z,\Theta z):z\in E[p]\}.
$$
有以下真实算术构造。

1. 对固定 $K$，有无穷多个线性独立的二次字符 $\chi$，以及实际
$P,Q\in E^\chi(K)/p$，使
$$
         0\ne\kappa(Q)=\Theta_*\kappa(P).
                                                                  \tag{1}
$$
两点模 $p$ 独立。于 $K(E^\chi[p])$ 上，两个单点及其联合的 $p$ 分点域准确都为同一个 $p^2$ 次域。各字符对应的二次域可在 $K$ 上彼此线性无交，并与任意预先给定有限 Galois 扩张无交。去掉二扭后，得到原 $E$ 在无穷多个包含 $K$ 的四次数域上、仍模 $p$ 独立的真实两点，联合分点域同样只有 $p^2$ 次。

2. 对 [R1885](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md) 的一个真实 $C/\mathbf Q$，固定其 Torelli 角色 $\psi$，即 $\operatorname{Jac}C\simeq X^\psi$。有无穷多个四次数域 $F/\mathbf Q$ 及实际
$$
  P\in E^\psi(F)/p,\qquad Q\in E^{\psi\epsilon}(F)/p,\qquad
                     0\ne\Theta_*\kappa(P)=\kappa(Q).
                                                                  \tag{2}
$$
这些 $F$ 可彼此线性无交并避开任意给定有限 Galois 扩张。若 $C$ 有有理点（特别唯一有理双切为超挠切），则可用三次数域。两个单点与联合分点域在共同挠点域上仍准确同一、度数 $p^2$。于 $FK$ 上把两曲线辨为同一 $E^\psi$ 时两点模 $p$ 独立；再至多二次扩张去掉 $\psi$，给原 $E$ 上次数至多 $4[F:\mathbf Q]$ 的点。$\psi$ 固定于所选 $C$，不假设它在整个极化族中相同。

3. 对每个非 CM $E/\mathbf Q$ 和 $p>37$，有完整判据
$$
 \rho_{E,p}\ {\rm surjective}
 \quad\Longleftrightarrow\quad
 \begin{gathered}
 \text{每个四次数域 }F\text{ 及每对在 }E(F)/p\text{ 独立的 }P,Q\\
 [F(E[p],p^{-1}P,p^{-1}Q):F(E[p])]=p^4 .
 \end{gathered}                                                     \tag{3}
$$
若像非满，每个发生此联合缺额的四次域都包含真 $K$，而全部这类域的交准确为 $K$。记号 $p^{-1}P$ 表示全部分点；已添全 $p$ 挠后，添任意一个分点就生成同一域。

此外，在全部有理二次域的合成 $L$ 上，$E$、$X$ 及它们的任何有理二次扭均无非零挠点。故原有理双切的两接触点 $U\ne V$ 给无限阶 $[U-V]$，从而给 $X^{\psi\omega}(\mathbf Q)$ 的无限阶点，$\omega$ 是交换两接触点的二次角色。这不自动使这个指定点的 $p$ 连接类非零。

(3) 是实际点的等价判据；没有给绝对 $p$ 上界。

## 2　已刊像分类及本证所需的统一群界

Le Fourn–Lemos, *Residual Galois representations of elliptic curves with image contained in the normaliser of a nonsplit Cartan*, Algebra & Number Theory15(3) (2021),747–771，Proposition1.4及其证明，给非 CM、$p>37$ 时的全部可能：
$$
 \mathrm{GL}_2(\mathbf F_p),\qquad
 N=C^\times\rtimes\langle s\rangle,\qquad
 G_3=(C^\times)^3\rtimes\langle s\rangle ,
                                                                  \tag{4}
$$
最后一支只可能在 $p\equiv2\bmod3$。这里 $C=\mathbf F_{p^2}$，$s$ 为非平凡域自同构。该文的 $I(1)$ 明确定义于无 CM 曲线，等于 $\{2,3,5,7,11,13,17,37\}$，不漏 $43,67,163$。[作者全文，pp2–3与AppendixB](https://arxiv.org/pdf/2002.02714)。

令 $e=1$ 或3表示实际内 Cartan 指数。原内像包含 $(C^\times)^e$。本证所有二次扭、二次域限制合起来所需的额外指数至多8，故仍有
$$
              [C^\times:H_{\rm inner}]\le 8e\le24<p+1.            \tag{5}
$$
标量子群在 $C^\times$ 的指数恰 $p+1$，所以(5)迫内像包含非标量，其自然二维 $\mathbf F_p$ 表示不可约。所有这些群的阶均素于 $p$。以下图、同源、同调和 Hilbert 论证只需此结论及实际外符号，不需内像为整个 Cartan。

## 3　连接类确实来自两个实际点

在特征零域 $F$，Kummer 单射
$$
 A(F)/pA(F)\hookrightarrow H^1(F,A[p])
$$
将 $P$ 送到选 $pR=P$ 后的 $\sigma R-R$。图同源及其扭的连接类 $c\in H^1(F,E^\psi[p])$，在图包含下为 $(c,\Theta c)$。长正合列使两坐标在 $H^1(F,E^\psi)$ 和 $H^1(F,E^{\psi\epsilon})$ 中为零；乘 $p$ 正合列于是给实际 Mordell–Weil 点实现这两类。

三fold取 $Y=(E^\psi)^2\times E^{\psi\epsilon}$，以及 $Y_2=Y$ 或原 $\Gamma_2$ 的商。最后 $Y_2\to X^\psi$ 的核仍为 $\Gamma_p$ 的像。若其连接类为 $c$，则 $(c,0,\Theta c)$ 在 $H^1(F,Y)$ 的像是 $p$ 挠，且在 $H^1(F,Y_2)$ 消失。后二次商在上同调中的核被2杀，因为 $[2]$ 通过该商分解。两者互素，所以其在 $H^1(F,Y)$ 已为零。故同一实际两点结论也处理 $p\equiv7\bmod8$ 的二图格。

在包含 $K$ 的域上辨 $E^\epsilon=E$，若 $c\ne0$，任何模 $p$ 关系为 $(a+b\Theta)c=0$。因 $\mathbf F_p[\Theta]=\mathbf F_{p^2}$，非零 $(a,b)$ 给可逆算子，矛盾。素于 $p$ 次扩张的限制在 $p$ 挠上同调上单射，由 restriction–corestriction 复合为扩张次数即得；因此后续去二扭不损独立性。

## 4　真符号域上的连通二次特化

[R1863](R1863-original-common-Q-surface-all-polarizations-and-NS-lattice.md) 将 $B_K$ 与原非标量图的共同曲面辨同。运输其一个不可分解主极化，得到真正的 $H/K$、genus2、$J(H)\simeq B_K$。此处 hyperelliptic 强 Torelli 的自同构同构含 $[-1]$，故下降曲线本身有效。正典线性系有维数一、度数二，给
$H\to\mathbf P^1_K$，无需 $H(K)\ne\varnothing$。

写 $\iota$ 为超椭圆 involution，$K_H$ 为正典类。映射
$$
              a:H\to B_K,\qquad U\mapsto[2U-K_H]
$$
在 $K$ 定义，且 $a(\iota U)=-a(U)$。拉回图同源 $\phi:E_K^2\to B_K$ 得
$W=H\times_{B_K}E_K^2$，是度 $p^2$ 的有限 étale 覆盖。

这个覆盖几何连通。嵌入 $\bar K\subset\mathbf C$，图同源对应整同调格的商 $\Gamma_p\simeq(\mathbf Z/p)^2$；$a_*$ 是 Abel 同调同构的两倍，平移常数不影响同调。因此它满射到此商，覆盖单值作用传递。$W$ 光滑，故几何整。

$(U,T)\mapsto(\iota U,-T)$ 给非平凡 involution；其商 $W/\{\pm1\}\to\mathbf P^1_K$ 几何整、度数准确为 $p^2$（总度 $2p^2$ 除二）。不需在分歧点 étale。对任意有限个规定的二次字符 $\chi_i$，各 $H^{\chi_i}\to\mathbf P^1_K$ 为度二几何整覆盖。

Hilbert 不可约性在 $\mathbf P^1_K$ 同时避开这些覆盖的 $K$ 点像、$W/\{\pm1\}$ 的 $K$ 点像及所有分歧点。对所得 $t$，上方 $U$ 的二次置换给非平凡 $\chi$（把平凡字符亦列入被避开者）。于是 $a(U)\in B^\chi(K)$。若它来自 $(E_K^2)^\chi(K)$，则对应 $(U,T)$ 的 involution 轨给 $W/\{\pm1\}$ 上的 $K$ 点，矛盾。故其连接类非零，第3节给(1)。

每一步把规定有限 Galois 域与以前已得二次域的合成中所有二次子域字符都加入有限避开集合。新二次域不在该合成中，故线性无交。反复即得结论1的精确域控制。这只对有理直线使用 Hilbert 不可约性。

## 5　真有理四次曲线的连通特化

对固定 $C/\mathbf Q$，原唯一有理双切给有效有理二次除子 $D$。取
$$
                 a(U)=[2U-D]\in J(C)\simeq X^\psi .
$$
从平面上一个不在 $C$ 的有理点投影给度4的态射 $f:C\to\mathbf P^1$。若 $O\in C(\mathbf Q)$，改取 $a(U)=[U-O]$，以及从 $O$ 投影的无基点线性系 $|\mathcal O_C(1)(-O)|$，度数为3。若唯一有理双切是超挠切，其唯一接触点必有理，故属于此情形。

拉回 $Y_2\to X^\psi$ 得 étale 几何整 $W\to C$、度数 $p^2$；第4节同调证明字面适用，$a_*$ 是 Abel 同构的两倍或一倍。因此 $W\to\mathbf P^1$ 的度数为 $dp^2$，$d=4$ 或3。

给有限 Galois $M/\mathbf Q$，几何整性使 $\mathbf Q(W)M/\mathbf Q(t)$ 的度数为 $dp^2[M:\mathbf Q]$。对其一个本原元施通常 Hilbert 不可约性，先去除分母及判别式，使无分歧特化剩余域仍有全度数。它是 $M$ 与 $W$ 的纤维点域的合成，故后者有度 $dp^2$ 并与 $M$ 线性无交。中间的 $F=\mathbf Q(U)$ 只能度 $d$：它至多度 $d$，而剩余纤维至多 $p^2$，总度已经最大。

在 $F$ 上，$a(U)$ 的提升纤维是单一 $p^2$ 次域，不能有有理提升。第3节遂给(2)的实际点。重复时把已有各 $F$ 的正规闭包加入 $M$，所得 $F$ 彼此线性无交。这里只断言 $F$ 无交，不误称每个新正规闭包也无交。预先把 $K$、各二扭域和原挠点域加进 $M$，即可同时保持本证所需有限像。

## 6　单点与联合分点域的准确度数

两挠点模经 $\Theta$ 有理同构，故有共同分裂域 $T/F$。其群阶素于 $p$；二扭后亦然。由有限群上同调消失，非零 $c$ 限制到 $T$ 后仍非零。此限制是到 $V=E[p]$ 的同态，其像是非零、Galois 稳定的子空间。

这些实际特化中的剩余表示不可约。结论1在 $K$ 上先限制内像，再二扭至多丢一个指数二子群；结论2按第5节选择 $M$ 保持联合有限像。进一步添 $K$、去除 $\psi$ 的总损失也满足(5)。所以该同态的像准确为 $V$。

两点的同态由可逆 $\Theta$ 相乘，核相同。因此它们的两个分点域和合成都同一个、群为 $V$、度数 $p^2$。去除二扭的素于 $p$ 次扩张不会损失此 $p$ 群度数。此处每个单点仍有最大二维平移群；缺额仅在联合四维平移群。这与只控制单点分点域的估计相容。

## 7　所有有理二次域合成上的无挠及指定双切点

令 $L$ 为全部有理二次域的合成。Lemos 的实际循环同源定理说明：若原 $p>37$ 非满，则对任何素数 $r$，$E[r]$ 均为整个 $G_{\mathbf Q}$ 的不可约模，否则有有理 $r$ 同源并迫原像满。

若奇素数 $r$ 有非零 $E(L)[r]$，正规 $G_L$ 的不动子空间非零，因不可约而等于整个 $E[r]$。其作用便通过一个初等交换2群，在奇特征可同时对角化为 $\pm1$，矛盾。$r=2$ 时原像含三循环，也不可能通过初等2群。故 $E(L)_{\rm tors}=0$，所有有理二扭在 $L$ 本身已平凡。

对 $X$，在 $r\nmid2p$ 时原同源将 $X[r]$ 辨为三个椭圆模。$r=p$ 时可选二图不影响 $p$ 挠，实际图商给
$$
 0\longrightarrow Y[p]/\Gamma_p
   \longrightarrow X[p]\longrightarrow\Gamma_p\longrightarrow0 .
$$
在 $L$ 上两端分别为 $V^2,V$，都无不动向量，故中项亦无。$r=2$ 时 R1885 的实际二整格给正规 $C_3$ 固定点自由；在任何初等2商中此三阶群像平凡，故它仍属于 $G_L$ 的像，排除二挠不动向量。因此 $X(L)_{\rm tors}=0$，亦适用于它的二扭。

原有理双切的两接触点域至多二次，所以 $U,V\in C(L)$。若 $U\ne V$，其除子类 $[U-V]$ 非零，否则曲线有度一函数而 genus 为零。故此类无限阶。交换两接触点作用为负号，沿(2)运输到 $X$ 时再乘 $\psi$，正给 $X^{\psi\omega}(\mathbf Q)$ 上无限阶点。这里没有证明该指定点落在图同源像外；HIT 的非零连接类使用第4、5节另选的真实点。

## 8　满像的反向判据及真符号域恢复

若原像为 $\mathrm{GL}_2(\mathbf F_p)$，取 $[F:\mathbf Q]=d<p$，令 $H=\rho(G_F)$。它的指数至多 $d$。对其陪集的置换作用中，每个阶 $p$ 的初等幺矩阵作用平凡，因为 $p\nmid d!$；这些矩阵生成 $\mathrm{SL}_2(\mathbf F_p)$。所以 $H$ 包含此群，$V$ 单纯且 $\operatorname{End}_H V=\mathbf F_p$（与上下初等矩阵交换即得）。

另有 $H^1(H,V)=0$：对中心 $-I$，任意 cocycle $z$ 满足
$$
                   -2z(h)=(h-1)z(-I),
$$
所以为 coboundary。对 $r$ 个模 $p$ 独立的实际点，其联合 Kummer 像 $W\subset V^r$ 是 $H$ 子模。$V^r$ 为半单模；若 $W$ 真小，存在非零 $H$ 映射 $V^r\to V$ 杀它。每个坐标映射都为标量，于是点类的一个非零 $\mathbf F_p$ 组合在全挠点域限制为零。inflation–restriction 与上述 $H^1=0$ 使它在 $F$ 已为零，矛盾。故联合度数为 $p^{2r}$。取 $d=4,r=2$ 得(3)正向；非满分支由结论1的原 $E$ 四次域实际点给反向。

最后在非满分支，若 $3d<p+1$，则 $H\cap C^\times$ 的指数至多 $3d$，必含非标量。若 $K\not\subset F$，$H$ 还含外元。非标量内元使 $V$ 单纯且中心化子落在 $C$；再与外元交换迫中心化子为 $\mathbf F_p$。群阶素于 $p$ 又给 $H^1(H,V)=0$。同一半单模论证使任何独立点组有全联合度数。对 $d=4,\ p>37$ 恒有 $3d<p+1$，所以每个有缺额的四次域必含 $K$。结论1又给彼此在 $K$ 上无交的无穷多个这样的四次域，故它们以及全部缺额四次域的交准确为 $K$。

## 9　输入与未被消去的量词

- 图曲面与实际 $K$ 主极化：R1863；三fold、有理曲线和唯一有理双切：R1885，均在本文指定原 $E$ 上使用。
- 上述 Le Fourn–Lemos 的已刊 Proposition1.4 已足够处理全 $p>37$；不需把指数三排除的新预印本当黑箱。
- P. Lemos, *Some cases of Serre's uniformity problem*, Math. Z.292 (2019),739–762，Theorem1.3：[原刊](https://doi.org/10.1007/s00209-018-2189-8)。
- J.-P. Serre, *Topics in Galois Theory*, §3.4：数域上的 Hilbert 不可约性；所有特化均在 $\mathbf P^1$，不使用 Kummer 曲面自身的 Hilbert 性质。
- D. Lombardo–S. Tronto, *Effective Kummer theory for elliptic curves*, IMRN2022(22),17662起：[原刊](https://academic.oup.com/imrn/article-abstract/2022/22/17662/6354128)。本证仅用它定位单点估计的范围，不从单点满二维反推联合满四维。

没有得到共同于全部 $E,F$ 的联合分点域下界。指定双切点无限阶也未强制其原连接类非零。故本文不作为 Serre 一致性完成证明。
