# R1297：分母赋值公因子的全部变化素因子强制同一 CM 挠表示，且 d=11 的立方分母全排

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

保持 R1285 的五个虚类数一二挠域 $K=\mathbf Q(\sqrt{-d})$、实际全局扭 $F$、固定 CM 曲线 $A=A_d$，以及 $p>37,\ p\equiv1\bmod3$。于是 $d=11,19,43,67,163$，$p$ 在 $K$ 惰性，
$$
 F[2p]\cong A[2p],\qquad N_F=d^2\operatorname{rad}(B),\quad
 \Delta_F=-d^3 B^{2p},\qquad B>1,\quad(B,6dp)=1.
$$
记 $g=\gcd_{\ell\mid B}v_\ell(B)$。则有下列结论。

1. 若 $p>5\,000\,001$，对**所有**素数 $r\mid g$ 同时有 $F[r]\cong A[r]$，并且每个这样的 $r$ 都在 $K$ 惰性。这个阈值与 $r,g,B$ 无关。
2. 在 $d=11$，对原范围内**每一个** $p>37$，实际 $B$ 不是立方。这排除固定幂 $3$ 的该分支，无需枚举权二新形式、模三表示或任何有理点。
3. 在第 1 条的范围令 $P=\prod_{r\mid pg,\ r\ {\rm odd}}r$，各奇素数只计一次。若 $\ell\mid B$ 在 $K$ 惰性，则 $\ell\equiv-1\bmod P$。若它在 $K$ 分裂，固定 $A$ 的某一真实 Frobenius $\pi$ 及其共轭均满足
$$
 \pi\equiv s_\ell\bmod 2P\mathcal O_K,\qquad
 \ell=(s_\ell+Px)^2+dP^2y^2\ \ge(d+1)P^2-2P+1,\quad
 x\equiv y\bmod2,\quad y\ne0,                                 \tag{AP.1}
$$
其中 $s_\ell=\pm1$ 是 $F$ 在 $\ell$ 的同一个乘性扭号。同一 $F$ 在所有 $r\ge5$ 的同构均可选为严格辛；在 $r=3$ 只用实际同构、正规化子商和 Tate 号。

## 1. 每个辅助素数的固定层

