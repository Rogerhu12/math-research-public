# The two positive contact supports after simultaneous integral level lowering

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and let $h_p\ge1$ be an actual depth at which the image normalizes the unramified nonsplit Cartan at an exceptional prime $p>37$. The quadratic quotient fields $K_p$ may be different. Use the two coprime squarefree positive integers
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,\qquad S=UR.
$$
Neither product contains poles. Arbitrarily many primes may occur to cubic multiplicities in the positive numerator of $J$ and to even multiplicities in the positive contact divisor of $J-1728$. There is no upper bound on any pole, its order, the discriminant of the original sign field of $E[2]$, or the class numbers of the $K_p$ in the hypotheses below.

**Theorem.** Write
$$
 L=2^8 3^5 S^2,\qquad d_0=2^{3+\omega(R)},\qquad
 H_L=20+\tfrac14 L(\log L)^2,\qquad
 B_L=\sqrt{10^7}\,d_0\bigl(\max\{985,H_L\}+4\log d_0\bigr).
$$
Let $C(L)$ be the effective integer of [the simultaneous integral Hecke separation, §8](2026-12-08-non-cm-hecke-coordinates-and-the-removal-of-deep-poles-from-the-original-representation.md). Fix $U>1$ and $R>1$. For any finite collection $\mathcal P$ of exceptional primes $p>37$ outside $S$,
$$
 \prod_{p\in\mathcal P}p^{h_p}\ \le\ C(L)B_L.                         \tag{1}
$$
Consequently the product of **all distinct** exceptional primes $p>37$, including those dividing $S$, is at most $S\,C(L)B_L$. The statement is effective for each $U,R$. The integer $C(L)$ is used only once for the entire product. The estimate does not assert polynomial growth for this integer. For integral $J$ the stronger depth bound $B_L$ holds for all exceptional primes, even when $U=1$ or $R=1$, including the primes of $S$.

## 1. One twist and its actual level

At $q\ge5$ of potentially good reduction, take a minimal discriminant $\Delta$ of the original elliptic curve. The tame inertia image on any prime-to-$q$ Tate module is cyclic, of order
$$
 e_q=12/\gcd(12,v_q\Delta).
$$
This follows by good reduction after the change of variables scaling a minimal differential by valuation $v_q\Delta/12$ over the maximal unramified extension (or by the Kodaira table in residue characteristic at least five). The equalities $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ imply
$$
 q\mid U\ \Longleftrightarrow\ 3\mid e_q,\qquad
 q\mid R\ \Longleftrightarrow\ 4\mid e_q.                            \tag{2}
$$
The two conditions use only the even and cubic remainders, and are invariant under quadratic twist: a twist multiplies the tame generator by a scalar sign, preserving divisibility of its order by $3$ and by $4$. Outside $S$, the finite inertia is scalar of order one or two. An exceptional $p>37$ itself is potentially good by the original inertial criterion R15 (equivalently potential multiplicative inertia would have too large a split diagonal ratio). If $p\nmid S$, it therefore admits a quadratic twist with good reduction. At each pole an independent parity for the twisting valuation makes the curve multiplicative. Choose one global twisting squareclass making all these changes at once. At an odd place only the specified valuation parity is needed. An original pole $q$ satisfies $q\equiv\pm1\bmod p$ at each exceptional $p$ by the Tate criterion, so in any nonempty application neither $2$ nor $3$ is a pole. One can simply take the squarefree product of the required odd primes and make no further prescription at $2,3$.

Call the twist $E_0$. Its potential-good conductor part $N_0$ divides $L$. Outside $6S$ the only remaining bad primes are multiplicative. At $q\mid S$ inertia stays finite tame and the conductor exponent is at most two. At $2,3$ the absolute exponents are at most eight and five, respectively, by Brumer–Kramer (also von Känel, §2.2, (2.2), below). This one level works for every choice of $\mathcal P$. The quotient-field labels did not enter the construction.

## 2. Recover both supports on the same integral curve

For nonintegral $J$ and each $p\in\mathcal P$, put $a_p=\min_{v_qJ<0}v_p(-v_qJ)$. The Tate criterion gives $a_p\ge h_p$. Thus $\Sigma(p)=\varnothing$ in the cited §8. Take $G=\prod p^{a_p}$ and $M=G/\gcd(G,C(L))$. If $M=1$, (1) holds directly. Otherwise there is a single elliptic curve $A/\mathbf Q$ with integral $j$, conductor $N_0$ and $E_0[M]\simeq A[M]$ over $\mathbf Q$. It is good at every original pole and at every retained prime $p\mid M$. Write
$$
 P'=\prod_{p\in\mathcal P}p^{\min(h_p,v_p M)}.
$$
The original product in (1) divides $C(L)P'$. At all levels in $P'$ the Cartan conditions and quadratic quotient labels of $E$ pass to $A$: the original change from $E$ to $E_0$ is scalar at each level.

Select **one** $p_0\mid M$. At every potentially good prime $q\ge5$ different from $p_0$, the finite inertia on the $p_0$-adic module injects into its reduction, since its order divides twelve. Therefore the orders of finite inertia for $E_0$ and $A$ at $q$ coincide. At $q=p_0$ both curves are good; at an original pole $A$ is good. This proves that $3\mid e_q(A)$ occurs precisely on $U$, and $4\mid e_q(A)$ precisely on $R$, including places of good reduction of one of the curves. In particular, whenever $j(A)\ne0,1728$, the two positive contact supports computed from the integer $j(A)$ equal the two original ones.

