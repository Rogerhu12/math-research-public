# R1864　全部真 Cartan 主极化族在固定真代数子集外的比例趋于一

2026-12-04，Astra-serre-c6b3cebf-20261204。**可信度：已证明（下列真实图族及渐近量词内）；没有证明反例列存在，也没有证明 Serre 一致性。**

在 R1858、R1863 的真实非 CM $E/\mathbf Q$、$p>37$、非分裂 Cartan 正规化子情形，置
$$
 S_p=\{g\in C_0\setminus\mathbf F_p:N(g)=-1\},\qquad
 X(g)=[E^2/\Gamma_g,\lambda_g]\in\mathcal A_2(\mathbf Q),\qquad
 P(E,p)=\{X(g):g\in S_p\}.
$$
每个粗模点恰有四个原参数，$|S_p|=p-(\frac{-1}{p})$。因此只依赖粗点的性质在两个集合上的比例相同。

**定理。** 对任一固定真代数闭集 $Z\subsetneq\mathcal A_{2,\mathbf C}$ 和任意 $\eta>0$，存在与 $E,K$ 无关的 $p_0(Z,\eta)$，使每个 $p>p_0$ 的真实输入满足
$$
 \frac{|P(E,p)\cap Z|}{|P(E,p)|}<\eta .                           \tag{1}
$$
若实际异常素数有无界列，各输入的全部主极化的并必在三维 $\mathcal A_2$ Zariski 稠密。这里不固定迹、不加额外素数同余条件。任一固定非零 Siegel 模形式在全族中非零的比例亦趋一；不据此断言某个预先指定的单一主极化必避零。

## 1. 已有曲线界与固定 Humbert 曲面

R1861 给每条固定代数曲线上的全部真实 $p$ 有界，允许 $E,K$ 变化。该定理使用 Cadoret–Tamagawa II 的有界次数闭点定理、固定3级精细提升，以及真实图最小椭圆极化次数恰为 $p$。所以维数至多一的固定闭集在大 $p$ 时无真实点。

这亦适用于复系数曲线。若一条不可约复曲线只有有限多个代数点，每个真实点由最小椭圆度恢复唯一 $p$；若有无限多个代数点，它们稠密。逐次固定多项式次数，对这些点的评价矩阵在 $\overline{\mathbf Q}$ 上，其零空间生成该次数的曲线理想。用有限个理想生成元得曲线下降至 $\overline{\mathbf Q}$，再至某数域，即可用 R1861。

在非 CM 图上，全部自伴整自同态拉回为对称整数矩阵 $U$。整性由 $pU$ 模 $p$ 的像含于非标量图得出，见 R1863 §2。若粗点在固定原始 Humbert 曲面 $H_d$ 上，取其判别式为 $d$ 的原始自伴方向，写
$$
 U=\begin{pmatrix}a&b\\b&e\end{pmatrix},\qquad
 u=e-a,\qquad u^2+4b^2=d,\qquad
 u\equiv b\,\operatorname{Tr}(g)\pmod p.                          \tag{2}
$$
末式由保持原图及 $g^2=g\operatorname{Tr}(g)+1$ 得。$p>\sqrt d$ 时 $b=0$ 不可能：它会迫 $p\mid u$ 而 $u^2=d>0$。固定 $d$ 只有有限多个整数 $(u,b)$，每对限定一个迹，继而至多两个 $g$。故 $|P(E,p)\cap H_d|=O_d(1)$，这部分比例趋零。

将 $Z$ 分成有限个不可约分量后，只需处理一条固定、不是 Humbert 曲面的不可约曲面 $Y\subset\mathcal A_{2,\mathbf C}$。

## 2. 真曲面的单周与所有固定高次 Hecke 覆盖

$Y$ 的非常一般点在所有 $H_d$ 之外：可数个不同曲面与 $Y$ 各只交于至多一维闭集。此点没有非标量 Rosati 自伴有理自同态，因为清分母并取原始方向即可给一个 Humbert 判别式。如果面非简单，椭圆因子及其极化正交补给非标量自伴幂等元。如果面简单，Moonen–Zarhin §2.2 的四种可能为 $\mathbf Q$、实二次域、在实处劈裂的四元数除代数、四次 CM 域。后三者的 Rosati 固定部分都不只标量；四元数的正对合在实分裂矩阵代数中为正定转置型，固定维数三。所以泛 $\operatorname{End}^0=\mathbf Q$，同节给 Hodge 群 $\operatorname{Sp}_{4,\mathbf Q}$，泛 Mumford–Tate 导群亦是它。

