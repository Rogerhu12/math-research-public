# R1407　固定属二曲线的反不变 Cartier 核、原 Fourier 除子的全部 Atiyah 长度及其 étale 塔

2026-11-29。设 $p=6N+5>37,\ m=(p-1)/2$，底域为 $\overline{\mathbf F}_p$。保持 R1061、R1330、R1339 的 $E:V^2=U^3+v^2$，$v^2=-108$，$O$ 为原点，$Q=(0,v)$，$\omega=dU/(2V)$。写 $F:E\to E'$ 为相对 Frobenius，在原 $\mathbf F_p$ 模型上 $F^2=[-p]$、对偶同源为 $-F$。原输出 $t_f(R)=\Phi(U^m)(R)=w\,\mathsf Q(x)$，其中 $w=U(R), x=-w^3/v^2$。记 $d=\operatorname{ord}_0\mathsf Q$，$q=1+3d$。以下根及向量丛分解均为几何的。R1061.1–6、.17–19、.46–54 已付固定属二双盖、下文的 $B=\mathcal A^\vee$、两条 Fourier–Mukai 线的次数、原 $O,\pm Q$ 的指定阶，以及 $e=0$ 与原三挠点处环境 Raynaud theta 奇异的等价；R1344 又已在实际三次盖上读取该 Petri 槽。本文以这些原式刚化 §1–2，新增的是全支持每个 Atiyah 因子的准确长度、与 R1403 同时极型界相接的支持分布、所有素于 $p$ 乘法塔的准确 $a$ 数、$p$-rank 及固定二挠校准。

## 1. 固定双盖的原 Cartier 行

在同一椭圆上取 $\rho:C\to E$ 为正规化 $y^2=U$，即 $V^2=y^6+v^2$。$\operatorname{div}U=[Q]+[-Q]-2[O]$，故双盖只在 $\pm Q$ 分歧，属为二。在 R1061.1、.4 这就是 $C:Y^2=R^6-108$、$U=R^2,V=Y$ 的实际双盖。它也是 R1385 实际六次盖 $h^6=(V+v)/(V-v)$ 的二次商，因为 $y=(V+v)/(Uh^3)$ 的平方严格为 $U$。有理无穷远的分裂在本文只需几何底域。令 $\iota:y\mapsto-y$。不变微分为 $\mathcal O_E\omega$；反不变微分的整格是
$$
       (\rho_*\Omega_C)^-=y^{-1}L\omega,\qquad L=\mathcal O_E([O]).
