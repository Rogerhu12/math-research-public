# 固定八十一正号旋转逆降到十二次域的 Selmer 群及 Tate–Shafarevich 群下界

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。

设原非 CM $E/\mathbf Q$、$p>37,\ p\equiv1\bmod12$；原九挠和模 $p$ 表示落在非裂 Cartan 正规化子并给同一商域 $K$。$H_2=\mathbf Q(E[2])$ 是 $S_3$ 域，其二次子域 $k\ne K$，$B$ 是原二维标准表示。令
$$
 F=KH_2,\quad [F:\mathbf Q]=12,\qquad n=(p+1)/2,\qquad A=\mathrm{Jac}\,X_{\rm ns}(9).
$$
$A$ 是有实乘 $\mathbf Z[\sqrt3]$ 的固定阿贝尔曲面，$g$ 是与它对应的固定水平八十一新形式。$a_p=a_p(g)$ 对这些 $p$ 是两个嵌入共同的有理整数。$F$ 不含原 $p$ 旋转塔；在固定原 $J$ 时，此同余类的 $K$ 由 $J$ 确定，故 $F$ 亦固定。

若 $\ell\mid n$ 且原[两尖](2026-12-06-fixed-level-81-positive-central-zeros-for-every-original-cartan-rotation.md)或其它已付算术输入在 $A$ 中给一个 $D_\chi\otimes B$ 非零 MW 分量，其中 $\chi$ 的阶是非平凡的**纯 $\ell$ 幂**，记 $\ell\in I$。例如在非整 $J$、$p\not\equiv\pm1\bmod9$ 的原分支，$I$ 含 $n$ 的每个素因子；$n$ 为素幂时可用[奇本原第二阶](2026-12-07-a-fixed-wronskian-and-eight-original-supersingular-residues-at-level-81.md)在其准确范围内付唯一素因子。一般的混合阶本原 MW 本身不推出单素幂投影。下文全部 $\ell\mid n$ 都至少为五。

令 $e_B\in\mathbf Z_\ell[S_3]$ 是标准表示的整中心幂等，$S_3=\operatorname{Gal}(F/K)$。对每个 $\ell\in I$ 有实际二择
$$
  \ell\mid a_p\qquad\text{或}\qquad
  \dim_{\mathbf F_\ell} e_B\operatorname{Sel}_{\ell}(A/F)\ge4.       \tag{1}
$$
若 $e_B(A(F)\otimes\mathbf Q)=0$，令 $S=\{\ell\in I:\ell\nmid a_p\}$。则无需假设全 $\Sha$ 有限，
$$
 \prod_{\ell\in S}\ell^4\ \mid\
 \#\Sha(A/F)[n].
 \tag{2}
$$
这里各个 $\ell$ 的阶数来自同一原 $\Sha(A/F)$。两尖全素因子情形还给
$$
        \#\Sha(A/F)[n]\ge
           \left(\frac{\operatorname{rad}(n)}{2\sqrt p}\right)^4      \tag{3}
$$
或低域的 $B$ 部实际已有正秩。特别在所有这些低域 $B$ 部的 $\ell$-Selmer 均为零的子族，异常素数投影在 $[X,2X]$ 中至多 $O(X^{3/4})$；没有 $D_K$、$h(J)$、分子或分母大小的限制。

## 1. 原 $\ell$ 塔的局部与全局控制

对 $\ell\in I,\ \ell\nmid a_p$ 固定见证 $\chi$，令 $L=F H_\chi$。原 $H_\chi/K$ 是循环纯 $\ell$ 幂扩张；它与 $H_2$ 的不交性给 $\operatorname{Gal}(L/K)=\operatorname{Gal}(L/F)\times S_3$。在 $q\ne p$ 有潜乘法时原射影惯性为平凡（Tate 幺幂阶 $p$ 与正规化子阶互素），潜好时惯性阶只含 $2,3$，故 $L/F$ 在 $p$ 外不歧。在 $p$ 原曲线有好超奇二扭，射影惯性全满，$L/F$ 全歧于 $p$ 上各处。真好二扭在 $\mathbf F_p$ 的 Frobenius 迹零，平方 $[-p]$ 在二挠上为恒等；二扭亦不动二挠。$H_2$ 在此未歧且剩余次数至多二，而 $K_p/\mathbf Q_p$ 未歧二次。故 $F_w=\mathbf Q_{p^2}$（表示 $\mathbf Q_p$ 的未歧二次扩张）。

