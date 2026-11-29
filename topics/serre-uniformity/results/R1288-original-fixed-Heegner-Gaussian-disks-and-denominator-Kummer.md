# R1288：固定 Heegner 二层的原 Gaussian 圆盘、固定分母 Kummer 扩张及零标量的辅助素数排除

日期：2026-11-29。状态：**已证明（中间进展）**。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

假设与 R1287 同，$p>37$、$p\equiv1\bmod3$、$d\in\{11,19,43,67,163\}$，$F,A,H$、有序交比 $x_F,x_A$、全局唯一标量 $c$ 均取原来的。若 $p\equiv7\bmod12$，固定 $d$ 的全部原候选在 Gaussian 分量上至多占**一个原 Cartan 粗剩余盘**，唯一保留的例外是下面 (GD.3) 的两个明确零读数同时出现且 $b\ne0$。即便在例外中，两种 quartic twist 也只有一种符合原二挠标记。若 $c\ne0$，一个只依赖 $(d,p)$ 的固定秩二 Kummer 扩张约束所有原分母。若 $c=0$，§4 给出另一条真实排除：满足固定分裂条件的小正辅助素数可以排除该标量的整个候选族。

## 1. 固定标记的第一位就是原 Cartan 粗盘

取 R1287 §3 唯一的 $p$ 位及同一换位 $\sigma:x\mapsto1-x$，记 $b=l(x_A)$，$z=\bar x_F$、$z^p=1-z$，$m=(p-1)/2$，$H_m(X)=\sum_{i=0}^m\binom mi^2X^i$。原好超奇异性给 $H_m(z)=0$。在 $x$ 的六种换标中，同一普通自同构的 SS $j$ 若允许这个换位，恰有两个标号值满足 $z^p=1-z$。事实上六个标号构成一个自由 $S_3$ 轨道，Frobenius 把某一标号变为其指定换位当且仅当相应的重标共轭了这一个换位；中心化子阶二。Frobenius 若是恒等则无此种标号。$j=0$ 在本篇的 $p$ 上普通，不能成为原 SS 分量。

令 $x_s$ 为原同一特殊椭圆曲线、同一标记的一个 CM reference 的有序 lift，按模二的 étale 提升运输根；选择与原特殊下降相同的实际有理模型，故 $\sigma x_s=1-x_s$。R1066 §§3–5 给此类真正本地 CM lift 及其惯性正规化子，R1071 §17.1 给同模型微分下其原 source 的 Hasse 梯度。$x_s$ 一般并非全局固定 $A$ 的值。取良好整短模型的三个根 $e_i$，$D_s=e_2-e_1$ 为单位；以下差商以同一特殊微分比较。置 $h=(x_F-x_s)/p\bmod p$，有 $h^p=-h$。R1287 的 $l$ 变化式准确给
$$
 h=z^p\{c b-l(x_s)\},\qquad
 t_* =(-\overline D_s)^m H'_m(z)h.                                \tag{GD.1}
$$
核后一式：在未分歧整底（必要时再开单位的平方根）由 $X=e_1+D_s t$ 把根送到 $0,1,x_s$。原 Hasse 系数在剩余域为 $D_s^m(-1)^mH_m(x_s)$，其中 $(-1)^m$ 来自 $[t^{p-1}](t(t-1)(t-x_s))^m$，$D_s^m$ 是原微分 $dX/(2Y)=D_s^{-1/2}dt/(2y)$ 的权。也可在原短模型及其变形上统一读此多项式模 $p$；系数 $p$ 倍的误差在两个模 $p$ 相同的输入之差中再多一个 $p$。因 $H_m(z)=0$，对 $D_s$ 的变化不贡献一阶项。R1071 (1071.57) 遂给 (GD.1)，并保留 reference 的 $u_*=0$。Legendre 多项式的微分方程 $X(1-X)H_m''+(1-2X)H_m'-H_m/4=0\bmod p$ 保证其根在 $X\ne0,1$ 处单：若函数和值的一阶导同零，则逐次求导（次数 $m<p$）将所有导数迫零。因此 (GD.1) 是真实单位尺度。原 R1066 (1066.22)–(1066.23) 中的粗点由该 fine first lift 读取，在 $j=1728$ 时再商 $t_*$ 的符号。二次扭作用在二挠上为恒等，在原粗模问题由实际未分歧同构运输，亦不额外倍增粗点数。

