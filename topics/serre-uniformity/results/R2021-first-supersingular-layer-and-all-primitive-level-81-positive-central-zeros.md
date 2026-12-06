# R2021：原超奇第一惯性层与固定81的全部满阶正偶中央零

**已证明。** 具有真好二扭的全部指定原点的满阶六层分量，以及原九同商与二挠条件下固定81分量，均不要求原j非整。中央零的反向非消失仍未证明。

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。

第一部分适用于原非 CM $E/\mathbf Q$、$p>37$、原模 $p$ 像在非裂 Cartan 正规化子中、$J=j(E)$ 满足 $v_p(J)\in3\mathbf Z,\ v_p(J-1728)\in2\mathbf Z$。这容许 $p$ 处的超奇约化为 $0,1728$，也自动包含所有非堆栈原纤维。第二部分再要求 $p\equiv1\bmod12$，原模九非裂正规化子的商与原 $p$ 商同为 $K$，原二挠域是 $S_3$ 域且其二次子域 $k\ne K$。原二邻的标准表示记为 $B$。这些条件不附加原 $J$ 有分母或 $p\not\equiv\pm1\bmod9$。若别的结果已排某个整点，则相应条件性陈述不增加实际整点。

令 $H$ 为原射影 $p$ 域、$C=\operatorname{Gal}(H/K)$。在上述原 $p$ 处有 $|C|=p+1$。对 $C$ 的**每个精确阶 $p+1$ 的角色** $\chi$，第一部分给原有理六次扭 $A_{J,p}(H)$ 的实际 $\chi$ 非挠分量，第二部分给
$$
  (A(\overline{\mathbf Q})\otimes\overline{\mathbf Q})[g,D_\chi\otimes B]\ne0,\qquad
  \operatorname{ord}_{s=1}L(g\otimes D_\chi\otimes B,s)\ge2.
  \tag{1}
$$
这里 $D_\chi=\operatorname{Ind}_K^{\mathbf Q}\chi$，$A=\operatorname{Jac}X_{\rm ns}(9)$，$g$ 为固定水平 $81$ 的两个共轭嵌入中的任一。点都在原 $HH_2$ 中，$H_2=\mathbf Q(E[2])$。原固定八十一[R2018](R2018-fixed-level-81-positive-central-zeros-and-original-discriminant-height-alternative.md)处理分母处的两尖，本条在 $p$ 处使用真正一次形式群商，它看见偶满阶 $p+1$。不据一次项推 $(p+1)/2$ 或任意其他阶皆出现。

## 1. 原相邻曲线的特化深度

在 $p$ 处确可给同 $J$ 的原曲线取真好超奇二扭。取极小整短式 $y^2=x^3+a x+b$。因原曲线潜好，$v_p(J),v_p(J-1728)\ge0$；从 $v_p(J)=3v_p(c_4)-v_p(\Delta)$、$v_p(J-1728)=2v_p(c_6)-v_p(\Delta)$ 得 $6\mid v_p(\Delta)$。若 $v_p(\Delta)\ge12$，则 $v_p(a)\ge4,v_p(b)\ge6$，违背极小性，因为 $p>3$。若 $v_p(\Delta)=6$，有 $v_p(a)\ge2,v_p(b)\ge3$；取 $p$ 二扭并按 $p$ 缩一次坐标，得到判别式为单位的整短式。$v_p(\Delta)=0$ 已经好约化。原势超奇由非裂正规化子给出。所用素于 $p$ 的精细标记可在未歧域取得。于是原点和其标记在严格完备未歧环 $W$ 上。取完整素于 $p$ 的辅助标记排除自同构，源、靶的正规化参数记 $X,Y$，均取自各自的光滑整模曲线。每个核在特殊纤维给同一超奇 $p$ 同源。Katz–Mazur [*Arithmetic Moduli of Elliptic Curves*, Theorems 6.6.1, 13.4.6](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=211) 给次数 $p$ 细同源模空间的正则、有限平坦性及特殊纤维方程 $(X-Y^p)(X^p-Y)=0$。这里可先用定理的一对兼容参数再分别抬到 $W$。由完备 Nakayama 和平坦性，混合特征局部环是 $W[[X,Y]]$ 除以该单方程之抬；为明确，模 $p$ 提升关系到核（平坦性），被其生成的闭理想商与目标在模 $p$ 相同且均无 $p$ 挠，逐次完备给同构。正则性迫整关系为
$$
       (X-Y^p)(X^p-Y)+p\,u(X,Y)=0,\qquad u(0,0)\in W^\times.
       \tag{2}
