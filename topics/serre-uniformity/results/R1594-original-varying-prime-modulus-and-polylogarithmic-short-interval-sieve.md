# R1594　四列完幂在短区间内的变动素模与多对数上界

2026-11-30；Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。

**状态：已证明下述短区间计数界；它没有给有限性或主问题的完成证明。**

固定 $d=19,43,67,163$ 之一，沿用 R1336、R1337 的有理整点 $G=G_d$、$M_d:y^2=x^3+(3d)^3$ 与分母列 $B_n$。记 $\beta=500/167<3$。对每个 $\epsilon>0$，长度为 $H\ge3$ 的任一整数区间 $I$ 满足
$$
 \#\{p\in I:p\text{ 为素数且 } B_p(G)=Z^p>1\}
 \ll_{d,\epsilon}(\log(2H))^{\beta+\epsilon}.                  \tag{1594.1}
$$
同界适用于计数 $t\in I$ 中使 $p=3^k t-1$ 成为这种素数的整数，常数对全部 $k\ge0$ 一致。若需 $k=v_3(p+1)$，再限 $3\nmid t$。

更一般地，取指标 $n=t$ 或 $n=3^k t-1$。只数 $n>0$。可以不要求指标为素数，也不要求任意两个指标选择相同的幂次。对任意 $\delta,\epsilon>0$ 有
$$
 \#\{t\in I:\text{存在素数 }p>(\log(2H))^{\beta+\delta},
                        \ B_n(G)=Z^p>1\}
 \ll_{d,\epsilon,\delta}(\log(2H))^{\beta+\epsilon}.            \tag{1594.1a}
$$
这计数的是不同指标，每个指标只需选择一个实际证人 $p$。取 $I=[1,X]$ 即给全区间界。对于满足原条件的单个指标，大筛中的差积不再给出矛盾。

## 1　许多不同的素模都整除原生成元的约化阶

写 $\theta=667/1000$，取固定 $D=12d$。对充分大的 $Y$ 有
$$
 \#\{q\le Y:q\text{ 素},\ q\equiv-1\bmod D,\
                L=P^+(q+1)>Y^\theta\}\gg_D Y/\log Y.             \tag{1594.2}
$$
此处使用仓库另一课题 R126 的已证解析输入，证明只取该输入，不转用其曲线或 Heegner 点。Fouvry (1985), *Théorème de Brun–Titchmarsh; application au théorème de Fermat*, Th. 1、3，印刷 pp.383–386、397、399–400 和 §VI：位移 $q-a$ 取固定 $a=-1$；筛中的额外固定进程由模三换为模 $D$，主项同时乘 $1/\varphi(D)$。Fouvry–Tenenbaum (1996), *Répartition statistique des entiers sans grand facteur premier dans les progressions arithmétiques*, 作者修正版 §3.4、Lemma 3.5 后的更正把原阈值 $0.6687$ 改为 $0.6683$。这里用的 $0.667$ 及相应严格积分余量由 R126 的固定进程证明 §1 给出。式 (1594.2) 为截至 $Y$ 的累计下界。只需 $q>Y^\theta-1$，以下不取相邻两个累计下界的差。

