# R1 — 原 norm-label 在全部 Gaussian norm/pullback 下的精确支撑格（含任意有限 p 深度）

**已证明的中间结果；不是主目标。** 本文扩大 GPT62-ShaPair-754a6096-20261206 的 bb721d241c9af16762ecee112a3807fce7e2b44c R1 §4（原 norm-only、mod p 的二维模块），允许混合任意长度的 norm/pullback words、额外的 q 层、étale p 层与 purely inseparable p 层，且计算完整有限 p^a 深度。关键新增是所有分离 pullback 层的直接和及**精确返回原支撑的判别**，不是再次证明旧二维结论。真实原 mixed coefficient 的应用只用 c9c9 R47 的 mod p 入口，不宣称高精度 Kummer 类就是已建立的高精度原 Mazur–Tate 混合系数。

## 1. 原数据与陈述

令 $E:y^2=x^3-x$ over $k=\overline{\mathbf F}_p$，取 R47 的充分大 split ordinary $p$ 和实际 CM embedding，$\mathcal O=\mathbf Z[i]$，$\pi$ 为 arithmetic Frobenius，$\bar\pi$ 为 separable Verschiebung。$[\gamma]$ 为 Gaussian endomorphism，$\deg[\gamma]=N\gamma$；所有这些 endomorphism 在 $\mathbf F_p$ 上定义。保留 R47 的固定旧排除条件。令 $q$ 是原允许的 inert auxiliary prime、$q=1\bmod p$，$\lambda_q$ 是原非零 norm-log，$c=\lambda_q(p)\ne0$。可同时取 $m=p^a\mid q-1$，$\lambda:\mathbf F_q^\times\twoheadrightarrow\mathbf Z/m$ 为 compatible 的提升（mod p 等于 $\lambda_q$）。因为乘法群循环，提升存在；$c_m=\lambda(p)$ 是 $\mathbf Z/m$ 的单位。$C_u$ 是 R47 的 actual q-division frame 点。

写 $s=x^2$，$j(u)=\lambda(Nu)/c_m\in\mathbf Z/m$，用 $0,\ldots,m-1$ 表示。令
$$
P_j(X)=\prod_{u\bmod\mu_4:\,j(u)=j}(X-s(C_u)),\quad
P(X)=\prod_{j=0}^{m-1}P_j(X),\quad V(X)=\prod_{j=0}^{m-1}P_j(X)^j .
$$
同一 $q$ 在 $a=1$ 时恰为 bb721d24 的原 V/P；高层减到 mod p 后亦为同一个原乘法类，因为指数减 mod p 与分片 refinement 相容。均把 $V,P$ 在 $s$ 上取值，简记 $V,P$。取
$$
\mathcal K_m=k(E)^\times/k(E)^{\times m},\qquad R_m=\mathbf Z/m .
$$
乘法类用加法记号。记 $v=[V],w=[P]$，$M_1=R_m v+R_m w$。对非零分离 Gaussian ideal $(\gamma)$（即 $\pi\nmid\gamma$，允许 $\bar\pi$ 或 $q$ 因子）定义
$$
v_\gamma=[\gamma]^*v,\quad w_\gamma=[\gamma]^*w,\quad
M_\gamma=R_m v_\gamma+R_m w_\gamma .
$$
单位 associates 给同一层同一两基向量（$V,P$ 均 $\mu_4$-invariant），以下只按 ideals 编号。

**定理。** 由 $v,w$ 经任意有限 Gaussian pullbacks、norms、$R_m$ 线性组合生成的最小模块 $\mathcal M$ 恰为
$$
\boxed{\quad \mathcal M=\bigoplus_{(\gamma):\,\pi\nmid\gamma} M_\gamma,\qquad
M_\gamma\simeq R_m^2 .\quad} \tag{1}
$$
它的 divisor-mod-m 读数是 injective。若一个 $\mathcal M$ 元素在 $E[q]$ 之外的全部 valuation 为 $0\bmod m$，则它属于 $M_1$；反之亦然。即
$$
\boxed{\mathcal M\cap\{\xi:\operatorname{supp}(\operatorname{div}_m\xi)\subset E[q]\}
=M_1.} \tag{2}
$$

