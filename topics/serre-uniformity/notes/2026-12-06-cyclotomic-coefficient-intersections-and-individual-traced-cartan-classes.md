# 原旋转的系数域交、全部可分离矩及逐环类真迹

2026-12-06。沿用[满幂真迹矩](2026-12-06-full-cartan-order-divisibility-of-the-two-traced-hecke-moments.md)的实际曲线、$C_N=\langle\sigma\rangle$、原二邻差 $w$、共同整测试 $T_c$ 及 $P(X)=\sum_{0\le c<N}T_cX^c$。这里 $(N,6)=1$、$N\mid p+1$，每个 $T_c$ 已在素水平完整取迹并按 Emerton 同构移入整 Hecke 环，要求与前稿相同的所有整性。固定 $\ell\mid N$ 与其系数环 $O$；令 $e$ 为尖 Hecke 环在 $O$ 上的一个整局部块或若干块之和，也可取 $1$。每个复新形式 $g$ 取固定系数嵌入，对应的 Hecke 特征在 $e$ 上非零时记 $g\mid e$；$K_g=\mathbf Q(a_m(g):m\ge1)$ 取该嵌入。令
$$
 \Gamma=\bigcap_{g\mid e}
 \mathrm{Gal}\bigl(\mathbf Q(\zeta_N)/(K_g\cap\mathbf Q(\zeta_N))\bigr)
 \ \subseteq(\mathbf Z/N)^\times,\qquad h_\ell=\#(\Gamma\bmod\ell).
$$
则对每个 $1\le k\le h_\ell$，有完整满幂
$$
 e\left(\sum_{c=0}^{N-1} c^kT_c\right)w
       \in N(\mathscr B\otimes O). \tag{1}
$$
所有 $K_g$ 全实，复共轭属于 $\Gamma$，所以总含前稿的一、二矩。当 $N=\ell$ 为素数且 $K_g\cap\mathbf Q(\zeta_\ell)=\mathbf Q$ 对每个 $g\mid e$ 成立时，更直接有
$$
                  e T_c w\in\ell(\mathscr B\otimes O)
                 \quad\text{对每一个 }c\in\mathbf Z/\ell . \tag{2}
$$
从而此块只需有一个原环类的**素水平真迹算子**对 $w$ 作用非零模 $\ell$ 即可否定原点。其选择不再要求先找到一个特定旋转角色。本稿没有断言该单位已经存在。

## 1. 用有理代数点格搬运同一个新形式

前稿由原 $\lambda_N$ 及两个真实邻点给 $F=KH_2,\ H=F H_N$ 上的循环上同调类 $\gamma$。先取其在 $H^1(C_N,A(H)/\mathrm{tors})$ 的像，再取**有理点格** $A(H)/\mathrm{tors}$ 内的范数零代表。以 $\mathbf Z[1/6]$ 上的 $S_3$ 标准幂等元投影得到 $x$；没有先选只能在一个 $\ell$ 进嵌入定义的非有理向量。用该 $x$ 计算 $\ell$ 进原类是正确的，因前稿已证 $A(H)[\ell]=0$。素水平 Hecke、$C_N$、$S_3$ 均在这个有理格上作用。必要时把 $e$ 的系数放在原系数 DVR 的有限扩张中；下文只在特征零完成分解后使用 $e$。

若 $x_{g,\chi}\ne0$，则对每个 $a\in\Gamma$ 也有 $x_{g,\chi^a}\ne0$。的确，$\mathbf Q(\zeta_N)/\mathbf Q$ 为 Galois 扩张；限制 $\mathrm{Gal}(\overline{\mathbf Q}/K_g)$ 到它的固定域恰为 $K_g\cap\mathbf Q(\zeta_N)$，故能选一个固定 $K_g$、在单位根上作用为 $a$ 的自同构。这个自同构作用于有理点格张量的**系数**，固定 $x$、$g$ 的全体 Hecke 特征值及标准表示的有理结构，送 $\chi$ 分量到 $\chi^a$。可对不同 $g$ 分别选自同构。无需把一个 $\ell$ 进局部块先当作绝对 Galois 稳定的有理块。

