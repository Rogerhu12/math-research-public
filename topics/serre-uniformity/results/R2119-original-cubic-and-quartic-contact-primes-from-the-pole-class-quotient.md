# Both original special numerators contain primitive primes for every divisor of the pole class quotient

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `862f62b106557693f6864253c2f8b8c0b07b1307`；root、global、height 全文审读。root 另读作者上传的 BHV 原论文 §1 的定义及 Theorem 1.4，核对单一实际 Lehmer pair 的全部假设。


Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$, and take any product $P$ of its actually attained Cartan prime powers $p^{h_p}$ at distinct $p>37$, with any genuine quotient fields. We use the original quadratic cover

$$
             u+u^{-1}=2-J/432,\qquad F=\mathbf Q(u).

$$
The two roots are inverse. Assume first that $0<J<1728$, $v_2J\ge4$ and $v_3J\ge3$. Then $F=\mathbf Q(\sqrt{J(J-1728)})$ is imaginary quadratic. The ordinary pole ideal class $\mathfrak b$ of [the original pole-class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) has order $b\mid P$. Its ideal representative records the signed valuations $-v_qJ/P$ at the two places over each genuine pole, which splits in $F$. Put $m=P/b$. The case $m=1$ is included. Write $\chi_F$ for the quadratic character of $F$.

**Theorem.** For every $n>1$ dividing $m$ there are two actual rational primes $r_n,s_n$, unramified in $F$ and outside $6\operatorname{den}(J)$, such that

$$
 \begin{split}
 &v_{r_n}(J)>0\ \hbox{is even}, \qquad
       2n\mid r_n-\chi_F(r_n),\\
 &v_{s_n}(J-1728)>0\ \hbox{is even}, \qquad
       2n\mid s_n-\chi_F(s_n).
 \end{split}                                                          \tag{1}

$$
All $2(\tau(m)-1)$ rational primes may be taken pairwise distinct. The existence is unconditional at every divisor simultaneously, regardless of the number, size or relative splitting signs of the original poles. Each of the two radicals of the actual *even positive* contact support away from six is at least $\prod_{n\mid m,\ n>1}(2n-1)$. When the reduced numerator of $J$ is a cube, every first prime in (1) has original valuation divisible by six and hence at least six. For every attained $p\equiv1\bmod3$ the cube numerator is already known from [R15](../results/R15-ramification-splitting-and-cube-numerator.md).

In particular a genuine $p^{h_p}$ for which **either one** of the two positive contact lists contains no prime of even contact with $r\equiv\chi_F(r)\bmod2p$ must divide the order $b$ of this *single ordinary class at its entire depth*. Different coefficients may use different missing sides. More generally, if no prime with the indicated character congruence modulo $2p^j$ and even contact occurs on one side, $v_p(b)\ge h_p-j+1$ for $1\le j\le h_p$. If either original reduced numerator is squarefree away from six, $P\mid h(F)$ and indeed $b=P$. The same conclusion holds if the original numerator of $J$ is a cube and sixth-power-free away from six. These consequences need no test of $432$ modulo a true pole. In the four exact-comparison fields of discriminants $-19,-43,-67,-163$, the small-place conditions on $J$ are automatic by the preceding pole-class theorem, so only the real interval condition remains in that application. The theorem is not confined to those fields.

## 1. The Lehmer pair of the true covering element

We include the class-to-power step. The negative valuation embedding at each pole gives

$$
 (u)=\mathfrak b^P,\qquad
 \mathfrak b=\prod_{q\ {\rm pole}}(\bar{\mathfrak q}/\mathfrak q)^{-v_qJ/P}.

$$
Under the assumed small-place conditions there are no extra finite factors: if $x=2-J/432$ is integral both roots of the monic quadratic with constant one are units, and if $x$ has negative valuation the two local roots have the opposite valuations $v_qx$ and $-v_qx$. Choosing a generator of $\mathfrak b^b$ gives $u=\eta z_0^m$, with $\eta\in\mathcal O_F^\times$. These roots of unity have orders $1,2,3,4,6$, prime to every divisor of $m$, so absorb $\eta$ into the $m$th power. We get $u=z^m$ with $z\in F^\times$, $N_{F/\mathbf Q}z=1$. Because $J$ has a true pole, neither $u$ nor $z$ is a root of unity.

