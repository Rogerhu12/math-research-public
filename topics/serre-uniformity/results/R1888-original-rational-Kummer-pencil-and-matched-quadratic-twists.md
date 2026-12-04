# R1888：原图 Kummer 曲面的有理亏格一笔及共同有理二扭上的非零匹配点

**状态：已证明。** 2026-12-05（UTC+8），Astra-serre-c19f8e22-20261205。

## 1. 定理

固定真实非 CM 异常对 $E/\mathbf Q,p>37$，原 Cartan 商角色 $\varepsilon$、域 $K=\mathbf Q(\varepsilon)$，以及任意指定的迹零同构
$$
\Theta:E[p]\longrightarrow E^\varepsilon[p],
\qquad \Theta^2=\nu\in\mathbf F_p^\times,\quad(\nu/p)=-1.
$$
沿 R1886 的扭同构记
$$
A=E\times E^\varepsilon,\quad
\Gamma_\Theta=\{(z,\Theta z)\},\quad
\phi:A\longrightarrow B=A/\Gamma_\Theta,\quad X=\operatorname{Km}(B).
$$

对任意有限素位集 $S$（可含实位）、整数 $a\ge1$ 及有限 Galois 扩张 $M/\mathbf Q$，有无穷多个有理二次角色 $\chi$，可相继取其二次域与 $M$、$K$ 及已取二次域的合成线性无交，并有真正的点
$$
P\in E^\chi(\mathbf Q),\qquad Q\in E^{\varepsilon\chi}(\mathbf Q)
$$
满足
$$
0\ne\kappa_p(Q)=\Theta_*\kappa_p(P),\qquad
P\in p^aE^\chi(\mathbf Q_v),\
Q\in p^aE^{\varepsilon\chi}(\mathbf Q_v)\quad(v\in S).
\tag{1}
$$
每一项的 $\chi,P,Q$ 可以依赖 $a,S$。

在相应的**双二次数域** $K\mathbf Q(\chi)$ 上除去两个扭后，两个点成为原 $E$ 上模 $p$ 独立的实际点；在全 $p$ 挠点域上，两个单点及其联合的 $p$ 分点域准确是同一个 $p^2$ 次域。这里不声称 $\Theta$ 提升到 $p^a$，也不声称两个高层分点域相等。

与 R1886 的区别是两个点已在 $\mathbf Q$ 上的指定共同二扭实现，原 $E$ 的四次域可以取为双二次；局部可除性也同时付清。没有由此给异常 $p$ 的绝对上界。

## 2. 原图极化与一个有理零平方类

以下几何论证在 $k=\overline{\mathbf Q}$ 上作，Galois 不变性逐项保留。置
$$
\beta:\widetilde B=\operatorname{Bl}_{B[2]}B\to B,\qquad
\pi:\widetilde B\to X.
$$
记16条异常曲线为 $N_z$。奇度 $\phi$ 给 $A[2]\simeq B[2]$，据此使用标记 $(T,0)$。

$\mathbf F_p[\sqrt{-3}]$ 是二次有限 étale 代数，其范数在分裂与域两种情形都满到 $\mathbf F_p^\times$。取整数 $x,y$ 使
$$
x^2+3y^2\equiv\nu/2\pmod p,\qquad m=2(x^2+3y^2)>0.
\tag{2}
$$
至少一个 $x,y$ 模 $p$ 非零。在 $A_k\simeq E_k^2$ 上取矩阵 $\operatorname{diag}(pm,p)$ 的极化。其核包含 $\Gamma_\Theta$；图上的交换配对为原 $p$-Weil 配对的 $m+\det\Theta=m-\nu$ 次幂，因(2)为零。因此它下降为 $B$ 上的极化类 $L$，且
$$
\phi^*L=\operatorname{diag}(pm,p),\qquad L^2=2m.
$$
拉回在 NS 群上单射，源极化及图均有理，故 $L$ 的几何 NS 类 Galois 不变；这里尚不需要选一个有理 theta 除子。

整类 $H=\pi_*\beta^*L$ 满足
$$
\pi^*H=2\beta^*L,\quad H^2=4m,\quad HN_z=0.
$$
这是有限双盖的拉回—推前及 $[-1]$ 在 NS 上恒等的结果。于是有理不变类
$$
v=H-2xN_0-2y\sum_{0\ne T\in E[2]}N_{(T,0)}
\tag{3}
$$
满足 $v^2=4m-8x^2-24y^2=0$。它与所列异常曲线的交数为 $4x$ 或 $4y$，不全被 $p$ 整除。所以在整个几何 NS 格中
$$
p\nmid\operatorname{div}(v).
\tag{4}
$$
取包含 $H$ 的正锥边界方向上的本原生成元，仍记 $v$。它仍 Galois 不变，并保持(4)。

