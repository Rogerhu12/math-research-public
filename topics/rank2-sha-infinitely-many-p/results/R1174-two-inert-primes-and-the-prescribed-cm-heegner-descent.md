# R1174 — 两个惰性辅助素数的 CM Heegner 下降、指定素位的通常 Sha 判据与无条件好素位比例

固定 $K=\mathbf Q(i)$、$E=E_{137}$，取充分大的良好分裂素数 $p=\pi\bar\pi$，令 $n_0=p-1$。沿用[R1168](R1168-fixed-curve-heegner-points-and-faithful-residual-support.md) 的固定参数化、固定旧迹及真正 $P=P_p\in E(H_{2p})$ 的全阶支撑定理；以下关于实际邻模阿贝尔簇的横向结论取该定理和负号邻曲定理共用的相对密度一素数集。写 $a,b$ 表示 $E[\pi],E[\bar\pi]$ 两个 $G_K$ 的 $\mathbf F_p$-值特征，$\bar\chi=a/b$ 是指定的 $H_{2p}/K$ 忠实特征。设 $\eta=\bar\chi^u$，其中 $(u,n_0)=1$，所有投影的阶均素于 $p$。投影 $e_{\eta^{-1}}$ 后所要扭回 $K$ 的特征为 $\eta$。定义
$$
 W_1=a\eta,\qquad W_2=b\eta .
$$
对二者在 $p$ 的局部条件使用扭转前实际点的 CM 方向：$W_1$ 在 $\pi$ 为满、在 $\bar\pi$ 为零；$W_2$ 相反。在 $p$ 外取未分歧，写 $S(W_i)$ 表示所得群。对 Tate 对偶 $W_i^*$ 取对应的正交条件。这些对偶条件同时是复共轭的条件，$W_i^*=W_i^c$。

**结论。** 若在两个 CM 槽中的第 $i$ 个有
$$
 z_i=e_{\eta^{-1}}e_i(P\bmod p)\ne0,
$$
则
$$
 \dim_{\mathbf F_p}S(W_i)=1,\qquad S(W_{3-i})=0.
 \tag{1}
$$
在原生 $u=1,\ i=2$ 处，(1) 给负号邻阿贝尔簇的通常 $\Sha(A_p^-/\mathbf Q)[\lambda]=0$，进而
$$
 \boxed{\quad
 N_{K(E[p])/K(E[\bar\pi])} f_T(D_P)\notin K(E[\bar\pi])^{\times p}
 \ \Longrightarrow\ \Sha(E_{137}/\mathbf Q)[p^\infty]=0 .
 \quad}                                                        \tag{2}
$$
$T$ 是 $E[\pi]$ 任一生成元；范数的固定除子、全部理想估值和在惰性辅助射线上的检验见[R1172 的指定 Miller 范数稿](R1172-the-prescribed-heegner-component-as-a-miller-norm.md)。无须假定 $p$ 不整除相邻新形式的级别或固定 $K$ 上的原曲线 Galois 像很大。

