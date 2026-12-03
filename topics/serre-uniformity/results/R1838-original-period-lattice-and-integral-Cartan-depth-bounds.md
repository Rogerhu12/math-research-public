# R1838：真实商域次数下的整周期界与整 j 的全部 Cartan 层深度

设 $E/\mathbf Q$ 无 CM。在任意有限个素数 $\ell>37$ 的集合 $T$ 上，给定整数 $b_\ell\ge1$，使真实 $\rho_{E,\ell^{b_\ell}}$ 的像落入一个非分裂 Cartan 的正规化子。允许取最大深度。令 $P_T=\prod_{\ell\in T}\ell^{b_\ell}$，令 $H_T$ 为这些 Cartan 商二次域的合成，$d_T=[H_T:\mathbf Q]=2^{r_T}$，这里 $r_T$ 是实际商字符张成的 $\mathbf F_2$-空间维数。正规化子在任一级的内外标签都由模 $\ell$ 的标签决定。下文不需要引用实际 $\ell$-进像的完整分类。

## 1. 真实深度乘积的周期界

有
$$
 P_T\ \le\ \sqrt{10^7}\,d_T
 \bigl(\max\{h_F(E),985\}+4\log d_T\bigr),                  \tag{1}
$$
其中稳定 Faltings 高度取下引 Le Fourn 的归一化。因此可在右边将 $h_F(E)$ 换为 $h(j(E))/12+2.38$。所有 $\ell\in T$ 若都为 $1\bmod4$，非空时可以直接取 $d_T=2$，包含非整 $j$。这是 R20 对**同一条原曲线**的商域公式；全同余类则保留真次数 $d_T$。

