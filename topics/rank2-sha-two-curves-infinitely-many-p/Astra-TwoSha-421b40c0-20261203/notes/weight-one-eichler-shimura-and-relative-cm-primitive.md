# 权一 Cauchy 核、奇异权的 Čech 类与 CM 积分常数

本札记核对 #14 R26、R27、R34、R35 之间可用的全局比较。记 $F=F_\theta$ 为同一有限层经典尖形式。R27 的量是以 CM 起点归零的 Gross–Hopkins 局部原函数在同一首纤维的平均。若该量在一个合适的 $p$ 非零，#17 R16 已能给原通常 $\Sha[p^\infty]$ 有限。R35 在许多 $p$ 给另一非零量：普通 $D_{-1}$-尖点符号在实际商曲线的 Hodge–Tate 方向上的投影 Cauchy 和。下列定理约束两者之间可用的映射。

## 1. 一阶 cup 对经典 $F$ 消失

Howe 的 perfectoid 模曲线有 HT 旗簇投影；其 (4.2.0.1) 把过收敛尖形式与旗簇上支于 0 的局部上同调配对到紧支完备上同调。引理 4.2.1(2) 确切断言，整数权 $k=1$ 时这张图限制在 $S_1^{\rm cl}\otimes V_{-1}$ 恒零，其中第二因子为主部所生成的 Verma 模。最高权代表 $z^{-1}y^{-1}=x^{-1}$，与一个全局经典 $F$ 相乘后在去掉 $0$ 的全部开集上有定义，于是给出的 Čech 类消失。相应全局旗簇因子也有 $H^1(\mathbf P^1,\mathcal O(-1))=0$。Remark 1.2.5 区分非经典权一形式。该消失适用于上述 cup。它不主张 $F$ 的普通模符号消失，也不涉及任一相对路径的积分常数。[Howe, *Forum of Mathematics, Sigma* 9 (2021), e17, Remark 1.2.5, Lemma 4.2.1](https://doi.org/10.1017/fms.2021.16).

## 2. Pan 的权一提升及归一

Pan 的记号中，$\mathscr F\ell=\mathbf P^1_{\mathbf C_p}$，$\mathcal O^{\rm la}_{K^p}$ 为沿无限层模曲线 HT 周期映射推前的局部解析函数层。$e_j$ 是在选择 $\mathbb Z_p(1)$ 的生成元后把标准 Tate 基通过 HT 商映入 $\omega$ 得到的两个截面。于 $e_1$ 平凡化的开集取 $x=e_2/e_1$。§4.3.5 的 $x_n$ 属于某有限层 $V_{G_{r(n)}}$ 的解析函数，且 $\Vert x-x_n\Vert\le p^{-n}$。它在一个开水平群下光滑，因而被相应 Lie 代数消去。这些性质不唯一指定 $x_n$。

取 §5.3.17 的奇异权 $\chi=(n_1,n_1-1)$，经旋扭先取 $n_1=0$。刊本定理 5.3.18(1) 给出
$$
0\longrightarrow N_1 e_1^{-1}\longrightarrow
H^1(\mathscr F\ell,\mathcal O^{\rm la}_{K^p})^{\chi,\mathfrak n}
\longrightarrow M_1^\dagger(K^p)e_1^{-1}\longrightarrow0,\qquad
0\longrightarrow M_1^\dagger/M_1\longrightarrow N_1\longrightarrow
\varinjlim_{K_p}H^1(\mathcal X_{K^pK_p},\omega)\longrightarrow0 .
$$
右边第一式限制为普通代数意义的 $M_1\subset M^\dagger_1$ 时，原像正是定理 (2) 的 $(-1,0)$-权子空间。这里“普通代数意义”指经典模形式，并不指 $U_p$ 为单位。所有正合列的箭头均与 Hecke、$B\times G_{\mathbf Q_p}$ 作用相容。

证明在只由第二开集包含 $\infty$ 的两开覆盖的交上取 $u^+g=f/e_2$。可选
$$
 g=(f/e_1)\log(x/x_n).
$$
是 **$-g$** 的 Čech 类映至 $f e_1^{-1}$。换为另一合法 $x_n'$，新的负代表减旧的负代表等于 $(f/e_1)\log(x_n'/x_n)$，其在第一正合列中的像为零。所有提升之差可属 $N_1 e_1^{-1}$。定理未说所有这样的局部代表本身要与 Hecke 相容。证明还精确算得连接同态 $\delta_1(f)=-2[f]\in M^\dagger_1/M_1\subset N_1$。对本题经典 $F$ 此类为零，$F$ 有指定纯权的提升。正合列没有指定此仿射空间中某一提升，更没有定义在一组给定的 CM 起终点上取值。即使另用 $p$-可区别的 Artin Frobenius 本征线选出特化的类，还须证明对应的**相对**线性泛函接受此种归一。源端为普通符号时 $e_\pm$ 和根 $\alpha$ 也应随该比较追踪。

