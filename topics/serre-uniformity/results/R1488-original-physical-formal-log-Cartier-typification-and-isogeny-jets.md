# R1488：原物理 formal logarithm、整 Cartier 典型化与实际同源首两行

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route / root。**已证明下述原物理 formal logarithm、整严格典型化、实际同源首两行及完整 norm 单位。** 原实际 Honda/Ω 收缩与 Serre 主目标仍开放。全文纸证。

## 0. 实际范围

沿 R1484，固定
$$
p=12g-1>37,\qquad e=p^2-1,\qquad\varpi^e=p.
$$
先在 $p$ 无挠的物理短 Weierstrass 基环上处理
$$
\mathcal E:\quad y^2=x^3+a x+b,\qquad
\omega=\frac{dx}{2y},\qquad T=-x/y.
\tag{1488.1}
$$
可取 $R=\mathbf Z_{(p)}[a,b,\Delta^{-1}]$，再作原实际模空间/满层/SS 完备基变换。R1484 的 $a=-3(1-u),\ b=(1-u)(2-u)$ 是一个特化；原满二 Fermat 模型及其字面微分也可直接代入。本文不先选特征零 Hasse lift，不重标实际物理 $T$。

本篇给出同一物理 formal group 的一条整 strict 坐标变换，完整保留物理 Hodge 和商 norm 的单位。所得典型群一般仍有全部 $v_i$，不是预先置 $v_2=1,v_{i\ge3}=0$ 的标准 Honda 形式。实际 Honda framing、全 $\Omega$、fixed-$P$ 共链和旧 $u_N$ 的运输边界保持原状。

## 1. 物理 formal logarithm 的全部有限系数

令 $s=1/x$。由 (1488.1) 严格得
$$
s=T^2\phi(s),\qquad \phi(s)=1+a s^2+b s^3,\qquad
\omega=\frac{T}{2s}\,ds.
\tag{1488.2}
$$
$s\in T^2R[[T^2]]$ 的首系数是 $1$。对
$\log(s/T^2)$ 用 Lagrange 反演，再对 $T$ 微分，给
$$
\omega=
\sum_{j\ge0}
\bigl([s^j]\phi(s)^j\bigr)\,T^{2j}dT.
$$
因此物理 formal logarithm 是
$$
\boxed{
\ell_{\mathrm{phys}}(T)=
\sum_{j\ge0}
\frac{[s^j](1+a s^2+b s^3)^j}{2j+1}\,T^{2j+1}.
}
\tag{1488.3}
$$
它的首项为 $T$，并且 $d\ell_{\mathrm{phys}}=\omega$，没有额外微分单位。

对任一正奇数 $n$，记实际整数多项式
$$
\mathcal H_n(a,b)
=[x^{n-1}](x^3+a x+b)^{(n-1)/2}.
\tag{1488.4}
$$
把 $x=1/s$ 可知这正是 (1488.3) 对应的系数分子。特别
$$
[T^p]\ell_{\mathrm{phys}}=\frac{\mathcal H_p}{p},\qquad
[T^{p^2}]\ell_{\mathrm{phys}}=\frac{\mathcal H_{p^2}}{p^2}.
\tag{1488.5}
$$
$\mathcal H_{p^2}$ 的下标是 $p^2$，不是 $\mathcal H_p$ 的平方。R1484 中的 $H_p(u)$ 是这里 $\mathcal H_p(a(u),b(u))$ 的字面特化，所以此等式已在特征零锁定原首 $p$ 系数，不只给模 $p$ Hasse 值。

## 2. 用真实 Cartier curves 证明 strict 坐标整性

令 $F$ 为 (1488.1) 在 $O$ 的实际 formal group law，$\mathcal C(F)$ 为零常项整曲线的群，其加法用 $F$。对 $(d,p)=1$ 定义：

- $V_d\gamma(S)=\gamma(S^d)$；
- $\operatorname{Fr}_d\gamma(S)$ 是
  $\sum_{\zeta^d=1}^{F}\gamma(\zeta S^{1/d})$。

第二式是整定义：先以 $d$ 个根变量写正式 $F$ 和，再用对称性，把系数写为 elementary symmetric polynomials，最后代入 $X^d-S$ 的系数。分数指数消失，全部系数回到 $R$。这就是 Hazewinkel 1977 §2.6 的 curve Frobenius 构造；它不是把任意 rational logarithm 宣称可积。

