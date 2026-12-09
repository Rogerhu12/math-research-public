# R1513 — 原Hamilton余数的单一固定旧指数与真实深射线Kummer比较

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-fixed-old-exponent-for-the-native-hamilton-residues-and-their-comparison-with-fixed-kummer-coordinates.md)。以下保留全部证明正文。

# One fixed old exponent for the native Hamilton residues and their comparison with fixed Kummer coordinates

Let $K=\mathbf Q(\omega)$ with $\omega=(-1+\sqrt{-3})/2$, and put $E:y^2=x^3+225$. Keep the integral Hamilton weights of $\pi_{300}$ and the full old ray of [the native residue and its uniform moment](../notes/2026-12-09-the-orders-of-the-native-hamilton-residues-on-the-full-split-ray-and-a-bounded-moment-consequence-of-the-usual-selmer-condition.md). Choose once and for all an integer $m$ divisible by $30$ such that the principal ray $\lambda\equiv1\bmod m\mathcal O_K$ is contained in that full old ray; in particular $-2$ is a square modulo every prime considered. There is no study prime in this choice. Write $\mathcal R_m$ for its rational prime norms $q$; the two conjugate generators are marked or counted symmetrically as in the cited result. Set
$$
 M_0=\frac m{\gcd(m,144)},\qquad
 v_q=V_q\bmod\lambda=\prod_{u\in\mathbf F_q^\times}u^{24W_u},
 \qquad o_q=\operatorname{ord}_{\mathbf F_q^\times}(v_q).
$$
We prove the positive-density implication
$$
 \#\{p:\Sha(E/\mathbf Q)[p]=0\}<\infty
 \quad\Longrightarrow\quad
 \underline{\operatorname{dens}}_{\mathcal R_m}\{q:v_q^{M_0}=1\}>0 .       \tag{1}
$$
The exponent $M_0$ is independent of the exceptional primes in the premise. For example, showing upper density zero for this one exact congruence on $\mathcal R_m$ would give infinitely many primes at which the entire usual primary group vanishes.

## A global unit orbit and the physical involution

We first prove $v_q\in(\mathbf F_q^\times)^{144}$ on the whole indicated ray. Write a quaternion as $x+by$, where $b^2=-2$ and $bx=\bar x b$. For a rational unit $\epsilon\in\mu_6\subset K$ left multiplication multiplies the reduced image slope $x/y$ by $\epsilon/\bar\epsilon$. The weight at the new slope equals the original weight: on the old inverse component this is right multiplication by $\epsilon^{-1}$, whose complete old toric character is $1$ because it is a principal global unit, the infinity character is trivial, and all the good characters are unramified. Thus $W_{\omega u}=W_u$. Conjugation by the rational $b$ sends $u$ to $-2/u$ and conjugates $f$, so $W_{-2/u}=-W_u$, with exactly the physical constant in [the divided first residue, equations (1) and (8)](../notes/2026-12-09-the-divided-first-residue-on-a-deep-split-auxiliary-ray-of-the-hamilton-and-quartic-tables.md).

The product of a full $\mu_3$-orbit of slopes with representative $u$ is $u^{72W_u}$. The involution on the orbit set has weight zero on every fixed orbit, since it negates the integer weight there. Choose any $c_q$ with $c_q^2=-2$ in $\mathbf F_q^\times$. Each pair of different orbits contributes
$$
 \left(\frac{u^2}{-2}\right)^{72 W_u}
                  =\left(\frac{u}{c_q}\right)^{144 W_u}.               \tag{2}
$$
Changing either the orbit representative or the square root preserves the product. The axes already have zero weight. The factor $24$ in the exponent comes from the original 24 primitive Hurwitz generators per right ideal.

## A positive density with no unprescribed prime in the order

Suppose the set in the premise of (1) is finite. Take $S$ containing it, the primes dividing $m$, and the fixed excluded primes of the native Selmer bound. For $q\in\mathcal R_m$, set
$$
 B_S(q)=\frac{q-1}
 {\prod_{p\mid q-1,\ p\notin S,\ \lambda\not\equiv1\bmod p\mathcal O_K}p}.
