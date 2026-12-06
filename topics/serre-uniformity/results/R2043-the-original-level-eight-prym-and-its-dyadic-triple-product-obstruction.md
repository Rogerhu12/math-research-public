# R2043：原八级Prym、真实旋转轨和二处三重积障碍

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。**已证明。** 真乘子 $p$ 的八级曲线给几何同源于 $E_{-2}^2$ 的二维Prym；全部原 $p+1$ 邻点在其真实MW空间两两差非挠。本文给出其 $\mathrm{GL}_2\otimes\mathrm{GL}_2$ 下降和准确nebentypus，并证明所列BSV直接消费者的原假设不满足。它是一个新原对象和明确的消费者缺口，不是异常点的统一排除。

来源：[完整推导](../notes/2026-12-07-the-true-level-eight-prym-its-octahedral-tensor-and-the-dyadic-obstruction.md)（01e329fa23c7657b424e74e37ec85a52c80b99db）；下文保留全部证明。

2026-12-07（台北）。对非 CM 的原 $E/\mathbf Q$、原异常 $p>37$，用 $K$ 表示原非裂 Cartan 商域，$H=\mathbf Q(\mathbf P E[p])$，$C=\operatorname{Gal}(H/K)$。$L=\mathbf Q(\sqrt{-2})$。以下完整描述的目标是有原标记的扭曲 Prym；得到一个真实 Mordell–Weil 轨及其四维表示。未从此证明全体异常素数有界。

## 1. 八级的两个几何因子

在几何连通的满辛八级曲线上，$G=\mathrm{SL}_2(\mathbf Z/8)/\{\pm I\}$ 阶192，模曲线 $X$ 有24个尖、宽8，亏格5。若 $H^0(X,\Omega)$ 有一条全 $G$ 稳定直线，则该微分在交换子群下不变，来自 $X/[G,G]$。$\mathrm{PSL}_2(\mathbf Z)$ 的交换化为 $C_6$，由 $T$ 生成；$G$ 中 $T^8=1$，故剩余交换化阶至多2。相应二重盖仅在 $1728$ 和尖处分歧，亏格为零。故没有这样的线。

