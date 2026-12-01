# R1714　原权二 good-Hecke 因子的最小变形环与 CM 同余理想等式

沿用 R1705、R1708、R1713 的 $K=\mathbf Q(\sqrt{-3})$、原 $p\equiv11\bmod12,\ p>37$，避开固定权四 Weston 的有限例外。$W$ 始终取 R1268 的有限未歧系数 DVR（已含原剩余特征值），$k=W/p,\ E=\operatorname{Frac}W$，上横线表示剩余。$g$ 为原本原 CM 向量，$\chi$ 为其 actual good-Hecke character，$q=Q_{\mathcal H}$，$\mathbb A_\chi$ 为 R1269 整 order 在 $\bar\chi$ 的完备直因子，$\eta=\mathscr B(g,g)$。令
$$
 \rho=\operatorname{Ind}_K^{\mathbf Q}\Psi_m,\quad
 \lambda_g=\Psi_m/\Psi_m^c,\quad e=p^2-1,\quad
 m=(p-1)/2,\quad M=(p-1)m,\quad
 \tau=\widetilde\omega_0^M\oplus\widetilde\omega_1^M.
$$
$S_p$ 是 R1708.(1)、R1713.(8) 同一严格坐标和物理微分的归一满核导数。证明
$$
 R_{\bar\rho}^{\min,\tau}\ \xrightarrow{\ \sim\ }\ \mathbb A_\chi,\qquad
 \eta W=S_p W,\qquad
 \operatorname{Hom}_W(\ker\chi/(\ker\chi)^2,E/W)
 \simeq H_f^1(K,(E/W)(\lambda_g)).                              \tag{1}
$$
第一项取固定行列式和真权二潜在 BT type，$p$ 外保持原惯性。最后一项依 CM 两角的排序与原诱导格选择；作系数共轭即得 R1713 的 $\lambda_g^\sigma$。这里没有将孤立的本位无穷深 Kummer 坐标充作一个全局权二表示。

## 1. CDT 的全局假设与真实惯性

使用 [Conrad–Diamond–Taylor，*Modularity of certain potentially Barsotti–Tate Galois representations*，§§1.2–1.4、4.1–5.4](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf)。原文的系数素数 $\ell$ 在此是 $p$，允许额外分歧的素数集取空。权二的 $\rho$ 本身由 R1687 的原 ideal theta 给出，故 $\bar\rho$ modular 且 odd；其行列式为圆分乘剩余 nebentype 的唯一素于 $p$ 阶提升（本 CM 的有限中心平凡：$\Psi_m$ 在有理正整数 $n$ 上为 $n\chi_{-3}(n)$，诱导再乘 $\chi_{-3}$）。在 $K_v$ 惯性上 $\bar\lambda_g$ 的阶为 $(p+1)/3$，两残余线相异，$\mathbf Q_p$ 的 Frobenius 交换它们。因此在 $G_{\mathbf Q_p}$ 上绝对不可约，中心化子为标量。令 $L=\mathbf Q(\sqrt{-p})\ne K$。在 $G_{KL}$ 上 $\bar\lambda_g$ 的阶至多损二倍，仍大于一；$G_L$ 又有元素交换两线，故 $\bar\rho|_{G_L}$ 绝对不可约。这逐项给 CDT §1.3 的二次域条件。

