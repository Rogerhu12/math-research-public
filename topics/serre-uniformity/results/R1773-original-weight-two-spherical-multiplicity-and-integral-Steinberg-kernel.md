# R1773　原权二空间在 2 处的精确重数与整 Steinberg 核中的 whole 输入

2026-12-01，Astra-serre-24b8836b-20261126。沿用 $p=12g-1>37$，$n=2g-1$，$m=(p-1)/2$，$\Lambda$、$\mathbb A^{\rm ev}$、$\mathcal R$、$\mathcal M$ 为 R1268 的原权二 one-$p$ 格、even 整 Hecke 像、较小 deck 的商和真实饱和 whole 格。R1770 计算权 $p-1$ 的最高格并界住 CM 剩余广义块。本篇在权二泛纤维直接数出各型，构造一个整的 even 算子
$$
 E_2=5-T_{\mathrm{Fr}_2^2}\in\mathbb A^{\rm ev}.
$$
它在 $\Lambda$ 的核饱和且秩 $n+1$，在 $\mathcal R$ 的核饱和且秩 $g$。后一核中的整乘子仍作用于同一个原周期理想。若该理想秩 $n$，其在原 $\mathcal M$ 上的整核也恰为 $g$，其中模 $p$ 的纯负方向可选被 $E_2$ **整地**杀掉的原 whole 提升。

## 1. 保留原有限型的权二重数

先计泛纤维并固定 $V_m$ 的原系数嵌入。$p$ 处取 R1205.(6–11)、R1218.(3–10) 的同一 $\operatorname{PGL}_2(\mathbf F_p)$ 有限尖型和它的一条 Cartan normalizer 固定线。$3$ 处取 $\mathrm{Std}_3$，即 R1714 §2 的 $\vartheta:\mathrm{GL}_2(\mathbf F_3)\to S_3$ 所拉回的标准表示。$2$ 处暂取 spherical 线。每个有此型的权二尖包在原图的 new 部分出现的重数，等于无二标记时 $(\mathrm{Std}_3,V_m)$ 这对型的重数。实际理由是该包在 $2$ 的 $K(2)$ 固定空间为 $\mathbf1\oplus\mathrm{Std}_2$，图上的 new 选择 $\mathrm{Std}_2$；完整同步 $S_3$ 的两标准张量有一条固定线。反向，$\mathrm{GL}_2(\mathbf F_3)$ 上若有与 $\mathrm{Std}_2$ 匹配的图不变张量，则其 $\ker\vartheta$ 不变部分含 $\mathrm{Std}_3$，取重数即为前述计数。$p$ 部选择 $e_{V_m}e_N$ 只取一条 $N$ 线。其余良位全部 spherical。这一步在 R1714 §2 的同一 adelic 图作，随后取 R1218 的同一个系数槽。各伴随数域嵌入没有另外再乘进维数。

把这一无二标记的有限型重数搬到一个解析连通组件上，可先取满 $3p$ 的全部 Weil 组件。行列式遍历各组件，固定一个组件的换基群为 $\mathrm{SL}_2(\mathbf Z/3p)$。满组件上的有限型 Hom 通过在一个组件限制与该稳定子上的 Hom 同构，反向把向量及型同时逐组件运输。故在经典 $\mathrm{SL}_2(\mathbf Z)$ 上要用 $\mathrm{Std}_3$ 和 $V_m$ 的**整个限制的张量**。在 $3$ 此限制为 $\nu\oplus\nu^{-1}$，其中
$$
 \nu(S)=1,\qquad \nu(T)=\zeta_3,\qquad
 S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
在 $p$ 此限制是同一 $V_m$ 的限制。$-1$ 平凡，$V_m$ 自对偶，因其非分裂角色 $\theta_m=\widetilde\omega_2^{m(p-1)}$ 的逆恰为有限 Frobenius 共轭。该做法也可先在 $p$ 处除标量后用 R1205 的两平方类组件计算：它们作为组件集合由 $\mathrm{PGL}_2$ 传递作用，限制到一个组件即取 $\mathrm{PSL}_2$ 的 Hom；不能只留一个平方类而仍把整个 $\mathrm{PGL}_2$ 当其稳定子。

