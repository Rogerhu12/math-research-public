# R1667　原严格类群非零时的惰性素数导数与固定 Frey–Selmer 端点

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1620 同一素指标、全负分母、$\beta_F=0$、$s=3$ 或 $4$ 的分支。沿用 $E=A_*$、$V=E[p]$、$D=\mathbf Q(V)$、$K$、$C=\operatorname{Gal}(D/K)$、$\Delta=\operatorname{Gal}(D/\mathbf Q)$、$e=p^2-1$、$\phi_*:F_*[p]\simeq V$、$\eta=\phi_{*,*}\delta_{p,F_*}R$。$p$ 处的 $\eta_p\ne0$ 张成两条曲线共同的有限线。$S$ 为同一 $Z$ 的分裂乘法素数集，$B\subseteq S$ 为原 $\eta$ 的活跃惯性集。本篇允许严格类群维数 $c$ 及长度 $b$ 任意，包括原中心值精确零或有正赋值的情形。

对有限的允许负素数集 $I$，定义 $\mathscr R(I),\mathscr D(I)\subset H^1(\mathbf Q,V)$：在 $p$ 分别取全局部群、零；在 $i\in I$ 同取真均匀元的横向线 $T_i$；其它各位取 $E$ 的点 Kummer 有限条件。记 $d(I)=\dim_{\mathbf F_p}\mathscr D(I)$，特别 $d(\varnothing)=c$。沿原 $E_g$ 的满导子原始椭圆单位，构造以下实际导数 $K_I$。结论是
$$
 \boxed{\ 
 K_I\ne0\ \Longleftrightarrow\ K_{I,p}\ne0\
 \Longleftrightarrow\ d(I)=0,\qquad
 \dim\operatorname{Sel}_p(F_*/\mathbf Q)=
 1+\min\{|J|:J\cap S=\varnothing,\ K_{S\cup J,p}\ne0\}.\ }           \tag{1667.1}
$$
特别在每一个**给定**的原 $S$ 上，$K_{S,p}\ne0$ 恰等价于 $\operatorname{Sel}_p(F_*/\mathbf Q)=\mathbf F_p\eta$。证明先在完整同一 Euler 系统中找一个可用的起点，再分别鉴别每个固定端点。最小值允许在 $S$ 外取辅助素数，$J=\varnothing$ 亦可取。

## 1. 先固定原单位及两个当地条件

$s=4$ 时 $E_g=E$，$\chi$ 为自然双绝对权；$s=3$ 时 $E_g=E^{(-p)}$，$K(E_g[p])=D$，$\chi$ 为好曲线 $e/2+1,e/2+p$ 双绝对权，是原 $V$ 的 $C$ 型。$O=e_\chi\mathbf Z_p[C]$ 为未歧二次离散赋值环。取 R1645、1647 的真实完整 $\mathfrak f_g$、好本位微分、同一平滑 $\mathfrak a$ 以及 $\eta_1(1)=u_g$；预先以双平滑及 CRT 避开固定 $S$。记
$$
 \mathcal U=e_\chi(\mathcal O_D^\times\otimes\mathbf Z_p),\quad
 A=e_\chi\mathrm{Cl}(D)[p^\infty],\quad
 b=\operatorname{length}_O A,\quad c=\dim_{O/p}A/pA .
$$
最后的 $c$ 等于原有理严格维数：R1638、1644.3 的未歧下降给 $\operatorname{Hom}_\Delta(A/p,V)$，复共轭对 $C$-线性 Hom 半线性，取不变子的 $\mathbf F_p$ 维数正是上式。两种 $\chi$ 皆非圆分型，$e_\chi$ 杀 $\mu_D[p^\infty]$。$\mathcal U$ 自由秩一，R1645 §1、R1647 §1 所证的整 Gras 等号是 $Oe_\chi u_g=p^b\mathcal U$。只取
$$
                       v=p^{-b}e_\chi u_g
$$
作自由系数模 $\mathcal U$ 的一个基。本文所有层的 Euler 值与 Hilbert 90 导数仍取**原未除的** $\eta_1(I),\kappa_{I,M}$，没有用 $v$ 另造满导子值，也不要求任何 $\kappa_{I,M}$ 能除以 $p^b$。$\mathcal U/p$ 在 $D^\times/D^{\times p}$ 中由真单位代表，且与 $V$ 为同一 $\Delta$ 模（R1645 §3、R1647 §4）。固定一次 $\iota:(\mathcal U/p)^\vee(1)\to V$，非零判别独立于其一个全局标量。原分母的标记和系数 $\nu$ 仍沿 R1656.6。

