# R1390　惰性素位的整平方迹恢复固定目标的二同源中心

**状态：已证明的固定目标必要条件；原大指标及绝对统一性排除仍 OPEN。**

2026-11-29。沿用 R1388–1389，以 $L=\mathbf Q(\sqrt3,\sqrt d)$、$F=\mathbf Q(\sqrt d)$，$\sigma$ 为 $L/F$ 的非平凡自同构。对每条新 Frey 列、每个充分大 $p$ 仍能出现的固定目标 $E_f/L$，可在其 $L$ 同源类取一条 $E_*/L$，使 $E_*^\sigma$ 在几何上同构于 **$E_*$ 的实际标记二同源邻居**。可先取 R1389 的定向，再以奇同源到此中心，因此两个指定二挠特征都保留。其实际参数满足 $T_*^\sigma=T_*^{-1}$。主论证用原 Frey 在每个 $L/F$ 惰性素位的整平方迹和一个与原指数 $p$ 无关的辅助素数，排掉全部原始同源度不在 $2\mathbf Q^{\times2}$ 的固定目标。

## 1　原模型及所有惰性素位的真端同态

任取一列。$\sigma$ 反转 $\sqrt{3d}$、交换 $c,c'$，故 $\sigma W=-3/W,\ cc'=-3$，给
$$
 T^\sigma=1/T,\qquad T_1^\sigma=1/T_1.
$$
R1389 的有向标记为 $E:y^2=x(x^2+u x+v)$、$T=4v/(u^2-4v)$。按 $(0,0)$ 的二次商有 $u'=-2u,\ v'=u^2-4v$，故 $T'=1/T$。这个非特殊标记在代数闭包上的同构类由 $T$ 决定：此参数给 $u^2/v$，$u\ne0$ 时两模型调尺度 $x\mapsto e x$ 得相同 $u,v$（纵向允许选平方根）；$u=0$ 时两者亦同构。原曲线一处三进普通、一处三进超奇异，因而非 CM，尤其泛模型特殊自同构不介入。R1388 的整模型二次扭不改变 $T$。所以每一行实际有几何二同源 $\mu_r:E_r^\sigma\to E_r$，这里 $E_r$ 指同一全局扭后的实际 Frey。对 $h\in G_L$，$h\mu_r=\pm\mu_r$；对任意 $g\in G_F\setminus G_L$，$\mu_r\,g\mu_r=[\pm2]$，因该复合为非 CM 曲线度四的端同态。

令 $\mathfrak q\nmid 6d$ 为 $F$ 的任一在 $L$ 惰性的不分歧素位，$w$ 其上唯一位，$Q=N_{F/\mathbf Q}\mathfrak q$。$w(W)=-w(W)$，所以 $w(W)=0$，R1388 的两列在 $w$ 对**每个原奇指标**都好。选择一个提升到 $g\in G_F$ 的算术 Frobenius。原二同源在几何好纤维专化，必要时先扩底取模型；在好纤维的 $\mathfrak q$ 次 Frobenius $\mathrm{Fr}_Q:\bar E_r\to\bar E_r^{(Q)}$ 后作 $\overline{\mu}_r$，得到真几何端同态 $\Pi$，度 $2Q$。由 $\mathrm{Fr}_Q\overline\mu_r=(g\overline\mu_r)\mathrm{Fr}_Q$ 和上面的全局复合式，
$$
                  \Pi^2=[\pm2]\,\mathrm{Fr}_{Q^2}.
$$
所有号可随该位改变。好约化时所需 Hom 的惯性作用也可用任一异特征 Tate 模的无分歧作用及忠实性看出。椭圆端同态的迹是整数，行列式为其度。故 $a_w=a_w(E_r)$ 满足
$$
          2(2Q+a_w)\ \text{或}\ 2(2Q-a_w)\quad\text{是整数平方}.       \tag{QC.1}
