# R1670　深本位的原 Mordell 严格类、固定分母的留一导数与 Frey 有限线

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取原四域、充分大 $p$、同一 $B_p(G_d)=Z^p>1$ 的全负假设，$\beta_F=0$，并取
$$
                s=\operatorname{depth}_p([p+1]G_d)\ge5 .
$$
令 $F_*=F^{(D_F)},\ E=A_d^{(D_F)},\ V=E[p]$，固定原模 $p$ 同构 $\phi_*:F_*[p]\to V$。Möbius 点 $P_F=pR$，实际 $\eta=\phi_{*,*}\delta_{p,F_*}(R)$。$S$ 是 $Z$ 的分裂乘法位集，$B\subseteq S$ 是其非零惯性集。下列结论同时适用于两种深度奇偶、任意原类群长度、调节子及中心值的各分支。所有导数都从同一未除的原 Robert 满导子族取得。

## 1. 深度奇偶、原导数及严格核

R1614 (M3) 在原 $p$ 好整式上给 $v_p(D_F)=-3s$。若 $s$ 偶，$E$ 在 $p$ 仅为未分歧扭，取 $E_g=E$；若 $s$ 奇，取 $E_g=E^{(-p)}$，其在 $p$ 为原好模型的未分歧扭。两者皆为惰性超奇 CM 曲线。奇深度时二次特征为 $\omega^{(p-1)/2}$，故 $E_g[p]$ 的像到 $V$ 的原像由 $g\mapsto\det(g)^{(p-1)/2}g$ 比较；该映射保持行列式且平方为恒等。于是同一 $D=\mathbf Q(V)=\mathbf Q(E_g[p])$，$K$ 上原 $V$ 的 $C=\operatorname{Gal}(D/K)$ 型在 $E_g$ 的标记下为 $e/2+1,e/2+p$ 的一轨，$e=p^2-1$；偶深度为 $1,p$。两轨均原始忠实。具体地 $p\equiv11\bmod12$ 时 $e$ 可被 $8$ 整除，$\gcd(e,e/2+1)=1$。依 R1645 §1、R1647 §1、R1667 §1 取 $O=e_\chi\mathbf Z_p[C]$ 与 $\mathcal U=e_\chi(\mathcal O_D^\times\otimes\mathbf Z_p)$。在同一好曲线 $E_g$ 的真实完整导子和平滑下，$Oe_\chi u_g=p^{b}\mathcal U$，其中 $b=\operatorname{length}_O e_\chi\mathrm{Cl}(D)[p^\infty]$。该等号来自 Oukhaba–Viguié Th.3.5 的忠实有理角色指数与 Rubin Cor.9.6 逐忠实角色的不等式，适用的好本位、忠实满导子及双平滑检验仅依 $E_g$ 和上述角色，不依原 $\eta_p$。系数模的基用 $v=p^{-b}e_\chi u_g$；各层取 $av\mapsto a e_\chi\kappa_{I,M}$，这里 $\kappa_{I,M}$ 仍为原未除单位族的 Hilbert 90 导数。模 $p$ 取阶 $|I|$ 的原共轭投影再作 $J^{|I|}\iota$ 的同模下降，所得实际有理类记 $K_I$。单在 $p$ 读它时，对 $\mathcal U/p$ 中全部 $v'$ 使用这个投影。各辅助位都在同一平滑因子外；预先以 CRT 避开 $Z$。[Rubin, §§7–9](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=37)。

令 $\mathscr D(I),\mathscr R(I)$ 在允许的负位集 $I$ 上取同一均匀元的横向线 $T_i$，在 $p$ 分别取零、全局部群，其余位取 $E$ 的有限线或有限子空间。$d(I)=\dim_{\mathbf F_p}\mathscr D(I)$，$c=d(\varnothing)$。允许位是 R1667 的好惰性有理素数 $i\equiv-1\bmod p$，保同一正特征线、Weil 标记 $\zeta_w=e_p(JX_w,X_w)$、局部未歧坐标 $b_i$ 与真横向坐标 $t_i$。$c_0=2/\nu$ 仍是该标记的转移系数。R1667 §§1–3 的以下两式在本分支成立：
$$
  \dim\mathscr R(I)=1+d(I),\qquad
  K_I\ne0\ \Longleftrightarrow\ K_{I,p}\ne0\
                  \Longleftrightarrow\ d(I)=0.                            \tag{1670.1}
