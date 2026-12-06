# R2054: An absolute prime bound on the original common cubic field branch

Date: 2026-12-07 (UTC+8). Session: Astra-serre-272e3495-20261206.

**Status: proved for the full branch specified below. The full Serre uniformity problem remains open.**

## The original input and the two conclusions

Put \(M=\mathbf Q(\sqrt{-3})\). There is an absolute constant \(P\) with the following property. Let \(E/\mathbf Q\) be non-CM, let \(p>37\) be exceptional, and suppose its actual nonsplit-normalizer quotient field is \(M\). Let \(J=j(E)\) be a noncube in \(\mathbf Q^\times\), and let \(L_{\rm rot}/M\) be the unique cubic subfield of its actual projective rotation extension. If
\[
                         L_{\rm rot}=M(\sqrt[3]{J}),
\]
then
\[
                         J\in\mathbf Z,\qquad p\le P.
\]

The integrality assertion holds for **every** such \(p>37\); the absolute prime bound comes from the sufficiently large prime theorem in Part II. This distinction is retained throughout. There is no bound on the numerator, denominator, cubic support, the number of its prime factors, or \(h(-3p)\). All possibilities \(p\equiv5,11\pmod{12}\), all valuations \(v_3(p+1)\), and both signs of \(J\) are included. Equality here is equality of the actual cubic extensions, not equality merely of their common quadratic field.

Part I constructs, for each odd nonquadratic finite principal-series character, a modular quotient visible on the **same** original graph. Its rank over \(M\) is zero because two central values on that same packet are simultaneously nonzero. The whole family at one physical cusp gives a finite Fourier contradiction for any denominator prime. Part II uses one global cubic direction to remove every varying cubic conductor and then applies the already proved six-neighbor coefficient consumers. In particular it does not assume a bound for a conductor before making the actual cancellations.

### Sources and independent verification

Part I is the full proof from note commit 4c6f8c4970eaa4a8bdc98701960c4ef00a107cce; Part II is the full cancellation argument of 52cd134170b3c2c889b7135373829ea964309336. Root read both entire proofs; global and height independently checked the quaternion vector, the ramified local torus, the fixed cusp and coefficient lattice, the exceptional missing quadratic Fourier component, and the \(2\)-adic finite-inertia reduction.

Root also read the general Waldspurger formula in [Cai–Shu–Tian, §2, (2-1), pp. 2542–2543](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=22), including its local hypotheses. A nonzero global toric functional gives nonzero local toric functionals; local multiplicity-one and the Tunnell–Saito criterion give precisely the indicated local epsilon conditions. In an irreducible spectral component with nonzero period, a pure tensor with nonzero period exists by the tensor-product realization. Applying the formula to it and its complex conjugate gives the asserted nonzero central product. This uses the general period formula, not the more restrictive introductory explicit formula.

For the rank step root read [Kato, Theorem 14.2(2), Corollary 14.3 and §15](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=120): \(M/\mathbf Q\) is abelian and both its characters are covered. Nonvanishing for the full coefficient orbit follows from the algebraic critical-value equivariance; no extra image or ordinary hypothesis is imposed on this rank-zero corollary.

The full \(R2036\) local formula and the fixed \(R2034\) coefficient consumers were reread. The old \(R2034\) original hypothesis \(v_3(J)=0\) was already empty and is **not** used as new coverage: Part II pays the actual local types anew before using those independently valid coefficient identities and the single CM direction interface. R1949's prescribed **even** principal types for a different original two-division field and a varying auxiliary level do not give the present odd-type quotients on this original graph. Its positive-period method is prior input, not a newly counted general principle.

## Part I. Integrality from simultaneous odd principal series

Let $p>37$ be prime, $p\equiv2\pmod3$, and $M=\mathbf Q(\zeta_3)$. Let $E/\mathbf Q$ be a non-CM elliptic curve whose exceptional mod-$p$ nonsplit-normalizer representation has quotient field $M$. Suppose $J=j(E)$ is not a rational cube, and that the cubic field over $M$ cut out by the projective $p$-rotation quotient is **the same extension** as $M(\sqrt[3]{J})$. Then
$$
                                  J\in\mathbf Z.
