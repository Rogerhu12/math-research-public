

# R1077：双二次域的真实余循环与整反圆分矩

本卷承 [七同源与同处派生类](R1077-e63-seven-isogenies-and-same-place-derived-pairings.md) §§27–42，沿原编号。固定E63的通常全Sha主目标仍未完成。

## 43. 全双二次迹格、两七图与完整Gauss相位

**状态：本节显示的实际恒等、整性和比较已证明；原指定低阶矩的独立非零仍未证明。**

采用 D17–D18 的所有规范。$d=(\delta+b)/2$、$d^2=\delta d-1$，$\bar d$ 表示绝对复共轭时等于 $-d$。以下另记 $d'=d^{-1}=(\delta-b)/2$ 以表示相对 $F/K$ 共轭。令
$$
g(z)=(U,V)=(\operatorname{Tr}_{F/K}(z),\operatorname{Tr}_{F/K}(dz)).
$$
这是 Colmez–Schneps III 公式 (31) 对有序基 $B=(1,d)$ 所取的真实变量。若其有向基取反序，就同时交换两迹和行列式的符号。

### 43.1. 驯导子格正好是两份 $252\mathcal O_K$

将 $z=x+dy$ 直接代入，得
$$
U=2x+\delta y,\quad V=\delta x-5y,\quad
7x=5U+\delta V,\quad 7y=\delta U-2V .
$$
因而 $g(\mathcal O_F)$ 是满足 $V\equiv4\delta U\bmod 7\mathcal O_K$ 的全部整对。一个方向由 $2V-\delta U=-7y$，另一个方向用上述逆式，特别是 $5+4\delta^2=-7$。由 $b=2d-\delta$，
$$
g(bz)=-7(y,x+\delta y),\qquad
g(36b\mathcal O_F)=252\,\mathcal O_K^2 .
$$
故 (31) 在每个驯平移类上只需单个笛卡尔格，不引入任何额外的陪集代表。相对范数同样有整解释
$$
7N_{F/K}(z)=U^2-\delta UV+V^2.
$$
这是 $4N(z)=U^2+7y^2$ 代入逆变换所给。设 $\eta_{36}$ 为 $\varepsilon_{63}$ 在 $4\delta^4\mathcal O_K=36\mathcal O_K$ 的完整局部因子，非单位处延零。在 $\mathcal O_K/(252)$ 两份中，广义物理标记的权恰为
$$
\mathbf1_{\,V\equiv4\delta U\pmod7}\,
\eta_{36}\!\left(7^{-1}(U^2-\delta UV+V^2)\right)
\chi^2(U_\kappa)\chi^{-2}(U_{\bar\kappa}).
$$
七部一旦有任一坐标为零就延零。因为在 $\kappa,\bar\kappa$ 的每个相对分歧标记上 $U\equiv2z$，故两处的因子 $2$ 相消。乘子 $4\delta$ 分别剩余 $+1,-1$，所以两个一维 Kronecker 核的七处第一轴标记严格为同一 $E[7]$ 上的 $(S,[4\delta]S)$，只有 $36$ 个双本原 $S$ 留下。两个独立的 $\mathcal O_K/(36)$ 标记仍必须各自求遍。

在 $2$ 处，$d$ 的两根模 $4$ 是 $\omega+2,\omega+3$，故该处的因子还可严格写为 $\varepsilon_2(V-(\omega+2)U)\varepsilon_2(V-(\omega+3)U)$，因为 $\varepsilon_2(7)=1$。在 $\delta$ 处，上式给真正的未分歧二次范数，任何一项非单位即该处为零。这一表达保留 $U,V$ 在 $2,\delta$ 的非本原坐标，只要求相对范数为单位。

每个局部 $p$ 坐标中的相同格替换以首行列式 $-7$ 作用，所得 $U,V$ 的特征零线性变换为整可逆。实际 $p$ 进测度须在 Colmez–Schneps III (32) 的平滑平移与相位后读取。以上有限式固定的是未平滑的广义驯试函数及其 (31) 的两条 Kronecker 格。若项目取 (32) 的每一双平移，亦须保留平移后的全标记和相位。

[Colmez–Schneps III §3，公式 (31)–(33)](https://www.numdam.org/item/CM_1992__82_2_143_0/)。

### 43.2. 全部驯标的精确 Fourier 相位

记 $w(U,V)$ 为 D19 中在 $(\mathcal O_K/(252))^2$ 上延零的完整权，$\mathrm e(t)=\exp(2\pi i t)$。取
$$
\widehat w(P,Q)=\sum_{U,V}w(U,V)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
 \frac{PU+QV}{252\delta}\right).
$$
由于绝对不同理想 $\mathfrak D_F=(\delta b)$，有 $\mathfrak D_F\mathfrak f_0=(-252\delta)$。D19 给 $z\mapsto g(z)$ 在完整标记之间的单射。频率配对等于 $\mathrm e(\operatorname{Tr}_{F/\mathbf Q}((P+dQ)z/(252\delta)))$，在 $\mathcal O_F/\mathfrak f_0$ 上是本原的加性傅里叶变换。若 $P+dQ$ 是模 $\mathfrak f_0$ 的单位，用它乘标；若不是单位，则在失去本原性的某素处被一个最后非平凡的主单位固定该加性字符，而本原乘法角色在该群非平凡。故
$$
\widehat w(P,Q)=9072\,\eta(P+dQ)^{-1},
$$
非单位处延零。特别是双七权为
$$
\chi^{-2}(P_\kappa+Q_\kappa)
\chi^2(P_{\bar\kappa}-Q_{\bar\kappa}),
$$
其余全部父权为 $\varepsilon_{36}^{-1}(P^2+\delta PQ+Q^2)$。

以下核单一相位。频点 $(1,0)$ 的和是 $G_F=\sum_z\eta(z)\mathrm e(\operatorname{Tr}_{F/\mathbf Q}(z/(252\delta)))$。相对于模 $4,9,b$ 的三个 CRT 幂等元可取 $189,28,36$，合计 $253\equiv1\bmod36b$。在七部，$z\bmod b$ 可取在 $\mathcal O_K$，故绝对迹实为 $\operatorname{Tr}_{K/\mathbf Q}(2z/(7\delta))$。$2/\delta$ 在 $\kappa,\bar\kappa$ 分别为 $+1,-1$。两个 Gauss 和互为复共轭，乘积 $7$。在二部，$F/K$ 分裂，因此因子严格等于
$$
\left\{\sum_{t\bmod4}\varepsilon_2(t)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
\frac{3t}{4\delta}\right)\right\}^{\!2}=16.
$$
括号是实数，因为 $t\mapsto\bar t$ 使乘法与加性两角色同取共轭；因本原性其绝对值为 $4$。