允许的素数为在 $K$ 惰、两曲线 $E,E_g$ 均好、$\ell\equiv-1\bmod p$ 且素于 $6p\mathfrak a\mathfrak f_g$ 的有理素数。它们含全体 $S$。对每一个固定 $i$ 取一次原正特征线的 $X_i$、Tate 线 $i_w$ 和统一的射线方向 $\zeta_w=e_p(JX_w,X_w)$，其中 $J=[\sqrt{-d}]$；在辅助位依 R1663 §1 选相容标记。$E_g$ 的真实 CM Frobenius 平方是 $[-i]$，在 $\mathfrak i=(i)$ 分裂入 $D/K$；在其它允许射线因子上的 Frobenius 为有理标量，阶素于 $p$。$s=3$ 的解扭在此未分歧；不把 $E_g[p]$ 当原 $V$。

设 $M=p^n$，先只取 $i\equiv-1\bmod M$。定义 $d_{I,M}:\mathcal U/M\to e_\chi(D^\times/D^{\times M})$ 为 $a v\mapsto a e_\chi\kappa_{I,M}$，$\kappa_{I,M}$ 用 Rubin Def.8.7 在 $K(E_g[p\prod_{i\in I}i])/D$ 上做完整 Hilbert 90。各因子生成元提升前述模 $p$ 规范；对共用的指标不改变生成元。令 $\gamma$ 为一固定复共轭，$h=|I|$，并取
$$
             H_{I,M}=(d_{I,M}+(-1)^h\gamma d_{I,M}\gamma)/2 .
$$
这仍是 $O$-线性映射，且 $\gamma H_{I,M}\gamma=(-1)^h H_{I,M}$。当 $I=\varnothing$，$d_{\varnothing,M}$ 是 $p^b$ 倍的自然真单位映射，本来就 $\Delta$ 等变。对一般 $I$，$H_{I,M}$ 经模 $p$ 约化正是 $H_{I,p}$：在 Rubin 的普适整模中，用 $(g-1)\mathsf D_I x_I/M$ 建的 Hilbert 90 原像升至 $M/p$ 次就是用分母 $p$ 建的原像，另一个选择只差 $D^\times$，所得 $\eta_1(I)^{\mathsf D_I}/\beta_M^M$ 因而给同一模 $p$ 幂类。$I$ 固定时所有 $\mathfrak f_g$ 有向平移、平滑及群环投影均未换掉。对于模 $p$，在 $v'\in\mathcal U/p$ 上取 $H_{I,p}(v')$ 的 Kummer cocycle，经 $J^h\iota$ 并唯一有理下降即得 $K_I$。$H^1(\Delta,V)=H^2(\Delta,V)=0$，且 $J$ 可逆，故
$$
                  K_I\ne0\quad\Longleftrightarrow\quad H_{I,p}\ne0 .
$$

Rubin Prop.8.10 给 $\kappa_{I,M}$ 在 $I$ 外的有限位赋值是 $M$ 倍，并在新素数 $\ell$ 给原未歧剩余至奇异赋值的同构 $\varphi_\ell$。写 $I_{\mathfrak l}$ 为 $D$ 在 $\mathfrak l=(\ell)$ 上的自由除子模。伸到 $O$-投影与两个共轭项后有
$$
        [H_{I\cup\ell,M}(v)]_{\mathfrak l}
                      =\varphi_\ell(H_{I,M}(v))\ \in I_{\mathfrak l}^\chi/MI_{\mathfrak l}^\chi .
                                                                    \tag{1667.2}
$$
确实 $\gamma$ 对该射线因子的生成元作 $\sigma\mapsto\sigma^\ell$；$\ell\equiv-1\bmod M$，所以模 $M$ 的 $\varphi_\ell$ 与源、靶同时作 $\gamma$ 运输恰多负号。这也可逐位由 $\zeta_{w,M}=(\ell^{1/M})^{1-\sigma}$ 和 $\zeta_{\gamma w,M}=\gamma(\zeta_{w,M})^{-1}$ 检查；于是阶 $h+1$ 的投影给阶 $h$ 的右侧。与 $C$ 元运输则无额外符号。Rubin 的真实 $\varphi_\ell$ 是各剩余单位模 $M$ 的同构，故右侧的阶是整组 $\mathfrak l$ 上幂剩余的阶。此处不要求 $D$ 已含 $\mu_M$，因为 $\ell\equiv-1\bmod M$ 使每个 $D_w$ 的剩余域含 $\mu_M$。[Rubin，*Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*，Defs.8.7、8.9、Prop.8.10、Lemmas 9.2–3 及 Th.9.5 的证明，印 pp.40–46](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=40)。

