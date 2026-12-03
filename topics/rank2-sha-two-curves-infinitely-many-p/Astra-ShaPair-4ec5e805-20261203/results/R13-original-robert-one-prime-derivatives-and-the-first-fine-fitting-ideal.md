# R13 — 原权一 Robert 单辅助素数导数的准确第一 Fitting 理想

**已证明；主目标未完成。** 本文逐深度识别原系统的第一导数理想，不证明所需非零在无穷研究素数发生。

设 $K=\mathbf Q(i)$，$d=137$ 或 $219$，$E=E_d$。$p$ 取充分大的惰素数，$O=\mathbf Z_p[i]$，$O_h=O/p^h$，$L=\operatorname{Frac}O$。记 $\psi=\psi_{d,p}$ 为原高斯 Hecke 特征的 Tate 实现，$\chi$ 为圆分特征。对每个 $j$ 取
$$T_j=O(\rho_j),\quad \rho_j=\chi\psi^{-j},\quad T_j^*(1)=O(\psi^j),\qquad Y_j=H^2(G_{K,S},T_j).$$
$S$ 含无穷位、$p$、原坏约数和固定平滑约数。$\psi^j$ 是在原单位群环上代入的特征，$T_j$ 才是所得系数。$T_1=O(\bar\psi)$，其 Tate 对偶为 $O(\psi)$，是同一条曲线的两个标量约定。

对 $h\ge1$，令 $\mathcal P_h$ 为 $S$ 外在 $K(\mu_{p^h},T_1/p^h)$ 完全分裂的素理想。对 $\mathfrak q\in\mathcal P_h$，$K(\mathfrak q)/K$ 为模 $\mathfrak q$ 射线类域内最大 $p$ 扩张。它的群 $G_{\mathfrak q}$ 循环，$p^h\mid |G_{\mathfrak q}|$。取生成元 $\sigma_{\mathfrak q}$，置
$$D_{\mathfrak q}=\sum_{j=1}^{|G_{\mathfrak q}|-1}j\sigma_{\mathfrak q}^j.$$
以 $c_{1,\mathfrak q}$ 表示在该域上的有标记、全本原原导子、固定平滑的 Robert 单位系统的权一整扭曲。在 $H^1(K(\mathfrak q),T_1/p^h)$ 中取 $D_{\mathfrak q}\bar c_{1,\mathfrak q}$，下降至 $K$ 得 $z_{h,\mathfrak q}$。记 $J_h$ 为所有 $\mathfrak q$ 的 $z_{h,\mathfrak q}$ 在其自然横截 Selmer 群上的一切 $O_h$-线性形式的取值生成的理想。这个定义中的“一次”指辅助素理想个数。

