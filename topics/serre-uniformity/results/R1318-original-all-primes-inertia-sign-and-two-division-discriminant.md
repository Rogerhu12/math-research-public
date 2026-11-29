# R1318：全部异常素数的奇分歧包含、二挠判别式下界及退化符号域

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为任一异常素数。令 $\chi$ 为其模 $p$ 非分裂 Cartan 正规化子的二次商号，$K$ 为对应的虚二次域。记 $k$ 为三个非零二挠点置换的符号域，符号恒正时置 $k=\mathbf Q$。则 **$K$ 的全部奇分歧素数都在 $k$ 分歧**，包括 $p\equiv2\bmod3$ 时的野三可能性。

若 $k$ 是异于 $\mathbf Q(i)$ 的二次域且 $K\not\subset M=k(i)$，置 $D=|\operatorname{disc}(k)|$。则对原曲线的全部 $j$ 都有
$$
                    D\gg p^2/(\log p)^4,                            \tag{AS.1}
$$
常数绝对有效。整 $j$ 有 $D\ge2^{-22}p^2$。若 $D<2^{-22}p^2$，则实际满足
$$
 \#\{\ell<p^2/4:\ell\mid\operatorname{den}(j),\
             \ell\equiv1\bmod4,\ \ell\equiv-1\bmod p\}\gg p^2/D,
 \qquad \log\operatorname{den}(j)\gg p^3\log p/D .                 \tag{AS.2}
$$
这里增加的是全部 $p\equiv2\bmod3$ 的这个异域分支。若 $k=\mathbf Q$ 或 $\mathbf Q(i)$，则只能有 $K=\mathbf Q(i)$ 且 $p\equiv11\bmod12$。此时仍保留 R21 的三次差特征。

## 1. 从实际四阶惯性元检测二挠符号

