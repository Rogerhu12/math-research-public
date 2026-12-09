# 固定曲线通常主部的未证命题

截至 R1537 及此前已登记补证，目标为：证明存在一条固定的有理秩至少二的椭圆曲线 \(E/\mathbf Q\)，使整个通常 \(\Sha(E/\mathbf Q)[p^\infty]\) 对无穷多个不同素数 \(p\) 有限。固定秩二曲线 \(D=E_{-648},\, D'=E_{-200},\, C=E_{225}\)（\(E_d:y^2=x^3+d\)）已有逐素数的充分条件。下面每一条都还需要跨素数的非零证明。早期路线、全部归一和以往每一项未解决命题，见[整理前的完整缺口页](notes/2026-12-08-gaps-through-r1401.md)和[整理前的完整问题页](notes/2026-12-08-open-through-r1401.md)。




## R1534–R1537：原类群、固定整性与真实有理操作

### 同一原导数的类群读取

R1534 把原完整 Robert 单位真正 norm 到 $F_n=K(E[p^n])D_n$，保持旧位区分和原 $\chi,j$。原两个权在单位饱和商中给出 $\mathcal O/p^n\oplus\mathcal O/p^{h_n}$，$h_n=\min(n,v_p(d_p))$。对同一 wild 群只作 $p'$ tame Möbius 组合，真实本原类数满足 $k_n\ge2(n+h_n)$。更精确的实际评价理想在双数环上是
$$
\operatorname{Fitt}_0\!\left(A_n\otimes_\Theta
  (\mathcal O/p^n)[\varepsilon]/\varepsilon^2\right)
       =(p^{h_n}\varepsilon).
$$
这里用原 Robert/Rubin–Stark 系统的 Fitting 等号，未将单位总指数擅换成类群逐因子。

在较小的 $V_n=K(E[p^n])$ 上，物理商
$$
C_n=(\mathcal O/p^n)\otimes_{\mathbf Z[\operatorname{Gal}(V_n/K)],\psi_n}
                 \operatorname{Cl}(V_n)
 \simeq(\mathcal O/p^n)^{1+b_p}\oplus D_p[p^n]
$$
对偶于实际严格 Selmer；$b_p$ 是通常 Sha 的余秩，正时为偶数。因此存在一层的 $\operatorname{Fitt}^1(C_n)\ne0$、$\operatorname{Fitt}^2(C_n)\ne0$、或 $\operatorname{length}C_n<3n$ 均等价于整个通常主部有限。有限时稳定的一阶 Fitting 理想是 $(p^{m_p+\log_p\#\Sha})$。**继续求无穷研究素数上的实际长度或理想上界。**[R1534](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)

R1537 已把这些类群商与同一原辅助素数接上。对完整原条件且 Weil 配对 $b_q$ 为单位的 $q=\mathfrak l\bar{\mathfrak l}$，删去一轨恰剥去 $C_n$ 的最长自由因子；充分深层
$$
\operatorname{Fitt}_0 C_n(\mathfrak l)
 =\operatorname{Fitt}_1 C_n=(p^{m_p}d_q^2).
$$
反向尺度来自 R1452 原 Robert 系统的 Fitting 等号，未使用 R1521 必要下界代替。设 $a_1\ge a_2\ge\cdots$ 为原 elementary-divisor 长度，则保留全部旧位、Weil 标记后，两轨的实际最小剩余长度为 $\sum_{i\ge3}a_i$，且每个固定 $p,n$ 都有正密度 $q$ 达成。**尚须无穷研究 $p$ 使某层该最小值小于 $n$；辅助 $q$ 的正密度没有证明这件事。**[R1537](results/R1537-the-original-horizontal-symbol-and-the-largest-division-field-class-group-factors.md)

### 去掉生成假设的固定方程

R1535 用同一原 $G$ 建立固定的两变量 Gauss 方程，特征值为
$$
\tau_n(Z,W)=\sum_{a\ge1,b\ge0} Z^aW^b
 ((a+b\delta)^n-1)^4((a+1+b\delta)^n-1)^4.
$$
在每个充分大的 ordinary $p$，其原 Néron 解整当且仅当 $C_p(X)\in X^4I[[X]]$；不需 Artin 生成或非 Wieferich 假设。inert 位的半径损失为 $O(p^{-2})$，可求和。固定参数邻域中，复加法解是 $1/8$ 阶整函数。另一个固定 Bernoulli 标量解也有同一原整性等价，但为四阶 Gevrey，复半径为零。

真实水平分母已经量化：$W=0$ 后本原分子的 Mahler 高度是 $8n\log n+O(n)$；有理特化后至少 $7n\log n$ 不能被原系数分子吸收。在 $Z=1/2$ 的同一原 Néron 解中，确已证明无穷不同的非整素数，但未限定 ordinary 或原 tame 指数，仍不能算作 Sha 的无穷证书。泛参数竖直整性加复低阶增长本身不足：$\sum z^n/\prod_{j=1}^n(Z-j)^8$ 是明确反例。**继续去除移动水平分母、保留原 ordinary 四阶零，并证明原检测的非整素数无穷。**[R1535及补证](results/R1535-two-fixed-tests-for-the-fourth-order-zero-of-the-original-ordinary-mellin-transform.md)

### 固定三曲线操作的完整边界

R1536 在 $\pi_{1296}$ 上保留 $(-648,-2592)$、$(2500,225)$、$(-200,-180000)$ 的实际三条线，取 $q=(1+j(4+\delta))\delta$，$q^2=-60$。两条原投影平方权分别 $1/240,1/720$。所有 $2,3,5$ 位互补角色及正规化子的 $19$ 位真轴均已保留；六维算子空间满足 $W^\dagger W=I-T^2$，加正规化子后是十二维。某些固定 old 射线上移动质量和未中心化一阶对数确实非零，但其中心化右端为零；任意三条互补读数仍能延拓到这套完整关系。**该有理对合与正规化子不强制三条 native 导数之一非零；继续换全局输入，勿再次删去参考项重复此路线。**[R1536](results/R1536-a-rational-involution-and-its-full-centered-system-on-three-native-toric-lines.md)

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

## R1505–R1506：全权固定有理数列及其完整局部约化

R1505把上述水平系数精确联系到同一原始中心 Hecke 值：经固定纯虚周期的代数归一，得到对每个 $n\ge0$ 都属于 $\mathbf Z[1/30]$ 的固定数列 $I_n$。这是两个实际除法函数、全旧标记和整 Gauss–Manin 向量场给出的全权整性。令 $r=p+1$，则
$$
I_r,I_{2r}\in p^2\mathbf Z_{(p)},\qquad
s_p=0\ \Longleftrightarrow\ I_{2r}-8a_p^2I_r\not\equiv0\pmod{p^3}.
$$
惯性 Euler 因子 $p/(p+1)$ 保留在原值中；删掉它时必须同步改整性和检验式。[R1505](results/R1505-two-primitive-central-values-and-one-rational-sequence-integral-away-from-thirty.md)

R1506给出原水平展开在全部倍数指标的精确式。设 $A=\overline{f_r/p},B=\overline{f_{2r}}$ 是整 Honda Hodge germ 的两项，则对所有 $m\ge1$，
$$
p^{m-2}h_{mr}\in\mathcal O,\qquad
\overline{p^{m-2}h_{mr}}
=a_p^{2m}(-1)^{m-1}m\binom{(p+1)m}{m}
\left(A+\frac{1-m}{2}B\right).
$$
式中包括所有进位及 $p\mid m$ 的情形。特别地，同一固定特征零行列式
$$
K_n=3h_{2n}^2-4h_nh_{3n}
$$
在 $n=p+1$ 时整，且其模 $p$ 非零恰当 $s_p=0$。这些等式使剩余问题更具体，但尚未排除 $A=B=0$，也未证明无穷研究素数通过检验。[R1506](results/R1506-the-complete-horizontal-reduction-and-its-original-quadratic-residue.md)

## R1501–R1504：实际完整迹、固定水平序列和剩余非零问题

普通路线的两张原 theta 图现在有精确共同商：除共同轴因子后的两五次首项构成正则列，原主理想中的商为 $(\mathcal O/p^n)^{25}$。完整最外 Fourier 带的两图逆可用统一 $p^6$ 付清，但任何正精度的实际轴逆都需要跨越几乎全部剩余类；两图的共同原轴和剩余真极点已分别核清。因此这个逆的存在尚不提供所需的原条件平移。[R1501](results/R1501-the-exact-common-index-and-the-required-translations-of-the-original-theta-graphs.md)

惯性路线中，原导子 $90$ 的固定挠点微分经过 Cartier 降阶仍保留全部极点；其系数由固定的完整 zeta 值给出，原 primitive 标记上的这些值均非零。原完整二次加权 Robert 形式函数亦已证明在每个充分大的惯素处非零。不过它在指定低阶项之前恒消失，其首次非零项仍可能更深，故整体非消还没有给出原导数非消。[R1502](results/R1502-fixed-old-torsion-differentials-and-the-nonzero-complete-weighted-robert-germ.md)

在固定射线 $p\equiv-1\pmod{90}$，按真实角度将所有循环 $p^2$ 子群的原对数导数聚合，得到第一个反圆分层中的 $\xi_p$。完整同源范数、父项和 Néron 微分给出
$$
\nu_{D_1}(\xi_p)\ge3,\qquad
s_p=0\ \Longleftrightarrow\ \nu_{D_1}(\xi_p)=3.
$$
这里 $s_p$ 仍是 R1500 的原二次系数赋值。真实无权迹为零；须控制第三数字，不能由非平凡角或无权迹替代。[R1503](results/R1503-the-full-anticyclotomic-trace-and-its-exact-third-digit-test.md)

R1504 已进一步去掉上述系数序列随研究素数变化的问题。在原完整 level $90$ 和固定平滑子群的椭圆变形曲线上，取特征零水平参数 $w$、原权一函数
$$
H(w)=\sum_{n\ge0}h_n w^n .
$$
这是独立于 $p$ 的同一个 germ。令
$$
a_p=\binom{(p-1)/2}{(p-2)/3}\,225^{(p+1)/6}\pmod p .
$$
经准典范升起、完整旧标识别及整晶体比较，严格有
$$
h_{p+1}\in p\mathcal O,\qquad h_{2p+2}\in\mathcal O,\qquad
s_p=0\ \Longleftrightarrow\
h_{2p+2}+2a_p^2\,\frac{h_{p+1}}p\not\equiv0\pmod p.
$$
相对于 R1500 的四个 Honda 系数，这是两个固定特征零系数的精确检验，仍未证明它在无穷多个研究素数成立。[R1504](results/R1504-two-fixed-characteristic-zero-coefficients-for-the-actual-robert-unit-test.md)

当前继续核查该固定水平序列与原中心 Hecke 值、全权阶乘整性和已有原 theta 平方公式的联接，并研究完整权展开给出的长系数关系。待证的是指定研究素位的非零或任意有限估值；特征零系数非零、整体形式函数非零及辅助素数无穷性均不填补这一点。

## R1499–R1500：完整原标记的正密度约化与惯性局部的四系数入口

R1499 对原 $E_{225}$ 的固定反实非挠点 $P'=[\delta]P$ 证明：任取固定 $D$，有正密度的惯研究素数 $p$，每个配有 $D$ 个不同惯辅助素数 $\ell_j$，使 $\operatorname{ord}(\widetilde P')=90p^j$ 且 $90p^j\mid\ell_j+1$。全部 $648$ 个真导子 $90$ 标记、$12$ 个实因子的符号和整 primitive quotient 均已处理；$j=1,2$ 时整张 Miller/Vélu 表同时给固定点的实际 CM 多倍值。未强迫 $v_p(\ell_j+1)=j$，也未判定这个完整加权乘积的幂剩余。[R1499](results/R1499-prime-power-reductions-of-a-fixed-point-with-the-full-robert-marking.md)

R1500 在整 BKO 局部直和中证明原 Robert 类局部被 $t^2$ 整除。令原二次系数相对整本原基的赋值为 $s_p$；$s_p<\infty$ 等价于原首导非零及通常主部有限。权 $\binom{j(g)}2\chi(g)$ 给实际两单位根式，Hamilton 范数输入仅差固定单位幂；全局余陪集完成后才取局部，保留全部 old、tame、wild 权。首次非零层的次数、纯分歧及 Kummer 跳跃已算清，完整层与最后有理单位范数层分别处理。[R1500](results/R1500-the-local-quadratic-robert-derivative-and-its-four-coefficient-test.md)

目前最具体的充分条件是 $s_p=0$。设 $q=p^2,\ Q=q-1$，在所述整 Honda 坐标上，$J(T)=\sum g_nT^n$ 为原固定 Robert 有理对数导数的完整 old 迹。则
$$
s_p=0\quad\Longleftrightarrow\quad
g_{3Q}-2g_{(p+2)Q}+g_{(2p+1)Q}+2g_{(p+1)Q}\not\equiv0\pmod p.
$$
这不是任意替代序列：四项来自原单位数字、实际平滑标记和精确有限域权和。须证明其在无穷研究 $p$ 上非零，或改在更深层证明 $s_p$ 有限。正在将该完整迹作固定有理微分的 Cartier 降阶，并比较真实环类 CM 迹；未完成的转换与整体形式函数非零均不充当指定数字非零。

## R1496–R1498：已完成的原Miller比较、固定壳范数及全部平移零分量

R1496把原$(7)$平滑Robert首导的完整两根式整下降到$B_n=K(\mathfrak f p^n)D_n$，在辅助惯素数保留恰好的$p$进余量和真正两点平移。其首邻Vélu范数的常数逐配对消去，得到完整带$\chi$权的old标Miller乘积。第一层的$i$重数主除子经Weil互反给出原首导的完整剩余；没有丢掉一个$p$次幂，也没有将单项替代全乘积。须证这一个指定乘积在无穷研究$p$处非幂。[R1496](results/R1496-the-marked-inert-robert-residue-and-its-first-isogeny-miller-formula.md)

R1497选一个固定原Hamilton壳及其private分裂理想，证明在原$E_{225}$上同源范数商精确等于Robert函数及两old拉回的非零整数次幂。右$\mu_6$轨道及范数固定性消去全部常数，原导子在$2,\delta$的primitive惯性逐项杀去两old拉回。因此同一$T_pE$系统及其有限两根式域均被恢复，除有限研究素数后无$t$或$p$损失。固定壳非平凡的private赋值仍未判定原首导非零。其BFK/BKT单位矩另准确读取原切值$\log_p V_N$，只使用已经付清的$\mathbf G_m$ Tate比较。[R1497](results/R1497-a-fixed-hamilton-shell-recovers-the-original-robert-system.md)

R1498在原完整有限相位下证明两图所有平移椭圆零分量：两图共有$27$条轴纤维，$H_S$在其中$3$条为二重；$H_X$另有且仅有$3$条斜纤维。原两bad条件在这些实际old标上保持。除去真sigma因子后，两余截面都没有任何平移椭圆分量，且原点阶四；普通积分germ给所有深度的完整加法Fourier零点和精确赋值。在exact conductor $p^n$的一个完整primitive Galois轨上，原theta逆和轨idempotent都恰需$p^{n+1}$整分母。剩余工作是找到保留原乘法log条件的算术作用，不能直接用任意加法平移。[R1498](results/R1498-all-translated-elliptic-components-and-the-exact-primitive-fourier-inverse.md)

正在核查的新正面输入包括：以固定Mordell–Weil点和完整导子$90$标记的除法多项式符号，供给正密度研究$p$上的精确$p^j$阶惯性约化；将原局部二阶导数写成研究$p$处的显式双根式；在完整primitive Fourier带上控制逆算子及其实际需要的平移。它们尚未提供无穷研究$p$的目标非零结论。

## R1494–R1495：已经取得的实际首导与条件坐标

R1494在原AH-II全局椭圆单位上完成了整除和标记比较：$z=tZ$，且无论通常Selmer余维是否多出Sha方向，$Z_0$始终在真实strict Mordell–Weil直线上。若多出方向则整个$Z_0$为零；否则其系数为原Rubin二阶项除以已证非零的指定混合高度。两个显式Robert乘积的联合根式域精确等于这个**原首导**两点组合的除法域，次数为$p^{2\max(n-v_p(d),0)}$。实际辅助素数处的两个幂剩余读取同一个$d$。下一待证点是原乘积在无穷研究$p$处不是所有层的幂；原始Mordell–Weil组合自身的除法域满射已经证明，不能替代此点。[R1494](results/R1494-the-global-robert-derivative-and-its-actual-two-point-division-fields.md)

R1495给原列塔的真实ordinary算子和全部系数权重。完整旧图落在单一projective CM轨道，且固定旧纤维上的每个实际等型代表保留原条件首阶；这只比较同一个研究参数处的值。两变量完整条件给积分$I^2$，近对角转动的误差无有限Fourier额外分母。与此同时，原$H_X$全部可能补方向仅$(0,1),(2,1)$，原$H_S$仅$(0,1)$；完整条件对数再强制没有非零shear，包括任意中心标量。须构造能控制别的实际旧状态的算术关系，不能由CM等型或原条件自行断言任意旋转仍消失。[R1495](results/R1495-the-native-ordinary-column-tower-and-its-complete-vanishing-charts.md)

## R1488–R1493之后优先支付的原分量非零

R1488的真实V4傅里叶行给出了第二虚二次CM场与四条普通分支，但R1490的局部旧向量计算证明两条第二CM场分支的整条原Petersson投影相同。该角差的第103系数虽然非零，其原普通投影仍为零。这条已计算的差不能充当首导非零证据；也未据此断言整个DFT表或共同投影为零。[R1490](results/R1490-the-two-second-cm-field-branches-have-the-same-ordinary-projection.md)

R1489把指定普通混合高度排除在每个有限的代数常数及代数数对数线性张成空间之外。下一步需要真实公式把原 $J_{w,p}=0$ 或惯性 $A_p=0$ 与这条高度限制相连；不能把高度非零直接替代所需的Katz、Rubin或Hamilton非零。[R1489](results/R1489-the-mixed-cm-height-outside-all-finite-algebraic-logarithm-spans.md)

R1491付清原普通表的有限双向轴滤子、精确分母代价 $2(u+v_p(u!))$、所有Artinian提升的辅助不分歧、完整树球旧格自对偶及单位球回投。双根滤子保留原raw两变量条件零。未付的是非对角研究旋转下同一个原首导；原向量的零、轴平移的零和紧平均后的零不能相互偷换。[R1491](results/R1491-finite-axis-filters-and-the-integral-auxiliary-oldspace.md)

R1492已把惯性原Hamilton导数构造成真正超收敛权二尖点源，并在一组密度至少 $1/16$ 的惯性研究素数证明
$$
\mathcal P_{<1}\mathscr D=-24A_p f_{300}^{(30)}/\delta.
$$
其proper modular cohomology的完整原旧分量就是右边。原 $E_{225}$ 的除点范数给固定 $E[p]$ 端点的相对积分表示；绝对 $d\log$ 的Tate斜率不能代替标记端点。现在不再欠超收敛性、旧Euler恢复、contents或小斜率筛选，欠的是原分量在无穷研究素数的非零或一个真实标记扩张比较。[R1492](results/R1492-the-supersingular-hamilton-derivative-as-the-complete-small-slope-projection.md)

R1493再给每个良好惯p的非零混合高度及适用惯p的双向判据：$A_p\ne0$、$\operatorname{ord}_0\mathscr L_{225}=2$ 与整个通常 $\Sha(E_{225}/\mathbf Q)[p^\infty]$ 有限等价。signed模无条件至少有两个长度一项；额外Sha项没有被略去。必须证明指定原Robert/Hamilton导数非零，不能用任意strict Mordell–Weil向量或其存在的除点塔替代。[R1493](results/R1493-the-supersingular-mixed-height-and-the-exact-signed-finiteness-criterion.md)

## R1480–R1487之后的三个实际待证命题

**普通原非零。** R1484已经付清指定混合CM高度的非零性、反循环Mordell–Weil高度非退化和两个one-sided Leopoldt条件。因此在普通比较的适用范围，原 $J_{w,p}\ne0$ 与整个通常 $\Sha(E_{225}/\mathbf Q)[p^\infty]$ 有限等价。尚须证明前者对无穷多个不同研究素成立；高度非退化本身并不计算原Katz/Hamilton首导。[精确判据](results/R1484-the-nonzero-mixed-height-and-the-exact-ordinary-finiteness-criterion-for-e225.md)

R1483的周期有限差已把**同一个原标量**接到每个good split研究素，而不只全旧射线。原非unit浅层和完整left-old shifts由固定 $1-Y^e$ 消清；纯深塔极限为 $24(1-\alpha^{-e})(1-\alpha^{-2})J_{w,p}$。再施 $1-a_pY+Y^2$ 的响应为 $(1-p)\alpha^{-2}$。所有这些响应非零，但全系数的Frobenius整性在非全旧射线仍不能无条件宣称。[全split标量](results/R1483-the-original-hamilton-scalar-detects-the-ordinary-logarithm-at-every-good-split-prime.md)

**实际几何专化。** R1487给原对数的真正超收敛双CM族表达。全旧有限傅里叶表中存在一对固定真实cuspidal角色，三个伴随中心值均非零；至少密度 $2/9$ 的有理素数满足Castella普通regular条件。在这集合，指定 $\kappa_p$ 非零、原 $J_{w,p}$ 非零和通常主部有限三者等价。母类非扭、适用素数正密度和固定非零DFT行均已支付；未支付的是母类在指定 $W_1=0$ 处的非零专化。不能把这三件事混为同一结论。[双CM与类](results/R1487-the-ordinary-hamilton-logarithm-in-two-cm-families-and-a-geometric-class-on-a-fixed-ray.md)

一个精确待比较对象为 $e_p=(\log_E(P)Q-\log_E(Q)P)/H_p(P,Q)$，其中 $H_p(P,Q)=b^-_{\mathfrak p}([\delta]P,Q)\ne0$。它独立于基，满足 $H_p(R,e_p)=\log_E(R)$ 并落在strict局部核。真正需要的是计算 $\kappa_p=t_pe_p$ 的比例 $t_p$ 并证其非零。若某个高阶互反公式先假定Selmer维二或通常Sha有限，或只作用在与已知Mordell–Weil平面交零的高派生Selmer层，则仍未给出所需的计算。第二虚二次CM结构、Bol伴随权和不同dominant区域须逐个保原Tate twist、Euler因子及固定零中心因子，不可按形式同源直接替换。

**惯性原投影。** R1485在原 $E_{225}$ 上构造有理除点范数，原点的刚性化值恰是 $V_N$。真Lubin–Tate坐标和Robert常数给
$$
p^{-1}U_p^2\Theta_{p^2-1}\equiv-12A_p\,f_{300}^{(30p)}/\delta\pmod p .
$$
这把同一原 $A_p$ 识别为指定高权整theta的原投影；尚须证这个指定投影在无穷研究素非零。高权theta本身非零、私素系数或某个非本原content项非零都不足够。[除点与高权](results/R1485-division-norms-on-e225-and-the-native-positive-weight-hamilton-coefficient.md)

## 旧环算子的已知非零源及实际整控制

R1479的 $M_1(e_0)\ne0$ 与R1482的norm10四个完整环分量是已证输入。前者在真实非平tame分支；后者保所有rank-zero $J/M$，其二进深尾未消。R1486新给两个自对角非零质量：$(E_6,E_6)$ 的 $-3(1-\alpha^{-1})^2$ 与 $(E_{-6000},E_{-6000})$ 的 $2\delta(1-\alpha^{-1})^2$。两个native $J$ 均因真实 $j$ 正号为零，完整trivial toric线则在全研究树为零。最短norm2/6移位因三处uniformizer号不合无法落原225，深二进源也不能单移塞入第一层；仍可研究有明确权重的全移位组合。[R1486](results/R1486-two-nonzero-diagonal-masses-and-the-complete-trivial-ordinary-line.md)

原 $\pi_{1296}$ 的225/2500配对与 $\pi_{300}$ 的225/400配对是不同的完整旧表。任何算子比较须先说明使用哪张表，并保全部非compact辅助处。

当前有限级整控制有两项必须同时付清。第一，$H_r=T_p^0K(p^r)$ 单轨保留有限character障碍；已知 $M_1$ 源和正mass源不能凭近对角高精度被视为在原坏向量的整轨闭包中。第二，换成同tame轴差后，即使在所有有限character上匹配，原点的一阶与二阶零仍不同。真实有限群环插值所产生的 $X^{p^n}-1$ 余项，其导数贡献为 $p^nS_n(0)$；只有实际非交换旧算子对这个质量项的控制才能多得精度。局部jet模型小、模 $p$ Serre weights少、单一普通Hida分支可控，都不能替代剩余companion分支、升模 $p^n$ 的extension指数和辅助旧深度的分母预算。

## 已解决的部分不再重做

R1480已去掉全旧split原端点的安全坐标假设：所有 $V_N$ 均unit，异常两列在 $K^\times$ 中精确相消。R1481让同一个原标量同时检测惯 $A_p$ 与全旧split $J_{w,p}$。R1482完成四个norm10旧分量及其质量、相位；R1483完成任意split周期补偿；R1484完成指定混合高度；R1485完成原除点范数；R1486完成两个对角mass和全平凡线；R1487完成两CM族及固定几何专化的非零等价。后续应直接使用这些输入，继续上面的原非零，而非重新证明它们。

以下保留早期各条的原公式；其中已在上文付清的步骤不再作为当前待办。

## 原Hamilton首残余与同一个通常Sha标量（R1475）

现在可直接使用原全局元素 $V_\ell$ 在其自身壳素数的残余。固定充分大惯研究素 $p$，取同时满足两张表 fullold 射线的 split $\ell$，令 $h=v_p(\#E_{225}(\mathbf F_\ell))/2$、$k=v_p(\ell-1)$、$D_{H,\ell}=\operatorname{ind}_\lambda(V_\ell)$。全部24生成元及第一列消失的右 $\lambda$ 例外已完整核算，得 $D_{H,\ell}=24s\,c_{1,H}/\delta$。两个参考 $E_{400}$、$E_{-1800}$ 的 Euler 因子分别保留。

当 $k\ge4h$ 时，原群环二次项给整的 $D_{H,\ell}^2/n_\ell$，与两已知有理点的水平 Weil 配对指数 $b_\ell$ 满足
$$
 \frac{D_{H,\ell}^2}{n_\ell}\equiv C_{H,p}b_\ell^2
       \pmod {p^{h-b(p)}}.
$$
$C_{H,p}$ 与 $\ell,h$ 无关，$3C_{H,p}$ 是 $\mathbf Z_p$ 中的平方。通常主部无限时 $C_{H,p}=0$；有限时 $v_p(C_{H,p})=v_p\#\Sha(E_{225}/\mathbf Q)[p^\infty]$。每个深度有正密度辅助素使 $b_\ell$ 为单位。另在 $k\ge3h$ 支，原二阶 tensor 的充分门改善为 $v_p(n_\ell)>4v_p(I_\ell^{(2)})$。[原首残余与校准](results/R1475-the-original-hamilton-residue-divided-by-the-point-count-and-its-mordell-weil-calibration.md)

这解决了把Hamilton自身有限域读数接回原两点/通常Sha标量的比较；未解决的是该固定原标量在无穷不同研究素数上非零。接下来的 mixed $n\ell$ 壳必须保全部 primitive Hecke 减项和两条真实右核修正；若只给原等式的形式重写或再次给辅助素可容性，尚未获得新的非零约束。

## 二次序、绝对Frobenius和实际除点端点（R1470–R1474）

泛端点的精确 Gauss 内容已是整数二次序导子 $3c_n^2$。真正绝对 Frobenius 通过 $d_n(3+Z^n+Z^{-n})$ 同时作用于 $(Z,X)$；相对 Euler 积的水平半径损失已严格证明发散，真实实圆分端点的同域低指标窗也有线性分母高度，不能再用密度小替代损失上界。E225 除点端点另把可能分母限制到本曲线完整除点 Frobenius；其完整 principal 拉回的普通 Tate 符号为零，下一比较须保两独立原 Kummer 方向。[导子](results/R1470-quadratic-order-conductors-and-an-absolute-frobenius-test-for-the-original-logarithms.md) · [真实高度](results/R1471-real-cyclotomic-endpoint-heights-and-the-denominators-of-two-actual-frobenius-coefficients.md) · [除点端点](results/R1473-division-point-endpoints-and-the-original-hamilton-tests-for-e225.md)

R1472已给真正零中心但非零质量的完整截面，仍不能单靠其三态群关系推出原秩二首导；13的四个 primitive12 项逐个非零，系数域为 $\mathbf Q(\sqrt3)$。R1474给原 $\pi_{300}$ 的指定整 harmonic 类 mod $p^{2h}$，逐条原 star 边保留完整二阶读数；这消除了“任意new空间”代换的含混，但尚未证明指定读数非深消零。[完整七十三](results/R1472-a-zero-centered-original-distribution-and-the-complete-seven-thirteen-readings.md) · [指定新格](results/R1474-the-original-hamilton-quadratic-symbol-on-the-integral-new-edge-lattice.md)

## R1466–R1469的新增输入与当前横向问题

R1468的固定全实奇次第二端积同时读取原惯素导数 $A_p$ 和原普通 $J_w$，保留两轴有限相位的二阶递推及全部 mixed 壳。R1469进一步在所有充分大 split $p$ 证明 $J_w\ne0$ 足固定秩二 $E_{225}$ 的整个通常 $\Sha[p^\infty]$ 有限：纯 toric theta 平方与两原 Katz 分支的比较、rank-zero 因子非零及正号通常 Selmer 余秩上界均已付清，不再需要只在全旧射线上使用普通桥。未证的是该固定原导数在无穷不同素数上的非零。[同一双归约序列](results/R1468-one-rational-frobenius-test-for-the-original-hamilton-logarithms-at-both-reduction-types.md) · [通常普通桥](results/R1469-the-ordinary-hamilton-logarithm-and-the-whole-usual-primary-group-of-e225.md)

在这条序列上，除固定有限集外，所有可能分母都位于完全分裂于 $KL$ 的素数。取 $[L:\mathbf Q]$ 大只能使该集合的密度小，尚不能控制全局半径损失。直接用泛端点的 Gauss 赋值时，须同时计入水平除子；将固定端点的幂映射误称为参数的算术 Frobenius 亦不能补上全局整性。

R1467及六邻补证已把原辅助十三的质量、完整三进根泛函及十四格表全部实算；两个新 sextic 对的四个中心值严格非零，第三对仅知乘积为零。原有非零两项和内的 primitive 导数相消，不能据其质量推出秩二首导。继续在真实60维旧格和辅助好球内求闭合关系时，必须保全部研究素移动核与未投影旧态。[全部十三数据](results/R1467-the-actual-ternary-root-functional-and-fourteen-marked-thirteen-masses.md)

R1466已给所有固定旧空间的衰减与整新 Steinberg 私素见证；平方特征多项式滤器同时杀掉原 CM 通道，不能直接把其新空间非零用作通常主部证书。[完整旧空间结果](results/R1466-the-full-split-oldspace-and-an-integral-steinberg-witness-in-the-private-valuation.md)

## R1463–R1465的已证全算子与未证原读数

R1463–R1464的相位勘误已经完成：实际环面本征字符 $\chi$ 对应紧函数 $\bar\chi$，范数十六反序原参考系数为 $\omega/16$，目标为 $\omega^2/16$。全部曲线标签、辅助七校准与二维实矩阵保留。R1460表中两个非实系数同时纠正；它们没有被后续证明调用。具体更正与原误值说明留在各正式页，不再引用旧相位消项。

R1464把原秩零参考 $(22500,25)$ 与原秩二行 $(-180000,-200)$ 放入同一二进二维平面，并用范数自扭严格消去偶导层整棵原树。逆读还有96个实际后复合角项。有限有理群 $D_{12}$ 的六个质量核与六个对数核构成正则表示；因此这些群关系与非零质量本身没有迫出原秩二首导非零。可继续在保留该平面的辅助好素完整作用中求新的算术关系。[二维原平面](results/R1464-two-original-rows-on-an-invariant-dyadic-plane-and-the-rational-dihedral-action.md)

R1465的完整好五算子给
$$
3\sqrt{10}\,I_{f_0}(L\circ H)=2J_{1,1}+\delta(J_{2,-5}+J_{2,-1}).
$$
这里第一项是原 $D'$，另两项是实际秩零对 $(160,25000)$、$(20000,200)$。五个新增曲线的严格中心证书均已付清，不能再把中心值未知作为缺口；当前缺的是这三个真实对数及左侧搬动单位域之间的横向非零关系。好五的六邻零和须同时搬动二、三处，不能替换为原 $f_0$ 在六个新研究核上的零和。[全部50项](results/R1465-the-fifty-norm-five-terms-and-three-original-projective-logarithms.md)

## R1458–R1462的已付输入与当前原非零

两组负三进列的完整普通 wild 分布已由 R1458 消去；R1461的 CM 范数自扭更在固定其余旧位时消去三位负范数类的整棵分裂研究素树。其余正范数类仍保留。原 $\pi_{-40},\pi_{100}$ 的低高转移已以正六倍权矩证非零，不能再以转移比例未定为缺口。$D,D'$ 共同坏时前一包的整个三进紧轨只有原质量和首对数被迫为零；高正权及变换后的研究素核未被迫为零。[R1461](results/R1461-two-residual-ordinary-packets-and-the-full-compact-ternary-first-jet.md)

第一输出槽三分选择 R1459保留的两项系数都非零，两个选择投影成比例，无法互减去掉 $D$ 项。R1460范数七关系已付清全部旧二、三、五位与研究素六角：必须使用 $P_\xi[\Psi(h_i t)]$，不能把 $\Psi$ 原来的平凡角先投影后搬动。额外角核的微分独立也没有证明指定原积分非零。[R1459](results/R1459-the-first-output-selector-and-the-two-complete-native-and-output-ordinary-rows.md) · [R1460](results/R1460-the-complete-good-seven-relation-with-all-old-and-study-prime-angular-components.md)

R1462给新的同一 raw $F$，原投影为 $E_{-8},E_{-32}$ 两秩零行的反对称积，输出投影仅为原 $E_{-20000}\boxtimes E_{-200}$，两比例严格非零；六交叉 dyadic cells 按真奇偶消去、三对角相位同向，五处完整图已保留。若 $D'$ 坏，输出两槽都满足其原中心条件。两个坐标的对数分别是
$$
2c_Nc\,e(s_0)e(r)(m(s_0)-m(r))
$$
与
$$
-c_Oc\,e(b_0)L(b).
$$
当前要用同一 $\pi_{-2}$ 的完整关系约束后者，仍不得把局部五处非平立方投影范数 $1/5$ 当作全局原对数非零，或把 $\Pi$ 与 $B$ 交换。此路线已新增实际原输入，但无穷多个不同研究素上的通常有限性尚未证明。[R1462](results/R1462-an-alternating-rank-zero-input-and-one-original-rank-two-output.md)


## R1455–R1457已经付清与仍缺的原非零

R1455已把原双惯辅助素条件中的两个比较量同时取单位：每个研究惯素及每个深度，都有正密度的依次选择 $q,r$，使已知两点的真实 $\delta$-Weil 张量 $B_{q,r}$ 与原 $RR$ 混合符号均为单位。两原对角表已构造，平凡角色修正及实际 Robert 类的积分精度已保留。有限通常主部时 $EE$ 混合指数估值恰为 $v_p\#\Sha(E_{225}/\mathbf Q)[p^\infty]$，原 $ER$ 指数为其一半；无限情形仍允许两个目标符号在任意深度消零。故比较量存在性已解决，尚缺目标原符号在无穷研究素数上的非深消零。[两对角表与校准](results/R1455-two-rational-diagonal-tables-and-the-mordell-weil-calibration-of-the-original-mixed-symbol.md)

R1456在同一个固定三分平移 $g$ 上得到两个以秩零行归一的完整中心条件，但 $m(s_0)$ 与 $m(s_1)$ 没有被证明相等。真正 native 角投影不能透过 $B$，第二槽 Weyl 操作不能去掉共角色伴项。R1457将差精确写为三个原周期：
$$
N(T_-)-N(T_+)-\frac{J(g)-J(B_*g)}{ce(g)}
=\frac{k_2e(v_{2500})}{e(g)}L(h_{-200}(\delta\,\cdot)).
$$
所有参考质量、尺度与旧标均固定非零，故缺口就是左端在无穷不同研究素上的非零，而不是归一未知。[两个中心](results/R1456-two-centered-conditional-logarithms-of-one-nonzero-mass-three-division-translate.md) · [三张周期表](results/R1457-three-original-projective-periods-and-the-two-complete-ternary-neighbours.md)

R1457亦付清两参考对在 $B_{5,\infty}$ 的真正 $\pi_{-50},\pi_{10}$ 提升及其不同三进邻线。固定其它旧标的正高列为 $(-648,-180000)$、$(324,225)$，负高列为两组秩一乘秩一。指定范数七移动在 $\pi_{10}$ 原低行留下精确 $+1/2$，但 $\pi_{-50}$ 正高列的质量为零；不能除以这个零质量制造非零约束。需要证明原整个中心条件对实际 Hecke 作用后每一分量仍可控制；完整四变量交换保持高列，本身不完成该闭合。当前继续计算范数七全部旧向量及原未归一化周期，不把只在三处成立的投影扩大为全部旧位结论。

## R1452–R1454的原标量与完整旧项

R1452的水平 Weil 配对比较给每个研究惯素一个固定 $C_p$，全部原强射线辅助素满足 $d_q^2=C_p b_q^2$ 至固定损失后的任意精度。配对 $b_q$ 可在每个深度取单位；但 $C_p=0$ 恰与未排除的通常 Sha 无限情形相容。有限时 $v_p(C_p)=v_p\#\Sha(E_{225}/\mathbf Q)[p^\infty]$，没有因此证明无穷多个 $C_p$ 非零。[R1452](results/R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md)

R1453的完整双惯符号 $W_{q,r}$ 位于阶 $d=\gcd(q+1,r+1)$ 的两个残域圆群张量中，指数为 $I_{q,r}$。每个充分大惯素 $p\mid d/\gcd(d,I_{q,r}^2)$ 都足原 $E_{225}$ 通常主部有限。待证的是这些商的惯素支撑无界。可容的不同 $q,r$、真实行非零或任意别的角色非零，都没有给指定混合一阶系数的所需阶。[R1453](results/R1453-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-fixed-rank-two-curve.md)

R1454已经付清跨研究素数完全相同的固定 Brandt 表、真实全部好 Hecke 恒等式，以及 $H_X$ 的一个固定旧轨非零质量 $m_X$。某完整绝对轴对数组合因此等于非零的 $(1-\alpha^{-1})m_X(\lambda\log_p\lambda+\bar\lambda\log_p\bar\lambda)$。缺口已经从“能否得到非零质量”移到：所有左端旋转旧态与非轴项的原对数，能否同时由一个固定有限秩至少二曲线族的坏假设控制。射影对数和纯轴差会消去新增项，不能省略这些实际投影。[R1454](results/R1454-one-fixed-ordinary-brandt-table-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md)

## R1448–R1451之后仍未闭合的三步

R1450及补证对固定 $E_{225}$ 的每个好split辅助素 $q$ 给研究素之前已定义的有限域指数。负号 $\chi_{-8}(q)=-1$ 时，$I_q=[\mathbf F_q^\times:\langle\prod u^{\operatorname{Tr}(f(u)/i)}\rangle]$；正号时使用 $I_q^{(2)}=[(\mathbf F_q^\times)^{\otimes2}:\langle\sum\operatorname{Tr}f(u)(u\otimes u)\rangle]$。每个充分大惯素因子分别满足
$$
v_p(\#E(\mathbf F_q))>4v_p(I_q),\qquad
v_p(\#E(\mathbf F_q))>6v_p(I_q^{(2)})
$$
便足通常主部有限。完整双变量的未分歧系数、反对角自动split、全阶射线导出、两符号不同参考Euler阶及四次交叉项均已付清。未证的是相应两个整数商具有无限多个不同惯素因子；同余可容辅助素的正密度没有证明原符号满足阶条件。[原证书与两号补证](results/R1450-a-finite-split-prime-symbol-for-the-usual-primary-group-of-the-curve-with-coefficient-225.md)

R1449–R1451已将原两变量行的条件对数恒等式推进完整旧同余算术酉群，固定普通射线上的有限旧表和普通边界分布精确读出原三曲线的首导；并保留真正所有 $\operatorname{Sym}^k$ 多项式与输出坐标。仍需在无穷研究素数上证明这些指定对数周期非零。高权非零张量只保证一个别的矩。R1454已另证一个固定旧轨质量非零，故原先缺少质量启动的步骤已解决；但该旧态及所有辅助Hecke项的对数尚未由原坏条件控制。[条件关系](results/R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md) · [完整算术群](results/R1451-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-three-original-logarithmic-periods.md)

R1448的整投影在预先固定有限split素集及深度的一素变化直和上具有最大指数界，完整原旧空间消失已证。投影Hecke组合可能引入新的split除子和更深旗；需要同时控制最后真正产生的全部支撑。对预设范围避免极近单位的指数估计、或在selfdual差旗上删去一个局部因子，都尚未证明这一步闭合。[整同余指数](results/R1448-the-integral-congruence-index-at-finitely-many-marked-split-places.md)

R1447的全第一球滤器保留原质量并消去任意多完整六角项；若原中心值零，滤后周期的精度除以辅助素对数可以任意大。所缺的有效算术界必须施于这个完整周期本身，不能用滤器系数的高度代替周期高度。[完整滤器](results/R1447-the-full-first-sphere-filter-at-one-split-prime-for-the-original-integral.md)

## R1445–R1446之后的原有限赋值

R1445已经在固定 $p\equiv17\bmod24$ 的进一步进列上，对每个固定纯深 $p^{2m}$ 及相对密度一的研究素数给出 $\gg p^{2m}/\log^2p$ 个原私人分裂除子，辅助Hecke因子恰为一。故纯对角的有限乘积非挠及其大分母均已付清；还需要在无穷不同研究素数处控制完整 $\log_pU_{p^{2m}}$ 的全深赋值。有限组深度同时非挠不能交换为固定 $p$ 的无界深度低赋值。[纯层证明](results/R1445-density-one-pure-prime-diagonals-with-many-original-split-divisors.md)

R1446已证明原完整倾斜积分的首变化阶有限，并给至多 $(1/2+O(1/\log p))p^2$ 的真实矩界。其全部旧型、偶球的 $K$ 下降、六角筛及三球误差均已保留。所缺为中心值 $M_0$ 的跨素数非零；局部解析函数非恒允许该中心值消零。[首变化阶](results/R1446-finite-nonflatness-and-the-first-angular-degree-at-the-original-row.md)

R1444补证把整个原赋值 $\nu=v_pA_p$ 精确编码进两个固定Euler乘积的惯素半径。分裂处则有真实损失：固定 $F$ 的 $\sum_{\ell\ {\rm split}}\log^+(1/R_\ell(F))$ 发散，已由原私人除子和完整对数导数证明。不得将这项省略来套用全局容量论证。仍可研究不同完整对象，但必须重新付清所有非研究素数的代价。[精确半径及分裂损失](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)

## R1443–R1444之后仍须证明的原非零

混合样本的辅助Hecke因子已经补齐：R1443在任给有限组研究惯素和指定偶深上构造$N=P^2q$，$c(N/p^{2m})\ne0$；单研究素数时它为单位，并可同时指定任意多个外层split因子的精确非零估值。已证明这些活跃混合样本的原既约分母没有统一固定幂上界。选中因子的局部角度可指定，但剩余乘积具有与原$A_p$相容的精确补偿；需要控制的是完整乘积。[R1443](results/R1443-simultaneous-private-split-primes-with-a-nonzero-original-hecke-multiplier.md)

R1444由同一原乘积给一个与研究素数无关的有理级数$\Phi$，其在惯素$p$的完整二阶Frobenius整性当且仅当$A_p=0$。若$v_pA_p=\nu<\infty$，纯深差系数的估值最终恰为$-2m+2\nu$。其复自然边界、非D有限性和正实值均已证明，尚须证明整性在无穷个不同研究素数上失败；自然边界不直接给这种算术结论。[R1444](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)

## R1439–R1442之后的全深原标量

原首导现有固定整范数壳检验：$p^{2m}\parallel N$ 时 $\delta\log U_N\equiv-24(-p)^m c(M)A_p\bmod p^{2m}$；在纯对角，无界深度的满精度同余等价原 $A_p=0$。半乘积自身为平方，在 $p\equiv5\bmod12$ 的多研究素数上可把同号整除汇入 $D(V_N)(2-\operatorname{Tr}V_N)$。所缺是实际原点值或既约split分母的有效控制，$c(M)=0$ 时已有同余自动成立。[R1439](results/R1439-global-norm-one-products-at-every-depth-of-the-original-hamilton-derivative.md)

这个点值现在有固定有理Hecke源和 $S_4$ 商：完整24生成元递推、不同纯深度的无抵消divisor以及双norm变量的有限Euler式都已证明。第二branch还有固定全实relative-norm源。全函数非恒或分母支撑变稀并不决定其指定branch值。[R1441](results/R1441-a-fixed-rational-hecke-source-and-finite-euler-factors-for-the-original-split-divisors.md)

有限原乘积非挠已不再是缺口：在任意有限组惯素的任意精确偶深进列，都能使原 $V_N$ 在外层split素的估值为固定 $18D_*\ne0$，并得到无穷乘法独立样本。这个定理仍允许辅助Hecke因子为零，也未控制纯对角极限的研究素数估值。[R1442](results/R1442-a-private-split-prime-in-the-original-product-on-every-prescribed-even-depth-progression.md)

原四次模型的倾斜轴已保留真实12反周期、六项全投影、严格秩零旁对、两端质量与13/19全局相位；局部解析系数独立排除的是整分布取消，仍须证明原完整单积分在无穷素数上非零。[R1440](results/R1440-the-six-complete-even-projections-and-both-masses-on-the-tilted-quadratic-apartment.md)

## R1434–R1438之后的原检验

R1434的密度一、任意多真实单位Fourier支撑仍容许整个principal级数恒零，其实际第三向量就是反例。R1435的两旧表与原principal数位联合等分布给 $o((p+1)N^2)$，首导消零所迫 $N$ 整除尚未被排除。仍须同时使用原好Hecke系统与全部wild标签。[R1434](results/R1434-density-one-unbounded-unit-fourier-support-on-the-physical-hamilton-sphere.md) · [R1435](results/R1435-joint-distribution-of-the-marked-quaternionic-tables-and-the-original-principal-digit.md)

R1436的新四次角色实现已经纠正为 $B_{3,\infty}$。三进自扭与正规化子反交换直接排除旧split一维线，全表示维数12或4，只取其中二维单位环面不变子空间。真实 $j$ 处理二进反字符线后，两原signed级数仍与新模型差单位。两个替代普通CM字段的切向量不等于原反圆分切线，经典单copy原曲线的holomorphic点regulator恒零。旧Hamilton稿与其所谓全二维旧型已明确撤回，不能重用。[正确替代证明](results/R1436-the-quartic-tests-on-the-algebra-ramified-at-three-and-their-original-signed-derivatives.md) · [直接反证与历史更正](results/R1436-a-quartic-hamilton-model-for-both-original-curves-and-its-exact-genus-tangents.md)

R1437的原Cauchy微分具有全边界shadow支撑，不能在整个端点变量上等于有限代数微分的原函数；在 $p$ 换位后的proper曲线，原全好Hecke系统也不出现于所述有限cohomology对象。单独CM点对的算术特殊值公式仍未被排除。[完整边界及适用范围](results/R1437-the-complete-cm-endpoint-kernel-and-the-original-good-hecke-system.md)

R1438在四次 $E_{-200}$ 行获得全未投影单一秩一对 $E_{-50},E_{100}$；严格AFE与完整signed比较给所有充分大惯素的奇矩 $M_1\ne0$。真实Gaussian射线在正密度 $p\equiv5\bmod24$ 给全旧向量的两期，式(6)保留所有中央环、端帽和Busemann权。尚须对原偶矩 $M_0$ 求出实际跨素数非零关系；两期、原奇矩和内扭的奇偶相位不单独给此关系。[完整局部证明与严格证书](notes/2026-12-08-the-single-rank-one-pair-in-the-complete-quartic-dyadic-moment-and-its-gaussian-ray.md)

## 同一原导数与已证邻点输入

R1432对同一 $E_{225}$ 建立 Hamilton $B_{2,\infty}$ 模型，以 $E_{400}$ 为秩零参考。新旧完整有界 signed 级数在 $\Lambda[1/p]$ 中相差单位，原首导非零等价；四轴矩仍只有原对角 $A$ 与非对角 $B$ 两通道。3处原线只支撑中央边，非对角四轴使用导子 $\delta^6$、阶被9整除的角色，不能用有理sextic秩一邻线代替。[R1432及完整三进补篇](results/R1432-the-hamilton-model-of-the-original-rank-two-signed-derivative-and-four-integral-cm-axes.md)

R1433已证真奇邻的整个未额外投影log矩非零：全球 $\omega,\delta$ 筛后恰剩 $\Omega_*=\eta_{60}$，两因子 $E_5,E_{18000}$ 有严格解析秩一证书。其六期原始Mellin表为 $(B_0,B_*,B_0/4+B_\#,0,B_0/4+B_\#,B_*)$。$\Omega^\#=\Omega(\chi_5\circ N)$ 的两因子 $E_{28125},E_{50000}$ 均秩零，固定 $C=f_2(o)\ne0$，偶signed增广为 $(p+1)C$ 单位。所有中央环、两端尾项与Busemann权均保留；原偶矩仍是同一真实分布上另一个完整核的积分。[R1433及六期、共同ray、偶参考全文](results/R1433-the-single-rank-one-pair-in-the-complete-hamilton-neighbour-moment.md)

在共同 $\mathbf Q(\zeta_8)$ ray上，两个模型的非零奇矩同时出现在正密度 $p\equiv17\pmod{24}$；相对轴倍率的log非零，但六角平均从六次项才起，两全局测度仍不同。另一完整计数把许可邻点扩到每个充分大的惯素：$\gg p$ 个真首边给 $\gg p^2$ 个原深二顶点取同一单位 $C$。然而实际分布 $\mu_5-\mu_3$ 与奇邻在整个principal支上相同，并零化全族传回核；已知首边质量能区分它们，仍须把此额外信息用于原积分。[完整邻点计数与闭包检验](notes/2026-12-08-a-positive-proportion-of-the-second-hamilton-sphere-and-the-closure-of-the-neighbour-tests.md)

首同源球另给两个真实primitive periods $S_+,S_-$。在固定正密度 $p\equiv-1\pmod{m_0}$，$2v_p(S_+)=v_p\mathscr L_{225}(\nu_p^-)$、$2v_p(S_-)=v_p\mathscr L_{225}(\nu_1^-)$，故 $S_+\in p^2$，原首物理位只剩 $S_-/p$。尚须证无穷多个研究素数上 $v_p(S_-)=1$，或直接证明原完整首导有任意有限估值。[完整首球与共同秩零归一](notes/2026-12-08-the-first-isogeny-sphere-of-a-weight-p-plus-one-cm-form-and-the-physical-angular-derivative.md)

## 当前最短命题：固定同一个原始输入

R1422已给出每个实际非零旧频率返回同一原全级数的非零比例，并固定一对原始输入。R1425明确旁角色及四个非零中央值。R1426在同一原始对上证明同号角族全盘投影为零，每个单对数投影各自返回原首导的一半；额外二次范数掩码已不再需要。指定有限斜率投影本身仍可能为零。[R1425](results/R1425-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md) · [R1426](results/R1426-the-same-sign-angular-family-and-the-two-half-derivatives-of-one-primitive-theta-pair.md)

准确的剩余充分命题为：在p惰于Q√−3且裂于Q√5的集合中，无穷多个p有
\[
(\mathcal N'_{A0,p}(0),\mathcal N'_{OD,p}(0))\ne(0,0).
\]
每个坐标用固定角色、固定膨胀、原tame/wild标记、old输出depletion及同一物理素位。任一有限估值都可；固定二元组抽屉给一条rank2曲线。现有定理仍容许两个坐标同时为零。

R1428–R1429已将高权的相对比较提升为确定的原物理符号与绝对估值：在 $n=t(p+1)$、$1\le t\le p-3$、$12\mid n$ 下，两原周期满足 $A_tR'_t=B_tR_t$ 且 $R'_t/R_t\equiv1\pmod p$；全部充分大惯素的原系数位都有 $2v_p(A_t)=2v_p(B_t)=2v_p(A_t+B_t)=v_pH_{C_i}(n)$。因此不再缺这两项的非抵消，也不再缺未知的局部零常数；尚缺无穷多个p上原高值的估值恰为二，或更弱的整个原首导具有任意有限估值。[R1429](results/R1429-the-unsquared-relative-sign-and-no-cancellation-of-the-two-physical-periods.md)

两个奇邻秩一补全的原始增广已由R1427证为非零；原秩二目标还须积分全部非线性核，不可用核的一阶导数替换。[R1427](results/R1427-nonzero-primitive-inert-augmentations-for-the-two-rank-one-gaussian-completions.md)

缺口清单的实质变化：未知旁角色与旁L值、旧频率选择、两个单对数方向的相减、两实际周期的相对符号与相消、绝对环面比较的未知零常数均已去掉。当前集中在同一个原投影的跨素数非零；新增等价表述不计作完成。

最新完整奇邻比较已证明：同一改变旧向量上的两个秩一分量给原log矩同号相等，所以整个未额外投影的原log矩非零；尚须将这个真非零输入与原偶行传回的完整非线性核比较。[完整奇邻矩](notes/2026-12-08-the-nonzero-full-logarithmic-moment-on-the-odd-translate-with-both-rank-one-components.md)

## 最短的充分条件

1. 在 R1390 所指定的分裂射线，证明有无穷多个 \(p\) 各存在一层 \(n\) 使完整的 Gross 点加权和 \(S_{p,n}\not\equiv0\bmod p^n\)。等价的一阶条件是该素位原环面周期的 \(R_p'(0)\ne0\)，也就是同一普通 theta 测度在单位群上的对数矩非零。层数可以随 \(p\) 改变，导数可以有任意有限的正估值。[R1390](results/R1390-the-fixed-weight-two-split-gross-point-traces-and-the-full-ordinary-first-derivative.md) · [R1399](results/R1399-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md)
2. 对 \(p\equiv11\bmod12\)，令 \(\ell=(p+1)/6\)。在无穷多个这样的 \(p\) 证明式 \(-[u^\ell]V_1B^{72}h/A^2\) 模 \(p\) 非零。\(A,B,h\) 和 \(V_1=u^{12}P_1(1/u)\) 都是固定原有理系数级数，\(V_1\) 从 \(7u\) 开始。右式一旦非零，原曲线 \(D\) 的临界值 \(H_D(p+1)\) 估值恰为二。同一主题下，原两型对角比较还允许在每个素数使用不同的一层 \(k\)：只要实际比值 \(H_D(kd_p)/H_{R_0}(kd_p)\) 的估值小于 \(4(1+v_p k)\)，即得该素数通过，其中 \(d_p=p-(\frac{-3}{p})\)。[R1401](results/R1401-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) · [R1374](results/R1374-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) · [R1375](results/R1375-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md)
3. 在同一类分裂素数中，对任意给定有限集合 \(T\)，找到一个与 \(T\) 不交的有限非空集合 \(S\) 和一组深度 \(\mathbf k\ge2\)，使 \(D_*^2(\prod_{p\in S}\bar\pi_p^{k_p+1})J^\circ_{\mathbf k}\) 在 \(\mathcal O_K[G_{\mathbf k}]\) 中不整。R1402 证明这给出 \(S\) 中至少一个原导数非零。等式在同一个固定域 \(K=\mathbf Q(\sqrt{-3})\) 成立，反侧分母和各个 Euler 因子均已计入。目前的范数及复绝对值界与非零整群环系数相容。[R1402 完整证明](results/R1402-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md)

在分裂处，R1392 的两张固定表还可直接检验 \(D'\)，即使同一素数处 \(D\) 的导数为零也适用。两个原秩二行若在无穷多个不同素数处至少一行通过，即有一条固定曲线在无穷多个素数处通过。已证 \(D\) 的通常主部在 \(5,7,11,13\) 有限，\(D'\) 在 \(7,11,13\) 有限。[R1392](results/R1392-two-fixed-gross-point-tables-and-an-integral-quotient-for-the-second-rank-two-curve.md) · [R1387](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

## 三条固定曲线的联合首数位

R1403 已从实际五进旧型求得第二条分子：同一 \(u,A,B,h\) 下使用 \(V'_1B^{120}\)，且 \(V'_1(u)=35u+O(u^2)\)。对每个适用的同一惰素 \(p\equiv11\bmod12\)，令 \(\ell=(p+1)/6\)。如果
\[
 \left([u^\ell]V_1B^{72}h/A^2,\ [u^\ell]V'_1B^{120}h/A^2\right)
                  \ne(0,0)\quad\text{于 }\mathbf F_p^2,
\]
则 \(D,D'\) 中至少一条在这个 \(p\) 有整个通常主部有限。是否有无穷多个这样的 \(p\) 尚未证明。相同参数给出了两个可以一起检验的系数；极化次数不同，现无已知可逆 Frobenius 矩阵把它们识别为必须有一个非零的两项。[第二行、参考和同位比较](results/R1403-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md)

R1405 在全部 27 项上给出的混合首位只读同一个 \(D'\) 原首位。交换三进投影所见的两对秩零中央贡献在权零相消。这些秩零贡献单独非零，权零的相消仍然容许原导数为零。[二元比较及完整投影](results/R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md)

R1406 已为 \(C=E_{225}\) 同时付出有理秩二、原 \(2,3,5\) 处旧特征与通常 Selmer 控制。在已同时建立三行判据的充分大素数 \(p\equiv11\bmod12\) 上，最短联合条件是上述两个原系数与 \(a_{225}^{(p+1)}(0)/p\) 三者至少一个模 \(p\) 非零。\(a_{225}\) 的原次数为 90。\(D\times E_{324}\) 的完整 27 点迹在两个坐标轴分别给出 \(h_{-200}(\delta z)\)、\(a_{225}(2z)\) 乘已知非零参考，均归于同一 360 度物理截面。此次比较扩大了可用的固定曲线族。还没有证明三者在无穷多个素数处不能同时为零。[R1406 全文](results/R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md) · [54 曲线的秩与中央值证书](notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md)

## 当前最短的两行检验

\(D'\) 与 \(C\) 的原 360 度截面现对**所有充分大的惰素**有同一充分条件。令 \(s_A=-27a_{225}(2z)/64,\ s_B=h_{-200}(\sqrt{-3}\,z)\)。证明在无穷多个惰素 \(p\) 上， \((s_A^{(p+1)}(0)/p,\ s_B^{(p+1)}(0)/p)\) 模 \(p\) 非零，即完成固定二元组的目标。R1407 等价地把这一位落实于两条整 Serre 类，分别在两个固定三挠点对 \(1,x\) 取总留数。其和在二重覆盖上的余项全部由 (5e) 给出，仍缺无穷多个素数处这些剩余系数的非零。两类之和为零的素数还可以检验每个单独类。[全六倍权的原比较](notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md) · [两原 Serre 类，式 (4)–(6)](results/R1407-the-two-original-serre-classes-at-the-fixed-three-division-points.md)

R1410 也允许首位以上的消去。若无穷多个相应惰素上某个原 \(\sum_{\ell\ge1}\lambda_\ell g_\ell\) 非零，则相应通常主部有限。已知每个指数子列都有无穷多个单位，且每列的代价恰为 \(\ell+v_p((\ell-1)!)\)。缺口是同一物理位的加权总和。固定 Euler 原函数的平凡角精确检测这个总和，非平凡角则已经固定了整个原函数的半径。因而由首导消失所得的平凡角延拓，尚未构成在几乎所有素数处延拓的同一固定截面。[整角商](results/R1408-the-integral-angular-quotients-of-the-two-original-supersingular-theta-sections.md) · [Newton 展开](results/R1410-the-exact-newton-transform-of-the-original-supersingular-derivative.md) · [固定原函数](notes/2026-12-08-a-fixed-euler-primitive-for-the-original-mellin-derivative-and-its-full-local-radius.md)

在普通分裂处，R1409 的 156 个同轨简单非挠点和逐父单元的精确估值保留了 \(s_A,s_B\) 本身。原 \(\log_p x\) 总矩还含所有标签的质量。要用这条路线，须在无穷素数处排除同阶贡献的总相消。[两套原质量的完整积分](results/R1409-the-non-torsion-equality-fiber-and-the-original-mass-weighted-logarithmic-child-integrals.md)

## 已确立的边界

- 惰素上的高中心值、密度一的有限角色非零以及秩零参考的单位性，分别控制特征零值、移动的角色或另一条曲线。原条件需要同一指定素位上秩二分子的估值上界。R1397 给出的有理平方 \(H_D(6k)=2r_k^2\) 消除了平方根的系数域歧义，未限制 \(r_k\) 在原位置的赋值。[R1397 及同号补篇](results/R1397-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)
- R1404 的同一物理嵌入给出所有有限层非零的 \(\mathcal B_{p,k}\)，误差至少被 \(p^{2k}\) 整除。纯野轨道给出完整同源范数缺陷和校正后的迹同余。目前缺少在无穷多个 \(p\) 对同一物理位证明 \(v_p(\mathcal B_{p,k})<2k\) 的某一层。所有有限层的线性独立性与极限为零相容。[完整普通矩及补证](results/R1404-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md)
- 对面 CM 射线上的各个有限层系数已由固定扭点给出。每个系数都是单位，也可能在带标签的对数和中抵消。R1401 的 \(\rho\) 具有完整的椭圆单位范数关系；原子层标签经 \([\pi]\) 旋转后才对应乘法范数的父点。普通测度的父点及其参考质量仍须保留。[R1400 及同号补篇](results/R1400-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md) · [R1401 及同号补篇](results/R1401-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md)
- 高斯固定曲线的原二维导出类、\(\mathbf Q(\sqrt{-7})\) 的 \(\pm506\) 两原系数及 \(E_{24}\) 的固定 Brauer 坐标，都是独立的充分条件。它们分别还需在无穷多个素数控制指定原类的首导数、整除深度或非零性。[三个入口与证明索引](open.md)
- 相邻 \(E_{137},E_{219}\) 课题第一会话的第 62 项，已在原局部像中扣除秩二基线，得到增量整格的零化整数 \(\log D_H^{\rm inc}=\tfrac12 H\log H+O(H)\)。该会话仍需证明某个原类的素数支撑无界。这条结果适用于相邻高斯曲线，对这里固定的立方行尚无原类比较。[相邻会话提交](https://github.com/Rogerhu12/math-research-public/commit/4b8fc17d)


## 全部有限 wild 层的同一个二次系数

R1411 证明真正原始 \(p^{2j-1}\) 阶 theta 值确定同一 \(H(0)\)，完整 trace \(S_m\) 的误差属于 \(p^m\mathcal O\)。对无穷多个研究素数，各证明某个深度 \(v_p(S_m)<m\)，就得到目标。首层只是原整角商第一系数的单位检验；后层容许首位为零而高精度成功。把核全正化会只留下模 \(p\) 的结论，在模 \(p^r\) 中必须保留最后 \(r-1\) 层未平方核。有限角色值本身非零、各复平方为正、或 signed \(\mu=0\)，均尚未排除其在原点有四阶因子。[R1411 完整精度补篇](results/R1411-the-original-wild-theta-orbits-and-the-signed-iwasawa-degree.md)


## 原三行的同一固定行列式

R1412将72与360度原行归于同一固定数列 \(K_D(n)=5^{n/2}J_D(n),K_A=J_A,K_B=J_B\)。集合中全部通常主部无限，迫其两行行列式在 \(n=2(p-(\frac{-3}p))\) 处被 \(p^5\) 整除，三行则被 \(p^9\) 整除；所有更高采样层的完整阶乘修正见原文。这个条件已同时覆盖普通和超奇异的全部充分大好素数。当前还须证明某一固定两行或三行数列在无穷研究素数处低于这个门槛。特征零的非零，以及另一辅助素位的估值，均未给出所需的研究位结论。[同一个固定行列式](results/R1412-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md)

R1413保留 \(D\times D\) 的完整四个旧乘积，严格证明三个秩零中央贡献各非零且精确相消。原偶极 \(1/x\) 的中心化测试来自 \(D\) 的72度行；另两原Serre类仍在不同的360度测试中。完整局部谱没有把这些不同测试自动识别，也没有使三个秩零项的高阶系数分别消失。[双高行的四项](results/R1413-the-four-complete-products-of-the-two-high-dyadic-rows-and-the-even-serre-test.md)


## 原CM整差与无变动分母的整数

R1415已把 \(p\equiv5\bmod12\) 的原首数位写成一个整权 \(p+2\) Gaussian形式在原超奇异点的值，并证明同一真实参考值为单位。两行三次整差的CM值为单位乘 \(\Delta(p+1)/p^3\)，共同bad迫其被 \(p^2\) 整除；全型两梯则严格保留分裂素上的额外一个carry。仍需在无穷研究素数排除相应整除，不能用普通Gaussian族的非零q展开代替原点取值。[R1415及完整联合补篇](results/R1415-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md)

R1414的有理实trace已逼近同一个 \(h_i\in\mathbf Z_p\)，但除参考时的非p分母随层变化。R1416的相反wild配对消去了这些变动分母，首层原Green迹在统一固定整数放大后真正属于 \(\mathbf Z\)，bad时属于 \(p\mathbf Z\)。它的固定有限 \(\mathrm{SU}_2\) 表保留全部 \(p(p+1)\) 个邻点和 \(k^2/2-1/12\) 的实际切向权。已证无权谱、相同参考单位或所有标架的lift判据，均未证明原加权整数在无穷p不被p整除；这就是此路线还需补的命题。[R1414](results/R1414-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md) · [R1416及完整frame证明](results/R1416-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md)


## 原 signed 标量及其固定 E75 表示

R1418的完整相反配对现直接给原首导的全层有理近似，统一固定分母，误差为 \(p^m\)。需要证明在无穷研究素数各有一层 \(p^{1-m}\sum_s s z_{i0,m}(s)\) 的估值小于 \(m\)。这一条件容许第一位乃至任意有限多位为零。首层的线性切向和与原 \(s_i^{(p+1)}(0)/p\) 同时非零；全角平均已经去掉全部互补 Hermite 系数，而单一角尚未去掉。[完整首导及全角补篇](results/R1418-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md)

R1419将原两目标连同各自真实秩零参考放入同一 \(\pi_{E_{75}}\)，有限环面角色仍分别为 sextic Kummer \(3\) 的 \(\Omega\) 与 \((\chi_{-8}\circ N)\Omega\)。两原首导读取同一个二进十顶球；同时为零恰杀中心和整个距离二球，距离一三点本来恒零。更深球的原读取尚未由这两个导数控制，不能用局部表示不可约性跳过这一点。R1420的两个真单位则给精确的首导乘积和二次楔；常数项的非零未排除它们同时为零。[真转移及二进球](results/R1419-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md) · [四旧交换和两单位](results/R1420-the-four-old-translates-of-one-mixed-definite-form-and-two-signed-units.md)

R1417的完整两位 isogeny 球已经逐项计算：真实 Eisenstein 权、Honda 导子修正和高 Hermite 系数共同作用，使两个高输入自动相消，只剩原 \(-\Delta(p+1)/((p+1)!(2p+2)!)\)。这条路线没有另一个独立高系数可供非零论证。[全文和自动相消补篇](results/R1417-one-cartier-image-of-a-weight-three-gaussian-form-at-the-original-supersingular-point.md)


## 原权二分量的非零性

R1421已把两个原首位都写成同一个固定 \(f_{75}^{[M]}\) 的标量，等于固定模参数下超奇异二重极的总留数。真正商曲线只需四个局部系数；该线性读取在所有 \(A M_4\) 上为零，在 \(B=\theta f_{75}\) 上严格为 \(1\)。缺口因此是**实际原表所生成的 \(B_p\)** 在这个非零读取下的值，而非读取本身是否存在。尚未证明无穷多个 \(p\) 的任一原值非零。[R1421 全文与两个补篇](results/R1421-the-fixed-weight-two-newform-in-the-complete-quaternion-norm-shells-of-both-supersingular-first-moments.md)

R1422进一步在明确正密度惯性素数上构造实际固定权二 nearly overconvergent 类，其 \(U^2=-p\) 投影为
\[
 24(\log_p\gamma/p)\,\mathcal N'_{ij}(0)f_{75}^{[M]} .
\]
这是特征零的原导数，可有任意有限正估值。在无穷多个研究素数证明 \((i,j)=(225,25)\) 或 \((-1800,-200)\) 的这个投影非零，即给原固定秩二曲线族的整个通常主部有限。

该证明已完整处理所有旧 gcd 层、旧 Euler 因子、权一非genus与genus切向量以及真实有限斜率空间。补篇又证明：所有真正出现的频率都是尖点频率，固定旁角色 \(\Lambda\) 的中央值非零，而移动的原角色始终是同一个 \(\Omega_{\rm id}^{-1}\kappa_X^2\)。全圆盘恒等式已建立，求导确实返回原 \(\mathcal N'_{ij}(0)\)。现仍须证明此**指定投影系数**非零；Artin 单位对数的线性独立性、固定旁 Rankin 因子的非零性及其他有限 wild 特化的非零，都未单独解决它。[R1422 全文及固定角色补篇](results/R1422-the-full-signed-derivatives-as-characteristic-zero-finite-slope-projections-of-logarithmic-theta-products.md)
