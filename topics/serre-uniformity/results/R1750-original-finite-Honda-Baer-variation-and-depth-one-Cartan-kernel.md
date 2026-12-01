# R1750：实际有限 Honda 的 Baer 一阶比较与深度一的完整 Cartan 主核

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

本篇补完 R1743 明确保留的 $\nu=1$ 主 Cartan 第一层。新输入是同一实际有限平坦截断的三重 Baer 和；它证明过滤参数的一阶变化在 Cartan 方向为零。因此真实 CM 参照的两个主单位方向都保留下来，而不是从有理迹的偶性或某个抽象形变空间猜测。联合 R1743，得到全部 tame 潜好超奇异类型的完整地方结构，并把 R1740 的分点塔结论应用到原非裂正规化子剩余像的两种实际范围。

## 1. 同一个原截断和固定剩余标记

沿 R1743 取 $p>37$、$e\in\{3,4,6\}$、$\pi_e^e=-p$，以及原 $\mathbf Q_p$ 曲线的实际 Honda 参数 $\beta$。当前只需证明 $\nu=v_p(\alpha)=1$；于是 $\beta\in pR_e$，而 $\beta\notin p^2R_e$。

置
$$
K=L_e\mathbf Q_{p^2},\qquad R=\mathcal O_K,\qquad
A=W(\mathbf F_{p^2}),\qquad t_e=\pi_e^{1-e}.
\tag{1750.1}
$$
这次未分歧扩张只用于看清同一 CM 自同构；最后群像仍是原 $G_{\mathbf Q_p}$ 的群像。

原整 Dieudonné 模按 $A$ 扩张后为
$$
M=Ae_1\oplus Ae_2,\qquad
Fe_1=e_2,\quad Fe_2=-pe_1,\quad V=-F,
$$
其中 $F$ 对 $A$ 作 $\sigma$ 半线性。记
$$
M_2=M/p^2M,\qquad M_1=M/pM,\qquad
(M_2)_R=(Re_1\oplus Rt_e e_2)/p^2.
$$
对任何 $\beta\in pR/p^2R$，取真图线
$$
L_\beta=(R/p^2R)(e_1+\beta t_e e_2).
\tag{1750.2}
$$
这些都是同一原 Honda 模的合法有限平坦截断。原 $E[p^2]$ 正是其中给定 $\beta$ 的对象；$\beta=0$ 是 R1743 的同一实际 CM 参照 $E_0[p^2]$。各对象约化模 $p$ 的恒等 Honda 标记给出一个固定的剩余群
$$
\mathcal G=\mathcal E_0[p]\simeq\mathcal E_\beta[p].
$$
不另选一个只在泛纤维同型的剩余表示来改变这个标记。

Conrad 的 Theorem 3.6 给有限 Honda 反等价，Lemma 4.12 给实际 $p$-divisible 截断；Lemma 4.1 及 Theorem 4.3 还给低分歧下的阿贝尔范畴、泛纤维的全忠实正合性，以及 Honda 核、余核的逐分量公式。因此以下拉回与推出都是实际有限平坦群中的 Baer 运算，并保留原剩余标记、$F,V$ 和惯性作用。

## 2. 三重 Baer 和准确相加过滤斜率

对每个 $\beta$，原乘 $p$ 的短列为
$$
0\longrightarrow\mathcal G
 \longrightarrow\mathcal E_\beta[p^2]
 \longrightarrow\mathcal G
 \longrightarrow0.