另有无条件结论。对相对密度一的这些 $p$，令 $F_p^-$ 为实际负号邻新形式的系数域。则
$$
 \frac{\#\{\lambda\mid p:\ \Sha(A_p^-/\mathbf Q)[\lambda]=0\}}
 {[F_p^-:\mathbf Q]}\ \ge\ \tfrac12-o(1).
 \tag{3}
$$
对应的正号权二伴随 $A_p^+$ 也在同一嵌入标签的素位有零 $\lambda$-Selmer。没有由 (3) 断言原生单个标记 $\lambda$ 无穷常在其支撑中。

## 辅助层与真实关联系数

仅取 $q\nmid2\cdot137p$ 在 $K$ 惰性且 $v_p(q+1)=1$。下文使用的 squarefree $m$ 最多有两个这样的素因子。记 $H=H_{2p}$。环类群的局部描述给
$$
 \operatorname{Gal}(H_{2pm}/H)\simeq\prod_{q\mid m} C_{q+1}.
$$
这里 $K$ 类数一，原导子 $2p>1$ 所留单位仅 $\{\pm1\}$，已在中心，故无需再除掉共同的二因子。令 $H(m)$ 对应各 $C_{q+1}$ 的唯一 $p$ 阶商。$H(m)/K$ 阿贝尔，分解为原群 $G_0$ 的唯一素于 $p$ 提升与各 $C_p$ 的直积。$H(m)/H$ 为 $p$-扩张；$E[p](H(m))=0$，因为 $H$ 中的完整剩余像是非平凡标量群 $\{(t,t)\}$，其阶 $p-1$ 与该扩张次数互素。

从 $P$ 的同一 adelic CM 基点在每个 $q\mid m$ 取一条降邻边，保留全部旧测试和含 $p$ 的原生邻边，得到真实 $2pm$-CM 点经同一映射及同一旧迹之像。再对各 $q$ 的上述素于 $p$ 部分取迹得 $P(m)\in E(H(m))$，$P(1)=P$。有
$$
 N_qP(m)=0,\qquad
 \operatorname{red}_{w}P(m)=\frac{q+1}{p}\operatorname{Fr}_q
                 \operatorname{red}_{w}P(m/q)
 \qquad(q\mid m).
 \tag{4}
$$
在第一式可把原有理模参数化取为 $[x]-\xi$ 的固定整数倍之后到最优商的映射，$\xi$ 为 Hecke 不变的度一 Hodge 类。这保证点上的真 Hecke 特征关系；换成原始固定基点只加常点，且所有用处均可先在 $\mathbf Z_p[G_0]$ 作非平凡 Teichmüller 幂等投影而消去它。确实，在惰性 $q$ 的局部树上 $C_{q+1}$ 简单传递地遍历全部 $q+1$ 个邻点，和是 $T_q$ 对点的作用，$a_q(E)=0$。这证明未取素于 $p$ 迹前的范数关系，并给 (4) 第一式。局部 $q$ 在对端导子 $2pm/q$ 的环类域完全分裂，因为理想 $(q)$ 由有理数生成；新 $q$ 部分全分歧。在特征 $q$，父 CM 曲线超奇异，秩 $q$ 子群概形是唯一的 Frobenius 核（超奇异椭圆曲线的 $a$ 数一）。子点连同 prime-to-$q$ 标志正是父点的 $q$-Frobenius 像。紧化曲线的有理模映射与约化相容；素于 $p$ 的新迹有 $(q+1)/p$ 个相同约化项，故得第二式。可排除固定模型的有限个坏素数。全体旧互反平移也逐一满足该式，因全部对应与模映射均由 $\mathbf Q$ 定义。旧层若以较细 toric 稳定子给出，先在旧处作固定环类紧子的迹平均成为同一固定模映射，再加新 $q$-边；不同素处的平移和迹交换。等价地在细曲线的所有旧分支作同样两种对应再取相同有限和。

选 $C_p$ 的生成元 $\sigma_q$，设 $D_q=\sum_{j=0}^{p-1}j\sigma_q^j,\ D_m=\prod_{q\mid m}D_q$。由 $(\sigma_q-1)D_q=p-N_q$ 与 (4)，$D_mP(m)\bmod p$ 在 $\operatorname{Gal}(H(m)/H)$ 下不变。其点 Kummer 类由 $E[p](H(m))=0$ 唯一下降为 $H^1(H,E[p])$ 的元素。作 $G_0$ 的 $e_{\eta^{-1}}$ 及两个 CM 投影，再用素于 $p$ 扭转下降，得 $\kappa_m^j\in H^1(K,W_j)$。当 $m=1$ 恰是实际点的指定扭转 Kummer 类。

在 $v\nmid mp$ 的好处这些类未分歧：辅助扩张在此不分歧，点的 Kummer 类已未分歧。固定加性处两个 $W_j$ 均有非平凡惯性，$H^1(K_v,W_j)=0$。在 $137$，两个 CM 特征的惯性均是同一非平凡二次号，$\eta$ 在此无分歧。在二处两原 CM 惯性特征在标量 $-1$ 上均取 $-1$，而其商为一；例如最大阶 Gaussian 字符在 $1+(1+i)^2\mathcal O_{K,2}$ 上取遍 $\{\pm1\}$。在二处此符号来自 pro-2 野惯性，对 $p\ne2$ 用 inflation–restriction 即消去全部局部余同调。在 $137$ 惯性作用为阶二，先去野惯性，再用 tame 惯性为 procyclic，非平凡的素于 $p$ 特征没有惯性余同调或不变元。

在 $p$ 处，各非 formal 槽上原点 Kummer 局部像为零。事实上 $H/K$ 在两处全分歧且剩余度一，$H(m)/H$ 为 $p$ 次幂扩张，$E$ 的普通 étale 剩余 Frobenius $\bar\alpha\neq1$（有理二挠和 Hasse 界）在剩余度为 $p$ 次幂时仍非一。故相应 étale 部分既无点模 $p$ 也无剩余不变元，下降不会生成一个局部类。formal 槽的残余条件取满。于是 $\kappa_m^j$ 在 $m$ 外均在所列 $S(W_j)$ 的局部条件。

## 惰性有限—奇异关系交换两个 CM 槽

在 $q\mid m$ 取 $H$ 上的一个素位，$H(m/q)$ 在此完全分裂。写 $\partial_q$ 为在一个映到 $\sigma_q$ 的 tame 惯性元处求值，$\alpha_q$ 为对未分歧类在 $q^2$ 算术 Frobenius 处求值。通过同一剩余域 $\mathbf F_{q^2}$ 的良好约化识别 $E[p]$，有
$$
 \partial_q\kappa_m^1=\operatorname{Fr}_q\,\alpha_q\kappa_{m/q}^2,
 \qquad
 \partial_q\kappa_m^2=\operatorname{Fr}_q\,\alpha_q\kappa_{m/q}^1
 \tag{5}
$$
至多差生成元及扭转标架的非零标量。

给出点层的计算。写 $Q_m=D_mP(m)$，取 $pR=Q_m$。对 $g\in G_H$，由不变性有唯一 $A_g\in E(H(m))$ 使 $pA_g=gQ_m-Q_m$，故 $gR-R-A_g$ 代表下降类。对上述 $q$-惯性元 $g$，有 $A_g=D_{m/q}P(m)$，而 $\operatorname{red}(gR-R)=0$。因此奇异值是 $-\operatorname{red}(D_{m/q}P(m))$。在 $m/q$ 层用 $q^2$-Frobenius 计算有限值，因它固定 $H(m/q)$ 且在超奇异 $E/\mathbf F_{q^2}$ 上等于 $[-q]$，有限值正是
$-((q+1)/p)\operatorname{red}(D_{m/q}P(m/q))$。用 (4) 即得完整关系。逐项的旧 $G_0$ 标志满足同一约化公式，群幂等元可由整数系数模 $p$ 表示从而与这次约化交换。最后 $\operatorname{Fr}_q$ 交换 $E[\pi]$ 和 $E[\bar\pi]$，因为 $q$ 在 CM 域惰性。由此必须在 (5) 的右端读**另一**槽。

在此明确检验 (5) 的 $\eta$ 标签。固定 $w$ 的嵌入 $H(m)\hookrightarrow\overline{\mathbf Q}_q$，并对每个 $\tau\in G_0$ 取其唯一素于 $p$ 部分的提升，对 $\gamma\in\operatorname{Gal}(H(m/q)/H)$ 取其与 $q$ 分量平凡的提升。在 $w'=(\tau\gamma)^{-1}w$ 对原邻边使用 (4)，再经 $\tau\gamma$ 的剩余域间 $\mathbf F_q$-同构搬至 $w$，该同构与 $x\mapsto x^q$ 交换。故
$$
 \mathrm{red}_w(\tau\gamma P(m))
 =((q+1)/p)\operatorname{Fr}_q\,\mathrm{red}_w(\tau\gamma P(m/q))
$$
逐项成立。先对 $\gamma$ 取 $D_{m/q}$ 的整数系数；对每个 $\tau$ 作上述奇异和有限两次求值，至此两边已在 $E[p]$ 中。再同以 $c_\tau=\eta(\tau)/|G_0|\in\mathbf F_p$ 加权，标量与 $\operatorname{Fr}_q$ 的群同态交换。$q$ 在 $H/K$ 分裂，故 $q^2$-Frobenius 和所取 tame 惯性在 $\eta$ 的核内，固定扭转标架。这里只施用 $E/\mathbf F_q$ 的 Frobenius 态射逐点作用；从未用会移动素位并把 $\tau$ 换为 $\tau^{-1}$ 的全局复共轭来换指标。唯一的交换是该 Frobenius 对 CM 幂等元 $e_1,e_2$ 的交换，故两边确实是同一 $\eta$。

## 两次 Chebotarev 选择与全局对偶

四个 $G_K$ 剩余字符 $W_1,W_2,W_1^*,W_2^*$ 两两不同。写成 $a^r b^{1-r}$ 时指数依次为 $u+1,u,-u,1-u$。任何错误的一对相同要么给 $1=0\bmod n_0$，要么给 $2u=0,\pm1\bmod n_0$；忠实且 $n_0>2$ 为偶数排除了它们。

这里所需的惰性素数选择可直接证明。把有限多个同类字符 $W$ 的线性独立全局类限制到 $L=K(E[p])$，成为到 $W$ 的独立 $\mathbf F_p$-线性同态，因为 $L/K$ 次数素于 $p$。共同平移像对于维数 $d$ 的独立类是整个 $W^d$，否则某个非零线性组合为零。对不同的残余特征以 $G=\operatorname{Gal}(L/K)$ 的幂等元分离，加入复共轭后同时有完整的共轭空间。取有理 Frobenius 在 $L/\mathbf Q$ 等于一个复共轭，改变其提升所得平方，在每对 $W^d,(W^c)^d$ 上遍历全固定对角线；投影到任一侧为满射（平方平移量为 $x^2+(1+x)v$）。因此可给每个已选同类独立基的局部值指定任意值，另一共轭侧只须取对应的共轭值。进一步规定 $q=-1+p\bmod p^2$：上述平移模均非平凡，没有 $G$-平凡商，因而与 $L(\mu_{p^2})/L$ 无共同非平凡子扩张。这时 Chebotarev 给避开固定有限集、且 $v_p(q+1)=1$ 的真正惰素数。该论证可用于已在有限辅助素数分歧的类，只需避开这些素数。

写 $i'\ne i$。若 $y\ne0$ 属于 $S(W_{i'}^*)$，选惰 $q$ 使 $\alpha_q z_i\ne0$、$\alpha_q y\ne0$，这两组的特征连同其共轭互异。由 (5)，$\partial_q\kappa_q^{i'}\ne0$。将 $\kappa_q^{i'}$ 与 $y$ 作全局 Tate 对偶：除 $q$ 外每处两局部条件互相正交；在 $q$ 处两个局部一维模皆平凡，$q^2\equiv1\bmod p$，非零奇异类与非零未分歧类配对非零。有限—未分歧、奇异—有限间的此配对是局部 Tate 对偶的一维完美配对。违反全局互反，因此 $S(W_{i'}^*)=0$。

若 $y\in S(W_i^*)$ 与非零 $z_i^c$ 独立，先对同一特征的独立对 $z_i,y^c$ 选 $q$ 使 $\alpha_q z_i\ne0,\ \alpha_q y=0$。于是 $\kappa_q^{i'}$ 在 $q$ 奇异非零，特别是一个非零全局类。再选 $r\ne q$ 使 $\alpha_r\kappa_q^{i'}\ne0,\ \alpha_r y\ne0$，此时两组特征连同其共轭互异。由 (5) 有 $\partial_r\kappa_{qr}^i\ne0$。将 $\kappa_{qr}^i$ 与 $y$ 配对，在 $q$ 处 $y$ 为零，在 $r$ 外其余处也全为零，而 $r$ 处非零，再次矛盾。故 $S(W_i^*)=\mathbf F_p z_i^c$。取复共轭即得 (1)。

## 回到通常邻群及全阶支撑的计数

相邻负号权二新形式为 $\theta((\psi^c\chi_p)^c)$，$\chi_p=\omega(a/b)$。在 $u=1$，$W_2=b\bar\chi=a$ 上的局部条件正是该相邻曲线的 usual residual 条件经 Shapiro 到 $K$ 的单线条件。具体地，两处 Hodge 方向为 $0,1$；两剩余局部线皆无不变元和二阶余同调，故 Hodge 零方向局部条件严格，Hodge 一方向局部条件满，如负号邻曲定理。于是标记 $\lambda$-Selmer 维数为一。邻阿贝尔簇的 $\mathcal O_{F_p^-}$-秩为一、剩余无有理点，故通常 $\Sha(A_p^-/\mathbf Q)[\lambda]=0$。用[R1166](R1166-negative-neighbour-selmer.md) 的负号邻曲维数反射 $s'\in\{s,s+2\}$，原 $s=\dim\Sha(E/\mathbf Q)[p]=0$，从而整个通常 $p$-初级群为零。按 (3) 的 Miller 配对恒等式，这给 (2)。

一般的 $u$ 有一处需要不同于原生 $u=1$ 的局部检查。在 $\pi$，$a|_I=\omega,\ b|_I=1$，$W_1,W_2$ 的惯性分别为 $\omega^{u+1},\omega^u$。其对偶惯性分别为 $\omega^{-u},\omega^{1-u}$。由于 $(u,n_0)=1$，仅在 $u\equiv-1,1\bmod n_0$ 的两例中有可能出现平凡惯性。分别代入可见该平凡惯性线就是原曲的非异常 étale 剩余特征 $a$ 或 $b$ 的当地未分歧线（例如 $u=-1$ 时 $W_1=b$）；其 Frobenius 非一。共轭处相同。因此所有标签的这些局部 $H^0,H^2$ 仍为零，每一维 $H^1$ 都恰一维。前一段的 de Rham 有理有限局部条件和传播到实际剩余格的论证对每个 $u$ 都成立。在 $\mathbf Q$ 的新形式表示模所选 $\lambda$ 仍绝对不可约，因为其两个 $K$-特征互异且被复共轭交换。可取有整 Hecke 系数环作用的饱和模型；任一稳定格的局部同质性来自剩余不可约。由此没有以一个形式局部条件代替相邻模阿贝尔簇的真实 $\lambda$-下降。

对每个忠实标签，有 $L(\psi^c\chi_p^u,s)$ 与 $L(\psi\chi_p^u,s)$ 的一正一负因子。$u\equiv1\bmod4$ 时前者属于负号轨，$u\equiv3\bmod4$ 时后者属于负号轨。负号轨每个解析秩一，正号轨的中心值皆非零。非零残余点投影在其对应一维表示的特征零 usual 群中亦非零：$H$ 无 $p$-挠，素于 $p$ 的群幂等元及 CM 幂等元作用于整点完成，非零模 $p$ 保证其有理化非零。它的有限阶扭转 Kummer 类在 $K$ 处处满足 Bloch–Kato 有限条件，因为可先限制到扭转字符核再由次数素于 $p$ 的通胀限制下降。正号轨的通常有理 Selmer 群是零：对应权二模阿贝尔簇解析秩零，Gross–Zagier–Kolyvagin–Logachev 给秩零和有限通常 Sha，按 Shapiro 其所选 Hecke 位的诱导表示即该 $K$-线；也可直接使用有理有限局部条件的 Shapiro。故唯一可有该点投影的槽是负号槽。由 (1) 同时得其负号残余邻 Selmer 维数一、正号残余邻 Selmer 维数零。

$p$ 完全分裂在 $\mathbf Q(\mu_{n_0})$。每个权二邻轨的系数域是 $\mathbf Q(\mu_{n_0})^+$。确实 Fourier 系数是诱导特征的迹，来自 $\mathbf Q(i,\mu_{n_0})=\mathbf Q(\mu_{n_0})$，并因平凡 nebentypus 为实；固定 $i$ 的自同构把 $\chi_p$ 换为 $\chi_p^v,\ v\equiv1\bmod4$。若诱导表示不变，其在 $G_K$ 上的两个特征集合不变，不同无穷型排除交换，故 $\chi_p^{v-1}=1$，即 $v=1$。再合成复共轭说明完整稳定子恰为 $\{1,-1\}$。在一个固定标记上相应 $\lambda$ 由无序对 $\{u,-u\}$ 确定。每个 $\lambda$ 被计至多二次。真实点全阶支撑定理已给至少 $(1/2-o(1))\varphi(n_0)$ 个标签，而 $[F_p^-:\mathbf Q]=\varphi(n_0)/2$，故有 (3)。这里既没有对未知单个标记作概率假设，也没有从同一 $\lambda$ 的不同表示重复造出新素位。

有限—奇异构造的经典出处可对照 Castella–Hsieh, *Heegner cycles and p-adic L-functions*, Math. Ann. 370 (2018), §7.1–7.5。本文在 CM 剩余两线情形给出独立的 (4)、(5) 及两次惰素下降；不调用其中需要交域或像条件的通用上界。[原文](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf)
