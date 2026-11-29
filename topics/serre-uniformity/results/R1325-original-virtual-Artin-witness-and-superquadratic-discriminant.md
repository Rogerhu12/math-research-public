# R1325：用原二挠与四挠的虚角色检测小素数及超二次判别式界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 异常，$K$ 是原非分裂 Cartan 正规化子商域，$\chi$ 是其二次特征。$H=\mathbf Q(E[2])$，$k$ 是其二挠符号域，$D=|\operatorname{disc} k|$（若 $k=\mathbf Q$ 则 $D=1$）。置
$$
           U=\prod_{\substack{\ell\ge5,\ v_\ell(j)>0\\
                               3\nmid v_\ell(j)}}\ell.
$$
存在绝对常数 $\eta>0$，使下述结论成立。

* 若 $p\equiv1\bmod3$ 且 $k\ne K$，则对全部 $j$ 有 $D\gg p^{12/5+\eta}$。包含原来的实镜像 $K=k*\mathbf Q(i)$。同一界也适用于任意 $p>37$、$k$ 二次且异于 $K$、$U=1$ 的情形。
* 对全部 $p>37$、$k$ 二次且异于 $K$，更一般有
  $$
       p^2\ll_\epsilon D^{5/6-2\delta+\epsilon}
                        U^{1-4\delta+\epsilon}                     \tag{VL.1}
  $$
  对任意 $\epsilon>0$ 成立，其中 $\delta>0$ 是一个绝对常数。若 $k=\mathbf Q$，则 $U\gg_\epsilon p^{6-\epsilon}$；$U=1$ 时这条平凡二挠符号支对每个 $p>37$ 都排除。
* 若 $k=K$、整 $j$、原模四像满，且 $p\equiv1\bmod3$ 或 $U=1$，则有 $D\gg_\epsilon p^{2-\epsilon}$。这里不要求 $K_3=K$、$D$ 奇或任何二进参数条件。

这些强度使用无条件但允许无效常数的 Brauer–Siegel 下界。第一项凭原 $H$ 的真实三轮换自动避开全部 Tate 约化；第三项只对整 $j$ 提出强度。

## 1. 有共同导子控制的一对四维表示

Lemos 排除原曲线的有理二同源，故 $H$ 在三个非零二挠点上传递，其群为 $S_3$ 或 $C_3$。先设 $k$ 二次且异于 $K$，于是群为 $S_3$，令 $s$ 为符号特征，$\tau$ 为其标准二维复表示。$H\cap K=\mathbf Q$，因为 $S_3$ 的唯一二次子域即 $k$。考虑 $HK$ 上的真实表示
$$
      V_+=1\oplus s\oplus(\tau\otimes\chi),\qquad
      V_-=\chi\oplus s\chi\oplus\tau.
$$
其虚迹为 $(1-\chi)(1+s-\operatorname{tr}\tau)$。在 $S_3$ 的恒等、换位、三轮换上，第二因子分别为 $0,0,3$。因此它只在 $\chi=-1$ 且 $H$ 分量为三轮换时非零。每个不满足这个条件的群元的**所有正幂**也不满足：$\chi=1$ 的幂仍为正，另两种置换的幂不可能成为三轮换。于是对每个未分歧素数，不满足条件时两个表示的**整个**逆 Euler 多项式相等；可用所有幂的迹展开 $\log\det(1-Xg)$。这一步保证下文比较 Dirichlet 系数时所有素数幂都有效。

在 $q\ge5$，若 $E$ 潜在好，其稳定化分歧指数为 $12/\gcd(12,v_q\Delta_{\min})$。可在最大未分歧底上以短式缩放得此式：最小好模型的判别式应为单位，迫 $12\mid e v_q\Delta$；添具有赋值 $v_q\Delta/12$ 的缩放因子后，潜在好给 $3v_q c_4,\ 2v_q c_6\ge v_q\Delta$，故给出整好短式。因 $q\ge5$，这里的温和指数与二进 Tate 模看到的有限惯性阶相同。若惯性含三因子，则 $3\nmid v_q\Delta$，即 $3\nmid v_q(j)$，此时 $v_q(j)>0$，故 $q\mid U$。潜在乘法时二挠惯性只可能是恒等或换位。因而在 $q\ge5$，二挠惯性仅可能为平凡、换位群、三轮换群，后两者不相交。换位情形恰为 $q\mid D$，三轮换情形只可在 $U$ 中。若 $p\equiv1\bmod3$，R1271 给 $H/k$ 在一切奇素位未分歧，故不需保留 $U$ 因子。R1318 给 $K$ 的奇分歧全部整除 $D$，且 $p$ 在 $K$ 惰性未分歧。