**所用已刊周期判据。** Le Fourn, *Surjectivity of Galois representations associated with quadratic $\mathbf Q$-curves*, Math. Ann. 365 (2016), 173–214，给的是任一非 CM $E/K$、同域的阿贝尔曲面 $B/K$ 和一个指定的同源 $\psi:B\to E^2$。在每个复嵌入下，若 $d\psi(\Omega_B)$ 包含一个向量 $(\omega_1,\omega_2)$，其中两坐标给出 $\Omega_E$ 的一个整基，则
$\deg\psi\le10^7[K:\mathbf Q]^2(\max\{h_F(E),985\}+4\log[K:\mathbf Q])^2$。
作者公开版 Prop. 4.1 及紧前的 (7) 给此判据与所用高度比较。文章主定理另有 strict $\mathbf Q$-curve 假设；上述独立周期命题适用于一般无 CM 椭圆曲线。[作者正文，页18–19](https://arxiv.org/pdf/1212.4713#page=19)；[期刊记录及 DOI](https://doi.org/10.1007/s00208-015-1269-x)。

**构造同源。** 写 $m_\ell=\ell^{b_\ell}$，$A_\ell$ 为非分裂二次 étale $\mathbf Z/m_\ell$-代数，即未分歧二次 $\mathbf Z_\ell$-代数的模 $m_\ell$ 约化。按标记 $E[m_\ell]$ 是它的自由秩一模。取 $u_\ell\in A_\ell^\times$，使 $\bar u_\ell\notin\mathbf F_\ell$，这是可能的。在 $E^2[P_T]$ 中取各图子群
$$
 G_\ell=\{(x,u_\ell x):x\in E[m_\ell]\},\qquad G=\bigoplus_{\ell\in T}G_\ell .
$$
$G_{H_T}$ 在每个分量上的像在交换的 $A_\ell^\times$ 中，所以 $G$ 定义在 $H_T$。令 $\phi:E^2\to B=E^2/G$ 为商，$\psi\phi=[P_T]$；$G\subseteq E^2[P_T]$ 保证 $\psi$ 也定义在同一域。由 $|G|=P_T^2$ 与 $\deg[P_T]_{E^2}=P_T^4$，得 $\deg\psi=P_T^2$。

**逐嵌入验证。** 固定任一 $H_T\hookrightarrow\mathbf C$。在该嵌入下 $G_\ell$ 为相应共轭 étale 代数及其元素的图；同一论证适用。固定一个有向周期基以辨认 $\Omega_E/m_\ell\Omega_E\simeq E[m_\ell]$，同构用 $\omega\mapsto\omega/m_\ell\bmod\Omega_E$。用此基取行列式。选 $e_\ell$ 对应 $A_\ell$ 的生成元 $1$，则
$$
 \det(x,u_\ell x)=c_\ell N_{A_\ell/(\mathbf Z/m_\ell)}(x/e_\ell),
 \qquad c_\ell=\det(e_\ell,u_\ell e_\ell)\in(\mathbf Z/m_\ell)^\times .
$$
这是因为乘 $x/e_\ell$ 的行列式就是范数。$c_\ell$ 是单位，由 $1,\bar u_\ell$ 在剩余域上线性无关。范数在单位上满射。剩余有限域的范数满；若已模 $\ell^s$ 达到一个指定单位，对 $1+\ell^s z$ 的范数模 $\ell^{s+1}$ 为 $1+\ell^s\operatorname{Tr}(\bar z)$，而剩余域迹满。逐层提升即证。故可取 $x_\ell$ 使上述行列式为一。

将 $(x_\ell,u_\ell x_\ell)$ 两个列的坐标作 CRT，得一个模 $P_T$ 的行列式一矩阵。在用 $\omega\mapsto\omega/P_T$ 统一各分量时，仅多一个已知单位 $P_T/m_\ell$ 或其逆；两列同乘这个单位保持在图中，也可直接在每处以这个统一映射所诱导的基作上述行列式。模 $P_T$ 的矩阵可提升至 $\mathrm{SL}_2(\mathbf Z)$：在任一局部主理想环 $\mathbf Z/\ell^b$ 中，第一列至少有一个单位，两种初等矩阵和它们生成的行交换可作消元；剩下的 $\mathrm{diag}(a,a^{-1})$ 也为初等矩阵之积，例如以 $w(a)=\left(\begin{smallmatrix}0&a\\-a^{-1}&0\end{smallmatrix}\right)=e_{12}(a)e_{21}(-a^{-1})e_{12}(a)$ 写成 $w(a)w(-1)$。用 CRT 将各初等矩阵参数在别的因子置零，然后提升整数参数即得。

因而有一个整周期基 $(\omega_1,\omega_2)$ 使
$(\omega_1/P_T,\omega_2/P_T)\bmod\Omega_E^2\in G$。把复切空间自然经商映射 $d\phi$ 辨认，$\Omega_B$ 正是 $G$ 在切空间中的逆像；$d\psi$ 为乘 $P_T$。故该整基真在 $d\psi(\Omega_B)$ 中。这一核对对**每个**嵌入成立。代入上述周期命题开方，证明 (1)。

同源图法及高度方向亦见 Furio, arXiv:2412.10340v4, §§5.1–5.2。其作者主页将该文列作预印本；上证独立给予 (1) 的整层图、真域次数及全部复嵌入的周期条件。[作者著述列表](https://www.math.u-bordeaux.fr/~lfurio/research.html)。

## 2. 整 $j$ 的变化素数界

设 $p>37$ 在同一条 $E$ 上异常且 $j(E)\in\mathbf Z$。定义
$$
 B_d(p)=30^{d+5}d^{-2d+9/2}p^{6d+5}(\log p)^2,\qquad
 B_*(p)=41993\cdot13^p p^{2p+15/2}(\log p)^2 .
$$
对每个 $d\ge3$ 整除 $(p-1)/2$，可取 $B=\min\{B_d(p),B_*(p)\}$，也总可只取 $B_*(p)$。发布的 Bajolet–Sha, Proc. Amer. Math. Soc. 142 (2014), Thms. 1.1–1.2 给 $h(j(E))<B$。此处用的是原 $X_{\rm ns}^+(p)$ 的有理整点，且非 CM 排除 $j=0$。不依赖随后在某些小素数上有过争议的整点列表。[刊本](https://www.ams.org/journals/proc/2014-142-10/S0002-9939-2014-12100-9/S0002-9939-2014-12100-9.pdf)。

对任一 $T$ 得完全显式的约束
$$
 P_T\le \sqrt{10^7}\,d_T\bigl(\max\{B/12+2.38,985\}+4\log d_T\bigr).       \tag{2}
$$
特别对单素数，$d_T=2$，充分大 $p$ 时同时有
$$
 b_p\le 6d+5\quad(d\ge3,\ d\mid (p-1)/2),\qquad b_p\le(2+o(1))p.          \tag{3}
$$
第一个“充分大”的门槛可取与 $d$ 无关：函数 $C(d)=30^{d+5}d^{-2d+9/2}$ 于正整数 $d\ge3$ 有绝对上界（因 $C(d)\to0$）。由 (2) 可得绝对 $A$，使 $p^{b_p}\le A p^{6d+5}(\log p)^2$。取 $p>A(\log p)^2$，整数性给 (3)。第二个界对 $B_*$ 取对数后除以 $\log p$。于是 $p\equiv1\bmod3$ 时 $b_p\le23$，$p\equiv1\bmod8$ 时 $b_p\le29$，皆指充分大 $p$ 的整 $j$ 异常层。

若 $d\ge3$ 固定，全部 $T=\{\ell>37:\ell\text{ 异常}\}$ 的最高深度之积满足
$$
                    P_T\le p^{6d+5+o_d(1)} .                         \tag{4}
$$
取最大深度时 Serre 开像定理保证集合有限且逐素数深度有限。由 $d_T\le 2^{\omega(P_T)}\ll_\eta P_T^\eta$ 对每个 $\eta>0$ 成立（除有限多个素数外 $2\le \ell^\eta$）。同样 $d_T\log d_T\ll_\eta P_T^{2\eta}$。代入 (2) 并移项先得 $P_T\ll_\eta (B+1)^{1/(1-\eta)}$（取 $\eta<1/2$，另项若超过左边之半则 $P_T$ 已由 $\eta$ 界住）。因 $\eta$ 任意固定，结合固定 $d$ 的 $B_d(p)$ 得 (4)。特别
$$
             \sum_{\substack{\ell\ge p\\\ell\in T}} b_\ell\le6d+5
$$
对所有充分大 $p$ 成立。这里 $p$ 用作真实整点高度上界的来源，其他 $\ell$ 无同余类限制。若所有 $\ell\in T$ 都为 $1\bmod4$，(2) 的域次数为二，连 $p^{o(1)}$ 损失亦可保留为明确的常数乘 $(\log p)^2$。

## 3. 尚未得到的比较

(1) 的一个几何含义是：若能在任一无界整点异常子列证 $h(j)=o(p)$，则由单素数的 $d_T=2$ 已得矛盾。目前 $B_d(p)$ 的最小可用指数为 23。它排除了所列同余子族中无界的真实提升深度，但保留了 $b_p=1$ 的变化素数。它也不把实际外商域的判别式或射影坏支撑压到 $p^{2-\delta}$ 以下。R20 的同商域、R101 的 Baker 高度输入均已登记；此处把它们用于同时变化的完整 Cartan 深度，并明确了周期基的整提升与定义域。