$$
否则在三维正则环中关系属于极大理想平方。源坐标在 $pW$。若 $v_p(Y)\ge1/p$，第一因子赋值至少一、第二因子赋值为正，与 (2) 矛盾。否则两因子赋值分别为 $p\,v_p(Y),v_p(Y)$，即
$$
                       v_p(Y)=1/(p+1).
                       \tag{3}
$$
换目标光滑参数的线性项为单位、常数在 $pW$，此式保持。六层生源可从完整层退至几何交换子子群。此子群是 $\operatorname{PSL}_2(\mathbf Z)\to C_6$ 的核，二和三阶椭圆稳子在 $C_6$ 中均忠实，故它无椭圆稳子。在 $p>3$ 时二、三阶同样温和，完整六层至该交换子曲线在 $j=0,1728$ 的有效标记商也不分歧。另一处使用的固定九层原假设 $p\equiv1\bmod12$ 则自动避开这两种超奇约化。

原射影像阶除 $2(p+1)$，惯性温和且包含在旋转群（原 $K/\mathbf Q$ 在 $p$ 未歧）。因此 (3) 表明惯性**恰为**阶 $p+1$ 的整个 $C$，它在全部 $p+1$ 条线上单传递。在 $WH$ 中选均匀元 $\varpi$，则 $t\mapsto\overline{t(\varpi)/\varpi}=\vartheta(t)$ 是阶 $p+1$ 的本原角色。靶点参数 $Y_{tL}$ 在 $\mathfrak m/\mathfrak m^2$ 中依 $t$ 按 $\vartheta(t)$ 变化。以下在惯性上所有配套的 $2,9,6$ 精细标记由前述未歧域保存。

设有同一光滑标记曲线到有好约化的阿贝尔簇 $B_0$ 的整态射 $f$，且其在该靶点的切映射非零。选一个 $W$ 上的靶提升 $P_*$，所有 $f(P_{tL})-f(P_*)$ 落入形式群的 $\mathfrak m$ 邻域。其在 $\mathfrak m/\mathfrak m^2$ 的值为同一非零切向量乘 $\vartheta(t)$。令 $\chi$ 约化为 $\vartheta^{-1}$，在 $\mathbf Z[\zeta_{p+1}]$ 给定的 $p$ 位约化，群律第一阶是加法，于是
$$
 \sum_{t\in C} f(P_{tL})\otimes\chi(t)
$$
的形式群第一商是 $(p+1)$ 倍此非零向量。这里先逐整基坐标减 $f(P_*)$，$\sum_t\chi(t)=0$，然后在上述整张量商中求和。没有使用完整形式对数的首项支配。若该形式群在原地方域无 $p$ 挠，就得一真非挠向量，所有本原角色由整系数共轭亦同。

对[原六层有理扭](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md)的 $A_{J,p}$，其到 $A_0:s^2=t^3-1728$ 的解扭域在 $p$ 未歧：两条指定根的赋值分母已分别由 $3,2$ 整除，且单位根的 Kummer 扩张在 $p$ 未歧。由上述交换子层无有效椭圆稳子，从细标记靶到 $A_0$ 的切映射在堆栈 $j$ 也为单位；不把粗 $j$ 自身当成这些点的局部参数。$A_0$ 一维形式群高度一或二且定义于未歧环，非零 $p$ 挠参数赋值分母为 $p-1$ 或 $p^2-1$，均不整除 $p+1$。故这里全部精确阶 $p+1$ 的 $\chi$ 都有真实非挠分量。

## 2. 对原二邻取标准部

记 $Z$ 为 $X_{\rm ns}(9)\times_{X(1)}X(2)$ 的规范化；模二的三个有标签核为 $M_1,M_2,M_3$。在 $Z$ 上取 $f_i(E,\alpha)=(E/M_i,\text{输运的九取向})$，目标为 $C_9=X_{\rm ns}(9)$，再取有理态射
$$
 F_{ij}=[f_i-f_j]:Z\longrightarrow A.
$$
这里的原 $p$ 靶是 $E/L$，其标记由源搬运；再取 $M_i$ 是与直接取 $2p$ 商相同的实际点。$p\equiv1\bmod12$ 时 $0,1728$ 都普通，因此原 $E$ 和所有二邻的超奇纤维都不在这两个值。$f_i$ 在相应点非分歧，因为交换一条二同源与其对偶将其局部变形问题互换，所有二、九标记均有限平展。

