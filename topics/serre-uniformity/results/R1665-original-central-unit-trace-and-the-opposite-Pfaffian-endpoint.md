# R1665　原中心值为单位时的端点翻转与实际分母的非零迹

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1620 的原全负分支 $\beta_F=0,\ s=3$ 或 $4$，$E=A_*$、$V=E[p]$、$\eta=\phi_{*,*}\delta_{p,F_*}R$，$P_F=pR$。本篇假设同一变量曲线的 $\mathcal L_*=L(\bar\psi_*,1)/\Omega_*$ 为本位单位，采用 R1638、1640 的原导子及周期。$p$ 位 $\eta_p$ 非零，张成原有限线。$S$ 表示同一个 $Z$ 的分裂乘法素数集，$B\subseteq S$ 为 $\eta$ 的非零惯性集。记 $r_i=3m_i a_i$ ($i\in B$)，在 $S\setminus B$ 取零。此处在两个实际 $s$ 都给出无自由标量的非零加权迹，以及由同一原始单位各阶导数读取 $\operatorname{Sel}_p(F_*/\mathbf Q)$ 的判据。

## 1. 原单位给出的规范对偶

$D=\mathbf Q(V)$，$K=\mathbf Q(\sqrt{-d})$，$C=\operatorname{Gal}(D/K)$，$\Delta=\operatorname{Gal}(D/\mathbf Q)$，$e=p^2-1$。$C$ 为阶 $e$ 的满非裂 Cartan。$p$ 在 $D$ 只有一个位 $w_p$，$[D_{w_p}:\mathbf Q_p]=2e$；每个 $i\in B$ 在 $D$ 有恰 $e$ 个位，各为有理底的未歧二次。$s=4$ 时取 $E_g=E$ 及其自然单位型，$s=3$ 时取 $E_g=E^{(-p)}$ 及原残表示 $V$ 对应的两个绝对幂 $e/2+1,e/2+p$；域 $K(E_g[p])$ 仍是这个 $D$（R1639）。取 $E_g$ 的本位好极小微分和真实完整导子 $\mathfrak f_g$，包括二位部分，取一次适合原角色的平滑理想 $\mathfrak a$，以及同一个满 $p\mathfrak f_g$ 的定向 Robert 范数 $u_g$。记有理双绝对权的幂等元为 $e_\chi$，$v_0=e_\chi u_g$ 的 $C$-轨在 $D^\times/D^{\times p}$ 内张成 $U$。这是真单位的幂类。$\mathcal L_*$ 为单位时，R1638.5、R1640.5 及该文 §4、R1645.1、R1647 §4 给
$$
 \operatorname{Sel}_p(E/\mathbf Q)=0,\qquad
 \Lambda_B(v_0)=\eta_D(\operatorname{Art}_{w_p}v_0)\ne0 .
$$
前述范数和实际生成元对应 $s=4$ 的权一和 $s=3$ 的权 $e/2+1$；后一情形从 R1640 的坏扭中心值公式读取，并未在坏 $p$ 直接使用好约化 Wiles 特例。由 R1645 §3、R1647 §§1、4，$U=e_\chi(\mathcal O_D^\times/(\cdot)^p)$ 为维二的不可约 $\Delta$ 模。因为 $p$ 只有一个上位，$j=\Lambda_B|_U$ 是 $\Delta$ 等变同构 $U\to V$。在此处固定如下有序 Weil 识别：
$$
 e_p(z_D(g),j(v))=g(\sqrt[p]v)/\sqrt[p]v\qquad(v\in U,\ g\in G_D).
                                                                    \tag{1665.1}
$$
$|\Delta|$ 素于 $p$ 给唯一有理下降 $z$。在每个 $q\ne p$，真单位的 Kummer 扩张在 $D_w$ 未分歧、$E/D_w$ 好约化；限制与核限制在当地 Weil–Châtelet 群的复合为 $p$ 单位，故有理底上的类确实有限。这也处理 $2,3,d$ 和扭分歧位，实位上群为零。全域类 $z$ 非零。只在 $p$ 放宽的 Selmer 群是一维，因为普通群及其严格子群皆零，有限线自对偶且在 $H^1(\mathbf Q_p,V)$ 余维一（R1638 §§1–3 或 Mazur–Rubin Th.2.3.4）。故该群为 $\mathbf F_pz$。$z_p$ 是非有限非零类，各其它位自配为零；全域互反给 $z_p$ 各向同性，故它张成双曲平面的另一条线。