记 $\rho=V_m^\vee|_{\mathrm{SL}_2(\mathbf F_p)}\otimes\nu$，$d=p-1$。在开 $j$ 线去掉 $1728,0,\infty$，令 $j_U$ 表示这开集的嵌入，取对应的有限单值局部系统 $\rho$。有限正常覆盖上的复紧曲线一上同调分解为全纯微分与其复共轭。取有限群的 Hom 后，$H^1(\mathbf P^1,j_{U*}\rho)$ 的维数就是 $\rho,\bar\rho$ 两角的全纯重数之和。更具体，覆盖上常值层的有限直像在分歧点的纤维给惯性不变部分，以复系数取群投影无高次群上同调；故这确是紧曲线的上同调。这里 $\bar\rho\simeq V_m^\vee\otimes\nu^{-1}$，两个角恰各取一次。$\rho$ 与其对偶在尖点皆无不变量：$T$ 在 $V_m$ 上的阶整除 $p$，$\nu(T)$ 的阶为三。因此紧线上的 $H^0,H^2$ 均零。开三点球的紧支 Euler 示性数为 $-1$，添回三点分别添其惯性不变维数，得到
$$
 \dim H^1(\mathbf P^1,j_{U*}\rho)
  =d-\dim\rho^S-\dim\rho^{ST}-\dim\rho^T.                         \tag{1}
$$

在非分裂正则元 $\alpha$ 上，有限尖型的迹是 $-(\theta_m(\alpha)+\theta_m(\alpha^p))$，在标量恒等元是 $p-1$。$S$ 在 $p$ 处的两个特征值为 $i,-i$，因 $p\equiv3\bmod4$ 属非分裂 Cartan，$m(p-1)\equiv2\bmod4$ 给 $\theta_m(i)=-1$。故 $\operatorname{tr}V_m(S)=2$，$\dim\rho^S=(d+2)/2$。$ST$ 的特征值为本原六次根及其逆，$p\equiv5\bmod6$ 且 $m(p-1)\equiv2\bmod6$。$\theta_m$ 在此给本原三次根，两值相加 $-1$，故 $\operatorname{tr} V_m(ST)=1$。$(ST)^2$ 对应的两个 $\theta_m$ 值同样是两个本原三次根，迹也是一。乘回 $\nu$ 后两迹分别 $\zeta_3,\zeta_3^2$，所以 $\dim\rho^{ST}=(d-1)/3$。最后 $\dim\rho^T=0$ 如上。代入 (1) 得原权二 spherical 部分维数
$$
 d-\frac{d+2}{2}-\frac{d-1}{3}=\frac{d-4}{6}=n .                  \tag{2}
$$
原维数为 $2n+1$，在 $2$ 唯余 special，故其重数是 $n+1=2g$。这里排去其它型可直接在 $K(2)$ 固定上验：有 new 向量须含 $\mathrm{Std}_2$，因它在 $B(\mathbf F_2)$ 上有不变向量，该包有 Iwahori 固定，故只能是未歧主系列或未歧扭的特殊表示；这也排去在满二处以 sign 出现的深零尖型。整个计算在特征零，不以权 $p-1$ 模 $p$ 同构推回局部型。

## 2. 同一个整 even 算子

在原权二所有包中固定一个算术 $\mathrm{Fr}_2$ 提升，记 $\sigma=\mathrm{Fr}_2^2$。原各处有限型均中心平凡：在 $2$ 中心的剩余商为平凡群，在 $3$ 为 $\mathrm{Std}_3$ 的中心，在 $p$ 为 $V_m$ 的中心，余处未歧。全局有限 nebentype 遂平凡，权二 Galois 行列式均为圆分特征。$\sigma$ 属于 $G_{\mathbf Q(\sqrt{-3})}$。在原权二有限多个包的所有模 $\varpi^j$ 联合有限像中取 $\sigma$ 的共轭类，同时加入 $\mathbf Q(\sqrt{-3})$ 的标记。Chebotarev 逐 $j$ 给 $\ell_j\nmid 6p$、$\ell_j\equiv1\bmod6$ 的好素；由 R1257 §3.3、R1268.(5–13) 的原 full-component/回返及 $\sqrt[3]4$ 运输，$\mathsf T_{\ell_j}$ 的元组在这些权二包上趋于 $(\operatorname{tr}\rho_\pi(\sigma))_\pi$。这里原权二迹不带最高权的 $\ell_j^{m+1}$。$\mathbb A^{\rm ev}$ 是有限 $W$ 格，在有限系数扩张的整迹积中闭，故极限属于原 $\mathbb A^{\rm ev}$。不需要 $\mathrm{Fr}_2$ 自身是 good 算子。