在 $3$ 处原 $\Psi_m$ 的 $K$-局部有限惯性恰为导子 $(\sqrt{-3})$ 上的二次单位特征 $\epsilon_3$。$p$ 端有限因子在此未歧，如 R1687、R1705 的主理想定义。$K/\mathbf Q$ 在 $3$ 温和二次分歧，$\mathbf Q_3$ tame 惯性生成元 $z$ 的平方是 $K_3$ 的 tame 生成元，在两 CM 角上均为 $-1$；$z$ 交换两线。故原惯性阶四，特征为一对相反的四次单位根，剩余及特征零完全同型，野惯性平凡。Frobenius 将两特征交换。任一 $\mathbf Q_3$ 一维剩余扭在 tame 商仅可能取 $\pm1$，不能使这两四次特征成为平凡；有野分歧的扭更不能减去 tame conductor 指数二。其余 $q\ne3,p$ 原来已未歧，故 CDT 所要求的（素于 $p$）导子在其 twist 中已最小。$\tau$ 非标量，$\bar\rho|_{I_p}=\omega_0^{1+M}\oplus\omega_1^{1+M}$；R1708 §2 亲用 [Savitt 勘正版 Th.6.23(2)](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf) 给同固定行列式的局部 type 环 $W[[B]]$。这是 CDT §1.2 的 acceptable 情形，并且正好满足该节 strong acceptability 的第二支。可先作忠实扩系数以识别类型，再回同一 $W$。因此 CDT Th.5.4.2 给
$$
 R_{\bar\rho}^{\min,\tau}\simeq \mathbf T_{\emptyset},             \tag{2}
$$
其中 $\mathbf T_{\emptyset}$ 是 §5.1 的有限整 Hecke 像。需要另证它的整像就是物理 $\mathbb A_\chi$；(2) 本身不指定六层图子群。

## 2. 双向比较全部特征零系，每个保留同一图和回返

一方面，取 $\mathbb A_\chi$ 的任一特征零点。R1705 §1 的 canonical 全 Weil 组件、$V_m$ 有限角、R1218 的实际阿贝尔模型给权二 $\pi$ 和 $\rho_\pi$，所有 $(N,6p)=1$ 的读值来自其 adelic good 系。R1705 §2 已核 $p$ 处潜在 BT、两条真 type；R1708 §1 的有限中心阶素于 $p$、与 CM 点同剩余，给行列式等于 $\det\rho$。在 $2,3$ 仍要排除新增的 $p$ 惯性。对 $w\mid2,3$ 限到 $K_w$；在 $3$ 同扭一个延拓原惯性二次字符的局部特征，在 $2$ 不必扭，剩余惯性遂平凡。任一稳定格上惯性像落于主同余 pro-$p$ 群，野部平凡，剩下只可能有 pro-$p$ tame 生成元 $T_0$。若 $T_0\ne1$，取统一元 $\varpi$，写 $T_0=1+\varpi^j C\bmod\varpi^{j+1}$、$\bar C\ne0$。由 $\mathrm{Fr}\,T_0\,\mathrm{Fr}^{-1}=T_0^{Nw}$ 得到 $\overline{\operatorname{Ad}}(\mathrm{Fr})\bar C=Nw\,\bar C$。两角比在 $2$、$3$ 分别为 $1,-1$，而 $Nw=4,3$，皆不在相应的 $1,\bar\lambda_g,\bar\lambda_g^{-1}$ 中。矛盾。所以在 $I_{K_w}$ 上惯性就是原标量。$I_{\mathbf Q_3}$ 余下的陪集交换两条剩余线，其像不能约化为一；故该处整个惯性到剩余像是同构，在 $2$ 亦然。在 $6p$ 外本已未歧。这正是 CDT §1.3 的最小条件，遂有 $\pi\in\mathcal N_\emptyset$。

反向取 $\pi\in\mathcal N_\emptyset$。其比较是在原 full-six、full-$p$ 所有 pairing 组件上作有限群计算。CDT §4.1、Lems.4.2.4、5.1.1 对这样的真权二包同时给以下类型。

