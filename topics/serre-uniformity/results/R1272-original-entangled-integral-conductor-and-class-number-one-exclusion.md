# R1272：原二挠纠缠整 j 的准确奇导子、带奇偶性的惯性迹与类数至少三

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 设 $E/\mathbf Q$ 非 CM、$p>37$、$p\equiv1\pmod3$，并处于原异常非分裂 Cartan 正规化子支。写 $k_2=\mathbf Q(\sqrt{\Delta_E})$、$k_N$ 为正规化子商二次域。若 $j(E)$ 整且 $k_2=k_N=k$，则 **$h(k)\ge3$**，对全部这样的 $p$ 无例外。若 $d_k$ 为奇基本判别式，令 $d=|d_k|$，存在同一个有理二次扭 $F$，使它及其真正二次自扭比较曲线 $F^{(k)}$ 的导子均恰为 $d^2$，并有
$$
  p^2\le B(d^2),\qquad
  B(N)=\left\lfloor\frac{N}{6}\prod_{q\mid N}(1+1/q)\right\rfloor .    \tag{EC.1}
$$
这使用原 $k$-惰性 Frobenius 的整数非零迹同时被 $2p$ 整除，足以纸面排去所有仍准许的类数一域；再由已发表的完整小导子覆盖得奇 $d>707$，排除全部类数二域。另有不要求纠缠或整 $j$ 的固定二挠判别式域归约，见 §5。

## 1. 奇处的逐点最小惯性

由 R1271，$L=\mathbf Q(E[2])$ 为 $S_3$ 扩张，$L/k_2$ 在一切奇素位未分歧。对奇 $q\ne p$ 潜在好时，所有 prime-to-$q$ Tate 模读取同一个好约化特殊纤维有限自同构群 $J$，$3\nmid|J|$。在奇 $q$，wild inertia 的像亦平凡：$q=3$ 已排三因子，$q\ge5$ 不是几何自同构群的素因子。故 $J$ 循环，其阶仅可为一、二或四（循环椭圆自同构阶为 $1,2,3,4,6$）。阶二时它由 $[-1]$ 生成。若阶四，生成元 $g$ 满足 $g^2=[-1]$，在 $E[2]$ 上必为换位：如其在 $T_2E$ 等于 $1+2M$，平方模四本应为一，而 $-1$ 模四不为一。特别，$q\nmid d_{k_2}$ 时，$E[2]$ 的整个惯性平凡，故 $|J|\le2$；若 $q\mid d_{k_2}$，则 $E[2]$ 的惯性含换位，潜在好时必 $|J|=4$。

在 $q=p$，R15 给 $v_p(j)=0$ 和潜在超奇异。其余特征 $p>3$ 的好特殊纤维 $j$ 非零，自同构阶至多四，亦无野惯性。若 $p\nmid d_{k_2}$，$E[2]$ 惯性平凡，同样的二进矩阵论证排四，故在 $p$ 仅需至多二次扭即可好超奇异。主定理中 $k_2=k_N$，R5 已保证 $p$ 在 $k$ 不分歧且惰性。R15 进一步给 $3$ 不在 $k_N$ 分歧，因而本题纠缠时 $3\nmid d_k$。以上包括 $p\equiv7\bmod12$ 的 Gaussian 特殊纤维；没有把 $j=1728$ 在这个剩余类误作普通约化。

## 2. 奇判别式时准确的导子及同一次全局扭曲

