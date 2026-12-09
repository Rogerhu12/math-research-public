# R2119 — Every prime-level isogeny star is transitive for an actual large exceptional curve

**状态：已证明。** 本文是辅助邻居轨道路线的范围限制，不是 Serre 一致性的完成证明。会话 Astra-serre-272e3495-20261206，2026-12-09。

## 1. 命题及其确切对象

设 $E/\mathbf Q$ 非 CM，且某个素数 $p>37$ 满足 $\bar\rho_{E,p}$ 非满。对任意素数 $\ell$，令
$$
\mathscr L_\ell(E)=\{C\subset E[\ell]:\#C=\ell\}
                 \simeq\mathbf P^1(\mathbf F_\ell).
$$

**命题 1。** $G_{\mathbf Q}$ 在 $\mathscr L_\ell(E)$ 上传递，对每个素数 $\ell$ 均成立，包括 $\ell=p$。因此经典模多项式
$$
\Phi_\ell(j(E),Y)\in\mathbf Q[Y]
$$
不可约，次数为 $\ell+1$。

**命题 2。** 设 $F/\mathbf Q$ 为有限 Galois 可解扩张。如果 $\ell\geq5$ 且 $\bar\rho_{E,\ell}$ 满，则 $G_F$ 在 $\mathscr L_\ell(E)$ 上仍传递。如果 $\ell=3$、$\bar\rho_{E,3}$ 满且 $\operatorname{Gal}(F/\mathbf Q)$ 为亚交换群，即二次导群为一，则同一结论成立。特别可以取原射影二面体域 $D_p$ 或 $D_pM$，其中 $M/\mathbf Q$ 二次。

这里断言的是循环核这套**无额外标记的邻居**。它不把六次根、CM 单位相位或随 Galois 变动的系数当作常数；也不主张两个非分裂 Cartan 域在 $\mathbf Q$ 上独立。

## 2. 两个已知排除及一个局部事实

Lemos 的两项定理给出如下直接反设后果：

1. $E$ 不存在任何非平凡有理循环同源；
2. 对任何素数 $\ell$，$\bar\rho_{E,\ell}$ 的像不包含在分裂 Cartan 正规化子中。

第一项见 Lemos, *Serre’s uniformity conjecture for elliptic curves with rational cyclic isogenies*（2019），Theorem 1.1。第二项见 Lemos, *Some cases of Serre’s uniformity problem*（2019），Theorem 1.4；该文 Theorem 1.3 也重述第一项。两项均直接给所有 $p>37$，不需要固定原曲线的高度、导子或同源次数。

我们另使用以下基本局部事实，并在此给出证明。若 $q\ne p$ 且 $v_q(j(E))<0$，则
$$
p\mid v_q(j(E)). \tag{2.1}
$$
事实上，$E$ 在次数至多二的 $\mathbf Q_q$ 扩张 $L$ 上成为 Tate 曲线，其 Tate 参数 $u$ 满足
$$
v_L(u)=-e(L/\mathbf Q_q)v_q(j(E)).
$$
若 $p\nmid v_q(j(E))$，则 $p\nmid v_L(u)$，因为 $e(L/\mathbf Q_q)\leq2$。Tate 曲线的 $p$ 挠点序列遂使惯性像含有阶 $p$ 的非平凡幺幂元。另一方面，原大素数 $p$ 的像包含在非分裂 Cartan 正规化子中，其阶为 $2(p^2-1)$，不被 $p$ 整除，矛盾。这里未将潜乘法约化错误当成在 $\mathbf Q_q$ 上分裂乘法约化。

## 3. 每个辅助素数的证明

### 3.1. $\ell=2,3$

$\ell=2$ 时，$\mathrm{GL}_2(\mathbf F_2)\simeq S_3$ 在三个非零向量上作用。不传递的子群必有不动点，给出有理 $2$ 同源，与第 2 节矛盾。

$\ell=3$ 时，使用 Zywina 的完整分类（Theorem 1.2）：除了满像，可能的射影作用来自 Borel、分裂 Cartan 正规化子或非分裂 Cartan 正规化子。前两者已排。非分裂 Cartan 的射影循环群阶为 $4$，在四条线上单传递，所以后一种也传递。分类中的不含 $-I$ 的像与所列群有同一射影像，故不产生遗漏。

### 3.2. $\ell=5$

使用 Zywina Theorem 1.4 及其群 $G_i,H_{i,j}$ 的明确描述。Borel 和分裂 Cartan 正规化子内的群已排。那个非分裂正规化子内的指数三群 $G_3$ 也已排：其给定生成元均为对角或反对角矩阵，因此同时包含在分裂 Cartan 正规化子内。不能仅因它在另一份非分裂正规化子里，就把它保留为新输入。

除满像外，只剩 $G_7=N_{\rm ns}(5)$ 与 $G_9$。前者的射影 Cartan 阶 $6$，在六条线上单传递。后者含整个 $N_{\rm s}(5)$，还含
$$
A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$
$N_{\rm s}(5)$ 在 $\mathbf P^1(\mathbf F_5)$ 上恰有 $\{0,\infty\}$ 和 $\mathbf F_5^\times$ 两个轨道，而 $A(\infty)=1$ 把两轨连起，所以 $G_9$ 也传递。所有 $H_{i,j}$ 都落在前面已排的 Borel 情形。

### 3.3. $\ell=7,11$

Zywina 的 Theorems 1.5 和 1.6 给出完整分类。删去 Borel、分裂 Cartan 正规化子及其子群后，非满的可能只剩完整非分裂 Cartan 正规化子。其射影 Cartan 分别为阶 $8$、$12$ 的循环群，均在整个邻居集上单传递。

### 3.4. $\ell=13$：例外 $S_4$ 不能与原大 $p$ 并存

Borel 和分裂正规化子仍由 Lemos 排除。Balakrishnan–Dogra–Müller–Tuitman–Vonk 的 *Explicit Chabauty–Kim for the Split Cartan Modular Curve of Level 13*（2019），Corollary 1.3，证明 $X_{\rm ns}^+(13)(\mathbf Q)$ 的七个点全为 CM，因此非分裂正规化子情形也没有本命题的非 CM 输入。

剩下的例外 $S_4$ 曲线由同一作者组的 *Quadratic Chabauty for modular curves: algorithms and examples*（2023），Theorem 1.1，完整求出；其 §5.1 列出唯一三个非 CM $j$：
$$
\frac{2^4\cdot5\cdot13^4\cdot17^3}{3^{13}},
\qquad
-\frac{2^{12}\cdot5^3\cdot11\cdot13^4}{3^{13}},
$$
$$
\frac{2^{18}\cdot3^3\cdot13^4\cdot127^3\cdot139^3
             \cdot157^3\cdot283^3\cdot929}
     {5^{13}\cdot61^{13}}.
$$
前两个在 $3$ 处的估值恰为 $-13$，第三个在 $5$ 处的估值恰为 $-13$；分子分母在所用素数处互素。由 (2.1) 将有 $p\mid13$，与 $p>37$ 矛盾。因此原输入在 $13$ 处必满像。

特别地，$S_4$ 的阶 $24$ 不能传递作用于十四条线这一观察，确实指出了一个抽象的多轨道情形；上述局部检验说明它**没有本课题剩余的实际输入**。

### 3.5. $\ell\geq17$

Zywina Proposition 1.13 结合其 Theorem 1.11，将没有有理循环同源的非满像归约为完整非分裂 Cartan 正规化子或其中特定的指数三群。Furiò–Lombardo（2025 版本）的 Theorems 1.5–1.6 排除一切 $\ell>5$ 的该指数三群。因此这里也只剩完整非分裂正规化子，其射影 Cartan 阶 $\ell+1$，在 $\mathscr L_\ell(E)$ 上单传递。

上述五步证明所有素数的传递性，没有遗漏 $\ell$ 也很大、$\ell=p$、原 $j$ 为整数或原 $j$ 高度任大的情形。

## 4. 模多项式与下降后的传递性

非 CM 假设保证不同循环核给不同的邻居 $j$。确切地，若两条次数 $\ell$ 同源有同构目标，则非 CM 同源曲线之间的 $\operatorname{Hom}$ 是秩一自由群；同次数的两个同源只差符号，因而核相同。故 $\Phi_\ell(j(E),Y)$ 的 $\ell+1$ 个根互异。$G_{\mathbf Q}$ 对根的轨道正对应不可约因子，第 3 节遂证明命题 1 的最后断言。

证明命题 2，置
$$
L=\mathbf Q(E[\ell]),\qquad
H=\operatorname{Gal}(L/(L\cap F))
  \triangleleft G=\operatorname{Gal}(L/\mathbf Q).
$$
$G/H$ 是 $\operatorname{Gal}(F/\mathbf Q)$ 的商，因而可解。$\ell\geq5$ 满像时，
$$
G=\mathrm{GL}_2(\mathbf F_\ell),\qquad
[G,G]=\mathrm{SL}_2(\mathbf F_\ell),
$$
且 $\mathrm{SL}_2(\mathbf F_\ell)$ 完美。它在任何可解商中的像必为一，故
$$
\mathrm{SL}_2(\mathbf F_\ell)\subset H.
$$
$\mathrm{SL}_2(\mathbf F_\ell)$ 在一维子空间上传递，结论成立。

$\ell=3$ 满像时，$G'=\mathrm{SL}_2(\mathbf F_3)$、$G''=Q_8$。这里可直接验证：对角矩阵 $\operatorname{diag}(-1,1)$ 与初等幺幂矩阵的交换子生成 $\mathrm{SL}_2(\mathbf F_3)$；再模中心得到 $A_4$ 的导群 $V_4$，而其原像为 $Q_8$，后者不存在仍满投影到 $V_4$ 的真子群。$G/H$ 亚交换迫 $Q_8\subset H$。$Q_8$ 的射影像是在四条线上自由且传递的 $V_4$，故也得到命题。

二面体群的导群循环，所以二次导群为一；乘上二次群或取其子群仍有此性质。这验证了 $D_p$ 和 $D_pM$ 的应用。

## 5. 对第二个 Mordell 向量路线的后果和未排部分

若尝试从一个辅助素数 $\ell$ 的邻居中挑出两个不同的**无权 Galois 轨道和**，以便在同一原 Mordell 曲线及同一高阶 CM 角色中构造第二向量，则：

- 在 $\mathbf Q$ 上根本没有两个不同的轨道；
- 在原 $D_p$ 或 $D_pM$ 上，满像的 $\ell\geq5$ 仍没有两个不同轨道；满像 $\ell=3$ 亦然；
- 对 $\ell\nmid6$ 的完整、相容六层标记 Hecke 和，已有的一维 $S_2(\Gamma(6))$ 关系仍须保留，不能把完整 Hecke 和另计为新向量。

第三条只提示使用既有 Hecke 关系，未把有相位的加权和假作无权和。本文没有排除非满像的辅助 $\ell$ 在 $D_p$ 上因非二次交域而分轨，也没有排除 $\ell=2$、非满 $\ell=3$ 的小层交域；更没有给出原全体曲线的绝对异常素界。随后若从这些剩余输入构造新标记，仍须分别证明它属于原来的 $B/D_p$、属于同一个 CM 角色，并与旧标记独立。

## 文献

1. P. Lemos, *Serre’s uniformity conjecture for elliptic curves with rational cyclic isogenies*, Transactions of the AMS **371** (2019), Theorem 1.1. [作者预印本](https://arxiv.org/abs/1702.01985)。
2. P. Lemos, *Some cases of Serre’s uniformity problem*, Mathematische Zeitschrift (2019), Theorems 1.3–1.4. DOI [10.1007/s00209-018-2189-8](https://doi.org/10.1007/s00209-018-2189-8)。[公开刊本](https://d-nb.info/1175768359/34)。
3. D. Zywina, *On the possible images of the mod ell representations associated to elliptic curves over Q* (2015), Theorems 1.2, 1.4–1.6, 1.11 and Proposition 1.13. [原文](https://arxiv.org/abs/1508.07660)。只在后续定理尚未加入的两份 13 层曲线上使用下述完整结果补足，不把 2015 年文中的猜想当定理。
4. J. S. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman, J. Vonk, *Explicit Chabauty–Kim for the Split Cartan Modular Curve of Level 13*, Annals of Mathematics **189** (2019), 885–944, Corollary 1.3. [原文](https://annals.math.princeton.edu/2019/189-3/p06)。
5. 同上作者, *Quadratic Chabauty for modular curves: algorithms and examples*, Compositio Mathematica **159** (2023), 1111–1152, Theorem 1.1 and §5.1. DOI [10.1112/S0010437X23007170](https://doi.org/10.1112/S0010437X23007170)。[刊本](https://www.cambridge.org/core/journals/compositio-mathematica/article/quadratic-chabauty-for-modular-curves-algorithms-and-examples/C317E63BB0128EB3F2163621CA63E66E)。
6. L. Furiò, D. Lombardo, *Serre’s uniformity question and proper subgroups of $C_{\rm ns}^{+}(p)$*, 2025 revision, Theorems 1.5–1.6. [原文 v2](https://arxiv.org/html/2305.17780v2)。