$$
在两个分歧点 $\rho^*\omega$ 和 $y$ 都是单零，故 $g\omega/y$ 允许 $g$ 正则。在 $O$ 上方两点 $y$ 均有单极，允许 $g$ 有至多单极；其余点两个因子均为单位。对 $F_C:C\to C'$ 作线性相对 Cartier；用 $1/y=U^m/y^p$ 及函数域可分拉回的相容性，反不变部分恰为
$$
 0\longrightarrow B\longrightarrow F_*L
 \mathrel{\mathop{\longrightarrow}^{g\mapsto C_E(U^m g\omega)/\omega'}}
 L'=\mathcal O_{E'}([O'])\longrightarrow0 .                     \tag{1407.1}
$$
满射来自光滑曲线 Cartier 的局部满射、有限 $\rho'$ 的正合直像及 $2$ 可逆时取反不变直和。此 $B$ 即 R1061.18 的 $\mathcal A^\vee$。核 $\operatorname{rank}B=p-1$、$\deg B=0$，因为 genus one 的 $\deg F_*L=\chi(L)=1$。

令 $T_R=\mathcal O_{E'}([R]-[O'])$。两端 $H^0(E,L\otimes F^*T_R)$、$H^0(E',L'\otimes T_R)$ 恒为一维，$H^1$ 均为零。对 $R\ne O'$，原刚化核 $K(S,R)$ 在 $S$ 的除子为
$$
     (p-1)[O]+[-FR]-F^*[R].
$$
加上 $L\otimes F^*T_R$ 的表示除子即 $[-FR]$，故它是源生成元。目标 $L'\otimes T_R=\mathcal O([R])$ 由常函数 $1$ 生成。R1339 首节的 $S=O$ 首项 $t^{p-1}$ 系数恒为 $1$，在 $R\ne O'$ 无仅依 $R$ 的竖直零极。具体地，沿 $S=O$ 除以该刚化幂即在穿孔参数轴取值 $1$；水平的简单零与 $p$ 重极在那里均不遇 $S=O$，因 $F$、$F^\vee$ 均无非零几何核。故即使水平零极相遇并逐纤维抵消，刚化在这条参数轴的局部环也是单位。于是 (1407.1) 的相对 $H^0$ 行在整个穿孔参数椭圆上是原 $C_{\rm rel}(U^mK\omega)/\omega'=t_f(R)$，包含每个非约化零的阶。

## 2. 原点及全部长度

对 $\mathrm{Pic}^0(E)$ 上的刚化 Poincaré 族 $\mathcal P$ 写 $\mathcal M_L=p_{2*}(L\otimes\mathcal P)$。它是直线丛且 $\deg\mathcal M_L=-1$：在 $O$ 处评价映到固定的一维纤维，每个度一丛的唯一截面的唯一零点是相应的 Picard 点，故仅在 $R=O$ 处有单零。这里简单性也可从 $L\otimes\mathcal P$ 的相对零除子是对角图、与 $O\times E$ 相交一次读出。在 $E'$ 同理。刚化使源直线是 $(F^\vee)^*\mathcal M_L$，目标是 $\mathcal M_{L'}$，所以行除子 $\Theta_-$ 总次数 $p-1$。R1330.5 给原 $\mathsf Q=x^d Q_0(x)$，$T=\deg Q_0$ 且 $Q_0(0)\ne0$。在 $\pm Q$ 各长 $q$；每个 $\xi\ne0,1$ 的 $Q_0$ 根有六个提升，各长 $\operatorname{ord}_\xi Q_0$；$1$ 有三个提升，各长 $2\operatorname{ord}_1 Q_0$。二次指数来自 $x=1-(V/v)^2$。有限总长 $2+6(d+T)$，故 $O'$ 长 $2+6(N-d-T)$。给定的这些正长度均写 $b_R$，其余点 $b_R=0$。取 $c^3=-v^2,\ w=cu$，$V/v=t$；列表即 R1403 的两个标记长 $q$ 和实际 $Y$ 的全极阶 $j_P$。特别
$$
 (\ell+1)\sum_R(b_R-\ell)_+\le p-1-2\ell
 \ (1\le\ell\le m),\qquad \#|\Theta_-|\ge(p+1)/2.              \tag{1407.2}
$$

## 3. 整个反不变丛

$B$ 半稳定：若有正次数子丛，则对所有 $T_R$ 由 Riemann--Roch 均有非零截面，与 (1407.1) 及 $t_f$ 非恒零矛盾。Atiyah 在任意特征几何属一曲线上的分类（*Vector bundles over an elliptic curve*, Part II, Theorem 5）给次数零的不可分解丛 $F_a\otimes T$，其中 $F_1=\mathcal O$，$0\to\mathcal O\to F_a\to F_{a-1}\to0\ (a\ge2)$，$h^0(F_a)=1$。度零个别非平凡 $T$ 上截面为零（也逐步由该过滤得）。因此 (1407.1) 中每个支持点 $R$ 只有一个不可分解直和因子 $F_a\otimes T_R^{-1}$。

为确定每个 $a$，在 Picard 族取整上同调。$\mathcal P$ 的刚化正合列 $0\to\mathcal P\to L\mathcal P\to(L\mathcal P)|_{\{O\}\times E}\to0$ 和 §2 的简单评价给 $R^1p_{2*}\mathcal P=k(O)$。任一 $F_a\otimes\mathcal P$ 的 $p_{2*}=0$，因一般纤维无截面，直像无基底扭（总族局部自由、基底整）。故由 $F_a$ 的过滤及纤维维数一，各级 $R^1$ 在 $O$ 的长度相加为 $a$；用 $T_R^{-1}$ 扭后移到 $R$。而 (1407.1) 给 $R^1p_{2*}(B\otimes\mathcal P)$ 正是两直线间原行的余核，在 $R$ 的长度是 $b_R$。这就得到全分解
$$
                   B\simeq\bigoplus_{R\in|\Theta_-|}
                             F_{b_R}\otimes T_R^{-1}.             \tag{1407.3}
$$
文献：[Atiyah 原文 pp. 431–432，Lemma 15、Theorem 5](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=18)；Part II 在任意特征成立，不使用 Part III 的特征零张量公式。

## 4. 全部素于 $p$ 的乘法塔

取正整数 $l$ 且 $p\nmid l$。令 $C_{[l]}=C\times_{E,[l]}E$。它是 $C$ 的度 $l^2$ étale 盖，又是 $E$ 的二次盖，在 $[l]^{-1}\{\pm Q\}$ 的 $2l^2$ 个点单分歧，故连通，属 $1+l^2$。写
$$
 s_l=\#(|\Theta_-|\cap E'[l]),\qquad
 a(C_{[l]})=1+s_l,\qquad f(C_{[l]})=l^2-s_l .                  \tag{1407.4}
$$
这里 $a=\dim\ker C$ 于全纯微分，$f$ 是 $p$-rank。证第一式：étale 基变换与相对 Cartier 相容，因此反不变核为 $[l]'{}^*B$。分解 $[l]'_*\mathcal O=\bigoplus_{R\in E'[l]}T_R$（各次一重，取逆只重排），投影公式及 §1 的 $h^0$ 给 $s_l$。不变行是原超奇异椭圆，额外贡献一。为证 $f$，几何 deck 群的每个角色恰有一个反不变全纯微分，因其对应度一扭。绝对 Cartier 把角色 $\chi$ 送到 $\chi^{1/p}$；相对 Cartier (1407.1) 的零边在目标端的角色正由 $\Theta_-\cap E'[l]$ 标记。事实上 $[l]'_*\mathcal O$ 的直线直和及其源端沿 $F^*$ 的直和是在同一有限 étale 正方形内按角色作的分解。目标由 Weil 配对（或 $[l]'$ 的对偶）把 $T_R$ 对应到角色，此为群同构，故乘 $p$ 对应角色取 $p$ 次幂。在源和 Frobenius 扭目标间的系数识别若另作几何共轭，整个列表同时被 Frobenius 置换。$\Theta_-$ 由 $\mathbf F_p$ 模型的相对行定义，且反演不变（$t_f$ 只含 $w$，原点长度上已补齐）；$[p]=-F^2$ 遂给支持按乘 $p$ 稳定。每条角色轨的边遂全零或全可逆。Cartier 半线性迭代的稳定秩是 $l^2-s_l$，即 $p$-rank。这里的稳定秩公式也可由 Artin–Schreier 序列把 $H^1_{\mathrm{et}}(C_{[l]},\mathbf F_p)$ 与 $H^1(\mathcal O)$ 的 Frobenius 不动部分识别，再用与 Cartier 的 Serre 对偶得到。所有几何支持点都是有限域上的挠点，超奇异 $E'$ 没有非零几何 $p$ 挠，故能选一个 $l_0$ 素于 $p$ 使全部支持均在 $E'[l_0]$。由 (1407.2)，对所有素于 $p$ 的 $l_0$ 的倍数均有 $a(C_{[l]})=1+\#|\Theta_-|\ge(p+3)/2$。

取 $l=2$ 可在固定特征零模型上判定。对三个 $a^3=-v^2$，R1330.2 的 $\mu=0$ 给
$$
 t_f(F(a,0))=(a/3)^m[z^{p-1}]\{(z^3-1)(z+2)\}^m.
$$
四次曲线的 Cartier 行就是这个中心系数（投影到其全纯微分）；它的 $s=(z-1)/(z+2)$ 坐标把四次式变成 $27s(s^2+s+1)/(1-s)^4$。故三个非零二挠同属支持当且仅当固定 $E_*:w_*^2=s^3+s^2+s$ 的约化超奇异。$O'$ 一直在支持，$a(C_{[2]})$、$f(C_{[2]})$ 在 $E_*$ 普通时为 $(2,3)$，超奇异时为 $(5,0)$。这里计的是支持的不同点；原三挠长度 $1+3d$ 则由 (1407.3) 保留。该长度是否至多四仍开放。