$$
This holds for every indicated $p$, with arbitrarily divisible $p+1$ at $3$ and no auxiliary class-number assumption. It covers nonsquare denominators. The two true central values used below are simultaneous on each selected packet; the packets for different finite characters may differ.

Use the [original rational graph curve](../notes/2026-12-07-a-genuine-rank-zero-gross-quotient-on-the-original-diagonal-cubic-curve.md). In particular this is an untwisted graph: the $S_3$ on the three partitions of the four 3-lines and the $S_3$ quotient of the $p$-normalizer have the same fixed field. After an inner relabeling their quotient maps agree. The choices of marking and of geometric cusp made below are only made once for the entire argument.

### 1. A toric evaluation for every odd finite principal series

Take $B=M+Mj$ with $j^2=-1$ and $jx=\bar xj$. It is the quaternion algebra ramified at $3$ and infinity. For example the cyclic norm criterion gives splitting at $2$ where $M_2$ is unramified and $-1$ is a unit norm, ramification at $3$ where a unit norm reduces to a square in $\mathbf F_3$, and splitting at every other finite place. Put $\mathcal O=\mathcal O_M+\mathcal O_Mj$. Its trace discriminant is $3^2$ in absolute value, by the two orthogonal Eisenstein bases, hence its reduced discriminant is $3$ and the order is maximal. The reduced norm is $N(a+bj)=N_M(a)+N_M(b)$. Every complex number lies within distance $1/\sqrt3$ of an Eisenstein integer (the circumradius of the unit triangles). Thus every element of $B\otimes\mathbf R$ can be approximated by one of $\mathcal O$ with norm of the difference at most $2/3$. Euclidean division on either side implies one-sided ideal class number one. The norm-one units are exactly $\mu_6\cup\mu_6j$. Write $H=\mathcal O^\times/\{\pm1\}$.

At $3$ retain the residue marking
$$ Z=\mathcal O_3^\times/[\mathbf Z_3^\times(1+\mathfrak P_3)]
       =\mathbf F_9^\times/\mathbf F_3^\times \simeq C_4 .$$
At $p$ retain $G=\operatorname{PGL}_2(\mathbf F_p)$, using a split identification of $B_p$ carrying $M_p$ to the nonsplit torus. Other levels are maximal and the real weight is trivial on $B_\infty^\times/\mathbf R^\times$. With central character trivial the finite double quotient is $H\backslash (Z\times G)$. Indeed class number one gives representatives among the everywhere integral units; the central finite ideles reduce to a rational scalar and integral local scalar units. The embedded $\mu_3$ maps to $1$ in $Z$ and into the nonsplit Cartan $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ at $p$. The unit $j$ maps in $Z$ to its element of order two, since $j^2=-1$ is nonsquare in $\mathbf F_3$. At $p$ it acts on the two-dimensional field by $x\mapsto b\bar x$ for some $b$, so belongs to the nontrivial coset of the normalizer of $C$.

For every character $\alpha$ of $\mathbf F_p^\times$ with $\alpha(-1)=-1$ and $\alpha^2\ne1$, take the irreducible central-trivial finite principal series $V_\alpha=\operatorname{Ind}_{\rm Bor}(\alpha,\alpha^{-1})$. In the projective-line model use the multiplier $\alpha(s^2/\det A)$ when $A e_y=s e_z$. Since $C$ acts simply transitively on the projective line, its invariant line has a unit vector $w$. The involution $x\mapsto\bar x$ fixes the line $\langle1\rangle$ with scale one and determinant $-1$. The coordinate of $w$ on that line is nonzero, so the involution acts on $w$ as $\alpha(-1)=-1$. Multiplication by $b$ leaves $w$ fixed, hence $jw=-w$. Choose a faithful character $\xi$ of $Z$, and define
$$ f(z,g)=\xi(z)\langle w,g w\rangle $$
with the Hermitian inner product linear in its second slot. Both generators of $H$ preserve $f$ on the left. On the right $f$ is fixed by $C$, has $p$-type $V_\alpha$, belongs to the faithful $Z$-part at $3$, and $f(1,1)=1$.