R1287 (LU.3) 中分母 $\operatorname{Tr}(z^pb)=b-z(b-b^p)$。若 $b\in\mathbf F_p^\times$，它恒非零。若 $b\notin\mathbf F_p$，至多一个标号值 $z=b/(b-b^p)$ 退化。其余每个可行标号都由 (GD.1) 给至多一个原粗点。因此除至多一个 SS $j$ 分量外，每个普通自同构的 SS 分量至多容许两个原粗盘。若 $b=0$，R1287 在每个 $h(z)=0$ 的标号只准一个 fine lift，其余不准；此时无须保留一个额外任意盘。这里 $h(z)$ 为 R1287 的有限对数，和 (GD.1) 的差商分别按自变量辨认。

## 2. Gaussian 分量上的准确粗值

此分量只在 $p\equiv7\bmod12$ 出现。模 $p$ 的三个 Legendre 值为 $-1,2,1/2$；三者全有理，而 $z^p=1-z$，故只能 $z=1/2$。在 $E_a:y^2=X^3+aX$ 上原二层 Frob 为换位，要求 $r^2=-a$ 非平方。由于 $p\equiv3\bmod4$，等价于 $a$ 为平方。这恰留下 R1135 §10 两个真实 quartic twist 中的一个；另一个的全部二挠均在 $\mathbf F_p$，与固定 $H$ 矛盾。取根 $e_1=-r,e_2=r,e_3=0$，该 Gaussian CM reference 的 $x_s$ 在特征零就等于 $1/2$。

置 $q_2=(2^{p-1}-1)/p\bmod p$ 及 $t=(x_F-1/2)/p\bmod p$。用 $\sigma t=-t$ 和 $l(1/2)=-q_2$，(LU.1) 的全部局部读数在此给
$$
 -q_2+2t=c b,\qquad c\operatorname{Tr}b=-2q_2,
 \qquad t=c(b-b^p)/4.                                              \tag{GD.2}
$$
真实 source 为 $(-2r)^mH'_m(1/2)t$；$r^p=-r$、$m$ 奇，故该源属于相应模型的实际有理下降线。若交换 $e_1,e_2$，$D_s$ 与 $t$ 同时变号，原 source 不变。另由准确恒等式
$$
 j(x)-1728=\frac{64(x+1)^2(x-2)^2(2x-1)^2}{x^2(1-x)^2}
$$
得 $\overline{(j(F)-1728)/p^2}=144^2 t^2$；若 $t\ne0$，因 $t^p=-t$，该首项在 $\mathbf F_p$ 为非平方。

* $\operatorname{Tr} b\ne0$ 时 $c$ 和 $t$ 同时唯一。若此时 $q_2=0$，只能 $c=t=0$。
* $\operatorname{Tr}b=0$ 而 $q_2\ne0$ 时整个 Gaussian 分量被排。
* $b=0=q_2$ 时只有 $t=0$，$c$ 由全局决定；$b=0\ne q_2$ 已在上一项排除。
* 余下唯一可容纳多粗值的是
$$
                     b\ne0,\qquad \operatorname{Tr} b=0=q_2.        \tag{GD.3}
$$
此时每个全局标量 $c$ 仍只允许一个 fine 值 $t=cb/2$，全部 $c$ 只在上面已选中的一条实际 twist 线上遍历。

故 (GD.3) 外，R1135 所容许的 Gaussian 非对角共同纤维无法同时由同一 $d,p$ 的两条实际类数一候选实现。这个结论约束的是真实粗剩余盘数；同一粗盘内的两个有理点仍可能不同。R1184 的 $p^3$ 图册以 $j=0$、$p\equiv5\bmod6$ 及指定 $\mu_6$ 项链为前提，与本篇同余类不交；不把它误接为本篇的排点定理。

## 3. 非零 c 的固定 Kummer 扩张

