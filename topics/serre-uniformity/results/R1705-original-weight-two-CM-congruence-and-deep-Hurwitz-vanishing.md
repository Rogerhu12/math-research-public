# R1705　实际权二 CM 同余迫深 Hurwitz 系数为零

取原 $p\equiv11\bmod12$、$p>37$，剔除 R1580、1689、1692 对固定权四 $g_3=\eta(3z)^8$ 及 $S=\{2,3,p,\infty\}$ 已指定的有限 Weston 例外。令 $K=\mathbf Q(\sqrt{-3})$，$v\mid p$，用 R1687 正 CM 嵌入和 R1698 的 $E_\circ:y^2=x^3+1$、$\omega=dx/(2y)$。$W$ 为原未分歧系数环，$\mathbb A$ 为 R1269 的权二几何 good-Hecke order，$g$ 为其本原 CM 向量，$\eta=\mathscr B(g,g)$。本文证明
$$
 p\mid\eta\quad\Longrightarrow\quad
 \bar G_d=[z^{p^2-3p}]\wp_{E_\circ,\omega}(z)\bmod p=0.                 \tag{1}
$$
只需 $v_p(\eta)\ge1$。在 R1698.(11) 实际深、分离支上，原局部商于是恰读 $u_d/u_{\circ,d}$，其中 $u_{\circ,d}$ 是单位。这个化简使用权二邻点；高权 $2p^2+2$ 表示的本位型不参与有限平坦论证。

## 1. 实际权二局部因子与非裂邻点

记 $q=Q_{\mathcal H}$。R1269.(1–3)、§4 给 $\mathbb A$ 的本原正则格、$\ker q=Wg$、$\chi(\operatorname{Ann}\ker\chi)=\eta W$，其中 $\chi$ 是 $g$ 上的特征。完整 $\bar\chi$ 局部因子为 $\kappa[\bar q]/(\bar q^s)$；当 $p\mid\eta$ 时 $s\ge3$。其幂等元在完备 DVR 上提升，相应有限平坦因子在 $W$ 上秩 $s$。泛纤维可分由 R1269 §1 在实际几何对应上的 Rosati 正性给出。$\ker q$ 在整个泛纤维仍只有一条 $\chi$ 线，故分裂泛纤维后必有某特征 $\phi\ne\chi$，其 $\phi(q)\ne0$，且所有原整 good Hecke 值在同一剩余嵌入下与 $\chi$ 同余。这里没有用总同余长度给单个邻点指定 $p^2$ 深度。

回到 canonical 的全部 Weil 组件。R970.(18a–g)、R1063 §9.1、R1257 §3.3 的 $T_\ell$ 是该全组件上的 away-$6p$ adelic 好算子，限制到一组件才用 $h_0$（即 $r_0^{\epsilon_\ell} C_\ell$）。沿实际 $\sqrt[3]4\in\mathbf Q_p$ 将此作用运到 $X_1$ 不改特征值。R1205 §3、R1212.(13–14) 与 R1218.(3–10) 将泛纤维 $\phi$ 实现于 canonical 权二尖空间的实际 $V_m$ multiplicity，$m=(p-1)/2$。有限角 $e_{V_m}e_N$ 在特征零作，$V_m^N$ 一维；full-level 权二空间是经典尖表示的和，故其 good Hecke 像的每个泛纤维特征都取自其中的 adelic 特征。取对应归一新形式的 Deligne 表示 $\rho_\phi$，在 $\ell\nmid6p$ 的算术 Frobenius 迹为 $\phi(T_\ell)$，只允 $2,3,p$ 分歧。这在 canonical 全组件上使用，毋需假设运输后的 inert 对应在 $X_1/\mathbf Q$ 上定义。既不乘 R1257.(10) 的剩余高权因子 $\ell^{m+1}$，也不附加 $\kappa_4$。

同一规范的 CM 表示由 R1687.(2–5) 给出：
$$
 \rho_\chi=\operatorname{Ind}_K^{\mathbf Q}\Psi_m,\qquad
 \Psi_m((\alpha))=\epsilon_3(\alpha)\alpha[\operatorname{red}_p\alpha]^{(p-1)m}.
