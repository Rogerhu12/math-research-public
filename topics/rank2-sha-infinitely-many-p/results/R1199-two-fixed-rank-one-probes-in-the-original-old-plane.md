# R1199 — 两条固定秩一曲线在真实单惰素范壳上张满原来的旧二维空间

状态：已证明。以下固定秩一探测及旧空间满张不完成原秩二通常 Sha 的目标。

令 $K=\mathbf Q(\sqrt{-3})$，$E_d:y^2=x^3+d$，$\kappa=(17/\cdot)$。记 $C_2=E_{17^2}$，$C_4=E_{17^4}$，分别取 $R_2=(-4,15),R_4=(42,397)$。这两条曲线的有理秩与解析秩均为一，$R_i$ 为所列生成元，系统标签为 10404.g2 与 10404.j2。固定的 $E_{17^5}$ 则解析秩零，标签 10404.h2。这些用的是 Cremona 的原模符号数据及其严格性说明：对于导子不超过五十万且解析秩不超过三，解析秩已严格确定。只取这些真秩及生成元，正秩表中按 BSD 数值估算的群阶未使用。[原表](https://www.lmfdb.org/EllipticCurve/Q/10404/)；[Cremona、Sutherland 严格性说明](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q)。

以下的 $p$ 排除只依这些固定数据的有限集，$q\nmid102p$ 为 $K$ 的惰素，$v_p(q+1)=1$。取原阶 $p$ 环类满对数 $\ell_q$。把各曲线的整 Brandt 源按 [R1189](R1189-the-fixed-integral-brandt-source-and-many-original-nonzero-slopes.md) 的固定旧整和约定归一化，设 $P_{i,q}\in\mathbf Z[C_p]$ 是 $C_i$ 的整个单惰素原周期，$J_i(q)$ 是其一次增广系数，$i=2,4$。对这些 **所有** $p,q$，有
$$
 J_i(q)\ne0\quad\Longleftrightarrow\quad
          R_i\bmod q\ne0\ \text{ in } C_i(\mathbf F_q)/p,
 \tag{1}
$$
在非零时 $P_{i,q}$ 生成 $\mathbf Z_p[C_p]$ 的增广理想。对每个上述 $p$，两类 $q$ 各有正的 Chebotarev 密度，在第一类上 $J_2\ne0,J_4=0$，在第二类上 $J_2=0,J_4\ne0$。两类的选择均在真实环类方向内。

## 单惰素的充要判据

Gross–Zagier 和 Kolyvagin 给固定 $C_i$ 的通常 $\Sha(C_i/\mathbf Q)$ 有限，故除固定有限集外 $\operatorname{Sel}_p(C_i)$ 恰是一维生成元像。沿 [R1183](R1183-pure-ring-class-neighbours-with-a-unique-coefficient-prime.md)、[R1184](R1184-many-inert-conductors-at-one-prime-and-the-rank-zero-neighbour.md) 的唯一素位环类模型，对阶 $p$ 的非平凡 $\vartheta$ 取 $f_\vartheta=\theta(\psi_{C_i}\vartheta)$ 和其迹零同源模型 $A_\vartheta$。在 $H/K$ 为 $\vartheta$ 的真实循环域、$J=H^{\langle c\rangle}$ 时，它是 $\ker(\operatorname{Tr}:\operatorname{Res}_{J/\mathbf Q}C_i\longrightarrow C_i)$。系数域 $F=(K\mu_p)^+$ 在 $p$ 全分歧，唯一 $\lambda$ 的剩余域为 $\mathbf F_p$。简述这些域结论：幂共轭若固定新形式，则其 CM 固有一维角色的诱导相同；两个无穷型不同，故不能换成复共轭角色，留下的正是由 $K\mu_p$ 上同时复共轭固定的自对偶子域。$K$ 与 $\mathbf Q(\mu_p)$ 对这些 $p$ 线性无交。$K$ 为分裂或惰性时，$F/\mathbf Q$ 在 $p$ 的惯性像均为全群。用循环增广理想的饱和格及 CM 作用，$A_\vartheta[\lambda]\simeq C_i[p]$；在 $K$ 分裂或惰性的 $p$ 均用同一模型。

在 $q$ 外两方的通常局部 Kummer 条件相同。在 $p$ 好约化，有限平坦模型同一（$e(\mathbf Q_p)=1<p-1$），在固定坏处以充分大 $p$ 的无惯性不变性，在其余处用未分歧条件。$q$ 处原条件为未分歧线，新条件是与其横切的纯横向线；原未分歧参数 $a_q(C_i)=0,\ q\equiv-1\bmod p$，阶 $p$ 真分歧替换给 $\zeta_p,\zeta_p^{-1}$ 两惯性角色。R1183 的上推边界论证适用，因 $v_\lambda(q+1)=p-1$，统一元二阶分母的 Frobenius 差仍在格内。自对偶 Tate 局部平面上的全局放松像是一条各向同性线。若 $R_i$ 的约化非零，它已给出整条未分歧线，严格核为零，故 $\operatorname{Sel}_\lambda(A_\vartheta)=0$。若约化为零，该非零原 Kummer 类在 $q$ 也局部为零，从而仍在 $\operatorname{Sel}_\lambda(A_\vartheta)$ 中。

零 $\lambda$-Selmer 蕴含有理 Bloch–Kato Selmer 为零：使用好权二阿贝尔模商的 usual 离散 Kummer Selmer 与有限平坦残余，因 $A_\vartheta[\lambda](\mathbf Q)=0$ 逐层取 $\lambda$ 挠并用 Nakayama，或直接用全局 Kummer 条件的卡氏对偶。Burungale–Tian 在 Annals 2026 的 Theorem 3.1 对**任意偶权 CM 新形式、任意系数素位**给有理秩零的 $p$-逆定理，故此时 $L(f_\vartheta,1)\ne0$。这一处无需 $q$ 小、$p$ 普通或 $p$ 在系数域不分歧。[原定理，印刷稿第5页](https://arxiv.org/pdf/2506.03465#page=5)；[正式发表](https://annals.math.princeton.edu/2026/203-1/p01)。

对任一中心非零的分支，按 R1185 的完整周期和 Burungale–Flach Corollary 8 得
$$
 v_\varpi\big(L(f_\vartheta,1)/\Omega_{C_i}\big)
     =1+\operatorname{length}_{O_{F,\lambda}}\Sha(A_\vartheta/\mathbf Q)[p^\infty],
 \qquad \varpi=\zeta_p-1 .
$$
只含一个新处，故 Tamagawa 给一次 $p$；固定坏处分量与全局挠点无 $p$ 因子。实周期比值同 R1185：迹零格的实同源核 $p$ 与 Lie 行列式 $p$ 抵消，Weil restriction 余下 $q^{-(p-1)/2}$ 是 $p$-单位。素于 $p$ 的完整 Eisenstein–Kronecker 挠点给共同系数上的未分歧性，因而 $p-1$ 个共同幂共轭中心有同一统一元赋值，其和按 $v_p(p)=1$ 正是所写的一个 $v_\varpi$。[Burungale–Flach，Cor.8](https://arxiv.org/pdf/2206.09874#page=7)。

以同一个定四元数源作 Waldspurger，单个真实邻测试的归一局部因子为 $q/(q+1)^2$，补回完整邻和后留下 $q$。故非平凡角色上的 $P_{i,q}(\vartheta)P_{i,q}(\vartheta^{-1})$ 等于固定非零代数常数乘 $q$ 与两个反角色的已归一中心乘积。固定常数可用任一由上述 $p$-逆所得非零分支锚定，除固定有限个 $p$ 为单位。整数系数的两个 period 互为幂共轭、赋值相同，两个中心亦同。因此在非零分支上 $v_\varpi(P_{i,q}(\vartheta))$ 等于上面所求的中心赋值。若中心零则整幂轨中心零，period 亦为零。平凡分支因 $L(C_i,1)=0$ 而零。

若 $R_i\bmod q\ne0$，已知新 $\lambda$-Selmer 零且中心非零，于是其 $\lambda$-Sha 也零而 period 精确一阶。若 $R_i\bmod q=0$，新残余 Selmer 非零；当中心非零时新有理点秩零，而新残余挠点零，故此 Selmer 正是非零的 $\lambda$-Sha，当中心为零时 period 本已为零。两种情形都排除精确一阶，证 (1)。最后在 $\mathbf Z_p[C_p]$ 中，增广为零给 $P_{i,q}=(\sigma-1)U$，且 $J_i$ 就是 $U$ 的增广模 $p$。该群环局部，故此数非零恰给 $U$ 为单位。

## 同一个固定旧平面

沿 [R1194](R1194-the-fixed-old-brandt-vector-and-one-s3-theta-convolution.md)，记 $\tau$ 是 $E_{17}$ 在 $17$ 的 $GL_2(\mathbf F_{17})$ 深度零有限退尖类型，$C=\mathbf F_{17^2}^\times/\mathbf F_{17}^\times$。$W=\tau^{C_3,j=+1}$ 在一个固定分裂数域中是二维：它由平凡 $C$ 线及两个三次特征的 $j$-正组合组成。固定中心 $E_{17}$ 的左求值泛函 $L_1$ 在这个平面上仅有非零的三次分量，因为其未扭周期零。$E_{17^5}$ 在 $2,3$ 的局部曲线与 $E_{17}$ 同型：$17^4$ 在这两处为六次幂（在 $3$ 用 $-17\equiv1\bmod9$，在 $2$ 用 $17\equiv1\bmod8$ 及立方在主单位上的自同构）。在 $17$ 的六次惯性标号由 $\theta$ 改成 $\theta^{-1}$，给同一 $\tau$；中心特征相同。这也可用局部 sextic-twist Kummer 角色，在 $17$ 基曲 $E_1$ 良好且有限类型由六次惯性给出。其定 JL 在 $3$ 分歧，与前者相同。它的固定左泛函 $L_5$ 在 $W$ 的平凡 $C$ 分量非零：以固定 toric 向量在 $1$ 求值是未扭完整 toric 周期，其平方是固定非零倍的 $L(E_{17^5},1)^2$。所以 $L_1,L_5$ 在 $W$ 上独立。

$C_4$ 是 $E_{17}$ 的有理二次 $17$-扭，$C_2$ 是 $E_{17^5}$ 的同一扭（$17^8/17^2$ 为六次幂）。在 JL 的空间上这就是乘 $\kappa\circ\operatorname{Nrd}$；该 Hecke 角色在全局有理四元数上平凡，故恒等点评值左泛函保持。$17$ 处扭后 toric 右向量在原 $\tau$ 中是唯一二次 $C$ 线的固定向量 $v_\kappa$，在 $2$ 无变化；在 $3$ 处 $(3/17)=-1$，旧 ramified $K_3$ 统一元 $\sqrt{-3}$ 的约化范为 $3$，故交换标准 $D_8$ 表示中 $\sqrt{-3}$ 两条特征线，原 toric 正线由负线替代。

在单 $q$ 的范壳 $\beta=a+bj,\ Na+Nb=q$ 上，$q\equiv-1\bmod3$，故 $a_0,b_0\in\mathbf F_3^\times$。$\beta_3\bmod\mathfrak P=a_0+b_0j$ 在 $\mathbf F_9^\times/\mathbf F_3^\times=C_4$ 是奇次元（取 $1+j$ 作生成元，其平方的类是 $j$）。它在标准 $D_8$ 表示中将反射负线送到正线。两种奇次元相差中心 $j$，故这个固定同构前的符号只依 $b_0/a_0=\pm1$。在 $2$ 处仍用两系数恰一为单位的符号 $s_2(\beta)$。在 $17$ 处额外 $\kappa(\det\beta_{17})=\kappa(q)$ 始终是依 $q$ 的公共符号；用倒元亦相同。在新 $q$ 的球表示，二次扭对整单位平凡、对共同邻平移亦只给共同符号，若采用全局统一 adelic 归一化可与旧符号抵消。两曲的全部比较只需这些公因子均为单位。因而存在同一个真实单范壳向量
$$
 X_q=\operatorname{pr}_W\sum_{Na+Nb=q}s_2(\beta)s_{3,\mathrm{odd}}(\beta)
                  \ell_q(ab)\,\tau(\beta_{17}^{-1})v_\kappa
                     \quad\text{in } W\bmod p
$$
使 $J_4(q)=c_4(q)L_1(X_q),\ J_2(q)=c_2(q)L_5(X_q)$；$c_i(q)$ 是固定非零代数常数乘至多一个上述公共符号，在给定 $p$ 为单位。右单位的重数 $12$ 和原像线对数的倍数 $2$ 均已包含在常数中，常数平移因未扭完整 period 零而不影响一次项。取 $\operatorname{pr}_W$ 为 $C_3$ 与 $j$ 生成子群上的平均（$j^2$ 为中心）。两泛函均对该群不变。预先固定有限模型的格，删去有限分母和独立行列式的素因子，所述二维性和泛函独立在剩余域保持。以下张满均在这个固定分裂域所选素位的剩余域中理解；这已足够，因为两个原 $J_i$ 的零与非零是在同一剩余素位下比较，且所有固定比较因子仍是单位。

## 两个独立真实辅助素数

令 $L=K(t),\ t^3=17,\ t>0$。在 $L$ 上以 $(x,y)\mapsto(x/t^{2a},y/t^{3a})$ 将 $C_{2a}$ 与 $E_1$ 认同，$a=1,2$。两固定点的像 $S_1,S_2\in E_1(L)$ 为非挠点。对 $\operatorname{Gal}(L/K)$ 的生成元，$x$ 分量乘 $\zeta_3^{-2a}$，$y$ 不变，故两点在不同 $O_K$ 特征空间，$O_K$-线性独立。$E_1(L)$ 有限生成，故排有限 $p$ 之后二者给饱和的 $O_K/p$-秩二子模。

置 $F=L(E_1[p])$。$L$ 含 $K$，故 $[F:L]$ 素于 $p$。由 CM 开像，充分大 $p$ 上 $\operatorname{Gal}(F/L)=(O_K/p)^\times$（固定数域的基变仍为开像，含几乎处的完整单位群）。$p$-分点的联合 Kummer 扩张 $F(p^{-1}S_1,p^{-1}S_2)/F$ 平移群是 $E_1[p]^2$。详细地，平移像稳定于这些 CM 标量，所以是 $O_K/p$-子模；分裂 $p$ 时两个幂等可由标量之差得到，惰性时标量张成 $\mathbf F_{p^2}$。若为真子模，在某个域分量上存在非零线性泛函杀该像，提升为 $O_K$ 系数 $a,b$ 后即 $aS_1+bS_2$ 的相应模 $p$ Kummer 类限制到 $F$ 为零。限制因 $[F:L]$ 素于 $p$ 单射；这与上述饱和独立矛盾。这一扩张与 $F(\mu_{p^2})/F$ 线性无交：后者是阶 $p$ 中心扩张，若有交则前一平移模有标量群平凡作用的非零商，而其中 $-1$ 在每个分量反向。以上扩张在 $\mathbf Q$ 上均 Galois，因 $L/\mathbf Q$ Galois 且 $S_1,S_2$ 的共轭各是其 CM 单位倍。

取实 $p$-分点（$p$ 奇，实点的乘 $p$ 满射），以复共轭 $c$ 作公共提升，$c$ 固定 $S_a$ 和这些分点。指定 Frobenius 为 $u c$，其中 $u$ 的两个平移分量独立选。它在 $K$ 为复共轭，在 $E_1[p]$ 上作用 $c$ 并有特征值 $1,-1$。在独立的 $\mu_{p^2}$ 层指定 $-1+p\bmod p^2$。Chebotarev 给良好 $q$ 的正密度共轭类，且 $q$ 惰、$v_p(q+1)=1$。选上方素位使 Frobenius 如所指定后，实立方根 $t$ 的约化在 $\mathbf F_q$，故两曲与 $E_1$ 的指定同构在残域已有定义。未分歧 Kummer 读数在 $E_1[p]/(c-1)E_1[p]$ 中正是选择的平移分量；该商为一维，可分别指定零和非零。由 (1) 得对角的两行 $J_i$。因 $L_1,L_5$ 是固定对偶基，真实 $X_q$ 在每个充分大 $p$ 均张满 $W\bmod p$。这个结论不限制 Chebotarev 素数的大小，也不要求它们同时落在已有小素数筛的定量子集。

## 旧 $2$ 处的完整三线性判定

上述两固定秩一源的直接点乘没有到原 $E_{17}$ 的非零三线性投影。原四元数代数在 $2$ 分裂，三个局部曲线在 $\mathbf Q_2$ 均同 $E_1$，因 $17\in(\mathbf Q_2^\times)^6$。它们的酉化 Weil 参数相同，写为 $\varrho=\operatorname{Ind}_{K_2}^{\mathbf Q_2}\xi$。$\xi$ 在 $\mathbf F_4^\times$ 上阶三，中心特征平凡给 $\xi(2)=-1$。张量立方分解为 $\operatorname{Ind}\xi^3\oplus3\varrho$。前项分成两个未分歧角色，加性导子零时根数为一。非分歧二次扩张的诱导常数亦为一；$\xi$ 的有限 Gauss 和是 $1-\zeta_3-\zeta_3^2=2$，因为 $\mathbf F_4/\mathbf F_2$ 的迹在 $1$ 为零，在另外两个非零元为一。乘 $2^{-1}\xi(2)$ 给 $w(\varrho)=-1$，故三线性根数为 $-1$。Prasad 的 dyadic 完整定理遂给
$$
 \operatorname{Hom}_{GL_2(\mathbf Q_2)}
            (\pi_{C_2,2}\otimes\pi_{C_4,2}\otimes\pi_{E_{17},2},\mathbf1)=0.
$$
亦可只用不限制剩余特征的纯二择：分歧内形式的三份深零 JL 均是 $D_2^\times/(\mathbf Q_2^\times(1+\mathfrak P))\cong S_3$ 的标准二维，其三张量的平凡重数 $(2^3+2(-1)^3)/6=1$，故分裂侧为零。Prasad 1990 Theorem 1.4 的根数判据在三份超尖点时有余特征例外；这里引已补齐的 [Prasad, Duke 2007](https://arxiv.org/abs/math/0512151)，或 [Prasad 1990 Theorem 1.2 二择](https://www.numdam.org/article/CM_1990__75_1_1_0.pdf)。原新环类特征在 $2$ 未分歧并在有理统一元 $2$ 平凡，故原两条新导子的整个特化也保留该处结论。固定旧平面满张不把两次单惰素的积等同于原 $E_{17}$ 的双惰素二阶系数。

