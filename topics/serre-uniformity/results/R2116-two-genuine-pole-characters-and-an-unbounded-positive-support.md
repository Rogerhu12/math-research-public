# R2116：两个真实极点的同一三次特征与任大正接触支撑

**状态：已证明。** 本条只排除下述明确构造的原曲线族。对每个指定的惰素 $p>37$，该族所有大于 $37$ 的剩余表示都满射；它不证明全体非 CM 曲线的绝对界，也不构造异常反例。

源稿：[完整推导](../notes/2026-12-08-two-genuine-pole-characters-exclude-the-only-possible-exceptional-prime.md)，不可变提交 `84ff79eba8e9bf1883629c8d5567857daababa4c`，blob `c2c39ecad40201ab36899f98bdc4d2493355c8ef`。本页补明全局二次扭不影响结论、初次 CRT 的顺序，以及已知覆盖的边界。

Let $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and let $A_1:y^2=x^3+1$. We use the large-prime reduction, the pole condition of R2, the CM comparison of R21/R2040, the odd ramification inclusion of R1318 and the original dyadic inertia.

**Theorem.** Fix any prime $p>37$ with $p\equiv2\bmod3$ and any finite set of rational primes $\mathcal B$. There are two primes $\ell_1,\ell_2$ outside $\mathcal B\cup\{2,3,p\}$ and infinitely many rational non-CM invariants $J$ with the following properties.

* The only poles of $J$ are $\ell_1,\ell_2$, both of order $4p$. Both primes split in $M$ and are $1\bmod p$. On the short model below both Tate parameters are $p$th powers at these primes.
* Every elliptic curve over $\mathbf Q$ with that invariant has surjective mod-$p'$ representation at every prime $p'>37$.
* On the chosen short model the local mod-$p$ representations can agree with $A_1[p]$ at every prime of $\mathcal B$ and at $p$. One can prescribe any number of additional, arbitrarily large positive contacts of valuation one. In particular neither $J$ nor $J(J-1728)$ need have a signed square class, and $J$ need not be a cube.

The proof uses one rational cubic character forced by the original representation at both poles. Each pole separately admits the required sixth-root CM phase. The obstruction persists for unbounded positive support and does not assume equality of any two-division fields.

## The character for every rational invariant on the Eisenstein branch

Let $J\ne0,1728$ be arbitrary, $c=J/(J-1728)$, and use
$$
                     E_J:y^2=x^3-3cx-2c .
$$
It has invariant $J$; a quadratic twist does not change the fourth power below. Suppose $p>37$ is exceptional with Cartan field $M$. Thus $p$ is inert in $M$. Choose the R21 common orientation for the first Cartan character $\lambda$ and the character $\psi$ on the corresponding CM line of $A_1[p]$. R21 gives $(\lambda/\psi)^{12}=1$ on $G_M$. The character $\chi=(\lambda/\psi)^4$ has order dividing three. With $\mu_3\subset\mathcal O_M/p$, conjugating its argument by complex conjugation sends its value to its inverse: both of the original Cartan characters are exchanged with their $p$th powers. This makes its Kummer class invariant under $\operatorname{Gal}(M/\mathbf Q)$, since this group also inverts $\mu_3$. Restriction identifies the rational cube classes with these invariant classes by restriction and corestriction (the index two is invertible on 3-torsion). Thus
$$
              \chi(g)=g(\sqrt[3]b)/\sqrt[3]b\quad (g\in G_M)
                                                               \tag{1}
$$
for one rational cube class $b$.

Outside $2,3,p$, its possible prime divisors modulo cubes are confined to
$$
                    \mathcal R_J=\{q\ge5:v_qJ>0,\ 3\nmid v_qJ\}.
                                                               \tag{2}
$$
For a pole the local representation is potentially multiplicative. The possible quadratic twist is killed by the fourth power, and a unipotent of $p$-power order cannot occur in the prime-to-$p$ normalizer. At a place with integral $J$ reducing away from zero, the geometric inertia order divides four (the special $1728$ automorphisms are allowed). At $v_qJ=s>0$ put $\alpha=-2c$ of valuation $s$ and scale by $z^6=\alpha$. The model becomes
$$
                  Y^2=X^3+(3/2)z^2 X+1.
