# 真 \(p\) 除点域中的平移及原偶单因子关系核

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明的边界。** 原偶 Kummer 关系核在实际除点扩张中保持；原偶评价不支持所提平移理想，且原谐权在增广代数中处于高次数。

沿 R1337、R1437、R1463、R1465 的同一标记。\(E_0:Y^2=X^3+1,\ K_0=\mathbf Q(\zeta_3),\ d=19,43,67,163\)，\(p>3,\ p\nmid d\) 在 \(K_0\) 惰。取 \(k=K_0(\sqrt{3d})\)，\(P\) 是 R1337 的有理自由生成元 \(\pm G_d\) 经 \(X=x/(3d),\ Y=y/(3d)^{3/2}\) 所得的固定非挠点，\(A=X(P)\)。置
$$
 D=K_0(E_0[p]),\qquad E=Dk,\qquad E'=E(Q),\qquad [p]Q=P .
$$
结论不依赖所选的 \(Q\)。R1465 的原族 \(u_v=(A-X(V_v))/(2-X(V_v))\) 与裸分子 \(A-X(V_v)\) 都定义于 \(D\)，以 \(v\in\mathbf F_{p^2}^\times/\{\pm1\}\) 为指标。对其中任何族，甚至两族同时，\(\mathbf F_p\) 系数的乘法关系核在 \(D^\times/D^{\times p}\)、\(E^\times/E^{\times p}\) 及 \(E'^\times/E'^{\times p}\) 三处完全相同。这里的关系指乘积为该域中 \(p\) 次幂。这个结论不需要假定 \(B_p(G_d)\) 完幂。

## 1　实际除点域与核的奇性

R1437 §1 用好超奇异形式群给 \(\operatorname{Gal}(D/K_0)=\mathbf F_{p^2}^{\times}\)。\(d\) 在 \(K_0/\mathbf Q\) 未分歧，\(3d\) 在其每个 \(d\) 上素位赋值一，故 \(k/K_0\) 在那里分歧。\(E_0\) 在 \(d\nmid6p\) 好，\(D/K_0\) 在那里未分歧。因此 \(D\cap k=K_0\)，\(\operatorname{Gal}(E/k)\) 为上述全 Cartan，且 \([E:D]=2\)；从 \(D\) 到 \(E\) 的模 \(p\) 限制由范数单射。

\(E'\) 是 \(k\) 上的 Galois 扩张：\(E/k\) Galois，所有 \(Q\) 的共轭都在 \(Q+E_0[p]\)，且这一整个纤维的点都在 \(E'\)。令 \(K=\operatorname{Gal}(E'/E)\)，则 \(\sigma\mapsto \sigma Q-Q\) 将 \(K\) 嵌入 \(E_0[p]\) 的加法群。对 \(g\in\operatorname{Gal}(E'/k)\) 与 \(\sigma\in K\)，\(g\sigma g^{-1}\) 对应于 \(g(\sigma Q-Q)\)，因为 \(g^{-1}Q-Q\) 在 \(E_0[p]\) 而 \(\sigma\) 固定这些点。实际上 \(K=E_0[p]\)：若 \(K=0\)，将 \(Q\in E_0(E)\) 按原扭同构送回 \(M_d(E)\)，取所有 \(\mathbf Q\) 嵌入上的椭圆曲线迹，便有 \([E:\mathbf Q](\pm G_d)\in pM_d(\mathbf Q)\)。但 \([E:\mathbf Q]=4(p^2-1)\) 素于 \(p\)，而 \(G_d\) 是自由生成元。\(K\) 因而是 \(E_0[p]\) 的非零、全 Cartan 稳定 \(\mathbf F_p\) 子空间，必等于全平面。

由 Weil 配对 \(\mu_p\subset E\)，Kummer 理论与膨胀限制给自然同构
$$
 \ker\big(E^\times/E^{\times p}\longrightarrow E'^\times/E'^{\times p}\big)
       \simeq \operatorname{Hom}(K,\mu_p).