* 在 $2$，无分歧的泛性尖表示有 $\pi_2^{K(2)}=1\oplus\operatorname{Std}_{S_3}$。此处 $K(q)$ 指主同余子群。CDT Lem.4.2.4(1) 的特殊表示另一支有非零 monodromy，与真正无分歧的 $\rho_\pi$ 不合。
* 在 $3$，最小性锁的是整个惯性像到剩余的同构，而其阶四素于 $p$；故其两特征确是上述准确四次提升。CDT Lem.4.2.4(3) 给 $\pi_3^{K(3)}=\Theta(\xi)$，$\xi$ 是 $\mathbf F_9^\times$ 的阶四特征（与 $\xi^3$ 同型）。这是二维不可约有限尖型，中心 $\mathbf F_3^\times$ 作用平凡，遂通过 $\mathrm{PGL}_2(\mathbf F_3)=S_4$。在特征零其唯一二维不可约为 $S_4/V_4\simeq S_3$ 的标准表示。原 R575 的图同态 $\vartheta:\mathrm{GL}_2(\mathbf F_3)\twoheadrightarrow S_3$ 的核正是 $Q_8$，即 $V_4$ 的全逆像。商的不同标识仅作 $S_3$ 的内自同构；按原 $\vartheta$ 固定识别。
* 在 $p$，CDT §5.1 的 $\Theta(\widetilde\omega_0^M)$ 就是 R1205 §§2–3、R1218.(3–4) 的非分裂尖型 $V_m$。它在 Cartan normalizer $N$ 上有一维固定线，因为 $m$ 奇；其它位置取 spherical 向量。CDT Lem.5.1.1 此处直接给 type 的出现，不需反用一个猜测的 $p$-adic Langlands 模型。

所以作用于 $2,3$ 的**整个** $\{(\vartheta(g),g)\}$ 的固定线为 $\operatorname{Hom}_{S_3}(\operatorname{Std},\operatorname{Std})$；来自 $2$ 的平凡分量没有这样的线。此计算包括 determinant $-1$ 的图元素：它在两个标准表示上同步作用。只在几何一组件取三循环时，标准表示裂成 $\zeta,\zeta^{-1}$ 两线，对角不变量为相反特征两张量，另一组件以原 $h_0$ 重建。单独的 mod-two 三循环在这整个子空间全无平凡特征；故其像在 R1268 的两个非平凡自然 deck 之和中。整个 full $H_6$ 对每个 $\pi$ 的固定线是一维；在固定几何组件中出现的两个相反特征张量这里只用来判定自然 deck 无平凡成分，不是另计两条 full 固定线。这个判别对每一个 $\pi$ 的真有限型逐个适用，毋须从单条 CM 系的 Fourier 支撑外推给邻点。

R1218.(3–10) 的原 $\iota$ 槽泛纤维为本 $V_m$ 上 $e_N$ 的整个像；R1219–1220 的余切、Lie 函子性及 R1268.(1–3) 给 new 两 deck 的实际 Lie 模型，张到特征零保整个上述空间。具体，清素于 $p$ 分母的 $p e_{V_m}e_N$ 先在原 Jacobian 作 Serre tensor/像，再取原 $p$ 系数槽；在泛纤维 $fi=p$ 可逆，对属于该有限角的真特征线不会杀掉。Lie 与余切在特征零取对偶，原 self-adjoint 的 good correspondence 保同一组 eigenvalues。把该线与实际格（若需先扩系数使线分裂）取饱和交，得到非零本原秩一格；不要求 $e_{V_m}$ 对整个 mixed 模 $p$ 格整。R970/R1063 §9.1、R1257 §3.3 的原 canonical good 算子在 $\pi$ 上给 $t_\ell(\pi)$，inert 支先在全组件作再施 $h_0$ 回返，最后沿 $\sqrt[3]4\in\mathbf Q_p$ 运输。不能在 $t_\ell$ 上另乘 $\ell^{m+1}$ 或三次扭。于是该系的原 $\bar\chi$ 直因子保其读值，并且所有 $\pi\in\mathcal N_\emptyset$ 均出现。

## 3. 同一整迹像