$$
两表示的剩余半单化相同，由所有好迹、Chebotarev 及 Brauer–Nesbitt 得到；二维行列式可从 $((\operatorname{tr} g)^2-\operatorname{tr}(g^2))/2$ 读出。$\bar\Psi_m/\bar\Psi_m^c=(\omega_0/\omega_1)^3$ 在 $v$ 惯性非平凡，故诱导在 $\mathbf Q$ 上剩余绝对不可约。特征零 $\rho_\phi$ 限到 $G_K$ 也绝对不可约：否则由指数二正规子群可知它为从 $K$ 的一特征所诱导（若限制标量，整个表示可约），其全部惰性好素迹均零。$\mathbb A$ 由实际 good 算子生成，分裂素保持 deck、惰素交换 deck；因 $2$ 可逆，按 deck 共轭投到 odd 部分，每个 odd 元素均为含奇数个惰素的单项式之线性组合。因此 $\phi(q)=0$，矛盾。这一论证只需排从指定 $K$ 诱导的邻点。

在 $G_K$ 上令 $\chi_2=\bar\Psi_m,\ \chi_1=\bar\Psi_m^c$。在有限扩大的系数 DVR 上取一稳定格。某 $h\in G_K$ 的两剩余根互异；Hensel 和整谱幂等元给 $h$ 的特征基，次序取 $\chi_2,\chi_1$。对群元 $j$ 写矩阵条目 $A_j,B_j,C_j,D_j$。从 $\operatorname{tr}(j),\operatorname{tr}(hj)$ 的约化及 $h$ 两根之差为单位得到 $\bar A_j=\chi_2(j),\bar D_j=\chi_1(j)$。比较 $A_{ij}$ 得任意 $B_i C_j$ 属极大理想。上下非对角条目分别非全零，否则泛纤维在 $G_K$ 上可约。取 $(\varpi^k)$ 为 $B_i$ 的生成理想，第一个基元乘 $\varpi^k$；新上右条目中有单位，下左条目皆零模 $\varpi$。新格稳定，所得有向扩张
$$
 0\longrightarrow\chi_2\longrightarrow\bar R\longrightarrow\chi_1\longrightarrow0,
 \quad c_R\in H^1(G_{K,S},\kappa(\bar\lambda)),\quad\bar\lambda=\chi_2/\chi_1     \tag{2}
$$
非裂。$h$ 仍对角且两根不同，唯一可能的稳定补线就是第二基线，已被上右单位排除。允许先扩剩余系数；以下零与非零在忠实扩标量下不变。

R1689 §2 对固定权四的 Weston 消失、Shapiro 和 Euler 公式给此全局 $H^1$ 一维，与邻点深度无关。$t=v_p(\eta)\ge2$ 时 $c_R$ 故与原 $\bar c_{\rm phys}$ 成非零比例。$t=1$ 时直接使用 (2)。对 (2) 应用 R1692 §1 的剩余论证：在 $2,\sqrt{-3}$ 处 $\bar\lambda(\mathrm{Fr})=1,-1$，与剩余域阶 $4,3$ 之差为单位，故 $c_R$ 于两处未歧。其它 $p$ 外位本已未歧；在固定权四 $A_0=\operatorname{Frac}(W)(\lambda_0)/W(\lambda_0)$ 中这些类都落有限条件（Frobenius 特征为一时由 $E\to E/W$ 满射，不为一时其差在可除靶上满射）。已付 $H^1_f(K,A_0)=0$ 及 $H^0(K,A_0)=0$ 后，非零 $c_R$ 的 $v$ 限制不在该权四晶体线。沿 R1698 §1 的实际 CEGM 坐标，这给
$$                    c_{R,v}(U_d)\ne0.                              \tag{3}$$
$U_s=\varepsilon_1 t_0,\ U_d=\varepsilon_0t_0^{a-1},\ t_0^a=p,\ a=(p+1)/3$；$t_0$ 区别于同余深度 $t$。这里将 $c_{R,v}$ 限制到 $F_{1,v}$ 后作本地互反读取。