$A$ 在 $p$ 好。对任 $\lambda\mid\ell$，在模 $\lambda$ 上 $p$-Frobenius 特征多项式是 $x^2-a_p x-1$，因 $p\equiv-1\bmod\ell$。$\pm1$ 有根恰当 $\ell\mid a_p$。因而 $\mathbf F_{p^2}$ 上无几何有理非零 $\ell$ 挠；好约化及 $L/F$ 此处全歧给 $A[\ell](L)=0$，并且 $A(F_w)/\ell A(F_w)=0$。最后一点可从素于 $p$ 的乘法在形式群可逆及有限约化群得出。在 $p$ 的局部范数像的指数因而没有 $\ell$ 部，而商已被 $\ell$ 幂扩张次数杀，范数满。

在其余好处，未歧扩张的范数也满。有限域约化上 $N=1+\mathrm{Fr}+\cdots+\mathrm{Fr}^{h-1}$ 是等源：$(\mathrm{Fr}-1)N=\mathrm{Fr}^h-1$ 是等源。对 $\mathrm{Fr}$ 固定点 $P$，几何解 $NQ=P$ 即满足 $\mathrm{Fr}^hQ=Q$。形式群按极大理想次幂过滤，一致的基域均匀元使分次范数成为有限剩余域的迹，后者对每层满射。逐次校正并用完备性得到全范数满；此证明包括剩余特征本身为 $\ell$ 的各处。