现在假设 $j$ 整、$k=k_2=k_N$ 且 $d_k$ 奇。整 $j$ 使每个有限处潜在好。在二处 $k_N$ 未分歧，故完整模 $p$ 惯性在循环 Cartan 内，且 $N\cap\mathrm{SL}_2$ 阶素于三。有限好约化惯性在模 $p$ 上忠实，因而 $J$ 循环、阶仅能为 $1,2,4$。若 $|J|=4$，Freitas–Kraus 的 Proposition 6、Table 5，行 C4（$\ell=2,e=4$）给任一最小判别式的二进赋值为九或十五。此表只要求加性潜在好、指定 semistability defect，额外的导子例外只对 $e=8$；这里 $e=4$ 正在适用范围内。另一方面，$\mathbf Q_2(\sqrt{\Delta_E})$ 是平凡或未分歧的二次扩张，故 $v_2(\Delta_E)$ 偶，包括最小模型。矛盾。所以 $|J|\le2$。这是对同一个 $k$ 实际二层信息的使用，并不声称所有 dyadic 惯性都温和。原论文见 [Freitas–Kraus, Proposition 6、Table 5](https://arxiv.org/pdf/1607.01218#page=31)。

先取奇数 $t_0$ 为所有 $q\nmid 2d$ 且 $|J|=2$ 的奇素数之积，包括需要在 $p$ 扭的情形。奇局部域的分歧二次特征在惯性上相同，于是 $E^{(t_0)}$ 在每个奇 $q\nmid d$ 好，在 $p$ 仍超奇异。$t_0$ 的单位因子在其它奇素处至多给未分歧二次扭。二处若 $J$ 为二阶，则其作用为标量 $[-1]$，惯性二次特征受整个分解群固定，可扩为当地二次特征：在 $G_{\mathbf Q_2}/\ker(J)$ 上，惯性核为中心 $C_2$，商为自由 procyclic $\widehat{\mathbf Z}$，取 Frobenius 截面后投影到 $C_2$。扭这个特征可使曲线在二处好；若本已好，取平凡特征。$\mathbf Q_2^\times/\mathbf Q_2^{\times2}$ 由 $-1,2,5$ 生成，其中 $5$ 给未分歧特征，故把 $t_0$ 再乘 $a\in\{1,-1,2,-2\}$ 即可实现所需的惯性修正。这不在奇处添加分歧。得到**一个**有理二次扭 $F=E^{(a t_0)}$，好于 $d$ 外全部素数。

每个 $q\mid d$ 为 $\ge5$ 的奇数，§1 给循环四阶温和惯性。二次扭只乘标量，生成元乘正负号仍为阶四，没有不动向量，故导子指数恰二。相同论证用于 $F^{(k)}$：在 $d$ 外只作未分歧二次扭，仍好；在 $d$ 处仍为四阶。因而
$$
             N_F=N_{F^{(k)}}=d^2 .                              \tag{EC.2}
$$
$E[2]$ 在二次扭下是同一个 $G_{\mathbf Q}$-模，模 $p$ 正规化子商号也不变。§1 的 $p$ 位因 $p\nmid d$ 在这个全局 $F$ 上已经是好超奇异。

## 3. 在同一 Sturm 层强制非零的偶惯性迹

记 $f,g$ 为 $F,F^{(k)}$ 的权二规范 newforms。它们在特征零不同。否则由模性与有理同源类和规范 newform 的对应，两曲线在 $\mathbf Q$ 上同源。设 $\alpha:F\to F^{(k)}$ 为此有理同源，$\iota:F^{(k)}\to F$ 为在 $k$ 上的扭曲同构，则 $\iota\alpha$ 是非零几何自同态，$\operatorname{Gal}(k/\mathbf Q)$ 的非平凡元把它送到负。非 CM 时 $\operatorname{End}_{\overline{\mathbf Q}}F=\mathbf Z$ 且每个自同态均在 $\mathbf Q$ 定义，不可能。这是 R5 的实际二次自扭比较，未假设与另一条固定 CM 曲线具有同一模 $p$ 表示。

在共同层 $N=d^2$ 使用特征零 Sturm 界 $B(N)$。某个 $n\le B(N)$ 的系数必不同；由乘法性及两边相同层、平凡 nebentypus 的素数幂递推，必有某个素数 $q\le B(N)$ 的系数不同。这既不以检查某个任意指定的搜索窗代替 Sturm，也不使用远素系数推断没有验证的同层性。每个 $q\mid d$ 都加性且系数均零。其余好素数的两迹之差为 $(1-\epsilon_N(q))a_q(F)$。因此 $q$ 在 $k$ 惰性，$a_q(F)\ne0$。$q=p$ 不可能，因为 $F$ 好超奇异、$p>3$ 给整数 $a_p(F)=0$。对 $q\ne p$，该原 Frobenius 在 nonsplit Cartan 外，迹模 $p$ 为零，故 $p\mid a_q(F)$。若 $q=2$，已由 $2\sqrt2<p$ 与 Hasse 排除非零迹，不在剩余特征二使用模二 Frobenius。

对余下奇 $q$，因 $k=k_2$，$E[2]$ 上 Frobenius 为一个换位。在 $\mathrm{GL}_2(\mathbf F_2)$ 中换位迹为零，所以 $2\mid a_q(F)$。由此
$$
       2p\mid a_q(F),\qquad
       2p\le |a_q(F)|\le2\sqrt q,\qquad
       p^2\le q\le B(d^2),                                    \tag{EC.3}
$$
得到 (EC.1)。R24 §7 已使用素数系数加 Hasse 以 $4\sqrt B$ 控制两个独立曲线；此处新用同一 $k$ 的原自扭和模二换位，使 $p^2$ 本身成为所需见证素数的下界。没有舍去 $q=p$ 或 dyadic 好素数的例外。

## 4. 所有类数一的纠缠整 j 分支均被排除

R5 给 $k$ 为虚二次域。若 $h(k)=1$，R1271 (TC.2)–(TC.3) 使二必须惰性；$k=\mathbf Q(\sqrt{-3})$ 因全局单位 $\mu_3$ 满射到 $\mathbf F_4^\times$ 仍不可能。九个虚二次类数一域的判别式中，因而只余 $d=11,19,43,67,163$，全为奇素数，正好可以应用 (EC.3)。在 $N=d^2$ 上 $B(N)=\lfloor d(d+1)/6\rfloor$，五个界分别为
$$
                     22,\quad63,\quad315,\quad759,\quad4455 .
$$
前四个严格小于 $37^2$。最后 $p^2\le4455$ 和 $p\equiv1\bmod3$、$p>37$ 只给 $43,61$。但 $-163\equiv9\bmod43$，而 $-163\equiv20\bmod61$ 等于 $9^2\bmod61$。两者在 $k$ 分裂，违 R5 的惰性结论。由此不必运行任何候选表，**所有** $h(k)=1$ 的纠缠整 $j$ 分支在原素数全范围关闭。无需把 R21 的四次差特征预先降为二次。

### 4.1. 已发表的完整小导子覆盖还排除类数二

Zywina 在 *On the surjectivity of mod ℓ representations associated to elliptic curves* 的 Example 1.3 中，已用其无条件算法及 Cremona 的完整曲线表验证所有导子 $N\le500000$ 的非 CM 椭圆曲线。该结论对每个 $p>37$ 给满射；文中的特殊素数为 $17,37$，不在本题范围。因此对上面同一非 CM 扭曲 $F$，一旦 $d_k$ 奇，(EC.2) 强制
$$
                         d^2>500000,\qquad d>707.                \tag{EC.4}
$$
这里是引用有完备性范围的已发表结论，不使用更大但不完整的 Stein–Watkins 样本。原文见 [Zywina，Example 1.3](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。

若 $h(k)=2$，$3\nmid h(k)$，R1271 (TC.2) 迫二惰性，故 $d_k$ 必为奇数。Watkins 在 *Class numbers of imaginary quadratic fields* 的文末汇总表（PDF 第 23 页，$N=2$ 行）无条件列出十八个相应的负基本判别式，最大绝对值为 $427$。因此 $d\le427<707$，违反 (EC.4)。同上节独立的类数一证明合并，所有原纠缠整 $j$ 候选均满足
$$
                              h(k)\ge3 .                          \tag{EC.5}
$$
这条结论允许 $d_k$ 偶，因为 $h=1,2$ 时二惰性已强制判别式奇；(EC.4) 本身只用于奇判别式。原文见 [Watkins，文末汇总表](https://magma.maths.usyd.edu.au/~watkins/papers/smallcn.pdf#page=23)。

## 5. 固定二挠判别式域时的半稳定归约

另固定一个有符号二次域 $k_0$，并对所有实际异常曲线假设 $k_2=k_0$。此处无需 $k_N=k_0$，也不要求 $j$ 整。设 $S=\{2\}\cup\{q:q\mid d_{k_0}\}$。对每个奇 $q\notin S$、$q\ne p$，潜在好时用 §1 得 $J\le\{\pm1\}$，包含 $q=3$；潜在乘法时只需去掉 Tate 曲线的二次扭。若 $p\nmid d_{k_0}$，§1 在 $p$ 同样只需至多二次扭即可好超奇异。把所有须消除的奇素数各取一次，和 §2 同样的一个有理二次扭即使 $F$ 在 $S$ 外半稳定并在 $p$ 好。此处 $2\in S$，无需指定二处。若 $p\mid d_{k_0}$，不应断言上述 $p$ 位结论；这在固定 $k_0$ 的有效界中是一个明确的有限集合。

因此在 $p\equiv1\bmod3$，特别 $p\equiv7\bmod12$ 时，R27 §6 的 Anni–Siksek 定理（取基域 $\mathbf Q$ 与此固定 $S$）给一个可有效计算的 $C(k_0)$ 和有限个可有效计算的有理 CM 参考曲线。增大常数使其包含 $d_{k_0}$ 的全部素因子、参考曲线坏素数和 CM 序判别式素因子后，任一 $p>C(k_0)$ 的此类异常曲线均有同一个上述 $F$，使 $F[p]\simeq A[p]$ 对某一参考 $A$ 成立。R27 §7 由完整像唯一 Cartan 识别出 **$A$ 的 CM 域为 $k_N$**；一般不等于输入的 $k_0$。故若另有纠缠 $k_N=k_0$ 且 $h(k_0)>1$，足够大 $p$ 已排；无整性时，余下 class-number-one 参考的挠点同余本身不排非 CM。若 $j$ 整，则 $j(F)$ 同为该整数，R11 对实际有限参考清单逐个取有效界，最大者连同 $C(k_0)$ 即给所有非 CM 候选 $p$ 的有效上界。此常数依赖 $k_0$，并非随域变化仍一致。R27 原先固定的是正规化子二次域，适用 $p\equiv1\bmod12$；此处以 **二挠判别式域** 为固定输入，$p\equiv7\bmod12$ 时由模二已排四阶惯性。

R37 与 R40 使用指定 Gaussian CM 参考同余及各自三次 Frey 模型；主定理未假设那种同余，五个余下二次域也均非 $\mathbf Q(i)$。原一般全局目标还保留变化的类数至少三的纠缠整 $j$ 域、不纠缠支及非整 $j$ 支；(EC.3) 为准确导子和实际见证的下界，没有据此排除全部这些分支。

来源为 [R5](R5-quadratic-self-twist-and-inertness.md)、[R11](R11-integral-j-fixed-cm-congruence.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R24 §7](R24-quartic-parameter-and-discriminant-rigidity.md)、[R27](R27-fixed-quotient-field-at-one-mod-twelve.md)、[R37](R37-cubic-descent-and-class-group-obstruction.md)、[R40](R40-variable-quartic-cubic-class-fields.md)、[R100 §6](R100-quartic-shadow-and-dyadic-inertia-exclusion.md) 与 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)。所有有限数值为上述整数界的直接算术，全篇无数学程序执行。