$$
逐项核其深度范围。在 $p$，至多二次的扭分裂域内剩余无 $p$ 挠，形式 log 在正深度等距，故原 $V$ 及其对偶无有理本位不变量；局部 Tate 型与有限 Kummer 线给同一二维双曲平面。在 $p,I$ 外，在 $D_w$ 好约化上用幂类赋值再以次数素于 $p$ 反下降；在 $I$ 用真实有理标量 $\psi_g((i))=-i$、射线 H90 的纯横向与 $t_i(K_{I\cup i})=c_0 b_i(K_I)$。R1667 §2 以 $\dim_{O/p}e_\chi\mathrm{Cl}(D)/p=c$ 次真实惰性 Frobenius 同时读类群及高 $M$ 幂剩余，由上述整指数与逐层主理想阶取得一个 $c$ 阶非零导数。该选择与 R1667 §3 的重置、Pfaffian 及互反只使用这些局部群、导数及全位对偶；在该证明中使用的 $z$ 是所选非零导数，不是 $\eta$。由此 (1670.1) 包含全部原 $I$ 与任一辅助集。R1667 §4 对浅支借 $\eta_p\ne0$ 得出的普通维数公式将在下文重新判定。

R1620 (1620.2–5) 给 $R$ 非挠、$\eta\ne0$，并在本分支给 $\eta_p=0$：$R$ 在扭分裂域之形式深度是 $s/2-1$，再除 $p$ 后仍为正，原像唯一且随反号下降。对 $i\in B$ 记
$$
        r_i=t_i(\eta)=3m_i a_i\ne0,\qquad r_j=0\quad(j\in S\setminus B).
$$
在 $S$ 它真实纯横向，$S\setminus B$ 当地全零。$B$ 非空，甚至原不同非零无号标签数 $\gg_d p^{2/5}$。在 $N\setminus S$ 取好曲线的未歧线；在 $2,3$ 及新扭分歧位或者好未歧、或者标量惯性给 $H^1=0$；在 $d$ 四阶惯性元平方为 $-I$。在 $p$ 的两条有理点有限线通过原好有限平坦同构、扭分裂域基变和反不变下降一致，含奇深度分歧扭。见 R1572 §2、R1614 §4、R1620 §2、R1634 §4。因此 $\eta$ 在所有 $p,S$ 外位满足相同的有限条件。

## 2. 每一个给定的原端点与最少辅助数

固定 $B\subseteq C\subseteq S$。上述完整局部条件给
$$
       0\ne\eta\in\mathscr D(C),\qquad
                         K_C=0\quad\text{于 }H^1(\mathbf Q,V).            \tag{1670.2}
$$
这使真正有理投影的全部本位坐标在每一个这样的 $C$ 同时为零；在厄米半线性系数上仍须先作指定共轭投影，不能对未投影的 $\kappa(C)$ 添结论。若 $j\in C\setminus B$，同理 $K_{C\setminus j}=0$。若 $i\in B$，将新严格群 $\mathscr D(C\setminus i)$ 的类与 $\eta$ 配对，唯一可能的非零贡献在 $i$，且 $r_i\ne0$；新类在此未歧，故当地整个为零。反向显然，于是
$$
    \mathscr D(C\setminus i)=\ker(t_i:\mathscr D(C)\to\mathbf F_p),
    \qquad d(C\setminus i)=d(C)-1.                                      \tag{1670.3}
$$
特别若 $d(C)=1$，每一个 $i\in B$ 给 $K_{C\setminus i,p}\ne0$；若 $d(C)>1$，每一个 $i\in C$ 的留一端均零。这是同一批实际有理素数的同时判据。

