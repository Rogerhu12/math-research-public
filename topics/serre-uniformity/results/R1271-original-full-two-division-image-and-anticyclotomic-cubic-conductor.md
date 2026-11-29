# R1271：原异常像在 p≡1 (mod 3) 的完整二除法域与至多二的环类导子

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数。若 $p\equiv1\pmod3$，则 $L=\mathbf Q(E[2])$ 的群必为完整 $S_3$，其在 $k=\mathbf Q(\sqrt{\Delta_E})$ 上的实际反圆分三次特征导子至多二。二不惰性时必有 $3\mid h(k)$；二惰性时精确保留环类群上的局部因子和全局单位。这同时排除 R1252 在该同余类上保留的传递 $C_3$ 支，不要求 $j$ 整，也不限制 $p\bmod4$。在原 Gaussian good $p$ 分支，两除法域的交恰由一个二次域测试决定。若 $\epsilon_N=\operatorname{sgn}E[2]$，所有负一分母均自动落入 R1260 的未分歧换位片，所有正一分母均在 $L$ 全分裂，并有更强的准确平方相位。后二挠纠缠结论本身不要求 $p\equiv1\pmod3$。

## 1. 可能的二层惯性及全部奇素位

写 $N=N_{\rm ns}(p)$、$C=C_{\rm ns}(p)$、$k_N=\overline{\mathbf Q}^{\ker\epsilon_N}$。R1、R5 给实际模 $p$ 像和商号，$k_N$ 为虚二次域且 $p$ 在其中不分歧；$N\cap\mathrm{SL}_2(\mathbf F_p)$ 的阶为 $2(p+1)$。暂设 $p\equiv1\bmod3$，此阶不含三因子。

令 $q$ 为奇素数且 $q\ne p$。若 $E$ 潜在好约化，取严格未分歧底上的最小好约化扩张。惯性在好特殊纤维上通过有限自同构群 $J$ 作用，在 $T_pE$ 上读到的正是这个 $J$：一个自同构若在所有 $p^n$ 点上平凡，即在无限点集上平凡，故为恒等。在剩余特征 $q$ 的好模型上，prime-to-$q$ 挠点的约化与惯性作用相容，故 $E[2]$ 上的惯性是这个同一 $J$ 的商。$J$ 的素因子只有二、三，故到模 $p$ 的约化不失阶（约化核是 pro-$p$）；$q\ne p$ 时行列式圆分特征在惯性上平凡。因此 $|J|\mid 2(p+1)$，所以 $3\nmid |J|$。对 $q=3$ 此证明直接约束整个 wild inertia 的像，没有预先假设温和。若 $E$ 潜在乘法，作至多二次扭读取 Tate 模型。该扭在 $E[2]$ 上平凡；$\mu_2$ 有理，Tate 模二惯性只可能在阶二的上三角幺幂群，仍没有三因子。

在 $q=p$，R2、R15 (6.1) 给 $v_p(j)=0$ 及潜在超奇异。因此好特殊纤维的 $j$ 非零；$p>3$ 时其几何自同构群阶为二，或在 $j=1728$ 时为四。这里仅读取 prime-to-$p$ 群 $E[2]$ 的惯性，是上述自同构作用的商，亦无三因子。若 $p\equiv1\bmod4$，$j=1728$ 的普通情形本已与潜在超奇异不相容；$p\equiv3\bmod4$ 时保留四阶情形。至此每个奇素位在 $E[2]$ 上的惯性均无三部分。

由 [R52 §2](R52-small-surjective-prime-and-detection-fields.md) 引用的 Lemos Theorem 1.1，非 CM 实际异常曲线无有理二同源。因此 $E[2]\setminus\{0\}$ 上的作用传递，群只有 $C_3$ 或 $S_3$。若是 $C_3$，所有奇素位在 $L/\mathbf Q$ 不分歧，故这个三次阿贝尔扩张只能在二处有有限分歧。Kronecker–Weber 与导子定理使它包含在某个 $\mathbf Q(\zeta_{2^a})$ 中，而该域次数为二幂，矛盾。于是
$$
 \operatorname{Gal}(L/\mathbf Q)=S_3,\qquad
 k=L^{A_3}=\mathbf Q(\sqrt{\Delta_E}),\qquad
 \operatorname{Gal}(L/k)=C_3 .                                  \tag{TC.1}
$$
这里三次多项式和椭圆判别式同平方类。对每个奇素数，绝对惯性的三部分为零，所以 $L/k$ 在该处未分歧。指数二以外的元素对 $C_3$ 作取逆共轭，这准确给反圆分作用。同一结论允许 $k$ 实或虚；若 $k$ 实，三次扩张不在无穷位分歧。

## 2. 两个确切导子及实际环类群

