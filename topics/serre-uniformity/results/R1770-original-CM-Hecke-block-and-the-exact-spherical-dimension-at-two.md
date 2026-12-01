# R1770　原最高格的 CM 合同分量至多占一半：遗忘二级标记的精确计数

2026-12-01，Astra-serre-24b8836b-20261126。设 $p=12g-1>37$，$n=2g-1$、$m=(p-1)/2$。沿 R1257、1268、1269，$\Lambda$ 为原权二 one-$p$ 格，真实 good-Hecke 像 $\mathbb A$ 在 $\Lambda$ 上是其自身的正则模。原本原 CM 线的特征记为 $\chi$。取模 $p$ 的 $\bar\chi$ 完备直因子 $e_\chi$；写 $\operatorname{rk}_W e_\chi\Lambda=2h+1$。R1269 §4、R1718 §1 的 $h$ 允许为零。本文证明
$$
  2h+1\le n,\qquad h\le g-1,\qquad
  \operatorname{rk}_W(1-e_\chi)\mathcal R=n-h\ge g.                 \tag{1}
$$
右端是同一原 even 商。特别 $v_p(\eta)=1$ 时 R1715 的一个 Eisenstein DVR 不能构成全部 $\mathcal R$。此结论对 $v_p(\eta)$ 不作假设。输入是原 $p-1$ 权图子群格在 $2$ 处的两个不同真局部类型；仅从权二 order 的单生成关系不能得到 (1)。

## 1. 从真正 CM 分量到高权分裂迹块

在一个固定 Weil 组件上记 $\mathcal S$ 为 R1257.(7) 的图子群 new 尖空间的 $p$ 整格，权 $w=p-1$，new 在这里准确指非平凡自然三次 deck 的两个分量。用 R1257.(3–7,10–12) 的同一标记，
$$
 \bar\Lambda\xrightarrow{\sim}\mathscr T\xrightarrow{\mathcal F}\overline{\mathcal S},
 \qquad \mathcal F(T)=12(1-b^3)^{n+1} T
$$
在原椭圆微分框成立。良素 $\ell\equiv1\bmod6$ 上，真实作用成为 $\ell^{m+1}C_\ell$，$C_\ell$ 是此组件的标准权 $w$ 算子。此处不使用任何 $\ell\equiv5\bmod6$ 上未经回返的单个 $C_\ell$。

为说明高权格在此比较中确实整个提升，可先上满六，取 $\omega^w(-\mathrm{cusps})$ 的全部截面。该好约化曲线属一，$\deg\omega=6$、尖十二个，故 $w>2$ 时次数正、$H^1$ 在特殊与一般纤维皆零，整截面对模 $p$ 满射且约化无核损。图群平均与非平凡三轮幂等的分母只含 $2,3$，取其像与约化可交换。这就给上述 $\mathcal S$ 的一个内在整格；可先扩未歧系数容纳全部 tame 标记。

取作用于 $\mathcal S$ 的整代数 $\mathbb T^{\rm spl}$，生成元仅为 $C_\ell,\ell\equiv1\bmod6,\ \ell\ne p$。这是有限无挠的交换代数，特征零由好 Hecke 同时对角化。取对应于
$$
 \bar a_\ell=\bar\ell^{-m-1}\bar\chi(\mathsf T_\ell)
$$
的剩余极大理想。可先作有限系数扩张。Hensel 性给这个完整局部因子的幂等元，作用于 $\mathcal S$ 的像是直和项；其一般纤维维数等于特殊纤维维数。后者**包含** $\mathcal F(e_\chi\bar\Lambda)$：该空间上各 $C_\ell-\bar a_\ell$ 皆幂零，故落同一联合广义特征空间。这里只要这个包含，即使不同的原完整 good characters 在分裂迹上重合也成立。因而只要算出该高权局部因子可来自哪些特征零局部类型，并界其全部重数。

## 2. 真二级标记上的特殊型与分裂迹不相容

满六几何甲板在偶权通过 $S_3\times A_4$，分别来自 $\mathrm{GL}_2(\mathbf F_2)$ 与 $\mathrm{PSL}_2(\mathbf F_3)$。R1257.(9) 的图由 $A_4\to A_4/V_4=C_3\subset S_3$ 给出。图不变且自然纯 mod-two 三轮非平凡，迫使二处分量含 $S_3$ 的标准表示 $\mathrm{Std}$：平凡和 sign 两个角色在三轮上都平凡。与之配对的三处分量在 $V_4$ 上平凡，只取 $C_3$ 的两个非平凡字符 $\nu,\nu^{-1}$。这一叙述在几何固定组件上仅用了行列式一的部分。