$$
It has good reduction with the same special fiber and descent action as the corresponding scaling of $y^2=x^3+\alpha$. If $3\mid s$, the sixth-root character on inertia has order at most two. In all these cases (1) is unramified; the Kummer valuation is divisible by three. If $3\nmid s$, the two possible Cartan orderings give $v_qb\equiv s$ or $-s\bmod3$ by the same sixth-root scaling. Only the support inclusion will be needed for the exclusion.

For a split pole $\ell\ne p$ choose one prime $\mathfrak l\mid\ell$ of $M$. Let $\pi_\ell$ be the actual CM Frobenius of $A_1$ at that prime, with the embedding of $\mathcal O_M$ and the finite coefficient embedding taken compatibly. Its principal ideal is $\mathfrak l$ (vanishing differential), and it is the generator equal to one modulo both $2$ and $1-\omega$: the full two-torsion is rational over $M$ and $(0,1)$ generates the rational three-kernel. Over $\mathbf Q_\ell$ the nodal reduction of $E_J$ is $(X+1)^2(X-2)$, hence split when $\ell$ splits in $M$. The primitive Tate line inside the unramified quadratic Cartan forces Frobenius to be scalar modulo $p$; its Tate quotient has eigenvalue one. Equivalently R2 gives $\ell=1\bmod p$ and the prime-to-$p$ normalizer has no nontrivial unipotent. The Kummer symbol at this place is therefore
$$
                         (b/\mathfrak l)_3=\pi_\ell^{-4}\pmod p.
                                                               \tag{3}
$$
We identify the three characteristic-zero cube roots with their distinct reductions. Reversing the global CM embedding inverts both sides at every prime. Conjugating the chosen $\mathfrak l$ inverts its individual equation. The argument only uses their simultaneous, compatible labelling.

For example take split poles $\ell_1,\ell_2$ and the rational primitive Dirichlet characters $\chi_i(n)=(n/\mathfrak l_i)_3$. If $\chi_1/\chi_2$ is trivial on $2,3,p$ and on every prime of (2) other than $p$, then
$$
                    \pi_{\ell_1}^4=\pi_{\ell_2}^4\pmod p              \tag{4}
$$
is necessary. To evaluate the characters choose the representative $b$ with zero valuations at the poles, which is possible by (2). The asserted triviality and that of the sign on any odd-order character give $\chi_1(b)=\chi_2(b)$. This proves (4). More generally any product of pole characters trivial on this support gives the corresponding product constraint. The fourth power here concerns the actual Cartan character of an arbitrary $J$. It does not assume a rational CM comparison on the entire two-dimensional representation.

## Compatible prime data at the two poles

Enlarge $\mathcal B$ by $2,3$ and remove $p$ from this preliminary list and prescribe
$$
   \pi_{\ell_1}\equiv\omega\bmod p,\qquad
   \pi_{\ell_2}\equiv\omega^{-1}\bmod p,\qquad
   \chi_i(q)=1 \quad(q\in\mathcal B,\ i=1,2).                         \tag{5}
$$
These conditions admit arbitrarily large distinct split primes. The good supersingular model $A_1$ at the inert $p$ has tame inertia of niveau two, with image $\mathbf F_{p^2}^\times$ on its CM line. On $M(A_1[p])/M$ choose elements of $p$-inertia acting by $\omega,\omega^{-1}$ respectively. They act trivially on $M(\sqrt[3]{q}:q\in\mathcal B,\ q\ne p)$, unramified at $p$. Their determinants are one. Chebotarev over $M$ supplies degree-one primes with these Frobenius prescriptions, giving the required $\mathfrak l_i$ and $\ell_i\equiv1\bmod p$.

For the congruence class $p\equiv8\bmod9$ the same primes also have $(p/\mathfrak l_i)_3=1$. In fact the primary generator $\varpi=\mu\pi_{\ell_i}$ with $\mu\in\mu_6$ gives $(p/\mathfrak l_i)_3=(\varpi/p)_3=1$: both factors reduce to sixth roots and $6\mid(p^2-1)/3$. See C. Friesen, B. K. Spearman and K. S. Williams, *Another proof of Eisenstein’s law of cubic reciprocity and its supplement*, Rocky Mountain J. Math. 16 (1986), p. 395, (1.1) and §2(a), [authors’ copy](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf). For the other inert primes the construction below makes the original cubic character unramified at $p$ instead.

