# R2088 — 满二初旋转消去原二号大导子与真反向分子积

2026-12-07（台北），Astra-serre-272e3495-20261206。冻结
c2b6d849214d16bc005b438b0af6b2dc1a74b37e，
blob b37e2446d0f2e9e3e470be023886bb70e84ee238，全文根审。

## 原结论

设原非 CM \(E/\mathbf Q\) 在 \(p>37,\ p\equiv11\pmod{12}\) 异常，
Cartan 号域是 \(M=\mathbf Q(\sqrt{-3})\)。写
\(J=m/n\) 既约、\(n>0\)，设 \(n\) 是平方，且原二挠号域
\(k=\mathbf Q(\sqrt{J-1728})\) 满足 \(k_3=M_3\)。
令 \(L=3^{v_3(p+1)}\)，\(\rho\) 为原旋转的满 \(L\) 初角色，
\(\chi_J\) 为 \(J\) 的实际 Kummer 三角。选
\(\Omega=\chi_J^b\rho^j,\ b,j=\pm1\)，其在二处单位上的角色非平。
置 \(f=\operatorname{cond}_{\rm ring}^{(3p)}\Omega\)，则
\[
 \boxed{f>p^{3/4-\epsilon}\quad\text{对全部有理 }J,\qquad
        f>p^{1-\epsilon}\quad\text{若 }J\in\mathbf Z.} \tag{2088.1}
\]
阈值对每个固定 \(\epsilon>0\) 成立。
不加三处平/野条件；不乘 \(k\) 的变化奇导子。

特别，当 \(p\equiv11\pmod{24}\)、\(n\) 平方且 \(v_2J=8\)，
不须另假设三进条件。令
\[
 Q=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid m\\
                    3\nmid v_qm,\ (q/p)=1}}q,\qquad
 P=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid n\\3\nmid v_qn}}q .
\]
则
\[
          \boxed{PQ>p^{3/4-\epsilon},\qquad
                  Q>p^{1-\epsilon}\ \text{若 }J\in\mathbf Z.} \tag{2088.2}
\]
原 \(J-1728\) 的奇支撑及分子中的二次非剩余素可任意大。
这里只给原指定方向素积的必要界。一般大 \(P,Q,f\) 仍未排。

## 满二初角色为何不付变化的二号导子

令 \(2^t\Vert p+1\)。\(p\equiv11\pmod{24}\) 时 \(t=2\)；
\(p\equiv23\pmod{24}\) 时必须保留整个 \(2^t\) 初坐标，
不能只取四阶商而把原唯一对合杀掉。
在同一个原线性 CM 标架中，
\[
 \xi|_{G_M}=\epsilon_k|_{G_M},\qquad
 \rho_{2^t}=\rho_{2^t,0}^{\rm CM}\xi|_{G_M},
\]
故真正测试角色为
\[
 \Theta=\epsilon_k|_{G_M}\,\Omega\,\rho_{2^t}
       =\Omega\,\rho_{2^t,0}^{\rm CM}. \tag{2088.3}
\]
CM 因子在二、三单位上平，三处均匀子可能的二号仍保留。
因而 \(\Theta\) 的去 \(3p\) 导子恰为原 \(f\)。

对 \(p\equiv23\pmod{24}\) 的校准另用 R294 真惯性指数：
\(\nu^6\) 在 \(p\) 的惯性是 \(\omega_2^{-\delta(p^2-1)/2}\)，
其分歧当且仅当 \(\delta=v_p\Delta_{\min}\) 奇，
也当且仅当 \(v_p(m-1728n)\) 奇，故没有额外 \(p\) 因子。
二处真 \(C_4\) 惯性和原 Hilbert 恒等式再消未知二因子。
这一步不把 \(p\equiv11\pmod{24}\) 的乘子号证明直接挪到另一同余类。

\(\Theta\) 的阶恰为 \(2^tL\)。物理源的行列式像是平方，
有定义在 \(M(\sqrt{-p})\) 上的两个几何分量。
保留整条算术曲线、两分量的 \(j_i^*\infty\) 和交换它们的 deck 生成元；
在原 \(H/M\) 上读 \(\sigma Z=uZ\)，不先缩到固定单分量的子域。
各算术 \(g\) 与它的行列式扭分别保留在自己的 Hecke 槽。