\tag{1750.3}
$$
两端的标记都取自第 1 节。令其扩张类为 $\mathscr E_\beta$。普通两项 Baer 和的乘 $p$ 映射是两倍恒等，不能把它直接认成同一个 $p^2$ 截断；正确对象是
$$
\mathscr E_\beta+\mathscr E_{\beta'}-\mathscr E_0.
\tag{1750.4}
$$

这里可以完整写出其 Honda 运算。先在 $M_2^3$ 取
$$
P=\{(v,v',v_0):v\equiv v'\equiv v_0\pmod p\}.
$$
三重核 $(pM_2)^3$ 沿
$$
(a,b,c)\longmapsto a+b-c
$$
推出。映射
$$
\Phi:P\longrightarrow M_2,\qquad
(v,v',v_0)\longmapsto v+v'-v_0
\tag{1750.5}
$$
的核恰是推出中消去的关系：若 $\Phi=0$，共同模 $p$ 余类先为零，随后正好是三核上的 $a+b-c=0$。故商仍是同一 $M_2$，并且 $F,V$ 完全不变。

现在在真正的自由框 $(e_1,t_e e_2)$ 中计算 $L$。三条图线的第一坐标记为 $u,u',u_0$；它们具有同一模 $p$ 余类。由于 $\beta,\beta'\in pR/p^2R$，
$$
\beta u+\beta'u'
=(\beta+\beta')(u+u'-u_0)\pmod{p^2R}.
\tag{1750.6}
$$
而 $u+u'-u_0$ 遍及 $R/p^2R$。因此 (1750.5) 把真实图线准确送成 $L_{\beta+\beta'}$。Conrad Theorem 4.3 的核、余核公式保证这就是 Honda 范畴中的 $L$，无需取有理截面，也没有遗失扭点的积分格。于是
$$
\boxed{\mathscr E_{\beta+\beta'}
=\mathscr E_\beta+\mathscr E_{\beta'}-\mathscr E_0.}
\tag{1750.7}
$$
反等价把拉回、推出互换，但保留 Baer 加法；两端是同一对象，故 (1750.7) 同样成立于原泛纤维表示的扩张群。

## 3. 对实际 Galois 一阶差的后果

令 $\bar T=\mathcal G(\overline K)$。在与固定剩余标记相容的 $\mathbf Z/p^2$ 基中写
$$
\rho_\beta(g)=(1+p\,c_\beta(g))\rho_0(g),
\qquad
[c_\beta]\in H^1(G_K,\operatorname{End}_{\mathbf F_p}\bar T).
\tag{1750.8}
$$
改变整基提升只加 coboundary。扩张差 $\mathscr E_\beta-\mathscr E_0$ 的乘 $p$ 映射为零，故它是一个被 $p$ 杀掉的自扩张，正对应 (1750.8) 的一阶类。联合 (1750.7)，得到
$$
[c_{\beta+\beta'}]=[c_\beta]+[c_{\beta'}],
\qquad [c_{-\beta}]=-[c_\beta].
\tag{1750.9}
$$
这只用了真实 $p^2$ 截断的运算；没有假设所有 $p$-进曲线形变都由某个任选线性 Galois cocycle 给出。

设 $C$ 是 CM 参照的剩余非裂 Cartan 代数，$W$ 为反 Cartan 二维补：
$$
\operatorname{End}_{\mathbf F_p}\bar T=C\oplus W.
$$
因为 $K$ 已含未分歧二次域，$\bar\rho_0(G_K)\subset C^\times$，故 $G_K$ 在 $C$ 上的共轭作用是平凡的。

取 $a\in A^\times$ 满足 $\sigma(a)=-a$。真实 CM 自同构在 Honda 基中为
$$
J_0=\operatorname{diag}(a,-a).
\tag{1750.10}
$$
它确与半线性的 $F,V$ 相容，保留参照 $L_0$，并把 $L_\beta$ 送到 $L_{-\beta}$。在两端相同的剩余标记下，这一运输使
$$
[c_{-\beta}]=\operatorname{Ad}(\bar J_0)[c_\beta].
\tag{1750.11}
$$
若按 Honda 反变方向书写，右边是 $\operatorname{Ad}(\bar J_0^{-1})$；两者在本分解的作用相同。$\operatorname{Ad}(\bar J_0)$ 在 $C$ 上为 $+1$，在 $W$ 上为 $-1$。由 (1750.9–11) 及 $p\ne2$，
$$
\operatorname{pr}_C[c_\beta]=0.
\tag{1750.12}
$$
更关键的是，$C$ 是平凡 $G_K$ 模，所以 $C$-值 coboundary 全为零。因此在 (1750.8) 的任何相容基提升中都有逐元素的真实等式
$$
\boxed{\operatorname{pr}_C c_\beta(g)=0
\qquad(g\in G_K).}
\tag{1750.13}
$$
这不是仅在半单化、迹或有理同源类别中的相等。

## 4. 两个原主 Cartan 方向与首个反 Cartan 方向同时出现

原 CM 参照在 $K$ 上的形式 Tate 模为一维 Lubin–Tate 角色乘未分歧角色。因为 $K/\mathbf Q_{p^2}$ 的分歧指数 $e$ 素于 $p$，限制到 $G_K$ 不会缩小其主单位像：在野惯性上仍有整个
$$
1+p\mathbf Z_{p^2}.
$$
所以对
$$
U=\ker(\bar\rho_0|_{G_K})=\ker(\bar\rho_\beta|_{G_K})
$$
有
$$
\left\{\frac{\rho_0(g)-1}{p}\bmod p:g\in U\right\}=C.
\tag{1750.14}
$$
结合 (1750.8)、(1750.13)，原 $\rho_\beta$ 的同一个核在第一层对 $C$ 的投影也满。这正是缺少的两个实际 Cartan 方向；它们没有由任取参考替换实际 $\rho_\beta$。

另一方面，$\nu=1$ 是 R1743 已证的真实最大地方正规化子层，故其首退出反 Cartan 类非零。R1743.(23),(26) 的有限群论给
$$
H^1(\bar H_0,W)=0
$$
及第一层核对 $W$ 的满投影。这里 $\bar H_0$ 是原实际 CM 剩余像，指数为 $1$ 或 $3$；群阶素于 $p$，$W$ 不可约，且不与 $C$ 的一维组成因子相同。

令
$$
\mathcal K_1=
\left\{\frac{h-1}{p}\bmod p:
h\in\rho_\beta(G_{\mathbf Q_p}),\ h\equiv1\pmod p\right\}.
$$
它是 $\bar H_0$-稳定子空间。Maschke 投影同时保留 $\mathcal K_1$；由 (1750.14) 的满 $C$ 投影和原满 $W$ 投影，
$$
\mathcal K_1=C\oplus W=M_2(\mathbf F_p).
\tag{1750.15}
$$
再用
$$
(1+p^jX)^p\equiv1+p^{j+1}X\pmod{p^{j+2}},
\qquad j\ge1,
$$
逐级满射，并以实际像闭性取极限，得到
$$
K_1=1+pM_2(\mathbf Z_p)\subset\rho_\beta(G_{\mathbf Q_p}).
$$
所以原缺口完整关闭：
$$
\boxed{\rho_{E,p^\infty}(G_{\mathbf Q_p})=H_0K_1
\qquad\text{当 }\nu_j(E)=1.}
\tag{1750.16}
$$

## 5. 全部 tame 潜好超奇异类型的完整地方结构

联合 R1743 深度至少二的证明和 R1737 至多二次扭后好超奇异的证明，得到如下无新预印本前提的陈述。

设 $p>37$，$E/\mathbf Q_p$ 潜好超奇异，且其剩余像包含于某个非裂 Cartan 正规化子。其实际地方像具有 R1740 的结构
$$
H=
\begin{cases}
H_0K_\nu,&\nu<\infty,\\
H_0,&\nu=\infty,
\end{cases}
\quad
[N(C'):H_0]=[N(C'/p):\bar H_0]\in\{1,3\}.
\tag{1750.17}
$$
指数三只可能在 $p\equiv2\pmod3$。$C'$ 为原表示的整非裂 Cartan，$H_0$ 含全部 $1+pC'$。参数为
$$
\nu=
\begin{cases}
\infty,&e=1,2,\\
\lfloor v_p(j(E))/3\rfloor,&e=3,6,\\
\lfloor v_p(j(E)-1728)/2\rfloor,&e=4.
\end{cases}
\tag{1750.18}
$$
剩余正规化子条件保证 $\nu\ge1$。所有有限层与所有主核都是同一原 $T_pE$ 的数据。此处没有把新 Studnia 定理或 BFL/Furio 的完整地方像分类作为外部前提。

## 6. 原全球正规化子剩余像的完整范围

令 $E/\mathbf Q$ 非 CM，$p>37$，且
$$
\bar\Gamma=\bar\rho_{E,p}(G_{\mathbf Q})
\subseteq N_{\mathrm{ns}}(p).
\tag{1750.19}
$$
先说明 $p$ 处必落上一节。潜乘法情形在至多二次扩域上为 Tate 曲线；潜普通情形在分歧指数至多 $6$ 的 tame 扩域上好普通。两种情形的惯性半单化均有 cyclotomic / trivial 两个字符，故包含一个 split 射影元素，其阶至少 $(p-1)/6>2$。若有非平凡单幺延拓，剩余像已有 $p$ 元，也不可能落在阶素于 $p$ 的正规化子中。非裂 Cartan 中非标量 split 元的射影阶至多二，外分量的平方又为标量，故这两种情形都矛盾。因此原曲线在 $p$ 潜好超奇异，(1750.17) 已无条件适用。

在同一剩余轴中，$\bar H_0\subseteq\bar\Gamma\subseteq N_{\mathrm{ns}}(p)$。由 (1750.17)，
$$
\iota_{\mathrm{glob}}=[N_{\mathrm{ns}}(p):\bar\Gamma]
\in\{1,3\},\qquad
\iota_{\mathrm{glob}}\mid\iota_{\mathrm{loc}}
=[N_{\mathrm{ns}}(p):\bar H_0].
\tag{1750.20}
$$
指数三仍只在 $p\equiv2\pmod3$。所以不需先把原剩余像假定为全正规化子；两种实际可能同时被保留。

令 $n\ge1$ 为原最大整正规化子层，在同一最优整基中设 $\Gamma_n$ 是 $\bar\Gamma$ 在 $N_{\mathrm{ns}}(p^n)$ 中的完整逆像。原局部 Cartan 的剩余射影阶至少 $(p+1)/3>2$，故与原全球 Cartan 在模 $p^n$ 上实际对齐。于是局部完整 principal Cartan 已给出 $\Gamma_n$ 的全部主核。

其余全球满核证明与 R1737、R1740 相同，并且在指数三时每一步仍成立：剩余群阶素于 $p$，Cartan 在 $W$ 上无不变量且 $W$ 不可约，故
$$
H^1(\Gamma_n,W)=0.
$$
最大层的首退出在实际分点核上投满 $W$，局部提供全部 $C$，半单投影及逐级 $p$ 次幂给完整 $K_n$。因此
$$
\boxed{\rho_{E,p^\infty}(G_{\mathbf Q})
=\pi_n^{-1}(\Gamma_n).}
\tag{1750.21}
$$
这里右侧表示在 $GL_2(\mathbf Z_p)$ 中取模 $p^n$ 逆像；$n$ 的有限性使用原固定非 CM 曲线的 Serre 开像定理，未给任何随曲线一致的上界。

## 7. 原分点塔的实际消费与仍保留的零指数

R1740 的全位证明现在可用 (1750.17)，而不再把 (H) 当作待付的地方分类。对 (1750.19) 的两种全球范围，原 $p$ 位总数是
$$
\frac{\iota_{\mathrm{loc}}}{\iota_{\mathrm{glob}}}\in\{1,3\},
\tag{1750.22}
$$
不是一律 $\iota_{\mathrm{loc}}$。完整中心仍在实际局部群和全球群中：其剩余阶 $p-1$ 与可能的指数三互素，主标量又已在 principal Cartan 内，故每个 $p$ 位分别被中心固定。

置
$$
t_q=v_p(-v_q(j(E)))\quad(q\ne p,\ v_q(j(E))<0),
$$
则原最大层迫 $t_q\ge n$。所有这些位的实际 Tate 惯性共轭轨在 $W$ 上仍张满，因为剩余 Cartan 射影阶大于二。于是原完整分点塔内最大“处处未分歧、全部 $p$ 位完全分裂”的反 Cartan 商仍准确是
$$
W_b\simeq(\mathbf Z/p^b)^2,\qquad
b=\min\!\left(n,\nu-n,\min_{q\ne p,\ v_qj<0}(t_q-n)\right).
\tag{1750.23}
$$
空集取无穷。这里的最大性只在原分点塔内；没有等同整个 Hilbert 类域。整 $j$ 时，R1737、R1740 的实际 Miller 单位与本位 Kummer 阶沿同一商使用。非整 $j$ 时仍只保相应 $S$-unit 或虚单位，不凭主理想性删掉估值。

$\nu=n$ 或某个 $t_q=n$ 时 $b=0$，原商确为零。因此完整地方分类并不自动排除 O6；它准确消除了原 (H) 的条件缺口，也指出在哪些原分支中类群或本位单位路线没有可用的非零分点塔商。

## 8. 来源与新证明所在

本篇新内容为 (1750.5–7) 的真实有限 Honda 三重 Baer 和、(1750.13) 的逐元素 Cartan 一阶不变性，以及由此得到的 $\nu=1$ 完整主核。外部基础均已发表：

- B. Conrad, *Finite Group Schemes over Bases with Low Ramification*, Compositio Math. 119 (1999), 239–320，Theorem 3.6、Lemma 4.1、Theorem 4.3、Lemma 4.12。作者原文 <https://math.stanford.edu/~conrad/papers/gpscheme.pdf>，特别 Theorem 4.3 明示本篇所用 $L$ 的核、余核公式。
- 原整 Honda 格、下降和 CM 自同构采用 R1743 已逐式展开的 Volkov §4.1–4.4。
- 原 CM principal inertia 满性采用 R1737、R1743 的经典 Lubin–Tate / 一维晶体字符证明；其 tame 扩域限制只用素于 $p$ 的指数。
- 首退出有限群论、闭主核提升、所有非 $p$ Tate 位与分点塔正常闭包分别沿 R1724、R1737 的完整自证修订及 R1740；本篇在 (1750.20–23) 明确补出指数三全球剩余像时的群阶、不可约性及 $p$ 位数。