The character $\chi=\chi_1/\chi_2$ cuts out a real cyclic cubic field $T/\mathbf Q$ of conductor $\ell_1\ell_2$. Both conductor primes are totally tamely ramified. Every prime of $\mathcal B$ splits completely. The character is unramified at $p$. The character is nontrivial at each conductor prime because the other primitive character has coprime conductor. Let $\sigma$ generate its Galois group.

## A trace-zero norm identity prescribes the whole positive support

Choose an integer $\gamma\in\mathcal O_T$ which has valuation one at each of the two ramified primes, by the Chinese remainder theorem. If $p$ is inert in $T$, impose at this same initial CRT step the residue condition on $\gamma$ specified below in the supersingular construction; its modulus is coprime to the two ramified primes. Thus $\delta,B,s_2$ are fixed only after all these conditions on $\gamma$ have been chosen. Set $\delta=\gamma-\sigma\gamma$. At either place, $\sigma$ acts on the cotangent line of a uniformizer through a primitive cube root in the residue field (total tame ramification of degree three). Therefore $\delta$ also has valuation one. In particular $\delta\ne0$, $\operatorname{Tr}\delta=0$, and $B=N_{T/\mathbf Q}\delta$ has rational valuation one at both $\ell_i$ (residue degree one). The three conjugates of $\delta$ are distinct and nonzero: a rational trace-zero element would be zero. No two are opposite, since the third would then be zero. For their second elementary symmetric function $s_2$ put
$$
     F(t)=t^3+s_2t,\qquad
     N(t+\delta)=F(t)+B,\qquad N(t-\delta)=F(t)-B .
$$
Define
$$
 J(t)=-1728\frac{N(t+\delta)N(t-\delta)}{B^2}
     =1728-1728\left(\frac{F(t)}B\right)^2 .                         \tag{6}
$$
At every prime $r$ inert in $T$, the valuations of all rational norms from $T$ are multiples of three. An inert prime is unramified, and the same statement applies to any rational input $t\in\mathbf Q$, whether integral there or not. Hence $v_rJ(t)$ is divisible by three, apart from the displayed factor $1728$, itself a rational cube. As the only ramified primes will be poles, every prime of (2) splits in $T$. This gives the positive-support test away from $p$ in (4), including arbitrarily many numerator primes. The place $p$ is treated separately below.

Use rational $t$ with denominators only at $\ell_1,\ell_2$, requiring
$$
                v_{\ell_i}t=-(2p-1)/3 .
$$
This is an integer because $p\equiv2\bmod3$. Since $v_{\ell_i} B=1$, (6) gives $v_{\ell_i}J=-4p$. The unit component of $J$ at $\ell_i$ can be made a $p$th power: its leading unit is the fixed nonzero coefficient times the sixth power of the leading unit of $t$. The sixth power acts invertibly on $\mathbf F_{\ell_i}^\times/\mathbf F_{\ell_i}^{\times p}$, as $p>3$. The correction is a principal unit and $\ell_i\ne p$. The inverse $j$-series for the Tate parameter starts $J^{-1}(1+O(J^{-1}))$, so the Tate parameter is a $p$th power. At each other prime divisor of $B$ take $t$ sufficiently divisible. Then $F(t)/B$ is integral and (6) is integral. At the remaining finite primes outside $\ell_1,\ell_2$ no poles occur.

One may instead impose the following conditions at prescribed split primes of $T$, including those dividing $B$. The function $J(t)$ has a simple zero at each of the three local conjugates of $\delta$: the roots of $F(t)-B$ and $F(t)+B$ are simple and disjoint. Thus near such a root the analytic function $\alpha=-2J/(J-1728)$ takes every value sufficiently close to zero. Take $\alpha=z^6$ with nonzero $z$ arbitrarily small locally and then a small open neighbourhood preserving this sixth-power class and smallness. The displayed scaled model above tends to $A_1$ as $z\to0$. Over any fixed $\mathbf Q_q$ the isomorphism class of its finite $p$-torsion module is locally constant there: the finite étale group scheme in characteristic zero has distinct points at $z=0$, and Hensel continuation over a finite splitting field identifies them equivariantly with their group law. This also applies at $q=p$ with a sufficiently small neighbourhood for that fixed $p$. These choices at the primes of $\mathcal B$ give the claimed simultaneous local comparisons and maintain integrality. All roots used are integral.

