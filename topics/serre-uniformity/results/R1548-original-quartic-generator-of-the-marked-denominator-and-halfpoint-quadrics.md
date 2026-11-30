# R1548　原四个半点中同一分母的四次域生成元、标记四项式与相邻整格

2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume 推导，root 全文逐式核对。**已证明以下原分支的必要结构；未排除该分支，O0–O6 仍 OPEN。**

四个固定 $d=19,43,67,163$，$p\equiv11\bmod12$ 在 $\mathbf Q(\sqrt{-d})$ 惰且充分大，$B_p(G_d)=Z^p>1$。记 $(t,A)=(3,8),(9,80),(21,440),(231,53360)$，$A=t^2-1$。采用 R1368 的原坐标 $E_0:Y^2=X^3+1,\ e_i=-\zeta^i,\ T_i=(e_i,0)$，$\zeta^2+\zeta+1=0$。令 $K_0=\mathbf Q(\zeta)$，$r_0=t,\ r_1^2=A+\zeta,\ r_2^2=A+\zeta^2$；$r_1,r_2$ 为实部为正的一对共轭，$r_1r_2=l\sqrt{3d}$。取真半点 $2R=P$，$X(P)=A,\ Y(P)=r_0r_1r_2$，$g_i=Y/(X-e_i)$，$g_i(R)=r_j+r_k$（指标互异）。$H=K_0(r_1,r_2)$，$\iota$ 表示复共轭，$\tau_j$ 表示只变 $r_j$ 号，$j=1,2$，$\tau_0=\tau_1\tau_2$。$D=\mathbf Q(r_1r_2)$，$E=H^{\langle\iota\rangle}=\mathbf Q(r_1+r_2)$。最后等号因 $(r_1+r_2)^2=2A-1+2r_1r_2$ 且 $\tau_0$ 把和变号。由 R1368 的二面体群，$E$ 的次数为四，签名 $(2,1)$。

对每个 $\ell\mid Z$ 恰有一个剩余次数一的 $\mathfrak e_\ell\subset E$，在其上 $[p]R$ 约到 $O$；这里是指带这个标记的素理想唯一。设 $m_\ell=v_\ell Z$。将证原定向理想 $\mathfrak c=\prod_{\ell\mid Z}\mathfrak e_\ell^{m_\ell}$ 有整生成元 $\Xi$，且
$$
 |\operatorname N_{E/\mathbf Q}\Xi|=Z,\qquad
 |\sigma\Xi|\asymp_d Z^{1/4}\quad(\text{全部 }\sigma:E\hookrightarrow\mathbf C).
 \tag{QG.1}
$$
以下给 $\Xi^p$ 的明确除法多项式以及四个共轭的精确 $2p$ 次关系。结论不对 $c_0,c_{12},\tau$ 反除。

## 1　带符号的全局根与三个二次范数

记 $U_i=-((r_j+r_k)/(r_j-r_k))^2$，这是 R1368 §2 的真单位。对同篇 §3 的 $c_i$，以 $0\le a_i<4p$、$4\mid a_i$ 且 $\bar a_i=(c_i-1)/4$ 唯一定整数提升，$a_1=a_2$。R1531 §1 的等式因更换整提升只改变根一个固定单位的整幂，故仍有
$$
 z_i^p=\frac{g_i([p]R)}{g_i(R)U_i^{a_i}},\qquad z_i\in H^\times.
 \tag{QG.2}
