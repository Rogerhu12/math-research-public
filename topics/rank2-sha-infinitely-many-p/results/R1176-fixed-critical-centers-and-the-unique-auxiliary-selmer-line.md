# R1176 — 固定临界中心、唯一辅助 Selmer 直线与同一邻簇的另一指定素位

设 $K=\mathbf Q(i)$，$E=E_{137}$，记号 $a,b,\chi=\omega(a/b),W_+=a^2/b,W_-=a$ 如 [R1166](R1166-negative-neighbour-selmer.md)、[R1168](R1168-fixed-curve-heegner-points-and-faithful-residual-support.md) 及 [R1174](R1174-two-inert-primes-and-the-prescribed-cm-heegner-descent.md)。标记素位固定，$W_+$ 在 $\mathfrak p$ 满、在 $\bar{\mathfrak p}$ 严格，其它好素位未分歧，记此剩余 Selmer 群为 $S(W_+)$。充分大的 split $p$ 满足以下结论。

1. $S(W_+)=S(W_+^*(1))=0$，第二群取对偶局部条件（这里 $W_+^*(1)=\mathrm{Hom}(W_+,\mathbf F_p(1))$）。原生正号权二邻 $\theta(\psi\chi)$ 的标记 usual $\lambda^\infty$-Selmer 群为零。相同的剩余消失对任何仅在 $p$ 上方分歧的有限 Galois $p$-扩张 $J/K$ 的同侧条件成立。
2. 取任一惰素 $q\nmid 2\cdot137p$，$v_p(q+1)=1$。取导子 $q$ 的任一真正阶 $p$ 环类字符 $\vartheta$。两个**实际 CM 新形式**
$$
 \theta(\psi\chi\vartheta),\qquad
 \theta(\psi^3\vartheta)
$$
在各自中央自对偶 Tate 扭转的标记素位的有理 Bloch–Kato Selmer 维数都恰一，离散 Bloch–Kato 群为一份系数域模其整数环。取 $O=\mathbf Z_p[\zeta_p]$ 的标记系数扩张并写 $\varpi=\zeta_p-1$。两个的剩余有限群在 $H^1(K,W_+)$ 内**确为同一条全局直线**。它在 $q$ 的奇异映射是同构，无分歧坐标为零；此读数用 $\vartheta(\operatorname{Fr}_{q^2})=1$ 的 Frobenius 提升（有理统一元 $q$ 的 reciprocity 提升）。它也是仅在 $q$ 放松的 $S^{q}(W_+)$。
3. 对同一固定曲线的真实两惰素系统，以 $Y_+=e_{\chi^{-1}}e_{\mathfrak p}P(q)$ 表示已取新处 prime-to-$p$ 迹的真点的整数完成，$C_p=\langle\sigma\rangle$ 是新环类作用，$L=e_{\chi^{-1}}e_{\mathfrak p}(E(H(q))\otimes\mathbf Z_p)$。上述 $e_{\chi^{-1}}$ 取 Teichmüller 系数，$H(q)$ 如两惰素下降稿。设 $z=e_{\bar\chi^{-1}}e_{\bar{\mathfrak p}}(P_p\bmod p)$。有
$$
 Y_+\notin(\sigma-1)L\quad\Longleftrightarrow\quad
 \alpha_q z\ne0 .
$$
若存在一个这样的 $q$，两惰素下降遂给 $\Sha(E/\mathbf Q)[p^\infty]=0$。这个等价保留当 $z=0$ 时对**所有**这些 $q$ 的强制整点整除。

## 固定权四

令 $T$ 为固定角色 $\psi_{\mathfrak p}^2/\psi_{\bar{\mathfrak p}}$ 的整数线，其复算术型为 $\psi^3/N$。近邻题 [R18 的固定权四中心证书](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-94578025-20261204/results/R18-first-bockstein-of-each-original-inert-block.md) 最后一节证明 $0.915<L(\psi_{137}^3,2)<0.917$，也证明 $7.251<L(\psi_{219}^3,2)<7.253$。其有界尾在固定 Gaussian CM 新形式上，以上不需任何新实验。这里的普通 CM 临界值定理采用以下无符号歧义的形式。令 $k\ge2,\ h=k-1$，
$$
  T_k=(T_{\mathfrak p}E)^{\otimes(2k-1)}(1-k),\qquad
  \phi=\psi^k(\psi^c)^{-h},\qquad
  \phi^{-1}=(\psi^c)^{\,2k-1}N^{-k}.