$$
明确地，对 \(x=\alpha^p\in E,\ \alpha\in E'\)，相应特征是 \(\sigma\mapsto\sigma(\alpha)/\alpha\)。取 \(-I\in\operatorname{Gal}(E/k)\) 的任一提升；它以负号共轭 \(K\)，又因 \(\det(-I)=1\) 固定 \(\mu_p\)。其在右边的作用恰为负号，与提升无关。左边作为 \(E^\times/E^{\times p}\) 的子空间也是纯负特征空间。原 \(u_v\) 和裸分子各自逐项固定，因为 \(X(-V_v)=X(V_v)\) 且 \(A\) 有理。当 \(p\) 为奇数，原族的张成空间遂与上述核交零。这支付三处关系核相同，未将一般 \(E^\times/E^{\times p}\) 的限制说成单射。

## 2　拉回函数的实际标号

对固定非零 \(V_v\)，在特征零曲线上有
$$
 \operatorname{div}\big(X([p]U)-X(V_v)\big)
  =\sum_{[p]W=V_v}[W]+\sum_{[p]W=-V_v}[W]
      -2\sum_{[p]W=O}[W].
$$
这是 \(X(U)-X(V_v)\) 的除子经 étale 的 \([p]\) 拉回，故两正纤维各点重数恰为一。对任一 \(T\in E_0[p]\)，\(U\mapsto U+T\) 只在每个显示的纤维内部置换点；\([p](Q+T)=P\)，相应取值仍是同一 \(A-X(V_v)\)。故这次实际 Galois 扩底与这次完整拉回都没有给出固定 \(P\) 处从指标 \(v\) 到 \(v+b\) 的作用。不能据此将 R1465 的偶单因子关系核视作 \(\mathbf F_p[E_0[p]]\) 的平移稳定理想。R1463 的二差等式是对原函数与指定二次权成立的另一条结论；带方向的子因子、非中心 resolvent 及其互反条件仍需按其自身定义研究。

在 R1465 的原 $B_p(G_d)=Z^p>1$ 分支，充分大的 $p$ 更直接排除这种平移稳定性。若在全部有向指标上定义 $\mathrm{ev}(e_v)=[u_v]$（$v=0$ 可任意补），其核含每个 $e_v-e_{-v}$。若核对所有平移稳定，对任意不同 $a,b$，令 $v=(a-b)/2\ne0,\ z=(a+b)/2$，就有
$e_a-e_b=T_z(e_v-e_{-v})\in\ker(\mathrm{ev}).$
故整个像至多一维，与 R1465 的 $\dim_{\mathbf F_p}\langle[u_v]\rangle\gg_d p$ 矛盾。即使不补零指标，只要求每次两项翻译后仍非零时保持关系，同一论证也令全部非零指标的像至多一维。这里的秩下界仅在所引原完幂分支使用；不外推到任意 $p$ 或任意 $P$。

## 3　原谐二次权在增广代数中的实际次数

另一个独立的代数边界也须保留。令 $G=(\mathbf F_{p^2},+)$，取群代数
$\mathscr A=\mathbf F_{p^2}[G],\qquad I=\ker(\mathrm{aug}),$
并坚持实际 Cartan 作用 $a:e_v\mapsto e_{av}$。在 $I/I^2$ 上两个特征为 $a,a^p$；因 Cartan 阶 $p^2-1$ 素于 $p$，可把相应基等变提升为 $x,y\in I$。每个 $z=\sum c_v e_v\in I$ 均有 $z^p=(\sum c_v)^p e_0=0$。由 $I/I^2$ 生成及幂零 Nakayama，再比较维数，得到 Cartan 等变同构
$\mathscr A\simeq\mathbf F_{p^2}[x,y]/(x^p,y^p),\qquad
a(x)=ax,\quad a(y)=a^py.$
单项 $x^iy^j$ 的权是 $a^{i+pj}$。范围 $0\le i,j\le p-1$ 中，每个非平凡角色各出现一次；平凡角色出现于 $1$ 和 $x^{p-1}y^{p-1}$。

因此原有向谐权向量满足
$
\sum_{v\in\mathbf F_{p^2}}v^2e_v\ \in\
 \mathbf F_{p^2}^{\times}x^{p-3}y^{p-1},\qquad
\sum_vv^{2p}e_v\ \in\
 \mathbf F_{p^2}^{\times}x^{p-1}y^{p-3}.
$
这是因为换标号给权 $a^{-2}$、$a^{-2p}$，而非 $a^2,a^{2p}$；两个显示的向量都非零。它们生成的理想恰由
$x^{p-3}y^{p-1},\quad x^{p-2}y^{p-1},\quad
x^{p-1}y^{p-1},\quad x^{p-1}y^{p-2},\quad x^{p-1}y^{p-3}$
五个单项张成。即使另构造一个真正平移稳定、且杀掉这两个原谐权的有向评价，其商的维数仍可达 $p^2-5$；不能据此与 R1465 的 $\gg p$ 下界矛盾。低次数的 $x^2,y^2$ 对应反权 $\sum_{v\ne0}v^{-2}e_v,\sum_{v\ne0}v^{-2p}e_v$，并非原输入。反选 Cartan 发生元会同时反转两侧特征，不改变上述实际次数。

## 来源与未付接口

- [R1337](../results/R1337-original-CM-generators-of-four-Mordell-sequences.md)：四条曲线原固定 CM 点的自由生成元性质。
- R1437 §1 的全 Cartan 输入：好超奇异形式群给惰性 $p$ 的全部 Cartan；其原路径由 [结论索引](../results.md) 的归档链检索。
- [R1463](../results/R1463-original-harmonic-quadratic-translation-and-two-supersingular-layers.md)：原谐权、实际平移恒等式及两个张量层。
- [R1465](../results/R1465-original-torsion-factor-height-gap-and-faithful-Cartan-spectrum.md)：同一完幂分支的原偶因子秩下界。

带方向的子因子或非中心 resolvent 若要用于原问题，仍须给出自己的平移作用及返回原偶关系的明确箭头。本札记不排除这类尚未构造的输入，也未推出原完幂不存在。全文纸证。