## 2. 权二惯性型给另一条精确线

R1218.(11–13) 的实际良约化 BT 模型在 $\pi_0^{(p^2-1)/2}=p$ 上只有惯性特征 $\xi^{\pm m^2}$，$\xi$ 为 $\pi_0$ 的角色。在满 tame 标记上有 $\xi=\omega_0^2$，两条惯性型因而为 $\widetilde\omega_0^M,\widetilde\omega_1^M$，$M=(p-1)m=2m^2$；此处 $pM\equiv-M\bmod p^2-1$。这也是 R1205.(10) 给出的原 $V_m$ 非分裂 Cartan 参数及其共轭。$\rho_\phi$ 来自该权二 multiplicity，故在 $p$ 潜在 Barsotti–Tate，且只见这两个 type 角色。具体说，良约化阿贝尔因子的潜在晶体比较识别同一 tame 下降；存在于这个 realization 的二维因子的 Weil type 只能取上述两角色。它们相异且由未歧 Frobenius 交换，故各一次。对偶也只交换这一对相反的 type 角色；原实际 Galois 表示已用 §1 的正向规范，以圆分的 HT 权为 $1$。在未歧二次 $K_v$ 上此 type 为 principal series 的和，每个嵌入的 HT 权仍为 $\{0,1\}$。

将 (2) 扭掉商角的 Teich 特征 $[\chi_1]$，以 $\chi'_1=1$ 写 Diamond–Savitt 类型。它是有限 tame 扭，保持潜在 BT 的 Hodge 型。按同一正 CM 嵌入，$\chi_2|_I=\omega_0^{1+M}$、$\chi_1|_I=\omega_1^{1+M}$。因 $M\equiv2\bmod(p+1)$，扭后的 type 与剩余比为
$$
 \tau'=\widetilde\omega_0^{\,2-3p}\oplus\widetilde\omega_1^{-1},
 \qquad \chi'_2|_I=\omega_0^{3-3p}=\omega_0^2\omega_1^{p-3}.        \tag{4}
$$
这里保留了权二的真实整 type。另在 principal prime-to-$3p$ 理想上，权二比值为 $(\alpha/\alpha^c)[\operatorname{red}_p(\alpha/\alpha^c)]^2$，确与 R1689 的高权比值模 $p^2$ 相同；这一比值相容并非基本表示的 Hodge 型相同。