置 $M=H\mathbf Q(A[p])$，含真实 Weil 根 $\mu_p$。$M/\mathbf Q$ 是固定的阶素于 $p$ 的 Galois 扩张。取
$$
 L=M(x_A^{1/p},(1-x_A)^{1/p}),\qquad V=\langle[x_A],[1-x_A]\rangle_{\mathbf F_p}.
$$
R1287 证明两个类在 $H$ 独立，$M/H$ 的范数说明它们在 $M$ 仍独立。换标只作 $S_3$ 的整幂变换并乘 $\pm1$，$p$ 为奇，故 $L/\mathbf Q$ 为 Galois；核 $W=\mathrm{Hom}(V,\mu_p)$ 有阶 $p^2$。商作用为 $V^\vee(1)$。在每个原分母 $\ell$，R1285 给 $\ell\nmid2dp$，故 $M$ 未分歧，两个 CM 量是单位，剩余特征不同于 $p$，故 $L/M$ 也未分歧。所有下述 Frobenius 均在这个固定 $L$ 上取。

若 $c\ne0$，则 (LU.1) 对 $x_F$ 的每个换标在实际分母处仍成立。

* $\ell\equiv-1\bmod p$ 时，$\phi=\operatorname{Frob}_\ell(M/\mathbf Q)$ 在 $H$ 为换位，在 $A[p]$ 是有两个不同特征根 $\pm1$ 的 Tate 矩阵，故 $\phi^2=1$。在所选素位按实际换位重排使 $\phi x=1-x$。三个 cusps 中只有 $\infty$ 由该换位固定，故实际 $x_F$ 有极且 $x_F/(1-x_F)\equiv-1$。这个单位在当地为 $p$ 次幂（主单位可开 $p$ 次方且 $-1=(-1)^p$）。因此 $x_A/(1-x_A)$ 在当地也为 $p$ 次幂。若 $g$ 为 $L$ 上的 Frobenius，则 $g^2\in W^\phi$，其在 $[x_A]-[1-x_A]$ 的值为零。$\phi$ 在 $W$ 上为负换位，因为对 $\mu_p$ 作用 $-1$；$W^\phi$ 恰是探测该反对称向量的一维线，所以 $g^2=1$。亦即在相应剩余度二的 $M$ 位处，整个 $L/M$ 全分裂。固定这样的 $\phi$，可取平方一的提升 $g_0$（其原像的阶为 $2p^2$）。所有提升为 $w g_0$，平方为 $(1+\phi)w$，故这个必要条件精确占 $1/p$。
* $\ell\equiv1\bmod p$ 时，$H$ 上全分裂、$A[p]$ 上 $\phi=sI$，$s=\pm1$ 为一个共同的真实符号。它在 $W$ 上平凡；剩余度 $f=1$ 或 $2$。三个可能 cusps 分别使 $1-x_F$、$x_F$、$-x_F/(1-x_F)$ 有剩余一。故 $g^f\in W$ 在 $[1-x_A]$、$[x_A]$、$[x_A]-[1-x_A]$ 的至少一个上为零。对每个固定 $\phi$ 取阶 $f$ 提升，$w\mapsto fw$ 是双射，含 $s=-1$ 的情形。三条不同核线之并有 $3p-2$ 个元素，这个必要条件精确占 $(3p-2)/p^2$。

上述按每个固定 $M$-Frobenius 计算的比例，取共轭后由 Chebotarev 即为相应条件的相对密度。它只测固定扩张中的允许素数；没有由正的或小的密度排除原分母。$c=0$ 时原同余没有给 CM 单位任何剩余幂条件，不能使用这一筛。

## 4. 零标量的辅助素数排除

若 $c=0$，(LU.1) 给真正的 $U^p+V^p=1$ 于 $H$，$x_F=U^p,1-x_F=V^p$，在每个 $p$ 位三项都是单位。这里的 $H$ 是签名 $(0,3)$ 的非阿贝尔六次域，二处剩余域为 $\mathbf F_4$。例如 Kraus 关于一般数域首情形的 Theorem 2 要求 $p\equiv2\bmod3$ 及 $p$ 上某剩余度一处，本篇两个条件均不满足；其虚二次域准则也不能直接套到 $H$。以下直接利用原曲线的好约化和实际 CM 模 $p$ 同余。