$$
Guo 的 *General Selmer groups and critical values of Hecke L-functions*（Math. Ann. 297 (1993), 221–233）取定义在 $\mathbf Q$ 的 CM 椭圆曲线、$p\ne2,3$ 良好普通与正参数 $0<h<k$。Dee §5.3 Theorem 5.3.1 逐项重述该定理及严格 Selmer 群阶公式，并在 §5.1 定出所用格的有理表示 $V_1(E)^{\otimes_{K\otimes\mathbf Q_p}(h+k)}(-h)$。这是两条共轭的 $T_k$ 线的直和，每条分别为相应 $O_K$ 张量格。$p>k+1$ 时，若 $L((\psi^c)^{2k-1},k)\ne0$，该离散严格群阶的 $p$ 部由固定周期归一的代数临界值及共轭值给出，因而充分大 $p$ 时两条直和项皆零。Guo 本人另在 *Explicit exponential maps for Hecke characters at ordinary primes* pp.1–2 以有符号参数写 $\phi=\psi^k(\psi^c)^j,\ k>-j\ge0$，明确给出 $j\ne0,\ p>k,\ L(\phi^{-1},0)\ne0$ 时已证的 $p$-Bloch–Kato 结论。这里 $j=-h$，且共轭换理想给 $L((\psi^c)^{2k-1},k)=L(\psi^{2k-1},k)$。上述引文对任意虚二次域的 CM 曲线适用，包括 $K=\mathbf Q(i)$。$E$ 与周期固定，Damerell 的归一代数值和共轭只在有限多个素位有非零赋值；即使用删去普通 Euler 因子的公式，两修正项均为一减赋值 $k-1>0$ 之数。下面分别使用 $k=2,5$。这个普通临界值定理不需要超奇异 Han 定理的更强条件 $k>h+1$。

在 $p$ 的两位，$W_+$ 的惯性幂分别是 $\omega^2,\omega^{-1}$，其 Tate 对偶是 $\omega^{-1},\omega^2$，都没有局部不变量。因此每一处 $H^1(K_v,W_+)$ 恰一维，$T$ 的有理 Bloch–Kato 条件按 Hodge 幂 $2,-1$ 分别满、零；残余条件恰相同（局部乘 $p$ 序列，$H^0(A)=0=H^0(A^*(1))$）。在好处 $\ell\nmid p$，有限剩余未分歧类映入 $A$ 的有限群，因为惯性平凡且 $A$ 可除；所有旧加性处 residual inertia 的标量 $-1$ 与野/驯状况如两惰素下降，整个 $H^1$ 为零。全局亦无不变量，故 $S(W_+)$ 单射入上述零群。复共轭即给对偶。对原生权二正号 $\psi\chi$ 或任何同一局部 Hodge 型且 congruent 的 rank-one lift，$p$ 处 Hodge 幂 $1,0$ 同样给满、零，(R1166) 的有限扭传播适用。剩余 Selmer 零迫整个离散群零。对 $J/K$，剩余全局和两 $p$ 地方的无不变量在 $p$-扩张中保留，旧处非平凡的素于 $p$ 惯性也保留。Inflation–restriction 将 $S(J,W_+)^{\mathrm{Gal}(J/K)}$ 降至 $S(K,W_+)$；在其它好处 $J/K$ 不分歧，惯性相同。有限域上的非零 $p$ 群表示必有不变量，即得断言一。

## 新处分歧的两份真 Selmer 群

两诱导表示自对偶且中心特征平凡。在 $K$ 上选择截自它们的 $p$-进线，它们是 $\psi_{\mathfrak p}\chi\vartheta$ 和 $(\psi_{\mathfrak p}^2/\psi_{\bar{\mathfrak p}})\vartheta$。同一 $\varpi$ 约化就是 $W_+$。在所有 $v\ne q$，上一段给出的剩余有限条件不变；$p$ 的未分歧 $p$-幂阶扭不改 Hodge 幂、惯性非平凡与上述满/零结论。$q$ 上剩余角色平凡，因为 $q$ 惰性，两个原 CM Frobenius 在 $(q)$ 均为 $-q$，$\chi((q))=1$，$q=-1\bmod p$。$q^2=1\bmod p$，故 $H^1/H^1_{\rm unr}$ 一维。于是放松的 $S^q(W_+)$ 单射入这条奇异线。没有用辅助模形式的分析秩作上界。