R1285 的同一个 $F$ 非 CM，仍有原 $p$ 异常。Lemos 的有理循环同源定理反向给出 $F$ 不具有任何非平凡有理素数次数同源。所以 $F[r]$ 对每个素数 $r$ 在 $\mathbf F_r$ 上不可约。对奇 $r$，这还给绝对不可约：一个二维不可约但非绝对不可约的有限域表示在二次剩余域上分裂为共轭的两个一次特征，像嵌入 $\mathbf F_{r^2}^\times$；但复共轭有两个相异的 $\mathbf F_r$ 特征值 $1,-1$，这样的矩阵不在该域的乘法群。$r=2$ 的同构及 $2$ 惰性早由 R1285 给出；$r=p$ 也已由同篇给出，下文可直接略过这两个已知指标。[Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1，作者稿第2页](https://arxiv.org/pdf/1702.01985#page=2)

固定任意奇 $r\mid g$、$r\ne p$。用 Ribet 降层的椭圆曲线版本：对模的 $E/\mathbf Q$、$r\ge3$、$E[r]$ 不可约，模 $r$ 系来自权二、平凡 Nebentypus、层
$$
 N_r=N_E/\prod_{\ell\parallel N_E,\ r\mid v_\ell(\Delta_E^{\min})}\ell
$$
的本征形式。此处 $F$ 模，所有 $\ell\mid B$ 在 $N_F$ 中恰一次，$r\mid 2p\,v_\ell B$；$d$ 在 $N_F$ 中两次。因此 $N_r=d^2$，包括 $r=3$ 和 $r=d$。当 $r=d$，层中的 $d^2$ 原样保留，不在乘积内。当 $r\mid B$ 时 $F$ 在残余特征 $r$ 真为乘性约化；因 $r\mid v_r(\Delta_F)$，当地 Tate 参数模 $r$ 次幂由一个单位表示，给有限平坦 $r$ 挠模型，无分歧二次扭同样有限平坦。这正是上述公式在 $\ell=r\parallel N_F$ 移除此因子的条件；$r\nmid dB$ 时 $F$ 在 $r$ 本来好。所用降层原陈述见 [Bennett–Mihăilescu–Siksek, *The Generalized Fermat Equation*, Theorem 8、(25)，作者稿第20页](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20)，另见 [Darmon–Diamond–Taylor, *Fermat's Last Theorem*, Proposition 2.12(d)，乘性曲线的 Tate 有限平坦判据](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)。

取给出此模系的某个正规化本原新形式 $f$，原层 $M\mid d^2$，及其系数域中的 $\lambda\mid r$；这是将该层的本征系取其新形式代表。设 $a$ 为固定 $A$ 对应的层 $d^2$ 首一新形式。在 $q\nmid rN_F$ 时有
$$
                     a_q(f)\equiv a_q(F)\pmod\lambda.           \tag{AP.2}
$$

## 2. 同层清除 d，全部辅助特征的有限检测

对 $f$ 及 $a$ 各消去其在 $d$ 的 Euler 因子，记为 $f_0,a_0$；在 $d\mid n$ 时所得系数全为零，$(d,n)=1$ 时为原系数。对平凡 Nebentypus 的新形式，若 $d^2\mid M$ 则 $a_d(f)=0$、逆 Euler 因子为一，若 $d\parallel M$ 则为 $1-a_d(f)X$，若 $d\nmid M$ 则为 $1-a_d(f)X+dX^2$。令 $V_d f(z)=f(dz)$，以 $X=V_d$ 作用上述多项式。所需 $d$ 层指数分别至多 $2,1+1,0+2$，故 $h=f_0-a_0$ 是 $\Gamma_0(d^2)$ 的权二尖形式，所有系数为代数整数。Euler 展开逐幂给出所述消去，而不比较原 $d$ 处的好素数迹。[Atkin–Lehner, *Hecke operators on* $\Gamma_0(m)$, Theorem 3；原定理陈述亦见 Chow–Ghitza, Theorem 4.2](https://wrap.warwick.ac.uk/id/eprint/125497/7/WRAP-distinguishing-newforms-Chow-2014.pdf)

记 $J_d=d(d+1)$、$b_d=J_d/6$；$J_d$ 为该层指数。置 $b=4456$，则全五个 $d$ 均有 $b_d<b$。若 $r>b_d$，直接对 $h$ 用权二 Sturm 界 $b_d$；需要检测的 $n\le b_d$ 全部素于 $r$。若 $3\le r\le b_d$，取
$$
 w=4,\ H=E_4\quad(r=3),\qquad
 w=r-1,\ H=E_{r-1}\quad(r\ge5).
$$
$H\equiv1\bmod r$：在三处由 $E_4=1+240\sum\sigma_3(n)q^n$，在其余处由正规化 Eisenstein 系数 $-2w/B_w$ 和 von Staudt–Clausen。特别 $H$ 在 $r$ 整、$\Theta H\equiv0$，$\Theta=q\,d/dq$。一阶 Rankin–Cohen 括号
$$
       G=wH\Theta h-2h\Theta H,\qquad G\equiv w\Theta h\pmod\lambda
$$
是同层的经典权 $w+4$ 尖形式，$w$ 模 $r$ 为单位。两导数的非模项在括号中抵消，它的 $q$ 系数在 $\lambda$ 整；必要时乘 $\lambda$ 处为单位的有理整数清除其它分母。这里先在特征零构造，再在无穷 cusp 取约化，故亦允许 $r=d$。对 $G$ 应用 Sturm 只需 $n\le(w+4)J_d/12$。所有 $r\mid n$ 的项模 $\lambda$ 本已为零。[Zagier, *Modular forms and differential operators*, §1](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF02830874/fulltext.pdf)；[Sturm, *On the congruence of modular forms*, Theorem 1](https://page-one.springer.com/pdf/preview/10.1007/BFb0072985)。

在第二种情形 $w+4=8$ 或 $r+3$。两种检测的全部指标都不超过
$$
                      Q=b(b+3)/2<10^7.                          \tag{AP.3}
$$
若原 $p>5\,000\,001$，有 $Q<2p-1$、$4\sqrt Q<p$。每个 $q\le Q$ 不在分母支撑（R2 给每个分母素数至少 $2p-1$）。对 $q\ne d,p$，$F,A$ 都好、原 $p$ 同构给其整数迹模 $p$ 相等，而 Hasse 界使差的绝对值至多 $4\sqrt Q<p$，故迹相等。若 $q=p\le Q$，R1285 给两者在 $\mathbf Q_p$ 均好超奇，故两整数迹都为零。于是对检测窗内每个 $q\nmid rd$，(AP.2) 给 $a_q(f)\equiv a_q(a)\bmod\lambda$。这里没有将 $r$ 自身作为 (AP.2) 的好素数。

对 $n\le Q$、$r\nmid n$，若 $d\mid n$ 则 $a_n(h)=0$ 已付；否则对每个 $q^e\Vert n$，两原形式有同一权二、同一平凡角色递推 $a_{q^j}=a_q a_{q^{j-1}}-q a_{q^{j-2}}$，首两项 $1,a_q$ 一致模 $\lambda$。互素乘性给 $a_n(h)\equiv0$。这恰付清直接 Sturm 或括号 Sturm 的全部指标。在第一种情形得到 $h\equiv0$；第二种得到 $\Theta h\equiv0$，故全部 $r\nmid n$ 的 $a_n(h)$ 也为零。特别 $f,a$ 在每个 $q\nmid rd$ 有相同的迹模 $\lambda$。

由 Chebotarev 与 Brauer–Nesbitt（特征多项式的行列式同为模 $r$ 圆分特征），$F[r]$ 与 $A[r]$ 的绝对半单化同构。$F[r]$ 已绝对不可约，故 $A[r]$ 也绝对不可约，实得两个原表示同构。这个同构可下降到 $\mathbf F_r$：互换算子空间由 $\mathbf F_r$ 上线性方程定义，扩域后一维，故本域上一维，非零互换算子由不可约性是同构。

## 3. 惰性、共同标记与分母

若 $r=d$，$[\sqrt{-d}]$ 在 $A$ 上的核是阶 $d$ 的有理稳定线（共轭只改该自同态的符号），与不可约性矛盾。若 $r$ 在 $K$ 分裂，$A[r]$ 的两条 CM 特征线构成有理稳定的无序对，所以 $F[r]$ 的像包含在分裂 Cartan 正规化子；Lemos 的分裂正规化子定理随即强制原 $p>37$ 满射，矛盾。注意 $r=p$ 已由 R1285 知道惰性，无需在相同素数上重复这个推断。因此所有 $r\mid g$ 惰性。[Lemos, *Some cases of Serre's uniformity problem*, Theorem 1.4，印刷第740页](https://link.springer.com/article/10.1007/s00209-018-2189-8)

对惰性奇 $r$，$A[r]$ 为 $\mathcal O_K/r$ 上秩一模；$G_{\mathbf Q}$ 在此环的半线性作用准确给出 $K/\mathbf Q$ 的角色，非平凡共轭在剩余环上也是非平凡。因而 $F[r]$ 可置于同一商特征的非分裂 Cartan 正规化子。$r\ge5$ 时 R2 排除 $r$ 自为分母；$r=3$ 原来便不整除 $B$。在任一分母 $\ell$，Tate 模型的 Frobenius 在 $F[r]$ 有特征值 $s_\ell$、$s_\ell\ell$。正规化子阶 $2(r^2-1)$ 素于 $r$。当 $\ell$ 在 $K$ 分裂，矩阵属于非分裂 Cartan、又有有理特征值，故为标量 $s_\ell I$ 且 $\ell\equiv1\bmod r$。当 $\ell$ 惰性，矩阵在 Cartan 外，迹零给 $\ell\equiv-1\bmod r$。这些论证在 $r=3$ 仍成立，也在原 $p$ 成立。

分裂 $\ell$ 处 $A$ 的普通 CM Frobenius $\pi$ 在每个奇 $r\mid P$ 均为同一 $s_\ell$，因为这些同构比较的是同一个 $F$ 的乘性扭，在 $A[2]$ 上由 R1285 为 $I$。中国剩余定理得 $\pi=s_\ell+2P\xi$，写 $\xi=(x+y\sqrt{-d})/2$ 即给 (AP.1) 的等式。另一 Frobenius 为其共轭。$y=0$ 会使素数 $\ell$ 为整数平方；$y$ 奇则 $|s_\ell+Px|\ge P-1$，$y$ 偶非零则虚部平方至少 $4dP^2$，故得下界。惰性处逐 $r$ 合并即给负号同余。

若 $r\ge5$，在 $d$ 的两个曲线的好约化 defect 都为四、$d\equiv3\bmod4$，最小判别式赋值同为三、单位部分之比 $B^{2p}$ 为平方。Freitas–Kraus Theorem 5 的两个指标均零，且只允许一种同构型，故实际全局同构可由 $\mathbf F_r$ 标量校为严格辛。可在这些不同素数及 $2$ 上以 CRT 同时取严格辛标记。该定理原假设 $r\ge5$，故本文没有从它给 $r=3$ 指定乘子。[Freitas–Kraus, Theorem 5，作者稿第15页](https://arxiv.org/pdf/1607.01218#page=15)

## 4. d=11，无须大 p 阈值即可排除所有立方 B

若 $3\mid g$，第 1 节对 $r=3$ 给层 $121$ 的权二系。第 2 节用 $E_4$ 的权八括号，只需指标至 $8\cdot 11\cdot12/12=88$。原 $p>37,\ p\equiv1\bmod3$ 中，小于 $47$ 的唯一可能是 $43$。当 $p\ge47$ 时 $2p-1>88$。当 $p=43$ 时，至 $88$ 的分母素数必须为 $2p-1=85$ 或 $2p+1=87$，两者均为合数（奇分母 $\ell$ 的 $\ell\pm1$ 是 $p$ 的正偶倍数）。因此全部情形 $q\le88$ 都不是分母，且 $4\sqrt{88}<38<p$。可能的 $q=p$ 仍用好超奇的整数迹零。上一节的递推、Sturm、绝对不可约比较遂给实际 $F[3]\cong A_{11}[3]$，在全部原 $p$ 上成立。因为 $-11\equiv1\bmod3$，$3$ 在 $K$ 分裂，Lemos Theorem 1.4 排出原异常，矛盾。

本篇对全体变化的 $r$ 给一个共同阈值；不依赖 $B$ 事先是某一个指定次数的幂。本文仍允许 $g=1$，也未排除任意大的惰性辅助指标。内部来源为 [R2](R2-exact-tate-local-criterion.md)、[R1285](R1285-original-fixed-Heegner-full-symplectic-two-p-model-and-Tate-norm.md) 及 [R1295](R1295-original-weight-one-Sturm-and-nearly-linear-two-division-discriminant.md)。本文未运行数学程序。