只选一次恰 $d(C)-1$ 个 $S$ 外允许素数组成 $Q$，使
$$
                      \mathscr D(C\cup Q)=\mathbf F_p\eta .               \tag{1670.4}
$$
证明时若当前严格群尚有 $y$ 线性独立于 $\eta$，二者限制至 $D$ 的联合平移像是 $V^2$：$\Delta=\operatorname{Gal}(D/\mathbf Q)$ 阶素于 $p$、绝对不可约且 $\operatorname{End}_\Delta(V)=\mathbf F_p$，故联合像真小会给两类有理线性相关。取复共轭的正特征线并用 $g\gamma$ 的 Chebotarev 平方检测，选在现有集合、$N$、坏位及平滑外的 $q$ 使 $b_q(\eta)=0,\ b_q(y)\ne0$。新群任一元素与 $y$ 配对，唯一可见的 $q$ 位迫其横向值全零。故新严格群正好是旧严格群的 $b_q$ 核，恰降一维且保 $\eta$。反复即得。也由此知 $\eta$ 在 $Q$ 全零。今后在 $Q$ 也定 $r_q=0$。任一更短外集 $Q'$（即使未预先要求 $b_q(\eta)=0$）每添加一位至多使严格维数降一，因为两群包含旧局部值全零的核。由 (1670.3)，对每一个 $i\in B$ 都有 $d((C\setminus i)\cup Q')\ge d(C)-1-|Q'|>0$；即任何更短选择连一个这样的原留一端也检测不到。$d(C)=1$ 时 $Q=\varnothing$，全程留在原给定分母上。

## 3. 留一全域向量与同一严格 Mordell 类的恢复

写 $T=C\cup Q$。则 $K_T=0$，且对 $j\in T$ 置 $Z_j=K_{T\setminus j}$，有
$$
 Z_j\ne0\iff Z_{j,p}\ne0\iff j\in B.
$$
确实 (1670.3) 的单处论证仍适用，而 $j\notin B$ 时 $\eta$ 仍属于所余严格群。对任一固定 $i\in B$ 及 $j\in T\setminus i$，更有全域恒等
$$
        r_i^2 Z_j=r_j^2 Z_i-r_j\,t_j(Z_i)\eta .                          \tag{1670.5}
$$
证明：以 $P=T\setminus i$ 为 R1667 §3 的非零起点，基准元取 $z=K_P=Z_i$。在 $P$ 中交换未歧、横向两线，在 $P$ 外不交换；重置导数的值为 $c_0^{2|P\cap J|}K_{P\triangle J}$。因 $K_T=0$，递推给 $b_i'=b_i(Z_i)=0$；$p$ 处严格的 $\eta/r_i$ 在基准态除 $i$ 外各位合条件且在 $i$ 真惯性为一，所以它正是该零 Selmer 基准的唯一单处放宽元 $x_i$。在 $j\in P$ 处 $b'_j=t_j(Z_i)$、$A'_{ji}=t_j(x_i)=r_j/r_i$，故 $A'_{ij}=-r_j/r_i$。将有序对 $(i,j)$ 代入 R1667 §3 的双翻转式 $c_0^2 A'_{ij}(A'_{ij}z+b'_jx_i-b'_ix_j)$。左边为 $c_0^2 Z_j$，即得 (1670.5)；两次出现的 $c_0^2$ 同时抵消。对于所有 $i,j\in B$ 特别有
$$
             Z_{i,p}/r_i^2=Z_{j,p}/r_j^2\ne0 .                           \tag{1670.6}
$$
若 $j\in B\setminus i$ 且 $t_j(Z_i)\ne0$，(1670.5) 已用两条留一导数在全域恢复原 $\eta$。这些读数也可能同时为零；删除恒等并未将其强作单位。

无论发生哪一种情形，总可再取一个 $T$ 外允许素数 $q$，使 $e_q=b_q(\eta)$、$g_q=b_q(Z_i)$ 均非零。两类因一者严格一者在 $p$ 非零而独立，故可用上节相同的真正惰性平方检测。事实上对任一 $q\notin T$ 都有
$$
       K_{T\cup q}
        =\frac{c_0^2}{r_i^2}\left(e_q^2 Z_i-e_qg_q\,\eta\right).          \tag{1670.7}
