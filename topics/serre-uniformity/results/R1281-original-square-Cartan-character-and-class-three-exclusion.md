# R1281：原 Cartan 平方特征的三次迹以及虚二挠类数三的完全排除

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$，模 $p$ 像为原非分裂 Cartan 正规化子；$K=k_N$ 为其虚二次商域，$k_2$ 为二挠符号域。下列情形均不可能：
$$
\begin{array}{ll}
\text{(a)}& p\equiv1\bmod12,\quad h(K)=3;\\
\text{(b)}& p\equiv1\bmod3,\quad K=k_2,\quad h(K)=3;\\
\text{(c)}& p\equiv1\bmod3,\quad k_2\text{ 虚二次},\quad h(k_2)=3 .
\end{array}                                                       \tag{ST.1}
$$
三条均允许非整 $j$。关键限制是同一个 Cartan 特征的平方在主理想上的值。它在非主三阶理想上给真实整数迹的三次多项式。每个域只需一个或两个分裂素数，全部至多 $23$；无需指定二挠三次特征在好素数上的取值。

## 1. 平方惯性型与互反公式

写 $C=\mathbf F_{p^2}^\times$、$\lambda:G_K\to C$，$\mu=\lambda^2$，并以算术 Frobenius 约定理想的 Artin 映射。在 (a) 的条件下，R58 (58.3)、(58.9) 已给 $\mu$ 在 $p$ 外无分歧，并可一次选取 $\mathcal O_K/p\simeq\mathbf F_{p^2}$ 的方向，使 $\mu|_{I_p}=\omega_2^2$。

对 (b) 考虑完整的类数三清单。由 R91 (91.3)，每个 $K$ 的判别式均为 $-D$，其中 $D$ 是 §3 中的奇素数。在任一奇 $q\ne p$ 潜在乘法时，R2 给 $E[p]$ 惯性为标量 $\pm1$。潜在好且 $q\ne D$ 时，R1272 §1 由实际 $E[2]$ 不分歧排阶四，完整惯性阶至多二。若 $q=D$，$K$ 在 $q$ 分歧，原商号已排潜在乘法。于是实际惯性为温和 $C_4$，其生成元映到商号的负元；限制到 $K$ 的惯性正好只余 $\{\pm1\}$。在二处，$2$ 不能是分母，$K$ 未分歧给惯性在循环 $C$ 中，$3\nmid 2(p+1)$。潜在好惯性至多四而 $d_{k_2}$ 奇，Freitas–Kraus 的 C4 行排四，如 R1272 §2。故 $\mu$ 在所有 $w\nmid p$ 无分歧，包含二、三及 $D$ 上方。

R5 给 $p$ 在 $K$ 惰性。由于 $K=k_2$，$E[2]$ 在 $p$ 不分歧。R15、R1272 §1 给 $E$ 在 $p$ 潜在超奇异，特殊纤维的 $j$ 非零、好约化最小惯性阶至多四。阶四会在 $E[2]$ 给换位，故在 $p$ 至多需二次扭使 $E$ 好超奇异。好超奇异时 R21 的 $e=1$ 结果给基本惯性特征 $\omega_2$ 或 $\omega_2^p$；平方消去该扭的字符。由此同样可选择一个方向，使 $\mu|_{I_p}=\omega_2^2$，包括 $p\equiv7\bmod12$。

在这个固定方向，$p$ 单位 $\alpha$ 的局部 Artin 值为 $\widetilde\alpha^{-2}$，其中 $\widetilde\alpha$ 表示 $\alpha$ 在惰性剩余域中的像。由主 idèle 互反与 $p$ 外无分歧，有限理想部分的算术 Artin 值满足
$$
             \mu((\alpha))=\widetilde\alpha^2\qquad
               (\alpha\in K^\times,\ v_p(\alpha)=0).              \tag{ST.2}
$$
这与 R58、R63 的取向一致；只有一次全局嵌入选择。

## 2. 给全部辅助素数作同一次二次扭

本篇每个用到的 $q\le23<p$ 都在 $K$ 分裂。若在 $q$ 潜在乘法，R63 §3.1 的分裂 Tate 曲线 Frobenius 特征值为 $1,q$，非分裂 Cartan 中有有理特征值的元素必须为标量，故 $q\equiv1\bmod p$，与 $1<q<p$ 冲突。于是各 $q$ 潜在好。在 (a) 用 R58 §2，在 (b) 用 §1，完整 $G_{\mathbf Q_q}$ 的惯性均为 $1$ 或标量 $\{\pm1\}$，因为 $q$ 分裂且 $K_{\mathfrak q}=\mathbf Q_q$。把所有需要在奇辅助素数处去掉标量惯性的 $q$ 各乘一次，同时包括若有需要的 $p$，得到一个有理二次扭。所有其它奇处受这些因子的影响至多为未分歧扭。若辅助 $q=2$，在上述奇数扭之后再乘 $1,-1,2,-2$ 之一，使二处也好：R1272 §2 中心的二次惯性特征可延拓为整个二处分解群的二次特征，而模未分歧平方类 $5$，这四个有理数已给二处的全部选择。这一步不添加新的奇处分歧。得到一个 $F/\mathbf Q$，在本域全部辅助素数同时好，在 $p$ 好超奇异。二次扭不改变 $\mu$、$K$、$k_2$ 或 $j$。

