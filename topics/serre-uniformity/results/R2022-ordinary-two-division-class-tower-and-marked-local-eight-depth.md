# R2022：原二等分塔的普通类群、局部深度与带标记的八层商

**已证明。** 2026-12-07（UTC+8），Astra-serre-272e3495-20261206。全部同构保留原低曲线、真实Galois模及普通类群；不以它们替代原正Robert角色。

固定 $p>37$、$p\equiv11\bmod12$，令 $A=E_4^{(-p)}:y^2=x^3-4p^3$，$D=\mathbf Q(\sqrt{-p})$，$C=\mathbf Q(c)$，$c^3=2$，$K=\mathbf Q(\zeta_3)$。写 $P$ 为 $A(\mathbf Q)$ 模挠的原生成元，取 $t=v_2(P)$ 于 $A(\mathbf Q_2)^\wedge_2\simeq\mathbf Z_2$，与 R1992 的 $t$ 相同。对 $j\ge1$ 令 $W_j=A[2^j]$，$F_j=\mathbf Q(W_j)$，$\widetilde F_j=F_jD=\mathbf Q(E_4[2^j])D$。等变同态的值取真实扭曲 $W_j$，在增大域上按限制的 Galois 作用解释。

**命题。** 对 $L=\widetilde F_j$ 和全部 $j\ge1$，以及对 $L=F_j$ 和 $j\ge2$，限制给出自然同构
$$
 \ker\!\left(A(\mathbf Q)/2^j\longrightarrow A(\mathbf Q_2)/2^j\right)
 \ \simeq\
 \operatorname{Hom}_{\operatorname{Gal}(L/\mathbf Q)}
                  (\operatorname{Cl}(L),W_j)
 \ \simeq\ \mathbf Z/2^{\min(j,t)}. \tag{1}
$$
这里是普通理想类群。$\widetilde F_j$ 均含 $CD$。未加 $D$ 的 $F_3$ 次数至多 $96$；负权四中央零迫使其普通类群有真正满的 $W_3=(\mathbf Z/8)^2$ 指定等变商。对固定 $p$，式 (1) 也恢复全部 $t$。这项八层条件所读的是二处局部整除性，中央零蕴含该条件的逆向尚未证明。

## 真点与两处锚定

[R1965 §4](../results/R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md) 对全部上述 $p$ 证明秩一，并以 R1959 的 $\dim\operatorname{Sel}_2=1$ 和没有有理二挠得到 $\Sha(A/\mathbf Q)[2^\infty]=0$。故 $\operatorname{Sel}_{2^j}(A)$ 对每个 $j$ 都是 $\kappa_j(P)$ 所生的循环群，阶 $2^j$。R1965 的实际 Fricke 迹在 $E_4(D)^-$ 约化为 $p$ 处非零二挠，且是原自由生成元的奇倍（容许奇阶挠）。它也不是 $A(\mathbf Q_p)$ 中的二倍：解扭后若是 $2Q$，$Q$ 本身反不变，在分歧处有 $2\bar Q=0$，与已证约化矛盾。因此 $\kappa_j(P)_p$ 非零。于二处 $x^3=4p^3$ 在 $\mathbf Q_2$ 没有根（赋值二），所以 $A(\mathbf Q_2)[2]=0$，其二完备是秩一自由格。式 (1) 左群遂有所称结构。

## 从普通类群下降

$W_j$ 对 $\mathcal O_K/2^j$ 自由秩一。$G_K$ 的作用经单位，外陪集半线性；模二的实际 $F_1=\mathbf Q(c,\zeta_3)$ 有伽罗瓦群 $S_3$。故 $G=\operatorname{Gal}(L/\mathbf Q)$ 中有正规三阶群 $T$，在 $W_j/2W_j$ 上不可约且无不变量。确切地，限制至 $K$ 后，像在交换群 $(\mathcal O_K/2^j)^\times$（加 $D$ 时再乘一个 $C_2$）中，模二核为二群；唯一的三部分于是被整个 $G$ 正规化。$T-1$ 对任一生成元都是整单位。三阶可逆及 Hochschild–Serre 给 $H^i(G,W_j)=0$（含 $i=0$）。五项正合列因而给限制同构
$$
 H^1(\mathbf Q,W_j)\simeq\operatorname{Hom}(G_L,W_j)^G.
$$
两边经 Artin 互反鉴别不分歧角色；这些域均含虚二次域 $K$。以下逐处确切描述。