Write $z+z^{-1}=a/c$ with $(a,c)=1$, $c>0$. The excluded roots of unity imply $a+2c\ne0$ and $a-2c\ne0$. Set $\alpha^2=cz$ and $\beta=c/\alpha$. Then $\alpha/\beta=z$, $\alpha\beta=c$, and

$$
         (\alpha+\beta)^2=a+2c,\qquad
         (\alpha^2-\beta^2)^2=a^2-4c^2.

$$
Both $\alpha,\beta$ are algebraic integers because they are roots of $T^2-(\alpha+\beta)T+c$ and $\alpha+\beta$ is an algebraic integer. The nonzero integers $(\alpha+\beta)^2$ and $\alpha\beta$ are relatively prime. This is a Lehmer pair, also when one initially chooses either sign for $\alpha$. For $k\ge1$ its Lehmer number is

$$
 L_k=\frac{\alpha^k-\beta^k}{\alpha-\beta}\quad(k\ {\rm odd}),\qquad
 L_k=\frac{\alpha^k-\beta^k}{\alpha^2-\beta^2}\quad(k\ {\rm even}).

$$
These are rational integers. We use [Y. Bilu, G. Hanrot and P. Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. reine angew. Math. 539 (2001), 75–122, Theorem 1.4](https://doi.org/10.1515/crll.2001.080). At every $k>30$ there is a rational prime $\ell$ dividing $L_k$ but not $(\alpha^2-\beta^2)^2L_1\cdots L_{k-1}$. This theorem applies to the *single actual* pair above with no exceptions at our indices $n,2n>37$. There is no assumption that a primitive divisor occurs to first power.

Such an $\ell$ cannot divide $c$: if it did, at any place above $\ell$ one of $\alpha,\beta$ would be a nonunit and the other a unit since $(a+2c,c)=1$; their $k$th powers then have unit difference. The two denominator choices and the discriminant $a^2-4c^2$ are units at $\ell$. Also $F=\mathbf Q(z)$, since $z^m=u$ generates it. The polynomial $cT^2-aT+c$ shows that $\ell$ is unramified in $F$. At each place above $\ell$, reduction of $z$ has exact multiplicative order $k$: $\ell\mid L_k$ gives $z^k=1$, no order one or two is possible by the discriminant unit, and any smaller order $d\ge3$ would force the rational integer $L_d$ to vanish there and hence modulo $\ell$. This argument applies in an extension containing $\alpha,\beta$, and the residue of $z$ itself lies in the degree-at-most-two residue field of $F$. If $\ell$ splits, the order divides $\ell-1$. If it is inert, the conjugate of $z$ is $z^{-1}$, so the order divides $\ell+1$. Thus $k\mid\ell-\chi_F(\ell)$, and the same prime cannot serve two different $k$. In particular $\ell>3$ for all the indices in question.

## 2. Original valuations, their primitive parts and the missing-side test

Apply the theorem first at each $k=n>1$ dividing $m$, then at each $k=2n$ for the same divisors. All these indices are distinct since $m$ is odd. At the first place, $z^m=1$ in the residue field. At the second place, $z^n$ has order two and $m/n$ is odd, giving $z^m=-1$. The exact identities

$$
       J=-432(1-u)^2/u,\qquad J-1728=-432(1+u)^2/u

$$
therefore give the respective positive, even valuations in (1). Here $\ell>3$, $u$ is a unit, and the residue extension of $F/\mathbf Q$ is unramified, so these are the original rational valuations. All the output primes are prime to $\operatorname{den} J$ and the two supports are disjoint. If $k=n$ is odd, the congruence $n\mid\ell-\chi_F(\ell)$ upgrades to $2n\mid\ell-\chi_F(\ell)$ because $\ell$ is odd. For $k=2n$ this is already known. Thus each prime is at least $2n-1$. This proves (1) together with the radical and class-group consequences. All statements continue to hold if a prime giving (1) is itself another attained coefficient dividing $m/n$; we have not suppressed that prime or assumed it has valuation one.

For an exact valuation formula at a selected primitive prime, put $d=n$ in both cases. At a place of $F$ above $r_n$ let $e=v(z^n-1)$ and at a place above $s_n$ let $e=v(z^n+1)$. These positive integers agree at conjugate places. The odd-prime lifting-the-exponent identity in this unramified localization gives in the relevant row

$$
  v_{r_n}(J)=2\bigl(e+v_{r_n}(m/n)\bigr),\quad\hbox{or}\quad
  v_{s_n}(J-1728)=2\bigl(e+v_{s_n}(m/n)\bigr).                        \tag{2}

$$
For the plus case apply the identity to $-z^n$ and the odd exponent $m/n$. In particular when $n=m$ the prime contribution reads $2e$ without any loss. The formula distinguishes the large index of the primitive prime from the actual multiplicity of contact.

There is also an integer factorization of the original cubic constraint if that numerator is a cube. For odd $n>1$ let $\Psi_n(V)$ be the monic minimal polynomial of $\zeta_n+\zeta_n^{-1}$, and write $\Psi_n(a,c)$ for its homogeneous evaluation. For the shifted side use $\Psi_{2n}$, whose degree is the same. If $T_m(Z+Z^{-1})=Z^m+Z^{-m}$, factor $2\mp T_m$ at the roots of unity, or factor $Z^m\mp1$ and pair inverse roots. This gives

$$
 \begin{split}
 c^m(2-T_m(a/c))&=(2c-a)\prod_{1<n\mid m}\Psi_n(a,c)^2,\\
 c^m(2+T_m(a/c))&=(2c+a)\prod_{1<n\mid m}\Psi_{2n}(a,c)^2 .
 \end{split}                                                          \tag{3}

$$
Both signs are fixed by the leading coefficients. For every $\ell\nmid 6m$ dividing a factor $\Psi_n(a,c)$ on the first side, $\ell\nmid c$ by homogeneity and $(a,c)=1$. Since $\ell\nmid m$ the roots of order dividing $m$ are separable. Exactly one factor on that side of (3) vanishes and the endpoint $2c-a$ is a unit: if two factors vanished the residue of the root of $cT^2-aT+c$ would have two distinct orders, and the endpoint would give order one. Multiplying (3) by $432/c^m$ now shows $v_\ell J=2v_\ell\Psi_n(a,c)$. Consequently every one of the $\Psi_n(a,c)$ is a signed cube times a cube-free factor supported on $6m$. Taking $n=m$ in (1) supplies a primitive prime larger than every coefficient factor of $m$ in this integer equation, and it occurs to a multiple of three in $\Psi_m$ if the original numerator is a cube. No assertion about the distribution of cube-full cyclotomic values is required.

The local calculation behind (1) also works for any nonsplit real quadratic $F=\mathbf Q(u)$ whenever the actual $u$ is a global $m'$th power in $F$ for an odd divisor $m'$ of $P$: take $z$ with $u=z^{m'}$, whose norm is one, and replace $m$ by $m'$. For $S_0$ empty in the real case, if $u=\eta z_0^{P/b}$ is obtained from the pole ideal and $\eta=\zeta\epsilon^a$ for a fundamental unit, the largest such $m'$ is $\gcd(P/b,a)$. Indeed an $e$th root for $e\mid P$ first forces $e\mid P/b$ by the ordinary ideal equation, and then $\eta$ must be an $e$th power of a unit; conversely this suffices. This qualification is necessary because a nontorsion unit need not be an $e$th power. The statements connecting absence of a genuine original contact to divisibility of $b$ without a unit correction are made only for the imaginary quadratic case above.


## 原始文献与精度核验

BHV 输入另有[作者上传的全文](https://www.researchgate.net/profile/Paul_Voutier/publication/2397582_Existence_of_Primitive_Divisors_of_Lucas_and_Lehmer_Numbers/links/559999c308ae99aa62cc6983/Existence-of-Primitive-Divisors-of-Lucas-and-Lehmer-Numbers.pdf)，见第2页 Lehmer pair 与 primitive divisor 定义、第4页 Theorem 1.4。这里用的是 $n>30$ 的最终定理，没有用早期的 $30030$ 门槛替代。root 核验 $\alpha^2,\beta^2$ 满足 $T^2-aT+c^2=0$，故 $\alpha,\beta$ 均整；互素条件为 $\gcd(a+2c,c)=1$。primitive 条件除去判别式与所有较早项，给 $z$ 模该素的**精确**阶，而非仅整除关系。最后的实际接触估值保留 $e+v_\ell(m/n)$；没有把 primitive 误当成单重因子，也没有从存在 primitive 素数推断三阶惯性非平凡。这里的两个正接触均为原 $J$ 与原 $J-1728$ 的分子；它们仍可很大。类阶 $b$ 或实二次域单位指数没有得到绝对上界。