$$
$\tau_i$ 固定 $z_i$，其余两个 $\tau$ 取其倒数；$\iota$ 固定 $z_0$、交换 $z_1,z_2$。准确性来自平移二挠对 $g_i$ 的常数在比中相消及 $H$ 无非平凡 $p$ 次根单位。于是 $z_0\in D$，$z_1\in E_1=K_0(r_2)$，$z_2\in E_2=K_0(r_1)$，分别对 $\mathbf Q,K_0,K_0$ 范数一。对 $\ell\mid Z$，$\ell\nmid6dp$ 且上述域皆未分歧。固定任一几何上位，令 $S=[p]\bar R\in E_0[2]$。由 R1531 (2)，$v(z_i)=-m_\ell$ 于 $S=O,T_i$，否则为 $m_\ell$；全部其他有限位 $v(z_i)=0$。变动同一 $\ell$ 的上位，$\tau_1,\tau_2$ 在 $S$ 上给独立二挠平移（即使点另多负号，在二挠上也消失），四标记齐全。特别 $z_i\ne1$。

构造 $\eta_i$，使对应二次非平凡自同构 $\bar{\ }$ 下 $\eta_i/\bar\eta_i=-z_i$。从 $1-z_i$ 起步。在基域 $\mathbf Q$ 或 $K_0$（二者的整数环皆主理想整环）逐素位乘一个基域元素，使分裂两位的赋值减去共同最小值、惰性位变零、分歧位只余 $0$ 或 $1$。这一步可一次主化该分式理想，含负赋值。凡 $\ell\mid Z$ 的基域位在相应二次扩张都分裂，否则 $z_i$ 的反不变性与非零赋值矛盾。留下的是一边 $m_\ell$、一边零，正位恰是 $z_i$ 正赋值处。

分歧位的余数实际为零。$D/\mathbf Q$ 的判别式为 $3d$。$E_1/K_0$ 的奇分歧只可能在 $3,d$，因为 $A+\zeta^2$ 与共轭之差只在 $3$ 非单位，而其范数是 $3d l^2$；在 $2$，$A\in8\mathbf Z_2$，$1+A/\zeta^2$ 有平方根，$\zeta^2$ 也是平方。$\operatorname{ord}_{1-\zeta}(A+\zeta^2)=1$；在 $d$ 上方实际分歧位正是 $r_2$ 有正赋值的一边。$E_2$ 取共轭。在这些可能分歧位，固定好模型上 $\bar R$ 的阶为四，$[p]\bar R=-\bar R$，且 $g_i([p]R)/g_i(R)$ 的残值是 $-1$。在 $3$ 这是先以 R1368 §2 的 $X+1=3^{1/2}X',\,Y=3^{3/4}Y'$ 同除 $3^{1/4}$ 于分子、分母后读出的单位。对 $z_1$，$d$ 分歧时 $r_2$ 正赋值且 $r_0$ 为单位，$3$ 处分数赋值 $v_3(r_2)=1/4<v_3(t)$，故 (HU.2) 均给 $\bar U_1=-1$。对 $z_0$，$d$ 处两个根中仅一个有正赋值，故 $\bar U_0=-1$；$3$ 处 $\overline{(r_1/r_2)^2}=-1$（用 $A\equiv-1\bmod9$ 和 $\zeta^2-1=(\zeta-1)(\zeta+1)$），代入 (HU.2) 给 $\bar U_0=1$。$\bar U_2$ 用共轭。因各 $a_i$ 偶，原 (QG.2) 给 $\bar z_i^p=-1$。固定域在这些位的剩余群阶有界，充分大 $p$ 使 $\bar z_i=-1$，故 $1-z_i$ 原本就是单位。

这给 $N\eta_0=\pm Z$、$N\eta_1=\mu Z$（$\mu\in\mu_6$）。乘 $K_0$ 根单位可消去后者的 $\mu_3$ 部分。三个范数于 $3$ 上均为非零平方残值（分歧二次、剩余域 $\mathbf F_3$），所以符号一致：
$$
 N\eta_i=\epsilon Z,\quad \epsilon\in\{\pm1\},\quad \epsilon Z\equiv1\bmod3,\qquad
 \eta_i^2=-\epsilon Z z_i.
 \tag{QG.3}