模 $p$ 的 $K_I$ 在 $p,I$ 外有限，包括 $2,3,d$ 和所有变动扭坏位：先在 $D_w$ 好约化上由赋值是 $p$ 倍得未歧，再在有理底以素于 $p$ 的次数用局部 Weil–Châtelet 核限制下降。在 $i\in I$，R1661 §1 的整射线惯性乘积指数 $i^2-1$ 之半三角和为 $p$ 倍，排除未歧坐标；唯一的 $p$ 分歧子域在有理均匀元 $i$ 的 Artin 上平凡。因此各 $K_I\in\mathscr R(I)$ 真纯横向，且以原次序及 $c_0=2/\nu$ 有 $t_i(K_{I\cup i})=c_0 b_{i,K_I}$。该递推直接对 $\mathcal U/p$ 的所有向量使用 (1667.2)，即使 $v_0=e_\chi u_g$ 本身模 $p$ 为零仍成立。

## 2. 在同一整系统中找到一个非零的 $c$ 阶有理导数

若 $c=0$ 取空集，因为 $b=0$ 且真单位 $v$ 的幂类不为零。以下设 $c>0$，取 $n\ge2b+1$。对已选集合 $I$，设 $I$ 中各有理素数的上位 $\mathfrak w_j$ 都由同一 $\gamma$ 固定，记 $A' = A/\sum_j O[\mathfrak w_j]^\chi$。它仍有半线性 $\gamma$；用 $T$ 记 $y_I=H_{I,M}(v)$ 在 $D^\times/D^{\times M}$ 的阶。其 $C$-轨张成的模 $W$ 同构于 $O/T$，由 $\gamma H\gamma=(-1)^{|I|}H$ 可知此轨也 $\gamma$ 稳定。初始 $T_0=M/p^b$：若一个全域单位在 $D^\times$ 里有 $M$ 次根，该根的每个有限赋值为零，故在单位中已有根；再取 $e_\chi$ 得此精确阶。

只要 $A'/pA'\ne0$ 且 $T>1$，可选新的真实有理素数 $\ell\equiv-1\bmod M$ 及其上位，使 $[\mathfrak w]^\chi$ 在 $A'/pA'$ 非零，并使 (1667.2) 的整个右侧具有阶 $T$。给出兼顾惰性和投影的证明。令 $D_M=D(\mu_M)$。未歧类域的 $A'/pA'$ 商在 $D_M$ 上不损失，因 $D_M/D$ 的 $p$ 部分在唯一 $p$ 位全分歧（Rubin Lemma 9.2）。Rubin Lemma 9.3 给 $D^\times/D^{\times M}\hookrightarrow D_M^\times/D_M^{\times M}$。因此 $D_M(\sqrt[M]{W})/D_M$ 的 Kummer 群是整个 $W^\vee(1_M)=\operatorname{Hom}(W,\mu_M)$。两扩张均在 $\mathbf Q$ 上 Galois，复共轭对第一个模 $p$ 商及第二个群的模 $p$ 商都半线性；第二个还含圆分负号及阶 $|I|$ 的扭号。每个非零商都有非零的 $\gamma=+1$ 子空间，因为它们在 $O/p$ 上的共轭是 Frobenius，对合的两条有理符号分量经乘非零反迹元互换。

取两模 $p$ 商的联合像，不要求它们线性无交；其到每一商皆满。$p$ 奇，取 $(1+\gamma)/2$ 后仍分别满到各自的正分量。一个向量空间不被两个真子空间覆盖，故有一个正向量向两商投影均非零。将其提升为 $g\in G_{D_M}$，在上述两个有限扩张的合成域取 $g\gamma$ 的 Chebotarev 共轭类，避开全部已选素数及任意另给的有限集。选上位使 Frobenius 真为该元，便有 $\ell$ 在 $K$ 惰、$\ell\equiv-1\bmod M$、其在 $D$ 的 Frobenius 为 $\gamma$，故 $\gamma\mathfrak w=\mathfrak w$。平方在上述模 $p$ 两投影都是先取向量的两倍，非零。第一投影给所求理想类；第二投影说明 $D_{\mathfrak w}$ 的未歧 Frobenius 在整个 $W$ 上的 Kummer 泛函有阶 $T$。因此在 $W=O y_I$ 的某个 $C$ 共轭生成值上取得阶 $T$ 的剩余符号；输运到同一 $\mathfrak l$ 上全部 $C$ 共轭位，即 $y_I$ **整组**剩余的阶 $T$。不必断言单在选定 $\mathfrak w$ 对预先给定的 $y_I$ 就取到满阶。