二处的真 sign 型、三处的真 cuspidal 型和 \(p\) 处的
\(V_\alpha\) 主级数在同一 \(\Theta\) 上给 Gram 非零及秩零。
二面体域的两个虚二次子域在 \(p\) 都不分裂；若有对应 CM 诱导成为
此主级数，两惯性角色之比至多二阶，和精确高阶 \(\alpha^2\) 矛盾。
有限端用同一 \(6p\) 原尖的首槽，得四分之三整性。
复端保留联合 Hecke/deck 的整数格，因
\(\mathbf Q(\zeta_{p-1})=\mathbf Q(\zeta_{(p-1)/2})\) 与
\(\mathbf Q(\zeta_{2^tL})\) 导子互素，精确分离不额外支付满偶阶。
两个反射 Frobenius 的整算子消挠，接原固定 CM 高度界给整数近线性。

## 真 \(v_2J=8\) 消费者及旧空范围的更正

原平方分母与 Bockstein 范数关系已蕴含
\[
                  (3,J-1728)_2=(3,J-1728)_3. \tag{2088.4}
\]
若 \(v_2J\ge8\)，左边为正；结合原三处必歧的二号，只能有
\(k_3=M_3\)。在 \(v_2J=8\) 时还得到 \(k_2\) 分裂。
对同一个消去正向分子素的 \(\Omega\)，原局部乘子号为
\(s_T\xi(2)=-\chi_k(2)=-1\)。
Freitas–Kraus 原 Theorem 1(i) 在
\(p\equiv11\pmod{24}\) 的 \((2/p)=-1,(3/p)=1\) 给
两个缺陷三模型的最小判别式赋值模三不同，故这同一 \(\Omega_2\) 非平。
R2084 的原方向测试又给反向素都是二次剩余，故 \(f\le2PQ\)，得到 (2088.2)。
在 \(p\equiv23\pmod{24}\) 不得用这一自动选择，仍须明确假设 \(\Omega_2\ne1\)。

(2088.4) 也说明旧 R2052 的
\(t_2=\sqrt[3]J\equiv20\pmod{32}\)、\(v_3J\ge6\)、平方分母
组合原本为空：二处 Hilbert 号负，三处正。
其 IV 中依赖此组合的消费者与 V 的该窗口不作为新有效范围；
一般分裂素 Frobenius 计算和 \(p\equiv23\pmod{24}\) 的 \(s_T=+1\)
局部证明独立有效，R2084 使用的是这两条独立事实。
这项旧蕴含更正不另计一个新结论。

本条新增的是把真二号测试中的变化大导子通过满二初角色实际消掉，
包括三野和 \(v_2J=8\) 无三进前提的指定分子窗。
没有把两种首频不同的源混为同一个频率；无原素数扫描。

## 完整冻结证明

### The quartic rotation removes the varying sign conductor from the dyadic toric test

Let $p>37$, $p\equiv11\bmod24$, be an exceptional nonsplit Cartan-normalizer prime for a non-CM elliptic curve $E/\mathbf Q$ whose actual Cartan field is $M=\mathbf Q(\sqrt{-3})$. Write $J=m/n$ in lowest terms, $n>0$, and let $k$ denote the sign field of $E[2]$. Assume $n$ is a square and $k_3=M_3$, i.e. $[J-1728]_3=[-3]$. Let $L=3^{v_3(p+1)}$, let $\rho$ be a faithful coordinate on the $L$-primary part of the true projective rotation, and let $\chi_J$ be the Kummer character of $J$ over $M$. For $b,j=\pm1$ put $\Omega=\chi_J^b\rho^j$, and let $f=\operatorname{cond}^{(3p)}_{\rm ring}(\Omega)$. The integral bound in this note concerns this conductor itself. In particular it involves no factor from the varying odd discriminant of $k$.

**Theorem.** If $\Omega_2$ is nontrivial on the units of $M_2$, then for every $\epsilon>0$ and all sufficiently large $p$,
$$
    f>p^{3/4-\epsilon},\qquad f>p^{1-\epsilon}\quad\text{if }J\in\mathbf Z.       \tag{1}