某个分裂 $q$ 之上选 $\mathfrak q^3=(\alpha)$，其中
$$
     \alpha=(T+Y\sqrt{-D})/2,\qquad T^2+D Y^2=4q^3 .
$$
下列每行 $T,Y$ 同奇偶，且 $(T,Y)$ 的两坐标不同时被 $q$ 整除；$q=2$ 两行的 $T,Y$ 皆奇，$\alpha=(T-Y)/2+Y(1+\sqrt{-D})/2$ 的第二坐标为奇。于是 $q\nmid\alpha$ 于整数环中，范数式说明 $q$ 分裂且 $(\alpha)$ 是其一个素理想的纯三次幂。交换两个理想只改变共轭。对该 $\mathfrak q$，$\beta=\lambda_F(\operatorname{Frob}_{\mathfrak q})$ 满足 $\beta+\beta^p=a_q(F)$、$\beta^{p+1}=q$、$\beta^6=\widetilde\alpha^2$。故 $\beta^3=\pm\widetilde\alpha$。与 $p$ 次共轭相加，用 $S_3(a,q)=a^3-3qa$ 得
$$
       S_3(a,q)\equiv\pm T\pmod p,\qquad
       a\in\mathbf Z,\quad |a|\le2\sqrt q.                       \tag{ST.3}
$$
这里需要的是 $F$ 的真实整数 Hasse 迹。允许两个号只扩大必要候选集，不把不同 $q$ 的号声明为自由的全局特征。

## 3. 十六个域的首个见证

因 $S_3(-a,q)=-S_3(a,q)$，对整数 $0\le a\le\lfloor2\sqrt q\rfloor$ 可列出不同的 $|S_3|$：
$$
\begin{array}{c|l}
q& |S_3(a,q)|\\\hline
2&0,4,5\\
3&0,8,10\\
5&0,4,14,18,22\\
7&0,20,34,36\\
11&0,18,32,40,58,68,72\\
13&0,18,38,70,90,92 .
\end{array}
$$
对每行只保留整除某个 $|S_3|\pm T$ 的素数 $p>37$、$p\equiv1\bmod3$。表中没有 $|S_3|=T$ 的零因子。最后一列先不使用 $p$ 惰性，便于逐项核验。

| $D$ | $q$ | $T$ | $Y$ | 首行容许 $p$ |
|---:|---:|---:|---:|---|
|23|2|3|1|无|
|31|2|1|1|无|
|59|3|7|1|无|
|83|3|5|1|无|
|107|3|1|1|无|
|139|5|19|1|无|
|211|5|17|1|无|
|283|7|33|1|67|
|307|7|12|2|无|
|331|5|13|1|无|
|379|5|11|1|无|
|499|5|1|1|无|
|547|11|56|2|无|
|643|7|27|1|61|
|883|13|29|3|61、67|
|907|13|25|3|43、67|

此处 $D=883,p=67$ 不满足 R5 的惰性，因为 $-883\equiv-12\pmod{67}$，$(-3/67)=1$（$67\equiv1\bmod3$）。余下五对用下表的第二个分裂素数。迹列直接列出 $a=0,1,\ldots,\lfloor2\sqrt q\rfloor$ 所得 $S_3(a,q)\bmod p$，保留整个 Hasse 区间（负号由目标的两号吸收）。

| $D,p$ | $q$ | $T,Y$ | $\{T,-T\}\bmod p$ | 全部顺序迹 |
|---|---:|---|---|---|
|283,67|11|71,1|4,63|0,35,9,62,66,27,18|
|643,61|23|131,7|9,52|0,54,53,3,32,24,46,43,21,47|
|883,61|17|137,1|15,46|0,11,28,57,43,53,32,47,43|
|907,43|19|69,5|26,17|0,30,23,28,8,12,3,30,13|
|907,67|19|69,5|2,65|0,11,28,57,37,41,8,11,56|

每行都满足前面的纯范数恒等式，且目标与迹列无交，故 (ST.3) 将所有候选排除。以上证明 (a)、(b)。对于 (c)，R1277 已从原二挠域出发排除 $k_N=\mathbf Q(i)$ 另一可能，给出 $k_2=k_N$；再用 (b) 即得。R91 的十六域清单在此只用于判别式完备性，未使用其 $C^3$ 惯性、非平凡三次角色或模九条件。

主要全局问题仍有别的商域和二挠域，尤其此处的非主理想三次关系没有排除海格纳类数一的非整 $j$ 候选。来源为 [R2](R2-exact-tate-local-criterion.md)、[R5](R5-quadratic-self-twist-and-inertness.md)、[R21](R21-twelfth-power-signature-and-cm-twists.md)、[R58](R58-ring-class-splitting-and-small-split-primes.md)、[R63](R63-all-prime-classes-and-quotient-discriminant-growth.md)、[R91](R91-unramified-cubic-class-number-three-prime-bound.md)、[R1272](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md)、[R1277](R1277-original-odd-two-division-discriminant-and-dyadic-inducing-field.md)。全篇有限表为上列小整数恒等式，未运行数学程序。