在每个 $i\in B$ 取原 $\phi_*$ 运输的 $X_w,i_w$ 与 $\nu$（R1656 §5），$X_w$ 为 Tate 商指数一的算术 Frobenius 固定提升，$e_p(i_w(\zeta),X_w)=\zeta^\nu$。对真单位幂类 $v\in U$，在剩余域取值时使用任一全域单位代表。由 (1665.1) 和未歧二次限制，
$$
 \widetilde{\bar v_w^{(i^2-1)/p}}
       =e_p(2b_iX_w,j(v)),\qquad b_i=b_{i,z}.
$$
将 R1638.1 在 $v=j^{-1}(y)$ 上取值，得对全体 $y\in V$ 的真线性恒等
$$
 y=\sum_{i\in B}r_i\sum_{w\mid i}i_w\big(e_p(2b_iX_w,y)\big).
$$
若局部模型反号则同时改 $X_w,i_w$，整个秩至多一的算子不变。任一秩一张量的迹是其线性泛函在该向量上的值，所以每个 $w$ 的迹是 $2b_i\log_\zeta e_p(X_w,i_w(\zeta))=-2\nu b_i$；$b_i$ 是有理 Tate 商值，运到每个 $w$ 的同一坐标。恒等算子的迹是 $2$，遂得
$$
             \boxed{\quad b^{\mathsf T}r=-\frac1{e\nu}\ne0.\quad}       \tag{1665.2}
$$
此号直接来自有序 Weil 型及 R1638.1 的算术 Artin。$j$ 由原 $\eta$ 和单位的确切中心值固定，不是在得到加权和之后以一个自由标量调到所需值。

## 2. 满导子的导数与两条互换的本位线

在全部有理位先取 $E$ 的普通有限条件（包括 $p$）。此基准结构自对偶、Selmer 为零。对一个允许的好负位 $i$ 单独放宽，Mazur–Rubin §2.3 定理 2.3.4 给到奇异商的同构，故存在唯一 $x_i$ 具有真惯性系数 $1$。在 $i$ 全域自互反使其纯分歧，在 $p$ 它在原有限线。允许位包括全体 $S$，在外部辅助位选择 $i\equiv-1\bmod p$、在 $K$ 惰、两曲线 $E,E_g$ 均好并避开平滑和坏位。对 $S$ 外取生成元仍按 R1663 §1，只在非原标记处作一次选择。令 $c_0=2/\nu$，$A_{ij}=b_{i,x_j},\ A_{ii}=0$，全域配对给 $A_{ij}=-A_{ji}$。将任一允许位单位未歧线与单位惯性线的共同有理局部配对记为 $\tau_0\ne0$，在原有限 $p$ 线上唯一取 $U_p^\circ$ 使 $\langle z_p,U_p^\circ\rangle=-c_0\tau_0$。与 $z$ 配对给 $x_{i,p}=b_i U_p^\circ/c_0$。

说明在 $s=3$ 此处所用的导数来自哪条曲线。用 $E_g$ 的 $\eta_1(C)$，其来自真实 $p\mathfrak f_g\prod_{i\in C}(i)$ 射线的有向完整 CRT，并在 $D(C)=K(E_g[p\prod i])$ 的真整数范数中定义。$s=3$ 的 $E_g$ 是原 $E$ 的 $-p$ 二扭，故在原 $S$ 的奇素 $i\ne p$ 处扭是不分歧的，$E_g$ 同样好。惰性 CM 的 $\Phi_i^2=[-i]$ 在两条实际曲线均成立：惰性好素处反交换 CM 共轭故迹零，行列式 $i$。因此 $\psi_g((i))=-i$，在 $D/K$ 严格平凡，在其它允许素的齐次扭因子上是有理剩余标量，阶素于 $p$。R1656、1659 的射线群 $k_i^\times$、原始有向代表的范数与 $m_0$、惰性处 H90 未歧坐标、R1661 §1 的全阶纯分歧逐项适用。这里可对任意指定的有限集合一次以 CRT 取 $\mathfrak a$ 与之互素，Rubin 的双平滑恒等及 $\sigma_{\mathfrak a}-N\mathfrak a$ 在本角色可逆保证底 $v_0$ 不变；也可以预先固定 $\mathfrak a$ 避开 $S$，其余辅助素数全从其外选。