在 $q\ge5,\ q\mid D$，$\tau$ 的惯性特征值为 $1,-1$，乘当地二次 $\chi$ 后仍为这两个值；两者导子指数均一。$s$ 分歧；$\chi,s\chi$ 在该处恰一条分歧，另一条未分歧，来自真实的温和二次惯性。三轮换惯性处 $\tau,\tau\chi$ 的导子指数均二，三条一次特征都未分歧。因此记 $Q(\rho)$ 为有理 Artin 导子，有
$$
       Q(s)=D,\quad Q(\chi)Q(s\chi)\ll D,\qquad
       Q(\tau),Q(\tau\chi)\ll D U^2.                              \tag{VL.2}
$$
二、三的因子绝对有界：所有表示在次数至多十二的正常域中，固定素数处的不同指数由局部 Eisenstein 导数界 $e-1+e v_q(e)$ 控制，经导子判别式公式单个不可约导子也受统一常数控制。全局同理 $|\Delta_{HK}|\ll (DU)^C$ 对绝对 $C$；奇处亦可直接用温和性和固定次数。在 $p\equiv1\bmod3$ 的估计中以下各处可以 $U=1$ 作界，含 (VL.2) 对应的正常域判别式及删去的真实坏素集。

## 2. 正常域残数与删 Euler 因子的代价

$\tau=\operatorname{Ind}_{G_k}^{G_\mathbf Q}\theta$，$\theta$ 是 $H/k$ 的三阶特征；$\tau\chi$ 由 $\theta\chi|_{G_k}$ 诱导。两特征各异于自己的共轭，故两表示均不可约。两者的 Artin $L$ 函数就是相应数域上一维的 Hecke $L$ 函数，且由经典二次扩张的自守诱导（Hecke 的二面体形式）给 $\mathbf Q$ 上的尖 $\mathrm{GL}_2$ 表示，所有无穷型都取自这个固定有限群，不要求实二次时为全纯权一。$L(s,V_+)$ 的极只有 $1$ 处一个简单极，$L(s,V_-)$ 整。此段及以下用 $z$ 作 $L$ 函数自变量，以便与符号 $s$ 区别。

写 $M=HK$。由于 $\operatorname{Gal}(M/\mathbf Q)=S_3\times C_2$，有
$$
 \zeta_M(z)=\zeta(z)L(z,s)L(z,\chi)L(z,s\chi)
                     L(z,\tau)^2 L(z,\tau\chi)^2 .                 \tag{VL.3}