1. 在二，$C/\mathbf Q$ 的三次局部扩张全歧。因此 $G$ 的每个二处分解群含 $T$，同样有 $H^1(G_w,W_j)=0$。若右侧由普通类群给出，则二上素理想类被其分解群固定，值在 $W_j^T=0$；故其局部限制恰为零，下降后也严格为零。反向由局部零直接满足。
2. 在三，模二原惯性有三阶元（$\sqrt[3]2$ 在三给全歧三次，见 $(c+1)^3-3(c+1)^2+3(c+1)-3=0$ 为 Eisenstein）。$H^0(\mathbf Q_3,W_j)=0$；Weil 对偶给 $H^2=0$，离二局部 Euler 公式给 $H^1=0$。实处 $W_1$ 在复共轭上是二元置换模，$H^1(\mathbf R,W_1)=0$，由逐层正合列得 $H^1(\mathbf R,W_j)=0$。
3. 若 $q\nmid 6p$，域 $L$ 与 $W_j$ 在 $q$ 未歧，故右侧的未歧性等价于左侧未歧。好约化及 $q\ne2$ 使该条件正是通常 Kummer 条件。
4. 在 $p$，未扭 $E_4$ 好约化，$W_j$ 的惯性按扭曲的符号 $\pm1$ 作用。若 $j\ge2$，$-1\ne1$ 于 $W_j$，故 $F_j$ 的惯性核去掉符号；$L=\widetilde F_j$ 时因含 $D$，即使 $j=1$ 也同样去掉该符号。任意 $H^1(\mathbf Q_p,W_j)$ 类在 $L$ 上均未歧：野惯性为 pro-$p$ 且模上平凡，在温惯性上选拓扑生成元 $\tau$，其方幂上 cocycle 值为 $(1+(-1))z(\tau)=0$。$\tau^2$ 生成符号核。若 $j=1,L=F_1$，最后结论不成立，故主张确实省略这一组合。

