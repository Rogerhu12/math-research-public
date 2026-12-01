# R1659　一个共同辅助素数与原全支撑严格类的完整二导数表示

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。在 $s=4,\ \beta_F=0,\ h_0\in p\mathcal O,\ \mathfrak B_4\ne0$ 的原分支，沿 R1649、R1654、R1656 的同一秩一分支与同一 $\mathfrak a,\Theta,P,S_f,V,D,J,\iota,z$。令 $r_i=3m_i a_i$ 为原 Tate 惯性系数，$b_i=b_{i,z}$，$I=\{i\in B:b_i\ne0\}$、$I_0=B\setminus I$。R1656.9 已给 $\eta-z$ 在 $I$ 上的完整导数项；R1658 还以更高层恢复了在 $\bar W_i$ 有非零 $p$ 主分量时的零指标。下面证明在**所有** $i\in I_0$ 上，用同一个辅助素数 $q\notin N$ 和原满导子的一、二次 Rubin 导数，也能恢复准确的模 $p$ 全域类。即使 $\bar W_i$ 的整个 $p$ 主分量为零，这一表示仍成立。辅助 $q$ 在最终各类上都未分歧。

## 一、选择同一个检测素数

若 $I_0$ 非空，令 $Y_i$ 为 R1654 的严格单素类：在 $p$ 全零，在 $i$ 的惯性为 $r_i i_w$，在其余有限位均有限。当 $b_i=0$，R1654 的秩一公式使此空间维一，且到惯性线单射，故该归一确有唯一有理类。$z$ 及全部 $Y_i$ 在 $H^1(\mathbf Q,V)$ 中独立：依次限到 $i$ 的惯性给各 $Y_i$ 的系数为零，再用 $z_p\ne0$。因 $p\nmid|\Delta|$，限制到 $D$ 后仍独立。$V$ 是简单 $\mathbf F_p[\Delta]$ 模、$\operatorname{End}_\Delta V=\mathbf F_p$；这是满非裂 Cartan 及作用为 Frobenius 的外陪集同时给出的。$G_D$ 在直和 $V^{1+|I_0|}$ 的联合像是 $\Delta$-子模，且为全直和。否则半单性给由此直和到 $V$ 的非零 $\Delta$-映射杀联合像，其坐标必给上述类间的非零 $\mathbf F_p$ 线性关系。

由这些有理 cocycle 和原 $\Delta$ 商切出的联合 Galois 群于是为 $V^{1+|I_0|}\rtimes\Delta$：其像投到 $\Delta$ 上、且包含整个平移部。取一个复共轭反射 $c$、非零 $v\in V^{c=1}$。Chebotarev 应用于元素 $(v,\ldots,v)c$ 的共轭类并避开 $6pN\mathfrak f\mathfrak a$ 以及全部坏素数，得到一个好有理素数 $q$，在 $K$ 惰且 $q\equiv-1\bmod p$。在相应 $D$ 上位，算术 Frobenius 平方读取 $2v$，故 $z_D(\mathrm{Fr}_w)$ 和每个 $(Y_i)_D(\mathrm{Fr}_w)$ 都是非零的同一固定特征线元素。换原分解群只作共同共轭。$q$ 用于原分母以外的满导子操作，不附加 $q\mid Z$ 条件。

在该 $q$ 上应用 R1656 的单导数构造，记为 $K_q$。这里需要的条件仅为 $E$ 在 $q$ 的实际好超奇、$\mathfrak q=(q)$ 在 $D/K$ 全裂及原平滑素于 $\mathfrak q$，已由 $q$ 的选择满足。对 $q$ 的 $\sigma_q$ 可取任一方向；一旦选择便对全 $I_0$ 保持。其奇异惯性是 $\log_{\zeta_{w,q}}\theta_q\,J z_D(\mathrm{Fr}_w)$；$E$ 在 $q$ 不需要 Tate 乘法标记。对 $K_q,Y_i$ 取全局 Weil–Tate 配对。$p$ 处因 $Y_{i,p}=0$ 无贡献；除 $i,q$ 外都有限。在 $q$ 处，$z_D(\mathrm{Fr}_w)$ 和 $(Y_i)_D(\mathrm{Fr}_w)$ 均在同一非零正线，而 $J$ 将这条线同构到负线，故配对非零。于 $i$，$K_q$ 未分歧，因此其真实有理 Tate 商值满足
$$
                         b_{i,K_q}\ne0\qquad(i\in I_0).                 \tag{D1}