## 3. Galois 不变的 nef 化与有理笔

固定有理 ample 类 $h$。若 $v$ 不是 nef，取不可约曲线 $C$ 满足 $vC<0$。签名 $(1,\rho-1)$ 的正锥中两个非零正向非负平方类的交数非负；有效且平方非负的曲线类必正向。因此 $C^2<0$，K3 伴随公式给 $C^2=-2$。

设 $\mathcal O$ 为 $C$ 的有限 Galois 轨道，$P=\sum_{C_i\in\mathcal O}C_i$。$vP<0$ 同理迫 $P^2<0$。轨道的交矩阵各行和相同，且为负整数。由于每个对角项为 $-2$、不同曲线交数非负，各顶点与其余顶点交数之和至多一。因此连通块只能是单点或相交一次的两点；每块的和 $R$ 都有 $R^2=-2$，不同块的和彼此正交。

对所有块作反射
$$
s_R(u)=u+(uR)R.
$$
它们的乘积是 Galois 不变的整格等距，保持正锥、本原性和全格 divisibility，同时严格减小正整数 $hv$，因为 $vR<0<hR$。反复后得到本原、Galois 不变的 nef 类 $F$，满足 $F^2=0$ 和 $p\nmid\operatorname{div}(F)$。

原点上的异常曲线 $N_0=\mathbf P(T_0B)$ 在 $\mathbf Q$ 上有点。由 $\operatorname{Pic}^0(X)=0$ 及该点给 $\operatorname{Br}(\mathbf Q)\to\operatorname{Br}(X)$ 的左逆，Hochschild–Serre 正合列说明不变 Picard 类 $F$ 可由有理线丛实现。K3 上本原 nef 非零零平方类给无基点亏格一笔，$h^0(F)=2$，故有
$$
f:X\longrightarrow\mathbf P^1_{\mathbf Q}.
\tag{5}
$$
使用的标准 K3 结论见 Huybrechts，*Lectures on K3 Surfaces*，Chapter 2, Proposition 3.10。它不要求笔先有截面。

## 4. 至少一条异常曲线横截该笔

先给所需 NS 整除性的直接证明。每条 $B_k$ 中椭圆子曲线都同构于原 $E_k$：其在 $E^2$ 中的原像单位分支为本原整数方向 $(u,v)$。该方向与 $\Gamma_\Theta$ 相交只能在 $p$ 挠；若交非零，便会给 $\Theta$ 一个 $\mathbf F_p$ 本征向量（$u=0\bmod p$ 的情形也直接迫交为零）。因 $\Theta$ 非分裂，交为零，所以该方向到下游椭圆子曲线是同构。

对任意 $D'\in\operatorname{NS}(B_k)$，$\phi^*D'$ 对应 $\operatorname{NS}(E^2)=\operatorname{Sym}_2(\mathbf Z)$ 中的矩阵
$$
\begin{pmatrix}a&b\\b&c\end{pmatrix}.
$$
其极化同态杀原图，故模 $p$ 有 $a+b\Theta=0,\ b+c\Theta=0$。$1,\Theta$ 线性独立，迫 $p\mid a,b,c$。限制到任意本原椭圆方向，遂得
$$
p\mid D'\cdot C_0
\quad\text{对每条椭圆子曲线 }C_0\subset B_k.
\tag{6}
$$
阿贝尔曲面上非零 nef 整零平方类是椭圆纤维类的正整数倍：可由其关联同态的连通核为一维，或在源 $E^2$ 的半正定秩一矩阵读出。因此它与全部 NS 类的交数都被 $p$ 整除。

假定 $FN_z=0$ 对全部16条成立。吹起的整 Picard 分解给
$$
\pi^*F=\beta^*D,\qquad 0\ne D\in\operatorname{NS}(B_k),
$$
其中 $D$ nef 且 $D^2=0$。对任意 $z\in\operatorname{NS}(X_k)$，
$$
2Fz=D\cdot\beta_*\pi^*z\equiv0\pmod p
$$
由(6)成立。$p$ 奇，便与 $p\nmid\operatorname{div}(F)$ 矛盾。因此某个 $N_z$ 对(5)水平。

## 5. 水平异常处的惯性使整个图覆盖连通且分歧