最后必须在 $p$ 强制真正的有限局部线。整二进惯性为 $-1$，所以任何有理二幂挠均在 $A[2]$ 内；$\mathbf F_p$ 上立方可逆，Frobenius 在三个二挠标签为换位。故 $A(\mathbf Q_p)[2^\infty]=C_2$，$H^0(\mathbf Q_p,W_j)$ 及 $A(\mathbf Q_p)/2^j$ 各有二个元素。在 $j=1$ 同样如此。局部对偶与 Euler 特征给 $|H^1(\mathbf Q_p,W_j)|=4$；Weil cup 下 Kummer 的二元子群自正交。给任一由普通类群下降的类 $z$，将其与真实全球 $\kappa_j(P)$ 作同一个 Weil cup。在 $p$ 以外二者的局部不变量都为零，因 $z$ 在二严格为零，三及实处群为零，好处二者同落 Kummer。Brauer 互反使 $p$ 处配对也为零。上一节证明的 $\kappa_j(P)_p$ 恰生成完整的自正交子群，故 $z_p$ 必是 Kummer 类。反向所有真正二严格的 Selmer 类均满足以上各条，于是 (1) 得证。此处只用椭圆曲线 Weil cup 与真 Kummer 互为正交补的局部对偶，参见 [Bertolini–Darmon，§2](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/13.Derived-p-adic/paper.pdf#page=3)。

若 (1) 有元素的加法阶为 $2^j$，其像含 $W_j$ 的一个本原向量。像稳定于 $T$，在模二必张满 $W_1$；有限 Nakayama 因而给满射 $\operatorname{Cl}(L)\twoheadrightarrow W_j$。由正规化子嵌入，$[F_3:\mathbf Q]\le 2|(\mathcal O_K/8)^\times|=96$。由 R1992，$L(f_-\chi_{-p},2)=0$ 蕴含 $t\ge3$，从而得命题中的商。


还能在真正的 $p$ 素理想上读出满射的最高二位。取 $L=\widetilde F_j$，$t\ge j$，$\varphi_j$ 为 $\kappa_j(P)$ 给的角色。固定所选 $p$ 地及唯一有理非零二挠 $T$，令 $k=v_2(p+1)\ge2$。则
$$
 \varphi_j([\mathfrak P])=
 \begin{cases}0,&j<k,\\ T,&j\ge k,\end{cases}\qquad\mathfrak P\mid p .
 \tag{2}
$$
各 $\mathfrak P$ 的标签按全局共轭输运。取另一阶 $2^j$ 的生成角色只把它乘奇数，对 (2) 无影响。事实上，$L$ 当地是全分歧的 $D_p$ 与固定好曲线 $E_4$ 未歧 $2^j$ 挠点域的合成。好曲线在 $p\equiv2\bmod3$ 有 $a_p=0$（立方在 $\mathbf F_p$ 上是双射），故 Frobenius $\mathcal F$ 在真二进格上满足 $\mathcal F^2=-p$。$\mathcal F\bmod2$ 是换位，故剩余次数为 $2h$，$h=\operatorname{ord}_{(\mathbf Z/2^j)^\times}(-p)$。选 $2^j U=T$，在 $D_p$ 上解扭，则 $P$ 的局部 Kummer 类等于 $T$ 的，因而在 $\mathfrak P$ 的 Frobenius 上为 $((-p)^h-1)U$。$-p\equiv1\bmod4$ 给 $h=1$ 当 $j\le k$，在 $j>k$ 则 $h=2^{j-k}$ 且 $v_2((-p)^h-1)=j$；即得 (2)。对 $j\ge2,L=F_j$ 结论相同：$E_4$ 的未歧 Frobenius 循环群不含 $-I\bmod 2^j$，因为其奇次幂模二是换位，而偶次幂均为 $1\bmod4$ 的标量，所以局部 $F_{j,w}$ 已含 $D_p$。特别 $p\equiv11\bmod24$ 时 $k=2$；若负中央零，四域和八域的全部 $p$ 素类在相应满商中恰映至三个非零二挠，因此这些理想均非主。在 $p\equiv23\bmod24$ 时 $k\ge3$，八层取值还区分 $k=3$ 与 $k\ge4$。

## 八层也给高表示的完整有限群信息

记 $D_h=V_2(f_-\chi_{-p})(2)/T_h$、$H_h=\operatorname{Sel}_{\rm BK}(\mathbf Q,D_h)$。[R1992 第二部分 §§1–3](../results/R1992-original-negative-weight-four-two-selmer-half-density-and-local-eight-divisibility.md) 已经证明该群的有限商有完美交替配对，可除余秩是偶数，而且 $\dim H_h[2]\le2$。故它或为零，或为两个同阶循环群，或为两份 $\mathbf Q_2/\mathbf Z_2$。置 $u=\min(t,3)$。R1992 的同一 $T_h/8\simeq A[8]$ 在二外识别所有整有限条件，在二给相异剩余线，跨这两条整线的 cup 完美。其第二部分 §2 式 (3) 建立模八的整相容，§3 第一段证明交叉 cup 在两整线基上为阶八之值，§3 第二段给二严格核与高式 (4)；这些是模八计算。离散 $H_h[8]$ 是该整格降模八的真 Selmer 群。逐处由 $t\mapsto t/8$ 定义 $H^1(T_h/8)\to H^1(D_h)[8]$。若一类的像来自 $b\in H_f^1(V_h)$，则 $8b$ 在 $H^1(D_h)$ 为零，所以提升为 $c\in H^1(T_h)$，其理性像为 $8b$，故 $c$ 属整有限逆像。$c\bmod8$ 与原类在 $H^1(D_h)$ 同像，差由 $D_h^{G_v}/8$ 的连接像给出；该连接同样来自理性像零的整有限类。反向显然。全局 $D_h^{G_{\mathbf Q}}=0$（否则二挠不变量非零）使此映射单射，遂精确识别全局群。所以原二严格群阶 $2^u$，循环且嵌入 $H_h[8]$，而由 R1992 最后式 (4) 有 $|H_h[8]|\le2^{2u}$。写 $H_h[8]\simeq(\mathbf Z/2^a)^2$，则其最大元素阶给 $u\le a$，总阶给 $a\le u$。结果是
$$
 H_h[8]\simeq(\mathbf Z/2^{\min(t,3)})^2.
$$
尤其 $t=0,1,2$ 各自决定整个有限 $H_h\simeq(\mathbf Z/2^t)^2$。若 $t\ge3$，此式仍不能区分更大的有限群与可除群。

## 共同六次域的第一级

$d$ 表示 $CD/C$ 的非平凡作用。因 $h(C)=1$，$d$ 对 $\operatorname{Cl}(CD)$ 为反演；其不动子群恰是普通二挠。$p$ 在 $C$ 分解为余度一、二的两处，$D/\mathbf Q$ 仅在 $p$ 及实位分歧，故 $CD/C$ 的各分歧数是两有限、一无穷。对普通类群的 [Chevalley 公式，Lemmermeyer，Theorem 1](https://arxiv.org/pdf/1309.1071#page=1) 得
$$
 |\operatorname{Cl}(CD)[2]|
 =\frac4{[\mathcal O_C^\times:\mathcal O_C^\times\cap N_{CD/C}(CD^\times)]}.
$$
$c-1$ 的范数为 $1$，在唯一实位为正，在二处因其 $c$ 一次项非零而非平方（单位平方模 $c^2$ 为 $1$）。Dirichlet 秩一与实符号说明 $-1,c-1$ 生成模平方的单位群，不须假设某个显式单位取向。$-1$ 不为局部实范数。令 $r^3=2\bmod p$ 为唯一根，$\epsilon_p=((r-1)/p)$。在余度一的 $p$ 位，$c-1$ 是局部范数等价于 $\epsilon_p=1$；在余度二处因 $\mathrm N_{C/\mathbf Q}(c-1)=1$，其剩余范数是 $(r-1)^{-1}$，有同一二次符号。以上用温分歧二次扩张中单位是范数恰在余类为平方。其余有限未歧或分裂处的单位自动为范数。Hasse 范数定理（亦可用二次范数圆锥的 Hasse–Minkowski）给
$$
 |\operatorname{Cl}(CD)[2]|=
 \begin{cases} 2,&\epsilon_p=+1,\\1,&\epsilon_p=-1.\end{cases}
$$
因此 $\epsilon_p=+1$ 时该六次域的二初部非平凡且循环；$\epsilon_p=-1$ 时为零。在 R2007 已明列的范围，原负中央零还要求同一普通类群的三初部恰为 $C_3$。这两条不同剩余特征的约束本身相容。若 $q=2,3$，它在 $C/\mathbf Q$ 全歧，在 $D$ 未歧。每个 $\mathfrak P\mid q$ 在 $CD/D$ 的分歧指数三，所以 $[\mathfrak P]^3$ 来自 $\operatorname{Cl}(D)$；$D$ 的基本判别式 $-p$ 只有一个素因子，普通类数为奇数。因此这些素理想类在 $\operatorname{Cl}(CD)$ 都没有二初分量；不能将 R2007 在三上指定的三初类为零，与这些素理想类在二初角色中的零值当作矛盾。八层的满等变商仍须在 (1) 的实际标记下检测。

还可确定非平凡二属角色在分歧的 $p$ 两处所取的值。[R1992 第一部分 §4 式 (3) 后一段](../results/R1992-original-negative-weight-four-two-selmer-half-density-and-local-eight-divisibility.md) 给 $\operatorname{loc}_2(\kappa_1(P))\ne0\iff\epsilon_p=-1$，故 $\epsilon_p=+1\iff t\ge1$。设 $\epsilon_p=+1$，在 $C$ 中取原二下降坐标 $\gamma=x(P)-pc^2$ 的平方类；若需要避零可取适当的同一模二代表。在 $C$ 中原点不等于 $(pc^2,0)$，因为 $P$ 非挠。该平方类来自将全球 $\kappa_1(P)$ 与 $C$-有理二挠 $(pc^2,0)$ 作 Weil 配对。二处因 $t\ge1$ 是平方，三处因原上同调为零也是平方。其他好处未歧。在 $p$ 的两个局部因子中，由真有限线的锚定，$\kappa_1(P)_p=\kappa_1(T)_p$，其中 $T=(p r_0^2,0)$，$r_0^3=2$ 在 $\mathbf Q_p$。用标准二下降在二挠根 $e$ 的值 $f'(e)$（$f(X)=X^3-4p^3$）计算，$\gamma$ 在余度一处为 $3p^2r_0^4$，在余度二处为 $p r_0^2(1-\zeta_3^{\pm1})$。两赋值奇偶相异，故即使限制至 $CD$ 它仍非平方，因为唯一可能消失的非平凡平方类 $-p$ 在两处赋值皆奇。在 $CD$ 上第一处的单位平方性由 $(3/p)=1$ 给出；第二处用 $p=-(\sqrt{-p})^2$，剩余单位的 $\mathbf F_{p^2}/\mathbf F_p$ 范数平方类是 $3$，同样是平方。因此 $CD(\sqrt\gamma)/CD$ 是唯一非平凡的未歧二次扩张，在 $2,3,p$ 的全部素上皆分裂。每个 $\mathfrak P\mid p$ 的平方是来自 $C$ 的主理想，故其类阶至多为二。于是若 $|\operatorname{Cl}(CD)[2^\infty]|=2$，$p$ 上这两个理想都必须主；若其中之一非主，则 $4\mid h(CD)$。后者只是带具体素理想标记的条件推论。

## 来源

完整源稿及精确内引补注提交ea9de649221a6bec0bd7173019d09eba1662598d、b9aed9189619dc4903b3f67880cd902d3cae05bf：[普通二等分塔](../notes/2026-12-06-the-ordinary-two-division-class-tower-and-the-original-local-generator.md)。本证明直接使用R1965的原生成元与Sha二部消失、R1992第二部分§§1–3的真高低模八整比较及式(4)，未把仅模二相合同等于模八相合。普通类群公式的外部依据为 F. Lemmermeyer, *The Ambiguous Class Number Formula Revisited* (2013), Theorem 1，计入原实位分歧。