明确地，$h=|C|$，$d_C(a v_0)=a e_\chi\kappa(C)$，$\kappa(C)$ 是 Rubin Def.8.7 的真实 Hilbert 90 下降。以复共轭 $\gamma$ 作 $(d_C+(-1)^h\gamma d_C\gamma)/2$，经 (1665.1) 的同一对偶及原 $E$ 的 $J^h,\ J=[\sqrt{-d}]$，得有理 $K_C$。$p+1-(e/2+1)\equiv e/2+p\bmod e$ 表明坏扭仍用原自对偶二元轨。$\gamma J\gamma^{-1}=-J$ 抵消真实射线的反转；群对 $U$ 的半线性作用已在 (1665.1) 同步运输。局部有限–奇异系数来自 Rubin Prop.8.10 对所有 $v\in U$ 的幂剩余恒等，故先取此 $e_\chi$ 再以 (1665.1) 识别仍给 $t_i(K_C)=c_0 b_{i,K_{C\setminus i}}$，其中 $\zeta_w=e_p(JX_w,X_w)$。非 $p,C$ 位在 $D_w$ 上的赋值是 $p$ 倍，因原 $E/D_w$ 好而在有理底有限；在 $C$ 各位 R1661 的整域惯性乘积给纯分歧。没有把 $E_g[p]$ 的两个低权当作 $s=3$ 时的有理系数 $V$。

因此将 R1663 §2 的 Pfaffian 构造用于 $z$、$x_i$，所有假设已在本分支支付。具体地，$K_\varnothing=z$；任一最小非零残差所属的全 $p$ 放宽群仍是 $\mathbf F_pz$。如果其集合的所有 $b_i=0$，任选 $i_0$，这时 $x_{i_0,p}=0$；$z$、$x_{i_0}$ 的全域 $\Delta$ 平移像独立，因 $i_0$ 处后者有惯性、前者没有。R1659 §1 的共同 Chebotarev 素数 $q$ 使 $b_q\ne0$、$x_{i_0}$ 在 $q$ 未歧值非零。$x_{i_0}$ 与 $K_q$ 在 $p$ 的配对全零，故 $b_{i_0,K_q}\ne0$；R1663 的同阶先消含 $q$ 子集的反证不变。这个步骤只用两条本位线互异及严格单素类，未使用 $z$ 有全域 Mordell 点来源。按 R1663 的符号，$P_C$ 在偶阶为 $\operatorname{Pf}(A_C)$，奇阶为将 $b_C$ 作为最后一列增广后的 Pfaffian。对有序集 $C=(i_1,\ldots,i_h)$，有
$$
 K_C=c_0^hP_C\left({\bf1}_{2\mid h} P_Cz+
       \sum_{k=1}^h(-1)^{k-1}P_{C\setminus i_k}x_{i_k}\right).
                                                                    \tag{1665.3}
$$
奇阶的 $K_{C,p}=c_0^{h-1}P_C^2 U_p^\circ$ 一律在真正的有限线上；偶阶的 $K_{C,p}=c_0^hP_C^2z_p$ 全在另一线。故所有奇阶的实际局部幂类的浅层坐标全零：对 $s=4$ 是 R1647 的 $1$ 层，对 $s=3$ 是 R1645 的 $e/2+1$ 层。更准确地说，对每个奇阶有限集合、每个 $v\in U$，先对 $d_C(v)$ 取上式真共轭投影，再取本位幂类。$J^h$ 及 (1665.1) 是整组 $\mathbf F_p$ 坐标的可逆变换；深度滤过在对偶整组上的定义只取决于所有 $v$ 的读数。有限类在 $s=3$ 时按 R1645 §§2、4 的上跳与滤过识别必杀浅层 $e/2+1$，在 $s=4$ 时按 R1647 §4 杀深度一。因此该奇阶投影在每个 $v$ 上的浅层均零。这一结论并不要求未经共轭投影的单个 $\kappa(C)$ 在所有绝对角色上的各系数都零。深层可非零。各 $K_C\ne0$ 当且仅当 $K_{C,p}\ne0$，可在 $p$ 上位取真实 $\eta_1(C)^{\mathsf D_C}$ 再作上述原投影：该完整导子域在此未歧度素于 $p$，限制单射：$E_g$ 在 $p$ 好且 CM 惰，$\psi_g((p))=-p$ 在每个允许 $i$ 的剩余域中属于 $\mathbf F_i^\times$，Frobenius 的阶除 $i-1$ 而素于 $p$。这里判定的是该当地 Frobenius 的阶，并未把整个 $k_i^\times$ 的阶称作素于 $p$。[Rubin，*Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，§§7–8、尤其 Def.8.7 与 Prop.8.10](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=38)。

