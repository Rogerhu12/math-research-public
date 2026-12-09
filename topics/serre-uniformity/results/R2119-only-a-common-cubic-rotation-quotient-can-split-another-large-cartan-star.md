# R2119 — Only a common cubic rotation quotient can split another large Cartan star

**状态：已证明。** 本文继续[单素层传递性](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md)的真实交域问题。会话 Astra-serre-272e3495-20261206，2026-12-09。结论不排除共同 $S_3$ 域，也不排除原孤立的大异常素数。

## 1. 定理

设同一非 CM $E/\mathbf Q$ 在两个不同素数 $p,\ell>37$ 上均非满。由已经使用的完整非分裂像定理，两处线性像都是 $C_{\rm ns}^{+}$。令
$$
D_r=\overline{\mathbf Q}^{\ker(\mathbf P\bar\rho_{E,r})},
\qquad K_r=D_r^{C_{r+1}}\quad (r=p,\ell).
$$
故 $\operatorname{Gal}(D_r/\mathbf Q)$ 是阶 $2(r+1)$ 的二面体群。置 $L=D_p\cap D_\ell$。

**定理。** 以下只有三种可能：
$$
L=\mathbf Q,\qquad L/\mathbf Q\text{ 为虚二次},\qquad
\operatorname{Gal}(L/\mathbf Q)\simeq S_3.                 \tag{1.1}
$$
前两种情形，$G_{D_p}$ 在 $E[\ell]$ 的全部 $\ell+1$ 条线上仍传递。第三种情形必有
$$
K_p=K_\ell,\qquad p\equiv\ell\equiv2\pmod3,              \tag{1.2}
$$
且 $G_{D_p}$ 在这些线上恰有三个轨道，各有 $(\ell+1)/3$ 个元素。交换 $p,\ell$ 也成立。

在第三种情形，两处 $E$ 均有三次型潜好约化：最小好化扩张的惯性次数
$$
e_p,e_\ell\in\{3,6\}.                                    \tag{1.3}
$$
记 $b_r$ 为自身 $r$ 处线性惯性在非分裂 Cartan 中的指数。则
$$
b_p=1\ \Longleftrightarrow\ v_3(\ell+1)=1,
\qquad
b_\ell=1\ \Longleftrightarrow\ v_3(p+1)=1.                \tag{1.4}
$$
每个 $b_r$ 都为 $1$ 或 $3$；$b_r=3$ 还迫 $v_3(r+1)=1$。特别地，$9\mid p+1$、$9\mid\ell+1$ 不能同时发生于共同 $S_3$ 情形。

本文的域是实际射影域 $D_p$。若 $K_p=M=\mathbf Q(\sqrt{-3})$，则 $D_pM=D_p$，定理直接适用于该原 CM 解析域。对一般 $K_p\ne M$，不把添入 $M$ 后的交域无偿当成同一个域。§6 另处理小辅助 $5$ 的例外 $S_4$ 像。

## 2. 自身素数处的局部输入及指数三的精确限制

对任一 $r>37$ 的原非分裂输入，$E$ 在 $r$ 潜好且潜超奇异。在最大不分歧扩张 $Q_r^{\rm nr}$ 上，最小好化扩张 $T$ 为驯循环，次数
$$
e=e_r\in\{1,2,3,4,6\}.
$$
潜普通的可能由惯性射影阶排除：它会给阶 $(r-1)/\gcd(e,r-1)$ 的元素，而非分裂正规化子内的射影元素阶均整除 $r+1$，从而 $r-1\mid2e\le12$，与 $r>37$ 矛盾。

所需标准惯性计算可按 Furiò–Lombardo v2 的 Theorem 3.1 证明逐项使用，其引用的是 Serre 1972 的 §1 Propositions 10–11 和 §5.6。在上述潜超奇异分支，
$$
[T(E[r]):T]=(r^2-1)/e,
$$
且 $T(E[r])/Q_r^{\rm nr}$ 是次数 $r^2-1$ 的驯循环扩张。令 $I_r=\bar\rho_{E,r}(I(Q_r))$。$I_r$ 循环，且其阶至少 $(r^2-1)/e>2(r-1)$，所以它不能由非分裂正规化子外侧的元素生成，必在 Cartan 内。其指数 $b_r$ 整除 $e$。又 $\det I_r=\mathbf F_r^\times$；若 $b_r$ 为偶数，$I_r$ 将落在 Cartan 的平方子群，行列式只能是平方，矛盾。因此
$$
b_r\in\{1,3\}.                                           \tag{2.1}
$$
这同时说明 $K_r/\mathbf Q$ 在 $r$ 不分歧。