Here is also an integral equation recovering the sizes of the local exponent remainders that have survived the comparison. For $j(A)\ne0,1728$ there are $a>0$ cubefree, $d$ signed squarefree and signed integers $t,y$ with
$$
 j(A)=at^3,\quad j(A)-1728=dy^2,\qquad a\mid36U^2,\quad |d|\mid6R.
$$
Consequently $(X,Y)=(ad t,ad^2 y)$ is an integral point of
$$
                            Y^2=X^3-1728a^2d^3.                       \tag{3}
$$
The equations hold for the integral companion; the original denominator has not been transferred into $d$. For a direct effective bound for (3), von Känel's Corollary 7.4 is sufficient. The degree estimate below instead uses his bound on the Faltings height of $A$.

## 3. Why a CM companion cannot survive both contacts

Suppose $A$ has CM by an imaginary quadratic field $F$. Over $F$ its endomorphisms are defined. Its CM Hecke character at a finite place maps local units into $\mathcal O_F^\times$ (CM main theorem, the algebraic Hecke character of a CM elliptic curve over a field containing its endomorphism field; at a place away from the representation prime this local finite character gives the inertial action). This uses the roots of unity of the **same** $F$ at every place. For $q\mid U$ the intersection of inertia with $G_F$ has index at most two, so its image still has order divisible by three. This forces $F=\mathbf Q(\sqrt{-3})$. At each $r\mid R$ this field is unramified since $r\ge5$, so its full inertia lies in $G_F$. But $\mu(F)$ has order six, whereas (2) gives an element of order four. This excludes all CM companions at once, including integer $j=0$ and $1728$.

The same reasoning identifies the one-contact exceptions. If $U>1$, a CM companion can only have $F=\mathbf Q(\sqrt{-3})$. If $R>1$ and $F\ne\mathbf Q(i)$, then either $F=\mathbf Q(\sqrt{-3})$ (already impossible) or every $r\mid R$ must ramify in $F$. Rational CM implies $h_F=1$ in the class-number sense. The imaginary quadratic fields of class number one have at most one odd ramified prime, among $3,7,11,19,43,67,163$. Thus if $R$ contains two primes or any prime outside $\{7,11,19,43,67,163\}$, the only possible CM field is $\mathbf Q(i)$. For each retained prime, a CM companion necessarily has $F=K_p$: the prime-to-$p$ rotation subgroup has projective order greater than two and is the unique cyclic subgroup of index two of this dihedral image. Equivalently the nonsplit regular rotations determine the quadratic CM algebra, as proved in §8 of the level-lowering source. In particular a single retained field distinct from the allowed CM field gives the same non-CM conclusion. This last statement concerns a prime that survives division by $C(L)$.

## 4. One period inequality

For all the levels in $P'$ let $d_T$ be the degree of the compositum of their quadratic quotient fields. These quadratic characters are unramified outside $6R$. Indeed at an original potentially good $q\ge5$ outside $R$, projective inertia at $q$ has order one or three, hence trivial image in a quotient of order two. At every original pole the residual projective inertia is trivial by Tate and quadratic twisting. At a retained representation prime its quadratic quotient is unramified by the original local fundamental-character criterion (R5/R15), so this argument also covers those primes. Equivalently the sum of the character spaces is contained in the space of rational squareclasses supported on $2,3$ and the primes of $R$. Allowing the sign costs one further generator, so $d_T\le d_0$.

For each non-CM companion, R1838 §1 gives
$$
 P'\le\sqrt{10^7}\,d_T\{\max(985,h_F(A))+4\log d_T\}.
$$
Rafael von Känel, *Integral points on moduli schemes of elliptic curves*, Trans. London Math. Soc. **1** (2014), 85–115, Proposition 6.1 gives the relative Faltings height bound $h(A)\le N_A(\log N_A)^2/4+9$, and the stable height is at most the relative one. The harmless additive margin in $H_L$ also covers the standard archimedean normalization difference. This proves $P'\le B_L$. For integral $J$ choose the same twist $E_0$ outside $6S$ to make its conductor divide $L$, take $A=E_0$ itself, and use R1838 for the entire original collection, whether or not some primes divide $S$. No integral reduction step or CM exception is needed then. [Published height and conductor estimates, §§2 and 6](https://doi.org/10.1112/tlms/tlu003).

## 5. Scope

For $U,R>1$ and $S$ in a finite set, (1) gives a uniform effective bound on the original first exceptional prime with all denominators allowed and all quadratic quotient fields allowed. Only first powers of the primes dividing $S$ have been inserted in the consequence about all distinct primes. R2099 instead uses one full positive radical at one endpoint, R2094–R2098 distinguish additional support such as the odd part of a denominator or the discriminant of the original sign field, and the original period bound requires a height for the non-CM curve to which it is applied. Here the two nontrivial positive inertial types force that non-CM hypothesis on the **same integral** curve for a simultaneous family of primes. The Hecke separation cost remains a function of $UR$. A sequence with unbounded $UR$, and the possible one-contact CM comparisons above, still require further input.