To give the full local torus vector at $3$ put $s=\sqrt{-3}$ and write $s_3$ for the idele supported there with value $s$. Right translation by $s_3$ is an involution modulo the center, normalizes $Z$ and exchanges $\xi$ and $\xi^{-1}$. Moreover $f(s_3)=1$: multiply by $s^{-1}\in M^\times$ on the left; away from $3$ its components are units, and its $p$ component is in $C$. Hence $f_+=(f+R(s_3)f)/2$ has value one at the identity and is fixed on the right by $M_3^\times$ (the units already reduce to scalars). Its $3$-type stays in the two faithful lines. At $p$, $M_p^\times$ is generated by units and central scalars. At all other places the integral units of $M$ preserve the vector. Since $M$ has ideal class number one, every finite $M$-idele is a global $M^\times$ element times integral local units. The period over $M^\times\mathbf A_\mathbf Q^\times\backslash\mathbf A_M^\times$ of this very vector is its value at the identity times the positive volume of that compact quotient. In particular it is nonzero.

In the discrete automorphic spectral decomposition an irreducible constituent of these same local types has nonzero toric period. It is not one-dimensional by its $p$-type. The Waldspurger formula, with trivial torus character, yields for its Jacquet–Langlands transfer $g$ the simultaneous nonvanishing
$$ L(g,1)L(g\otimes\chi_{-3},1)\ne0. $$
Here the weight-two normalization sends the unitary center to $1$. No bound for any test-vector norm or period is used. [Cai–Shu–Tian, §2, (2.1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=16).

The transfer is a weight-two newform with trivial central character, spherical away from $3p$. Its $p$ representation has two different tame inertia characters $\alpha,\alpha^{-1}$ and conductor exponent two: the level-one principal-congruence invariants of a finite principal, finite cuspidal, or twisted special type distinguish the corresponding depth-zero cases. Its finite $3$-type is the unique two-dimensional cuspidal representation of $\operatorname{GL}_2(\mathbf F_3)$ with these central-trivial regular residue characters of order four. Indeed the depth-zero local Jacquet–Langlands correspondence sends the two Frobenius-conjugate residue characters of $\mathbf F_9^\times$ to the finite cuspidal type. Its center is trivial, and the unique irreducible two-dimensional representation of $\operatorname{PGL}_2(\mathbf F_3)=S_4$ is the standard representation of the quotient $S_3$ by $V_4$. Thus the level is $9p^2$. The selected form cannot have CM by $M$: induction at the unramified quadratic $M_p$ cannot have two distinct inertia characters separately fixed by rational Frobenius. The two roots of our finite principal series are individually fixed and distinct. Shimura's algebraicity and equivariance at $1$, for $g$ and for $g\otimes\chi_{-3}$, gives both nonvanishings for the entire coefficient orbit. The rank-zero implication for weight-two modular abelian varieties gives $A_g(M)$ of rank zero by quadratic descent. This step uses both central factors on the same $g$. [Kato, §§14–15](https://www.numdam.org/item/AST_2004__295__117_0/).

### 2. The same physical cusp for the entire family

In the $3$-type above, restriction to the three-cycle has two lines of inverse nontrivial characters. The $p$ principal series restricts to $C$ as its regular representation, so contains each of the inverse matching angles once. The two tensors are invariant under the rotation graph. A graph reflection exchanges them, has square acting trivially on these invariant tensors, and its invariant sum is nonzero. Consequently $A_g$ is an actual quotient of the original rational graph Jacobian. Over $M$ the deck action of the relative $C_3$ is defined; applying its two character projectors to that sum recovers the separate tensor differentials in the span of the three deck translates of the quotient. The linear combinations of differentials may be taken over $\overline{\mathbf Q}$; the three maps themselves are defined over $M$ and all their targets have rank zero there. The geometric orientations in this step come from the same fixed graph for every $\alpha$.

Suppose $q\mid\operatorname{den}(J)$. The Tate representation gives $q\equiv\pm1\bmod p$, $p\mid v_q(J)$, and $q>p+1$. The rotation extension is unramified at a pole, hence the common cubic extension gives $3\mid v_q(J)$; also $q\ne3,p$. The geometric cusps form one rational Galois orbit. This follows equally from the transitivity of the $p$-Cartan on nonzero vectors and that of the level-three $Q_8$ on its eight nonzero vectors; the latter can adjust the $3$ vector without changing its partition class. The pole reduces to a geometric cusp. We may take a single place and simultaneous frame making it the standard cusp, by acting on both cusp and place by the same Galois automorphism. All subsequent $q$-adic evaluations are in a single algebraic closure. The parameters and additive characters of the chosen full Tate marking are fixed once. The local parameter $T$ is a $3p$-th root of the Tate parameter and has integral positive normalized valuation there; the unit root and prime-to-$q$ level markings can be chosen over an unramified extension.

For each selected $g$ the class $[x]-[c]$ maps to zero in each of the above three quotient maps. Some multiple of this class is geometrically $M$-rational because all cusp differences are torsion and $x$ is rational; rank zero makes its image torsion. Specialization to the common cusp puts it in the formal kernel over a finite unramified extension of $\mathbf Q_q$. Good reduction and $q>2$ make this kernel torsion-free (the logarithm is injective at depth one). This argument for the deck-translated maps uses good reduction of the same graph and quotient at $q$ and does not require the translates of $x$ to be rational over $\mathbf Q$.

Here is the integral first coefficient in the fixed frame. Write $\mathbf F_{p^2}=\mathbf F_p(\tau)$, $\tau^2=d$ nonsquare, and take $e_\infty=1$, $e_x=x+\tau$ on the projective line. These coordinates may be chosen at the outset for the marked nonsplit Cartan; an upper triangular change of complementary basis translates or dilates all additive coordinates together. Fix the character $\kappa$ of order three of $C$ matched to the level-three character having nonzero **first** Whittaker value at this cusp. This choice, rather than an individual choice of sign for each $g$, is forced by the generator of the level-three unipotent at the cusp and the one graph identification. In the $p$ principal series the $\kappa$ vector normalized at $\infty$ has coefficient at $x$ equal to
$$ d_{\alpha,x}=\alpha(N(x+\tau))^{-1}\kappa([x+\tau])^{-1}. $$
Indeed the multiplication matrix of $x+\tau$ maps the first basis vector to $e_x$ with scale one and determinant $N(x+\tau)$. The nontrivial Whittaker functional is ordinary additive Fourier on the finite $x$ and zero at infinity, since the unipotents translate $x$ and fix infinity. Thus, for one common primitive $p$-th root $\zeta$ and all $\alpha$, the indicated first value is
$$ S_\alpha=\sum_{x\in\mathbf F_p}\alpha(x^2-d)^{-1}
                             \kappa([x+\tau])^{-1}\zeta^x.       \tag{1} $$
Choosing the dual induction convention interchanges $\alpha$ and $\alpha^{-1}$ throughout; both can also be used with the same $g$, because the Weyl-equivalent realizations give the same geometric $\kappa$ line. More intrinsically apply the construction from its start for each prescribed $\alpha$ and use the specified embedding of its character values in the common algebraic closure. The split-torus invariant line used for comparison has coefficients $\alpha(x)^{\pm1}$ on $\mathbf F_p^\times$ and zero at $0,\infty$, so its first value is a nontrivial Gauss sum, a $q$-unit. This comparison remains a unit for both realizations and all character orders.

For clarity about integrality, start from the normalized differential of $g$ on $\Gamma_0((3p)^2)$, pulled to full level by the usual $z\mapsto z/(3p)$ scaling. It has a first coefficient equal to one in the full Tate parameter after a $3p$-unit scaling. Its finite vectors are fixed by the split diagonal groups, with the $p$ Gauss sum just computed. At $3$, a split diagonal reflection fixes the sum of the two cycle vectors, and its nontrivial specified unipotent Whittaker functional reads exactly one of them with unit coefficient. At $q>p+1$, the two finite group orders are units. The finite principal series remains absolutely irreducible after reduction at $q$, by its two distinct Borel characters and the two Bruhat double cosets; the standard $3$-type is also irreducible. Hence the orbit of the split invariant vector generates each natural integral finite lattice, by reduction and Nakayama. The full-level translates are integral differentials by the prime-to-level $q$-expansion principle. This realizes the indicated tensor as an integral differential with first coefficient a $q$-unit times (1); neither a modular degree nor a Manin constant enters. Restricting to the chosen geometric component preserves its computed cusp expansion. For details of the split normalization and Tate integration see the [cyclotomic Whittaker proof, §§2–3](../notes/2026-12-07-the-cyclotomic-whittaker-integer-at-an-original-diagonal-cubic-cusp.md).

Since the integral from $c$ to the original $x$ vanishes on the entire span of those deck translates, expansion and division by $T$ gives first coefficient zero modulo the maximal ideal, the higher terms having positive valuation. Indeed for $n\ge2$ and $v_q(T)\ge1$, $(n-1)v_q(T)-v_q(n)>0$. Thus the same residue field contains the simultaneous equalities $S_\alpha=0$ for all odd $\alpha$ with $\alpha^2\ne1$.

### 3. Multiplicative Fourier inversion

Reduce the roots of unity in the common residue field: their orders $3,p,p-1$ are prime to $q$. For $v\in\mathbf F_p^\times$ put
$$ F(v)=\sum_{x^2=d+v}\kappa([x+\tau])^{-1}\zeta^x. $$
Equation (1) is the multiplicative Fourier transform of $F$ at $\alpha$. In the odd part all coefficients vanish, with at most the quadratic character $\eta$ missing when $p\equiv3\bmod4$. Character orthogonality gives $F(v)-F(-v)=0$ in the first case and $F(v)-F(-v)=c\eta(v)$ for a constant $c$ in the second. There exists a nonzero $v$ with both $d+v$ and $d-v$ nonsquares. Indeed
$$ \sum_{v\in\mathbf F_p}(1-\eta(d+v))(1-\eta(d-v))
          =p-\eta(-1). $$
Here $\sum_v\eta(d^2-v^2)=-\eta(-1)$, by the elementary split quadratic character sum. Remove the two values with a zero argument (their contributions total at most four), and remove $v=0$ (contribution four). Since $p>37$, a positive term remains. At this $v$, $F(v)=F(-v)=0$, so the missing coefficient also vanishes. In every case $F$ is even.

Now $F(-d)=1$, since $x=0$ and $[\tau]$ has order two in $C$. If $2d$ is nonsquare then $F(d)=0$, a contradiction. Otherwise write $t^2=2d$, $t\ne0$. The two solutions $t,-t$ give $F(d)=z+z^{-1}$, with $z=\kappa([t+\tau])^{-1}\zeta^t$, since $-t+\tau=-\overline{t+\tau}$. If this equals one, then $z^2-z+1=0$, whence $z^6=1$. The $p$-part of the order of $z$ is exactly $p>37$. This contradicts evenness and finishes the proof.

The conclusion applies to the actual common-cubic-field graph. It does not assert rank zero on an arbitrary cubic twist of that graph, and it does not constrain a different original Cartan quotient field. No residual-prime samples enter the argument.


## Part II. The same cubic direction cancels the complete varying conductor

### 选择同一个全局方向

先设 $3\parallel N=p+1$。在 [R2036 A §§1–2](R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md) 的固定 CM 嵌入与固定射影首标中，有真实射影旋转角
$$
                   \lambda=\delta\eta\,\kappa_m\xi,\qquad
            \xi^3=\chi,\quad \kappa_m=\psi_{m^{-2}}/\psi_1 .
$$
$\delta,\eta$ 阶整除二；$\xi_p$ 本原 $N$ 阶，$\xi_2$ 是固定非平凡温三角，$\xi_3$ 是未歧二号；其余 $q$ 未歧。$\xi$ 的阶为 $N$：$\xi^3$ 为阶 $N/3$ 的原 $p$-环类角，且 $\xi_p$ 本原。对有理立方类 $z$，写 $c(z)=\psi_{z^4}/\psi_1=\kappa_z$；两种 Mordell 系数相差有理六次幂，这就是 R2036 使用的同一个 Kummer 识别。

选 $n=\pm N/3$ 使 $n\equiv1\bmod3$，于是 $n$ 偶且 $\lambda^n$ 是原旋转三商的一个指定生成元。有
$$
                   \lambda^n=c(m)\xi^n=c(m\beta).
$$
这里 $\beta\in\mathbf Q^\times/\mathbf Q^{\times3}$ 唯一。事实上 $\xi^n$ 是反圆分三角，其 Kummer 根类在 $K^\times/K^{\times3}$ 上受共轭固定，限制及范数之积为二，故唯一降到 $\mathbf Q$。$\beta$ 的非零模三赋值只可能在 $2,p$；尤其 $\beta$ 在 $\mathbf Q_3$ 为立方，因为 $\xi_3^n$ 平凡。全局取向选择只影响这一个固定 $\beta$，下文不需要猜它在二和 $p$ 的确切单位。在线性 $p$ 标架中还可写 $[\Gamma]=[4p^e\gamma]$、$[\Gamma]_p=[p^eJ]_p$；见[同一实际线性比较](../notes/2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md)。若 $\Gamma=J^s$，则 $(s-1)v_pJ\equiv e\pmod3$，只可能 $s=-1$、$v_pJ\equiv e$。线性与射影定义之间所需的统一取反不改变以下证明。

假设反面 $L_{\rm rot}=K(\sqrt[3]J)$。两个同核的有向三角必为同一个角或其逆，且有理立方类限制到 $K$ 为单射。因此存在一个全局 $s\in\{1,-1\}$ 使
$$
                        [m\beta]=[J]^s.
$$
令 $a$ 为 $J$ 的正无立方因子代表，取 $i=-s$。则
$$
                [a m^i]=[\beta]^s
                \quad\text{于 }\mathbf Q^\times/\mathbf Q^{\times3}.
$$
这一式同时给出 $q\ge5, q\ne p$ 的全部消去和 $a m^i$ 在三处是立方。即使 $a$ 和 $m$ 各自有许多大素数，也没有逐素选取符号。

### 二处的整三类与必然正号

以下对 $p\equiv5,11\bmod12$ 同时成立，使用的是 R2036 的奇方向。在二处 $c(\beta)=\xi^n=\tau_2$，而 $c(2)^{e_2}=\tau_2$ 正是 R2036 A 的 $e_2$ 约定。因此上述同一 $i=-s$ 还给
$$                  [a(m2^{e_2})^i]_2=1 .
$$
三处 $[am^i]_3=1$，远处 $S_i=1$ 已付。

原有限奇方向二扭总可取 $d=1$ 或 $-1$。若 $3\mid v_2J$，[R2029，完整二、三表](R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md)在真二进立方根上已给此结论。否则 $v_2J>0$（$2$ 不可能为原分母素），二处潜好，$v_2\Delta_{\min}=3v_2c_4-v_2J$ 非三倍。故真有限惯性含三；其射影同时在原循环 Cartan 及特征二超奇自同构的射影 $A_4$ 中，恰为 $C_3$。在线性有限惯性中标量核至多 $\{\pm1\}$，所以真群为 $C_3$ 或 $C_6$。后一情形取其不变二号，由 $H^2(\widehat{\mathbf Z},C_2)=0$ 把它延成 $G_{\mathbf Q_2}$ 的二号。原曲线作此二扭后，有限惯性精确阶三；在严格未歧域上取得好约化的分歧指数正好为三，故好整模型的系数赋值在 $\frac13\mathbf Z$。$J$ 在二扭下相同。若 $v_2J<6$，因好模型判别式为单位，有 $v_2c_4=v_2J/3<2$。由 $b_2=a_1^2+4a_2$, $c_4=b_2^2-24b_4$ 得 $v_2J=12v_2(a_1)$；$v_2J>0$，所以唯一可能值为四。若 $v_2J>6$，则 $v_2(J-1728)=6$；等号六因本段的非三倍条件而不出现。故两情形的 $v_2(J-1728)$ 都是偶数，由 R2029 的 $d=2^{v_2(J-1728)\bmod2}(\pm1)$ 即得所需结论。

把这些真实数据代入 R2036 A (1) 的奇号，得到
$$
                     O_i=-w_2(d^3)w_3(-d^3)=+1.
$$
确实 $w_2(1)=w_2(-1)=-1$ 而 $w_3(1)=w_3(-1)=+1$。在 $p\equiv5\bmod12$ 亦可独立按原三进立方条件得 $E_i=-O_i$；整个证明只需奇侧，故 $D=\mathrm{sf}(J-1728)$ 在十一模十二支允许任意增长。

按同一固定 $k$ 的真实 Hecke 角色乘积计算每个 Euler 因子。此固定方向在 $q\nmid6p$ 处的三角都已相消；这些 $q$ 是原始乘积的未歧处，必须保留 Euler 因子。原奇侧在平方分母所用的二扭只有 $d$。$p$ 的实际高阶角仍为一次分歧（乘以有界阶三角保阶 $\asymp N$），二、三的角只取有限种。因此热核长度 $\asymp p$，实用导子根基 $R_{\rm eff}=1$。有理标量轴在乘积上有原正主项，仍以同一 $K$-嵌入作本原轨平均。[R2034 §3](R2034-one-cm-embedding-and-a-root-number-free-original-cubic-window.md) 和 [R2036 A §§1–2](R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md) 给同一轨上的非零代表，并以代数共轭使指定 CM 嵌入的真实邻点槽消失。只以实际乘积导子使用首矩的逐项证明亦见 [R2052 Part V](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md)。最大化有限局部类型与有限 $k$ 的充分大常数，界绝对。

若 $i=-1$，正奇侧迫 $F_1=0$，与 R2030 第一槽矛盾；若 $i=1$，则迫 $F_5=F_{11}=F_{17}=0$，与 R2034 三槽消元矛盾，包含堆栈处的实际除参数检查。整个证明使用一个原点、一个 $s$、一个固定 CM 嵌入。

### 九整除水平及普通分母

若 $9\mid p+1$，原旋转三商在每个 $q\ne p$ 的惯性上平凡。势乘处射影惯性平凡；势好处在 $G_K$ 上射影有限惯性的三部至多三。对于 $q\ge5$ 这是椭圆曲线自同构阶数公式；在二、三处亦然，因为超奇特殊纤维自同构群阶分别至多 $24,12$。旋转群中的阶三元素都在立方子群。因此 $L_{\rm rot}/K$ 在 $q\ne p$ 未歧。在 $q=3$ 未歧反圆分三角必平凡。与 $K(\sqrt[3]J)$ 相同给在有理立方类中 $J=p^b u^3$，$b=1$ 或 $2$；各素处赋值由未歧性给出，且 $J$ 非立方。$p\equiv-1\bmod9$，故 $J$ 在二、三皆为立方。用 R2036 的 $i=0$ 奇方向，同样 $d=\pm1$、$S_0=1$、实际非 $2,3,p$ 导子为空，得 $O_0=+1$。其 $F_3,F_9,F_{27}$ 共同消失与 R2027、R2029 的完整真盘定理矛盾。这时全局惯性为满 $C_N$，亦由 R66 §2 的 $9\mid N$ 行直接得到。在五模十二支另有任意分母的独立证明：[R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 对原 $A\le p$ 给 $p^2\ll A\log^5(3A)$。


Part I puts every original input of the theorem into the integral, hence square-denominator, range of Part II. The bound obtained there is independent of the original curve, which proves the theorem.

## Exact coverage and remaining inputs

The genuine common cubic field branch has now been removed from the large exceptional-prime remainder, with arbitrary rational denominators. The earlier \(p\equiv5\pmod{24}\), \(3\nmid h(-3p)\) cusp-three-torsion integrality criterion is subsumed as an exclusion range; its geometric statement about a nonzero cusp class remains a separate proof in the source notes. Likewise its cyclotomic denominator bound and fixed-layer rank-zero algorithm are not counted as further excluded curves here.

A nontrivial cubic twist of the graph changes the central values required for the same original point. Part I does not assert rank zero after that twist. The noncube branch with a different rotation cubic field, the varying Cartan quotient fields \(K\ne M\), and the other previously recorded original inputs still require their own proofs. The rational-cube branch is not part of this theorem: there \(M(\sqrt[3]{J})=M\) is trivial and cannot equal the nontrivial rotation cubic field. No original exceptional-prime samples were run.