若 $b_r=3$，则 $e\in\{3,6\}$，且 $r\equiv2\pmod3$。后一个条件来自行列式满射：当 $r\equiv1\pmod3$，Cartan 的立方子群行列式只有立方。若另有 $9\mid r+1$，则 $e\mid(r^2-1)/3=|I_r|$。循环扩张 $Q_r^{\rm nr}(E[r])/Q_r^{\rm nr}$ 因而有唯一的 $e$ 次子扩张。因为它和 $T$ 都在同一驯循环扩张 $T(E[r])$ 内，这个子扩张必为 $T$。于是 $T\subset Q_r^{\rm nr}(E[r])$，后者等于 $T(E[r])$，又迫 $|I_r|=r^2-1$，矛盾。因此
$$
b_r=3\quad\Longrightarrow\quad3\parallel r+1.             \tag{2.2}
$$
这个推导仅用局部惯性为指数三，不要求全球像也为指数三；这正是将文献的局部论证用在完整全球正规化子时必须说明的区别。

设 $R_r=C_{r+1}$ 为射影旋转群，选生成元 $a_r$。因 $b_r$ 与 $r-1$ 互素，$I_r$ 的射影像正为
$$
\langle a_r^{b_r}\rangle.                               \tag{2.3}
$$

## 3. 共同商的旋转阶至多三

二面体群的任一非循环商仍为二面体。故若 $H=\operatorname{Gal}(L/\mathbf Q)$ 非循环，可写 $H\simeq D_{2d}$（$d\ge2$），且 $R_p$ 在 $H$ 中的像为阶 $d$ 的旋转群。

在 $p$ 处看辅助 $\ell$ 表示。$p>37$ 且 $\ell\ne p$；潜好约化的有限惯性作用来自稳定好约化曲线的自同构。其线性阶整除 $e_p$，射影阶整除
$$
e_p/\gcd(e_p,2)\in\{1,2,3\}.                            \tag{3.1}
$$
这是同一原 $E$ 在 $p$ 的好化域。由 (2.3)，共同商中的惯性阶为
$$
d/\gcd(d,b_p).                                          \tag{3.2}
$$
若 $b_p=1$，(3.1)–(3.2) 给 $d\in\{1,2,3\}$。若 $b_p=3$，则 $e_p\in\{3,6\}$，所以 (3.2) 整除 $3$；而 (2.2) 保证 $v_3(d)\le1$。于是此时只能 $d=1$ 或 $3$。因此所有非循环共同商只能为
$$
V_4=D_4\quad\text{或}\quad S_3=D_6.                     \tag{3.3}
$$
循环商至多为 $C_2$，因为二面体群的交换化指数为二。下一节排除 $V_4$ 和实二次共同域。

## 4. 两端四次惯性与二次互反排除共同实二次域

复共轭在每个原非分裂正规化子中落在外侧，因此 $K_r$ 虚二次。行列式的平方类给另一个二次域
$$
Q_r^*=\mathbf Q(\sqrt{r^*}),\qquad
r^*=(-1)^{(r-1)/2}r.
$$
$K_r$ 在 $r$ 不分歧，$Q_r^*$ 在 $r$ 分歧，所以二者不同。$D_r$ 恰有三个二次子域 $K_r,Q_r^*,K_rQ_r^*$。其中唯一的实二次域为
$$
R_r^+=
\begin{cases}
Q_r^*,&r\equiv1\pmod4,\\
K_rQ_r^*,&r\equiv3\pmod4.
\end{cases}                                             \tag{4.1}
$$
它在 $r$ 必分歧。