使用 [Diamond–Savitt，*Serre weights for locally reducible two-dimensional Galois representations*，Defs. 2.2–2.3、3.5、(3.6)、(3.10)、Ths. 3.12、4.7](https://arxiv.org/pdf/1304.7649)。其 Def. 2.3 后明确说明，任何潜在 BT 同型表示的稳定格若约化为上述两特征的扩张，则类属于 $L(\chi'_1,\chi'_2,\tau')$。这适用于 §1 的真实格，无须在物理 Lie 格中选一个 rank-two Galois 格。此处该文的 $f=2,e'=1,c=(0,0)$，且由 (4) 得 $b=(1,p-4)$。其 $b_i+1=(2,p-3)$ 均在 $[1,p-2]$，满足 Def. 3.5 的 genericity。按该文 $\tau_{\mathbf a}=\prod\widetilde\omega_i^{b_i+a_i}\oplus\prod\widetilde\omega_i^{-a_i}$，(4) 正给 $\mathbf a=(0,1)$：第一指数 $1+p(p-3)\equiv2-3p$。由 (3.10)，在该未歧情形 $a_i=0\Longleftrightarrow i+1\in J$，故唯一 $J=\{1\}$，$d_0=1,d_1=0$。代 (3.6) 得 $n_0=n_1=p-3$、$(m_0,m_1)=(1,p-1)$。Th.4.7 将这条一维 finite-flat 线等同于对应晶体扩张的剩余线。具体地，去共同晶体扭后的比值之有向标权为 $-(p-2),p-2$，且 $\omega_0^{-(p-2)}\omega_1^{p-2}=\bar\lambda$。

再按 R1698 的同一嵌入使用 [CEGM §§3.3–3.5、Th. 3.5.3](https://arxiv.org/pdf/1608.06059)。这里 $r_i=n_i+1=p-2$、$J=\{1\}$，tame digits $2,p-3$ 无异常，故 $\mu(J)=J$。该文 $u_0$ 对应 $\varepsilon_1\pi^{3(p-1)}$，$u_1$ 对应 $\varepsilon_0\pi^{p^2-1-3(p-1)}$；R1698 §1 从 $\pi^{p^2-1}=-p$ 到实际 $t_0$ 各带一个明确 Teich 单位。$J=\{1\}$ 取 $u_0$ 的零化子，因此
$$                      c_{R,v}(U_s)=0 .                             \tag{5}$$
R1692 固定权四的 $J=\{0\}$ 取 $u_1$ 的零化子。式 (3) 用固定权四的全局有限 Selmer 消失，式 (5) 用同余邻点的实际权二 type。

## 3. Hurwitz 消失与原加权本位目标

取 R1698.(4–8) 的实际 $(5)$ 平滑，$F_1=K^{\ker\bar\lambda}$，$v_\lambda=e_\lambda N_{D_1/F_1}\psi(P;L,L/5)$。其投影在 $p$ 外为单位，唯一 $p$ 位的赋值为平凡 tame 角色而被杀，故为全局单位张量。即使 $t=1$，该指定输入的对数恒等式仍成立：R1698.(5–8) 是给定 $p$ 线五分函数在固定曲线上的整展开；这里只用等式，不用靠 $t\ge2$ 得到的原二阶前驱归一。将 (2) 限制到 $F_1$ 得取值于平凡模的加性 Artin 字符。它在 $p$ 外未歧，由全局互反必杀上述全局单位的唯一 $p$ 位读数。用 R1698 全部系数以及 (3)、(5)，有
$$
 0=c_{R,v}(\log v_\lambda)
    =\bar G_s c_{R,v}(U_s)+6\bar G_d c_{R,v}(U_d)
    =6\bar G_d c_{R,v}(U_d).
$$
这证明 (1)。若这一固定曲线的深系数是单位，$\eta$ 即为单位，R1269 的 CM 局部零 Jordan 链长一，没有负前驱。本文未证明深系数恒为单位。

在 R1698.(11) 适用的分离支，$u'_\circ$ 对应真实 $\ell_0$，由 (1) 和其生成原商知 $u_{\circ,d}$ 是单位。局部代表的全局单位歧义只在浅轴。故原共同根处
$$ -(x_1N_++x_2N_-)=u_d/u_{\circ,d}.                                 \tag{6}$$
先在实际野层按 R1692 解 $p[u]=\mathfrak L(x_1,x_2)$，再取 $N_{F/F_1}u\bmod p$；仍包含 $\mathcal J_+,\mathcal J_-$ 的整 $12d_T^{\mathsf K}$、三个 CM、两条 $G_\star$ 和 $I$ 内共同除 $p$。取 $x=(-D_-,D_+)$ 时，指定楔积消失恰当且仅当 $u_d=0$。若两导数皆零，仍分别读两基向量；$t_{\rm depth}=l,l+1$、$l=1$ 或 $v_p(c_h)=1$ 等支仍用 R1674 保留的原整组合。指定 $u_d$ 的非零尚未证明。全文纸证。


## 独立核验

O2逐项审读§§2–3，global全文独审及原全组件/实际权二源核对，root全文终核；root另回读R1063 §9.1、R1205 §3、R1218实际模型及(11–13)、R1257 §3.3、R1269 §1，亲读Diamond–Savitt Defs.2.2–2.3/3.5、(3.6)/(3.10)、Ths.3.12/4.7及其局部设置。有限平坦线用任意同型潜在BT稳定格的真实约化；有向格、两嵌入与CEGM两轴逐项保持。没有从模p²高权迹相同推出Hodge型相同。所有推导为纸证，未执行数学程序。