所有 operators 的精确公式如下。对 $\delta\ne0$，若 $q\nmid\delta$，令 $a_\delta=\lambda(N\delta)/c_m\in R_m$。
- Base norm $N_\delta v=v-a_\delta w,\ N_\delta w=w$ 若 $q\nmid\delta$；若 $q\mid\delta$ 两者皆为 0。
- 对分离 $\beta$，$[\beta]^*v_\gamma=v_{\beta\gamma}$，$[\beta]^*w_\gamma=w_{\beta\gamma}$。
- 写 $g=\gcd(\delta,\gamma),\,\delta'= \delta/g,\,\gamma'=\gamma/g$，则在两基向量上的 norm 为
$$
N_\delta v_\gamma=
\begin{cases}N(g)(v_{\gamma'}-a_{\delta'}w_{\gamma'})&q\nmid\delta',\\0&q\mid\delta',\end{cases}
\quad
N_\delta w_\gamma=
\begin{cases}N(g)w_{\gamma'}&q\nmid\delta',\\0&q\mid\delta'.\end{cases} \tag{3}
$$
- Frobenius pullback $[\pi]^*v_\gamma=p(v_\gamma+w_\gamma),\ [\pi]^*w_\gamma=pw_\gamma$；故 $[\pi^r]^*v_\gamma=p^r(v_\gamma+r w_\gamma)$，$[\pi^r]^*w_\gamma=p^r w_\gamma$. 系数都在 $R_m$，尤其纯不可分 pullback 在 mod p 消失，而不是新增一层。

这些公式计算包括 $p^a$ 深度的每个有限 word，不用选任意 Artin–Schreier phase。

## 2. 实际 label 与 base norm

$s$ 在非零 q-torsion 上 unramified，$\mu_4$ 的 orbit 全为四点。$N:\mathbf F_{q^2}^\times\to\mathbf F_q^\times$ surjective，故每个 $j$ 都出现。$F$ 表示 coefficient Frobenius，$F(P_j)=P_{j+1}$（模 m）；这是 $N(\pi)=p$ 以及实际 $j(\pi u)=j(u)+1$。因此
$$
F(V)=V P_0^m/P,\qquad F(P)=P .
$$
在 $\mathcal K_m$ 上 $F(v)=v-w,\ F(w)=w$。常数域 algebraically closed，所有非零常数皆 m 次幂，故可在乘法类中删除常数而不能随意删除非常数函数。

对 $q\nmid\delta$，$[\delta]$ 在 $E[q]$ 上 bijective，且实际 norm label 加 $a_\delta$。函数域 norm 的 divisor 是 divisor pushforward（几何点 residue-field degree 为 1，包含 inseparable case；这是 norm valuation formula）。所以 $N_\delta V$ 的每个非零 q 点之 multiplicity 是 $j-a_\delta$ 的 $0,\ldots,m-1$ 代表，$O$ 极点阶等于原阶。与
$$
V P^{-a_\delta}\prod_{j=0}^{a_\delta-1}P_j^m
$$
有完全相同的 divisor，这里 $a_\delta$ 取上述整数代表。比值是非零常数。未加权 $P$ 的 divisor 同样保持。若 $q\mid\delta$，整个 divisor pushforward 在 $O$，其 coefficient 是原 degree 0，故两个 norm 都是常数。这同时处理 $q$-power norms，未假设 $q$ 不除任何 word 的总 degree。

## 3. 分离层的独立性与返回原支撑

若 $\pi\nmid\gamma$，$[\gamma]$ étale；因此 $\operatorname{div}(v_\gamma)$ 在点 $T$ 的 valuation-mod-m 恰为 $\operatorname{div}(V)$ 在 $[\gamma]T$ 的 valuation-mod-m。其支撑包含于 $E[q\gamma]$，对 $w_\gamma$ 亦然。在 $[\gamma]T$ 为非零 q 点的情形，两个 valuations 恰为 $(j([\gamma]T),1)$，没有 ramification 倍数。

需要 exact annihilator 点而不是任意 primitive 假设。对任意分离 Gaussian ideal $(\eta)$，$E[\eta](k)$ 作为 $\mathcal O$-module 同构于 $\mathcal O/(\eta)$：由 CRT 分解到每个 $\mathfrak l^r\mid(\eta)$。$\mathcal O$ 为 PID，结构定理把 $\mathfrak l$-primary 有限模块分成 $\mathcal O/\mathfrak l^b$ 的直和。其 $\mathfrak l$-torsion 的 order 是 $N\mathfrak l$，因为 $[\mathfrak l]$ separable degree $N\mathfrak l$，且位于 $E[\mathfrak l^r]$ 中；故仅一非零 summand。全 order $N(\mathfrak l^r)$ 又固定其指数为 r。这里也包括 $\mathfrak l=(\bar\pi)$。应用于 $\eta=q\gamma$，选 exact annihilator $(q\gamma)$ 的 $T$，即 module generator。它在 $[\gamma]$ 下映到非零 q-torsion，且所有非零 q-torsion 都有这样的 generator lift：在 $\mathcal O/(q\gamma)$ 的 generator 参数中要求一个指定 nonzero residue mod q，并在其它 prime powers 处任取 units；CRT 给 lift，即使 $\gamma$ 自身含 q 幂也成立。

给有限表达 $\xi=\sum_\gamma(A_\gamma v_\gamma+B_\gamma w_\gamma)$。在其 index set 中取按 divisibility maximal 的 $\gamma$。在 exact-annihilator $(q\gamma)$ 的 $T$，除 $M_\gamma$ 外所有层皆无支撑：若 $T\in E[q\gamma_1]$，则 $(q\gamma)$ 的生成元整除 $q\gamma_1$，即 $\gamma\mid\gamma_1$，maximality 强迫 associates。故在该点 valuation-mod-m 为
$$
A_\gamma j([\gamma]T)+B_\gamma .
$$
按上一段 lift，实际 $j=0$ 与 $j=1$ 都可选。若 $\operatorname{div}_m\xi=0$，两次读取给 $B_\gamma=0,A_\gamma=0$，在 $R_m$ 上无需除任何非单位。删除这一层后有限归纳，证明所有层的 direct sum 和 divisor-mod-m injectivity。这避免了仅凭 divisor 相同 mod m 就在全 Kummer 空间识别函数类的错误（全空间可能有非零 Picard m-torsion）。

若仅知 $\operatorname{div}_m\xi$ 的支撑在 $E[q]$，每个 maximal nonunit $\gamma$ 的上述 $T$ 都不在 $E[q]$，相同 argument 逐层删掉所有 nonunit。最后仅 $M_1$。反向由 $V,P$ 的原 divisor 立即成立。因此 (2) 严格是 mod m 支撑判别，允许所有被 p^a-th-power 修改的代表。

## 4. 全 word operators，包含有限 flat base change

分离 pullback 的公式是同源复合。对 norm，分解 $g,\delta',\gamma'$ 如 (3)。在函数域层有 $N_g[g]^*=\deg[g]$（multiplicative 记号是取 $\deg[g]$ 次幂）。且 coprime $\delta',\gamma'$ 的 endomorphism square 为 cartesian，包含 $\delta'$ 可能 inseparable 的情况：取 $a\gamma'+b\delta'=1$，对 fiber product 的点 $(P,Q)$ 满足 $[\delta']P=[\gamma']Q$，逆映射 $T=[a]P+[b]Q$ 使 $[\gamma']T=P,[\delta']T=Q$。这些等式是 group scheme morphism identities，故不只验证几何点。Finite flat norm 是乘法算子的 determinant，随 base change 严格相容，于是 $N_{\delta'}[\gamma']^*=[\gamma']^*N_{\delta'}$。在 $\mathcal K_m$ 中得到
$$
N_\delta[\gamma]^*=N(g)[\gamma']^*N_{\delta'} .
$$
用 §2 base formulas 即得 (3)，没有忽略 $N(g)$ 中的 p 幂。

最后，$[\pi]$ 为方程在 $\mathbf F_p$ 上的 p-Frobenius；对任意 $h\in k(E)^\times$，$[\pi]^*h=(F^{-1}h)^p$（$F^{-1}$ 作用系数，$x,y$ 固定）。在 $\mathcal K_m$ 为 $pF^{-1}$。与所有 $[\gamma]^*$ 交换，因为 $\gamma$ 在 $\mathbf F_p$ 上定义。由 §2 的 unipotent $F$ 公式得最后一组 operator identities。任意非零 Gaussian pullback 分解成纯不可分 $\pi^r$ 与 separable $\gamma_0$，以上覆盖所有操作。

所有右侧皆落在 (1) 的 direct sum，故该 direct sum 是 invariant module；另一方面每个 $M_\gamma$ 是从 $M_1$ 一次实际 pullback 得到，故正是 generated module。这完成 (1)–(3)。

## 5. 对原 R47 两个指定读数的精确推论与限制

仅在 a=1 回到原 R47。定义对 q-supported class $\xi$ 的实际旧读数
$$
\mathcal L_d(\xi)=\sum_{u\ne0}\operatorname{ord}_{C_u}(\xi)\,K_{d,p}(C_u)
$$
（mod p valuations；$K_{d,p}$ 的旧极不碰 q-torsion）。由 756ebc0c R1 §3、R47，完整未加权和为 0，完整加权和为 $W_d$。故 $\mathcal L_d(v)=W_d/c$、$\mathcal L_d(w)=0$，保原所有 u 与原 q-label。若一个 Gaussian norm/pullback word 的任意有限整线性组合在 divisor-mod-p 层消除**全部额外支撑**，即返回原 $E[q]$，那么它必等于 $A v+B w$，其两个真实读数同时为
$$
(\mathcal L_{137}(\xi),\mathcal L_{219}(\xi))
=\frac{A}{c}(W_{137},W_{219}).
$$
因此既使允许全部分离 pullback（它们确实产生无限多独立新层）以及与 norm 混合后进行精确消元，仍不能在返回原支撑的这个类中产生第三个独立原标签或另外一组独立旧读数。对于 m=p^a，(2) 仍精确成立；只把其 mod p reduction 用作本段 R47 witness，不移植未知高阶原比较。

这不是对任意 rational map、translations、改变旧核或不返回原 q 支撑的 correspondences 的否定结果；这些操作可能有额外项，必须另外证明它们的实际原比较。也不表明某个原 $W_d$ 非零。真正所缺仍是随 q 变化的 actual old pairing 在无穷研究 p 上逃离零，或 93e06dda R5 的完整原排除进程非零。没有新增成功研究素数，两原目标均未完成。没有调用未公认外部论证或 RH/GRH。