中心元 $z=5I$ 在 $X$ 上自由。尖的稳定元是幺幂的，非平凡标量 $5I$ 不与它们共轭；几何椭圆点的两个稳定子由非中心的二阶元、三阶元生成。故商曲线亏格3。把参数作八倍缩放，$\Gamma(8)$ 对应于 $\Gamma_0(64)$ 中 $a,d\equiv\pm1\bmod8$ 的同号子群；添 $5I$ 后全部单位对角出现，因单位模8各自平方为1。由此 $X/\langle z\rangle$ 几何上为 $X_0(64)$，其 Jacobian 几何同源于三份 $\mathbf Q(i)$-CM 椭圆曲线。后一句亦由水平32/64新旧分解或 Bars–Kontogeorgis–Xarles §§4–5 得出。[作者原文](https://arxiv.org/abs/1207.2273)

另一个 Prym 因子维二。令 $V=\ker(G\longrightarrow \mathrm{PSL}_2(\mathbf Z/4))=\mathfrak{sl}_2(\mathbf F_2)$，写矩阵为 $(u,v;w,u)$，字符以 $(a,b,c)$ 对应 $(-1)^{au+bv+cw}$。$T,S$ 对偶作用分别为 $(a,b,c)\mapsto(a,b,a+b+c),(a,c,b)$。$V$ 平凡部分维零，因 $X(4)$ 亏格0。$a=0$ 的三非零字符同轨，正部分各一维；$a=1$ 有固定字符 $(1,1,1)$ 和一条长三轨，所以负部分由固定字符出现两次。这里 $z$ 对应 $I\in V$。负部分在 $G$ 下不可约，因没有稳定直线。

以 $\zeta=e^{2\pi i/8}$，$T$ 的两个不动尖由原始向量 $(1,0),(3,0)$ 模同时变号给出，两处切乘子均为 $\zeta$（两首系数平方皆1）。$T$ 不固定内部点。全纯 Lefschetz 的一维迹公式及复共轭给 $H^0(\Omega)$ 的迹 $1-2/(1-\bar\zeta)=i(1+\sqrt2)$。在正部，$T$ 置换三字符之二；固定线字符 $(0,0,1)$ 上 $T^4=1$，所以迹为四次单位根。负部维二，迹绝对值至多2，迫正迹为 $i$，负迹为 $i\sqrt2$。$T^4=-1$ 在负部，故两根是 $\zeta,\zeta^3$。于是端同态 $T+T^3$ 在负部所有全纯微分上同作 $\sqrt{-2}$。其平方为 $-2$，为同一 CM 嵌入纯型 $(2,0)$；取格的有理 $L$ 基即可同源分解为 $E_L^2$，其中 $E_L/\mathbf Q$ 任取固定 CM 阶为 $\mathcal O_L$ 的模型。其射影几何像为 $S_4$：$V$ 标量，$\mathrm{PSL}_2(\mathbf Z/4)=S_4$，两本征值之比为阶四，无真商可保留此阶。

## 2. 原源曲线的张量下降

取乘子 $p$ 的真标记曲线 $X_E^{(p)}(8)$，其点为 $(E',\alpha:E[8]\simeq E'[8])$ 满足 Weil 配对乘子为 $p$。标量 $z$ 在 $\mathbf Q$ 上下降，设 $P_E=(1-z)\operatorname{Jac}(X_E^{(p)}(8))$。由§1，$W=\operatorname{Hom}^0(E_L,P_E)$ 是 $L$ 上二维有限像半线性 Galois 模；有限性来自映射群有限秩及一组基在有限域定义。来自有理极化的正定 Hermitian 型使线性元幺正，反线性元反幺正。选正交等长复基，设 $J(x,y)=(-\bar y,\bar x)$，其射影为 Hermitian 正交补 $j$，与所有射影等距元交换。写 $\chi_L$ 为二次号，
$$
 \bar h(g)=\mathbf P(W(g))j^{(1-\chi_L(g))/2}.
$$
这是有限像复线性射影表示。它正规化几何 $S_4$，而 $\mathrm{PGL}_2(\mathbf C)$ 内 $S_4$ 自正规：其自同构均内，中心化子平凡，例如两个不同轴的三阶旋转的中心化子交平凡。复共轭的反幺正作用平方为1，不能射影等于 $J$，因任一 $aJ$ 平方为 $-|a|^2$。故复共轭射影像为非凡对合。Tate 的有限像提升给奇的 $h$；不可约时其可解射影像给权一形式，在可约情形取实际的一维分量。选幺正提升和嵌入 $\iota:L\hookrightarrow\mathbf C$，$W_\iota|_{G_L}=h|_{G_L}\otimes\eta$，$\eta$ 是有限角色。$\psi$ 为固定 $E_L$ 同侧 CM 角色，于是张量诱导恒等式给
$$
 V_\ell(P_E)_{\overline{\mathbf Q}_\ell}
 \ \simeq\ \operatorname{Ind}_{G_L}^{G_\mathbf Q}(\psi\eta)\otimes h.
$$
有限像提升可用Tate定理，亦见 Stefan Patrikis, *Variations on a theorem of Tate* (2014), [Theorem 2.1.1及Proposition 2.1.4](https://arxiv.org/pdf/1207.6724#page=19)：对有限射影像，其证明给有限阶行列式，故提升像仍有限。权一可解像用Langlands–Tunnell，准确陈述见 Andrew Wiles, *Modular elliptic curves and Fermat’s last theorem* (1995), [Theorem 5.1, p.541](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=100)。$\eta$ 随实际的源扭曲和所选提升，不能固定为平凡角色。

由 $JHJ^{-1}=(\det H)^{-1}H$（$H$ 幺正），复共轭 $c$ 满足
$\eta(g)\eta(cgc^{-1})=(\det h(g))^{-1}$ 于 $G_L$。令 $f=\operatorname{AI}_{L/\mathbf Q}(\psi\eta)$。它的 nebentypus 是 $\eta\circ\operatorname{Ver}$，因 $\operatorname{Ind}\psi$ 正是固定椭圆曲线。$c$ 的转移为1，$\det h(c)=-1$，故
$$
                 \omega_f\det h=\chi_L.
$$
原旋转 $\lambda$ 的二面体诱导行列式为 $\epsilon_K$，所以整个三重积的 nebentypus 是 $\chi_L\epsilon_K$。换提升只重新分配角色，不改变这个等式。

## 3. 二处排除直接使用 BSV

Bertolini–Seveso–Venerucci 的 Theorem B 先要求三个 nebentypus 之积为1，Assumption 1.3 又要求三个原始导子最大公约数为1，以及辅助素所需的普通性与可分性等。[论文 pp. 317–321](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4) $K\ne L$ 时第一项已经失败。以下核 $K=L$ 时第二项确实失败。$f$ 与 $\operatorname{Ind}_K\lambda$ 的导子均被 $\operatorname{disc}L=-8$ 的绝对值整除，由二次域诱导的导子判别式公式。

在几何 $S_4$ 上，$\bar h(g)$ 的共轭作用是原 $\rho_{E,4}(g)$ 的共轭作用：换 $p$ 乘子的基只统一共轭，修正用的正交补 $j$ 与几何群交换。这也可直接用模8标记自同构 $\alpha\circ u\mapsto\alpha\circ \rho_{E,8}(g)u\rho_{E,8}(g)^{-1}$ 再模4。$\operatorname{PGL}_2(\mathbf Z/4)$ 中 $\mathrm{PSL}_2(\mathbf Z/4)\simeq S_4$ 的中心化子只有 $1,c_0$，其中 $c_0=I+2A$、$\bar A$ 的最小多项式为 $x^2+x+1$。事实上模2先得单位，而模2共轭 $A$ 只可差标量；枚举 $\mathrm{GL}_2(\mathbf F_2)$ 的两个标准生成元给两个类 $0,\bar A\bmod \mathbf F_2I$。$\det c_0=-1\bmod4$，它不保持任何自由秩一模4直线，否则 $\bar A$ 有 $\mathbf F_2$ 本征线。

若 $\bar h$ 在2不歧，置 $U=\mathbf Q_2^{\rm nr}$。$E[2]$ 在 $U$ 全有理，原射影四挠惯性恰为 $\{1,c_0\}$，由行列式识别为 $U(i)/U$。在每个非零二挠点上的两条四阶循环提升均被 $c_0$ 交换。写三根为 $e_i$，半点横坐标 $e_i\pm\sqrt{(e_i-e_j)(e_i-e_k)}$，故三份根号的平方类均为 $-1$。取任意两者之比，得 Legendre 比 $\lambda$ 及 $1-\lambda$ 的赋值均偶，任何三根重排同样成立。

另一方面原 $\epsilon_K$ 在2分歧，潜乘法惯性在原项目 $p$ 像平凡，潜普通时特殊自同构仅标量，均与分歧不合。因此原曲线潜好超奇异，$v_2(J)>0$。真有限惯性 $I$ 忠实进入二特征的 $\mathrm{SL}_2(\mathbf F_3)$，且其二次商 $\epsilon_K$ 非平凡、杀掉中心。如果 $3\mid |I|$，项目 $I$ 是 $A_4$ 的阶被6整除的子群，只能为 $A_4$；它没有二次商，矛盾。取得好约化所需惯性指数素于3，故 $3\mid v_2\Delta$；任意二扭改变判别式赋值 $0\bmod3$。若三根缩放后 $\lambda,1-\lambda$ 均为单位，Legendre 判别式的赋值是4，矛盾。否则重排取 $t=v_2\lambda>0$，$v_2J=8-2t>0$，$3\mid4+2t$，并且 $t$ 为偶整数。区间 $0<t<4$ 无解。因此 $\bar h$ 在2真分歧，每个提升导子也有2。三份原导子都偶。这里仅排上述定理的直接使用，其他正秩或解析工具需独立付款。

## 4. 实际原轨的非挠性

对原 $E[p]$ 的每条线 $D$，真点
$$
        P_D=(E/D,\phi_D|_{E[8]})\in X_E^{(p)}(8)(H)
$$
可直接在原射影域上定义。不同 $D$ 给不同靶 $j$：若两靶同构，合成对偶和该同构所得原端自同态范数 $p^2$，非 CM 迫为 $\pm p$，从而两核相同。实际态射 $\iota(P)=[P-zP]$ 入 $P_E$。$X$ 非双曲：双曲对合中心化 $z$，在 $X/\langle z\rangle=X_0(64)$ 上诱导非平凡对合，其商属零，与 $X_0(64)$ 的非双曲 Fermat 平面四次式矛盾。$\iota(P)=\iota(Q)$ 时 $P+zQ\sim Q+zP$；无 $g^1_2$ 且 $z$ 自由，迫 $P=Q$。微分亦单射，因正则典范映射嵌入，$P,zP$ 上的典范评价不成比例。上述结论在除去有限固定素数的好特征同样成立。

原曲线在 $p$ 潜好超奇异；取得好约化后，全部循环 $p$ 核有相同的特殊群概形 $\ker(\operatorname{Fr})$，同一原八挠标记经商给同一特殊标记。因此全部 $\iota(P_D)$ 约化相同。原 $E[8]$、单位根与一个固定几何同源 $P_{E,\overline{\mathbf Q}}\sim E_L^2$ 的解扭复合域可取次数绝对有界的 $F$，因为标记扭仅由有限八级结构决定。若需要在 $p$ 取原 $E$ 的好模型，可再作有界次数局部扩张。由于 $[H:\mathbf Q]\mid2(p+1)$，这些局部域的绝对分歧指数皆整除 $C!(p+1)$，$C$ 为固定常数。充分大 $p$ 时不能被 $p-1$ 整除。固定 CM 曲线 $E_L$ 在 $p$ 好，形式群中非零 $p$ 挠的赋值在分裂、惰性时分别为 $1/(p-1),1/(p^2-1)$（普通 formal height 1 或未歧 CM Lubin–Tate height 2）。两者在该局部域均不可能。同源的固定度数可避 $p$。好模型形式核中也无素于 $p$ 的挠。因此 $\iota(P_D)-\iota(P_{D'})$ 是挠点当且仅当 $D=D'$。

特别原旋转在这些点所张的有理 MW 空间忠实，出现的旋转字符的阶的最小公倍数为 $|C|$。在普通意义的多个素因子时，此信息独自不能选定一个精确 $|C|$ 阶字符。若另有原点 $p$ 处同 $j$ 好二扭，可直接沿用 R2021 的第一形式商：在完整素于 $p$ 标记的 Katz–Mazur 模型上，固定原源的 $p+1$ 支在对面的目标局部参数有阶 $1/(p+1)$，第一商由真实惯性的本原字符排列；上述 $d\iota$ 单射使其首项非零，原有限同源和无 $p$ 挠论证把非零第一商送到实际非挠。本段使用 R2021 的该局部假设与标定。对全 $J$ 的结论仍为前段。反向消费者必须控制同一个 $P_E(H)$ 中的实际旋转分量；二处导子相交使§3的直接三重积秩判据不能支付这一环节。