三部的扩张未分歧二次。对 $t\in\delta^2\mathcal O_K/\delta^4$，存在唯一 $c\bmod\delta^2$ 使 $\varepsilon_\delta(1+t)=\mathrm e(-\operatorname{Tr}_{K/\mathbf Q}(ct/(9\delta)))$，因为 $1+t$ 上的乘法化为加法且迹对偶完美。最后一层非平凡迫 $c$ 为单位。取 $c$ 的整代表。对 $t\in\delta^2\mathcal O_F/\delta^4$，因 $N(1+t)\equiv1+\operatorname{Tr}_{F/K}t\bmod\delta^4$，上述同一公式适用于 $F$ 的绝对迹和提升的乘法角色。将三部的 $z=z_0(1+t)$ 先对 $t$ 求和，内和仅在 $z_0\equiv c\bmod\delta^2$ 时留下该群阶。在 $F$ 与 $K$ 同取代表 $z_0=c\in K$，故 $F$ 的三因子严格等于
$$
\left\{\sum_{v\bmod9}\varepsilon_\delta(v)\,
\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
\frac{v}{9\delta}\right)\right\}^{\!2}=81.
$$
具体地，剩余群阶在 $F$ 是 $K$ 的平方，$\eta_\delta(c)=\varepsilon_\delta(c)^2$，$\operatorname{Tr}_{F/K}(c)=2c$。括号同样为实且本原，绝对值为 $9$。于是 $G_F=7\cdot16\cdot81=9072$。这个有符号常数同时适用于所有指定的普通 $p$。

### 43.3. 两个单极的固定重量三边界

将 $w$ 分别对 $V$ 和 $U$ 求和，得 $m_1$ 和 $m_2$，均以余下的坐标作自变量。D20 给出
$$
\widehat m_1(P)=\widehat m_2(P)=9072\,\varepsilon_{63}^{-2}(P).
$$
第二式用 $N(d)=1$，两个式子均保原延零。$\varepsilon_{63}^2$ 的准确导子为 $126=2\cdot9\cdot7$。在 $2$ 处，原角色的符号二次因子平方消去，模 $2$ 的三次角色仍本原；在 $\delta$ 处，最后的非平凡层阶三，两七处的角色为本原三次。因此模 $252$ 上的延零亦仅依赖模 $126$。

可在模 $126$ 的完整 Fourier 中严格定号。令
$$
g_{126}=\sum_{c\bmod126}\varepsilon_{63}^{-2}(c)
       \mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}\frac{c}{126\delta}\right).
$$
在模 $2,9,7$ 分别取 CRT 幂等元 $63,28,36$。二部的加性字符是 $\mathbf F_4$ 的绝对迹，非平凡三次角色在 $1,\omega,\omega^2$ 给出的 Gauss 和为 $1-\omega-\omega^2=2$。七部的共同加性尺度 $2/\delta$ 在两剩余域相反，乘法两角亦互逆，故为 $7$。三部的核为 $\mathrm e(\operatorname{Tr}_{K/\mathbf Q}(2c/(9\delta)))$；D20 的偶导子驻相表明其 Gauss 和为 $9$ 乘一个 $9$ 次单位根（乘法角色阶 $3$，绝对迹分母至多为 $9$）。绝对共轭使该和为实数，故为 $+9$。于是 $g_{126}=126$。对 $P\bmod252$ 取一维逆 Fourier，如果 $2\nmid U$，四个模 $126$ 的提升相消。如果 $U=2u$，共同负号因 $\varepsilon_{63}^2(-1)=1$ 不生相位。得
$$
m_1(U)=m_2(U)=
\begin{cases}
72\,\varepsilon_{63}^2(u),& U=2u,\quad u\bmod126,\\
0,& U\notin2\mathcal O_K/(252).
\end{cases}
$$
此处 $9072\cdot4\cdot126/252^2=72$。总质量为零。

选择物理 $K$-CM 格 $L=\Omega\mathcal O_K$，令 $T_u=\Omega u/126\bmod L$。未施加 (32) 的双 Kronecker 核的双极系数即总质量，为零。若用标准平移核
$$
\Theta_{T,0}(z,t)=
 e^{-t\overline T/A}\frac{\theta(z+T+t)}{\theta(z+T)\theta(t)}
$$
（精确的酉平移指数随标准的 $\theta$ 规范同步，留数为 $1$），其 $t_1=0$ 的单极系数是对另一核以 $m_2$ 加权的和，$t_2=0$ 同理。对于 $t=0$ 的有限部，$z$ 的导数是 $-\wp(T)+c_L$；$c_L$ 与 $T$ 无关，故总质量使其消失。两个单极在对方的 $z$ 方向都给同一代数读数
$$
-72\sum_{u\bmod126}\varepsilon_{63}^2(u)\wp(T_u)
=-\frac{72\cdot6\cdot126^2}{\Omega^2}\,
  \overline{L(\psi_{63}^2,2)}\ne0 .
$$
格和等式可从按每个剩余类的 $\wp$ 求和得到：减去 $0$ 类的 Eisenstein 公共项因总质量消失，单位轨的 $\varepsilon^2$ 同 $u^{-2}$ 抵消，每个理想有六个代表。严格的边值可先按 $|a|^{-2s}$ 正则化再取 $s=0$；在每个完整模 $126$ 格单元用有限权减去一个公共项，剩余为 $O(|a|^{-3})$，且正则化的相应上界在 $0\le s\le1/4$ 一致可和。因此不依赖条件求和的次序。

为核非零，将 $\psi_{63}^2$ 以 $N^{-1}$ 酉化，记为 $\vartheta$，其平方仍因无穷型而非平凡。Hecke 的解析延拓给 $L(s,\vartheta)$ 和 $L(s,\vartheta^2)$ 在 $s=1$ 全纯。在所有坏素同删 Euler，$3+4\cos t+\cos(2t)\ge0$ 表明对 $s>1$，
$$
\zeta_{K,S}(s)^3 |L_S(s,\vartheta)|^4 |L_S(s,\vartheta^2)|\ge1.
$$
因为 $\zeta_{K,S}$ 在 $1$ 只有单极，这排除 $L_S(1,\vartheta)=0$。被删因子在 $1$ 处有限非零，从而 $L(\psi_{63}^2,2)\ne0$。物理坐标下这是一个固定非零代数数，仅有限多个素处不是单位。上述两个单极属于真实全驯试函数，尚须另计算 (32) 的平滑、四个 $p$ 位单位条件和正规剩余才能读出横向矩。

## 44. 原单位余边界的有界核与完整反圆分各阶矩

**状态：本节显示的实际恒等、整性和比较已证明；原指定低阶矩的独立非零仍未证明。**

沿用 D17–D21。固定 $\pi$ 的嵌入，令 $d_\pm=(\delta\pm b)/2$，$d_+d_-=1$、$d_++d_-=\delta$。取相同普通 Igusa 坐标并用固定 $p$ 进单位归一每一 theta 的留数。以下 $S,T$ 表示乘法形式群坐标，$T\oplus T'=(1+T)(1+T')-1$，$[h]T=(1+T)^h-1$。记 $P(T)=T^{-1}+1/2$，故 $P([-1]T)=-P(T)$。这些归一乘子可统一搬到 D18 的固定非零周期中。

### 44.1. 四个实际单位条件对原单极的作用