[R1 §1](R1-exact-remaining-image.md) 引 Furio–Lombardo Theorem 1.5，$p>37$ 的原非满像恰为完整非分裂正规化子 $N$；[R5 §§1、3](R5-quadratic-self-twist-and-inertness.md) 给 $K$ 虚且 $p$ 在其中未分歧并惰性。上述两者都不限制 $p\bmod3$。[Furio–Lombardo，作者原文 Theorem 1.5](https://arxiv.org/html/2305.17780v2#S1.Thmtheorem1.5)。

取奇素数 $q\ne p$。若 $E$ 潜在乘法，局部二次扭至 Tate 曲线；其剩余幺幂惯性因 $p\nmid|N|$ 而平凡，原模 $p$ 惯性为标量，所以 $K$ 不分歧。若潜在好，在严格未分歧底上取最小好约化扩张，令 $J$ 是好特殊纤维上的实际有限惯性自同构群。prime-to-$q$ Tate 模在好约化下相容地读取同一 $J$，其作用忠实。$|J|$ 的素因子只可能为二、三；$T_p$ 的模 $p$ 约化核为 pro-$p$，因此 $J$ 在模 $p$ 上仍忠实。此处允许 $q=3$ 时的非平凡野惯性。

若 $K$ 在 $q$ 分歧，则取 $g\in J$ 映到 $N\setminus C$。其行列式为一，因圆分特征在 $q\ne p$ 的惯性上未分歧。由 R1 的外陪集迹零计算和 Cayley–Hamilton，$g^2=-I$ 于 $E[p]$。从而 $g$ 在 $J$ 中恰有四阶。几何自同构 $g^2$ 等于 $[-1]$：可将 $[-1]$ 添入 $J$（它中心且阶二，所得有限群仍无 $p$ 部分），再利用同一忠实约化；也可在奇剩余特征用椭圆自同构的唯一二阶元。这给 $g^2=-I$ 于真实 $T_2E$。若 $g$ 在 $E[2]$ 上为恒等，则在 $T_2E$ 写为 $I+2A$，其平方模四应为 $I$，矛盾。另一方面其平方模二为恒等，故 $g$ 在三个非零二挠点上为换位。于是惯性的符号非平凡，$q$ 在 $k$ 分歧。此推论只用一个实际四阶元；其他惯性中三部分的存在与否均不改变它。结合 $p$ 在 $K$ 未分歧即得奇分歧包含。

特别在任一奇位 $w$，$\chi|_{G_{k_w}}$ 未分歧。若 $K$ 原在此有分歧，$k_w$ 和 $K_q$ 都是奇剩余特征的分歧二次，两个二次特征的温和惯性限制相同，乘积未分歧；若原来未分歧，扩底即得。此论证没有要求 $\mathbf Q(E[2])/k$ 在奇处未分歧。

## 2. 逐一核对短素位机制的全部曲线输入

现令 $k$ 为二次且 $k\ne\mathbf Q(i)$，$K\not\subset M$。则 $M$ 全虚双二次，$\psi=\chi|_{G_M}$ 非平凡且在奇处未分歧。R1312 §2 的普通类群/指定二进符号两种范数构造，只需要这些数域条件。故有 $\psi(\operatorname{Fr}_{\mathfrak l})=-1$ 的奇素位及 $N\mathfrak l\le2^{20}D$，且后继范数理想族中的每个负号奇素位均可同样作局部测试。

对任一这样的 $\mathfrak l$，若 $\ell\nmid D$，两域在 $\ell$ 未分歧，$-1=\chi(\ell)^f$ 迫双二次域中的剩余次数 $f=1$；若 $\ell\mid D$ 且 $\ell\equiv3\bmod4$，则 $\mathbf Q_\ell(i)$ 未分歧二次、$k_w$ 分歧二次，$\chi|_{G_{k_w}}$ 已未分歧，再添 $i$ 的 Frobenius 值为平方，矛盾。故一律 $\ell\equiv1\bmod4$，剩余域为 $\mathbf F_\ell$，尤其 $\ell>3$。选 $G_{M_{\mathfrak l}}$ 内算术 Frobenius 提升 $g$，有 $\chi(g)=-1$，且 $g$ 在 $E[2]$ 上为恒等或三轮换，因为整个局部群在 $G_k$ 中。

若潜在好，R1312 §3 由 $T_2E$ 的有限惯性核和 $g$ 生成的剩余域商剖分，构造了一个保留同一 $g$ 且剩余次数一的好约化扩张。若 $\ell=p$，R15 §6 的前半段给潜在超奇异：其依据是普通的模 $p$ 惯性将含非标量的分裂元素，与非分裂 Cartan 惯性不容；这部分证明不需 $p\equiv1\bmod3$。此处只用超奇异，允许 $j\bmod p=0$。于是好特殊纤维在 $\mathbf F_p$ 上迹为零，三轮换的模二迹为一，故 $g$ 在二挠上必恒等；但这需 $4\mid p+1$，与所选 $p\equiv1\bmod4$ 矛盾。

因此 $\ell\ne p$。潜在好时 $\chi(g)=-1$ 给整数迹 $a$ 为 $p$ 倍数。三轮换给 $a$ 奇，恒等则全二挠有理，给 $a\equiv \ell+1\equiv2\bmod4$。两者皆有 $a\ne0$、$\ell\ge p^2/4$。这里在 $\ell\mid D$ 时仍保留两种偶置换的可能，未使用 R1312 的附加 $2p$ 结论。若潜在乘法，$g$ 的 Tate 半单迹为共同二次号乘 $1+\ell$；外陪集使其模 $p$ 为零。于是该 $\ell$ 是真负一分母且 $\ell\ge2p-1$。

现在 [R1312](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 的整 $j$ 和短负一分母界、[R1314](R1314-original-many-negative-Tate-primes-and-superlinear-discriminant.md) 的同一 Gaussian 整理想/斜率计数、[R1317](R1317-original-quartic-norm-resultant-and-near-quadratic-discriminant.md) 的四次范数直线均已具备其全部实际输入。后两项证明只在 $M$ 的固定二进同余模式与统一局部素位判别上工作，未再使用 $\mathbf Q(E[2])/k$ 的三次导子。故原常数及全部 (AS.1)、(AS.2) 适用。

## 3. 平凡及 Gaussian 二挠符号

若 $k=\mathbf Q$ 或 $\mathbf Q(i)$，二挠符号在全部奇处未分歧，故 $K$ 仅可能在二分歧。虚二次基本判别式遂只能为 $-4,-8$。若 $K=\mathbf Q(\sqrt{-2})$，取 $\ell=5$。它在 $\mathbf Q(i)$ 分裂，在 $K$ 惰性。任一算术 Frobenius 提升都在二挠上作偶置换，且 $\chi(g)=-1$。若潜在好，同一剩余域 $\mathbf F_5$ 的好模型有非零 $p$ 倍迹，与 $2\sqrt5<p$ 矛盾；若潜在乘法，需 $5\equiv-1\bmod p$，同样不可能。所以 $K=\mathbf Q(i)$，由 $p$ 惰性有 $p\equiv3\bmod4$。若还 $p\equiv1\bmod3$，R1271 给完整 $S_3$，排平凡符号；其二挠域上三次导子为一或仅在二惰性时为二，而 $\mathbf Q(i)$ 类数一、二分歧，亦排该符号。故余 $p\equiv11\bmod12$。

在后者 R21 (1.4) 只给可变 Gaussian 四次扭后尚有反圆分三次差特征，不能将 R40 对 $p\equiv7\bmod12$ 的补支移植至此。对 $k=K$ 及实 $k=\mathbf Q(\sqrt s)$ 的镜像 $K=\mathbf Q(\sqrt{-s})$，限制 $\chi|_{G_M}$ 平凡，本文没有从短范数族推出 (AS.1)。内部来源另见 [R15 §6](R15-ramification-splitting-and-cube-numerator.md)、[R21 §1](R21-twelfth-power-signature-and-cm-twists.md) 和 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)。本文未运行数学程序。