在辛满3级精细模上取 $Y$ 原像的一个支配分量，正规化并取光滑稠密开集 $W$。缩小 $Y$ 后每一点有 $W$ 提升，所删仅有限条曲线。$W$ 上有实际万有阿贝尔概形及其可极化整权一变分。André §5 Theorem 1 给几何拓扑单周 $\Gamma$ 的 $\mathbf Q$-Zariski 闭包单位成分为泛 Mumford–Tate 导群的连通正规子群。$\operatorname{Sp}_4$ 几乎单，故它或平凡或全部。

平凡情形不可能。此时单周群有限，在相应有限 étale 覆盖上周期映射可提升到 $\mathfrak H_2$。Cayley 变换把它放入有界域。若映射非恒，取非零微分处的一条一般代数截面曲线，得非恒光滑代数曲线到该有界域的全纯映射。其每个坐标在光滑射影紧化的有限缺点有界，遂可延拓，进而为常数，矛盾。模映射支配 $Y$，确非恒。因此 $\Gamma\subset\operatorname{Sp}_4(\mathbf Z)$ Zariski 稠密。它也有限生成，因为光滑复拟射影簇有有限 CW 同伦型。

Matthews–Vaserstein–Weisfeiler §7.5 于是给：除有限个 $\ell$ 外，$\Gamma$ 的 $\ell$-进闭包为 $\operatorname{Sp}_4(\mathbf Z_\ell)$。所用群连通、单连通、绝对几乎单；已有整群包含使原文的“包含整点”在此为等号。特别同一个良好 $\ell$ 对每个 $n\ge1$ 都给模 $\ell^n$ 满像。

记 $T_{\ell^n}$ 为核属于 $(\mathbf Z/\ell^n)^4$ 中自由秩二 Lagrangian 直和因子的 Siegel 对应，极化乘子为 $\ell^n$。这里仅取这一 elementary-divisor 类型。辛群在这些核上传递：在有限局部主理想环上，逐基选配对为一的对偶，再取正交补，得到辛基。因而在 $W$ 上以这些核为纤维的有限 étale 覆盖对每个 $n$ 都连通且不可约。

其到粗模对应的像给 $T_{\ell^n}$ 在 $Y$ 上的整个支配部分。确对一般 $y$ 任选一个精细提升，$y$ 的任一核都可拉回该提升，所以没有只取部分 Hecke 分支。两投影有限，核随局部解析变形延拓；也可仅在上述稠密开集论证，并把余下曲线交由 R1861。这处理了粗模稳定子及满3级分歧，不假定各核有理。

## 3. 固定真曲面与其同 Hecke 邻点的交至多为曲线

在 $\operatorname{Sp}_4(\mathbf Z)\backslash\mathfrak H_2$ 上，这一对应来自
$$
 H=\operatorname{diag}(I_2,\ell^nI_2).
$$
标准辛换位将 $H$ 共轭为 $\ell^nH^{-1}$，故逆步模中心也在同一双陪集中。完整正向 Hecke 轨道包含 $\langle\operatorname{Sp}_4(\mathbf Z),H\rangle$ 在商中的轨道，而后者在复拓扑中稠密。具体，共轭整上、下对称幺幂矩阵得到参数 $\ell^{-nk}B$，$B$ 任意对称整矩阵，$k\ge0$。其闭包包含全部实上、下对称幺幂子群。二者生成连通的 $\operatorname{Sp}_4(\mathbf R)$：李括号给 $\operatorname{diag}(BC,-CB)$，对称实矩阵之积张满 $M_2(\mathbf R)$。该实群在 $\mathfrak H_2$ 上传递，稠密性得证。

对每个固定 $n$ 令
$$
 Z_n=\{y\in Y:\text{有一个 }T_{\ell^n}\text{ 邻点仍在 }Y\}.
$$
有限性使 $Z_n$ 闭。若它支配 $Y$，在第2节不可约且有限的 Hecke 覆盖上，“第二投影在 $Y$ 内”的闭子集支配 $Y$；同维数使它为整个覆盖。于是 $T_{\ell^n}(Y)\subset Y$，与上述轨道稠密矛盾。所以 $\dim Z_n\le1$。将先前缩开所删曲线加回仍为固定至多一维闭集。R1861 对每个这样的集合给全部真实 $p$ 的界。