对每个 D19 真正标记用
$$
K_U(S,T)=\widehat\Theta_{T_U,0}(S,T),\qquad
A_U(S,T)=K_U(S,T)-P(T).
$$
因七两支的单位条件，$U,V$ 都非零且标记为素于 $p$ 的挠点。Bannai–Kobayashi 推论 2.17 给 $A_U,A_V$ 在完整普通开圆盘上为有界整幂级数。D21 的 $H=\sum_U m_1(U)K_U=\sum_U m_1(U)A_U$ 也是有界测度。用 $m_1=m_2$ 和总质量为零展开，得
$$
\begin{aligned}
M={}&\sum_{U,V}w(U,V)A_U(S_1,T_1)A_V(S_2,T_2)\\
 &+P(T_2)H(S_1,T_1)+P(T_1)H(S_2,T_2).
\end{aligned}
$$
所有权均为 D19 的完整 $36$ 父权乘七图权。

四个 $p$ 位单位条件分别是四个线性型模 $p$ 非零，每一个由沿其对偶平移方向的算子 $1-M_L$ 实现，$M_L$ 是完整 $p$ 点群的平均。两条 $T$ 方向都在第一坐标上投满且互相独立。在 $T_1=0$ 取单极时，两个单平均只有平移 $T_1$ 为零的一项留下。双平均的此纤维有 $p$ 个点，映满第二坐标。在两条 $S$ 方向上，$H(S_2,T_2)$ 与第一坐标无关，两次投影到第二坐标同为全平均。所以四次操作在该极的留数等于
$$
(1-M_S)\left(1-\frac2p+\frac1pM_T\right)H .
$$
两个 $M_S,M_T$ 在同一普通 Amice 盘上取根单位平移，因而可交换且各自幂等；以 Poincaré 标记表示时所有平移同时搬运完整规范框。括号在其两特征空间上分别为 $1-2/p,1-1/p$。$H$ 的 $S$ 方向在全椭圆曲线有来自 $T_u$ 的极，$M_S H$ 则在 $-T_u-R$（$0\ne R\in E[\pi]$）亦有极，因为不同驯标和不同 $p$ 分点的和不碰撞。对泛第二变量其留数非零，故 $(1-M_S)H\ne0$。交换两坐标亦然。当单独对这个未平滑的亚纯核实施四单位操作时，两个单极都留下。Colmez–Schneps 的实际双平滑测度则由其定理 23 已无这些极。

### 44.2. 原单位的余边界给出有界四变量核

乘以 $d$ 在首迹变量的矩阵为
$$
A=\begin{pmatrix}0&1\\-1&\delta\end{pmatrix}.
$$
在 Poincaré 对偶变量用 $(\bar A^t)^{-1}$，故首对变量 $S'_1=S_2$，对偶变量 $T'_1=T_2\oplus[-\delta]T_1$、$T'_2=[-1]T_1$。$\det A=1$。在模 $7$ 的两个实际相对位置，$d$ 都是单位，并且完整试函数在 $d$ 下不变。设 $B=P(T_2)H(S_1,T_1)$。直接代入得
$$
\begin{aligned}
R=M-(1-d^*)B
={}&\sum_{U,V}w(U,V)A_U(S_1,T_1)A_V(S_2,T_2)\\
 &+P(T_1)\{H(S_2,T_2)-H(S_2,T_2\oplus[-\delta]T_1)\}.
\end{aligned}
$$
最后括号在整幂级数环中可除以 $T_1$；$\delta$ 是 $p$ 单位，$[h]$ 的二项式系数对 $h\in\mathbf Z_p$ 皆整。故整个 $R$ 是有界测度。这里仍须辨认它的全域 Mellin 像，因为个别 $B$ 只有亚纯变换。

取两个 Colmez–Schneps II 引理 5–6 允许的辅助素理想，位于不同的全裂有理素数，避开所有固定坏处；类数为一，可取主生成元。将其第二个按原典 $F^\vee$ 约定复共轭后，记真正作用在 $F$ 上的生成元为 $c_1,c_2$。原生成元由已定标的 $p$ 以外数据选取，必要时排除有限多个新 $p$。记 $G=\langle c_1,c_2,d\rangle$。$G$ 在以 $1$ 为基点的 $K$-直线轨上自由：若 $c_1^{i}c_2^{j}d^k\in K^\times$，其在各辅助素及相同 $K$ 素上另一素的估值分别相等，迫使 $i=j=0$；相对范数使 $d^k\in K$ 时 $d^k=\pm1$，从而 $k=0$。因此从该基点搬运任何极的提升没有稳定子需要除去。

对 $g,h\in G$ 记 $M_{g,h}(\phi)$ 为以一对首端点 $g,h$ 取有向行列式的两维广义 Kronecker 核。对于下述有限个边，排除整 $K$-行列式、格指数及辅助范数的有限素因子。则各基变换和相应的对偶变换在每个所用普通 $p$ 位整可逆。每条边按 CS III (31) 用一份共同的、素于 $p$ 的直积子格再作有限剩余类分解；整体的格缩放、行列式和 Igusa 定标亦为有界标量。

此有向核满足 $M_{g,h}+M_{h,k}=M_{g,k}$。一种直接核法是在泛复位移 $z$ 上对第二真实环面变量取 Fourier 级数。其 $\gamma$ 项有同一 $\phi(\gamma)$ 与 Poincaré 指数，余下为 $\det(g,h)/(\operatorname{Tr}(g(\gamma+z))\operatorname{Tr}(h(\gamma+z)))$。这三项逐 $\gamma$ 满足行列式恒等。对每个泛 $z$，这些线性型的值属于避开 $0$ 的离散格的平移，系数具多项式界，故同一系数检验给相同的周期分布。Kronecker 核的原 Fourier 级数在分布意义下取值，可先乘同一高斯阻尼后取分布极限。离开极的等式随其亚纯延拓保持，取 CM 全纯展开后仍成立。此亦是 Flórez §2.5 的第一列 $\Phi$ 一维余循环恒等。

所需 $\phi$ 为 D17 原 Schwartz 权、经 $c_1,c_2$ 伸缩的权及其有限线性组合。每个 $g$ 在两个七素上都是单位。对其支撑的 $\gamma$，$\operatorname{Tr}(g\gamma)$ 在两处分别为 $2g\gamma\bmod b$，均非零；故首变量无极。这对伸缩后的数据也成立。每个试函数在 $\mu_6$ 上的原非平凡角使完整质量为零；因此只有沿两个端点直线的对偶单极。确切地，对基 $(g,h)$，第二个对偶线性型为零对应物理直线 $\ell_g$，第一个对应 $\ell_h$。三边式表明在 $\ell_g$ 的主部只依赖该端点及 $\phi$，与另一个端点无关，反转方向则取负。

在 $\ell_1$ 用原 $(1,d)$ 基的固定横坐标 $T_2$，将单极的主部用 $P(T_2)$ 乘其留数提升，延拓时冻结横坐标。这是对试函数线性的提升 $B_1(\phi)$。它的系数为一维有界核，原因是总质量为零及 BK 推论 2.17。对 $g\in G$，用真实 $g$ 的 CM 推拉、行列式及试函数换元把 $B_1$ 运输成 $B_g$。具体地，设 $\mathscr A_c$ 表示 $(z,t)\mapsto(cz,\bar c^{-1}t)$ 的物理形式群替换，则
$$
M_{cg,ch}(\phi)=N_{F/K}(c)\mathscr A_c^*
                     M_{g,h}(\phi\circ c^{-1}),\qquad
