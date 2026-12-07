# R2114 应用补充：实际接触的整坐标与同一 CM 参数的仿射系统

**状态：已证明。** 本文保留原负平方极点曲线和同一实际比较曲线的全部局部标记。前半部给等二分域分支的整型必要条件；后半部在**不要求二分域相等**时，给同一个 $b$ 的三次仿射方程及一个有条件的原输入排除定理。任大相容支撑和其余原曲线仍未排。

源稿为 [83710982c52e4909183f939b9466529cba0853a0](https://github.com/Rogerhu12/math-research-public/blob/83710982c52e4909183f939b9466529cba0853a0/topics/serre-uniformity/notes/2026-12-08-the-integer-coordinates-of-all-split-contacts-on-the-matched-factor.md)，blob 9273b249d252e526ebd6b42d979b507fc2e68273。所有整坐标、单位接触、同一个取向向量及正反号均在下文证明。

## 1. 原参数、整坐标与等域分支

Let $u,v$ be distinct positive relatively prime integers prime to six, $U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2$. Suppose the original non-CM curve of invariant $-432S^2/(uv)^2$ has exceptional nonsplit-normalizer depth $P=p^h,\ p>37$. In this row $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and $p\equiv2\bmod3$. Use the same model $C:y^2=x^3-3S^2x+2DS^2$ and the rational CM comparator $A_b:y^2=x^3+b^2$ of R2112, so $C[P]\simeq A_b[P]$. Write $R=\prod_{q\ge5,\ 3\nmid v_q S}q$. An active prime is a divisor of this $R$. The theorem also allows $u=1$ or $v=1$.

For a rational prime $q\equiv1\bmod3$, take the unique positive integers $A_q,B_q$ satisfying
$$
                         q=A_q^2+3B_q^2.
$$
For $F=U,V$ put
$$
 \mathcal D_F=\{q\equiv1\bmod3:\ q\mid F,\ \
                             F/(2v)\notin\mathbf Q_q^{\times3}\},
 \qquad G_F=\gcd_{q\in\mathcal D_F}B_q .
$$
Use $\gcd\varnothing=0$; every positive integer divides zero. All primes in these sets are at least seven. Membership is an ordinary finite test. A valuation prime to three suffices. At a valuation divisible by three remove the power of $q$, reduce the resulting unit, and raise it to $(q-1)/3$ modulo $q$. A negative $F$ is allowed.

**Theorem.** If $\mathbf Q(C[2])=\mathbf Q(A_b[2])$, then there is one $W\in\{U,V\}$ for which all of the following hold.
$$
 \begin{split}
 &3\mid v_pW,\quad 3\mid v_3W,\quad v_2W\equiv1\bmod3,\\
 &(q/p)=+1\quad(q\mid W,\ q\mid R),\qquad P\mid G_W.                 \tag{1}
 \end{split}
$$
In the Legendre-symbol line the primes therefore differ from $p$. In particular, for every $q\in\mathcal D_W$,
$$
 q\ge3P^2+4,\qquad
             (p\,2^{-e})^{(q-1)/3}=1\bmod q,\qquad
 e=\begin{cases}1&p\equiv2\bmod9,\\2&p\equiv5\bmod9,\\0&p\equiv8\bmod9.
 \end{cases}                                                       \tag{2}
$$
The power $2^{-e}$ is evaluated in $\mathbf F_q^\times$. One can include $B_q$ for every $q\equiv1\bmod3,\ q\mid uv$ in both gcds. For those pole primes $P$ also divides $A_q^2-1$. These optional factors need no choice of $W$.

Consequently, if neither candidate in (1) survives, the original depth satisfies the effective bound
$$
                 p^{2h}\ll_{\varepsilon}(10+R)^{1/2+\varepsilon}.      \tag{3}
$$
When both gcds are positive, the product over different $p>37$ of the greatest matching power attained at each $p$ divides $\operatorname{lcm}(G_U,G_V)$. If one gcd vanishes but its side is excluded by the valuation or Legendre tests, the gcd on the other side still bounds that depth. The argument permits a different $b$ and a different $W$ at each depth.

For example, if each side has split contacts in its indicated set and neither gcd contains a prime $>37$ inert in $M$, (3) holds at every original depth, for unbounded sizes and numbers of poles and contacts. If $R=pq$, with $q$ split in $M$, the two primes lie on opposite sides. If the size or cube test in (2) fails, or $p\nmid B_q$, the fields differ and $q\gg_\varepsilon p^{(4-\varepsilon)h-1}$. In particular the cubic test fails whenever 2 is a cube and $p$ a noncube modulo $q$. These statements use the actual original factors. Additional contacts on the same side do not cancel a failing test at one place.

## 2. The Frobenius on the fixed CM model

R2114 identifies the complete two-division fields over $M$ as the Kummer extensions of $U/V$ and of $b$. Its original linear-factor theorem gives an active prime in each of $U,V$, so both cubic extensions are nontrivial. Equality makes $[b/S]=[W]$ in $\mathbf Q^\times/\mathbf Q^{\times3}$ for one entire factor $W$. At every active prime on that side the comparison reverses the cubic inertia characters. The original positive symplectic type then gives its Legendre condition. Orientations at 2, 3 and $p$ give the three valuations in (1). If the fields differ, R2114 gives (3) at the original $P$, with the poles absent from the right side. [Original field, local labels and analytic estimate](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md)

Fix a split $q\mid W$ and put $W'=S/W$. In $\mathbf Q_q$ choose $\sqrt{2D}\equiv 2v\bmod q$, and write $b'=S\sqrt{2D}$. The simultaneous good reduction and descent on scaling by $z^3=b'$ give $C[P]\simeq A_{b'}[P]$ at $q$, even when $3\mid v_q S$. In this field $[\sqrt{2D}]=[2v]$ by Hensel. Consequently
$$
 [bb']=[(W')^2\,2v]=1,\qquad [b/b']=[W/(2v)].
$$
Indeed $S^2W=W^3(W')^2$, and $W'\equiv\pm2v\bmod q$, so that $(W')^2\,2v\equiv(2v)^3\bmod q$. This is a unit throughout.

Over $\mathcal O_{M,p}/P$ the two CM systems have labelled characters $\psi\chi_b,\bar\psi\chi_b^{-1}$ and $\psi\chi_{b'},\bar\psi\chi_{b'}^{-1}$, where $\psi,\bar\psi$ come from the *same* good curve $A_1:y^2=x^3+1$. A simultaneous intertwiner is invertible, and one product in its determinant has two unit entries. It matches the two labelled pairs directly or exchanges both, at full depth. A direct match would give $\chi_b=\chi_{b'}$, since the cubic roots inject modulo $P$. As $q$ splits in $M$, this would make $b/b'$ a cube in $\mathbf Q_q$. Thus every $q\in\mathcal D_W$ forces exchange. Since $\chi_b\chi_{b'}=1$, matching the exchanged lines gives $\psi=\bar\psi\bmod P$. In particular
$$
                         \pi_1\equiv\bar\pi_1\bmod P                   \tag{4}
$$
for the actual Frobenius of $A_1$ (or its conjugate), of norm $q$. There is no intervening sixth-root multiple. The unit test at a triple valuation can force exchange through an unramified character on Frobenius.

All nonzero two-torsion of $A_1$ has abscissa a root of $x^3=-1$, hence is rational over $M$. Thus $\pi_1\equiv1\bmod 2\mathcal O_M$. A generator of either ideal over $q$ can be put in that residue class, uniquely up to sign, since the three cube roots of unity reduce to all of $\mathbf F_4^\times$. Unique factorization in $\mathbf Z[\omega]$ shows these choices and their conjugates exhaust the norm-$q$ elements in the class. In the basis $1,\omega$ they have form $X+2Y\omega=(X-Y)+Y\sqrt{-3}$. Conversely a representation $q=A^2+3B^2$ has $A,B$ of opposite parity, so the corresponding element reduces to one. This proves the stated uniqueness after taking absolute values. By (4), $P\mid B_q$. If $B_q=P$, $A_q$ is even and nonzero. If $B_q>P$, then $B_q\ge2P$. These give the first bound in (2).

At a split pole $q\mid uv$, $[b]=[U/V]^{\pm1}=1$ locally since $U/V$ reduces to $\pm1$. Hence $A_b[P]$ there agrees with $A_1[P]$. The original Tate line at $q$, the CM Cartan and split Frobenius give a scalar modulo $P$: the line is primitive, and a unit of the unramified quadratic algebra fixing such a line acts by a rational scalar. On the Tate quotient Frobenius acts by $+1$ or $-1$, so $\pi_1\equiv\pm1\bmod P$. This gives both optional divisors. This pole observation also follows from the earlier signed comparison at poles.

## 3. The cubic test using rational integers

Select the primary generator $\pi=\mu\pi_1$ of the prime of $M$ with $\pi\equiv-1\bmod3$, where $\mu\in\mu_6$. Cubic reciprocity applies to the coprime primary pairs $(p,\pi)$ and $(2,\pi)$. Since $2$ is inert, the $\mu_3$-element $(2/\pi)_3=(\pi/2)_3$ is the reduction of $\mu$ modulo 2. Thus $\mu=\pm(2/\pi)_3$. In $\mathbf F_{p^2}$, (4) makes $\pi_1$ a nonzero rational residue. With $E=(p^2-1)/3$, $p-1\mid E$ and $2\mid E$. It follows that
$$
       (p/\pi)_3=(\pi/p)_3=\mu^E=(2/\pi)_3^E .
$$
Changing the prime over $q$ conjugates both symbols. This proves the rational test in (2). For the reciprocity convention see [C. Friesen, B. K. Spearman and K. S. Williams, *Another proof of Eisenstein’s law of cubic reciprocity and its supplement* (1986), p. 395, (1.1) and §2(a)](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf).

The exact coordinate condition tests a stronger quantity than the single cubic symbol. For instance the preliminary rational conditions $q\equiv1\bmod 3P$, $(q/p)=1$, and an arbitrarily large $q$ permit a failed cubic test: the splitting field $M(\sqrt[3]{p2^{-e}})$ over $\mathbf Q$ has group $S_3$, since the rational radicand has $p$-valuation one. Its intersection with $\mathbf Q(\zeta_{3P})$ is precisely $M$. Chebotarev gives arbitrarily large primes trivial on the cyclotomic field with nontrivial cubic Frobenius over $M$. This distinguishes the tests on possible prime data and asserts no exceptional curve realizing them.

The conclusion with two active primes uses R2114's actual proof that each original factor carries one. Since $p$ cannot reverse, $q$ is on the reversed factor. If a test fails, apply (3) and choose its epsilon to obtain the stated exponent. The lcm assertion follows prime by prime from (1); a given attained power divides one of two fixed integers independent of its target. No estimate for that lcm uniform in $u,v$ is used.

## 4. A test before comparing the two-division fields

The following test applies to every actual comparator $b$, including when the two-division fields differ. It uses the same rational $b$ at all the displayed places. For $q\mid R$ let $s_q=v_q(S)$ and let $x_q=1$ if the CM labels are reversed there, and $x_q=0$ otherwise. Then in $\mathbf Q^\times/\mathbf Q^{\times3}$,
$$
       [b/S]=\left[2^a\prod_{r\mid R}r^{s_r x_r}\right],\qquad
          a\in\{1,w\}\pmod3,\quad w=v_2 S .                         \tag{5}
$$
Indeed $v_q(b/S)$ is congruent to $0$ or $-2s_q\equiv s_q$. The actual orientations give zero at 3 and $p$ and no new divisors outside $2R$. At two the comparison with $S\sqrt{2D}$ gives $v_2b+1\equiv\pm(w+2)\pmod3$. Hence the two claimed residues of $a=v_2b-w$. For $w\equiv1\bmod3$ one has $a=1$; the positive dyadic orientation proves the same for $p\equiv5,11\bmod24$ and arbitrary $w$ in the original row. Also $x_p=0$ if $p\mid R$, and $x_q=0$ for $(q/p)=-1$. See the marked local computations in R2114.

At every split $q\ge5$ dividing $S$, take one prime $\mathfrak q\mid q$ of $M$. Use the actual Frobenius $\pi_q$ of $A_1$ with $(\pi_q)=\mathfrak q$. This fixes the embedding of the CM action by the vanishing differential of Frobenius at $\mathfrak q$. Concretely it is the generator congruent to one modulo $2$ and modulo $1-\omega$: all the two-torsion is rational over $M$, and $(0,1)$ is a rational generator of the kernel of $1-\omega$. These two congruences distinguish the six associates. Put
$$
 H_q=B_q(A_q^2-B_q^2),\qquad S_q^*=S/q^{v_qS},\qquad
 \rho_q=\pi_q/\bar\pi_q \pmod{P\mathcal O_M}.
$$
$H_q$ is nonzero since $q>3$ is prime. Then $\rho_q\in\mu_3$ if and only if $P\mid H_q$. In fact the coefficient of $\sqrt{-3}$ in $(A+B\sqrt{-3})^3$ is $3B(A^2-B^2)$, and the three roots modulo $P$ are the reductions of the actual cube roots of unity by Hensel lifting. If $P\nmid H_q$, set $x_q=0$. At a prime with $3\mid v_qS$, introduce a separate binary variable $x_q$ for the local choice of labels; it contributes zero to the exponents in (5).

For a $q$-unit $z\in\mathbf Q^\times$, use $L_q(z)\in\mathbf F_3$ defined by $(z/\mathfrak q)_3=\omega^{L_q(z)}$. At every one of those split primes the following linear equation over $\mathbf F_3$ is necessary:
$$
 (a-1)L_q(2)-L_q(v)+\sum_{\substack{r\mid R\\r\ne q}}
            s_r x_r L_q(r)
       = x_q\bigl(\log_\omega\rho_q-2L_q(2vS_q^*)\bigr).             \tag{6}
$$
If $P\nmid H_q$, use zero for the entire right side without defining its logarithm. The places over $\mathfrak q$ and $\bar{\mathfrak q}$ give the same constraint, since changing the prime negates both sides.

To check signs, the map from $A_1$ to $A_b$ is $(X,Y)\mapsto(t^2X,bY)$ with $t^3=b$. If $g(t)/t=\chi_b(g)$, transport of Galois action back to $A_1$ multiplies it by $[\chi_b^2]$, with $[\omega](X,Y)=(\omega X,Y)$. In the exchanged comparison with $b'=S\sqrt{2D}$ at $q$, the product $\chi_b\chi_{b'}$ is therefore unramified and its value on arithmetic Frobenius is $\rho_q$. The exchange is impossible unless $P\mid H_q$. For $x_q=0$ the direct comparison gives the cubic character of $b/b'$ trivial. Substituting (5) tests the $q$-unit $2^{a-1}v^{-1}\prod_{r\ne q}r^{s_rx_r}$, giving the left side of (6). For $x_q=1$ take the cubic symbol of the unit part of $bb'$. Removing a cube power of $q$, it has class $2^{a+1}v(S_q^*)^2\prod_{r\ne q}r^{s_rx_r}$ because $\sqrt{2D}/(2v)$ is a cube locally. Its symbol is $\rho_q$. Subtracting the direct expression proves (6). The same computation applies at the unramified triple valuations.

There are additional rows for this exact set of unknowns. At 3 impose
$$
 [2^a\prod r^{s_r x_r}]_3=[\sqrt{2D}]_3.
$$
Here the square root is in $\mathbf Q_3$ as $2D\equiv1\bmod3$ and both choices give the same cube class. For a split pole $\ell\mid uv$, choose $\mathfrak l$ and $\pi_\ell$ by the same conventions. The sign of the multiplicative reduction of $C$ is $\epsilon_\ell=(3/\ell)$: at a pole the nodal cubic is $(X-c^2)^2(X+2c^2)$ with $c$ the other endpoint modulo $\ell$. Its tangent slopes are $\pm c\sqrt3$. The CM Frobenius on $A_b[P]$ fixes the primitive Tate line and is scalar, equal to $\epsilon_\ell$ on its quotient. Thus $\pi_\ell/\epsilon_\ell$ must lie in $\mu_3\bmod P$, and
$$
 L_\ell(S)+aL_\ell(2)+\sum_{r\mid R}s_rx_r L_\ell(r)
                 =\log_\omega(\pi_\ell/\epsilon_\ell\bmod P).       \tag{7}
$$
This pole equation also follows directly by twisting the fixed model, independently of the contact equations. Inconsistent linear equations rule out the original $P$. Even when the affine system is consistent over $\mathbf F_3$, the labels $x_q$ range only over $0,1$ and $a$ over the indicated two residues. All necessary data in (5)–(7) concern the one pair $u,v$.

**Direct exclusion, independent of field matching.** Assume $w\equiv1\bmod3$ or $p\equiv5,11\bmod24$, and $v_3 S\ge2$ and $v\not\equiv\pm1\bmod9$. From (5) and the local equality at three one obtains
$$
                       [\prod_{q\mid R}q^{s_qx_q}]_3=[v]_3\ne1.
$$
Thus there is a reversed prime $q\mid R$ with $q\not\equiv\pm1\bmod9$, $q\ne p$ and $(q/p)=1$. If every inert prime of $R$ distinct from $p$ and $\not\equiv-1\bmod9$ is a quadratic nonresidue modulo $p$, the prime $q$ must split in $M$ and satisfy $q\equiv4,7\bmod9$. At this same prime, $P\mid H_q$. If $p\equiv8\bmod9$, $p$ must also be a cube modulo $q$. To see this without assuming the two-division fields coincide, write $\pi=\mu\pi_q$ primary in the cubic-reciprocity proof above. On reduction at $p$, $\pi_q^{(p^2-1)/3}=\rho_q^{-(p+1)/3}$. Now $9\mid p+1$ and $\rho_q\in\mu_3$, while $3\mid(p^2-1)/3$. Both that factor and $\mu^{(p^2-1)/3}$ are one. Therefore $(p/\pi)_3=1$.

If none of the split primes $q\mid R$ in those two progressions passes these tests, there is no exceptional depth $P$ on the specified curve. This includes $p\equiv8\bmod9$ when $p$ is a noncube at every such split quadratic-residue prime; there is no size restriction on the contacts or poles. At a fixed $p\equiv8\bmod9$ the progression $q\equiv4\bmod9$, $q\equiv1\bmod P$ still permits a cubic nonresidue $p$ for arbitrarily large $q$, since $M(\sqrt[3]{p})\cap\mathbf Q(\zeta_{9P})=M$. This illustrates the difference from the earlier size and quadratic-symbol tests on candidate primes. The exclusion itself uses the actual primes of $S$.


## 5. 矩阵的使用及覆盖边界

式 (5)–(7) 使用同一组变量 $x_q$ 和同一个二进指数 $a$。在每一个分裂原接触处，$\rho_q$ 来自同一固定模型 $A_1$ 的真实 Frobenius；在每一个分裂原极点处，右端是实际 Tate 符号选出的立方根。所有行的 $\omega$ 均为同一 CM 作用。不能逐行更换 $b$、取向或理想选择后又把它们拼接。

先在 $\mathbf F_3$ 上检验这个仿射系统；若已不相容，则原深度 $P$ 不存在。若相容，还必须保留每个 $x_q\in\{0,1\}$ 及 $a$ 的明定取值，普通线性相容不是存在性证明。三处那一行的两边都是单位，所以也可直接用模 $9$ 的实际立方类检验。$3\mid v_qS$ 的分裂接触具有自己的局部二元选择，它的指数对全局 $b$ 为零，不能将它从所有单位行中抹去。

前半部的 $G_U,G_V$ 是从固定原整数算出的量。它们可同时约束不同异常素的最大等域深度，但没有对任变 $u,v$ 的绝对大小上界；式 (3) 仍只是非等域分支的必要接触增长。后半部的三进强迫给真正的原输入排除，但要求所有被列出的候选均失败，不能从一个失败候选推到整个原曲线。

本文是 [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的完整应用附页。局部交换和正辛号的既有原理不另编号；新增整坐标与共同仿射约束没有改动原完成量词。其余所有通过这些必要条件的输入继续保留在 [open.md](../open.md) 和 [GAPS.md](../GAPS.md)。