$$
There is no hypothesis on $\Omega_3$. When $\Omega_3$ is trivial this is the earlier three-partition result. The additional case is wild at both small primes.

**A test on the original numerator.** For $p\equiv11\bmod24$, assume only that $K=M$, $n$ is square and $v_2(J)=8$. The condition $k_3=M_3$ then follows from (4) below. Define
$$
 Q=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid m,\ 3\nmid v_qm\\(q/p)=1}}q,\qquad
 P=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid n,\ 3\nmid v_qn}}q .
$$
Then $PQ>p^{3/4-\epsilon}$, and $Q>p^{1-\epsilon}$ for an integer $J$. No triadic cube or tame-wild condition is needed. The prime factors of $J-1728$ and the active nonresidue primes in the numerator are unrestricted. The condition $v_2(J)=8$ makes the cubic character selected by the numerator necessarily nontrivial at two; this is proved in §5.

## 1. The original even character

Write $\epsilon_k$ for the sign character. The dyadic calibration of the same original linear comparison gives
$$
 \xi=\kappa^2=\nu^6,\quad [d_\xi]=[3^c|X|],\quad
 (-1)^c=(-1)^{v_3X}\left(\frac{|X|3^{-v_3X}}3\right),\quad
 s_T=-\left(\frac{\operatorname{sgn}(X)n}{p}\right),\quad X=m-1728n.
$$
Since $n$ is a square and $k_3=M_3$, the second sign is $\operatorname{sgn}X$. Consequently $d_\xi/(J-1728)$ is $1$ modulo squares if $X>0$, and $-3$ modulo squares if $X<0$. In particular $\xi|_{G_M}=\epsilon_k|_{G_M}$. This equality involves the true character on the full Galois group, including all odd ramified primes. [Proof of the original calibration, §3](../notes/2026-12-07-quadratic-characters-of-the-numerator-primes-that-reverse-the-original-cubic-marking.md).

Let $c_4:C=\mathbf F_{p^2}^\times/\mathbf F_p^\times\longrightarrow\mu_4$ be either surjective coordinate; here $v_2(p+1)=2$. Write $\rho_4$ for its pullback along the original projective representation over $M$, and $\rho_{4,0}^{\rm CM}$ for its pullback using the same linear CM embedding and the reference $A_1:y^2=x^3+1$. In $\lambda=\psi_1\nu_3\nu_4$ the cubic part makes no contribution to $c_4$. For $z\in\mu_4$ the map into the projective group kills $-1$ and sends $i$ to the element of order two. Either $c_4$ maps that element to $-1$. Hence
$$
 \rho_4=\rho_{4,0}^{\rm CM}\xi|_{G_M},\qquad
 \Theta:=\epsilon_k|_{G_M}\,\chi_J^b\rho^j\rho_4
       =\Omega\,\rho_{4,0}^{\rm CM}.                              \tag{2}
$$
The CM factor is unramified away from $6p$. At two $A_1$ has good reduction after a tame cubic extension, so its quartic factor is trivial on units. At three $A_1[2]$ is defined over $M_3$, precluding wild order-three inertia on the good geometric fibre. The remaining inertia over $\mathbf Q_3$ is cyclic tame of order dividing four; if the order is four its restriction over the ramified quadratic $M_3$ has order two and acts as the central sign. Thus the projective quartic CM character is trivial on units also there. A possible order-two value on $\sqrt{-3}$ at three is retained in $\Theta$. It follows that $f_\Theta=f$ and the cubic unit characters of $\Theta_2,\Theta_3$ agree with those of $\Omega$.

If $\Omega_3=1$, apply §5 of [the unmarked three-partition and rotation theorem](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md). Henceforth suppose $\Omega_2,\Omega_3$ are both nontrivial. The global order of $\Omega$ is $L$: this is automatic for $L\ge9$ since multiplication by a cubic character preserves exact order, and for $L=3$ it follows at two. The rotation $\rho_4$ has order four and its product with $\epsilon_k$ still has order four. Thus $\Theta$ has order $4L$. It is an anticyclotomic ring-class character. For the quadratic factor in (2) rational ideles act trivially over $M$; for the original rotation characters the same follows from transfer to the rotation subgroup in the dihedral projective extension. Its field $H/M$ is cyclic; over $\mathbf Q$, complex conjugation acts by inversion and has order two.