$$
此时 $i,q$ 都在新基准 $P$ 外，$A'_{qi}=b_q(x_i)=e_q/r_i,\ b'_q=g_q$，左边没有交叠重置因子；相同有序双翻转给 (1670.7)。因此取两坐标均非零的 $q$ 后，
$$
               \eta=\frac{e_q}{g_q}Z_i
                       -\frac{r_i^2}{c_0^2 e_qg_q}\,K_{T\cup q}.
$$
这是原同一 $V$、同一原始 Euler 族内的有理全域类恒等，不仅是 $p$ 位的线性相关。若 $e_q\ne0$ 而 $g_q=0$，仍有 $K_{T\cup q,p}=c_0^2(e_q/r_i)^2 Z_{i,p}\ne0$，但不能据该式反解 $\eta$。没有要求 Chebotarev 所选的 $q$ 是 $Z$ 的素因子。

## 4. 原 Frey 有限线及秩一判据

令 $\mathscr H(C)$ 在 $p$ 取 $E$ 的普通有限线，其余同 $\mathscr D(C)$。$\mathscr H(\varnothing)=\operatorname{Sel}_p(E/\mathbf Q)$，记 $t=\dim\operatorname{loc}_p\mathscr H(\varnothing)\in\{0,1\}$。比较 $\mathscr H(C)$ 与 $\mathscr H(C\cup i)$，其中 $i\notin C$。在该一位临时放宽为全平面、另取严格零，其余局部条件保持同一自对偶条件。全局对偶给放宽群在 $i$ 的像为自己的正交补，故为维一；自杯积互反又给这条像各向同性。二维对称双曲平面的两条各向同性线恰为 $U_i,T_i$，故这两群中一者恰等于严格核，另一者为其一维扩张。因此交换一位必改变维数奇偶。此论证直接用各原局部自对偶的 Poitou–Tate 比较，未假变量 $\Sha$ 有限。[Mazur–Rubin, *Kolyvagin Systems*, Th.2.3.4(ii), 印 p.17](https://doi.org/10.1090/memo/0799)。

在 $C=S$，逐位的普通条件比较给 $\mathscr H(S)=\phi_{*,*}\operatorname{Sel}_p(F_*/\mathbf Q)$，而其本位严格核恰为 $\mathscr D(S)$。设 $t_F=\dim\operatorname{loc}_p\operatorname{Sel}_p(F_*/\mathbf Q)$。原 $\eta_p=0$，所以它自身不能确定这条有限线的全局像。上段给出完整二择
$$
 t_F\in\{0,1\},\qquad
 t_F\equiv c+t+|S|-d(S)\pmod2,\qquad
 \dim\operatorname{Sel}_p(F_*/\mathbf Q)=d(S)+t_F.                     \tag{1670.8}
$$
$d(S)$ 可由 (1670.1) 与 R1667 §4 的逐位降维检测，即 $d(S)=\min\{|J|:J\cap S=\varnothing,\ K_{S\cup J,p}\ne0\}$，本分支至少为一。特别，若 $c+t+|S|$ 为奇数，则
$$
 \operatorname{Sel}_p(F_*/\mathbf Q)=\mathbf F_p\delta_{p,F_*}R
 \ \Longleftrightarrow\
 K_{S\setminus i,p}\ne0\ \text{对某个（等价于每个） }i\in B .
$$
成立时原 $R$ 非挠、$F_*(\mathbf Q)[p]=0$，有理 Kummer 正合列遂给 $\operatorname{rank}F_*(\mathbf Q)=1,\ \Sha(F_*/\mathbf Q)[p^\infty]=0$。若该奇偶数为偶且有同样非零的原留一端，则 $d(S)=1,t_F=1$，普通群维二。若所有原留一端均零，则 $d(S)\ge2$。这些固定端点是否非零，仍须在同一满导子有理投影中检验；原单个 $\eta$ 本位为零已完整保留。