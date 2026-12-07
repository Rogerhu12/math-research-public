# R2074：任意原 Cartan 域的裸三次角色、两个真实取向与单奇偶整性窗

2026-12-07（台北），Astra-serre-272e3495-20261206。下列全部量词使用同一个原非 CM 椭圆曲线 \(E/\mathbf Q\)、其实际异常素数 \(p>37\)、原正规化子二次域 \(K\) 及 \(J=j(E)\)。不存在改换椭圆曲线、分母素数或剩余域的步骤。

## 正式结论及其覆盖范围

设 \(M=\mathbf Q(\sqrt{-3})\)，\(J\notin\mathbf Q^{\times3}\) 而 \(J\in\mathbf Q_3^{\times3}\)。令 \(H=M(\sqrt[3]J)\)，\(\theta\) 为真实非平凡 \(\operatorname{Gal}(H/M)\) 三次角色，\(\epsilon_K\) 为原 \(K/\mathbf Q\) 的二次角色。记
\[
 \chi_+=\theta,\qquad \chi_-=\theta(\epsilon_K\circ N_{M/\mathbf Q}),\qquad
 f=F(\chi_+),\quad f'=F(\chi_-),\quad F=\max(f,f'),\quad
 D=|\operatorname{disc}K|.
\]
这里 \(F(\chi)\) 是去掉 \(3p\) 的真实环类导子；在各处以 \(\mathbf Z_\ell+\ell^a\mathcal O_{M,\ell}\) 单位上的最小平凡指数定义。它不删除其它分歧素数，也不以待证明的导子替换实际导子。

对每个固定 \(\varepsilon>0\)，充分大 \(p\) 一致于全部上述原输入，有以下结论：