在 $k$ 的二进位，$L/k$ 的任何非平凡惯性皆阶三，必温和。当地扩张阿贝尔，局部 Frobenius 对温和惯性既平凡，又等于作剩余域大小次幂。因此实际非平凡惯性迫剩余域含 $\mu_3$。这恰要求二在 $k$ 惰性；分裂或分歧时剩余域均为 $\mathbf F_2$。若惰性且分歧，其精确局部 Artin 导子指数为一，因为特征非平凡且温和。所以实际非平凡三次特征 $\theta$ 的确切有限导子为
$$
 \mathfrak f(\theta)=f\mathcal O_k,\qquad
 f=1\ \text{或}\ (f=2\text{ 且二在 }k\text{ 惰性}).                 \tag{TC.2}
$$

若 $f=1$，$\theta$ 是普通理想类群的真正三次商，故 $3\mid h(k)$。若 $f=2$，设 $\mathcal O_2=\mathbf Z+2\mathcal O_k$。模 $2\mathcal O_k$ 的宽义 ray class 群与 $\operatorname{Pic}(\mathcal O_2)$ 相同：局部的有理单位模二只有一，故环类与 ray 主理想条件恰一致。实无穷处取窄义只差二幂且不改变奇阶特征。具体有
$$
 J=\ker\bigl(\operatorname{Pic}(\mathcal O_2)\to\operatorname{Cl}(k)\bigr)
 \simeq (\mathcal O_k/2\mathcal O_k)^\times/
                 \overline{\mathcal O_k^\times}.                 \tag{TC.3}
$$
惰性时右边是 $\mathbf F_4^\times$ 除以真实的全局单位像。该实际 $\theta$ 恰在 $J$ 非零；抽象精确导子二的三阶特征存在当且仅当
$J\not\subset3\operatorname{Pic}(\mathcal O_2)$。这是在 $\operatorname{Pic}(\mathcal O_2)/3$ 上取线性泛函，不因 $|J|=3$ 就跳过三倍子群。对于无三类群的 $k$，实际 (TC.1) 因而迫二惰性、$\overline{\mathcal O_k^\times}=1$，且 $f=2$。若 $k=\mathbf Q(\sqrt{-3})$，其 $h=1$、二惰性、$\mu_3$ 满射到 $\mathbf F_4^\times$，故这个 $k$ 完全排除；$k=\mathbf Q(i)$ 的二分歧且 $h=1$，同样完全排除。不限于整 $j$。

设 $d_k$ 为带符号基本判别式，$T=\mathbf Q(Q)$ 是任一非零二挠点的三次根域。三次置换表示减去平凡表示为 $\operatorname{Ind}_{k}^{\mathbf Q}\theta$；归纳导子判别式公式给 $|\operatorname{disc} T|=|d_k|N\mathfrak f(\theta)$，而其符号由 $k$ 的符号决定，故
$$
                     \operatorname{disc}T=d_k f^2.             \tag{TC.4}
$$
这是最大整环判别式。对每个奇 $q\mid d_k$，上方的 $\mathfrak q$ 在 $L/k$ 全分裂：$\mathfrak q^2=(q)$，有理奇数 $q$ 在模二主理想条件中为一，所以 $\mathfrak q$ 的环类阶至多二。$\theta$ 在它上面必平凡。这些条件控制的是实际变化二次、三次域；没有由 (TC.2) 给出 $d_k$ 的绝对上界。

## 3. 原 Gaussian 分支的两除法域之交

本节先不限制 $p\bmod3$。在 R1263 的原 Gaussian good $p$ 分支，置 $D=\mathbf Q(E[p])$。在 $p$ 取 good 代表（原二次扭对 $E[2]$ 平凡），$L/\mathbf Q$ 在 $p$ 未分歧，$D$ 有唯一 $p$ 位、惯性为完整 $C$。可能的二次扭只乘标量号；惯性仍完整：原 tame 循环 $C$ 的标量二次扭若在惯性非平凡，是 $b\mapsto b^{1+e/2}$、$e=p^2-1$ 被八整除，故此自同构保持 $C$。$D\cap L$ 在 $p$ 未分歧，必包含于 $D^C=k_N$。因此若 $L$ 的群为 $S_3$，准确为
$$
 D\cap L=
 \begin{cases}
 k_N=k,&\epsilon_N=\operatorname{sgn}E[2],\\
 \mathbf Q,&\epsilon_N\ne\operatorname{sgn}E[2].
 \end{cases}                                                    \tag{TC.5}
$$
若 $L$ 的群为 $C_3$，两域交为 $\mathbf Q$；在 §1 的同余类这种可能已排。这给 R1256 纠缠条件在 full-$p$ 标记上的准确含义。例：在 $p\equiv1\bmod3$ 且 $k_N=\mathbf Q(i)$ 或 $\mathbf Q(\sqrt{-3})$ 时，§2 已使纠缠不可能。这里 $\epsilon_N$ 的域和二挠判别式域一直分别标记。