$$
Then $o_q\mid B_S(q)$. The proof of the native moment bound also gives, unconditionally for this integer $B_S$, a uniform bound for its conditional $\theta$-moment at any $0<\theta<1/2$: replace $o_q$ by $B_S(q)$ in its estimate (5) and apply the same two prime counts. It follows in particular that
$$
 \limsup_{X\to\infty}
 \frac{\#\{q\le X:q\in\mathcal R_m,\ \exists p>Y,\ p\mid B_S(q)\}}
      {\#\{q\le X:q\in\mathcal R_m\}}\ll_{m,S,\theta}Y^{-\theta}.        \tag{3}
$$

For each prime $l\mid m$ prescribe
$\lambda\equiv1+m\omega\bmod l^{v_l(m)+1}\mathcal O_K$.
Since $\operatorname{Tr}(\omega)=-1$ and $N\omega=1$, this ensures $v_l(q-1)=v_l(m)$. At $p\in S$ outside $m$ prescribe $N\lambda\ne1\bmod p$, which is possible by surjectivity of the norm on the units of the unramified quadratic residue algebra and $p>2$. Take the union with the complex-conjugate tuple for the conditions at $l\mid m$, so that the prescription descends to rational prime norms. The union has positive relative density $D$ in $\mathcal R_m$, by the Chinese remainder theorem and the prime ideal theorem in the fixed ray. Interchanging the two places of $K$ changes none of the order conditions.

At $p\notin S$ the local event $p\mid B_S(q)$ has relative probability $\nu_p=2/(p(p-1))$ when $p$ splits in $K$, and $\nu_p=2/(p^2-1)$ when $p$ is inert. These events are independent at every finite list and independent of every displayed prescription at $S$, by the same finite CRT calculation as in (7) of the native moment proof. Thus excluding them for all $p\le Y$ outside $S$ gives relative density
$D\prod_{p\notin S,\ p\le Y}(1-\nu_p)$. By (3) the infinite exclusion has the genuine relative natural density $D\prod_{p\notin S}(1-\nu_p)>0$. On this set the prime-to-$S$ part of $B_S(q)$ is $1$, and its $S$-part is exactly $m$. Hence $o_q\mid m$. At each $l\mid m$, (2) and the equality $v_l(q-1)=v_l(m)$ give
$v_l(o_q)\le\max\{0,v_l(m)-v_l(144)\}$. This proves (1).

## Fixed algebraic numbers on a deep native ray

There is an independent unconditional comparison for the actual residue in (1). Let $\alpha_1,\ldots,\alpha_d\in K^\times$ be multiplicatively independent modulo $\mu_6$. For every sufficiently large good inert prime $p$, every $h\ge1$, and the full old positive auxiliary prescription of the divided-residue proof with $v_p(q-1)=4h$ and $v_p(\#E(\mathbf F_q))=2h$, there is a positive-density Chebotarev family on which
$$
 d_q(v_q)=0\bmod p^h,\qquad
 (d_q(\alpha_1),\ldots,d_q(\alpha_d))\bmod p^h
             \text{ takes every value in }(\mathbf Z/p^h)^d.            \tag{4}
$$
Here the index uses the same root for every coordinate. More precisely the translations of the Kummer roots are uniformly distributed when the prime above the rational auxiliary prime and the compatible residue root are marked. For a root-independent equality of products, the corresponding bound also holds after forgetting these markings provided the equality is invariant under conjugation in $K$. One may impose a primitive Weil pairing in the auxiliary prescription.

Indeed the unconditional positive-ray first-order estimate in the divided-residue proof gives $p^h\mid d_q(v_q)$ for every prime in that prescription, including when the usual primary group is infinite. There is no analogous condition on the fixed $\alpha_i$. Since $K$ has finite unit group, the valuations of the $\alpha_i$ have rank $d$ over $\mathbf Q$; fix a square minor with nonzero determinant on some finite set of places. Omit primes $p$ above the supports or dividing this determinant. Form the auxiliary base field used to prescribe $h,4h$ and the joint Mordell–Weil Kummer values, including $\mu_{p^{4h}}$ and, if required, the radical of the rational integer $p$. At the places in the chosen minor its inertia has order prime to $p$, uniformly in $h$ after fixed exclusions on $p$. To see this at a place of bad reduction, first take a fixed extension where the CM curve has good reduction; there the $p$-power torsion and the division torsors of the two fixed integral sections are finite étale. The old ray has fixed ramification indices. Roots of unity of $p$-power order and roots of $p$ of $p$-power degree are likewise unramified there because the residue characteristic is different from $p$ and $p$ is a local unit. At good places the same argument needs no potential-good extension. One can include all conjugates and a fixed Galois closure in these fixed exclusions. Thus the same valuation minor is invertible modulo $p$ in the auxiliary field. If a product of the $\alpha_i$ is a $p^h$-th power there, its vector of exponents is zero modulo $p^h$. Kummer theory gives all $p^{hd}$ translations over this field. The prescribed auxiliary Frobenius fixes $\mu_{p^h}$ and every $\alpha_i$; its possible lifts to their radical field therefore realize each translation once. Chebotarev, with the prime and root marked, proves (4). Equivalently one can work over $K$ and weight each representative of the prescribed Frobenius conjugacy class by its number of marked lifts. Its degree-one primes have full density among the primes of $K$.

For instance fix integer polynomials $P_i$ with some $P_i(1)\ne0$ and any integer-valued exponent $U(q)$. After omitting the prime divisors of one nonzero $P_i(1)$, the condition
$$
            v_q^{\,U(q)}=\prod_i(\alpha_i\bmod\lambda)^{P_i(q)}
                         \quad\text{in }\mathbf F_q^\times             \tag{5}
$$
holds for at most a fraction $p^{-h}$ of the marked primes in the specified full auxiliary family. In fact $q\equiv1\bmod p^{4h}$, the marked index of the left side is zero modulo $p^h$, and the right side has a uniformly distributed index modulo $p^h$. If all $P_i(1)=0$, the displayed product on the right is identically one by the multiplicative order of the residue field. This calculation applies only to the fixed multiplicative coordinates and integer polynomials displayed in (5). It neither evaluates the density of $v_q^{M_0}=1$ nor identifies the native changing norm-$q$ shell with a point of a fixed semiabelian variety.