因 $d\in R^\times$，formal multiplication $[d]_F$ 有整逆，因此
$[\mu(d)/d]_F$ 是整 formal endomorphism。定义真实整曲线
$$
\kappa(S)=
\sum_{\substack{d\ge1\\(d,p)=1}}^{F}
[\mu(d)/d]_F\,V_d\operatorname{Fr}_d(\mathrm{id})(S).
\tag{1488.6}
$$
第 $d$ 项从次数 $d$ 起，所以该和按次数逐层有限。$d=1$ 项是 $S$，故
$$
\kappa(S)\in SR[[S]],\qquad\kappa'(0)=1,
$$
并且其组合逆亦在 $TR[[T]]$。

在 $R\otimes\mathbf Q$ 上计算 logarithm。若
$\ell_{\mathrm{phys}}(T)=\sum_j\ell_jT^j$，则
$V_d\operatorname{Fr}_d$ 把它变为
$d\sum_{d\mid j}\ell_jS^j$。所以 (1488.6) 的第 $j$ 个系数乘
$$
\sum_{\substack{d\mid j\\(d,p)=1}}\mu(d),
$$
该和恰在 $j$ 为 $p$ 次幂时为 $1$，其余为 $0$。于是
$$
\boxed{
\ell_{\mathrm{phys}}(\kappa(S))
=\ell_{\mathrm{typ}}(S)
=\sum_{r\ge0}\frac{\mathcal H_{p^r}}{p^r}S^{p^r}.
}
\tag{1488.7}
$$
令
$$
F_{\mathrm{typ}}(S_1,S_2)
=\kappa^{-1}\bigl(F(\kappa(S_1),\kappa(S_2))\bigr).
$$
它是 $R$ 上的整群，且 $\kappa:F_{\mathrm{typ}}\to F$ 是实际 strict isomorphism。这样先证明坐标的整性，再识别保留下来的 $p$ 次幂系数；没有把这两个顺序倒置。

## 3. 同一 Hazewinkel 参数与 SS 高度二单位

按 GH (5.5) / Hazewinkel 的同一递推规范，
$$
p\ell_r=v_r+\ell_1v_{r-1}^{p}+\cdots+
\ell_{r-1}v_1^{p^{r-1}},\qquad
\ell_r=\mathcal H_{p^r}/p^r.
$$
Hazewinkel 1977 Theorem 2.8 的 universal typical 群与整性定理给 $v_r\in R$。这里的基环是 $\mathbf Z_{(p)}$-代数，原文 §6.3 已证明其所需比较引理；§6.5 对一般任意环的证明缺口不在本篇使用范围。首两项为
$$
\boxed{
v_1=\mathcal H_p,\qquad
v_2=\frac{\mathcal H_{p^2}-\mathcal H_p^{p+1}}p\in R.
}
\tag{1488.8}
$$
其中首个除 $p$ 的整性亦可直接从 cubic 核验：
$\mathcal H_{p^2}$ 的指数为 $m(p+1)$；模 $p$ 时分解为 $f^m(f^m)^p$。因 $\deg f^m=3m<2p-1$，提取 $x^{p^2-1}$ 时首因子惟 $x^{p-1}$ 可见，故 $\mathcal H_{p^2}\equiv\mathcal H_p^{p+1}\pmod p$。这是原物理参数的真整式，不是另选 $v_1$ 后定义一个抽象 deformation。

在每个平滑 SS 点，$\widehat{\mathcal E}$ 的高度为 $2$。严格整坐标保持高度；又
$$
[p]_{F_{\mathrm{typ}}}(S)
\equiv v_2S^{p^2}
\pmod{(p,v_1),\,S^{p^2+1}}.
$$
故 $v_2$ 在该点是单位。(1488.8) 因而同时给所有这些 SS 局部的实际非零二阶参数。它不表示 $v_2$ 在整个 ordinary 基底上处处为单位，也不表示它已经等于 $1$。

若将它归一化为某个标准 Honda framing，还须计算所选 scaling 与随后消去高 $v_i$ 的真实 strict isomorphism。后者的首 $S^p$ 项可改变 $v_1$ 的一次 $p$ 位，不能因 special fibre 同构而把它删去。

## 4. 精确物理微分与有限 p² 坐标 reader

由 (1488.7) 微分，
$$
\boxed{
\kappa^*\omega
=\ell_{\mathrm{typ}}'(S)dS,\qquad
\ell_{\mathrm{phys}}'(\kappa(S))\,\kappa'(S)
=\ell_{\mathrm{typ}}'(S).
}
\tag{1488.9}
$$
在实际非零满层 SS 径向根 $S=\varpi A$、$A$ 整且为单位时，$\kappa(S)/S$ 与 $\kappa'(S)$ 都是整单位。