假设存在共同实二次域，便有 $R_p^+=R_\ell^+$。若 $p,\ell$ 都为 $1\bmod4$，这给 $\mathbf Q(\sqrt p)=\mathbf Q(\sqrt\ell)$，不可能。若 $p\equiv1\pmod4$、$\ell\equiv3\pmod4$，则 $K_\ell=\mathbf Q(\sqrt{-p\ell})$，故 $K_\ell$ 在 $p$ 分歧。原 $E$ 的有限惯性只有在 $e_p=4$ 时才可能在 Cartan 二次商中非平凡：$e=1,2$ 的射影惯性为一，$e=3,6$ 的射影惯性为奇数阶，均不能映到二次商。$e_p=4$ 时，稳定好约化的 $j$ 为 $1728$；自身素数 $p$ 潜超奇异迫 $p\equiv3\pmod4$，矛盾。交换两素数排除相反的混合情形。

故只能 $p\equiv\ell\equiv3\pmod4$。由 (4.1)，$K_\ell$ 在 $p$ 分歧且 $K_p$ 在 $\ell$ 分歧。两处均为 $e=4$，相应四阶惯性元在另一个正规化子中落在外侧。

以下直接算出 Frobenius 的行列式限制，避免把“不可约特征多项式”误作“属于预先固定的 Cartan”。令 $C_{\rm ns}(\ell)=\mathbf F_{\ell^2}^\times$，外侧元素为半线性映射。设在 $p$ 的外侧惯性元 $u$ 满足 $u^2=-I,\det u=1$。因为 $p\equiv3\pmod4$，驯 Frobenius 关系给
$$
A u A^{-1}=u^p=-u,\qquad \det A\equiv p\pmod\ell.         \tag{4.2}
$$
任一 $A$ 在正规化子中可写成 $a$ 或 $au$，$a\in\mathbf F_{\ell^2}^\times$。两种情形的反交换条件均为 $a^{\ell-1}=-1$。若 $g$ 生成 $\mathbf F_{\ell^2}^\times$、$a=g^k$，则
$$
k\equiv(\ell+1)/2\pmod{\ell+1}.
$$
由于 $\ell\equiv3\pmod4$，$k$ 为偶数，所以 $\det A=N(a)$ 为平方；乘 $u$ 不改变行列式。因此 (4.2) 迫 $(p/\ell)=1$。在 $\ell$ 处交换角色，同理得 $(\ell/p)=1$。但两素数都为 $3\bmod4$，二次互反给两符号乘积为 $-1$，矛盾。

所以没有共同实二次域。$V_4$ 共同商必包含两边全部二次子域，尤其包含共同实二次域，因此也被排除。这完成 (1.1)。

## 5. 实际轨道及共同 $S_3$ 的局部类型

先设共同域虚二次。用自然邻居集的坐标 $\mathscr L_\ell(E)\simeq\mathbf Z/(\ell+1)\mathbf Z$，使旋转 $a$ 为平移，复共轭 $c$ 为 $x\mapsto-x$：复共轭有两个不同的 $\mathbf F_\ell$ 特征线，可把其中一个固定点取为 $0$。

三个指数二子群是
$$
\langle a\rangle,\qquad
\langle a^2,c\rangle,\qquad
\langle a^2,ac\rangle.
$$
中间一个含 $c$，对应实二次域，有两个奇偶轨道。其余两个对应虚二次域：第一个旋转单传递；第三个由 $a^2$ 在每个奇偶类内传递，再由 $ac$ 交换两类。因此两者均传递。共同域为 $\mathbf Q$ 时更直接。

若共同域为 $S_3$，两边旋转都映到唯一三阶子群，所以唯一二次子域同时为 $K_p,K_\ell$，且 $3\mid p+1,\ell+1$。共同商在 $\ell$ 边的核恰为 $\langle a_\ell^3\rangle$，因此实际 $G_{D_p}$ 像给三个等长轨道，证得 (1.2)。

再看 $p$ 惯性。若 $b_p=1$，它在共同 $S_3$ 的像为三阶，所以另一侧的有限惯性必须有三阶射影像，迫 $e_p\in\{3,6\}$；若 $b_p=3$，第 2 节已给同一结论。交换两素数得到 (1.3)。在 $\ell$ 的旋转群中，有限三阶惯性元为 $a_\ell^{u(\ell+1)/3}$，$3\nmid u$。其在三阶共同商中的像非平凡当且仅当 $3\parallel\ell+1$；在 $p$ 边同一惯性的像非平凡当且仅当 $b_p=1$。这证明 (1.4)，结合 (2.2) 排除两边都被 $9$ 整除。