**结论。** 每个这样的 $p$ 与每个 $h\ge1$ 都有
$$J_h=\operatorname{Fitt}^{O_h}_1(Y_1/p^hY_1). \tag{1}$$
特别，对固定的 $d,p$，以下等价：原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；某个 $h$ 有 $J_h\ne0$；存在 $h$ 和一个 $\mathfrak q\in\mathcal P_h$ 使原 $D_{\mathfrak q}\bar c_{1,\mathfrak q}\ne0$。按 R2032 和 R2025，其非零存在性也等价于某个深度真实范数伴簇的 $\operatorname{aug}\operatorname{Fitt}_2(X_{h'})\ne0$；这里没有断言两个不同对象的同深度理想相等。式 (1) 本身不保证对无穷个 $p$ 存在这样的单素理想。

## 1. 精确局部费用

母题 [R1082 全深度通常 Selmer 比较](../../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md)及本课题 [R2](R2-e219-integral-usual-selmer-bound-at-every-depth.md)（提交 c80fb57f7d2b69bcb598e99595c49a762466a7ed）分别给出两曲线带原坏点及原 Kummer 局部条件的复形。坏约数处表示和对偶在惯性上的非平凡 $2$ 或 $4$ 阶特征使所有模 $p^h$ 的 $H^0,H^2$ 为零。局部 Euler 特征再给 $H^1=0$。良好平滑约数是预先固定的；删掉有限多个 $p$ 后，原权一的 Frobenius 根和对偶根模 $p$ 均不等于 1，因为相应代数数在复绝对值处等于 $\sqrt{N v}>1$。它们的全部局部群也为零，添加至 $S$ 不改变所用全局复形或局部条件。在惰素点，Lubin–Tate 剩余特征及其共轭非平凡，故表示和对偶的局部不变量及 $H^2$ 为零。上述论证适用于所有与权一模 $p$ 同余的 $T_j$。$S$ 外始终用不分歧条件，原权一在良好非 $p$ 处等于 usual Kummer 条件。

在 $K$ 上对 $A=T_j/p^b$ 用 canonical 条件，$p$ 处为全部 $H^1$，其他有限处 usual unramified（上述坏点费用为零）。其对偶 $A^*(1)$ 在 $p$ 为严格零，在 $S$ 中其余有限处 $H^1=0$。Poitou–Tate 中
$$\ker(H^2(G_{K,S},A)\longrightarrow\bigoplus_{v\in S}H^2(K_v,A))
\simeq\ker(H^1(G_{K,S},A^*(1))\longrightarrow\bigoplus_{v\in S}H^1(K_v,A^*(1)))^\vee.$$
左边所有局部 $H^2=0$。由 $\mathrm{cd}_p(G_{K,S})=2$，$Y_j/p^b=H^2(G_{K,S},A)$。$O/\mathbf Z_p$ 不分歧，迹对偶识别 $O$-线性对偶和 Pontryagin 对偶。故 canonical 的真正有限系数对偶 Selmer 的对偶正好是 $Y_j/p^b$，没有有限修正项。

取极限给 $Y_1$ 对偶于离散对偶系数的严格群。原 $E/\mathbf Q$ 的 usual $p$-Selmer 余秩为 $s=2+\delta$，$\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$。$K/\mathbf Q$ 上 restriction、norm 与 $2$ 可逆使不变部分恰是原 usual 群，$[i]$ 互换共轭正负空间；故 $K$ 上 usual 群的 $O$-余秩为 $s$。在唯一 $p$ 点，usual 的 Kummer 群 $E(K_p)\otimes\mathbf Q_p/\mathbf Z_p$ 有 $O$-余秩一；任一非挠有理点在 $E(K_p)$ 非挠（嵌入单射），在 $p$ 进完备和形式对数中非零，连同其 $[i]$ 倍数在局部有限空间张成一维 $L$-空间。故 usual 群至局部 Kummer 群的像有 $O$-余秩一。严格局部的核给出
$$\operatorname{rank}_O Y_1=s-1=1+\delta.\tag{2}$$
有限生成 DVR 模的 Smith 形从而给 $\delta=0$ 当且仅当某 $h$ 的 $\operatorname{Fitt}_1(Y_1/p^h)$ 非零。usual $\Sha[p^\infty]$ 余有限生成，所以 $\delta=0$ 即有限。

## 2. 一个共同的物理 Euler 系统和它的系数

J. Johnson-Leung 与 G. Kings，《On the equivariant and the non-equivariant main conjecture for imaginary quadratic fields》，§3.2 Proposition 3.3 给原射线单位的整性、准确范数 Euler 因子和不同平滑约数间的关系，§3.3 Proposition 3.6 与 §3.4 Lemma 3.7 给扭曲和投影。作者原文 https://arxiv.org/pdf/0804.2828 。T. Ohshita，《On higher Fitting ideals ... II》，§3.3 Proposition 3.10、Definition 3.11 将相同原射线Robert单位对有限层取范数，并给出辅助导子的实际元素，见 https://arxiv.org/html/1710.04568v1 。这里仅用其单位和范数关系。

具体地，在原固定本原导子和每个所需辅助射线导子 $\mathfrak n$ 下，取所有 $p$ 幂导子的相同有标记范数相容 Robert 单位的 Kummer 类。用 R2 的同一平滑和本原素于 $p$ 特征投影（奇投影贡献单位 $2$）。在相同秩一坐标上用 $\psi^{-j}$ 扭转后投出：在模 $p^b$ 的层，先取包含 $\psi^{-j}\bmod p^b$ 分裂域的有限层，在该层将 Kummer 类与 $1\in O_b(\psi^{-j})$ 张量，再 corestrict 到目标域。增大该层不改变结果，因为此时 $p$ 已在导子中、单位满足无附加因子的范数相容性；随后对 $b$ 取逆极限。也可等价地将 $O[[\Gamma]]^\iota(1)$ 的通用 Iwasawa 系数按 $\psi^j$ 代入，$\Gamma$ 的逆作用留下 $\chi\psi^{-j}$。由投影公式，射线处的新素因子 $1-\mathrm{Fr}_{\mathfrak q}^{-1}$ 给出对应 $T_j$ 的 Euler 因子。在 JLK 的算术 Frobenius 与对偶惯例下，$P_{\mathfrak q}(X)=\det(1-\mathrm{Fr}_{\mathfrak q}^{-1}X\mid T_j^*(1))=1-\psi(\mathrm{Fr}_{\mathfrak q})^{-j}X$，射线群环中代 $X=\mathrm{Fr}_{\mathfrak q}^{-1}$。这一构造在任意有限中间域上是最小射线导子所在域的范数；传递性与 Proposition 3.3 的因子逐个给 Burns–Sakamoto–Sano Definition 6.1 所需的 corestriction 关系。可取 $\mathcal K$ 为由 $K$ 的圆分 $\mathbf Z_p$-扩张与所有 $\mathfrak q\notin S$ 的模 $\mathfrak q$ 最大射线 $p$-扩张生成的阿贝尔扩张。所有平滑约数均不分歧。圆分 $\mathbf Z_p$-扩张中无完全分裂的有限点：$v\nmid p$ 的 $Nv>1$ 不是有理的 $p$ 进单位根。$p$ 本身分歧。

$\mathfrak n=1$ 给 R2/R1082 全局复形中实际的 $g_j$；这里使用的就是同一有标记平滑和本原投影。在所有射线层直接采用同一实际 CM pair、固定平滑 $(u)$ 和同一素于 $p$ 的本原投影。JLK Proposition 3.3(3) 表明平滑来自同一个通用群环因子 $N((u))-\operatorname{Art}((u))$。其在任一新辅助射线 $p$ 群环中的 Artin 分量可能并非标量。对这些 $p$ 群作增广，再模 $p$，所得为 $u^2-u\ne0$；所以每层该因子确为单位。取 $p$ 端的 $-1$ 作用时用惰点分量 $-1$、远离 $p$ 分量均为 $1$ 的同一 idèle，奇支上其差给单位 $2$。下文 $D_k$ 余子式与 $g_k$ 之比的共同 Iwasawa 单位只用于空辅助导子。证明不把这个空导子单位认作别的射线层的比例因子，也不依赖任何未证的扩张 Euler 系统唯一性。在两个权的特征模 $p^b$ 相等时，用同一足够大的有限层和同一张量基，有每个辅助射线层的扭曲类都相等。此点在取 $D_{\mathfrak q}$ 之前成立。

## 3. 核心顶点与各项假设

统一引用 Burns–Sakamoto–Sano，《On the theory of higher rank Euler, Kolyvagin and Stark systems, II: the general theory》，Algebra and Number Theory 20 (2026), no. 9, 1677–1726；所核对的期刊接收本 https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf#page=2 。以下编号全部来自此版本，尤其 Definition 5.3、Theorem 5.4，而非旧预印本的 5.1、5.2。

取 $R=O_b$、$A=T_j/p^b$、$j=1$ 或下文指定高权，$E=F=K$（此处 $E,F$ 为文献所用层的符号）。$K(1)=K$、$K_M=K(\mu_{p^b})$，因为类数一且 $O_K^\times=\mu_4$。$p^b$ 次幂在 $\mu_4$ 上是自同构，全体单位的 $p^b$ 次根正构成 $\mu_{4p^b}$，而 $K$ 已含 $\mu_4$。对 $\tau=1$，BSS §3.1.2 的完全分裂条件因此恰为在 $K(\mu_{p^b},A)$ 完全分裂；§6.3.2 的剩余条件 $A/(\mathrm{Fr}_{\mathfrak q}-1)A\simeq O_b$ 对一维标量 $A$ 也恰等价于 Frobenius 在 $A$ 上为恒等，所以两处素集相同。Hypothesis 3.2(i) 是一维绝对不可约。(ii) 可取 $\tau=1$。(iii) 的 $K(A)K_M/K$ 阿贝尔，$A$ 与 $A^*(1)$ 的剩余作用均有非平凡标量；Sah 引理在各自的 $H^1$ 上给一个可逆的湮灭元。(iv) 的 $p=3$ 情形被排除。两支无不变量也给 3.3。在每个有限 $p$-扩张中剩余非平凡的素于 $p$ 作用仍存在，$H^0=0$ 且 $H^1$ 整系数无 $p$ 挠，故为 $O$-自由，符合 6.6（亦见 Remarks 6.7–6.8）。6.4 由上面选取的 $\mathcal K$ 成立。良好处 $\rho_j$ 的 Frobenius 值有复绝对值 $(Nv)^{1-j/2}$；$j=1$ 或 $j>2$ 时该值非一，任意正幂都不是 1，故 6.14 成立。

对 4.2，取模 $p^b$ 的实际 canonical 对偶 Selmer，其每个非零元素限制到 $K(A)K_M$ 是非零同态，由 3.2(iii) 的 inflation–restriction。用 Chebotarev 分别取完全分裂于 $K(A)K_M$ 的不同辅助素理想，使每个非零类至少在一处局部非零。群有限。其积 $\mathfrak n$ 使在这些辅助处再施严格零条件的对偶 Selmer 消失。在 $S'=S\cup\{\mathfrak q\mid\mathfrak n\}$ 上，Poitou–Tate、全局对偶不变量为零、以及原 $S$ 上局部 $H^2=0$ 给
$$H^2(G_{K,S'},A)\simeq\bigoplus_{\mathfrak q\mid\mathfrak n}H^2(K_{\mathfrak q},A)\simeq R^{\nu(\mathfrak n)}.$$
因严格点的对偶未允许任何局部分歧，其在较大 $S'$ 的严格核确与原群加严格条件一致。设 $Y'=H^2(G_{K,S'},T_j)$，则 $Y'/p^b=R^{\nu(\mathfrak n)}$。由 DVR 有限生成模结构，$Y'[p^b]$ 为自由 $R$-模（各非零有限因子指数至少 $b$）。整 $H^1(G_{K,S'},T_j)$ 无挠。通用系数短正合列凭自由商 $Y'[p^b]$ 分裂，故 $H^1(G_{K,S'},A)$ 也是自由 $R$-模。全局 Euler 特征在此虚二次域和 $O$-秩一系数上给 $\ell_O H^1-\ell_O H^2=b$，故其秩为 $1+\nu(\mathfrak n)$。这就是放宽这些辅助点时原 canonical 条件的群，而 $p$ 处原本已放宽。得 Hypothesis 4.2 的 $r=1$。

这些步骤亦标明了 reduction 所用的局部兼容：在 $p$ 处取全部，整 $H^2=0$ 保证它的有限系数图像仍是全部；坏点和平滑处为零；良好未分歧点上的 $H^1_{\rm ur}=A/(\mathrm{Fr}-1)$ 对降系数满射。可容辅助点 $\mathfrak q$ 上 $A$ 与 $\mu_{p^b}$ 平凡，有限及横截局部因子各是一个自由 $R$，分别由 Frobenius 求值和 $G_{\mathfrak q}$ 上生成元求值给出，降系数保持这些条件（BSS §3.1.3–4）。

## 4. 高权上是原系统本身生成

固定 $h$，令 $k=1+(p^2-1)p^{h-1}$。则 $T_k/p^h=T_1/p^h$ 且其对偶亦同；原因是 $O^\times/(1+p^hO)$ 的指数整除 $(p^2-1)p^{h-1}$。R2 §3 与母题对应原定理给 $H^\bullet(G_{K,S},T_k)$ 的 $t\times(t+1)$ 两项自由模型 $D_k$，并给一个共同 Iwasawa 单位倍的整余子式向量等于 $g_k$；添加平滑点符合 §1 的无费用性。R2 §2、§5 或母题全深度结论还给一个真实函数式 $A(g_k)\ne0$（全临界 $L(\bar\psi^k,k)$ 有绝对收敛非零 Euler 乘积，平滑为单位）。所以至少一个最大小子式非零，$D_k$ 满行秩，$Y_k=\operatorname{coker}D_k$ 有限。若 $v=\ell_OY_k$，Smith 形使余子式向量等于 $p^v$ 乘核的一位基再乘单位。因此
$$H^1(G_{K,S},T_k)\simeq O,\qquad g_k=p^v\cdot(\text{该 }O\text{-格的一位基}).\tag{3}$$
取 $N>\max(h,v)$。整 $H^1/p^N$ 向 $H^1(G_{K,S},T_k/p^N)$ 单射。其像为一自由 $O_N$，作为子模分裂，因为 $O_N$ 自内射。模 $p^N$ 真实 $g_k$ 的所有取值生成 $(p^v)$；有限群 $Y_k/p^N=Y_k$ 的零次 Fitting 理想也是 $(p^v)\ne0$ 于 $O_N$。

BSS §§6.3–6.4、Corollary 6.16 与 6.18 把原 Euler 系统送到实际 $\kappa^{(k,N)}$，它的无辅助导子分量就是 $g_k\bmod p^N$。按 Theorem 5.4(i) 对应的 rank-one KS 模在 $O_N$ 上自由一维，其任何生成元的零分量取值理想由 5.4(ii) 是上面相同的 $(p^v)$。若 $\kappa^{(k,N)}$ 为非单位倍，则其零分量取值落在 $(p^{v+1})$，与 (3) 和 $N>v$ 矛盾。故是实际 Robert 系统生成。Theorem 5.4(iii) 因此给
$$I_1(\kappa^{(k,N)})=\operatorname{Fitt}^{O_N}_1(Y_k/p^N).\tag{4}$$
这里没有任何关于权一严格群有限的假设。

## 5. 真正的单素导数和整降层

由 BSS Prop. 6.13，原 $D_{\mathfrak q}\bar c_{j,\mathfrak q}$ 不变且可下降。下降唯一，因在 $p$ 扩张 $K(\mathfrak q)$ 上 $H^0(K(\mathfrak q),T_j/p^b)=0$。在 §6.4 的修正分量公式中，单素矩阵对角元为 $0$，所以单素时较小子集项为 $0$，修正分量就是该 raw derivative 的下降再张量 $\sigma_{\mathfrak q}-1$。见 BSS Proposition 6.13 后所定义的零对角矩阵、随后对 $\kappa(c)_{\mathfrak n}$ 的因子和以及 Theorem 6.15；或 Ohshita §3.2 Definition 3.6、Lemma 3.7、Definition 3.8 对 raw derivative 的公式。按生成元识别 $O_b\otimes G_{\mathfrak q}\simeq O_b$，不引入任何 $p$ 次幂。BSS Definition 5.3 的 $I_1$ 因此真是上述导数取值之和。

对固定 $k$，高深度 $N$ 可容的每个 $\mathfrak q$ 亦在 $h$ 可容。用相同 $K(\mathfrak q)$ 和生成元的 $D_{\mathfrak q}$（不把射线群换成阶 $p^h$ 的商），投影系数把高层导数送至低层导数。相应 transverse 条件亦被保持。BSS Definition 5.27 后给 $I_i(\kappa^{(m+1)})O_m\subset I_i(\kappa^{(m)})$。在本 rank-one、单素情形，以下直接证明函子取值的精确降层，故毋须额外的全 KS 基变换假设。

记 $M_N=H^1_{\mathcal F(\mathfrak q)}(K,T_k/p^N)$，$M_h$ 同定义。对任意 $\phi_N:M_N\to O_N$，$\phi_N\bmod p^h$ 在 $\ker(M_N\to M_h)$ 恒零。事实上，全局系数短正合列 $0\to T_k/p^{N-h}\xrightarrow{p^h}T_k/p^N\to T_k/p^h\to0$ 说明此核中每个元都由 $p^{N-h}$ 杀死，因而其 $\phi_N$ 值属于 $O_N[p^{N-h}]=p^hO_N$。故 $\phi_N\bmod p^h$ 因子化于 $M_N$ 在 $M_h$ 中的实际像。$O_h$ 自内射使该形式延拓到完整 $M_h$。这给每一原高层取值还原后的低层实际取值，故
$$I_1(\kappa^{(k,N)})O_h\subset I_1(\kappa^{(k,h)}).\tag{5}$$
在深度 $h$，对每个可容 $\mathfrak q$，两权的系数、对偶系数、可容素集、有限与横截条件、群环导数以及 §2 的原未求导的射线类逐一相等。故 $I_1(\kappa^{(k,h)})=J_h$，而 $Y_k/p^h=H^2(G_{K,S},T_k/p^h)=Y_1/p^h$。Fitting 的基变换与 (4)–(5) 遂给 $\operatorname{Fitt}_1(Y_1/p^h)\subset J_h$。反包含直接由同一 BSS Theorem 5.4(iii) 或 Corollary 6.18(ii) 应用于实际权一系统及 §1 对偶 Selmer 的识别给出。得到 (1)。有限 $O_h$-模中非零元可被某 $O_h$-线性形式非零探出（可在它生成的循环子模上一开始选再延拓），所以 $J_h$ 非零严格等价于某一个原单素导数非零。证毕。

## 范围

本定理把真实权一单辅助素数 Robert 导数的全部取值理想，与原曲线严格群的第一次 Fitting 理想逐深度比较。没有把任一指定有理点、选定的 Kummer 测试列、或某个算术 Mellin 导数等同于 $z_{h,\mathfrak q}$。要完成无穷素数命题，仍须证明至少一条曲线在无穷多个研究素数上有某个单射线导子使上述具体类非零。


私库参照：R2032 的完整结论在提交 51018e1aef9339ad3a08ab6c79f0cc9a56f03f58 的 topics/bsd-selmer-to-analytic-rank/results/R2032-all-prime-cyclotomic-norm-defect-and-rank-zero-higher-Fitting-certificate.md；该参照只比较两个见证的存在性，不参与式 (1) 的证明。