两侧按 §2 投到同一有限乘积 $\prod_{\pi\in\mathcal N_\emptyset}\mathcal O_\pi$（统一取足够大的系数分裂域）。物理侧泛纤维约化见 R1269 §1，$W$ 无挠，故整地注入；CDT 侧本来按 §5.1 定义为整像。由 Hecke 递推及固定行列式，$\mathbb A_\chi$ 是同一 $W$ 上由 $(\ell,6p)=1$ 的素数迹元组生成的子代数：幂等直因子是从有限整原代数投影，故仍由这些投影元生成。CDT 中的 $S_\ell$ 是同一中心的标量，$\ell\ne2,3,p$ 的 $T_\ell$ 就是上述同物理元组。它多允许 $T_2$，因为 $\bar\rho$ 在 $2$ 未歧。这里用整闭而非泛纤维等维处理：选一列好素 $\ell_j\nmid6p$，在全部有限多个 $\rho_\pi\bmod\varpi^j$ 的联合有限商中，Frobenius 的共轭类等于 $\mathrm{Fr}_2$ 的类（Chebotarev）。全部系在 $2$ 未歧，故相应迹元组趋于 CDT 的 $T_2$。前述有限 $W$-子模在乘积内闭，因此 $T_2$ 已在物理像。若 CDT 写作其它素数或中心生成元，也是这同一迹代数。得到 (1) 的第一式，整基环始终是 $W$，分裂系数域只用来比较坐标。不曾根据泛纤维同构自动等同两格。

## 4. 型环的原整切线及全球余切

取 $M_\rho=\operatorname{Ind}W(\Psi_m)$ 的原 CM 整格。其残余绝对不可约，任何同表示的稳定格都位似；选择标准两角基可写出整分解
$$
 \operatorname{ad}^0 M_\rho
   =W(\epsilon_K)\oplus\operatorname{Ind}_{K}^{\mathbf Q}W(\lambda_g).
                                                                    \tag{3}
$$
其中第一项为对角差，复共轭乘 $-1$；其余两角的比互逆。此分解在取全挠后仍直和。

先在 $\mathbf Q_p$ 的原本位。Savitt 的同一固定行列式局部环为 $W[[B]]$，令 $\theta_D$ 表示 CM 点，$B_0=\theta_D(B)\in pW$。映 $B\mapsto B_0+\epsilon,\epsilon^2=0$ 的真切向在剩余 $H^1(\mathbf Q_p,\operatorname{ad}^0\bar\rho)$ 非零：其在 $k[\epsilon]$ 上的两张代表环映射不同，局部剩余绝对不可约使其为两不同的严格变形（亦见 CDT §1.4 的切向单射）。R1708 §2 的整强可除 universal 模型在 $W[\epsilon]$ 的该图作基变，忘 $\epsilon$ 后是同一 tame 域上的潜在晶体扩张。其对角差在 $H_g^1(\mathbf Q_p,E(\epsilon_K))$；$\epsilon_K$ 于 $p$ 为未歧二次，权零且 Frobenius 为 $-1$，其对偶扭一无 $\varphi=1$，故 $H_g=H_f=0$。残余 $H^0(\mathbf Q_p,k(\epsilon_K))=0$，整对角差也零。按 (3) 作 Shapiro，余下的一阶类在 $H^1(K_v,W(\lambda_g))$ 中，过 tame 扩张为 de Rham，因 de Rham 性可下降及 R1708 §2 的 $H_g=H_f$，必在整有限线 $L_f$。由上述剩余非零、Shapiro 整同构及商的本原性，这个类是 $L_f$ 的基。于是局部 type 条件在整切空间**等于**一整条有限线。CDT Lem.1.4.2 前局部条件为 $\operatorname{Hom}_W((B-B_0)/(B-B_0)^2,E/W)$ 的像；各阶双数令 $B=B_0+x\epsilon$，取极限，正好是 (3) 中 $0\oplus H_f^1(K_v,(E/W)(\lambda_g))$。这是按定义的 finite torsion 条件，非简单把某一剩余 type weight 提到一切深度。