## 4. 同一完整图族内的显式 Hecke 置换

取一个第2节良好且 $\ell\equiv1\pmod4$ 的素数，写 $\ell=a^2+b^2$。置
$$
 M=\begin{pmatrix}a&b\\-b&a\end{pmatrix},\qquad
 M\cdot g=\frac{-b+ag}{a+bg}.
$$
对每个 $p\ne\ell$，分母可逆，输出非标量。分子范数为
$b^2-ab\operatorname{Tr}(g)-a^2$，是分母范数的负值，故输出仍在 $S_p$。逆矩阵给逆置换。$M$ 把 $\Gamma_g$ 送至 $\Gamma_{M\cdot g}$，且 $M^tM=\ell I$，所以降到同一输入图族中的真实 $(\ell,\ell)$ 同源，拉回极化为 $\ell\lambda_g$。

对 $n\ge1$，$M^n$ 的两 Gaussian 系数是 $(a+bi)^n$ 的实、虚部，彼此互素。若某有理素数同时整除，则由范数它只能是 $\ell$；但 $(a+bi)^n$ 不被互素的共轭 Gaussian 素元整除，因此也不被有理整数 $\ell$ 整除。故 Smith 不变因子为 $1,\ell^n$，在 $E^2$ 上的核为 $E[\ell^n]$，是满挠中的自由秩二直和因子。$p$ 图商在 $\ell$ 挠上为同构，下降同源的极化乘子为 $\ell^n$，其核正是所要求的 Lagrangian 直和因子。因此
$$
 X(M^n\cdot g)\text{ 是 }X(g)\text{ 的一个 }T_{\ell^n}\text{ 邻点}. \tag{3}
$$
置换只需在 $S_p$ 上使用，无须在四元去重后仍给单值映射。

## 5. 不交平移给全部比例

任给 $L\ge1$。对 $n=1,\ldots,L$ 的有限多个 $Z_n$，R1861 同时给阈值 $p_L(Y,\ell)$。充分大的实际 $p$ 不存在 $g\in S_p$ 使 $X(g)$ 与 $X(M^n\cdot g)$ 都在 $Y$。记
$$
 A_p=\{g\in S_p:X(g)\in Y\}.
$$
那么 $A_p,M^{-1}A_p,\ldots,M^{-L}A_p$ 两两不交：若第 $i,j$ 个相交，将参数乘 $M^i$ 就得到差次 $j-i$ 的禁配对。于是
$$
 |A_p|/|S_p|\le1/(L+1).
$$
$L$ 任意，故比例趋零；阈值不依赖原 $E,K$。加上第1节及 $Z$ 的有限个分量得 (1)。

这使用每一个真实图在同包内的明确 Gaussian Hecke 邻点及曲线的真实算术界。没有把一般候选点、任意单一主极化或抽象有限集套进该界。该定理使一个假设的无界反例列无法容纳于固定真代数子集；它仍允许在整个三维空间稠密，故主目标继续开放。

## 原始来源与适用位置

- B. J. J. Moonen、Yu. G. Zarhin，*Hodge classes on abelian varieties of low dimension*，Math. Ann. 315 (1999)，§2.2；四种简单曲面及 $\operatorname{End}^0=\mathbf Q$ 时的辛 Hodge 群。[作者原文](https://arxiv.org/pdf/math/9901113)
- Yves André，*Mumford-Tate groups of mixed Hodge structures and the theorem of the fixed part*，Compos. Math. 82 (1992)，§5 Theorem 1、§6 Remark 1；可极化几何变分的连通单周正规性。[刊本](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf)
- C. R. Matthews、L. N. Vaserstein、B. Weisfeiler，*Congruence properties of Zariski-dense subgroups I*，Proc. London Math. Soc. (3) 48 (1984)，514–532，§7.5（及 §8.1）；同一良好素数的完整局部闭包。[作者存档](https://weisfeiler.com/boris/papers/1984-plms.pdf)
- A. Cadoret、A. Tamagawa，*A uniform open image theorem for ℓ-adic representations, II*，Duke Math. J. 162 (2013)，2301–2344，Theorem 1.1、§4.1.2；在真实图上的全部下降及最小椭圆度处理已于 R1861 给出。[作者原文](https://webusers.imj-prg.fr/~anna.cadoret/UOI2.pdf)