## 2. The two determinant components

On the actual signed two-marking, the oriented three-partition and the directed $p$-Cartan, take the arithmetic subgroup defined by the kernel of
$$
 (h,z,t)\longmapsto\operatorname{sgn}(h)\, z^b\,\rho_0(t)^j c_4(t),
 \quad (h,z,t)\in S_3\times C_3\times C,
$$
where $\rho_0$ is the geometric coordinate defining $\rho$. Include all projective scalar lifts at all levels. The original marked point over $H$ follows by applying this map to its actual Galois labels over $M$; for a generator $\sigma$ of $\operatorname{Gal}(H/M)$ one has $\sigma P=uP$ with the corresponding deck transformation $u$ of order $4L$.

On this kernel the $p$ determinant is a square. Indeed $c_4^2$ is the quadratic character of $C$, which equals the square class of its determinant (norm before projectivizing). Conversely any square determinant has a lift to $C$; its quartic value is a sign, cancellable by the two-marking. At fixed determinant one may adjust the cubic value arbitrarily by a norm-one element since the latter projects to the squares in $C$ and $L$ is odd. This proves that the determinant image is exactly the squares. Over the oriented three-partition base $M$, keep **both** resulting geometric components. Their field of definition is $M'=M(\sqrt{-p})$: the determinant of the elliptic representation is cyclotomic and $p\equiv3\bmod4$. In fact $\Theta^{2L}$ is that same determinant square character on $G_M$, so $H$ contains $M'$. The two components are exchanged by $u$.

For a point on the component $C_i$, place
$$
        Z_i(P)=\deg(j|_{C_i})[P]-j_i^*(\infty)
$$
in that component of the Jacobian and place zero on its conjugate component. Their product over an algebraic closure descends over $M$ as a restriction of scalars. This defines a true $Z(P)$ with $\sigma^v Z(P)=u^v Z(P)$ for every $v$. In particular the relevant Galois character has order $4L$ on $H/M$. Restricting the Galois group to $M'$ before making this comparison would discard the generator interchanging the components.

All prime-to-level Hecke correspondences and full-level changes of marking can first be taken on the full arithmetic Weil components, then evaluated on these marked points. They separate the arithmetic forms $g$ and $g\otimes\chi_{-p}$ whenever distinct, even if their geometric level modules agree on restriction to one component. Explicitly the usual maps to $X_0((6p)^2)$ use two transverse full-level lines and the dual of the first isogeny followed by the second. They are algebraic on the complete arithmetic union. Translates and traces from the kernel give the marked subspace of each true eigenform. Conjugation interchanges the components in the source. A nonzero $u$-eigenvector has nonzero restriction to both because $u$ exchanges them. In particular the normalized differential and the arithmetic point may be evaluated at the same actual cusp. This argument keeps the individual arithmetic Hecke system in its own Galois and deck slot.

## 3. The toric period, its field, and the finite place

Use the Hamilton algebra of discriminant two with its Hurwitz order, and the same oriented embedding of $M$ as in the dyadic sign proof. On the division side at two the regular $\mathbf F_4^\times$ character $\Theta_2|_{\mathcal O_{M,2}^\times}$ gives the required three-part; on the split side this is the genuine cuspidal sign of $\mathrm{GL}_2(\mathbf F_2)$. Its $U_2$ frequency is nontrivial. At three use the fixed depth-zero cuspidal $W_3$ and the vertex with multiplier $\mathbf Z_3+3^{c_3-1}\mathcal O_{M,3}$, where $3^{c_3}$ is the local ring conductor. The stabilizing units modulo level three have a nontrivial $U_3$ character, and the compact-induced matrix coefficient vanishes on elements carrying the vertex to another one. Thus this test works for either possible value of the quartic factor on the uniformizer. At $p$ take principal series $V_\alpha$ as in R2070. Its restriction to the nonsplit torus is regular, so the toric line of character $\Theta_p$ and the physical line of character $\kappa=\rho_0^j c_4$ both exist. No equality of these lines is required. The original weights of order $4L$ continue to have absolute value one. The reciprocal unit embedding at two is distinct in $\mathbf F_4$, so different orientations do not cancel a diagonal main term. The class sum is compatible with the global units since (2) is a single idele character.