$$
这个证明保留实际同一 $w$、同一 $[r]R$ 和二同源，包括可能出现的特殊约化 $j$；复合号来自全局非 CM 原模型。相同的二次域端同态计算可参 [Benjamin Smith (2013), *Families of fast elliptic curves from Q-curves*, §3, Proposition 1](https://arxiv.org/pdf/1305.5400#page=6)。

固定 $E=E_f$。若它在任何一个这样的 $\mathfrak q$ 违背 (QC.1)，取这个固定位，$p$ 足大时原曲线好且两个真 Frobenius 迹的模 $p$ 相等迫它们为同一整数。此固定目标即排。由有限性取最大阈值，余下目标在全部所述惰性素位都满足 (QC.1)。

## 2　固定目标的几何同源及确切外陪集运算

先证 $E^\sigma$ 与 $E$ 几何同源。在任一固定 $w\nmid6d$ 的好位，若实际 $E_r$ 乘性，对固定 $E$ 的有界整数迹与 $\pm(Nw+1)$ 比较，因 $Nw+1>2\sqrt{Nw}$，对充分大 $p$ 不可能。对 $w,\sigma w$ 同时取阈值，因此有需要时该两处都能用原几何二同源所给的等式 $a_w(E_r)^2=a_{\sigma w}(E_r)^2$，同源定义的二次角色只改迹号。如上一节，对每个违反者选一个固定素位，故余下的有限固定目标有 $a_w(E)^2=a_{\sigma w}(E)^2$ 于全部上述位。

取辅助 $\ell$，以 $\rho$ 记 $E$ 的有理 $\ell$ 进 Tate 模，$\rho'$ 为 $E^\sigma$ 的。二者均有圆分行列式，故迹零矩阵空间上的伴随迹 $a_w^2/Nw-1$ 相同。$E$ 非 CM，其 $\ell$ 进像开，代数闭包上的项目 Zariski 闭包为 $\mathrm{PGL}_2$；伴随三维表示不可约。Chebotarev 及 Brauer–Nesbitt 给这两个三维表示的同构。同构规范化伴随 $\mathrm{PGL}_2$ 的 Zariski 闭包，故给它一条代数自同构；特征零代数闭域上的 $\mathrm{PGL}_2$ 只有内自同构（型 $A_1$ 无图自同构）。伴随作用忠实，所以两原二维表示项目共轭，线性表示只差一个连续角色。相同行列式使该角色至多二阶。在其核的至多二次扩张上用 Faltings 同源定理，得 $\operatorname{Hom}_{\bar L}(E^\sigma,E)\ne0$。其秩一，取原始生成元 $\mu$，度 $n$。原始同源核是循环：若两个不变量因子均被某 $\ell$ 整除，核包含全 $E^\sigma[\ell]$，便可分解掉整数乘法。非 CM 且度为 $n^2$ 给 $\mu\,g\mu=[\pm n]$ 于每个 $g\notin G_L$。

现在若 $n/2\notin\mathbf Q^{\times2}$，取一大素数 $\ell\nmid 2n$ 使 $(2n/\ell)=-1$ 且 $\rho_\ell(G_L)=\mathrm{GL}_2(\mathbf F_\ell)$。前者由非平凡二次域的素数分解，后者为固定非 CM 椭圆的 Serre 开像定理及固定数域的大素数圆分满性，排有限个 $\ell$ 即可。$\rho_\ell$ 在本段表示全 $\ell$ 挠。对外陪集 $g$ 定义 $A_g=\mu\circ g$ 在 $E[\ell]$ 上的矩阵，其中 $g$ 先送到 $E^\sigma[\ell]$。Weil 配对和复合式给
$$
 \det A_g=n\,\omega_\ell(g),\qquad A_g^2=\pm n\,\rho_\ell(g^2),\qquad
 A_{gh}=A_g\rho_\ell(h)\quad(h\in G_L).
$$
固定一个外 $g_0$，让 $h$ 取遍 $G_L$，$A_{g_0h}$ 取遍全 $\mathrm{GL}_2(\mathbf F_\ell)$。在 $\mathbf F_\ell^\times$ 中选 $u$ 使 $2(4u-1/n)$ 是非平方（线性函数取遍除一个值外的域，$\ell\ge7$ 足够），取迹一、行列式 $nu$ 的伴随矩阵。因此存在外 $g$ 满足 $\omega_\ell(g)=u$，且无序对
$$
 \{\,2(2u+\operatorname{tr}\rho_\ell(g^2)),\
       2(2u-\operatorname{tr}\rho_\ell(g^2))\,\}
       =\{\,2/n,\ 2(4u-1/n)\,\}                                    \tag{QC.2}
$$
两者皆非平方，第一项因 $(2n/\ell)=-1$。不需要 $g$ 的复合号恒定。

取 $F$ 的有限 Galois 扩张含 $L$、$E[\ell]$ 与 $(E^\sigma)[\ell]$ 的坐标及 $\mu$ 的定义域的正规闭包，并含 $\mu_\ell$。其外元素决定 (QC.2)；共轭时可改变所选上位，$\sigma$ 只把对应的 $E$ 换成相差二次迹号的同源曲线，无序对不变。亦可直接在指定共轭类的上位取指定代表。Chebotarev 给避开 $6d\ell n$ 及所有坏位的 $\mathfrak q$，在 $L/F$ 惰性，$N\mathfrak q\equiv u\bmod\ell$，而其上唯一 $w$ 的算术 Frobenius 为该外元素的平方。于是 (QC.2) 与 (QC.1) 的整数平方模 $\ell$ 矛盾。故
$$
                              n=2m^2.                                \tag{QC.3}
$$
这里的见证 $\ell,\mathfrak q$ 均只随固定目标，无需把 $n/2$ 的模**原** $p$ 平方视为有理平方。

## 3　实际中心边、原二挠方向和二进以外的单位

改取上述原始同源的对偶 $\alpha:E\to E^\sigma$。$\ker\alpha$ 在 $G_L$ 下稳定，因为所有共轭的 $\alpha$ 仅差正负。在每个整除 $n$ 的阶数，其唯一子群也在 $L$ 上定义。若 $4\mid n$，其四阶循环子群在 $E$ 的标记二商上给一个与对偶核不同的有理二阶子群：否则其全逆像中的该四阶子群被 $[2]$ 杀掉。R1389 已证明邻居只有唯一非零有理二挠，矛盾。因此 (QC.3) 中 $m$ 奇。

令 $H_m\subset H_{2m}\subset\ker\alpha$ 为相应唯一子群。两个 $L$ 上商 $E_*=E/H_m,\ E_{**}=E/H_{2m}$ 间有真实度二同源。分解 $\alpha$ 为度 $m,2,m$ 的三段。末段对偶的核，是 $\ker\hat\alpha$ 在 $E^\sigma$ 内的唯一 $m$ 阶子群，恰为 $\sigma H_m$（$\alpha^\sigma=\pm\hat\alpha$）。故 $E_{**}$ 几何同构 $E_*^\sigma$，可允许 $L$ 上二次扭。奇数 $m$ 的首段不改变全部二挠 Galois 模，且还诱导了各自标记二商间的奇同源，故 R1389 确定的两个有向二挠特征都保留。唯一有理非零二挠在上述几何同构下也匹配：非 CM 的所有同构在 Galois 作用下只差正负，正负在二挠上相同。$m$ 属于有限固定目标的有限整数集，故大 $p$ 避开它，换中心代表仍是原模 $p$ 表示。

据此可在该代表上同时要求
$$
 T_*^\sigma=1/T_*,\qquad T_*\in\mathcal O_{L,S}^\times,\qquad
 T_*/T_1,\ (1+T_*)/(1+T_1)\in L^{\times2}.                         \tag{QC.4}
$$
后两平方类可用 R1389 固定 $S$-单位 $\kappa$ 代表。注意 $3$ 在 $F$ 分裂，而其上的每个 $L$ 位均为 $\sigma$ 所固定，故 $w(T_*)=-w(T_*)=0$。原 $S$ 外已为单位，所以 $T_*$ 的非零有限赋值只能在 $2$。这进一步约束 R1389 的有向单位方程。$T_1$ 本身满足 (QC.4)，未把固定基点的可实现性删去。全文纸面，未运行数学程序。

## 外部定理的准确来源

- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. **15** (1972), 259–331，[作者全文](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf)：固定数域上非 CM 椭圆的开像定理。本文只对每个固定目标取其有限例外集，没有调用待证的统一版本。
- G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. **73** (1983), 349–366，§1(a)–(b)；Erratum, **75** (1984), 381。[原文](https://math.uchicago.edu/~drinfeld/Deligne's_conjecture_Manin_conf/Faltings_argument/Faltings.pdf)：数域上 Tate 模半单性及端同态比较，对两曲线的乘积取交叉块给 Hom 比较。本文在固定至多二次扩张上使用其同源推论。
- Benjamin Smith, *Families of fast elliptic curves from Q-curves* (2013), §3, Proposition 1，[原文](https://arxiv.org/pdf/1305.5400#page=6)：同源与惰性 Frobenius 的复合平方。本文 §1 已为原全实相对二次域、每个实际指标及可变复合号重新完整证明所需整数平方关系。