在 $k$ 上，图 Kummer 映射 $\operatorname{Km}(A)\dashrightarrow X$ 的正规闭包为
$$
k(A)/k(X),\qquad G=V\rtimes\{\pm1\},\quad V=\Gamma_\Theta\simeq(\mathbf Z/p)^2.
$$
平移和取负给全部 $2p^2$ 个自同构；固定 $\operatorname{Km}(A)$ 的子群是 $\{\pm1\}$。

在每个异常曲线赋值处，惯性由一个反射生成。事实上 $\widetilde B\to X$ 在异常曲线上简单分歧，而 $\phi$ 在吹起底变后仍 étale，故该惯性阶二且在 $G/V$ 非平凡。

令 $T$ 为 $k(t)$ 在 $k(A)$ 中的相对代数闭包。它为有限扩张，且 $G$ 稳定。水平异常赋值在 $k(t)$ 上平凡，因此在其代数扩张 $T$ 上也平凡；约化映射在 $T$ 上单射。所以此惯性逐点固定 $T$。在 $G$ 中固定 $T$ 的子群正规，含一个反射；反射的正规闭包是整个 $G$，因为两个共轭反射的乘积给所有 $2V=V$ 的平移。于是 $T\subset k(X)$，而(5)几何连通，故 $T=k(t)$。

所以正规覆盖及其中间覆盖的泛纤维都几何整。在 $p^2$ 个陪集的作用中，一个反射为 $w\mapsto v-w$，恰固定一个点，其余组成 $(p^2-1)/2$ 个换位。故图 Kummer 覆盖在泛亏格一纤维上真正分歧。双覆盖 $B\dashrightarrow X$ 及其每个固定二扭也在该水平异常处有分歧。Riemann–Hurwitz 因此使这些连通覆盖的光滑射影泛纤维亏格都大于一。取适当射影模型并解奇点，再删去有限多个参数，所有所用有限列覆盖的纤维均保留这些性质。

## 6. 稠密有理锚点与 Faltings 排除

这里给出所需稠密性的直接构造。写 $E_i:y_i^2=f_i(x_i)=x_i^3+a_i x_i+b_i$，$E_1=E,E_2=E^\varepsilon$。由于共同的非 CM $j$ 既非0亦非1728，各 $a_i,b_i$ 均非零。置
$$
x(t)=\frac{b_2-t^6b_1}{a_1t^6-a_2t^2}.
$$
直接相减有
$$
f_2(t^2x(t))=t^6f_1(x(t)).
$$
两横坐标都非常数，取有理 $t\ne0$ 避开有限个极点和零点，令 $d=f_1(x(t))\ne0$。共同二扭 $d y_i^2=f_i(x_i)$ 上有点 $(x(t),1)$、$(t^2x(t),t^3)$。去扭后它们在有理二次域中且不是二挠，由 R1887（或 R1886 的多二次域无挠）皆为无限阶。故该共同二扭的乘积有稠密有理点；同时取负的商与 $\operatorname{Km}(A)$ 同构，遂给后者有理点稠密。这是 Kuwata–Wang 型有理曲线构造的直接特例。

每个复合
$$
\operatorname{Km}(\phi\circ[p^{a-1}]):\operatorname{Km}(A)\dashrightarrow X
\tag{7}
$$
均占优，故其有理像也稠密。

另需亏格一笔上一个标准事实：有非空开集 $U\subset X$，每个 $y\in U(\mathbf Q)$ 所在光滑纤维有无穷多个有理点。这是 Demeio Lemma 3.2。也可直接证明：将固定 ample 除子限制到光滑纤维，次数为 $d_0>0$，以
$$
z\longmapsto[d_0z-H|_{D_t}]
$$
映到相对 Jacobian。此映射逐纤维有限非常数。由 Mazur 有理挠点界，存在一个整数 $N$ 杀掉每条有理椭圆曲线的全部有理挠点（例如 $16!$）。删去上述映射对相对 $N$ 挠点的逆像，留下非空开集；其中的有理点给 Jacobian 的无限阶点，且纤维本身有有理点，故纤维有无穷多有理点。无须预先假设截面。

现在列出任意有限个希望避开的角色 $\chi_i$。在(7)的稠密有理像中取 $y_0$，使它属于 $U$，且其纤维对第5节的图覆盖及全部 $B^{\chi_i}\dashrightarrow X$ 都光滑几何整，避开异常/分歧和指定真闭集的竖直分支。记该纤维为 $D$。$D(\mathbf Q)$ 无限，而各覆盖在此纤维上的源曲线亏格大于一。Faltings 定理使图覆盖的有理像、各固定 $\chi_i$ 的有理像以及任何不含 $D$ 的固定真闭集，在 $D(\mathbf Q)$ 中只留下有限集合。删除它们仍有无穷多点。