These are the Riesz columns of the dyadic sign proof, now with character $\Theta$ and the same prime-to-$3p$ conductor $f$. For clarity, the Gram estimate is unchanged also quantitatively. For columns at inert auxiliary primes $r,s\in[R/2,R]$ one uses the integral axes of norms $3(3^{c_3-1}fr)^2$ and $3(3^{c_3-1}fs)^2$ in the same positive definite ternary lattice. The dyadic and triadic vector scalar products have modulus at most one and are independent of $\alpha$; all finite deck coordinates in $V_\alpha$ are kept inside the $p$-group matrix coefficient. The off-diagonal count uses only the conductors of these axes. Orthogonality and the trace-pairing estimate of R2070 §8 therefore give at $R=1$ at most $p^{o(1)}(1+f^2/p)$ bad $\alpha$ over both parities; excluding the bounded number $\operatorname{ord}(\alpha^2)\le2$ is harmless. With $R=p^c$ sufficiently small depending on $\epsilon$ and $f\le p^{1-\epsilon}$, they give at least $k_0\gg R/\log p$ linearly independent columns for one true type with $\alpha$ of exact order $p-1$. These correspond to $k_0$ different arithmetic Hecke systems with nonzero toric period for the same character $\Theta$. [Gram estimate and original small operator](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md); [dyadic sign and the actual finite-place types](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md).