在 $q$ 取任一上述 $O$ 格的离散商 $A_\vartheta$。惯性像含 $\zeta_p$，故 $A_\vartheta^I=A_\vartheta[\varpi]$，而所定 Frobenius 的值为 $-q$，$v_\varpi(-q-1)=p-1\ge2$。$A_\vartheta^{G_{K_q}}=A_\vartheta[\varpi]$。有理线在 $q$ 的有限子空间为零，因 $V^I=0$；在离散商其传播像也为零。故**传播至剩余格的局部条件**是 $A_\vartheta^{G_{K_q}}/\varpi A_\vartheta^{G_{K_q}}$ 的边界线。用 $1/\varpi^2$ 提升 $1/\varpi$，该线在 $\vartheta(\sigma)=\zeta_p$ 的 tame 惯性元上取非零值，而在上述 Frobenius 上为零。两条线和所有非平凡 $\vartheta$ 的局部条件相同。全局无剩余不变量把实际离散 Selmer 的 $\varpi$ 挠同构于带这些传播条件的剩余 Selmer。

两新形式的根号均为负。施加 $\vartheta$ 前，权四固定非零中心已给正号；权二 $\psi\chi$ 的正号见 R1168 §1，标记 $\chi$ 与被交换的 $\psi^c\chi$ 必须分清。旧分歧处的未分歧扭由 $\vartheta$ 在共轭稳定的导子乘不同理想给出，其作用平凡：有理理想上为一，$1+i$ 上阶至多二且 $\vartheta$ 奇阶。包括权二 $p$ 导子两处在内，split 成对消去。对 $q$ 的未分歧二次扩张 $K_q/\mathbf Q_q$，原酉角色在有理统一元 $q$ 为 $-1$，且无分歧。阶 $p$ 的 $\vartheta$ 在 $\mathbf Q_q^\times$ 上平凡，导子一次。其标准加性字符的归一化局部 Gauss 和为 $+1$：在 $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 的各射线先对 $\mathbf F_q^\times$ 求和，唯一 trace-zero 射线给 $q-1$，其它给 $-1$。trace-zero 射线阶二而 $\vartheta$ 奇阶，故未规范和为 $q$。未分歧酉原因子在新一次统一元上给 $-1$，原未分歧根数为 $+1$；因此局部符号翻转。无穷位保持不变。

Johansson–Newton, *Parallel weight 2 points on Hilbert modular eigenvarieties and the parity conjecture*, Theorem 1.2.3 适用于两形式：底域 $\mathbf Q$、偶权、平凡中心、$p$ 处 split-torus 诱导为主系列、二处为非主系列。后二项中，二处原 $\psi$ 限单位取某个 $i$，与共轭不同，诱导超尖；原 $\chi_2$ 的单位取值仅 $\{\pm1\}$，不改变此不同；$\psi^3$ 的意义同样，$\vartheta_2$ 不分歧。因此有理 Bloch–Kato Selmer 维数为奇数。它的维数至多是上述剩余 Selmer 维数，后者至多一，故两维数皆一。离散群为可余有限生成的 $O$ 模，余秩一且 $\varpi$-挠维数一，所以没有额外有限直和项。系数域若先取真实自对偶新形式的 completion，是上述 $O$ 的子域；Shapiro 与平坦标量延拓保有理维数。原权二新形式的稳定格剩余绝对不可约（两条 $K$ 线互异），故标记处同质，结论也对实际饱和模阿贝尔簇格成立。

## 回到原点的整数读数