设存在偶数 $k\ge2$ 使 $q=kp+1$ 为在 $H$ 完全分裂的素数，且
$$
                  3^{\varphi(k)}<q<p^2 .                            \tag{GD.4}
$$
对于 $k=2$，$2p+1$ 被三整除，故实际 $k\ge4$ 及 $q>163$。全分裂可由固定 $K$ 的模二射线类群检查：恰当且仅当 $q=a^2+d y^2$ 取整数 $a,y$。事实上分裂主素理想生成元可取 $\pi\equiv1\bmod2\mathcal O_K$，于是 $\pi=a+y\sqrt{-d}$ 且两整数奇偶相异；反向由奇范数及奇偶相异给相同射线条件。$q$ 是素数，$y\ne0$。由 R1285 (HM.2)，一个正分母须大于 $p^2$。故 $F$ 和 $A$ 在 $q$ 都好，其全部二挠有理。

若 $c=0$，在 $H$ 的任一 $q$ 位，$x_F,1-x_F$ 是非零 $p$ 次幂剩余，故是 $\mathbf F_q^\times$ 中的 $k$ 次单位根。因 $q\equiv1\bmod k$，二者可提升为 $\mathbf Q(\zeta_k)$ 中同一 $q$ 位的单位根 $\alpha,\beta$。若 $1-\alpha-\beta\ne0$，其非零整数范数被 $q$ 整除且绝对值至多 $3^{\varphi(k)}$，与 (GD.4) 矛盾。故 $\alpha+\beta=1$。在复平面这两个模一数必须是 $e^{\pm\pi i/3}$，因而 $6\mid k$，且 $j(F)\equiv0\bmod q$。若 $6\nmid k$ 已直接矛盾。

对 $6\mid k$，$q\equiv1\bmod3$，所以该 $j=0$ 约化普通，其 Frobenius 生成的二次域为 $\mathbf Q(\sqrt{-3})$。而 $q$ 分裂于 $K$，$A$ 普通约化的 Frobenius 生成 $K\ne\mathbf Q(\sqrt{-3})$。令 $a_q(F),a_q(A)$ 为真正好模型的整数迹。R1285 给模 $p$ 同余；又两曲线在 $\mathbf F_q$ 具有完整二挠，故两边点数均被四整除，两个迹模四相同。因此 $4p\mid a_q(F)-a_q(A)$，Hasse 及 $q<p^2$ 给两迹相等。相同的 Frobenius 特征多项式必给同一个二次域（素范数排除有理标量），矛盾。于是 **(GD.4) 成立时 $c=0$ 的全部原候选被排除**。

特别地，$4p+1$ 若为全分裂素数便排除 $c=0$；$6p+1$ 或 $10p+1$ 或 $12p+1$ 若为全分裂素数也各自足够，因为本范围自动满足两个数值界。一个具体交叉核验是 $d=43,p=61$，$61\bmod43=18$ 非平方，而 $q=367=6\cdot61+1=18^2+43$ 是素数（试除 $2,3,5,7,11,13,17,19$）。此处的零标量确实被排。本文没有证明 (GD.4) 的辅助素数对每个 $(d,p)$ 存在；也没有由已发表的其它底域 Fermat 结论宣称本 $H$ 上的所有 $p$ 已解。

来源为 [R1066](R1066-original-p-local-disks-and-bounded-CM-representatives.md)、[R1071](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1135](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1184](R1184-original-uniform-cubic-CM-disc-and-Neron-integrality.md)、[R1285](R1285-original-fixed-Heegner-full-symplectic-two-p-model-and-Tate-norm.md)、[R1287](R1287-original-fixed-Legendre-unit-line-and-first-lift.md) 及 [Alain Kraus, *Remarques sur le premier cas du théorème de Fermat sur les corps de nombres*, Acta Arith. 167.2 (2015), Theorem 2 与 Remarque 3，第 136 页](https://www.impan.pl/shop/en/publication/transaction/download/product/83866)。全文未运行数学程序。