在所有 $u\ne p,\infty$，CDT 的局部条件为拡张在惯性上分裂，即未歧 $H^1$ 的像，见 §1.4 和 Lem.1.4.2。对 (3) 的 induced summand，Shapiro 把这条件变成 $K$ 各上位的未歧：在 split/未歧处由惯性分解即得，在 $3$ 可先限到 $K_w$ 再用指数二素于 $p$ 的 restriction/inflation。等价地，在惯性上把 induced 系数拆 Mackey 分量逐个作 Shapiro。R1713 §1 在这些位已证这正是 $A$ 的有限条件。对 $W(\epsilon_K)\otimes E/W$，全局类限到 $K$ 后是连续加法特征，在全部非本位未歧且在 $v$ 为零。因此给 $K$ 的处处未歧阿贝尔 $p$ 商，$h_K=1$ 使其零；$[K:\mathbf Q]=2$ 又使限制单射。无实处附加 $p$ 条件。CDT Lem.1.4.2 给
$$
 \operatorname{Hom}_W(\mathfrak p/\mathfrak p^2,E/W)
 \simeq H^1_{\emptyset,\tau}(\mathbf Q,\operatorname{ad}^0M_\rho\otimes E/W)
 \simeq H_f^1(K,(E/W)(\lambda_g)),\quad \mathfrak p=\ker\chi .       \tag{4}
$$

## 5. 整单生成与准确理想

R1269 §4 在这个**完整** CM 直因子有 $\overline{\mathbb A_\chi}=k[\bar q]/(\bar q^{\,d})$；此处 $d$ 为零主链长度。$\mathbb A_\chi$ 平坦秩 $d$，故 $1,q,\ldots,q^{d-1}$ 由 Nakayama 为整基，且 $q^d$ 给一条首一整关系 $f(q)=0$，$\mathbb A_\chi=W[X]/(f)$。$\chi(q)=0$ 迫 $f(0)=0$，写 $f=Xg_1$。$\mathfrak p$ 由 $q$ 生成；在 $W[X]$ 消去 $X$ 给 $\operatorname{Ann}(\mathfrak p)=(g_1(q))$，而模 $X^2$ 的关系给 $\mathfrak p/\mathfrak p^2\simeq W/g_1(0)W$。因此
$$
 g_1(0)W=f'(0)W=\chi(\operatorname{Ann}\mathfrak p)=\eta W .      \tag{5}
$$
R1269.(1) 的全代数同余理想在其它直因子上的增广为零，故局部式是同一理想。$d=1$ 时 $f=X$，两侧给单位理想。结合 (4) 及 R1713 的精确 torsion 群（共轭运输），得到 (1) 的理想等式和 R1713.(6) 的满性；同构的标量仍依赖原类和本位本原基的选择。特别
$$
 p\mid\eta\quad\Longleftrightarrow\quad \bar G_{\rm new}=0
 \quad\Longleftrightarrow\quad\bar G_d=0.                          \tag{6}
$$
第一步用 R1708 归一抽槽 $S_p\bmod p=[z^{(p-1)^2}]\wp$；第二步用同文 (10a) 及 $\bar G_s,\bar G_l$ 的真实单位。整个 $p$ 深度由 R1713.(8) 的全部同源和给出。深分离支上的原 R1699/1701 向量仍须经实际整除 $p$、范数和指定 $u_d/u_{\circ,d}$ 读取；(6) 不把该输入变成本位任意本原元。


## 审核记录

冻结原稿 4d3765c83d3f47dde4f1686c3dcd566a4093688a；global 独审 §§1–3 并回读原 full-six/full-p 几何，O2 独审 §§1、4、5，root 全文及 CDT §§1.2–1.4、Lem.4.2.4、5.1.1、Th.5.4.2，Savitt 已核真型和原 R1218/R1257/R1268/R1269 整来源终核。整像相等使用相同 good-trace 元组与有限 W 子模的 p 进闭性；并未由相同泛纤维直接断言整格相等。指定 whole 的深轴非零仍待，O0–O6 全 OPEN。