## 7. 真正有理点、独立角色与所有指定局部条件

对上述保留的点 $y$，在双盖的非分歧开集有唯一的二次角色 $\chi$，使其带符号提升为 $b\in B^\chi(\mathbf Q)$。若 $b$ 属于 $\phi(A^\chi(\mathbf Q))$，则 $y$ 属于已被删去的图 Kummer 像。因此
$$
0\ne c=\delta_\phi(b)\in H^1(\mathbf Q,\Gamma_\Theta^\chi).
$$
取几何提升 $(a_1,a_2)$，令 $P=pa_1,Q=pa_2$。二者不依赖图核提升的选择，均为真正有理点；连接 cocycle 属于 $(z,\Theta z)$，所以
$$
\kappa_p(Q)=\Theta_*\kappa_p(P)\ne0.
$$

将 $M,K$ 与已有二次域的合成中全部二次子域角色列入 $\chi_i$，下一角色的二次域便不在此合成中，因此可相继线性无交。可同时将原挠点域的正规闭包加入 $M$。

局部控制也使用同一个纤维。在 $y_0$ 的选定(7)有理原像处，该映射在非固定点开集 étale。各 $\mathbf Q_v$ 的局部逆函数定理给 $y_0$ 的一个邻域，其点有局部提升；双盖的局部二次角色同时保持，因源、目标都避开二挠固定点。所以邻域中的 $b$ 在同一局部扭上属于
$$
\phi([p^{a-1}]A^\chi(\mathbf Q_v)),
$$
所取 $P,Q$ 在该处均被 $p^a$ 整除。

以 $y_0$ 为原点将 $D$ 视为有正秩的椭圆曲线。取其无限阶有理点，其循环子群在有限个紧群 $\prod_{v\in S}D(\mathbf Q_v)$ 中有无穷多个元素任意接近原点。因此上述全部局部邻域仍同时含无穷多个 $D(\mathbf Q)$ 点。Faltings 的有限删除不改变此结论，(1)得证。

最后在 $K\mathbf Q(\chi)$ 上去扭。素于 $p$ 次扩张的 restriction–corestriction 保持非零 Kummer 类，而非零 $a+b\Theta$ 在 $\mathbf F_{p^2}$ 中可逆，故两个原 $E$ 点模 $p$ 独立。按 R1886 §§2、6 的已刊像分类和群论，在共同全 $p$ 挠点域上每个非零类的平移像均为整个 $E[p]$，两类因 $\Theta$ 可逆而核相同。因此两个分点域以及合成都为同一个 $p^2$ 次域。

## 8. 尚未得到的主目标与文献

单点在若干局部处深可除、却全局不被 $p$ 整除，本身也可在一般椭圆曲线上用 $E/\{\pm1\}=\mathbf P^1$ 的分点覆盖和局部逼近构造，不能拿它当异常像的独有矛盾。本条的特定内容是同一原图、同一 $\Theta$ 的两份**匹配**非零类及共同分点域。没有跨 $E,p$ 的禁止这种匹配的定理，也没有异常素数上界。

- 原图及实际点语义：[R1886](R1886-actual-Mordell-Weil-Kummer-fields-quartic-test-and-Cartan-field-recovery.md)；原挠点排除：[R1887](R1887-original-cubic-compositum-torsion-and-bitangent-hyperflex-exclusion.md)。
- D. Huybrechts，*Lectures on K3 Surfaces*，2016，Chapter 2, Proposition 3.10：https://doi.org/10.1017/CBO9781316594193.003
- J. L. Demeio，*Elliptic fibrations and the Hilbert property*，IMRN 2021，Definition 2.5、Lemma 3.2：https://arxiv.org/pdf/1808.09808；本文同时给出所用引理的直接证明。
- M. Kuwata、L. Wang，*Topology of rational points on isotrivial elliptic surfaces*，IMRN 1993, 113–123：https://doi.org/10.1155/S107379289300011X；本文明确写出所用有理曲线公式，不依赖未核的附加结论。
- Faltings 的数域上亏格大于一曲线有理点有限定理；Mazur 的有理椭圆曲线挠点定理。

全部为纸面证明，未新跑数值样本。