The Waldspurger period gives $L(g_M,\Theta,1)\ne0$ and Nekovář, Theorem A', applies to the corresponding $A_g(H)$-slot and its inverse. Indeed the three quadratic subfields of the dihedral field $H/\mathbf Q$ are $M$, $\mathbf Q(\sqrt{-p})$, and the real quadratic $\mathbf Q(\sqrt{3p})$. The two imaginary fields are nonsplit at $p$. If induction from either local quadratic Weil group yielded the principal series in question, a reducible induction would have two constituents differing by that quadratic character. The inertia ratio in $V_\alpha$ is $\alpha^2$ of order greater than two. This rules out CM by either field. The auxiliary primes satisfying the residual hypotheses of Theorem A' exist by its positive-density statement. Thus the conclusion is for the actual pair $(g,\Theta^{\pm1})$ and its simultaneous Galois conjugates, with no rank assumption for an independently twisted arithmetic form. [Nekovář, Theorem A', pp. 3–4](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

At a rational pole and in the putative small-conductor window the Tate inertia has trivial projective $p$-rotation. The exponent of $q$ in $n$ is divisible by $p$ by R2, by two since $n$ is square, and by three since $f<p$ forces $\Omega$ to be unramified at $q>p+1$. The cusp has width $6p$; the square condition on determinants does not alter its unipotent stabilizer. The $q$-integral Fourier projections have denominators supported on $6p(p^2-1)$ and the character order dividing $p+1$. For each good $\alpha$, the rank-zero Abel–Jacobi integral in its original slot forces vanishing modulo the same chosen prime of the Mellin sum of
$$
  F(v)=\sum_{x^2=d_0+v}\kappa([x+\tau])^{-1}\zeta_p^{ax},
  \qquad \tau^2=d_0,\quad (d_0/p)=-1,\quad a\ne0\bmod p .
$$
This is the original $2$-sign and $3$-partition physical test, on the selected component. The $U_2$ contribution is a unit, and $U_3$ picks the compatible primitive orientation. The proof with integral finite-group projectors is unaffected by the quadratic component field: the period is in one component, then projected arithmetically; the order of the finite group is a $q$-unit. For any nonsquare $\lambda$ the two matrices indexed by $v,1+\lambda v$ both squares, with entries $F(-d_0v/w)$ and $F(-d_0(1+\lambda v)/(1+\lambda w))$, have entrywise product $F(-d_0)^2 I$. Here $F(-d_0)$ is a nonzero root of unity even for the order-$4L$ physical character. Their ranks are at most the Mellin support size. The support is therefore $\gg\sqrt p$. Comparing with the bad count proves integrality for $f\le p^{3/4-\epsilon}$, by an arbitrarily small adjustment of $\epsilon$.

## 4. The integral bound

The count of whole arithmetic systems per type remains $m\ll p$: twisting by $\alpha^{-1}$ puts $g$ into weight two and level dividing $36p$ with fixed nebentype. The finite number of determinant components changes the geometric size by at most a fixed factor. For the primitive $\alpha$ chosen in §3, the full cyclotomic fields of orders $p-1$ and $4L$ are disjoint. Indeed $v_2(p-1)=1$ and $3\nmid p-1$, so $\mathbf Q(\zeta_{p-1})=\mathbf Q(\zeta_{(p-1)/2})$ has conductor prime to $4L$. The joint centers and the symmetric deck sums therefore separate the same $m[F:\mathbf Q]$ variables with at most $(m-k_0)[F:\mathbf Q]$ unwanted embeddings, where $F=\mathbf Q(\zeta_{p-1})^+\mathbf Q(\zeta_{4L})^+$. The basis elements $\zeta^h+\zeta^{-h}$ on the two real fields and their products have bounded size at every embedding. The good Hecke indices are polynomial in $p$ by depletion at the fixed levels and the Sturm bound. The integer-pigeonhole argument of R2076 §5 gives an integral correspondence $T$ of logarithmic norm $O((p/k_0)\log p)$, supported only on good joint pairs and nonzero on at least one. The observation concerning all arithmetic components in §2 is needed for these Hecke operators. Forming a scalar trace after suppressing the determinant label would lose the distinction between the two determinant twists. [Joint Hecke and deck construction](../notes/2026-12-07-the-full-three-primary-rotation-in-the-two-low-division-comparisons.md).

Apply $T$ to $Z(P)$. The identity with $\sigma$ and $u$ and Theorem A' give torsion; Manin–Drinfeld then gives torsion for $T[P-c]$ using a cusp $c$ of the same component as $P$. For two distinct Linnik primes congruent to $-1\bmod6p$, all Frobenius lifts on $H/\mathbf Q$ are reflections, of square one also in even dihedral order. The two operators $T_r^2-(r+1)^2$ on the full arithmetic components kill this torsion, preserve the surviving cuspidal systems and add $O(\log p)$ to the logarithmic norm. The total geometric degree is $O(p^3)$; each component is a three-branch cover of the $j$-line, so the previous polynomial lower bound for the shortest integral period holds on their product as well.

A simultaneous conjugate of the surviving joint pair has physical first Mellin coefficient $\gg\sqrt p$, by the exact-order conic second moment of R2070: the $p-1$ coefficient field can move while fixing $\kappa$ and $\zeta_p$. The tame Kummer weights have bounded geometric ramification independent of their order. The two small-place first coefficients are units. This gives a surviving differential with nonzero integral for $0<|t_\infty|<p^{-C}$. If the point is closer to the cusp than $\log|t_\infty|^{-1}\ll (p/k_0)\log p$, the period bound makes the Abel–Jacobi logarithm vanish, contrary to this differential. Thus $\log^+|J|\ll p^2(\log p)^2/R$. For an integral $J$ the original fixed-CM two-dimensional period estimate gives $1+h(J)\gg p^2$, a contradiction. Combining this with the finite-place conclusion proves (1).

## 5. The numerator direction is forced at $v_2(J)=8$

Take $b=1$ and the single $j$ that cancels all forward numerator primes, in the original linear CM marking. Write $c(x)=\psi_{x^4}/\psi_1$ over $M$; this is the fixed cubic Kummer convention of the Mordell twists. For $\gamma=[b_0^2]$ from $A_{b_0}:y^2=x^3+b_0^2$, the ratio of its character to $\psi_1$ is $c(\gamma)$, since $\gamma^4$ and $b_0^2$ differ by a sixth power. The reference $A_1$ has its cubic inertia cancelled exactly by $c(2)$ at two: the coefficient $16=2^4$ gives the good model $Y^2+Y=X^3$ by $x=4X,y=8Y+4$. Thus the conductor of the selected $\Omega$ at two is nontrivial precisely if
$$
                v_2J-v_2\gamma+1\ne0\bmod3.                      \tag{3}
$$
Only the units are being tested, so the conventional simultaneous inversion of the CM Kummer coordinate has no effect.

At $v_2J=8$, $(J-1728)/64\equiv1\bmod8$, so $k_2$ splits. Geometric inertia on the original $p$-torsion has a nontrivial cubic factor; it is cyclic of order dividing six. Indeed $3\nmid v_2J$, the true three partitions of $E[3]$ detect this factor, and the cyclic Cartan inertia modulo the central sign embeds in $A_4$. Clear the possible scalar quadratic inertia of $\kappa$ by a local quadratic twist; its stable inertia character extends over the procyclic unramified quotient. The residual correction $m_x$ then yields a genuine local isomorphism of the two defect-three modules and has multiplier sign $\xi(2)$. This uses $x^{p-1}=\kappa'(\operatorname{Fr}_2)$, with $\kappa'$ the corrected cocycle, and $\kappa'(\operatorname{Fr}_2)^2=\xi(2)$; here $(p+1)/2\equiv2\bmod4$. The formula for $d_\xi$ in §1 gives $\xi(2)=\chi_k(2)(-1)^{[X<0]}$, since the quotient characters on $\mathbf Q$ are exactly $1$ or $\chi_{-3}$ and $\chi_{-3}(2)=-1$. Also $s_T=-\operatorname{sgn}X$. Thus the true local sign is $s_T\xi(2)=-\chi_k(2)=-1$.

Freitas–Kraus, Theorem 1(i) at $\ell=2$, gives that sign as $(2/p)^r(3/p)^t=(-1)^r$, where $r=0$ precisely for equal minimal discriminant valuations modulo three. Quadratic twisting and minimalization preserve these residues. They are $-v_2J$ for $E$, and $1-v_2\gamma$ for $A_{b_0}$ because its discriminant is $-432b_0^4$. Hence $r=1$ proves (3) for this very same numerator direction. [Freitas–Kraus, Theorem 1, pp. 13–14](https://arxiv.org/pdf/1607.01218#page=13).

Finally, for an active numerator prime $q$, the dyadic calibration and $n$ square give exactly the integral $\delta=-1$ formula of the signed-numerator theorem: $n$ has trivial square symbol at $q,3,p$, and $X\equiv-3n\cdot24^2\bmod q$. Thus every reversed prime is a residue modulo $p$. Poles with noncubic exponent contribute $P$ and all other poles contribute nothing. Consequently $f\le2P Q$ for the selected $\Omega$. Apply (1), absorbing the factor two by slightly reducing $\epsilon$. This proves the stated numerator test with no restriction on the wild cubic inertia at three. [The same original orientation at all primes and its quadratic test](../notes/2026-12-07-quadratic-characters-of-the-numerator-primes-that-reverse-the-original-cubic-marking.md).

### The triadic condition for the numerator corollary and the earlier cancellation window

For the numerator corollary in §5, $k_3=M_3$ is automatic. In fact, for every $p\equiv11\bmod12$ with true $K=M$ and square denominator, one has
$$ (3,J-1728)_2=(3,J-1728)_3. \tag{4}$$
The original quartic comparison gives $[d_\xi]=[2^a3^c p^h|X|]$ and $(3,d_\xi)_v=1$. This uses only the real $\mu_4$ crossed lifting and applies for both $p\equiv11,23\bmod24$. For each of $2,3,p,-1$ the two symbols with first entry $3$, at places two and three, are equal. Explicitly for the first three and $-1$ their common value is $-1$, since $p\equiv3\bmod4$ and $p\equiv2\bmod3$. Multiplying the two norm identities, and using square $n$, proves (4) without having to solve for $a,c,h$. R1318 at $3$ requires the two-sign field to ramify because $M$ ramifies there. The only square classes for $J-1728$ there are therefore $+3$ and $-3$, with respective Hilbert signs $-1$ and $+1$. If $v_2J\ge8$, $(J-1728)/64$ is an odd unit congruent to $1\bmod4$. Its dyadic Hilbert sign is $+1$, so $k_3=M_3$. The §5 conclusion for $p\equiv11\bmod24$, $n$ square, $v_2J=8$ consequently has no triadic assumption at all.

There is a scope correction to an earlier application. When $t_2=\sqrt[3]J\equiv20\bmod32$, write $t_2=4u$, $u\equiv5\bmod8$. Then $J-1728=64(u^3-27)$ has two-adic valuation seven and odd unit part $1\bmod4$, so the dyadic sign in (4) is $-1$. If $v_3J\ge6$, the class of $J-1728$ is $-3$ over $\mathbf Q_3$ and its triadic sign is $+1$. These two hypotheses together are impossible for the original square-denominator curve. In particular the conductor-cancellation application in R2052 V and the additional split-prime refinement in IV insofar as it uses that same window have empty original input. Their split-prime Frobenius computation in IV §1 and the local proof of $s_T=+1$ for every $p\equiv23\bmod24$ in V §1 remain valid without the incompatible pair of hypotheses. The signed numerator theorem uses those local computations. Identity (4) and this empty subrange are consequences of the previously available Hilbert norm, not separate first-prime exclusions.

## 6. The full two-primary coordinate at $p\equiv23\bmod24$

The conductor theorem (1), with its stated hypothesis $\Omega_2\ne1$, holds also for $p\equiv23\bmod24$. Here one must retain the whole two-primary coordinate of the projective Cartan. Let $2^t\Vert p+1$, $t\ge3$, and replace $c_4$ by a surjective $c_{2^t}:C\to\mu_{2^t}$. Using an order-four quotient of $C$ at $t>2$ would kill the order-two image of $\nu_4$.

We first determine the rational quadratic character needed in (2), since the multiplier proof for $p\equiv11\bmod24$ does not itself calculate all the places in this progression. Away from $2,3,p$, R2052 I gives $[d_\xi]=[2^a3^c p^h|X|]$. At $p$, put $T=p^2-1$, and $\delta=v_p\Delta_{\min}$. In the same fundamental character of level two, the actual inertia exponents for $E$ are $B=1-\delta T/12$ and $pB$; for the good CM curve $A_1$ they are $1,p$. The pairing in the global $\lambda^{12}=\psi_1^{12}$ is the displayed one or its simultaneous conjugate, since the two twelfth powers differ: $p+1\nmid12$. Therefore $\nu^6$ restricts to $\omega_2^{-\delta T/2}$ or its simultaneous $p$-conjugate. It ramifies exactly when $\delta$ is odd. Since $p\nmid n$, this is equivalent to $v_p X$ odd. Thus the extraneous factor $p^h$ is absent.

The Bockstein cochain proof $(3,d_\xi)_v=1$ uses the action on $\mu_4$ through $M$ and is valid here, since $4\mid p+1$. The dyadic inertia is cyclic, $\xi$ is ramified at $2$ precisely at defect four, and $v_2\Delta_{\min}$ is then odd and only then, as in the calibrated sign proof. Its Hilbert-symbol calculation now gives $a=0$. Evaluating at three gives the same $(-1)^c$ as in §1. These conclusions about $\xi$ use no assertion about the sign $s_T$ for $p\equiv11\bmod24$. Hence for square $n$ and $k_3=M_3$ one still has $\epsilon_k|_{G_M}=\xi|_{G_M}$.

In the projective Cartan, the nontrivial image of $\mu_4$ is the unique involution; the faithful $2^t$-coordinate takes it to $-1$. With this coordinate in (2) the cancellation of $\epsilon_k$ and all prime-to-$6p$ conductors are unchanged. The order of $\Theta$ is $2^t L$, and its $\Theta^{2^{t-1}L}$ is the quadratic determinant character. The two determinant components and the three quadratic subfields of $H$ are the same. In the determinant-image calculation, for a given square determinant the norm-one classes map onto the squares in $C$, so they allow both its cubic and its even two-primary exponents to be cleared before selecting the sign at two. Thus the component count is still two, regardless of $t$. The physical character is now $\rho_0^j c_{2^t}$, including its actual values on all the local lines. The dimension and scalar-product estimates in §3 do not depend on the order of this character, and the two Linnik operators use only reflections. For the joint integral construction the second real field is that of $\zeta_{2^t L}$; its conductor is coprime to $(p-1)/2$ and its degree is $O(p)$. Thus the estimates in §§3–4 give the same two exponents. The argument in §5 which forces the particular numerator direction at $v_2J=8$ specifically uses $(2/p)=-1$ and applies to $p\equiv11\bmod24$.
