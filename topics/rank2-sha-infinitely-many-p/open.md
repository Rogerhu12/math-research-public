# 原曲线通常主部的无穷素数问题

设 $D:y^2=x^3-648,\ D':y^2=x^3-200,\ C:y^2=x^3+225$。三条曲线的有理秩均为二。目标是证明一条固定曲线对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过检验也足够。目前已证 $D$ 在 $5,7,11,13$ 处、$D'$ 在 $7,11,13$ 处满足通常有限性；另有 $C$ 在 $89$ 处的整个通常主部为零；这些仍只是有限个研究素数。[小素数证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

[本页在本次更新前的完整归档](notes/2026-12-09-open-before-R1512-fc5e326f7851.md)逐字保留截至R1507的全部入口、此前公式与更早归档链，只有相对链接基准作了调整。归档中的未决命题仍有效；下列是目前正在推进的实际输入。

## R1532–R1533：同一固定表示与原普通整解

R1532 用导子16的明确四次角色 $\lambda$，把 $(-648,324)$、$(-20000,225)$、$(-200,22500)$ 三组原配对放进同一 $\pi^\sharp=\operatorname{AI}_K(\theta_{1296}\lambda)$ 和 $\mathcal B=(-3,-1)$。范数5操作的旧3位偶部在正确右 $\Omega^{-1}$ 约定下为 $-\delta(e_1-e_{-1})/(2\sqrt6)$；旧2、5的角色和固定7轴深度亦已算清。两种实际非零质量平移满足完整互补变量上的超奇异中心化恒等式，但换坐标的总次数 $r=p+1$ 项为
$$
D_i=\sum_{j=0}^{r}K_{ij}C_j+\pi_iF(0,0).
$$
这保留全部低 Taylor 乘积。$p\equiv11\bmod12$ 时内角 $\pi_i$ 为单位；未平移原图的质量为零，平移图的其余 $C_j$ 尚须控制。继续同一表示内真实 Hecke/双环面操作，不能删去这些项后声称非零。[R1532](results/R1532-one-fixed-quartic-cm-representation-and-the-complete-supersingular-mixed-coefficient.md)

R1533 对原 $G$ 给出准确 ordinary Euler 及 Mellin 比较：
$$
G^\circ=G-(\pi/p)G\circ[\pi],\qquad
C_p(X)=\frac{90}{\Omega_p}[\,\langle90\rangle\,]
 H_p((1+p)(1+X)-1).
$$
坏通常主部使 $C_p\in X^4I[[X]]$，故原 Teich 平均模 $p$ 的阶至少 $5(p-1)$。固定 Néron jet 的 CM Sylvester 块确实读取这些系数；全行列式恒零，最大 minors 中已强制的 CM 因子须扣除。两套无条件生成元筛仅给 $X/\log^2X$ 或 $X/\log^3X$，没有付清 $O(m^2)$ 高度。

此外在已写明的 joint generation、残差独立和至少一个 principal log 为 $p$ 单位的条件下，固定四阶 CM 方程 $Lf=G,\ f(0)=0$ 的整个特征零解在该 $p$ 整，当且仅当 $C_p\in X^4I[[X]]$。继续去掉生成条件并研究固定解的真实分母；这些额外条件的数量及无穷非整尚未证明。[R1533](results/R1533-the-original-ordinary-average-in-fixed-cm-jet-matrices-and-one-fixed-integral-equation.md)

## R1524–R1531：当前继续推进的固定输入

R1524 将原全纯迹准确下降到三个固定四次有理映射
$$
t_i=-\frac{y}{(x-e_i)^2-(e_i-e_j)(e_i-e_k)},\qquad
z_i(t)=t\,\mathcal B(e_i t^2),\quad
\mathcal B(X)=\sum_{n\ge0}\frac{[X^n](1+12X+48X^2)^{-1/2}}{2n+1}X^n.
$$
原两约化型的完整旧分量成为 $\mathbf P^1$ 上的固定简单极点微分。令 $L=\log\mathcal B$、$X_a=e_i a^2$，在648个互异的固定除点坐标处，精确留数式为
$$
\frac{\delta T_p}{(p-1)!}
 =6\sum_a d_a a^{-p}[\mathcal B(X)^{-p}]_{\le b_p}(X_a).
$$
这里惯性时 $b_p=(p-1)/2$，普通时 $b_p=(p-3)/2$；普通分支中删掉的最高项由实际旧标求和精确为零。设 $\sigma$ 为原固定除点域中的 Frobenius，
$$
q_a=\frac{a^p/\sigma(a)-1}{p},\quad
u_a=\frac{d_a}{\sigma(a)},\quad H_j(a)=[L^j]_{\le b_p}(X_a).
$$
常数和 $\sum_a u_a=0$ 已付；若
$$
U_1=\sum_a u_a(q_a+H_1),\quad
U_2=\sum_a u_a(q_a^2+q_aH_1+H_2/2),\quad
U_3=\sum_a u_a(q_a^3+q_a^2H_1+q_aH_2/2+H_3/6),
$$
则原值满足
$$
\frac{\delta T_p}{6(p-1)!}\equiv-pU_1+p^2U_2-p^3U_3\pmod {p^4}.
$$
因此 $-U_1+pU_2-p^2U_3\not\equiv0\bmod p^3$ 给惯性主部为零或普通主部有限。**仍需无穷研究素数上的非消。** 这些是截断 Abel 积分的对数项；挠点处完整 Coleman 对数为零，不能代替截断项或它的边界。[R1524完整证明](results/R1524-three-fixed-rational-pencil-maps-and-four-integral-digits-of-the-native-trace.md)

R1528 进一步把上述三层边界写成六种固定有理函数的第 $p$ 次幂。设 $\tau=t_i$，对 $\mathbf m=(m_1,\ldots,m_j)$ 令
$$
R_{a,\mathbf m}(v;P_1,\ldots,P_j)
 =\frac1{av}\prod_{h=1}^j(1-av/\tau(P_h))^{m_h}.
$$
取 $\mathbf m=(1),(1,1),(2),(1,1,1),(1,2),(3)$，相应权为 $1,1,-1,1/6,-1/2,1/3$。若 $\langle\cdot\rangle$ 在每个椭圆变量取加法参数 $s$ 的 Laurent 常数，则
$$
\frac{\delta T_p}{6(p-1)!}\equiv
 \sum_a d_a\sum_{\mathbf m}c_{\mathbf m}
 [v^0]\frac{v^{j_p}}{1-v}\langle R_{a,\mathbf m}^p\rangle
 \pmod {p^4},\qquad
 j_p=\begin{cases}1&p\text{ 惯性},\\2&p\text{ 普通}.\end{cases}
$$
两支在取常数前分别用 $v^p$、$v^{p-1}$ 商环，因而普通的唯一顶分母不损失所保留的整精度。惯性移动 Cartier 零纤维已通过特征零截断 ODE 和固定二挠点留数完全消去。**尚须对这个固定表达式证明无穷研究素数的非消。** 这里 $\langle F\rangle_s=\operatorname{Res}_{s=0}F\,ds/s$；$ds/s$ 是加法均匀化的核，不能未经证明换成代数坐标的常数项或代数 de Rham 周期。[R1528完整证明](results/R1528-six-fixed-rational-functions-read-the-original-value-modulo-the-fourth-power.md)

R1531 给出原完整角权的第二种精确读取。$E[p^h]$ 上 $\operatorname{Tr}/p^h$ 是完美整配对，归一辛 Weil Fourier 是整对合。对固定 Néron 参数中的加法矩阵
$$
K_m(i,j)=[t^iu^j]G_s(P(t)+P(u))
$$
其行列式高度为 $O(m^2)$；当 $m=p^{2h}$，惯性约化亏恰为 $4$（$s=5$）或 $6$（$s=1$）。这些首阶由原 primitive Gauss 和绝对收敛 Hecke 值证明非零。有限平坦商环的完整 Smith 因子另为一个零、$j-1$ 个 $p^h$、其余单位，但它与固定 Taylor 截断只在模 $p$ 同格。

对原平滑 Robert 对数导数 $J$、二层真权 $W=\binom{j}{2}$（非单位标置零），有
$$
\widehat W=W-\bar w+p^2\bar w\,1_O,\qquad
\frac1p\sum WJ=\frac1p\sum W\widehat J .
$$
两项修正由 $J(0)=\widehat J(0)=0$ 精确消去，右侧是同一完整旧标的固定 Kronecker 有理函数读数。任深 primitive 角权亦自对偶，低层修正已有公式。**当前继续把真实 Teich 平均和深层整除放入固定算子的矩阵，并支付高度、生成条件与非零；不能把上述常数亏或别的首系数直接当成原角读数非零。**[R1531完整证明](results/R1531-the-complete-original-angular-weight-under-integral-elliptic-fourier-transform.md)

R1527 另提供同一个固定非挠端点 $Q$：两原完整微分 $G_1\nu,G_5\nu$ 的对数原函数在 $Q,[\omega]Q$ 的 $2\times2$ 矩阵，对每个充分大的研究素数都非退化。证明用四个固定有理函数、一处额外固定极的非零赋值和 $p$-adic analytic subgroup theorem。全微分还满足 $\mathcal C(G_s\nu)=G_1\nu$，而 $G_1\nu$ 在原点的准确阶为六；在原 Néron 参数中，积分首个 $p$ 分母严格位于次数 $7p$。**此非挠端点的额外 ramification 和 $7p$ 位的不同权仍须与原 Robert 导数比较。** 它们给真实非零输入，没有直接给原 $T_p$ 的第三、四位。[R1527完整证明](results/R1527-two-original-logarithmic-primitives-at-one-fixed-mordell-weil-endpoint.md)

R1529 已在两个固定 $\mathcal O_K$ 独立的点 $Q_1,Q_2$ 上保留**原 Kato Robert 函数**的完整数组。对充分大 $p\equiv-1\bmod360$、$m=p^{2n}$，在 $L_0=M(E[m])$ 上两除点纤维的联合平移群为 $E[m]^2$；每个纤维的 $648m^2$ 个值分别有单位乘置换的赋值矩阵，故在 $L^\times/L^{\times m}$ 中自由。它们的非单位素位还落在同一个固定有限集合内。对平移置换模 $F_i$ 及增广理想 $I$，
$$
0\longrightarrow E[m]\longrightarrow F_i/I^2F_i
 \longrightarrow\mathbf Z/m\longrightarrow0
$$
恰为 $\kappa_m(Q_i)$，而 $I^2/I^3=\operatorname{Sym}^2E[m]$。因此带原旧标的一次、二次非零权确有非幂证书。**仍须把这个非挠纤维的证书接到原纯 torsion 导数。** 普通平移 norm 杀掉增广部分；仅有全阵非幂或非零对数，没有给原 $p$ 处读数的赋值上界。[R1529完整证明](results/R1529-full-robert-arrays-on-two-fixed-mordell-weil-fibres-and-their-kummer-quotients.md)

R1529的补证还保留了普通norm丢失的分级：对 $P\in I^d$、$d=1,2$，
$$
\mathcal N_H^{(d)}(P\theta(A'+X))
   =\theta(A'+Q_i)\otimes\bar P \pmod {I^{d+1}}.
$$
原检测位使每个非零分级标仍非零；每个完整纤维的准确 $p$-adic logs 亦代数线性独立。但首因子仍是 $\theta(A'+Q_i)$，Huber–Kings 的非挠 Kummer extension 没有给原 torsion specialization；准确 log 非零也没有给随深度的赋值上界。

R1525 引入真正保持原曲线的另一表示族：令 $\nu$ 为七环类塔中的纯七幂角色，
$$
\Pi_\nu=\operatorname{AI}_K(\psi_{300}\nu),\qquad
\Omega_\nu=\Omega/\nu.
$$
两 primitive 因子严格为 $\psi_{225}$ 与 $\psi_{400}\nu^2$。七处实际两单位 Schwartz 测试和 normalizer 的积分给同向恒等式
$$
B_\nu^2\mathscr L_{400}^{\iota}
 =C_{\nu,p}[a_{\nu,p}]
   (1-\psi_{225}(\lambda)[\lambda]/7)^2
       B_H^2\mathscr L_{400,\nu^2}^{\iota}.
$$
所以原通常主部无限会迫使每个 $B_\nu'(0)=0$。更具体地，若 $f_\nu$ 是这一真实全局测试的整有限类向量，则对每个 $\nu,m$，完整范数 $p^{2m}$ 壳上的角对数加权和属于 $p^{2m}$；直接的有限 signed 同余给此精度，不需要对变动角色假设统一斜率误差。

七处完整 wild Fourier 组合精确筛出第二 split 坐标，所除的仅为七的幂。[R1525完整证明](results/R1525-balanced-seven-characters-fix-the-original-curve-and-its-finite-signed-congruences.md)

R1526 已补齐联合全局整归一。固定的有限旧 Schwartz 向量通过同一个 Heisenberg 标架成为一张 CM 曲面上的代数 theta 截面；任意七幂挠点的对称提升兼容拉回。对完整范数 $N=p^{2m}$ 壳，取真整映射
$$
\iota_q(Z)=D\,\operatorname{adj}(M(q))(0,Z)^{\mathrm t}.
$$
固定的 $D$ 清旧格分母并含因子二，所有拉回于是属于同一刚体线丛 $\mathcal M_N$，其次数为 $D^2N\deg(\mathcal L|_C)$。原通常主部无限会迫使
$$
\mathcal H_m=\sum_{q\in\mathcal P_N}
 \left(\log_p(Y/\bar Y)-\log_p(X/\bar X)\right)
 \sum_{\epsilon\in\mu_6}(\iota_q\circ[\epsilon])^*s_q
 \ \in\ p^{2m}H^0(\mathcal C,\mathcal M_N).
$$
这是整张截面的系数条件，由七幂挠点的稠密约化推出；没有除一个研究素数的插值行列式。每项的实际 division/Jacobi 有理矩阵已经写出，各自核上的极点先由同项除法函数消去，保留的只有共同原点极。

R1530 已把完整首壳在连通 theta 群中的整格算清：
$$
\overline{\mathcal H_1/p}
   =48\delta[p]^*(g_1/\xi_1),\qquad \xi_1\in\overline{\mathbf F}_p^\times.
$$
无角权的整壳在特征零精确为零；对称 theta 提升和像为 $(p)$ 的有限平坦 trace，给出 $g_1$ 所在的固定次数空间。实际全部 matching 旧投影的一维性进一步给
$$
g_1=(p+1)\overline{t_*^{-(p+1)}
       \frac{U_{225,\mathrm{hol}}^{(p+1)}(0)}{(p+1)!}}\,
       \overline{V_{400}^{(6)}} .
$$
参考截面在原点非零，七处 cutoff 与原 signed 首导的倍率亦已保留。于是这个全截面条件仍只读原第一槽的一个除阶乘 Hermite 系数；此前全六角平方公式已含的单一高 Hecke 值单位判据不再作为新结论登记。**当前继续求该原系数在无穷研究素数上的非消，或利用全部深层 $\mathcal H_m$ 的真高次整除、其他固定秩二曲线的共同标架。** 不把全截面的许多坐标重复计作独立条件。[R1530完整证明](results/R1530-the-complete-first-hamilton-shell-and-its-one-original-divided-hermite-coefficient.md)

## R1518：先保持整个通常主部“有限”的目标

设 $d_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$。目标是同一条固定曲线在无穷多个研究素数上满足 $d_p=0$，允许有限而非零的主部。原普通与惯性导数的特征零非零判据不要求它是单位，见 R1484、R1493。

对 $C=E_{225}$ 的充分大惯素数，只要存在 $a\ge1$ 和 $p^{a-1}\mid j$，使原值的赋值 $v=v_p(V_{p,j})<4a$，就有
$$
\Sha(C/\mathbf Q)[p^\infty]\text{ 有限},\qquad
\exp\Sha[p^\infty]\mid p^{a-1},\qquad
\#\Sha[p^\infty]\le p^{\,2\lfloor(v-2a)/2\rfloor}.
$$
证明同时使用完整深度 Selmer 下界、额外可除余秩的偶性及 Cassels–Tate 初等因子的成对性。见证深度允许随研究素数变化，赋值允许大于三。原 restricted 函数 $F_p(X)$ 的二阶或三阶导数只要有一个非零，无论有限赋值多大，取充分深的 $j=p^{a-1}$ 就给上述见证。**仍需无穷研究素数上的这种见证；首层失败不排除深层有限性。**[R1518完整证明](results/R1518-one-deeper-value-bounds-the-order-and-exponent-of-the-entire-usual-primary-group.md)

## R1521：原辅助余数直接控制整个通常主部的阶

在完整旧射线上令 $q=\lambda\bar\lambda$、$n_q=\#C(\mathbf F_q)$，$k=v_p(q-1)>0$，$D_q$ 为原 Hamilton 余数在阶 $p^k$ 循环商中的指标。令 $s_p=\log_p\#\Sha(C/\mathbf Q)[p^\infty]$，无限时取 $+\infty$。对全部充分大的研究素数，普通和惯性情形、$p\mid n_q$ 的情形均包括，
$$
D_q^2\equiv0\pmod {p^{\min(k,v_p(n_q)+s_p)}}.
$$
因此只要一个实际辅助余数满足 $2v_p(D_q)<k$，整个通常主部就有限，并且
$$
s_p\le 2v_p(D_q)-v_p(n_q).
$$
异常辅助点数处的整 basic 性质已经补齐：JLK 的 regular 高度一结论、BHKO 对该曲线两变量 strict 模的 $\mu=0$、singular 处的 Nakayama 与完整交环整化给同一个有限层行列式；所有 $p^a$ 通常 Selmer 群同时进入底行，Smith 因子于是控制真主部阶。

若成功研究素数只有有限个，合并固定例外为 $S$，则
$$
o_q=\operatorname{ord}(v_q)\ \mid\
(q-1)_S\prod_{p^a\parallel(q-1)_{S^c}}p^{\lfloor a/2\rfloor}.
$$
**需要在原完整余数中，找到无穷多个不同研究素数违反这一半指数上界；单个已成功研究素数产生的任意深辅助射线不够。**[R1521完整证明](results/R1521-an-integral-residue-bound-for-the-order-of-the-entire-usual-primary-group.md)

## R1520、R1522：七上三个真实线对同测原二次项

导子七的六个实际投影对应六条有理扭曲，其正号标签随水平次数模六变化。每个完整对径线对 $H_s=F_s+F_{-s}$ 都满足
$$
[u^{2(p+1)}]H_s\equiv6[u^{2(p+1)}]F_C\pmod p,\qquad
\mathscr L(H_s)=\frac{14-A-B}{3}\mathscr L(F_C),
$$
右侧真 Euler 乘子的 augmentation 为 $6$。深度 $e$ 中把同首方向的全部核相加，得到二次倍率 $7^{e-1}(2+4e)$。至少两个实际线对还有非零的移动后首读，但它尚未等于原二次读数。

未平均的深七层中，真实 wild 字符的常数项在每个固定充分大研究素数处确有非零；平均成原曲线时这些项会抵消。R1523 进一步证明：固定七旧空间中，任意有限组混合完整 section 也不能非零回传原固定层；真实七旧模的边界模型和算术管之间的分离给出整个有限组的独立性。**继续查真正的有限 jet 回传、随研究素数变化的层级，或严格保住 $E_{225}$ primitive 因子的另一表示族。** 单个深层非零仍不是原判据非零。[R1520](results/R1520-the-six-conductor-seven-projections-and-the-original-donor-in-the-moved-positive-face.md)、[R1522](results/R1522-three-antipodal-pairs-and-all-their-shadows-test-the-original-quadratic-coefficient.md)、[R1523](results/R1523-independent-complete-sections-near-the-different-seven-return-apartments.md)

## R1515：同一个有理临界值覆盖两种约化

设 $\Omega^+$ 为原曲线最小正实周期，固定数列
$$
T_n=\delta^{-1}\sum_{A\in\mathcal A}D^{n-2}x(A)\in\mathbf Z[1/30],
\qquad D=2y\partial_x+3x^2\partial_y,\quad n\ge3\text{ 为奇数}.
$$
对充分大素数 $p$，原值
$$
c_p^+=(\Omega^+)^{-p}L(\bar\psi^p,p)\in\mathbf Q^\times,\qquad
v_p(c_p^+)=v_p(T_p)
$$
在普通与惯性情形是同一对象。普通情形由出版的 CLS 定理给 $v_p(T_p)\le3$ 时整个通常主部有限，赋值二时为零；惯性情形的新真实 Coleman 行给
$$
v_p(T_p)\ge2+\dim_{\mathbf F_p}\Sha(C/\mathbf Q)[p],
$$
故赋值不超过三即主部为零。原张量上只共轭单位的 Coleman 系数，保持 Hom 槽的线性，已付其真实 character 和有限 Kummer 底行。**仍需无穷研究素数上的常数上界，或改用上面的较弱深层条件。** Katz 在其他惯素数的整除只给线性于 $p$ 的规模上界。[R1515完整证明](results/R1515-one-rational-critical-value-for-both-reduction-types-and-the-full-inert-selmer-bound.md)

## R1514、R1517：惯性移动分支的完整抵消已算清

原完整奇准典范层给整个 $n\equiv-1\bmod(p+1)$ 角槽恒零；特别 $f_p=0$。$E_{225}$ 与秩零 $E_{5625}$ 共享另一完整角槽，保旧标的混合返回因此可以读出非零首角，但这没有改变原二次项。

全部 optimal 核的原 Robert 范数已化为完整环类算子。导子17的六个固定环类投影在原 native 偶盘全部消失；更一般地，每个惯辅助素数的每组三个 $\mu_3$ 相关核满足 native 整级数之和恒零。原带相位90标 section 的恒零与否，恰由旧矩阵行列式在模三的两类决定。**这些抵消已经证明，不再把单条惯性移动非零当作固定曲线回传。** 当前改查分裂辅助导子的真实有限投影及其实际接收曲线。[R1514](results/R1514-the-vanishing-odd-component-and-complete-native-ring-class-projections.md)、[R1517](results/R1517-three-kernel-cancellation-and-the-two-determinant-classes-of-the-original-old-section.md)

## R1516：已取得的单素数校准

在 $C:y^2=x^3+225$ 上，原648旧标的正式 Actions 精确计算给 $v_{89}(V_{89,1})=2$，故 $\Sha(C/\mathbf Q)[89^\infty]=0$。同一运行的另一原全纯行也赋值二。脚本、两种读数的数学归一、参数、run 与输出哈希见 [R1516](results/R1516-the-usual-89-primary-group-of-the-curve-with-coefficient-225-is-zero.md)。这核定了一个实际研究素数和原公式的计算实现，没有提供无穷研究素数。

## R1513：单一固定旧指数关系的密度

固定整数 $m$ 使 $\lambda\equiv1\bmod m\mathcal O_K$ 包含原全部旧射线条件，令 $\mathcal R_m$ 是其辅助素数范数。原 Hamilton 完整积在自身模 $\lambda$ 的余数
$$
v_q=\prod_{u\in\mathbf F_q^\times}u^{24W_u}
$$
是 $144$ 次幂。若只有有限研究素数满足 $\Sha(C/\mathbf Q)[p]=0$，则
$$
\underline{\operatorname{dens}}_{\mathcal R_m}
 \{q:v_q^{\,M_0}=1\}>0,\qquad M_0=m/\gcd(m,144).
$$
这里 $M_0$ 仅由固定旧模数决定，不依赖未知的有限例外研究素数。有限 CRT 的独立概率和 R1509 的一致尾界已付清，不能仅以形式 Euler 乘积代替密度论证。**当前任务：证明这一精确固定指数关系在原射线上的上密度为零，或获得下节所需的实际小矩下界。**

在真实深辅助射线上，原 $d_q(v_q)$ 无条件被 $p^h$ 整除，而任意固定乘法独立的 $K^\times$ 坐标的 Kummer 指标仍可独立任取。因此不能用一个固定代数数的阶替换这枚随范数壳改变的原余数。[R1513完整证明](results/R1513-one-fixed-old-exponent-for-the-native-hamilton-residue-and-its-deep-kummer-comparison.md)

## R1512：原648标点上的两个有限和

对每个充分大的惯素数 $p$，设 $q=p^2,\ Q=q-1$。原 Honda 参数满足
$$
z=\ell(T)=\sum_{j\ge0}T^{q^j}/(-p)^j,\qquad
G(T)=\sum_{A\in\mathcal A}\left(Z_A-\frac{x_A^2y_A}{x(T)^3-x_A^3}\right)
     =\sum_i g_iT^i .
$$
积分行 $\Lambda_l(B)=p^{l-1}[z^{lQ}]B(\ell^{-1}z)$ 经真实范数算子修正后，在指定深度同余于原有限 Kummer 行。出版 basic-element 方阵于是给完整通常 Selmer 下界。若 $\Sha(C/\mathbf Q)[p]\ne0$，则
$$
g_Q\in p^4,\qquad g_{2Q}\in p^3,\qquad
g_{3Q}\in p^2,\qquad g_{4Q}\in p .
$$
两次 Cartier 下降、原 $90$ 等分多项式以及其完整 zeta 值，将这四项化为原648标点的有限和 $b_0,b_1,b_2,b_3$。前两项无条件为零；后两项满足
$$
(b_2,b_3)\ne(0,0)\quad\Longrightarrow\quad
\Sha(C/\mathbf Q)[p^\infty]=0.
$$
实际有限和保留 Frobenius、补全 zeta 项、唯一 $p$ 分母和未定坐标常数的三角抵消，不是另一曲线或任意重赋权。**当前任务：对无穷多个惯研究素数排除 $b_2=b_3=0$。** 全幂级数非零以及更高下标的非零均不够。[R1512完整证明](results/R1512-pure-holomorphic-selmer-bounds-and-two-explicit-residues-over-the-original-648-marks.md)

## R1509、R1519：原 Hamilton 余数阶的全部小于一阶矩

原两变量 Robert 范数的两条轴已经同时保留。即使 $p\mid n_q$，参考曲线的两个删除 Euler 常数模 $p$ 均为零，常数及一次项于是全消；原完整平方关系给 $v_q\in(\mathbf F_q^\times)^p$。与原非异常 Selmer 行合并后，对全部充分大的研究素数，
$$
p\mid q-1,\quad \Sha(C/\mathbf Q)[p]\ne0
\quad\Longrightarrow\quad
v_q\in(\mathbf F_q^\times)^p,
$$
无需再排除 $p\mid n_q$。普通情形使用两个真实独立 Artin 元素及兼容推前的 study-Euler 整逆元，没有假定反圆分层在 $p$ 全分裂。

若满足 $\Sha(C/\mathbf Q)[p]=0$ 的研究素数仅有限，则对每个固定 $0<\theta<1$，
$$
\sup_X\frac{\sum_{q\in\mathcal R_m,\ q\le X}o_q^\theta}
                  {\#\{q\in\mathcal R_m:q\le X\}}<\infty .
$$
新的指数范围取代 R1509 的 $\theta<1/2$；证明用完整正乘性展开、Brun–Titchmarsh 和一致尾界。**只要证明某个 $\theta<1$ 的原阶矩无界，就得到无穷研究素数上整个通常主部为零。** 单个余数阶很大、阶无界或一条无密度下界的辅助子列仍不够；固定 $89$ 的成功也只提供一个研究素数。[R1519完整证明](results/R1519-both-auxiliary-euler-factors-and-uniform-native-order-moments-below-one.md)

## R1508：全部首层非中心检验只剩两个原值

R1507 的实际非中心值 $V_{p,j}$ 延成 restricted 整幂级数 $F_p(X)$。全深度 Selmer 下界使 $F_p(0)=F'_p(0)=0$，而完整 Kronecker 展开给
$$
F_p(X)\equiv X^2\left[V_{p,1}+(X-1)\left(V_{p,2}/4-V_{p,1}\right)\right]
                    \pmod {p^4}.
$$
因而任一首层 $j$ 的赋值不超过三，当且仅当 $j=1$ 或 $2$ 中至少一个已如此。两个实际值都有同一固定648次实数域的有理迹公式；$Z_A$ 由原 $\psi_{90}$ 根的二阶公式确定，第二值的唯一 $p$ 分母已保留。**需要无穷研究素数上至少一项不被 $p^4$ 整除；枚举更多首层 $j$ 不会绕过这两项。**[R1508完整证明](results/R1508-two-fixed-rational-traces-reading-all-first-layer-noncentral-tests.md)

## R1510：完整signed比较算子

对原 $C=E_{225}$ 与固定秩零参考曲线 $E_{5625}$，全部有限字符和全部实际准典范层给
$$
F_C^+=P(U_a-1)F_{5625}^+ .
$$
这里 $P$ 是原 signed Rubin 级数除以真实参考与平滑单位；$U_a$ 是配原 Néron 微分及标架的实际变形作用。在 $v=u^{p+1}$ 上，前 $p$ 个作用向量给 $k[t]/t^p\simeq k[v]/v^p$ 的滤过同构。第二个原角项仍恰读出原二次首导。**要证明的是这个原二次项在无穷研究素数上非零；整个算子非零或某个高角项非零不足以完成。**[R1510完整证明](results/R1510-the-full-signed-comparison-operator-and-its-first-p-triangular-reads.md)

## R1511：保全部旧标的移动非零及其返回问题

在 $p\equiv-1\bmod90$ 的超奇异盘，原最大整环、真实三条首混合循环核和全部2、3、5处旧标均已核定。Lader 的实际作用及严格反平均证明：若原目标角项消失，仍存在保原旧标、次数 $O(p)$ 的真实循环同源，其完整提升核范数的移动二次读数非零。其特征零商的 CM 导子随同源次数改变。**尚须证明某个实际投影能把该非零读数送回固定曲线的原二次项，或送进固定有限族中的合格曲线。** 单条移动分支的非零不满足完成标准；必须计算所有核的完整投影与可能抵消。[R1511完整证明](results/R1511-native-old-mark-preserving-supersingular-isogenies-with-a-nonzero-moved-quadratic-read.md)

## R1507：固定导数数列与完整通常 Selmer 上界

另有一条不局限于 $p\equiv-1\pmod{90}$ 的惯性路线。固定原曲线 $C:y^2=x^3+225$、其648个 primitive 标点 $\mathcal A$ 和导子
$$
Dx=2y,\qquad Dy=3x^2,\qquad DZ=-x,
$$
令
$$
J_m=\delta^{-1}\sum_{A\in\mathcal A}
D^m(Z^2-x)\bigl(x(A),y(A),E_1^*(A)\bigr)
\in\mathbf Z[1/30],\qquad m\equiv5\pmod6 .
$$
对每个惯素数 $p>11$，原非中心临界值满足
$$
V_{p,1}=\frac{\delta J_p}{2u(p-1)!},\qquad
2a+\log_p\#\Sha(C/\mathbf Q)[p^a]\le v_p(V_{p,j})
\quad(p^{a-1}\mid j).
$$
这里 $u=-a_p/(p+1)$ 是已固定的局部单位；证明直接控制完整通常 Selmer 群，保留原旧轨和全部归一。特别地
$$
v_p(J_p)\le3\quad\Longrightarrow\quad
\Sha(C/\mathbf Q)[p^\infty]=0 .
$$
每个 $J_p$ 非零并且 $p^2\mid J_p$ 已证。当前需要在无穷多个惯研究素数上排除 $p^4\mid J_p$。绝对收敛 Euler 乘积只保证特征零非零；不得把它当作上述赋值界。这条固定递推现已由 R1508 写成同一648次实数域的一元有理迹；无穷研究素数赋值界仍未证明。[R1507完整证明](results/R1507-a-fixed-rational-derivative-sequence-bounding-the-whole-usual-selmer-group.md)

## 保留的其他实际输入

R1505–1506 给固定中心临界值数列、完整水平盘归约与原二次项的准确同余；R1500 的四系数 Honda 检验、R1503 的完整反圆分迹三阶检验以及 R1501 的原普通 theta 图完整公共指数仍在使用。R1502 已证完整加权原 germ 非零，但没有自动给目标低阶项非零。固定点的无穷辅助素数、非零 Mordell–Weil 混合高度和整条深同源轨非零都已严格区分于通常 Selmer 的缺口。具体公式及所有保留任务见上述完整归档和 [GAPS](GAPS.md)。