$$
所有非平凡因子整且在 $1$ 非零，后者也由左边的简单非零残数直接推出。次数固定的正常数域适用经典 Brauer–Siegel 定理：$\log(h_M R_M)/\log\sqrt{|\Delta_M|}\to1$，类数公式及次数、单位根数有界给 $\operatorname{Res}_{z=1}\zeta_M(z)\gg_\epsilon |\Delta_M|^{-\epsilon}$。有界判别式部分由 Hermite 有限性吸收。参见 [Louboutin, Simple proofs of the Siegel–Tatuzawa and Brauer–Siegel theorems, Theorem 5 及其证明 (2007)](https://www.impan.pl/shop/en/publication/transaction/download/product/86863#page=5)；这里只对实际正常域应用。因上述每个非平凡因子在 $1$ 都有固定次数的 $O_\epsilon((DU)^\epsilon)$ 上界（Euler 乘积在 $1+\alpha$ 绝对有界，函数方程与 Phragmén–Lindelöf 以任意小固定 $\alpha$ 给 $Q^\epsilon$），(VL.3) 逐因子给下界。特别
$$
             |\operatorname{Res}_{z=1}L(z,V_+)|\gg_\epsilon (DU)^{-\epsilon}.
$$
此论证不对虚表示直接套类数公式。以下的复数残数亦只需绝对值。

删去 $S$ 中全部 Euler 因子，取 $S=\{2,3\}$ 并入两表示的实际奇分歧素数。故 $\prod_{q\in S}q\ll DU$；$p\equiv1\bmod3$ 时 $\ll D$。在 $1/2\le\Re z$，乘入的任一完整逆 Euler 积的绝对值至多 $\prod_{q\in S}(1+q^{-1/2})^4\ll_\epsilon(DU)^\epsilon$；在 $1$ 的绝对值至少 $\prod_{q\in S}(1-q^{-1})^4\gg_\epsilon(DU)^{-\epsilon}$。这是有限像特征值模一及固定维数的逐项估计。于是清 Euler 后的残数仍有上述同型下界。

## 3. 临界线与真实素数见证

[Petrow–Young, The fourth moment of Dirichlet $L$-functions along a coset and the Weyl bound, Theorem 1.1](https://arxiv.org/pdf/1908.10346#page=1) 对任一本原 Dirichlet 特征给 $(q(1+|t|))^{1/6+\epsilon}$ 的临界线界，明确包括非 cube-free 导子及二次特征。对前式中全部一次 $L$ 函数各取自己的本原导子。[Michel–Venkatesh, The subconvexity problem for $\mathrm{GL}_2$, Theorem 1.1 及紧随的 Remark，印刷第172页](https://www.numdam.org/article/PMIHES_2010__111__171_0.pdf#page=2) 在固定底 $\mathbf Q$ 上给标准 $L$ 函数在 $1/2$ 处的全分析导子 $C^{1/4-\delta}$ 界，扭 $|\cdot|^{it}$ 即得整条临界线。这里两自守诱导皆有酉中心特征；分析导子为 (VL.2) 中的有限导子乘 $O((1+|t|)^2)$。可缩小绝对 $\delta$ 使 $0<\delta<1/24$。故对两侧清除坏处后的函数均有
$$
     |L^S(1/2+it,V_\pm)|
       \ll_\epsilon (1+|t|)^A
           D^{1/6+\epsilon}(DU^2)^{1/4-\delta}(DU)^\epsilon         \tag{VL.4}
$$
取某绝对多项式次数 $A$ 即可。两条一次特征的一侧用的是 $Q(\chi)Q(s\chi)\ll D$；不能把它们粗估为两个独立的 $D$。

固定 $0\le w\in C_c^\infty((1/2,1))$，并令 $\widehat w(1)>0$。对 $L^S(z,V_\pm)=\sum a_n^\pm n^{-z}$，Mellin 反演由实部二移线到 $1/2$。Hecke 函数在此条带除已列简单极外整、竖向多项式增长，有限逆 Euler 因子无极；$\widehat w$ 竖向快降。所得两个和分别是 $X\widehat w(1)\operatorname{Res}_1 L^S(z,V_+)$ 加误差，以及仅误差；误差绝对值由 (VL.4) 乘 $O_\epsilon(\sqrt X)$ 控制。如所有 $q\le X,\ q\notin S$ 都不是 §1 的指定类型，由其全 Euler 因子相等及乘性，两和逐个整数完全相等。保留残数下界、选取足够大的固定乘数并把任意小 $\epsilon$ 重新分配，即得一个实际素数
$$
        q\ll_\epsilon D^{5/6-2\delta+\epsilon}
                       U^{1-4\delta+\epsilon},\qquad
        \chi(q)=-1,\quad\bar\rho_{E,2}(\mathrm{Fr}_q)
                                  \text{ 是三轮换}.                 \tag{VL.5}
$$

在该 $q>3$ 二挠未分歧。潜在乘法时同一奇剩余 Frobenius 的模二迹为 $1+q=0\bmod2$，与三轮换矛盾。故潜在好；用 R1312 §3 的 Frobenius 截面/惯性核，取得保留原 $g$ 和同一 $\mathbf F_q$ 的全分歧好约化扩张，整数迹 $a$ 为奇。若 $q=p$，R15 §6 的潜在超奇异论证对所有异常 $p>37$ 成立，故该素域上 $a=0$，矛盾。若 $q\ne p$，则 $\chi(g)=-1$ 给 $p\mid a$，故 $p^2\le4q$。这证明 (VL.1)。可略 $U$ 时取 $\epsilon=\delta$ 即得摘要的 $\eta=2/(5/6-\delta)-12/5>0$。所有小判别式可由相同的常数包含。

## 4. 平凡二挠符号的三次 Dirichlet 特征

若 $k=\mathbf Q$，由 R1318 得 $K=\mathbf Q(i),\ p\equiv11\bmod12$；$H/\mathbf Q$ 为真正的循环三次。取其任一忠实 Dirichlet 特征 $\theta$。上述局部惯性给 $Q(\theta)\ll U$，而 $Q(\chi)=4$。比较两个二维表示
$$
                   1\oplus\theta\chi,\qquad \chi\oplus\theta .
$$
虚迹 $(1-\chi)(1-\theta)$ 只检测 $\chi=-1,\theta\ne1$，这个补集仍在取幂下稳定。正常域 $H(i)$ 次数六，其 Dedekind zeta 分解为六个一次 $L$，故相同残数证明适用。两侧各仅有一个变化的 Dirichlet 导子 $\ll U$，用 Petrow–Young 得临界线 $U^{1/6+\epsilon}(1+|t|)^A$。删坏处后同样取 $q\ll_\epsilon U^{1/3+\epsilon}$，原二挠的三轮换和上一节真实约化给 $p^2\le4q$，故 $U\gg_\epsilon p^{6-\epsilon}$。

当 $U=1$，还有不含任何无效常数的排除。循环三次特征在二不可能分歧（二进有理单位群无三商），在三的导子至多九（$1+9\mathbf Z_3$ 是 $1+3\mathbf Z_3$ 中的三次幂）。故 $H=\mathbf Q(\zeta_9)^+$，唯一的这个非平凡三次域。$7\bmod9$ 在 $(\mathbf Z/9)^\times/\{\pm1\}$ 非平凡，而 $7\equiv3\bmod4$；故 $q=7$ 已是上述真实见证，$p^2\le28$，矛盾。

## 5. 纠缠整 j 的原四循环比较

现设 $k=K$、$j$ 整、模四满，且 $p\equiv1\bmod3$ 或 $U=1$。用 R1321 §1 的 $S_4$ 域 $N$：$\mathrm{GL}_2(\mathbf Z/4)/\{\pm I\}=S_4\times C_2$ 的第一因子，其符号 $s$ 与实际模二符号相同。令 $\sigma$ 是 $S_4$ 的三维标准表示。比较
$$
                         V_+=1\oplus(\sigma s),\qquad
                         V_-=s\oplus\sigma.
$$
其虚迹 $(1-s)(1-\operatorname{tr}\sigma)$ 在偶置换上为零；在换位上 $\operatorname{tr}\sigma=1$，在四循环上为 $-1$。所以仅检测四循环，且全部其它类的幂不可能成为四循环。实际每个 $q\ge5$ 的潜在好惯性，在上述假设下不含三且阶只能为 $1,2,4$。前两者在射影四挠上平凡。阶四时平方为 $-I$，模二必为换位，故 $q\mid D$，在 $S_4$ 中也为换位。反之 $q\mid D$ 迫此型。$q\mid D$ 换位处 $\sigma$ 的惯性特征值为 $1,1,-1$，$\sigma s$ 为 $-1,-1,1$，所以 $Q(\sigma)\ll D,\ Q(\sigma s)\ll D^2$。二、三仍用固定次数的局部界，不要求 $D$ 奇或在二先有好模型。

给出这两个三维函数的无条件整性。$S_4$ 中取四边形的阶八对称群 $D_8$，在 $\sigma$ 的四坐标和零模型中它保直线 $(1,-1,1,-1)$。该线的特征 $\lambda$ 在四分之一旋转上为负，在一条对角反射上为正。Frobenius 互反与 $[S_4:D_8]=3$ 给 $\operatorname{Ind}_{D_8}^{S_4}\lambda=\sigma$，同理 $\sigma s=\operatorname{Ind}(\lambda\,s|_{D_8})$。后者在对角反射上为负，亦非平凡。故均为三次底域的非平凡一维 Hecke $L$，不需一般三维 Artin 全纯性。$S_4$ 的剩余二维不可约表示是通过 $S_3$ 商的标准诱导。于是 $\zeta_N$ 的所有不可约非平凡因子皆整且在 $1$ 非零，按 Galois 正则表示的次数重数分解。$|\Delta_N|\ll D^C$，应用 §2 的正常域下界和各因子在 $1$ 的上界，得 $|L(1,\sigma s)|\gg_\epsilon D^{-\epsilon}$。这正是 $V_+$ 所缺的简单极残数下界。

对两侧用固定次数 Hecke 函数方程的凸性界：$Q(\sigma s)^{1/4+\epsilon}\ll D^{1/2+\epsilon}$；$Q(s)Q(\sigma)\ll D^2$ 也给同界，竖向均乘固定多项式。删 $2,3$ 及奇分歧素数后如 §3 移线，有某真四循环 $q\ll_\epsilon D^{1+\epsilon}$。由 R1321 (SX.2)，该 Frobenius 的迹是 $2\bmod4$，且 $s=\chi$ 给模 $p$ 迹零（$q\ne p$）。全部 $q$ 潜在好，$q=p$ 由同剩余域的超奇异迹零单独排去。故 $p^2\le q$，得 $D\gg_\epsilon p^{2-\epsilon}$。R1321 对指定二相位另给绝对有效界；本节的无效常数换来了全二相位、较大指数及不需 $K_3=K$。模四不满时此三维见证不成立。

## 6. 有理立方 j 的两个退化符号域

对任何非 CM 有理立方 $j=t^3$，$k$ 既不可能是 $\mathbf Q$，也不可能是 $\mathbf Q(i)$。确实 $j-1728=c_6^2/\Delta$，这两个平方类分别给 $t^3-1728=\pm u^2$。按符号取 $y=u/8,\ x=t/4$ 或 $-t/4$，得到 $y^2=x^3-27$ 或 $y^2=x^3+27$。

两条曲线的秩都是零。Mordell 曲线 $y^2=x^3+b$ 通过标准有理三同源到系数 $-27b$ 的曲线（核是 $x=0$ 的两点和原点）；等价地对 $b=\pm1$ 即直接到 $\mp27$。对 $b=\pm1$，平移有理二根得 $X(X^2\pm3X+3)$，二同源下降的 $X$ 平方类像恰为 $\{1,3\}$：类只可能支于三，二次式恒正，二挠点给 $3$。对偶曲线为 $X(X^2\mp6X-3)$，像含 $-3$，但不能含 $-1$，否则有互素整数 $a,b_0$ 使 $w^2=-a^4\mp6a^2 b_0^2+3b_0^4$；模三迫 $3\mid a,w$，继而模九迫 $3\mid b_0$。所以其像也是二阶，二同源秩公式给秩零。对 $y^2=x^3\pm27$，模五好约化各有六点（立方在 $\mathbf F_5$ 上为双射），有理挠点的非五部分阶至多六；有理五挠也不可能，例如模十一同理给十二点。三除法多项式 $3x(x^3\pm108)$ 中 $x=0$ 无有理纵坐标，$108$ 不是有理立方，故无有理三挠。于是仅有原点及唯一有理二挠点。后者使原 $j=1728$，矛盾。这也说明 R1318 中两个退化符号域必须保留的非整分支都不能是有理立方 $j$。

内部输入见 [R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1295](R1295-original-weight-one-Sturm-and-nearly-linear-two-division-discriminant.md)、[R1312](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md)、[R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)、[R1321](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md)。本文未运行数学程序。