For any prescribed number of extra primes, choose distinct $r$ outside the finite bad set of $\delta$ with $\chi_1(r)=\chi_2(r)=\omega$. The two primitive characters have coprime conductors, and ordinary Dirichlet progressions suffice. Such $r$ split in $T$. Avoid $6pB$ and the discriminant of $\delta$. Then the simple zero at a conjugate of $\delta$ gives $v_rJ(t)=1$ on a nonempty integral residue class modulo $r^2$. The same construction can impose at least two such contacts. The two allowed nonzero cubic valuations at these two primes separately produce every exponent in $\mathbf F_3$ at *each* pole; their diagonal contribution is precisely what (4) constrains jointly. This checks that the support restriction does not trivialize all the individual pole characters. It makes no sufficiency assertion for other local conditions.

If $p$ splits in $T$, the same simple-root prescription works at $p$ as well. If it is inert, impose the following additional congruence on $\gamma$ and put $t\equiv1\bmod p$. These conditions are independent of the two uniformizer prescriptions. They give a good supersingular reduction on the original short model even at this inert prime of $T$.

Set $r_0=253/3$. For $p>37$ we have $r_0\ne0,\pm1\bmod p$. There is $d\in\mathbf F_p^\times$ such that
$$
       f(Z)=Z^3+(r_0d-1)Z-d
$$
is irreducible over $\mathbf F_p$. Indeed $d=(Z-Z^3)/(r_0 Z-1)$ defines a separable degree-three cover of the line, geometrically connected with no cancellation. Its discriminant $-4(r_0d-1)^3-27d^2$ has odd degree in $d$, hence is not a geometric square. Both the geometric and arithmetic Galois groups of the closure are $S_3$. The characteristic exceeds three. If $a$ branch points have a transposition and $b'$ have a three-cycle, Riemann–Hurwitz on the original rational cover gives $a+2b'=4$. Its smooth Galois closure has $2g-2=-12+3a+4b'\le0$. Twist the closure by a three-cycle: a rational point above an unbranched rational value then prescribes three-cycle Frobenius. The twist has at least $p+1-2\sqrt p>12$ rational points, while at most $3a+2b'\le12$ geometric points lie above the branch locus. Infinity is branched (the displayed rational function has a pole of order two at infinity), and $d=0$ has three rational roots. This yields the desired $d$.

Take a root $\delta_0\in\mathbf F_{p^3}$. Its trace is zero, second symmetric coefficient $r_0d-1$ and norm $d$. The image of $1-\sigma$ on $\mathbf F_{p^3}$ is the trace-zero subspace. Add the corresponding congruence on $\gamma$ at $p$ to the earlier CRT construction. Then $B\equiv d$ and $F(1)/B\equiv r_0$, whence
$$
               J(1)\equiv1728(1-r_0^2)=-12288000\bmod p.
$$
This invariant is neither zero nor 1728 mod $p>37$; the difference from 1728 equals $-3\cdot2024^2$. It has supersingular reduction at all primes inert in $M$: the rational subgroup consisting of $O,(2,\pm\sqrt6)$ on $y^2=x^3-2$ has order three (the tangent at either nonzero point meets with multiplicity three). Vélu's formula gives the quotient $y^2=x^3-120x-506$ with that invariant and discriminant $-16\cdot972$. The source has CM by $M$ and good supersingular reduction at $p$, and the isogeny has degree prime to $p$. Thus $E_J$ has good supersingular reduction over $\mathbf Q_p$ in the inert case too.

For clarity, two elliptic curves with good supersingular reduction over $\mathbf Q_p$ have isomorphic mod-$p$ modules there. The two inertia characters are $\omega_2,\omega_2^p$ at absolute ramification index one, with $\omega_2$ the fundamental character of niveau two. Wild inertia is trivial by irreducibility and the fixed vectors of a normal $p$-subgroup. Identify the tame inertia action on $\mathbf F_{p^2}$. A Frobenius lift acts by $c$ times the field involution; its determinant gives $-N(c)$ and is the same cyclotomic determinant for both curves. Finite-field Hilbert 90 then conjugates the two actions while preserving inertia. In particular in either case the original local character $\lambda$ is $\psi$ or $\psi^p$ on inertia. The common orientation in R21 selects $\psi$: their twelfth powers differ because $p+1>12$. Consequently (1) is unramified at $p$, so $3\mid v_p b$. This removes $p$ from the required support tests in (4), even if $\chi(p)\ne1$.