$$
取 $\eta_2=\iota\eta_1$，将 $\eta_0$ 的符号选为在指定实嵌入处为正。R1433 §3 的 David Th.2.1 界对 $[p]R^\sigma$ 与 $g_i$ 零极的四个固定挠点全部适用，所以 $\log|g_i([p]R)^\sigma|\ll_d(\log(2p))^{C_d}$ 的绝对值也有同界。由 $|a_i|<4p$、$U_i$ 固定，得 $|\log|\sigma z_i||=O_d(1)$。因此 $|\sigma\eta_i|\asymp_d\sqrt Z$ 于每一嵌入。

## 2　四次域中的平方与真正的生成元

令 $Y_*=Z^2/(\eta_0\eta_1\eta_2)\in E$。在 $S=O$ 三个 $\eta_i$ 的赋值全为零，在 $S=T_i$ 恰另两个的赋值为 $m_\ell$。故 $Y_*$ 正是带 $S=O$ 的位取 $2m_\ell$、余全为零的整元素。$\tau_0$ 在 $E/D$ 为非平凡共轭，固定 $\eta_0$、将另外两项取相对共轭，所以 $N_{E/D}Y_*=(\epsilon Z/\eta_0)^2$，$N_{E/\mathbf Q}Y_*=Z^2$。每个 $\ell$ 已有一个 $S=O$ 的上位，范数的 $\ell$ 次数仅 $2m_\ell$，故在 $E$ 恰一个这种素位且剩余次数一。于是 $(Y_*)=\mathfrak c^2$。

令 $D_p=p^2-1$。由 (QG.3) 有 $\prod z_i=-\epsilon Z/Y_*^2$。又 $\prod_i g_i=Y$，普通除法多项式的复合式 $\Psi_{2p}=\Psi_p([2]R)\Psi_2(R)^{p^2}=\Psi_2([p]R)\Psi_p(R)^4$ 给
$$
 \prod_i\frac{g_i([p]R)}{g_i(R)}
 =\frac{Y([p]R)}{Y(R)}
 =\frac{\Psi_p(P)(2Y(R))^{D_p}}{\Psi_p(R)^4}.
$$
R1361 (DP.1) 给 $c_p=\Psi_p(2)=-2^{D_p/3}3^{D_p/4}$、$\Psi_p(P)/c_p=\pm Z^p\equiv1\bmod p$。由 R1531 §4 原 $\ell\mid Z$ 都有 $\ell\equiv(\ell/3)=\pm1\bmod p$，故 $Z\equiv(Z/3)=\epsilon\bmod p$，除法比的实号准确为 $\epsilon$。在指定实嵌入 $\eta_1\eta_2>0$、$\eta_0>0$，故 $Y_*>0$。对上一式与 (QG.2) 的乘积取有标记的平方根，得
$$
 Y_*^p=\frac{\Psi_p(R)^2\prod U_i^{a_i/2}}
                 {2^{D_p/6}3^{D_p/8}(2Y(R))^{D_p/2}} .
 \tag{QG.4}
$$
这里 $R$ 的 $Y(R)=(r_1+r_2)(X(R)+1)>0$，$\iota R=R$，$\Psi_p(R)$ 与 $Y(R)$ 都在 $E$；$U_0>0$ 且 $U_1U_2>0$，所以所取平方根的右边确为正。分子是 $E$ 中平方，因 $4\mid a_i$ 且共轭两指数相同；$12\mid D_p$、$4\mid D_p$。于是平方类为 $[3^b]$，$b=(D_p/8)\bmod2$。R1531 §1 已付 $D$ 的普通类数一；取整元 $\rho\in D$ 生成 $3$ 上唯一分歧素理想，$(\rho^2)=(3)$，$|\operatorname N_{D/\mathbf Q}\rho|=3$。存在 $\Xi\in E$ 使
$$
 Y_*=(3/\rho^2)^b\Xi^2,\qquad
 \Xi^p=\pm\frac{\rho^{bp}\Psi_p(R)\prod U_i^{a_i/4}}
 {2^{D_p/12}3^{(D_p/8+bp)/2}(2Y(R))^{D_p/4}} .
 \tag{QG.5}