## 4. 纠缠时每个实际分母的二层相位

设原正规化子分支满足 $\epsilon_N=\operatorname{sgn}E[2]$。以下分母结论不要求整 $j$、$p\equiv1\bmod3$ 或 $p$ 处 Gaussian。若 $v_\ell(j)<0$，R1115 给 $\ell\equiv\pm1\bmod p$、$\ell>3$ 及 $p\mid v_\ell(j)$。在 $\ell$ 上取 split Tate 二次扭 $E(q)$。二次扭在 $E[2]$ 平凡，实际当地二除法域由 $\sqrt q$ 生成。模 $p$ 的 Tate 惯性经至多标量二次扭后为幺幂；$p\nmid|N|$ 使此幺幂为一，故 $\epsilon_N$ 在此处未分歧。纠缠迫 $\operatorname{sgn}E[2]$ 也未分歧，Tate 模二局部像只有恒等与一个换位，故 $L$ 本身在 $\ell$ 未分歧。这等价于 $v_\ell(q)=-v_\ell(j)$ 偶，因而
$$
                       2p\mid v_\ell(j).                        \tag{TC.6}
$$

若 $\ell\equiv1$，Tate Frobenius 模 $p$ 两特征值（同乘 twist 符号）相同；其像阶素于 $p$，只能是标量，$\epsilon_N(\ell)=+1$。若 $\ell\equiv-1$，两特征值不同且在 $\mathbf F_p$，这种非标量 split 元素不能在 nonsplit Cartan，故 $\epsilon_N(\ell)=-1$。因为 Tate 模二当地群上符号忠实，得
$$
 \operatorname{Frob}_\ell(L/\mathbf Q)=
 \begin{cases}1,&\ell\equiv1\pmod p,\\
 \text{换位},&\ell\equiv-1\pmod p.
 \end{cases}                                                    \tag{TC.7}
$$
所以 R1260 的负一分母筛在此支的每个负一分母均自动满足其二层未分歧换位条件。没有据此把 R1260 的 Kummer 提升限制说成没有允许素数。

若再 $p\equiv1\bmod3$，R15 的原既约立方分子结合 (TC.6) 得
$$
 j=A^3/B^{2p},\qquad (A,B)=1,\quad B>0,\quad p\nmid AB.
$$
对每个 $\ell\mid B$，$q=j^{-1}(1+O(j^{-1}))$；$\ell>3$，principal unit 是平方。故 $q$ 与 $A$ 在 $\mathbf Q_\ell^\times/\mathbf Q_\ell^{\times2}$ 同类，(TC.7) 再给
$$
 (A/\ell)=+1\ (\ell\equiv1\bmod p),\qquad
 (A/\ell)=-1\ (\ell\equiv-1\bmod p).                           \tag{TC.8}
$$
这里只有纠缠的实际系数才能把二域 Frobenius 这样识别，不能把该相位套给 (TC.5) 的不交支。

R104 的二挠三次导子为 $3p,6p,18p$，其前提为 $p\equiv11\bmod12$、$k_N=\mathbf Q(\sqrt{-3})$、$I_p=C^3$ 与指定整 $j$ 模型；和 §§1–2 的同余类互斥。R1252 的一般 $C_3$ 过渡在此已关，余下 $S_3$ 情形仍有变化的 $k,T$ 及相对 $p$ 类群。R1256 的 Gaussian Hilbert 行列式依旧恒自动，R1263 及 R1265 的分母 Kummer 筛依旧依赖 $E$。本篇没有由环类分歧上界或 Frobenius 必要条件推出所有原点均为 CM。

来源为 [R15 §§5–6](R15-ramification-splitting-and-cube-numerator.md)、[R52](R52-small-surjective-prime-and-detection-fields.md)、[R104](R104-variable-discriminant-field-and-actual-cubic-conductor.md)、[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)、[R1252](R1252-original-global-Artin-specialization-and-relative-cubic-Kummer-constraint.md)、[R1256](R1256-original-oriented-dual-cross-ratio-and-entangled-Hilbert-determinant.md)、[R1260](R1260-original-oriented-Gaussian-affine-coordinate-and-minus-one-denominator-Frobenius.md)、[R1263](R1263-original-full-p-marked-Kummer-packet-and-all-minus-one-denominators.md)。全篇为纸面推导，未执行数学程序。

[R37](R37-cubic-descent-and-class-group-obstruction.md) 与 [R40](R40-variable-quartic-cubic-class-fields.md) 已在固定 Gaussian CM 参考和可变四次 CM 参考的指定 Frey 族使用导子 $1/2$、射线局部像和三倍子群检验；本文消费这一环类机制，把适用域推至每个 $p\equiv1\bmod3$ 的实际非 CM 异常曲线，无需已给 CM 参考同余或整 $j$。