设一个特征零高权尖包 $\pi$ 在所取 split 局部因子出现。可放入满六全部 pairing 组件取通常 adelic 特征分解；split 好算子在所选组件等于通常 $C_\ell$，所以与此处重数比较相容。CDT Lemma 4.2.4(1) 在辅助素数 $2$ 上给出精确二择：含 $\mathrm{Std}=\mathrm{sp}_1$ 的局部 $K(2)$ 不变量，若 $\pi_2$ spherical，等于 $\mathbf 1\oplus\mathrm{Std}$；否则 $\pi_2$ 是未分歧扭的特殊表示且其不变量恰为 $\mathrm{Std}$。因为 $\mathbf F_2^\times=1$，没有额外的有限行列式扭。

令 $K=\mathbf Q(\sqrt{-3})$，$w_2$ 是 $2$ 在 $K$ 的唯一上位，剩余次数二。R1687 §2、R1714 §1 的原 $\rho_g=\operatorname{Ind}_K^{\mathbf Q}\Psi_m$ 给实际 $\chi(\mathsf T_\ell)$。由 split 好素上的上式，$\bar\rho_\pi\otimes\bar\epsilon_{\rm cyc}^{\,m+1}$ 与 $\bar\rho_g$ 在 $G_K$ 上有相同的迹，从而特征多项式相同。更明确，对于任一包含 $K$ 的联合有限 Galois 商，在任一落入 $G_K$ 的元素所属有理共轭类内选良 Frobenius，必有 $\ell\equiv1\bmod3$ 且可避 $2,3,p$。这给两条限制之全迹；在奇特征由 $t(\sigma)^2-t(\sigma^2)=2\det(\sigma)$ 亦给全行列式。选同一 $G_{K_{w_2}}$ 算术 Frobenius lift。CM 诱导在 $2$ 未分歧且 $\mathrm{Fr}_2$ 交换两条角，因此 $\mathrm{Fr}_{w_2}$ 作用为标量，其两个非零特征值比为一。

若 $\pi_2$ 特殊，Carayol 定理 A（$\mathbf Q$、权 $w\ge2$、系数素数 $p\ne2$）的局部相容和特殊 Weil–Deligne 参数给 $\mathrm{Fr}_2$ 的两个特征值之比为 $2$ 或 $1/2$。未分歧扭、归一 twist 只共同乘两者。在 $\mathrm{Fr}_{w_2}$ 即为 $4$ 或 $1/4$；即使 inertia 的 unipotent 部在剩余表示消失，这个半单特征多项式仍然如此。特征值是 $p$ 单位，且 $p>3$，故不可能与上述标量的特征多项式相等。这证明此 split 局部因子的**全部特征零包**在 $2$ spherical。不要求 $2$ 本身是 R1268 的良 Hecke 生成元，也不将 $2$ 处的两个模空间先假为整地分裂。

## 3. 同一几何组件上逐重数的遗忘及精确维数

在特征零把全部二标记遗忘，即令 $\mathrm{GL}_2(\mathbf Z_2)$ 取代 $K(2)$，三标记仍满。对每个 spherical $\pi_2$，$\mathbf1\oplus\mathrm{Std}$ 中 $\mathrm{Std}|_{C_3}=\nu\oplus\nu^{-1}$，每个三轮角色重数一。因此原图 new 固定空间从 $\pi_3^{K(3)}$ 取的维数，等于改用二处平凡线后三处 $\nu,\nu^{-1}$ 两重数的和。其余局部和 archimedean 全不改。反向，任何有二处平凡向量的尖包在 $2$ spherical，均恰有上述一份 $\mathrm{Std}$。这同时证明高权原图全空间的 spherical 部分之维数**等于**遗忘二标记后两种三次角色的总维数。