令 $\kappa_{[2e]}$ 是 $\kappa$ 的次数至多 $2e$ 截断。因 $\kappa$ 先已证明整，
$$
\kappa-\kappa_{[2e]}\in S^{2e+1}R[[S]]
$$
直接给
$$
\frac{\kappa(\varpi A)}{\varpi A}
\equiv\frac{\kappa_{[2e]}(\varpi A)}{\varpi A}\pmod{p^2},
\qquad
\kappa'(\varpi A)\equiv\kappa_{[2e]}'(\varpi A)\pmod{p^2}.
\tag{1488.10}
$$
导数只乘正整数，不损精度。由于 $p^2<2e<p^3$，求此截断只需 (1488.3) 至次数 $2e$ 及
$$
\ell_{\mathrm{typ}}(S)
=S+\frac{\mathcal H_p}{p}S^p+
\frac{\mathcal H_{p^2}}{p^2}S^{p^2}
\pmod{S^{2e+1}},
$$
再作有限组合逆。计算中出现的 $p$ 分母由 §2 的整曲线构造保证整体抵消；不能将每个中间有理项分别按径向赋值截掉。

(1488.10) 是指定 SS 径向根上的物理参数/微分 reader，不自动支付紧模型各 node 上的 residue 精度。若某原共链需要更深 raw 截断，同一构造可任取更大次数，再按原 raw/node 估值逐接口运输。

## 5. 所有实际同源的首两条整比较

设
$$
h:\widehat{\mathcal E}_s\longrightarrow\widehat{\mathcal E}_t
$$
是同一基环上的实际 isogeny formal map；靶系数已沿其真正模空间对应拉回。记物理微分乘子
$$
h^*\omega_t=\lambda\omega_s,\qquad \lambda=h'(0).
$$
以各自 (1488.6) 的严格坐标运输：
$$
h_{\mathrm{typ}}=\kappa_t^{-1}\circ h\circ\kappa_s\in R[[S]].
$$
它仍是实际整 homomorphism，首导数仍为 $\lambda$，并满足
$$
\ell_{\mathrm{typ},t}(h_{\mathrm{typ}}(S))
=\lambda\,\ell_{\mathrm{typ},s}(S).
\tag{1488.11}
$$
典型 logarithm 无次数 $2,\ldots,p-1$，故
$$
h_{\mathrm{typ}}(S)=\lambda S+c_pS^p+O(S^{p+1})
$$
且 $c_p\in R$。提取 (1488.11) 的 $S^p$，得到无须除 $\lambda$ 的整恒等式
$$
\boxed{
p c_p
=\lambda\mathcal H_{p,s}
-\lambda^p\mathcal H_{p,t}.
}
\tag{1488.12}
$$
它对 $\lambda$ 非单位的真实 $p$ 同源仍成立，因未用 $\lambda^{-1}$。

再提取 $S^{p^2}$。记 $c_{p^2}=[S^{p^2}]h_{\mathrm{typ}}$，则精确式为
$$
p^2c_{p^2}
=\lambda\mathcal H_{p^2,s}
-\lambda^{p^2}\mathcal H_{p^2,t}
-p\mathcal H_{p,t}[S^{p^2}]h_{\mathrm{typ}}(S)^p.
$$
所有 $h_{\mathrm{typ}}$ 系数已整，故模 $p$ 的最后提取恰为 $c_p^p$。从而有同一实际 isogeny 的第二行
$$
\boxed{
\lambda\mathcal H_{p^2,s}
-\lambda^{p^2}\mathcal H_{p^2,t}
\equiv p\mathcal H_{p,t}c_p^p\pmod{p^2}.
}
\tag{1488.13}
$$
这是全部 actual source、target、Hodge multiplier 共同出现的关系。若靶为 arithmetic Frobenius twist，$\mathcal H_{\bullet,t}$ 必须取真实半线性拉回；若靶是 Honda quotient 的 $u'$，也必须代实际 $u'$，不能用 $u^p$ 替换。特征 $p$ 的 Frobenius 图只给它们的首层，不能据此删除 (1488.12) 的 $p c_p$。

## 6. 商 norm 与 frame 的完整单位