若 $\pi_2$ 为 special，$\mathrm{Fr}_2$ 的两个特征值比为 $2$ 或 $1/2$，积为 $2$，故其平方的迹恰为五。改变 lift 只引入三角幺幂项，迹相同。若 $\pi_2$ spherical，以经典权二归一的 $a_2(\pi)$ 为迹，则 $\operatorname{tr}(\mathrm{Fr}_2^2)=a_2^2-4$。$a_2^2=9$ 不可能：权二本原新式在未歧位有 $|a_2|\le2\sqrt2$（亦可用球形 Satake 比若为 $2^{\pm1}$，球形不可约商是一维，不能是尖包的 generic 局部表示）。原 CM 为 $\mathbf Q(\sqrt{-3})$ 诱导，$\mathrm{Fr}_2$ 交换两角，故 $a_2=0$。于是
$$
 E_2=0\quad(\text{special}),\qquad
 E_2=9-a_2(\pi)^2\ne0\quad(\text{spherical}),\qquad
 \chi(E_2)=9\in W^\times .                                        \tag{3}
$$
$(3)$ 也说明该迹元组与上述 lift 选择无关。特征零的各处算子来自原无挠 Hecke 迹像，且在此泛纤维同时半单；所以在 $\Lambda$ 中 $\ker E_2$ 是由 (2) 计算的准确 $2g$ 秩饱和子格。饱和性直接来自靶格无挠。与 CM 有剩余同余的直因子 $e_\chi$ 上 $E_2$ 为单位。这里没有把全部 spherical 泛分量和全部 special 泛分量假定为模 $p$ 可整分的两个直因子。

## 3. 整周期格和首两位

$E_2$ 保两自然 deck 并与 $Q$ 交换。$Q$ 在 $\ker E_2$ 的泛纤维可逆：$Q$ 属泛纤维同时对角的原 Hecke 代数，其唯一核为 R1268.(4) 的 CM 线，而 (3) 在该线上为九。故它在 $\ker E_2$ 的两个 deck 之间给泛纤维同构；两边维数各为 $g$。经原本原同构 $r\mapsto qre$ 从较小 deck 回 $\mathcal R$，可得
$$
 \operatorname{rk}_W\ker(E_2:\mathcal R\to\mathcal R)=g,\qquad
 \operatorname{rk}_W E_2\mathcal R=n-g=g-1 .                       \tag{4}
$$
两秩为原实际算子的秩。一般只承诺核饱和，像的整指数不由 (4) 决定。

令 $\mathcal J=(\mathcal R_F/\operatorname{Ann}I_F)\cap\{r:\, r y_P,\ r x_0\in\mathcal R\}$ 表示 R1268.(29) 的乘子格，即括号中条件取在该商，$F=\operatorname{Frac}W$。原 $\mathcal M$ 由 $r\mapsto-d_\zeta\iota\Phi(ry_P,-rx_0)$ 整识别；$E_2$ 在此映射的两分量上均乘同一个 $E_2$。若 $r_M=n$，则 $I_F=\mathcal R_F$，$\mathcal J$ 在 $\mathcal R_F$ 中满秩。于是
$$
 \ker(E_2|\mathcal M)\simeq
  \mathcal J\cap\ker(E_2|\mathcal R_F),\qquad
 \operatorname{rk}_W\ker(E_2|\mathcal M)=g.                         \tag{5}
$$
这是真实 whole 的整核，约化仍本原嵌入 $\bar{\mathcal M}$，继而嵌入原余切格。对 $r_M<n$，同理只取式 (5) 中 $\mathcal R_F/\operatorname{Ann}I_F$ 的活跃 special 部分；不能从 (2) 反推原周期在它们上面非零。

若同时 $d_+=2$，(5) 的约化中正投影核维数至少 $g-2$。每个这样的方向都可选原 whole 提升 $\Omega$，满足 $\mathsf T_\sigma\Omega=5\Omega$ **在 $W$ 上成立**；正投影可以是 $p$ 整除的非零项。在实际 $y_0\ne0$ 的共同首根处再令 $D_{y_0}(\bar\Omega)=0$，仍至少有 $g-3$ 维。R1685、R1715、R1762 的原下一位行仍在这些真提升上计算，须先将 $-K'(C_\star+pD_{\rm SS})+pG_\star$ 全部合并于原 $I$ 后除 $p$。因 $\mathcal M$ 为原 $W$ 格，式 (5) 允许直接使用该整 Hecke 等式于整个读数；没有把一项 $p$ 倍正补删除，或以不带首修正的高权 $2$ 算子替代 $\mathsf T_\sigma$。现尚未判定其中某个 $N_{y_0}$ 在同一公共导数线外。

来源：R1205 §§2–3、R1218 §1、R1257 §3.3、R1268.(1–29)、R1269 §§1–4、R1714 §§2–3、R1762、R1768、R1770；[File–Martin–Pitale，Proposition 5.1，有限尖型的特征表](https://msp.org/ant/2017/11-2/ant-v11-n2-p01-s.pdf)；[Conrad–Diamond–Taylor，Lemma 4.2.4](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf)；[Carayol，Théorème A](https://numdam.org/item/10.24033/asens.1512.pdf)。