$$
$3/\rho^2$ 在所有有限位是单位。因此 $\Xi$ 整、$(\Xi)=\mathfrak c$，范数绝对值 $Z$。由 (QG.3) 和 $Y_*$ 定义，$|\sigma Y_*|\asymp_d\sqrt Z$，故 (QG.1) 成立。只使用固定实二次域的主性，未假定四次域类数为一。

## 3　原四半点的精确偶幂式

令 $\Theta=\Xi/\rho^b$，$\Theta_i=\tau_i\Theta$，并取 $\Theta_O=\Theta$。因 $Y_*=3^b\Theta^2$ 且 $\tau_i$ 固定 $\eta_i$、将另外两者取相对共轭，(QG.3) 给 $(\Theta_i/\Theta_O)^2=z_jz_k$。利用 $g_j(U)g_k(U)=X(U)-e_i$，得到
$$
 \lambda_i=(X(R)-e_i) U_j^{a_j}U_k^{a_k},\qquad
 X([p]R)-e_i=\lambda_i(\Theta_i/\Theta_O)^{2p},
$$
$$
 \lambda_i\Theta_i^{2p}-\lambda_j\Theta_j^{2p}
          =(e_j-e_i)\Theta_O^{2p}.                              \tag{QG.6}
$$
四个整共轭 $\Xi,\tau_0\Xi,\tau_1\Xi,\tau_2\Xi$ 在 $H$ 的理想支撑逐对不交；标签依次对应 $O,T_0,T_1,T_2$。$\Theta$ 所含的固定 $3$ 因子在 (QG.6) 中如式保留。若 $c_0=c_{12}=1$，全部 $a_i=0$，系数 $\lambda_i$ 固定。一般标量时 $U_i^{a_i}$ 仍在式中。以上只给原同指标分支的一组必要的整体等式。全文纸证，未运行数学程序。

## 4　同一主理想的两个相邻倍点与精确有理整格

沿 (QG.1)–(QG.6)，置 $m_\pm=(p\pm1)/2$，在原 $E_0$ 的 $X$ 坐标下写
$$
 x_\pm=X([m_\pm]P)=a_\pm/b_\pm,\qquad
 (a_\pm,b_\pm)\in\mathbf Z^2,\quad b_\pm>0,\quad\gcd(a_\pm,b_\pm)=1 .
$$
两横坐标确为有理数，因所有有理共轭下 $P$ 至多变号。这里 $b_\pm$ 是最简**投影坐标**的第二项，不要求它等于未扭模型或 $M_d$ 模型的正平方分母之根。定义
$$
 \Lambda=\{(a,b)\in\mathbf Z^2:\ a-bX(R)\in\mathfrak c^p\}.
$$
$X(R)=A+\sum_{i<j}r_ir_j$ 为 $E$ 中整元。因原 $\ell\mid Z$ 全未分歧且在 $\mathfrak c$ 中恰一剩余度一素理想，中国剩余定理给自然同构
$\mathbf Z/Z^p\simeq\mathcal O_E/\mathfrak c^p$，故 $[\mathbf Z^2:\Lambda]=Z^p$。

在每个 $\mathfrak e_\ell\mid\mathfrak c$，$\bar R$ 为非零 $p$ 挠；$[m_+]P=[p]R+R,\ [m_-]P=[p]R-R$。$X-X(R)$ 在 $\pm\bar R$ 处均有单位首导，因为 $\ell\ne2$ 且 $Y(\bar R)\ne0$。所以 $v_{\mathfrak e_\ell}(x_\pm-X(R))=p m_\ell$。这里实际形式群深度由 $[2][p]R=[p]P$、$[2]$ 单位微分及原固定扭的单位尺度给出。同理在其他位 $w\mid\ell$，$\bar S=[p]\bar R$ 是非零二挠，$x_\pm$ 虽仍有限，却不等于 $\overline{X(R)}$；否则 $\bar S=O$ 或 $\bar S=\pm[2]\bar R=\pm\bar P$，后者是非零 $p$ 挠。由此两个有理向量都属于 $\Lambda$，且在 $\mathfrak c$ 各位的逼近深度准确。