组件计数可以完全在 adelic 双 Weil 组件先进行：二处行列式恒一；三处的行列式 $-1$ 元连同 R1257.(9) 中的同步二级 transposition 交换组件、正规化几何图并互换两种三轮角色。因而原图的两组件分别有相同的 spherical 维数；遗忘二标记后亦由同一三处元交换两组件，$\nu,\nu^{-1}$ 的和保持。将两个总维数同除二即为前述固定组件的等式。允许 $\pi$ 与其 $\chi_{-3}$ 扭包在这一步互换，并未对每个 $\pi$ 声称在单组件上各有两个 full-graph 向量。

在一个 $\Gamma(3)$ 组件上，非平凡几何三次角色尖式的两空间正是
$$
 \eta^8 M_{w-4}(\mathrm{SL}_2(\mathbf Z)),
 \qquad \eta^{16} M_{w-8}(\mathrm{SL}_2(\mathbf Z)).
$$
由 $\eta$ 在 $S,T$ 的变换，$\eta^8$ 的权四字符在 $S$ 为一，在 $T$ 为 $\exp(2\pi i/3)$，即 $A_4/V_4$ 的一个本原字符；平方给另一字符。$\eta^{8j}$ 在上半平面无零。在 $\Gamma(3)$ 的 $q^{1/3}$ 尖参数，两字符的首槽至少为 $1,2$，所以任一对应尖式除 $\eta^{8j}$ 在无穷尖正则，且商为满级一的全纯形式。反向乘后在每个尖为零。由级一整权形式环 $\mathbf C[E_4,E_6]$，权 $p-5=12g-6$、$p-9=12g-10$ 两维分别是 $g,g-1$（后者同余 $2\bmod12$）。故 spherical 总维数正是 $n$。高权图 new 整个维数是 $2n+1$，余下 $n+1$ 维在特征零为 $2$-special。§1 的局部幂等论证使其 $n$ 上界确实界住**整个原 CM 剩余广义块**，包括所有 nilpotent 层；不是只数一条 CM 本征线。随 $e_\chi\mathcal R$ 的秩等于 $h$ 即得 (1)。

## 4. 回到真实周期理想和指定两行

写 $e'=1-e_\chi$，$\mathcal M$ 为 R1268 的真实饱和 whole 格；沿 R1762、1768 的记号 $r_M=\operatorname{rk}_WI$、$d_+=\dim_\kappa(y_P\mathcal R+pI)/pI$。因实际幂等元整地直分，$r_M=n$ 时原 $e'\mathcal M$ 的秩恰为 $n-h$：此时 $\operatorname{Ann}_{\mathcal R}I=0$，在每个泛纤维分量上 $I$ 有满秩。若 $d_+=2$，整个正投影至多两维，故 $e'\bar{\mathcal M}$ 内的纯负剩余方向至少 $n-h-2\ge g-2$ 维；它们全部来自原 whole 的提升。若同时有原非零首根 $y_0$，R1768 的二阶分离及 R1762 的 period 约束仍给整个纯负剩余空间等于 $\ker(L_-,\mathfrak A_{-,y_0})$，其上 $\partial_y\mathfrak A_{-,y_0}$ 非零。限制到 $e'\bar{\mathcal M}$ 后再杀这一导数至少还剩 $g-3$ 个纯负方向。这不是将环境高权特殊型直接选成原 whole 输入，各输入均先经上述 $e'\mathcal M$ 的秩与实际投影核确定。

在这些行上判次位仍须对原整 $\Omega$ 合计 R1715.(11) 的 $-K'(C_\star+pD_{\rm SS})+pG_\star$ 后除 $p$，并同盘比较公共 $\delta D$。本篇排除了以“$\mathcal R$ 全部为原 CM 的单个 DVR”承载 $d_+=2$ 的设想；(1) 不排除周期集中在部分因子，也未证明上述 $g-3$ 条实际测试中的某个 $N_{y_0}$ 必非零。其它因子的模 $p$ 纯负输入有无独立纯负模 $p^2$ 提升，仍由其实际 Smith 指数决定。

来源：R1257.(7,9–12)、R1268.(3,10,18–32)、R1269 §4、R1687 §2、R1714 §§1–3、R1715 §§1–3、R1718 §1、R1762 §§1–3、R1768 的实际负支分离。[Conrad–Diamond–Taylor, §4.2，特别 Lemma 4.2.4(1)](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf)；[Carayol, *Sur les représentations l-adiques associées aux formes modulaires de Hilbert*, introduction §§0.3–0.7, Théorème A](https://numdam.org/item/10.24033/asens.1512.pdf)。