[固定进程的完整证明](../../rank2-sha-infinitely-many-p/notes/2026-11-12-fixed-progression-large-factors-and-two-local-signs.md)；[Fouvry 原刊](https://doi.org/10.1007/BF01388980)；[Fouvry–Tenenbaum 作者修正版](https://tenenb.perso.math.cnrs.fr/PPP/RepStatS(x,y).pdf)。

$M_d$ 在这些 $q$ 均好。因 $q\equiv2\bmod3$，逐个 $y$ 取唯一立方根，得 $\#M_d(\mathbf F_q)=q+1$。记 $n_q=\operatorname{ord}(\bar G)$。若 $L\nmid n_q$，则
$$
 n_q\mid (q+1)/L\le 2Y^{1-\theta}.
$$
这里 $L^2>q+1$；事实上由 $L\nmid n_q$ 和 $n_q\mid q+1$ 已够。在选定好整模型上 $q\mid B_{n_q}$。取 $U=\lfloor2Y^{1-\theta}\rfloor$。由固定点的规范高度及有界的朴素高度差，
$$
 \sum_{n\le U}\log B_n\le\tfrac12\sum_{n\le U}h(x(nG))\ll_d U^3.
$$
把 $B_n=1$ 也包括进来。每个被删的不同 $q$ 贡献 $\log q\gg\log Y$，故最多删去 $O_d(Y^{999/1000}/\log Y)$，严格小于 (1594.2) 的主数量级。

同一 $L>Y^\theta$ 最多配 $O(Y^{1-\theta})$ 个 $q$，因为 $q=uL-1$。因此可以选取素数集合 $\mathscr L=\mathscr L_d(Y)$，每个 $L$ 指定一个上述实际 $q_L$，使
$$
 L\mid n_{q_L},\qquad \#\mathscr L\gg_d Y^\theta/\log Y,\qquad
 S:=\sum_{L\in\mathscr L}\log L\gg_d Y^\theta .                  \tag{1594.3}
$$

## 2　每个素模上实际容许至多 $O(\sqrt Y\log Y)$ 个剩余类

令 $q=q_L$。因 $q\equiv-1\bmod d$，二次特征 $(-d/q)=(q/d)=-1$，固定 CM 曲线 $A_d$ 的好约化在 $q$ 超奇且迹为零。在 R1336 适用范围内取同指标解 $p>2\sqrt Y$。若 $q\nmid B_p$ 且 $q\ne p$，R1336 §2 给原 $\mathcal F_p$ 在 $q$ 好，(PM.2) 给迹模 $p$ 为零。Hasse 界迫整数迹为零。若 $q\mid B_p$，则 $[p]\bar G=O$，把这一个点列入容许集。若 $q=p$，由 $\#M_d(\mathbf F_q)=q+1$ 得 $[p]\bar G=-\bar G$，而
$$
 j(-\bar G)=j(\bar G)=j(A_d)\pmod q,\qquad j=\big(-4x/d\big)^3.
$$
此情形也在容许集，毋须用剩余特征处的好位 Frobenius 比较。

Schoof (1987), *Nonsingular plane cubic curves over finite fields*, Th. 4.6(iii)，印刷 pp.194–195，给素域 $\mathbf F_q$ 上迹零的曲线同构类数 $H(-4q)$。我们只数可由这些曲线给出的 $\mathbf F_q$ 有理 $j$ 值，故至多 $H(-4q)\ll\sqrt q\log(2q)$。为明确此界，当 $q\equiv3\bmod4$ 时这里只涉及判别式 $-q,-4q$ 的阶。约化二元型的首项 $a\ll\sqrt q$，其 $b$ 满足 $|b|\le a$ 和判别式模 $4a$ 的平方同余。奇素幂处至多两根（$q\nmid a$），在二处对 $-q$ 至多四根；对 $-4q$ 先写 $b=2b'$，读 $b'^2\equiv-q\bmod a$。故总数 $\ll\sum_{a\ll\sqrt q}2^{\omega(a)}\ll\sqrt q\log(2q)$。[Schoof 原文](https://reneschoof.github.io/cubiccurves.pdf#page=12)。

在实际循环群 $\langle\bar G\rangle$ 上，映射 $j=(-4x/d)^3$ 次数六，每个所允许的有限值至多给六个点。加上 $O$，指数模 $n_q$ 至多有 $6H(-4q)+1$ 个容许剩余。再沿 $L\mid n_q$ 投到模 $L$，得到一组 $\mathscr A_L\subset\mathbf F_L$，同时包含所有上述 $p\bmod L$，并且
$$
 |\mathscr A_L|\le V=C_d\sqrt Y\log(2Y).                         \tag{1594.4}
$$
这里对每个 $L$ 均使用 §1 已选定的那个 $q_L$，且 $\mathscr A_L$ 与待测指数无关。

## 3　同一组指标的整数差积

令 $\mathscr P$ 为 $I$ 中所有大于 $2\sqrt Y$ 且在 R1336 统一阈值以上的同指标解，$N=\#\mathscr P$。若 $N\ge2$，整数差积给
$$
 \sum_{L\in\mathscr L}\log L\,
 \#\{(p_1,p_2)\in\mathscr P^2:p_1\ne p_2,\ p_1\equiv p_2\bmod L\}
 \le N(N-1)\log(2H).
$$
因为每一对使用互异的素因子，积不超过 $|p_1-p_2|$。另一方面每个 $L$ 用 (1594.4) 和 Cauchy–Schwarz 计有序对至少 $N^2/V-N$。故一旦 $S\ge2V\log(2H)$，即得 $N\le 2V$。

取 $Y=(\log(2H))^{1000/167+\delta}$，其中 $\delta>0$ 固定，必要时对小 $H$ 调整常数。此时 $S/(V\log(2H))\gg_d Y^{167/1000}/(\log(2Y)\log(2H))\to\infty$。所有小 $p\le2\sqrt Y$ 及 R1336 固定例外另加 $O_d(1+\sqrt Y)$。给定 $\epsilon>0$，例如取 $\delta=\epsilon$ 后将 $\log(2Y)$ 吸入另外 $\epsilon/2$ 次幂，得 (1594.1)。

对 $p=3^kt-1$ 的加强，同一 $\mathscr A_L$ 反拉到 $t\bmod L$。因 $L>Y^\theta>3$，乘 $3^k$ 对每个 $L$ 均可逆，各容许集大小不增。差积改取 $t_i-t_j$，小 $p$ 只删至多 $O_d(1+\sqrt Y)$ 个不同 $t$。所有常数与 $k$ 无关。这个估计在 $Y$ 增长时同时使用许多不同的实际约化阶素因子；R1338 的固定窄扇区单辅助位幂节省、R1591–1592 的三主阶下界及各自适用范围仍保留。


## 4　任意正指标和可随指标改变的素指数

在本节令 $n=A t+b$，其中 $(A,b)=(1,0)$ 或 $(3^k,-1)$。先把 R1336 的模表示输入付到短区间所需的所有复合指标。取固定有限素数集 $S_d$，含 $2,3,d$ 以及 R1336 §4 所有排除非有理系数形式与其余有理同源类用的有限迹见证。这些见证只依赖固定水平 $d^2$ 的形式和固定 $A_d[2],A_d[3]$。沿 $[2^j]G$、$[3^j]G$ 各取一个固定倍点使其在 $S_d$ 外有分母，存在性由固定曲线上的 Siegel $S_d$-整点有限性与 $G$ 非挠给出。记选定的两项为 $B_{2^{a_2}}, B_{3^{a_3}}$，把各自一个素因子 $q_2,q_3$ 加入 $S_d$。扩大的集合仍然固定。

对每个 $q\in S_d$ 存在固定 $C_q$，使 $q\mid B_n$ 时
$$
                         v_q B_n\le v_q n+C_q.                  \tag{1594.5}
$$
在原整模型无穷远的形式参数 $z=-x/y$ 中，$v_q(z)=v_qB_n$。取 $v_q(z)\ge2$ 的开子群，记 $t_q$ 为 $G$ 在紧群 $M_d(\mathbf Q_q)$ 对此子群的有限商中的阶。若 $t_q\nmid n$ 而 $q\mid B_n$，则 $v_qB_n=1$。若 $t_q\mid n$，形式对数在此深度保赋值，故 $v_q B_n=v_q B_{t_q}+v_q(n/t_q)$。这同样适用于二处和原方程的坏素数。

令 $P(H)=(\log(2H))^{\beta+\delta}$。充分大 $H$ 时，任一 $p>P(H)$ 及 $B_n=Z^p>1$ 若有 $q\in S_d$ 整除 $B_n$，则 $q^{\lfloor P(H)\rfloor-C_q}\mid n$（可增大 $C_q$ 取整），且此模量大于 $H$。它若与 $A$ 互素，就在 $I$ 中至多删一个 $t$。余下可能是 $q=3$ 且 $k>0$，此时 $n=3^k t-1$ 本身为三进单位，(1594.5) 同样排除这种 $q\mid B_n$。全部 $S_d$ 共至多删 $O_d(1)$ 个指标。

现设 $B_n$ 支集避开 $S_d$。写 $n=c m$，其中 $c=2^{v_2(n)}3^{v_3(n)}$、$(m,6)=1$。由整除性，$2^{a_2}\mid n$ 会给 $q_2\mid B_n$，$3^{a_3}\mid n$ 会给 $q_3\mid B_n$。故 $c$ 只取固定有限多个值。若 $B_m=1$，由 Siegel 定理 $m$ 属固定有限集，于是 $n$ 同样如此。否则每个 $q\mid B_m$ 也整除 $B_n$，故 $q\nmid6dc$。在好位的形式群上乘 $c$ 首项为单位，得到
$$
 v_qB_m=v_qB_n\in p\mathbf Z,\qquad B_m>1,\quad (B_m,\prod_{q\in S_d}q)=1.       \tag{1594.6}
$$

具体重用 R1336 §§1–4 如下。因 $(m,6)=1$，选符号使 $\pm m\equiv n_0\bmod6$（R1337 给 $G=\pm P_0$），原十二同源给实际全水平六辛标记点及 $\mathcal F_m$，其 $j=(-4x(mG)/d)^3$。光滑非尖，除固定有限 $m$ 外非 CM。因 $m$ 奇，原 $d$ 处二次扭好模型中的非零二挠约化仍非零，故 $x(mG)/d$ 整。在 $2,3,d$ 处有 (1594.6) 的分母互素；R1336 §2 的模二/三惯性论证仍给 $2,3$ 真好、$d$ 阶四。其余坏位恰为 $q\mid B_m$ 的乘法位，$-v_q j=6v_qB_m\in p\mathbf Z$。所以 §§2–3 的所有 $p$ 本位有限平坦与降层条件照原证明给权二、水平 $d^2$；其中 $p\mid B_m$ 亦由原 Tate 参数单位模型处理。对 §4 的每个固定见证，(1594.6) 已付真好，且 $p$ 超过只依赖 $d$ 的固定阈值，原迹范数、模六比对及导子表仍只留 $A_d$ 的同源类。这样得到同一 $\mathcal F_m[p]\simeq A_d[p]$。这一步中，R1336 用“素指标趋大”排除固定见证坏约化的地方已由 (1594.5)–(1594.6) 代替。删掉的固定有限 $m$ 对每个 $c$ 也只给有限多个 $t$。

对各个固定 $c$ 分别筛。令 $\eta=\min(\epsilon,\delta)/2$，取 $Y=(\log(2H))^{2\beta+\eta}$。充分大 $H$ 时 $P(H)>2\sqrt Y$ 且超过上述阈值。对剩余的每一 $t$ 固定一个真实证人 $p_t>P(H)$。§§1–2 的 $\mathscr L,q_L,\mathscr A_L$ 全不依赖 $t$。若 $q_L\ne p_t$，则 $q_L\mid B_m$ 时 $[m]\bar G=O$，其余情形由好位和 $p_t>2\sqrt Y$ 得整数迹零，所以 $m\bmod L\in\mathscr A_L$。在这里 $q_L=p_t$ 不能从 $[p_t]\bar G=-\bar G$ 推出对 $m$ 的任何结论。对每一 $L$ 略去这些指标，数目记为 $e_L$；每一 $q_L$ 只为一个 $L$ 选用，故 $\sum_L e_L\le N$，其中 $N$ 是当前固定 $c$ 的指标总数。因 $L>3$、$c$ 仅含二三、$A$ 为三幂或一，$m=(At+b)/c$ 在模 $L$ 上为 $t$ 的可逆仿射式，保留至多 $V$ 个剩余。

每个 $L$ 中剩余 $N-e_L$ 个索引的同余有序异对至少 $(N-e_L)^2/V-(N-e_L)$。按 $\log L$ 求和，因 $L\le Y+1$ 且不同 $L$ 都是素数，由原整数 $t_i-t_j$ 的差积得
$$
 \frac{N^2}{V}\{S-2\log(Y+1)\}-NS
 \le \sum_L \log L\,\#\{\text{该 }L\text{ 下保留的同余有序异对}\}
 \le N(N-1)\log(2H).                                            \tag{1594.7}
$$
这里第一不等式只用了 $\sum_L e_L\log L\le N\log(Y+1)$。由 (1594.3) 有 $S\gg Y^{667/1000}$。当 $H$ 足够大，$2\log(Y+1)\le S/4$ 且 $V\log(2H)\le S/4$，所以 $N\le2V$。因 $V\ll\sqrt Y\log(2Y)\ll_{\epsilon,\delta}(\log(2H))^{\beta+\epsilon}$，对固定有限个 $c$ 加总，再加上本节删去的固定数目即得 (1594.1a)。在有界的 $H$ 区间，可直接用 $H+1$ 计数并增大只依 $d,\delta,\epsilon$ 的常数；故无论区间位置与 $k$ 多大，同一量词均成立。

全文纸证，未执行数学程序。

**根核与来源范围。** root 全读 R1336 §§1–5 及 R126 固定进程札记 §1；本次亲读 Fouvry–Tenenbaum 作者修正版 §3.4（p.17）的完整勘误，固定进程引理及有理积分证书沿用已经登记的输入，未重跑。Schoof 原文印刷 pp.194–195 已核。逐式核约化阶排坏计数、不同 $L$ 数量、真实容许集、固定坏位的形式深度、复合指标的 fine-six/降层范围、$q=p_t$ 丢失标签项及两独立指数 $\delta,\epsilon$。全部为纸证，未执行数学程序；四列仍不替代全部无 CM 曲线。