$$
这个 $q$ 可以用 $z_q\ne0$ 及 (D1) 直接检验。均用 R1656 的乘积计算：有理 $q$ 在每个 $i$ 的辅助 $p$ 射线域全裂，有理 $i$ 在 $q$ 的辅助 $p$ 射线域也全裂。故可按序枚举上述好素数、只以实际 Robert 值及其幂剩余验这组条件；上一段用抽象 $Y_i$ 是证明该枚举能找到共同见证，不要求先给出这些类的方程或理想主元。若 $I_0$ 为空，原 R1656 的公式已有全部项。

## 二、原完整双导数及其两处奇异值

对 $r=1,\mathfrak q,\mathfrak i,\mathfrak i\mathfrak q$ ($\mathfrak i=(i)$)，用 Rubin §§8.1–8.2 的原 $D(r)=K(E[pr])$、同一个 $\mathfrak a$、原有向代表及
$$
 \eta_1(r)=\Lambda_{E,\mathfrak a,S_f}\bigl(\xi(\Omega/\psi(pr))\bigr).
$$
即在 $K(p\mathfrak f r)$ 的原始 $p\mathfrak f r$ 挠点处取 $\Theta$，再取范数到 $D(r)$：由完整 CRT 在固定 $E[pr]$ 标记下，代表恰是 $(1,y,1)$、$\epsilon(y)=1$，所以满积为 $\prod_{\epsilon(y)=1}\Theta(\xi(\Omega/\psi(pr))+[y]S_f)$，原 $\mathfrak f$ 的全部成分仍保留。由于每个辅助素理想有 $\psi(\mathfrak l)=-\ell\equiv1\bmod p$，该 $pr$ 点的 $p$ 分量恰是 $P$，其余各为相应 $\ell$ 挠生成元。此处全由算术 Artin，不在各个 $i$ 改底导子或单位。

每个 $G_{\mathfrak l}=\operatorname{Gal}(D(\mathfrak l)/D)\simeq k_{\mathfrak l}^\times$ 取一个提升原 $\sigma_\ell$ 的生成元 $\gamma_\ell$；$\Gamma_r=\prod_{\mathfrak l\mid r}G_{\mathfrak l}$。取 Rubin Def.8.3 的 $\mathsf D_{\mathfrak l}=\sum_{h=1}^{|G_{\mathfrak l}|-1}h\,\gamma_\ell^h$、$\mathsf D_r=\prod\mathsf D_{\mathfrak l}$。对模数 $p$ 用 Def.8.7 **整** Hilbert 90 定义 $\kappa(r)\in D^\times/D^{\times p}$：在普适 Euler 系统格里 $(\rho-1)\mathsf D_r x_r$ 可除以 $p$，由其商的实际单位像构造 $\Gamma_r$ 的 cocycle 与 Hilbert 90 原像 $\beta$，取 $\eta_1(r)^{\mathsf D_r}/\beta^p$。换原像只差 $D$ 元的 $p$ 次幂。不能因 $\eta_1(r)^{\mathsf D_r}$ 的剩余幂类 $\Gamma_r$ 不变就直接取一个 $D$ 代表，因为 $D$ 含 $\mu_p$。[Rubin，Def.8.3、Prop.8.4、Def.8.7、Remark 8.8、Def.8.9、Prop.8.10，印 pp.37–42](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=38)。