## 6. 小辅助 $5$ 的例外 $S_4$ 像也不能在 $D_pM$ 上分轨

另设 $p>37$ 为原异常素，且 $\bar\rho_{E,5}$ 是 Zywina Theorem 1.4 的 $G_9$。其射影像为
$$
\overline G_9\simeq S_4\subset\mathrm{PGL}_2(\mathbf F_5).
$$
这里不能套用满像的 $\mathrm{SL}_2$ 完美性，也不能只从 $\mathbf Q$ 上传递便推出扩域后传递。

设 $F=D_pM$，$M/\mathbf Q$ 为任意二次域（尤其可取 CM 域 $\mathbf Q(\sqrt{-3})$）。$F/\mathbf Q$ 的群为原二面体群或其与 $C_2$ 的直积。$S_4$ 的正规子群只有 $1,V_4,A_4,S_4$。若其在 $G_F$ 上的限制像不包含 $A_4$，则共同商必有 $S_3=S_4/V_4$ 商；若限制核为一，则先将 $S_4$ 商再投到 $S_3$。

$G_9$ 的行列式平方类在射影 $S_4$ 上非平凡（例如它含 $\operatorname{diag}(2,1)$），因此是 $S_4$ 的符号角色。其 $S_3$ 商的唯一二次子域正是
$$
\mathbf Q(\sqrt5),
$$
这是实域。另一方面，原 $D_p$ 的任一 $S_3$ 商都把旋转映到三阶子群，其唯一二次域为虚域 $K_p$。添入一个二次域不能产生新的 $S_3$ 商：直积中额外中心 $C_2$ 在 $S_3$ 的满射中必映到中心，因而映为一。两者矛盾。

所以限制像必含 $A_4$。$A_4$ 在六条线上传递：$S_4$ 在六线已传递，点稳定子阶为 $4$；若该稳定子包含在 $A_4$ 中，则必为 $A_4$ 唯一的 $V_4$。但 $V_4$ 在 $S_4$ 正规，这会使它固定全部六线，与射影作用忠实矛盾。因此每点在 $A_4$ 中的稳定子阶为 $2$，轨长 $12/2=6$。这证明 $G_9$ 在 $D_pM$ 上仍无 proper 裸邻居轨道。

## 7. 适用范围

主定理把第二个大原 Cartan 素数产生 proper orbit trace 的必要条件收窄为同一个真实 $S_3$ 交域，并给出三轨、同一 $K$、两端三次型坏约化与全部三进分支。它未从共同域制造第二个独立 Mordell 向量：η 标记的六次根相位、同一目标曲线及同一 CM 角色中的独立性都仍需证明。

小辅助 $5$ 的 $G_9$ 已由 §6 排除分轨；这与非分裂辅助 $5$ 是不同的像。没有把辅助 $7$ 无偿并入主定理：它在自身 $7$ 处可能潜普通，Cartan 二次域可能在 $7$ 分歧，第 4 节的双端论证必须重付。主定理也未宣称一般附加二次扩域后仍保持同样的轨道数；§6 的 $G_9$ 结论则已另行包含该扩域。

## 文献与已登记输入

- L. Furiò, D. Lombardo, *Serre’s uniformity question and proper subgroups of $C_{\rm ns}^+(p)$*, 2025 revision, Theorems 1.5–1.6 and proof of Theorem 3.1. [原文 v2](https://arxiv.org/html/2305.17780v2)。本文明确提取其局部指数三论证，而非带入全球指数三假设。
- D. Zywina, *On the possible images of the mod ell representations associated to elliptic curves over Q* (2015), Theorem 1.4, Proposition 1.13 and Lemma 8.2. [原文](https://arxiv.org/abs/1508.07660)。
- J.-P. Serre, *Propriétés galoisiennes des points d’ordre fini des courbes elliptiques*, Inventiones Mathematicae **15** (1972), 259–331, §1 Propositions 10–11 and §5.6；上述惯性计算亦在第一项引文中逐项重述。
- 已登记的[单素层传递性与满像可解下降](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md)。本篇仅处理其保留的非满辅助层，不修改原完成标准。