All the prescribed local conditions on $t$ are compatible by the Chinese remainder theorem after clearing the fixed denominator $\ell_1^{(2p-1)/3}\ell_2^{(2p-1)/3}$. This gives infinitely many $J$ since (6) is nonconstant. Its poles ensure non-CM. Choose $F(t)\ne0$; then $\mathbf Q(\sqrt{J-1728})=M$. The positive valuation-one contacts also exclude either sign of a square for $J$ and $J(J-1728)$.

## Excluding all large primes

For any putative exceptional $p'>37$, the pole condition gives $p'\mid4p$, hence $p'=p$. The Cartan field $K$ is imaginary. R1318 implies every odd prime ramifying in $K$ ramifies in the original two-division sign field, here $M$. The only possibilities are $\mathbf Q(i)$, $\mathbf Q(\sqrt{-2})$, $M$ and $\mathbf Q(\sqrt{-6})$. At two we required $E_J[p]\simeq A_1[p]$. Over the unramified quadratic extension containing $\omega$, take $z^3=2$ and substitute $x=z^2X,\ y=2Y+1$ on $A_1$. The good reduction is $Y^2+Y=X^3$ and a nontrivial tame inertia generator acts through a genuine order-three automorphism, faithful on $p$-torsion. Since $p\equiv2\bmod3$, its centralizer is a nonsplit Cartan. Any nonsplit Cartan normalizer containing the decomposition group must have this particular Cartan: the order-three element belongs to its rotation subgroup and already has that subgroup as centralizer. Frobenius at two inverts this inertia element and so is outside the Cartan; the quadratic sign is unramified and nontrivial there. Among the four possible fields only $M$ has that completion at two. Thus $K=M$. The two actual pole values in (5) have unequal fourth powers, contradicting (4). This finishes the proof for the canonical model. Every rational elliptic curve with $J\ne0,1728$ is a quadratic twist of it. If a twist had an exceptional image at a prime greater than $37$, the large-prime reduction would place its image in a nonsplit normalizer, and twisting by a scalar quadratic character leaves membership in that normalizer and its quadratic quotient unchanged. The canonical model would then satisfy the same exceptional hypothesis, which has just been contradicted. Thus the conclusion applies to every curve of the stated invariant. The precise classifications used here are the large-prime reduction and R2, the odd ramification inclusion of R1318, and [R2040 on the global Eisenstein comparison](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md).

The family removes an isolated candidate with two admissible local Tate parameters and cyclic-cubic restrictions that hold for the entire numerator. It leaves arbitrary invariants whose positive support has other cubic characters, and gives no absolute uniformity constant for all non-CM curves.

## 已有覆盖与本条新消费者

全局有理三次类本身已经是 [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 与 [R2052](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) 的输入，本条不把它重新列为新定理。R2052 §VI–VII 的固定普通素 $7$、$13$ 消费者要求 $[J-1728]_{\mathbf Q_3}=[3]$；本条则恒有 $[J-1728]_{\mathbf Q_3}=[-3]$。两者相差非平方单位 $-1$，故那个三进消费者的假设在这里不成立。取预检集包含 $7,13$ 时，本条仍能使所选局部模 $p$ 表示等于实际 $A_1[p]$；不能以另择不相同的局部 CM 标记替代同一全局字符。

[R2109](R2109-positive-density-pole-certificates-for-finitely-many-original-Cartan-fields.md) 已有无界分母的满像校准族；“无界分母”“任多正接触”本身也不另算新覆盖。本条两个指定的真实 Tate 参数均为 $p$ 次幂，单独的这两个 Tate 模块均允许所需局部比较。新增的矛盾是公式 (1) 的**同一个**有理三次类必须在两个真实素理想处同时满足 (3)，而范数恒等式 (6) 将整个正支撑的字符像限制在对角线上；预定的两实际 CM 角却不在该对角线上。所加的两枚活动素使各个单独字符都有全部三种可能值，故该矛盾不是某一单行的平凡支撑障碍。

对一般原 $J$，这些极点字符在其实际活动支撑上的向量可能生成整个所需空间；也可能没有这两个极点。本条没有把该剩余输入删掉。正接触数、极点大小和固定 $p$ 下参数高度均可无界，但所证仍是一个明确原族的全素数满射。