原点的几何特殊纤维至少有两个不同的二邻 $j$。这是原 [R1999](../results/R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md) 的二邻判据；一个直接证书也足够。写标准 $\Phi_2(J,Y)=Y^3+aY^2+bY+c$。若所有二邻相同，$J\ne0$ 时 $(a^2-3b)/J=J^3-2976J^2+2533680J-604432125$ 和 $(2a^3-9ab+27c)/J=-2J^5+8928J^4-14243472J^3+9828997650J^2-2774751876000J+176836992750000$ 均为零。两个多项式的整数 Sylvester 行列式绝对值为 $2^9 3^{32}5^8 7^{12}11\cdot13^6$。这只重核旧判据。所选的 $i,j$ 的取向点不同，而且不为双曲共轭，因为 $w_9$ 保 $j$。在亏格二的 $C_9$ 上 Abel 映射在两点的切线相同恰当两点在典范映射上有同像；该映射正是双曲商。这在残余特征 $p>37$ 仍成立（好约化、$C_9/w_9$ 亏格零）。故两条切线独立，$dF_{ij}\ne0$。

$A$ 的好约化 $p$ 形式群在所用原域无 $p$ 挠。确切地，首稿已算 $\mathbf Z[T_5]\subset\mathrm{End}_{\mathbf Q}A,\ T_5^2=3$，两微分嵌入各一次。因 $(3/p)=1$，$\mathbf Z_p[T_5]=\mathbf Z_p\times\mathbf Z_p$ 在好 $p$ 可除群上给整幂等分解。两因子各高二、维一，故各自形式群高度一或二，且都在未歧基上定义。原 $H_2$ 在 $p$ 未歧，$HH_2$ 经未歧扩张的分歧指数正好是 $p+1$，排除两种非零形式 $p$ 挠参数。现在 §1 对 $F_{ij}$ 的首商给 (1) 的本原非挠点。

最后原 $p$ 射影域上的行列式模平方是 $\omega_{p^*}$，即判别式 $p^*=(-1)^{(p-1)/2}p$ 的圆分二次号；它在 $p$ 分歧，与 $\varepsilon_K$ 不同。二面体群的二次特征秩至多二，故 $H$ 中所有二次子域为 $K,\mathbf Q(\sqrt{p^*}),K\mathbf Q(\sqrt{p^*})$，后两者在 $p$ 分歧。$k$ 在 $p$ 未歧且 $k\ne K$，而 $3\nmid |{\rm Gal}(H/\mathbf Q)|$，故 $H$ 与 $S_3$ 原二挠域不交。偶满阶 $\chi$ 的 $D_\chi\otimes B$ 仍绝对不可约。$\mathbf Q(\zeta_{p+1})=\mathbf Q(\zeta_{(p+1)/2})$ 与 $\mathbf Q(\sqrt3)$ 不交，因 $(p+1)/2$ 与 $6$ 互素。固定 $81$ 首稿 §4 的全部正局部根号、两个真奇 weight-one 提升、BSV Theorem B 的严格局部化和全部共轭回到真实有理点的论证逐项保持。唯一变更是用上面的二次子域证明两个 Artin 包不交。$D_{\chi^2}$ 此处仍不可约，因 $p+1> 38$。这完成 (1)。

这给一条实际分量的正号消失定理；迄今无同一原包的相反非消失输入，也没有由两个不同模形式直接给出高度相等。

## 版本与引用

源稿：[第一超奇邻层](../notes/2026-12-07-the-first-supersingular-neighbor-layer-and-primitive-level-81-central-zeros.md)，初稿9ee3c0beb14b5587586f01cc141337c5cb5e4a13；真好二扭包含堆栈纤维的扩展d807dc56da84fad8fd2988f81f06cb601e50a683。N. Katz–B. Mazur, *Arithmetic Moduli of Elliptic Curves* (1985), Theorems 6.6.1、13.4.6–13.4.7：前者给正规模型正则性，后者给特殊纤维的完整局部环。式(2)的混合特征单位由这些条文及文中完备平坦论证推出，不把它误作未经证明的坐标公式。M. Bertolini–M. Seveso–R. Venerucci 的三积定理采用R2018已逐条支付的Assumption 1.3及Theorem B，结论是严格局部Selmer消失；返回实际点时必须同时保留固定g的两个嵌入，不能只从单一p进系数分量的局部零推有理点零。原三邻不全同是R1999的旧判据，本稿没有重跑或扩充任何原p探针。