唯一固定坏素 $3$ 也无额外排除的 $\ell$。局部参数若单值算子非零，则 $g_3=\mathrm{St}\otimes\nu$。平凡中心迫 $\nu$ 为至多二次，$3$ 处其导子指数至多一，Steinberg 扭的指数至多二，与 $a(g_3)=4$ 矛盾。因此 $A$ 潜好、三处惯性在 $T_2 A$ 上有限。$\mathbf Z_2[T_5]=\mathbf Z_2[\sqrt3]$ 是剩余域 $\mathbf F_2$ 的二次 DVR，$T_2 A$ 在其上自由秩二。有限惯性模其均匀元进入阶六的 $\operatorname{GL}_2(\mathbf F_2)$，核是 pro-$2$；故惯性阶只含 $2,3$。在 $F_w$ 上仍然如此。在除以惯性核的地方绝对群中取一个 Frobenius 提升的闭生成群，它同构于 $\widehat{\mathbf Z}$，故给与惯性阶相同次数的取好扩张 $F_w'/F_w$，其次数素于 $\ell$。与原未歧 $\ell$ 塔合成，在 $F_w'$ 上用已证好约化范数满，再用两有限扩张范数的传递与线性不交，得到 $[F_w':F_w]A(F_w)$ 包含在原范数像。次数素于 $\ell$，故原范数满。无穷处无奇主缺陷。

全局膨胀–限制与 $A[\ell](L)=0$ 给 $H^1(F,A[\ell])\simeq H^1(L,A[\ell])^{\operatorname{Gal}(L/F)}$。原 $A$ 的主极化及地方 Tate 对偶使每处 $H^1(F_w,A)\to H^1(L_v,A)$ 的核与对偶簇的范数亏缺对偶，凡前述地方皆零。因此一个全局不变 $\ell$-Selmer 类下到 $F$ 后仍在各处 Kummer 像内。这证明
$$
 \operatorname{Sel}_{\ell}(A/F)=
 \operatorname{Sel}_{\ell}(A/L)^{\operatorname{Gal}(L/F)}.
 \tag{4}
$$
地方对偶与范数的这一形式也见 [Mazur–Rubin, *Finding large Selmer rank via an arithmetic theory of local constants*, §5](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf)。这里对实际阿贝尔曲面直接给出各处范数证明。

## 2. 四维与同一低域的真群

$e_B$ 因 $\ell\nmid6$ 为整，在 $L$ 上与 $\operatorname{Gal}(L/F)$ 作用交换。真 $D_\chi\otimes B$ 非挠点保证 $e_B A(L)$ 的有理自由格有正的 $\mathbf Q(\sqrt3)$ 秩。原有理格只需在 $\ell$ 局部化取 $e_B$；无须任意不同 Galois 共轭的秩相加。在 $\mathbf Z_\ell[\sqrt3]=\prod_{\lambda\mid\ell}\mathcal O_\lambda$ 的**每个**因子上都有正秩（来自同一个非零数域向量空间），因而 Kummer 后 $e_B\operatorname{Sel}_{\ell}(A/L)$ 的每份模 $\lambda$ 部均非零。有限 $\ell$ 群作用于特征 $\ell$ 的非零向量空间必有不变量，故由 (4) 每个 $\lambda$ 在所述低域中仍非零。$S_3$ 的二维标准表示在剩余特征 $\ell>3$ 绝对不可约，故每份至少有两维剩余域维数。乘剩余次数再加总得至少 $4$，因 $\ell$ 在 $\mathbf Q(\sqrt3)$ 未歧、剩余次数和为二。若低域 $e_B$-有理秩为零，$A[\ell](F)=0$ 已在 $p$ 处证明，故低域的这些类由 Kummer 正合列真进入 $\Sha(A/F)[\ell]$。不同 $\ell$ 的主部直积遂给 (2)。

这两个低域有理包为 $g\otimes B$ 与 $g\otimes B\varepsilon_K$。两者全局根号均是 $\operatorname{sgn}(\operatorname{disc}k)$：在 $3$ 处两个 Artin 表示未歧且固定 $g_3$ 的导子指数四，局部号为正；在其余有限处 $g$ 未歧，局部号为 $\delta_{k,v}(-1)$；实处两份权二离散系仍给正。特别对 $J>1728$ 真实 $k$ 全实，两份低包均正号。结论 (1)–(2) 是实际 Selmer 群与有限 $n$ 挠部分的算术结论；没有从该正号直接推出两个低包中央非零。

## 3. 固定素迹不为零与素数投影

固定 $g$ 的内扭使 $p\equiv1\bmod3$ 时 $a_p\in\mathbf Z$。而且 $a_p\equiv2\bmod3$，故 $\lvert a_p\rvert\ge1$。为完整核此点，取
$$
 G(\tau)=\frac{-E_2(\tau)+4E_2(3\tau)-3E_2(9\tau)}{24}
    =\sum_{3\nmid m}\sigma_1(m)q^m .
$$
这是两个真权二水平三 Eisenstein 差及其三退化之差，常数零、系数整，属于 $M_2(\Gamma_0(9))$。证明 $g\equiv G\bmod(\sqrt3)$ 只需[Sturm 的 Theorem 1](https://doi.org/10.1007/BFb0072985)之界 $2[\mathrm{SL}_2(\mathbf Z):\Gamma_0(81)]/12=18$。两者的三倍指标系数均零。$q=2,5,11,17$ 的素系数因内扭在 $\sqrt3\mathbf Z$。余下素系数 $a_7=2,\ a_{13}=-1$ 可独立从 $C:w^2=-R(y)$ 核验：在 $y\in\mathbf F_q$ 上右侧非零方、非方、零的个数各为 $(1,5,1)$、$(8,5,0)$，各有一、零个无穷点，故 $\#C(\mathbf F_7)=4,\ \#C(\mathbf F_{13})=16$。两个归约多项式与其导数的最后非零 Euclid 余数分别为常数 $2,5$（在七处曲线式次数五、无穷点简单）；两个嵌入因内扭给相同迹。由互素乘法与 $2$ 处 Hecke 递推，$m=1,2,4,5,7,8,10,11,13,14,16,17$ 模 $\sqrt3$ 的系数为 $1,0,1,0,2,0,0,0,2,0,1,0$，恰给 $G$。由此在 $p\equiv1\bmod3$ 有 $a_p\equiv1+p\equiv2\bmod3$。Deligne 界给 $|a_p|\le2\sqrt p$。

在 $I$ 含全部素因子时，$\prod_{\ell\mid n,\,\ell\nmid a_p}\ell\ge\operatorname{rad}(n)/|a_p|$，由此得 (3)。若所有相应低域 Selmer 的 $B$ 部为零，则 $\operatorname{rad}(n)\le2\sqrt p$。在 $X\le p\le2X$ 中这迫 $n/\operatorname{rad}(n)\gg\sqrt X$。因此有 $d^2\mid n,\ d\gg X^{1/4}$（取各素指数的一半向下取整）。逐 $d$ 数 $d^2\mid p+1$ 的整数得 $O(X^{3/4}+\sqrt X)$。更一般，对任意固定 $\eta>0$，$\operatorname{rad}(n)<p^{1-\eta}$ 的素数用同法得 $O_\eta(X^{1-\eta/2}+\sqrt X)$；其余原点须有低域 $B$-正秩或 $\#\Sha(A/F)[n]\gg p^{2-4\eta}$。

本条把可用的正号纯单素幂分量送回次数十二的原域。该域随原 $J$ 变化；未证明其低域秩或 Tate–Shafarevich 群对所有原曲线有统一上界，因而未解决全体原异常素数的绝对上界。