如此选 $c$ 次，每次使 $A'/pA'$ 的维数降一，最后由 Nakayama 生成 $A$。记按序第 $j$ 个新类在前面余商中的阶为 $s_j$，前 $j$ 个素数集合的导数阶记 $T_j$。余商及循环子模均是 $O$ 模，比较 $O$ 长度给 $\prod_{j=1}^c s_j=p^b$。下面验证足以继续该选择的精度。由 (1667.2)，$[y_{I_j}]_{\mathfrak l_j}$ 的阶 $T_{j-1}$，所以 $T_{j-1}\mid T_j$，始终有 $T_j\ge M/p^b>1$。更有
$$
                         s_j\mid T_j/T_{j-1}.                           \tag{1667.3}
$$
在幂类中写 $y_{I_j}=(M/T_j)g_j$（加法记号）。确实若 $x^{T_j}=y^M$，则 $x/y^{M/T_j}$ 为根单位；该歧义在 $e_\chi$ 下消失，故可取 $g_j$ 在 $\chi$ 分量。由于 $\mathfrak l_j$ 在 $D/K$ 全裂，$I_{\mathfrak l_j}^\chi=O\cdot e_\chi[\mathfrak w_j]$ 为自由秩一，右侧有阶 $T_{j-1}$ 等价于 $[g_j]_{\mathfrak l_j}$ 模 $T_j$ 为一个 $O$ 单位乘 $(T_j/T_{j-1})e_\chi[\mathfrak w_j]$。在所有未选素理想之上，$g_j$ 的赋值模 $T_j$ 为零。已选素数的 $\chi$ 除子只贡献前面各 $O[\mathfrak w_k]^\chi$。$T_j\ge M/p^b$ 杀掉 $A$，故取主理想类得 (1667.3)。这个论证只对阶已测出的**单个幂类**除以 $M/T_j$ 来读主理想，未对整套 Euler 系统作除法。

连乘 (1667.3) 得 $T_c/T_0\ge p^b$，而 $T_0=M/p^b,\ T_c\le M$，故 $T_c=M$。阶 $M$ 的幂类模 $p$ 非零；§1 的 Hilbert 90 相容性给所得 $c$ 元素集合 $P$ 的原 $K_P\ne0$。此步逐项沿 Rubin Th.9.5 的理想阶证明，额外使用了满指数等号、真实有理惰素平方的双检测及共轭投影。也可以使 $P$ 避开给定的 $S$。

## 3. 非零端点的严格核及换起点

对任一有理允许位 $i$，$H^1(\mathbf Q_i,V)=U_i\oplus T_i$ 为未歧线及横向线，二者均为其自身的 Tate 正交补。$p$ 位是同一有理维二双曲平面，有限线自正交。比较 $\mathscr D(I)$ 与 $\mathscr R(I)$：仅在 $p$ 由零放宽到全平面，两种全局结构互为对偶。Mazur–Rubin Th.2.3.4(ii) 的全位正交补式说明 $\mathscr R(I)$ 在 $p$ 的像是其自身正交补，维数恰一，故
$$
                   \dim\mathscr R(I)=1+d(I).