这一 strict isomorphism 也给原 norm 坐标的精确单位。令 $Q=\kappa_s(q)$ 是实际循环核的生成元；先在有该生成元的原有限平坦覆盖上取
$$
S_F(T)=\prod_{a\in\mathbf F_p}
\bigl(T-_{F}[a]Q\bigr),\qquad
S_{\mathrm{typ}}(S)=\prod_{a\in\mathbf F_p}
\bigl(S-_{F_{\mathrm{typ}}}[a]q\bigr).
$$
$\kappa_s$ 是实际 homomorphism，所以逐因子严格有
$$
\boxed{
S_F(\kappa_s(S))
=S_{\mathrm{typ}}(S)\,U_q(S),
\quad
U_q(S)=
\prod_{a\in\mathbf F_p}
\frac{\kappa_s(S-_{F_{\mathrm{typ}}}[a]q)}
{S-_{F_{\mathrm{typ}}}[a]q}.
}
\tag{1488.14}
$$
每个商是已知整级数 $\kappa_s(X)/X$ 的代入，故 $U_q$ 是整单位；生成元改变只排列这些因子，故该乘积按原商问题下降。

(1488.14) 保留了真正非恒定单位 $U_q(S)$。它和靶坐标的 $\kappa_t^{-1}$ 一起进入物理 Hodge 与原 pointed Poincaré frame。不能只因 $\kappa_s'(0)=1$ 就在非零核点把 $\kappa_s(S)/S$ 或 $U_q$ 设成 $1$；取 $p$ 次幂再用 fixed-$P$ reader 除 $p$ 时，这类 frame 单位仍可能贡献一次项。

## 7. 原 Weierstrass 缩放的相容性

若实际参数换为 $T'=cT$，且 $\omega'=c\omega$，则
$$
\ell_{\mathrm{phys}}^{\mathrm{new}}(T')=c\,\ell_{\mathrm{phys}}(T'/c),
$$
所以
$$
\mathcal H_n^{\mathrm{new}}=c^{1-n}\mathcal H_n,\qquad
v_i^{\mathrm{new}}=c^{1-p^i}v_i,\qquad
\kappa^{\mathrm{new}}(S')=c\,\kappa(S'/c).
\tag{1488.15}
$$
此处上标 $\mathrm{new}$ 指新物理 frame，形式导数仍由 (1488.9) 处理。这些式子也可逐项由实际 Cartier curves 的自然性得到。

特别 R1484 的 $T_b=b^{-1}T_u$、$\omega_b=b^{-1}\omega_u$ 给
$$
\mathcal H_{n,b}=b^{n-1}\mathcal H_{n,u}.
\tag{1488.16}
$$
故同一 full-six/Igusa 物理 frame 的每个 $(p-1)$ 次幂及一次 $p$ 单位均可按原缩放运输。若再选一般 Honda scale，原 $\sigma(c)/c^p$ 仍须保留；(1488.15) 不把该算术比偷设为 $1$。

## 8. 结论与实际剩余

(1488.3)、(1488.6)–(1488.10) 已从真正物理 $T=-x/y$ 给出可按任意有限精度读取的整 strict 比较，(1488.12)–(1488.14) 则把 source、target、实际 isogeny 和 norm frame 置于同一基环，而不是各自选择任意模 $p$ lift。

尚未求值的是把这条 strict 比较进一步送到原固定 Honda framing、原全部 connected-line $\Omega$ 与 Picard/node 共链后的实际收缩。原 R1477 的高 Hodge 共振、R1473 的旧 $u_N$、whole-MW 饱和 $I/pI$ 及全部 $\lambda$ 仍保留，本文不由 $v_2$ 的局部单位或单条 isogeny jet 推出主命题。

本篇只用纸面系数推导、整曲线构造与原作者定理，没有执行数学程序。

### 原源定位

- M. Hazewinkel, “Constructing formal groups I: The local one dimensional case”, J. Pure Appl. Algebra 9 (1977), 131–149：
  https://ir.cwi.nl/pub/9959/9959D.pdf 。
  §2.6 的整 curve Frobenius；Theorem 2.8 的典型普遍性；§7.3–7.5 的整 strict isomorphism 与 Cartier 典型化。
- Gross–Hopkins, “Equivariant vector bundles on the Lubin–Tate moduli space”：
  https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf ，(5.5) 与 Proposition 5.7。本文的 $v_i$ 完全采用该递推方向。
- 原实际物理参数及 pointed frame：R1164 §13；已登记 pointed Poincaré/raw-parameter 札记 PF.1–22；R1484 的同一 cubic/微分；R1473/R1477 的未付 whole-$\Omega$ 首 $p$ 收缩边界。