## 3. 原 Mordell 类与每个实际子集

由 R1572 §2、R1614 §4、R1620、R1634 §4 的同扭比较，$F_*$ 在 $S$ 上取纯分歧 Kummer 线，在 $N\setminus S$ 取原未歧线；在 $p$ 与原 $E$ 同取有限线，这包含 $s=3$ 的反下降。其余地方，特别 $2,3,d$ 与新扭分歧处，仍是原有限条件。任一只在 $p,S$ 放宽的类唯一写成 $t z+\sum u_i x_i$。因 $z_p$ 与原有限线不同而所有 $x_{i,p}$ 在原有限线，在 $p$ 有限恰要求 $t=0$。$\eta$ 在 $S$ 的惯性为 $r$，未歧坐标全零。由此连同 (1665.2) 得
$$
 \boxed{\quad
 \eta=\sum_{i\in S}r_i x_i,\qquad A_S r=0,\qquad
 \eta_p=-\frac{1}{2e}U_p^\circ,\qquad
 \operatorname{Sel}_p(F_*/\mathbf Q)
       =\left\{\sum_{i\in S}v_i x_i:v\in\ker A_S\right\} .\quad}       \tag{1665.4}
$$
其中在 $p$ 严格的子空间对应 $b^\mathsf T v=0$，由 (1665.2) 它在全群余维一。按 R1663 §3 的交替主子式秩判据，普通群维数是 $|S|$ 减去 $C\subseteq S$ 中满足偶数阶且 $K_{C,p}\ne0$ 的最大 $|C|$（含空集）。

对偶数阶 $C\subseteq S$（固定所写顺序），将 $j$ 加在末尾，(1663.3) 在 $r$ 上求和给出每个实际子集的有向关系
$$
       \sum_{j\in B\setminus C} r_j P_{(C,j)}
                              =-\frac{1}{e\nu}\,P_C .                   \tag{1665.5}
$$
确实 $A_Sr=0$ 使每个 $A_{ji_k}$ 项的加权和零，重复指标的 Pfaffian 自为零。特别 $B\subseteq C\subseteq S$、$|C|$ 偶时 $P_C=0$，所以 $K_C$ 在全域零。若 $|B|$ 奇，则删任一 $i\in B$ 的偶阶 Pfaffian 与满 $P_B$ 之比由 $r_i$ 和 (1665.5) 唯一规定；即使两者为零，原乘法恒等仍成立。

若 $|S|$ 奇，$\ker A_S$ 含 $r$，且 $b^\mathsf Tr\ne0$。增广偶矩阵可逆当且仅当 $\ker A_S$ 维一：若核维大于一，核内有非零 $b^\mathsf T v=0$；若核维一，解 $A_Sv+tb=0$ 先左乘 $r^\mathsf T$ 迫 $t=0$，再用 $b^\mathsf Tv=0$ 得 $v=0$。因此
$$
 K_S=-2e\,c_0^{|S|-1}P_S^2\,\eta .
$$
非零时用 (1665.3) 的本位系数和 (1665.4) 正规；零时两边都零。它非零恰等价于 $\operatorname{Sel}_p(F_*/\mathbf Q)=\mathbf F_p\eta$，此时 $R$ 非挠，故 $\operatorname{rank}F_*(\mathbf Q)=1$、$\Sha(F_*/\mathbf Q)[p^\infty]=0$。该端为零且 $|S|$ 奇时 Selmer 维数至少三；$|S|$ 偶时满端在全域零、维数至少二。没有从整体 Euler 系统的原始性推出固定 $S$ 的任何端点非零。本篇不覆盖原中心值为零、正赋值或 $s\ge5$ 的分支。