| 原输入 | 已证明的结论 |
| --- | --- |
| \(F\le p^{3/4-\varepsilon}\) | \(J\in\mathbf Z\)，使用两个真实取向 |
| \(f\le p^{2/3-\varepsilon}\)，不限制 \(D\) 或 \(f'\) | \(J\in\mathbf Z\)，仅使用原有理正规化子商的偶主系列 |
| \(J\in\mathbf Z\) | \(D^{3/4}f\ge p^{1-o(1)}\)，这是 R2070 的原整数消费者 |
| 任意有理 \(J\)，保留上述裸三次局部条件 | \(fD\ge p^{3/4-o(1)}\) |

指数下界的含义是：对每个固定正幂余量，违反相应下界的全部充分大原 \(p\) 不存在。第二行尤其不需要控制奇取向所产生的二次扭导子。结合第三行，若同时
\[
 f\le p^{2/3-\varepsilon},\qquad D^{3/4}f\le p^{1-\varepsilon'}
\]
（固定 \(\varepsilon,\varepsilon'>0\)），则该整个原有理输入被排除。对每个固定 \(K\)，第一、三行给整个裸三平有理支 \(f\ge p^{3/4-o(1)}\)；只把整数迫出而未满足高度消费者的变化 \(K\) 输入仍保留。

三处野分歧、过大导子、变化 \(D\) 的未适配高度及一般孤立首素数，并未由此全排。本文没有给全部非 CM \(E/\mathbf Q\) 的绝对异常素数界。

## 与已登记结果的关系及核查

R2071 在 \(K=M\) 上已给全 \(p\) 的双奇偶四分之三窗。本条新增的是变化 \(K\) 时奇型的**实际二次下降**，及不使用该奇型的全 \(p\) 三分之二整性窗。前者在 \(HK\) 上把反不变点识别为 \(A_g^{\epsilon_K}(H)\) 的真正 \(\theta\) 部分；使用的 toric 角色恰为 \(\chi_-\)。三处均匀子的正负号、裂 \(p\) 的非中心均匀子、可能的 \(M\)-CM 母形式和真实 \(f'\) 全部保留。

后者在同一原极点剩余域中证明一个独立有限秩引理。加性核与逆加性核的差具有 \(\gg p\) 个 Mellin 频率；证明来自八个互异 Möbius 变换的交换子及每行有界支撑，不使用复绝对值，也不把原分母素数改成另一个素数。对两个三次乘积消去相同相位，迫单奇偶物理首槽支撑 \(\gg p^{1/3}\)。与真实环面列的坏谱数 \(p^{o(1)}(1+f^2/p)\) 比较即得第二行。

完整冻结源为 [两 Cartan 取向稿](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md)，提交 **c96e58499b83be1259a23240ac4dc19070359db3**、blob **5d1841c06b99108948f68bba20928ecf024c3445**。root 全文及八映射有限秩细节已核，height 独立核；下文保全该版本完整证明并仅调整相对链接。旧的 Davenport–Hasse 分同余窗口已被这里的统一有限秩论证替代，不把旧较弱窗口再计为新覆盖。

依赖：[R2070 的真实整轴与完整有理高度](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md)、[R2071 的同一剩余域双奇偶矩阵](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)、[R2065 的原变化域 CM 周期](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)。ELMV Proposition 3.4 的刊本第 270 页已直接核读；Nekovář 的 A′、B(a) 按下文原对象适用。

## 完整证明

### The two Cartan orientations at every bare cubic pole, for a varying original quadratic field

Let $E/\mathbf Q$ be non-CM and let $p>37$ be one of its actual exceptional nonsplit-normalizer primes. Write $K$ for its normalizer field, $\epsilon$ for its quadratic character, $J=j(E)$ and $M=\mathbf Q(\sqrt{-3})$. Suppose $J$ is not a rational cube and is a cube in $\mathbf Q_3$. Put $H=M(\sqrt[3]J)$, let $\theta$ be either of the two nontrivial characters of $\operatorname{Gal}(H/M)$, and use the two actual anticyclotomic idele characters
$$
 \chi_+=\theta,\qquad \chi_-=\theta(\epsilon\circ N_{M/\mathbf Q}).
$$
For either character $\chi$ let $F(\chi)$ be its exact ring-class conductor away from $3p$. Equivalently its exponent at $\ell\nmid3p$ is the smallest $a\ge0$ such that $\chi_\ell$ kills the units of $\mathbf Z_\ell+\ell^a\mathcal O_{M,\ell}$. Put $f=F(\chi_+)$, $f'=F(\chi_-)$, $F=\max(f,f')$, and $D=|\operatorname{disc}K|$.

**Theorem.** For each fixed $\delta>0$, for all sufficiently large $p$ uniformly in the original curve and $K$, one has the implications
$$
 F\le p^{3/4-\delta}\quad\Longrightarrow\quad J\in\mathbf Z
 \quad\Longrightarrow\quad D^{3/4}f\ge p^{1-o(1)}.                 \tag{1}
$$
The second implication holds independently of the condition on $F$. Consequently every original point in the stated bare cubic branch, with any denominator, satisfies $fD\ge p^{3/4-o(1)}$. In particular every fixed original Cartan field satisfies $f\ge p^{3/4-o(1)}$ on this rational branch. Formula (1) uses the same original $E,p,K$ throughout. It applies to both splitting types of $p$ in $M$. It imposes no sign or upper bound on $J$, its numerator, or its denominator. There is also the exact alternative $F>p^{3/4-\delta}$ or $J$ integral and $D^{3/4}f\ge p^{1-o(1)}$.

## The involution on the original point

Use the normalization of $X_{\rm ns}(p)\times_j\{t^3=j\}$, with the actual directed Cartan structure $x^\circ$ of $E$. Its involution $w$ switches the two directed structures; $u:t\mapsto\zeta_3t$ is defined over $M$. The point $P=(x^\circ,\sqrt[3]J)$ lies in $HK$. If $K\ne M$, then $H\cap K=\mathbf Q$, since $M$ is the only quadratic subfield of the $S_3$-extension $H$. The generator $b$ of $\operatorname{Gal}(HK/H)$ acts by $w$ on $P$. A generator $\sigma$ of $\operatorname{Gal}(H/M)$ lifted to fix $K$ acts by $u$ or $u^{-1}$. These actions commute. If $K=M$, the original directed structure is already defined over $M$ and there is no extra involution in the field. In that case $\epsilon\circ N_{M/\mathbf Q}=1$.

For a principal type $V_\alpha=\operatorname{Ind}_{\rm Bor}(\alpha,\alpha^{-1})$ at $p$, $\alpha^2\ne1$, take the invariant line of the **physical nonsplit Cartan**. Its normalizer involution acts by $\alpha(-1)$: in the norm model the outside element is field conjugation with determinant $-1$. The $3$-type is the standard representation through $\operatorname{PGL}_2(\mathbf F_3)\to S_3$. The two nontrivial $u$-lines are obtained by the three deck translates of the split-stabilizer line over $M$.

These are maps to the original modular abelian variety $A_g$, up to homomorphisms tensored with the coefficient field. For clarity the cyclic-isogeny maps from the complete marking curve are defined over $\mathbf Q$: for an ordered pair of transverse projective $n$-lines ($n=3p$), take $E/L_1\to E\to E/L_2$ of cyclic degree $n^2$. Apply the usual newform quotient on $X_0(n^2)$. Translating the two lines on the full arithmetic marking scheme and taking compact subgroup averages produces exactly the indicated pullbacks. These arithmetic maps include all Weil-pairing components, and the $w$- and $u$-eigenline decompositions can then be taken over $M$ with scalar coefficients. Let $D_c=j^*(\infty)$, and $Z=[(\deg D_c)P-D_c]$. Its $u$-nontrivial components after applying such a map correspond modulo torsion to $\theta,\theta^{-1}$ by the action of $\sigma$. For $K\ne M$, its image on the chosen $p$ line is $b$-invariant for even $\alpha$ and $b$-anti-invariant for odd $\alpha$. Quadratic descent identifies the latter with the $\theta^{\pm1}$ pieces of $A_g^{\,\epsilon}(H)$ over $\mathbf Q$ up to isogeny. No rank assertion on an unrestricted $S_3\times C_2$ extension is needed.

## The two actual toric periods

For the even types use the test character $\chi_+$, and for odd types use $\chi_-$. The two characters are trivial on rational ideles, including the real place. Their unit characters at $p$ are the same: the original $\epsilon$ is unramified at $p$. If $p$ splits in $M$ its value on a noncentral uniformizer may change; it stays in the full torus period. At $3$ the norm of any integral unit of the ramified $M_3$ is a square in $\mathbf Q_3^\times$: its residue is a square and $1+3\mathbf Z_3$ consists of squares. Thus $\chi_-$ is trivial on these units as is $\chi_+$. On $\sqrt{-3}$ its possible extra value is $\epsilon_3(3)$. In the two-dimensional representation of the quaternion division algebra at $3$ the uniformizer exchanges the two faithful $C_4$ characters, squares to a central element acting trivially, and has both eigenvalues $+1,-1$. Keep its actual eigenvalue in the ideal-class sum. At $\ell\nmid 3p$ the norm of a unit of $\mathbf Z_\ell+\ell^a\mathcal O_{M,\ell}$, for $a\ge1$, is a rational-unit square times an element of $1+\ell^a\mathbf Z_\ell$. Hence $F(\chi_-)\mid\operatorname{lcm}(f,D_{(3p)'})$. More precisely put $n_\ell=\operatorname{cond}(\epsilon_\ell\circ N|_{\mathcal O_{M,\ell}^\times/\mathbf Z_\ell^\times})$ in the ring-class convention above. Then $v_\ell(f')=\max(v_\ell(f),n_\ell)$, since the cubic and quadratic characters have coprime orders. This also gives $F\le fD$.

We recall explicitly how the one-column Plancherel count applies to $\chi_-$. Work in the same class-number-one definite algebra $B_{3,\infty}=M+Mj$, $j^2=-1$. Write $a=F(\chi)$; take the genuine vertex with multiplier order $\mathbf Z_\ell+\ell^{v_\ell a}\mathcal O_{M,\ell}$ at each $\ell\mid a$. Use the faithful $3$ mark, and at $p$ the unit character $\upsilon=\chi_p|_{C_0}$ of the **test** torus $C_0$ (order $p-1$ or $p+1$ according to $M$). Its order divides three. At split $p$ take the long-orbit vector, excluding the boundedly many $\alpha^2=1$ or $\alpha^3=1$. At inert $p$ take the unique $\upsilon$-line; the same exclusions are harmless.

The full torus period gives the column $\sum_i c_i\pi_\alpha(g_i)w_\alpha$ of [R2057, Part II](../results/R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md). Its coefficients use the actual class weights $\chi(b)$ and the faithful $3$-mark. Changing $\theta$ to $\theta(\epsilon\circ N)$ leaves their absolute values and the $\alpha$-independence of $c_i,g_i$ intact. One must retain the uniformizer contributions in the full class sum even at split $p$. Before reduction at $p$ the oriented axes are integral conjugates of $a\sqrt{-3}$ of norm $3a^2$. If $12a^2<p^2$, axes agreeing up to sign modulo $p$ agree up to sign in characteristic zero. Each of the two directions comes from at most one class after unit stabilizers. Possible reverse partners have the shape $b_0b^{-1}$ for a fixed $b_0$. For nontrivial $\upsilon$ the two opposite unit characters are orthogonal. For trivial $\upsilon$ the character descends to $\mathrm{Pic}(\mathcal O_a)$; its square has exact order three since $\chi^2=\theta^2$. Among a positive absolute fraction of classes the cubic part of $\chi(b)^2/\chi(b_0)$ is nontrivial. Their reverse partners cannot cancel them: the additional faithful-$3$ phase is a fourth root and the remaining outside factor is $\alpha(-1)$. The resulting diagonal contribution to the squared column norm is $\gg h_a$ uniformly. For $a=1$ any oriented $\mu_3$ stabilizer acts trivially by the principal-idele relation; $\upsilon=1$ cannot occur then. Keeping both uniformizer signs in the $3$-type amounts to using its full faithful two-dimensional representation; the class sum on a fixed faithful unit character already accounts for that interchange.

For convenience, the estimate on the number of bad characters uses all principal types simultaneously. In $G=\operatorname{PGL}_2(\mathbf F_p)$ put $e=|C_0|^{-1}\sum_{c\in C_0}\overline{\upsilon(c)}[c]$ and $X=\sum_{i,j}^* \bar c_i c_j[g_i^{-1}g_j]$, where the star omits both directions of coincident axes. Each retained double coset has $\gg p^2$ elements. If $m_s$ counts pairs in such a double coset, then
$$
 \|eXe\|_2^2\ll p^{-2}\sum_s m_s^2
        \ll p^{-2+o(1)}(a^2+a^4/p).
$$
The last bound counts the same underlying **integral** axes and is independent of their complex class weights. It is the one-column case $r=s=1$ of (12)–(13) of [the integral-trace and Gram estimate, §§7–8](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md). Explicitly, a double-coset invariant determines the trace up to at most two residues. At fixed integer trace $t$ the nonparallel pairs are bounded by $p^{o(1)}\max\{u:u^2\mid\gcd(3a^2,t)\}$ by ELMV Proposition 3.4, applied to the fixed trace-zero quaternion norm lattice. Summing over $|t|\le6a^2$ first by $u^2\mid t$ and then by residue mod $p$ gives the stated second moment. The arithmetic column includes only bounded multiplicity of marked frames per integral axis. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

If the column vanishes, the absolute value of its off-diagonal contribution $\langle w_\alpha,\pi_\alpha(eXe)w_\alpha\rangle$ is $\gg h_a$. Each $V_\alpha$ has dimension $p+1$, with repetition at most two. Summing the squares by finite-group Plancherel, and using $h_a=a p^{o(1)}$ in both directions, shows directly that the number of bad $\alpha$ is
$$
                         \ll p^{o(1)}(1+a^2/p).                      \tag{2}
$$
This absolute count includes either parity as desired. There is no division by the number of large-order characters.

For each good $\alpha$ the Waldspurger formula gives a genuine level-$9p^2$ form $g$ in the two prescribed types with $L(g_M\otimes\chi,1)\ne0$. For odd $\alpha$ this is exactly $L((g\otimes\epsilon)_M\otimes\theta,1)$, with all local factors. Apply Nekovář's Theorem A′ to $g$ or $g\otimes\epsilon$, respectively. Their central characters are trivial, and $H$ has just the quadratic subfield $M$. For a CM form whose CM field is different from $M$ the same A′ hypothesis therefore holds; for CM by $M$ (which may occur when $p$ splits in $M$) factor the representation tensored with $\operatorname{Ind}_M^\mathbf Q\theta$ as the sum of the two inductions of $\psi\theta$ and $\psi\theta^{-1}$ using the CM character of the chosen form, **including its quadratic twist in the odd case**. Both summands have trivial central character and weight two, and Theorem B(a) applies to both nonzero central factors. This is precisely the rank-zero statement on the two nontrivial $H/M$ parts of the abelian variety selected in the first section. The local $3$ or $p$ integral newvector is always that of the original $g$; the quadratic twist is used to prove the rank assertion for its anti-invariant points. [Nekovář, Theorems A′ and B(a)](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## One pole, two parities

Suppose a pole $q$ existed in the range (1). The original Tate representation gives $q>p+1$ and $p\mid v_q(J)$. Since $q>f$, the genuine cubic character cannot ramify there, so $3p\mid v_q(J)$. The original orientation field is unramified there (on projective Tate inertia the nontrivial unipotent part is absent). A single unramified extension thus suffices for the marked point and cusp. In the full level-$3p$ local parameter $T$ one has $v_q(T)\ge1$. Manin–Drinfeld and the above rank-zero projections kill the logarithm of the image of $P-c$ in each good system. The integral first coefficient from R2057 Part II now gives in the same algebraic residue field, for all good $\alpha$ of either parity,
$$
 0=\sum_{v\in\mathbf F_p^\times}\alpha(v)^{-1}F_0(v),
 \qquad F_0(v)=\sum_{x^2=d+v}\zeta^x.                              \tag{3}
$$
Here $d$ is the one physical nonsquare and $\zeta$ is the same primitive $p$-th root for both tests. The $p$ vector is $C_{\rm ns}$-invariant for both parities, the $3$-deck keeps the same first Whittaker line, and the split-diagonal comparison Gauss constants are $q$-units because $q>p+1$. Thus (2) bounds the number $s$ of nonzero multiplicative Fourier coefficients of $F_0$ by $p^{o(1)}(1+F^2/p)$.

In fact $s^2\ge (p-3)/4$. Write $\eta$ for the Legendre symbol, take $\lambda$ nonsquare and $T_0(x)=1+\lambda x$. The set $U$ of simultaneous nonzero squares $x,T_0(x)$ has $4|U|=p-2+\eta(-1)$ by the quadratic Jacobi sum. On $U\times U$ set $A_{uv}=F_0(-du/v)$ and $B_{uv}=F_0(-dT_0(u)/T_0(v))$. Both matrices have rank at most $s$ over the very same residue field, since each multiplicative character contributes an outer product of two vectors. For $u\ne v$ the two radicands have opposite quadratic symbols: their ratio is $\lambda v/T_0(v)$ or its inverse. On the diagonal $F_0(-d)=1$. Their entrywise product is the identity. Expressing the entrywise product of sums of rank-one matrices as a sum of pairwise products proves $|U|\le s^2$ in this residue characteristic as well.

For $F\le p^{3/4-\delta}$ the two bounds contradict each other for all sufficiently large $p$, proving integrality. For an integral point apply (17) of the integral-trace and Gram estimate with the original **cubic** $\theta$ (hence $f$), together with the principal CM-period bound, to get $D^{3/4}f\ge p^{1-o(1)}$ when $f\le p^{1-\delta'}$ for a fixed power margin; the complementary range gives the same exponent statement by letting $\delta'$ decrease. Equivalently this is its stated unconditional integral consequence. Since $F\le fD$, having $fD\le p^{3/4-\delta}$ would first force integrality and then contradict $D^{3/4}f\le fD$. This proves the theorem.

## A window independent of the Cartan discriminant for each large prime

For the bare cubic character above and every fixed $\delta>0$, there is a second implication
$$
 f\le p^{2/3-\delta}\quad\Longrightarrow\quad J\in\mathbf Z.          \tag{4}
$$
This uses only even principal types on the rational normalizer quotient. It holds uniformly in the original $K$ and does not bound $D$, $f'$ or the denominator. It includes primes outside the existing density-one exact-order window of R2057 Part III.

Work in the fixed algebraic residue field of characteristic $q>p+1$. Write $\psi(x)=\zeta^x$ and allow any common $a_0\ne0$. Set
$$
 F_0(v)=\sum_{x^2=d+v}\psi(a_0x),\qquad
 C=-d,\quad B=-a_0^2/4,\quad P(t)=Ct+B/t.
$$
Let $\eta$ be the Legendre character, $G(\alpha)=\sum_{t\ne0}\alpha(t)\psi(t)$, and $R(\alpha)=G(\alpha)/G(\alpha^{-1})$. All the Gauss factors are nonzero: $G(1)=-1$, and $G(\alpha)G(\alpha^{-1})=\alpha(-1)p$ for nontrivial $\alpha$. Since $x^2-d\ne0$ for all $x$, multiply the sum by $G(\alpha)$ and insert the elementary Gauss expansion at $x^2-d$. Completing the square in $x$ gives
$$
 \sum_{v\ne0}\alpha^{-1}(v)F_0(v)
   =\frac{G(\eta)}{G(\alpha)}
             \sum_{t\ne0}(\alpha\eta)(t)\psi(P(t)).                 \tag{5}
$$
This holds even for $\alpha=1$. Put $e=\eta(-1)$, $X(t)=\psi(P(t))$, $H_e(t)=X(t)+eX(t)^{-1}$. Since $P(-t)=-P(t)$, the number $s$ of nonzero coefficients on the left at **even** $\alpha$ is the full size of the multiplicative Fourier support of $H_e$ by (5). A Mellin coefficient throughout this section is $\sum_t\mu(t)h(t)$. Denote this support by $S$, and by $S_{\le k}$ the union of all products of up to $k$ elements of $S$, including the identity. Its cardinality is $O_k((1+s)^k)$. Dilation of the argument does not change Fourier support.

The following finite-rank argument works for either sign. An essential feature is that it uses the reduction field of the original geometric cusp.

**Difference of the additive and inverse-additive kernels.** For arbitrary $a,b\in\mathbf F_p^\times$ and $h=\pm1$ write $T_h(z)=\psi(z)+h\psi(-z)$, and put
$$
                D(t)=T_h(at)-T_h(b/t),\quad t\in\mathbf F_p^\times.
$$
Then its multiplicative Fourier support has cardinality $\gg p$ with an absolute constant, for all sufficiently large $p$ and every residue characteristic $q>p+1$.

Here are the details. Work over $k=\overline{\mathbf F}_q$ on $V=k^{\mathbf P^1(\mathbf F_p)}$, with the permutation convention $\delta_x\mapsto\delta_{\gamma x}$. Extend the additive Fourier operator $\Phi\delta_y=\sum_{x\in\mathbf F_p}\psi(axy)\delta_x$ for $y\in\mathbf F_p$ by $\Phi\delta_\infty=\delta_\infty$. This is invertible since $q\ne p$. Let $J_z$ be inversion $x\mapsto z/x$ on the projective line, and $T_c'$ the translation $x\mapsto x+c$. Set $d_1=b/a$ and $S_c=T_c'+T_{-c}'$. On the finite coordinates $\Phi S_c\Phi^{-1}=C_c$ is diagonal with entries $\psi(acx)+\psi(-acx)$; it is $2$ at infinity. The reflection $x\mapsto-x$ commutes with $\Phi,J_z,S_c,C_c$. Restrict all subsequent operators to its $h$-eigenspace.

Put $r=\operatorname{rank}(\Phi-J_1\Phi J_{d_1})$ on this eigenspace. On nonzero finite coordinates, in columns $\delta_y+h\delta_{-y}$, the matrix entries at $x$ are $D(xy)$. The full product matrix $D(xy)$ on $\mathbf F_p^\times$ has rank equal to the multiplicative Fourier support of $D$ by cyclic diagonalization after inverting its column indices. Retaining one representative per pair can only decrease rank. The deleted row and column coordinates over $0,\infty$ add at most four, so $r\le|\operatorname{supp}\widehat D|+4$.

For invertible $A,B$ and any endomorphism $S$, the difference $A^{-1}SA-B^{-1}SB$ has rank at most $2\,\operatorname{rank}(A-B)$. Apply this with $A=\Phi$, $B=J_1\Phi J_{d_1}$ and $S=J_1 C_1J_1$. It follows that $J_{d_1}S_1J_{d_1}$ differs from $\Phi^{-1}J_1 C_1 J_1\Phi$ by rank at most $2r$. The latter operator commutes with $S_{3d_1}$ since $J_1C_1J_1$ and $C_{3d_1}$ are diagonal. The additive commutator therefore satisfies
$$
                 \operatorname{rank}
 [\,J_{d_1}S_1J_{d_1}, S_{3d_1}\,]\le4r.                           \tag{6}
$$

Its eight terms are signed projective permutations. For $v=\pm1/d_1$, $u=\pm3d_1$ their matrices are
$$
  \begin{pmatrix}1&u\\v&1+uv\end{pmatrix},
       \qquad \begin{pmatrix}1+uv&u\\v&1\end{pmatrix}.
$$
They remain distinct after identifying a map with its postcomposition by $x\mapsto-x$. Indeed in any claimed equality the two off-diagonal entries force the projective scaling to be $\pm1$. In a cross-family equality the upper left corner then forces $1+uv=\pm1$, impossible since $uv=\pm3$. Within either family, comparison of the two off-diagonal entries and the fixed corner gives either the identical signs and no reflection, or a remaining corner giving $1=-1$. Hence outside $O(1)$ projective points $x$ the eight images of $x$ are distinct modulo sign: each of the at most twice $\binom82$ pair equations of different fractional linear maps has at most two solutions. Discard also the boundedly many preimages of $0,\infty$. On $\delta_x+h\delta_{-x}$ the eight resulting entries at the unsigned pairs are distinct and nonzero because the eight-map sum commutes with the reflection. Thus $\gg p$ columns are nonzero in each parity block. Each row has at most eight nonzero entries: each of the eight permutations has at most two signed preimages of a pair, and the global reflection pairs the sixteen preimages. Equivalently the transpose also has at most eight entries per column by the same permutation argument. A basis of the row space must have support meeting every nonzero column, so its size is $\gg p$. By (6), $r\gg p$, proving the support bound.

**Apply the kernel to a single physical parity.** The two products
$$
 H_e(t)\big(H_e(2t)^2-2e\big),\qquad
 H_e(5t/2)\big(H_e(5t/4)^2-2e\big)
$$
have the same sum of phases because
$$
 P(t)+2P(2t)=P(5t/2)+2P(5t/4)=5Ct+2B/t .
$$
Their phase differences are $-3Ct$ and $-6B/(5t)$, respectively. Subtracting cancels the common phases and gives precisely $T_e(-3Ct)-T_e(-6B/(5t))$. This function has $\gg p$ Mellin frequencies by the previous argument, while the two products together have support contained in $S_{\le3}$. Thus $s\gg p^{1/3}$. The same proof works for the opposite physical parity if $e$ is changed accordingly.

At an original pole in (4), the bad-character bound (2) for $\chi_+=\theta$ alone gives $s\ll p^{o(1)}(1+f^2/p)$, contradicting $s\gg p^{1/3}$. All the good even systems descend already to the rational normalizer curve. Thus (4) and the alternative $f>p^{2/3-\delta}$ or $J$ integral and $D^{3/4}f\ge p^{1-o(1)}$ are valid independently of the Cartan discriminant and the denominator. This separate-parity argument uses the unweighted square-root fiber of the actual bare marking.