下面在每个有理素数精确计算最简向量的行列式 $J=a_+b_--a_-b_+$。它非零，因为 $m_+P=\pm m_-P$ 将使 $P$ 或 $[p]P$ 为零。在 $\ell\mid Z$，两个点的横坐标分母都是单位；$[m_+]P$ 与 $-[m_-]P$ 之差是 $[p]P$，两者在同一非二挠好盘中，故 $v_\ell(J)=p m_\ell$。在好 $\ell\nmid Z,\ell\ne2,3$，原整 $\bar P\ne O$。若 $J\equiv0$，两点在 $\mathbf P^1(\bar{\mathbf F}_\ell)$ 上的横坐标相同，故约化在 $E_0$ 上相同或互负，包括两者皆为 $O$ 的情形。前者使 $\bar P=O$，后者使 $[p]\bar P=O$。在 $d$ 处 $\bar P$ 是非零二挠；在 $p$ 处超奇异且 $\bar P\ne O$；其余好位原扭尺度为单位，$[p]\bar P=O$ 等价于 $\ell\mid B_p$。故这些位全无因子。

在 $2,3$ 处先过 R1361 §1 的固定好约化域，取 $v(\ell)=1$ 归一。$2$ 处 $X=2^{2/3}X'$，$\bar P$ 为非零三挠；$3$ 处 $X=3^{1/2}X'-1$，$\bar P$ 为非零二挠。因此好坐标下 $\bar P$ 与 $[p]\bar P$ 均非零，两投影横坐标不同（在特征二同样满足 $X'(U)=X'(V)\Leftrightarrow U=\pm V$）。各取有一个单位坐标的整向量，行列式为单位。回原坐标的矩阵 $\left(\begin{smallmatrix}c&s\\0&1\end{smallmatrix}\right)$ 整，$v(c)=2/3$ 或 $1/2$；若两像的最小坐标赋值为 $j_+,j_-\ge0$，则各自重新最简后行列式赋值为 $v(c)-j_+-j_-\le v(c)<1$。所得是原有理最简向量的赋值，因为在扩域中两个最简代表只差当地单位；故它是非负**整数**，只能为零。合并所有位即得
$$
 |a_+b_--a_-b_+|=Z^p,\qquad
 \Lambda=\mathbf Z(a_-,b_-)\oplus\mathbf Z(a_+,b_+).                 \tag{QG.7}
$$

原向量中较短者还是指定的最短向量。固定模型的标准高度比较给
$\log\|(a_\pm,b_\pm)\|_\infty=2m_\pm^2\widehat h(P)+O_d(1)$；扭同构保持 $\widehat h(P)=\widehat h(G)>0$。R1396 §4 的同点 David 界给 $\log Z^p=p^2\widehat h(P)+O_d((\log(2p))^{C_d})$。故 $2\|(a_-,b_-)\|_\infty^2<Z^p$ 对充分大 $p$ 成立，因指数差的主项为 $(2p-1)\widehat h(P)$。对 $\Lambda$ 中任何独立于该向量的 $w$，有 $2\|(a_-,b_-)\|_\infty\|w\|_\infty\ge|\det((a_-,b_-),w)|\ge Z^p$。从属向量按 $\mathbf Z^2$ 中本原性全为整数倍。因此从原四次标记模 $(\Xi)^p$ 可唯一重建 $(a_-,b_-)$ 至整体号。这一精确同余格和最短性没有给同余格极小值的矛盾上界。