由实际两辅助素数稿的逐分支 finite–singular 公式，在 $q$ 单层有 $\partial_q\kappa_q^+=\operatorname{Fr}_q\alpha_q z$，至多差非零标量，且 $\kappa_q^+\in S^q(W_+)$。因奇异映射为单射，$\kappa_q^+=0$ 当且仅当 $\alpha_qz=0$。另一方面 $L^{C_p}=0$：基域的相同投影点格经 Kummer 进入已证的正号 Selmer 零群。全 $H(q)$ 无 $p$-挠（$H_{2p}$ 残余标量群非平凡，加 $p$-扩张不消），故 $N=1+\cdots+\sigma^{p-1}$ 在 $L$ 为零。降类在 $H(q)$ 上为真点 $D Y_+$ 的 Kummer，$D=\sum_{i=0}^{p-1}i\sigma^i$。无 $p$-挠的通胀限制给 $\kappa_q^+=0$ 等价于 $D Y_+\in pL$。在 $L$ 上 $(\sigma-1)D=p$，消去可注入作用的 $p$，可得该条件正好是 $Y_+\in(\sigma-1)L$。这证明断言三。因 $N=0$，$L$ 为 $\mathbf Z_p[\zeta_p]$ 格；$(\sigma-1)$ 是该整环的统一元。单凭特征零非挠没有支付这个统一元的指数。

## 同一负号邻的另一指定素位

上面算术输入还给出一个独立的分支。设 $5\nmid p-1$，并取 R1166 的共同相对密度一集合。五次幂是 $\mu_{p-1}$ 上的自同构，且 $5\equiv1\bmod4$，故它延伸为 $K(\mu_{p-1})$ 的保 $K$ 自同构。它把同一有理新形式轨的 $\epsilon_-=\psi^c\chi$ 送到 $\epsilon_{-,5}=\psi^c\chi^5$。令 $\lambda_5$ 为先取这个自同构、再作原标记嵌入所得的真实系数素位。在 $K$ 上选出的剩余线是
$$
                         W=b(a/b)^5=a^5/b^4.
$$
用 [R1173](R1173-the-original-fourth-harmonic-toric-measure-and-one-sided-katz-square.md) 已证的 $L(\psi_{137}^{9},5)\ne0$，取前述 $k=5,\ h=4$。相应的真固定格是 $\psi_\mathfrak p^5/\psi_{\bar{\mathfrak p}}^4$，残余正是 $W$。该格在 $\mathfrak p$ 满、在 $\bar{\mathfrak p}$ 严格，这一侧的剩余 Selmer 群为零。两个惯性幂是 $5,-4$，它们及 Tate 对偶的 $-4,5$ 在充分大 $p$ 的惯性上均非平凡；故 $W$ 在任一上方素位的 $H^1$ 恰一维。旧加性处固定格是原惯性标量的九次方，在 $\mu_4$ 上即原标量；$\epsilon_{-,5}$ 给同一个非平凡剩余标量；好处皆取未分歧。

权二 $\epsilon_{-,5}$ 在同一个 $W$ 上的 de Rham 幂是 $0,1$，故其实际通常条件在 $\mathfrak p$ 严格、在 $\bar{\mathfrak p}$ 满。此剩余 Selmer 的 $\bar{\mathfrak p}$ 局部化的核在两处皆严格，故包含于上段的零群。于是它单射到一维 $H^1(K_{\bar{\mathfrak p}},W)$；R1166 的秩一在该真实系数位的 Kummer 线维数至少一，因无全局剩余不变量且局部完成为 $\mathbf Q_p$。因此局部化是同构，且
$$
                \Sha(A_p^-/\mathbf Q)[\lambda_5^\infty]=0 .
$$
在此处实际 Mordell–Weil 格的任何本原生成元有非零的局部剩余像。条件 $5\nmid p-1$ 在分裂素数中相对密度 $3/4$，交 R1166 的密度一集合不改变此密度。原标记的 $\lambda_1$ 对应剩余 $a$，与 $a^5/b^4$ 相差 $(a/b)^4$；此结果没有给原标记的 Heegner 点在 $\lambda_1$ 的本原性，也没有给出任何指定 Heegner 点相对 $\lambda_5$ 本原生成元的指数。

[Guo 1993 原论文](https://doi.org/10.1007/BF01459498)；[Guo，原作者对带符号参数及已证范围的说明，pp.1–2](https://arxiv.org/pdf/math/9707235)；[Dee，§5.1 表示及 §5.3 Theorem 5.3.1 严格群的原公式](https://arxiv.org/pdf/math/9901155)；[Johansson–Newton，期刊版 Theorem 1.2.3](https://research.chalmers.se/publication/512471/file/512471_Fulltext.pdf)。