这些陈述同时见刊本与 arXiv 相同编号。Pan 还在定理 5.4.6 给出同一奇异权在完备上同调中的内在正合列。后续 *Annals of Mathematics* 203 (2026) 的 de Rham 微分算子比较考察不同 Hodge–Tate 权 $0,k>0$，对应模形式权 $k+1$，不会在 $k=0$ 为上述 Čech 类赋 CM 归一。[Pan I, *Forum of Mathematics, Pi* 10 (2022), e7, §§4.3.5, 5.3.17, Thms. 5.3.18, 5.4.6](https://doi.org/10.1017/fmp.2022.1). [Pan II, *Annals of Mathematics* 203 (2026), 121–281](https://annals.math.princeton.edu/2026/203-1/p03).

## 3. 普通符号往模形式方向确有 Cauchy 核

Chojecki–Hansen–Johansson §4.4 命题 4.11 的系数层映射在相应过收敛开集上，以 HT 旗坐标 $\mathfrak z$ 读 $\mu(\chi(1+\mathfrak z\,x))$，有精确 Iwahori/Hecke 权因子。在分布权 $\chi(y)=y^{-1}$ 它确实为有理 Cauchy 核。定义 4.12 先限制全局上同调到 $\mathcal X_w$，再应用此层映射，经 $H^1_{\rm proét}$ 到 $H^0(\widehat\omega_\chi^\dagger\otimes\Omega^1)(-1)$。单一尖点除子的测度、任一给定旗点的核积分和整张上同调映射是三个不同层次。文中完整证明选用紧 Shimura 曲线；模曲线相应构造见 Andreatta–Iovita–Stevens 与 Rodríguez Camargo。文中定理 5.11 的像可有离散余核，证明排除的是非临界点 $h<k-1$。在权一普通点 $h=0$ 此不等式变为 $0<0$。在模曲线的 Rodríguez Camargo 定理 4.2.2(iv),(v)，小斜率条件是 $h<k_1-k_2+1$，分裂又须倒置权导数 $b$，相应分布权差为 $-1$，$b=0$。在所有解析权上构造了态射，不能仅以 $F$ 经典或 eigencurve 光滑认定一个具体积分常数得到其中非零方向。[CHJ, *Documenta Mathematica* 22 (2017), §§2.4, 4.4, 5.3](https://doi.org/10.4171/DM/564). [Rodríguez Camargo, *Compositio Mathematica* 159 (2023), Thms. 4.2.2–4.2.3](https://doi.org/10.1112/S0010437X23007182).

## 4. 在原路径上尚需什么

原球面核作用在普通符号的有理 primitive vectors $v$ 上。即使得到
$$
\tfrac12 S(D_*)\!\left[v_1^{-1}\log\frac{v_2-i v_1}{v_2+i v_1}\right],
$$
其 $v_2/v_1$ 是积分变量，$\pm i$ 为选定 CM 方向。Pan 的 $x=e_2/e_1$ 是变动 perfectoid 椭圆曲线的 HT 坐标。把一个依赖 $x$ 且受 $u^+$ 非平凡作用的线性分式当成有限层 $x_n$ 不符合构造。若通过两张图的不同 Čech 代表组合消去 $x_n$，需在同一系数层上证明相应泛函消去 $N_1$ 的歧义，或给出选取该歧义的独立相对条件。若试图先取全局 $F$ 与裸主部的 cup，则第 1 节已给该映射的值为零。

原函数的 Gross–Hopkins 归一另含 CM 起点值和沿实际纤维的端点差。Kriz 的超奇异 CM 点比较把合适 Tate 基下的 $z_{\rm dR}$ 与 $\widehat z_{\rm HT}$ 在 CM 局部域中配成共轭，且 $1/y_{\rm dR}=1-z_{\rm dR}/\widehat z_{\rm HT}$；其 $\omega_{\rm can}=s/y_{\rm dR}$ 仍含同基下的 fake Hasse 截面 $s$。书中 $z_{\rm LT}$ 表示另一 Gross–Hopkins 周期。§7 的 CM **点值**及其范数不能定出以 CM 点归零的路径积分及 R26 的纤维求和常数。书中第 9 章结果有 $0\le j\le k-2$ 的几何权条件。[Kriz, *Supersingular p-adic L-functions, Maass–Shimura operators and Waldspurger formulas*, Annals of Mathematics Studies 212, §§3.5, 7, 9](https://press.princeton.edu/books/hardcover/9780691216478/supersingular-p-adic-l-functions-maass-shimura-operators-and).

因此已证的权一二级上同调保留了一个明确可检验的问题：R26 的相对 CM 积分给 Pan 的哪一个提升或哪一个消去其核的泛函，其值能否等于同一 Hecke/cusp/CM 标架中的非零数？以上文献都没有这一原端点等式。