B_{cg}(\phi)=N_{F/K}(c)\mathscr A_c^*B_g(\phi\circ c^{-1}).
$$
第一式由格和中 $\gamma\mapsto c\gamma$ 及原行列式得到，第二式为上述无歧义运输。于是 $R_{g,h}=M_{g,h}-(B_g-B_h)$ 无单极，保留三边及伸缩式。两横形式参数在所用 $p$ 位是整参数系，乘积无双极；消去两单极就在整幂级数环中完成两个参数的除法。因此每个 $R_{g,h}$ 有界。这里仅用两个交换方形的有限个端点及其辅助伸缩；没有对无限组行列式取共同分母。在原边 $R_{1,d}(\phi)$ 即前式 $R$。

将四个真实单位群上的测试函数记为 $\xi_\pi^{-1}(x)\xi_\beta(y)$，先在任意原有限变形 $\xi$ 取值。因 $N_{F/K'}d=-1$、$N_{F/\mathbf Q}d=1$、有限分支在 $-1$ 平凡，此测试在上述 $d$ 作用下不变。对 $c=c_1,c_2$，由三边式，
$$
R_{1,d}(\phi)-R_{c,cd}(\phi)=R_{1,c}(\phi)-R_{d,dc}(\phi).
$$
右端是 $1-d^*$ 作用在同一个有界测度上，故四单位积分确实为零。记所得泛函为 $I_\xi$。伸缩式给
$$
I_\xi(\phi\circ c)=N_{F/K}(c)\,[\xi_\pi(c)\xi_\beta(c)]^{-1}I_\xi(\phi).
$$
其中 $\bar c^{-1}$ 按真实另一嵌入取值。这恰是 CS II (16) 在本中心以及两处有限单位角色下的协变。对 CS II (15) 的完整四项平滑逐项用此式，便恢复 (18) 的两个完整 Euler 因子。

沿 D23 的规范，设 $c_1=\beta_1$、$c_2=\bar\beta_2$，$q_2=N_{F/\mathbf Q}((\beta_2))$，并记 $R_c\phi(x)=\phi(cx)$。Colmez–Schneps，*p-adic interpolation of special values of Hecke L-functions* (1992)，原印第 153 页式 (15) 是首 Schwartz 变量中的等式。第 152 页末定义的 $\phi^\chi(\gamma)$ 在本原有限驯特征单分量上等于 $\eta(\gamma)^{-1}$。因此式 (15) 的四项是
$$
\phi_{\mathfrak b_1,\mathfrak b_2}
=\phi-\eta(c_1)^{-1}R_{c_1}\phi
-q_2\eta(c_2)R_{c_2^{-1}}\phi
+q_2\eta(c_2)\eta(c_1)^{-1}R_{c_1/c_2}\phi .
$$
这里先取两辅助素位于不同的完全分裂有理素数，避开 $2,3,7,p$ 和原典的有限禁集。为核对第 170 页式 (32) 的相位，先保留其完整局部剩余类行。在 $\overline{\mathfrak b_2}$，余不同为单位，本地格自对偶，完整加性配对给
$$
\sum_{z\in\overline{\mathfrak b_2}^{-1}\mathcal O/\mathcal O}
           \mathrm e(\pm\langle x,z\rangle)
=q_2\,\mathbf1_{\overline{\mathfrak b_2}\mathcal O}(x)
\qquad(x\in\mathcal O).
$$
故真实对偶操作在首 Schwartz 坐标是 $\mathbf1_{\mathcal O}-q_2\mathbf1_{\overline{\mathfrak b_2}\mathcal O}$。若保留首平移倒像，$x$ 必取相应平移后的全输入；在另一辅助素的额外分母在此是单位，以上等式逐该素的局部输入仍成立。在 $\mathfrak b_1$ 原首操作是 $\mathbf1_{\mathcal O}-\mathbf1_{\mathfrak b_1^{-1}\mathcal O}$。在其余处原输入都只被单位重标；在驯支撑上的因子由上式 $\eta(c_i)$ 精确补足。特别两个七素处 $x$ 始终是单位，原 $\mathrm{Tr}(gx)\equiv 2gx\bmod b$ 对每一个所用端点及四个加数都成立。

四项保全相同的 $d$ 不变性。D23 的端点提升先线性地对完整试函数作，再沿原 $F$ 乘法运输，因此也作用于此四项。用同一有界交换方形，第一实际平滑因子为 $1-N_{F/K}(c_1)/(\eta(c_1)\xi_\pi(c_1)\xi_\beta(c_1))$；第二为 $1-q_2\eta(c_2)\xi_\pi(c_2)\xi_\beta(c_2)/N_{F/K}(c_2)$，与原印式 (18) 的首、对偶两个因子一致。

[Colmez–Schneps，II 式 (15)–(18)，III 式 (32)](https://www.numdam.org/item/CM_1992__82_2_143_0/)。

第一为 $1-N_{F/K}(c_1)[\eta(c_1)\xi_\pi(c_1)\xi_\beta(c_1)]^{-1}$，第二为 $1-N_{F/\mathbf Q}(c_2)\eta(c_2)N_{F/K}(c_2)^{-1}\xi_\pi(c_2)\xi_\beta(c_2)$（$c_2$ 已按上文共轭）。两者在原点非零，因为非平凡整素理想的相对范数生成元之复绝对值严格大于一。排除固定有限个素后在原点还是 $p$ 单位。其在特征零节点皆为单位。

对已平滑试函数，CS 引理 5–6 保证实际测度没有这些极，沿 $\ell_1,\ell_d$ 的两项提升均为零；其中 $B_d$ 也可用 $\phi_s\circ d^{-1}=\phi_s$ 即见。所以 $R_{1,d}(\phi_s)=M_{1,d}(\phi_s)$ 等于原 CS 有界测度的未除 Euler 表达。上述伸缩关系以同一准确 Euler 恢复 $I_\xi(\phi)$，由有界测度的有限字符唯一性给相同的原 Mellin 函数。D17 的 $1/6$、有向行列式及 D18 的常数在等式两边统一保留。

### 44.3. 原反圆分每个系数的完整公式

在 $R$ 的 Amice 变换中，将 $\mu_U,\mu_V$ 分别记作 $A_U,A_V$ 对应的测度，$\mu_H$ 对应 $H$。以 $(X_1,Y_1),(X_2,Y_2)$ 表示两份物理系数。四个实际单位线性型可写成
$$
x_\pm=X_1+d_\pm X_2,\qquad y_\pm=Y_2+d_\pm Y_1 .
$$
前者来自真实迹基，后者来自另一嵌入的对偶迹基；将 $y_\pm$ 如此书写时省去的两个相反常分母是 $p$ 单位，仅给反圆分比值一个 $-1$，其主单位对数为零。由真实 $d$ 的替换验证 $x_\pm\mapsto d_\pm x_\pm$、$y_\pm\mapsto-d_\pm y_\pm$。单位区域记为 $\mathscr U=\{x_+x_-y_+y_-\in\mathbf Z_p^\times\}$。选择反圆分生成元方向使
$$
L=\frac{\log_p\langle x_+y_-/(x_-y_+)\rangle}{2\log_p(1+p)} .
$$
这对应半范数去圆分后以 $(1+p,(1+p)^{-1})$ 作为生成元。反取生成元使 $L$ 换号。分母 $2$ 是两局部坐标的对角归一。

对 $m\in\mathbf Z_p$ 令 $\mathcal J_m$ 为有界测度，其 Amice 变换是
$$
\left(\frac1T+\frac12\right)((1+T)^m-1).
$$
每个系数为 $\binom{m}{n+1}+\tfrac12\binom{m}{n}$（常数系数只含第一项），受共同整界且随 $m$ 连续。正整数 $m$ 时它为 $\tfrac12\delta_0+\sum_{0<k<m}\delta_k+\tfrac12\delta_m$，推广后对所有 $m\in\mathbf Z_p$ 均由 $k\mapsto m-k$ 保持。$\mu_H$ 的芯为 $(x,y)$ 时，D23 的除差项正是 $-\mathcal J_{-\delta y}(dk)$ 支撑在 $(X_1,X_2,Y_1,Y_2)=(0,x,k,y)$。有共同界，故可以通过两次 Amice 变换或连续函数逼近严格作迭代积分。此处 $\mathscr U$ 等价于 $x$ 为单位且 $k+d_\pm y$ 皆为单位，且
$$
L_0(k,y)=\frac{\log_p\langle(k+d_+y)/(k+d_-y)\rangle}{2\log_p(1+p)} .
$$
令 $\mathcal L$ 为 D18 的 CS 母，除去固定非零归一。对每个 $j\ge0$，其反圆分对数导数为
$$
\begin{aligned}
\left.\frac{d^j}{ds^j}\mathcal L(e^s-1,0)\right|_{s=0}
={}&\sum_{U,V}w(U,V)\int_{\mathscr U}L^j\,d\mu_U\,d\mu_V\\
 &-\int_{x\in\mathbf Z_p^\times}
 \left(\int_{\ (k+d_+y)(k+d_-y)\in\mathbf Z_p^\times}
 L_0(k,y)^j\,d\mathcal J_{-\delta y}(k)\right)
 d\mu_H(x,y).
\end{aligned}
$$
要取普通 $W^j$ 系数时，唯一替换为两个积分分别用 $\binom Lj,\binom{L_0}j$。$k\mapsto-\delta y-k$ 使 $L_0$ 反号并保持单位条件，所以对数奇数阶的整个第二项严格为零。偶数阶仍由上述两项共同决定。坏 full $\Sha$ 给 $j<2s_E$ 的实际完整导数为零；特别在 $s_E\ge4$ 时它给 $j=0,\ldots,7$ 的真等式。D21 的非零一阶横坐标只描述亚纯母单极；其真实有限补偿已经在第二项中，不能直接代表某一非零的 $W$ 导数。

[Colmez–Schneps，II (5)、(8)、(15)–(18)，III 定理 23，IV 引理 29–30](https://www.numdam.org/item/CM_1992__82_2_143_0/)。[Bannai–Kobayashi，推论 2.17、2.21，命题 3.5](https://arxiv.org/pdf/math/0610163)。[Flórez，§2.5 的第一列余循环](https://arxiv.org/pdf/2412.11332)。

## 45. 同一母的第一权延拓与保实际Frobenius的一处薄格

**状态：本节显示的实际恒等、整性和比较已证明；原指定低阶矩的独立非零仍未证明。**

沿用 D17–D24。$\psi=\psi_{63}$，真实原曲线是 $E_{63}$。以下所有关于非零的固定读数指明其所在的变换或有限和。

### 45.1. 边际的对偶斜率与仿射全质量

用物理 $L=\Omega\mathcal O_K$，在 D21 的 $H$ 暂不引入普通 Igusa 参数。$T_u=\Omega u/126$，$\xi=\varepsilon_{63}^2$，$\mathcal A=\mathrm{area}(L)/\pi_{\mathbf R}$。因为标准平移 theta 在标记 $(T,0)$ 与 $(0,T)$ 交换两变量时相等，Bannai–Kobayashi 定理 1.17 给
$$
\partial_tH(0,0)=-72\sum_u\xi(u)e^*_{0,2}(0,T_u).
$$
对其 $\gamma=\Omega a\ne0$ 的格项，实际 Poincaré 因子为
$$
\langle\gamma,T_u\rangle
=\exp((\gamma\overline{T_u}-T_u\bar\gamma)/\mathcal A)
=\mathrm e\!\left(\operatorname{Tr}_{K/\mathbf Q}
\frac{-\bar a u}{126\delta}\right).
$$
采用相反的 Poincaré 指数时因 $\xi(-1)=1$ 得到同和。D21 的局部计算也适用于 $\xi$，Gauss 和为 $+126$，故全 $u$ 求和为 $126\,\xi^{-1}(-\bar a)=126\,\xi(a)$，非单位处仍延零。按 D21 的成组格和收敛论证，与 $\partial_zH(0,0)$ 比较得
$$
\partial_tH(0,0)=\frac1{126}\partial_zH(0,0)\ne0 .
$$

D23 交换方形亦适用于在整个 $\mathbf Z_p^4$ 上的常数测试，因为所有 $d,c_1,c_2$ 在这四个 $p$ 位为单位。CS III 定理 23 的全仿射质量是未作四单位扣除的临界格和；在 $p$ 的自对偶 Haar 规范下 $p\nmid\mathfrak D_F$，全格与其 Fourier 像均为全格。除去同一辅助 Euler 因子，得物理原全质量为 $L(E,1)L(E^{(-7)},1)=0$ 乘固定非零定标。$L(E,1)=0$ 由秩至少二及秩零定理的逆否命题。D23 的 $P(T)=T^{-1}+1/2$ 与标准乘法坐标中的 $1/\log(1+T)$ 有同一常项。故 $A_U(0,0)$ 就是标记的 $E_1^*(T_U)$ 乘共同单位，且该单位之平方同 $\partial_TH$ 从物理到 Igusa 的换算一致。对 D23 的整 $R$ 取仿射全质量遂有
$$
\sum_{U,V}w(U,V)E_1^*(T_U)E_1^*(T_V)
=-\delta\,\partial_tH(0,0)\ne0 .
$$
这里 $T_U,T_V$ 在左边按 D19 的 $252$ 格，右边按 D21 的 $126$ 格。等式保留两侧共同的物理单周期。它具体显示全质量为零与两项分别非零相容。

### 45.2. 第三个原 $K$-反圆分变量

把 D18 保持的权二 $f$ 改为同一真实 $K$-CM Hida 族中权 $2+2n$ 的经典点，取 $n$ 为 $6(p-1)$ 的倍数（亦可再加固定的有限 tame 阶倍数）。去掉半范数后设临界整数 $j=n+1$。$p$ 稳定前的本原形式为 $\theta_K(\psi^{1+2n}\lambda)$；这是同一 weight-two branch，因为原 tame 角色的幂保持，且 $K$ 类数为一，固定同导子及无穷型的商在本原主理想上已确定。两真实 $p$ 根满足 $\alpha_f^2=\beta^{2+4n}$。如 D18 整体以 $a$ 共轭，$F$ 上的代数无穷因子变为
$$
\lambda_{\infty,n}=N_{F/K}^{-n-1}\overline{N_{F/K}}^{\,n}.
$$
驯权仍为 D17–D19 的同一 $\eta$。CS 的 $j=n+1,k=n$ 在四物理坐标上的多项式因子为 $(x_+x_-y_+y_-)^n$（还可带固定归一下的、仅依 $n$ 的共同定标，归入首权周期）。两 $K'$ 单边 finite 角及深圆分 $\chi$ 如 D18 ，导子同为 $p^r$ 时，四个实际 Gauss 相位仍按 $a$ 抵消。CS 的剩余乘子为
$$
\frac{\lambda_{\infty,n}(\pi^r)^{-1}}{p^{2r}}
=\left(\pi^{2n}\beta^{-2(n+1)}\right)^r .
$$
Loeffler 命题 2.12 侧为 $p^{2nr}/\alpha_f^{2r}$，精确为同一式。对 $\theta=1$ 如 D18 用命题 2.10。所有 $2,3,7$ 惯性不变量保持为零。故每个上述经典 $n$ 下两个全 $(W,X)$ 切片相差仅依 $n$ 的非零标量，其中包括主导形式的完整 Petersson 与 Ohta 周期。

固定一个 $W=0$、$X=\chi_0$ 的深圆分点，使在 $n=0$ 两函数的值皆非零，如 D18。固定 $X=\chi_0$ 先取真实两有界族对第一权的解析函数，在 $n=0$ 附近可用两者的比值定义解析单位 $C(H)$。此时只取第一权的原点芽；用全有界族在有限阶 $X=\chi_0$ 上评价，未将 $X=\chi_0$ 代入只在 $X=0$ 定义的形式芽。取上述趋于零的整数权（必要时再缩小 $H$ 圆盘），切片的标量都等于该处的 $C(H)$。解析唯一性给真正三变量原函数与此 $F$ 上的统一测度，模同一仅依 $H$ 的解析单位相等。CS 实际把这种无穷型采样为同一测度的多项式矩；D23 的有界修边经单位协变可逐 $n$ 重复，也可先对本源在有限字符上用已证的交换方形再以有界插值恢复。

在四个真主单位对数中，这三个方向在非零常数的重定标下分别为
$$
(1,1,1,1),\qquad(1,1,-1,-1),\qquad(1,-1,-1,1).
$$
它们恰张成 $r_1-r_2+r_3-r_4=0$，即对数上完整 $d$-不变空间。D14–D16 的坏条件给的 $(H,X,Y^2)^{s_E}$ 对应真实三维母，$Y=W/(2+W)$。

### 45.3. 未分歧的一处可以保留其实际估值

取 $K'$ 单边 finite 变形 $\vartheta$，使其在 $x_-,y_-$ 两对应素处都未分歧，在 $x_+,y_+$ 保留原测试；这在 $H=0$ 是真实 $(W,X)$ 的一条线，使用未去半范数的坐标时即取该单边 $K'$ 角色及平凡圆分伴角。记 $v$ 为 $x_-$ 对应的、用于局部 Fourier 的 $\pi$ 半边的素，令 $h(\vartheta)=p^{-1}\Psi_\vartheta(v)^{-1}$。此处 $\Psi_\vartheta(v)$ 是全 Hecke 角色在未分歧素理想上的值，并保留另一侧分歧有限角在这个 Frobenius 上的值。其中心 $h(1)$ 的复绝对值为 $p^{-1/2}$；因此 $h$ 与 $1-h$ 在特征零局部芽都是单位。

把活动的 $x_+,y_+$ 与未动的 $y_-$ 保持单位，而在 $x_-$ 处分别取 $\mathbf Z_p^\times$、$\mathbf Z_p$、$p^m\mathbf Z_p$。CS IV 引理 29–30 给从全格到单位格的因子 $1-h$：在 Fourier 半边，$\mathbf 1_{p^m\mathbf Z_p}$ 的变换为 $p^{-m}\mathbf 1_{p^{-m}\mathbf Z_p}$，自对偶 Haar 与 $p\nmid\mathfrak D_F$ 已固定。将这个唯一的局部格放大 $p^m$，对应的 Hecke 级数再乘 $\Psi_\vartheta(v)^{-m}$。所以在其余三处如上的共同归一中，$x_-\in p^m\mathbf Z_p$ 的完整 Mellin 恒等于
$$
\frac{h(\vartheta)^m}{1-h(\vartheta)}\,
\mathcal L(\vartheta),\qquad m\ge1 .
$$
也可先对每个有限 $\vartheta$ 作上述实际 Fourier / Euler 换元，然后在单边有界函数上恢复；所有 $d,c_1,c_2$ 在四个 $p$ 位为单位，使 D23 的有界方形对这些格照常适用。$h(\vartheta)^m$ 具有明确的实际 Frobenius 平移。

D24 的第二项支撑 $X_1=0$，在其上 $x_\pm=d_\pm x$ 具有完全相同的估值。故当 $m\ge1$、$x_+$ 为单位而 $x_-\in p^m\mathbf Z_p$ 时，整个除差补项严格消失；上述左边即 D24 第一项各真实椭圆测度乘积在该域上的完整和。坏条件使这条单边线上 $j<s_E$ 的对数矩全部为零，同时适用于每个 $m\ge1$。这是薄格上的群迹条件，保留所有 $36$ 父权与其余三处的单位条件。

[Colmez–Schneps II (16)–(18)，III 定理 23，IV 引理 29–30](https://www.numdam.org/item/CM_1992__82_2_143_0/)。[Loeffler 命题 2.10、2.12](https://arxiv.org/pdf/1704.04049)。[Bannai–Kobayashi 定理 1.17](https://arxiv.org/pdf/math/0610163)。

## 46. 两条原曲线的精确复解析秩二与同一F二阶导数

设 $E_{63}$、$E_{12348}$ 如 R1077 §30.5，两条曲线各有两个有理独立点。$E_{63}$ 的 Hecke 导子为 $252\mathcal O_K$，故有理导子为 $190512$。$E_{12348}$ 是 $E_{-36}$ 的 $-7$ 二次扭，$E_{-36}$ 的有理导子是 $3888$。在 $2,3$ 二次角色未分歧，导子指数不变；在 $7$ 原 Tate 模未分歧，扭后惯性为非平凡驯标量，故导子指数为 $2$。于是 $N=3888\cdot49=190512$ 亦为 $E_{12348}$ 的导子。两条曲线的原 CM 理想和都剔除 $2,3,7$。

写 $t=2\pi/\sqrt N$，$L(E,s)=\sum a_n n^{-s}$，$r(n)$ 为 $\mathcal O_K$ 中范数 $n$ 的整理想个数。两曲均有 $a_1=1$，对 $(n,42)=1$ 有 $|a_n|\le r(n)\sqrt n$，含其余素因子 $2,3,7$ 时 $a_n=0$。记 $E_1(x)=\int_x^\infty e^{-v}\,dv/v$。R1077 §32 对此精确的理想集合给出了有理上下界
$$
\sum_{n>1,(n,42)=1}\frac{r(n)}{\sqrt n} E_1(n/70)<3.33,
\qquad E_1(1/70)>3.65 .
$$
因 $e^xE_1(x)=\int_0^\infty e^{-v}(v+x)^{-1}dv$ 严格递减，对 $n>1$ 有 $E_1(nu)/E_1(u)$ 随 $u$ 严格递减。$t>1/70$，所以上述不等式在所有 $u\ge t$ 给相对上界 $3.33/3.65$。定义
$$
E_2(x)=\int_x^\infty E_1(u)\frac{du}{u}
=\int_1^\infty e^{-xv}\log(v)\frac{dv}{v}.
$$
对非负函数逐项积分、在 $n$ 项换元，得到同一个首项界
$$
\sum_{n>1,(n,42)=1}\frac{r(n)}{\sqrt n} E_2(nt)
\le\frac{3.33}{3.65} E_2(t)<E_2(t).
$$

用权二新形式的 Fricke 方程在 $y=1$ 拆开完成 Mellin 变换 $t^{-s}\Gamma(s)L(E,s)$，其右侧为 $\int_1^\infty(y^{s-1}+w y^{1-s})\sum_n a_n e^{-tny}\,dy$，$w$ 为原函数方程号。指数衰减允许逐次微分并换和。由解析秩零及一时的 Gross–Zagier–Kolyvagin 定理和 §30 的两点，$L(E,1)=L'(E,1)=0$。若 $w=-1$，一阶式将给 $L'(E,1)=2\sum_n a_n E_1(nt)/n>0$，故 $w=+1$。此时二次微分并对每项分部积分一次，得
$$
L''(E,1)=4\sum_{n\ge1}\frac{a_n}{n}E_2(nt)
\ge4\left(1-\frac{3.33}{3.65}\right)E_2(t)>0 .
$$
因此这两条固定原曲线各有解析秩恰二。对 §30 的两条二次伴曲 $E_{-21609}$、$E_{-36}$，已有精确的 $L(1)/\Omega^+=4,2$。特别对于 D17 的真实 $F$ 上 Hecke 角色 $\Psi=(\bar\psi_{63}\circ N_{F/K})/N_{F/\mathbf Q}$，通过原 $a$ 共轭及二次 Artin 分解，有
$$
 L_F(\Psi,s)=L(E_{63},1+s)L(E_{-21609},1+s),\qquad
 L_F''(\Psi,0)=L''(E_{63},1)L(E_{-21609},1)>0 .
$$
将原 Tate 线换作 $E_{12348}$ 的线，第二因子相应换作 $E_{-36}$，也得严格正的同一二阶复读数。D17 保留的有限标及无穷规范中，伽马与周期的非零归一对二阶首项仅乘其中心值。这个等式是复范数变量的二次系数；D22–D27 的反圆分及圆分 $p$ 进导数仍按其各自的单位测度定义。

## 47. 原普通模符号的严格正复极限与整反差分

设 $E=E_{63}$ 或 $E_{12348}$，$N=190512$，$t=2\pi/\sqrt N$。沿用二阶复导数稿的 $E_2(x)$。$p>253$ 为原全裂射线上的好普通素数，$\alpha$ 为原普通单位根。写 $e(x)=\exp(2\pi i x)$，$f(z)=\sum a_n e(nz)$ 为对应的规范权二新形式。用真实正周期归一
$$
 M(r)=\frac{1}{\Omega^+}\operatorname{Re}\left(2\pi\int_0^\infty f(r+iu)\,du\right),\qquad r\in\mathbf Q.
$$
积分在有理尖点沿垂直线取值。可选固定整数 $D$ 使全部 $DM(r)$ 是整数。确切地，有限级的相对整同调格由有限 Manin 符号生成，尖点差的像在最优椭圆商中为挠点，故正周期的实部以固定有限分母为界；改用同源曲线的实际 Néron 周期仍只改固定有理因子。每个 $a/q$ 的连分数把相对类写成 $O(1+\log q)$ 个有向 Manin 边，故 $|M(a/q)|\ll_E1+\log q$。

### 一个有限层的实际稳定化

设 $m\ge2$、$q=p^m$、$U_q=(\mathbf Z/q)^\times$，$\Delta$ 为整体 Teichmüller 子群的模 $q$ 像。普通模符号测度取
$$
 \alpha^m\mu_p(a+q\mathbf Z_p)= M(a/q)-\alpha^{-1}M(a/(q/p)).
$$
其分布关系由 $T_p f=a_p f$ 和 $\alpha^2-a_p\alpha+p=0$ 给出。记 $\mu_m^\Delta(a)=(p-1)^{-1}\sum_{d\in\Delta}\mu_p(da+q\mathbf Z_p)$。它的真特征角是平凡 Teich 角，且只在 $\mathbf Z_p^\times$ 积分。对 $E_{63}$，该普通一变量函数是 D6 的原有理椭圆因子，至多乘固定周期非零标量及可能的生成元反向；D14 的 $H=W=0$ 切片与秩零伴因子的原点单位给其增广阶至少 $s_E$。对于 $E_{12348}$ 可直接采用 D14 所用的 Rubin 普通圆分主猜想与控制定理：在 $k[[T]]$ 芽中，通常 Selmer 对偶为有限生成挠模，其模 $T$ 的维数是 $s_E$（$p$ 位通常控制的有限核余核在特征零消失）；Smith 范式遂给特征幂的 $T$ 阶至少 $s_E$。两曲的分裂普通位及其导子均如前。以下复嵌入只用于上述有限层的代数数。

### 每个原单位频率的精确复极限

对固定 $k\ge1$、$p\nmid k$，有
$$
 \lim_{m\to\infty}
 \frac{\alpha^m}{\varphi(q)}
       \sum_{a\in U_q}e(-ka/q)\mu_m^\Delta(a)
       =\frac{a_k}{(p-1)k\Omega^+}.                              \tag{1}
$$
第二个稳定化项在此每一层准确为零，因为 $a$ 的模 $q/p$ 每个单位类含有全部 $p$ 个提升，对合适单位 $k$ 其加性特征和为零。首项的 Teich 平均在换元后使频率取 $kd$，$d\in\Delta$。

为控制有限频率的高端，取 $Y=q^{3/2}$。对 $b\in U_q$ 取 $v$ 使 $Nbv\equiv1\pmod q$。矩阵
$$
 \begin{pmatrix}Nb&(Nbv-1)/q\\Nq&Nv\end{pmatrix}
 =\begin{pmatrix}-(Nbv-1)/q&b\\-Nv&q\end{pmatrix}
      \begin{pmatrix}0&-1\\N&0\end{pmatrix}
$$
左因子的行列式是 $1$，且在 $\Gamma_0(N)$。于高度 $1/(2\pi Y)$ 拆开定义积分，Fricke 代换 $u\mapsto1/(Nq^2u)$ 将 $b/q$ 换为 $-v/q$。在取实部及除 $\Omega^+$ 前，两个绝对收敛级数因此为
$$
 \sum_{n\ge1}\frac{a_n}{n}e(nb/q)e^{-n/Y}
 + w\sum_{n\ge1}\frac{a_n}{n}e(-nv/q)e^{-4\pi^2 nY/(Nq^2)},
$$
其中 $w=+1$ 是已证的原函数方程号。此式保全部 $n$，包括 $p\mid n$。实部的两半取相反相位。

固定 $d$ 后，第一和的单位平均是归一 Ramanujan 和。每一项的值为 $1$（$q\mid \pm n-kd$）、$-1/(p-1)$（$q/p\mid\pm n-kd$ 但 $q\nmid\pm n-kd$），其余为 $0$。对每个模 $q/p$ 的剩余条件，去掉最小正代表 $n_0$，余项由 $|a_n|/n\ll_\epsilon n^{-1/2+\epsilon}$ 给
$$
 \ll_{p,\epsilon}\frac{Y^{1/2+\epsilon}}{q}
 \ll_{p,\epsilon}q^{-1/4+2\epsilon}.
$$
此界一致于 $k,d$；最小项本身也有共同界。若 $d$ 是固定 $\mathbf Z_p$ Teich 单位且 $d\notin\{1,-1\}$，则两相位的最小正代表均趋于无穷。否则有固定正 $n$ 沿无穷子列满足 $n=\pm kd$ 于 $\mathbf Z_p$，会使根单位 $d$ 为有理数。$d=1,-1$ 各自只在一个相位给 $n=k$、Ramanujan 值 $1$，各有实部的一半系数。

对偶和的单位平均给归一 Kloosterman 和，频率 $kd$ 为单位，另一频率为 $\pm nN^{-1}$。这里不需要对 $p$ 统一的深层常数。写 $m=2h$ 或 $2h+1$，先按模 $p^{\lceil m/2\rceil}$ 分组，在线性化逆元的剩余和中必须有 $kd\,b^2\equiv\pm nN^{-1}\bmod p^h$。因 $p$ 为奇、$kd$ 为单位，模 $p^h$ 至多两根，若 $p\mid n$ 则无根。故未归一的和绝对值至多 $2p^{\lceil m/2\rceil}$。余下 $n$ 和的有效尺度为 $O_N(q^{1/2})$，总对偶误差 $\ll_{p,E,\epsilon}q^{-1/4+\epsilon}$，一致于 $k,d$。这证明 (1)，并给其左侧在所有 $k\ge1$, $p\nmid k$ 和所有 $m$ 的共同上界。

定义圆上的实际复核
$$
 K_{p,t}(x)=\sum_{\substack{k\ge1\\p\nmid k}}e(-kx)
          \sum_{j\ge0}\frac{a_{p^j}}{p^j}E_2(tkp^j).
$$
由指数衰减此级数绝对一致收敛。用 (1) 及其共同界换限；对 $(k,p)=1$ 使用原 Hecke 关系 $a_{kp^j}=a_k a_{p^j}$。上一稿的严格正值给
$$
 \lim_{m\to\infty}\frac{\alpha^m}{\varphi(q)}
          \sum_{a\in U_q}K_{p,t}(a/q)\mu_m^\Delta(a)
  =\frac{L''(E,1)}{4(p-1)\Omega^+}>0 .                        \tag{2}
$$
包含全部 $p$ 次幂的内和恢复真实 $L''$，没有把剔除 $p$ 的复级数作为整函数。

### 原增广整除的有限层整逆像及完整转置

令 $c=1+p$、$Q=p^{m-1}$，由 $c$ 生成 $U_q/\Delta=C_Q$。采用 $([c]h)(a)=h(c^{-1}a)$。置
$$
 \Pi_m=1-\frac1p\sum_{j=0}^{p-1}[c]^{jQ/p},\qquad
 M_m^\Delta(a)=\frac1{p-1}\sum_{d\in\Delta}M(da/q),\qquad
 h_m=pD(p-1)\Pi_m M_m^\Delta .
$$
这里 $h_m$ 是 $C_Q$ 上的整函数，亦按整群环系数理解。$c^{Q/p}$ 生成模 $q$ 的最后阶 $p$ 核。上一稳定化式的旧层部分在该块中严格为零，故 $h_m=pD(p-1)\alpha^m\Pi_m\mu_m^\Delta$。在特征零 primitive 块中 $[c]-1$ 可逆，定义其唯一的 $s$ 重逆像 $b_{m,s}=([c]-1)^{-s}h_m$。具体因 $\Phi_Q([c])=0$、$\Phi_Q(1)=p$，一次逆算子在此块由
$$
        -\frac{\Phi_Q([c])-p}{p([c]-1)}
$$
表示。故在群环的系数中 $b_{m,s}\in p^{-s}\mathbf Z[C_Q]$。

若该原测度在节点有 $T^s$ 整除，$T=[c]-1$，则 $b_{m,s}$ 实属 $\mathbf Z[C_Q]$。证明如下。对大 $p$，$D\mu^\Delta_p$ 在所选普通嵌入是整有界测度，Amice 级数中前 $s$ 项确切为零使其除 $T^s$ 后仍整。将这一整系数测度特化到 $C_Q$，乘以 $p(p-1)\alpha^m\Pi_m$，得到的系数仍 $p$ 整。该 primitive 块的前像唯一，故它等于先前已在 $\mathbf Q[C_Q]$ 构造的 $b_{m,s}$。已有的非 $p$ 分母排除与此合并给出其整数性。与复嵌入比较的对象由有限层有理系数唯一确定。

一次逆算子的系数绝对值和为 $\Phi'_Q(1)/p=Q(p-1)/(2p)$，因为 $[Z^i](\Phi_Q(Z)-p)/(Z-1)$ 全非负。上面的连分数界因此给真实估计
$$
 \|b_{m,s}\|_\infty\ll_E p(p-1)
       \left(\frac{Q(p-1)}{2p}\right)^s(1+\log q).             \tag{3}
$$
对每个单位频率 $k$，$\Pi_m^* e(-ka/q)=e(-ka/q)$，因为 $c^{jQ/p}$ 枚举模 $q$ 全部 $1+p^{m-1}\mathbf F_p$；故 $\Pi_m^*K_{p,t}=K_{p,t}$。式 (2) 的每个有限层读数准确等于
$$
 \frac1{pD(p-1)\varphi(q)}\sum_{a\in U_q}
 b_{m,s}(a)\,([c]^*-1)^s K_{p,t}(a/q),\qquad
   [c]^*K(x)=K(cx).                                               \tag{4}
$$
当坏通常全 $\Sha$ 给 $s=4$ 时，(3)、(4) 给全部整数系数和其真实复界。该核在实圆上被固定扩张映射 $x\mapsto cx$ 搬运，(3) 本身不使 (4) 趋零。式 (2) 给出的复范数二阶非零与留在局部均匀范数中的 $p$ 进二阶系数之间，还缺对这个实际转置和的进一步控制。