$$
当地镜像还包括所有潜在好坏位的原有限条件。[Mazur–Rubin，*Kolyvagin Systems*，§2.3，印 p.17，Th.2.3.4](https://doi.org/10.1090/memo/0799)。

若 $K_I\ne0$ 而 $y\in\mathscr D(I)$ 非零，选择 $q\notin I$，使两类的有理未歧值 $b_{q,K_I}$、$b_{q,y}$ 都不为零。其存在如 §2 的平方检测在模 $p$ 的版本：限制至 $D$ 单射；任一非零类的平移像是整个简单 $\Delta$ 模 $V$。联合像到各 $V$ 满，取 $\gamma$ 正分量后亦满，以 $g\gamma$ 使平方的两正线坐标非零，相关类未歧且 $q\equiv-1\bmod p$。两类即使线性相关也适用。在 $K_{I\cup q}$ 与 $y$ 的全域配对中，$p$ 位严格，$I$ 处二者均纯横向，其它 $q$ 外的位自正交。在 $q$ 唯一贡献是单位乘 $c_0 b_{q,K_I}b_{q,y}\ne0$，矛盾。故
$$
                         K_I\ne0\quad\Longrightarrow\quad d(I)=0.       \tag{1667.4}
$$
它尤其给 $d(P)=0$，$z=K_P$ 的 $p$ 位非零。$z$ 生成 $\mathscr R(P)$，其 $p$ 值张成一条各向同性线（$P$ 和其余非 $p$ 位的自配都为零）。

为证明反向，改用 $P$ 作起点，对每个有限有序允许素数集 $J'$ 置
$$
         K'_{J'}=c_0^{\,2|J'\cap P|}\,K_{P\triangle J'},\qquad K'_\varnothing=z .
$$
在 $i\notin P$ 保留 $U_i,T_i$ 和 $(b_i,t_i)$，在 $i\in P$ 调换两条线并置 $\tilde b_i=t_i,\ \tilde t_i=b_i$。以下所有坐标写成 $(\tilde b_i,\tilde t_i)$；在 $P$ 外就是原坐标。$i\in P$ 的坐标交换必须与上式的幂同时保留：加 $i$ 到 $J'$ 意味着从 $P\triangle J'$ 删除 $i$，原递推反读的系数为 $c_0^{-1}$，恰乘 $c_0^2$ 又给 $c_0$。故全部 $K'$ 都真满足
$$
      \tilde t_i(K'_{J'\cup i})=c_0\,\tilde b_i(K'_{J'}),\qquad
      \tilde b_i(K'_{J'})=0\quad(i\in J').
$$
前一式取 $i\notin J'$。双曲型是对称型，交换两坐标不改单位未歧方向与单位横向方向的互配。原 $P$ 位留在 $J'$ 之外时，未切换条件是原 $T_i$，与 $z$ 的本身条件一致。

在 $p$ 选 $\mathbf F_p z_p$ 的另一条各向同性线，在所有其它位取 $P$ 对应的未切换条件，所得自对偶基准 Selmer 是零，因为其类属于 $\mathscr R(P)=\mathbf F_pz$ 且在 $p$ 避开 $z_p$ 线。对每个允许 $i$ 单独放宽，该群到 $\tilde t_i$ 的商同构（同一全局对偶）。记 $\tilde t_i(x_i)=1$ 的唯一类为 $x_i$。自互反给 $\tilde b_i(x_i)=0$；在 $p$ 与 $z$ 配对给 $x_{i,p}=(b_i'/c_0)U_p'$，其中 $b_i'=\tilde b_i(z)$，$U_p'$ 是另一条线的统一基，其与 $z_p$ 的配对是负的 $c_0$ 倍原两单位当地坐标互配。因此 $A'_{ij}=\tilde b_i(x_j)$ 是斜对称矩阵；在 $p$ 两个 $x_i,x_j$ 属同一线。若只在 $p,J'$ 放宽、其余取本节未切换条件，所得群以 $z,\{x_i:i\in J'\}$ 为基：逐项减去 $\tilde t_i$ 后回到 $\mathscr R(P)$，而各 $x_i$ 的 $\tilde t$ 坐标是单位基。特别在原 $i\in P$ 处这种独立性来自交换后的坐标，非假设 $x_i$ 一定在 $i$ 分歧。

构成 $P'_J$：偶数阶取 $\operatorname{Pf}(A'_J)$，奇数阶在最后一列添 $b'_J$ 后取 Pfaffian，空集取一。如 R1663 §2 沿最后行展开，候选
$$
 X_J=c_0^{|J|}P'_J\left({\bf1}_{2\mid |J|}P'_J z+
       \sum_{i_k\in J}(-1)^{k-1}P'_{J\setminus i_k} x_{i_k}\right)
$$
满足相同递推，且在 $J$ 全纯；在 $p$ 取值为偶阶 $c_0^{|J|}(P'_J)^2 z_p$ 或奇阶 $c_0^{|J|-1}(P'_J)^2 U_p'$。重置后仍给 $K'_J=X_J$，可直接检查唯一性。对最小非零误差阶的所有 $J$，误差均是 $e_Jz$，任含一个 $b_i'\ne0$ 就已全零。若 $J$ 中全部 $b_i'=0$，取 $i_0\in J$，此时 $x_{i_0,p}=0$，$z$ 在 $i_0$ 局部全零而 $x_{i_0}$ 在交换后的另一坐标为 $1$，故二者全域独立。取 $q$ 于 $P,J$ 外，按上述平方检测使二者在 $q$ 皆未歧非零。与 $x_{i_0}$ 配对 $K'_{\{q\}}$，$p$ 位严格，$q$ 位横向非零；仅在 $i_0$ 还可能非零，故 $\tilde b_{i_0}(K'_{\{q\}})\ne0$。对每个 $i\in J$，$(J\setminus i)\cup q$ 含活跃 $q$，故该同阶误差已零。递推给 $J\cup q$ 的误差减去 $e_JK'_{\{q\}}$ 属 $\mathbf F_pz$；在 $i_0$，前者同时纯且新惯性为零，$z$ 亦为零。于是 $e_J=0$，矛盾。这里只用一层已给出的递推，不预设较高阶误差消失。

对 $I=P\triangle J$，上面的基表明 $\mathscr D(I)$ 恰由
$$
                    A'_Ju=0,\qquad (b'_J)^{\mathsf T}u=0