当 $\chi\ne1$ 时，上述实际非挠分量给 $L(g\otimes\mathrm{Ind}\,\chi^a\otimes B,1)=0$，由前稿/R1999 在好超奇异二扭支的解析逆否；这一步没有要求任何 $\chi$ 一定出现。另一方面，$P(\chi^a(\sigma))$ 的非零 $g$ 分量必须给同一中央值非零。因此固定块上每个 $a\in\Gamma$ 都有
$$
       eP(\sigma^a)x=0. \tag{3}
$$
这是在一个固定 $g$ 的不同原旋转之间搬运实际 MW 支撑。未对共同高层、未取迹的部分 theta 作此推断。

## 2. Vandermonde 分离

取 $k\le h_\ell$，从 $\Gamma$ 中取 $k$ 个模 $\ell$ 两两不同的单位 $a_1,\dots,a_k$，取正整数代表。矩阵 $(a_i^j)_{1\le j,i\le k}$ 的行列式是诸 $a_i$ 与 Vandermonde 差的乘积，属 $\mathbf Z_{(\ell)}^\times$。故可选 $d_i\in\mathbf Z_{(\ell)}$，使 $\sum_i d_i a_i^j=0$ 对 $1\le j<k$ 成立，而 $\sum_i d_i a_i^k=k!$。这里 $k\le\ell-1$。置
$$
 D_k(X)=\sum_i d_iP(X^{a_i}).
$$
$P(1)=0$ 给 $D_k(1)=0$。在一处的第 $j$ 导数使用下降阶乘 $(a_ic)_j$，这是 $a_i$ 的无常数项次数 $j$ 多项式（$j>0$）。所以 $D_k$ 被 $(X-1)^k$ 整除，且
$$
 \left.\frac{D_k(X)}{(X-1)^k}\right|_{X=1}
       =\sum_{c=0}^{N-1} c^kT_c .
$$
对每个非平凡 $\chi$，(3) 的逐分量证明允许在特征零除以 $(\chi(\sigma)-1)^k$。平凡分量本来就是零，故整个 $e(D_k/(X-1)^k)(\sigma)x$ 在自由点格里为零。循环上同调中 $\sigma=1$，再用同一原 $p$ 位满阶 $\ell^{v_\ell(N)}$ 的节点插值即给 (1)。$c$ 如换作 $c+Nm$，其 $k$ 次幂之差为 $N$ 倍。

## 3. 逐类及一族系数域自动分离的原素数

当 $N=\ell$ 素且该块全部系数域交均为 $\mathbf Q$，$\Gamma=(\mathbf Z/\ell)^\times$。可用 (1) 的 $1\le k\le\ell-1$ 加上 $P(1)=0$，对全部 $\ell$ 个剩余类的 Vandermonde 矩阵求逆得到 (2)。还有特征零的解释：若某个 $g\mid e$ 有任意一个 $x_{g,\chi}\ne0$，则在该 $g$ 的同一嵌入处，$P_g$ 在每个非平凡 $\ell$ 次单位根都为零；它在一处也为零而次数小于 $\ell$，所以在该 $g$ 有 $T_c(g)=0$ 对全部 $c$ 成立。这不假设 $T_c$ 的系数被搬运单位根的自同构固定。

例如设 $p=4\ell-1$ 且 $\ell=2q+1$，三者 $p,\ell,q$ 均为素数且 $p>37$。$\mathbf Q(\zeta_\ell)^+$ 的次数是素数 $q$。任何素水平 $K_g$ 全实、次数至多 $g(X_0(p))\le(p+1)/12=\ell/3<q$。于是对每个 $g$ 自动有 $K_g\cap\mathbf Q(\zeta_\ell)=\mathbf Q$，(2) 可取整个尖 Hecke 空间。$(p,\ell,q)=(331,83,41)$ 是一个素数参数例；未要求也未证明这类三素数组有无穷多组。该例不给实际原非 CM 异常曲线。对其他 $p$，同一判据可按检测到的原整块与实际系数域使用。