$\kappa(1)=u_0$。单素时核对和 R1656 的方向：全群阶 $h=\ell^2-1$，其整范数 $\eta_1(\mathfrak l)^{N_\Gamma}=1$，因为 $\mathfrak l$ 在 $D/K$ 全裂。取 $\eta_1(\mathfrak l)=t'/\gamma_\ell t'$。普适关系 $N_\Gamma x_\mathfrak l=(1-\mathrm{Fr}_{\mathfrak l}^{-1})x_1=0$、$(\gamma_\ell-1)\mathsf D_\mathfrak l=h-N_\Gamma$ 给导数 cocycle 在生成元为 $\eta_1(\mathfrak l)^{h/p}$，故可取 $\beta=(t')^{-h/p}$，得 $\kappa(\mathfrak l)=N_\Gamma t'$。先向 R1656 的 $D H$ 取 $t'$ 的范数，正给 R1656 的 $t$。改变辅助 $\ell$ 挠生成元只在该相对循环群内移动它和 $t'$，其全范数不变。因此自然型上的单导数与原 (1656.1–3) 一致。

记 $d_r:S\to D^\times/D^{\times p}$ 为 $a v_0\mapsto a e_\chi\kappa(r)$，$a\in e_\chi\mathbf F_p[C]$。令 $h_r$ 为不同辅助素理想数，以
$$
       J^{h_r}\iota\circ\operatorname{Kum}\bigl((d_r+(-1)^{h_r}c d_r c)/2\bigr)
$$
构造 $G_D\to V$，取其唯一的有理下降，记作 $K_r$。这里 $\operatorname{Kum}$ 在每个 $v\in S$ 上评值得 $\mu_p$，再作 $\iota$；$\chi$ 投影保完整两坐标。$h_1=0$ 时即 $z$，$h=1$ 时为 R1656 真反投影，$h=2$ 取正投影、并保留 $J^2=[-d]$。这个统一尺度使以下递推无额外比例。

Rubin Prop.8.10 给 $\kappa(r)$ 在 $r$ 外所有有限位赋值为 $p$ 的倍数；在 $\mathfrak l\mid r$ 上其赋值是同一 $\kappa(r/\mathfrak l)$ 的未分歧幂剩余对数（该值的赋值已可用 $p$ 次幂去掉）。Def.8.9 以 $(\ell^{1/p})^{1-\gamma_\ell}$ 标记 $\mu_p$，恰等 R1656 的 $\zeta_w$：将全驯域均匀元之比的剩余升 $h/p$ 次，等于在其中间 $p^j$ 次域将均匀元之比升 $p^{j-1}$ 次，具体地，令 $M=p^j,m_0=h/M$，大域均匀元为 $\varpi$，中间域均匀元为 $\pi'$。因 $\pi'/\varpi^{m_0}$ 为单位且驯惯性在剩余域平凡，$\overline{\pi'/\sigma\pi'}=\overline{\varpi/\gamma_\ell\varpi}^{m_0}$。两边升 $M/p$，正是 $h/p$ 的原比；这个 $m_0$ 包括原射线 $\{\pm1\}$ 的全部指数。$\zeta_{gw}=g(\zeta_w)^{\varepsilon_K(g)}$。故 $\mathfrak l$ 处的有限–奇异映射送复共轭特征到其反号，对 $C$ 则等变。在 $r$ 的投影中可直接换成 $r/\mathfrak l$ 的那个投影，再乘一个 $J$。在 $w\mid\ell,\ \tau\in I_w$，遂得准确式
$$
 K_{r,D}(\tau)=\log_{\zeta_w}\bigl(\tau(\ell^{1/p})/\ell^{1/p}\bigr)
                      \,J K_{r/\mathfrak l,D}(\mathrm{Fr}_w).         \tag{D2}
$$
$K_{r/\mathfrak l}$ 在此未分歧。$h_r=2$ 的类在 $\ell$ 的有限部分**不**需为零。$p,r$ 外由虚单位赋值、$E/D$ 好及 $p\nmid|\Delta|$ 的限制与核限制，全部下降为真有限，包括 $2,3,d$ 和任意扭分歧位。

## 三、消掉辅助素数、校准本位及原指定类

对每个 $i\in I_0$，R1656 给 $K_i=c_i z$。其标量直接由真 $q$ 处的两个未分歧 Frobenius 值读取，因为所选 $z_q\ne0$。于是 $L_i=K_{\mathfrak i\mathfrak q}-c_iK_q$ 在 $q$ 的惯性由 (D2) 消去，降为好约化有限条件。$i$ 处由于 $K_q$ 未分歧，(1656.6) 的固定方向给 $L_i$ 的真实惯性
$$
                     (2 b_{i,K_q}/\nu)\,i_w ,
$$
乘原驯参数，且 $b_{i,K_q}\ne0$；$\nu$ 是原 $\phi_*$ 共用的 Weil 乘子、含 Tate 槽次序。此处 $q$ 的 $K_q$ 始终用同一方向，$i$ 的方向对所有涉及它的乘积相同。

在 $p$ 以外只余 $i$ 可奇异，而 $z_i=0$，所以 $L_i$ 与 $z$ 的局部 Weil 配对仅余 $p$ 处；全球互反迫该配对为零。因 $z_p$ 生成自正交有限线，$L_{i,p}$ 必有限。以唯一的 $d_i\in\mathbf F_p$ 使 $L_{i,p}=d_i z_p$。该标量可由实际单位求：$D(\mathfrak i\mathfrak q)/D$ 在 $p$ 未分歧，局部次数素于 $p$，因为 $\psi((p))=-p$ 在两个惰性辅助剩余域中都是有理标量，阶分别除 $i-1,q-1$。故在此上位将 $\kappa(\mathfrak i\mathfrak q)$ 表为真实 $\eta_1(\mathfrak i\mathfrak q)^{\mathsf D_\mathfrak i\mathsf D_\mathfrak q}$ 的幂类时，限制仍单射；单素及 $z$ 也同样运输。换 Hilbert 90 原像不改当地幂类。在同一 $V$、同一 $J,\iota$ 上比较已确定的两条实际局部类即可读取 $d_i$，允许 $d_i=0$。

令
$$
 \boxed{\qquad
     Y_i^{(q)}=\frac{\nu r_i}{2 b_{i,K_q}}\,
                     (K_{\mathfrak i\mathfrak q}-c_i K_q-d_i z).
            \qquad}                                                    \tag{D3}
$$
这是全域严格于 $p$、仅在原 $i$ 奇异的同一 $V$ 类，其惯性恰为 $r_i i_w$。由第1节的唯一性，$Y_i^{(q)}=Y_i$。辅助 $q$ 或其射线生成元会改变中间值，归一以后的全域类相同。于是连同所有 $b(i)=\infty$ 的情形，原分解有完整表示
$$
 \boxed{\qquad
       \eta-z=\frac{\nu}{2}\sum_{i\in I}\frac{r_i}{b_i}K_i+
                    \sum_{i\in I_0}Y_i^{(q)}. \qquad}                 \tag{D4}
$$
只需对照全部原惯性和 $p$ 处严格；差在 R1649 的普通线上又在 $p$ 为零，故全域为零。该等式经 R1654 也给原指定自然类群商的实际导数表示。它保留 R1652 原范数提升门及所有更深的零支，$q$ 的构造确定的是同一个已有 $Z$ 的有理类，不是由 Chebotarev 得到新的分母因子或一个普通 Selmer 维数矛盾。

## root 独立核验

主会话与 o1_theta_resume 分别全文纸核，并亲读 Rubin Def.8.3、Prop.8.4、Def.8.7、Remark 8.8、Def.8.9、Prop.8.10 的原文及证明。联合像的满性用的是原有理类的真实独立、$p\nmid|\Delta|$ 和 $\operatorname{End}_\Delta V=\mathbf F_p$；由实际 cocycle 给到半直积的群同态，包含全平移部后可指定 $(v,\ldots,v)c$，其平方读 $2v$。避有限坏集不影响 Chebotarev。这里仅选辅助素数，未给它任何原分母身份。

原 $pr$ 点的 $p$ 分量由 $\psi(r)\equiv1\bmod p$ 锁为 $P$，每一导子的有向乘积相同。单素在完整阶 $h$ 群内选 $\beta=(t')^{-h/p}$，直接与导数恒等式抵消，给 $\kappa(\mathfrak l)=N_\Gamma t'$。先范数到 $M=p^j$ 子域后同一均匀元比取 $M/p$ 次，正是完整比的 $h/p$ 次，故没有额外 $m_0$ 或二倍因子。普适格的整可除性先造 cocycle 再下降，未以幂类不变冒充实际下降。

有限–奇异映射在复共轭下翻号，故二导数的正投影和 $J^2$ 与一次导数的反投影、再乘 $J$ 精确相容。(D2) 保同一算术 Frobenius、Kummer 驯参数和原 $\iota$。$K_{\mathfrak i\mathfrak q}$ 在辅助 $q$ 的奇异部分由 $K_i=c_i z$ 完全抵消；其可能的有限部分不需删除。在 $i$ 的非零惯性由 (D1) 保证，$z_i=0$ 与全局互反才迫 $p$ 有限。该处读取 $d_i$ 所用额外未歧次数整除两个 $\ell-1$ 的最小公倍数，素于 $p$，所以限制确单射。

(D3) 的归一逐位恢复原 $r_i i_w$，严格普通核为零给唯一性；(D4) 再以同一全部惯性和 $p$ 值识别原指定全域类。$I_0$ 为空、全零及混合分支分别保留。这个表示完成了所声明的导数构造子问题，没有建立原类必须不存在的结论。全文无数学程序。