$$
给出：$p$ 处严格先迫 $z$ 系数为零，再迫另一线坐标为零；待切换的 $J$ 各位则须 $\tilde b$ 坐标为零。$|J|$ 偶时，上述核为零当且仅当 $A'_J$ 可逆（奇异时零空间至少二维）；$|J|$ 奇时，核为零当且仅当 $\ker A'_J$ 恰有一维且 $b'$ 在其上非零，等价于增广偶矩阵可逆。这就证明 $d(I)=0\Longleftrightarrow P'_J\ne0$。$K'_\varnothing\ne0$ 与两种本位平方公式给 (1667.1) 的第一组双向判据。没有直接援用任何需要额外整表示假设的抽象图连通定理。

## 4. 同一固定 $S$ 的维数与有限局部检验

从 $I$ 变到 $I\cup q$，旧严格类在 $q$ 局部全零的公共子空间在旧群中余维至多一，故 $d(I\cup q)\ge d(I)-1$。确切地说，旧严格群在一条未歧线上的核的余维至多一。当 $d(I)>0$ 时取其中非零 $y$，选 $q\notin I$ 使 $b_{q,y}\ne0$。新严格群的任一类与这个 $y$ 的全局配对仅在 $q$ 可能有贡献，故其 $q$ 处横向值必须全零。于是新严格群恰是旧严格群在 $q$ 未歧值的核，维数恰降一。反复用新素数，避开任意预定有限集，得
$$
          d(I)=\min\{|J|:J\cap I=\varnothing,\ K_{I\cup J,p}\ne0\}.
$$
特别 $I=\varnothing$ 时给所有阶 $<c$ 导数全零，且首个非零阶准确为 $c$。

回原 $I=S$，R1614 §4、R1620、R1634 §4 的全位比较给 $F_*$ 在 $S$ 处取 $T_i$，在 $Z$ 余下的非分裂位取 $U_i$；$2,3,d,p$ 及所有扭坏位保原有限条件。因此 $\mathscr D(S)$ 恰是 $\operatorname{Sel}_p(F_*)$ 在 $p$ 的核。实际 $\eta_p\ne0$ 张成有限线，故 $\dim\operatorname{Sel}_p(F_*)=1+d(S)$，且整个 $\mathscr R(S)$ 已在 $p$ 有限。由此得 (1667.1)。若 $K_{S,p}\ne0$，全域 $K_S$ 属 $\mathbf F_p^\times\eta$，实际非挠点 $R$ 给 $\operatorname{rank}F_*(\mathbf Q)=1$、$\Sha(F_*/\mathbf Q)[p^\infty]=0$。若 $K_{S,p}=0$ 则 $K_S=0$，真正的有理 $p$-Selmer 维数至少二，两者都可用同一 $\eta_1(S)^{\mathsf D_S}$ 在 $p$ 位作有限检验：完整 $D(S)/D$ 在此的局部次数素于 $p$，故当地 Hilbert 90 代表可直接取原单位乘积、作指定 $\chi$ 与共轭投影，再读全部坐标。没有由 Chebotarev 的辅助素数推某个原 $S$ 的计算值非零。$s\ge5$ 时原 $\eta_p$ 可为零，本篇末步的维数加一不施于该支。